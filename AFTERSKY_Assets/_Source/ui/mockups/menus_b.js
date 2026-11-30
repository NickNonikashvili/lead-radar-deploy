// Menu mockups B: Inventory / Equipment, Constellations, Titles.
const C = require('./components');
const { menuFrame } = require('./menu_frame');
const { T, svg, kc, gp, stardust, raritySlot, gradeGlyph, img } = C;
const fs = require('fs');

// ------------------------------------------------------------------ INVENTORY
const EQUIP_L = [
  { slot: 'Head', icon: 'slot_head', img: 'Wearables/Head/Fox_Mask', rarity: 'Legendary', enh: 10 },
  { slot: 'Amulet', icon: 'slot_amulet', img: 'Accessories/Amulets/Stationmasters_Watch', rarity: 'Epic', enh: 9 },
  { slot: 'Chest', icon: 'slot_chest', img: 'Wearables/Chest/Coat_of_the_Long_Night', rarity: 'Legendary', enh: 11 },
  { slot: 'Cloak', icon: 'slot_cloak', img: 'Wearables/Cloaks/Snow_Queens_Train', rarity: 'Legendary', enh: 9 },
  { slot: 'Hands', icon: 'slot_hands', img: 'Wearables/Hands/Signal_Coil_Bracers', rarity: 'Epic', enh: 8 },
  { slot: 'Feet', icon: 'slot_feet', img: 'Wearables/Feet/Seven_League_Boots', rarity: 'Legendary', enh: 10 },
];
const EQUIP_R = [
  { slot: 'Main Hand', icon: 'slot_mainhand', img: 'Weapons/Katanas/Fox_Fire_Katana', rarity: 'Legendary', enh: 12, cmp: true },
  { slot: 'Off Hand', icon: 'slot_offhand', empty: true },
  { slot: 'Ring', icon: 'slot_ring', img: 'Accessories/Rings/Golden_Goose_Ring', rarity: 'Legendary', enh: 7 },
  { slot: 'Ring', icon: 'slot_ring', img: 'Accessories/Rings/Thorn_Ring', rarity: 'Rare', enh: 12 },
  { slot: 'Relic', icon: 'slot_relic', img: 'Accessories/Relics/Night_Shift_Thermos', rarity: 'Legendary' },
  { slot: 'Relic', icon: 'slot_relic', img: 'Accessories/Relics/Broken_Watch_3_12', rarity: 'Legendary' },
];
const NAMES = {"Wearables/Head/Fox_Mask": "Fox Mask", "Accessories/Amulets/Stationmasters_Watch": "Stationmaster's Watch", "Wearables/Chest/Coat_of_the_Long_Night": "Coat of the Long Night", "Wearables/Cloaks/Snow_Queens_Train": "Snow Queen's Train", "Wearables/Hands/Signal_Coil_Bracers": "Signal-Coil Bracers", "Wearables/Feet/Seven_League_Boots": "Seven-League Boots", "Weapons/Katanas/Fox_Fire_Katana": "Fox-Fire Katana", "Accessories/Rings/Golden_Goose_Ring": "Golden-Goose Ring", "Accessories/Rings/Thorn_Ring": "Thorn Ring", "Accessories/Relics/Night_Shift_Thermos": "Night-Shift Thermos", "Accessories/Relics/Broken_Watch_3_12": "Broken Watch (3:12)"};
const BAG = [
  ['Weapons/Katanas/Severance', 'Mythic', { enh: 14, isNew: true, sel: true }], ['Weapons/Swords/Starfall_Edge', 'Mythic', { enh: 6 }], ['Weapons/Swords/Glassedge', 'Rare', { isNew: true }],
  ['Weapons/Swords/Hoarfrost_Sabre', 'Legendary', { enh: 4 }], ['Wearables/Cloaks/Sky_Ray_Membrane', 'Mythic', { enh: 2 }], ['Wearables/Cloaks/Moth_Wing_Cape', 'Rare'],
  ['Wearables/Head/Antler_Crown', 'Epic', { enh: 5 }], ['Wearables/Head/Lamplighters_Cap', 'Uncommon'], ['Accessories/Rings/Ring_of_Gyges', 'Legendary', { lock: true }],
  ['Accessories/Amulets/Moth_Locket', 'Rare'], ['Accessories/Relics/Wishbone', 'Epic'], ['Accessories/Relics/Lead_Lungs', 'Rare'],
  ['Wearables/Feet/Crampons', 'Rare'], ['Weapons/Swords/Rust_Machete', 'Common'], ['Wearables/Head/Traffic_Cone', 'Common'], ['Wearables/Head/Hard_Hat', 'Common'],
  ['Items/Starstones/Ruby_Perfect', 'Epic', { count: 2 }], ['Items/Starstones/Topaz_Flawless', 'Rare', { count: 3 }], ['Items/Starstones/Onyx_Clean', 'Uncommon', { count: 5 }],
  ['Items/Currency_Special/Starshard', 'Mythic', { count: 14 }], ['Items/Currency_Special/Fallen_Star_Fragment', 'Mythic', { count: 2 }], ['Items/Currency_Special/Stardust_Ingot', 'Legendary', { count: 5 }],
  ['Items/Boss_Trophies/Heart_of_the_Crater', 'Legendary', { count: 1 }], ['Items/Materials/Starburnt_Ash', 'Common', { count: 46 }], ['Items/Materials/Unwritten_Ink', 'Common', { count: 31 }],
  ['Items/Materials/Myth_Gear', 'Common', { count: 12 }], ['Items/Materials/Rusted_Bolt', 'Common', { count: 240 }], ['Items/Materials/Crater_Heartstone', 'Rare', { count: 3 }],
  ['Items/Consumables/Ember_Flask_Refill', 'Common', { count: 4 }], ['Items/Consumables/Starlit_Tonic', 'Uncommon', { count: 2 }], ['Items/Consumables/Thunder_Jar', 'Common', { count: 6 }],
  ['Items/Consumables/Revival_Feather', 'Rare', { count: 1 }], ['Items/Consumables/Wayfire_Kit', 'Common', { count: 3 }],
];

