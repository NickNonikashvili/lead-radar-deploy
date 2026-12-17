/* Grow a Mutant: Mutant Reveal v3, the flat UI that sits on top of the 3D render.
 *
 * Only the bottom of the end card is 2D (name + NEW badge, chips, the two buttons, the world-news chip, the skip hint).
 * The counter plate, the rarity title and everything else is 3D (reveal3d.py). Layout and look are the v2 end card's
 * (same helpers, same 1280 x 720 positions). drawOverlay(timeline, t) draws one frame on a transparent canvas.
 */
'use strict';
const W = 1280, H = 720, CX = 640;
const INK = '#1C0F47', UI_INK = '#302858', CREAM = '#FFF6DF';
const TIER_COLS = [null, '#9EA3B8', '#5CC23A', '#4FA8FF', '#A27BFF', '#FFB020', '#FF4F7B', '#78FFEB', '#FFD54A', '#8FE3FF',
  '#FF4FD8', '#FF2E4D', '#00F0FF'];
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const outBack = (t, s = 1.9) => 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
const hex2rgb = h => { h = h.replace('#', ''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
const rgb2hex = (r, g, b) => '#' + [r, g, b].map(v => Math.round(clamp(v, 0, 255)).toString(16).padStart(2, '0')).join('');
const mix = (a, b, t) => { const A = hex2rgb(a), B = hex2rgb(b); return rgb2hex(lerp(A[0], B[0], t), lerp(A[1], B[1], t), lerp(A[2], B[2], t)); };

function word(ctx, text, x, y, size, fill) {
  const chars = [...text];
  ctx.save();
  ctx.font = `700 ${size}px Fredoka`;
  const sp = 0.03 * size;
  const ws = chars.map(ch => ctx.measureText(ch).width);
  const total = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1);
  let cx = x - total / 2;
  const ow = size * 0.13, depth = size * 0.085;
  const [top, bot, side] = fill;
  for (let i = 0; i < chars.length; i++) {
    if (chars[i] !== ' ') {
      const lx = cx, ly = y + size * 0.36;
      ctx.lineJoin = 'round'; ctx.lineWidth = ow * 2; ctx.strokeStyle = INK;
      ctx.strokeText(chars[i], lx, ly + depth); ctx.strokeText(chars[i], lx, ly);
      ctx.fillStyle = side;
      for (let d = depth; d > 0; d -= 1.5) ctx.fillText(chars[i], lx, ly + d);
      const g = ctx.createLinearGradient(0, ly - size * 0.72, 0, ly);
      g.addColorStop(0, top); g.addColorStop(1, bot);
      ctx.fillStyle = g;
      ctx.fillText(chars[i], lx, ly);
    }
    cx += ws[i] + sp;
  }
  ctx.restore();
  return total;
}
function label(ctx, text, x, y, size, color, o = {}) {
  ctx.save();
  ctx.font = `900 ${size}px Nunito`;
  ctx.textAlign = o.align ?? 'center'; ctx.textBaseline = 'middle';
  ctx.globalAlpha *= o.alpha ?? 1;
  if (o.outline) { ctx.lineJoin = 'round'; ctx.lineWidth = o.ow ?? size * 0.28; ctx.strokeStyle = o.outline; ctx.strokeText(text, x, y); }
  ctx.fillStyle = color; ctx.fillText(text, x, y);
  ctx.restore();
}
function rrect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function chip(ctx, text, x, y, fill, o = {}) {
  ctx.save();
  ctx.font = '900 17px Nunito';
  const w = ctx.measureText(text).width + 28, h = 17 * 1.75;
  rrect(ctx, x - w / 2, y - h / 2 + 3, w, h, h / 2); ctx.fillStyle = mix(fill, '#000000', 0.35); ctx.fill();
  rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2); ctx.fillStyle = fill; ctx.fill();
  ctx.lineWidth = 3; ctx.strokeStyle = UI_INK; ctx.stroke();
  ctx.fillStyle = o.text ?? UI_INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(text, x, y + 1);
  ctx.restore();
}
function button(ctx, text, x, y, w, fill) {
  const h = 46;
  ctx.save();
  rrect(ctx, x - w / 2, y - h / 2 + 6, w, h, 14); ctx.fillStyle = mix(fill, '#000000', 0.3); ctx.fill();
  rrect(ctx, x - w / 2, y - h / 2, w, h, 14); ctx.fillStyle = fill; ctx.fill();
  ctx.lineWidth = 3.5; ctx.strokeStyle = UI_INK; ctx.stroke();
  ctx.restore();
  label(ctx, text, x, y + 1, 22, '#FFFFFF', { outline: UI_INK, ow: 6 });
}

