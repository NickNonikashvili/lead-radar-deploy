// Reusable HTML components for the AFTERSKY UI mockups.
const { T } = require('../design/tokens');
const { svg, star4 } = require('../design/icons');

const ASSETS = '/workspace/lead-radar-deploy/AFTERSKY_Assets/';
const ICONS = ASSETS + 'UI/Kit/ItemIcons/';
const RENDERS = ASSETS + '_Source/ui/renders/';
const img = (rel) => 'file://' + ICONS + rel + '.png';

// ------------------------------------------------------------------ input glyphs
const MOUSE = { LMB: 'mouse_l', RMB: 'mouse_r', MMB: 'mouse_m', Wheel: 'mouse_scroll' };
function kc(key, size = '') {
  if (MOUSE[key]) return `<span class="kc mouse ${size}">${svg(MOUSE[key], size === 's' ? 13 : size === 'l' ? 20 : 17)}</span>`;
  return `<span class="kc ${size}">${key}</span>`;
}
// neutral gamepad glyphs: positions, not brands. In game these are replaced by GetImageForKeyCode().
function face(pos, s) {
  const p = { S: [12, 18.5], E: [18.5, 12], W: [5.5, 12], N: [12, 5.5] };
  let out = '';
  for (const k of Object.keys(p)) {
    const [x, y] = p[k];
    out += k === pos ? `<circle cx="${x}" cy="${y}" r="4.2" fill="#f4f1ea"/>` : `<circle cx="${x}" cy="${y}" r="3.1" fill="none" stroke="#f4f1ea" stroke-opacity=".55" stroke-width="1.4"/>`;
  }
  return `<svg width="${s}" height="${s}" viewBox="0 0 24 24">${out}</svg>`;
}
function dpad(dir, s) {
  const arms = { U: 'M9.5 2.5h5v7h-5z', D: 'M9.5 14.5h5v7h-5z', L: 'M2.5 9.5h7v5h-7z', R: 'M14.5 9.5h7v5h-7z' };
  let out = '<rect x="9.5" y="9.5" width="5" height="5" fill="#f4f1ea" fill-opacity=".35"/>';
  for (const k of Object.keys(arms)) out += `<path d="${arms[k]}" fill="#f4f1ea" fill-opacity="${k === dir ? 1 : .35}" rx="1"/>`;
  return `<svg width="${s}" height="${s}" viewBox="0 0 24 24">${out}</svg>`;
}
function gp(btn, size = '') {
  const px = size === 's' ? 20 : size === 'l' ? 32 : 26;
  const facemap = { A: 'S', B: 'E', X: 'W', Y: 'N' };
  if (facemap[btn]) return `<span class="gp ${size}">${face(facemap[btn], px - 4)}</span>`;
  if (/^D[UDLR]$/.test(btn)) return `<span class="gp dp ${size}">${dpad(btn[1], px + 2)}</span>`;
  if (btn === 'L1' || btn === 'R1') return `<span class="gp sh">${btn}</span>`;
  if (btn === 'L2' || btn === 'R2') return `<span class="gp tr">${btn}</span>`;
  if (btn === 'L3' || btn === 'R3') return `<span class="gp ${size}">${btn}</span>`;
  if (btn === 'LS' || btn === 'RS') return `<span class="gp ${size}">${svg('stick', px - 8, '#f4f1ea')}</span>`;
  if (btn === 'SEL') return `<span class="gp sh" style="width:30px">${svg('menu', 13, '#f4f1ea')}</span>`;
  return `<span class="gp ${size}">${btn}</span>`;
}
function tch(icon, size = 26, label = '') {
  return `<span style="display:inline-flex;align-items:center;justify-content:center;width:${size}px;height:${size}px;border-radius:50%;background:rgba(10,11,13,.6);border:1.5px solid rgba(228,223,211,.5)">${svg(icon, size * 0.58, '#f4f1ea')}</span>`;
}
const plus = '<span style="font-family:var(--fd);color:var(--a400);font-size:13px;margin:0 3px">+</span>';
const slash = '<span style="color:var(--a500);margin:0 3px">/</span>';

