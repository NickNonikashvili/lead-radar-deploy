// Menu mockups A: Stats, Skill Tree, Star Shop.
const C = require('./components');
const { menuFrame } = require('./menu_frame');
const { T, svg, kc, gp, stardust, raritySlot, gradeGlyph, img } = C;

// ------------------------------------------------------------------ STATS
const STATS = [
  { id: 'vitality', name: 'Vitality', pts: 700, pend: 10, per: '+20 max health · +1% damage reduction per 100', eff: '+14,000 health · 7.0% DR (cap 30%)' },
  { id: 'strength', name: 'Strength', pts: 0, per: '+0.2% fists, greatswords, hammers, scythes · +0.2% knockback', eff: '—' },
  { id: 'blade', name: 'Blade', pts: 2350, per: '+0.2% swords, katanas, daggers, spears · +0.1% crit damage', eff: '+421.6% blade damage · +210.8% crit damage' },
  { id: 'marksman', name: 'Marksman', pts: 0, per: '+0.2% bows, guns, thrown · +0.1% projectile speed', eff: '—' },
  { id: 'stellar', name: 'Stellar', pts: 500, per: '+0.2% power damage · +0.02% power cooldown reduction', eff: '+100% power damage · 10.0% CDR (cap 25%)' },
  { id: 'agility', name: 'Agility', pts: 200, per: '+0.5 stamina · +0.02% move speed · +0.05% attack speed', eff: '+100 stamina · +4.0% speed · +10.0% attack speed' },
  { id: 'fortune', name: 'Fortune', pts: 90, per: '+0.2% Star Dust · +0.1% materials · +0.01% rare luck', eff: '+18% Star Dust · +9% materials · +0.9% luck' },
];
const eff = (p) => p <= 2000 ? p : Math.round(2000 + Math.pow(p - 2000, 0.8));
const fmt = (n) => n.toLocaleString('en-US');

