# 可發現性設定指南（GitHub Topics / 搜索引擎提交）

> 這是「全面傳播」的外部平台設定清單。程式碼面的 `robots.txt`、`sitemap.xml`、
> `llms.txt`、`index.html` 落地頁完成後，還需要在各平台手動填設定，才會真的被搜到。
> 這些都要到各平台的網頁操作（需登入），代理無法代做。

網站根：`https://defance2016.github.io/life-game/`
原始碼：`https://github.com/defance2016/life-game`

---

## 1. GitHub 倉庫 About 與 Topics

到 <https://github.com/defance2016/life-game> → 右側 About 齒輪：

- **Description**（英文，約 120 字內，會出現在搜尋結果）：
  `Self-improvement PWA — four-quadrant radar, daily check-in, habits & challenges. Zero build, privacy-first, offline, data stays in your browser.`
- **Website**：`https://defance2016.github.io/life-game/`
- **Topics**（用空格分隔，逐個加）：
  `pwa` `self-improvement` `gamification` `privacy` `offline-first` `local-first`
  `habit-tracker` `journal` `vanilla-js` `zero-dependency` `life-game` `productivity`
- 勾 **Discussions**（README 已連到 Discussions）。

> Topics 是 GitHub 站內搜尋的主要訊號，漏了就搜不到。

---

## 2. Google Search Console（GSC）提交 sitemap

1. 到 <https://search.google.com/search-console> → **新增資源** → 選「網址前綴」，
   輸入 `https://defance2016.github.io/life-game/`。
2. **驗證擁有權**（GitHub Pages 不能上傳 HTML 檔驗證；建議用「HTML 標記」方式）：
   - GSC 會給一段 `<meta name="google-site-verification" content="...">`。
   - 把它加進 `index.html` 的 `<head>`（放在 `<title>` 前後皆可），提交後回 GSC 點「驗證」。
   - 同日後 `life-game.html` 不必加（驗證只需站上其中一頁）。
3. 驗證成功後 → 左側「Sitemaps」→ 輸入 `sitemap.xml`（會自動接成 `https://defance2016.github.io/life-game/sitemap.xml`）→ **提交**。
4. 等幾小時到一天，看「網頁」索引狀態是否出現兩個 URL。

> 一時不方便改 `index.html` 的話，也可用「DNS 驗證」——但 GitHub Pages 沒有自訂域名，
> 只能用 HTML 標記或「Google Analytics」方式；改 `index.html` 是最省事的。
> 注意：改 `index.html` 後要升 `CACHE`（index 也在 `CORE` 預快取）。

---

## 3. Bing Webmaster Tools 提交 sitemap

1. 到 <https://www.bing.com/webmasters>，用同一個 Google 帳號登入。
2. **Import from Google Search Console**（最快）——直接帶入上面驗證好的站點。
   或手動「新增網站」：`https://defance2016.github.io/life-game/`。
3. 左側「Sitemaps」→ 提交 `https://defance2016.github.io/life-game/sitemap.xml`。
4. 等索引。Bing 常比 Google 早收錄，且 Bing 的資料也餵給 ChatGPT 搜尋、Copilot 等。

---

## 4.（可選）其他 AI／搜尋平台

- **Perplexity / ChatGPT 等 AI 搜尋**：主要吃 Bing / Google 索引 + `llms.txt`。
  `llms.txt` 已放站根，無需額外提交；確保站上線後能從
  `https://defance2016.github.io/life-game/llms.txt` 直接開到。
- **DuckDuckGo / 百度**：可透過上方 Bing / GSC 間接收錄，不需單獨提交。
- **Product Hunt / Hacker News / Reddit**：需要英文 README（`README.en.md` 已備）
  與演示素材；屬啟動推廣，不是設定。

---

## 檢查清單

- [ ] GitHub About description + website + topics + Discussions
- [ ] GSC：加 `google-site-verification` meta → 驗證 → 提交 sitemap
- [ ] Bing Webmaster：import GSC 或手動加站 → 提交 sitemap
- [ ] 確認 `robots.txt` / `sitemap.xml` / `llms.txt` 上線後可直接打開
