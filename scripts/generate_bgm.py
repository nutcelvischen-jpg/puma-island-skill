import base64
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
OUT_DIR = BASE_DIR / "assets" / "audio"


def load_api_key() -> str:
    if os.environ.get("OPENROUTER_API_KEY"):
        return os.environ["OPENROUTER_API_KEY"].strip()
    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("OPENROUTER_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("Missing OPENROUTER_API_KEY in .env or environment")


def extract_audio_bytes(data: dict) -> bytes | None:
    choices = data.get("choices") or []
    if not choices:
        return None
    msg = choices[0].get("message") or {}

    # 1. message.audio.data
    audio_obj = msg.get("audio")
    if isinstance(audio_obj, dict) and audio_obj.get("data"):
        return base64.b64decode(audio_obj["data"])

    # 2. message.content list of parts
    content = msg.get("content")
    if isinstance(content, list):
        for part in content:
            if not isinstance(part, dict):
                continue
            for key in ("audio", "input_audio", "output_audio", "inline_data"):
                sub = part.get(key)
                if isinstance(sub, dict) and sub.get("data"):
                    return base64.b64decode(sub["data"])
            if part.get("data") and isinstance(part["data"], str):
                return base64.b64decode(part["data"])
            audio_url = (part.get("audio_url") or {}).get("url") or part.get("url")
            if isinstance(audio_url, str) and "base64," in audio_url:
                return base64.b64decode(audio_url.split("base64,", 1)[1])

    # 3. message.content string with data URI
    if isinstance(content, str) and "base64," in content:
        m = re.search(r"data:audio/[^;]+;base64,([A-Za-z0-9+/=]+)", content)
        if m:
            return base64.b64decode(m.group(1))

    # 4. Recursive fallback for any large base64 audio field
    def walk(obj):
        if isinstance(obj, dict):
            if "data" in obj and isinstance(obj["data"], str) and len(obj["data"]) > 1000:
                return obj["data"]
            for v in obj.values():
                res = walk(v)
                if res:
                    return res
        elif isinstance(obj, list):
            for v in obj:
                res = walk(v)
                if res:
                    return res
        return None

    b64 = walk(data)
    return base64.b64decode(b64) if b64 else None


def detect_ext(audio_bytes: bytes) -> str:
    if audio_bytes.startswith(b"RIFF"):
        return ".wav"
    if audio_bytes.startswith(b"OggS"):
        return ".ogg"
    if audio_bytes.startswith(b"fLaC"):
        return ".flac"
    return ".mp3"


def main():
    api_key = load_api_key()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    payload = {
        "model": "google/lyria-3-clip-preview",
        "stream": True,
        "modalities": ["audio", "text"],
        "messages": [
            {
                "role": "user",
                "content": (
                    "A warm, sunny, whimsical 30-second instrumental loopable background music track "
                    "for a miniature 3D city diorama map of Taichung, featuring gentle acoustic guitar, "
                    "soft marimba, Rhodes electric piano, and light brushed percussion. "
                    "Cheerful, cozy, Nintendo Animal Crossing / City Skylines lo-fi vibe, strictly instrumental, no vocals."
                ),
            }
        ],
    }

    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:8766",
            "X-OpenRouter-Title": "Taichung Islands 3D Map",
        },
        method="POST",
    )

    chunks = []
    audio_format = None
    sample_events = []

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            for raw_line in resp:
                line = raw_line.decode("utf-8", errors="replace").strip()
                if not line.startswith("data:"):
                    continue
                body = line[5:].strip()
                if not body or body == "[DONE]":
                    continue
                evt = json.loads(body)
                if len(sample_events) < 3:
                    sample_events.append(evt)
                for choice in evt.get("choices") or []:
                    delta = choice.get("delta") or choice.get("message") or {}
                    audio_obj = delta.get("audio")
                    if isinstance(audio_obj, dict):
                        if audio_obj.get("format"):
                            audio_format = audio_obj["format"]
                        if audio_obj.get("data"):
                            chunks.append(base64.b64decode(audio_obj["data"]))
                    content = delta.get("content")
                    if isinstance(content, list):
                        for part in content:
                            if not isinstance(part, dict):
                                continue
                            for key in ("audio", "input_audio", "output_audio", "inline_data"):
                                sub = part.get(key)
                                if isinstance(sub, dict) and sub.get("data"):
                                    if sub.get("format"):
                                        audio_format = sub["format"]
                                    chunks.append(base64.b64decode(sub["data"]))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"OpenRouter HTTP {e.code}: {err_body}")

    if not chunks:
        debug_path = OUT_DIR / "lyria_debug.json"
        debug_path.write_text(json.dumps(sample_events, ensure_ascii=False, indent=2), encoding="utf-8")
        raise SystemExit(f"No audio chunks found in SSE stream; saved sample events to {debug_path}")

    audio_bytes = b"".join(chunks)
    if audio_format in ("pcm16", "pcm") and not audio_bytes.startswith((b"RIFF", b"ID3", b"\xff\xfb")):
        import wave
        out_path = OUT_DIR / "bgm_taichung.wav"
        with wave.open(str(out_path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(24000)
            wf.writeframes(audio_bytes)
    else:
        ext = f".{audio_format}" if audio_format in ("mp3", "wav", "ogg") else detect_ext(audio_bytes)
        out_path = OUT_DIR / f"bgm_taichung{ext}"
        out_path.write_bytes(audio_bytes)

    print(f"SAVED BGM: {out_path} ({len(chunks)} chunks, format={audio_format}, {out_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
