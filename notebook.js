/* Notebook view of a subject's cards. The cards stay the single source of content (cards_*.js, story_*.js); this page only lays them out
   as one document: topic N, sections N.1 to N.6, framework subsections N.2.k. Every old card keeps its id as the anchor #c<id> (also #<id>).
   Marks use the deck's storage and gist format unchanged: doneTs[id] and doneTs['phys:'+id] (+ = on, - = off, |value| = time, last change wins).
   The card timer is card_time.js unchanged: it reads the globals deck/idx/masterCards, which here follow the passage you are reading. */
'use strict';
var NB_SUBJECTS = { ML: { name: 'Machine Learning', translation: 'Mango translation' } };   /* subjects that have a notebook so far */
var ALL_SUBJECTS = ['CMO', 'LAA', 'StoMA', 'DIP', 'ML', 'DSA', 'PRNN'];
var SUBJECT = (new URLSearchParams(location.search).get('s') || 'ML');
if (!NB_SUBJECTS[SUBJECT]) SUBJECT = 'ML';
var masterCards = (window.MASTER_CARDS_DATA || []).filter(c => c.subject === SUBJECT);
var deck = [], idx = 0;   /* for card_time.js: deck[idx] is the card being read */

const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const stripTags = s => String(s || '').replace(/<\/?[^>]+(>|$)/g, '');
const plain = s => stripTags(s).replace(/\$/g, '');
const REDUCED = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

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

/* ================= building the document ================= */
/* backslashes eaten when the data was saved (same repair as the deck) */
function fixMath(html) {
  html = html.replace(/\x07/g, '\\a').replace(/\x0c/g, '\\f').replace(/\x08/g, '\\b').replace(/\x0b/g, '\\v')
    .replace(/\t(?=ext|imes|heta|au|op\b|riangle|ilde|o\b)/g, '\\t').replace(/\r(?=ho|ight)/g, '\\r');
  const tag = () => /<\/?[a-zA-Z][^>]*>/g;
  const inMath = s => s.replace(/<span class="ans">([\s\S]*?)<\/span>/g, '\\color{#16603f}{$1}').replace(tag(), ' ');
  const pct = s => s.replace(/(^|[^\\])%/g, '$1\\%');
  return html.replace(/\$\$([\s\S]*?)\$\$/g, (m, s) => '$$' + pct(tag().test(s) ? inMath(s) : s) + '$$');
}
const topicNum = t => parseInt(t, 10) || 0;
const KIND = k => { k = String(k || 'DEFINITION').toUpperCase(); return /EXAMPLE/.test(k) ? 'example' : /THEOREM/.test(k) ? 'theorem' : /LEMMA/.test(k) ? 'lemma' : /ALGORITHM/.test(k) ? 'algorithm' : /PROPOSITION|COROLLARY/.test(k) ? 'proposition' : 'definition'; };
const isExample = c => KIND(c.stmtKind) === 'example';
const sentence = s => { s = String(s || '').toLowerCase(); return s.charAt(0).toUpperCase() + s.slice(1); };
const shortTitle = t => t.split(/:\s/)[0].trim();
/* "<strong>Label:</strong> text" becomes a run-in sentence: "Label. text" */
const RUNIN = /^\s*<strong>\s*([\s\S]{1,90}?)\s*<\/strong>\s*:?\s*/;
function runIn(pt) {
  const m = String(pt).match(RUNIN);
  if (!m) return pt;
  let label = m[1].replace(/[:.]\s*$/, '');
  return `<span class="lead">${label}.</span> ` + pt.slice(m[0].length);
}
function splitSrc(stmt) {
  const m = String(stmt || '').match(/<span class="src">([\s\S]*?)<\/span>/);
  return { body: String(stmt || '').replace(/<span class="src">[\s\S]*?<\/span>/, ''), src: m ? m[1].trim() : '' };
}

