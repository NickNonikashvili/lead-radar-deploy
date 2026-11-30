// Full-screen menu frame shared by every menu mockup.
const C = require('./components');
const H = require('./hud');
const { baseCSS } = require('../design/tokens');
const { T, svg, kc, gp, stardust } = C;

const TABS = [
  ['inventory', 'Inventory', 'I'], ['stats', 'Stats', 'P'], ['skills', 'Skill Tree', 'K'], ['constellations', 'Constellations', 'N'],
  ['titles', 'Titles', 'Y'], ['journal', 'Journal', 'J'], ['shop', 'Star Shop', 'B'], ['forge', 'Forge', 'U'], ['settings', 'Settings', 'O'],
];

const MENU_CSS = `
.tabs{display:flex;align-items:stretch;gap:2px;height:100%}
.tab{display:flex;align-items:center;gap:8px;padding:0 12px;white-space:nowrap;font-family:var(--fd);font-size:13.5px;letter-spacing:.13em;text-transform:uppercase;color:rgba(228,223,211,.55);position:relative}
.tab.on{color:var(--b50)}
.tab.on::after{content:"";position:absolute;left:12px;right:12px;bottom:-1px;height:2px;background:var(--lantern);box-shadow:0 0 12px var(--lantern),0 0 2px var(--lantern)}
.tab.on .ico{color:var(--lantern)!important;filter:drop-shadow(0 0 6px rgba(255,210,122,.6))}
.sect{font-family:var(--fd);font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:var(--b100);display:flex;align-items:center;gap:12px}
.sect::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line2),transparent)}
.row{display:flex;align-items:center}
.muted{color:var(--a400)}
.small{font-size:12px}
.seg{display:inline-flex;border:1px solid var(--line2);border-radius:4px;overflow:hidden}
.seg span{padding:7px 12px;font-family:var(--fd);font-size:13px;letter-spacing:.08em;color:var(--b200);border-right:1px solid var(--line)}
.seg span:last-child{border-right:none}
.seg span.on{background:rgba(255,210,122,.14);color:var(--lantern)}
.sq{width:30px;height:30px;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--line2);background:rgba(255,255,255,.03)}
.sq.on{border-color:rgba(255,210,122,.7);background:rgba(255,210,122,.12)}
.toggle{width:46px;height:24px;border-radius:12px;background:rgba(255,255,255,.08);border:1px solid var(--line2);position:relative;flex:none}
.toggle::after{content:"";position:absolute;left:3px;top:3px;width:16px;height:16px;border-radius:50%;background:var(--a400)}
.toggle.on{background:rgba(255,210,122,.25);border-color:rgba(255,210,122,.7)}
.toggle.on::after{left:25px;background:var(--lantern);box-shadow:0 0 10px var(--lantern)}
`;

function footerHints(mode, items) {
  return items.map(([g, l]) => `<span style="display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:600;color:var(--b100)">${g}<span>${l}</span></span>`).join('<span style="width:22px"></span>');
}

function menuFrame(active, o) {
  const mode = o.mode || 'kbm';
  const tabs = TABS.map(([id, label, key]) => `<div class="tab ${id === active ? 'on' : ''}">${svg(id, 18, id === active ? T.light.lantern : 'rgba(228,223,211,.55)')}<span>${label}</span>${mode === 'kbm' ? kc(key, 's') : ''}</div>`).join('');
  const prev = mode === 'pad' ? C.gp('L1') : kc('Q');
  const next = mode === 'pad' ? C.gp('R1') : kc('E');
  const t = TABS.find(x => x[0] === active);
  const body = `
  <div style="position:absolute;inset:-40px;background:url('file://${C.RENDERS}kindle_night.png') center/cover;filter:blur(16px) brightness(.36) saturate(.55)"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,rgba(255,210,122,.07),transparent 55%),linear-gradient(180deg,rgba(6,7,8,.55),rgba(6,7,8,.82))"></div>
  <!-- top bar -->
  <div style="position:absolute;left:0;right:0;top:0;height:74px;border-bottom:1px solid var(--line);background:linear-gradient(180deg,rgba(8,9,11,.85),rgba(8,9,11,.55));display:flex;align-items:center;padding:0 40px">
    <div style="display:flex;justify-content:flex-start;align-items:center;gap:12px;height:100%">${prev}<div class="tabs">${tabs}</div>${next}</div>
    <div style="flex:1"></div>
    <div style="display:flex;justify-content:flex-end">${H.currency({ carried: '482.6K', banked: '34.2M' })}</div>
  </div>
  <!-- title -->
  <div style="position:absolute;left:64px;top:104px;display:flex;align-items:flex-end;gap:22px">
    <div class="d" style="font-size:40px;letter-spacing:.16em;color:var(--b50);line-height:1">${o.title || t[1]}</div>
    <div class="cap" style="padding-bottom:5px;color:var(--a300)">${o.subtitle || ''}</div>
  </div>
  ${o.headerRight ? `<div style="position:absolute;right:64px;top:100px">${o.headerRight}</div>` : ''}
  <div style="position:absolute;left:64px;right:64px;top:170px;bottom:76px">${o.content}</div>
  <!-- footer -->
  <div style="position:absolute;left:0;right:0;bottom:0;height:58px;border-top:1px solid var(--line);background:rgba(8,9,11,.72);display:flex;align-items:center;padding:0 64px">
    <div style="display:flex;align-items:center">${footerHints(mode, o.hints || [])}</div>
    <div style="flex:1"></div>
    <div style="display:flex;align-items:center;gap:8px;font-size:12.5px;font-weight:600;color:var(--b100)">${mode === 'pad' ? gp('B') : kc(t[2])}<span>Close</span></div>
  </div>
  <div class="grain"></div>`;
  return C.page({ css: baseCSS() + MENU_CSS + (o.css || ''), body, w: 1920, h: 1080 });
}

module.exports = { menuFrame, TABS };
