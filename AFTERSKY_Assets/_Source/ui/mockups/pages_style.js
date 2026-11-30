// Style guide sheet: colours, type, rarity, grades, iconography, spacing, components.
const C = require('./components');
const H = require('./hud');
const { baseCSS, T } = require('../design/tokens');
const { icons } = require('../design/icons');
const { svg, kc, gp, tch, hotSlot, bar, postureBar, gradeGlyph, raritySlot, stardust } = C;

function sw(hex, name, sub, o = {}) {
  return `<div style="display:flex;flex-direction:column;gap:6px;width:${o.w || 112}px">
    <div style="height:${o.h || 64}px;border-radius:5px;background:${hex};border:1px solid rgba(255,255,255,.1);${o.glow ? `box-shadow:0 0 22px ${hex}88` : ''}"></div>
    <span style="font-size:12px;font-weight:700;color:var(--b50)">${name}</span><span class="num" style="font-size:11px;color:var(--a400);letter-spacing:.06em">${sub || hex}</span></div>`;
}
function block(title, body, o = {}) {
  return `<div class="panel" style="padding:26px 28px;display:flex;flex-direction:column;gap:18px;${o.style || ''}"><div class="sect">${title}</div>${body}</div>`;
}

function styleGuide() {
  const ash = Object.entries(T.ash).sort((a, b) => b[0] - a[0]).map(([k, v]) => sw(v, 'Ash ' + k, v, { w: 92, h: 52 })).join('');
  const bone = Object.entries(T.bone).sort((a, b) => b[0] - a[0]).map(([k, v]) => sw(v, 'Bone ' + k, v, { w: 92, h: 52 })).join('');
  const lights = [['lantern', 'Lantern', 'selection, primary'], ['amber', 'Amber', 'Historical light'], ['bronze', 'Bronze', 'Historical metal'], ['silverblue', 'Silver-blue', 'Fable light'], ['whitegold', 'White-gold', 'God Tier light'], ['gold', 'Gold', 'God Tier core'], ['stardust', 'Star Dust', 'currency'], ['ember', 'Ember', 'fire, warnings']]
    .map(([k, n, d]) => sw(T.light[k], n, `${T.light[k]} · ${d}`, { w: 150, h: 58, glow: true })).join('');
  const func = [[`linear-gradient(90deg,${T.bar.health[0]},${T.bar.health[1]})`, 'Health', T.bar.health.join(' → ')], [`linear-gradient(90deg,${T.bar.stamina[0]},${T.bar.stamina[1]})`, 'Stamina', T.bar.stamina.join(' → ')],
    [`linear-gradient(90deg,${T.bar.posture[0]},${T.bar.posture[1]})`, 'Posture', T.bar.posture.join(' → ')], [T.bar.exposed, 'Exposed', T.bar.exposed], [`linear-gradient(90deg,${T.bar.xp[0]},${T.bar.xp[1]})`, 'XP', T.bar.xp.join(' → ')], [T.good, 'Better', T.good], [T.bad, 'Worse', T.bad]]
    .map(([bg, n, s]) => sw(bg, n, s, { w: 150, h: 26 })).join('');
  const rarity = Object.entries(T.rarity).map(([n, r], i) => {
    const icon = ['Weapons/Swords/Rust_Machete', 'Wearables/Head/Lamplighters_Cap', 'Weapons/Swords/Glassedge', 'Wearables/Head/Antler_Crown', 'Weapons/Katanas/Fox_Fire_Katana', 'Weapons/Katanas/Severance', 'Weapons/Swords/The_First_Light'][i];
    const mult = ['×1.00', '×1.15', '×1.35', '×1.60', '×1.90', '×2.30', '×2.80'][i];
    return `<div style="display:flex;flex-direction:column;align-items:center;gap:10px;width:150px">${raritySlot({ img: icon, rarity: n, size: 96 })}
      <span class="d" style="font-size:15px;color:${r.t}">${n}</span><span class="num" style="font-size:11.5px;color:var(--a400)">${r.c} · text ${r.t}</span><span class="num" style="font-size:11.5px;color:var(--a300)">${mult} · ${i} substats</span></div>`;
  }).join('');
  const grades = [['Historical', 'Amber and bronze', 'Firelight, forged metal, old photographs', '×1.0'], ['Fable', 'Silver-blue', 'Moonlight, frost, a storybook at night', '×1.6'], ['GodTier', 'White-gold', 'Too bright to look at; lens flare', '×2.5'], ['Unknown', 'Black light, white edge', 'An absence. A hole in the screen', '×5.0']]
    .map(([g, c, feel, m]) => `<div style="flex:1;display:flex;gap:16px;align-items:center;padding:16px;border-radius:6px;border:1px solid ${g === 'Unknown' ? '#ffffff44' : T.grade[g].c + '55'};background:${g === 'Unknown' ? 'rgba(0,0,0,.5)' : `linear-gradient(180deg,${T.grade[g].c}12,transparent)`}">
      ${gradeGlyph(g, 64)}<div style="display:flex;flex-direction:column;gap:4px"><span class="d" style="font-size:17px;color:${g === 'Unknown' ? '#fff' : T.grade[g].c}">${T.grade[g].label}</span><span style="font-size:12px;font-weight:700;color:var(--b100)">${c} · ${m}</span><span style="font-size:11.5px;font-weight:500;color:var(--a300)">${feel}</span>
      <span class="num" style="font-size:11px;color:var(--a400)">${T.grade[g].c} / ${T.grade[g].c2}</span></div></div>`).join('');
  const type = `<div style="display:flex;gap:40px">
    <div style="flex:1;display:flex;flex-direction:column;gap:10px"><span class="cap">Display · Oswald 500 · caps, tracking 0.12–0.24em</span>
      <span class="d" style="font-size:54px;line-height:1;letter-spacing:.16em">Constellations</span><span class="d" style="font-size:26px">The Thunder Sovereign</span><span class="num" style="font-size:40px;color:var(--b50)">1,284 · 41.6K · 3.4M · 12.0B</span>
      <span style="font-size:12px;font-weight:600;color:var(--a400)">Roblox: Font.fromName("Oswald", Enum.FontWeight.Medium) · titles, names, all numbers</span></div>
    <div style="flex:1;display:flex;flex-direction:column;gap:10px"><span class="cap">UI · Montserrat 500–700</span>
      <span style="font-size:22px;font-weight:700;color:var(--b50)">Block · tap to parry</span><span style="font-size:15px;font-weight:500;color:var(--b200);line-height:1.5">Each hit in a combo adds +1% damage, up to a stack limit that rises with rank. Body 13–15 px, labels 10–11 px caps with 0.2em tracking.</span>
      <span class="cap">Label caps · 10.5 px · 0.2em</span>
      <span style="font-size:12px;font-weight:600;color:var(--a400)">Roblox: Font.fromName("Montserrat", Enum.FontWeight.SemiBold) · fallback Builder Sans</span></div>
    <div style="flex:1;display:flex;flex-direction:column;gap:10px"><span class="cap">Lore · Merriweather Light Italic</span>
      <span class="lore" style="font-size:30px;line-height:1.35">"I can hear bowling in the mountains."</span><span class="lore" style="font-size:16px;color:var(--b200);line-height:1.6">Journal lines, Pages, Margin Notes and title flavour. Never for numbers or controls.</span>
      <span style="font-size:12px;font-weight:600;color:var(--a400)">Roblox: Font.fromName("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic)</span></div></div>`;
  const groups = [
    ['Menus', ['inventory', 'stats', 'skills', 'constellations', 'titles', 'journal', 'shop', 'forge', 'settings', 'menu', 'close']],
    ['Stats', ['vitality', 'strength', 'blade', 'marksman', 'stellar', 'agility', 'fortune']],
    ['Slots', ['slot_mainhand', 'slot_offhand', 'slot_head', 'slot_chest', 'slot_cloak', 'slot_hands', 'slot_feet', 'slot_ring', 'slot_amulet', 'slot_relic', 'slot_appearance', 'socket']],
    ['Combat & state', ['posture', 'exposed', 'hostile', 'bounty', 'renown', 'haven', 'campfire', 'flask', 'xp', 'timer', 'lock', 'passive']],
    ['Forge', ['craft', 'fuse', 'temper', 'enhance', 'reforge', 'salvage', 'celestial']],
    ['Touch & input', ['t_attack', 't_block', 't_dodge', 't_jump', 't_grab', 't_interact', 't_lockon', 't_sprint', 't_grapple', 't_realign', 'tap', 'hold', 'swipe', 'mouse_l', 'mouse_r', 'mouse_m']],
  ].map(([g, list]) => `<div style="display:flex;flex-direction:column;gap:10px"><span class="cap">${g}</span><div style="display:flex;flex-wrap:wrap;gap:10px">${list.map(n => `<div style="width:62px;display:flex;flex-direction:column;align-items:center;gap:5px"><div style="width:52px;height:52px;border-radius:6px;background:rgba(0,0,0,.35);border:1px solid var(--line);display:flex;align-items:center;justify-content:center">${svg(n, 28, T.bone[100])}</div><span style="font-size:8.5px;font-weight:600;color:var(--a400);text-align:center;word-break:break-all">${n}</span></div>`).join('')}</div></div>`).join('');
  const spacing = `<div style="display:flex;gap:26px;align-items:flex-end">${[4, 8, 12, 16, 24, 32, 48, 64].map(v => `<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="width:${v}px;height:${v}px;background:rgba(255,210,122,.22);border:1px solid rgba(255,210,122,.6)"></div><span class="num" style="font-size:12px;color:var(--b200)">${v}</span></div>`).join('')}
    <div style="width:30px"></div>
    ${[3, 6, 10].map(r => `<div style="display:flex;flex-direction:column;align-items:center;gap:8px"><div style="width:56px;height:56px;border-radius:${r}px;border:1px solid var(--line3)"></div><span class="num" style="font-size:12px;color:var(--b200)">r ${r}</span></div>`).join('')}
    <div style="display:flex;flex-direction:column;gap:6px;margin-left:20px;font-size:12px;font-weight:600;color:var(--a300);line-height:1.5"><span>4 px base grid · screen margin 36 px (PC) / 60 px (phone safe area)</span><span>Hit targets ≥ 44 px on touch, ≥ 36 px gamepad focus</span><span>Lines: 1 px bone at 13% / 22% / 38% alpha</span><span>Panels: ash 850 → 950 at 88–92%, corner ticks bone 42%</span></div></div>`;
  const comps = `<div style="display:flex;gap:40px;flex-wrap:wrap;align-items:flex-start">
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Buttons</span><div class="row" style="gap:12px"><span class="btn primary">Confirm</span><span class="btn">Recommended</span><span class="btn ghost">Cancel</span><span class="btn primary dis">Forge</span><span class="btn focus">Focused</span></div></div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Keycaps</span><div class="row" style="gap:8px">${kc('E', 'l')}${kc('Q')}${kc('Shift')}${kc('Space')}${kc('LMB')}${kc('RMB')}${kc('MMB')}${kc('1', 's')}${kc('Z', 's')}</div></div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Gamepad placeholders (runtime: GetImageForKeyCode)</span><div class="row" style="gap:8px">${gp('A')}${gp('B')}${gp('X')}${gp('Y')}${gp('L1')}${gp('R1')}${gp('L2')}${gp('R2')}${gp('DU')}${gp('DL')}${gp('R3')}${gp('SEL')}</div></div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Touch</span><div class="row" style="gap:10px">${tch('t_attack', 44)}${tch('t_block', 44)}${tch('t_dodge', 44)}${tch('t_jump', 44)}${tch('t_interact', 44)}</div></div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Bars</span>${bar(78, T.bar.health, { w: 360, h: 14, chip: 6, ticks: [25, 50, 75] })}${bar(64, T.bar.stamina, { w: 360, h: 5 })}<div class="row" style="gap:12px">${postureBar(40, 220, 6)}${postureBar(100, 120, 6, true)}</div>${bar(62, T.bar.xp, { w: 360, h: 3, style: 'border:none' })}</div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Hotbar states · ready · cooldown · grade tint · locked · ultimate charge</span><div class="row" style="gap:14px">
      ${hotSlot({ icon: 'sk_quickdraw', key: kc('1', 's') })}${hotSlot({ icon: 'sk_riposte', key: kc('2', 's'), cd: 0.62, cdText: '4' })}${hotSlot({ icon: 'pw_bolt', key: kc('Z', 's'), tint: T.grade.GodTier.c, color: T.grade.GodTier.c })}${hotSlot({ icon: 'pw_foxfire', key: kc('X', 's'), tint: T.grade.Fable.c, color: T.grade.Fable.c, cd: .3, cdText: '2' })}${hotSlot({ icon: 'pw_oar', key: kc('C', 's'), tint: T.grade.Historical.c, color: T.grade.Historical.c })}${hotSlot({ icon: 'pw_locked', key: kc('V', 's'), locked: true })}${hotSlot({ icon: 'pw_titans', size: 82, key: kc('F', 's'), tint: T.grade.GodTier.c, color: T.grade.GodTier.c, charge: .7, round: true })}</div></div>
    <div style="display:flex;flex-direction:column;gap:12px"><span class="cap">Toggles · tags · currency</span><div class="row" style="gap:14px"><span class="toggle on"></span><span class="toggle"></span>${H.pill.pvpOn}${H.pill.haven}${stardust('482.6K', { s: 20, fs: 20 })}</div></div></div>`;
  const css = baseCSS() + `.toggle{width:46px;height:24px;border-radius:12px;background:rgba(255,255,255,.08);border:1px solid var(--line2);position:relative}.toggle::after{content:"";position:absolute;left:3px;top:3px;width:16px;height:16px;border-radius:50%;background:var(--a400)}.toggle.on{background:rgba(255,210,122,.25);border-color:rgba(255,210,122,.7)}.toggle.on::after{left:25px;background:var(--lantern);box-shadow:0 0 10px var(--lantern)}
  .sect{font-family:var(--fd);font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:var(--b100);display:flex;align-items:center;gap:12px}.sect::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line2),transparent)}.row{display:flex;align-items:center}`;
  const body = `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(255,210,122,.08),transparent 40%),linear-gradient(180deg,#0b0c0f,#08090b)"></div>
  <div style="position:absolute;left:56px;right:56px;top:44px;display:flex;flex-direction:column;gap:22px">
    <div style="display:flex;align-items:flex-end;gap:24px"><span class="d" style="font-size:52px;letter-spacing:.22em;color:var(--b50);line-height:1">Aftersky</span><span class="d" style="font-size:22px;letter-spacing:.3em;color:var(--lantern);padding-bottom:4px">UI style guide</span>
      <span class="lore" style="font-size:18px;color:var(--b200);padding-bottom:4px;margin-left:auto">Ash and Starlight: the interface is ash; colour only comes from light, rarity and grade.</span></div>
    <div style="display:flex;gap:22px">${block('Ash & bone neutrals', `<div style="display:flex;gap:12px;flex-wrap:wrap">${ash}</div><div style="display:flex;gap:12px">${bone}</div>`, { style: 'flex:1.1' })}
      ${block('Light', `<div style="display:flex;gap:14px;flex-wrap:wrap">${lights}</div>`, { style: 'flex:1' })}</div>
    <div style="display:flex;gap:22px">${block('Rarity · item frames use the base colour, names use the text colour', `<div style="display:flex;justify-content:space-between">${rarity}</div>`, { style: 'flex:1' })}
      ${block('Functional', `<div style="display:flex;flex-direction:column;gap:12px">${func}</div>`, { style: 'width:220px' })}</div>
    ${block('Constellation grades', `<div style="display:flex;gap:16px">${grades}</div>`)}
    ${block('Type · fonts that ship with Roblox (Google Fonts in these mockups)', type)}
    <div style="display:flex;gap:22px">${block('Iconography · 24 px grid, 1.6 px stroke, round caps', `<div style="display:flex;flex-direction:column;gap:16px">${groups}</div>`, { style: 'flex:1.25' })}
      <div style="flex:1;display:flex;flex-direction:column;gap:22px">${block('Spacing & shape', spacing)}${block('Components', comps)}</div></div>
  </div><div class="grain"></div>`;
  return { name: 'StyleGuide', w: 1920, h: 2380, html: C.page({ css, body, w: 1920, h: 2380 }) };
}

module.exports = { styleGuide };