function equipSlot(e, side) {
  const label = `<div style="display:flex;flex-direction:column;gap:2px;${side === 'L' ? 'align-items:flex-end;text-align:right' : ''}">
    <span class="cap" style="font-size:9px">${e.slot}</span>
    <span style="font-size:12px;font-weight:700;color:${e.empty ? 'var(--a500)' : T.rarity[e.rarity].t};max-width:150px;line-height:1.25">${e.empty ? 'Empty' : NAMES[e.img]}</span></div>`;
  const s = raritySlot({ img: e.img, rarity: e.rarity, enh: e.enh, empty: e.empty, icon: e.icon, size: 62, sel: e.cmp });
  return `<div style="display:flex;align-items:center;gap:12px;${side === 'L' ? 'flex-direction:row' : 'flex-direction:row-reverse'}">${label}${s}</div>`;
}

function tooltip() {
  const r = T.rarity.Mythic;
  const sub = (t, v, o = {}) => `<div style="display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;color:var(--b100)">
    <span style="width:5px;height:5px;transform:rotate(45deg);background:${o.lock ? 'var(--lantern)' : 'var(--b200)'}"></span><span class="num" style="font-size:14px;color:var(--b50);min-width:56px">${v}</span><span>${t}</span>${o.lock ? `<span style="margin-left:auto;display:flex;align-items:center;gap:5px" class="cap">${svg('lock', 12, T.light.lantern)}<span style="font-size:8.5px;color:var(--lantern)">Starshard</span></span>` : ''}</div>`;
  const sock = (gem, name, bonus) => `<div style="display:flex;align-items:center;gap:10px;font-size:12.5px;font-weight:600">
    ${gem ? `<img src="${img('Items/Starstones/' + gem)}" style="width:26px;height:26px">` : `<span style="width:26px;height:26px;display:flex;align-items:center;justify-content:center">${svg('socket_empty', 20, T.ash[400])}</span>`}
    <span style="color:${gem ? 'var(--b100)' : 'var(--a400)'}">${name}</span><span style="margin-left:auto;color:${gem ? 'var(--b50)' : 'var(--a500)'}" class="num">${bonus}</span></div>`;
  return `<div style="width:390px;border-radius:6px;background:linear-gradient(180deg,rgba(28,14,16,.97),rgba(12,12,14,.97) 140px);border:1px solid ${r.c}aa;box-shadow:0 0 0 1px rgba(0,0,0,.6),0 0 40px ${r.c}33,0 30px 60px rgba(0,0,0,.6);overflow:hidden">
    <div style="height:3px;background:linear-gradient(90deg,transparent,${r.c},transparent)"></div>
    <div style="padding:18px 20px 14px;display:flex;gap:14px;align-items:flex-start">
      ${raritySlot({ img: 'Weapons/Katanas/Severance', rarity: 'Mythic', size: 72, enh: 14 })}
      <div style="display:flex;flex-direction:column;gap:4px;flex:1"><span class="d" style="font-size:22px;color:${r.t};text-shadow:0 0 16px ${r.c}66">Severance</span>
        <span class="cap" style="font-size:9.5px;color:${r.t}">Mythic katana · Main hand</span>
        <span class="num" style="font-size:12.5px;color:var(--b200)">Item Lv 1,240 · +14 / 20</span></div></div>
    <div style="padding:0 20px 14px;display:flex;align-items:flex-end;gap:12px"><span class="num" style="font-size:34px;color:var(--b50);line-height:1">18,420</span><span class="cap" style="padding-bottom:4px">Attack</span>
      <span style="margin-left:auto;display:flex;align-items:center;gap:5px;color:${T.good};font-weight:700;font-size:13px;padding-bottom:3px">▲ <span class="num" style="font-size:15px">2,310</span><span class="cap" style="font-size:8.5px;color:${T.good}">vs equipped</span></span></div>
    <div style="padding:12px 20px;background:rgba(224,49,59,.07);border-top:1px solid rgba(224,49,59,.25);border-bottom:1px solid rgba(224,49,59,.25)">
      <span style="font-size:13.5px;line-height:1.5;color:var(--b50);font-weight:500;font-style:italic">Draw-slashes cut projectiles out of the air.</span></div>
    <div style="padding:14px 20px;display:flex;flex-direction:column;gap:8px">
      <span class="cap" style="font-size:9px">Substats · 4</span>
      ${sub('Crit chance', '+12.4%', { lock: true })}${sub('Crit damage', '+38.1%')}${sub('Attack speed', '+6.2%')}${sub('Posture damage', '+9.8%')}</div>
    <div class="rule" style="margin:0 20px"></div>
    <div style="padding:14px 20px;display:flex;flex-direction:column;gap:8px">
      <span class="cap" style="font-size:9px">Sockets · 2 / 3</span>
      ${sock('Ruby_Perfect', 'Ruby · Perfect', '+8% attack')}${sock('Topaz_Flawless', 'Topaz · Flawless', '+4% crit chance')}${sock(null, 'Empty socket', 'Forge · Socket')}</div>
    <div style="padding:12px 20px;background:rgba(0,0,0,.35);border-top:1px solid var(--line);display:flex;flex-direction:column;gap:6px">
      <span style="font-size:11.5px;font-weight:600;color:var(--a400)">From Depth Lord: The Mirror Legion · temper to Lv 1,284 at the Forge</span>
      <div style="display:flex;gap:16px;font-size:12px;font-weight:600;color:var(--b100)"><span class="row" style="gap:6px">${kc('LMB', 's')}Equip</span><span class="row" style="gap:6px">${kc('Alt', 's')}Compare</span><span class="row" style="gap:6px">${kc('L', 's')}Lock</span><span class="row" style="gap:6px">${kc('X', 's')}Salvage</span></div></div>
  </div>`;
}