function statsMenu() {
  const rows = STATS.map((s, i) => {
    const max = 2600;
    const pct = Math.min(s.pts, max) / max * 100;
    const cap = 2000 / max * 100;
    const pend = s.pend ? s.pend / max * 100 : 0;
    const focus = i === 0;
    const over = s.pts > 2000;
    return `<div style="display:flex;align-items:center;gap:20px;height:84px;padding:0 22px;border-radius:5px;${focus ? 'background:linear-gradient(90deg,rgba(255,210,122,.09),rgba(255,210,122,.02));border:1px solid rgba(255,210,122,.45);box-shadow:0 0 26px rgba(255,210,122,.08)' : 'border:1px solid transparent;border-bottom-color:var(--line)'}">
      <div style="width:46px;height:46px;transform:rotate(45deg);border:1px solid ${focus ? 'rgba(255,210,122,.6)' : 'var(--line2)'};background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;flex:none">
        <span style="transform:rotate(-45deg);display:flex">${svg(s.id, 24, focus ? T.light.lantern : T.bone[100])}</span></div>
      <div style="width:300px;display:flex;flex-direction:column;gap:5px">
        <span class="d" style="font-size:18px;letter-spacing:.16em">${s.name}</span>
        <span class="small muted" style="font-weight:500;line-height:1.35">${s.per}</span></div>
      <div style="width:130px;display:flex;flex-direction:column;align-items:flex-end;gap:3px">
        <span class="num" style="font-size:26px;color:var(--b50);line-height:1">${fmt(s.pts)}${s.pend ? `<span style="color:var(--lantern);font-size:18px;margin-left:6px;text-shadow:0 0 10px rgba(255,210,122,.5)">+${s.pend}</span>` : ''}</span>
        <span class="cap" style="font-size:9px;${over ? 'color:#d9c08f' : ''}">${over ? 'Effective ' + fmt(eff(s.pts)) : 'Full value'}</span></div>
      <div style="flex:1;display:flex;flex-direction:column;gap:7px;position:relative">
        ${i === 2 ? '<span class="cap" style="position:absolute;left:calc(' + cap + '% - 60px);top:-16px;font-size:8.5px;color:#d9c08f;width:120px;text-align:center">Soft cap 2,000</span>' : ''}
        <div style="position:relative;height:8px;border-radius:2px;background:rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.07);overflow:hidden">
          <i style="position:absolute;left:0;top:0;bottom:0;width:${Math.min(pct, cap)}%;background:linear-gradient(90deg,#8c8577,#e4dfd3)"></i>
          ${over ? `<i style="position:absolute;left:${cap}%;top:0;bottom:0;width:${pct - cap}%;background:repeating-linear-gradient(135deg,#d9c08f 0 4px,#8a7650 4px 7px);opacity:.9"></i>` : ''}
          ${pend ? `<i style="position:absolute;left:${pct}%;top:0;bottom:0;width:${Math.max(pend, .8)}%;background:var(--lantern);box-shadow:0 0 8px var(--lantern)"></i>` : ''}
          <span style="position:absolute;left:${cap}%;top:-2px;bottom:-2px;width:2px;background:#d9c08f"></span></div>
        <span class="small" style="color:var(--b200);font-weight:500;line-height:1.35">${s.eff}</span></div>
      <div style="display:flex;gap:8px;flex:none">
        <span class="sq">${svg('minus', 16, s.pend ? T.bone[100] : T.ash[500])}</span>
        <span class="sq ${focus ? 'on' : ''}">${svg('plus', 16, focus ? T.light.lantern : T.bone[100])}</span></div>
    </div>`;
  }).join('');

  const derived = [
    ['Max health', '41.6K', '41.8K', '+200 from Vitality'], ['Max stamina', '200', '', 'cap 300'], ['Level damage', '1,294', '', '10 + level'],
    ['Damage reduction', '7.0%', '7.1%', 'Vitality, cap 30%'], ['Blade damage', '+421.6%', '', ''], ['Crit damage', '+210.8%', '', ''],
    ['Power damage', '+100.0%', '', 'Stellar'], ['Power cooldown', '−10.0%', '', 'cap 25%'], ['Move speed', '+4.0%', '', 'cap 30%'],
    ['Attack speed', '+10.0%', '', 'cap 25%'], ['Star Dust find', '+18.0%', '', 'Fortune'], ['Rare luck', '+0.9%', '', 'cap 50%'],
  ].map(([k, v, n, note]) => `<div style="display:flex;align-items:baseline;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)">
      <span style="flex:1;font-size:13px;font-weight:600;color:var(--b100)">${k}<span class="muted" style="font-weight:500;font-size:11px;margin-left:8px">${note}</span></span>
      <span class="num" style="font-size:16px;color:${n ? 'var(--a400)' : 'var(--b50)'}">${v}</span>${n ? `<span style="color:var(--a400)">→</span><span class="num" style="font-size:16px;color:var(--lantern)">${n}</span>` : ''}</div>`).join('');

  const presets = [['Duelist', true, '700 / 0 / 2,350 / 0 / 500 / 200 / 90'], ['Storm Caller', false, '400 / 0 / 900 / 0 / 2,240 / 200 / 100'], ['Dust Farmer', false, '300 / 0 / 1,200 / 0 / 300 / 200 / 1,840']]
    .map(([n, on, d]) => `<div style="display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:4px;border:1px solid ${on ? 'rgba(255,210,122,.5)' : 'var(--line2)'};background:${on ? 'rgba(255,210,122,.07)' : 'rgba(255,255,255,.02)'}">
      ${svg('preset', 18, on ? T.light.lantern : T.bone[200])}<div style="flex:1;display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:14px">${n}</span><span class="num" style="font-size:11px;color:var(--a400)">${d}</span></div>${on ? svg('check', 16, T.light.lantern) : ''}</div>`).join('');

  const content = `<div style="display:flex;gap:28px;height:100%">
    <div class="panel" style="width:360px;padding:26px;display:flex;flex-direction:column;gap:22px">
      <div style="display:flex;flex-direction:column;gap:6px"><span class="cap">Points available</span>
        <div style="display:flex;align-items:baseline;gap:14px"><span class="num" style="font-size:64px;line-height:1;color:var(--lantern);text-shadow:0 0 24px rgba(255,210,122,.45)">12</span><span class="num" style="font-size:18px;color:var(--a400)">−10 pending</span></div>
        <span class="small muted" style="font-weight:500">Lv 1,284 · 3 points per level · 3,852 earned</span></div>
      <div style="display:flex;flex-direction:column;gap:10px"><span class="cap">Quick spend</span><div class="seg"><span>+1</span><span class="on">+10</span><span>+100</span><span>Type…</span></div></div>
      <div style="display:flex;flex-direction:column;gap:10px"><span class="cap">Presets</span>${presets}
        <div style="display:flex;align-items:center;gap:10px;padding:10px 14px;border:1px dashed var(--line2);border-radius:4px;color:var(--a400);font-size:12px;font-weight:600">${svg('lock', 15, T.ash[400])}4th slot · Star Shop · ${stardust('250K', { s: 13, fs: 13 })}</div>
        <span class="small muted" style="font-weight:500">Swap presets at any campfire or in Kindle.</span></div>
      <div style="flex:1"></div>
      <div style="display:flex;gap:10px"><span class="btn" style="flex:1">${svg('sparkle', 15, T.bone[100])}Recommended</span><span class="btn" style="flex:1">${svg('reset', 15, T.bone[100])}Reset</span></div>
      <span class="small muted" style="font-weight:500;margin-top:-10px">Reset uses a Stat Reset Scroll (you have 1).</span>
    </div>
    <div class="panel" style="flex:1;padding:18px 18px;display:flex;flex-direction:column;gap:6px">${rows}</div>
    <div class="panel" style="width:430px;padding:26px;display:flex;flex-direction:column;gap:6px">
      <div class="sect" style="margin-bottom:8px">Derived</div>${derived}
      <div style="flex:1"></div>
      <div style="display:flex;gap:10px;margin-top:16px"><span class="btn ghost" style="flex:1">Cancel</span><span class="btn primary" style="flex:2">Confirm 10 points</span></div>
    </div></div>`;
  return { name: 'Menu_Stats', w: 1920, h: 1080, html: menuFrame('stats', { subtitle: 'No cap · soft cap after 2,000 points in a stat', content,
    hints: [[kc('LMB'), 'Add'], [kc('RMB'), 'Remove'], [kc('Shift') + kc('LMB', ''), 'Add ×100'], [kc('Enter'), 'Confirm'], [kc('R'), 'Recommended']] }) };
}

