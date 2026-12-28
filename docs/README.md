# docs/ 導航

> 這裡放**怎麼改／怎麼查**的文件。改程式前先讀 `AGENTS.md`（根目錄），
> 再依下表挑需要的來開，不用整包讀。

## 必讀（改程式前）

| 文件 | 用途 | 什麼時候讀 |
|---|---|---|
| `../AGENTS.md` | 專案性質、三條硬規則、驗證指令 | 開工前 |
| `../PROGRESS.md` | 上個會話做到哪、有沒有未完成 | 新會話開始 |
| `INDEX.md` | 函式／全域變數在哪个檔（自動產生） | 找程式定位時 |

## 按需讀（動到相關東西才開）

| 文件 | 用途 |
|---|---|
| `EMOJI.md` | 各 emoji 對應表與使用規範（象限／徽章／挑戰／心情／文案） |
| `SVG-ICONS-PLAN.md` | 把定義型 emoji 換成自繪 SVG 的對照清單 |
| `guides/charts.md` | 動圖表 |
| `guides/pwa-icons.md` | 動 PWA 圖示（產圖，勿手改） |
| `guides/layout.md` | 動分享圖版面 |
| `guides/release.md` | 發布／推送流程 |
| `guides/discoverability.md` | 可發現性設定（GitHub Topics、GSC／Bing 提交 sitemap） |
| `THIRD-PARTY-NOTICES.md` | 第三方套件授權聲明 |

## 草稿／想法（不是規格書，也不進版控）

| 文件 | 內容 |
|---|---|
| `IDEAS.md` | 功能與 UI 候選清單 + 傳播力方案（Growth G1–G9） |
| `MONETIZATION.md` | 免費／收費切分方案草案（決策用，未實作） |

## 兩個「產生物」不要手改

- `INDEX.md` 的 `<!-- BEGIN AUTO-GEN -->` 區段 → 改完 js 跑 `node scripts/gen-index.mjs`
- `images/` 下的圖示與截圖 → 由 `scripts/gen-*.py`／`rec-demo.py` 產生
