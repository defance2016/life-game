#!/usr/bin/env python3
"""重錄 README 的 demo.gif（手機尺寸操作示範）。

為什麼要這支：demo.gif 原本是手動截的、內容停在 v2.26（沒有挑戰賽、沒有 QR 分享）。
改版後要能一鍵重錄：
    /usr/local/bin/python3 scripts/rec-demo.py
流程：起本機伺服器 → Playwright 開真 App（先灌示範資料）→ 依序操作並截 PNG 序列 →
      ffmpeg 合成 palette 最佳化的 GIF（images/screenshots/demo.gif）。

前提：/usr/local/bin/python3 有 playwright + chromium、且有 ffmpeg（brew install ffmpeg）。
不進 CI（需要瀏覽器與 ffmpeg，且是產圖工具不是測試）。
"""
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'images' / 'screenshots' / 'demo.gif'
PORT = 8145
URL = f'http://localhost:{PORT}/life-game.html'

# 示範資料：讓畫面有內容（雷達有形狀、年曆有格子、徽章有解鎖）
SEED = r"""
(() => {
  const d = n => { const t = new Date(); t.setDate(t.getDate() - n); return t.toISOString().slice(0,10); };
  const subs = { mindLearn:7, mindFocus:6, mindEmotion:7, bodyFitness:6, bodyDiet:7, bodyRecover:5,
                 spiritMeaning:8, spiritValue:7, spiritCalm:6, vocSkill:8, vocOutput:7, vocFinance:6 };
  localStorage.setItem('life-game-v2:profile', JSON.stringify({ name:'Alex', birth:'1996-03-14', mission:'每天比昨天好一點' }));
  localStorage.setItem('life-game-v2:assessments', JSON.stringify([{ date:d(0), scores:{mind:7,body:6,spirit:7,voc:7}, subs, ts:Date.now() }]));
  const ck = [];
  for(let i=1;i<40;i++) if(i%3!==0) ck.push({ date:d(i), mood:4, subs:Object.keys(subs).slice((i%5), (i%5)+3), note:'', ts:Date.now() });
  localStorage.setItem('life-game-v2:checkins', JSON.stringify(ck));
  localStorage.setItem('life-game-v2:guideDismissed', 'true');
})();
"""

# 每一步：(說明, 要執行的 JS)。截圖在每步之後。
# 節奏：約 12 秒、~90 幀，控制檔案在 1MB 上下。
# 非 collapse 的區塊（生命平衡環、計時器、挑戰賽、年曆）直接卷到它，不要用 gotoSec，
# 避免被加上沒意義的 .open class。
def _scroll(id):
    return ("(()=>{const e=document.getElementById('%s');if(!e)return;"
            "e.scrollIntoView({block:'start'});window.scrollBy(0,-70);})()" % id)

STEPS = [
    ('今日頁頂部', "window.scrollTo(0, 0)"),
    ('今日聚焦', "gotoSec('focusBox')"),
    ('生命平衡環', _scroll('ringsBox')),
    ('專注計時器', _scroll('timerBox')),
    ('挑戰賽', _scroll('challengeBox')),
    ('雷達與熱力圖', "document.querySelector('.radar-wrap').scrollIntoView({block:'start'});window.scrollBy(0,-90)"),
    ('打卡', "gotoSec('checkin')"),
    ('打卡年曆', _scroll('calBox')),
    ('切到複盤', "switchTab('review', true); window.scrollTo(0,0)"),
    ('四象限評分', "gotoSec('rate')"),
    ('切到記錄', "switchTab('log', true); window.scrollTo(0,0)"),
    ('成就與等級', "gotoSec('badges')"),
    ('回今日', "switchTab('today', true); window.scrollTo(0,0)"),
]


def main():
    if not shutil.which('ffmpeg'):
        raise SystemExit('需要 ffmpeg：brew install ffmpeg')

    tmp = Path(tempfile.mkdtemp(prefix='demo-frames-'))
    srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT)], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1)
        with sync_playwright() as p:
            b = p.chromium.launch(headless=True)
            ctx = b.new_context(locale='zh-TW', viewport={'width': 390, 'height': 844},
                                device_scale_factor=1)
            page = ctx.new_page()
            page.goto(URL, wait_until='networkidle')
            page.evaluate(SEED)
            page.reload(wait_until='networkidle')
            page.wait_for_timeout(900)

            n = 0
            # 先靜止 3 幀
            for _ in range(3):
                page.screenshot(path=str(tmp / f'f{n:04d}.png'))
                n += 1
            for label, js in STEPS:
                try:
                    page.evaluate(js)
                except Exception as e:
                    print(f'  略過 {label}: {e}')
                    continue
                page.wait_for_timeout(700)
                for _ in range(3):
                    page.screenshot(path=str(tmp / f'f{n:04d}.png'))
                    n += 1
            b.close()

        # 用 palette 最佳化合成 GIF（小而順）
        vf = ('fps=6,scale=260:-1:flags=lanczos,split[a][b];'
              '[a]palettegen=max_colors=96:stats_mode=diff[p];'
              '[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle')
        cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '6',
               '-i', str(tmp / 'f%04d.png'), '-vf', vf, '-loop', '0', str(OUT)]
        subprocess.run(cmd, check=True)
        print(f'  {OUT.relative_to(ROOT)}  {OUT.stat().st_size/1024:.0f} KB  ({n} 幀)')
    finally:
        srv.terminate()
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
