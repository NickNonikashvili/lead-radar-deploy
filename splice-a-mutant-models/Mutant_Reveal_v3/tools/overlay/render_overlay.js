/* node render_overlay.js TIMELINE.json OUTDIR [R] [t1,t2 for stills]
 * Draws the 2D end-card UI for every frame of one level as transparent PNGs (OUTDIR/o_0000.png ...). */
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = __dirname;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const [tlPath, outDir, Rarg, stills] = process.argv.slice(2);
(async () => {
  const srv = http.createServer((req, res) => {
    const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto(`http://127.0.0.1:${srv.address().port}/card_overlay.html`);
  await page.waitForFunction('window.READY === true');
  const tl = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  if (Rarg) tl.R = Number(Rarg);
  fs.mkdirSync(outDir, { recursive: true });
  const times = stills ? stills.split(',').map(Number) : Array.from({ length: tl.frames }, (_, i) => i / 30);
  for (let i = 0; i < times.length; i++) {
    const url = await page.evaluate(([a, b]) => frame(a, b), [tl, times[i]]);
    const name = stills ? `ov_${times[i].toFixed(2)}.png` : `o_${String(i).padStart(4, '0')}.png`;
    fs.writeFileSync(path.join(outDir, name), Buffer.from(url.split(',')[1], 'base64'));
  }
  await browser.close(); srv.close();
  console.log('overlay', times.length, 'frames ->', outDir);
})();