const topics = [];
(function build() {
  const map = new Map();
  masterCards.forEach(c => { if (!map.has(c.topicId)) map.set(c.topicId, { id: c.topicId, title: c.topicTitle, cards: [] }); map.get(c.topicId).cards.push(c); });
  map.forEach(t => {
    t.n = topicNum(t.id);
    t.name = String(t.title).replace(/^\s*\d+\s*·\s*/, '');
    t.examples = t.cards.filter(isExample);
    /* framework subsections: consecutive cards on the same idea (same category) merge into one passage group */
    t.groups = [];
    t.cards.filter(c => !isExample(c)).forEach(c => {
      const g = t.groups[t.groups.length - 1];
      if (g && g.cat === c.category) g.cards.push(c); else t.groups.push({ cat: c.category, cards: [c] });
    });
    t.groups.forEach((g, i) => {
      g.no = `${t.n}.2.${i + 1}`;
      g.title = g.cards.length === 1 ? shortTitle(g.cards[0].title) : sentence(g.cat);
      g.cards.forEach(c => { c.__loc = g.no; c.__locTitle = g.title; });
    });
    t.examples.forEach(c => { c.__loc = `${t.n}.5`; c.__locTitle = 'Worked example'; });
    topics.push(t);
  });
  topics.sort((a, b) => a.n - b.n);
  deck = masterCards.slice();
})();
const cardById = id => masterCards.find(c => String(c.id) === String(id));
const topicOfCard = c => topics.find(t => t.id === c.topicId);

