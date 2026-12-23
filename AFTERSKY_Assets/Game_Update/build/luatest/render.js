// node render.js out_dir : runs the scripts in three device sizes and draws the interface they build
const fs = require('fs'), path = require('path'), cp = require('child_process');
const M = '/workspace/lead-radar-deploy/AFTERSKY_Assets/';
const IMG = { 'file:keyart': M + 'UI/LoadingScreen/Loading_KeyArt.png', 'file:logo': M + 'UI/LoadingScreen/Loading_Logo.png', 'file:star': M + 'UI/LoadingScreen/Loading_Star.png' };
for (let i = 1; i < 7; i++) IMG['file:keyart' + i] = M + `UI/LoadingScreen/KeyArt_Tiles/KeyArt_${i}.png`;
const WORLD = { '09': 'The_Rootwild', '10': 'The_Rootwild', '11': 'The_Drowned_Coast', '12': 'The_Skyfall_Isles' };
const out = path.resolve(process.argv[2] || 'shots'); fs.mkdirSync(out, { recursive: true });
const setup = fs.readFileSync('scenario.lua', 'utf8').split('-- join\n')[0];
const shots = fs.readFileSync('scenario_shots.lua', 'utf8');
const dump = fs.readFileSync('dump.lua', 'utf8');
const RUNS = [
  { tag: 'pc', w: 1920, h: 1080, pre: '' }, { tag: 'first', w: 1920, h: 1080, pre: 'first_', first: 1 },
  { tag: 'phone', w: 844, h: 390, pre: 'phone_', touch: 1 }, { tag: 'tablet', w: 1024, h: 768, pre: 'tablet_', touch: 1 },
].filter(r => !process.argv[3] || r.tag === process.argv[3]);
const FD = process.env.FONTS || ''; const FONT = [700, 900].map(w => `@font-face{font-family:Merriweather;font-weight:${w};src:url(file://${FD}/merriweather-latin-${w}-normal.woff2)}`).join('');
const px = (s, o) => s ? `calc(${s * 100}% + ${o}px)` : `${o}px`;
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const GUI = new Set(['Frame', 'TextLabel', 'TextButton', 'ImageLabel', 'ImageButton', 'ScrollingFrame', 'TextBox', 'CanvasGroup']);
const W = { Regular: 400, Medium: 500, SemiBold: 600, Bold: 700, ExtraBold: 800, Heavy: 900 };
function draw(n, flow, grow) {
  if (!GUI.has(n.ClassName) || n.Visible === false) return '';
  const k = c => n.kids.find(x => x.ClassName === c);
  const list = k('UIListLayout'), grid = k('UIGridLayout'), pad = k('UIPadding'), cor = k('UICorner'), str = k('UIStroke'), gra = k('UIGradient'), sc = k('UIScale');
  const [xs, xo, ys, yo] = n.Size || [0, 100, 0, 100], a = n.AnchorPoint || [0, 0], p = n.Position || [0, 0, 0, 0];
  const auto = n.AutomaticSize || 'None', s = [];
  const isText = /^Text/.test(n.ClassName);
  if (flow === 'grid') s.push('position:relative'); else {
    if (flow) s.push('position:relative', 'flex:none', `order:${n.LayoutOrder || 0}`); else if (grow && /Y/.test(auto)) s.push('position:relative'); else s.push('position:absolute', `left:${px(p[0], p[1])}`, `top:${px(p[2], p[3])}`);
    s.push(/X/.test(auto) ? `width:max-content;min-width:${px(xs, xo)}` : `width:${px(xs, xo)}`, /Y/.test(auto) ? `height:auto;min-height:${px(ys, yo)}` : `height:${px(ys, yo)}`);
  }
  let tf = ''; if (!flow && (a[0] || a[1])) tf += `translate(${-a[0] * 100}%,${-a[1] * 100}%) `; if (n.Rotation) tf += `rotate(${n.Rotation}deg) `;
  if (sc && sc.Scale !== undefined && sc.Scale !== 1) { tf += `scale(${sc.Scale})`; s.push(`transform-origin:${a[0] * 100}% ${a[1] * 100}%`); }
  if (tf) s.push('transform:' + tf);
  s.push(`z-index:${n.ZIndex ?? 1}`, 'isolation:isolate');
  if (n.GroupTransparency) s.push(`opacity:${1 - n.GroupTransparency}`);
  if (n.ClipsDescendants || n.ClassName === 'ScrollingFrame' || n.ClassName === 'CanvasGroup') s.push('overflow:hidden');
  const c = n.BackgroundColor3 || [163, 162, 165], al = 1 - (n.BackgroundTransparency ?? 0);
  if (gra) {     // Roblox multiplies the gradient with the background colour
    const cs = gra.Color || [[0, [255, 255, 255]], [1, [255, 255, 255]]], ts = gra.Transparency || [[0, 0], [1, 0]];
    const at = (seq, t) => { for (let i = 1; i < seq.length; i++) if (t <= seq[i][0]) { const [t0, v0] = seq[i - 1], [t1, v1] = seq[i], f = (t - t0) / (t1 - t0 || 1); return Array.isArray(v0) ? v0.map((x, j) => x + (v1[j] - x) * f) : v0 + (v1 - v0) * f; } return seq[seq.length - 1][1]; };
    const keys = [...new Set([...cs.map(x => x[0]), ...ts.map(x => x[0])])].sort((x, y) => x - y);
    s.push(`background:linear-gradient(${90 + (gra.Rotation || 0)}deg,${keys.map(t => { const m = at(cs, t); return `rgba(${c.map((v, i) => v * m[i] / 255).join(',')},${al * (1 - at(ts, t))}) ${t * 100}%`; }).join(',')})`);
  } else if (al > 0) s.push(`background:rgba(${c.join(',')},${al})`);
  if (cor) { const [rs, ro] = cor.CornerRadius || [0, 8]; s.push(`border-radius:${rs ? (rs >= .5 ? '9999px' : rs * 100 + '%') : ro + 'px'}`); }
  if (str) s.push(`box-shadow:0 0 0 ${str.Thickness || 1}px rgba(${(str.Color || [0, 0, 0]).join(',')},${1 - (str.Transparency || 0)})`);
  const pd = pad ? ['PaddingTop', 'PaddingRight', 'PaddingBottom', 'PaddingLeft'].map(x => (pad[x] || [0, 0])[1] + 'px') : null;
  let text = '';
  if (isText) {
    const f = n.FontFace || ['Gotham', 'Regular', 'Normal'], col = n.TextColor3 || [27, 42, 53];
    let str2 = n.Text || '', op = 1 - (n.TextTransparency || 0), cc = col;
    if (n.ClassName === 'TextBox' && !str2) { str2 = n.PlaceholderText || ''; cc = n.PlaceholderColor3 || col; }
    const X = { Left: 'flex-start', Right: 'flex-end', Center: 'center' }[n.TextXAlignment || 'Center'], Y = { Top: 'flex-start', Bottom: 'flex-end', Center: 'center' }[n.TextYAlignment || 'Center'];
    const st = `font:${f[2] === 'Italic' ? 'italic ' : ''}${W[f[1]] || 400} ${n.TextSize || 14}px/1.2 ${/Merri/.test(f[0]) ? 'Merriweather,serif' : 'Inter,sans-serif'};color:rgba(${cc.join(',')},${op});text-align:${(n.TextXAlignment || 'Center').toLowerCase()};white-space:${n.TextWrapped ? 'normal' : 'nowrap'};${n.TextTruncate && n.TextTruncate !== 'None' ? 'overflow:hidden;text-overflow:ellipsis;' : ''}`;
    s.push(`display:flex;justify-content:${X};align-items:${Y}`); if (pd) s.push('padding:' + pd.join(' '));
    text = `<span class="t" style="${st}">${esc(str2)}</span>`;
  }
  if (/^Image/.test(n.ClassName) && IMG[n.Image]) text = `<img src="file://${IMG[n.Image]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:${n.ScaleType === 'Crop' ? 'cover' : n.ScaleType === 'Fit' ? 'contain' : 'fill'};opacity:${1 - (n.ImageTransparency || 0)}">`;
  let kids = '';
  const vis = n.kids.filter(x => GUI.has(x.ClassName));
  if (list) {
    const H = list.FillDirection === 'Horizontal', al2 = { Left: 'flex-start', Right: 'flex-end', Center: 'center', Top: 'flex-start', Bottom: 'flex-end' };
    const ha = al2[list.HorizontalAlignment || 'Left'], va = al2[list.VerticalAlignment || 'Top'];
    s.push(`display:flex;flex-direction:${H ? 'row' : 'column'};gap:${(list.Padding || [0, 0])[1]}px;justify-content:${H ? ha : va};align-items:${H ? va : ha}`); if (pd) s.push('padding:' + pd.join(' '));
    kids = vis.map(x => draw(x, 'flex')).join('');
    if (n.CanvasPosition) kids = `<div style="display:flex;flex-direction:column;width:100%;margin-top:${-n.CanvasPosition[1]}px;gap:${(list.Padding || [0, 0])[1]}px">${kids}</div>`;
  } else if (grid) {
    const cz = grid.CellSize, cp2 = grid.CellPadding;
    s.push(`display:grid;grid-template-columns:repeat(${grid.FillDirectionMaxCells || 'auto-fill'},${cz[1]}px);grid-auto-rows:${cz[3]}px;gap:${cp2[3]}px ${cp2[1]}px;align-content:start`);
    kids = vis.sort((x, y) => (x.LayoutOrder || 0) - (y.LayoutOrder || 0)).map(x => draw(x, 'grid')).join('');
  } else if (pd && !isText) kids = `<div style="position:absolute;inset:${pd.join(' ')}">${vis.map(x => draw(x)).join('')}</div>`; else kids = vis.map(x => draw(x, undefined, /Y/.test(auto))).join('');
  return `<div data-n="${n.Name}" data-c="${n.ClassName}" style="${s.join(';')}">${text}${kids}</div>`;
}
(async () => {
  const { chromium } = require('playwright'); const b = await chromium.launch(); const problems = [];
  await Promise.all(RUNS.map(async r => {
    const inj = `PRE = "${r.pre}" FIRST = ${!!r.first} TOUCH = ${!!r.touch}\nMockCamera.__props.ViewportSize = Vector2.new(${r.w}, ${r.h})\n${r.touch ? 'MockServices.UserInputService.__props.PreferredInput = Enum.PreferredInput.Touch MockServices.UserInputService.__props.KeyboardEnabled = false\n' : ''}`;
    const f = `.shots_${r.tag}.lua`; fs.writeFileSync(f, inj + dump + setup + shots.replace('--INCLUDE-SETUP', ''));
    const res = await new Promise(ok => cp.execFile('node', ['run.js', f], { maxBuffer: 1 << 28 }, (e, o) => ok(o))); fs.unlinkSync(f);
    for (const line of res.split('\n')) if (!line.startsWith('DUMP ')) { if (line.trim()) console.log(r.tag, line.slice(0, 400)); }
    const pg = await b.newPage({ viewport: { width: r.w, height: r.h }, deviceScaleFactor: r.touch ? 2 : 1 });
    for (const line of res.split('\n').filter(l => l.startsWith('DUMP '))) {
      const d = JSON.parse(line.slice(5)); const num = d.name.replace(/^\D*/, '').slice(0, 2), wd = WORLD[num];
      const blur = num === '12' ? '' : 'filter:blur(5px);';
      const html = `<!doctype html><meta charset=utf-8><style>${FONT}*{box-sizing:border-box;margin:0}body{width:${d.w}px;height:${d.h}px;overflow:hidden;background:#0b0c10;position:relative}</style>` +
        (wd && fs.existsSync(M + `Redesign_v3/Art/Regions/${wd}.png`) ? `<div style="position:absolute;inset:-10px;${blur}background:url(file://${M}Redesign_v3/Art/Regions/${wd}.png) center/cover"></div>` : '') +
        d.guis.sort((x, y) => x.DisplayOrder - y.DisplayOrder).map(g => `<div style="position:absolute;inset:0;overflow:hidden;isolation:isolate;z-index:${g.DisplayOrder}">${g.kids.map(x => draw(x)).join('')}</div>`).join('');
      fs.writeFileSync(`${out}/${d.name}.html`, html); await pg.goto('file://' + `${out}/${d.name}.html`); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(80);
      await pg.screenshot({ path: `${out}/${d.name}.png` }); fs.unlinkSync(`${out}/${d.name}.html`);
      // text that does not fit, and buttons too small for a thumb
      const bad = await pg.evaluate(touch => { const o = []; for (const e of document.querySelectorAll('.t')) { const p = e.parentElement, a = e.getBoundingClientRect(), q = p.getBoundingClientRect(); if (e.textContent && a.width && (a.width > q.width + 2 || a.height > q.height + 3)) o.push('text cut: ' + e.textContent.slice(0, 50)); if (a.width && (a.right > innerWidth + 1 || a.left < -1)) o.push('off screen: ' + e.textContent.slice(0, 50)); }
        const min = 43; if (touch) for (const e of document.querySelectorAll('[data-c$=Button]')) { const q = e.getBoundingClientRect(); if (q.width > 4 && q.height < innerHeight * .9 && (q.height < min - .5)) o.push(`small button ${e.dataset.n} ${Math.round(q.width)}x${Math.round(q.height)}`); } return [...new Set(o)]; }, !!r.touch);
      for (const x of bad) problems.push(`${d.name}: ${x}`);
    }
    await pg.close();
  }));
  await b.close(); console.log(problems.length + ' layout problems'); problems.slice(0, 60).forEach(x => console.log('  ' + x));
})();
