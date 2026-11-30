// HUD mockups: PC combat, exploration, gamepad, mobile.
const C = require('./components');
const H = require('./hud');
const { baseCSS } = require('../design/tokens');
const { T, svg, kc, gp, tch, hint, hintPanel, plus, slash, stardust, gradeGlyph } = C;

const PLAYER = { name: 'Wren', cls: 'Sword Saint', title: 'Collector of Lights', level: '1,284', xp: 0.62 };
const V_COMBAT = { hp: '38.2K', hpMax: '41.6K', hpPct: 78, chip: 6, stPct: 64 };
const V_FULL = { hp: '41.6K', hpMax: '41.6K', hpPct: 100, chip: 0, stPct: 100 };
const V_PAD = { hp: '35.9K', hpMax: '41.6K', hpPct: 86, chip: 0, stPct: 92 };
const SKILLS_KBM = [
  { icon: 'sk_quickdraw', key: '1' }, { icon: 'sk_riposte', key: '2', cd: 0.55, cdText: '4' },
  { icon: 'sk_moonarc', key: '3' }, { icon: 'sk_heavensedge', key: '4', cd: 0.82, cdText: '19' },
];
const SOVEREIGN = [
  { icon: 'pw_bolt', key: 'Z', cd: 0.35, cdText: '3' }, { icon: 'pw_aegis', key: 'X' },
  { icon: 'pw_ridestorm', key: 'C', cd: 0.7, cdText: '11' }, { icon: 'pw_eagle', key: 'V' },
];
const buffs = H.buff('xp', '21:40', T.light.lantern) + H.buff('fortune', '08:12', '#d9c08f') + H.buff('timer', '0:42', '#f2a08f', { debuff: true });

function combatPC() {
  const css = baseCSS();
  const body = `
  ${H.backdrop('graveyard_rift.png')}
  ${H.ash(120, 1920, 1080, 7)}
  ${H.playerPlate({ ...PLAYER, ...V_COMBAT, buffs, zone: 'The Graveyard of Trucks', zoneSub: 'Starfall Rift · Night 02:14', pill: H.pill.pvpOn })}
  ${H.targetFrame({ name: 'Hollowed Scavenger', lvl: 'LV 1,284', tag: 'Rift-scaled', hp: 46, chip: 9, posture: 100, exposed: true })}
  <div style="position:absolute;right:36px;top:30px;display:flex;flex-direction:column;align-items:flex-end;gap:20px">
    ${H.currency({ carried: '482.6K', banked: '34.2M' })}
    ${H.menuBar({ mode: 'kbm' })}
  </div>
  ${H.reticle(1092, 655, 150)}
  ${H.nameplate(1336, 520, 'Hollowed Husk', '1,280', 88, 20, { op: .9 })}
  ${H.dmg(1215, 548, '18,512', { crit: true, size: 34, rot: -4 })}
  ${H.dmg(1010, 610, '4,207', { size: 20, rot: 3, op: .8 })}
  ${H.dmg(1150, 690, '3,982', { size: 17, op: .55 })}
  ${H.lootFeed([
    { t: '+ 1,412', icon: svg('stardust', 15, T.light.stardust), s: 'Star Dust', c: T.light.stardust },
    { t: 'Glassedge', s: 'Rare · Lv 1,280', c: T.rarity.Rare.t },
    { t: '+ Starburnt Ash ×2', s: '' },
    { t: '+ 168.3K XP', c: T.light.lantern },
  ], { bottom: 210 })}
  <div style="position:absolute;right:36px;bottom:150px">
    ${hintPanel('Combat', [
      hint('Exposed: next hit is critical', kc('LMB') + slash + kc('R'), { hl: true }),
      hint('Light attack', kc('LMB')),
      hint('Heavy', kc('R'), { sub: 'hold to charge' }),
      hint('Block', kc('RMB'), { sub: 'tap to parry' }),
      hint('Sidestep', kc('Q')),
      hint('Grab', kc('G')),
      hint('Lock on', kc('MMB')),
      hint('Ember Flask', kc('H')),
    ])}
  </div>
  ${H.hotbarCluster({
    mode: 'kbm', grade: 'GodTier', constellation: 'The Thunder Sovereign', mastery: 47, className: 'Sword Saint · Swordmaster',
    skills: SKILLS_KBM, powers: SOVEREIGN, ult: { icon: 'pw_titans', key: 'F', charge: 0.82 },
    flask: '2', flaskKey: 'H', posture: 34, hp: '38.2K', hpMax: '41.6K', hpPct: 78, chip: 6, stPct: 64,
    xpPct: 62, xpText: '24.3M / 39.2M · 62%',
  })}
  <div class="grain"></div>`;
  return { name: 'HUD_PC_Combat', w: 1920, h: 1080, html: C.page({ css, body, w: 1920, h: 1080 }) };
}

