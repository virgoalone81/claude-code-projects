// Renders the roundup answer cards (same design as round 1). Run: node render.js cards.json outdir
const fs = require('fs'), path = require('path');
const { chromium } = require(path.join(__dirname, '../../mbm-guides/node_modules/playwright'));
const { CHROME } = require(path.join(__dirname, '../../mbm-guides/render-check.js'));
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const [,, dataFile, outDir] = process.argv;
const data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));
const css = fs.readFileSync(path.join(__dirname, 'card.css'), 'utf8');
fs.mkdirSync(outDir, { recursive: true });
function html(c, g) {
  const D = 186; // photo circle inside the ring
  const [cx, cy, cs] = c.crop, k = D / cs;
  const img = 'file://' + path.resolve(path.dirname(dataFile), c.photo);
  const ph = `background-image:url('${img}');background-size:${(c.w*k).toFixed(1)}px ${(c.h*k).toFixed(1)}px;background-position:${(-cx*k).toFixed(1)}px ${(-cy*k).toFixed(1)}px`;
  const [l1, l2] = g.footer;
  const foot = !c.site ? `${esc(l1)}<br>${esc(l2)}` : c.site.length > 28 ? `${esc(l1)}<br>${esc(l2)} ·<br><b>${esc(c.site)}</b>` : `${esc(l1)}<br>${esc(l2)} · <b>${esc(c.site)}</b>`;
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
<div class="card" style="--ring:${g.ring};--halo:${g.halo};--qs:${c.qs||34}px">
<div class="eyebrow">${esc(g.eyebrow)}</div>
<h1>${esc(g.h1a)} <em>${esc(g.h1b)}</em></h1>
<div class="who"><div class="ring"><div class="ph" style="${ph}"></div></div>
<div class="id"><div class="name" style="${c.nameSize?`font-size:${c.nameSize}px`:''}">${esc(c.name)}</div><div class="cred">${esc(c.cred)}</div></div></div>
${c.pull ? `<div class="pull">${esc(c.pull)}</div>` : ''}
<div class="label">${esc(c.label)}</div>
<div class="quote">${c.answer.map(p => `<p>${esc(p)}</p>`).join('')}</div>
<div class="spacer"></div>
<div class="foot"><div class="l">${foot}</div><div class="r">musicbizmanifesto.com</div></div>
</div></body></html>`;
}
(async () => {
  const browser = await chromium.launch({ executablePath: CHROME });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const c of data.cards) {
    const f = path.join(outDir, `roundup-${c.slug}.html`);
    fs.writeFileSync(f, html(c, data.global));
    await page.goto('file://' + path.resolve(f));
    await page.evaluate(() => document.fonts.ready);
    // shrink a long name until it fits on one line (never below 40px)
    await page.evaluate(() => { const n = document.querySelector('.name'), id = document.querySelector('.id');
      const max = 1080 - 96 - id.getBoundingClientRect().left; n.style.whiteSpace = 'nowrap';
      let s = parseFloat(getComputedStyle(n).fontSize);
      while (s > 42 && n.scrollWidth > max) { s -= 1; n.style.fontSize = s + 'px'; }
      if (n.scrollWidth > max) { n.style.whiteSpace = 'normal'; n.style.fontSize = '50px'; } });
    const el = await page.$('.card'), box = await el.boundingBox();
    await page.setViewportSize({ width: 1080, height: Math.ceil(box.height) });
    const out = path.join(outDir, `roundup-${c.slug}.jpg`);
    await el.screenshot({ path: out, type: 'jpeg', quality: 90 });
    console.log(out, 1080, Math.ceil(box.height));
    await page.setViewportSize({ width: 1080, height: 1350 });
  }
  await browser.close();
})();