// ------------------------------------------------------------------ hints
// one row: label left, glyphs right (right-aligned stack) or glyphs first (left stack)
function hint(label, glyphs, o = {}) {
  const hl = o.hl ? `color:var(--lantern);text-shadow:0 0 12px rgba(255,210,122,.45)` : `color:var(--b100)`;
  const sub = o.sub ? `<span style="color:var(--a400);font-weight:500;margin-left:6px">${o.sub}</span>` : '';
  const row = o.left
    ? `<span style="display:inline-flex;gap:4px;min-width:${o.gw || 0}px">${glyphs}</span><span style="${hl}">${label}${sub}</span>`
    : `<span style="${hl}">${label}${sub}</span><span style="display:inline-flex;gap:4px;min-width:${o.gw || 0}px;justify-content:flex-end">${glyphs}</span>`;
  return `<div class="hint ${o.hl ? 'hl' : ''}" style="text-shadow:0 1px 3px rgba(0,0,0,.95),0 0 10px rgba(0,0,0,.7);display:flex;align-items:center;gap:10px;justify-content:${o.left ? 'flex-start' : 'flex-end'};font-size:13px;font-weight:600;letter-spacing:.02em;height:30px">${row}</div>`;
}
function hintPanel(title, rows, o = {}) {
  return `<div style="display:flex;flex-direction:column;align-items:${o.left ? 'flex-start' : 'flex-end'};gap:2px;${o.style || ''}">
    <div class="cap" style="display:flex;align-items:center;gap:8px;margin-bottom:4px;color:var(--a300)">${o.left ? '' : '<span class="rule" style="width:40px"></span>'}${title}${o.left ? '<span class="rule" style="width:40px"></span>' : ''}</div>
    ${rows.join('')}</div>`;
}

// ------------------------------------------------------------------ bars
function bar(pct, cols, o = {}) {
  const h = o.h || 12, w = o.w || 300;
  const chip = o.chip ? `<i style="left:${pct}%;width:${o.chip}%;background:${T.bar.healthChip};opacity:.75"></i>` : '';
  const ticks = (o.ticks || []).map(t => `<span class="tick" style="left:${t}%"></span>`).join('');
  const glow = o.glow ? `box-shadow:0 0 14px ${o.glow}` : '';
  return `<div class="bar" style="width:${w}px;height:${h}px;${o.style || ''}"><i style="width:${pct}%;background:linear-gradient(90deg,${cols[0]},${cols[1]});${glow}"></i>${chip}${ticks}<span class="hl"></span></div>`;
}
// centre-out posture bar (fills from the middle to both ends)
function postureBar(pct, w, h, exposed = false) {
  const col = exposed ? `linear-gradient(90deg,#fff1c1,#fff8e0,#fff1c1)` : `linear-gradient(90deg,${T.bar.posture[1]},${T.bar.posture[0]} 50%,${T.bar.posture[1]})`;
  const fw = pct / 100 * w;
  return `<div class="bar" style="width:${w}px;height:${h}px;border-color:rgba(255,179,71,.22)"><i style="left:${(w - fw) / 2}px;width:${fw}px;background:${col};${exposed ? 'box-shadow:0 0 16px #fff1c1' : ''}"></i>
    <span class="tick" style="left:50%;background:rgba(0,0,0,.6)"></span><span class="hl"></span></div>`;
}

