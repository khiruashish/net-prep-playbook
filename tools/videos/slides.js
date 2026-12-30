// Draws one picture for each spoken line. Usage: node slides.js unit.json out-folder
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const d = JSON.parse(fs.readFileSync(process.argv[2])), out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 720 } }), bad = [];
  p.on('pageerror', e => bad.push(e.message));
  await p.goto('file://' + path.join(__dirname, 'slides.html')); await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load()))); await p.evaluate(x => init(x), d);
  const shot = n => p.screenshot({ path: `${out}/${String(n).padStart(5, '0')}.png` }); let small = [];
  for (const s of d.slides) {
    await p.evaluate(x => { S = x; frame(x) }, s);
    if (s.kind === 'dia') { const k = await p.evaluate(() => dia(S)); if (k < .8) small.push(s.head + ' ' + k.toFixed(2)); await shot(s.seg) }
    else if (s.kind === 'pic') { await p.evaluate(() => pic(S)); await shot(s.seg) }
    else if (s.kind !== 'card') { await p.evaluate(() => big(S)); if (s.seg2 !== undefined) { await p.evaluate(n => step(n), s.seg); await shot(s.seg); await p.evaluate(n => step(n), s.seg2); await shot(s.seg2) } else await shot(s.seg) }
    else {
      const n = await p.evaluate(() => { PG = pages(S); return PG.length });
      for (let i = 0; i < n; i++) {
        const segs = await p.evaluate(i => { draw(S, PG[i], i); return PG[i].flatMap(b => b.items.map(x => x.seg)) }, i);
        if (!i && s.hs !== null) { await p.evaluate(n => step(n), s.hs); await shot(s.hs) }
        for (const g of segs) { await p.evaluate(n => step(n), g); await shot(g) }
        if (await p.evaluate(() => document.getElementById('c').getBoundingClientRect().bottom > 690)) bad.push('too tall: ' + s.head);
      }
    }
  }
  const miss = d.segs.map((_, i) => i).filter(i => !fs.existsSync(`${out}/${String(i).padStart(5, '0')}.png`));
  console.log(`unit ${d.n}: ${d.segs.length} pictures; missing ${miss}; small diagrams ${small}; problems ${bad}`); await b.close();
})();