function xref(id, why) {
  const c = cardById(id);
  if (!c) return '';
  return `<a class="xref" href="#c${c.id}" title="${esc(plain(c.title))}">${c.__loc}${why ? ' · ' + esc(why) : ''}</a>`;
}
function markButtons(c) {
  return `<span class="marks"><button class="mk u" data-mk="u${c.id}" onclick="toggleMark(${c.id},'u',this)" aria-pressed="false">Studying</button><button class="mk p" data-mk="p${c.id}" onclick="toggleMark(${c.id},'p',this)" aria-pressed="false">Make physical card</button><a class="cid" href="#c${c.id}" title="Card id ${c.id} (old card ${topicNum(c.topicId)}.${c.cardNumber})">#${c.id}</a></span>`;
}
function stickyStmt(c) {
  const { body } = splitSrc(c.statement);
  if (!body.trim()) return '';
  const k = KIND(c.stmtKind), lines = (body.match(/<span class="ln(?![^"]*\bin)/g) || []).length;
  const steps = k !== 'definition' && lines >= 2;
  return `<div class="sticky k-${k} ${steps ? 'steps' : ''} rise" data-card="${c.id}" tabindex="0" onclick="openFocus(this,event)" role="button" aria-label="${esc(sentence(c.stmtKind))}: open large to copy">
    <span class="kind">${esc(sentence(c.stmtKind || 'definition'))}</span>
    <span class="tools"><button onclick="copySticky(this,event)" title="Copy the text">Copy</button><button class="physbtn" data-mk="p${c.id}" onclick="event.stopPropagation();toggleMark(${c.id},'p',this)" title="Tick once it is on paper">✎</button></span>
    <div class="body">${body.replace(/^\s*<b>([\s\S]*?)<\/b>/, '<span class="ttl">$1</span> ')}</div></div>`;
}
function bridge(c) {
  const st = (window.STORY_DATA || {})[c.id];
  if (!st || !st.b) return '';
  const links = (st.f || []).map(([id, why]) => '← ' + xref(id, why)).concat((st.n || []).map(([id, why]) => '→ ' + xref(id, why))).filter(x => x.length > 4);
  return `<p class="bridge">${st.b}${links.length ? ` <span class="lnk">${links.join(' ')}</span>` : ''}</p>`;
}
function passageHtml(c, withFig) {
  const fig = withFig && c.drawingSvg ? `<figure class="fig side rise">${c.drawingSvg}<figcaption>${c.drawingCaption || ''}</figcaption></figure>` : '';
  return `<div class="passage" id="c${c.id}" data-card="${c.id}">
    ${markButtons(c)}
    ${fig}
    ${bridge(c)}
    ${stickyStmt(c)}
    <p><span class="lead">${c.title}.</span> ${(c.coreTranslation || []).map(runIn).join(' ')}</p>
    ${c.examTrap ? `<p class="trap"><b>TRAP</b>${c.examTrap}</p>` : ''}
  </div>`;
}
function whereHtml(t) {
  const st = (window.STORY_DATA || {})[t.cards[0].id];
  const ins = new Map(), outs = new Map();
  t.cards.forEach(c => {
    const s = (window.STORY_DATA || {})[c.id] || {};
    (s.f || []).forEach(([id, why]) => { const o = cardById(id); if (o && o.topicId !== t.id && !ins.has(o.topicId)) ins.set(o.topicId, [id, why]); });
    (s.n || []).forEach(([id, why]) => { const o = cardById(id); if (o && o.topicId !== t.id && !outs.has(o.topicId)) outs.set(o.topicId, [id, why]); });
  });
  const tl = ([id, why]) => { const o = cardById(id), ot = topicOfCard(o); return `<a class="xref" href="#c${id}">Topic ${ot.n} · ${esc(ot.name)}</a> <span class="note-sm">(${esc(why)})</span>`; };
  const prev = topics[topics.indexOf(t) - 1], next = topics[topics.indexOf(t) + 1];
  return `<div class="where rise">
    ${st ? `<p><span class="k">For</span>${st.b}</p>` : ''}
    <p><span class="k">Before</span>${ins.size ? [...ins.values()].map(tl).join(' ') : prev ? `<a class="xref" href="#${prev.id}">Topic ${prev.n} · ${esc(prev.name)}</a>` : 'Nothing: this is where the subject starts.'}</p>
    <p><span class="k">After</span>${outs.size ? [...outs.values()].map(tl).join(' ') : next ? `<a class="xref" href="#${next.id}">Topic ${next.n} · ${esc(next.name)}</a>` : 'The end of the course.'}</p>
  </div>`;
}
const CS4780 = 'https://www.cs.cornell.edu/courses/cs4780/2018fa/lectures/';
function sourcesHtml(t) {
  const bySrc = new Map();
  t.cards.forEach(c => {
    const s = c.textbookRef || splitSrc(c.statement).src || '—';
    if (!bySrc.has(s)) bySrc.set(s, []);
    bySrc.get(s).push(c);
  });
  const rows = [...bySrc.entries()].map(([s, cs]) => `<tr><td>${cs.map(c => xref(c.id, shortTitle(plain(c.title)))).join(' ')}</td><td>${esc(s).replace(/CS 4780/g, `<a href="${CS4780}" target="_blank" rel="noopener">CS 4780</a>`)}</td></tr>`).join('');
  return `<table class="sources rise"><tbody>${rows}</tbody></table>
    <p class="note-sm">The cards cite lectures and chapters only; add the page number or video timestamp next to a row the first time you look one up.</p>`;
}
function mineHtml(t) {
  return t.cards.filter(c => c.personalConnection).map(c => `<div class="sticky k-mine rise" data-card="${c.id}" tabindex="0" onclick="openFocus(this,event)" role="button" aria-label="My connection: open large to copy">
    <span class="kind">Mine</span>
    <span class="tools"><button onclick="copySticky(this,event)">Copy</button><button class="physbtn" data-mk="p${c.id}" onclick="event.stopPropagation();toggleMark(${c.id},'p',this)" title="Tick once it is on paper">✎</button></span>
    <div class="body"><p>${c.personalConnection}</p>${(c.breakdown || []).length ? `<p>${c.breakdown.join(' ')}</p>` : ''}</div>
    <div class="from">for ${xref(c.id, shortTitle(plain(c.title)))}</div></div>`).join('');
}
function topicHtml(t) {
  const imp = window.getTopicImportance ? window.getTopicImportance(SUBJECT, t.id) : null;
  const n = t.n;
  return `<section class="topic" id="${t.id}" data-topic="${t.id}">
  <header><h1><span class="num">${n}</span> ${esc(t.name)}</h1>
    <span class="meta">${imp ? `<span class="tag ${imp.tier}" title="${esc(imp.reason)}">${esc(imp.label)}</span>` : ''}<span class="tcount" data-tc="${t.id}"></span><button class="pill no-print" onclick="printTopic('${t.id}')">Print topic</button></span></header>
  <h2 id="${t.id}-1"><span class="secno">${n}.1</span> Where this sits</h2>
  ${whereHtml(t)}
  <h2 id="${t.id}-2"><span class="secno">${n}.2</span> The framework</h2>
  ${t.groups.map(g => `<h3 id="s${g.no.replace(/\./g, '-')}"><span class="secno">${g.no}</span> ${g.title}</h3>
    ${g.cards.map((c, i) => passageHtml(c, true)).join('')}`).join('')}
  <h2 id="${t.id}-3"><span class="secno">${n}.3</span> Source pointers</h2>
  ${sourcesHtml(t)}
  <h2 id="${t.id}-4"><span class="secno">${n}.4</span> My own connection</h2>
  <p class="note-sm no-print">Pastel stickies are mine, not the book's. Tap one to see it large and copy it onto a physical note; ✎ ticks it as made.</p>
  ${mineHtml(t)}
  <h2 id="${t.id}-5"><span class="secno">${n}.5</span> Worked example</h2>
  ${t.examples.length ? t.examples.map(c => passageHtml(c, true)).join('')
    : `<div class="placeholder rise">Not written yet. Pick one problem that needs ${t.groups.slice(0, 3).map(g => g.no).join(', ')} together and work it here end to end.</div>`}
  <h2 id="${t.id}-6"><span class="secno">${n}.6</span> Open questions</h2>
  <p class="note-sm">What I still cannot do: every passage not yet marked understood.</p>
  <ul class="open" data-open="${t.id}"></ul>
  <div class="practice rise"><h3><span class="secno">${n}.P</span> Practice questions</h3><ol>${t.cards.filter(c => c.hint).map(c => `<li>${c.hint}</li>`).join('')}</ol>
    <p class="note-sm">No solutions here: answer from memory, then check against the passages.</p></div>
</section>`;
}
function tocHtml() {
  return topics.map(t => {
    const imp = window.getTopicImportance ? window.getTopicImportance(SUBJECT, t.id) : null;
    return `<li data-toc="${t.id}"><a href="#${t.id}"><span class="n">${t.n}</span><span class="t">${esc(t.name)}</span>${imp ? `<i class="imp imp-${imp.tier}" title="${esc(imp.label)}"></i>` : ''}<span class="c" data-tcc="${t.id}"></span></a>
      <ul>
        <li><a href="#${t.id}-1" data-sec="${t.id}-1">${t.n}.1 Where this sits</a></li>
        <li><a href="#${t.id}-2" data-sec="${t.id}-2">${t.n}.2 The framework</a>
          <ul>${t.groups.map(g => `<li><a href="#s${g.no.replace(/\./g, '-')}" data-sec="s${g.no.replace(/\./g, '-')}">${g.no} ${esc(plain(g.title))}</a></li>`).join('')}</ul></li>
        <li><a href="#${t.id}-3" data-sec="${t.id}-3">${t.n}.3 Source pointers</a></li>
        <li><a href="#${t.id}-4" data-sec="${t.id}-4">${t.n}.4 My own connection</a></li>
        <li><a href="#${t.id}-5" data-sec="${t.id}-5">${t.n}.5 Worked example</a></li>
        <li><a href="#${t.id}-6" data-sec="${t.id}-6">${t.n}.6 Open questions</a></li>
      </ul></li>`;
  }).join('');
}

