// node shoot.js [name ...]  -> renders html/*.html to png/<name>.png at 1920x1080
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(__dirname, 'html');
  const want = process.argv.slice(2);
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html') && (!want.length || want.some(w => f.includes(w))));
  fs.mkdirSync(path.join(__dirname, 'png'), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  for (const f of files) {
    await page.goto('file://' + path.join(dir, f));
    await page.waitForLoadState('networkidle');
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    await page.screenshot({ path: path.join(__dirname, 'png', f.replace('.html', '.png')) });
    console.log('shot', f);
  }
  await browser.close();
})();
