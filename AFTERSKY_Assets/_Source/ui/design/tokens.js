// AFTERSKY UI design tokens: one source for the mockups, the kit and (by hand) Theme.lua.
const T = {
  ash: {
    950: '#0a0b0d', 900: '#111215', 850: '#16181b', 800: '#1c1e22', 700: '#272a2f', 600: '#373a40',
    500: '#4f535a', 400: '#787c83', 300: '#a2a4a7',
  },
  bone: { 200: '#c9c3b6', 100: '#e4dfd3', 50: '#f4f1ea' },
  rust: '#8a4b32',
  light: {
    lantern: '#ffd27a', amber: '#ffb347', bronze: '#cd7f32', silverblue: '#9cc7ff', whitegold: '#fff1c1',
    gold: '#ffd447', star: '#fff8e0', ember: '#ff5a1f', stardust: '#c9d8ff', void: '#050505', voidEdge: '#ffffff',
  },
  bar: {
    health: ['#a83a2e', '#dd5a43'], healthChip: '#e9d9c4', stamina: ['#bdb6a6', '#efe9dc'],
    posture: ['#d98a2b', '#ffb347'], exposed: '#fff1c1', xp: ['#c99a45', '#ffd27a'],
  },
  rarity: {
    Common: { c: '#9a9a9a', t: '#b4b4b4' }, Uncommon: { c: '#4caf50', t: '#6cc970' }, Rare: { c: '#3d7bd9', t: '#6a9cf0' },
    Epic: { c: '#9b4dd6', t: '#b47ae6' }, Legendary: { c: '#ff8c1a', t: '#ffa54d' }, Mythic: { c: '#e0313b', t: '#f05a62' },
    Celestial: { c: '#ffe9a8', t: '#fff1c1' },
  },
  grade: {
    Historical: { c: '#ffb347', c2: '#cd7f32', label: 'Historical' }, Fable: { c: '#9cc7ff', c2: '#6f9fdc', label: 'Fable' },
    GodTier: { c: '#fff1c1', c2: '#ffd447', label: 'God Tier' }, Unknown: { c: '#050505', c2: '#ffffff', label: '???' },
  },
  good: '#86c08a', bad: '#e0644a',
  font: { display: "'Oswald'", ui: "'Montserrat'", lore: "'Merriweather'" },
  space: [0, 4, 8, 12, 16, 24, 32, 48, 64],
  radius: { s: 3, m: 6, l: 10 },
};

const FONTS = '/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source/ui/fonts/';