/* ================= marks on the page ================= */
function renderMarks() {
  document.querySelectorAll('.mk.u').forEach(b => { const id = Number(b.dataset.mk.slice(1)), on = done.has(id); b.setAttribute('aria-pressed', on); b.textContent = on ? '✓ Understood' : 'Studying'; });
  document.querySelectorAll('[data-mk^="p"]').forEach(b => { const id = Number(b.dataset.mk.slice(1)), on = phys.has(id);
    if (b.classList.contains('mk')) { b.setAttribute('aria-pressed', on); b.textContent = on ? '✎ Physical card made' : 'Make physical card'; }
    else b.classList.toggle('made', on); });
  document.querySelectorAll('.sticky[data-card]').forEach(s => s.classList.toggle('is-made', phys.has(Number(s.dataset.card))));
  topics.forEach(t => {
    const k = t.cards.filter(c => done.has(c.id)).length, n = t.cards.length;
    document.querySelectorAll(`[data-tc="${t.id}"]`).forEach(e => { e.textContent = `${k} / ${n} understood`; });
    document.querySelectorAll(`[data-tcc="${t.id}"]`).forEach(e => { e.textContent = `${k}/${n}`; });
    const ul = document.querySelector(`[data-open="${t.id}"]`);
    if (ul) {
      const open = t.cards.filter(c => !done.has(c.id));
      ul.innerHTML = open.length ? open.map(c => `<li><a href="#c${c.id}">${c.title}</a> <span class="note-sm">${c.__loc}</span></li>`).join('')
        : `<li class="all-done">Nothing open: every passage here is marked understood.</li>`;
      if (typeof typeset === 'function' && ul.closest('.topic').dataset.typeset) typeset(ul);
    }
  });
  const n = masterCards.length, u = masterCards.filter(c => done.has(c.id)).length, p = masterCards.filter(c => phys.has(c.id)).length;
  const el = document.getElementById('prog');
  if (el) el.innerHTML = `<div class="row"><span>Understood</span><span><b>${u}</b> / ${n} · ${Math.round(u / (n || 1) * 100)}%</span></div>
    <div class="bar"><i class="u" style="width:${u / (n || 1) * 100}%"></i></div>
    <div class="row" style="margin-top:10px"><span>Physical cards</span><span><b>${p}</b> / ${n}</span></div>
    <div class="bar"><i class="p" style="width:${p / (n || 1) * 100}%"></i></div>`;
}