function explorePC() {
  const css = baseCSS();
  const body = `
  ${H.backdrop('kindle_night.png')}
  ${H.ash(70, 1920, 1080, 3)}
  ${H.playerPlate({ ...PLAYER, ...V_FULL, buffs: H.buff('xp', '21:40', T.light.lantern) + H.buff('fortune', '08:12', '#d9c08f'), zone: 'Kindle', zoneSub: 'The Lantern · Night 01:47', pill: H.pill.haven })}
  <div style="position:absolute;right:36px;top:30px;display:flex;flex-direction:column;align-items:flex-end;gap:20px">
    ${H.currency({ carried: '482.6K', banked: '34.2M' })}
    ${H.menuBar({ mode: 'kbm', hover: 'shop' })}
  </div>
  ${H.journalLine('I can hear bowling in the mountains.', { y: 400 })}
  ${H.worldPrompt(PROMPT_KINDLE.x, PROMPT_KINDLE.y, kc('E', 'l'), 'Talk', 'The Collector · Star Shop')}
  <div style="position:absolute;right:36px;bottom:150px">
    ${hintPanel('Nearby', [
      hint('Talk to the Collector', kc('E'), { hl: true }),
    ], { style: 'margin-bottom:18px' })}
    ${hintPanel('Movement', [
      hint('Sprint', kc('Shift')),
      hint('Jump', kc('Space'), { sub: 'wall-run' }),
      hint('Slide', kc('Ctrl')),
      hint('Grapple', kc('T')),
      hint('Draw weapon', kc('LMB')),
    ])}
  </div>
  ${H.hotbarCluster({
    mode: 'kbm', grade: 'GodTier', constellation: 'The Thunder Sovereign', mastery: 47, className: 'Sword Saint · Swordmaster',
    skills: [{ icon: 'sk_quickdraw', key: '1' }, { icon: 'sk_riposte', key: '2' }, { icon: 'sk_moonarc', key: '3' }, { icon: 'sk_heavensedge', key: '4' }],
    powers: [{ icon: 'pw_bolt', key: 'Z' }, { icon: 'pw_aegis', key: 'X' }, { icon: 'pw_ridestorm', key: 'C' }, { icon: 'pw_eagle', key: 'V' }],
    ult: { icon: 'pw_titans', key: 'F', charge: 1, ready: true },
    flask: '3', flaskKey: 'H', posture: 0, hp: '41.6K', hpMax: '41.6K', hpPct: 100, chip: 0, stPct: 100,
    xpPct: 62, xpText: '24.3M / 39.2M · 62%',
  })}
  <div class="grain"></div>`;
  return { name: 'HUD_PC_Exploration', w: 1920, h: 1080, html: C.page({ css, body, w: 1920, h: 1080 }) };
}
const PROMPT_KINDLE = { x: 500, y: 556 };

