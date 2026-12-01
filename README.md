**English** | [繁體中文](./README.zh-TW.md)

# TAICHUNG ISLANDS — 3D Interactive Hexagonal Floating-Island Map

An interactive miniature 3D city diorama of **Taichung, Taiwan**, built with **Three.js (r160) + Blender 5.1 + CSS2DRenderer**. It features **31 hexagonal floating islands** (10 major shopping malls, 14 universities, 5 night markets, and 2 signature landmarks) connected by **24 cross-district routes**, complete with 4 time-of-day lighting cycles, chibi cartoon shoppers, **Lyria 3 background music**, and **Gemini 3.8 Flash TTS voice narration**.

> [!NOTE]
> Inspired by the interactive 3D hex-island architecture of [HEART Policy Island (HEART 政策島)](https://puma.taipei/heart-island), adapted into a Taichung shopping, campus, and night-market 3D guide—and packaged with a reusable Antigravity Skill.

---

## Screenshots

### 1. Daytime Overview (31 Floating Islands × Taiwan Boulevard Viaduct)
![Daytime Overview](./docs/screenshots/overview-day.png)

### 2. Night Mode (Emissive Windows, Street Lamps & Night Atmosphere)
![Night Mode](./docs/screenshots/overview-night.png)

### 3. Mall Detail Drawer & Voice Guide (Shin Kong Mitsukoshi Taichung)
![Mall Detail & Voice Guide](./docs/screenshots/detail-mall.png)

### 4. University Landmark Close-Up (Tunghai University Luce Chapel × TTS)
![University Landmark Close-Up](./docs/screenshots/detail-university.png)

---

## Key Features

- **31 Custom Blender 3D Hex Islands**: Arranged on a pointy-top axial hex grid (`HEX_R = 2.02`, `HEX_SPACING = 2.34`) reflecting Taichung's geography—featuring Top City's glass sailboat facade, MITSUI Outlet's rotating 60m Ferris wheel, Tunghai University's Luce Chapel, Asia University's dome museum, Fengjia/Yizhong night-market arches, and an elevated **Taiwan Boulevard viaduct** with moving traffic.
- **4-Phase Day/Night Lighting Cycle**: Instant switching between **Dawn (06:00)**, **Day (12:00)**, **Dusk (18:00)**, and **Night (21:00)**, interpolating a custom sky-dome shader, directional sun temperature, water reflections, UI theme, and emissive windows/street lamps.
- **24 Cross-District Flow Arcs × Chibi Cartoon Walkers**: Computes shortest paths across hex bridges, renders 3D spline arcs, and animates two-head-tall cartoon visitors carrying shopping bags and gift boxes while streaming live events to the **City Log**.
- **Search, Category Filters & Camera Choreography**: Real-time keyword search, category filter pills (`All / Malls / Universities / Night Markets / Landmarks`), landmark vs. route tab switching, smooth `OrbitControls` fly-to animations, and Aerial / Overview (`Esc`) presets.
- **Lyria 3 BGM × Gemini TTS Voice Tour**: Integrates OpenRouter `google/lyria-3-clip-preview` ambient music and `google/gemini-3.8-flash-tts` (`Zephyr`) spoken landmark guides with automatic BGM ducking and local `.wav` caching.

---

## Included Landmarks (31 Islands)

| Category | Count | Landmarks |
| :--- | :---: | :--- |
| **Shopping Malls** | 10 | 01 Shin Kong Mitsukoshi Taichung, 02 Top City Far Eastern, 03 MITSUI OUTLET PARK Taichung Port, 04 Tiger City, 05 Kuang San SOGO, 06 Park Lane by CMP, 07 Chungyo Department Store, 08 Hanshin Intercontinental Plaza, 09 LaLaport Taichung, 10 Showtime Live Wenxin |
| **Night Markets** | 5 | 12 Fengjia Night Market, 13 Yizhong Night Market, 15 Zhonghua Road Night Market, 16 Zhongxiao Road Night Market, 17 Daqing Night Market |
| **Attractions** | 2 | 11 Taichung Oceanarium, 14 Taichung Park (Huxin Pavilion) |
| **Universities** | 14 | 18 Providence University, 19 Hungkuang University, 20 Tunghai University, 21 Feng Chia University, 22 China Medical University, 23 National Taichung Univ. of Science & Technology, 24 National Taiwan Univ. of Sport, 25 National Chin-Yi Univ. of Technology, 26 Ling Tung University, 27 National Taichung Univ. of Education, 28 Chung Shan Medical University, 29 National Chung Hsing University, 30 Chaoyang Univ. of Technology, 31 Asia University |

---

## Project Structure

```text
taichung-malls-poc/
├── index.html                   # App shell, Three.js r160 import map, HUD & sidebar markup
├── ui.css                       # Warm editorial styling, day/night CSS variables & CSS2D pills
├── data.js                      # 31 island definitions (axial coords/details) & 24 flow routes
├── world.js                     # GLB loader, emissive material hooks, Ferris wheel & traffic
├── environment.js               # Sky dome shader, water plane/ripples & 4-time lighting presets
├── characters.js                # Chibi cartoon walker builder & walking/bag-swing animation
├── simulation.js                # BFS shortest paths, 3D flow spline tubes & City Log events
├── audio.js                     # BGM playback, TTS fetching & automatic BGM volume ducking
├── app.js                       # Scene orchestration, camera fly-to, raycasting & UI bindings
├── server.py                    # Local Python HTTP server + /api/audio-status & /api/tts
├── blender/
│   └── build_taichung_malls.py  # Procedural Blender 5.1 scene builder exporting the GLB
├── scripts/
│   └── generate_bgm.py          # Generates loopable BGM via OpenRouter Lyria 3
├── assets/
│   ├── taichung_malls.glb       # Pre-exported 3D diorama scene
│   └── audio/                   # Background music and cached TTS WAV files
├── docs/screenshots/            # Screenshots embedded in the README
├── .env.example                 # Environment variable template (no real API keys)
└── .agents/skills/
    └── hex-island-3d-map/       # Reusable Antigravity Skill for 3D hex-island maps
```

---

## Quick Start

### 1. Prerequisites
- **Python 3.10+** (standard library only — zero third-party Python dependencies required)
- *(Optional)* To generate fresh TTS narration on demand, copy `.env.example` to `.env` and add your OpenRouter API key:

```bash
cp .env.example .env
# Edit .env and set OPENROUTER_API_KEY=your_key_here
```

> [!IMPORTANT]
> This repository contains **no real API keys** (`.env` is excluded via `.gitignore`). Without an API key, the 3D scene, lighting presets, cartoon simulation, and pre-cached audio files still run out of the box.

### 2. Run the Local Server
```bash
python server.py
```
Then open `http://localhost:8768/` in your browser (override the port with the `PORT` environment variable if needed).

### 3. *(Optional)* Regenerate 3D Assets or BGM
- **Rebuild the GLB scene** (requires Blender installed locally):
  ```bash
  blender --background --python blender/build_taichung_malls.py
  ```
- **Regenerate Lyria 3 BGM** (requires `OPENROUTER_API_KEY`):
  ```bash
  python scripts/generate_bgm.py
  ```

---

## Reusable Antigravity Skill

This repository includes a reusable Antigravity Skill at [`.agents/skills/hex-island-3d-map/SKILL.md`](./.agents/skills/hex-island-3d-map/SKILL.md) (plus [`references/architecture-and-conventions.md`](./.agents/skills/hex-island-3d-map/references/architecture-and-conventions.md)). Install or reference it in Antigravity to build new interactive 3D hex-island web maps for any city, campus, policy index, or commercial district.
