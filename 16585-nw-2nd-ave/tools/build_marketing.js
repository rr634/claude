// Renders the print files in marketing/ to PDF (and PNG previews).
// Usage: python3 tools/build_onepagers.py && node tools/build_marketing.js
const { chromium } = require('playwright');
const path = require('path');
const dir = path.resolve(__dirname, '..', 'marketing');
(async () => {
  const b = await chromium.launch();
  for (const k of ['medical', 'office']) {
    const p = await b.newPage({ viewport: { width: 1056, height: 816 } });
    await p.goto('file://' + path.join(dir, `one-pager-${k}.html`)); await p.waitForTimeout(600);
    await p.pdf({ path: path.join(dir, `16585-Suite300-OnePager-${k === 'medical' ? 'Medical' : 'Office'}.pdf`), width: '11in', height: '8.5in', printBackground: true, preferCSSPageSize: true });
    await p.screenshot({ path: path.join(dir, `16585-Suite300-OnePager-${k === 'medical' ? 'Medical' : 'Office'}.png`) });
    await p.close();
  }
  const s = await b.newPage({ viewport: { width: 96 * 96, height: 48 * 96 }, deviceScaleFactor: 0.25 });
  await s.goto('file://' + path.join(dir, 'sign.html')); await s.waitForTimeout(600);
  await s.pdf({ path: path.join(dir, '16585-Suite300-Sign-96x48in.pdf'), width: '96in', height: '48in', printBackground: true, preferCSSPageSize: true });
  await s.screenshot({ path: path.join(dir, '16585-Suite300-Sign-preview.png') });
  await b.close();
})();
