# AGENTS.md — 給 AI 代理的專案指引

> 人類可讀的完整說明在 `README.md`。這裡只放「改程式前必須知道的事」。
> **新會話先讀 `PROGRESS.md`**，了解上個會話做到哪、有沒有未完成的事。
> 找程式在哪個檔：先查 `docs/INDEX.md`（函式／全域變數索引），別整檔讀或盲搜。

## 專案性質

純前端 PWA，**沒有 build、沒有 npm、沒有 bundler**。直接用瀏覽器開 `life-game.html`，
或用任何靜態伺服器（`python3 -m http.server`）即可執行。所有資料存在 LocalStorage
（key 前綴 `life-game-v2:`）。

## 檔案結構

```
life-game.html      頁面骨架 + 25 個 <script defer>（樣式抽到 styles.css）
styles.css          全部樣式（從 html 的 <style> 抽出；改它一樣要升 CACHE）
index.html          GitHub Pages 首頁：落地頁（產品說明＋FAQ＋結構化數據）＋延遲轉址到 life-game.html
README.en.md        英文 README（英文圈入口；繁中主 README 連結過去）
robots.txt          爬蟲規則：歡迎所有搜索與 AI 爬蟲收錄
sitemap.xml         站點地圖，列出 index.html 與 life-game.html
llms.txt            給 AI 爬蟲的站點說明書（Markdown，llms.txt 標準）
manifest.json       PWA manifest（standalone、圖示、theme_color）
images/icons/        PWA 圖示 PNG（產生物，勿手改；見 docs/guides/pwa-icons.md）
images/screenshots/  README 截圖（Playwright 產生）
js/00-globals.js    全域錯誤兜底
js/01-strings.js    i18n 容器（t / setLang / applyI18n）
js/01-strings-zh.js zh-Hant 字典（改繁中文案只讀這個檔）
js/01-strings-en.js en 字典（改英文文案只讀這個檔）
js/02-data.js       儲存命名空間、Schema 版本、遷移
js/03-model.js      db 物件、日期工具、QUADRANTS / SUB_INDEX / 子維度運算
js/04-badges.js     等級、ACTION_MAP、徽章定義、XP / 統計
js/05-charts.js     今日頁狀態（currentScores 等）、雷達圖
js/06-today.js      象限提示、熱力圖、子維度評分與存檔
js/06b-widgets.js   V3.1 年曆、生命平衡環、一鍵打卡、專注計時器
js/06c-autoscore.js 自動評分引擎（近 30 天行動推估子維度分）
js/07-checkin.js    打卡、心情、標籤、習慣、連續天數
js/08a-trends.js    趨勢圖、每週複盤、最佳行動建議、心情相關性、跨象限聯動
js/08b-monthly.js   策略庫、習慣 ROI、月度回顧、年度回顧、關聯洞察、評分快照
js/08c-ritual.js    V3-A 今日聚焦儀式（選子維度→寫原因→小行動；存 profile.focus）
js/08d-weekly.js    V3-B 本週洞察（規則模板週報＋文字／圖片分享）
js/08e-moment.js    V3-C 成就時刻（子維度跨門檻彈層、本週最強／最弱象限高亮；存 profile.moments）
js/09a-diary.js     日記列表、里程碑等級、徽章牆
js/09b-qr.js        自繪 QR 碼（分享圖用，零依賴）
js/09b-share.js     分享圖配色 + canvas 手繪分享卡
js/09c-backup.js    匯出／匯入、IndexedDB 自動備份、v1 舊資料搬移
js/09d-issues.js    問題追蹤、實驗時間軸、每日提醒、願景
js/09e-profile.js   個人資料、Header 人生進度、生日三段下拉
js/09f-detail.js    子維度詳情、問題詳情／實驗紀錄
js/10-app.js        分頁、引導、PWA、a11y、初始化與 boot
js/11-challenge.js  V3.2 打卡升級挑戰賽（自選／自訂／多人／邀請碼／節慶主題）
js/12-event-editor.js  賽事編輯器（設定頁匯入賽事用）
js/13-preview.js    賽事分享圖預覽（須排在 12 之前）
life-sw.js          Service Worker（CORE 預快取頁面 + styles.css + 全部 js/*.js + manifest/圖示）
vendor/             Chart.js 本地副本（載入失敗才退回 CDN）
scripts/            開發檢查與產圖腳本（verify.sh 總入口；gen-index.mjs 重產 INDEX；
                    gen-og.py / gen-icons.py / rec-demo.py 產物；見下）
docs/README.md      docs/ 導航（哪份文件什麼時候讀）
docs/INDEX.md       函式／全域變數 → 檔案 索引（自動產生）
docs/EMOJI.md       各 emoji 對應表與使用規範（手動維護）
docs/SVG-ICONS-PLAN.md  把定義型 emoji 換成自繪 SVG 的圖示清單對照
docs/THIRD-PARTY-NOTICES.md  第三方套件授權聲明
docs/guides/        按需閱讀：charts / pwa-icons / layout / release / discoverability
docs/IDEAS.md       功能候選清單＋傳播力方案（草稿，不進版控）
docs/MONETIZATION.md  免費／收費切分草案（決策用，未實作）
```

