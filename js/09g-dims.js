/* 09g-dims — 個人化維度設定（停用 / 改名 / 新增子維度與象限 / DIM1 分享碼）
 * 依賴 03-model 的 rebuildDimIndex / QUADRANTS / SUB_INDEX；
 * 設定存在 profile.dims（隨 profile 一起存）。 */

// profile.dims 正規化：回傳 { disabled:[], rename:{}, quads:[] }（缺欄位補齊）
function getDimsSetting(){
  const p = (typeof getProfile === 'function' ? getProfile() : db.get('profile', {}));
  const d = (p && p.dims && typeof p.dims === 'object') ? p.dims : {};
  const out = {
    disabled: Array.isArray(d.disabled) ? d.disabled : [],
    rename: (d.rename && typeof d.rename === 'object') ? d.rename : {},
    quads: Array.isArray(d.quads) ? d.quads : [],
  };
  if(Array.isArray(d.extraSubs) && d.extraSubs.length) out.extraSubs = d.extraSubs;
  return out;
}
function saveDimsSetting(dims){
  const p = (typeof getProfile === 'function' ? getProfile() : db.get('profile', {}));
  p.dims = dims;
  db.set('profile', p);
}

// 套用個人化設定：重建索引 → 刷新當下狀態與畫面
function applyDimsSetting(){
  rebuildDimIndex(getDimsSetting());
  // 重建後 currentSubs 可能缺新 key / 多停用 key 的值 → 用預設補齊並重算象限分
  try { currentSubs = db.getLatestSubs(); } catch(_){ }
  try { currentScores = quadrantScores(currentSubs); } catch(_){ }
  try { renderDimsSettings(); } catch(_){ }
  try { renderScoreCards(); } catch(_){ }
  try { renderEventEditor(); } catch(_){ } // 刷新賽事編輯器（如果存在）
  try { renderQuadrants(); renderRadar(); renderHeatmap(); renderTagGroups(); renderBalanceRings(); renderInsight(); } catch(_){ }
  try { renderHabitList(); renderHabits(); renderIssueQuads(); } catch(_){ }
}

function dimsKey(kind){
  // 自訂 key：前綴 + 時間戳的 36 進制後 5 位，夠短也不會與內建 key 撞
  const ts = Date.now().toString(36).slice(-5);
  let n = 0;
  let key = 'c_' + kind + '_' + ts;
  while(SUB_INDEX[key] || QUAD_INDEX[key]){ key = 'c_' + kind + '_' + ts + (++n); }
  return key;
}

function toggleDimSub(subKey, enabled){
  const dims = getDimsSetting();
  const has = dims.disabled.includes(subKey);
  if(enabled && has) dims.disabled = dims.disabled.filter(k => k !== subKey);
  if(!enabled && !has) dims.disabled.push(subKey);
  saveDimsSetting(dims);
  applyDimsSetting();
  log(t(enabled ? 'dims.enabled' : 'dims.disabled', { name: dimNameOf(subKey) }));
}
function renameDimSub(subKey, val){
  const dims = getDimsSetting();
  const name = String(val || '').trim().slice(0, 12);
  if(name) dims.rename[subKey] = name;
  else delete dims.rename[subKey];
  saveDimsSetting(dims);
  applyDimsSetting();
}
function addDimSub(quadKey, name){
  const nm = String(name || '').trim().slice(0, 12);
  if(!nm) return log(t('dims.needName'));
  const q = QUAD_INDEX[quadKey];
  if(!q) return;
  const dims = getDimsSetting();
  const key = dimsKey('s');
  if(q.custom){
    // 自訂象限：直接推到 dims.quads 裡的該象限
    const target = dims.quads.find(x => x && x.key === quadKey);
    if(!target) return;
    if(!Array.isArray(target.subs)) target.subs = [];
    target.subs.push({ key, name: nm });
  } else {
    // 內建象限：用「自訂子維度掛到內建象限」— 存成一個 customQuad 訊息在 dims.extraSubs
    // 這裡不新增新結構，改用 dims.rename 的同時以 dims.quads 帶一個「附掛」物件？
    // 統一走：dims.quads 只放整組自訂象限；內建象限新增子維度用 dims.extraSubs。
    if(!Array.isArray(dims.extraSubs)) dims.extraSubs = [];
    dims.extraSubs.push({ quad: quadKey, key, name: nm });
  }
  saveDimsSetting(dims);
  applyDimsSetting();
  log(t('dims.subAdded', { name: nm }));
}
function addDimQuad(name, icon, color){
  const nm = String(name || '').trim().slice(0, 12);
  if(!nm) return log(t('dims.needName'));
  const dims = getDimsSetting();
  const key = dimsKey('q');
  dims.quads.push({
    key, name: nm,
    icon: String(icon || '⭐').trim().slice(0, 4) || '⭐',
    color: String(color || '#64748b').trim().slice(0, 16),
    subs: [{ key: dimsKey('s'), name: nm + '1' }],
  });
  saveDimsSetting(dims);
  applyDimsSetting();
  log(t('dims.quadAdded', { name: nm }));
}
function removeDimCustom(quadKey, subKey){
  const dims = getDimsSetting();
  if(subKey){
    dims.quads.forEach(q => { if(q && Array.isArray(q.subs)) q.subs = q.subs.filter(s => s && s.key !== subKey); });
    if(Array.isArray(dims.extraSubs)) dims.extraSubs = dims.extraSubs.filter(s => s && s.key !== subKey);
  } else if(quadKey){
    dims.quads = dims.quads.filter(q => q && q.key !== quadKey);
  }
  saveDimsSetting(dims);
  applyDimsSetting();
  log(t('dims.removed'));
}
function resetDimsSetting(){
  const p = (typeof getProfile === 'function' ? getProfile() : db.get('profile', {}));
  delete p.dims;
  db.set('profile', p);
  applyDimsSetting();
  log(t('dims.resetDone'));
}

