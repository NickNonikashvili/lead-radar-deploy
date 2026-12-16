/* Grow a Mutant: Mutant Reveal preview engine.
 *
 * Draws every frame of the six reveal levels (five plus tier 12) on a 1280 x 720 canvas, deterministic in time,
 * so render_previews.js can step through it frame by frame. All beat times come from timeline(),
 * which is also what the spec's tables are written from (dumpTimelines()).
 *
 * Sprites are the white/grey PNGs in ../2_Sprites, tinted with a multiply exactly like Roblox's
 * ImageColor3. Nothing here flashes the whole screen: the brightest moment is a soft radial glow.
 */
'use strict';
const W = 1280, H = 720, CX = 640, CY = 360;
const INK = '#1C0F47';
const CREAM = '#FFF6DF', UI_INK = '#302858';

const TIERS = [null,
  { name: 'Common', c: '#9EA3B8', d: '#6E7488', from: 0 },
  { name: 'Uncommon', c: '#5CC23A', d: '#3A8F22', from: 3 },
  { name: 'Rare', c: '#4FA8FF', d: '#2C74D6', from: 12 },
  { name: 'Epic', c: '#A27BFF', d: '#6F45E0', from: 45 },
  { name: 'Legendary', c: '#FFB020', d: '#E07A00', from: 150 },
  { name: 'Mythic', c: '#FF4F7B', d: '#C21F4E', from: 500 },
  { name: 'Chromatic', c: '#78FFEB', d: '#FF7AC8', from: 2500 },
  { name: 'Divine', c: '#FFD54A', d: '#FFF6D6', from: 4500 },
  { name: 'Celestial', c: '#8FE3FF', d: '#B9A2FF', from: 12000 },
  { name: 'Cosmic', c: '#FF4FD8', d: '#1B1446', from: 30000 },
  { name: 'Eternal', c: '#FF2E4D', d: '#FFB020', from: 75000 },
  { name: '?@$73.gndkx!', c: '#00F0FF', d: '#FF00D4', from: 200000 },
];
const LEVEL_OF_TIER = t => (t <= 2 ? 'pop' : t <= 4 ? 'shine' : t <= 6 ? 'climb' : t <= 9 ? 'run' : t <= 11 ? 'legend' : 'glitch');
const tierOf = p => { let k = 1; for (let i = 1; i < TIERS.length; i++) if (p >= TIERS[i].from) k = i; return k; };

// ------------------------------------------------------------------ the six preview mutants
const PREVIEWS = {
  pop: {
    name: 'Blob', portrait: 'Blob', base: 1, bonuses: [], income: '+1/s', chips: [],
    egg: ['#B9F28A', '#3A9C66'], source: 'Sprout Stand', again: 'Hatch again',
  },
  shine: {
    name: 'Horned Wolf', portrait: 'Wolf_Horns', base: 60, income: '+805/s', chips: ['Horns +15%'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 }],
    egg: ['#D9C8FF', '#6F45E0'], source: 'Bloom Stand', again: 'Hatch again',
  },
  climb: {
    name: 'Gold Horned Dragon', portrait: 'Dragon_Gold', base: 550, income: '+13.8M/s', chips: ['Horns +15%', 'Gold'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 }, { label: 'GOLD AURA ×1.8', color: '#FFC832', mult: 1.8 }],
    egg: ['#FFE6A6', '#E07A00'], source: 'Mythic Egg', again: 'Equip',
  },
  run: {
    name: 'Rainbow Winged Kitsune', portrait: 'Kitsune_Rainbow', base: 420, income: '+21.3M/s',
    chips: ['Horns +15%', 'Wings +45%', 'Rainbow'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 / 1 },
              { label: 'WINGS +45%', color: '#4FA8FF', mult: 1.6 / 1.15 },
              { label: 'RAINBOW AURA ×5', color: '#FF78DC', mult: 5 }],
    egg: ['#E9FFFB', '#FF7AC8'], source: 'Chromatic Egg', again: 'Equip', caption: 'ULTRA RARE',
  },
  legend: {
    name: 'Crowned Gold Leviathan', portrait: 'Leviathan_Gold_Crown', base: 35000, income: '+1.06B/s',
    chips: ['Crown +110%', 'Gold', 'Colossal'],
    bonuses: [{ label: 'CROWN +110%', color: '#FFB020', mult: 2.1 },
              { label: 'GOLD AURA ×1.8', color: '#FFC832', mult: 1.8 },
              { label: 'COLOSSAL SIZE!', color: '#4FE3FF', mult: 1, size: true }],
    egg: ['#FFD1D8', '#FF2E4D'], source: 'Splice', again: 'Equip', caption: 'ULTRA RARE',
    announce: 'Tester got a Crowned Gold Leviathan!',
  },
  glitch: {  // tier 12: a Glitch body (power 250,000), spliced with Horns and the Shadow aura
    name: 'Shadow Horned Glitch', portrait: 'Glitch_Shadow_Horns', base: 250000, income: '+30.2B/s',
    chips: ['Horns +15%', 'Shadow'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 },
              { label: 'SHADOW AURA ×8', color: '#9646FF', mult: 8 }],
    egg: ['#4A4A5E', '#00F0FF'], source: 'Splice', again: 'Equip', caption: '1 IN 250,000',
    screen: 'Tester broke reality',
  },
};
for (const [lv, p] of Object.entries(PREVIEWS)) {
  p.level = lv;
  let power = p.base;
  p.steps = [];
  for (const b of p.bonuses) { power *= b.mult; p.steps.push({ ...b, power: Math.round(power), tier: tierOf(power) }); }
  p.power = Math.round(power);
  p.baseTier = tierOf(p.base);
  p.tier = tierOf(p.power);
}

// ------------------------------------------------------------------ maths, colour, randomness
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const E = {
  outCubic: t => 1 - Math.pow(1 - t, 3),
  inCubic: t => t * t * t,
  inQuad: t => t * t,
  outQuad: t => 1 - (1 - t) * (1 - t),
  inOutSine: t => -(Math.cos(Math.PI * t) - 1) / 2,
  inOutCubic: t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  outBack: (t, s = 1.9) => 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2),
};
function rng(seed) {
  let s = (seed * 2654435761) >>> 0 || 1;
  return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
}
const hex2rgb = h => { h = h.replace('#', ''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
const rgb2hex = (r, g, b) => '#' + [r, g, b].map(v => Math.round(clamp(v, 0, 255)).toString(16).padStart(2, '0')).join('');
const mix = (a, b, t) => { const A = hex2rgb(a), B = hex2rgb(b); return rgb2hex(lerp(A[0], B[0], t), lerp(A[1], B[1], t), lerp(A[2], B[2], t)); };
const rgba = (h, a) => { const [r, g, b] = hex2rgb(h); return `rgba(${r},${g},${b},${a})`; };
const hsv = (h, s, v) => { // h in 0..1, returns hex
  const i = Math.floor(h * 6), f = h * 6 - i, p = v * (1 - s), q = v * (1 - f * s), u = v * (1 - (1 - f) * s);
  const [r, g, b] = [[v, u, p], [q, v, p], [p, v, u], [p, q, v], [u, p, v], [v, p, q]][((i % 6) + 6) % 6];
  return rgb2hex(r * 255, g * 255, b * 255);
};
const fmt = n => Math.round(n).toLocaleString('en-US');
const tierColor = k => TIERS[k].c;
// the tier's "light" and "deep" colours for faces and sides of letters and plates
const tierLight = k => mix(TIERS[k].c, '#FFFFFF', 0.5);
const tierDeep = k => (k === 8 ? '#C9951A' : k === 9 ? '#5E8FE0' : k === 10 ? '#8E1C9C' : k === 7 ? '#2EB8C8' : k === 12 ? '#B0009A' : mix(TIERS[k].c, '#000000', 0.32));
const CYAN = '#00F0FF', MAGENTA = '#FF00D4';

// tier 12 is always written ?@$73.gndkx! (never upper-cased) and keeps scrambling
const GLITCH_CHARS = '!@#$%&?0123456789abcdefghijklmnopqrstuvwxyz.';
function scramble(text, t, amount, seed = 0, step = 0.08, chars = GLITCH_CHARS) {
  const r = rng(Math.floor(t / step) * 7919 + seed * 31 + 1);
  return [...text].map(ch => (ch !== ' ' && ch !== ',' && r() < amount ? chars[Math.floor(r() * chars.length)] : ch)).join('');
}
const glitchName = (t, seed = 0) => scramble(TIERS[12].name, t, 0.22, seed);
const tierText = k => (k === 12 ? TIERS[12].name : TIERS[k].name.toUpperCase());

// ------------------------------------------------------------------ assets
const IMG = {};
const SPRITES = ['Glow', 'Rays', 'Beam', 'Line_Glow', 'Vignette', 'Ring', 'Ring_Thick', 'Ring_Shock', 'Ring_Dashed',
  'Sparkle', 'Bolt_1_Glow', 'Bolt_1_Core', 'Bolt_2_Glow', 'Bolt_2_Core', 'Bolt_3_Glow', 'Bolt_3_Core', 'Gate', 'Puff',
  'Shard_1', 'Shard_2', 'Shard_3', 'Shard_4', 'Confetti_Rect', 'Confetti_Circle', 'Confetti_Star', 'SpeedLine',
  'Egg_Fill', 'Egg_Spots', 'Egg_Line', 'Egg_Crack_1', 'Egg_Crack_2', 'Egg_Crack_3'];
const load = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(src); i.src = src; });
async function init() {
  for (const s of SPRITES) IMG[s] = await load('../2_Sprites/' + s + '.png');
  for (const p of Object.values(PREVIEWS)) IMG['P_' + p.portrait] = await load('portraits_cropped/' + p.portrait + '.png');
  IMG.bg = await load('bg_world.jpg');
  await document.fonts.load('700 40px Fredoka');
  await document.fonts.load('900 20px Nunito');
  window.READY = true;
}
const TC = new Map();
function tinted(name, color) {
  const k = name + '|' + color;
  if (TC.has(k)) return TC.get(k);
  const im = IMG[name], c = document.createElement('canvas');
  c.width = im.width; c.height = im.height;
  const x = c.getContext('2d');
  x.drawImage(im, 0, 0);
  x.globalCompositeOperation = 'multiply'; x.fillStyle = color; x.fillRect(0, 0, c.width, c.height);
  x.globalCompositeOperation = 'destination-in'; x.drawImage(im, 0, 0);
  TC.set(k, c);
  return c;
}
function sprite(ctx, name, x, y, w, h, o = {}) {
  if ((o.alpha ?? 1) <= 0.003 || w <= 0 || h <= 0) return;
  const im = o.color ? tinted(name, o.color) : IMG[name];
  ctx.save();
  if (o.blend) ctx.globalCompositeOperation = o.blend;
  ctx.globalAlpha *= o.alpha ?? 1;
  ctx.translate(x, y);
  if (o.rot) ctx.rotate(o.rot);
  ctx.drawImage(im, -w * (o.ax ?? 0.5), -h * (o.ay ?? 0.5), w, h);
  ctx.restore();
}

