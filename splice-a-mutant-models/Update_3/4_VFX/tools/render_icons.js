// Render every <svg id=...> in _icons.html to ../icons/<folder>/<id>.png (512 px, transparent).
//   node render_icons.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const here = __dirname;
  const root = path.join(here, '..', 'icons');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 600, height: 600 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(here, '_icons.html'));
  await page.evaluate(() => document.fonts.ready);
  const divs = await page.$$('div[data-folder]');
  for (const d of divs) {
    const folder = await d.getAttribute('data-folder');
    const svg = await d.$('svg');
    const id = await svg.getAttribute('id');
    fs.mkdirSync(path.join(root, folder), { recursive: true });
    await svg.screenshot({ path: path.join(root, folder, id + '.png'), omitBackground: true });
  }
  console.log('rendered', divs.length);
  await browser.close();
})();