function dimNameOf(subKey){
  const idx = SUB_INDEX[subKey];
  return idx ? idx.sub.name : subKey;
}

// ---- DIM1 分享碼：只帶「個人化設定」的極簡 JSON（與 EV1 賽事碼同一套路）----
function dimsEncode(){
  const d = getDimsSetting();
  const pack = { d: d.disabled, r: d.rename, q: d.quads };
  if(Array.isArray(d.extraSubs) && d.extraSubs.length) pack.x = d.extraSubs;
  // 沒有個人化就不要產生空碼
  if(!pack.d.length && !Object.keys(pack.r).length && !pack.q.length && !pack.x) return '';
  return 'DIM1-' + b64Enc(JSON.stringify(pack));
}
function dimsDecode(code){
  // 貼上的碼可能夾在文字裡、大小寫跑掉、或帶換行（LINE / 訊息貼來很常見）
  // → 先從字串裡把 DIM1- 那段撈出來再解，不要直接因為前綴不符就判無效
  let raw = String(code || '').trim();
  if(!/^DIM1-/i.test(raw)){
    const m = raw.match(/DIM1-[A-Za-z0-9+/=_-]+/i);
    if(!m) return null;
    raw = m[0];
  }
  raw = raw.replace(/^dims?1-/i, 'DIM1-');
  let p;
  try { p = JSON.parse(b64Dec(raw.slice(5)) || 'null'); } catch(_){ return null; }
  if(!p || typeof p !== 'object') return null;
  const out = {
    disabled: Array.isArray(p.d) ? p.d.filter(k => typeof k === 'string') : [],
    rename: (p.r && typeof p.r === 'object') ? p.r : {},
    quads: Array.isArray(p.q) ? p.q : [],
  };
  if(Array.isArray(p.x)) out.extraSubs = p.x;
  return out;
}
function copyDimsCode(){
  const code = dimsEncode();
  if(!code) return log(t('dims.codeEmpty'));
  try {
    if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code);
    log(t('dims.codeCopied'));
  } catch(_){ log(code); }
}
// 目前維度是否來自「賽事強制維度」：有的話在設定頁上方給一條提示，
// 否則使用者會以為自己的維度莫名被改
function dimsForcedBannerHtml(){
  try {
    const a = (typeof challengeActive === 'function') ? challengeActive() : null;
    if(!a) return '';
    const def = (typeof challengeDef === 'function') ? challengeDef(a.defKey) : null;
    if(!def || !def.dims) return '';
    const nm = (typeof challengeDisplayName === 'function') ? challengeDisplayName(def) : '';
    return `<div class="dim-forced-banner">${escapeHtml(t('dims.forcedByEvent', { name: nm }))}</div>`;
  } catch(e){ return ''; }
}

