/* ML notebook: one A4 grid page at a time, in the order it is copied by hand into the paper notebook.
   Content: notes_ml_*.js (window.NOTES_ML, one page per old card id). Order and topic numbering: cards_ml.js.
   Every page keeps its card id: links #c<id> (or #<id>) open it, and the ✓ / ✎ marks write the deck's storage and gist format unchanged
   (doneTs[id], doneTs['phys:'+id]; + = on, - = off, |value| = time, last change wins).
   The card timer is card_time.js unchanged: it reads the globals deck / idx / masterCards, which here follow the page on screen. */
'use strict';
var SUBJECT = 'ML';
var masterCards = (window.MASTER_CARDS_DATA || []).filter(c => c.subject === SUBJECT);
var deck = masterCards.slice(), idx = 0;
const NOTES = window.NOTES_ML || {};
const FIGS = window.FIGS_ML || {};
const REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const stripTags = s => String(s || '').replace(/<\/?[^>]+(>|$)/g, '');
const plain = s => stripTags(s).replace(/\$/g, '');

/* ================= marks: same keys and format as index.html ================= */
const DONE_KEY = 'plates_done_v1', TS_KEY = 'plates_done_ts_v1';
let doneTs = {};
try { doneTs = JSON.parse(localStorage.getItem(TS_KEY) || 'null') || {}; } catch (e) { doneTs = {}; }
try { JSON.parse(localStorage.getItem(DONE_KEY) || '[]').forEach(id => { if (!(id in doneTs)) doneTs[id] = 1; }); } catch (e) {}
let done = new Set(), phys = new Set();
function rebuildDone() {
  const on = Object.keys(doneTs).filter(k => doneTs[k] > 0), num = k => isNaN(k) ? k : Number(k);
  done = new Set(on.filter(k => !k.startsWith('phys:')).map(num));
  phys = new Set(on.filter(k => k.startsWith('phys:')).map(k => num(k.slice(5))));
}
rebuildDone();
function saveDone() { try { localStorage.setItem(TS_KEY, JSON.stringify(doneTs)); localStorage.setItem(DONE_KEY, JSON.stringify([...done])); } catch (e) {} }
/* another tab (the deck) changed the marks: pick them up */
window.addEventListener('storage', e => { if (e.key === TS_KEY) { try { mergeTs(JSON.parse(e.newValue || '{}')); rebuildDone(); renderMarks(); } catch (x) {} } });
function toggleMark(id, kind, el) {
  id = Number(id);
  const key = kind === 'p' ? 'phys:' + id : id, on = kind === 'p' ? phys.has(id) : done.has(id);
  doneTs[key] = on ? -Date.now() : Date.now();
  rebuildDone(); saveDone(); renderMarks(); syncSoon();
  if (!on && el) confetti(el, kind === 'p' ? ['#c9b8f0', '#a9d3f2', '#f5b8cc'] : ['#a8e0c8', '#f5df8f', '#f5b8cc']);
  document.querySelectorAll(`[data-mk="${kind}${id}"]`).forEach(b => { b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); });
}

