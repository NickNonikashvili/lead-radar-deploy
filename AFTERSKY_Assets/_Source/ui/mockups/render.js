// Renders the AFTERSKY UI mockups (HTML -> PNG) with Playwright.
// node render.js [nameFilter]
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const OUT = '/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/Mockups/';
const HTML = path.join(__dirname, 'html');

const pages = [];
const add = (m) => { for (const k of Object.keys(m)) if (typeof m[k] === 'function') pages.push(m[k]); };
add(require('./pages_hud'));
try { add(require('./pages_menus')); } catch (e) { if (!/Cannot find module '.\/pages_menus'/.test(e.message)) throw e; }
try { add(require('./pages_style')); } catch (e) { if (!/Cannot find module '.\/pages_style'/.test(e.message)) throw e; }

(async () => {
  fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(HTML, { recursive: true });
  const filter = process.argv[2];
  const browser = await chromium.launch();
  for (const fn of pages) {
    if (fn.length > 0) continue;
    const p = fn();
    if (!p || !p.name) continue;
    if (filter && !p.name.toLowerCase().includes(filter.toLowerCase())) continue;
    const file = path.join(HTML, p.name + '.html');
    fs.writeFileSync(file, p.html);
    const ctx = await browser.newContext({ viewport: { width: p.w, height: p.h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    await page.goto('file://' + file);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    await page.screenshot({ path: OUT + p.name + '.png' });
    await ctx.close();
    console.log('rendered', p.name);
  }
  await browser.close();
})();