// ------------------------------------------------------------------ hotbar slot with cooldown sweep
function hotSlot(o) {
  const s = o.size || 64;
  const col = o.color || T.bone[100];
  const tint = o.tint ? `border-color:${o.tint}55;box-shadow:inset 0 0 18px ${o.tint}22, 0 0 0 1px rgba(0,0,0,.4)` : '';
  const iconCol = o.locked ? T.ash[500] : col;
  const glow = o.tint && !o.locked ? `filter:drop-shadow(0 0 6px ${o.tint}aa)` : '';
  const cd = o.cd ? `<div style="position:absolute;inset:0;background:conic-gradient(from 0deg, transparent 0 ${360 - o.cd * 360}deg, rgba(4,5,7,.74) ${360 - o.cd * 360}deg 360deg)"></div>
    <div style="position:absolute;inset:0;background:conic-gradient(from ${360 - o.cd * 360}deg, rgba(255,255,255,.55) 0 1.2deg, transparent 1.2deg)"></div>
    <div class="num" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:${s * 0.34}px;color:#fff;text-shadow:0 1px 3px #000">${o.cdText}</div>` : '';
  const key = o.key ? `<div style="position:absolute;left:-6px;bottom:-8px">${o.key}</div>` : '';
  const ring = o.charge != null ? `<div style="position:absolute;inset:-6px;border-radius:50%;background:conic-gradient(${o.tint} ${o.charge * 360}deg, rgba(255,255,255,.08) 0);-webkit-mask:radial-gradient(circle, transparent ${s / 2 + 2}px, #000 ${s / 2 + 3}px);filter:drop-shadow(0 0 6px ${o.tint})"></div>` : '';
  const shape = o.round ? 'border-radius:50%' : 'border-radius:6px';
  const ready = o.ready ? `box-shadow:0 0 0 1px ${o.tint}, 0 0 22px ${o.tint}88, inset 0 0 22px ${o.tint}44` : '';
  return `<div style="position:relative;width:${s}px;height:${s}px;flex:none">${ring}
    <div style="position:absolute;inset:0;${shape};overflow:hidden;background:radial-gradient(circle at 50% 30%,rgba(40,42,47,.92),rgba(10,11,13,.94));border:1px solid var(--line2);${tint};${ready}">
      <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;${glow}">${svg(o.icon, s * 0.48, iconCol)}</div>${cd}
    </div>${key}
    ${o.badge ? `<div class="num" style="position:absolute;right:4px;top:2px;font-size:12px;color:var(--b100);text-shadow:0 1px 2px #000">${o.badge}</div>` : ''}
  </div>`;
}