// tl = the level's timeline.json (from reveal3d.py): card, end, R, name, X_text, chips, source, again, news
function drawOverlay(ctx, tl, t) {
  ctx.clearRect(0, 0, W, H);
  const R = tl.R, tc = TIER_COLS[R];
  const t0 = tl.card + 0.3, t1 = tl.card + 0.75;
  // a soft dark band at the bottom so the white UI reads over a bright platform
  const ba = seg(t, tl.card - 0.1, tl.card + 0.4);
  if (ba > 0) {
    const g = ctx.createLinearGradient(0, 520, 0, H);
    g.addColorStop(0, 'rgba(8,4,24,0)'); g.addColorStop(1, `rgba(8,4,24,${0.62 * ba})`);
    ctx.fillStyle = g; ctx.fillRect(0, 520, W, H - 520);
  }
  // name + NEW badge + chips
  const k = outBack(seg(t, t0, t1), 1.3);
  if (k > 0) {
    const y = lerp(H + 140, 594, k);
    const nw = word(ctx, tl.name, CX, y, 40, ['#FFFFFF', '#F1EEFF', '#9C92D6']);
    const bx = CX - nw / 2 - 54, by = y - 4, pulse = 1 + 0.06 * Math.sin(t * 6);
    ctx.save(); ctx.translate(bx, by); ctx.rotate(-0.18); ctx.scale(pulse, pulse);
    rrect(ctx, -38, -17, 76, 34, 10); ctx.fillStyle = '#FF4F7B'; ctx.fill(); ctx.lineWidth = 3.5; ctx.strokeStyle = INK; ctx.stroke();
    label(ctx, 'NEW!', 0, 1, 19, '#FFFFFF', { outline: INK, ow: 5 });
    ctx.restore();
    const chips = [['1 in ' + tl.X_text, R === 12 ? '#00F0FF' : mix(tc, '#FFFFFF', 0.45)],
      ...tl.chips.map(c => [c, '#E9E4FF']), [tl.source === 'Splice' ? 'Spliced' : tl.source, CREAM]];
    ctx.font = '900 17px Nunito';
    const widths = chips.map(([tx]) => ctx.measureText(tx).width + 28);
    const gap = 10, total = widths.reduce((a, b) => a + b, 0) + gap * (chips.length - 1);
    let x = CX - total / 2;
    chips.forEach(([tx, col], i) => { chip(ctx, tx, x + widths[i] / 2, y + 44, col); x += widths[i] + gap; });
  }
  const kb = outBack(seg(t, t1 - 0.1, t1 + 0.25), 1.4);
  if (kb > 0) {
    button(ctx, 'Awesome!', CX - 105, lerp(H + 60, H - 34, kb), 190, '#7ED957');
    button(ctx, tl.again, CX + 105, lerp(H + 60, H - 34, kb), 190, '#A27BFF');
  }
  // world news (Divine and up): slides down at the top right
  if (tl.news) {
    const k2 = outBack(seg(t, tl.card + 0.5, tl.card + 0.85), 1.4) * (1 - seg(t, tl.end - 0.3, tl.end + 0.1));
    if (k2 > 0) {
      const y = lerp(-50, 34, k2), w = 400;
      ctx.save(); ctx.translate(W - w / 2 - 18, y);
      rrect(ctx, -w / 2, -22 + 4, w, 44, 22); ctx.fillStyle = R === 12 ? '#B0009A' : '#7A0A1E'; ctx.fill();
      rrect(ctx, -w / 2, -22, w, 44, 22); ctx.fillStyle = CREAM; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = UI_INK; ctx.stroke();
      label(ctx, '\u2605  ' + tl.news, 0, 1, 17, UI_INK);
      ctx.restore();
    }
  }
  // skip hint, the whole time
  const a = clamp((t - 0.6) / 0.3) * (0.55 + 0.25 * Math.sin(t * 4));
  if (a > 0) label(ctx, 'tap anywhere to skip', W - 120, H - 18, 15, '#FFFFFF', { alpha: a * 0.8, outline: INK, ow: 4 });
}
