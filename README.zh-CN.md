# 人生升级手册 · Life Upgrade Handbook

[![Live Demo](https://img.shields.io/badge/▶_在线体验-GitHub_Pages-0f766e?style=for-the-badge)](https://defance2016.github.io/life-game/life-game.html)
[![PWA](https://img.shields.io/badge/PWA-可安装_·_离线可用-0f766e?style=flat-square)](#-安装到手机)
[![Zero Build](https://img.shields.io/badge/build-无_·_纯前端_·_零依赖-2dd4bf?style=flat-square)](#-项目结构)
[![License: MIT](https://img.shields.io/badge/License-MIT-0f766e?style=flat-square)](LICENSE)

> **在线直接用 → [defance2016.github.io/life-game](https://defance2016.github.io/life-game/)**（手机可「加到主画面」，安装后离线可用）
>
> 有问题或想交流 → [Discussions](https://github.com/defance2016/life-game/discussions) · [Issues](https://github.com/defance2016/life-game/issues)

<p align="center">
  🌐 <a href="README.md">繁體中文</a> · <b>简体中文</b> · <a href="README.en.md">English</a>
</p>

> 用四象限雷达把「自我提升」变成一场可量化、可迭代的游戏。
> 四象限概念灵感来自 **Dan Koe 的 HUMAN 3.0**（本项目为独立实现，非其官方产品）。
>
> **当前版本：v2.100**（稳定版 v1 已标记 git tag `v1.0-stable`）

这是一个**纯前端、无 build、零依赖**的网页应用：数据全部存在你的浏览器（LocalStorage）里，
无需注册、不上传、可离线使用，也能「加到主画面」当手机 App 用。

---

## 🆚 为什么值得用

| | 人生升级手册 | 一般习惯／目标 App |
|---|---|---|
| 数据在哪 | **只在你自己浏览器里**，不上传、不要账号 | 上云、要注册，数据在别人服务器 |
| 能不能离线 | **加到主画面后完全离线可用**（Service Worker 预缓存全部） | 多数要联网 |
| 要不要安装 | **免安装**，一个网址即用 | 要下载 App |
| 要不要付费 | **软件完全免费、开源 MIT**，可自己架站（现成模板与客制服务另售，不影响自行使用） | 订阅制，进阶功能锁在付费墙 |
| 代码多复杂 | **零 build、零依赖**，一万多行纯前端，看得懂、改得动 | 黑盒 |
| 换手机／备份 | 一键导出 JSON，自己带着走 | 绑账号，或导出受限 |
| 能分享吗 | **一键生成分享图卡（含 QR）**，朋友扫码就能打开 | 分享通常只是一个链接 |

> 隐私是设计前提，不是事后补救：全站不发任何网络请求（Chart.js 也内置在本机），
> 你打的分数、写的日记，从头到尾只写进浏览器的 LocalStorage。

---

## 📸 截图

<p align="center">
  <a href="https://defance2016.github.io/life-game/life-game.html"><img src="images/screenshots/og-image.png" width="720" alt="人生升级手册：四象限雷达、每日打卡、成就与等级"></a>
</p>

<p align="center">
  <img src="images/screenshots/demo.gif" width="300" alt="操作演示：今日页、计时器、复盘、记录">
</p>

<p align="center">
  <img src="images/screenshots/today-mobile.png" width="240" alt="今日页：Header、今日聚焦、生命平衡环、专注计时器">
  <img src="images/screenshots/review-mobile.png" width="240" alt="复盘页：雷达图与 12 子维度热力图">
  <img src="images/screenshots/calendar-mobile.png" width="240" alt="打卡年历：整年 Heatmap，深浅依当天内容丰富度">
</p>

<p align="center">
  <img src="images/screenshots/today-desktop.png" width="720" alt="桌面版今日页">
</p>

---

## 📚 目录

- [📸 截图](#-截图)
- [✨ 功能总览](#-功能总览)
- [🧠 四象限的维度结构](#-四象限的维度结构)
- [🎁 免费试用：一套现成维度模板](#-免费试用一套现成维度模板)
- [🚀 开始使用](#-开始使用)
- [📱 安装到手机](#-安装到手机)
- [📁 项目结构](#-项目结构)
- [💾 数据存储](#-数据存储)
- [🛠 开发指南](#-开发指南)
- [🧪 隐私](#-隐私)
- [📝 授权](#-授权)

---

## 📱 安装到手机

| 平台 | 方式 |
|---|---|
| **iPhone / iPad** | Safari 打开 → 分享 → 「加入主画面」 |
| **Android** | Chrome / Edge 打开 → 地址栏或菜单「安装应用」 |
| **桌面** | 设置页点「加到主画面 / 安装 App」按钮 |

安装后可**离线使用**（Service Worker 预缓存全部页面与脚本）。

---

## ✨ 功能总览

完整逐项说明见繁体中文版的 [README.md](README.md)（内容一致）。概要：

- **四象限雷达**（心 / 身 / 灵 / 志业）＋ **12 个子维度**评分
- **每日打卡**：心情（5 级）、子维度行动标签、习惯清单、一句话日记、连续打卡天数
- **日记**：按心情／标签／象限筛选、关键词搜索、分页
- **习惯**：策略库（12 个精选习惯）、习惯 ROI、自动评分引擎
- **挑战赛**：常驻赛季（每周主题）＋自选挑战、多人同场（邀请码）、节庆主题、青铜／白银／黄金难度
- **洞察**：每周复盘、月度回顾、年度回顾、成就时刻、心情相关性、跨象限联动
- **分享**：一键生成 PNG 图卡（含 QR）、原生分享、可复制文字摘要
- **成长游戏化**：等级、XP、50 枚徽章、里程碑、四象限等级
- **PWA**：可安装、离线、双语（繁體中文 / English）、深色模式、JSON 导出／导入＋自动备份

---

## 🧠 四象限的维度结构

框架把人生拆成 4 个象限，每个象限再细分 3 个子维度（共 12 个）：

| 象限 | 子维度 |
|---|---|
| 🧠 **心 Mind**（#3b82f6） | 认知 / 学习、专注力、情绪调节 |
| 💪 **身 Body**（#22c55e） | 体适能、饮食 / 睡眠、恢复 / 状态 |
| 🙏 **灵 Spirit**（#a855f7） | 意义感、价值观一致、内在平静 |
| 💼 **志业 Vocation**（#f97316） | 专业技能、价值 / 产出、财务健康 |

> **象限分 = 该象限 3 个子维度的平均（四舍五入）**，雷达图、趋势、洞察都以它为准。

---

## 🎁 免费试用：一套现成维度模板

不想从零调维度，可以直接导入这套样例（**DIM1 分享码**，贴上即用）：

`DIM1-JTdCJTIyZCUyMiUzQSU1QiUyMm1pbmRMZWFybiUyMiUyQyUyMm1pbmRGb2N1cyUyMiUyQyUyMm1pbmRFbW90aW9uJTIyJTVEJTJDJTIyciUyMiUzQSU3QiU3RCUyQyUyMnElMjIlM0ElNUIlN0IlMjJrZXklMjIlM0ElMjJjX3FfcmVhZGluZyUyMiUyQyUyMm5hbWUlMjIlM0ElMjIlRTYlQjclQjElRTUlQkElQTYlRTglQkUlOTMlRTUlODUlQTUlMjIlMkMlMjJpY29uJTIyJTNBJTIyJUYwJTlGJUE3JUEwJTIyJTJDJTIyY29sb3IlMjIlM0ElMjIlMjMzYjgyZjYlMjIlMkMlMjJzdWJzJTIyJTNBJTVCJTdCJTIya2V5JTIyJTNBJTIycmVhZF9kZWVwJTIyJTJDJTIybmFtZSUyMiUzQSUyMiVFNiVCNyVCMSVFNSVCQSVBNiVFOSU5OCU4NSVFOCVBRiVCQiUyMiU3RCUyQyU3QiUyMmtleSUyMiUzQSUyMnJlYWRfbm90ZSUyMiUyQyUyMm5hbWUlMjIlM0ElMjIlRTclQkIlOTMlRTYlOUUlODQlRTUlOEMlOTYlRTclQUMlOTQlRTglQUUlQjAlMjIlN0QlMkMlN0IlMjJrZXklMjIlM0ElMjJyZWFkX3RoaW5rJTIyJTJDJTIybmFtZSUyMiUzQSUyMiVFNyVCMyVCQiVFNyVCQiU5RiVFNiU4MCVBNyVFNiU4MCU5RCVFOCU4MCU4MyUyMiU3RCU1RCU3RCU1RCU3RA==`

1. 打开 App，在「今日」分页找到 **我的资料** 卡片，点右上「展开 ▾」。
2. 往下找到 **维度设定** 区块，把上面这串码贴进「贴上 DIM1- 分享码」的输入框 → 点「导入」。
3. 刷新页面即生效（会多出「深度输入」象限与三个子维度）。

---

## 🚀 开始使用

### 方法零：直接在线体验（最快）

打开 [https://defance2016.github.io/life-game/life-game.html](https://defance2016.github.io/life-game/life-game.html)，手机可直接「加到主画面」。

### 方法一：直接用本机 http server 打开（推荐）

LocalStorage 与 Service Worker 需要 `http(s)://`，**用 `file://` 直接双击打开会失效**。

```bash
# 在此文件夹内
python3 -m http.server 8000
# 然后打开 http://localhost:8000/life-game.html
```

（或用 `npx serve`、VS Code 的 Live Server 等任何静态服务器。）

### 方法二：部署到 GitHub Pages

1. 把整个文件夹推上 GitHub repo。
2. 到 repo 的 **Settings → Pages**，选 `main` 分支 / 根目录（`/`）保存。
3. 几分钟后打开 `https://<你的账号>.github.io/<repo>/life-game.html`。
   - GitHub Pages 自带 HTTPS，PWA（加到主画面）与离线缓存就能正常工作。

---

## 📁 项目结构

```
2026Ren/
├── life-game.html   # 页面骨架（HTML），以 defer 依序载入 js/*.js
├── styles.css       # 全部样式（从 html 抽出，改它一样要升 CACHE）
├── manifest.json    # PWA manifest（安装名称、图标、standalone 模式）
├── life-sw.js       # Service Worker（离线缓存）
├── js/              # 经典 script，共用全局作用域，载入顺序不可调换
├── vendor/          # Chart.js 本地副本
├── scripts/         # 开发检查与产图脚本（sh scripts/verify.sh）
└── docs/            # 开发文档（本地保留，不纳版控）
```

详细逐档说明见繁体中文版 [README.md](README.md)。

---

## 💾 数据存储

所有数据都存在浏览器 LocalStorage，前缀 `life-game-v2:`（`vision` `assessments` `checkins`
`goals` `subGoals` `issues` `reminder` `habits` `profile` `guideDismissed` `badges`）。
不会上传到任何服务器。设置页可导出／导入 JSON 备份或搬移数据。

---

## 🛠 开发指南

```sh
sh scripts/verify.sh          # 语法／defer／行内事件／前向引用／SW 缓存／manifest／索引
node scripts/gen-index.mjs    # 改动全局函数后重产 docs/INDEX.md
```

改 `js/` 或 `styles.css` 后，必须同步升 `life-sw.js` 的 `CACHE` 与 `life-game.html` 的 `#appVersion`。

---

## 🧪 隐私

- 无账号、无分析、运行时无任何第三方请求。
- 你的分数、日记与习惯永远不会离开你的浏览器。

---

## 📝 授权

MIT — 见 [LICENSE](LICENSE)。第三方授权声明见 `docs/THIRD-PARTY-NOTICES.md`。