/* ================= gist sync: copied from index.html, same files and merge rules ================= */
const SYNC_KEY = 'plates_sync_v1', GIST_FILE = 'plates-progress.json', TIME_FILE = 'plates-card-time.json', RUN_FILE = 'plates-card-run.json', GIST_DESC = 'plates-progress (Plates study site)';
let syncCfg = {}; try { syncCfg = JSON.parse(localStorage.getItem(SYNC_KEY) || '{}'); } catch (e) {}
let syncState = syncCfg.token ? 'idle' : 'off', syncTimer = null, syncBusy = false, syncAgain = false, lastPoll = 0, lastTimePush = 0, backoffUntil = 0;
const TIME_PUSH_EVERY = 120000, BACKOFF = 5 * 60000;
function saveSyncCfg() { try { localStorage.setItem(SYNC_KEY, JSON.stringify(syncCfg)); } catch (e) {} }
function ghApi(path, opt) {
  return fetch('https://api.github.com' + path, Object.assign({}, opt, { headers: {
    Authorization: 'Bearer ' + syncCfg.token, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json' }, cache: 'no-store' }))
    .then(r => { if (!r.ok) { const e = new Error('GitHub ' + r.status); e.status = r.status; throw e; } return r.json(); });
}
function mergeTs(remote) {
  let changed = false;
  for (const k in remote) if (!(k in doneTs) || Math.abs(remote[k]) > Math.abs(doneTs[k])) { doneTs[k] = remote[k]; changed = true; }
  return changed;
}
async function syncNow(force) {
  if (!syncCfg.token) return;
  force = force === true;
  if (!force && Date.now() < backoffUntil) return;
  if (syncBusy) { syncAgain = true; return; }
  syncBusy = true; lastPoll = Date.now(); setSync('syncing');
  try {
    if (!syncCfg.gist) {
      const list = await ghApi('/gists?per_page=100');
      const found = list.find(g => g.description === GIST_DESC && g.files[GIST_FILE]);
      if (found) syncCfg.gist = found.id;
      else syncCfg.gist = (await ghApi('/gists', { method: 'POST', body: JSON.stringify({ description: GIST_DESC, public: false,
        files: { [GIST_FILE]: { content: JSON.stringify(doneTs) } } }) })).id;
      saveSyncCfg();
    }
    const g = await ghApi('/gists/' + syncCfg.gist);
    let remote = {}; try { remote = JSON.parse(g.files[GIST_FILE].content || '{}'); } catch (e) {}
    const pulled = mergeTs(remote);
    const needPush = Object.keys(doneTs).some(k => !(k in remote) || Math.abs(doneTs[k]) > Math.abs(remote[k]));
    if (pulled) { rebuildDone(); saveDone(); renderMarks(); }
    let remoteT = null; try { if (g.files[TIME_FILE]) remoteT = JSON.parse(g.files[TIME_FILE].content || 'null'); } catch (e) {}
    let remoteR = null; try { if (g.files[RUN_FILE]) remoteR = JSON.parse(g.files[RUN_FILE].content || 'null'); } catch (e) {}
    const ct = window.CardTime ? CardTime.syncMerge(remoteT, remoteR) : null;
    const files = {};
    if (needPush) files[GIST_FILE] = { content: JSON.stringify(doneTs) };
    if (ct && ct.push && (force || ct.pushRun || Date.now() - lastTimePush >= TIME_PUSH_EVERY)) { files[TIME_FILE] = { content: ct.content }; lastTimePush = Date.now(); }
    if (ct && ct.pushRun) files[RUN_FILE] = { content: ct.runContent };
    if (Object.keys(files).length) await ghApi('/gists/' + syncCfg.gist, { method: 'PATCH', body: JSON.stringify({ files }) });
    syncCfg.last = Date.now(); saveSyncCfg(); backoffUntil = 0; setSync('ok');
  } catch (e) {
    if (e.status === 403 || e.status === 429) { backoffUntil = Date.now() + BACKOFF; setSync('error', e.message + ' - GitHub asked to slow down; retrying at ' + new Date(backoffUntil).toLocaleTimeString()); }
    else setSync('error', e.message + (e.status === 401 ? ' - the token has expired or was revoked: turn sync off and on with a new one' : e.status === 404 ? ' - the gist was not found' : ''));
  }
  syncBusy = false;
  if (syncAgain) { syncAgain = false; syncSoon(); }
}
function syncSoon() { if (!syncCfg.token) return; clearTimeout(syncTimer); syncTimer = setTimeout(syncNow, 1200); }
function setSync(state, msg) {
  syncState = state;
  const b = document.getElementById('sync-btn'); if (!b) return;
  const label = { off: 'Sync', idle: 'Sync', syncing: 'Syncing…', ok: 'Synced', error: 'Sync error' }[state];
  b.className = 'pill sync-' + state;
  b.title = msg || (syncCfg.last ? 'Last synced ' + new Date(syncCfg.last).toLocaleTimeString() : 'Sync progress across devices');
  b.innerHTML = '<span class="sdot"></span>' + label;
}
function openSync() {
  let m = document.getElementById('sync-modal');
  if (!m) { m = document.createElement('div'); m.id = 'sync-modal'; document.body.appendChild(m); }
  const on = !!syncCfg.token;
  m.innerHTML = `<div class="syncwrap" onclick="if(event.target===this)closeSync()"><div class="syncbox">
    <h3>Sync progress across devices</h3>
    <p>Your “Understood” ticks, physical-card ticks, card study times and the card timer’s play/pause state are saved in a <b>private GitHub Gist</b> on your own account, the same one the card deck uses.</p>
    ${on ? `<p class="ok">Sync is on${syncCfg.last ? ' · last synced ' + new Date(syncCfg.last).toLocaleTimeString() : ''}.</p>
      <div class="row"><button class="pill" onclick="syncNow(true);closeSync()">Sync now</button><button class="pill" onclick="syncOff()">Turn off on this device</button><button class="pill" onclick="closeSync()">Close</button></div>`
    : `<ol><li><a href="https://github.com/settings/tokens/new?scopes=gist&description=Plates%20sync" target="_blank" rel="noopener">Create a token</a> with only the <b>gist</b> permission.</li><li>Paste it here:</li></ol>
      <input id="sync-token" type="password" placeholder="ghp_… or github_pat_…" autocomplete="off">
      <div class="row"><button class="pill" onclick="syncOn()">Turn on sync</button><button class="pill" onclick="closeSync()">Cancel</button></div>
      <p class="small">The token is stored only in this browser, never in the repo.</p>`}
  </div></div>`;
}
function closeSync() { const m = document.getElementById('sync-modal'); if (m) m.innerHTML = ''; }
function syncOn() { const t = document.getElementById('sync-token').value.trim(); if (!t) return; syncCfg = { token: t }; saveSyncCfg(); closeSync(); syncNow(); }
function syncOff() { syncCfg = {}; saveSyncCfg(); setSync('off'); closeSync(); }
document.addEventListener('visibilitychange', () => { syncNow(document.hidden); });
setInterval(() => {
  if (document.hidden) return;
  const playing = window.CardTime && CardTime._run().on;
  if (playing || Date.now() - lastPoll >= 45000) syncNow();
}, 10000);


/* ================= pages ================= */
const topicNum = t => parseInt(t, 10) || 0;
const topics = [];
masterCards.forEach(c => {
  let t = topics[topics.length - 1];
  if (!t || t.id !== c.topicId) { t = { id: c.topicId, n: topicNum(c.topicId), name: String(c.topicTitle).replace(/^\s*\d+\s*·\s*/, ''), pages: [] }; topics.push(t); }
  t.pages.push(c);
});
const pages = [];
topics.forEach(t => t.pages.forEach((c, k) => { pages.push({ card: c, id: c.id, topic: t, k: k + 1, no: `${t.n}.${k + 1}`, note: NOTES[c.id] || null }); }));
pages.forEach((p, i) => { p.pn = i + 1; });
topics.forEach(t => { t.first = pages.find(p => p.topic === t).pn; t.last = t.first + t.pages.length - 1; });
let cur = 0;

/* text: escape, then **bold** */
const txt = s => esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/([A-Za-zθαγεσμ\u{1D400}-\u{1D7FF}])_\{?([A-Za-z0-9]{1,3})\}?/gu, '$1<sub>$2</sub>');
const tex = (s, display) => { try { return window.katex ? katex.renderToString(s, { displayMode: display, throwOnError: false }) : esc(s); } catch (e) { return esc(s); } };
const plainTitle = c => stripTags(c.title).split(/:\s/)[0];

function pageHtml(p) {
  const n = p.note, t = p.topic;
  const head = `<div class="pghead"><span>Topic <b>${t.n}</b> · ${esc(t.name)}</span><span>page <b>${p.pn}</b></span></div>`;
  const margin = `<div class="margin"><b>${p.no}</b>${esc(n ? n.src : '')}<span class="fill">p. ____</span></div>`;
  if (!n) return `${margin}${head}<h1 class="title"><span class="no">${p.no}</span>${esc(plainTitle(p.card))}</h1><p class="todo-msg">This page is not written yet.</p>`;
  return `${margin}${head}
    <h1 class="title"><span class="no">${p.no}</span>${txt(n.t)}</h1>
    <p class="for">${txt(n.for)}</p>
    <div class="flow"><div class="sticker${FIGS[p.id] ? '' : ' nofig'}" title="${esc(n.sticker)} (tap to see the writing underneath)" onclick="this.classList.toggle('peek')"><span class="lbl">Sticker</span><span class="draw">${txt(n.sticker)}</span>${FIGS[p.id] ? `<svg viewBox="0 0 260 180" role="img" aria-label="${esc(n.sticker)}">${FIGS[p.id]}</svg>` : ''}</div>
    <div class="idea">${n.idea.map(x => `<p>${txt(x)}</p>`).join('')}</div></div>
    <div class="box">${tex(n.box, true)}</div>
    <div class="where">${n.syms.map(([s, m]) => `<div><span class="s">${tex(s, false)}</span><span class="m">${txt(m)}</span></div>`).join('')}</div>
    <div class="ex"><span class="lbl">Worked example</span><p class="q">${txt(n.ex)}</p><ol class="steps">${n.steps.map(s => `<li>${txt(s)}</li>`).join('')}</ol></div>
    <p class="ans">${txt(n.ans)}</p>
    <p class="wrong"><span class="lbl">⚠ Where it goes wrong</span>${txt(n.wrong)}</p>
    <div class="sum"><span class="lbl">In two lines</span>${n.sum.map(s => `<p>${txt(s)}</p>`).join('<br>')}</div>`;
}

function show(i, dir) {
  cur = Math.max(0, Math.min(pages.length - 1, i));
  const p = pages[cur], el = document.getElementById('page');
  el.className = 'page' + (p.note ? '' : ' todo');
  el.innerHTML = pageHtml(p);
  if (dir && !REDUCED) { void el.offsetWidth; el.classList.add(dir > 0 ? 'in-next' : 'in-prev'); }
  idx = deck.indexOf(p.card);
  if (window.CardTime) CardTime.tick();   /* credit the time so far to the previous page, then follow this one */
  history.replaceState(null, '', location.pathname + location.search + '#c' + p.id);
  try { localStorage.setItem('plates_nb_pos_v2', JSON.stringify({ s: SUBJECT, id: p.id })); } catch (e) {}
  document.title = `${p.no} ${p.note ? p.note.t : plainTitle(p.card)} · ML notebook`;
  renderBar(); renderMarks();
  window.scrollTo({ top: 0, behavior: REDUCED ? 'auto' : 'smooth' });
}
const go = d => { if (cur + d >= 0 && cur + d < pages.length) show(cur + d, d); };

function renderBar() {
  const p = pages[cur], t = p.topic;
  document.getElementById('pos').innerHTML = `<b>${p.no}</b> <span class="long">· page </span><b>${p.pn}</b>/${pages.length}`;
  document.getElementById('prev').disabled = cur === 0;
  document.getElementById('next').disabled = cur === pages.length - 1;
}
function renderMarks() {
  const p = pages[cur]; if (!p) return;
  const u = document.getElementById('mk-u'), ph = document.getElementById('mk-p');
  u.setAttribute('aria-pressed', done.has(p.id)); u.innerHTML = done.has(p.id) ? '✓<span class="long"> Understood</span>' : '○<span class="long"> Studying</span>';
  ph.setAttribute('aria-pressed', phys.has(p.id)); ph.innerHTML = phys.has(p.id) ? '✎<span class="long"> Copied</span>' : '✎<span class="long"> Copy to paper</span>';
  ph.title = 'Tick once this page is written into the paper notebook (the physical-card mark, P)';
  renderDrawer();
}

/* contents: topics with page counts, page ranges and the running total */
let openTopic = null;
function renderDrawer() {
  const d = document.getElementById('drawer'); if (!d) return;
  const n = pages.length, u = pages.filter(p => done.has(p.id)).length, ph = pages.filter(p => phys.has(p.id)).length, w = pages.filter(p => p.note).length;
  const curT = pages[cur].topic.id; if (openTopic === null) openTopic = curT;
  d.innerHTML = `<h2>ML notebook</h2>
    <div class="tot"><b>${n}</b> pages in ${topics.length} topics${w < n ? ` · ${w} written so far` : ''}</div>
    <div class="bars">
      <div class="row"><span>Understood</span><span>${u} / ${n}</span></div><div class="track"><i class="u" style="width:${u / n * 100}%"></i></div>
      <div class="row"><span>Copied to paper</span><span>${ph} / ${n}</span></div><div class="track"><i class="p" style="width:${ph / n * 100}%"></i></div>
    </div>
    ${topics.map(t => `<div class="tp ${t.id === openTopic ? 'open' : ''}">
      <button onclick="toggleTopic('${t.id}')"><span class="n">${t.n}</span><span class="t">${esc(t.name)}</span><span class="c">${t.pages.length} pages<br>p. ${t.first}–${t.last}</span></button>
      <ol>${pages.filter(p => p.topic === t).map(p => `<li class="${p.pn - 1 === cur ? 'cur' : ''} ${p.note ? '' : 'todo'}"><button onclick="jump(${p.pn - 1})"><span class="pn">${p.no}</span><span>${esc(p.note ? p.note.t : plainTitle(p.card))}</span><span class="mk">${done.has(p.id) ? '✓' : ''}${phys.has(p.id) ? '✎' : ''}</span></button></li>`).join('')}</ol>
    </div>`).join('')}
    <div class="links"><button class="chip" onclick="printPages('topic')">Print this topic</button><button class="chip" onclick="printPages('all')">Print all ${n} pages</button><button class="chip" id="sync-btn" onclick="openSync()">Sync</button><a class="chip" href="index.html">Card deck</a></div>
    <p class="hint">Keys: ← → turn the page · D understood · P copied to paper · T timer · H handwriting / print · C contents</p>`;
  setSync(syncState);
}
function toggleTopic(id) { openTopic = openTopic === id ? '' : id; renderDrawer(); }
function jump(i) { show(i, i > cur ? 1 : -1); drawer(false); }
function drawer(open) { document.getElementById('drawer').classList.toggle('open', open); document.getElementById('scrim').classList.toggle('open', open); if (open) { openTopic = pages[cur].topic.id; renderDrawer(); } }
function mark(kind) { const p = pages[cur]; toggleMark(p.id, kind, document.getElementById(kind === 'u' ? 'mk-u' : 'mk-p')); }

function confetti(el, colors) {
  if (REDUCED || !el) return;
  const r = el.getBoundingClientRect();
  for (let i = 0; i < 14; i++) {
    const b = document.createElement('i'); b.className = 'bit';
    const a = Math.random() * Math.PI * 2, d = 30 + Math.random() * 50;
    b.style.cssText = `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2}px;background:${colors[i % colors.length]};--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d - 30}px;--r:${Math.random() * 360}deg`;
    document.body.appendChild(b); b.addEventListener('animationend', () => b.remove());
  }
}

/* print: every page (or this topic's pages) on its own A4 sheet */
function printPages(which) {
  const list = which === 'topic' ? pages.filter(p => p.topic === pages[cur].topic) : pages;
  const host = document.getElementById('sheets');
  host.innerHTML = list.map(p => `<div class="page${p.note ? '' : ' todo'}">${pageHtml(p)}</div>`).join('');
  document.getElementById('page').style.display = 'none';
  drawer(false);
  const back = () => { host.innerHTML = ''; document.getElementById('page').style.display = ''; window.removeEventListener('afterprint', back); };
  window.addEventListener('afterprint', back);
  setTimeout(() => window.print(), 250);
}

function pageFromHash() {
  const m = decodeURIComponent(location.hash.slice(1)).match(/^(?:c|card-)?(\d{3,})$/);
  if (m) { const i = pages.findIndex(p => String(p.id) === m[1]); if (i >= 0) return i; }
  const pm = location.hash.match(/^#p(\d+)$/); if (pm) return Math.min(pages.length, Math.max(1, +pm[1])) - 1;
  return -1;
}

/* handwriting (default) or print type, remembered on this device */
function applyHand() { let on = true; try { on = localStorage.getItem('plates_nb_hand_v1') !== '0'; } catch (e) {} document.body.classList.toggle('hand', on); const b = document.getElementById('hand-btn'); if (b) { b.setAttribute('aria-pressed', on); b.innerHTML = on ? '<span class="script">Aa</span>' : 'Aa'; } }
function toggleHand() { const on = !document.body.classList.contains('hand'); try { localStorage.setItem('plates_nb_hand_v1', on ? '1' : '0'); } catch (e) {} applyHand(); }
/* never leave a blank sheet: say what failed on the page itself */
function bootError(msg) {
  const el = document.getElementById('page'); if (!el) return;
  el.className = 'page todo';
  el.innerHTML = `<div class="todo-msg"><b>The notebook could not open this page.</b><br>${esc(msg)}<br>Reload the page; if it stays blank, send this message.</div>`;
}
window.addEventListener('error', e => { const el = document.getElementById('page'); if (el && !el.textContent.trim()) bootError(e.message || 'Script error'); });
function boot() {
  applyHand();
  if (!pages.length) { bootError('The ML card data (cards_ml.js) did not load.'); return; }
  try { if (window.CardTime) document.getElementById('timer').innerHTML = CardTime.barHtml(pages[0].card); } catch (e) { console.error(e); }
  let i = -1;
  try { i = pageFromHash(); } catch (e) {}
  if (i < 0) { try { const pos = JSON.parse(localStorage.getItem('plates_nb_pos_v2') || 'null'); if (pos) i = pages.findIndex(p => p.id === pos.id); } catch (e) {} }
  try { show(Math.max(0, i), 0); }
  catch (e) { console.error(e); try { localStorage.removeItem('plates_nb_pos_v2'); show(0, 0); } catch (e2) { bootError(e2 && e2.message || String(e2)); } }
  try { setSync(syncState); } catch (e) { console.error(e); }
  window.addEventListener('hashchange', () => { const j = pageFromHash(); if (j >= 0 && j !== cur) show(j, j > cur ? 1 : -1); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { drawer(false); closeSync(); return; }
    const t = e.target; if (t && /INPUT|TEXTAREA|SELECT/.test(t.tagName)) return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') go(1);
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') go(-1);
    else if (e.key === 'd' || e.key === 'D') mark('u');
    else if (e.key === 'p' || e.key === 'P') mark('p');
    else if ((e.key === 't' || e.key === 'T') && window.CardTime) CardTime.toggle();
    else if (e.key === 'h' || e.key === 'H') toggleHand();
    else if (e.key === 'c' || e.key === 'C') drawer(!document.getElementById('drawer').classList.contains('open'));
  });
  /* swipe between pages on a phone */
  let sx = null, sy = 0;
  document.getElementById('desk').addEventListener('touchstart', e => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
  document.getElementById('desk').addEventListener('touchend', e => {
    if (sx === null) return; const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
    if (Math.abs(dx) > 70 && Math.abs(dx) > 2 * Math.abs(dy)) go(dx < 0 ? 1 : -1);
  }, { passive: true });
  try { syncNow(); } catch (e) { console.error(e); }
}
document.addEventListener('DOMContentLoaded', boot);

/* One-shot timer command via URL (same as the deck): ?ct=start&until=<epochMs> or ?ct=pause, then stripped from the address bar */
(function () {
  try {
    const q = new URLSearchParams(location.search), ct = q.get('ct'), until = q.get('until');
    if (!ct) return;
    q.delete('ct'); q.delete('until');
    history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '') + location.hash);
    if (window.CardTime && CardTime.command) CardTime.command(ct, until ? Number(until) : null);
  } catch (e) {}
})();

/* Auto-update when a newer notebook.html (its ?v= versions) is published */
(function () {
  if (location.protocol === 'file:') return;
  let base = null, busy = false;
  const sig = t => (t.match(/<(?:script|link)[^>]+(?:src|href)="[^"]+"/g) || []).join('|');
  async function check() {
    if (busy) return; busy = true;
    try { const r = await fetch(location.pathname + '?_=' + Date.now(), { cache: 'no-store' }); const now = sig(await r.text()); if (base === null) base = now; else if (now !== base) location.reload(); }
    catch (e) {} finally { busy = false; }
  }
  check(); setInterval(check, 60000);
})();