function inventoryMenu() {
  const portrait = fs.existsSync(C.RENDERS + 'wren_portrait.png') ? 'wren_portrait.png' : 'wren_keyed.png';
  const doll = `<div class="panel" style="width:640px;padding:22px 24px;display:flex;flex-direction:column;gap:16px">
    <div class="row" style="justify-content:space-between"><div class="seg"><span class="on">Equipment</span><span>Appearance</span></div><span class="cap">Gear score <span class="num" style="font-size:15px;color:var(--b50);letter-spacing:.02em;margin-left:6px">14,880</span></span></div>
    <div style="position:relative;flex:1;display:flex;justify-content:space-between">
      <div style="display:flex;flex-direction:column;justify-content:space-between;padding:4px 0">${EQUIP_L.map(e => equipSlot(e, 'L')).join('')}</div>
      <div style="position:absolute;left:50%;top:0;bottom:0;width:300px;transform:translateX(-50%);display:flex;align-items:flex-end;justify-content:center;background:radial-gradient(ellipse at 50% 70%,rgba(255,210,122,.09),transparent 65%)">
        <img src="file://${C.RENDERS}${portrait}" style="height:100%;object-fit:contain;filter:drop-shadow(0 20px 30px rgba(0,0,0,.7))"></div>
      <div style="display:flex;flex-direction:column;justify-content:space-between;padding:4px 0">${EQUIP_R.map(e => equipSlot(e, 'R')).join('')}</div>
    </div>
    <div style="padding:12px 14px;border-radius:5px;border:1px solid rgba(255,165,77,.3);background:rgba(255,140,26,.05);display:flex;align-items:center;gap:12px">
      ${svg('sparkle', 16, T.rarity.Legendary.t)}<div style="display:flex;flex-direction:column;gap:2px"><span class="d" style="font-size:13px;color:${T.rarity.Legendary.t}">Night Shift set · 2 / 4</span><span style="font-size:12px;font-weight:600;color:var(--b200)">2 pieces: +5% damage at night <span class="muted">· 4 pieces: regenerate 1% health per second at night</span></span></div></div>
  </div>`;
  const filters = ['All', 'Weapons', 'Armor', 'Jewelry', 'Relics', 'Starstones', 'Materials', 'Consumables'].map((f, i) => `<span style="padding:6px 11px;border-radius:13px;font-size:11.5px;font-weight:700;letter-spacing:.06em;${i === 0 ? 'background:rgba(255,210,122,.14);color:var(--lantern);border:1px solid rgba(255,210,122,.5)' : 'color:var(--b200);border:1px solid var(--line2)'}">${f}</span>`).join('');
  const cells = [];
  for (let i = 0; i < 84; i++) {
    const b = BAG[i];
    if (b) cells.push(raritySlot({ img: b[0], rarity: b[1], size: 80, ...(b[2] || {}) }));
    else if (i < 75) cells.push(raritySlot({ empty: true, size: 80 }));
    else cells.push(`<div style="width:80px;height:80px;border-radius:5px;border:1px dashed rgba(228,223,211,.08);display:flex;align-items:center;justify-content:center">${svg('lock', 14, 'rgba(228,223,211,.18)')}</div>`);
  }
  const bag = `<div class="panel" style="flex:1;padding:22px 24px;display:flex;flex-direction:column;gap:14px">
    <div class="row" style="justify-content:space-between"><span class="sect" style="flex:1">Bag</span><span class="num" style="font-size:14px;color:var(--b100);margin-left:14px">33 <span class="muted">/ 75</span></span></div>
    <div style="display:flex;gap:6px;flex-wrap:wrap">${filters}</div>
    <div style="display:grid;grid-template-columns:repeat(12,80px);gap:10px 9px;justify-content:space-between">${cells.join('')}</div>
    <div style="flex:1"></div>
    <div class="row" style="gap:18px;font-size:12px;font-weight:600;color:var(--a400)"><span class="row" style="gap:6px">${svg('sort', 14, T.ash[400])}Sort: rarity</span><span class="row" style="gap:6px">${svg('lock', 14, T.ash[400])}Locked items can't be salvaged</span><span style="margin-left:auto" class="row">+25 slots in the Star Shop</span></div>
  </div>`;
  const content = `<div style="display:flex;gap:28px;height:100%;position:relative">${doll}${bag}
    <div style="position:absolute;left:${640 + 28 + 24 + 80 + 14}px;top:112px">${tooltip()}</div></div>`;
  return { name: 'Menu_Inventory', w: 1920, h: 1080, html: menuFrame('inventory', { title: 'Inventory', subtitle: 'Equipment · bag · sockets', content,
    hints: [[kc('LMB'), 'Equip'], [kc('Alt'), 'Compare'], [kc('Shift') + kc('LMB'), 'Move to bank'], [kc('L'), 'Lock'], [kc('X'), 'Salvage']] }) };
}