function gamepadHUD() {
  const css = baseCSS();
  const kit = [{ icon: 'pw_foxfire', key: gp('DU', 's') }, { icon: 'pw_face', key: gp('DR', 's'), cd: 0.6, cdText: '14' }, { icon: 'pw_torii', key: gp('DD', 's') }, { icon: 'pw_wedding', key: gp('DL', 's'), cd: 0.25, cdText: '6' }];
  const sk = [
    { icon: 'sk_quickdraw', key: `<span style="display:flex;align-items:center">${gp('L2')}${gp('X', 's')}</span>` },
    { icon: 'sk_riposte', key: `<span style="display:flex;align-items:center">${gp('L2')}${gp('Y', 's')}</span>`, cd: 0.4, cdText: '3' },
    { icon: 'sk_moonarc', key: `<span style="display:flex;align-items:center">${gp('L2')}${gp('B', 's')}</span>` },
    { icon: 'sk_heavensedge', key: `<span style="display:flex;align-items:center">${gp('L2')}${gp('A', 's')}</span>` },
  ];
  const body = `
  ${H.backdrop('graveyard_rift.png')}
  ${H.ash(110, 1920, 1080, 11)}
  ${H.playerPlate({ ...PLAYER, ...V_PAD, buffs: H.buff('pw_foxfire', 'Tails', '#9cc7ff', { stack: '6' }) + H.buff('xp', '21:40', T.light.lantern), zone: 'The Graveyard of Trucks', zoneSub: 'Starfall Rift · Night 02:15', pill: H.pill.pvpOn })}
  ${H.targetFrame({ name: 'Hollowed Scavenger', lvl: 'LV 1,284', tag: 'Rift-scaled', hp: 71, chip: 4, posture: 58 })}
  <div style="position:absolute;right:36px;top:30px;display:flex;flex-direction:column;align-items:flex-end;gap:20px">
    ${H.currency({ carried: '482.6K', banked: '34.2M' })}
    ${H.menuBar({ mode: 'pad' })}
  </div>
  ${H.reticle(1092, 655, 150)}
  ${H.nameplate(1336, 520, 'Hollowed Husk', '1,280', 100, 0, { op: .9 })}
  ${H.dmg(1150, 590, '6,840', { size: 24, rot: -3 })}
  <div style="position:absolute;right:36px;bottom:150px">
    ${hintPanel('Combat', [
      hint('Light attack', gp('R1')),
      hint('Heavy', gp('R2'), { sub: 'hold to charge' }),
      hint('Block', gp('L1'), { sub: 'tap to parry' }),
      hint('Sidestep', gp('B')),
      hint('Grab', gp('X')),
      hint('Class skills', gp('L2') + plus + gp('X', 's') + gp('Y', 's') + gp('B', 's') + gp('A', 's'), { sub: 'hold' }),
      hint('Lock on', gp('R3')),
      hint('Ember Flask', gp('L2') + plus + gp('R1')),
    ])}
  </div>
  ${H.lootFeed([{ t: 'Nine Tails 6 / 9', c: '#9cc7ff', s: 'next ability empowered at 9' }, { t: '+ 1,409', icon: svg('stardust', 15, T.light.stardust), s: 'Star Dust', c: T.light.stardust }], { bottom: 210 })}
  ${H.hotbarCluster({
    mode: 'pad', grade: 'Fable', constellation: 'The Kitsune', mastery: 63, className: 'Sword Saint · Swordmaster',
    skills: sk, powers: kit, ult: { icon: 'pw_titans', key: gp('Y'), locked: true },
    flask: '2', flaskKey: `<span style="display:flex;align-items:center">${gp('L2')}${gp('R1')}</span>`, posture: 12, hp: '35.9K', hpMax: '41.6K', hpPct: 86, chip: 0, stPct: 92,
    xpPct: 62, xpText: '24.3M / 39.2M · 62%',
  })}
  <div style="position:absolute;left:50%;bottom:118px;transform:translateX(calc(-50% + 0px));"></div>
  <div class="grain"></div>`;
  return { name: 'HUD_Gamepad', w: 1920, h: 1080, html: C.page({ css, body, w: 1920, h: 1080 }) };
}

