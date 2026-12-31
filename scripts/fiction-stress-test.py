#!/usr/bin/env python3
# 虚构数据压力测试：多套维度模板 + 多个赛事 + 多位虚构参赛者，看各页面表现。
# 需要先起服务：python3 -m http.server 8137
import base64
import json
import sys
import time

from playwright.sync_api import sync_playwright

BASE = "http://localhost:8137"
PASS, FAIL = [], []


def check(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  -> " + str(extra)) if extra else ""))


def dim1_code(recipe):
    safe = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.!~*'()")
    s = json.dumps(recipe, ensure_ascii=False, separators=(",", ":"))
    enc = "".join(c if c in safe else "".join("%%%02X" % b for b in c.encode("utf-8")) for c in s)
    return "DIM1-" + base64.b64encode(enc.encode("ascii")).decode("ascii")


# ---- 三套虚构维度模板（各自一套独立象限/子维度）----
DIM_RECIPES = [
    {
        "name": "科技创作者",
        "d": ["mindEmotion", "bodySleep"],
        "r": {"mindFocus": "编程专注"},
        "q": [{
            "key": "c_q_tech", "name": "技术产出", "icon": "💻", "color": "#0ea5e9",
            "subs": [
                {"key": "c_s_code", "name": "写代码"},
                {"key": "c_s_ship", "name": "发布产品"},
            ],
        }],
    },
    {
        "name": "健康教练",
        "d": ["mindLearn"],
        "r": {"bodyExercise": "训练量"},
        "q": [{
            "key": "c_q_health", "name": "体能", "icon": "🏃", "color": "#16a34a",
            "subs": [
                {"key": "c_s_run", "name": "跑步"},
                {"key": "c_s_diet", "name": "饮食控制"},
                {"key": "c_s_recover", "name": "恢复"},
            ],
        }],
    },
    {
        "name": "艺术表达",
        "d": [],
        "r": {},
        "q": [{
            "key": "c_q_art", "name": "创作", "icon": "🎨", "color": "#ec4899",
            "subs": [
                {"key": "c_s_paint", "name": "绘画"},
                {"key": "c_s_music", "name": "音乐"},
            ],
        }],
    },
]

# ---- 六个虚构参赛者（含分数/进度，模拟真实同场名单）----
PEERS = [
    {"name": "小美", "cur": 8, "goal": 10},
    {"name": "阿强", "cur": 3, "goal": 10},
    {"name": "Lily", "cur": None, "goal": None},
    {"name": "老王", "cur": 10, "goal": 10},
    {"name": "Kai", "cur": 5, "goal": 10},
    {"name": "老张", "cur": 1, "goal": 10},
]

# ---- 三个虚构赛事定义（不同判定类型 + 不同主题）----
EVENTS = [
    {"key": "custom_stress1", "ico": "🎯", "name": "早起灾难赛", "type": "countDays", "target": 7, "days": 30, "xp": 30, "tier": "silver", "theme": "cny"},
    {"key": "custom_stress2", "ico": "💪", "name": "体能冲刺", "type": "quadSubs", "quad": "body", "target": 12, "days": 14, "xp": 20, "tier": "silver"},
    {"key": "custom_stress3", "ico": "🧘", "name": "专注冥想周", "type": "subDays", "subKey": "mindFocus", "target": 5, "days": 7, "xp": 12, "tier": "bronze", "theme": "newyear"},
]


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(locale="zh-TW")
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

        # ---- 1. 依序匯入三套維度模板（模擬用戶切換維度）----
        page.goto(BASE + "/life-game.html", wait_until="networkidle")
        time.sleep(0.6)
        for i, rec in enumerate(DIM_RECIPES):
            code = dim1_code(rec)
            r = page.evaluate("""(code) => {
              importDimsCode(code);
              const d = getDimsSetting();
              return {
                quads: d.quads.map(q => q.key),
                disN: (d.disabled || []).length,
                renN: Object.keys(d.rename || {}).length,
              };
            }""", code)
            check("導入維度模板 %d「%s」不報錯" % (i + 1, rec["name"]),
                  any(q.startswith("c_q_") for q in r["quads"]), r)

        # 最終只應保留最後一套的象限（importDimsCode 以最新為準），在此重設為三套合一
        merged = {
            "d": ["mindEmotion"],
            "r": {"mindFocus": "编程专注"},
            "q": DIM_RECIPES[0]["q"] + DIM_RECIPES[1]["q"] + DIM_RECIPES[2]["q"],
        }
        page.evaluate("""(code) => { importDimsCode(code); }""", dim1_code(merged))
        time.sleep(0.3)
        check("三套維度疊加後象限數量足夠", page.evaluate(
            "() => getDimsSetting().quads.length >= 3"), page.evaluate("() => getDimsSetting().quads.length"))

        # ---- 2. 建立三個虛構賽事 + 推入三位（以上）虛構參賽者 ----
        page.evaluate("""(events) => {
          const st = challengeStore();
          st.custom = (st.custom || []);
          events.forEach(e => {
            if(!st.custom.some(c => c.key === e.key)) st.custom.push(e);
          });
          saveChallengeStore(st);
        }""", EVENTS)
        # 開第一場，推入 6 位虛構參賽者
        page.evaluate("""(peers) => {
          challengeStart('custom_stress1');
          const st = challengeStore();
          st.peers = peers.map(p => Object.assign({ at: today() }, p));
          saveChallengeStore(st);
        }""", PEERS)
        time.sleep(0.4)

        # ---- 3. 今日頁（挑戰賽卡片）渲染：同場名單要出現 6 位 + 自己 ----
        names = page.evaluate("""() => {
          const info = challengePeerRows();
          return { rows: info.rows.map(r => r.name), partyN: info.partyN, selfN: info.rows.filter(r => r.self).length };
        }""")
        check("同場名單含全部 6 位虛構參賽者", len([n for n in names["rows"] if n in ("小美", "阿强", "Lily", "老王", "Kai", "老张")]) == 6, names)
        check("同場名單帶主角自己那一列", names["selfN"] == 1, names)
        check("同場人數計數正確（>=7）", names["partyN"] >= 7, names["partyN"])

        # 渲染挑戰區，確認無崩且顯示了同場卡
        page.evaluate("() => { try { switchTab('today'); } catch(e){} }")
        time.sleep(0.5)
        # switchTab 未必會重繪挑戰區（資料沒變），手動觸發一次，確保真是渲染問題而不是時序問題
        page.evaluate("""() => {
          try { renderChallenge(); } catch(e) {}
        }""")
        time.sleep(0.3)
        peer_dom = page.evaluate("""() => {
          const box = document.getElementById('challengeBox');
          if(!box) return { box: false };
          const peers = box.querySelectorAll('.chal-peer');
          return { box: true, peers: peers.length, html: box.innerHTML.includes('小美') };
        }""")
        check("今日頁實際 DOM 出現同場好友卡", peer_dom.get("peers", 0) >= 6, peer_dom)

        # ---- 4. 所有自訂賽事在清單裏都查得到（def 解析正常）----
        defs = page.evaluate("""(keys) => keys.map(k => { const d = challengeDef(k); return d ? { k, name: d.name, t: d.type } : null; })""",
                             [e["key"] for e in EVENTS])
        check("三個虛構賽事 challengeDef 都解析得出", all(defs), defs)

        # ---- 5. 逐一切換開戰三個賽事，確認 challengeProgress 都能算（不炸）----
        for e in EVENTS:
            r = page.evaluate("""(key) => {
              try {
                challengeAbort();
              } catch(_){}
              try {
                const st = challengeStore(); st.active = null; saveChallengeStore(st);
                const ok = challengeStart(key);
                const a = challengeActive();
                const def = challengeDef(key);
                const pr = a && def ? challengeProgress(def, a.startDate, a.endDate || today(), db.exportAll()) : null;
                return { ok, cur: pr && pr.cur, goal: pr && pr.goal };
              } catch(err) { return { err: String(err) }; }
            }""", e["key"])
            check("賽事「%s」(%s) 可開戰且進度可算" % (e["name"], e["type"]),
                  r.get("ok") is True and isinstance(r.get("cur"), (int, float)), r)

        # ---- 6. 維度設定頁在三套象限下也要能渲染 ----
        page.evaluate("() => { try { switchTab('settings'); } catch(e){} }")
        time.sleep(0.5)
        dims_page_ok = page.evaluate("""() => { try { renderDimsSettings(); return true; } catch(e) { return String(e); } }""")
        check("維度設定頁在三套自訂象限下渲染不報錯", dims_page_ok is True, dims_page_ok)

        # ---- 7. 分享圖在三套維度下真的畫得出（走 opts.def 預覽分支拿 dataUrl）----
        share_ok = page.evaluate("""() => {
          try {
            const def = challengeDef('custom_stress3');
            if(!def) return { err: 'def missing' };
            const url = challengeShareImage({ def: def, startDate: today(), endDate: '', preview: {} });
            return { has: !!url, len: url ? url.length : 0, isPng: url ? url.slice(0, 22).startsWith('data:image/png') : false };
          } catch(e) { return { err: String(e) }; }
        }""")
        check("列表分享圖（opts.def）三套維度下畫得出 dataURL", bool(share_ok.get("has")) and share_ok.get("isPng") is True, share_ok)

        # 進度分享圖（走 challengeShareImage 的 active 分支，會開分享彈層）
        prog_share = page.evaluate("""() => {
          try {
            if(typeof shareChallengeProgress !== 'function') return { skipped: true };
            shareChallengeProgress();
            return { called: true };
          } catch(e) { return { err: String(e) }; }
        }""")
        check("進度分享圖（challengeShareProgress）不報錯", not prog_share.get("err"), prog_share)

        # ---- 8. 回歸：舊 peers 残留不能帶进新开的赛季 ----
        page.evaluate("""() => {
          challengeAbort();
          const st = challengeStore();
          st.peers = [{ name: '小明', cur: 1, goal: 3, at: today() }, { name: '小红', cur: 2, goal: 3, at: today() }];
          saveChallengeStore(st);
        }""")
        time.sleep(0.2)
        page.evaluate("() => { try { joinSeasonChallenge(); } catch(e){} }")
        time.sleep(0.3)
        season_peers = page.evaluate("() => challengePeerRows()")
        strangers = [r["name"] for r in season_peers["rows"] if r["name"] in ("小明", "小红")]
        check("加入賽季後不帶入上一場殘留的 peers", not strangers, season_peers)
        check("加入賽季後同場只有自己", len(season_peers["rows"]) == 1, season_peers)

        # ---- 9. 全程無 JS 錯誤 ----
        check("全程無 pageerror / console error", not errs, errs[:3])

        b.close()

    print("\n=== 彙總 ===")
    print("通過 %d / %d" % (len(PASS), len(PASS) + len(FAIL)))
    if FAIL:
        print("失敗: " + ", ".join(FAIL))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
