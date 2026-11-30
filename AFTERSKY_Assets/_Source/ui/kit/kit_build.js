// Builds the AFTERSKY PNG UI kit for Roblox ImageLabels + the SliceCenter map (UI/Kit/kit_map.json, UI/Kit/KitMap.lua).
// node kit_build.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { icons } = require('../design/icons');
const { T, FONTS } = require('../design/tokens');
const C = require('../mockups/components');

const OUT = '/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/Kit/';
const assets = []; // {file, w, h, html, slice:[x0,y0,x1,y1]|null, scale, tint, note}
const add = (file, w, h, html, o = {}) => assets.push({ file, w, h, html, slice: o.slice || null, scale: o.scale || (o.slice ? 'Slice' : 'Fit'), tint: !!o.tint, note: o.note || '' });
const BASE = `<style>@import url('file://${FONTS}local.css');*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:100%;height:100%}</style>`;

// ---------------------------------------------------------------- 9-slice frames
const frame = (w, h, inner) => `<div style="position:absolute;left:0;top:0;width:${w}px;height:${h}px">${inner}</div>`;
add('Frames/panel.png', 64, 64, frame(64, 64, `<div style="position:absolute;inset:0;border-radius:6px;background:linear-gradient(180deg,rgba(22,24,27,.92),rgba(12,13,15,.95));border:1px solid rgba(228,223,211,.14)"></div>
  <div style="position:absolute;left:0;top:0;width:12px;height:12px;border-left:1px solid rgba(228,223,211,.5);border-top:1px solid rgba(228,223,211,.5);border-top-left-radius:6px"></div>
  <div style="position:absolute;right:0;bottom:0;width:12px;height:12px;border-right:1px solid rgba(228,223,211,.5);border-bottom:1px solid rgba(228,223,211,.5);border-bottom-right-radius:6px"></div>`), { slice: [16, 16, 48, 48], note: 'Main panel. Corner ticks top-left and bottom-right.' });
