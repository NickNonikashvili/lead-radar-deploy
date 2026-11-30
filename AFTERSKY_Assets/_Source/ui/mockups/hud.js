// HUD building blocks shared by the PC / gamepad / mobile HUD mockups.
const C = require('./components');
const { T, svg, kc, gp, tch, hotSlot, bar, postureBar, gradeGlyph, stardust, hint, hintPanel, plus } = C;

const MENUS = [
  { id: 'inventory', label: 'Inventory', short: 'Bag', key: 'I' },
  { id: 'stats', label: 'Stats', short: 'Stats', key: 'P', badge: '12' },
  { id: 'skills', label: 'Skill Tree', short: 'Skills', key: 'K', badge: '13' },
  { id: 'constellations', label: 'Constellations', short: 'Sky', key: 'N' },
  { id: 'titles', label: 'Titles', short: 'Titles', key: 'Y' },
  { id: 'journal', label: 'Journal', short: 'Journal', key: 'J', dot: true },
  { id: 'shop', label: 'Star Shop', short: 'Shop', key: 'B' },
  { id: 'forge', label: 'Forge', short: 'Forge', key: 'U' },
  { id: 'settings', label: 'Settings', short: 'Settings', key: 'O' },
];

function levelBadge(level, xp, s = 64) {
  return `<div style="position:relative;width:${s}px;height:${s}px;flex:none">
    <div style="position:absolute;inset:0;border-radius:50%;background:conic-gradient(${T.light.lantern} ${xp * 360}deg, rgba(255,255,255,.1) 0);-webkit-mask:radial-gradient(circle, transparent ${s / 2 - 4}px, #000 ${s / 2 - 3}px);filter:drop-shadow(0 0 4px rgba(255,210,122,.6))"></div>
    <div style="position:absolute;inset:6px;border-radius:50%;background:radial-gradient(circle at 50% 30%,#2a2c31,#0d0e10);border:1px solid rgba(255,255,255,.12);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:0">
      <span class="cap" style="font-size:8.5px;letter-spacing:.22em;color:var(--a300);margin-top:2px">LV</span>
      <span class="num" style="font-size:${s * 0.27}px;color:var(--b50);line-height:1">${level}</span>
    </div></div>`;
}

function buff(icon, timer, col = T.bone[100], o = {}) {
  return `<div style="display:flex;flex-direction:column;align-items:center;gap:3px">
    <div style="position:relative;width:30px;height:30px;border-radius:4px;background:rgba(10,11,13,.7);border:1px solid ${o.debuff ? 'rgba(224,100,74,.6)' : 'var(--line2)'};display:flex;align-items:center;justify-content:center">
      ${svg(icon, 18, col)}${o.stack ? `<span class="num" style="position:absolute;right:2px;bottom:0;font-size:10px;color:#fff">${o.stack}</span>` : ''}</div>
    <span class="num" style="font-size:10.5px;color:var(--a300)">${timer}</span></div>`;
}

function playerPlate(o) {
  const W = o.barW || 420;
  return `<div style="position:absolute;left:36px;top:30px;display:flex;flex-direction:column;gap:14px">
    <div style="display:flex;gap:14px;align-items:center">
      ${levelBadge(o.level, o.xp)}
      <div style="display:flex;flex-direction:column;gap:6px;width:${W}px">
        <div style="display:flex;align-items:baseline;gap:10px"><span class="d" style="font-size:22px;letter-spacing:.14em">${o.name}</span><span class="cap" style="font-size:10px;color:#d9c08f;letter-spacing:.22em">${o.title}</span>
          <span style="flex:1"></span><span class="num" style="font-size:14px;color:var(--b50)">${o.hp} <span style="color:var(--a400)">/ ${o.hpMax}</span></span></div>
        ${bar(o.hpPct, T.bar.health, { w: W, h: 14, chip: o.chip || 0, ticks: [25, 50, 75] })}
        <div style="display:flex;align-items:center;gap:10px">${bar(o.stPct, T.bar.stamina, { w: W * 0.72, h: 5 })}<span class="cap" style="font-size:9px;letter-spacing:.2em;color:var(--a400)">Stamina</span></div>
      </div>
    </div>
    <div style="display:flex;gap:8px;margin-left:78px">${o.buffs || ''}</div>
    <div style="display:flex;flex-direction:column;gap:5px;margin-left:2px;margin-top:4px">
      <div style="display:flex;align-items:center;gap:10px"><span class="d" style="font-size:13px;letter-spacing:.24em;color:var(--b100)">${o.zone}</span>${o.pill || ''}</div>
      <div class="cap" style="font-size:10px;color:var(--a400);letter-spacing:.2em">${o.zoneSub}</div>
    </div></div>`;
}

