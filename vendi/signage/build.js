// node vendi/signage/build.js  -> PDFs + PNG previews
const { chromium } = require('playwright'); const path = require('path');
const d = __dirname;
const jobs = [
  ['banner-96x48.html', 96, 48, 'Vendi-Banner-96x48in'],
  ['door-decal-24x36.html', 24, 36, 'Vendi-Door-Decal-24x36in'],
  ['yard-sign-24x18.html', 24, 18, 'Vendi-Residential-Yard-Sign-24x18in'],
];
(async () => { const b = await chromium.launch();
  for (const [f, w, h, out] of jobs) {
    const p = await b.newPage({ viewport: { width: w * 96, height: h * 96 }, deviceScaleFactor: w > 50 ? 0.25 : 0.5 });
    await p.goto('file://' + path.join(d, f)); await p.waitForTimeout(600);
    await p.pdf({ path: path.join(d, out + '.pdf'), width: w + 'in', height: h + 'in', printBackground: true, preferCSSPageSize: true });
    await p.screenshot({ path: path.join(d, out + '-preview.png') }); await p.close(); }
  await b.close(); })();
