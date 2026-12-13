// Applies the rebuilt minicourse pages (out/minicourse/*.html) to systeme. Run from a systeme.io tab.
// await mcApply({commit, which:'sales'|'welcome'|'checkout', dry})
async (o) => {
  const base = 'https://raw.githubusercontent.com/virgoalone81/claude-code-projects/' + o.commit + '/mbm-site/';
  const get = async (p) => { const r = await fetch(base + p); if (!r.ok) throw new Error('fetch ' + r.status + ' ' + p); const t = await r.text(); if (t.length < 400) throw new Error('short ' + p); return t };
  const PIDS = { sales: 47204397, checkout: 47204398, welcome: 47204400 };
  const pid = PIDS[o.which];
  const v = await fetch('/dashboard/editor/api/page/' + pid + '/edit').then(r => r.json());
  const raw = typeof v.page.content == 'string' ? v.page.content : JSON.stringify(v.page.content);
  const c = JSON.parse(raw), E = c.entities, all = Object.values(E);
  const sale = await get('coupon72.js');
  const zero = { paddingTop: 0, paddingLeft: 0, paddingRight: 0, paddingBottom: 0 };
  const order = []; (function walk(id) { order.push(E[id]); (E[id].childIds || []).forEach(walk) })(all.find(e => e.type == 'Body').id);
  const raws = order.filter(e => e.type == 'RawHtml');
  const info = { pid, which: o.which };
  if (o.which == 'sales' || o.which == 'welcome') {
    const html = await get('out/minicourse/' + o.which + '.html');
    raws[0].html = html + (o.which == 'sales' ? '\n' + sale : '');
    raws.slice(1).forEach(r => r.html = '');
    all.filter(e => e.type == 'Section').forEach(s => { s.backgroundColor = 'rgba(16, 13, 8, 1)'; s.padding = zero; s.mobilePadding = zero; s.contentWidth = 'fullPage' });
    if (o.which == 'sales') c.seo = Object.assign({}, c.seo, { title: 'Get Heard and Paid: the minicourse for artists without a label | Music Biz Manifesto', description: 'A 7-module minicourse that takes you from songs on your hard drive to a one-page plan for your next 30 days. One payment. Yours to keep.', index: true });
    info.raws = raws.length;
  } else {
    const [top, getb, how, sec, skin] = await Promise.all(['co-top', 'co-get', 'co-how', 'co-secure'].map(k => get('out/minicourse/' + k + '.html')).concat([get('out/skin/native-skin.html')]));
    const find = (re) => raws.find(r => re.test(r.html || ''));
    const t = raws[0], g = find(/What you get/), h = find(/How it works/), s = find(/YOUR PAYMENT IS SECURE|Your payment is secure/i);
    if (!t || !g || !h || !s) throw new Error('checkout blocks not found ' + [!!t, !!g, !!h, !!s]);
    t.html = top + '\n' + sale; g.html = getb; h.html = how; s.html = sec;
    const secs = order.filter(e => e.type == 'Section');
    secs[0].backgroundColor = 'rgba(16, 13, 8, 1)'; secs[0].padding = zero; secs[0].mobilePadding = zero; secs[0].contentWidth = 'fullPage';
    secs.slice(1).forEach(x => { x.backgroundColor = 'rgba(251, 248, 241, 1)'; x.padding = { paddingTop: 30, paddingLeft: 16, paddingRight: 16, paddingBottom: 40 }; x.mobilePadding = { paddingTop: 20, paddingLeft: 10, paddingRight: 10, paddingBottom: 30 } });
    const hd = all.find(e => e.type == 'Headline');
    if (hd) hd.content = '<h2 dir="ltr"><strong>Where should I send your login?</strong></h2>';
    c.tracking = Object.assign({}, c.tracking || {}, { headerCode: skin.split('__HERO__').join(hd ? hd.htmlAttrId : 'none') });
    const pb = all.find(e => e.type == 'PaymentButton');
    info.pb = pb && JSON.stringify(pb).match(/"text":"[^"]{0,60}/)?.[0];
  }
  if (o.dry) { window.__mcDry = c; return info }
  await new Promise((ok, bad) => { const q = indexedDB.open('mbm_backups', 1); q.onupgradeneeded = () => q.result.createObjectStore('pages'); q.onsuccess = () => { const tx = q.result.transaction('pages', 'readwrite'); const st = tx.objectStore('pages'); const k = 'mc_' + pid + '_before_rebuild'; const g = st.get(k); g.onsuccess = () => { if (!g.result) st.put(raw, k) }; tx.oncomplete = ok; tx.onerror = () => bad(tx.error) }; q.onerror = () => bad(q.error) });
  const r = await fetch('/dashboard/editor/api/page/' + pid + '/save/v2', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: JSON.stringify(c), locale: v.page.locale || 'en' }) });
  info.save = r.status; return info;
}
