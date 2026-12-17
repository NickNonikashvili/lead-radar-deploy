/* Renders the Mutant Reveal previews frame by frame and encodes them with ffmpeg.
 *   node render_previews.js                      all six levels -> ../1_Preview_Videos/*.mp4
 *   node render_previews.js run legend           only these (levels render three at a time, one browser page each)
 *   node render_previews.js --stills run:1.2,3.5 single frames -> ./stills/run_1.20.png (for checking)
 * Needs Playwright (Chromium) and ffmpeg. Writes timelines.json next to this file. */
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..');
const NAMES = { pop: '1_Pop_Uncommon', shine: '2_Shine_Epic', climb: '3_Climb_Mythic', run: '4_Run_Chromatic', legend: '5_Legend_Eternal',
  glitch: '6_Glitch_Tier12' };
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.ttf': 'font/ttf' };
const FPS = 30;

function serve() {
  const srv = http.createServer((req, res) => {
    const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  });
  return new Promise(r => srv.listen(0, '127.0.0.1', () => r(srv)));
}

(async () => {
  const args = process.argv.slice(2);
  const srv = await serve();
  const port = srv.address().port;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', e.message));
  await page.goto(`http://127.0.0.1:${port}/tools/reveal_preview.html`);
  await page.waitForFunction('window.READY === true', null, { timeout: 60000 });
  fs.writeFileSync(path.join(__dirname, 'timelines.json'), await page.evaluate('dumpTimelines()'));
  if (args[0] === '--stills') {
    const dir = path.join(__dirname, 'stills'); fs.mkdirSync(dir, { recursive: true });
    for (const spec of args.slice(1)) {
      const [lv, times] = spec.split(':');
      for (const t of times.split(',').map(Number)) {
        await page.evaluate(([l, tt]) => renderAt(l, tt), [lv, t]);
        await page.screenshot({ path: path.join(dir, `${lv}_${t.toFixed(2)}.png`) });
      }
    }
  } else {
    const queue = (args.length ? args : Object.keys(NAMES)).slice();
    const outDir = path.join(ROOT, '1_Preview_Videos'); fs.mkdirSync(outDir, { recursive: true });
    const worker = async () => {
      const pg = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
      pg.on('pageerror', e => console.error('page error:', e.message));
      await pg.goto(`http://127.0.0.1:${port}/tools/reveal_preview.html`);
      await pg.waitForFunction('window.READY === true', null, { timeout: 60000 });
      for (let lv; (lv = queue.shift());) {
        const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reveal-'));
        const dur = await pg.evaluate(l => sceneDuration(l), lv);
        const n = Math.round(dur * FPS);
        for (let i = 0; i <= n; i++) {
          await pg.evaluate(([l, tt]) => renderAt(l, tt), [lv, i / FPS]);
          await pg.screenshot({ path: path.join(tmp, `f_${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 });
        }
        const out = path.join(outDir, NAMES[lv] + '.mp4');
        execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(tmp, 'f_%04d.jpg'),
          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out]);
        fs.rmSync(tmp, { recursive: true, force: true });
        console.log('wrote', out, `${dur.toFixed(2)} s`);
      }
      await pg.close();
    };
    await Promise.all([worker(), worker(), worker()]);
  }
  await browser.close();
  srv.close();
})();
