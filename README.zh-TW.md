[English](./README.md) | **繁體中文**

# TAICHUNG ISLANDS｜台中百貨 × 大學 × 夜市景點 3D 六角浮島地圖

以 **Three.js + Blender 5.1 + CSS2DRenderer** 打造的台中立體城市微縮浮島互動地圖，收錄 **31 座六角浮島**（10 座指標百貨、14 所大專院校、5 大觀光夜市、2 大指標景點）與 **24 條跨區生活動線**，支援日夜四時段光影切換、二頭身卡通逛街角色漫遊、**Lyria 3 城市配樂**與 **Gemini 3.8 Flash TTS 語音導覽**。

> [!NOTE]
> 本專案靈感與六角浮島互動架構參考自 [HEART 政策島](https://puma.taipei/heart-island)，並延伸改造成大台中百貨、大學、夜市與景點的立體城市導覽體驗。

---

## 畫面預覽（Screenshots）

### 1. 日間全景（31 座浮島 × 台灣大道高架）
![日間全景](./docs/screenshots/overview-day.png)

### 2. 夜間模式（建築窗燈、路燈與夜景氛圍）
![夜間模式](./docs/screenshots/overview-night.png)

### 3. 百貨詳情與語音導覽（新光三越 台中中港店）
![百貨詳情與語音導覽](./docs/screenshots/detail-mall.png)

### 4. 大學地標特寫（東海大學 路思義教堂 × 語音導覽）
![大學地標特寫](./docs/screenshots/detail-university.png)

---

## 核心特色

- **31 座 Blender 客製化 3D 六角浮島**：依台中真實地理方位排布於尖頂六角網格（`HEX_R = 2.02`、`HEX_SPACING = 2.34`），包含大遠百玻璃帆船、三井台中港旋轉摩天輪、東海大學路思義教堂、亞洲大學現代美術館圓頂、逢甲／一中夜市紅磚校門與攤位等專屬微縮地標，搭配橫貫東西向的**台灣大道高架**與車流。
- **日夜四時段光影系統**：支援「清晨 06:00 / 白天 12:00 / 黃昏 18:00 / 夜晚 21:00」即時切換，同步調整自訂天空穹頂著色器（Sky Dome Shader）、太陽色溫、海面反光與夜間建築窗燈／路燈自發光。
- **24 條跨區動線 × 二頭身卡通角色模擬**：沿跨橋圖計算最短路徑並繪製 3D 弧線，二頭身卡通角色提著購物袋或禮盒在各浮島與木橋間穿梭，並即時寫入「CITY LOG 城市日誌」。
- **分類篩選與鏡頭飛行**：右側索引面板支援即時關鍵字搜尋、`全部 / 百貨 / 大學 / 夜市 / 景點` 分類膠囊篩選、地標總覽／交通動線切換，以及點擊飛入特寫與「鳥瞰 / 全景（`Esc`）」視角控制。
- **Lyria 3 配樂 × Gemini TTS 語音導覽**：整合 OpenRouter `google/lyria-3-clip-preview` 生成的背景音樂與 `google/gemini-3.8-flash-tts`（`Zephyr`）語音介紹；播放導覽時會自動壓低背景配樂音量（Audio Ducking），並將語音快取為本機 WAV 檔。

---

## 收錄地標總覽（31 座浮島）

| 類別 | 數量 | 收錄地標 |
| :--- | :---: | :--- |
| **百貨商場** | 10 | 01 新光三越 台中中港店、02 Top City 台中大遠百、03 MITSUI OUTLET 台中港、04 老虎城 Tiger City、05 廣三 SOGO 百貨、06 勤美 誠品綠園道、07 中友百貨、08 漢神洲際購物廣場、09 LaLaport 台中、10 秀泰生活 台中文心店 |
| **觀光夜市** | 5 | 12 逢甲夜市、13 一中夜市（一中商圈）、15 中華路夜市、16 忠孝路夜市、17 大慶夜市 |
| **景點地標** | 2 | 11 台中海洋館（海生館）、14 台中公園（湖心亭） |
| **大專院校** | 14 | 18 靜宜大學、19 弘光科技大學、20 東海大學、21 逢甲大學、22 中國醫藥大學、23 國立臺中科技大學、24 國立臺灣體育運動大學、25 國立勤益科技大學、26 嶺東科技大學、27 國立臺中教育大學、28 中山醫學大學、29 國立中興大學、30 朝陽科技大學、31 亞洲大學 |

---

## 專案結構

```text
taichung-malls-poc/
├── index.html                   # 頁面骨架、Import Map (Three.js r160) 與 HUD/側邊欄結構
├── ui.css                       # 暖色系編輯風格樣式、日間/夜間主題變數與 CSS2D 名牌樣式
├── data.js                      # 31 座浮島座標/內容與 24 條動線資料
├── world.js                     # GLB 模型載入、材質/自發光註冊、摩天輪與高架車流更新
├── environment.js               # 天空穹頂著色器、海面/波紋與四時段光影插值
├── characters.js                # 二頭身卡通角色生成與步行/提袋擺動動畫
├── simulation.js                # 最短路徑計算、3D 動線弧線與城市日誌事件推播
├── audio.js                     # 背景音樂控制、TTS 請求與自動音量壓低（Ducking）
├── app.js                       # 場景編排、鏡頭飛行、Raycasting 互動與 UI 事件綁定
├── server.py                    # Python 本機伺服器與 /api/audio-status、/api/tts API
├── blender/
│   └── build_taichung_malls.py  # Blender 5.1 程式化建模並匯出 taichung_malls.glb
├── scripts/
│   └── generate_bgm.py          # 透過 OpenRouter Lyria 3 生成背景配樂
├── assets/
│   ├── taichung_malls.glb       # 匯出好的 3D 浮島總場景模型
│   └── audio/                   # 背景配樂與預先快取的 TTS 語音檔案
├── docs/screenshots/            # README 預覽截圖
├── .env.example                 # 環境變數範本（不含真實金鑰）
└── .agents/skills/
    └── hex-island-3d-map/       # 可重用的 3D 六角浮島地圖製作 Skill
```

---

## 本機執行方式

### 1. 環境準備
- Python 3.10+（無需額外安裝第三方套件，僅使用 Python 標準函式庫）
- （選用）若要啟用即時生成新語音導覽，請複製 `.env.example` 為 `.env` 並填入你的 OpenRouter API Key：

```bash
cp .env.example .env
# 編輯 .env 填入 OPENROUTER_API_KEY=你的金鑰
```

> [!IMPORTANT]
> 本儲存庫**不包含**任何真實 API Key（`.env` 已列入 `.gitignore`）。未設定金鑰時，3D 場景、日夜切換、角色模擬與已快取之導覽音檔仍可正常運作。

### 2. 啟動伺服器
```bash
python server.py
```
預設會在 `http://localhost:8768/` 啟動服務（可透過環境變數 `PORT` 指定其他埠號）。

### 3. （選用）重新生成 3D 模型或背景配樂
- **重新匯出 3D 模型**（需本機安裝 Blender）：
  ```bash
  blender --background --python blender/build_taichung_malls.py
  ```
- **重新生成 Lyria 3 背景配樂**（需設定 `OPENROUTER_API_KEY`）：
  ```bash
  python scripts/generate_bgm.py
  ```

---

## 內建 Antigravity Skill

本專案同時附帶一個可重用的 Antigravity Skill：[`hex-island-3d-map`](./.agents/skills/hex-island-3d-map/SKILL.md)，可引導 AI 代理將任意主題（城市政策、商圈百貨、校園地圖、產業聚落等）快速打造成同款 **Three.js + Blender GLB + 卡通角色 + AI 語音導覽** 互動式 3D 六角浮島地圖。