const pill = {
  pvpOn: `<span class="tag" style="height:20px;border-color:rgba(224,100,74,.55);color:#f2a08f;background:rgba(80,20,12,.35)">${svg('hostile', 12, '#f2a08f')} PvP on</span>`,
  haven: `<span class="tag" style="height:20px;border-color:rgba(255,210,122,.45);color:#ffd27a;background:rgba(60,44,10,.3)">${svg('haven', 12, '#ffd27a')} Haven</span>`,
};

function menuBar(o) {
  const mode = o.mode || 'kbm';
  const sz = mode === 'touch' ? 54 : 44;
  const btns = MENUS.map((m, i) => {
    const hov = o.hover === m.id;
    const keyEl = mode === 'kbm' ? `<div style="position:absolute;left:50%;bottom:-10px;transform:translateX(-50%)">${kc(m.key, 's')}</div>` : '';
    const badge = m.badge ? `<span class="num" style="position:absolute;right:-5px;top:-6px;min-width:17px;height:17px;padding:0 4px;border-radius:9px;background:var(--lantern);color:#1d1407;font-size:10.5px;display:flex;align-items:center;justify-content:center;font-weight:600">${m.badge}</span>` : '';
    const dot = m.dot ? `<span style="position:absolute;right:5px;top:5px;width:7px;height:7px;border-radius:50%;background:var(--lantern);box-shadow:0 0 8px var(--lantern)"></span>` : '';
    const tip = hov ? `<div style="position:absolute;top:${sz + 18}px;left:50%;transform:translateX(-50%);white-space:nowrap;padding:5px 10px;border-radius:3px;background:rgba(8,9,11,.92);border:1px solid var(--line2);font-family:var(--fd);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--b50)">${m.label}</div>` : '';
    const label = mode === 'touch' ? `<span class="cap" style="position:absolute;top:${sz + 6}px;left:50%;transform:translateX(-50%);font-size:8.5px;letter-spacing:.12em;white-space:nowrap;color:var(--a300)">${m.short}</span>` : '';
    return `<div style="position:relative;width:${sz}px;height:${sz}px;border-radius:6px;display:flex;align-items:center;justify-content:center;
      background:${hov ? 'linear-gradient(180deg,rgba(255,210,122,.16),rgba(255,210,122,.04))' : 'rgba(10,11,13,.6)'};border:1px solid ${hov ? 'rgba(255,210,122,.6)' : 'var(--line2)'};${hov ? 'box-shadow:0 0 18px rgba(255,210,122,.25)' : ''}">
      ${svg(m.id, sz * 0.5, hov ? T.light.lantern : T.bone[100])}${keyEl}${badge}${dot}${tip}${label}</div>`;
  }).join('');
  const lead = mode === 'pad' ? `<div style="display:flex;align-items:center;gap:8px;margin-right:6px">${gp('SEL')}<span class="cap" style="color:var(--b100)">Menu</span></div>` : '';
  return `<div style="display:flex;align-items:center;gap:${mode === 'touch' ? 12 : 8}px">${lead}${btns}</div>`;
}

function currency(o) {
  return `<div style="display:flex;align-items:center;gap:18px;justify-content:flex-end">
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1px">${stardust(o.carried, { s: 20, fs: 20 })}<span class="cap" style="font-size:9px;letter-spacing:.2em">Carried</span></div>
    <div class="vrule" style="height:34px"></div>
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1px"><span style="display:inline-flex;align-items:center;gap:6px">${svg('haven', 15, T.light.lantern)}<span class="num" style="font-size:16px;color:var(--b100)">${o.banked}</span></span><span class="cap" style="font-size:9px;letter-spacing:.2em">Banked</span></div>
  </div>`;
}

function targetFrame(o) {
  return `<div style="position:absolute;left:50%;top:34px;transform:translateX(-50%);width:600px;display:flex;flex-direction:column;align-items:center;gap:6px">
    <div style="display:flex;align-items:baseline;gap:12px">
      <span class="cap" style="color:var(--a300);font-size:10px">${o.lvl}</span>
      <span class="d" style="font-size:19px;letter-spacing:.2em;color:var(--b50)">${o.name}</span>
      ${o.tag ? `<span class="tag" style="height:18px;font-size:9px;border-color:rgba(156,199,255,.45);color:#bcd8ff">${o.tag}</span>` : ''}
    </div>
    ${bar(o.hp, T.bar.health, { w: 600, h: 10, chip: o.chip || 0 })}
    <div style="display:flex;align-items:center;gap:10px">${svg(o.exposed ? 'exposed' : 'posture', 13, o.exposed ? '#fff1c1' : '#ffb347')}${postureBar(o.posture, 380, 6, o.exposed)}<span class="cap" style="font-size:9px;letter-spacing:.2em;color:${o.exposed ? '#fff1c1' : 'var(--a300)'};min-width:56px">${o.exposed ? 'Exposed' : 'Posture'}</span></div>
  </div>`;
}