// ------------------------------------------------------------------ SKILL TREE
const BR = [
  { name: 'Iaido', sub: 'The draw', nodes: [['p', 'Sheathed Focus', 10, 10], ['s', 'Quickdraw', 5, 5, 'sk_quickdraw', '1'], ['p', 'Clean Cut', 10, 10], ['s', 'Moonlit Arc', 5, 5, 'sk_moonarc', '3'], ['c', 'Single Stroke', 1, 1]] },
  { name: 'Flowing Water', sub: 'Counters', nodes: [['p', 'Still Water', 10, 10], ['s', 'Riposte', 5, 5, 'sk_riposte', '2'], ['p', 'Reed in the Wind', 10, 10], ['s', 'Whirlpool Guard', 5, 5, 'pw_aegis'], ['c', 'Mirror Blade', 1, 1]] },
  { name: 'Thousand Cuts', sub: 'Combos', nodes: [['p', 'Fluid Chain', 10, 10], ['s', 'Flurry', 5, 5, 'sk_flurry'], ['p', 'Blade Rhythm', 10, 10], ['s', 'Cross Storm', 5, 5, 'sk_quickdraw'], ['c', 'Endless Steel', 1, 1]] },
];
function node(type, name, max, rank, icon, key, o = {}) {
  const done = rank >= max, part = rank > 0 && !done, avail = o.avail;
  const col = done ? T.light.lantern : part ? T.bone[100] : avail ? T.bone[200] : T.ash[500];
  const bd = done ? 'rgba(255,210,122,.75)' : part ? 'rgba(228,223,211,.55)' : avail ? 'rgba(228,223,211,.35)' : 'rgba(228,223,211,.14)';
  const bg = done ? 'radial-gradient(circle at 50% 35%,rgba(255,210,122,.22),rgba(20,18,14,.95))' : 'radial-gradient(circle at 50% 35%,#2a2c31,#0d0e10)';
  const glow = done ? 'box-shadow:0 0 18px rgba(255,210,122,.25)' : '';
  const sel = o.sel ? 'outline:2px solid var(--lantern);outline-offset:4px;' : '';
  const s = type === 'c' ? 52 : type === 's' ? 58 : 50;
  const shape = type === 'p' ? 'border-radius:50%' : type === 's' ? 'border-radius:10px' : 'border-radius:6px;transform:rotate(45deg)';
  const ic = type === 'p' ? svg('passive', 22, col) : type === 'c' ? svg('celestial', 26, col) : svg(icon || 'sk_quickdraw', 30, col);
  return `<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:170px">
    <div style="position:relative;width:${s}px;height:${s}px;${shape};background:${bg};border:1.5px solid ${bd};${glow};${sel}display:flex;align-items:center;justify-content:center">
      <span style="display:flex;${type === 'c' ? 'transform:rotate(-45deg)' : ''}">${ic}</span>
      ${key ? `<span style="position:absolute;right:-10px;top:-10px;${type === 'c' ? 'transform:rotate(-45deg)' : ''}">${kc(key, 's')}</span>` : ''}</div>
    <div style="display:flex;flex-direction:column;align-items:center;gap:2px"><span style="font-size:12.5px;font-weight:700;color:${done || part ? 'var(--b50)' : 'var(--a400)'};text-align:center">${name}</span>
      <span class="num" style="font-size:11.5px;color:${done ? 'var(--lantern)' : 'var(--a400)'}">${rank} / ${max}</span></div></div>`;
}
function skillTreeMenu() {
  const cols = BR.map((b, bi) => {
    const nodes = b.nodes.map((n, i) => node(n[0], n[1], n[2], n[3], n[4], n[5], {})).join(`<div style="width:2px;height:12px;background:linear-gradient(180deg,rgba(255,210,122,.6),rgba(255,210,122,.25))"></div>`);
    return `<div style="display:flex;flex-direction:column;align-items:center;gap:6px;width:200px">
      <div style="display:flex;flex-direction:column;align-items:center;gap:3px;margin-bottom:12px"><span class="d" style="font-size:17px;letter-spacing:.22em">${b.name}</span><span class="cap" style="font-size:9.5px">${b.sub}</span></div>
      ${nodes}</div>`;
  }).join('<div class="vrule" style="height:100%"></div>');

  const evo = `<div style="width:340px;display:flex;flex-direction:column;gap:14px">
    <div style="display:flex;flex-direction:column;align-items:flex-start;gap:3px"><span class="d" style="font-size:17px;letter-spacing:.22em">Evolution</span><span class="cap" style="font-size:9.5px">Lv 250 · choose one · 4th branch</span></div>
    <div style="padding:16px;border-radius:5px;border:1px solid rgba(255,210,122,.6);background:linear-gradient(180deg,rgba(255,210,122,.1),rgba(255,210,122,.02));display:flex;flex-direction:column;gap:10px">
      <div class="row" style="gap:10px">${svg('check', 16, T.light.lantern)}<span class="d" style="font-size:16px;color:var(--lantern)">Sword Saint</span><span style="flex:1"></span><span class="cap" style="font-size:9px;color:#d9c08f">Chosen</span></div>
      <span class="small" style="font-weight:500;color:var(--b200);line-height:1.45">Parry window +0.06 s more.</span>
      <div class="row" style="gap:14px;margin-top:4px">${node('s', "Heaven's Edge", 5, 5, 'sk_heavensedge', '4')}<span class="small muted" style="font-weight:500;line-height:1.45;width:130px">One slash that cuts every projectile and summon in a 40-stud line.</span></div></div>
    <div style="padding:14px 16px;border-radius:5px;border:1px solid var(--line);background:rgba(255,255,255,.015);display:flex;flex-direction:column;gap:6px;opacity:.6">
      <div class="row" style="gap:10px"><span class="d" style="font-size:15px;color:var(--b200)">Blade Dancer</span><span style="flex:1"></span><span class="cap" style="font-size:9px">Not chosen</span></div>
      <span class="small muted" style="font-weight:500;line-height:1.45">Hits while moving deal +15%. New skill: Petal Storm.</span></div>
    <div style="padding:14px 16px;border-radius:5px;border:1px dashed rgba(255,241,193,.3);display:flex;align-items:center;gap:12px">
      ${svg('lock', 18, T.ash[400])}<div style="display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:14px;color:var(--b200)">Starborn Art · Severing Star</span><span class="cap" style="font-size:9px">Unlocks at Lv 2,500</span></div></div>
  </div>`;

  const detail = `<div class="panel" style="width:400px;padding:24px;display:flex;flex-direction:column;gap:14px">
    <span class="cap">Selected · The Starpath</span>
    <div class="row" style="gap:16px"><div style="width:58px;height:58px;border-radius:50%;border:1.5px solid rgba(255,241,193,.7);background:radial-gradient(circle,rgba(255,241,193,.18),#0d0e10 70%);display:flex;align-items:center;justify-content:center;box-shadow:0 0 22px rgba(255,241,193,.25)">${svg('sparkle', 28, '#fff1c1')}</div>
      <div style="display:flex;flex-direction:column;gap:4px"><span class="d" style="font-size:22px">Star of Might</span><span class="cap" style="font-size:9.5px;color:#d9c08f">Endless · no cap</span></div></div>
    <span style="font-size:14px;line-height:1.55;color:var(--b100);font-weight:500">Every rank adds <b style="color:var(--lantern)">+0.1% all damage</b>. Each rank costs 1 point, plus 1 more for every 100 ranks.</span>
    <div style="display:flex;flex-direction:column;gap:8px;font-size:13px;font-weight:600">
      <div style="display:flex;justify-content:space-between"><span class="muted">Rank</span><span class="num" style="font-size:15px"><span style="color:var(--b100)">412</span> <span class="muted">→</span> <span style="color:var(--lantern)">413</span></span></div>
      <div style="display:flex;justify-content:space-between"><span class="muted">All damage</span><span class="num" style="font-size:15px"><span style="color:var(--b100)">+41.2%</span> <span class="muted">→</span> <span style="color:var(--lantern)">+41.3%</span></span></div>
      <div style="display:flex;justify-content:space-between"><span class="muted">Cost per rank</span><span class="num" style="font-size:15px;color:var(--b100)">5 pts</span></div></div>
    <div class="rule"></div>
    <div style="display:flex;flex-direction:column;gap:8px">
      <span class="cap" style="font-size:9.5px">Node states</span>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:12px;font-weight:600">
        <span class="row" style="gap:8px"><span style="width:14px;height:14px;border-radius:50%;border:1.5px solid rgba(255,210,122,.8);background:rgba(255,210,122,.25)"></span><span style="color:var(--b200)">Maxed</span></span>
        <span class="row" style="gap:8px"><span style="width:14px;height:14px;border-radius:50%;border:1.5px solid rgba(228,223,211,.6)"></span><span style="color:var(--b200)">Learning</span></span>
        <span class="row" style="gap:8px"><span style="width:14px;height:14px;border-radius:50%;border:1.5px dashed rgba(228,223,211,.4)"></span><span style="color:var(--b200)">Next in order</span></span>
        <span class="row" style="gap:8px"><span style="width:14px;height:14px;border-radius:50%;border:1.5px solid rgba(228,223,211,.14)"></span><span class="muted">Locked</span></span></div>
      <span class="row" style="gap:8px;font-size:12px;font-weight:600">${svg('info', 14, T.ash[400])}<span class="muted">Branches are taken in order, top to bottom.</span></span></div>
    <div style="flex:1"></div>
    <div style="display:flex;gap:10px"><span class="btn ghost" style="flex:1">Learn ×10</span><span class="btn primary" style="flex:1.4">Learn · 5 pts</span></div>
  </div>`;

  const starpath = [['Might', '+0.1% all damage', 412, 'None'], ['Stone', '+0.1% damage reduction', 88, '15%'], ['Life', '+0.2% max health', 210, 'None'], ['Swiftness', '+0.02% move speed', 60, '5%'], ['Focus', '+0.02% cooldown reduction', 120, '10%'], ['Fortune', '+0.1% Star Dust & materials', 150, 'None'], ['Mastery', '+0.1% Mastery gain', 90, 'None']]
    .map(([n, e, r, cap], i) => `<div style="flex:1;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:5px;border:1px solid ${i === 0 ? 'rgba(255,210,122,.8)' : 'var(--line)'};background:${i === 0 ? 'rgba(255,210,122,.08)' : 'rgba(255,255,255,.02)'};${i === 0 ? 'box-shadow:0 0 18px rgba(255,210,122,.15)' : ''}">
      <span style="display:flex;filter:drop-shadow(0 0 6px rgba(255,241,193,.6))">${svg('sparkle', 22, '#fff1c1')}</span>
      <div style="display:flex;flex-direction:column;gap:2px"><span class="d" style="font-size:13px">Star of ${n}</span><span style="font-size:10.5px;color:var(--a400);font-weight:600">${e}</span>
        <span class="num" style="font-size:12px;color:var(--b100)">Rank ${r} <span style="color:var(--a400)">· cap ${cap} · next ${Math.floor(r / 100) + 1} pt</span></span></div></div>`).join('');

  const content = `<div style="display:flex;flex-direction:column;gap:18px;height:100%">
    <div style="display:flex;gap:28px;flex:1">
      <div class="panel" style="flex:1;padding:24px 28px;display:flex;gap:22px;justify-content:center">${cols}<div class="vrule" style="height:100%"></div>${evo}</div>
      ${detail}</div>
    <div class="panel" style="padding:14px 18px;display:flex;flex-direction:column;gap:10px">
      <div class="row" style="gap:12px"><span class="d" style="font-size:14px;letter-spacing:.22em">The Starpath</span><span class="cap" style="font-size:9.5px">Endless ranks once the tree is full · cost +1 point every 100 ranks</span></div>
      <div style="display:flex;gap:10px">${starpath}</div></div></div>`;
  const right = `<div style="display:flex;align-items:center;gap:26px"><div style="text-align:right"><div class="cap" style="font-size:9.5px">Class passive · Perfect Form</div><div style="font-size:12.5px;font-weight:600;color:var(--b200);margin-top:4px">Parry window +0.04 s · perfect parries restore 10 stamina</div></div>
    <div class="vrule" style="height:40px"></div><div style="display:flex;flex-direction:column;align-items:flex-end"><span class="num" style="font-size:30px;color:var(--lantern);line-height:1;text-shadow:0 0 18px rgba(255,210,122,.4)">13</span><span class="cap" style="font-size:9px">Skill points · tree full</span></div></div>`;
  return { name: 'Menu_SkillTree', w: 1920, h: 1080, html: menuFrame('skills', { title: 'Swordmaster', subtitle: 'Duelist · parries · combos', headerRight: right, content,
    hints: [[kc('LMB'), 'Learn'], [kc('Shift') + kc('LMB'), 'Learn ×10'], [kc('1') + kc('2') + kc('3') + kc('4'), 'Assign skill to hotbar'], [kc('Tab'), 'Tree / Starpath']] }) };
}

