# Life Upgrade Handbook

[![Live Demo](https://img.shields.io/badge/▶_Live_Demo-GitHub_Pages-0f766e?style=for-the-badge)](https://defance2016.github.io/life-game/life-game.html)
[![PWA](https://img.shields.io/badge/PWA-installable_·_offline-0f766e?style=flat-square)](#install-on-phone)
[![Zero Build](https://img.shields.io/badge/build-none_·_vanilla_·_zero_dependency-2dd4bf?style=flat-square)](#project-structure)
[![License: MIT](https://img.shields.io/badge/License-MIT-0f766e?style=flat-square)](LICENSE)

> **Try it now → [defance2016.github.io/life-game](https://defance2016.github.io/life-game/)** (add to home screen on mobile; works offline after install)

<p align="center">
  🌐 <a href="README.md">繁體中文</a> · <a href="README.zh-CN.md">简体中文</a> · <b>English</b>
</p>

> Turn self-improvement into a quantified, iterative game with a four-quadrant radar chart.
> The four-quadrant concept is inspired by **Dan Koe's HUMAN 3.0** (this is an independent implementation, not an official product).
>
> **Current version: v2.101** (stable v1 is tagged `v1.0-stable`)

A **pure front-end, zero-build, zero-dependency** web app: all your data stays in your
browser (LocalStorage). No sign-up, no upload, works offline, and can be installed to your
home screen as a mobile app.

---

## 🆚 Why use it

| | Life Upgrade Handbook | Typical habit / goal app |
|---|---|---|
| Where data lives | **Only in your own browser**, no upload, no account | Cloud + sign-up, data on someone else's server |
| Offline | **Fully offline after adding to home screen** (Service Worker pre-caches everything) | Most need a network |
| Install | **No install**, one URL and you're in | Download an app |
| Cost | **Software is free, open-source MIT**, self-hostable (ready-made templates & custom services are sold separately; the free tool always works on its own) | Subscription, paywalled features |
| Complexity | **Zero build, zero dependency**, ~10k lines of readable vanilla JS | Black box |
| Backup | One-click JSON export, take it with you | Account-locked or limited export |
| Shareable | **One-click share image (with QR)**, friends scan to open | Usually just a link |

> Privacy is a design premise, not an afterthought: the site makes no network requests
> (even Chart.js is bundled locally). The scores you enter and the diary you write only
> ever get written to LocalStorage.

---

## 📸 Screenshots

<p align="center">
  <a href="https://defance2016.github.io/life-game/life-game.html"><img src="images/screenshots/og-image.png" width="720" alt="Life Upgrade Handbook: radar, daily check-in, achievements"></a>
</p>

<p align="center">
  <img src="images/screenshots/demo.gif" width="300" alt="Demo: today page, timer, review, log">
</p>

---

## ✨ Features

- **Four-quadrant radar** (Heart / Body / Spirit / Vocation) and **12 sub-dimensions** scoring.
- **Daily check-in**: mood (5 levels), sub-dimension action tags, habits, one-line diary, streak counter.
- **Journal**: browse all check-ins, filter by mood/tag/quadrant, keyword search, paging.
- **Habits**: strategy library (12 curated habits), ROI view, auto-scoring engine.
- **Challenges**: seasonal events (weekly theme) plus custom challenges, multiplayer with invite codes, holiday themes, bronze/silver/gold difficulty.
- **Insights**: weekly review, monthly review, yearly review, achievement moments, mood correlation, cross-quadrant combos.
- **Share**: one-click PNG card with QR code, native share sheet, copyable summary text.
- **Progress game**: levels, XP, 50 badges, milestones, four quadrant levels.
- **PWA**: installable, offline, bilingual (Traditional Chinese / English), dark mode, JSON export/import + auto backup.

---

## 📱 Install on phone

| Platform | How |
|---|---|
| **iPhone / iPad** | Open in Safari → Share → "Add to Home Screen" |
| **Android** | Open in Chrome / Edge → menu → "Install app" |
| **Desktop** | Settings page → "Add to Home Screen / Install App" button |

After installing it **works offline** (the Service Worker pre-caches all pages and scripts).

---

## 🎁 Free sample: a ready-made dimension template

If you don't want to tune dimensions from scratch, import this sample with a **DIM1 share code**:

`DIM1-JTdCJTIyZCUyMiUzQSU1QiUyMm1pbmRMZWFybiUyMiUyQyUyMm1pbmRGb2N1cyUyMiUyQyUyMm1pbmRFbW90aW9uJTIyJTVEJTJDJTIyciUyMiUzQSU3QiU3RCUyQyUyMnElMjIlM0ElNUIlN0IlMjJrZXklMjIlM0ElMjJjX3FfcmVhZGluZyUyMiUyQyUyMm5hbWUlMjIlM0ElMjIlRTYlQjclQjElRTUlQkElQTYlRTglQkUlOTMlRTUlODUlQTUlMjIlMkMlMjJpY29uJTIyJTNBJTIyJUYwJTlGJUE3JUEwJTIyJTJDJTIyY29sb3IlMjIlM0ElMjIlMjMzYjgyZjYlMjIlMkMlMjJzdWJzJTIyJTNBJTVCJTdCJTIya2V5JTIyJTNBJTIycmVhZF9kZWVwJTIyJTJDJTIybmFtZSUyMiUzQSUyMiVFNiVCNyVCMSVFNSVCQSVBNiVFOSU5OCU4NSVFOCVBRiVCQiUyMiU3RCUyQyU3QiUyMmtleSUyMiUzQSUyMnJlYWRfbm90ZSUyMiUyQyUyMm5hbWUlMjIlM0ElMjIlRTclQkIlOTMlRTYlOUUlODQlRTUlOEMlOTYlRTclQUMlOTQlRTglQUUlQjAlMjIlN0QlMkMlN0IlMjJrZXklMjIlM0ElMjJyZWFkX3RoaW5rJTIyJTJDJTIybmFtZSUyMiUzQSUyMiVFNyVCMyVCQiVFNyVCQiU5RiVFNiU4MCVBNyVFNiU4MCU5RCVFOCU4MCU4MyUyMiU3RCU1RCU3RCU1RCU3RA==`

1. Open the app. On the **Today** tab, find the **My Profile** card and click **Expand ▾**.
2. Scroll down to **Dimension settings**, paste the code into the *Paste DIM1- share code* box → click **Import**.
3. Refresh the page — the new quadrant and sub-dimensions appear.

---

## 🚀 Getting started

### Option 1: Just open it

Open [defance2016.github.io/life-game](https://defance2016.github.io/life-game/) in any modern browser.

### Option 2: Run locally

No build step, no npm. Any static server works:

```sh
python3 -m http.server 8137
# then open http://localhost:8137/life-game.html
```

---

## 📁 Project structure

See the Chinese [README.md](README.md) for the full annotated tree. In short:

- `life-game.html` — page shell, loads `js/*.js` in order via `defer`
- `styles.css` — all styles
- `js/` — 25 classic scripts sharing one global scope (order matters)
- `life-sw.js` — Service Worker (offline caching)
- `manifest.json` — PWA manifest
- `scripts/` — dev checks and asset generators (`sh scripts/verify.sh`)

---

## 💾 Data storage

All data is stored in browser LocalStorage under the prefix `life-game-v2:`. Nothing is sent
to any server. Use Settings → export/import JSON to back up or move data.

---

## 🧪 Privacy

- No accounts, no analytics, no third-party requests at runtime.
- Your scores, diary, and habits never leave your browser.

---

## 📝 License

MIT — see [LICENSE](LICENSE). Third-party notices in `docs/THIRD-PARTY-NOTICES.md`.