// bottom-centre: posture, health, stamina, hotbar, xp
function hotbarCluster(o) {
  const g = T.grade[o.grade];
  const tint = o.grade === 'Unknown' ? '#ffffff' : g.c;
  const k = (key) => o.mode === 'pad' ? key : kc(key, 's');
  const skills = o.skills.map(s => hotSlot({ icon: s.icon, key: o.mode === 'touch' ? '' : k(s.key), cd: s.cd, cdText: s.cdText })).join('');
  const powers = o.powers.map(p => hotSlot({ icon: p.locked ? 'pw_locked' : p.icon, key: o.mode === 'touch' ? '' : k(p.key), cd: p.cd, cdText: p.cdText, tint: p.locked ? null : tint, color: tint, locked: p.locked })).join('');
  const ult = hotSlot({ icon: o.ult.locked ? 'pw_locked' : o.ult.icon, size: 82, key: o.mode === 'touch' ? '' : k(o.ult.key), tint: o.ult.locked ? null : tint, color: tint, charge: o.ult.locked ? null : o.ult.charge, locked: o.ult.locked, round: true, ready: o.ult.ready });
  const flask = hotSlot({ icon: 'flask', size: 52, key: o.mode === 'touch' ? '' : k(o.flaskKey), badge: o.flask, color: '#ffb36b' });
  const W = 760;
  return `<div style="position:absolute;left:50%;bottom:26px;transform:translateX(-50%);width:${W}px;display:flex;flex-direction:column;align-items:center">
    ${o.posture > 0 ? `<div style="display:flex;align-items:center;gap:10px;margin-bottom:16px">${svg(o.exposedSelf ? 'exposed' : 'posture', 13, '#ffb347')}${postureBar(o.posture, 300, 6, o.exposedSelf)}<span class="cap" style="font-size:9px;color:var(--a300);letter-spacing:.22em">Posture</span></div>` : ''}
    <div style="display:flex;justify-content:space-between;width:100%;margin-bottom:8px;align-items:flex-end">
      <span class="cap" style="font-size:9.5px;letter-spacing:.24em;color:var(--a300)">${o.className}</span>
      <span style="display:flex;align-items:center;gap:8px">${gradeGlyph(o.grade, 20)}<span class="d" style="font-size:13px;letter-spacing:.2em;color:${tint};text-shadow:0 0 12px ${tint}66">${o.constellation}</span><span class="cap" style="font-size:9px;color:var(--a300)">${g.label} · Mastery ${o.mastery}</span></span>
    </div>
    <div style="display:flex;align-items:center;gap:8px">
      ${flask}<div style="width:14px"></div>${skills}<div style="width:12px"></div>${ult}<div style="width:12px"></div>${powers}
    </div>
    <div style="width:100%;margin-top:18px;display:flex;align-items:center;gap:10px">
      <span class="num" style="font-size:11px;color:var(--a300)">XP</span>
      ${bar(o.xpPct, T.bar.xp, { w: W - 150, h: 3, style: 'border:none;background:rgba(255,255,255,.08)' })}
      <span class="num" style="font-size:11px;color:var(--b200);white-space:nowrap">${o.xpText}</span>
    </div>
  </div>`;
}

function lootFeed(items, o = {}) {
  return `<div style="position:absolute;left:36px;bottom:${o.bottom || 150}px;display:flex;flex-direction:column;gap:6px">${items.map((it, i) => `
    <div style="display:flex;align-items:center;gap:10px;opacity:${1 - i * 0.16};font-size:13px;font-weight:600">
      <span style="width:3px;height:22px;background:${it.c || 'var(--line3)'};box-shadow:0 0 8px ${it.c || 'transparent'}"></span>
      ${it.icon || ''}<span style="color:${it.c || 'var(--b100)'}">${it.t}</span>${it.s ? `<span style="color:var(--a400);font-weight:500">${it.s}</span>` : ''}</div>`).join('')}</div>`;
}