## 最重要的三條規則

### 1. 這些腳本是「經典 script」，不是 ES module

- 全部共用全域作用域，**載入順序＝原始碼順序，不可調換**。
- 原因：HTML 有大量行內 `onclick="fn(...)"`，`fn` 必須是全域函式；另有 `window.safeRender`。
  改成 module 會讓它們全部失效。

### 2. 新增／搬移程式碼時，注意 `const`/`let` 的執行時序

- 函式宣告會提升，跨檔呼叫沒問題。
- 但 `js/*.js` 是依序執行，**頂層執行語句**（例如 `let currentScores = db.getLatestScores()`、
  檔案尾端的 boot 段）只能使用「本檔或更早檔案」已定義的 `const`/`let`。
- 要新增跨檔依賴時，先跑 `node scripts/check-forward.mjs` 確認沒有前向引用。

### 3. 改動 `js/` 或 `styles.css` 任何檔案，必須同步改 `life-sw.js`

- `CORE` 陣列列出所有要預快取的腳本，新增檔案要加進去。
- **同時把 `CACHE` 版本號往上加**（如 `life-game-v2.1` → `v2.2`），否則使用者會一直吃舊快取。
- **升 `CACHE` 版號時，也要同步把 `life-game.html` 設定頁底部的 `#appVersion` 小字改成同一版號**（如 `CACHE = 'life-game-v2.23'` ↔ `<div id="appVersion">v2.23</div>`），兩邊必須一致。
- `node scripts/check-sw-cache.mjs` 會檢查上面幾件事：漏放 `CORE`、改了 js／styles.css 卻沒升版號、`#appVersion` 與 `CACHE` 不一致都會報錯。

## 改程式碼前的驗證指令

```sh
sh scripts/verify.sh                    # 下面全部檢查的總入口（CI 也用這支）
sh scripts/verify.sh                    # 已包含：語法／defer／行內事件／前向引用／SW 快取／manifest／索引同步
node scripts/bench-data.mjs             # 資料層壓測（改 buildStats／遷移時手動跑，不在 CI）
```

瀏覽器實測（選用，需 Python Playwright）：

```sh
python3 -m http.server 8137 &
python3 scripts/smoke_test.py
```

載入時間對照（改動檔案切分後手動跑，比較上一版與目前工作區）：

```sh
python3 scripts/timing.py              # 預設比較 HEAD~1 vs 工作區
python3 scripts/timing.py --base v2.8  # 指定基準
```

## 寫程式風格

- 沿用現有風格：2 空格縮排、`if(...)` 不加空格、繁體中文註解。
- 註解寫「為什麼」而非「做了什麼」。
- **不要重排、不要重新格式化**既有程式碼；做外科手術式的最小改動。
- 讀檔先定位：用 `grep` 找區段，或查 `docs/INDEX.md`，只讀需要的行範圍。

## 資料與相容性

- 資料 key：`vision` `assessments` `checkins` `goals` `subGoals` `issues` `reminder`
  `habits` `profile` `guideDismissed` `badges`（皆加前綴 `life-game-v2:`）。
- Schema 版本在 `js/02-data.js`（`SCHEMA_VERSION` + `MIGRATIONS`）。改資料結構要加遷移，不直接改舊資料。
- 改 `SCHEMA_VERSION` 會觸發使用者資料遷移，屬於破壞性變更，需先確認。

## 按需閱讀

做以下工作時才需要開對應文件（全部文件導航看 `docs/README.md`）：

- 動圖表 → `docs/guides/charts.md`
- 動 PWA 圖示 → `docs/guides/pwa-icons.md`
- 動分享圖版面 → `docs/guides/layout.md`
- 改 emoji（象限／徽章／挑戰／心情／文案）→ `docs/EMOJI.md`
- 把 emoji 換成 SVG 圖示 → `docs/SVG-ICONS-PLAN.md`
- 改完要發布／推送 → `docs/guides/release.md`
- 做可發現性設定（GitHub Topics、GSC／Bing 提交 sitemap）→ `docs/guides/discoverability.md`
- 想做新功能／傳播 → `docs/IDEAS.md`（候選清單＋ Growth 方案）