function importDimsCode(val){
  const d = dimsDecode(val);
  if(!d) return log(t('dims.codeInvalid'));
  // 自訂 key 撞到既有 key（自行在別處新建的同名 key）就丟掉那筆，避免默默覆蓋現有維度
  const builtinSub = new Set();
  const builtinQuad = new Set();
  DEFAULT_QUADRANTS.forEach(q => { builtinQuad.add(q.key); q.subs.forEach(s => builtinSub.add(s.key)); });
  const cur = getDimsSetting();
  const curQuadKeys = new Set(cur.quads.map(q => q && q.key).filter(Boolean));
  const curSubKeys = new Set();
  cur.quads.forEach(q => { (q.subs || []).forEach(s => s && s.key && curSubKeys.add(s.key)); });
  const seenQuad = new Set();
  let conflicts = 0;
  d.quads = (d.quads || []).filter(q => {
    if(!q || !q.key) return false;
    // 內建象限或本次重複 key 不允許覆蓋
    if(builtinQuad.has(q.key) || seenQuad.has(q.key)){ conflicts++; return false; }
    seenQuad.add(q.key);
    return true;
  });
  const seenSub = new Set();
  d.quads.forEach(q => {
    q.subs = (q.subs || []).filter(s => {
      if(!s || !s.key) return false;
      if(builtinSub.has(s.key) || seenSub.has(s.key)){ conflicts++; return false; }
      seenSub.add(s.key);
      return true;
    });
  });
  if(Array.isArray(d.extraSubs)){
    d.extraSubs = d.extraSubs.filter(e => {
      if(!e || !e.key) return false;
      if(builtinSub.has(e.key) || seenSub.has(e.key) || !(builtinQuad.has(e.quad))){ conflicts++; return false; }
      seenSub.add(e.key);
      return true;
    });
  }
  saveDimsSetting(d);
  applyDimsSetting();
  log(t(conflicts ? 'dims.importedConflicts' : 'dims.imported', { n: conflicts }));
}

// ---- UI ----
function renderDimsSettings(){
  const el = document.getElementById('dimsSettings');
  if(!el) return;
  const dims = getDimsSetting();
  const dis = new Set(dims.disabled);
  const rows = QUADRANTS.map(q => {
    const subRows = q.subs.map(sub => `
      <div class="dim-row" data-dimsub="${escapeHtml(sub.key)}">
        <label class="dim-enable"><input type="checkbox" ${dis.has(sub.key) ? '' : 'checked'}
          onchange="toggleDimSub('${escapeHtml(sub.key)}', this.checked)"></label>
        <span class="dim-swatch" style="color:${q.color}">${escapeHtml(sub.short)}</span>
        <input class="dim-name" type="text" value="${escapeHtml(sub.customName || '')}"
          data-i18n-ph="dims.renamePh" placeholder="${escapeHtml(t('dims.renamePh'))}"
          onchange="renameDimSub('${escapeHtml(sub.key)}', this.value)">
        ${sub.custom ? `<span class="dim-del" title="${escapeHtml(t('dims.remove'))}" onclick="removeDimCustom('','${escapeHtml(sub.key)}')">✕</span>` : ''}
      </div>`).join('');
    return `<div class="dim-quad">
      <div class="dim-quad-head">
        <span style="color:${q.color}">${quadIcon(q, 14)} ${escapeHtml(q.name)}</span>
        ${q.custom ? `<span class="dim-del" title="${escapeHtml(t('dims.removeQuad'))}" onclick="removeDimCustom('${escapeHtml(q.key)}','')">✕</span>` : ''}
      </div>
      ${subRows}
      <div class="dim-add-sub">
        <input type="text" id="dimsAdd-${escapeHtml(q.key)}" data-i18n-ph="dims.addSubPh" placeholder="${escapeHtml(t('dims.addSubPh'))}">
        <button class="btn btn-secondary" onclick="addDimSub('${escapeHtml(q.key)}', document.getElementById('dimsAdd-${escapeHtml(q.key)}').value)">${escapeHtml(t('btn.add'))}</button>
      </div>
    </div>`;
  }).join('');

  el.innerHTML = `
    ${dimsForcedBannerHtml()}
    <div class="dims-desc">${escapeHtml(t('dims.desc'))}</div>
    ${rows}
    <div class="dim-add-quad">
      <span>${escapeHtml(t('dims.addQuad'))}</span>
      <input type="text" id="dimsNewQuadName" data-i18n-ph="dims.quadNamePh" placeholder="${escapeHtml(t('dims.quadNamePh'))}">
      <button class="btn btn-secondary" onclick="addDimQuad(document.getElementById('dimsNewQuadName').value, '⭐', '#64748b')">${escapeHtml(t('btn.add'))}</button>
    </div>
    <div class="dim-actions">
      <button class="btn btn-secondary" onclick="copyDimsCode()">${escapeHtml(t('dims.shareCode'))}</button>
      <button class="btn btn-secondary" onclick="resetDimsSetting()">${escapeHtml(t('dims.reset'))}</button>
    </div>
    <div class="dim-import">
      <input type="text" id="dimsImportInput" data-i18n-ph="dims.importPh" placeholder="${escapeHtml(t('dims.importPh'))}">
      <button class="btn btn-secondary" onclick="importDimsCode(document.getElementById('dimsImportInput').value)">${escapeHtml(t('dims.import'))}</button>
    </div>`;
}