/* ================= interaction ================= */
function toast(msg) { const t = document.getElementById('toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('on'), 2000); }
function confetti(el, colors) {
  if (REDUCED || !el) return;
  const r = el.getBoundingClientRect();
  for (let i = 0; i < 14; i++) {
    const b = document.createElement('i'); b.className = 'bit';
    const a = Math.random() * Math.PI * 2, d = 30 + Math.random() * 50;
    b.style.cssText = `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2}px;background:${colors[i % colors.length]};--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d - 20}px;--r:${Math.random() * 360}deg`;
    document.body.appendChild(b); b.addEventListener('animationend', () => b.remove());
  }
}
/* plain text of a sticky, with the LaTeX source kept (KaTeX stores it in an annotation) */
function stickyText(s) {
  const c = s.querySelector('.body').cloneNode(true);
  c.querySelectorAll('.katex-display').forEach(k => { const a = k.querySelector('annotation'); k.replaceWith('\n$$' + (a ? a.textContent : '') + '$$\n'); });
  c.querySelectorAll('.katex').forEach(k => { const a = k.querySelector('annotation'); k.replaceWith('$' + (a ? a.textContent : '') + '$'); });
  c.querySelectorAll('.ln').forEach(l => l.prepend('\n'));
  return (s.querySelector('.kind').textContent + '\n' + c.textContent).replace(/[ \t]+/g, ' ').replace(/\n\s+/g, '\n').trim();
}
function copySticky(btn, e) {
  e.stopPropagation();
  const s = btn.closest('.sticky'), txt = stickyText(s);
  (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => toast('Copied, ready for a physical note'), () => toast('Copy did not work here: select the text instead'));
}
function openFocus(s, e) {
  if (e && e.target.closest('button, a')) return;
  if (document.querySelector('.focus')) return;
  const f = document.createElement('div'); f.className = 'focus';
  const clone = s.cloneNode(true); clone.classList.remove('rise', 'in'); clone.removeAttribute('onclick'); clone.removeAttribute('role');
  f.appendChild(clone);
  f.insertAdjacentHTML('beforeend', '<div class="hint">Copy it onto a physical note · tap outside or press Esc to close</div>');
  f.addEventListener('click', ev => { if (ev.target === f || ev.target.classList.contains('hint')) f.remove(); });
  document.body.appendChild(f);
}
function toggleRail(open) { document.getElementById('rail').classList.toggle('open', open); document.getElementById('scrim').classList.toggle('open', open); }
function printTopic(id) {
  typesetAll();
  document.querySelectorAll('.topic').forEach(t => t.classList.toggle('print-target', t.id === id));
  document.body.classList.add('print-one');
  const done = () => { document.body.classList.remove('print-one'); window.removeEventListener('afterprint', done); };
  window.addEventListener('afterprint', done);
  setTimeout(() => window.print(), 200);
}
window.addEventListener('beforeprint', () => typesetAll());

/* ================= math: typeset each topic when it comes near, all of it before printing ================= */
function typeset(root) {
  if (!window.renderMathInElement) return false;
  renderMathInElement(root, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false });
  return true;
}
function typesetTopic(sec) { if (sec.dataset.typeset) return; if (typeset(sec)) sec.dataset.typeset = '1'; }
function typesetAll() { document.querySelectorAll('.topic').forEach(typesetTopic); document.querySelectorAll('.rise').forEach(e => e.classList.add('in')); }

/* ================= boot ================= */
function boot() {
  document.getElementById('subjects').innerHTML = ALL_SUBJECTS.map(s => NB_SUBJECTS[s]
    ? `<a class="${s === SUBJECT ? 'cur' : ''}" href="notebook.html?s=${s}">${s}</a>`
    : `<a href="index.html" title="${s} is still a card deck">${s} <span class="deck">cards</span></a>`).join('');
  document.getElementById('cover-title').textContent = NB_SUBJECTS[SUBJECT].name;
  document.title = `${SUBJECT} notebook · Plates`;
  document.getElementById('toc').innerHTML = tocHtml();
  document.getElementById('doc').insertAdjacentHTML('beforeend', fixMath(topics.map(topicHtml).join('')));
  renderMarks();
  if (window.CardTime) document.getElementById('timer').innerHTML = CardTime.barHtml(deck[0]) + '<span class="ctime-of" id="ctime-of"></span>';
  setSync(syncState);

  /* math near the viewport */
  const mathIO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) typesetTopic(e.target); }), { rootMargin: '1500px 0px' });
  document.querySelectorAll('.topic').forEach(s => mathIO.observe(s));
  const waitKatex = () => { if (window.renderMathInElement) { document.querySelectorAll('.topic').forEach(s => { const r = s.getBoundingClientRect(); if (r.top < innerHeight + 1500 && r.bottom > -1500) typesetTopic(s); }); } else setTimeout(waitKatex, 60); };
  waitKatex();

  /* rise-in animation */
  const riseIO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); riseIO.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.rise').forEach(e => riseIO.observe(e));

  /* which passage is being read: drives the timer, the crumb and the sidebar */
  const passages = [...document.querySelectorAll('.passage')];
  const heads = [...document.querySelectorAll('.topic h2[id], .topic h3[id]')];
  let curCard = null, curTopic = null;
  function spy() {
    const line = innerHeight * 0.32;
    let p = null; for (const el of passages) { if (el.getBoundingClientRect().top <= line) p = el; else break; }
    let h = null; for (const el of heads) { if (el.getBoundingClientRect().top <= line) h = el; else break; }
    const sec = (h || p) && (h || p).closest('.topic');
    const tid = sec ? sec.id : topics[0].id;
    if (tid !== curTopic) {
      curTopic = tid;
      document.querySelectorAll('[data-toc]').forEach(li => li.classList.toggle('cur', li.dataset.toc === tid));
      const li = document.querySelector(`[data-toc="${tid}"]`); if (li && !document.getElementById('rail').matches(':hover')) li.scrollIntoView({ block: 'nearest' });
    }
    document.querySelectorAll('[data-sec]').forEach(a => a.classList.toggle('on', !!h && a.dataset.sec === h.id));
    const id = p && p.closest('.topic').id === tid ? Number(p.dataset.card) : null;
    if (id !== curCard) {
      curCard = id;
      const c = id ? cardById(id) : null;
      idx = c ? deck.indexOf(c) : 0;
      if (window.CardTime) CardTime.tick();
      const of = document.getElementById('ctime-of'); if (of) of.textContent = c ? c.__loc + ' ' + plain(shortTitle(c.title)) : '';
      try { localStorage.setItem('plates_nb_pos_v1', JSON.stringify({ s: SUBJECT, c: id, t: tid })); } catch (e) {}
    }
    const t = topics.find(x => x.id === tid);
    document.getElementById('crumb').innerHTML = `${SUBJECT} / <b>${t.n} ${esc(t.name)}</b>${h ? ' / ' + esc(plain(h.textContent)) : ''}`;
    const d = document.documentElement; document.getElementById('readbar').style.width = (scrollY / Math.max(1, d.scrollHeight - innerHeight) * 100) + '%';
  }
  let raf = 0; addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; spy(); }); }, { passive: true });
  /* card_time.js credits whatever deck[idx] is: with nothing in view yet there is no card to credit */
  deck = masterCards.slice();

  /* links: #c<id>, #<id>, #card-<id> reach a passage; #<topicId> reaches a topic */
  function go(hash, smooth) {
    let h = decodeURIComponent(String(hash || '').replace(/^#/, ''));
    if (!h) return false;
    const m = h.match(/^(?:c|card-)?(\d{3,})$/);
    const el = m ? document.getElementById('c' + m[1]) : document.getElementById(h);
    if (!el) return false;
    const sec = el.closest('.topic') || el; typesetTopic(sec);
    el.scrollIntoView({ behavior: smooth && !REDUCED ? 'smooth' : 'auto', block: 'start' });
    if (m) { el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash'); }
    setTimeout(spy, 400);
    return true;
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]'); if (!a) return;
    e.preventDefault(); history.pushState(null, '', a.getAttribute('href')); go(a.getAttribute('href'), true); toggleRail(false);
  });
  addEventListener('popstate', () => go(location.hash, true));
  let pos = null; try { pos = JSON.parse(localStorage.getItem('plates_nb_pos_v1') || 'null'); } catch (e) {}
  requestAnimationFrame(() => {
    if (!go(location.hash, false) && pos && pos.s === SUBJECT) go(pos.c ? '#c' + pos.c : '#' + pos.t, false);
    spy();
    setTimeout(() => { if (location.hash) go(location.hash, false); }, 700);   /* math changes heights: land again */
  });

  /* keyboard: T timer, D / P mark the passage being read, [ sidebar, Esc closes */
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { const f = document.querySelector('.focus'); if (f) f.remove(); closeSync(); toggleRail(false); return; }
    const t = e.target; if (t && /INPUT|TEXTAREA|SELECT/.test(t.tagName)) return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if ((e.key === 't' || e.key === 'T') && window.CardTime) CardTime.toggle();
    else if ((e.key === 'd' || e.key === 'D') && curCard) toggleMark(curCard, 'u', document.querySelector(`[data-mk="u${curCard}"]`));
    else if ((e.key === 'p' || e.key === 'P') && curCard) toggleMark(curCard, 'p', document.querySelector(`[data-mk="p${curCard}"]`));
    else if (e.key === 'Enter' && t && t.classList && t.classList.contains('sticky')) openFocus(t);
  });

  syncNow();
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

/* Auto-update when a newer notebook.html (its ?v= data versions) is published */
(function () {
  if (location.protocol === 'file:') return;
  let base = null, busy = false;
  const sig = t => (t.match(/<script[^>]+src="[^"]+"/g) || []).join('|');
  async function check() {
    if (busy) return; busy = true;
    try { const r = await fetch(location.pathname + '?_=' + Date.now(), { cache: 'no-store' }); const now = sig(await r.text()); if (base === null) base = now; else if (now !== base) location.reload(); }
    catch (e) {} finally { busy = false; }
  }
  check(); setInterval(check, 60000);
})();
