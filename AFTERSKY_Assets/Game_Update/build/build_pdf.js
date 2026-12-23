// node build_pdf.js : UPDATE_RULES.md -> UPDATE_RULES.pdf (HTML made by python-markdown, printed by Chromium)
const cp = require('child_process'), path = require('path'), fs = require('fs'); const { chromium } = require('playwright');
const D = path.join(__dirname, '..', '1_UPDATE_RULES'), md = path.join(D, 'UPDATE_RULES.md');
const body = cp.execFileSync('python3', ['-c', 'import markdown,sys;print(markdown.markdown(open(sys.argv[1],encoding="utf8").read().replace("- [ ]","- &#9744;"),extensions=["tables","fenced_code","sane_lists"]))', md], { maxBuffer: 1e8 }).toString();
const img = (f, c) => `<figure><img src="file://${path.join(D, '..', f)}"><figcaption>${c}</figcaption></figure>`;
const html = `<!doctype html><meta charset=utf-8><style>
@page{size:A4;margin:16mm 15mm 18mm}body{font:10.2px/1.5 Inter,"DejaVu Sans",sans-serif;color:#1d1f26;margin:0}
h1{font-size:28px;margin:0 0 8px}h2{font-size:18px;margin:26px 0 8px;padding-top:6px;border-top:2px solid #d9a441;break-after:avoid}h3{font-size:14px}hr{display:none}
table{border-collapse:collapse;width:100%;margin:8px 0 14px}th{text-align:left;background:#22242e;color:#fff;font-weight:600}td,th{padding:4px 7px;border-bottom:1px solid #dcdde3;vertical-align:top}tr{break-inside:avoid}
td:first-child{white-space:nowrap;font-weight:600}code{background:#eef0f4;border-radius:3px;padding:0 3px;font-size:9.4px}pre{background:#eef0f4;padding:10px;border-radius:6px}pre code{padding:0}
figure{margin:10px 0;break-inside:avoid}figure img{width:100%;border-radius:6px}figcaption{color:#666;font-size:9px;margin-top:3px}li{margin:3px 0}</style>` +
  body.replace('</h1>', '</h1>' + img('4_SCREENS/02_title.jpg', 'The title screen (drawn from the script)'))
    .replace(/(<h2>3\. )/, img('4_SCREENS/03_settings_graphics.jpg', 'Settings') + img('4_SCREENS/09_pause.jpg', 'Pause menu') + '$1')
    .replace(/(<p><strong>Mission creatures)/, img('1_UPDATE_RULES/scale_charts/beasts.png', 'Beasts at their new size beside a person') + '$1');
(async () => { const t = path.join(D, '.t.html'); fs.writeFileSync(t, html); const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + t, { waitUntil: 'load' });
  await p.pdf({ path: path.join(D, 'UPDATE_RULES.pdf'), format: 'A4', printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888"><span class="pageNumber"></span> / <span class="totalPages"></span></div>', margin: { top: '16mm', bottom: '18mm', left: '15mm', right: '15mm' } }); await b.close(); fs.unlinkSync(t); })();
