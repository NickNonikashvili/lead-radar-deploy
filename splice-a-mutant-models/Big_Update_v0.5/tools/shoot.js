// Screenshot every mockup page at phone size (844 x 390 points, 2x pixels).
//   node shoot.js <html dir> <out dir>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [htmlDir, outDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 2 });
  const files = fs.readdirSync(htmlDir).filter(f => f.endsWith('.html')).sort();
  for (const f of files) {
    await page.goto('file://' + path.resolve(htmlDir, f));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    const out = path.join(outDir, f.replace('.html', '.png'));
    await page.screenshot({ path: out });
    console.log('wrote', out);
  }
  await browser.close();
})();
