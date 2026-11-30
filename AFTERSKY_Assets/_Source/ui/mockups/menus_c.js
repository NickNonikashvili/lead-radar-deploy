// Menu mockups C: Journal, Forge, Settings.
const C = require('./components');
const { menuFrame } = require('./menu_frame');
const { T, svg, kc, gp, tch, stardust, raritySlot, gradeGlyph, img, hint, plus, slash } = C;

// ------------------------------------------------------------------ JOURNAL
function journalMenu() {
  const lines = [
    ['I can hear bowling in the mountains.', 'Frostbound Reach', 'Tonight', null, true],
    ['There is a ticket machine in the Underway that hums when I walk past it. Only at night.', 'The Underway', '3 nights ago'],
    ['The lighthouse turns, but there is no light. I counted the turns anyway.', 'The Drowned Coast', '9 nights ago'],
    ['A fox shrine on a roof in Old Babel. The plate was empty, so I left something on it.', 'Old Babel', 'Remembered', 'Fable'],
    ['The ice on the lake sang when I stepped on it. I stepped on it again.', 'Frostbound Reach', 'Remembered', 'Fable'],
    ['Someone beached a rowboat in the flooded clearing and left the oar.', 'The Rootwild', 'Remembered', 'Historical'],
  ].map(([t, where, when, grade, isNew]) => `<div style="display:flex;gap:16px;padding:18px 0;border-bottom:1px solid rgba(228,223,211,.08)">
      <div style="width:22px;padding-top:6px;display:flex;justify-content:center">${grade ? gradeGlyph(grade, 20) : isNew ? '<span style="width:8px;height:8px;border-radius:50%;background:var(--lantern);box-shadow:0 0 10px var(--lantern);margin-top:3px"></span>' : '<span style="width:6px;height:6px;transform:rotate(45deg);background:var(--a500);margin-top:4px"></span>'}</div>
      <div style="flex:1;display:flex;flex-direction:column;gap:8px">
        <span class="lore" style="font-size:${isNew ? 22 : 18}px;line-height:1.5;color:${grade ? 'var(--a300)' : 'var(--b50)'};${grade ? 'text-decoration:line-through;text-decoration-color:rgba(228,223,211,.25)' : ''}">${t}</span>
        <span class="cap" style="font-size:9px;letter-spacing:.2em;color:${isNew ? '#d9c08f' : 'var(--a400)'}">${where} · ${when}</span></div></div>`).join('');
  const pages = Array.from({ length: 12 }, (_, i) => {
    const roman = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][i];
    const have = i === 6 || i === 10;
    return `<div style="height:74px;border-radius:4px;border:1px solid ${i === 10 ? 'rgba(156,199,255,.7)' : have ? 'rgba(156,199,255,.35)' : 'rgba(228,223,211,.08)'};background:${have ? 'linear-gradient(180deg,rgba(156,199,255,.1),rgba(156,199,255,.02))' : 'rgba(0,0,0,.2)'};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px">
      <span class="lore" style="font-size:18px;font-weight:400;color:${have ? '#dceaff' : 'var(--a600)'}">${roman}</span>${have ? `<span class="cap" style="font-size:8px;color:#9cc7ff">${i === 6 ? 'The Mirror Shard' : 'The Cantor'}</span>` : ''}</div>`;
  }).join('');
  const book = `<div style="flex:1;display:flex;border-radius:6px;overflow:hidden;border:1px solid var(--line2);box-shadow:0 30px 70px rgba(0,0,0,.55)">
    <div style="flex:1.15;padding:34px 44px;background:radial-gradient(ellipse at 30% 0%,rgba(255,210,122,.06),transparent 60%),linear-gradient(90deg,#14120f,#191612);position:relative">
      <div class="row" style="justify-content:space-between;margin-bottom:8px"><span class="d" style="font-size:16px;letter-spacing:.24em">Lines</span><span class="cap" style="font-size:9px">Written when something begins · never a map</span></div>
      <div class="rule" style="margin-bottom:4px"></div>${lines}
      <div style="position:absolute;right:0;top:0;bottom:0;width:30px;background:linear-gradient(90deg,transparent,rgba(0,0,0,.45))"></div></div>
    <div style="width:2px;background:linear-gradient(180deg,#000,#2a251d,#000)"></div>
    <div style="flex:1;padding:34px 40px;background:linear-gradient(90deg,#1a1713,#14120f);display:flex;flex-direction:column;gap:18px;position:relative">
      <div style="position:absolute;left:0;top:0;bottom:0;width:30px;background:linear-gradient(270deg,transparent,rgba(0,0,0,.45))"></div>
      <div class="row" style="justify-content:space-between"><span class="d" style="font-size:16px;letter-spacing:.24em">Chronicle Pages</span><span class="num" style="font-size:14px;color:var(--b100)">2 <span class="muted">/ 12</span></span></div>
      <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px">${pages}</div>
      <div style="padding:22px 24px;border-radius:4px;background:rgba(156,199,255,.05);border:1px solid rgba(156,199,255,.22);display:flex;flex-direction:column;gap:12px">
        <div class="row" style="gap:10px">${gradeGlyph('Fable', 22)}<span class="d" style="font-size:14px;color:#cfe2ff">Page XI · The Cantor</span><span class="cap" style="margin-left:auto;font-size:8.5px;color:#9cc7ff">From The Kitsune</span></div>
        <span class="lore" style="font-size:17px;line-height:1.6;color:#e8eef8">One of them found out. The one who sings.</span>
        <span class="row" style="gap:8px;font-size:12px;font-weight:600;color:var(--a300)">${kc('Enter', 's')}Read the whole page</span></div>
      <div class="row" style="justify-content:space-between;margin-top:6px"><span class="d" style="font-size:16px;letter-spacing:.24em">Lamplighter Contracts</span><span class="cap" style="font-size:9px">Plain hunting jobs</span></div>
      ${[['Clear 40 Thorn Wolves', 23, 40, '180K'], ['Close 3 Starfall Rifts', 2, 3, '420K']].map(([n, a, b, r]) => `<div style="display:flex;align-items:center;gap:14px"><span style="flex:1;font-size:13px;font-weight:700;color:var(--b100)">${n}</span>
        <div style="width:140px;height:4px;background:rgba(255,255,255,.08);border-radius:2px"><div style="width:${a / b * 100}%;height:100%;background:var(--lantern);border-radius:2px"></div></div><span class="num" style="font-size:13px;width:52px;text-align:right">${a} / ${b}</span>${stardust(r, { s: 13, fs: 13 })}</div>`).join('')}
      <div style="flex:1"></div>
      <div class="row" style="justify-content:space-between"><span class="d" style="font-size:14px;letter-spacing:.24em">Remembered</span><span style="font-size:12px;font-weight:600;color:var(--a400)">Names written in your list · 37</span></div>
    </div></div>`;
  const tabs = ['Lines', 'Pages & Margin Notes', 'Contracts', 'Remembered'].map((t, i) => `<div style="padding:14px 16px;border-radius:4px;border-left:2px solid ${i === 0 ? 'var(--lantern)' : 'transparent'};background:${i === 0 ? 'linear-gradient(90deg,rgba(255,210,122,.12),transparent)' : 'none'}"><div class="d" style="font-size:15px;color:${i === 0 ? 'var(--b50)' : 'var(--b200)'}">${t}</div></div>`).join('');
  const content = `<div style="display:flex;gap:28px;height:100%"><div style="width:240px;display:flex;flex-direction:column;gap:4px">${tabs}
      <div style="flex:1"></div><div class="panel" style="padding:16px;font-size:12px;line-height:1.55;font-weight:500;color:var(--a300)">The journal never shows progress or places. A line appears when something has begun. Finished ones are struck through and keep their star.</div></div>${book}</div>`;
  return { name: 'Menu_Journal', w: 1920, h: 1080, html: menuFrame('journal', { subtitle: 'Written in your own hand', content,
    hints: [[kc('W') + kc('S'), 'Turn lines'], [kc('Enter'), 'Read page'], [kc('Tab'), 'Next section']] }) };
}

