// Renders index.html to Katherine-Lin-Portfolio.pdf (and optional page previews).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  await p.goto('file://' + path.join(__dirname, 'index.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  if (process.argv[2]) {
    const n = await p.$$eval('.page', e => e.length);
    for (let i = 0; i < n; i++) {
      const el = (await p.$$('.page'))[i];
      await el.screenshot({ path: path.join(process.argv[2], `p${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await p.pdf({ path: path.join(__dirname, 'Katherine-Lin-Portfolio.pdf'), width: '1600px', height: '1000px', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