// ------------------------------------------------------------------ text and UI
function word(ctx, text, x, y, size, o = {}) {
  const chars = [...text];
  ctx.save();
  ctx.font = `700 ${size}px Fredoka`;
  const sp = (o.spacing ?? 0.03) * size;
  const ws = chars.map(ch => ctx.measureText(ch).width);
  const total = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1);
  let cx = o.align === 'left' ? x : x - total / 2;
  const ow = o.ow ?? size * 0.13, depth = o.depth ?? size * 0.085;
  for (let i = 0; i < chars.length; i++) {
    const L = o.letter ? o.letter(i, chars.length) : {};
    const a = (L.a ?? 1) * (o.alpha ?? 1);
    if (a > 0.003 && chars[i] !== ' ') {
      const [top, bot, side] = o.fill ? o.fill(i, chars.length) : ['#FFFFFF', '#E8E4FF', '#9A8FD8'];
      ctx.save();
      ctx.translate(cx + ws[i] / 2, y + (L.dy ?? 0));
      ctx.rotate(L.rot ?? 0);
      ctx.scale(L.s ?? 1, L.s ?? 1);
      ctx.globalAlpha *= a;
      const lx = -ws[i] / 2, ly = size * 0.36;
      ctx.lineJoin = 'round'; ctx.lineWidth = ow * 2; ctx.strokeStyle = o.outline ?? INK;
      ctx.strokeText(chars[i], lx, ly + depth); ctx.strokeText(chars[i], lx, ly);
      ctx.fillStyle = side;
      for (let d = depth; d > 0; d -= 1.5) ctx.fillText(chars[i], lx, ly + d);
      const g = ctx.createLinearGradient(0, ly - size * 0.72, 0, ly);
      g.addColorStop(0, top); g.addColorStop(1, bot);
      ctx.fillStyle = g;
      ctx.fillText(chars[i], lx, ly);
      ctx.restore();
    }
    cx += ws[i] + sp;
  }
  ctx.restore();
  return total;
}
function label(ctx, text, x, y, size, color, o = {}) {
  ctx.save();
  ctx.font = `${o.weight ?? 900} ${size}px Nunito`;
  ctx.textAlign = o.align ?? 'center'; ctx.textBaseline = 'middle';
  ctx.globalAlpha *= o.alpha ?? 1;
  if (o.outline) { ctx.lineJoin = 'round'; ctx.lineWidth = o.ow ?? size * 0.28; ctx.strokeStyle = o.outline; ctx.strokeText(text, x, y); }
  ctx.fillStyle = color; ctx.fillText(text, x, y);
  const w = ctx.measureText(text).width;
  ctx.restore();
  return w;
}
function rrect(ctx, x, y, w, h, r) {
  ctx.beginPath(); ctx.roundRect(x, y, w, h, r);
}
function chip(ctx, text, x, y, fill, o = {}) {
  ctx.save();
  ctx.font = `900 ${o.size ?? 17}px Nunito`;
  const w = ctx.measureText(text).width + 28, h = (o.size ?? 17) * 1.75;
  ctx.globalAlpha *= o.alpha ?? 1;
  rrect(ctx, x - w / 2, y - h / 2 + 3, w, h, h / 2); ctx.fillStyle = mix(fill, '#000000', 0.35); ctx.fill();
  rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2); ctx.fillStyle = fill; ctx.fill();
  ctx.lineWidth = 3; ctx.strokeStyle = UI_INK; ctx.stroke();
  ctx.fillStyle = o.text ?? UI_INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, x, y + 1);
  ctx.restore();
  return w;
}
function button(ctx, text, x, y, w, fill, alpha) {
  const h = 48;
  ctx.save(); ctx.globalAlpha *= alpha;
  rrect(ctx, x - w / 2, y - h / 2 + 6, w, h, 14); ctx.fillStyle = mix(fill, '#000000', 0.3); ctx.fill();
  rrect(ctx, x - w / 2, y - h / 2, w, h, 14); ctx.fillStyle = fill; ctx.fill();
  ctx.lineWidth = 3.5; ctx.strokeStyle = UI_INK; ctx.stroke();
  ctx.restore();
  label(ctx, text, x, y + 1, 22, '#FFFFFF', { outline: UI_INK, ow: 6, alpha });
}

// ------------------------------------------------------------------ pieces
function drawWorld(ctx, dim, blur = 0) {
  ctx.save();
  if (blur) ctx.filter = `blur(${blur}px)`;
  ctx.drawImage(IMG.bg, -10, -10, W + 20, H + 20);
  ctx.restore();
  ctx.fillStyle = `rgba(14,8,40,${dim})`;
  ctx.fillRect(0, 0, W, H);
}
function drawEgg(ctx, x, y, h, o = {}) { // (x, y) = bottom centre
  const w = h * 512 / 640;
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(o.rot ?? 0);
  ctx.scale(o.sx ?? 1, o.sy ?? 1);
  ctx.globalAlpha *= o.alpha ?? 1;
  ctx.drawImage(tinted('Egg_Fill', o.fill), -w / 2, -h, w, h);
  ctx.drawImage(tinted('Egg_Spots', o.spots), -w / 2, -h, w, h);
  if (o.glow) { // the egg lights up from inside in the tier colour
    ctx.save(); ctx.globalAlpha *= o.glow; ctx.globalCompositeOperation = 'lighter';
    ctx.drawImage(tinted('Egg_Fill', o.glowColor), -w / 2, -h, w, h); ctx.restore();
  }
  ctx.drawImage(IMG.Egg_Line, -w / 2, -h, w, h);
  if (o.crack) ctx.drawImage(IMG['Egg_Crack_' + o.crack], -w / 2, -h, w, h);
  ctx.restore();
}
const SIL = new Map();
function silhouette(name, color) {  // the picture as one flat colour (for tier 12's colour ghosts)
  const k = name + '|' + color;
  if (SIL.has(k)) return SIL.get(k);
  const im = IMG[name], c = document.createElement('canvas');
  c.width = im.width; c.height = im.height;
  const x = c.getContext('2d');
  x.drawImage(im, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = color; x.fillRect(0, 0, c.width, c.height);
  SIL.set(k, c);
  return c;
}
function drawMutant(ctx, p, cx, cy, hgt, o = {}) {
  if (p.tier === 12 && !o.img) {  // cyan and magenta ghosts either side, jumping wider now and then
    const jump = Math.floor(o.t ?? 0) % 2 === 0 && ((o.t ?? 0) % 1) < 0.12 ? 3 : 1;
    for (const [dx, col] of [[-6 * jump, CYAN], [6 * jump, MAGENTA]])
      drawMutant(ctx, p, cx + dx, cy, hgt, { ...o, img: silhouette('P_' + p.portrait, col), alpha: (o.alpha ?? 1) * 0.5 });
  }
  const im = o.img ?? IMG['P_' + p.portrait];
  let h = hgt, w = h * im.width / im.height;
  const maxW = o.maxW ?? hgt * 1.25;
  if (w > maxW) { w = maxW; h = w * im.height / im.width; }
  ctx.save();
  ctx.globalAlpha *= o.alpha ?? 1;
  ctx.translate(cx, cy);
  ctx.rotate(o.rot ?? 0);
  ctx.scale((o.s ?? 1) * (o.sx ?? 1), (o.s ?? 1) * (o.sy ?? 1));
  ctx.drawImage(im, -w / 2, -h / 2, w, h);
  ctx.restore();
}
// a burst of things flying out from a point, deterministic
function burst(ctx, seed, n, x, y, tau, o) {
  if (tau < 0 || tau > o.life) return;
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2, v = lerp(o.v[0], o.v[1], r()), sz = lerp(o.size[0], o.size[1], r()), spin = (r() - 0.5) * 10;
    const life = o.life * lerp(0.7, 1, r());
    const k = clamp(tau / life);
    if (k >= 1) continue;
    const d = v * E.outCubic(k) * o.life;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * (o.squash ?? 1) + (o.gravity ?? 0) * tau * tau;
    const name = o.names[i % o.names.length];
    const col = o.colors ? o.colors[i % o.colors.length] : undefined;
    sprite(ctx, name, px, py, sz * (o.grow ? lerp(0.4, 1.2, k) : lerp(1, 0.4, k)), sz * (o.grow ? lerp(0.4, 1.2, k) : lerp(1, 0.4, k)),
      { color: col, alpha: (o.alpha ?? 1) * (1 - E.inQuad(k)), rot: spin * tau, blend: o.blend });
  }
}
function ring(ctx, name, x, y, tau, dur, r0, r1, color, alpha = 1, squash = 1) {
  if (tau < 0 || tau > dur) return;
  const k = E.outCubic(tau / dur);
  const r = lerp(r0, r1, k);
  sprite(ctx, name, x, y, r * 2, r * 2 * squash, { color, alpha: alpha * (1 - E.inQuad(tau / dur)), blend: 'lighter' });
}
function confetti(ctx, seed, t0, t, n, palette, o = {}) {
  const tau = t - t0;
  if (tau < 0) return;
  const r = rng(seed);
  const shapes = ['Confetti_Rect', 'Confetti_Rect', 'Confetti_Circle', 'Confetti_Star'];
  for (let i = 0; i < n; i++) {
    const x0 = r() * W, delay = r() * (o.spread ?? 1.2), sp = lerp(150, 260, r()), sway = lerp(1.5, 3.5, r()),
      ph = r() * 6.28, sz = lerp(14, 24, r()), rs = lerp(2, 6, r()), col = palette[i % palette.length], sh = shapes[i % 4];
    const q = tau - delay;
    if (q < 0) continue;
    const y = -30 + sp * q;
    if (y > H + 30) continue;
    const x = x0 + Math.sin(q * sway + ph) * 34;
    ctx.save();
    ctx.translate(x, y); ctx.rotate(q * rs + ph); ctx.scale(Math.cos(q * rs * 1.3 + ph), 1);
    ctx.drawImage(tinted(sh, col), -sz / 2, -sz / 2, sz, sz);
    ctx.restore();
  }
}
function sparkles(ctx, seed, t, n, cx, cy, rx, ry, color, size = 34, alpha = 1) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const a = r() * 6.283, rr = lerp(0.55, 1, r()), ph = r() * 6.28, sp = lerp(2, 4, r());
    const tw = Math.max(0, Math.sin(t * sp + ph));
    sprite(ctx, 'Sparkle', cx + Math.cos(a) * rx * rr, cy + Math.sin(a) * ry * rr, size * tw, size * tw,
      { color, alpha: alpha * tw, blend: 'lighter', rot: t * 0.6 });
  }
}
function shakeAt(t, events) { // events: [time, duration, amplitude]
  let x = 0, y = 0;
  for (const [t0, d, a] of events) {
    const k = (t - t0) / d;
    if (k < 0 || k > 1) continue;
    const amp = a * (1 - k) * (1 - k);
    x += Math.sin(t * 91.7 + t0) * amp; y += Math.cos(t * 77.3 + t0 * 3) * amp;
  }
  return [x, y];
}
function vignette(ctx, color, alpha) {
  if (alpha <= 0.003) return;
  sprite(ctx, 'Vignette', CX, CY, W * 1.12, H * 1.25, { color, alpha, ax: 0.5, ay: 0.5 });
}

