#!/usr/bin/env python3
# 赛事编辑器全流程闭环测试：DIM1 维度码 → 强制维度 → 建立赛事 → 主站可见。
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
    # 對應 JS 的 b64Enc：btoa(encodeURIComponent(s))
    # encodeURIComponent 不編碼的字符：A-Za-z0-9-_.!~*'()
    safe = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.!~*'()")
    s = json.dumps(recipe, ensure_ascii=False, separators=(",", ":"))
    enc = "".join(c if c in safe else "".join("%%%02X" % b for b in c.encode("utf-8")) for c in s)
    return "DIM1-" + base64.b64encode(enc.encode("ascii")).decode("ascii")


RECIPE = {
    # 真實格式（09g-dims.js dimsEncode）：短鍵 d/r/q/x
    "d": ["mindLearn"],
    "r": {"mindFocus": "深度聚焦"},
    "q": [{
        "key": "c_q_test", "name": "创造", "icon": "🎨", "color": "#ec4899",
        "subs": [{"key": "c_s_test1", "name": "创作一"}],
    }],
}


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        page = b.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

        # ---- 1. 编辑器页开得了 ----
        page.goto(BASE + "/event-editor.html", wait_until="networkidle")
        time.sleep(0.4)
        has_form = page.evaluate("() => !!(typeof submitCustomChallenge === 'function')")
        check("编辑器页可載入並有核心函式", has_form)

        # ---- 2. 粘 DIM1 码，解析预览出现 ----
        code = dim1_code(RECIPE)
        page.evaluate("() => eventNewDraft()")
        page.fill(".chal-custom-name", "测试赛")
        page.fill("input[placeholder*='DIM1']", code)
        page.dispatch_event("input[placeholder*='DIM1']", "input")
        time.sleep(0.4)
        prev = page.evaluate("() => { const el=document.getElementById('dimPreviewResult'); return el?el.textContent:'' }")
        check("DIM1 码解析出预览文字", bool(prev.strip()), prev.strip())

        # ---- 3. 免费不 encode: 强制维度已写进草稿 ----
        draft_dims = page.evaluate("() => challengeEditorDraft().draft.dims || ''")
        check("DIM1 码已存入草稿 dims 字段", draft_dims.strip() == code, draft_dims[:40])

        # ---- 4. 建立並開戰（不依賴語言：用 onclick 選）----
        page.click("button[onclick='submitCustomChallenge()']")
        time.sleep(0.5)

        # ---- 5. 赛事出现在编辑器的赛事列表里 ----
        listed = page.evaluate("() => challengeCustoms()")
        found = any(c.get("name") == "测试赛" for c in (listed or []))
        check("赛事已建立並寫入 challenges", found, [c.get("name") for c in (listed or [])])
        if found:
            saved = [c for c in listed if c.get("name") == "测试赛"][0]
            check("建立后的赛事保留了 dims 配置", bool(saved.get("dims")), saved.get("dims", "")[:30])
            check("建立后处于进行中（已开战）", bool(page.evaluate(
                "() => (challengeActive()||{}).defKey || ''")), page.evaluate("() => (challengeActive()||{}).defKey || ''"))

        # ---- 6. 主站也能看到这个赛事 ----
        page.goto(BASE + "/life-game.html", wait_until="networkidle")
        time.sleep(0.8)
        main_has = page.evaluate("() => challengeCustoms().some(c => c.name === '测试赛')")
        check("主站能讀到剛建立的赛事", main_has)

        # ---- 7. 强制维度在主站生效：停用的维度改回被过滤、改名/新象限生效 ----
        dims_ok = page.evaluate("""() => {
          const q = QUAD_INDEX['c_q_test'];
          const sub = SUB_INDEX['c_s_test1'];
          const renamed = SUB_INDEX['mindFocus'] && SUB_INDEX['mindFocus'].sub.name;
          const disabled = !SUB_INDEX['mindLearn'];
          return { newQuad: !!q, newSub: !!sub, renamed: renamed, disabled: disabled };
        }""")
        check("主站已套用 DIM1 强制维度（新象限+新子维度）", dims_ok.get("newQuad") and dims_ok.get("newSub"), dims_ok)
        check("主站已套用 DIM1 改名", dims_ok.get("renamed") == "深度聚焦", dims_ok.get("renamed"))
        check("主站已套用 DIM1 停用", dims_ok.get("disabled") is True, dims_ok.get("disabled"))

        # ---- 8. 賽事中止 → 強制維度還原成使用者原本的設定 ----
        before_abort = page.evaluate("() => ({ dims: getDimsSetting(), hasBackup: Object.prototype.hasOwnProperty.call(db.get('profile', {}) || {}, 'dimsBackup') })")
        check("開戰時備份了使用者原本的維度", bool(before_abort.get("hasBackup")), before_abort.get("hasBackup"))
        page.evaluate("() => challengeAbort()")
        time.sleep(0.3)
        restored = page.evaluate("""() => ({
          quad: !!QUAD_INDEX['c_q_test'],
          sub: !!SUB_INDEX['c_s_test1'],
          renamed: SUB_INDEX['mindFocus'] && SUB_INDEX['mindFocus'].sub.name,
          disabled: !SUB_INDEX['mindLearn'],
          backupGone: !('dimsBackup' in (db.get('profile', {}) || {})),
        })""")
        check("中止賽事後還原使用者維度（新象限消失）", restored.get("quad") is False, restored)
        check("中止賽事後還原使用者維度（改名還原）", restored.get("renamed") in ("\u5c08\u6ce8\u529b", "Focus", "\u4e13\u6ce8\u529b"), restored.get("renamed"))
        check("中止賽事後還原使用者維度（停用還原）", restored.get("disabled") is False, restored)
        check("還原後清除備份標記", restored.get("backupGone") is True, restored)

        # ---- 9. CH5 邀請碼要帶走強制維度 ----
        ch_ok = page.evaluate("""(code) => {
          const d = dimsDecode(code) || {};
          const def = { key: 'custom_test_ch', ico: '\ud83c\udfaf', name: '\u6d4b\u8bd5\u8d5b', type: 'countDays', target: 3, days: 7 };
          def.dims = code;
          const packed = challengeCustomPack(def);
          const unpacked = challengeCustomUnpack(packed, 'custom_test_ch');
          const parsed = challengeParseInvite('CH5-custom_test_ch-20260101-20260107-abc.test.0/3.p1.' +
            (typeof btoa === 'function' ? btoa(encodeURIComponent(JSON.stringify(packed))) : ''));
          return { dmOnPack: !!packed.dm, dimsInUnpack: !!(unpacked && unpacked.dims), dmOnInvite: !!(parsed && parsed.customDef && parsed.customDef.dims) };
        }""", code)
        check("CH5 邀請碼攜帶強制維度（pack）", ch_ok.get("dmOnPack") is True, ch_ok)
        check("CH5 解包後恢復強制維度", ch_ok.get("dimsInUnpack") is True, ch_ok)
        check("CH5 邀請解析後自訂定義含 dims", ch_ok.get("dmOnInvite") is True, ch_ok)

        # ---- 9b. 匯入路徑（EV1）：解出來的定義要帶 dims，收藏也保留 ----
        ev_ok = page.evaluate("""(code) => {
          const def = { key: 'ev_from_share', ico: '\ud83c\udfaf', name: '\u532f\u5165\u8d5b', type: 'countDays', target: 5, days: 7 };
          def.dims = code;
          const ev = challengeEventPack(def);
          const back = challengeEventUnpack(ev);
          const parsed = challengeTextToEventDef(ev);
          return { packHasDm: ev.length > 0, unpackDims: !!(back && back.dims), textDefDims: !!(parsed && parsed.dims) };
        }""", code)
        check("EV1 匯入解包帶回強制維度", ev_ok.get("unpackDims") is True, ev_ok)
        check("EV1 文字解析帶回強制維度", ev_ok.get("textDefDims") is True, ev_ok)

        # ---- 9c. 維度設定：賽事強制橫幅 + 匯入沖突檢查 ----
        # 第 8 步已中止賽事，為了測橫幅要再開一場帶強制維度的
        page.evaluate("""(code) => {
          const st = challengeStore();
          st.custom = (st.custom || []).concat([{ key: 'custom_banner', ico: '\ud83c\udfaf', name: '\u6a2a\u5e45\u8cfd', type: 'countDays', target: 3, days: 7, dims: code, xp: 10, tier: 'bronze' }]);
          saveChallengeStore(st);
          challengeStart('custom_banner');
        }""", code)
        time.sleep(0.3)
        banner_ok = page.evaluate("""() => {
          const h = (typeof dimsForcedBannerHtml === 'function') ? dimsForcedBannerHtml() : '';
          return { hasFn: typeof dimsForcedBannerHtml === 'function', shown: h.includes('dim-forced-banner') };
        }""")
        check("賽事強制維度時維度設定頁有提示橫幅", banner_ok.get("hasFn") is True and banner_ok.get("shown") is True, banner_ok)

        conflict_ok = page.evaluate("""() => {
          const bad = { d: [], r: {}, q: [
            { key: 'mind', name: '\u649e\u5167\u5efa', subs: [{ key: 'mindLearn', name: 'x' }] },
            { key: 'c_q_ok', name: 'ok', icon: '\u2b50', color: '#64748b', subs: [{ key: 'c_s_ok', name: 'ok1' }] },
          ] };
          const code = 'DIM1-' + btoa(encodeURIComponent(JSON.stringify(bad)));
          importDimsCode(code);
          return { quads: getDimsSetting().quads.map(q => q.key), kept: !!QUAD_INDEX['c_q_ok'], builtinSafe: QUAD_INDEX['mind'] && QUAD_INDEX['mind'].name !== '\u649e\u5167\u5efa' };
        }""")
        check("匯入維度碼時沖突 key 被丟棄（不蓋內建）", conflict_ok.get("kept") is True and conflict_ok.get("builtinSafe") is True, conflict_ok)

        # ---- 10. 不得有 JS 錯誤 ----
        check("全程無 pageerror / console error", not errs, errs[:3])

        b.close()

    print("\n=== 汇总 ===")
    print("通過 %d / %d" % (len(PASS), len(PASS) + len(FAIL)))
    if FAIL:
        print("失敗: " + ", ".join(FAIL))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