add('Frames/panel_glass.png', 64, 64, frame(64, 64, `<div style="position:absolute;inset:0;border-radius:6px;background:rgba(10,11,13,.62);border:1px solid rgba(228,223,211,.14)"></div>`), { slice: [12, 12, 52, 52], note: 'Light HUD backing.' });
add('Frames/button.png', 48, 48, frame(48, 48, `<div style="position:absolute;inset:0;border-radius:5px;background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid rgba(228,223,211,.24)"></div>`), { slice: [12, 12, 36, 36] });
add('Frames/button_primary.png', 48, 48, frame(48, 48, `<div style="position:absolute;inset:0;border-radius:5px;background:linear-gradient(180deg,#ffe3a6,#f0b85c);border:1px solid #ffe7b5;box-shadow:inset 0 1px 0 rgba(255,255,255,.6)"></div>`), { slice: [12, 12, 36, 36] });
add('Frames/button_white.png', 48, 48, frame(48, 48, `<div style="position:absolute;inset:0;border-radius:5px;background:linear-gradient(180deg,#ffffff,#d6d6d6)"></div>`), { slice: [12, 12, 36, 36], tint: true, note: 'Tint with ImageColor3.' });
add('Frames/slot.png', 64, 64, frame(64, 64, `<div style="position:absolute;inset:0;border-radius:6px;background:radial-gradient(circle at 50% 30%,rgba(40,42,47,.95),rgba(10,11,13,.96));border:1px solid rgba(228,223,211,.22)"></div>`), { slice: [14, 14, 50, 50], note: 'Hotbar / generic slot.' });
add('Frames/tooltip.png', 64, 64, frame(64, 64, `<div style="position:absolute;inset:0;border-radius:6px;background:rgba(12,12,14,.97);border:1px solid rgba(228,223,211,.3)"></div>`), { slice: [12, 12, 52, 52] });
add('Frames/keycap.png', 32, 32, frame(32, 32, `<div style="position:absolute;inset:0;border-radius:5px;background:linear-gradient(180deg,#3a3d43,#26282d);border:1px solid rgba(255,255,255,.18);border-bottom:3px solid #141518"></div>`), { slice: [8, 8, 24, 22], note: 'Blank keycap: put a TextLabel on top for any key.' });
add('Frames/pill.png', 48, 24, frame(48, 24, `<div style="position:absolute;inset:0;border-radius:12px;background:rgba(0,0,0,.4);border:1px solid rgba(228,223,211,.3)"></div>`), { slice: [12, 12, 36, 12] });
add('Frames/focus_ring.png', 72, 72, frame(72, 72, `<div style="position:absolute;inset:6px;border-radius:7px;border:2px solid #ffd27a;box-shadow:0 0 8px rgba(255,210,122,.85),inset 0 0 6px rgba(255,210,122,.35)"></div>`), { slice: [22, 22, 50, 50], note: 'Gamepad SelectionImageObject. Size it 12 px larger than the target.' });
add('Frames/tab_underline.png', 64, 10, frame(64, 10, `<div style="position:absolute;left:4px;right:4px;top:4px;height:2px;background:#ffd27a;box-shadow:0 0 6px #ffd27a"></div>`), { slice: [16, 0, 48, 10] });
add('Frames/divider.png', 256, 2, frame(256, 2, `<div style="position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(228,223,211,.3) 15%,rgba(228,223,211,.3) 85%,transparent)"></div>`), { scale: 'Stretch' });
add('Frames/glow_soft.png', 128, 128, frame(128, 128, `<div style="position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.9),rgba(255,255,255,0) 70%)"></div>`), { scale: 'Stretch', tint: true, note: 'Additive-looking light behind icons. Tint to a grade/rarity colour.' });
add('Frames/vignette.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,transparent 55%,rgba(0,0,0,.75) 100%)"></div>`), { scale: 'Stretch', note: 'Full-screen menu vignette.' });

// ---------------------------------------------------------------- bars
add('Bars/bar_track.png', 32, 16, frame(32, 16, `<div style="position:absolute;inset:0;border-radius:3px;background:rgba(0,0,0,.6);border:1px solid rgba(255,255,255,.1)"></div>`), { slice: [6, 6, 26, 10] });
add('Bars/bar_fill.png', 32, 16, frame(32, 16, `<div style="position:absolute;inset:0;border-radius:2px;background:linear-gradient(180deg,#ffffff 0%,#f0f0f0 35%,#c8c8c8 100%)"></div>`), { slice: [4, 4, 28, 12], tint: true, note: 'Tint: health #dd5a43, stamina #efe9dc, posture #ffb347, xp #ffd27a.' });
add('Bars/bar_ticks.png', 64, 16, frame(64, 16, `${[16, 32, 48].map(x => `<div style="position:absolute;left:${x}px;top:0;bottom:0;width:1px;background:rgba(0,0,0,.5)"></div>`).join('')}`), { scale: 'Tile', note: 'Quarter ticks; use ScaleType Tile with TileSize = bar size / 4.' });
add('Bars/posture_centre.png', 64, 8, frame(64, 8, `<div style="position:absolute;inset:0;border-radius:2px;background:linear-gradient(90deg,#ffb347,#d98a2b 50%,#ffb347)"></div>`), { slice: [4, 2, 60, 6], note: 'Centre-out posture fill (size from the middle).' });

// ---------------------------------------------------------------- cooldown sweep masks
// sprite sheet: 8x8 frames of 64 px, frame i = i/63 of the cooldown elapsed; dark covers what remains (clockwise from 12)
let sheet = '';
for (let i = 0; i < 64; i++) {
  const x = (i % 8) * 64, y = Math.floor(i / 8) * 64, e = i / 63;
  sheet += `<div style="position:absolute;left:${x}px;top:${y}px;width:64px;height:64px;border-radius:6px;overflow:hidden"><div style="position:absolute;inset:0;background:conic-gradient(transparent 0 ${e * 360}deg, rgba(0,0,0,.78) ${e * 360}deg 360deg)"></div></div>`;
}
add('Cooldown/cooldown_sheet_8x8.png', 512, 512, sheet, { scale: 'Stretch', note: '64 frames, 64x64 each. ImageRectSize 64x64, ImageRectOffset ((i%8)*64, floor(i/8)*64), i = floor(elapsed*63).' });
add('Cooldown/half_disc.png', 128, 128, frame(128, 128, `<div style="position:absolute;left:0;top:0;width:64px;height:128px;border-radius:64px 0 0 64px;background:#fff"></div>`), { scale: 'Stretch', tint: true, note: 'Two-halves radial wipe (rotate inside a clipped half).' });
add('Cooldown/ring.png', 128, 128, frame(128, 128, `<div style="position:absolute;inset:4px;border-radius:50%;border:6px solid #fff"></div>`), { scale: 'Stretch', tint: true, note: 'Ultimate charge ring; drive with a UIGradient for the arc.' });
add('Cooldown/flash.png', 128, 128, frame(128, 128, `<div style="position:absolute;inset:0;border-radius:12px;background:radial-gradient(circle,rgba(255,255,255,.95),rgba(255,255,255,0) 70%)"></div>`), { scale: 'Stretch', tint: true, note: 'Ready flash when a cooldown ends.' });

// ---------------------------------------------------------------- rarity frames (7)
for (const [name, r] of Object.entries(T.rarity)) {
  const glow = name === 'Mythic' ? `box-shadow:0 0 10px ${r.c}aa,inset 0 0 14px ${r.c}66` : name === 'Celestial' ? `box-shadow:0 0 12px ${r.c}cc,inset 0 0 16px ${r.c}77` : '';
  const stars = name === 'Celestial' ? [[10, 10], [118, 10], [10, 118], [118, 118]].map(([x, y]) => `<svg style="position:absolute;left:${x - 7}px;top:${y - 7}px" width="14" height="14" viewBox="0 0 24 24"><path d="${C.star4(12, 12, 11, .25)}" fill="#fff8e0"/></svg>`).join('') : '';
  add(`Rarity/rarity_${name.toLowerCase()}.png`, 128, 128, frame(128, 128, `<div style="position:absolute;inset:8px;border-radius:8px;background:linear-gradient(180deg,rgba(26,28,32,.94) 35%, ${r.c}40),#0d0e10;border:2px solid ${r.c};${glow}"></div>
    <div style="position:absolute;left:8px;right:8px;bottom:8px;height:4px;border-radius:0 0 8px 8px;background:${r.c}"></div>${stars}`), { slice: [28, 28, 100, 100], note: `${name} ${r.c}. Item slot frame; place the item icon on top.` });
}

// ---------------------------------------------------------------- grade glyphs (4)
for (const g of ['Historical', 'Fable', 'GodTier', 'Unknown']) {
  add(`Grades/grade_${g.toLowerCase()}.png`, 128, 128, `<div style="width:128px;height:128px;display:flex;align-items:center;justify-content:center">${C.gradeGlyph(g, 120)}</div>`, { note: `${T.grade[g].label} grade glyph` });
}

// ---------------------------------------------------------------- icons (white, tint with ImageColor3)
for (const name of Object.keys(icons)) {
  let folder = 'Icons/';
  if (['vitality', 'strength', 'blade', 'marksman', 'stellar', 'agility', 'fortune'].includes(name)) folder = 'Icons/Stats/';
  else if (name.startsWith('slot_') || name.startsWith('socket')) folder = 'Icons/Slots/';
  else if (['inventory', 'stats', 'skills', 'constellations', 'titles', 'journal', 'shop', 'forge', 'settings', 'menu', 'close', 'back', 'next'].includes(name)) folder = 'Icons/Menu/';
  else if (name.startsWith('sk_') || name.startsWith('pw_')) folder = 'Icons/Skills/';
  else if (name.startsWith('t_') || ['tap', 'hold', 'swipe', 'stick', 'mouse_l', 'mouse_r', 'mouse_m', 'mouse_scroll'].includes(name)) folder = 'Icons/Input/';
  const tinted = name !== 'stardust';
  const color = tinted ? '#ffffff' : T.light.stardust;
  const extraGlow = name === 'stardust' ? 'filter:drop-shadow(0 0 6px rgba(201,216,255,.8));' : '';
  add(`${folder}${name}.png`, 64, 64, `<div style="width:64px;height:64px;display:flex;align-items:center;justify-content:center;${extraGlow}"><svg width="${name === 'stardust' ? 56 : 60}" height="${name === 'stardust' ? 56 : 60}" viewBox="0 0 24 24" style="color:${color}">${icons[name]}</svg></div>`, { tint: tinted, note: tinted ? 'White; tint with ImageColor3.' : 'Pre-coloured Star Dust icon.' });
}

// ---------------------------------------------------------------- keyboard keycap glyphs
const keyCSS = (w) => `position:absolute;left:2px;top:2px;width:${w - 4}px;height:60px;border-radius:9px;background:linear-gradient(180deg,#3d4047,#25272c);border:2px solid rgba(255,255,255,.2);border-bottom:6px solid #131417;display:flex;align-items:center;justify-content:center;font-family:'Oswald';font-weight:500;color:#f4f1ea;letter-spacing:.04em;text-transform:uppercase`;
const keys = [];
for (const c of 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') keys.push([c, c, 64]);
keys.push(['Space', 'Space', 128], ['LeftShift', 'Shift', 112], ['LeftControl', 'Ctrl', 96], ['LeftAlt', 'Alt', 80], ['Tab', 'Tab', 88], ['Return', 'Enter', 112], ['Backspace', 'Back', 112], ['Escape', 'Esc', 80], ['Backquote', '`', 64], ['F1', 'F1', 64], ['F10', 'F10', 80]);
for (const [id, label, w] of keys) add(`Keys/key_${id}.png`, w, 64, `<div style="${keyCSS(w)};font-size:${label.length > 2 ? 24 : 30}px">${label}</div>`, { note: `Enum.KeyCode.${id}` });
for (const [id, ic] of [['MouseButton1', 'mouse_l'], ['MouseButton2', 'mouse_r'], ['MouseButton3', 'mouse_m'], ['MouseWheel', 'mouse_scroll']]) {
  add(`Keys/key_${id}.png`, 64, 64, `<div style="${keyCSS(64)}"><svg width="40" height="40" viewBox="0 0 24 24" style="color:#f4f1ea">${icons[ic]}</svg></div>`, { note: `Enum.UserInputType.${id}` });
}

// ---------------------------------------------------------------- touch button art
add('Touch/touch_button.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:6px;border-radius:50%;background:radial-gradient(circle at 50% 35%,rgba(52,54,60,.82),rgba(10,11,13,.86));border:4px solid rgba(228,223,211,.55);box-shadow:0 8px 18px rgba(0,0,0,.5)"></div>`), { scale: 'Fit', note: 'Skill / action button base. Icon on top at 55%.' });
add('Touch/touch_button_attack.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:4px;border-radius:50%;background:radial-gradient(circle at 50% 35%,rgba(70,72,78,.86),rgba(14,15,17,.9));border:6px solid rgba(244,241,234,.7);box-shadow:0 10px 22px rgba(0,0,0,.55),inset 0 0 26px rgba(255,210,122,.12)"></div>
  <svg style="position:absolute;left:58px;top:58px" width="140" height="140" viewBox="0 0 24 24" style="color:#f4f1ea"><g style="color:#f4f1ea">${icons.t_attack}</g></svg>`), { note: 'Big attack button with sword glyph.' });
add('Touch/touch_button_pressed.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:6px;border-radius:50%;background:radial-gradient(circle,rgba(255,210,122,.28),rgba(255,210,122,.06));border:4px solid #ffd27a;box-shadow:0 0 22px rgba(255,210,122,.6)"></div>`), { note: 'Pressed overlay.' });
add('Touch/touch_ring.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:8px;border-radius:50%;border:8px solid #fff"></div>`), { tint: true, note: 'Cooldown / charge ring (tint with grade colour).' });
add('Touch/thumbstick_base.png', 256, 256, frame(256, 256, `<div style="position:absolute;inset:4px;border-radius:50%;background:radial-gradient(circle,rgba(10,11,13,.2),rgba(10,11,13,.5));border:4px solid rgba(228,223,211,.32)"></div>`), {});
add('Touch/thumbstick_knob.png', 128, 128, frame(128, 128, `<div style="position:absolute;inset:4px;border-radius:50%;background:radial-gradient(circle at 50% 35%,rgba(90,92,98,.85),rgba(20,21,24,.9));border:4px solid rgba(228,223,211,.6)"></div>`), {});

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const map = {};
  for (const a of assets) {
    await page.setViewportSize({ width: a.w, height: a.h });
    const tmp = path.join(__dirname, 'tmp.html');
    fs.writeFileSync(tmp, `<!doctype html><html><head><meta charset="utf-8">${BASE}</head><body style="width:${a.w}px;height:${a.h}px;position:relative">${a.html}</body></html>`);
    await page.goto('file://' + tmp);
    await page.evaluate(() => document.fonts.ready);
    const f = path.join(OUT, a.file);
    fs.mkdirSync(path.dirname(f), { recursive: true });
    await page.screenshot({ path: f, omitBackground: true, clip: { x: 0, y: 0, width: a.w, height: a.h } });
    map[a.file] = { size: [a.w, a.h], scaleType: a.scale, sliceCenter: a.slice, tintable: a.tint, note: a.note || undefined };
  }
  await browser.close();
  fs.unlinkSync(path.join(__dirname, 'tmp.html'));
  fs.writeFileSync(path.join(OUT, 'kit_map.json'), JSON.stringify({
    _readme: 'Each PNG: size in px, the ImageLabel.ScaleType to use, and SliceCenter as [x0, y0, x1, y1] (Rect.new(x0, y0, x1, y1)) for 9-slice frames. tintable = white art, colour it with ImageColor3. Upload, then paste the rbxassetid into Theme.Images.',
    images: map,
  }, null, 2));
  // Luau mirror of the map (the slice data Theme.Images uses)
  let lua = '-- Generated by _Source/ui/kit/kit_build.js. SliceCenter data for the PNG kit.\n-- Paste uploaded ids into Theme.Images; this table only carries geometry.\nlocal KitMap = {\n';
  for (const [k, v] of Object.entries(map)) {
    lua += `\t["${k}"] = { Size = Vector2.new(${v.size[0]}, ${v.size[1]}), ScaleType = Enum.ScaleType.${v.scaleType}${v.sliceCenter ? `, SliceCenter = Rect.new(${v.sliceCenter.join(', ')})` : ''}, Tintable = ${v.tintable} },\n`;
  }
  lua += '}\n\nreturn KitMap\n';
  fs.writeFileSync('/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/Luau/KitMap.lua', lua);
  console.log('kit assets:', assets.length);
})();