// counter plate: POWER number and tier name (the reveal's "luck counter")
function counterPlate(ctx, x, y, power, tier, alpha, pop = 0, o = {}) {
  if (alpha <= 0.003) return;
  ctx.save();
  ctx.globalAlpha *= alpha;
  const w = 330, h = 118, s = (o.scale ?? 1) * (1 + 0.12 * pop), t = o.t ?? 0;
  ctx.translate(x, y); ctx.scale(s, s);
  const c = tier === 12 ? (Math.floor(t / 0.25) % 2 ? MAGENTA : CYAN) : tierColor(tier);
  sprite(ctx, 'Glow', 0, 8, w * 1.5, h * 2.2, { color: c, alpha: 0.55, blend: 'lighter' });
  rrect(ctx, -w / 2, -h / 2 + 6, w, h, 22); ctx.fillStyle = '#0B0620'; ctx.fill();
  rrect(ctx, -w / 2, -h / 2, w, h, 22);
  const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#2B1E5E'); g.addColorStop(1, '#170E3A');
  ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 5; ctx.strokeStyle = c; ctx.stroke();
  ctx.lineWidth = 2.5; ctx.strokeStyle = INK; rrect(ctx, -w / 2 - 3.5, -h / 2 - 3.5, w + 7, h + 7, 25); ctx.stroke();
  label(ctx, 'POWER', 0, -h / 2 + 18, 15, mix(c, '#FFFFFF', 0.4), { alpha: 0.95 });
  const num = o.scrambleDigits ? scramble(fmt(power), t, 0.45, 3, 0.07, '0123456789#%&?$') : fmt(power);
  word(ctx, num, 0, -4, 46, { fill: () => ['#FFFFFF', '#E9E4FF', '#8C80D0'] });
  if (tier === 12) { // the name scrambles, with cyan and magenta ghosts either side
    const name = glitchName(t, 5);
    label(ctx, name, -3, h / 2 - 17, 21, MAGENTA, { alpha: 0.7 });
    label(ctx, name, 3, h / 2 - 17, 21, CYAN, { alpha: 0.7 });
    label(ctx, name, 0, h / 2 - 17, 21, '#FFFFFF', { outline: INK, ow: 6 });
  } else {
    label(ctx, tierText(tier), 0, h / 2 - 17, 21, c, { outline: INK, ow: 6 });
  }
  ctx.restore();
}
// where the counter sits: at the top while the egg is in play, then a little smaller and higher for the card
function counterAt(t, t0) {
  const k = E.inOutCubic(seg(t, t0, t0 + 0.4));
  return { y: lerp(82, 64, k), scale: lerp(1, 0.8, k) };
}
// POWER climbing through every tier up to the mutant's own: keys are [time, power]
function climbKeys(p, t0, bounds, t1) {
  const keys = [[t0, 0]];
  for (let j = 2; j <= p.tier; j++) keys.push([bounds[j - 2], TIERS[j].from]);
  keys.push([t1, p.power]);
  return keys;
}
function keyed(keys, t) {  // -> { v: the power now, last: when the last tier was entered (for the pop) }
  if (t <= keys[0][0]) return { v: keys[0][1], last: -1 };
  for (let i = 0; i < keys.length - 1; i++) {
    const [a, va] = keys[i], [b, vb] = keys[i + 1];
    if (t < b) return { v: lerp(va, vb, E.outCubic(seg(t, a, b))), last: i > 0 ? a : -1 };
  }
  return { v: keys[keys.length - 1][1], last: keys[keys.length - 1][0] };
}

// a stack of bonus popups, newest on top
function popupStack(ctx, items, t, x, y) {
  const shown = items.filter(it => t >= it.t);
  shown.forEach((it, idx) => {
    const age = t - it.t;
    const rank = shown.length - 1 - idx;  // 0 = newest
    const k = E.outBack(clamp(age / 0.22), 2.6);
    const s = (rank === 0 ? lerp(1.9, 1, k) : 1) * Math.pow(0.78, rank);
    const yy = y + rank * 52 + (rank === 0 ? 0 : 6);
    const a = (rank > 3 ? 0 : 1) * clamp(age / 0.08) * (rank === 0 ? 1 : 0.85);
    const c = it.color;
    word(ctx, it.label, x, yy, 50 * s, { alpha: a, fill: () => ['#FFFFFF', mix(c, '#FFFFFF', 0.3), mix(c, '#000000', 0.35)],
      letter: () => ({ rot: rank === 0 ? -0.04 : 0 }) });
  });
}
function bolt(ctx, which, x, yTop, yHit, color, alpha) {
  if (alpha <= 0.003) return;
  const h = yHit - yTop, w = h * 0.25;
  sprite(ctx, `Bolt_${which}_Glow`, x, yTop, w * 1.6, h, { color, alpha, blend: 'lighter', ay: 0 });
  sprite(ctx, `Bolt_${which}_Core`, x, yTop, w * 1.6, h, { alpha, ay: 0 });
}

// ------------------------------------------------------------------ timeline
const GATE_SPEED = { run: [0.75, 0.9, 0.3], legend: [0.62, 0.87, 0.24], glitch: [0.62, 0.87, 0.24] };  // first gap, shrink per gate, shortest gap (s)
function timeline(p) {
  const L = p.level, T = {};
  if (L === 'pop') {
    Object.assign(T, { dim: [0, 0.25], eggIn: [0.05, 0.35], wobble: [0.35, 1.0], squash: [1.0, 1.12], burst: 1.12,
      mutantIn: [1.12, 1.45], plate: [1.35, 1.7], tap: 2.0, end: 3.4 });
  } else if (L === 'shine') {
    Object.assign(T, { dim: [0, 0.3], eggIn: [0.1, 0.4], wobble: [0.45, 1.9], cracks: [0.95, 1.45, 1.9], charge: [1.9, 2.2],
      burst: 2.2, mutantIn: [2.2, 2.6], title: 2.25, confetti: 2.3, plate: [2.6, 3.0], tap: 3.2, end: 4.6 });
  } else if (L === 'climb') {
    const steps = [];
    let t = 0.55, d = 0.5;
    for (let k = 1; k <= p.baseTier; k++) { steps.push(t); t += d; d = Math.max(0.24, d * 0.86); }
    const chain = p.steps.map((s, i) => t + 0.15 + i * 0.5);
    const after = (chain.length ? chain[chain.length - 1] + 0.5 : t + 0.2);
    Object.assign(T, { dim: [0, 0.4], eggIn: [0.1, 0.4], steps, chain, crack: [after, after + 0.45], burst: after + 0.45 });
    T.mutantIn = [T.burst, T.burst + 0.4]; T.title = T.burst + 0.15; T.confetti = T.burst + 0.1;
    T.plate = [T.title + p.tierName().length * 0.065 + 0.25, 0]; T.plate[1] = T.plate[0] + 0.4;
    T.tap = T.plate[1] + 0.2; T.end = T.plate[1] + 1.7;
  } else {
    const [d0, f, dmin] = GATE_SPEED[L];
    const gates = [];
    let t = 0.65, d = d0;
    for (let k = 1; k <= p.baseTier; k++) { t += d; gates.push(t); d = Math.max(dmin, d * f); }
    T.fade = [0, 0.45];
    T.gates = gates;
    T.arrive = [gates[gates.length - 1] + 0.1, gates[gates.length - 1] + 0.85];
    T.chain = p.steps.map((s, i) => T.arrive[1] + 0.25 + i * 0.72);
    const c1 = (T.chain.length ? T.chain[T.chain.length - 1] + 0.8 : T.arrive[1] + 0.4);
    const beats = L === 'legend' ? 3 : 2;
    T.black = [c1, c1 + 0.35];
    T.beats = Array.from({ length: beats }, (_, i) => T.black[1] + 0.25 + i * 0.5);
    if (L === 'glitch') {  // the ring tears in two, the glitch screen plays, then the reveal tears in
      T.tear = [T.beats[beats - 1] + 0.45, T.beats[beats - 1] + 0.85];
      T.screen = [T.tear[1], T.tear[1] + 1.5];
      T.open = [T.screen[1], T.screen[1] + 0.35];
    } else {
      T.collapse = [T.beats[beats - 1] + 0.45, T.beats[beats - 1] + 0.7];
      T.line = [T.collapse[1], T.collapse[1] + 0.3];
      T.open = [T.line[1], T.line[1] + 0.35];
    }
    T.mutantIn = [T.open[0] + 0.05, T.open[1] + 0.25];
    T.caption = T.open[1] + 0.05;
    T.title = T.open[1] + 0.3;
    T.counter = T.open[1];  // the counter comes back with the card
    const letters = p.tierName().length + (L === 'glitch' ? 0 : 2);
    T.subtitle = T.title + letters * 0.07 + 0.15 + (L === 'glitch' ? 0.25 : 0);
    T.plate = [T.subtitle + 0.35, T.subtitle + 0.75];
    T.announce = L === 'legend' ? T.plate[0] : null;
    T.tap = T.plate[1] + 0.2;
    T.end = T.plate[1] + 2.0;
  }
  return T;
}
for (const p of Object.values(PREVIEWS)) {
  p.tierName = () => tierText(p.tier);
}
for (const p of Object.values(PREVIEWS)) p.T = timeline(p);

