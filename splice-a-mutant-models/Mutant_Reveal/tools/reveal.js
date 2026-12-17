/* Grow a Mutant: Mutant Reveal preview engine (version 2).
 *
 * Draws every frame of the six reveal levels (five plus tier 12) on a 1280 x 720 canvas, deterministic in time, so
 * render_previews.js can step through it frame by frame. All beat times come from timeline(); dumpTimelines() writes them,
 * with the sound cues, to timelines.json, which the spec's tables and make_sound.py are made from.
 *
 * Sprites are the white/grey PNGs in ../2_Sprites, tinted with a multiply exactly like Roblox's ImageColor3. Each mutant is
 * a 72-frame turntable (tools/turntables, one frame every 5 degrees), so it can spin in and sway. Nothing here flashes the
 * whole screen: the brightest moment is a soft radial glow.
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
    name: 'Spider', tt: 'Spider', base: 10, bonuses: [], income: '+27/s', chips: [],
    source: 'Sprout Stand', again: 'Hatch again',
  },
  shine: {
    name: 'Horned Wolf', tt: 'Wolf_Horns', base: 60, income: '+805/s', chips: ['Horns +15%'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 }],
    source: 'Bloom Stand', again: 'Hatch again',
  },
  climb: {
    name: 'Gold Horned Dragon', tt: 'Dragon_Gold', base: 550, income: '+13.8M/s', chips: ['Horns +15%', 'Gold'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 }, { label: 'GOLD AURA ×1.8', color: '#FFC832', mult: 1.8 }],
    source: 'Mythic Egg', again: 'Equip',
  },
  run: {
    name: 'Rainbow Winged Kitsune', tt: 'Kitsune_Rainbow', base: 420, income: '+21.3M/s',
    chips: ['Horns +15%', 'Wings +45%', 'Rainbow'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 / 1 },
              { label: 'WINGS +45%', color: '#4FA8FF', mult: 1.6 / 1.15 },
              { label: 'RAINBOW AURA ×5', color: '#FF78DC', mult: 5 }],
    source: 'Chromatic Egg', again: 'Equip', caption: 'ULTRA RARE', ttScale: 1.1,
  },
  legend: {
    name: 'Crowned Gold Leviathan', tt: 'Leviathan_Gold_Crown', base: 35000, income: '+1.06B/s',
    chips: ['Crown +110%', 'Gold', 'Colossal'],
    bonuses: [{ label: 'CROWN +110%', color: '#FFB020', mult: 2.1 },
              { label: 'GOLD AURA ×1.8', color: '#FFC832', mult: 1.8 },
              { label: 'COLOSSAL SIZE!', color: '#4FE3FF', mult: 1, size: true }],
    source: 'Splice', again: 'Equip', caption: 'ULTRA RARE', ttScale: 1.25,
    announce: 'Tester got a Crowned Gold Leviathan!',
  },
  glitch: {  // tier 12: a Glitch body (power 250,000), spliced with Horns and the Shadow aura
    name: 'Shadow Horned Glitch', tt: 'Glitch_Shadow_Horns', base: 250000, income: '+30.2B/s',
    chips: ['Horns +15%', 'Shadow'],
    bonuses: [{ label: 'HORNS +15%', color: '#9EA3B8', mult: 1.15 },
              { label: 'SHADOW AURA ×8', color: '#9646FF', mult: 8 }],
    source: 'Splice', again: 'Equip', caption: '1 IN 250,000',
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
// the counter's number: one decimal under 10 ("0.4"), whole numbers with commas from 10 up ("1,139"); "x" is drawn after it
const fmtX = v => (v < 10 ? (Math.floor(v * 10 + 1e-6) / 10).toFixed(1) : Math.floor(v + 1e-6).toLocaleString('en-US'));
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
// the egg wears the colours of the tier the counter has reached; it flips to the next one at each tier
const eggColors = k => (k === 12 ? { fill: '#34304E', spots: CYAN } : { fill: mix('#FFFFFF', tierColor(k), 0.3), spots: tierColor(k) });

// ------------------------------------------------------------------ assets
const IMG = {}, TT = {};
const TT_FRAMES = 72, TT_HERO = -25;   // turntable: 72 frames, 5 degrees apart; the resting three-quarter view is -25 degrees
const SPRITES = ['Glow', 'Rays', 'Beam', 'Line_Glow', 'Vignette', 'Ring', 'Ring_Thick', 'Ring_Shock', 'Ring_Dashed',
  'Sparkle', 'Bolt_1_Glow', 'Bolt_1_Core', 'Bolt_2_Glow', 'Bolt_2_Core', 'Bolt_3_Glow', 'Bolt_3_Core', 'Gate', 'Puff',
  'Shard_1', 'Shard_2', 'Shard_3', 'Shard_4', 'Confetti_Rect', 'Confetti_Circle', 'Confetti_Star', 'SpeedLine',
  'Egg_Fill', 'Egg_Spots', 'Egg_Line', 'Egg_Crack_1', 'Egg_Crack_2', 'Egg_Crack_3',
  'Egg_Top_Fill', 'Egg_Top_Spots', 'Egg_Top_Line', 'Egg_Bottom_Fill', 'Egg_Bottom_Spots', 'Egg_Bottom_Line',
  'Pedestal', 'Sunburst', 'Crack_Beam', 'Ribbon'];
const load = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => rej(src); i.src = src; });
async function init() {
  await Promise.all(SPRITES.map(async s => { IMG[s] = await load('../2_Sprites/' + s + '.png'); }));
  await Promise.all(Object.values(PREVIEWS).map(async p => {
    TT[p.tt] = await Promise.all(Array.from({ length: TT_FRAMES }, (_, i) => load(`turntables/${p.tt}/t_${String(i).padStart(2, '0')}.png`)));
  }));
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
function textWidth(text, size, spacing = 0.03) {
  const c = textWidth.c || (textWidth.c = document.createElement('canvas').getContext('2d'));
  c.font = `700 ${size}px Fredoka`;
  const chars = [...text];
  return chars.reduce((a, ch) => a + c.measureText(ch).width, 0) + spacing * size * (chars.length - 1);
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
  const h = 46;
  ctx.save(); ctx.globalAlpha *= alpha;
  rrect(ctx, x - w / 2, y - h / 2 + 6, w, h, 14); ctx.fillStyle = mix(fill, '#000000', 0.3); ctx.fill();
  rrect(ctx, x - w / 2, y - h / 2, w, h, 14); ctx.fillStyle = fill; ctx.fill();
  ctx.lineWidth = 3.5; ctx.strokeStyle = UI_INK; ctx.stroke();
  ctx.restore();
  label(ctx, text, x, y + 1, 22, '#FFFFFF', { outline: UI_INK, ow: 6, alpha });
}

// ------------------------------------------------------------------ camera
// Zoom punches (fast in, slow out), slow push-ins, a little roll, and shake. The world gets all of it; the UI layer
// (counter, popups, title, card) only gets 30% of the shake.
const punchEnv = k => (k < 0.12 ? E.outQuad(k / 0.12) : Math.pow(1 - (k - 0.12) / 0.88, 2));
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
function camAt(T, t) {
  let z = 1, roll = 0;
  for (const [t0, amp, dur] of T.zooms) { const k = (t - t0) / dur; if (k >= 0 && k <= 1) z += amp * punchEnv(k); }
  for (const [t0, t1, amp, rel] of T.pushes) z += amp * E.inOutSine(seg(t, t0, t1)) * (1 - E.outCubic(seg(t, rel, rel + 0.45)));
  for (const [t0, amp, dur] of T.rolls) { const k = (t - t0) / dur; if (k >= 0 && k <= 1) roll += amp * Math.sin(k * Math.PI * 3) * (1 - k) * (1 - k); }
  const [sx, sy] = shakeAt(t, T.shakes);
  return { z, roll, sx, sy };
}
function applyCam(ctx, cam, fx, fy) {
  ctx.translate(fx + cam.sx, fy + cam.sy); ctx.rotate(cam.roll); ctx.scale(cam.z, cam.z); ctx.translate(-fx, -fy);
}

// ------------------------------------------------------------------ pieces
function drawWorld(ctx, dim, blur = 0) {
  ctx.save();
  if (blur) ctx.filter = `blur(${blur}px)`;
  ctx.drawImage(IMG.bg, -60, -60, W + 120, H + 120);
  ctx.restore();
  ctx.fillStyle = `rgba(14,8,40,${dim})`;
  ctx.fillRect(-60, -60, W + 120, H + 120);
}
function drawEgg(ctx, x, y, h, o = {}) { // (x, y) = bottom centre (or the point at o.ay, measured from the top)
  const w = h * 512 / 640, part = o.part ? 'Egg_' + o.part + '_' : 'Egg_', ay = o.ay ?? 1;
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(o.rot ?? 0);
  ctx.scale(o.sx ?? 1, o.sy ?? 1);
  ctx.globalAlpha *= o.alpha ?? 1;
  ctx.drawImage(tinted(part + 'Fill', o.fill), -w / 2, -h * ay, w, h);
  ctx.drawImage(tinted(part + 'Spots', o.spots), -w / 2, -h * ay, w, h);
  if (o.glow) { // the egg lights up from inside in the tier colour
    ctx.save(); ctx.globalAlpha *= o.glow; ctx.globalCompositeOperation = 'lighter';
    ctx.drawImage(tinted(part + 'Fill', o.glowColor), -w / 2, -h * ay, w, h); ctx.restore();
  }
  if (o.shine) { // a white sheen as it turns edge-on during a flip
    ctx.save(); ctx.globalAlpha *= o.shine; ctx.globalCompositeOperation = 'lighter';
    ctx.drawImage(tinted(part + 'Fill', '#FFFFFF'), -w / 2, -h * ay, w, h); ctx.restore();
  }
  ctx.drawImage(IMG[part + 'Line'], -w / 2, -h * ay, w, h);
  if (o.crack && !o.part) ctx.drawImage(IMG['Egg_Crack_' + o.crack], -w / 2, -h, w, h);
  ctx.restore();
}
const SIL = new Map();
function silhouette(key, im, color) {  // a picture as one flat colour (for tier 12's colour ghosts)
  const k = key + '|' + color;
  if (SIL.has(k)) return SIL.get(k);
  const c = document.createElement('canvas');
  c.width = im.width; c.height = im.height;
  const x = c.getContext('2d');
  x.drawImage(im, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = color; x.fillRect(0, 0, c.width, c.height);
  SIL.set(k, c);
  return c;
}
// the mutant from its turntable: (x, feetY) is where its feet touch the ground; ang in degrees (0 = facing the camera)
function drawTT(ctx, p, x, feetY, h, ang, o = {}) {
  const fr = TT[p.tt];
  h *= p.ttScale ?? 1;
  const idx = a => { const q = ((a % 360) + 360) % 360 / 5; return [Math.floor(q) % TT_FRAMES, q - Math.floor(q)]; };
  const im0 = fr[0];
  let hh = h, ww = hh * im0.width / im0.height;
  const maxW = (o.maxW ?? h * 1.5) * (p.ttScale ?? 1);
  if (ww > maxW) { ww = maxW; hh = ww * im0.height / im0.width; }
  const put = (img, alpha, dx = 0) => {
    if (alpha <= 0.003) return;
    ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x + dx, feetY); ctx.scale(o.sx ?? 1, o.sy ?? 1);
    ctx.drawImage(img, -ww / 2, -hh * 0.97, ww, hh); ctx.restore();
  };
  const A = o.alpha ?? 1;
  const [i0, f] = idx(ang);
  if ((o.spin ?? 0) > 240) // spinning fast: faint copies of the last few angles behind it
    for (let g = 3; g >= 1; g--) put(fr[idx(ang - g * Math.min(36, o.spin * 0.02))[0]], A * 0.16 / g);
  if (p.tier === 12) { // cyan and magenta ghosts either side, jumping wider now and then
    const t = o.t ?? 0, jump = Math.floor(t) % 2 === 0 && (t % 1) < 0.12 ? 3 : 1;
    put(silhouette(`${p.tt}${i0}`, fr[i0], CYAN), A * 0.5, -6 * jump);
    put(silhouette(`${p.tt}${i0}`, fr[i0], MAGENTA), A * 0.5, 6 * jump);
  }
  put(fr[i0], A);
  if (f > 0.03) put(fr[(i0 + 1) % TT_FRAMES], A * f);
}
// how the mutant comes in: 'egg' = leaps out of the bottom shell spinning, 'sky' = drops from above spinning; then it
// lands with a squash and sways about its three-quarter view
function mutantPose(t, [t0, t1], turns, from) {
  const k = seg(t, t0, t1), dur = t1 - t0;
  if (t < t1) {
    const ang = TT_HERO - 360 * turns * (1 - E.outCubic(k));
    const spin = 360 * turns * 3 * (1 - k) * (1 - k) / dur;
    if (from === 'egg') return { dy: -115 * 4 * k * (1 - k) - (1 - k) * 40, s: lerp(0.3, 1, E.outCubic(clamp(k * 1.6))), ang, spin, sx: 1, sy: 1 };
    return { dy: lerp(-760, 0, E.inQuad(k)), s: 1, ang, spin, sx: lerp(0.9, 1, k), sy: lerp(1.15, 1, k) };
  }
  const q = t - t1, sq = 0.24 * Math.exp(-q * 6) * Math.cos(q * 19);
  return { dy: 0, s: 1, ang: TT_HERO + 14 * Math.sin(q * 1.15) * clamp(q * 1.5), spin: 0,
    sx: 1 + sq * 0.8, sy: (1 - sq) * (1 + 0.014 * Math.sin(t * 2.6)) };
}
// a burst of things flying out from a point, deterministic
function burst(ctx, seed, n, x, y, tau, o) {
  if (tau < 0 || tau > o.life) return;
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const a = o.angle ? lerp(o.angle[0], o.angle[1], r()) : r() * Math.PI * 2;
    const v = lerp(o.v[0], o.v[1], r()), sz = lerp(o.size[0], o.size[1], r()), spin = (r() - 0.5) * 10;
    const life = o.life * lerp(0.7, 1, r());
    const k = clamp(tau / life);
    if (k >= 1) continue;
    const d = v * E.outCubic(k) * o.life;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * (o.squash ?? 1) + (o.gravity ?? 0) * tau * tau;
    const name = o.names[i % o.names.length];
    const col = o.colors ? o.colors[i % o.colors.length] : undefined;
    const sc = o.grow ? lerp(0.4, 1.2, k) : lerp(1, 0.4, k);
    sprite(ctx, name, px, py, sz * sc, sz * sc, { color: col, alpha: (o.alpha ?? 1) * (1 - E.inQuad(k)), rot: spin * tau, blend: o.blend });
  }
}
function ring(ctx, name, x, y, tau, dur, r0, r1, color, alpha = 1, squash = 1) {
  if (tau < 0 || tau > dur) return;
  const k = E.outCubic(tau / dur);
  const r = lerp(r0, r1, k);
  sprite(ctx, name, x, y, r * 2, r * 2 * squash, { color, alpha: alpha * (1 - E.inQuad(tau / dur)), blend: 'lighter' });
}
// dust kicked up sideways where something lands
function dust(ctx, seed, x, y, tau, size = 1) {
  burst(ctx, seed, 8, x, y, tau, { names: ['Puff'], v: [220 * size, 340 * size], size: [60 * size, 100 * size], life: 0.55, grow: true,
    alpha: 0.75, squash: 0.22, angle: [Math.PI * 0.95, Math.PI * 2.05] });
  ring(ctx, 'Ring', x, y, tau, 0.45, 40 * size, 230 * size, '#FFFFFF', 0.7, 0.25);
}
// shell pieces with gravity, bouncing on the floor; simulated in small steps so every frame agrees
function shellBits(ctx, seed, n, x, y, floorY, tau, color, o = {}) {
  if (tau < 0 || tau > 1.7) return;
  const r = rng(seed), dt = 1 / 120;
  for (let i = 0; i < n; i++) {
    const a = lerp(-Math.PI * 0.97, -Math.PI * 0.03, r()), v = lerp(o.v0 ?? 520, o.v1 ?? 980, r());
    let vx = Math.cos(a) * v, vy = Math.sin(a) * v, px = x + (r() - 0.5) * 70, py = y + (r() - 0.5) * 50;
    const sz = lerp(o.s0 ?? 34, o.s1 ?? 62, r()), fl = floorY + lerp(-8, 30, r());
    let spin = (r() - 0.5) * 16, rot = r() * 6;
    for (let s = 0; s < tau; s += dt) {
      vy += 2100 * dt; px += vx * dt; py += vy * dt; rot += spin * dt;
      if (py > fl && py < fl + 40 && vy > 0 && Math.abs(px - x) < (o.floorW ?? 170)) { py = fl; vy *= -0.36; vx *= 0.65; spin *= 0.55; }
    }
    sprite(ctx, 'Shard_' + (1 + (i % 4)), px, py, sz, sz, { color, alpha: 1 - seg(tau, 1.15, 1.7), rot });
  }
}
function confetti(ctx, seed, t0, t, n, palette, o = {}) {  // falling from the top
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
// confetti cannons: two bursts from the bottom corners that rise, slow down and flutter down
function cannons(ctx, seed, t0, t, n, palette) {
  const tau = t - t0;
  if (tau < 0 || tau > 4.2) return;
  const r = rng(seed), g = 900, k = 3.4;
  const shapes = ['Confetti_Rect', 'Confetti_Rect', 'Confetti_Circle', 'Confetti_Star'];
  for (let i = 0; i < n; i++) {
    const side = i % 2 ? 1 : -1, delay = r() * 0.22, sp = lerp(2000, 3000, r()), ang = lerp(0.22, 0.78, r());
    const sz = lerp(14, 26, r()), rs = lerp(3, 8, r()), ph = r() * 6.28, sway = lerp(2, 4, r());
    const q = tau - delay;
    if (q < 0) continue;
    const vx = -side * Math.sin(ang) * sp, vy = -Math.cos(ang) * sp, e = (1 - Math.exp(-k * q)) / k;
    const x = (side < 0 ? 20 : W - 20) + vx * e + Math.sin(q * sway + ph) * 26 * clamp(q - 0.4);
    const y = H + 30 + (vy + g / k) * e - g * q / k;
    if (y > H + 40 && q > 0.5) continue;
    ctx.save(); ctx.globalAlpha *= 1 - seg(q, 3.2, 4);
    ctx.translate(x, y); ctx.rotate(q * rs + ph); ctx.scale(Math.cos(q * rs * 1.4 + ph), 1);
    ctx.drawImage(tinted(shapes[i % 4], palette[i % palette.length]), -sz / 2, -sz / 2, sz, sz);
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
function vignette(ctx, color, alpha) {
  if (alpha <= 0.003) return;
  sprite(ctx, 'Vignette', CX, CY, W * 1.2, H * 1.35, { color, alpha, ax: 0.5, ay: 0.5 });
}
// a turning two-tone sunburst
function sunburst(ctx, x, y, size, c1, c2, alpha, rot) {
  sprite(ctx, 'Sunburst', x, y, size, size, { color: c1, alpha, rot, blend: 'lighter' });
  if (c2) sprite(ctx, 'Sunburst', x, y, size * 0.92, size * 0.92, { color: c2, alpha: alpha * 0.7, rot: rot + Math.PI / 20, blend: 'lighter' });
}
function pedestal(ctx, x, y, color, rim, t, alpha = 1, w = 330) {  // (x, y) = middle of its top face
  sprite(ctx, 'Pedestal', x, y, w, w * 420 / 1024 * 0.72, { color, alpha, ay: 150 / 420 });
  sprite(ctx, 'Ring', x, y, w * 0.9, w * 0.2, { color: rim, alpha: alpha * (0.55 + 0.15 * Math.sin(t * 4)), blend: 'lighter' });
}
// beams of light shooting out of the cracks: n beams, k = 0..1 strength
function crackBeams(ctx, x, y, n, k, color, t) {
  if (k <= 0 || n <= 0) return;
  const angs = [-0.5, 0.55, -1.2, 1.15, -0.05, 0.95, -0.85, 1.55];
  for (let i = 0; i < n; i++) {
    const ki = clamp((k - (i / n) * 0.55) / 0.45);
    if (ki <= 0) continue;
    const a = angs[i % angs.length], len = (220 + 260 * ki) * (0.88 + 0.12 * Math.sin(t * 11 + i * 2.1));
    const ox = x + Math.sin(a) * 34, oy = y - Math.cos(a) * 34;
    sprite(ctx, 'Crack_Beam', ox, oy, 70 + 70 * ki, len, { color, alpha: ki * 0.9, rot: a, ay: 1, blend: 'lighter' });
    sprite(ctx, 'Crack_Beam', ox, oy, 26 + 24 * ki, len * 0.85, { color: '#FFFFFF', alpha: ki * 0.7, rot: a, ay: 1, blend: 'lighter' });
  }
}
// sparks pulled in toward the egg while it charges
function suckIn(ctx, seed, x, y, n, k, t, color) {
  if (k <= 0 || n <= 0) return;
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const a = r() * 6.283, R0 = lerp(380, 640, r()), ph = r(), rate = lerp(1.0, 1.6, r());
    const q = (t * rate * (0.7 + k) + ph) % 1;
    const d = R0 * Math.pow(1 - q, 1.6) + 26;
    const px = x + Math.cos(a) * d, py = y + Math.sin(a) * d * 0.8, al = k * Math.sin(q * Math.PI);
    sprite(ctx, 'SpeedLine', px, py, 7, 40 + 150 * q, { color, alpha: al * 0.75, rot: a - Math.PI / 2, blend: 'lighter' });
    sprite(ctx, 'Sparkle', px, py, 22, 22, { color: '#FFFFFF', alpha: al, blend: 'lighter' });
  }
}

// ------------------------------------------------------------------ the counter: "<number>x"
// Each digit rolls like an odometer: the last digit turns over in the last quarter of every step, a higher digit turns
// only while every digit below it is rolling from 9 to 0. When it climbs fast, the low digits blur into a spin.
function odometer(ctx, v, x, y, size, o = {}) {
  const s = fmtX(v), Pmin = v < 10 ? 0.1 : 1, chars = [...s];
  const dw = textWidth('0', size, 0) * 1.04, sw = textWidth(',', size, 0) * 1.15, xs = size * 0.78, xw = textWidth('x', xs, 0);
  const widths = chars.map(c => (c >= '0' && c <= '9' ? dw : sw));
  const total = widths.reduce((a, b) => a + b, 0) + xw + size * 0.06;
  const intDigits = s.split('.')[0].replace(/,/g, '').length;
  const n = Math.floor(v / Pmin + 1e-6), fr = v / Pmin - n;
  const sameShape = fmtX((n + 1) * Pmin + Pmin * 1e-3).length === s.length;  // no roll across 9.9 -> 10 or 999 -> 1,000
  const rollH = size * 1.15;
  let k = 0, cx = x - total / 2;
  ctx.save(); ctx.beginPath(); ctx.rect(x - total / 2 - 30, y - size * 0.5, total + 60, size * 1.04); ctx.clip();
  chars.forEach((c, i) => {
    const w = widths[i];
    if (c >= '0' && c <= '9') {
      const place = k < intDigits ? Math.pow(10, intDigits - 1 - k) : 0.1;
      k++;
      const ratio = Math.round(place / Pmin), cur = +c;
      const g = !o.still && sameShape && (n + 1) % ratio === 0 && fr > 0.75 ? E.outCubic((fr - 0.75) * 4) : 0;
      const glyph = o.scramble ? o.scramble(c, i) : c;
      word(ctx, glyph, cx + w / 2, y - g * rollH, size, o.digit);
      if (g > 0) word(ctx, String((cur + 1) % 10), cx + w / 2, y + (1 - g) * rollH, size, o.digit);
    } else word(ctx, c, cx + w / 2, y, size, o.digit);
    cx += w;
  });
  ctx.restore();
  word(ctx, 'x', cx + size * 0.06 + xw / 2, y + size * 0.07, xs, o.x);
  return total;
}
function counterPlate(ctx, x, y, v, tier, alpha, o = {}) {
  if (alpha <= 0.003) return;
  ctx.save();
  ctx.globalAlpha *= alpha;
  const w = 340, h = 112, pop = o.pop ?? 0, s = (o.scale ?? 1) * (1 + 0.14 * pop), t = o.t ?? 0;
  ctx.translate(x, y); ctx.scale(s, s);
  const c = tier === 12 ? (Math.floor(t / 0.25) % 2 ? MAGENTA : CYAN) : tierColor(tier);
  const heat = tier / 12;  // the plate glows hotter the higher it gets
  sprite(ctx, 'Glow', 0, 6, w * (1.35 + 0.9 * heat), h * (2.0 + 1.6 * heat), { color: c, alpha: 0.35 + 0.35 * heat + 0.3 * pop, blend: 'lighter' });
  if (tier >= 5) sparkles(ctx, 401, t, 4 + tier, 0, 0, w * 0.62, h * 0.75, mix(c, '#FFFFFF', 0.4), 22, 0.8);
  rrect(ctx, -w / 2, -h / 2 + 6, w, h, 22); ctx.fillStyle = '#0B0620'; ctx.fill();
  rrect(ctx, -w / 2, -h / 2, w, h, 22);
  const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#2B1E5E'); g.addColorStop(1, '#170E3A');
  ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 5; ctx.strokeStyle = c; ctx.stroke();
  ctx.lineWidth = 2.5; ctx.strokeStyle = INK; rrect(ctx, -w / 2 - 3.5, -h / 2 - 3.5, w + 7, h + 7, 25); ctx.stroke();
  // the number and its x
  const scr = o.scrambleDigits ? (() => { const r = rng(Math.floor(t / 0.07) * 59 + 3); return ch => (r() < 0.35 ? '#%&?$'[Math.floor(r() * 5)] : ch); })() : null;
  odometer(ctx, v, 0, -11, 54, { digit: { fill: () => ['#FFFFFF', '#E9E4FF', '#8C80D0'] }, scramble: scr, still: o.still,
    x: { fill: () => [mix(c, '#FFFFFF', 0.55), c, tier === 12 ? '#B0009A' : tierDeep(tier)] } });
  // the tier name flips over when the tier changes
  const fl = o.flip && o.flip.k < 1 ? o.flip : null;
  const showTier = fl && fl.k < 0.5 ? fl.from : tier;
  ctx.save(); ctx.translate(0, h / 2 - 18); ctx.scale(1, fl ? Math.max(0.05, Math.abs(Math.cos(Math.PI * fl.k))) : 1);
  if (showTier === 12) { // the name scrambles, with cyan and magenta ghosts either side
    const name = glitchName(t, 5);
    label(ctx, name, -3, 0, 21, MAGENTA, { alpha: 0.7 });
    label(ctx, name, 3, 0, 21, CYAN, { alpha: 0.7 });
    label(ctx, name, 0, 0, 21, '#FFFFFF', { outline: INK, ow: 6 });
  } else {
    label(ctx, tierText(showTier), 0, 0, 21, tierColor(showTier), { outline: INK, ow: 6 });
  }
  ctx.restore();
  ctx.restore();
}
// where the counter sits: at the top while the egg is in play, then a little smaller and higher for the card
function counterAt(t, t0) {
  const k = E.inOutCubic(seg(t, t0, t0 + 0.4));
  return { y: lerp(84, 64, k), scale: lerp(1, 0.8, k) };
}
// the counter's value: keys are [time, value, ease]; values move on a log scale so small and huge numbers both climb steadily
const lerpLog = (a, b, k) => Math.exp(lerp(Math.log(a + 1), Math.log(b + 1), k)) - 1;
function counterValue(T, t) {
  const K = T.ckeys;
  if (t <= K[0][0]) return K[0][1];
  for (let i = 1; i < K.length; i++) {
    if (t < K[i][0]) {
      const [a, va] = K[i - 1], [b, vb, ease] = K[i];
      const k = seg(t, a, b);
      return lerpLog(va, vb, ease === 'out' ? E.outCubic(k) : ease === 'io' ? E.inOutSine(k) : k);
    }
  }
  return K[K.length - 1][1];
}
function counterState(p, t) {
  const T = p.T, v = counterValue(T, t), tier = Math.max(1, tierOf(v));
  let flip = null;
  for (let s = t; s > t - 0.32; s -= 1 / 60) {
    const a = Math.max(1, tierOf(counterValue(T, s - 1 / 60)));
    if (a !== Math.max(1, tierOf(counterValue(T, s)))) { flip = { k: (t - s) / 0.32, from: a }; break; }
  }
  const pop = T.bumps.reduce((m, b) => Math.max(m, t >= b ? 1 - (t - b) / 0.25 : 0), 0);
  return { v, tier, flip, pop };
}

// a bonus bursts out of the egg, holds big in the middle, then flies in an arc into the counter
function bonusFlyer(ctx, b, t, from, to) {
  const tau = t - b.t;
  if (tau < 0 || tau > 0.9) return;
  const hold = [CX, 222];
  let x, y, s, rot;
  if (tau < 0.55) {
    const k = E.outBack(clamp(tau / 0.24), 2.2);
    x = lerp(from[0], hold[0], E.outCubic(clamp(tau / 0.24))); y = lerp(from[1], hold[1], E.outCubic(clamp(tau / 0.24)));
    s = lerp(0.2, 1.15, k) - 0.15 * seg(tau, 0.24, 0.55); rot = -0.06 + Math.sin(tau * 18) * 0.03 * seg(tau, 0.2, 0.55);
  } else {
    const k = E.inOutCubic(seg(tau, 0.55, 0.85)), side = b.side ?? 1;
    const c1 = [CX + side * 330, 150];
    x = (1 - k) * (1 - k) * hold[0] + 2 * (1 - k) * k * c1[0] + k * k * to[0];
    y = (1 - k) * (1 - k) * hold[1] + 2 * (1 - k) * k * c1[1] + k * k * to[1];
    s = lerp(1, 0.32, k); rot = side * 0.25 * Math.sin(k * Math.PI);
    for (let j = 1; j <= 4; j++) { // trail
      const kj = Math.max(0, k - j * 0.06);
      const tx = (1 - kj) * (1 - kj) * hold[0] + 2 * (1 - kj) * kj * c1[0] + kj * kj * to[0];
      const ty = (1 - kj) * (1 - kj) * hold[1] + 2 * (1 - kj) * kj * c1[1] + kj * kj * to[1];
      sprite(ctx, 'Sparkle', tx, ty, 34 - j * 5, 34 - j * 5, { color: b.color, alpha: 0.8 - j * 0.15, blend: 'lighter' });
    }
  }
  if (tau > 0.85) return;
  const c = b.color;
  sprite(ctx, 'Glow', x, y, 420 * s, 200 * s, { color: c, alpha: 0.55, blend: 'lighter' });
  word(ctx, b.label, x, y, 50 * s, { fill: () => ['#FFFFFF', mix(c, '#FFFFFF', 0.3), mix(c, '#000000', 0.35)], letter: () => ({ rot }) });
}
// "TIER UP!" on a diagonal band that slams in from the left and slides out to the right
function tierUpBanner(ctx, t, t0, tier) {
  const tau = t - t0;
  if (tau < 0 || tau > 1.0) return;
  const kin = E.outBack(clamp(tau / 0.2), 1.5), kout = E.inCubic(seg(tau, 0.78, 1.0));
  const c = tierColor(tier);
  ctx.save(); ctx.translate(CX + lerp(-W * 1.2, 0, kin) + kout * W * 1.3, 292); ctx.rotate(-0.09);
  ctx.globalAlpha *= 0.94;
  const g = ctx.createLinearGradient(0, -48, 0, 48); g.addColorStop(0, mix(c, '#FFFFFF', 0.25)); g.addColorStop(1, tierDeep(tier));
  ctx.fillStyle = g; ctx.fillRect(-W * 0.8, -48, W * 1.6, 96);
  ctx.fillStyle = INK; ctx.fillRect(-W * 0.8, -54, W * 1.6, 7); ctx.fillRect(-W * 0.8, 47, W * 1.6, 7);
  ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(-W * 0.8, -44, W * 1.6, 8);
  ctx.globalAlpha /= 0.94;
  word(ctx, 'TIER UP!', -110, -4, 60, { fill: () => ['#FFFFFF', '#FFF3B0', '#C99A1A'], letter: i => ({ dy: Math.sin(t * 9 + i) * 2 }) });
  word(ctx, tierText(tier), 200, -2, 42, { fill: () => [tierLight(tier), c, tierDeep(tier)] });
  ctx.restore();
}
let OFFT;
// draws something into a spare canvas, then sweeps a slanted band of light across it (only where it is drawn)
function withShine(ctx, t, tS, period, box, draw) {
  if (!OFFT) { OFFT = document.createElement('canvas'); OFFT.width = W; OFFT.height = H; }
  const o = OFFT.getContext('2d');
  o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, W, H);
  o.setTransform(ctx.getTransform());
  draw(o);
  const q = t >= tS ? ((t - tS) % period) / 0.6 : 2;
  if (q < 1) {
    const [x0, y0, x1, y1] = box, bx = lerp(x0 - 120, x1 + 120, E.inOutSine(q)), sk = (y1 - y0) * 0.35;
    o.globalCompositeOperation = 'source-atop';
    const g = o.createLinearGradient(bx - 80, 0, bx + 80, 0);
    g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,255,255,0.85)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    o.fillStyle = g; o.beginPath();
    o.moveTo(bx - 80 + sk, y0); o.lineTo(bx + 80 + sk, y0); o.lineTo(bx + 80 - sk, y1); o.lineTo(bx - 80 - sk, y1); o.closePath(); o.fill();
  }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(OFFT, 0, 0); ctx.restore();
}
// the rarity word on a ribbon: the ribbon unfurls, the letters slam in one by one, then a shine sweeps across now and then
function ribbonTitle(ctx, p, t, t0, y, size, bang, tShine) {
  if (t < t0) return;
  const G = p.tier === 12, text = G ? TIERS[12].name : p.tierName() + bang, n = [...text].length;
  const tw = textWidth(text, size), rw = tw / 0.7 + size * 2.6, rh = size * 2.75;
  const ku = E.outBack(seg(t, t0, t0 + 0.32), 1.5);
  ctx.save(); ctx.translate(CX, y + size * 0.06); ctx.scale(Math.max(0.01, ku), lerp(0.6, 1, ku));
  sprite(ctx, 'Ribbon', 0, 0, rw, rh, { color: G ? '#3A2C80' : mix(tierColor(p.tier), '#FFFFFF', 0.12) });
  if (G) { sprite(ctx, 'Ribbon', -4, 0, rw, rh, { color: CYAN, alpha: 0.25, blend: 'lighter' }); sprite(ctx, 'Ribbon', 4, 0, rw, rh, { color: MAGENTA, alpha: 0.25, blend: 'lighter' }); }
  ctx.restore();
  const letter = i => {
    const q = (t - t0 - 0.12 - i * 0.055) / 0.16;
    if (q < 0) return { a: 0 };
    const k = E.outBack(clamp(q), 1.4);
    const settled = q > 1 ? Math.sin(t * 3 + i * 0.6) * 2.5 * clamp(q - 1) : 0;
    return { s: lerp(3.2, 1, k), a: clamp(q * 2.5), dy: lerp(-34, 0, k) + settled, rot: lerp(i % 2 ? 0.45 : -0.45, 0, k) };
  };
  if (G) {  // random letters slam in and lock one by one into ?@$73.gndkx!, then keep scrambling a little
    const locked = t0 + 0.12 + n * 0.055 + 0.3;
    const shown = t > locked ? scramble(text, t, 0.12, 9, 0.12) : [...text].map((ch, i) =>
      (t < t0 + 0.12 + i * 0.055 + 0.16 ? GLITCH_CHARS[Math.floor(rng(Math.floor(t / 0.05) * 17 + i)() * GLITCH_CHARS.length)] : ch)).join('');
    const jx = Math.floor(t / 0.5) % 3 === 0 ? 7 : 4;
    for (const [dx, col] of [[-jx, CYAN], [jx, MAGENTA]])
      word(ctx, shown, CX + dx, y, size, { fill: () => [col, col, col], outline: col, ow: size * 0.04, depth: 0, alpha: 0.55, letter });
    word(ctx, shown, CX, y, size, { fill: titleFill(p), depth: size * 0.1, letter });
    return;
  }
  withShine(ctx, t, tShine, 2.4, [CX - tw / 2, y - size * 0.75, CX + tw / 2, y + size * 0.65],
    o => word(o, text, CX, y, size, { fill: titleFill(p), depth: size * 0.1, letter }));
}
function infoPlate(ctx, p, t, t0, t1, o = {}) {
  const k = E.outBack(seg(t, t0, t1), 1.3);
  if (k <= 0) return;
  const y = lerp(H + 140, o.y ?? 592, k);
  ctx.save();
  const nw = word(ctx, p.name, CX, y, o.nameSize ?? 38, { fill: () => ['#FFFFFF', '#F1EEFF', '#9C92D6'] });
  const bx = CX - nw / 2 - 52, by = y - 4, pulse = 1 + 0.06 * Math.sin(t * 6);  // NEW badge
  ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.18); ctx.scale(pulse, pulse);
  rrect(ctx, -38, -17, 76, 34, 10); ctx.fillStyle = '#FF4F7B'; ctx.fill(); ctx.lineWidth = 3.5; ctx.strokeStyle = INK; ctx.stroke();
  label(ctx, 'NEW!', 0, 1, 19, '#FFFFFF', { outline: INK, ow: 5 });
  ctx.restore();
  // chips: the number, income, traits
  const chips = [[fmtX(p.power) + 'x', tierLight(p.tier)], [p.income, '#B8F5A0'], ...p.chips.map(c => [c, '#E9E4FF'])];
  ctx.font = '900 17px Nunito';
  const widths = chips.map(([tx]) => ctx.measureText(tx).width + 28);
  const gap = 10, total = widths.reduce((a, b) => a + b, 0) + gap * (chips.length - 1);
  let x = CX - total / 2;
  chips.forEach(([tx, col], i) => { chip(ctx, tx, x + widths[i] / 2, y + 44, col); x += widths[i] + gap; });
  ctx.restore();
  const kb = E.outBack(seg(t, t1 - 0.1, t1 + 0.25), 1.4);
  if (kb > 0) {
    button(ctx, 'Awesome!', CX - 105, lerp(H + 60, H - 34, kb), 190, '#7ED957', 1);
    button(ctx, p.again, CX + 105, lerp(H + 60, H - 34, kb), 190, '#A27BFF', 1);
  }
}
function tapHint(ctx, t, t0) {
  const a = clamp((t - t0) / 0.3) * (0.55 + 0.25 * Math.sin(t * 4));
  if (a > 0) label(ctx, 'tap anywhere to skip', W - 120, H - 18, 15, '#FFFFFF', { alpha: a * 0.8, outline: INK, ow: 4 });
}

// ------------------------------------------------------------------ the reveal look (shared)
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
function revealBackdrop(ctx, p, t, strength, cy = CY) {
  if (strength <= 0.003) return;
  const P = revealPalette(p);
  const g = ctx.createRadialGradient(CX, cy - 20, 20, CX, cy, 800);
  g.addColorStop(0, mix(P.mid, '#FFFFFF', 0.15)); g.addColorStop(0.45, P.mid); g.addColorStop(1, P.edge);
  ctx.save(); ctx.globalAlpha *= strength; ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120);
  if (p.tier === 7) { // Chromatic: a slow rainbow wheel under everything
    const cg = ctx.createConicGradient(t * 0.35, CX, cy);
    for (let i = 0; i <= 6; i++) cg.addColorStop(i / 6, hsv(i / 6, 0.7, 1));
    ctx.globalAlpha *= 0.35; ctx.globalCompositeOperation = 'overlay'; ctx.fillStyle = cg; ctx.fillRect(-60, -60, W + 120, H + 120);
  }
  ctx.restore();
  sunburst(ctx, CX, cy, 1900, P.rays[0], P.rays[1] ?? null, 0.26 * strength, t * 0.14);
}
function revealFx(ctx, p, t, t0, lvl, cy = CY) {
  // rays, rings, glow and particles behind the mutant, from the moment it appears
  const tau = t - t0;
  if (tau < -0.2) return;
  const c = tierColor(p.tier), a = clamp((tau + 0.2) / 0.4);
  const big = lvl === 'run' || lvl === 'legend' || lvl === 'glitch';
  const P = revealPalette(p);
  P.rays.forEach((rc, i) => sprite(ctx, 'Rays', CX, cy - 10, (big ? 1500 : 1150) + 80 * i, (big ? 1500 : 1150) + 80 * i,
    { color: rc, alpha: a * (big ? 0.7 : 0.55) / Math.sqrt(P.rays.length), blend: 'lighter', rot: t * (i % 2 ? -0.12 : 0.16) + i * 0.7 }));
  sprite(ctx, 'Glow', CX, cy, big ? 540 : 520, big ? 540 : 520, { color: big ? P.rays[P.rays.length - 1] : mix(c, '#FFFFFF', 0.2), alpha: a * (big ? 0.38 : 0.45), blend: 'lighter' });
  if (lvl !== 'pop') {
    const rings = lvl === 'legend' || lvl === 'glitch' ? 3 : lvl === 'run' || lvl === 'climb' ? 2 : 1;
    for (let i = 0; i < rings; i++) {
      const rr = [330, 410, 480][i];
      const pop = E.outBack(clamp((tau - i * 0.08) / 0.5), 1.4);
      sprite(ctx, 'Ring_Dashed', CX, cy, rr * 2 * pop, rr * 2 * pop * 0.92,
        { color: P.ring[i % P.ring.length], alpha: a * 0.55, blend: 'lighter', rot: t * (i % 2 ? -0.35 : 0.25) });
    }
  }
  if (big || lvl === 'climb') { // drifting motes rising out
    const r = rng(31);
    for (let i = 0; i < 46; i++) {
      const ang = r() * 6.283, sp = lerp(60, 170, r()), ph = r() * 3, sz = lerp(10, 26, r());
      const q = ((tau + ph) % 3) / 3, d = 120 + sp * q * 3;
      sprite(ctx, i % 3 ? 'Sparkle' : 'Glow', CX + Math.cos(ang) * d, cy + Math.sin(ang) * d * 0.75, sz, sz,
        { color: P.rays[i % P.rays.length], alpha: a * Math.sin(q * Math.PI) * 0.9, blend: 'lighter' });
    }
  }
  sparkles(ctx, 77, t, big ? 18 : 10, CX, cy, big ? 470 : 360, big ? 290 : 230, '#FFFFFF', big ? 40 : 30, a);
}
const confettiPalette = p => (p.tier === 7 ? ['#78FFEB', '#FF7AC8', '#FFE66B', '#FFFFFF', '#A27BFF'] :
  p.tier === 12 ? [CYAN, MAGENTA, '#FFFFFF', CYAN, MAGENTA] : [tierColor(p.tier), TIERS[p.tier].d, '#FFFFFF', '#FFD23F', tierLight(p.tier)]);

// ------------------------------------------------------------------ timelines
// Levels 1 to 3 play on a stage: the egg drops onto a pedestal and flips through the tiers while the counter climbs.
const STAGE = {
  pop:   { ground: 508, eggH: 235, mutH: 250, turns: 1, charge: 0.6, spin: 0.62, beams: 0, suck: 0, cannons: 0, rain: 0, push: 0.05, burst: 0.6, title: 62, gaps: [1.15, 1, 1] },
  shine: { ground: 508, eggH: 248, mutH: 268, turns: 1.5, charge: 0.9, spin: 0.75, beams: 4, suck: 28, cannons: 56, rain: 0, push: 0.08, burst: 0.85, title: 72, gaps: [0.95, 0.88, 0.55] },
  climb: { ground: 508, eggH: 258, mutH: 278, turns: 2, charge: 1.2, spin: 0.9, beams: 7, suck: 46, cannons: 76, rain: 70, push: 0.12, burst: 1, title: 76, gaps: [0.9, 0.86, 0.5] },
};
// Levels 4 to 6 race down the tier tunnel: first gap between gates, how much each gap shrinks, shortest gap (s)
const GATE_SPEED = { run: [1.5, 0.86, 0.7], legend: [1.25, 0.88, 0.5], glitch: [1.2, 0.88, 0.45] };
function bonusSteps(p, T, starts) {  // counter keys and tier changes for the bonus chain
  starts.forEach((b, i) => {
    const arr = b + 0.85, prev = i ? p.steps[i - 1] : { power: p.base, tier: p.baseTier };
    T.ckeys.push([arr, prev.power, 'lin'], [arr + 0.6, p.steps[i].power, 'out']);
    if (p.steps[i].tier > prev.tier) { T.eggFlips.push({ t: arr + 0.02, tier: p.steps[i].tier }); T.tierUps.push({ t: arr + 0.12, tier: p.steps[i].tier }); }
  });
}
function stageTimeline(p) {
  const L = p.level, S = STAGE[L], T = { kind: 'stage', tierUps: [] };
  T.dim = [0, 0.5]; T.drop = [0.35, 0.8]; T.land = 0.8;
  const cs = 1.25, [d0, f, dmin] = S.gaps;
  T.flips = [];
  let t = cs, d = d0;
  for (let j = 2; j <= p.baseTier; j++) { t += d; T.flips.push(t); d = Math.max(dmin, d * f); }
  T.climbEnd = t + 0.9;
  T.ckeys = [[cs, 0, 'lin'], ...T.flips.map((ft, i) => [ft, TIERS[i + 2].from, 'lin']), [T.climbEnd, p.base, 'out']];
  T.eggFlips = T.flips.map((ft, i) => ({ t: ft, tier: i + 2 }));
  T.bonus = p.steps.map((s, i) => T.climbEnd + 0.4 + i * 1.3);
  bonusSteps(p, T, T.bonus);
  const afterB = T.bonus.length ? T.bonus[T.bonus.length - 1] + 1.6 : T.climbEnd + 0.35;
  T.charge = [afterB, afterB + S.charge];
  T.burst = T.charge[1];
  T.cracks = L === 'pop' ? [T.charge[0] + 0.05, T.charge[0] + 0.25, T.charge[0] + 0.45]
    : [T.flips[Math.floor(T.flips.length / 2)] + 0.25, T.climbEnd + 0.1, T.charge[0] + 0.3];
  T.mutantIn = [T.burst + 0.05, T.burst + 0.05 + S.spin];
  T.title = T.mutantIn[1] - 0.12;
  T.confetti = T.burst + 0.12;
  const n = [...p.tierName()].length + 1;
  T.shine = T.title + 0.12 + n * 0.055 + 0.35;
  T.plate = [Math.max(T.mutantIn[1] + 0.2, T.shine - 0.15)]; T.plate[1] = T.plate[0] + 0.4;
  T.tap = T.plate[1] + 0.2;
  T.end = T.plate[1] + 2.4;
  T.zooms = [[T.land, 0.03, 0.35], ...T.eggFlips.map(e => [e.t + 0.42, 0.045, 0.4]), ...T.bonus.map(b => [b, 0.03, 0.3]),
    [T.burst, 0.07 * S.burst, 0.8], [T.mutantIn[1], 0.04, 0.4]];
  T.pushes = [[T.charge[0], T.burst, S.push, T.burst]];
  T.rolls = [[T.burst, 0.03 * S.burst, 1.0]];
  T.shakes = [[T.land, 0.25, 5], ...T.eggFlips.map(e => [e.t + 0.42, 0.18, 3]), [T.burst, 0.55, 13 * S.burst], [T.mutantIn[1], 0.3, 6]];
  T.bumps = [...T.eggFlips.map(e => e.t + 0.1), ...T.bonus.map(b => b + 0.85)];
  return T;
}
function runTimeline(p) {
  const L = p.level, T = { kind: 'run', tierUps: [] }, big = L !== 'run';
  const [d0, f, dmin] = GATE_SPEED[L];
  const gates = [];
  let t = 1.0, d = d0;
  for (let k = 1; k <= p.baseTier; k++) { t += d; gates.push(t); d = Math.max(dmin, d * f); }
  T.fade = [0, 0.6]; T.start = 1.0;
  T.gates = gates;
  const last = gates[gates.length - 1];
  T.arrive = [last + 0.15, last + 1.0];
  T.ckeys = [...gates.map((g, i) => [g, TIERS[i + 1].from, 'lin']), [T.arrive[0] + 0.45, p.base, 'out']];
  T.eggFlips = gates.slice(1).map((g, i) => ({ t: g, tier: i + 2 }));
  T.chain = [];
  p.steps.forEach((s, i) => T.chain.push(i ? T.chain[i - 1] + 1.5 + (p.steps[i - 1].tier > (i > 1 ? p.steps[i - 2].tier : p.baseTier) ? 0.45 : 0) : T.arrive[1] + 0.35));
  T.bonus = T.chain;
  bonusSteps(p, T, T.chain);
  const c1 = T.chain.length ? T.chain[T.chain.length - 1] + 1.75 : T.arrive[1] + 0.5;
  const beats = L === 'legend' ? 3 : 2;
  T.black = [c1, c1 + 0.4];
  T.beats = Array.from({ length: beats }, (_, i) => T.black[1] + 0.3 + i * 0.6);
  const lb = T.beats[beats - 1];
  if (L === 'glitch') {  // the ring tears in two, the glitch screen plays, then the reveal tears in
    T.tear = [lb + 0.5, lb + 0.9];
    T.screen = [T.tear[1], T.tear[1] + 1.7];
    T.open = [T.screen[1], T.screen[1] + 0.35];
  } else {
    T.collapse = [lb + 0.5, lb + 0.78];
    T.line = [T.collapse[1], T.collapse[1] + 0.32];
    T.open = [T.line[1], T.line[1] + 0.38];
  }
  T.mutantIn = [T.open[0] + 0.15, T.open[0] + 0.95];
  T.counter = T.open[1];
  T.caption = T.open[1] + 0.1;
  T.title = T.open[1] + 0.35;
  const n = [...p.tierName()].length + (L === 'glitch' ? 0 : 2);
  T.shine = T.title + 0.12 + n * 0.055 + 0.35;
  T.subtitle = T.title + 0.12 + n * 0.055 + 0.25 + (L === 'glitch' ? 0.25 : 0);
  T.plate = [T.subtitle + 0.4, T.subtitle + 0.8];
  T.announce = L === 'legend' ? T.plate[0] : null;
  T.confetti = T.open[1];
  T.tap = T.plate[1] + 0.2;
  T.end = T.plate[1] + 2.4;
  const up = i => p.steps[i].tier > (i ? p.steps[i - 1].tier : p.baseTier);
  T.zooms = [...gates.map(g => [g, 0.06, 0.45]), ...T.chain.map(c => [c, 0.05, 0.4]), [T.arrive[1] - 0.05, 0.04, 0.4],
    ...T.beats.map(b => [b, 0.03, 0.4]), [T.open[0], 0.08, 0.9], [T.mutantIn[1], 0.04, 0.4]];
  T.pushes = [];
  T.rolls = [[T.open[0], 0.03, 1.1]];
  T.shakes = [...gates.map(g => [g, 0.2, 3]), ...T.chain.map((c, i) => [c, 0.3, up(i) ? 14 : 8]), [T.arrive[1] - 0.05, 0.25, 6],
    [T.open[0], 0.5, big ? 14 : 8], [T.mutantIn[1], 0.3, 7]];
  T.bumps = [...gates, ...T.chain.map(c => c + 0.85)];
  return T;
}
for (const p of Object.values(PREVIEWS)) {
  p.tierName = () => tierText(p.tier);
  p.T = STAGE[p.level] ? stageTimeline(p) : runTimeline(p);
}

// the egg's pose on the stage: drop, landing squash, flips (a hop and a full turn, the colour changes when it is edge-on),
// a jolt when a bonus strikes, and the shaking charge
function flipOf(T, t) {  // -> { dy, turn (x scale), shine, tier }
  let dy = 0, turn = 1, shine = 0, tier = 1;
  for (const e of T.eggFlips) {
    const q = (t - e.t) / 0.42;
    if (q >= 0.25) tier = Math.max(tier, e.tier);
    if (q >= 0 && q < 1) { dy -= 80 * Math.sin(Math.PI * q); turn = Math.cos(2 * Math.PI * q); shine = 1 - Math.abs(turn); }
  }
  return { dy, turn: Math.sign(turn || 1) * Math.max(0.06, Math.abs(turn)), shine, tier };
}
function eggPose(T, t) {
  const spring = (t0, amp) => { const q = t - t0; return q < 0 || q > 0.9 ? 0 : amp * Math.exp(-q * 7) * Math.cos(q * 22); };
  if (t < T.land) {
    const k = seg(t, ...T.drop);
    return { dy: lerp(-620, 0, E.inQuad(k)), sx: 1 - 0.1 * k, sy: 1 + 0.14 * k, rot: lerp(-0.5, 0, k), shine: 0, tier: 1, alpha: k > 0 ? 1 : 0, grow: 1 };
  }
  const fl = flipOf(T, t);
  let sq = spring(T.land, 0.3);
  const prog = seg(t, T.land, T.charge[0]);
  let rot = Math.sin(t * 4.2) * lerp(0.03, 0.08, prog) * (fl.shine > 0 ? 0.3 : 1);
  for (const e of T.eggFlips) {
    sq += spring(e.t + 0.42, 0.22);
    const q = (t - (e.t - 0.12)) / 0.12;  // a crouch before the hop
    if (q >= 0 && q < 1) sq += 0.14 * Math.sin(Math.PI * q);
  }
  for (const b of T.bonus) sq += spring(b, 0.16);
  const ch = seg(t, ...T.charge);
  if (ch > 0) { rot += Math.sin(t * 63) * 0.07 * ch; sq += -0.06 * ch + 0.05 * Math.sin(t * 34) * ch; }
  return { dy: fl.dy, sx: fl.turn * (1 + sq * 0.8), sy: 1 - sq, rot, shine: fl.shine * 0.8, tier: fl.tier, alpha: 1, grow: 1 + 0.08 * ch };
}

// ------------------------------------------------------------------ levels 1 to 3: the stage
function sceneStage(ctx, p, t) {
  const T = p.T, S = STAGE[p.level], G0 = S.ground, ex = CX, L = p.level;
  const cs = counterState(p, t);
  const pose = eggPose(T, t);
  const stageTier = t < T.burst ? Math.max(pose.tier, 1) : p.tier;
  const c = tierColor(stageTier);
  const heat = clamp(Math.log(cs.v + 1) / Math.log(p.power + 1));
  const cam = camAt(T, t);
  const eggC = G0 - S.eggH * 0.5;   // middle of the egg
  ctx.save(); applyCam(ctx, cam, CX, eggC);
  // world, then the stage: backdrop, sunburst, spotlight, pedestal
  const dimK = E.outCubic(seg(t, ...T.dim));
  drawWorld(ctx, 0.6 * dimK, 4 * dimK);
  const bg = ctx.createRadialGradient(CX, eggC, 30, CX, eggC, 760);
  bg.addColorStop(0, mix(c, '#1A0E40', 0.58)); bg.addColorStop(0.55, mix(c, '#120A30', 0.8)); bg.addColorStop(1, '#07040F');
  ctx.save(); ctx.globalAlpha *= 0.86 * dimK * (1 - seg(t, T.burst, T.burst + 0.4)); ctx.fillStyle = bg; ctx.fillRect(-60, -60, W + 120, H + 120); ctx.restore();
  if (t < T.burst + 0.4) sunburst(ctx, CX, eggC, 1500, mix(c, '#FFFFFF', 0.35), null, (0.07 + 0.11 * heat) * dimK * (1 - seg(t, T.burst, T.burst + 0.4)), t * (0.1 + 0.25 * heat));
  revealBackdrop(ctx, p, t, seg(t, T.burst - 0.05, T.burst + 0.35), CY + 10);
  sprite(ctx, 'Beam', CX, -40, 480, G0 + 70, { color: '#FFFFFF', alpha: 0.13 * dimK, rot: Math.PI, ay: 1, blend: 'lighter' });
  vignette(ctx, c, 0.3 * dimK);
  const pedY = G0 + lerp(170, 0, E.outBack(seg(t, 0.08, 0.5), 1.4));
  sprite(ctx, 'Glow', ex, eggC, 600, 600, { color: c, alpha: (0.3 + 0.35 * heat) * dimK, blend: 'lighter' });
  pedestal(ctx, ex, pedY, mix(c, '#FFFFFF', 0.55), c, t, dimK, 360);
  // after the burst: rays and rings behind the mutant
  if (t >= T.burst - 0.1) revealFx(ctx, p, t, T.burst, L, CY + 10);
  const tb = t - T.burst;
  if (t < T.burst) {
    // shadow, sparks pulled in, the egg, crack beams
    const air = clamp(-pose.dy / 400);
    ctx.save(); ctx.globalAlpha *= 0.35 * pose.alpha * (1 - air * 0.7); ctx.fillStyle = '#000';
    ctx.beginPath(); ctx.ellipse(ex, G0 + 4, 74 * (1 - air * 0.5), 15 * (1 - air * 0.5), 0, 0, 6.283); ctx.fill(); ctx.restore();
    const ch = seg(t, ...T.charge);
    suckIn(ctx, 50, ex, eggC, S.suck, ch, t, mix(c, '#FFFFFF', 0.3));
    const crack = t >= T.cracks[2] ? 3 : t >= T.cracks[1] ? 2 : t >= T.cracks[0] ? 1 : 0;
    const cols = eggColors(pose.tier);
    drawEgg(ctx, ex, G0 + pose.dy, S.eggH * pose.grow, { rot: pose.rot, sx: pose.sx, sy: pose.sy, fill: cols.fill, spots: cols.spots, crack,
      glow: 0.12 + 0.25 * heat + 0.5 * ch, glowColor: c, shine: pose.shine, alpha: pose.alpha });
    crackBeams(ctx, ex, eggC + 10, S.beams, ch, mix(c, '#FFFFFF', 0.2), t);
    // each flip: a ring and sparks in the new tier's colour; each crack: a puff of sparks
    T.eggFlips.forEach((e, i) => {
      const tau = t - e.t - 0.1;
      ring(ctx, 'Ring', ex, eggC - 40, tau, 0.5, 60, 260, tierColor(e.tier), 0.9);
      burst(ctx, 20 + i, 12, ex, eggC - 40, tau, { names: ['Sparkle'], v: [260, 420], size: [22, 36], life: 0.5, colors: ['#FFFFFF', tierColor(e.tier)], blend: 'lighter' });
    });
    T.cracks.forEach((ct, i) => burst(ctx, 40 + i, 7, ex, eggC - 30, t - ct, { names: ['Sparkle'], v: [140, 220], size: [20, 30], life: 0.4, colors: [c], blend: 'lighter' }));
  }
  dust(ctx, 3, ex, G0, t - T.land, 0.9);
  // the burst: a soft local bloom, the cap flies off, the bottom shell sinks, shards bounce
  if (tb > -0.1 && tb < 0.7) {
    const bloom = tb < 0.1 ? E.outQuad(clamp((tb + 0.1) / 0.2)) : 1 - E.outCubic(clamp((tb - 0.1) / 0.5));
    sprite(ctx, 'Glow', ex, eggC, 700 + 600 * S.burst, 700 + 600 * S.burst, { color: '#FFFFFF', alpha: 0.6 * bloom, blend: 'lighter' });
  }
  const shell = eggColors(T.eggFlips.length ? T.eggFlips[T.eggFlips.length - 1].tier : 1);
  if (tb >= 0 && tb < 0.5) {
    const k = seg(tb, 0.12, 0.5);
    drawEgg(ctx, ex, G0, S.eggH, { part: 'Bottom', fill: shell.fill, spots: shell.spots, sy: 1 - E.inQuad(k), sx: 1 + 0.2 * k, alpha: 1 - k * 0.5 });
  }
  ring(ctx, 'Ring_Shock', ex, eggC, tb, 0.6, 60, 420 + 120 * S.burst, c, 1);
  ring(ctx, 'Ring', ex, eggC, tb - 0.08, 0.55, 40, 320, mix(c, '#FFFFFF', 0.5), 0.9);
  burst(ctx, 8, 8, ex, G0 - 20, tb, { names: ['Puff'], v: [200, 300], size: [80, 130], life: 0.55, grow: true, alpha: 0.7, squash: 0.35 });
  burst(ctx, 9, 10 + 10 * S.burst, ex, eggC, tb, { names: ['Sparkle'], v: [380, 640], size: [26, 46], life: 0.7, colors: ['#FFFFFF', c], blend: 'lighter' });
  // the mutant leaps out, spinning, and lands on the pedestal
  if (t >= T.mutantIn[0]) {
    const m = mutantPose(t, T.mutantIn, S.turns, 'egg');
    sprite(ctx, 'Glow', ex, G0 - S.mutH * 0.45 + m.dy, 420, 420, { color: mix(c, '#FFFFFF', 0.4), alpha: 0.35 * clamp(tb * 3), blend: 'lighter' });
    ctx.save(); ctx.globalAlpha *= 0.3 * clamp(1 + m.dy / 300); ctx.fillStyle = '#000';
    ctx.beginPath(); ctx.ellipse(ex, G0 + 4, 92, 17, 0, 0, 6.283); ctx.fill(); ctx.restore();
    drawTT(ctx, p, ex, G0 + m.dy, S.mutH * m.s, m.ang, { sx: m.sx, sy: m.sy, spin: m.spin, t, maxW: 420 });
    dust(ctx, 5, ex, G0, t - T.mutantIn[1], 1.1);
  }
  if (tb >= 0 && tb < 1.3) {  // the cap, spinning away
    drawEgg(ctx, ex + 300 * tb, G0 - S.eggH * 0.72 - (980 * tb - 1100 * tb * tb), S.eggH, { part: 'Top', ay: 0.3, fill: shell.fill, spots: shell.spots,
      rot: 6 * tb, alpha: 1 - seg(tb, 0.9, 1.3) });
  }
  shellBits(ctx, 7, 10 + Math.round(6 * S.burst), ex, eggC, G0, tb, shell.fill);
  ctx.restore();
  // confetti over everything in the world
  if (S.cannons) cannons(ctx, 12, T.confetti, t, S.cannons, confettiPalette(p));
  if (S.rain) confetti(ctx, 13, T.confetti + 0.5, t, S.rain, confettiPalette(p), { spread: 1.6 });
  // UI: counter, bonuses, tier-up banners, title, card (only a little of the shake)
  ctx.save(); ctx.translate(cam.sx * 0.3, cam.sy * 0.3);
  const at = counterAt(t, T.burst);
  const ka = E.outBack(seg(t, T.land - 0.25, T.land + 0.15), 1.6);
  counterPlate(ctx, CX, lerp(-80, at.y, ka), cs.v, cs.tier, clamp(ka * 2), { scale: at.scale, t, pop: cs.pop, flip: cs.flip });
  p.steps.forEach((s, i) => bonusFlyer(ctx, { t: T.bonus[i], label: s.label, color: s.color, side: i % 2 ? 1 : -1 }, t, [CX, eggC], [CX, at.y]));
  T.bonus.forEach((b, i) => burst(ctx, 70 + i, 14, CX, at.y, t - b - 0.85, { names: ['Sparkle'], v: [200, 360], size: [22, 36], life: 0.45, colors: ['#FFFFFF', p.steps[i].color], blend: 'lighter' }));
  T.tierUps.forEach(u => tierUpBanner(ctx, t, u.t, u.tier));
  ribbonTitle(ctx, p, t, T.title, 176, S.title, '!', T.shine);
  infoPlate(ctx, p, t, ...T.plate);
  ctx.restore();
  tapHint(ctx, t, T.tap);
}

// ------------------------------------------------------------------ levels 4 to 6: the run
// The tunnel is drawn with simple perspective: a point (X, Y, Z) in front of the camera lands at
// x = 640 + F * X / Z, y = HORIZON - F * (Y - CAM_H) / Z. Gates stand every GATE units.
const F = 560, HORIZON = 300, CAM_H = 1.7, HALF = 4.2, GATE = 14;
const proj = (X, Y, Z) => [CX + F * X / Z, HORIZON - F * (Y - CAM_H) / Z, F / Z];
function camZAt(T, t, K) {
  // monotone through (start, 0) and (gate_k, k*GATE), then eases to a stop past the last gate
  const ks = [[T.start, 0]].concat(T.gates.map((g, i) => [g, (i + 1) * GATE]));
  if (t <= ks[0][0]) return 0;
  const last = ks[ks.length - 1];
  if (t >= last[0]) {
    const v = GATE / (T.gates[K - 1] - (T.gates[K - 2] ?? T.start));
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
// one floating thing per tier along the tunnel walls
function drawProp(ctx, kind, x, y, r, rot, col, alpha, t) {
  if (alpha <= 0.01 || r < 1) return;
  sprite(ctx, 'Glow', x, y, r * 5, r * 5, { color: col, alpha: alpha * 0.45, blend: 'lighter' });
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot);
  ctx.lineJoin = 'round'; ctx.lineWidth = Math.max(1, r * 0.16); ctx.strokeStyle = INK;
  const light = mix(col, '#FFFFFF', 0.5), deep = mix(col, '#000000', 0.3);
  const poly = pts => { ctx.beginPath(); pts.forEach(([a, b], i) => (i ? ctx.lineTo(a * r, b * r) : ctx.moveTo(a * r, b * r))); ctx.closePath(); };
  const fs = (f) => { ctx.fillStyle = f; ctx.fill(); ctx.stroke(); };
  switch (kind) {
    case 1: poly([[-0.7, -0.7], [0.7, -0.7], [0.7, 0.7], [-0.7, 0.7]]); fs(col); ctx.fillStyle = light; ctx.fillRect(-0.62 * r, -0.62 * r, 1.24 * r, 0.32 * r); break;
    case 2: ctx.beginPath(); ctx.moveTo(0, -r); ctx.quadraticCurveTo(r, 0, 0, r); ctx.quadraticCurveTo(-r, 0, 0, -r); fs(col);
      ctx.beginPath(); ctx.moveTo(0, -0.8 * r); ctx.lineTo(0, 0.8 * r); ctx.strokeStyle = deep; ctx.stroke(); break;
    case 3: ctx.beginPath(); ctx.arc(0, 0, r, 0, 6.283); ctx.fillStyle = rgba(col, 0.3); ctx.fill(); ctx.strokeStyle = light; ctx.stroke();
      ctx.beginPath(); ctx.arc(-0.32 * r, -0.32 * r, 0.26 * r, 0, 6.283); ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.fill(); break;
    case 4: poly([[0, -1.25], [0.62, -0.4], [0.62, 0.5], [0, 1.1], [-0.62, 0.5], [-0.62, -0.4]]); fs(col);
      ctx.beginPath(); ctx.moveTo(0, -1.25 * r); ctx.lineTo(0, 1.1 * r); ctx.strokeStyle = light; ctx.stroke(); break;
    case 5: { const sx = Math.max(0.12, Math.abs(Math.cos(t * 3 + rot * 3)));
      ctx.rotate(-rot); ctx.beginPath(); ctx.ellipse(0, 0, r * sx, r, 0, 0, 6.283); fs(col);
      ctx.beginPath(); ctx.ellipse(0, 0, r * sx * 0.62, r * 0.62, 0, 0, 6.283); ctx.strokeStyle = light; ctx.stroke(); break; }
    case 6: { ctx.rotate(-rot + Math.sin(t * 6 + rot) * 0.15); ctx.beginPath(); ctx.moveTo(0, -1.35 * r);
      ctx.bezierCurveTo(0.95 * r, -0.3 * r, 0.8 * r, r, 0, r); ctx.bezierCurveTo(-0.8 * r, r, -0.95 * r, -0.3 * r, 0, -1.35 * r);
      const g = ctx.createLinearGradient(0, -1.3 * r, 0, r); g.addColorStop(0, '#FFFFFF'); g.addColorStop(0.5, col); g.addColorStop(1, deep); fs(g); break; }
    case 7: poly([[0, -1.1], [1, 0.7], [-1, 0.7]]); ctx.fillStyle = light; ctx.fill(); ctx.lineWidth *= 1.4;
      ctx.strokeStyle = hsv((t * 0.5 + rot) % 1, 0.7, 1); ctx.stroke(); break;
    case 8: ctx.beginPath(); ctx.moveTo(0, -1.3 * r); ctx.quadraticCurveTo(0.85 * r, -0.2 * r, 0, 1.2 * r); ctx.quadraticCurveTo(-0.55 * r, 0, 0, -1.3 * r); fs(light);
      ctx.beginPath(); ctx.moveTo(0, -1.1 * r); ctx.lineTo(0, 1.25 * r); ctx.strokeStyle = deep; ctx.stroke(); break;
    case 9: { const pts = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? 0.45 : 1.1; pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); }
      poly(pts); fs(col); break; }
    case 10: ctx.beginPath(); ctx.arc(0, 0, 0.8 * r, 0, 6.283); fs(col);
      ctx.beginPath(); ctx.ellipse(0, 0, 1.4 * r, 0.38 * r, 0.3, 0, 6.283); ctx.strokeStyle = light; ctx.lineWidth = Math.max(1, r * 0.2); ctx.stroke(); break;
    case 11: { poly([[0, -1.1], [0.6, 0], [0, 1.1], [-0.6, 0]]); const g = ctx.createLinearGradient(0, -r, 0, r); g.addColorStop(0, '#FFE7A0'); g.addColorStop(1, col); fs(g); break; }
    default: { ctx.rotate(-rot); const rr = rng(Math.floor(t / 0.12) * 7 + Math.round(x)); for (let i = 0; i < 3; i++) {
      ctx.fillStyle = [CYAN, MAGENTA, '#FFFFFF'][i]; ctx.fillRect((rr() - 0.5) * 1.6 * r, (rr() - 0.5) * 1.6 * r, 0.6 * r, 0.6 * r); } }
  }
  ctx.restore();
}
function drawTunnel(ctx, p, t, alpha) {
  const T = p.T, K = p.baseTier;
  const cz = camZAt(T, t, K);
  const zNow = zoneOf(cz + 0.5, K);
  const into = (cz % GATE) / GATE;
  const zc = zoneCols(zNow), zn = zoneCols(Math.min(K, zNow + 1));
  ctx.save(); ctx.globalAlpha *= alpha;
  // sky
  const g = ctx.createLinearGradient(0, -60, 0, HORIZON + 40);
  g.addColorStop(0, mix(zc.sky0, zn.sky0, into * 0.5)); g.addColorStop(1, mix(zc.sky1, zn.sky1, into * 0.5));
  ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120);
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
    const fog = clamp(1 - z0 / 90);
    for (const sx of [-HALF, HALF]) {  // low side walls with a glowing top edge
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
    ctx.strokeStyle = rgba(cols.c, 0.85 * fog); ctx.lineWidth = Math.max(1, 6 * F / z0 / 100);  // glowing rails
    ctx.beginPath(); ctx.moveTo(xl0, y0); ctx.lineTo(xl1, y1); ctx.moveTo(xr0, y0); ctx.lineTo(xr1, y1); ctx.stroke();
  }
  // fog at the horizon
  const fg = ctx.createLinearGradient(0, HORIZON - 30, 0, HORIZON + 70);
  fg.addColorStop(0, rgba(zn.sky1, 0)); fg.addColorStop(0.5, rgba(mix(zn.c, '#FFFFFF', 0.2), 0.35)); fg.addColorStop(1, rgba(zn.sky1, 0));
  ctx.fillStyle = fg; ctx.fillRect(-60, HORIZON - 30, W + 120, 100);
  // side posts, floating props and gates, far to near
  const items = [];
  for (let z = Math.floor(cz / 3) * 3 + 3; z < cz + far; z += 3) items.push({ kind: 'post', z });
  const pr = rng(33);
  for (let z = 5; z < (K + 1) * GATE + 40; z += 2.6) {
    const side = pr() < 0.5 ? -1 : 1, X = side * lerp(HALF + 1.4, HALF + 4.2, pr()), Y = lerp(1.4, 4.6, pr()), ph = pr() * 6.28;
    if (z > cz + near && z < cz + far) items.push({ kind: 'prop', z, X, Y, ph, k: zoneOf(z, K) });
  }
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
    } else if (it.kind === 'prop') {
      const [x, y, s] = proj(it.X, it.Y + 0.3 * Math.sin(t * 2 + it.ph), dz);
      const cols = zoneCols(it.k);
      drawProp(ctx, it.k, x, y, 0.42 * s, t * 1.2 + it.ph, it.k === 12 ? (it.ph > 3 ? CYAN : MAGENTA) : mix(cols.c, '#FFFFFF', 0.15), fog, t);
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
    const dz = ((z0 - cz) % 60 + 60) % 60;
    if (dz < near) continue;
    const [x, y, s] = proj(X, Y, dz);
    const cols = zoneCols(zoneOf(cz + dz, K));
    sprite(ctx, 'Glow', x, y, 0.35 * s, 0.35 * s, { color: cols.c, alpha: clamp(1 - dz / 50), blend: 'lighter' });
  }
  ctx.restore();
  return { cz, zNow };
}
// a gate breaks into pieces that fly past the camera as it goes through
function gateShatter(ctx, t, g, col, seed) {
  const tau = t - g;
  if (tau < -0.03 || tau > 0.6) return;
  const r = rng(seed);
  for (let i = 0; i < 22; i++) {
    const a = r() * 6.283, R = lerp(300, 480, r()), v = lerp(800, 1500, r()), sz = lerp(50, 110, r()), spin = (r() - 0.5) * 12;
    const d = R + v * Math.max(0, tau);
    sprite(ctx, 'Shard_' + (1 + (i % 4)), CX + Math.cos(a) * d * 1.3, HORIZON + 60 + Math.sin(a) * d * 0.75, sz, sz,
      { color: col, alpha: 1 - seg(tau, 0.2, 0.6), rot: spin * tau + a, blend: 'lighter' });
  }
  ring(ctx, 'Ring_Shock', CX, HORIZON + 60, tau, 0.3, 300, 760, col, 0.3, 0.7);
}
// the glowing pad the egg rides on, with a trail streaming back toward the camera
function hoverPad(ctx, x, y, c, t, a) {
  if (a <= 0.01) return;
  for (let i = 0; i < 7; i++) {
    const q = (t * 3.2 + i / 7) % 1;
    sprite(ctx, 'SpeedLine', x + (i - 3) * 20, y + 26 + q * 190, 10, 60 + q * 170, { color: mix(c, '#FFFFFF', 0.4), alpha: a * 0.6 * (1 - q), blend: 'lighter' });
  }
  sprite(ctx, 'Glow', x, y + 4, 280, 90, { color: c, alpha: 0.85 * a, blend: 'lighter' });
  sprite(ctx, 'Ring', x, y, 200, 48, { color: c, alpha: 0.95 * a, blend: 'lighter' });
  sprite(ctx, 'Ring', x, y, 130, 30, { color: '#FFFFFF', alpha: 0.6 * a, blend: 'lighter' });
}
function arena(ctx, p, t, alpha) {
  const k = p.baseTier, c = tierColor(k);
  ctx.save(); ctx.globalAlpha *= alpha;
  const g = ctx.createRadialGradient(CX, 380, 40, CX, 380, 760);
  g.addColorStop(0, mix(c, '#140A33', 0.55)); g.addColorStop(1, '#07040F');
  ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120);
  sunburst(ctx, CX, 400, 1700, mix(c, '#FFFFFF', 0.2), null, 0.14, t * 0.12);
  for (let i = 0; i < 7; i++) {
    const x = 160 + i * 160;
    sprite(ctx, 'Beam', x, 520, 70, 520, { color: k === 12 && i % 2 ? MAGENTA : c, alpha: 0.35 + 0.15 * Math.sin(t * 2 + i), ay: 1, blend: 'lighter' });
  }
  ctx.save(); ctx.translate(CX, 560); ctx.scale(1, 0.26);   // platform
  const pg = ctx.createRadialGradient(0, 0, 10, 0, 0, 420);
  pg.addColorStop(0, mix(c, '#2A1A5E', 0.5)); pg.addColorStop(1, '#120A2C');
  ctx.beginPath(); ctx.arc(0, 0, 420, 0, Math.PI * 2); ctx.fillStyle = pg; ctx.fill();
  ctx.lineWidth = 14; ctx.strokeStyle = c; ctx.stroke();
  ctx.restore();
  sprite(ctx, 'Ring', CX, 560, 860, 230, { color: c, alpha: 0.6 + 0.2 * Math.sin(t * 5), blend: 'lighter' });
  ctx.restore();
}
function bolt(ctx, which, x, yTop, yHit, color, alpha) {
  if (alpha <= 0.003) return;
  const h = yHit - yTop, w = h * 0.25;
  sprite(ctx, `Bolt_${which}_Glow`, x, yTop, w * 1.6, h, { color, alpha, blend: 'lighter', ay: 0 });
  sprite(ctx, `Bolt_${which}_Core`, x, yTop, w * 1.6, h, { alpha, ay: 0 });
}
// the bright reveal scene behind the card (backdrop, sunburst, rays, rings, the mutant dropping in, confetti)
const CARD_FEET = 516;
function revealLayer(ctx, p, t, L) {
  const T = p.T;
  revealBackdrop(ctx, p, t, 1, 380);
  revealFx(ctx, p, t, T.open[0], L, 380);
  pedestal(ctx, CX, CARD_FEET, p.tier === 12 ? '#3A3460' : mix(tierColor(p.tier), '#FFFFFF', 0.5), p.tier === 12 ? CYAN : tierColor(p.tier), t, 1, 300);
  const m = mutantPose(t, T.mutantIn, 2, 'sky');
  if (t >= T.mutantIn[0]) {
    ctx.save(); ctx.globalAlpha *= 0.3 * clamp(1 + m.dy / 400); ctx.fillStyle = '#000';
    ctx.beginPath(); ctx.ellipse(CX, CARD_FEET + 4, 90, 16, 0, 0, 6.283); ctx.fill(); ctx.restore();
    drawTT(ctx, p, CX, CARD_FEET + m.dy, 250, m.ang, { sx: m.sx, sy: m.sy, spin: m.spin, t, maxW: 400 });
  }
  dust(ctx, 6, CX, CARD_FEET, t - T.mutantIn[1], 1.1);
  ring(ctx, 'Ring_Shock', CX, CARD_FEET, t - T.mutantIn[1], 0.6, 60, 520, p.tier === 12 ? CYAN : tierColor(p.tier), 0.9, 0.3);
  cannons(ctx, 14, T.confetti, t, 80, confettiPalette(p));
  confetti(ctx, 15, T.confetti + 0.6, t, 110, confettiPalette(p), { spread: 1.8 });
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
  ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120);
  const r = rng(Math.floor(t / 0.12) + 400);
  for (let i = 0; i < 9; i++) {  // torn bars: slide slowly, jump a little every 0.12 s
    const y = (i * 97 + tau * (i % 2 ? 40 : -30) + 1000) % H, h = 3 + (i % 4) * 5, dx = (r() - 0.5) * 120;
    ctx.fillStyle = rgba(i % 2 ? MAGENTA : CYAN, 0.45);
    ctx.fillRect(dx + (i % 3) * 140 - 200, y, W * lerp(0.35, 0.8, r()), h);
  }
  ctx.fillStyle = 'rgba(255,255,255,0.035)';
  for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
  // the line resolves out of random letters, left to right; it grows a little while it is up
  const text = p.screen, sz = 62 * lerp(0.94, 1.06, seg(tau, 0, t1 - t0));
  const shown = [...text].map((ch, i) => (ch === ' ' || tau > 0.15 + i * 0.03 ? ch :
    GLITCH_CHARS[Math.floor(rng(Math.floor(t / 0.05) * 13 + i)() * GLITCH_CHARS.length)])).join('');
  const cut = text.indexOf(' ') + 1;  // the player's name stays readable once it settles; the rest keeps scrambling
  const settled = tau > 0.15 + text.length * 0.03 + 0.2 ? text.slice(0, cut) + scramble(text.slice(cut), t, 0.06, 21, 0.15) : shown;
  const jx = Math.floor(t / 0.3) % 2 ? 6 : 3;
  for (const [dx, col] of [[-jx, CYAN], [jx, MAGENTA]])
    word(ctx, settled, CX + dx, CY - 10, sz, { fill: () => [col, col, col], outline: col, ow: 2.5, depth: 0, alpha: 0.55 });
  word(ctx, settled, CX, CY - 10, sz, { fill: () => ['#FFFFFF', '#E6FFFF', '#7A6FB8'] });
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
const glitchPulse = (T, t, K) => {  // how strong tier 12's slice glitch is at time t (also used for its sound)
  const pulse = (period, on) => ((t % period) < on ? 1 : 0);
  const inTunnel = t >= T.gates[K - 1] && t < T.black[0] ? 0.35 * pulse(0.55, 0.12) : 0;
  const onScreen = t >= T.tear[0] && t < T.screen[1] ? 0.55 * pulse(0.4, 0.14) : 0;
  const onCard = t >= T.open[1] + 0.5 ? 0.3 * pulse(1.3, 0.1) : 0;
  return Math.max(inTunnel, onScreen, onCard);
};
let OFF;
function sceneRun(ctx, p, t) {
  const T = p.T, L = p.level, G = L === 'glitch', big = L === 'legend' || G;
  const K = p.baseTier;
  const cs = counterState(p, t);
  const fl = flipOf(T, t);
  const eggTier = Math.max(1, fl.tier);
  const boltCol = i => (G ? (i % 2 ? MAGENTA : CYAN) : p.steps[i].color);  // tier 12: bolts alternate cyan and magenta
  const cam = camAt(T, t);
  const runShake = big ? seg(t, T.gates[Math.floor(K / 2)], T.gates[K - 1]) * 2.5 * (1 - seg(t, T.arrive[0], T.arrive[1])) : 0;
  cam.sx += Math.sin(t * 63) * runShake; cam.sy += Math.cos(t * 71) * runShake;
  ctx.save(); applyCam(ctx, cam, CX, t < T.black[1] ? 420 : CY);
  const arriveK = seg(t, ...T.arrive);
  const runY = 520 + Math.abs(Math.sin(t * 9)) * -14 * (1 - arriveK);
  const landY = lerp(runY, 562, E.outBack(arriveK, 1.6));
  const eh = lerp(150, 200, arriveK);
  if (t < T.black[1]) {
    // world fades out as the tunnel opens around the egg
    const fadeIn = seg(t, ...T.fade);
    if (fadeIn < 1) drawWorld(ctx, 0.5 + 0.4 * fadeIn, 4);
    if (arriveK < 1) drawTunnel(ctx, p, t, E.outCubic(fadeIn) * (1 - E.inOutSine(arriveK)));
    if (arriveK > 0) arena(ctx, p, t, E.inOutSine(arriveK));
    // speed lines from the vanishing point, with a kick at every gate
    const kick = T.gates.reduce((m, g) => Math.max(m, 1 - Math.abs(t - g) / 0.25), 0);
    const speed = (seg(t, T.gates[0] - 0.6, T.gates[K - 1]) * 0.8 + 0.6 * Math.max(0, kick)) * (1 - arriveK);
    const r = rng(21);
    for (let i = 0; i < 46; i++) {
      const a = r() * 6.283, ph = r(), q = ((t * (1.2 + speed * 2.4) + ph) % 1), d = lerp(80, 820, q * q);
      sprite(ctx, 'SpeedLine', CX + Math.cos(a) * d, HORIZON + Math.sin(a) * d * 0.8, 8, 140 + 260 * q,
        { color: '#FFFFFF', alpha: clamp(speed) * 0.5 * Math.sin(q * Math.PI), rot: a - Math.PI / 2, blend: 'lighter' });
    }
    // gate passes: the gate shatters past the camera and the edges tint in the new tier's colour
    T.gates.forEach((g0, i) => {
      const col = i + 1 === 12 ? (i % 2 ? MAGENTA : CYAN) : tierColor(i + 1);
      gateShatter(ctx, t, g0, col, 300 + i);
      vignette(ctx, tierColor(i + 1), 0.55 * Math.max(0, 1 - Math.abs(t - g0 - 0.06) / 0.3));
    });
    const c = tierColor(eggTier);
    // chain: lightning strikes the egg, sparks, rings
    T.chain.forEach((s, i) => {
      const tau = t - s, col = boltCol(i);
      if (tau >= -0.05 && tau < 0.32) {
        const flick = [1, 0.55, 1, 0.7, 0.9, 0.4][Math.floor(Math.max(0, tau) * 30) % 6];
        bolt(ctx, (i % 3) + 1, CX + (i % 2 ? 26 : -18), -60, landY - eh * 0.85, col, flick * (1 - seg(tau, 0.2, 0.32)));
        if (p.steps[i].tier > (i ? p.steps[i - 1].tier : p.baseTier)) // tier up: a second bolt
          bolt(ctx, ((i + 1) % 3) + 1, CX - 70, -60, landY - eh * 0.7, mix(col, '#FFFFFF', 0.3), flick * 0.8 * (1 - seg(tau, 0.2, 0.32)));
      }
      vignette(ctx, col, 0.62 * Math.max(0, tau < 0.1 ? tau / 0.1 : 1 - (tau - 0.1) / 0.45));
      sprite(ctx, 'Glow', CX, landY - eh * 0.5, 600, 600, { color: col, alpha: 0.8 * Math.max(0, 1 - Math.abs(tau - 0.05) / 0.35), blend: 'lighter' });
      burst(ctx, 80 + i, 18, CX, landY - eh * 0.6, tau, { names: ['Sparkle'], v: [320, 560], size: [24, 44], life: 0.6, colors: ['#FFFFFF', col], blend: 'lighter' });
      ring(ctx, 'Ring_Shock', CX, landY - 10, tau, 0.5, 60, 520, col, 0.9, 0.35);
    });
    const outK = seg(t, ...T.black);
    hoverPad(ctx, CX, runY + 4, c, t, (1 - arriveK) * seg(t, T.start - 0.3, T.start + 0.3));
    dust(ctx, 4, CX, 562, t - T.arrive[1] + 0.05, 1.2);
    sprite(ctx, 'Glow', CX, landY - eh * 0.5, 380, 380, { color: c, alpha: 0.7 * (1 - outK), blend: 'lighter' });
    const cols = eggColors(eggTier);
    const charge = seg(t, T.chain[0] ?? 99, T.black[0]);
    drawEgg(ctx, CX, landY + fl.dy * 0.6, eh, { fill: cols.fill, spots: cols.spots, glow: 0.35 + 0.15 * Math.sin(t * 12) + 0.3 * charge,
      glowColor: eggTier === 12 ? (Math.floor(t / 0.25) % 2 ? MAGENTA : CYAN) : c, sx: fl.turn, shine: fl.shine * 0.8,
      rot: Math.sin(t * 9) * 0.08 * (1 - arriveK) + Math.sin(t * 60) * 0.04 * charge,
      crack: Math.min(3, T.chain.filter(s => t >= s).length), alpha: 1 - outK });
    T.eggFlips.forEach((e, i) => burst(ctx, 200 + i, 12, CX, landY - eh * 0.5, t - e.t - 0.1,
      { names: ['Sparkle'], v: [240, 400], size: [22, 36], life: 0.5, colors: ['#FFFFFF', tierColor(e.tier)], blend: 'lighter' }));
    crackBeams(ctx, CX, landY - eh * 0.5, 6, charge * (1 - outK), mix(c, '#FFFFFF', 0.2), t);
    ctx.restore(); ctx.save(); ctx.translate(cam.sx * 0.3, cam.sy * 0.3);
    // UI: the counter, the bonuses flying into it, TIER UP banners
    ctx.save(); ctx.globalAlpha *= 1 - outK;
    const ka = E.outBack(seg(t, T.gates[0] - 0.45, T.gates[0] - 0.05), 1.6);
    counterPlate(ctx, CX, lerp(-80, 84, ka), cs.v, cs.tier, clamp(ka * 2), { t, pop: cs.pop, flip: cs.flip, scrambleDigits: cs.tier === 12 });
    p.steps.forEach((s, i) => bonusFlyer(ctx, { t: T.chain[i], label: s.label, color: s.color, side: i % 2 ? 1 : -1 }, t, [CX, landY - eh * 0.5], [CX, 84]));
    T.chain.forEach((b, i) => burst(ctx, 90 + i, 14, CX, 84, t - b - 0.85, { names: ['Sparkle'], v: [200, 360], size: [22, 36], life: 0.45, colors: ['#FFFFFF', p.steps[i].color], blend: 'lighter' }));
    T.tierUps.forEach(u => tierUpBanner(ctx, t, u.t, u.tier));
    ctx.restore();
    ctx.fillStyle = `rgba(0,0,0,${E.inOutSine(outK)})`; ctx.fillRect(-60, -60, W + 120, H + 120);  // the fade to black
  } else {
    ctx.fillStyle = '#000'; ctx.fillRect(-60, -60, W + 120, H + 120);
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
          if (sgn < 0) ctx.rect(-60, -60, CX + ox + 60, H + 120); else ctx.rect(CX + ox, -60, W, H + 120);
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
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (let i = 0; i < n; i++) {
        const t0 = T.open[0] + r() * 0.22, k = E.outCubic(seg(t, t0, t0 + 0.13));
        if (k <= 0) continue;
        const dx = (i % 2 ? 1 : -1) * (1 - k) * W * 0.6;
        ctx.drawImage(OFF, 0, i * bh, W, bh + 1, dx, i * bh, W, bh + 1);
        if (k < 1) { ctx.fillStyle = rgba(i % 2 ? MAGENTA : CYAN, 0.7 * (1 - k)); ctx.fillRect(dx, i * bh, W, 3); }
      }
      ctx.restore();
    } else {
      const half = lerp(4, W / 2 + 80, op);
      ctx.save();
      ctx.beginPath(); ctx.rect(CX - half, -60, half * 2, H + 120); ctx.clip();
      revealLayer(ctx, p, t, L);
      ctx.restore();
      if (op < 1) { // bright edges of the opening (a glow, never a full-screen flash)
        for (const sgn of [-1, 1]) sprite(ctx, 'Line_Glow', CX + sgn * half, CY, 60, 900, { color: '#FFFFFF', alpha: 1 - op * 0.6, blend: 'lighter' });
        sprite(ctx, 'Glow', CX, CY, 900, 900, { color: '#FFFFFF', alpha: 0.5 * Math.sin(op * Math.PI), blend: 'lighter' });
      }
    }
    ring(ctx, 'Ring_Shock', CX, CY, t - T.open[1], 0.7, 80, 760, G ? CYAN : c, 0.9);
    if (big) ring(ctx, 'Ring_Shock', CX, CY, t - T.open[1] - 0.15, 0.7, 80, 760, G ? MAGENTA : TIERS[p.tier].d, 0.8);
  }
  ctx.restore();
  if (t >= T.open[0]) {
    // UI on the card: the counter comes back on top, then caption, the rarity on its ribbon, subtitle and the card
    ctx.save(); ctx.translate(cam.sx * 0.3, cam.sy * 0.3);
    const kc = E.outBack(seg(t, T.counter, T.counter + 0.4), 1.6);
    counterPlate(ctx, CX, lerp(-80, 64, kc), p.power, p.tier, seg(t, T.counter, T.counter + 0.15), { scale: 0.8, t, still: true });
    const ca = seg(t, T.caption, T.caption + 0.25);
    if (ca > 0) label(ctx, p.caption, CX, 124, 19, '#FFFFFF', { alpha: ca, outline: INK, ow: 6 });
    ribbonTitle(ctx, p, t, T.title, 188, 64, '!!', T.shine);
    const sa = seg(t, T.subtitle, T.subtitle + 0.3);
    if (sa > 0) {
      const s = lerp(1.4, 1, E.outBack(sa, 2));
      word(ctx, (p.source === 'Splice' ? 'SPLICED!' : 'HATCHED!'), CX, 248, 28 * s, { alpha: sa, fill: () => ['#FFFFFF', '#FFF3B0', '#C99A1A'] });
    }
    infoPlate(ctx, p, t, ...T.plate);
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
    ctx.restore();
  }
  tapHint(ctx, t, 0.6);
  if (G) glitchSlices(ctx, t, glitchPulse(T, t, K), 3);  // tier 12: slices of the frame jump sideways in short bursts
}

// ------------------------------------------------------------------ sound cues
// Every sound the preview plays, as [time, name, a, b]; make_sound.py turns this list into the audio track.
function soundEvents(p) {
  const T = p.T, S = [], st = T.kind === 'stage', lv = p.level;
  const add = (t, n, a = 0, b = 0) => S.push([t, n, a, b]);
  const strength = { pop: 0.45, shine: 0.65, climb: 0.85, run: 0.9, legend: 1, glitch: 1 }[lv];
  if (st) {
    add(T.drop[0], 'whoosh', 0.45, 0.5); add(T.land, 'thump', 0.6);
    T.cracks.forEach((c, i) => add(c, 'crack', i + 1));
    add(T.charge[0], 'riser', T.charge[1] - T.charge[0], strength);
    add(T.burst, 'boom', strength);
    add(T.mutantIn[0], 'whoosh', T.mutantIn[1] - T.mutantIn[0], 0.7);
    add(T.mutantIn[1], 'thump', 0.8);
    if (STAGE[lv].cannons) add(T.confetti, 'confetti', 1);
  } else {
    add(T.start - 0.3, 'whoosh', 0.8, 0.6);
    add(T.start, 'hum', T.arrive[1] - T.start, p.baseTier);
    T.gates.forEach((g, i) => add(g, 'gate', i + 1));
    add(T.arrive[1] - 0.05, 'thump', 0.8);
    T.chain.forEach(c => add(c, 'zap', 1));
    add(T.black[0], 'swell', T.black[1] - T.black[0] + 0.2, -1);
    T.beats.forEach((b, i) => add(b, 'heartbeat', i));
    if (lv === 'glitch') { add(T.tear[0], 'tear', 1); add(T.screen[0], 'glitch', T.screen[1] - T.screen[0], 1); }
    else add(T.collapse[0], 'swell', T.line[1] - T.collapse[0] + 0.1, 1);
    add(T.open[0], 'boom', strength);
    add(T.mutantIn[0], 'whoosh', T.mutantIn[1] - T.mutantIn[0], 0.8);
    add(T.mutantIn[1], 'thump', 0.9);
    add(T.confetti, 'confetti', 1);
    add(T.counter, 'ding', p.tier);
    add(T.subtitle, 'pop', 0);
    if (T.announce) add(T.announce, 'chime', 0);
  }
  T.eggFlips.forEach(e => add(e.t, 'flip', e.tier));
  T.bonus.forEach((b, i) => { add(b, 'pop', i); add(b + 0.55, 'swish', 0); add(b + 0.85, 'ding', p.steps[i].tier); });
  T.tierUps.forEach(u => add(u.t, 'tierup', u.tier));
  const n = [...(p.tier === 12 ? TIERS[12].name : p.tierName() + (st ? '!' : '!!'))].length;
  for (let i = 0; i < n; i++) add(T.title + 0.12 + i * 0.055 + 0.16, 'letter', i);
  add(T.title + 0.12 + n * 0.055 + 0.18, 'fanfare', p.tier);
  if (p.tier !== 12) for (let s = T.shine; s < T.end - 0.5; s += 2.4) add(s, 'sparkle', 0);
  add(T.plate[0], 'swish', 1);
  // the counter ticks every time its number changes (at most about 22 times a second)
  let last = -1, lastS = fmtX(counterValue(T, 0));
  for (let t = 0; t < T.end; t += 1 / 60) {
    const v = counterValue(T, t), s = fmtX(v);
    if (s !== lastS && t - last >= 0.045) { add(t, 'tick', Math.max(1, tierOf(v))); last = t; lastS = s; }
  }
  if (lv === 'glitch') {  // a soft blip each time the frame slices
    let on = false;
    for (let t = 0; t < T.end; t += 1 / 60) {
      const g = glitchPulse(T, t, p.baseTier) > 0;
      if (g && !on) add(t, 'blip', 0);
      on = g;
    }
  }
  return S.map(e => [Math.round(e[0] * 1000) / 1000, e[1], e[2], e[3]]).sort((a, b) => a[0] - b[0]);
}

// ------------------------------------------------------------------ entry points
const SCENES = { pop: sceneStage, shine: sceneStage, climb: sceneStage, run: sceneRun, legend: sceneRun, glitch: sceneRun };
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
  if (fo > 0) { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
}
const sceneDuration = level => PREVIEWS[level].T.end;
function dumpTimelines() {
  const out = {};
  for (const [k, p] of Object.entries(PREVIEWS)) {
    const { zooms, pushes, rolls, shakes, bumps, ...T } = p.T;
    out[k] = { name: p.name, tier: TIERS[p.tier].name, baseTier: TIERS[p.baseTier].name, base: p.base, power: p.power,
      steps: p.steps.map(s => ({ label: s.label, power: s.power, tier: TIERS[s.tier].name })), T, sound: soundEvents(p) };
  }
  return JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v), 1);
}
Object.assign(window, { renderAt, sceneDuration, dumpTimelines, PREVIEWS, init });
init();
