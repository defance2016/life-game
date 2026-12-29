#!/usr/bin/env python3
"""產生社群分享預覽圖 images/screenshots/og-image.png（1200x630）。

為什麼要這張：LINE / Threads / X / Slack 貼連結時只讀 og:image，
沒有它就不會出現卡片預覽，分享出去只剩一行字。

做法：起本機伺服器 → Playwright 開真 App（先灌示範資料）→ 截「雷達圖卡」→
用一張 HTML 版面和標題排版成 1200x630 再截。用真畫面而不是手繪，
是因為別人第一眼要看的就是「打開長怎樣」。

前提（需手動跑，不進 CI）：
  /usr/local/bin/python3（已裝 playwright + chromium）
  /usr/local/bin/python3 scripts/gen-og.py
"""
import base64
import shutil
import subprocess
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'images' / 'screenshots' / 'og-image.png'
PORT = 8144
URL = f'http://localhost:{PORT}/life-game.html'

# 示範資料：讓 OG 圖看起來不是空殼（雷達圖要有形狀、年曆要有格子）
SEED = r"""
(() => {
  const d = n => { const t = new Date(); t.setDate(t.getDate() - n); return t.toISOString().slice(0,10); };
  const subs = { mindLearn:7, mindFocus:6, mindEmotion:7, bodyFitness:6, bodyDiet:7, bodyRecover:5,
                 spiritMeaning:8, spiritValue:7, spiritCalm:6, vocSkill:8, vocOutput:7, vocFinance:6 };
  localStorage.setItem('life-game-v2:profile', JSON.stringify({ name:'小明', birth:'1996-03-14', mission:'每天比昨天好一點' }));
  localStorage.setItem('life-game-v2:assessments', JSON.stringify([{ date:d(0), scores:{mind:7,body:6,spirit:7,voc:7}, subs, ts:Date.now() }]));
  const ck = [];
  for(let i=1;i<40;i++) if(i%3!==0) ck.push({ date:d(i), mood:4, subs:Object.keys(subs).slice((i%5), (i%5)+3), note:'', ts:Date.now() });
  localStorage.setItem('life-game-v2:checkins', JSON.stringify(ck));
  localStorage.setItem('life-game-v2:guideDismissed', 'true');
})();
"""

# OG 版面：左邊標題、右邊真 App 卡片（截圖以 base64 內嵌，不另存檔）
LAYOUT = """<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; font-family:'PingFang TC','Noto Sans TC','Segoe UI',sans-serif; }
body { width:1200px; height:630px; overflow:hidden;
  background:linear-gradient(135deg,#0f766e 0%,#115e59 55%,#0b4f49 100%);
  display:flex; align-items:center; gap:56px; padding:56px 64px; }
.left { color:#fff; flex:1; min-width:0; }
.kicker { display:inline-block; font-size:15px; letter-spacing:.14em; font-weight:700;
  color:#99f6e4; border:1px solid rgba(153,246,228,.45); border-radius:999px; padding:7px 16px; margin-bottom:22px; }
h1 { font-size:56px; line-height:1.15; font-weight:800; letter-spacing:.01em; }
h1 em { font-style:normal; color:#99f6e4; }
.en { margin-top:12px; font-size:22px; font-weight:600; color:#ccf7e8; letter-spacing:.02em; }
.desc { margin-top:22px; font-size:19px; line-height:1.75; color:rgba(255,255,255,.86); }
.tags { margin-top:28px; display:flex; gap:10px; flex-wrap:wrap; }
.tags span { font-size:14px; padding:7px 14px; border-radius:999px;
  background:rgba(255,255,255,.13); color:#e6fffb; }
.shot { flex:0 0 400px; height:520px; border-radius:26px; overflow:hidden;
  box-shadow:0 24px 60px -12px rgba(0,0,0,.5), 0 0 0 1px rgba(255,255,255,.14); background:#fff;
  display:flex; justify-content:center; }
/* 卡片原图偏高（雷達＋熱力圖），用 object-fit 讓它完整入鏡、只裁上下留白 */
.shot img { display:block; width:100%; height:100%; object-fit:cover; object-position:center; }
</style></head><body>
<div class="left">
  <div class="kicker">全目標領航</div>
  <h1>人生<em>升級</em>手冊</h1>
  <div class="en">Level up your life</div>
  <div class="desc">把人生拆成心、身、靈、志業四象限，<br>用雷達、打卡與徽章升級每一格。</div>
  <div class="tags"><span>四象限雷達</span><span>每日打卡</span><span>成就與等級</span><span>離線可用</span><span>資料只留在瀏覽器</span></div>
</div>
<div class="shot"><img src="data:image/png;base64,__CARD__"></div>
</body></html>"""

srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT)], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        # 手機寬度 420：卡片被包在手機欄裡，截出來的元素圖才方正、好放進 OG
        # device_scale_factor 1：OG 圖就輸出真正的 1200x630（2 倍圖會變 2400x1260、檔案大又沒必要）
        ctx = b.new_context(locale='zh-TW', viewport={'width': 420, 'height': 900},
                            device_scale_factor=1)
        page = ctx.new_page()
        page.goto(URL, wait_until='networkidle')
        page.evaluate(SEED)
        page.reload(wait_until='networkidle')
        # 雷達圖那張卡在「今日」分頁：只截到「熱力圖」之前那段（雷達 + 四象限分 +
        # 平衡指數）——熱力圖太長，整張放進 OG 會把雷達擠到看不到。
        page.wait_for_timeout(1200)
        card = page.locator('.card.span-2').first
        card.scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        box = card.bounding_box()
        heat = page.locator('.heat-wrap').first.bounding_box()
        crop_h = int(heat['y'] - box['y']) if heat else int(box['height'])
        # screenshot 的 clip 是視口座標：box 已含捲動偏移，直接可用
        card_png = page.screenshot(clip={'x': box['x'], 'y': box['y'],
                                         'width': box['width'], 'height': crop_h})

        # 版面頁：不用檔案系統，直接 set_content
        layout = ctx.new_page()
        layout.set_viewport_size({'width': 1200, 'height': 630})
        b64 = base64.b64encode(card_png).decode()
        layout.set_content(LAYOUT.replace('__CARD__', b64), wait_until='load')
        layout.wait_for_timeout(200)
        layout.screenshot(path=str(OUT), clip={'x': 0, 'y': 0, 'width': 1200, 'height': 630})
        b.close()
    # 社群 OG 圖 300KB 偏大，預載會慢；有 zopflipng 就無損壓縮（沒裝則靜默略過）
    if shutil.which('zopflipng'):
        before = OUT.stat().st_size
        tmp = OUT.with_suffix('.tmp.png')
        subprocess.run(['zopflipng', '-m', '--lossy_8bit', str(OUT), str(tmp)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if tmp.exists() and tmp.stat().st_size < before:
            tmp.replace(OUT)
        else:
            tmp.unlink(missing_ok=True)
    print(f'  {OUT.relative_to(ROOT)}  1200x630  {OUT.stat().st_size/1024:.0f} KB')
finally:
    srv.terminate()
