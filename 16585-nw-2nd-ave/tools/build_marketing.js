// Renders the print files in marketing/ to PDF (and PNG previews).
// Usage: node tools/build_marketing.js
const { chromium } = require('playwright');
const path = require('path');
const dir = path.resolve(__dirname, '..', 'marketing');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, 'one-pager.html')); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(dir, '16585-Suite300-OnePager.pdf'), width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 816, height: 1056 });
  await p.screenshot({ path: path.join(dir, '16585-Suite300-OnePager.png'), scale: 'device' });
  await p.goto('file://' + path.join(dir, 'sign.html')); await p.waitForTimeout(500);
  await p.pdf({ path: path.join(dir, '16585-Suite300-Sign-96x48in.pdf'), width: '96in', height: '48in', printBackground: true, preferCSSPageSize: true });
  const s = await b.newPage({ viewport: { width: 96 * 96, height: 48 * 96 }, deviceScaleFactor: 0.25 });
  await s.goto('file://' + path.join(dir, 'sign.html')); await s.waitForTimeout(500);
  await s.screenshot({ path: path.join(dir, '16585-Suite300-Sign-preview.png') });
  await b.close();
})();