// ------------------------------------------------------------------ grade glyphs (multi-colour SVG)
function gradeGlyph(grade, s = 28) {
  const id = 'g' + Math.random().toString(36).slice(2, 8);
  if (grade === 'Historical') return `<svg width="${s}" height="${s}" viewBox="0 0 32 32"><defs><filter id="${id}"><feGaussianBlur stdDeviation="1.2"/></filter></defs>
    <circle cx="16" cy="16" r="12.5" fill="none" stroke="#cd7f32" stroke-width="1.6"/>
    ${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<path d="M16 2.2v2.6" stroke="#cd7f32" stroke-width="1.4" transform="rotate(${a} 16 16)"/>`).join('')}
    <path d="${star4(16, 16, 8.5, 0.3)}" fill="#ffb347" filter="url(#${id})" opacity=".8"/><path d="${star4(16, 16, 8.5, 0.3)}" fill="#ffd9a0"/></svg>`;
  if (grade === 'Fable') return `<svg width="${s}" height="${s}" viewBox="0 0 32 32"><defs><filter id="${id}"><feGaussianBlur stdDeviation="1.3"/></filter></defs>
    <path d="M21.5 4.5A12 12 0 1 0 27.5 22 9.5 9.5 0 0 1 21.5 4.5Z" fill="none" stroke="#9cc7ff" stroke-width="1.7"/>
    <circle cx="16" cy="16" r="14" fill="none" stroke="#9cc7ff" stroke-opacity=".35" stroke-width=".8" stroke-dasharray="1.5 2.5"/>
    <path d="${star4(18.5, 13.5, 6, 0.3)}" fill="#9cc7ff" filter="url(#${id})"/><path d="${star4(18.5, 13.5, 6, 0.3)}" fill="#e4f0ff"/></svg>`;
  if (grade === 'GodTier') return `<svg width="${s}" height="${s}" viewBox="0 0 32 32"><defs><filter id="${id}"><feGaussianBlur stdDeviation="1.8"/></filter></defs>
    <circle cx="16" cy="16" r="9" fill="#ffd447" opacity=".35" filter="url(#${id})"/>
    <path d="${star4(16, 16, 15, 0.16)}" fill="#fff1c1"/><path d="${star4(16, 16, 9, 0.2)}" fill="#ffd447" transform="rotate(45 16 16)"/>
    <circle cx="16" cy="16" r="3.2" fill="#fffaf0"/></svg>`;
  return `<svg width="${s}" height="${s}" viewBox="0 0 32 32"><defs><filter id="${id}"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
    <circle cx="16" cy="16" r="11.5" fill="none" stroke="#fff" stroke-width="2.2" filter="url(#${id})" opacity=".55"/>
    <circle cx="16" cy="16" r="11.5" fill="#030303" stroke="#ffffff" stroke-width="1.1"/></svg>`;
}

// ------------------------------------------------------------------ item slot with rarity frame
function raritySlot(o) {
  const r = T.rarity[o.rarity || 'Common'];
  const s = o.size || 64;
  const glow = o.rarity === 'Mythic' ? `box-shadow:0 0 14px ${r.c}66, inset 0 0 16px ${r.c}44` : o.rarity === 'Celestial' ? `box-shadow:0 0 18px ${r.c}88, inset 0 0 18px ${r.c}55` : '';
  const sel = o.sel ? 'outline:2px solid var(--lantern);outline-offset:2px;' : '';
  const im = o.img ? `<img src="${img(o.img)}" style="width:84%;height:84%;object-fit:contain;filter:drop-shadow(0 3px 4px rgba(0,0,0,.7))">` : (o.icon ? svg(o.icon, s * 0.42, T.ash[400]) : '');
  return `<div style="position:relative;width:${s}px;height:${s}px;flex:none;border-radius:5px;${sel}
    background:linear-gradient(180deg,rgba(26,28,32,.92) 30%, ${r.c}${o.empty ? '00' : '2e'}), #0d0e10;border:1px solid ${o.empty ? 'var(--line)' : r.c + 'b0'};${glow};display:flex;align-items:center;justify-content:center;overflow:hidden">
    ${o.empty ? '' : `<span style="position:absolute;left:0;right:0;bottom:0;height:2px;background:${r.c}"></span>`}
    ${im}
    ${o.enh ? `<span class="num" style="position:absolute;left:4px;top:2px;font-size:11px;color:var(--lantern);text-shadow:0 1px 2px #000">+${o.enh}</span>` : ''}
    ${o.count ? `<span class="num" style="position:absolute;right:4px;bottom:3px;font-size:12px;color:var(--b50);text-shadow:0 1px 2px #000">${o.count}</span>` : ''}
    ${o.lock ? `<span style="position:absolute;right:3px;top:3px">${svg('lock', 11, T.bone[200])}</span>` : ''}
    ${o.isNew ? `<span style="position:absolute;right:4px;top:4px;width:6px;height:6px;border-radius:50%;background:var(--lantern);box-shadow:0 0 8px var(--lantern)"></span>` : ''}
    ${o.label ? `<span class="cap" style="position:absolute;bottom:-17px;left:0;right:0;text-align:center;font-size:8.5px;letter-spacing:.14em">${o.label}</span>` : ''}
  </div>`;
}

function stardust(n, o = {}) {
  return `<span style="display:inline-flex;align-items:center;gap:${o.gap || 6}px">${svg('stardust', o.s || 18, T.light.stardust, `style="filter:drop-shadow(0 0 5px rgba(201,216,255,.7));color:${T.light.stardust}"`)}<span class="num" style="font-size:${o.fs || 16}px;color:var(--b50)">${n}</span></span>`;
}

// ------------------------------------------------------------------ page shell
function page(o) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>${o.css}</style></head><body style="width:${o.w}px;height:${o.h}px;position:relative">${o.body}</body></html>`;
}

module.exports = { ASSETS, ICONS, RENDERS, img, kc, gp, tch, plus, slash, hint, hintPanel, bar, postureBar, hotSlot, gradeGlyph, raritySlot, stardust, page, svg, star4, T };
