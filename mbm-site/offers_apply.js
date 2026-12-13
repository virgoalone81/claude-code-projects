// Applies a rebuilt one-time offer page (out/offers/<key>.html) to a systeme.io upsell/downsell page.
// Keeps systeme's own one-click buttons; restyles them gold/muted and stacks them; adds the footer block after them.
// Usage (from a systeme.io tab): await applyOffer({pid, key, commit, agree, disagree, seo, dry})
async (o) => {
  const base = 'https://raw.githubusercontent.com/virgoalone81/claude-code-projects/' + o.commit + '/mbm-site/out/offers/';
  const get = async (u) => { const r = await fetch(u); if (!r.ok) throw new Error('fetch ' + r.status + ' ' + u.split('/').pop()); const t = await r.text(); if (t.length < 1000) throw new Error('short ' + u); return t };
  const [main, foot] = await Promise.all([get(base + o.key + '.html'), get(base + 'foot.html')]);
  const v = await fetch('/dashboard/editor/api/page/' + o.pid + '/edit').then(r => r.json());
  const raw = typeof v.page.content == 'string' ? v.page.content : JSON.stringify(v.page.content);
  const c = JSON.parse(raw);
  const E = c.entities, all = Object.values(E);
  const ag = all.find(e => e.type == 'UpsellAgreeButton'), dg = all.find(e => e.type == 'UpsellDisagreeButton');
  if (!ag || !dg) throw new Error('no upsell buttons on ' + o.pid);
  const agCol = E[ag.parentId], dgCol = E[dg.parentId];
  const row = E[agCol.parentId];
  const mainCol = E[row.parentId];
  if (!mainCol || mainCol.type != 'Column') throw new Error('unexpected layout');
  const info = { pid: o.pid, key: o.key };
  // 1. dark sections, no padding
  all.filter(e => e.type == 'Section').forEach(s => {
    s.backgroundColor = 'rgba(16, 13, 8, 1)'; s.background = { backgroundRepeat: 'no-repeat' };
    delete s.backgroundImage; delete s.backgroundFileId;
    s.padding = { paddingTop: 0, paddingLeft: 0, paddingRight: 0, paddingBottom: 0 };
    s.mobilePadding = { paddingTop: 0, paddingLeft: 0, paddingRight: 0, paddingBottom: 0 };
    s.contentWidth = 'fullPage';
  });
  // 2. main block = first RawHtml in the main column
  const kids = mainCol.childIds.map(id => E[id]);
  const raws = kids.filter(e => e.type == 'RawHtml');
  if (!raws.length) throw new Error('no RawHtml');
  raws[0].html = main;
  // 3. footer block after the button row (reuse a second RawHtml if present)
  const css = foot.split('__AGREE__').join(ag.htmlAttrId).split('__DISAGREE__').join(dg.htmlAttrId).split('__ROW__').join(row.htmlAttrId);
  let f = raws[1];
  if (!f) {
    const id = crypto.randomUUID();
    f = { id, type: 'RawHtml', html: '', parentId: mainCol.id, htmlAttrId: 'rawhtml-' + id.slice(0, 8) };
    E[id] = f;
  }
  f.html = css;
  mainCol.childIds = mainCol.childIds.filter(id => id != f.id && id != row.id && !(E[id].type == 'RawHtml' && E[id] !== raws[0]));
  const at = mainCol.childIds.indexOf(raws[0].id);
  mainCol.childIds.splice(at + 1, 0, row.id, f.id);
  raws.slice(2).forEach(r => { r.html = '' });
  // 4. agree column first
  row.childIds = [agCol.id, ...row.childIds.filter(id => id != agCol.id)];
  // 5. native buttons
  Object.assign(ag, {
    text: o.agree, background: 'rgba(212, 175, 55, 1)', textColor: 'rgba(35, 26, 3, 1)',
    border: { type: 'none', color: 'rgba(0, 0, 0, 0)', style: 'solid', width: 0, radius: { borderTopLeftRadius: 4, borderTopRightRadius: 4, borderBottomLeftRadius: 4, borderBottomRightRadius: 4 } },
    boxShadow: '0px 16px 40px 0px rgba(212, 175, 55, 0.25)', mobileBoxShadow: '0px 10px 26px 0px rgba(212, 175, 55, 0.22)',
    width: '100%', mobileWidth: '100%', alignSelf: 'center', textFontSize: 16, mobileTextFontSize: 15, lineHeight: 22,
    padding: { paddingTop: 20, paddingLeft: 24, paddingRight: 24, paddingBottom: 20 },
    mobilePadding: { paddingTop: 18, paddingLeft: 14, paddingRight: 14, paddingBottom: 18 },
    margin: { marginTop: 0, marginLeft: 0, marginRight: 0, marginBottom: 0 },
    subText: o.sub || 'It goes on the order you just placed', subTextColor: 'rgba(35, 26, 3, 0.75)', subTextFontSize: 13,
  });
  Object.assign(dg, {
    text: o.disagree, background: 'rgba(0, 0, 0, 0)', textColor: 'rgba(140, 132, 111, 1)',
    border: { type: 'none', color: 'rgba(0, 0, 0, 0)', style: 'solid', width: 0, radius: { borderTopLeftRadius: 0, borderTopRightRadius: 0, borderBottomLeftRadius: 0, borderBottomRightRadius: 0 } },
    boxShadow: 'none', mobileBoxShadow: 'none', width: '100%', mobileWidth: '100%', alignSelf: 'center',
    textFontSize: 15, mobileTextFontSize: 14, lineHeight: 20, subText: '',
    padding: { paddingTop: 12, paddingLeft: 12, paddingRight: 12, paddingBottom: 12 },
    margin: { marginTop: 4, marginLeft: 0, marginRight: 0, marginBottom: 30 },
  });
  // 6. SEO
  c.seo = Object.assign({}, c.seo || {}, { title: o.seo, index: false });
  info.agree = ag.htmlAttrId; info.row = row.htmlAttrId; info.kids = mainCol.childIds.map(id => E[id].type).join(',');
  if (o.dry) { window.__offerDry = c; return info }
  // backup the original page JSON once, in IndexedDB (localStorage is full)
  await new Promise((ok, bad) => { const q = indexedDB.open('mbm_backups', 1); q.onupgradeneeded = () => q.result.createObjectStore('pages');
    q.onerror = () => bad(q.error); q.onsuccess = () => { const db = q.result, tx = db.transaction('pages', 'readwrite'), st = tx.objectStore('pages');
      const k = 'offer_' + o.pid; const g = st.get(k); g.onsuccess = () => { if (!g.result) st.put(raw, k) }; tx.oncomplete = () => ok(); tx.onerror = () => bad(tx.error) } });
  const r = await fetch('/dashboard/editor/api/page/' + o.pid + '/save/v2', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: JSON.stringify(c), locale: v.page.locale || 'en' }) });
  info.save = r.status;
  return info;
}