function dmg(x, y, text, o = {}) {
  const col = o.crit ? '#fff1c1' : o.col || '#e4dfd3';
  return `<div class="num" style="position:absolute;left:${x}px;top:${y}px;transform:translate(-50%,-50%) rotate(${o.rot || 0}deg);font-size:${o.size || 22}px;color:${col};font-weight:600;
    text-shadow:0 2px 0 rgba(0,0,0,.75),0 0 ${o.crit ? 18 : 6}px ${o.crit ? 'rgba(255,212,71,.8)' : 'rgba(0,0,0,.6)'};letter-spacing:.02em;opacity:${o.op || 1}">${text}${o.crit ? '<div class="cap" style="font-size:9px;letter-spacing:.3em;color:#ffd447;text-align:center;margin-top:-2px">Critical</div>' : ''}</div>`;
}

function nameplate(x, y, name, lvl, hp, post, o = {}) {
  return `<div style="position:absolute;left:${x}px;top:${y}px;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center;gap:3px;opacity:${o.op || 1}">
    <div style="display:flex;gap:6px;align-items:baseline"><span class="num" style="font-size:10px;color:var(--a300)">${lvl}</span><span class="d" style="font-size:11.5px;letter-spacing:.16em;color:var(--b100)">${name}</span></div>
    ${bar(hp, T.bar.health, { w: 110, h: 5 })}${postureBar(post, 110, 3)}</div>`;
}

function reticle(x, y, s = 150) {
  const c = 'rgba(255,241,193,.85)';
  const L = (r) => `<div style="position:absolute;width:16px;height:16px;border-color:${c};border-style:solid;${r}"></div>`;
  return `<div style="position:absolute;left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s * 1.25}px;filter:drop-shadow(0 0 4px rgba(255,212,71,.6))">
    ${L('left:0;top:0;border-width:2px 0 0 2px')}${L('right:0;top:0;border-width:2px 2px 0 0')}${L('left:0;bottom:0;border-width:0 0 2px 2px')}${L('right:0;bottom:0;border-width:0 2px 2px 0')}</div>`;
}

function worldPrompt(x, y, glyph, verb, target, o = {}) {
  return `<div style="position:absolute;left:${x}px;top:${y}px;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center;gap:6px">
    <div style="display:flex;align-items:center;gap:10px;padding:7px 14px 7px 8px;border-radius:5px;background:rgba(8,9,11,.78);border:1px solid rgba(255,210,122,.35);box-shadow:0 0 22px rgba(255,210,122,.15)">
      ${glyph}<div style="display:flex;flex-direction:column;gap:1px"><span class="d" style="font-size:14px;letter-spacing:.16em;color:var(--b50)">${verb}</span><span class="cap" style="font-size:9.5px;color:#d9c08f;letter-spacing:.2em">${target}</span></div></div>
    <div style="width:1px;height:26px;background:linear-gradient(180deg,rgba(255,210,122,.6),transparent)"></div></div>`;
}

function backdrop(file, o = {}) {
  return `<div style="position:absolute;inset:0;background:url('file://${C.RENDERS}${file}') center/cover no-repeat;${o.filter ? 'filter:' + o.filter : ''}"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(0,0,0,.45) 100%)"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(0,0,0,.5),transparent)"></div>
  <div style="position:absolute;left:0;right:0;top:0;height:200px;background:linear-gradient(180deg,rgba(0,0,0,.4),transparent)"></div>`;
}

function ash(n, w, h, seed = 1) {
  let s = seed, out = '';
  const r = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  for (let i = 0; i < n; i++) {
    const x = r() * w, y = r() * h, z = 1 + r() * 2.4, o = 0.15 + r() * 0.45;
    const warm = r() > 0.7;
    out += `<span style="position:absolute;left:${x}px;top:${y}px;width:${z}px;height:${z}px;border-radius:50%;background:${warm ? '#ffb070' : '#d8d4cc'};opacity:${o};filter:blur(${r() * 0.8}px)${warm ? ';box-shadow:0 0 4px #ff9a4a' : ''}"></span>`;
  }
  return `<div style="position:absolute;inset:0;pointer-events:none">${out}</div>`;
}

function journalLine(text, o = {}) {
  return `<div style="position:absolute;left:${o.x || 36}px;top:${o.y || 330}px;display:flex;flex-direction:column;gap:8px;max-width:440px">
    <div style="display:flex;align-items:center;gap:8px">${svg('journal', 15, '#d9c08f')}<span class="cap" style="color:#d9c08f;font-size:9.5px">Journal</span><span class="rule" style="width:80px"></span></div>
    <div class="lore" style="font-size:19px;line-height:1.45;color:var(--b50);text-shadow:0 2px 12px rgba(0,0,0,.8)">"${text}"</div></div>`;
}

module.exports = { MENUS, levelBadge, buff, playerPlate, pill, menuBar, currency, targetFrame, hotbarCluster, lootFeed, dmg, nameplate, reticle, worldPrompt, backdrop, ash, journalLine };