// ------------------------------------------------------------------ final reveal (shared)
function titleFill(p) {
  const k = p.tier;
  if (k === 7) return (i, n) => { const h = (i / Math.max(1, n - 1)) * 0.85; return [mix(hsv(h, 0.35, 1), '#FFFFFF', 0.2), hsv(h, 0.75, 1), hsv(h, 0.85, 0.62)]; };
  if (k === 12) return () => ['#E8FFFF', CYAN, '#B0009A'];
  if (k === 11) return () => ['#FFE7A0', '#FF2E4D', '#8A0F25'];
  if (k === 10) return () => ['#FFD6F6', '#FF4FD8', '#5B1468'];
  return () => [tierLight(k), tierColor(k), tierDeep(k)];
}
function revealPalette(p) {
  const k = p.tier;
  if (k === 7) return { mid: '#7B4FE0', edge: '#1E0F4A', rays: ['#4FF0FF', '#FF5FC8', '#FFE14A'], ring: ['#4FF0FF', '#FF5FC8', '#FFE14A'] };
  if (k === 12) return { mid: '#1B1645', edge: '#020205', rays: [CYAN, MAGENTA], ring: [CYAN, MAGENTA, '#E6FFFF'] };
  if (k === 11) return { mid: '#C8123A', edge: '#2A0410', rays: ['#FF2E4D', '#FFB020'], ring: ['#FFB020', '#FF2E4D', '#FFD27A'] };
  if (k === 10) return { mid: '#B0249E', edge: '#140E38', rays: ['#FF4FD8', '#8E6BFF'], ring: ['#FF4FD8', '#8E6BFF', '#FFB8F0'] };
  const c = tierColor(k);
  return { mid: mix(c, '#2A1460', 0.35), edge: mix(TIERS[k].d, '#0B0620', 0.6), rays: [c, mix(c, '#FFFFFF', 0.35)], ring: [c, mix(c, '#FFFFFF', 0.3), c] };
}
function revealBackdrop(ctx, p, t, k0, strength) {
  const P = revealPalette(p);
  const g = ctx.createRadialGradient(CX, CY - 20, 20, CX, CY, 780);
  g.addColorStop(0, mix(P.mid, '#FFFFFF', 0.15)); g.addColorStop(0.45, P.mid); g.addColorStop(1, P.edge);
  ctx.save(); ctx.globalAlpha *= strength; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (p.tier === 7) { // Chromatic: a slow rainbow wheel under everything
    const cg = ctx.createConicGradient(t * 0.35, CX, CY);
    for (let i = 0; i <= 6; i++) cg.addColorStop(i / 6, hsv(i / 6, 0.7, 1));
    ctx.globalAlpha *= 0.35; ctx.globalCompositeOperation = 'overlay'; ctx.fillStyle = cg; ctx.fillRect(0, 0, W, H);
  }
  ctx.restore();
}
function revealFx(ctx, p, t, t0, lvl) {
  // rays, rings, glow and particles behind the mutant, from the moment it appears
  const tau = t - t0;
  if (tau < -0.2) return;
  const c = tierColor(p.tier), a = clamp((tau + 0.2) / 0.4);
  const big = lvl === 'run' || lvl === 'legend' || lvl === 'glitch';
  const P = revealPalette(p);
  P.rays.forEach((rc, i) => sprite(ctx, 'Rays', CX, CY - 10, (big ? 1500 : 1100) + 80 * i, (big ? 1500 : 1100) + 80 * i,
    { color: rc, alpha: a * (big ? 0.75 : 0.5) / Math.sqrt(P.rays.length), blend: 'lighter', rot: t * (i % 2 ? -0.12 : 0.16) + i * 0.7 }));
  sprite(ctx, 'Glow', CX, CY, big ? 520 : 560, big ? 520 : 560, { color: big ? P.rays[P.rays.length - 1] : mix(c, '#FFFFFF', 0.3), alpha: a * (big ? 0.55 : 0.75), blend: 'lighter' });
  if (lvl !== 'shine') {
    const rings = lvl === 'legend' || lvl === 'glitch' ? 3 : lvl === 'run' ? 2 : 1;
    for (let i = 0; i < rings; i++) {
      const rr = [330, 410, 480][i];
      const pop = E.outBack(clamp((tau - i * 0.08) / 0.5), 1.4);
      sprite(ctx, 'Ring_Dashed', CX, CY, rr * 2 * pop, rr * 2 * pop * (big ? 1 : 0.92),
        { color: P.ring[i % P.ring.length], alpha: a * 0.6, blend: 'lighter', rot: t * (i % 2 ? -0.35 : 0.25) });
    }
  }
  if (big) { // drifting motes rising out
    const r = rng(31);
    for (let i = 0; i < 46; i++) {
      const ang = r() * 6.283, sp = lerp(60, 170, r()), ph = r() * 3, sz = lerp(10, 26, r());
      const q = ((tau + ph) % 3) / 3, d = 120 + sp * q * 3;
      sprite(ctx, i % 3 ? 'Sparkle' : 'Glow', CX + Math.cos(ang) * d, CY + Math.sin(ang) * d * 0.75, sz, sz,
        { color: P.rays[i % P.rays.length], alpha: a * Math.sin(q * Math.PI) * 0.9, blend: 'lighter' });
    }
  }
  sparkles(ctx, 77, t, big ? 18 : 10, CX, CY, big ? 470 : 360, big ? 290 : 230, '#FFFFFF', big ? 40 : 30, a);
}
function scrambleTitle(ctx, p, t, t0, y, size) {
  // tier 12: random letters drop in, lock one by one into ?@$73.gndkx!, then keep scrambling a little
  const text = TIERS[12].name, n = text.length;
  const locked = t0 + 0.25 + n * 0.07;
  const shown = t > locked + 0.3 ? scramble(text, t, 0.12, 9, 0.12) : [...text].map((ch, i) =>
    (t < t0 + 0.25 + i * 0.07 ? GLITCH_CHARS[Math.floor(rng(Math.floor(t / 0.05) * 17 + i)() * GLITCH_CHARS.length)] : ch)).join('');
  const letter = i => {
    const q = (t - t0 - i * 0.03) / 0.26;
    if (q < 0) return { a: 0 };
    const k = E.outBack(clamp(q), 2.2);
    return { s: lerp(2.4, 1, k), a: clamp(q * 3), dy: lerp(-40, 0, k) };
  };
  const jx = Math.floor(t / 0.5) % 3 === 0 ? 7 : 4;
  for (const [dx, col] of [[-jx, CYAN], [jx, MAGENTA]])
    word(ctx, shown, CX + dx, y, size, { fill: () => [col, col, col], outline: col, ow: size * 0.04, depth: 0, alpha: 0.55, letter });
  word(ctx, shown, CX, y, size, { fill: titleFill(p), depth: size * 0.1, letter });
}
function typedTitle(ctx, p, t, t0, y, size, bang = '!') {
  if (p.tier === 12) return scrambleTitle(ctx, p, t, t0, y, size);
  const text = p.tierName() + bang;
  const fill = titleFill(p);
  word(ctx, text, CX, y, size, {
    fill, depth: size * 0.1,
    letter: (i) => {
      const q = (t - t0 - i * 0.07) / 0.26;
      if (q < 0) return { a: 0 };
      const k = E.outBack(clamp(q), 2.2);
      return { s: lerp(2.4, 1, k), a: clamp(q * 3), dy: lerp(-40, 0, k) + Math.sin(t * 3 + i * 0.6) * 3 * clamp(q - 1), rot: lerp(-0.3, 0, k) };
    },
  });
}
function infoPlate(ctx, p, t, t0, t1, o = {}) {
  const k = E.outBack(seg(t, t0, t1), 1.3);
  if (k <= 0) return;
  const y = lerp(H + 140, o.y ?? 566, k);
  ctx.save();
  // name
  const nameSize = o.nameSize ?? 40;
  const nw = word(ctx, p.name, CX, y, nameSize, { fill: () => ['#FFFFFF', '#F1EEFF', '#9C92D6'] });
  // NEW badge
  if (!o.noNew) {
    const bx = CX - nw / 2 - 52, by = y - 4, pulse = 1 + 0.06 * Math.sin(t * 6);
    ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.18); ctx.scale(pulse, pulse);
    rrect(ctx, -38, -17, 76, 34, 10); ctx.fillStyle = '#FF4F7B'; ctx.fill(); ctx.lineWidth = 3.5; ctx.strokeStyle = INK; ctx.stroke();
    label(ctx, 'NEW!', 0, 1, 19, '#FFFFFF', { outline: INK, ow: 5 });
    ctx.restore();
  }
  // chips: power, income, traits
  const chips = [['Power ' + fmt(p.power), tierLight(p.tier)], [p.income, '#B8F5A0'], ...p.chips.map(c => [c, '#E9E4FF'])];
  ctx.font = '900 17px Nunito';
  const widths = chips.map(([tx]) => ctx.measureText(tx).width + 28);
  const gap = 10, total = widths.reduce((a, b) => a + b, 0) + gap * (chips.length - 1);
  let x = CX - total / 2;
  chips.forEach(([tx, col], i) => { chip(ctx, tx, x + widths[i] / 2, y + 48, col); x += widths[i] + gap; });
  ctx.restore();
  // buttons
  if (!o.noButtons) {
    const kb = E.outBack(seg(t, t1 - 0.1, t1 + 0.25), 1.4);
    if (kb > 0) {
      button(ctx, 'Awesome!', CX - 105, lerp(H + 60, H - 38, kb), 190, '#7ED957', 1);
      button(ctx, p.again, CX + 105, lerp(H + 60, H - 38, kb), 190, '#A27BFF', 1);
    }
  }
}
function tapHint(ctx, t, t0) {
  const a = clamp((t - t0) / 0.3) * (0.55 + 0.25 * Math.sin(t * 4));
  if (a > 0) label(ctx, 'tap anywhere to skip', W - 120, H - 18, 15, '#FFFFFF', { alpha: a * 0.8, outline: INK, ow: 4 });
}

// the POWER counter for levels 1 and 2: climbs through every tier while the egg charges, then stays on top
function eggCounter(ctx, p, t, appear, t0, t1, bounds) {
  const cn = keyed(climbKeys(p, t0, bounds ?? Array.from({ length: Math.max(0, p.tier - 1) }, (_, i) => lerp(t0, t1, (i + 1) / p.tier)), t1), t);
  const at = counterAt(t, t1);
  counterPlate(ctx, CX, at.y, cn.v, Math.max(1, tierOf(cn.v)), seg(t, ...appear), Math.max(0, 1 - (t - cn.last) / 0.18),
    { scale: at.scale, t });
  return Math.max(1, tierOf(cn.v));
}

// ------------------------------------------------------------------ level 1: POP
function scenePop(ctx, p, t) {
  const T = p.T, c = tierColor(p.tier);
  drawWorld(ctx, 0.5 * E.outCubic(seg(t, ...T.dim)), 2 * seg(t, ...T.dim));
  const ex = CX, ey = 470, eh = 210;
  sprite(ctx, 'Glow', ex, ey - 100, 420, 420, { color: '#FFFFFF', alpha: 0.35 * seg(t, ...T.dim), blend: 'lighter' });
  if (t < T.burst) {
    const kin = E.outBack(seg(t, ...T.eggIn), 2);
    const w = seg(t, ...T.wobble);
    const rot = Math.sin(w * Math.PI * 4) * 0.2 * Math.sin(w * Math.PI);
    const q = seg(t, ...T.squash);
    drawEgg(ctx, ex, ey, eh * kin, { rot, sx: 1 + 0.14 * E.inQuad(q), sy: 1 - 0.18 * E.inQuad(q), fill: p.egg[0], spots: p.egg[1] });
  }
  const tb = t - T.burst;
  burst(ctx, 5, 7, ex, ey - 100, tb, { names: ['Puff'], v: [180, 260], size: [70, 120], life: 0.55, grow: true, alpha: 0.9, squash: 0.7 });
  burst(ctx, 6, 4, ex, ey - 110, tb, { names: ['Shard_1', 'Shard_2', 'Shard_3', 'Shard_4'], v: [300, 420], size: [40, 56], life: 0.6, gravity: 900, colors: [p.egg[0]] });
  ring(ctx, 'Ring', ex, ey - 100, tb, 0.5, 40, 230, c, 0.9);
  if (t >= T.mutantIn[0]) {
    const k = E.outBack(seg(t, ...T.mutantIn), 2.2);
    drawMutant(ctx, p, ex, ey - 130 + Math.sin(t * 3) * 4 * seg(t, T.mutantIn[1], T.mutantIn[1] + 0.3), 250, { s: k });
    sparkles(ctx, 3, t, 6, ex, ey - 130, 190, 130, '#FFFFFF', 26, seg(t, T.mutantIn[0], T.mutantIn[1]));
  }
  // simple plate: rarity word + name
  const k = E.outBack(seg(t, ...T.plate), 1.5);
  if (k > 0) {
    const y = lerp(H + 120, 612, k);
    ctx.save();
    rrect(ctx, CX - 210, y - 48 + 6, 420, 100, 20); ctx.fillStyle = mix(c, '#000000', 0.45); ctx.fill();
    rrect(ctx, CX - 210, y - 48, 420, 100, 20); ctx.fillStyle = CREAM; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = UI_INK; ctx.stroke();
    ctx.restore();
    word(ctx, p.tierName() + '!', CX, y - 50, 34, { fill: () => [tierLight(p.tier), c, tierDeep(p.tier)] });
    label(ctx, p.name, CX, y + 4, 30, UI_INK);
    label(ctx, 'Power ' + fmt(p.power) + '  ·  ' + p.income, CX, y + 34, 17, '#6A6290');
  }
  eggCounter(ctx, p, t, T.eggIn, T.wobble[0], T.burst);
  tapHint(ctx, t, T.tap);
}