// ------------------------------------------------------------------ mobile (2400x1080 landscape)
function touchButton(x, y, r, icon, o = {}) {
  const tint = o.tint || null;
  const border = tint ? tint + 'aa' : 'rgba(228,223,211,.45)';
  const bg = o.big ? 'radial-gradient(circle at 50% 35%, rgba(60,62,68,.78), rgba(14,15,17,.82))' : 'radial-gradient(circle at 50% 35%, rgba(40,42,47,.7), rgba(10,11,13,.78))';
  const cd = o.cd ? `<div style="position:absolute;inset:0;border-radius:50%;background:conic-gradient(transparent 0 ${360 - o.cd * 360}deg, rgba(4,5,7,.72) ${360 - o.cd * 360}deg)"></div><div class="num" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:${r * 0.62}px;color:#fff;text-shadow:0 1px 3px #000">${o.cdText}</div>` : '';
  const ring = o.charge != null ? `<div style="position:absolute;inset:-7px;border-radius:50%;background:conic-gradient(${tint} ${o.charge * 360}deg, rgba(255,255,255,.1) 0);-webkit-mask:radial-gradient(circle, transparent ${r + 2}px, #000 ${r + 3}px)"></div>` : '';
  const label = o.label ? `<div class="cap" style="position:absolute;top:${2 * r + 8}px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:${o.big ? 11 : 9.5}px;letter-spacing:.14em;color:${o.hl ? 'var(--lantern)' : 'var(--b100)'};text-shadow:0 1px 4px #000">${o.label}</div>` : '';
  const glow = tint && !o.locked ? `filter:drop-shadow(0 0 6px ${tint})` : '';
  return `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px">${ring}
    <div style="position:absolute;inset:0;border-radius:50%;background:${bg};border:${o.big ? 2.5 : 1.8}px solid ${border};box-shadow:0 6px 18px rgba(0,0,0,.45)${o.hl ? ',0 0 24px rgba(255,210,122,.4)' : ''};overflow:hidden;display:flex;align-items:center;justify-content:center">
      <span style="${glow};display:flex">${svg(o.locked ? 'pw_locked' : icon, r * (o.big ? 0.95 : 0.95), o.locked ? T.ash[500] : (tint || T.bone[50]))}</span>${cd}</div>${label}</div>`;
}

