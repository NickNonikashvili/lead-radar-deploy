// Screenshot every page in a folder. Default: phone size 844 x 390 points at 2x.
// A page with <meta name="shot" content="W H transparent"> is shot at W x H pixels (1x) with no background (icons).
//   node shoot_v06.js <html dir> <out dir>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [htmlDir, outDir] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const files = fs.readdirSync(htmlDir).filter(f => f.endsWith('.html')).sort();
  for (const f of files) {
    const src = fs.readFileSync(path.resolve(htmlDir, f), 'utf8');
    const m = src.match(/<meta name='shot' content='(\d+) (\d+)( transparent)?'>/);
    const vp = m ? { width: +m[1], height: +m[2] } : { width: 844, height: 390 };
    const page = await browser.newPage({ viewport: vp, deviceScaleFactor: m ? 1 : 2 });
    await page.goto('file://' + path.resolve(htmlDir, f));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    const out = path.join(outDir, f.replace('.html', '.png'));
    await page.screenshot({ path: out, omitBackground: !!(m && m[3]) });
    await page.close();
    console.log('wrote', out);
  }
  await browser.close();
})();