// ------------------------------------------------------------------ CONSTELLATIONS
const OWNED = [
  ['The_Thunder_Sovereign', 'The Thunder Sovereign', 'GodTier', 47], ['The_Kitsune', 'The Kitsune', 'Fable', 63], ['Musashi', 'Musashi', 'Historical', 81],
  ['The_Snow_Queen', 'The Snow Queen', 'Fable', 22], ['Icarus', 'Icarus', 'Fable', 35], ['Anansi', 'Anansi', 'Fable', 9], ['The_Firebird', 'The Firebird', 'Fable', 14],
  ['Tesla', 'Tesla', 'Historical', 100], ['Leonidas', 'Leonidas', 'Historical', 58], ['Archimedes', 'Archimedes', 'Historical', 6, true], ['Ada_Lovelace', 'Ada Lovelace', 'Historical', 31],
  ['Boudica', 'Boudica', 'Historical', 44], ['Joan_of_Arc', 'Joan of Arc', 'Historical', 27],
];
function constellationsMenu() {
  const bonded = OWNED.slice(0, 3).map(([f, n, g, m], i) => {
    const c = T.grade[g].c;
    return `<div style="flex:1;padding:12px;border-radius:5px;border:1px solid ${i === 0 ? c + 'cc' : 'var(--line2)'};background:${i === 0 ? `linear-gradient(180deg,${c}1c,transparent)` : 'rgba(255,255,255,.02)'};${i === 0 ? `box-shadow:0 0 22px ${c}22` : ''};display:flex;flex-direction:column;align-items:center;gap:6px">
      <img src="file://${C.ASSETS}UI/Kit/Constellations/${f}.png" style="width:62px;height:62px;object-fit:contain">
      <span class="d" style="font-size:11.5px;letter-spacing:.12em;color:${c};text-align:center;line-height:1.2">${n.replace('The ', '')}</span>
      <span class="cap" style="font-size:8.5px;color:${i === 0 ? c : 'var(--a400)'}">${i === 0 ? 'Channeled' : 'Bonded'}</span></div>`;
  }).join('');
  const list = OWNED.map(([f, n, g, m, isNew], i) => {
    const c = T.grade[g].c;
    return `<div style="display:flex;align-items:center;gap:12px;padding:6px 10px;border-radius:4px;${i === 0 ? 'background:rgba(255,241,193,.07);border:1px solid rgba(255,241,193,.4)' : 'border:1px solid transparent'}">
      ${gradeGlyph(g, 20)}<span style="flex:1;font-size:13px;font-weight:700;color:${i < 3 ? 'var(--b50)' : 'var(--b200)'}">${n}${isNew ? '<span class="cap" style="font-size:8px;color:var(--lantern);margin-left:8px">Bought</span>' : ''}</span>
      <div style="width:90px;height:4px;background:rgba(255,255,255,.08);border-radius:2px;overflow:hidden"><div style="width:${m}%;height:100%;background:${c};box-shadow:0 0 6px ${c}"></div></div>
      <span class="num" style="font-size:12px;width:28px;text-align:right;color:${m === 100 ? c : 'var(--b200)'}">${m}</span></div>`;
  }).join('');
  // living sky canvas
  let stars = '', s = 5;
  const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  for (let i = 0; i < 214; i++) {
    const x = rnd() * 100, y = rnd() * 100, z = 1 + rnd() * 2.2, pal = ['#fff8e0', '#ffb347', '#9cc7ff', '#fff1c1'][Math.floor(rnd() * 4)];
    stars += `<span style="position:absolute;left:${x}%;top:${y}%;width:${z}px;height:${z}px;border-radius:50%;background:${pal};opacity:${0.25 + rnd() * 0.5};box-shadow:0 0 ${z * 3}px ${pal}"></span>`;
  }
  const place = [['The_Thunder_Sovereign', 47, 30, 190, true], ['The_Kitsune', 22, 58, 150], ['Musashi', 68, 62, 130], ['Tesla', 80, 26, 120, false, true], ['The_Snow_Queen', 14, 22, 110], ['Leonidas', 58, 84, 100], ['Icarus', 33, 82, 95], ['Archimedes', 90, 74, 92]]
    .map(([f, x, y, w, sel, ring]) => `<div style="position:absolute;left:${x}%;top:${y}%;width:${w}px;height:${w}px;transform:translate(-50%,-50%)">
      ${ring ? `<div style="position:absolute;inset:-14px;border-radius:50%;border:1.5px solid rgba(255,210,150,.55);box-shadow:0 0 18px rgba(255,179,71,.35)"></div>` : ''}
      ${sel ? `<div style="position:absolute;inset:-22px;border-radius:50%;border:1px dashed rgba(255,241,193,.45)"></div>` : ''}
      <img src="file://${C.ASSETS}UI/Kit/Constellations/${f}.png" style="width:100%;height:100%;object-fit:contain;opacity:${sel ? 1 : .85}"></div>`).join('');
  const grid = `<svg style="position:absolute;inset:0" width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none">${[20, 40, 60, 80].map(v => `<path d="M0 ${v} Q50 ${v - 8} 100 ${v}" stroke="rgba(228,223,211,.06)" stroke-width=".15" fill="none"/>`).join('')}${[15, 35, 55, 75, 95].map(v => `<path d="M${v} 0 Q${v - 4} 50 ${v} 100" stroke="rgba(228,223,211,.05)" stroke-width=".15" fill="none"/>`).join('')}</svg>`;
  const sky = `<div class="panel" style="flex:1;overflow:hidden;padding:0;background:radial-gradient(ellipse at 50% 120%,rgba(255,210,122,.08),transparent 60%),linear-gradient(180deg,#07080b,#0d0f14)">
    ${grid}${stars}${place}
    <div style="position:absolute;left:64%;top:46%;width:13px;height:13px;border-radius:50%;background:#000;border:1px solid #fff;box-shadow:0 0 10px rgba(255,255,255,.55)"></div>
    <div style="position:absolute;left:24px;top:20px;display:flex;flex-direction:column;gap:4px"><span class="d" style="font-size:16px;letter-spacing:.22em">The Living Sky</span><span class="cap" style="font-size:9.5px">Tonight in this server · 214 stars</span></div>
    <div style="position:absolute;right:24px;top:20px;display:flex;flex-direction:column;align-items:flex-end;gap:2px"><span class="cap" style="font-size:9.5px">The Count</span><span class="num" style="font-size:26px;color:#ffd9a0;text-shadow:0 0 16px rgba(255,179,71,.5)">1,204,881</span><span class="cap" style="font-size:9px">Stars remembered · every server, ever</span></div>
    <div style="position:absolute;left:24px;bottom:20px;display:flex;gap:18px;font-size:11.5px;font-weight:600;color:var(--a300)">
      <span class="row" style="gap:6px"><span style="width:16px;height:16px;border-radius:50%;border:1.5px solid rgba(255,210,150,.6)"></span>Ring: Mastery 100</span>
      <span class="row" style="gap:6px"><span style="width:6px;height:6px;border-radius:50%;background:#fff8e0;box-shadow:0 0 6px #fff8e0"></span>Other Strays' stars · no names</span></div>
  </div>`;
  const powers = [['Passive', 'Sovereign', 'Natural lightning never strikes you; redirect it in storms.', ''], ['Z', 'Bolt', 'A lightning javelin; chains through water.', '8 s'], ['X', 'Aegis', 'A storm-cloud shield that reflects projectiles.', '14 s'], ['C', 'Ride the Storm', 'Become lightning: teleport within 60 studs.', '16 s'], ['V', 'Storm Eagle', 'An eagle dives onto a marked target.', '20 s'], ['F', 'Fall of the Titans', 'Ultimate. 8 s storm over a 40-stud area.', 'Resonance']]
    .map(([k, n, d, cd]) => `<div style="display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-bottom:1px solid var(--line)">
      <span style="width:30px;display:flex;justify-content:center">${k === 'Passive' ? svg('passive', 20, '#fff1c1') : kc(k)}</span>
      <div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:13px;font-weight:700;color:${k === 'F' ? '#fff1c1' : 'var(--b50)'}">${n}</span><span style="font-size:11.5px;font-weight:500;color:var(--a300);line-height:1.4">${d}</span></div>
      <span class="num" style="font-size:12px;color:var(--a300)">${cd}</span></div>`).join('');
  const detail = `<div class="panel" style="width:420px;padding:22px;display:flex;flex-direction:column;gap:12px">
    <div class="row" style="gap:14px">${gradeGlyph('GodTier', 52)}<div style="display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:21px;color:#fff1c1;text-shadow:0 0 18px rgba(255,212,71,.45)">The Thunder Sovereign</span><span class="cap" style="font-size:9.5px;color:#e8d49a">God Tier · King of the High Mountain</span></div></div>
    <div style="display:flex;flex-direction:column;gap:6px"><div class="row" style="justify-content:space-between"><span class="cap" style="font-size:9.5px">Mastery</span><span class="num" style="font-size:14px;color:var(--b50)">47 <span class="muted">/ 100 · +47% power</span></span></div>
      <div style="position:relative;height:6px;background:rgba(255,255,255,.08);border-radius:3px"><div style="width:47%;height:100%;background:linear-gradient(90deg,#ffd447,#fff1c1);border-radius:3px;box-shadow:0 0 8px #ffd447"></div>
        ${[25, 50, 75, 100].map(v => `<span style="position:absolute;left:${v}%;top:-4px;width:2px;height:14px;background:${v <= 47 ? '#fff1c1' : 'rgba(255,255,255,.25)'};transform:translateX(-1px)"></span>`).join('')}</div>
      <span style="font-size:11px;font-weight:600;color:var(--a400)">Cooldowns −5% at 25 ✓ · 50 · 75 · 100 (adds a ring in the Living Sky)</span></div>
    <div style="display:flex;flex-direction:column">${powers}</div>
    <div style="flex:1"></div>
    <div style="display:flex;gap:10px"><span class="btn" style="flex:1">${svg('t_realign', 16, T.bone[100])}Realign</span><span class="btn dis" style="flex:1">Unbond</span></div>
    <span style="font-size:11px;font-weight:600;color:var(--a400);line-height:1.45">Realign: 1.5 s channel, 12 s cooldown, blocked 3 s after taking damage. Bonding changes at a campfire or in Kindle.</span>
  </div>`;
  const left = `<div style="width:380px;display:flex;flex-direction:column;gap:14px">
    <div class="panel" style="padding:16px;display:flex;flex-direction:column;gap:10px"><div class="row" style="justify-content:space-between"><span class="sect" style="flex:1">Bonded · 3</span></div><div style="display:flex;gap:10px">${bonded}</div></div>
    <div class="panel" style="flex:1;padding:16px;display:flex;flex-direction:column;gap:4px;overflow:hidden">
      <div class="row" style="justify-content:space-between;margin-bottom:6px"><span class="sect" style="flex:1">Your Sky</span><span class="num" style="font-size:14px;color:var(--b50);margin-left:12px">13 <span class="muted">/ 57</span></span></div>
      <div class="row" style="gap:6px;margin-bottom:6px">${['All', 'Historical', 'Fable', 'God Tier'].map((f, i) => `<span style="padding:4px 9px;border-radius:11px;font-size:10.5px;font-weight:700;${i === 0 ? 'background:rgba(255,210,122,.14);color:var(--lantern);border:1px solid rgba(255,210,122,.5)' : 'color:var(--b200);border:1px solid var(--line2)'}">${f}</span>`).join('')}</div>
      ${list}</div></div>`;
  const content = `<div style="display:flex;gap:24px;height:100%">${left}${sky}${detail}</div>`;
  return { name: 'Menu_Constellations', w: 1920, h: 1080, html: menuFrame('constellations', { subtitle: 'Your Sky · Mastery · the Living Sky', content,
    hints: [[kc('LMB'), 'Select'], [kc('R'), 'Realign'], [kc('1') + kc('2') + kc('3'), 'Bonded slots'], [kc('Wheel'), 'Zoom the sky']] }) };
}