function mobileHUD() {
  const W = 2400, Hh = 1080;
  const css = baseCSS();
  // attack button centre and the two arcs (inner: class skills, outer: constellation powers)
  const cx = W - 250, cy = Hh - 230, R = 78;
  const arc = (rad, a0, a1, n) => Array.from({ length: n }, (_, i) => { const a = (a0 + (a1 - a0) * i / (n - 1)) * Math.PI / 180; return [cx + rad * Math.cos(a), cy + rad * Math.sin(a)]; });
  const inner = arc(190, 180, 280, 4);
  const outer = arc(300, 174, 266, 4);
  const amber = T.grade.Historical.c;
  const sk = [['sk_quickdraw', 'Quickdraw'], ['sk_riposte', 'Riposte', 0.5, '4'], ['sk_moonarc', 'Moonlit Arc'], ['sk_heavensedge', "Heaven's Edge", 0.8, '19']];
  const pw = [['pw_voidstep', 'Void Step'], ['pw_latearrival', 'Late Arrival', 0.4, '6'], ['pw_oar', 'Oar Blade'], ['', 'V', null, null, true]];
  let btns = touchButton(cx, cy, R, 't_attack', { big: true, label: 'Tap: light · Hold: heavy' });
  inner.forEach(([x, y], i) => { btns += touchButton(x, y, 46, sk[i][0], { cd: sk[i][2], cdText: sk[i][3], label: sk[i][1] }); });
  outer.forEach(([x, y], i) => { btns += touchButton(x, y, 42, pw[i][0], { tint: amber, cd: pw[i][2], cdText: pw[i][3], label: pw[i][1], locked: pw[i][4] }); });
  // ultimate (locked for a Historical), block, dodge, jump, grab, flask, lock-on
  btns += touchButton(cx + 100, cy - 290, 50, 'pw_titans', { locked: true, label: 'Ultimate' });
  btns += touchButton(cx - 140, cy + 150, 46, 't_block', { label: 'Block · tap: parry' });
  btns += touchButton(cx + 150, cy + 120, 44, 't_jump', { label: 'Jump' });
  btns += touchButton(cx + 165, cy - 30, 42, 't_dodge', { label: 'Sidestep' });
  btns += touchButton(cx - 300, cy + 150, 36, 't_grab', { label: 'Grab' });
  btns += touchButton(cx + 170, cy - 175, 34, 't_lockon', { label: 'Lock on', hl: true });
  btns += touchButton(W - 640, Hh - 92, 36, 'flask', { tint: '#ffb36b', label: 'Flask ×2' });
  const body = `
  ${H.backdrop('graveyard_rift_wide.png')}
  ${H.ash(130, W, Hh, 5)}
  <!-- top-left vitals -->
  <div style="position:absolute;left:60px;top:40px;display:flex;gap:16px;align-items:center">
    ${H.levelBadge('1,284', 0.62, 70)}
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="display:flex;align-items:baseline;gap:10px"><span class="d" style="font-size:24px">Wren</span><span class="cap" style="font-size:10px;color:#d9c08f">Collector of Lights</span>${H.pill.pvpOn}</div>
      ${C.bar(78, T.bar.health, { w: 460, h: 16, chip: 6, ticks: [25, 50, 75] })}
      <div style="display:flex;gap:10px;align-items:center">${C.bar(64, T.bar.stamina, { w: 300, h: 6 })}<span class="num" style="font-size:14px;color:var(--b50)">38.2K <span style="color:var(--a400)">/ 41.6K</span></span></div>
      <div style="display:flex;gap:8px;align-items:center">${svg('posture', 13, '#ffb347')}${C.postureBar(34, 200, 6)}</div>
    </div>
  </div>
  ${H.targetFrame({ name: 'Hollowed Scavenger', lvl: 'LV 1,284', tag: 'Rift-scaled', hp: 46, chip: 9, posture: 72 })}
  <div style="position:absolute;right:60px;top:36px;display:flex;flex-direction:column;align-items:flex-end;gap:16px">
    ${H.currency({ carried: '482.6K', banked: '34.2M' })}
    ${H.menuBar({ mode: 'touch' })}
  </div>
  ${H.reticle(1200 + 150, 655, 150)}
  <!-- dynamic thumbstick -->
  <div style="position:absolute;left:250px;top:${Hh - 330}px;width:220px;height:220px;border-radius:50%;border:2px solid rgba(228,223,211,.28);background:radial-gradient(circle,rgba(10,11,13,.25),rgba(10,11,13,.45))">
    <div style="position:absolute;left:62px;top:52px;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle at 50% 35%,rgba(80,82,88,.75),rgba(20,21,24,.85));border:2px solid rgba(228,223,211,.55)"></div>
    <div class="cap" style="position:absolute;top:232px;left:0;right:0;text-align:center;font-size:10px;color:var(--b100)">Move · push far: sprint</div>
  </div>
  <!-- channeled constellation label above arcs -->
  <div style="position:absolute;right:${W - cx - 60}px;top:${cy - 418}px;display:flex;align-items:center;gap:8px">${gradeGlyph('Historical', 22)}<span class="d" style="font-size:14px;letter-spacing:.2em;color:${amber};text-shadow:0 0 10px ${amber}66">Musashi</span><span class="cap" style="font-size:9px">Historical · Mastery 81</span></div>
  ${btns}
  <!-- contextual hint chip (touch icons) -->
  <div style="position:absolute;left:60px;top:300px;display:flex;flex-direction:column;gap:8px">
    <div class="cap" style="color:var(--a300)">Touch</div>
    <div style="display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600;color:var(--lantern)">${tch('t_attack', 30)}<span>Exposed: next hit is critical</span></div>
    <div style="display:flex;align-items:center;gap:10px;font-size:14px;font-weight:600;color:var(--b100)">${tch('swipe', 30)}<span>Swipe the right side to turn the camera</span></div>
  </div>
  <!-- xp line -->
  <div style="position:absolute;left:0;right:0;bottom:0;height:4px;background:rgba(255,255,255,.08)"><div style="width:62%;height:100%;background:linear-gradient(90deg,#c99a45,#ffd27a);box-shadow:0 0 8px rgba(255,210,122,.6)"></div></div>
  <div class="grain"></div>`;
  return { name: 'HUD_Mobile_Landscape', w: W, h: Hh, html: C.page({ css, body, w: W, h: Hh }) };
}