// ------------------------------------------------------------------ level 2: SHINE
function sceneShine(ctx, p, t) {
  const T = p.T;
  const bounds = T.cracks.slice(-(p.tier - 1)).slice(0, Math.max(0, p.tier - 1));
  const tierNow = t < T.burst ? Math.max(1, tierOf(keyed(climbKeys(p, T.wobble[0], bounds, T.burst), t).v)) : p.tier;
  const c = tierColor(tierNow);
  const ex = CX, ey = 480, eh = 230;
  const [sx, sy] = shakeAt(t, [[T.charge[0], 0.3, 4], [T.burst, 0.35, 9]]);
  ctx.save(); ctx.translate(sx, sy);
  drawWorld(ctx, 0.66 * E.outCubic(seg(t, ...T.dim)), 3 * seg(t, ...T.dim));
  const raysA = seg(t, 0.1, 0.6) * (t < T.burst ? 0.35 + 0.25 * seg(t, ...T.wobble) : 0.6);
  sprite(ctx, 'Rays', ex, ey - 115, 1100, 1100, { color: c, alpha: raysA, blend: 'lighter', rot: t * 0.25 });
  const glowA = 0.35 + 0.4 * seg(t, T.wobble[0], T.burst);
  sprite(ctx, 'Glow', ex, ey - 115, 520, 520, { color: c, alpha: glowA * seg(t, ...T.dim), blend: 'lighter' });
  if (t < T.burst) {
    const kin = E.outBack(seg(t, ...T.eggIn), 2);
    const w = seg(t, ...T.wobble);
    const amp = lerp(0.12, 0.26, w);
    const rot = Math.sin(w * Math.PI * 6) * amp * Math.sin(Math.min(1, w * 1.2) * Math.PI * 0.95 + 0.1);
    const ch = seg(t, ...T.charge);
    const jitter = ch > 0 ? Math.sin(t * 80) * 0.05 * ch : 0;
    const crack = t >= T.cracks[2] ? 3 : t >= T.cracks[1] ? 2 : t >= T.cracks[0] ? 1 : 0;
    drawEgg(ctx, ex, ey, eh * kin * (1 + 0.06 * ch), { rot: rot + jitter, sx: 1 + 0.1 * ch, sy: 1 - 0.1 * ch, fill: p.egg[0], spots: p.egg[1],
      crack, glow: 0.15 + 0.6 * ch, glowColor: c });
    // small puffs as each crack lands
    T.cracks.forEach((ct, i) => burst(ctx, 40 + i, 6, ex, ey - 150, t - ct, { names: ['Sparkle'], v: [120, 200], size: [20, 30], life: 0.4, colors: [c], blend: 'lighter' }));
  }
  const tb = t - T.burst;
  burst(ctx, 7, 6, ex, ey - 120, tb, { names: ['Shard_1', 'Shard_2', 'Shard_3', 'Shard_4'], v: [380, 560], size: [46, 66], life: 0.75, gravity: 1100, colors: [p.egg[0]] });
  burst(ctx, 8, 6, ex, ey - 120, tb, { names: ['Puff'], v: [160, 230], size: [80, 120], life: 0.5, grow: true, alpha: 0.7, squash: 0.6 });
  ring(ctx, 'Ring_Shock', ex, ey - 120, tb, 0.55, 60, 420, c, 1);
  ring(ctx, 'Ring', ex, ey - 120, tb - 0.08, 0.5, 40, 300, mix(c, '#FFFFFF', 0.5), 0.9);
  burst(ctx, 9, 14, ex, ey - 120, tb, { names: ['Sparkle'], v: [380, 600], size: [26, 44], life: 0.7, colors: ['#FFFFFF', c], blend: 'lighter' });
  if (t >= T.mutantIn[0]) {
    revealFx(ctx, p, t, T.burst, 'shine');
    const k = E.outBack(seg(t, ...T.mutantIn), 2.2);
    drawMutant(ctx, p, ex, 382 + Math.sin(t * 2.6) * 5, 300, { s: lerp(0.2, 1, k), t });
  }
  if (p.tier >= 4) confetti(ctx, 12, T.confetti, t, 70, [c, '#FFFFFF', '#FFD23F', mix(c, '#FFFFFF', 0.5)]);
  eggCounter(ctx, p, t, T.eggIn, T.wobble[0], T.burst, bounds);
  // the rarity word punches in, whole
  const kt = seg(t, T.title, T.title + 0.3);
  if (kt > 0) {
    const s = lerp(2.3, 1, E.outBack(kt, 2.4));
    word(ctx, p.tierName() + '!', CX, 176, 72, { fill: () => [tierLight(p.tier), c, tierDeep(p.tier)], alpha: clamp(kt * 3),
      letter: () => ({ s, rot: lerp(-0.25, -0.05, E.outCubic(kt)) + Math.sin(t * 2.2) * 0.015 }) });
  }
  infoPlate(ctx, p, t, ...T.plate);
  ctx.restore();
  tapHint(ctx, t, T.tap);
}

// ------------------------------------------------------------------ level 3: CLIMB
function sceneClimb(ctx, p, t) {
  const T = p.T;
  const ex = CX, ey = 500, eh = 240;
  const stepIdx = T.steps.filter(s => t >= s).length;       // tiers passed so far
  const chainIdx = T.chain.filter(s => t >= s).length;
  const curTier = chainIdx ? p.steps[chainIdx - 1].tier : Math.max(1, stepIdx);
  const c = tierColor(curTier);
  const shakes = T.steps.map(s => [s, 0.16, 2 + stepIdx * 0.6]).concat(T.chain.map(s => [s, 0.25, 7]), [[T.burst, 0.45, 12]]);
  const [sx, sy] = shakeAt(t, shakes);
  ctx.save(); ctx.translate(sx, sy);
  drawWorld(ctx, 0.84 * E.outCubic(seg(t, ...T.dim)), 4 * seg(t, ...T.dim));
  vignette(ctx, c, 0.35 * seg(t, ...T.dim));
  // radial speed lines, faster as the climb goes on
  const climbK = seg(t, T.steps[0], T.chain.length ? T.chain[0] : T.crack[0]);
  if (t < T.burst) {
    const r = rng(17);
    for (let i = 0; i < 34; i++) {
      const a = r() * 6.283, ph = r(), sp = lerp(1.4, 2.4, r());
      const q = ((t * sp * (0.6 + climbK * 1.6) + ph) % 1);
      const d = lerp(120, 760, q);
      sprite(ctx, 'SpeedLine', ex + Math.cos(a) * d, ey - 120 + Math.sin(a) * d, 10, 120 + 160 * q,
        { color: mix(c, '#FFFFFF', 0.4), alpha: climbK * 0.5 * Math.sin(q * Math.PI), rot: a - Math.PI / 2, blend: 'lighter' });
    }
  }
  sprite(ctx, 'Glow', ex, ey - 120, 560, 560, { color: c, alpha: 0.5 * seg(t, ...T.dim), blend: 'lighter' });
  // gates zooming past: one per tier
  T.steps.forEach((s, i) => {
    const q = (t - s + 0.32) / 0.55;
    if (q < 0 || q > 1) return;
    const sc = lerp(0.25, 3.4, E.inCubic(q));
    sprite(ctx, 'Gate', ex, ey - 150, 520 * sc, 520 * sc, { color: tierColor(i + 1), alpha: Math.sin(q * Math.PI) * 0.95, blend: 'lighter' });
    ring(ctx, 'Ring', ex, ey - 120, t - s, 0.45, 60, 260, tierColor(i + 1), 0.9);
  });
  // chain: sparks and stacked popups
  T.chain.forEach((s, i) => {
    burst(ctx, 60 + i, 16, ex, ey - 130, t - s, { names: ['Sparkle'], v: [300, 520], size: [24, 40], life: 0.55, colors: ['#FFFFFF', p.steps[i].color], blend: 'lighter' });
    ring(ctx, 'Ring_Shock', ex, ey - 120, t - s, 0.45, 40, 300, p.steps[i].color, 0.9);
    vignette(ctx, p.steps[i].color, 0.5 * Math.max(0, 1 - Math.abs(t - s - 0.12) / 0.35));
  });
  if (t < T.burst) {
    const kin = E.outBack(seg(t, ...T.eggIn), 2);
    const cr = seg(t, ...T.crack);
    const intensity = 0.25 + 0.5 * climbK + 0.25 * cr;
    const jitter = Math.sin(t * 70) * (0.02 + 0.06 * intensity) * seg(t, T.steps[0], T.steps[0] + 0.3);
    const hop = T.steps.reduce((a, s) => a + Math.max(0, 1 - Math.abs(t - s) / 0.12) * 14, 0);
    drawEgg(ctx, ex, ey - hop, eh * kin, { rot: jitter, fill: p.egg[0], spots: p.egg[1], glow: 0.2 + 0.55 * intensity, glowColor: c,
      crack: cr > 0.66 ? 3 : cr > 0.33 ? 2 : cr > 0 ? 1 : 0, sx: 1 + 0.08 * cr, sy: 1 - 0.08 * cr });
    if (cr > 0) sprite(ctx, 'Rays', ex, ey - 130, 700 * cr, 700 * cr, { color: mix(c, '#FFFFFF', 0.3), alpha: cr, blend: 'lighter', rot: t });
  }
  // the burst: a soft bloom, shards, rings
  const tb = t - T.burst;
  if (tb > -0.1 && tb < 0.6) {
    const bloom = tb < 0.12 ? E.outQuad(clamp((tb + 0.1) / 0.22)) : 1 - E.inOutSine(clamp((tb - 0.12) / 0.45));
    sprite(ctx, 'Glow', ex, ey - 130, 1500, 1500, { color: '#FFFFFF', alpha: 0.55 * bloom, blend: 'lighter' });
  }
  burst(ctx, 7, 7, ex, ey - 130, tb, { names: ['Shard_1', 'Shard_2', 'Shard_3', 'Shard_4'], v: [460, 640], size: [50, 70], life: 0.8, gravity: 1100, colors: [p.egg[0]] });
  ring(ctx, 'Ring_Shock', ex, ey - 130, tb, 0.6, 60, 520, tierColor(p.tier), 1);
  ring(ctx, 'Ring', ex, ey - 130, tb - 0.1, 0.55, 40, 380, mix(tierColor(p.tier), '#FFFFFF', 0.5), 0.9);
  if (t >= T.mutantIn[0] - 0.05) {
    revealFx(ctx, p, t, T.burst, 'climb');
    const k = E.outBack(seg(t, ...T.mutantIn), 2);
    drawMutant(ctx, p, CX, 388 + Math.sin(t * 2.4) * 5, 300, { s: lerp(0.3, 1, k), t });
    confetti(ctx, 13, T.confetti, t, 90, [tierColor(p.tier), '#FFFFFF', '#FFD23F', tierLight(p.tier)]);
    typedTitle(ctx, p, t, T.title, 178, 76, '!');
  }
  // counter plate + popups, until the burst
  const plateA = seg(t, ...T.eggIn);  // stays on top through the card
  let power = 0;
  if (t < (T.chain[0] ?? 1e9)) {
    const i = Math.min(stepIdx, p.baseTier) - 1;
    const from = i >= 0 ? TIERS[i + 1].from : 0;
    const to = i + 1 < p.baseTier ? TIERS[i + 2].from : p.base;
    const s0 = i >= 0 ? T.steps[i] : 0, s1 = i + 1 < T.steps.length ? T.steps[i + 1] : s0 + 0.35;
    power = i >= 0 ? lerp(from, to, E.outCubic(seg(t, s0, s1))) : 0;
    if (stepIdx >= p.baseTier) power = lerp(TIERS[p.baseTier].from, p.base, seg(t, T.steps[p.baseTier - 1], T.steps[p.baseTier - 1] + 0.3));
  } else {
    const i = chainIdx - 1;
    const prev = i > 0 ? p.steps[i - 1].power : p.base;
    power = lerp(prev, p.steps[i].power, E.outCubic(seg(t, T.chain[i], T.chain[i] + 0.3)));
  }
  const lastEvt = Math.max(...T.steps.filter(s => t >= s), ...T.chain.filter(s => t >= s), -1);
  const at = counterAt(t, T.burst);
  counterPlate(ctx, CX, at.y, power, curTier, plateA, Math.max(0, 1 - (t - lastEvt) / 0.18), { scale: at.scale, t });
  ctx.save(); ctx.globalAlpha *= 1 - seg(t, T.crack[0], T.crack[0] + 0.3);
  popupStack(ctx, p.steps.map((s, i) => ({ t: T.chain[i], label: s.label, color: s.color })), t, CX, 205);
  ctx.restore();
  ctx.restore();
  infoPlate(ctx, p, t, ...T.plate, { y: 572 });
  tapHint(ctx, t, T.tap);
}