function baseCSS() {
  const a = T.ash, b = T.bone, L = T.light;
  return `
@import url('file://${FONTS}local.css');
:root{
  --a950:${a[950]};--a900:${a[900]};--a850:${a[850]};--a800:${a[800]};--a700:${a[700]};--a600:${a[600]};--a500:${a[500]};--a400:${a[400]};--a300:${a[300]};
  --b200:${b[200]};--b100:${b[100]};--b50:${b[50]};
  --lantern:${L.lantern};--amber:${L.amber};--bronze:${L.bronze};--silver:${L.silverblue};--wgold:${L.whitegold};--gold:${L.gold};--dust:${L.stardust};--ember:${L.ember};
  --good:${T.good};--bad:${T.bad};
  --line: rgba(228,223,211,.13);--line2: rgba(228,223,211,.22);--line3: rgba(228,223,211,.38);
  --panel: linear-gradient(180deg, rgba(22,24,27,.88), rgba(12,13,15,.92));
  --glass: rgba(10,11,13,.62);
  --fd: 'Oswald', 'Arial Narrow', sans-serif; --fu: 'Montserrat', 'Inter', sans-serif; --fl: 'Merriweather', Georgia, serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100%;height:100%;overflow:hidden;background:#050506}
body{font-family:var(--fu);color:var(--b200);-webkit-font-smoothing:antialiased;font-feature-settings:"tnum" 1,"lnum" 1}
.ico{display:inline-block;vertical-align:middle;flex:none}
.d{font-family:var(--fd);text-transform:uppercase;letter-spacing:.12em;font-weight:500;color:var(--b100)}
.cap{font-family:var(--fu);text-transform:uppercase;letter-spacing:.2em;font-size:10.5px;font-weight:600;color:var(--a400)}
.lore{font-family:var(--fl);font-style:italic;font-weight:300;color:var(--b100)}
.num{font-family:var(--fd);font-weight:500;letter-spacing:.02em}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.07;mix-blend-mode:overlay;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
/* panel with crafted corner ticks */
.panel{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:4px;
  box-shadow:0 18px 50px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.035)}
.panel::before,.panel::after{content:"";position:absolute;width:10px;height:10px;pointer-events:none;border-color:rgba(228,223,211,.42);border-style:solid}
.panel::before{left:-1px;top:-1px;border-width:1px 0 0 1px;border-top-left-radius:4px}
.panel::after{right:-1px;bottom:-1px;border-width:0 1px 1px 0;border-bottom-right-radius:4px}
.glass{background:linear-gradient(180deg,rgba(14,15,18,.62),rgba(8,9,11,.7));border:1px solid var(--line);border-radius:4px;backdrop-filter:blur(6px)}
.rule{height:1px;background:linear-gradient(90deg,transparent,var(--line2) 12%,var(--line2) 88%,transparent)}
.vrule{width:1px;background:linear-gradient(180deg,transparent,var(--line2) 12%,var(--line2) 88%,transparent)}
/* keycaps */
.kc{display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;padding:0 6px;border-radius:4px;
  font-family:var(--fd);font-weight:500;font-size:13px;letter-spacing:.04em;color:var(--b50);
  background:linear-gradient(180deg,#3a3d43,#26282d);border:1px solid rgba(255,255,255,.16);border-bottom-width:3px;border-bottom-color:#141518;
  box-shadow:0 1px 0 rgba(0,0,0,.6);text-transform:uppercase;line-height:1}
.kc.s{min-width:18px;height:18px;font-size:10.5px;padding:0 4px;border-bottom-width:2px;border-radius:3px}
.kc.l{min-width:30px;height:30px;font-size:15px}
.kc .ico{width:15px;height:15px}
.kc.s .ico{width:12px;height:12px}
.kc.mouse{padding:0 2px}
/* gamepad glyph placeholders (neutral; real glyphs come from UserInputService:GetImageForKeyCode) */
.gp{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;
  background:radial-gradient(circle at 50% 35%,#4a4e56,#24262b);border:1px solid rgba(255,255,255,.22);color:var(--b50);
  font-family:var(--fd);font-size:12px;font-weight:600;box-shadow:0 2px 0 rgba(0,0,0,.5);position:relative}
.gp.s{width:20px;height:20px;font-size:10px}
.gp.l{width:32px;height:32px;font-size:13px}
.gp.sh{border-radius:7px 7px 5px 5px;width:34px;height:22px;font-size:10.5px}
.gp.tr{border-radius:9px 9px 5px 5px;width:30px;height:26px;font-size:10.5px}
.gp.dp{border-radius:5px;background:none;border:none;box-shadow:none}
.gp svg{display:block}
/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:42px;padding:0 20px;border-radius:4px;
  font-family:var(--fd);font-size:15px;letter-spacing:.14em;text-transform:uppercase;font-weight:500;color:var(--b100);
  background:linear-gradient(180deg,rgba(255,255,255,.06),rgba(255,255,255,.015));border:1px solid var(--line2)}
.btn.primary{color:#1d1407;background:linear-gradient(180deg,#ffe3a6,#f0b85c);border-color:#ffe7b5;box-shadow:0 0 24px rgba(255,210,122,.28), inset 0 1px 0 rgba(255,255,255,.6)}
.btn.ghost{background:none}
.btn.dis{opacity:.42}
.btn.sm{height:30px;padding:0 12px;font-size:12px;gap:6px}
.focus{outline:2px solid var(--lantern);outline-offset:2px;box-shadow:0 0 0 6px rgba(255,210,122,.12),0 0 28px rgba(255,210,122,.25)}
/* bars */
.bar{position:relative;height:12px;background:rgba(0,0,0,.55);border:1px solid rgba(255,255,255,.08);border-radius:2px;overflow:hidden}
.bar>i{position:absolute;left:0;top:0;bottom:0;display:block}
.bar .hl{position:absolute;left:0;right:0;top:0;height:35%;background:linear-gradient(180deg,rgba(255,255,255,.28),transparent)}
.tick{position:absolute;top:0;bottom:0;width:1px;background:rgba(0,0,0,.45)}
/* item slot */
.slot{position:relative;width:64px;height:64px;border-radius:5px;background:linear-gradient(180deg,rgba(30,32,36,.9),rgba(12,13,15,.95));
  border:1px solid var(--line);display:flex;align-items:center;justify-content:center;overflow:hidden}
.slot img{width:86%;height:86%;object-fit:contain;filter:drop-shadow(0 3px 4px rgba(0,0,0,.6))}
.slot .lvl{position:absolute;right:4px;bottom:2px;font-family:var(--fd);font-size:11px;color:var(--b100);text-shadow:0 1px 2px #000}
.slot .enh{position:absolute;left:4px;top:2px;font-family:var(--fd);font-size:11px;color:var(--lantern);text-shadow:0 1px 2px #000}
.tag{display:inline-flex;align-items:center;gap:6px;height:22px;padding:0 9px;border-radius:11px;font-size:10.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;
  border:1px solid var(--line2);color:var(--b100);background:rgba(0,0,0,.35)}
`;
}

module.exports = { T, baseCSS, FONTS };