function menuWheel() {
  const css = baseCSS();
  const items = H.MENUS;
  const R = 250, cx = 960, cy = 540;
  const btns = items.map((m, i) => {
    const a = (-90 + i * 40) * Math.PI / 180;
    const x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
    const on = m.id === 'shop';
    return `<div style="position:absolute;left:${x - 50}px;top:${y - 50}px;width:100px;height:100px;border-radius:50%;background:radial-gradient(circle at 50% 35%,${on ? 'rgba(255,210,122,.2)' : 'rgba(40,42,47,.92)'},rgba(10,11,13,.95));border:${on ? 2 : 1.5}px solid ${on ? 'var(--lantern)' : 'rgba(228,223,211,.25)'};${on ? 'box-shadow:0 0 30px rgba(255,210,122,.35)' : ''};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">
      ${svg(m.id, 34, on ? T.light.lantern : T.bone[100])}<span class="cap" style="font-size:9px;color:${on ? 'var(--lantern)' : 'var(--a300)'};letter-spacing:.12em">${m.short}</span>
      ${m.badge ? `<span class="num" style="position:absolute;right:4px;top:2px;min-width:20px;height:20px;padding:0 5px;border-radius:10px;background:var(--lantern);color:#1d1407;font-size:11px;display:flex;align-items:center;justify-content:center">${m.badge}</span>` : ''}
      ${m.dot ? '<span style="position:absolute;right:16px;top:14px;width:8px;height:8px;border-radius:50%;background:var(--lantern);box-shadow:0 0 8px var(--lantern)"></span>' : ''}</div>`;
  }).join('');
  const body = `
  <div style="position:absolute;inset:-30px;background:url('file://${C.RENDERS}kindle_night.png') center/cover;filter:blur(10px) brightness(.45) saturate(.7)"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(0,0,0,.25),rgba(0,0,0,.7) 70%)"></div>
  <div style="position:absolute;left:${cx - 330}px;top:${cy - 330}px;width:660px;height:660px;border-radius:50%;background:radial-gradient(circle,rgba(14,15,18,.55),rgba(8,9,11,.82) 70%);border:1px solid rgba(228,223,211,.14)"></div>
  <div style="position:absolute;left:${cx - 175}px;top:${cy - 175}px;width:350px;height:350px;border-radius:50%;border:1px dashed rgba(228,223,211,.12)"></div>
  ${btns}
  <div style="position:absolute;left:${cx - 160}px;top:${cy - 60}px;width:320px;display:flex;flex-direction:column;align-items:center;gap:8px">
    <span class="cap" style="color:var(--a300)">Menu</span>
    <span class="d" style="font-size:30px;letter-spacing:.22em;color:var(--b50)">Star Shop</span>
    <span style="font-size:12.5px;font-weight:600;color:var(--a300);text-align:center">Today: Galileo on the Fallen Shelf</span></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:64px;background:rgba(8,9,11,.75);border-top:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:34px;font-size:13px;font-weight:600;color:var(--b100)">
    <span class="row" style="display:flex;align-items:center;gap:8px">${gp('LS')}<span>Choose</span></span>
    <span style="display:flex;align-items:center;gap:8px">${gp('A')}<span>Open</span></span>
    <span style="display:flex;align-items:center;gap:8px">${gp('L1')}${gp('R1')}<span>Switch menus once inside</span></span>
    <span style="display:flex;align-items:center;gap:8px">${gp('B')}${gp('SEL')}<span>Close</span></span></div>
  <div style="position:absolute;left:40px;top:32px;display:flex;align-items:center;gap:10px">${gp('SEL')}<span class="d" style="font-size:16px;letter-spacing:.22em">Menu wheel</span><span class="cap" style="font-size:9.5px">Gamepad · every menu one press away</span></div>
  <div class="grain"></div>`;
  return { name: 'HUD_Gamepad_MenuWheel', w: 1920, h: 1080, html: C.page({ css, body, w: 1920, h: 1080 }) };
}

module.exports = { combatPC, explorePC, gamepadHUD, mobileHUD, menuWheel, PROMPT_KINDLE };