// ------------------------------------------------------------------ levels 4 and 5: THE RUN
// The tunnel is drawn with simple perspective: a point (X, Y, Z) in front of the camera lands at
// x = 640 + F * X / Z, y = HORIZON - F * (Y - CAM_H) / Z. Gates stand every GATE units.
const F = 560, HORIZON = 300, CAM_H = 1.7, HALF = 4.2, GATE = 14;
const proj = (X, Y, Z) => [CX + F * X / Z, HORIZON - F * (Y - CAM_H) / Z, F / Z];
function camZAt(T, t, K) {
  // monotone through (0.65, 0) and (gate_k, k*GATE), then eases to a stop 0.55 gate past the last
  const ks = [[0.65, 0]].concat(T.gates.map((g, i) => [g, (i + 1) * GATE]));
  if (t <= ks[0][0]) return 0;
  const last = ks[ks.length - 1];
  if (t >= last[0]) {
    const v = GATE / (T.gates[K - 1] - (T.gates[K - 2] ?? 0.65));
    const d = T.arrive[1] - last[0];
    const q = clamp((t - last[0]) / d);
    return last[1] + v * d * (q - q * q / 2);     // decelerate to rest
  }
  let i = 0; while (ks[i + 1][0] < t) i++;
  const [t0, z0] = ks[i], [t1, z1] = ks[i + 1];
  const q = (t - t0) / (t1 - t0);
  return lerp(z0, z1, i === 0 ? q * q * (2 - q) * 0.5 + q * 0.5 : q);
}
function zoneOf(worldZ, K) { return clamp(Math.floor(worldZ / GATE), 1, K); }  // the zone past gate k is tier k
function zoneCols(k) {
  if (k === 12) return { sky0: '#020206', sky1: '#170A2C', a: '#10122A', b: '#0A0A18', c: CYAN, c2: MAGENTA };
  const c = tierColor(k);
  return { sky0: mix(c, '#05020F', 0.82), sky1: mix(c, '#140A33', 0.45), a: mix(c, '#0A0620', 0.5), b: mix(c, '#0A0620', 0.68), c };
}
function drawTunnel(ctx, p, t, alpha) {
  const T = p.T, K = p.baseTier;
  const cz = camZAt(T, t, K);
  const zNow = zoneOf(cz + 0.5, K);
  const into = (cz % GATE) / GATE;
  const zc = zoneCols(zNow), zn = zoneCols(Math.min(K, zNow + 1));
  ctx.save(); ctx.globalAlpha *= alpha;
  // sky
  const g = ctx.createLinearGradient(0, 0, 0, HORIZON + 40);
  g.addColorStop(0, mix(zc.sky0, zn.sky0, into * 0.5)); g.addColorStop(1, mix(zc.sky1, zn.sky1, into * 0.5));
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // star dust in the sky
  const r0 = rng(5);
  for (let i = 0; i < 70; i++) {
    const x = r0() * W, y = r0() * HORIZON, tw = 0.4 + 0.6 * Math.abs(Math.sin(t * (1 + r0() * 2) + i));
    ctx.fillStyle = rgba(mix(zc.c, '#FFFFFF', 0.6), 0.5 * tw); ctx.fillRect(x, y, 2, 2);
  }
  // floor: bands of 2 units, tinted by the zone they sit in
  const near = 0.6, far = 120;
  const b0 = Math.floor(cz / 2);
  for (let b = b0 + Math.ceil(far / 2); b >= b0; b--) {
    let z0 = b * 2 - cz, z1 = z0 + 2;
    if (z1 <= near) continue;
    z0 = Math.max(z0, near);
    const zone = zoneOf(b * 2 + 1, K), cols = zoneCols(zone);
    const [xl0, y0] = proj(-HALF, 0, z0), [xr0] = proj(HALF, 0, z0), [xl1, y1] = proj(-HALF, 0, z1), [xr1] = proj(HALF, 0, z1);
    ctx.fillStyle = b % 2 ? cols.a : cols.b;
    ctx.beginPath(); ctx.moveTo(xl0, y0); ctx.lineTo(xr0, y0); ctx.lineTo(xr1, y1); ctx.lineTo(xl1, y1); ctx.closePath(); ctx.fill();
    // low side walls with a glowing top edge
    const fog = clamp(1 - z0 / 90);
    for (const sx of [-HALF, HALF]) {
      const [wx0, wy0] = proj(sx, 0, z0), [wx1, wy1] = proj(sx, 0, z1), [, wt0] = proj(sx, 1.3, z0), [, wt1] = proj(sx, 1.3, z1);
      ctx.fillStyle = b % 2 ? mix(cols.b, '#000000', 0.25) : mix(cols.a, '#000000', 0.3);
      ctx.beginPath(); ctx.moveTo(wx0, wy0); ctx.lineTo(wx1, wy1); ctx.lineTo(wx1, wt1); ctx.lineTo(wx0, wt0); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = rgba(mix(cols.c, '#FFFFFF', 0.3), 0.9 * fog); ctx.lineWidth = Math.max(1, 5 * F / z0 / 100);
      ctx.beginPath(); ctx.moveTo(wx0, wt0); ctx.lineTo(wx1, wt1); ctx.stroke();
    }
    if (b % 3 === 0) { // a bright seam across the floor every 6 units
      ctx.strokeStyle = rgba(mix(cols.c, '#FFFFFF', 0.4), 0.55 * fog); ctx.lineWidth = Math.max(1, 3 * F / z0 / 100);
      ctx.beginPath(); ctx.moveTo(xl0, y0); ctx.lineTo(xr0, y0); ctx.stroke();
    }
    // glowing rails
    ctx.strokeStyle = rgba(cols.c, 0.85 * fog); ctx.lineWidth = Math.max(1, 6 * F / z0 / 100);
    ctx.beginPath(); ctx.moveTo(xl0, y0); ctx.lineTo(xl1, y1); ctx.moveTo(xr0, y0); ctx.lineTo(xr1, y1); ctx.stroke();
  }
  // fog at the horizon
  const fg = ctx.createLinearGradient(0, HORIZON - 30, 0, HORIZON + 70);
  fg.addColorStop(0, rgba(zn.sky1, 0)); fg.addColorStop(0.5, rgba(mix(zn.c, '#FFFFFF', 0.2), 0.35)); fg.addColorStop(1, rgba(zn.sky1, 0));
  ctx.fillStyle = fg; ctx.fillRect(0, HORIZON - 30, W, 100);
  // side posts and gates, far to near
  const items = [];
  for (let z = Math.floor(cz / 3) * 3 + 3; z < cz + far; z += 3) items.push({ kind: 'post', z });
  for (let k = 1; k <= K; k++) items.push({ kind: 'gate', z: k * GATE, k });
  items.sort((a, b) => b.z - a.z);
  for (const it of items) {
    const dz = it.z - cz;
    if (dz <= near) continue;
    const fog = clamp(1 - dz / 100) * clamp(dz / 1.2);
    if (it.kind === 'post') {
      const cols = zoneCols(zoneOf(it.z, K));
      for (const side of [-1, 1]) {
        const [x, y, s] = proj(side * (HALF + 0.35), 1.3, dz);
        sprite(ctx, 'Beam', x, y, 1.0 * s, 3.0 * s, { color: side > 0 && cols.c2 ? cols.c2 : cols.c, alpha: 0.75 * fog, ay: 1, blend: 'lighter' });
      }
    } else {
      const col = tierColor(it.k);
      const [x, y, s] = proj(0, 0, dz);
      const size = 11.5 * s;
      if (it.k === 12) { // tier 12's gate is torn: a cyan left half and a magenta right half that jump apart
        const rj = rng(Math.floor(t / 0.15) + 70), j1 = (rj() - 0.3) * 0.7 * s, j2 = (rj() - 0.3) * 0.7 * s, jy = (rj() - 0.5) * 0.5 * s;
        sprite(ctx, 'Beam', x, y - 0.2 * s, 2.6 * s, 16 * s, { color: MAGENTA, alpha: 0.7 * fog, ay: 1, blend: 'lighter' });
        for (const [sgn, cc, dx, dy] of [[-1, CYAN, -j1, 0], [1, MAGENTA, j2, jy]]) {
          ctx.save(); ctx.beginPath(); ctx.rect(sgn < 0 ? x - size : x, y - size * 1.3, size, size * 1.5); ctx.clip();
          sprite(ctx, 'Gate', x + dx, y + 0.45 * s + dy, size, size, { color: cc, alpha: fog, ay: 1, blend: 'lighter' });
          sprite(ctx, 'Gate', x + dx, y + 0.45 * s + dy, size, size, { color: mix(cc, '#FFFFFF', 0.5), alpha: 0.5 * fog, ay: 1, blend: 'lighter' });
          ctx.restore();
        }
      } else {
        sprite(ctx, 'Beam', x, y - 0.2 * s, 2.6 * s, 16 * s, { color: col, alpha: 0.9 * fog, ay: 1, blend: 'lighter' });
        sprite(ctx, 'Gate', x, y + 0.45 * s, size, size, { color: col, alpha: fog, ay: 1, blend: 'lighter' });
        sprite(ctx, 'Gate', x, y + 0.45 * s, size, size, { color: mix(col, '#FFFFFF', 0.5), alpha: 0.5 * fog, ay: 1, blend: 'lighter' });
      }
      if (dz < 60) word(ctx, it.k === 12 ? glitchName(t, 12) : TIERS[it.k].name.toUpperCase(), x, y - 9.7 * s, Math.max(4, 0.95 * s),
        { alpha: fog * clamp((dz - 1.5) / 3), fill: () => ['#FFFFFF', mix(col, '#FFFFFF', 0.5), mix(col, '#000000', 0.3)] });
    }
  }
  // motes rushing past
  const r = rng(9);
  for (let i = 0; i < 90; i++) {
    const X = (r() - 0.5) * 2 * (HALF + 3), Y = r() * 6, z0 = r() * 60;
    let dz = ((z0 - cz) % 60 + 60) % 60;
    if (dz < near) continue;
    const [x, y, s] = proj(X, Y, dz);
    const cols = zoneCols(zoneOf(cz + dz, K));
    sprite(ctx, 'Glow', x, y, 0.35 * s, 0.35 * s, { color: cols.c, alpha: clamp(1 - dz / 50), blend: 'lighter' });
  }
  ctx.restore();
  return { cz, zNow };
}
function arena(ctx, p, t, alpha) {
  const k = p.baseTier, c = tierColor(k);
  ctx.save(); ctx.globalAlpha *= alpha;
  const g = ctx.createRadialGradient(CX, 380, 40, CX, 380, 760);
  g.addColorStop(0, mix(c, '#140A33', 0.55)); g.addColorStop(1, '#07040F');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 7; i++) {
    const x = 160 + i * 160;
    sprite(ctx, 'Beam', x, 520, 70, 520, { color: k === 12 && i % 2 ? MAGENTA : c, alpha: 0.35 + 0.15 * Math.sin(t * 2 + i), ay: 1, blend: 'lighter' });
  }
  // platform
  ctx.save(); ctx.translate(CX, 560); ctx.scale(1, 0.26);
  const pg = ctx.createRadialGradient(0, 0, 10, 0, 0, 420);
  pg.addColorStop(0, mix(c, '#2A1A5E', 0.5)); pg.addColorStop(1, '#120A2C');
  ctx.beginPath(); ctx.arc(0, 0, 420, 0, Math.PI * 2); ctx.fillStyle = pg; ctx.fill();
  ctx.lineWidth = 14; ctx.strokeStyle = c; ctx.stroke();
  ctx.restore();
  sprite(ctx, 'Ring', CX, 560, 860, 230, { color: c, alpha: 0.6 + 0.2 * Math.sin(t * 5), blend: 'lighter' });
  ctx.restore();
}
// the bright reveal scene behind the card (backdrop, rays, rings, the mutant, confetti)
function revealLayer(ctx, p, t, L) {
  const T = p.T;
  revealBackdrop(ctx, p, t, 0, 1);
  revealFx(ctx, p, t, T.open[0], L);
  const k = E.outBack(seg(t, ...T.mutantIn), 1.8);
  drawMutant(ctx, p, CX, 414 + Math.sin(t * 2.2) * 6, 276, { s: lerp(1.5, 1, k), alpha: seg(t, T.mutantIn[0], T.mutantIn[0] + 0.15), maxW: 430, t });
  const pal = p.tier === 7 ? ['#78FFEB', '#FF7AC8', '#FFE66B', '#FFFFFF', '#A27BFF'] :
    p.tier === 12 ? [CYAN, MAGENTA, '#FFFFFF', CYAN, MAGENTA] : [tierColor(p.tier), TIERS[p.tier].d, '#FFFFFF', '#FFD23F'];
  confetti(ctx, 14, T.open[1], t, 130, pal, { spread: 1.6 });
  if (p.tier === 12) { // faint scanlines over the whole reveal
    ctx.fillStyle = 'rgba(0,0,0,0.16)';
    for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 2);
  }
}
// tier 12's glitch screen: "(name) broke reality" over black, with scanlines and torn cyan and magenta bars.
// No flashing: the bars are thin and slide, the text resolves out of random letters.
function glitchScreen(ctx, p, t, t0, t1) {
  const tau = t - t0, a = seg(t, t0, t0 + 0.15) * (1 - seg(t, t1 - 0.2, t1));
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha *= a;
  const g = ctx.createRadialGradient(CX, CY, 40, CX, CY, 760);
  g.addColorStop(0, '#120C2A'); g.addColorStop(1, '#030308');
  ctx.fillStyle = g; ctx.fillRect(-30, -30, W + 60, H + 60);
  const r = rng(Math.floor(t / 0.12) + 400);
  for (let i = 0; i < 9; i++) {  // torn bars: slide slowly, jump a little every 0.12 s
    const y = (i * 97 + tau * (i % 2 ? 40 : -30) + 1000) % H, h = 3 + (i % 4) * 5, dx = (r() - 0.5) * 120;
    ctx.fillStyle = rgba(i % 2 ? MAGENTA : CYAN, 0.45);
    ctx.fillRect(dx + (i % 3) * 140 - 200, y, W * lerp(0.35, 0.8, r()), h);
  }
  ctx.fillStyle = 'rgba(255,255,255,0.035)';
  for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
  // the line resolves out of random letters, left to right
  const text = p.screen;
  const shown = [...text].map((ch, i) => (ch === ' ' || tau > 0.15 + i * 0.03 ? ch :
    GLITCH_CHARS[Math.floor(rng(Math.floor(t / 0.05) * 13 + i)() * GLITCH_CHARS.length)])).join('');
  const cut = text.indexOf(' ') + 1;  // the player's name stays readable once it settles; the rest keeps scrambling
  const settled = tau > 0.15 + text.length * 0.03 + 0.2 ? text.slice(0, cut) + scramble(text.slice(cut), t, 0.06, 21, 0.15) : shown;
  const jx = Math.floor(t / 0.3) % 2 ? 6 : 3;
  for (const [dx, col] of [[-jx, CYAN], [jx, MAGENTA]])
    word(ctx, settled, CX + dx, CY - 10, 62, { fill: () => [col, col, col], outline: col, ow: 2.5, depth: 0, alpha: 0.55 });
  word(ctx, settled, CX, CY - 10, 62, { fill: () => ['#FFFFFF', '#E6FFFF', '#7A6FB8'] });
  label(ctx, glitchName(t, 7), CX, CY + 62, 26, '#FFFFFF', { outline: INK, ow: 6, alpha: seg(tau, 0.3, 0.5) });
  ctx.restore();
}
// horizontal slices of the finished frame shifted sideways (tier 12 only): copies the canvas into a buffer first
let BUF;
function glitchSlices(ctx, t, amount, seed = 0, step = 0.09) {
  if (amount <= 0.01) return;
  if (!BUF) { BUF = document.createElement('canvas'); BUF.width = W; BUF.height = H; }
  const b = BUF.getContext('2d');
  b.clearRect(0, 0, W, H); b.drawImage(ctx.canvas, 0, 0);
  const r = rng(Math.floor(t / step) * 131 + seed);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  const bands = Math.round(2 + 6 * amount);
  for (let i = 0; i < bands; i++) {
    const y = Math.floor(r() * H), h = Math.floor(lerp(4, 34, r()) * (0.5 + amount)), dx = (r() - 0.5) * 2 * lerp(10, 60, amount);
    ctx.drawImage(BUF, 0, y, W, h, dx, y, W, h);
    ctx.fillStyle = rgba(r() < 0.5 ? CYAN : MAGENTA, 0.35 * amount); ctx.fillRect(0, y, W, 2);
  }
  ctx.restore();
}
let OFF;
function sceneRun(ctx, p, t) {
  const T = p.T, L = p.level, G = L === 'glitch', big = L === 'legend' || G;
  const K = p.baseTier;
  const chainIdx = T.chain.filter(s => t >= s).length;
  const curTierRun = () => { const cz = camZAt(T, t, K); return clamp(Math.floor((cz + 0.4) / GATE), 0, K); };
  const passed = curTierRun();
  const curTier = chainIdx ? p.steps[chainIdx - 1].tier : Math.max(1, passed);
  const boltCol = i => (G ? (i % 2 ? MAGENTA : CYAN) : p.steps[i].color);  // tier 12: bolts alternate cyan and magenta
  const runShake = big ? seg(t, T.gates[Math.floor(K / 2)], T.gates[K - 1]) * 2.5 : 0;
  const shakes = T.chain.map((s, i) => [s, 0.3, p.steps[i].tier > (i ? p.steps[i - 1].tier : p.baseTier) ? 14 : 8])
    .concat([[T.open[0], 0.5, big ? 14 : 8]]);
  let [sx, sy] = shakeAt(t, shakes);
  sx += Math.sin(t * 63) * runShake; sy += Math.cos(t * 71) * runShake;
  ctx.save(); ctx.translate(sx, sy);

  if (t < T.black[1]) {
    // world fades out as the tunnel opens around the egg
    const fadeIn = seg(t, ...T.fade);
    if (fadeIn < 1) drawWorld(ctx, 0.5 + 0.4 * fadeIn, 4);
    const arriveK = seg(t, ...T.arrive);
    if (arriveK < 1) drawTunnel(ctx, p, t, E.outCubic(fadeIn) * (1 - E.inOutSine(arriveK)));
    if (arriveK > 0) arena(ctx, p, t, E.inOutSine(arriveK));
    // speed lines from the vanishing point
    const speed = seg(t, T.gates[0], T.gates[K - 1]) * (1 - arriveK);
    const r = rng(21);
    for (let i = 0; i < 40; i++) {
      const a = r() * 6.283, ph = r(), q = ((t * (1.2 + speed * 2.4) + ph) % 1), d = lerp(80, 820, q * q);
      sprite(ctx, 'SpeedLine', CX + Math.cos(a) * d, HORIZON + Math.sin(a) * d * 0.8, 8, 140 + 260 * q,
        { color: '#FFFFFF', alpha: speed * 0.45 * Math.sin(q * Math.PI), rot: a - Math.PI / 2, blend: 'lighter' });
    }
    // gate passes: a soft edge tint in the new tier's colour
    T.gates.forEach((g0, i) => vignette(ctx, tierColor(i + 1), 0.55 * Math.max(0, 1 - Math.abs(t - g0 - 0.06) / 0.3)));
    // the egg rides ahead of the camera, then lands on the platform
    const c = tierColor(curTier);
    const runY = 520 + Math.abs(Math.sin(t * 9)) * -14 * (1 - arriveK);
    const landY = lerp(runY, 562, E.outBack(arriveK, 1.6));
    const eh = lerp(150, 200, arriveK);
    // chain: lightning, vignette, sparks
    T.chain.forEach((s, i) => {
      const tau = t - s, col = boltCol(i);
      if (tau >= -0.05 && tau < 0.32) {
        const fl = [1, 0.55, 1, 0.7, 0.9, 0.4][Math.floor(Math.max(0, tau) * 30) % 6];
        bolt(ctx, (i % 3) + 1, CX + (i % 2 ? 26 : -18), -20, landY - eh * 0.85, col, fl * (1 - seg(tau, 0.2, 0.32)));
        if (p.steps[i].tier > (i ? p.steps[i - 1].tier : p.baseTier)) // tier up: a second bolt
          bolt(ctx, ((i + 1) % 3) + 1, CX - 70, -20, landY - eh * 0.7, mix(col, '#FFFFFF', 0.3), fl * 0.8 * (1 - seg(tau, 0.2, 0.32)));
      }
      vignette(ctx, col, 0.62 * Math.max(0, tau < 0.1 ? tau / 0.1 : 1 - (tau - 0.1) / 0.45));
      sprite(ctx, 'Glow', CX, landY - eh * 0.5, 600, 600, { color: col, alpha: 0.8 * Math.max(0, 1 - Math.abs(tau - 0.05) / 0.35), blend: 'lighter' });
      burst(ctx, 80 + i, 18, CX, landY - eh * 0.6, tau, { names: ['Sparkle'], v: [320, 560], size: [24, 44], life: 0.6, colors: ['#FFFFFF', col], blend: 'lighter' });
      ring(ctx, 'Ring_Shock', CX, landY - 10, tau, 0.5, 60, 520, col, 0.9, 0.35);
    });
    const outK = seg(t, ...T.black);
    sprite(ctx, 'Glow', CX, landY - eh * 0.5, 360, 360, { color: c, alpha: 0.7 * (1 - outK), blend: 'lighter' });
    drawEgg(ctx, CX, landY, eh, { fill: p.egg[0], spots: p.egg[1], glow: 0.35 + 0.15 * Math.sin(t * 12) + 0.3 * seg(t, T.chain[0] ?? 99, T.black[0]),
      glowColor: curTier === 12 ? (Math.floor(t / 0.25) % 2 ? MAGENTA : CYAN) : c,
      rot: Math.sin(t * 9) * 0.08 * (1 - arriveK) + Math.sin(t * 60) * 0.04 * seg(t, T.chain[0] ?? 99, T.black[0]),
      crack: chainIdx >= 3 ? 3 : chainIdx, alpha: 1 - outK });
    // HUD: counter plate + popups
    const plateA = seg(t, T.gates[0] - 0.3, T.gates[0]) * (1 - outK);
    let power;
    if (!chainIdx) {
      const k = passed;
      if (k === 0) power = 0;
      else {
        const from = TIERS[k].from, to = k < K ? TIERS[k + 1].from : p.base;
        const s0 = T.gates[k - 1], s1 = k < K ? T.gates[k] : T.arrive[0] + 0.3;
        power = lerp(from, to, seg(t, s0, s1));
      }
    } else {
      const i = chainIdx - 1, prev = i > 0 ? p.steps[i - 1].power : p.base;
      power = lerp(prev, p.steps[i].power, E.outCubic(seg(t, T.chain[i], T.chain[i] + 0.35)));
    }
    const lastEvt = Math.max(...T.gates.filter(s => t >= s), ...T.chain.filter(s => t >= s), -1);
    counterPlate(ctx, CX, 82, power, curTier, plateA, Math.max(0, 1 - (t - lastEvt) / 0.2), { t, scrambleDigits: curTier === 12 });
    // TIER UP tag when a bonus lifts the tier
    T.chain.forEach((s, i) => {
      const up = p.steps[i].tier > (i ? p.steps[i - 1].tier : p.baseTier);
      const tau = t - s;
      if (up && tau > 0 && tau < 0.9) {
        const k = E.outBack(clamp(tau / 0.2), 2.5);
        word(ctx, 'TIER UP!', CX + 250, 70, 30 * k, { alpha: (1 - seg(tau, 0.7, 0.9)) * (1 - outK),
          fill: () => ['#FFFFFF', tierColor(p.steps[i].tier), tierDeep(p.steps[i].tier)], letter: () => ({ rot: 0.12 }) });
      }
    });
    ctx.save(); ctx.globalAlpha *= 1 - outK;
    popupStack(ctx, p.steps.map((s, i) => ({ t: T.chain[i], label: s.label, color: s.color })), t, CX, 215);
    ctx.restore();
    // the fade to black
    ctx.fillStyle = `rgba(0,0,0,${E.inOutSine(outK)})`; ctx.fillRect(-30, -30, W + 60, H + 60);
  } else {
    ctx.fillStyle = '#000'; ctx.fillRect(-30, -30, W + 60, H + 60);
  }

  // heartbeat ring, then (tier 12) it tears in two, or (others) it collapses into a line
  const c = tierColor(p.tier);
  if (t >= T.black[1] - 0.1 && t < T.open[1]) {
    T.beats.forEach((b, i) => {
      const q = (t - b) / 0.45;
      if (q < -0.6 || q > 1) return;
      const grow = q < 0 ? 0.6 + 0.4 * (q + 0.6) / 0.6 : 1 - 0.35 * E.outCubic(q);
      const r = (46 + i * 10) * grow;
      const a = q < 0 ? clamp((q + 0.6) / 0.3) : 1 - E.inQuad(q) * 0.85;
      sprite(ctx, 'Ring', CX, CY, r * 2, r * 2, { color: c, alpha: a, blend: 'lighter' });
      sprite(ctx, 'Glow', CX, CY, r * 4, r * 4, { color: c, alpha: a * 0.45, blend: 'lighter' });
      sprite(ctx, 'Glow', CX, CY, 18, 18, { color: '#FFFFFF', alpha: a, blend: 'lighter' });
    });
    if (G) {
      const q = seg(t, ...T.tear);
      if (t >= T.tear[0] && q < 1) {
        const r = 56 * (1 + 0.15 * q);
        for (const [sgn, col] of [[-1, CYAN], [1, MAGENTA]]) {
          const ox = sgn * 70 * E.outCubic(q), oy = sgn * 18 * E.outCubic(q);
          ctx.save(); ctx.beginPath();  // each piece keeps its own half of the ring
          if (sgn < 0) ctx.rect(-40, -40, CX + ox + 40, H + 80); else ctx.rect(CX + ox, -40, W, H + 80);
          ctx.clip();
          sprite(ctx, 'Ring', CX + ox, CY + oy, r * 2, r * 2, { color: col, alpha: 1 - 0.7 * q, blend: 'lighter' });
          sprite(ctx, 'Glow', CX + ox, CY + oy, r * 3.5, r * 3.5, { color: col, alpha: 0.4 * (1 - q), blend: 'lighter' });
          ctx.restore();
        }
      }
      glitchScreen(ctx, p, t, ...T.screen);
    } else {
      const col = seg(t, ...T.collapse);
      if (col > 0 && t < T.line[0]) {
        const r = lerp(30, 4, E.inCubic(col));
        sprite(ctx, 'Ring', CX, CY, r * 2, r * 2, { color: c, alpha: 1, blend: 'lighter' });
        sprite(ctx, 'Glow', CX, CY, 60, 60, { color: '#FFFFFF', alpha: col, blend: 'lighter' });
      }
      const ln = seg(t, ...T.line);
      if (ln > 0 && t < T.open[1]) {
        const hh = lerp(8, 640, E.outCubic(ln));
        sprite(ctx, 'Line_Glow', CX, CY, 34, hh, { color: c, alpha: 1, blend: 'lighter' });
        sprite(ctx, 'Line_Glow', CX, CY, 12, hh, { color: '#FFFFFF', alpha: 1, blend: 'lighter' });
      }
    }
  }

  // the reveal: the line opens like a door onto the bright scene (tier 12: it tears in, slice by slice)
  if (t >= T.open[0]) {
    const op = E.inCubic(seg(t, ...T.open));
    if (G) {
      if (!OFF) { OFF = document.createElement('canvas'); OFF.width = W; OFF.height = H; }
      const o = OFF.getContext('2d');
      o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over';
      o.clearRect(0, 0, W, H);
      revealLayer(o, p, t, L);
      const n = 16, bh = H / n, r = rng(808);
      for (let i = 0; i < n; i++) {
        const t0 = T.open[0] + r() * 0.22, k = E.outCubic(seg(t, t0, t0 + 0.13));
        if (k <= 0) continue;
        const dx = (i % 2 ? 1 : -1) * (1 - k) * W * 0.6;
        ctx.drawImage(OFF, 0, i * bh, W, bh + 1, dx, i * bh, W, bh + 1);
        if (k < 1) { ctx.fillStyle = rgba(i % 2 ? MAGENTA : CYAN, 0.7 * (1 - k)); ctx.fillRect(dx, i * bh, W, 3); }
      }
    } else {
      const half = lerp(4, W / 2 + 40, op);
      ctx.save();
      ctx.beginPath(); ctx.rect(CX - half, -40, half * 2, H + 80); ctx.clip();
      revealLayer(ctx, p, t, L);
      ctx.restore();
      // bright edges of the opening (a glow, never a full-screen flash)
      if (op < 1) {
        for (const sgn of [-1, 1]) sprite(ctx, 'Line_Glow', CX + sgn * half, CY, 60, 900, { color: '#FFFFFF', alpha: 1 - op * 0.6, blend: 'lighter' });
        sprite(ctx, 'Glow', CX, CY, 900, 900, { color: '#FFFFFF', alpha: 0.5 * Math.sin(op * Math.PI), blend: 'lighter' });
      }
    }
    ring(ctx, 'Ring_Shock', CX, CY, t - T.open[1], 0.7, 80, 760, G ? CYAN : c, 0.9);
    if (big) ring(ctx, 'Ring_Shock', CX, CY, t - T.open[1] - 0.15, 0.7, 80, 760, G ? MAGENTA : TIERS[p.tier].d, 0.8);
    // the counter comes back on top, then caption, typed rarity, subtitle and the card
    const kc = E.outBack(seg(t, T.counter, T.counter + 0.4), 1.6);
    counterPlate(ctx, CX, lerp(-80, 64, kc), p.power, p.tier, seg(t, T.counter, T.counter + 0.15), 0, { scale: 0.8, t });
    const ca = seg(t, T.caption, T.caption + 0.25);
    if (ca > 0) label(ctx, p.caption, CX, 136, 22, '#FFFFFF', { alpha: ca, outline: INK, ow: 7 });
    typedTitle(ctx, p, t, T.title, 190, 76, '!!');
    const sa = seg(t, T.subtitle, T.subtitle + 0.3);
    if (sa > 0) {
      const s = lerp(1.4, 1, E.outBack(sa, 2));
      word(ctx, (p.source === 'Splice' ? 'SPLICED!' : 'HATCHED!'), CX, 258, 28 * s, { alpha: sa, fill: () => ['#FFFFFF', '#FFF3B0', '#C99A1A'] });
    }
    infoPlate(ctx, p, t, ...T.plate, { y: 574 });
    if (T.announce) {
      const k2 = E.outBack(seg(t, T.announce, T.announce + 0.35), 1.4) * (1 - seg(t, T.end - 0.4, T.end));
      if (k2 > 0) {
        const y = lerp(-50, 34, k2), w = 440;
        ctx.save(); ctx.translate(W - w / 2 - 18, y);
        rrect(ctx, -w / 2, -22 + 4, w, 44, 22); ctx.fillStyle = '#7A0A1E'; ctx.fill();
        rrect(ctx, -w / 2, -22, w, 44, 22); ctx.fillStyle = CREAM; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = UI_INK; ctx.stroke();
        label(ctx, '★  ' + p.announce, 0, 1, 17, UI_INK);
        ctx.restore();
      }
    }
  }
  ctx.restore();
  tapHint(ctx, t, 0.6);
  if (G) { // tier 12: slices of the frame jump sideways in short bursts
    const pulse = (period, on) => ((t % period) < on ? 1 : 0);
    const inTunnel = t >= T.gates[K - 1] && t < T.black[0] ? 0.35 * pulse(0.55, 0.12) : 0;
    const onScreen = t >= T.tear[0] && t < T.screen[1] ? 0.55 * pulse(0.4, 0.14) : 0;
    const onCard = t >= T.open[1] + 0.5 ? 0.3 * pulse(1.3, 0.1) : 0;
    glitchSlices(ctx, t, Math.max(inTunnel, onScreen, onCard), 3);
  }
}

// ------------------------------------------------------------------ entry points
const SCENES = { pop: scenePop, shine: sceneShine, climb: sceneClimb, run: sceneRun, legend: sceneRun, glitch: sceneRun };
let CTX;
function renderAt(level, t) {
  const p = PREVIEWS[level];
  CTX = CTX || document.getElementById('c').getContext('2d');
  const ctx = CTX;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  SCENES[level](ctx, p, t);
  // fade out at the very end of each preview
  const fo = seg(t, p.T.end - 0.3, p.T.end);
  if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
}
const sceneDuration = level => PREVIEWS[level].T.end;
function dumpTimelines() {
  const out = {};
  for (const [k, p] of Object.entries(PREVIEWS)) {
    out[k] = { name: p.name, tier: TIERS[p.tier].name, baseTier: TIERS[p.baseTier].name, base: p.base, power: p.power,
      steps: p.steps.map(s => ({ label: s.label, power: s.power, tier: TIERS[s.tier].name })), T: p.T };
  }
  return JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1);
}
Object.assign(window, { renderAt, sceneDuration, dumpTimelines, PREVIEWS, init });
init();