// ------------------------------------------------------------------ TITLES
function titlesMenu() {
  const rows = [
    ['Collector of Lights', 'Constellation', 'Own 10 constellations', '+3% power damage', 1, 'Slot 1'],
    ['Thousandfold', 'Level', 'Reach Lv 1,000', '+4% damage and +4% health', 1, 'Slot 2'],
    ['Keeper of the Sky', 'Constellation', 'Own 40 constellations', '+6% power damage, +5% cooldown reduction', 13 / 40, '13 / 40', true],
    ['Master of One', 'Constellation', 'Reach Mastery 100 on any constellation', '+3% cooldown reduction', 1, ''],
    ['Starlit Hunter', 'Combat', 'Defeat 500 Starlit Elites', '+5% rare drop chance', 1, ''],
    ['Paper Shredder', 'Combat', 'Defeat 10,000 Forgotten', '+4% damage against Forgotten', 0.741, '7,412 / 10,000'],
    ['Bounty Hunter', 'PvP', 'Claim 50 bounties', '+10% bounty rewards, +2% damage to Hostile players', 18 / 50, '18 / 50'],
    ['Cartographer', 'Exploration', 'Set foot in every region', '+3% move speed out of combat', 10 / 11, '10 / 11'],
    ['Night Shift', 'Secret', 'Found something in an empty room', '+5% XP at night', 1, ''],
    ['', 'Secret', '', '', 0, ''], ['', 'Secret', '', '', 0, ''],
  ].map(([n, cat, how, buff, p, state, sel]) => {
    if (!n) return `<div style="display:flex;align-items:center;gap:16px;height:52px;padding:0 16px;border-bottom:1px solid var(--line)"><span style="width:230px;height:2px;background:repeating-linear-gradient(90deg,var(--a600) 0 10px,transparent 10px 16px)"></span><span class="cap" style="font-size:9px;color:var(--a500)">Secret</span></div>`;
    const earned = p >= 1;
    const equipped = /Slot/.test(state);
    return `<div style="display:flex;align-items:center;gap:16px;height:60px;padding:0 16px;border-radius:4px;${sel ? 'background:rgba(255,210,122,.07);border:1px solid rgba(255,210,122,.5)' : 'border:1px solid transparent;border-bottom-color:var(--line)'}">
      <div style="width:230px;display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:15px;color:${earned ? (cat === 'Secret' ? '#d9c08f' : 'var(--b50)') : 'var(--b200)'}">${n}</span><span class="cap" style="font-size:8.5px">${cat}</span></div>
      <span style="width:300px;font-size:12.5px;font-weight:600;color:var(--a300)">${how}</span>
      <span style="flex:1;font-size:12.5px;font-weight:600;color:${earned ? 'var(--b100)' : 'var(--a400)'}">${buff}</span>
      <div style="width:170px;display:flex;align-items:center;justify-content:flex-end;gap:8px">
        ${equipped ? `<span class="tag" style="height:22px;border-color:rgba(255,210,122,.6);color:var(--lantern)">${svg('check', 12, T.light.lantern)}${state}</span>`
        : earned ? `<span class="cap" style="font-size:9px;color:var(--b200)">Earned</span>`
        : `<div style="width:90px;height:4px;background:rgba(255,255,255,.08);border-radius:2px;overflow:hidden"><div style="width:${p * 100}%;height:100%;background:var(--lantern)"></div></div><span class="num" style="font-size:12px;color:var(--b200)">${state}</span>`}</div></div>`;
  }).join('');
  const slots = [['Collector of Lights', '+3% power damage', 1], ['Thousandfold', '+4% damage · +4% health', 2], ['Lv 5,000', 'Third slot', 3, true]]
    .map(([n, b, i, lock]) => `<div style="display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:5px;border:1px ${lock ? 'dashed var(--line2)' : 'solid rgba(255,210,122,.45)'};background:${lock ? 'none' : 'rgba(255,210,122,.05)'}">
      <span class="num" style="font-size:22px;color:${lock ? 'var(--a500)' : 'var(--lantern)'};width:18px">${i}</span>
      <div style="display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:15px;color:${lock ? 'var(--a400)' : 'var(--b50)'}">${n}</span><span style="font-size:12px;font-weight:600;color:var(--a300)">${b}</span></div>
      ${lock ? `<span style="margin-left:auto">${svg('lock', 16, T.ash[400])}</span>` : ''}</div>`).join('');
  const left = `<div style="width:420px;display:flex;flex-direction:column;gap:16px">
    <div class="panel" style="padding:0;overflow:hidden">
      <div style="height:210px;position:relative;background:url('file://${C.RENDERS}kindle_night.png') 38% 62%/260% auto;display:flex;align-items:center;justify-content:center">
        <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,.55))"></div>
        <div style="position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;text-shadow:0 2px 6px #000">
          <span class="num" style="font-size:12px;color:var(--b200)">Lv 1,284</span><span class="d" style="font-size:26px;letter-spacing:.16em;color:#fff">Wren</span>
          <span class="lore" style="font-size:14px;color:#ffd9a0">Collector of Lights</span></div>
        <span class="cap" style="position:absolute;left:14px;top:12px;font-size:9px;color:var(--b200)">Name tag preview</span></div></div>
    <div class="panel" style="padding:18px;display:flex;flex-direction:column;gap:10px"><span class="sect">Equipped</span>${slots}
      <span class="row" style="gap:8px;font-size:12px;font-weight:600;color:var(--good)">${svg('campfire', 15, T.good)}At a campfire: titles can be swapped</span></div>
    <div class="panel" style="flex:1;padding:18px;display:flex;gap:18px;align-items:center">
      <div style="position:relative;width:92px;height:92px;flex:none;border-radius:50%;background:conic-gradient(var(--lantern) ${13 / 40 * 360}deg, rgba(255,255,255,.08) 0);-webkit-mask:radial-gradient(circle, transparent 40px, #000 41px)"></div>
      <div style="position:absolute;left:18px;width:92px;height:92px;display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="num" style="font-size:24px;color:var(--b50)">13</span><span class="cap" style="font-size:8.5px">of 40</span></div>
      <div style="display:flex;flex-direction:column;gap:5px"><span class="cap" style="font-size:9px">Selected</span><span class="d" style="font-size:17px">Keeper of the Sky</span><span style="font-size:12px;font-weight:600;color:var(--b200);line-height:1.45">+6% power damage and +5% cooldown reduction when equipped.</span></div></div>
  </div>`;
  const cats = ['All', 'Level', 'Combat', 'PvP', 'Constellation', 'Story & Economy', 'Secret'].map((c, i) => `<span style="padding:6px 12px;border-radius:13px;font-size:11.5px;font-weight:700;${i === 0 ? 'background:rgba(255,210,122,.14);color:var(--lantern);border:1px solid rgba(255,210,122,.5)' : 'color:var(--b200);border:1px solid var(--line2)'}">${c}</span>`).join('');
  const content = `<div style="display:flex;gap:28px;height:100%">${left}
    <div class="panel" style="flex:1;padding:22px 24px;display:flex;flex-direction:column;gap:12px">
      <div class="row" style="justify-content:space-between"><div class="row" style="gap:6px">${cats}</div><span class="num" style="font-size:14px;color:var(--b50)">9 <span class="muted">earned</span></span></div>
      <div style="display:flex;gap:16px;padding:0 16px;margin-top:6px" class="cap"><span style="width:230px;font-size:9px">Title</span><span style="width:300px;font-size:9px">How to earn it</span><span style="flex:1;font-size:9px">Buff when equipped</span><span style="width:170px;text-align:right;font-size:9px">Status</span></div>
      <div style="display:flex;flex-direction:column">${rows}</div>
      <div style="flex:1"></div>
      <span style="font-size:12px;font-weight:600;color:var(--a400)">Secret titles stay a blank line until you earn them.</span></div></div>`;
  return { name: 'Menu_Titles', w: 1920, h: 1080, html: menuFrame('titles', { subtitle: '1 slot · 2nd at Lv 500 · 3rd at Lv 5,000', content,
    hints: [[kc('LMB'), 'Equip to slot'], [kc('1') + kc('2'), 'Choose slot'], [kc('RMB'), 'Unequip']] }) };
}

module.exports = { inventoryMenu, constellationsMenu, titlesMenu };