// ------------------------------------------------------------------ FORGE (Celestial forging)
function forgeMenu() {
  const services = [['craft', 'Craft'], ['fuse', 'Fuse'], ['temper', 'Temper'], ['enhance', 'Enhance'], ['reforge', 'Reforge'], ['socket', 'Socket'], ['salvage', 'Salvage'], ['celestial', 'Celestial']]
    .map(([i, n], k) => `<div style="display:flex;align-items:center;gap:12px;padding:13px 16px;border-radius:4px;border-left:2px solid ${k === 7 ? '#ffe9a8' : 'transparent'};background:${k === 7 ? 'linear-gradient(90deg,rgba(255,233,168,.13),transparent)' : 'none'}">
      ${svg(i, 20, k === 7 ? '#fff1c1' : T.bone[200])}<span class="d" style="font-size:15px;color:${k === 7 ? '#fff1c1' : 'var(--b200)'}">${n}</span></div>`).join('');
  const ing = [
    ['Weapons/Swords/Starfall_Edge', 'Mythic', 'Starfall Edge', 'Mythic base', '1 / 1', true],
    ['Items/Boss_Trophies/Heart_of_the_Crater', 'Legendary', 'Heart of the Crater', 'Any boss trophy', '1 / 1', true],
    ['Items/Currency_Special/Fallen_Star_Fragment', 'Mythic', 'Fallen Star Fragment', 'Region bosses, Depth Lords, Rift bosses', '2 / 3', false],
    ['Items/Currency_Special/Starshard', 'Mythic', 'Starshard', 'Starfall Events', '14 / 10', true],
    ['Items/Currency_Special/Stardust_Ingot', 'Legendary', 'Stardust Ingot', '10,000 Star Dust, pressed here', '5 / 5', true],
  ];
  // ring of ingredient sockets around the result
  const R = 230, cx = 380, cy = 330;
  const ring = ing.map(([im, r, n, src, cnt, ok], i) => {
    const a = (-90 + i * 72) * Math.PI / 180;
    const x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
    return `<div style="position:absolute;left:${x}px;top:${y}px;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:6px;width:170px">
      ${raritySlot({ img: im, rarity: r, size: 76 })}
      <span style="font-size:12px;font-weight:700;color:var(--b100);text-align:center">${n}</span>
      <span class="num" style="font-size:13px;color:${ok ? T.good : T.bad}">${ok ? '✓ ' : '✕ '}${cnt}</span></div>`;
  }).join('');
  const lines = ing.map((_, i) => { const a = (-90 + i * 72) * Math.PI / 180; return `<line x1="${cx}" y1="${cy}" x2="${cx + (R - 46) * Math.cos(a)}" y2="${cy + (R - 46) * Math.sin(a)}" stroke="${i === 2 ? 'rgba(224,100,74,.45)' : 'rgba(255,233,168,.45)'}" stroke-width="1.5" stroke-dasharray="${i === 2 ? '4 5' : '0'}"/>`; }).join('');
  const anvil = `<div class="panel" style="flex:1;overflow:hidden;background:radial-gradient(circle at 50% 46%,rgba(255,233,168,.12),transparent 42%),radial-gradient(ellipse at 50% 110%,rgba(255,90,31,.12),transparent 55%),linear-gradient(180deg,#0d0e11,#121216)">
    <div style="position:absolute;left:50%;top:0;width:760px;height:660px;transform:translateX(-50%)">
      <svg style="position:absolute;inset:0" width="760" height="660">${lines}<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="rgba(255,233,168,.12)" stroke-width="1"/><circle cx="${cx}" cy="${cy}" r="96" fill="none" stroke="rgba(255,233,168,.35)" stroke-width="1"/></svg>
      ${ring}
      <div style="position:absolute;left:${cx}px;top:${cy}px;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:10px">
        ${raritySlot({ img: 'Weapons/Swords/The_First_Light', rarity: 'Celestial', size: 132 })}
      </div></div>
    <div style="position:absolute;left:0;right:0;bottom:24px;display:flex;flex-direction:column;align-items:center;gap:6px">
      <span class="d" style="font-size:30px;color:#fff1c1;text-shadow:0 0 24px rgba(255,233,168,.6)">The First Light</span>
      <span class="cap" style="color:#ffe9a8">Celestial sword · forge only</span>
      <span style="font-size:13.5px;font-weight:500;color:var(--b200);max-width:560px;text-align:center;line-height:1.5;margin-top:4px">Hits draw lines of light between enemies; 15% of damage to one spreads to all linked.</span></div>
  </div>`;
  const right = `<div class="panel" style="width:420px;padding:24px;display:flex;flex-direction:column;gap:14px">
    <span class="sect">Celestial forging</span>
    <span style="font-size:13px;line-height:1.55;font-weight:500;color:var(--b200)">Mythic item + any boss trophy + 3 Fallen Star Fragments + 10 Starshards + 5 Stardust Ingots. The rarest thing a Stray can make.</span>
    <div class="rule"></div>
    ${[['Stat multiplier', '×2.30 → ×2.80'], ['Substats', '4 → 5'], ['Sockets', '3 (kept)'], ['Enhancement', '+6 (kept)'], ['Item level', '1,280 (kept)']].map(([k, v]) => `<div class="row" style="justify-content:space-between;font-size:13px;font-weight:600"><span class="muted">${k}</span><span class="num" style="font-size:15px;color:var(--b50)">${v}</span></div>`).join('')}
    <div class="rule"></div>
    <div class="row" style="justify-content:space-between;font-size:13px;font-weight:600"><span class="muted">Cost</span>${stardust('10M', { s: 15, fs: 18 })}</div>
    <div class="row" style="justify-content:space-between;font-size:12px;font-weight:600"><span class="muted">Paid from</span><span style="color:var(--b100)">Banked 34.2M</span></div>
    <div style="flex:1"></div>
    <div style="padding:12px 14px;border-radius:4px;border:1px solid rgba(224,100,74,.45);background:rgba(224,100,74,.07);display:flex;gap:10px;align-items:center;font-size:12.5px;font-weight:600;color:#f2a08f">${svg('info', 16, '#f2a08f')}Missing 1 Fallen Star Fragment</div>
    <span class="btn primary dis" style="height:50px;font-size:16px">Forge · ${stardust('10M', { s: 15, fs: 16 }).replace('color:var(--b50)', 'color:#1d1407')}</span>
  </div>`;
  const content = `<div style="display:flex;gap:28px;height:100%"><div style="width:240px;display:flex;flex-direction:column;gap:2px">${services}
    <div style="flex:1"></div><div class="panel" style="padding:16px;display:flex;gap:12px;align-items:center">${svg('forge', 26, '#ffb36b')}<div><div class="d" style="font-size:14px">Two-Hands Ozzie</div><div class="cap" style="font-size:9px">Kindle's Forge</div></div></div></div>
    ${anvil}${right}</div>`;
  return { name: 'Menu_Forge', w: 1920, h: 1080, html: menuFrame('forge', { subtitle: 'Craft · fuse · temper · enhance · reforge · socket · salvage', content,
    hints: [[kc('LMB'), 'Pick ingredient'], [kc('W') + kc('S'), 'Services'], [kc('Enter'), 'Forge'], [kc('Alt'), 'Compare']] }) };
}