// ------------------------------------------------------------------ STAR SHOP
function shopCard(o) {
  const r = T.rarity[o.rarity] || T.rarity.Common;
  return `<div style="position:relative;display:flex;flex-direction:column;gap:12px;padding:16px;border-radius:6px;border:1px solid ${o.sel ? 'rgba(255,210,122,.7)' : 'var(--line2)'};background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.01));${o.sel ? 'box-shadow:0 0 0 1px rgba(255,210,122,.25),0 0 30px rgba(255,210,122,.1)' : ''};${o.dim ? 'opacity:.45' : ''}">
    <div class="row" style="justify-content:space-between"><span class="cap" style="font-size:9px">${o.shelf}</span><span class="cap" style="font-size:9px;color:${r.t}">${o.rarity}</span></div>
    <div style="flex:1;min-height:150px;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle,${r.c}26,transparent 65%)"><img src="${img(o.img)}" style="height:150px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.6))"></div>
    <div style="display:flex;flex-direction:column;gap:3px"><span class="d" style="font-size:15px;color:${r.t}">${o.name}</span><span class="small muted" style="font-weight:500;line-height:1.35;height:32px">${o.desc}</span></div>
    <div class="row" style="justify-content:space-between">${stardust(o.price, { s: 15, fs: 17 })}<span class="cap" style="font-size:9px">${o.note || '1 per day'}</span></div></div>`;
}
function starShopMenu() {
  const tabs = [['Today', 'Rare shelf & the Fallen Shelf', true], ['Consumables', 'Always in stock'], ['Services', 'Resets, slots, name colour'], ['Star Dust', 'Robux packs · first purchase +50%']]
    .map(([n, d, on]) => `<div style="padding:14px 16px;border-radius:4px;border-left:2px solid ${on ? 'var(--lantern)' : 'transparent'};background:${on ? 'linear-gradient(90deg,rgba(255,210,122,.12),transparent)' : 'none'}">
      <div class="d" style="font-size:16px;color:${on ? 'var(--b50)' : 'var(--b200)'}">${n}</div><div class="small muted" style="font-weight:500;margin-top:3px">${d}</div></div>`).join('');
  const cards = [
    { shelf: 'Legendary weapon', rarity: 'Legendary', img: 'Weapons/Swords/Hoarfrost_Sabre', name: 'Hoarfrost Sabre', desc: 'Every 5th hit freezes the ground under the target.', price: '750K', sel: true },
    { shelf: 'Legendary armor', rarity: 'Legendary', img: 'Wearables/Chest/Coat_of_the_Long_Night', name: 'Coat of the Long Night', desc: '+8% damage at night.', price: '750K' },
    { shelf: 'Mythic', rarity: 'Mythic', img: 'Wearables/Feet/Gravity_Boots', name: 'Gravity Boots', desc: 'Double jump.', price: '3.5M' },
    { shelf: 'Starstone', rarity: 'Epic', img: 'Items/Starstones/Sapphire_Flawless', name: 'Flawless Sapphire', desc: 'Socket: cooldown reduction.', price: '400K' },
    { shelf: 'Starshards', rarity: 'Rare', img: 'Items/Currency_Special/Starshard_Bundle', name: 'Starshard ×3', desc: 'Protects enhancements, locks a substat.', price: '600K' },
    { shelf: 'Fallen Star Fragment', rarity: 'Mythic', img: 'Items/Currency_Special/Fallen_Star_Fragment', name: 'Fallen Star Fragment', desc: 'Not in stock today. Appears about once a week.', price: '5M', dim: true, note: 'Not today' },
  ].map(shopCard).join('');
  const fallen = `<div class="panel" style="width:420px;padding:0;overflow:hidden;display:flex;flex-direction:column">
    <div style="position:relative;height:300px;background:radial-gradient(ellipse at 50% 55%,rgba(255,179,71,.16),transparent 60%),linear-gradient(180deg,#0b0c10,#121318);display:flex;align-items:center;justify-content:center">
      <img src="file://${C.ASSETS}UI/Kit/Constellations/Galileo.png" style="height:270px;object-fit:contain">
      <div style="position:absolute;left:20px;top:18px" class="cap">The Fallen Shelf · today</div>
      <div style="position:absolute;right:18px;top:14px">${gradeGlyph('Historical', 30)}</div></div>
    <div style="padding:22px;display:flex;flex-direction:column;gap:12px;flex:1">
      <div style="display:flex;flex-direction:column;gap:4px"><span class="d" style="font-size:28px;color:#ffd9a0;text-shadow:0 0 18px rgba(255,179,71,.4)">Galileo</span><span class="cap" style="color:#cd9a5a">The Stargazer · Historical</span></div>
      <span style="font-size:13px;line-height:1.55;font-weight:500;color:var(--b200)">The same star in every server today. Buying it skips the mission; the mission's own items can still only be earned by doing it.</span>
      <div class="rule"></div>
      <div style="display:flex;justify-content:space-between;font-size:12.5px;font-weight:600"><span class="muted">Requires</span><span style="color:var(--b100)">Lv 50 · not already owned</span></div>
      <div style="display:flex;justify-content:space-between;font-size:12.5px;font-weight:600"><span class="muted">Restocks in</span><span class="num" style="color:var(--b100);font-size:14px">06:12:40</span></div>
      <div style="flex:1"></div>
      <span class="btn primary">Buy · ${stardust('2.5M', { s: 14, fs: 15 }).replace(/color:var\(--b50\)/, 'color:#1d1407')}</span>
    </div></div>`;
  const content = `<div style="display:flex;gap:28px;height:100%">
    <div style="width:280px;display:flex;flex-direction:column;gap:6px">${tabs}
      <div style="flex:1"></div>
      <div class="panel" style="padding:18px;display:flex;flex-direction:column;gap:10px">
        <img src="${img('Items/Currency_Special/Star_Dust')}" style="width:80px;align-self:center">
        <span style="font-size:12px;line-height:1.5;font-weight:500;color:var(--b200)">Every Star Shop item is a fixed, known item. Nothing here is random, so no odds are needed.</span></div></div>
    <div style="flex:1;display:flex;flex-direction:column;gap:14px">
      <div class="row" style="justify-content:space-between"><span class="sect" style="flex:1">Rare shelf · rotates every real day</span><span class="cap" style="margin-left:16px">Same stock in every server</span></div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:16px;flex:1">${cards}</div></div>
    ${fallen}</div>`;
  const right = `<div style="display:flex;align-items:center;gap:12px">${svg('shop', 30, T.light.lantern)}<div><div class="d" style="font-size:14px">The Collector</div><div class="cap" style="font-size:9px;color:#d9c08f">Next to the Lantern · Kindle</div></div></div>`;
  return { name: 'Menu_StarShop', w: 1920, h: 1080, html: menuFrame('shop', { subtitle: 'Spend Star Dust · buy only in Kindle', headerRight: right, content,
    hints: [[kc('LMB'), 'Select'], [kc('Enter'), 'Buy'], [kc('W') + kc('S'), 'Shelves'], [kc('Alt'), 'Compare with equipped']] }) };
}

module.exports = { statsMenu, skillTreeMenu, starShopMenu };