// ------------------------------------------------------------------ SETTINGS (Interface tab, with the control hints toggle)
function settingsMenu() {
  const tabs = [['settings', 'Gameplay'], ['keyboard', 'Controls'], ['hints', 'Interface'], ['monitor', 'Graphics'], ['sound', 'Audio'], ['accessibility', 'Accessibility']]
    .map(([i, n], k) => `<div style="display:flex;align-items:center;gap:12px;padding:13px 16px;border-radius:4px;border-left:2px solid ${k === 2 ? 'var(--lantern)' : 'transparent'};background:${k === 2 ? 'linear-gradient(90deg,rgba(255,210,122,.12),transparent)' : 'none'}">${svg(i, 19, k === 2 ? T.light.lantern : T.bone[200])}<span class="d" style="font-size:15px;color:${k === 2 ? 'var(--b50)' : 'var(--b200)'}">${n}</span></div>`).join('');
  const row = (label, desc, ctrl, o = {}) => `<div style="display:flex;align-items:center;gap:24px;padding:16px 20px;border-radius:5px;${o.focus ? 'background:linear-gradient(90deg,rgba(255,210,122,.09),rgba(255,210,122,.02));border:1px solid rgba(255,210,122,.5);box-shadow:0 0 24px rgba(255,210,122,.08)' : 'border:1px solid transparent;border-bottom-color:var(--line)'}">
      <div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:14.5px;font-weight:700;color:var(--b50)">${label}</span>${desc ? `<span style="font-size:12px;font-weight:500;color:var(--a300);line-height:1.45">${desc}</span>` : ''}</div>${ctrl}</div>`;
  const seg = (opts, on) => `<div class="seg">${opts.map((o, i) => `<span class="${i === on ? 'on' : ''}">${o}</span>`).join('')}</div>`;
  const slider = (pct, txt) => `<div class="row" style="gap:14px"><div style="width:220px;height:4px;border-radius:2px;background:rgba(255,255,255,.1);position:relative"><div style="width:${pct}%;height:100%;background:var(--lantern);border-radius:2px"></div><span style="position:absolute;left:${pct}%;top:50%;width:14px;height:14px;border-radius:50%;background:var(--b50);transform:translate(-50%,-50%);box-shadow:0 0 8px rgba(255,210,122,.6)"></span></div><span class="num" style="font-size:14px;width:44px;text-align:right">${txt}</span></div>`;
  const rows = [
    row('Control hints', 'Shows the buttons for what you can do right now: combat moves with a weapon out, interact only next to something you can use. Hints never point at secrets.', '<span class="toggle on"></span>', { focus: true }),
    row('Hint glyphs', 'Auto follows the last device you touched: keyboard, gamepad or touch.', seg(['Auto', 'Keyboard', 'Gamepad', 'Touch'], 0)),
    row('Hint detail', 'Full lists every action; Minimal shows only context actions such as Interact or Break Free.', seg(['Full', 'Minimal'], 0)),
    row('Show new journal lines on screen', 'The line fades in once at the side of the screen. The journal is never a map.', '<span class="toggle on"></span>'),
    row('Menu bar', '', seg(['Always visible', 'Fade in combat'], 0)),
    row('Big numbers', '', seg(['12.5K', '12,500'], 0)),
    row('Damage numbers', '', '<span class="toggle on"></span>'),
    row('HUD scale', 'Phones default to 115%, consoles to 110% for TV distance.', slider(50, '100%')),
  ].join('');
  const preview = `<div class="panel" style="width:430px;padding:22px;display:flex;flex-direction:column;gap:16px">
    <span class="sect">Hint preview</span>
    ${[['Keyboard & mouse', [['Light attack', kc('LMB')], ['Block · tap to parry', kc('RMB')], ['Talk', kc('E')]]],
       ['Gamepad', [['Light attack', gp('R1')], ['Block · tap to parry', gp('L1')], ['Talk', gp('X')]]],
       ['Touch', [['Light attack', tch('t_attack', 26)], ['Block · tap to parry', tch('t_block', 26)], ['Talk', tch('t_interact', 26)]]]]
      .map(([t, rs], i) => `<div style="padding:14px 16px;border-radius:5px;border:1px solid ${i === 0 ? 'rgba(255,210,122,.5)' : 'var(--line2)'};background:rgba(0,0,0,.25);display:flex;flex-direction:column;gap:6px">
        <div class="row" style="justify-content:space-between"><span class="cap" style="font-size:9.5px;color:${i === 0 ? 'var(--lantern)' : 'var(--a300)'}">${t}</span>${i === 0 ? '<span class="cap" style="font-size:8.5px;color:var(--lantern)">Active now</span>' : ''}</div>
        ${rs.map(([l, g]) => `<div class="row" style="justify-content:space-between;height:30px;font-size:13px;font-weight:600;color:var(--b100)"><span>${l}</span>${g}</div>`).join('')}</div>`).join('')}
    <div style="flex:1"></div>
    <span style="font-size:11.5px;line-height:1.5;font-weight:500;color:var(--a400)">Gamepad glyphs come from Roblox at runtime, so they always match the controller in your hands.</span></div>`;
  const content = `<div style="display:flex;gap:28px;height:100%"><div style="width:240px;display:flex;flex-direction:column;gap:2px">${tabs}</div>
    <div class="panel" style="flex:1;padding:18px;display:flex;flex-direction:column;gap:4px">${rows}<div style="flex:1"></div>
      <div class="row" style="gap:12px;justify-content:flex-end"><span class="btn ghost">Restore defaults</span><span class="btn primary">Apply</span></div></div>
    ${preview}</div>`;
  return { name: 'Menu_Settings', w: 1920, h: 1080, html: menuFrame('settings', { subtitle: 'Interface', content,
    hints: [[kc('LMB'), 'Change'], [kc('A') + kc('D'), 'Adjust'], [kc('Backspace'), 'Default']] }) };
}

module.exports = { journalMenu, forgeMenu, settingsMenu };
