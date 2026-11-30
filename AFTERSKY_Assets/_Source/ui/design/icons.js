// AFTERSKY UI icon set. 24x24 line icons (stroke = currentColor) used by the HTML mockups and the PNG kit.
// Keep strokes at 1.6 so they read at 20-28 px; fills use currentColor with opacity for depth.
const S = (d, extra = '') => `<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" ${extra}>${d}</g>`;
const F = (d, op = 1) => `<g fill="currentColor" opacity="${op}">${d}</g>`;
const star4 = (cx, cy, r, w = 0.28) => {
  const k = r * w;
  return `M${cx} ${cy - r} Q${cx + k * 0.35} ${cy - k * 0.35} ${cx + r} ${cy} Q${cx + k * 0.35} ${cy + k * 0.35} ${cx} ${cy + r} Q${cx - k * 0.35} ${cy + k * 0.35} ${cx - r} ${cy} Q${cx - k * 0.35} ${cy - k * 0.35} ${cx} ${cy - r}Z`;
};

const icons = {
  // ---------------------------------------------------------------- menus
  inventory: S(`<path d="M5 9.5h14l-1.2 10.2a1.5 1.5 0 0 1-1.5 1.3H7.7a1.5 1.5 0 0 1-1.5-1.3Z"/><path d="M8.5 9.5V7a3.5 3.5 0 0 1 7 0v2.5"/><path d="M5 9.5l1-2.5h12l1 2.5"/><path d="M10 14h4"/>`),
  stats: S(`<path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9Z" opacity=".45"/><path d="M12 6.8l4.6 3.1-1.3 5.6L12 17.2l-4-2.6-1-4.5Z"/>`) + F(`<path d="M12 6.8l4.6 3.1-1.3 5.6L12 17.2l-4-2.6-1-4.5Z"/>`, .22),
  skills: S(`<circle cx="12" cy="4.8" r="2"/><circle cx="5.5" cy="12" r="2"/><circle cx="18.5" cy="12" r="2"/><circle cx="5.5" cy="19.2" r="2"/><circle cx="18.5" cy="19.2" r="2"/><path d="M10.6 6.3 6.9 10.5M13.4 6.3l3.7 4.2M5.5 14v3.2M18.5 14v3.2"/>`),
  constellations: S(`<path d="M4 19.5 8.8 13l6.2 2.2 3.6-6.2M8.8 13 7 6.5" opacity=".75"/><circle cx="4" cy="19.5" r="1.3"/><circle cx="8.8" cy="13" r="1.3"/><circle cx="15" cy="15.2" r="1.3"/><circle cx="7" cy="6.5" r="1.3"/>`) + F(`<path d="${star4(18.6, 8.8, 5)}"/>`),
  titles: S(`<path d="M12 20.5c-4.6-1.6-7.5-5.4-7.5-10 0-1.5.3-2.9.9-4.2M12 20.5c4.6-1.6 7.5-5.4 7.5-10 0-1.5-.3-2.9-.9-4.2"/><path d="M5.4 9.3c1.2.1 2.2.9 2.5 2M4.9 13c1.3-.3 2.6.3 3.2 1.4M6.8 16.4c1.2-.6 2.6-.4 3.5.5M18.6 9.3c-1.2.1-2.2.9-2.5 2M19.1 13c-1.3-.3-2.6.3-3.2 1.4M17.2 16.4c-1.2-.6-2.6-.4-3.5.5"/>`) + F(`<path d="${star4(12, 8.2, 3.6)}"/>`),
  journal: S(`<path d="M5 4.5h10.5a2 2 0 0 1 2 2v13a1 1 0 0 1-1 1H6.5A1.5 1.5 0 0 1 5 19Z"/><path d="M5 17.5a1.5 1.5 0 0 1 1.5-1.5h11"/><path d="M8.5 8h5.5M8.5 11h4"/><path d="M20.5 3.5 15 12.2l-.6 1.9 1.6-1.1 5.3-8.4Z" fill="currentColor" fill-opacity=".25"/>`),
  shop: S(`<path d="M3.5 10.5V20h17v-9.5"/><path d="M2.5 10.5 4.5 4h15l2 6.5c0 1.4-1.2 2.5-2.6 2.5s-2.6-1.1-2.6-2.5c0 1.4-1.2 2.5-2.6 2.5S11 11.9 11 10.5c0 1.4-1.2 2.5-2.6 2.5s-2.6-1.1-2.6-2.5c0 1.4-1.3 2.5-2.7 2.5"/>`) + F(`<path d="${star4(12, 16.8, 3)}"/>`),
  forge: S(`<path d="M3.5 9.5h13c0 2.5-1.9 4-4.5 4.3v2.2h-4v-2.2C5.7 13.4 3.5 12 3.5 9.5Z"/><path d="M6 20h10.5l-1.7-4H7.7Z"/><path d="m15.5 3.2 5.3 5.3M18.2 5.9 14 10.1"/>`),
  settings: S(`<circle cx="12" cy="12" r="3"/><path d="M12 2.8v2.4M12 18.8v2.4M21.2 12h-2.4M5.2 12H2.8M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7M18.5 18.5l-1.7-1.7M7.2 7.2 5.5 5.5"/><circle cx="12" cy="12" r="6.6"/>`),
  menu: S(`<rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/>`),
  close: S(`<path d="M6 6l12 12M18 6 6 18"/>`),
  back: S(`<path d="M15 5l-7 7 7 7"/>`),
  next: S(`<path d="M9 5l7 7-7 7"/>`),
  plus: S(`<path d="M12 5v14M5 12h14"/>`),
  minus: S(`<path d="M5 12h14"/>`),
  check: S(`<path d="M5 12.5l4.2 4.2L19 7"/>`),
  lock: S(`<rect x="5" y="10.5" width="14" height="10" rx="1.6"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><path d="M12 14.5v2"/>`),
  search: S(`<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>`),
  sort: S(`<path d="M7 4v16M3.5 16.5 7 20l3.5-3.5M17 20V4M13.5 7.5 17 4l3.5 3.5"/>`),
  filter: S(`<path d="M4 5h16l-6.2 7.4V19l-3.6-1.8v-4.8Z"/>`),
  info: S(`<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.6v.2"/>`),
  reset: S(`<path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3"/><path d="M4.5 4.5v4h4"/>`),
  preset: S(`<path d="M6 3.5h12v17l-6-4-6 4Z"/>`),
  passive: S(`<circle cx="12" cy="12" r="3.2"/><path d="M12 4.5a7.5 7.5 0 0 1 7.5 7.5M12 19.5A7.5 7.5 0 0 1 4.5 12"/><path d="M12 1.8v1.6M22.2 12h-1.6M12 22.2v-1.6M1.8 12h1.6" opacity=".5"/>`),
  sparkle: F(`<path d="${star4(12, 12, 8.5)}"/>`),
  // ---------------------------------------------------------------- currency
  stardust: F(`<path d="${star4(10, 11.5, 8.2, 0.3)}"/><path d="${star4(18.3, 5.2, 3.6, 0.3)}" opacity=".85"/><path d="${star4(18.5, 18.5, 2.6, 0.3)}" opacity=".7"/><circle cx="4" cy="20" r="1" opacity=".6"/><circle cx="21" cy="12" r=".8" opacity=".5"/>`),
  robux_free: S(`<path d="M12 3.5 19.5 8v8L12 20.5 4.5 16V8Z"/>`),
  // ---------------------------------------------------------------- stats (7)
  vitality: S(`<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20Z"/><path d="M7 12.2h2.6l1.3-2.4 2 4.4 1.3-2h2.8" />`),
  strength: S(`<path d="M5 4.5h7.5v7H5Z" /><path d="M12.5 6.2h2.5v3.6h-2.5M8.75 11.5 8.2 20.5"/><path d="m7.2 20.5 2.1 0"/>`) + F(`<path d="M5 4.5h7.5v7H5Z"/>`, .22),
  blade: S(`<path d="M19.5 4.5 9.8 14.2l-2-2L17.5 2.5h2Z"/><path d="m6.2 11.5 6.3 6.3M8.5 15.5l-4 4M3.5 18.5l2 2"/>`),
  marksman: S(`<path d="M6 3.5c7 1.5 13 7.5 14.5 14.5"/><path d="M6 3.5 20.5 18"/><path d="M3.5 21l9-9"/><path d="M3.5 21v-3.4M3.5 21h3.4"/><path d="m13.5 8.5 2.6-.4.4-2.6"/>`),
  stellar: S(`<ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(-25 12 12)" opacity=".6"/>`) + F(`<path d="${star4(12, 12, 6.8)}"/>`),
  agility: S(`<path d="M19.5 3.5C11 4.2 6 9.5 5 20.5"/><path d="M19.5 3.5c-.4 6-3.4 10.6-9.6 12.6M17.2 6.8l-5.2.6M15.6 10.2l-6 .8M13 13.6l-5.4.6"/>`),
  fortune: S(`<path d="M7 20.5H4.5V12a7.5 7.5 0 0 1 15 0v8.5H17V12a5 5 0 0 0-10 0Z"/><path d="M5.5 15h1.5M17 15h1.5M7 9.3l1.2.8M17 9.3l-1.2.8"/>`),
  // ---------------------------------------------------------------- equipment slots
  slot_mainhand: S(`<path d="M12 2.5v13.5M10.2 4.3 12 2.5l1.8 1.8V16h-3.6Z"/><path d="M7.5 16h9M12 16v4.5M10.5 21.5h3"/>`),
  slot_offhand: S(`<path d="M12 3 19 5.5v6.2c0 4.4-3 7.6-7 9.3-4-1.7-7-4.9-7-9.3V5.5Z"/><path d="M12 7v10M8 10.5h8" opacity=".6"/>`),
  slot_head: S(`<path d="M4.5 15.5V12a7.5 7.5 0 0 1 15 0v3.5"/><path d="M4.5 15.5h15v3h-15Z"/><path d="M12 4.5v5M9 12.5h6" opacity=".7"/>`),
  slot_chest: S(`<path d="M8.5 3.5 4 6v5l2.5 1v8.5h11V12l2.5-1V6l-4.5-2.5c-.6 1.8-2 3-3.5 3s-2.9-1.2-3.5-3Z"/><path d="M12 6.5v14" opacity=".6"/>`),
  slot_cloak: S(`<path d="M8 3.5h8l1 3c2 4 3 9 3 14-2.6-1.2-5.4-1.2-8 0-2.6-1.2-5.4-1.2-8 0 0-5 1-10 3-14Z"/><path d="M9.5 8c-.8 3.6-1.2 7.6-1.2 11.2M14.5 8c.8 3.6 1.2 7.6 1.2 11.2" opacity=".6"/>`),
  slot_hands: S(`<path d="M7.5 21v-5L5 12.5a1.4 1.4 0 0 1 2.2-1.7L9 13V5a1.3 1.3 0 0 1 2.6 0v6-7.2a1.3 1.3 0 0 1 2.6 0V11V5.2a1.3 1.3 0 0 1 2.6 0V12V7.5a1.3 1.3 0 0 1 2.6 0V15c0 3-1.6 4.5-2.6 6Z"/><path d="M7.5 18h9" opacity=".6"/>`),
  slot_feet: S(`<path d="M7 3.5h5.5v9.5l5.6 2.2a2.6 2.6 0 0 1 1.7 2.4v1.4H4.5V14.5L7 12.5Z"/><path d="M4.5 19h15.3M7 8h5.5" opacity=".6"/>`),
  slot_ring: S(`<circle cx="12" cy="14.5" r="6"/><path d="M9.5 6.5 12 3.5l2.5 3-2.5 2Z"/>`),
  slot_amulet: S(`<path d="M5 3.5c.8 4.6 3.5 7.5 7 8.3 3.5-.8 6.2-3.7 7-8.3" opacity=".6"/><path d="M12 11.8l4 4.2-4 5-4-5Z"/>`),
  slot_relic: S(`<circle cx="12" cy="13.5" r="7"/><path d="M12 9v4.5l2.5 1.5M10.5 4h3M12 4v2.5"/><path d="m15.5 8.2-1.8 3 1.4 1.6-1.2 2" opacity=".7"/>`),
  slot_appearance: S(`<path d="M12 7.5a2 2 0 1 1 2-2c0 1.2-2 1.6-2 3L3.5 15.5a1 1 0 0 0 .6 1.8h15.8a1 1 0 0 0 .6-1.8L12 8.5"/>`),
  socket: S(`<path d="M12 3.5 19 9l-7 11.5L5 9Z"/><path d="M5 9h14M9.5 9 12 20.5 14.5 9 12 3.5 9.5 9" opacity=".55"/>`),
  socket_empty: S(`<path d="M12 3.5 19 9l-7 11.5L5 9Z" stroke-dasharray="2.2 2"/>`),
  // ---------------------------------------------------------------- combat / status
  posture: S(`<path d="M12 3 19 5.5v6.2c0 4.4-3 7.6-7 9.3-4-1.7-7-4.9-7-9.3V5.5Z"/>`) + F(`<path d="M12 3 19 5.5v6.2c0 4.4-3 7.6-7 9.3Z" />`, .35),
  exposed: S(`<path d="M12 3 19 5.5v6.2c0 4.4-3 7.6-7 9.3-4-1.7-7-4.9-7-9.3V5.5Z"/><path d="m12.8 3.6-2 5 3 2.2-2.4 4 1 2.2-1.5 3.6"/>`),
  hostile: S(`<path d="M4 4l10 10M14 14l2 2M16.5 18.5l2 2 2-2-2-2M7.5 15.5 4 19.5l.5.5 4-3.5"/><path d="M20 4 10 14M10 14l-2 2M7.5 18.5l-2 2-2-2 2-2M16.5 15.5l3.5 4-.5.5-4-3.5" />`),
  bounty: S(`<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v4M12 18.5v4M1.5 12h4M18.5 12h4"/>`) + F(`<circle cx="12" cy="12" r="1.6"/>`),
  renown: S(`<path d="M4 18.5 3 8l5 4 4-7.5 4 7.5 5-4-1 10.5Z"/><path d="M4 21h16"/>`),
  haven: S(`<path d="M12 3.5c2.6 2.9 4 5.1 4 7.3a4 4 0 0 1-8 0c0-2.2 1.4-4.4 4-7.3Z"/><path d="M9 21h6M12 14.8V21"/>`),
  skull_free_pvp: S(`<path d="M12 2.8 20 6v6.3c0 4.5-3.4 7.7-8 9-4.6-1.3-8-4.5-8-9V6Z"/><path d="M8 9l8 6M16 9l-8 6"/>`),
  campfire: S(`<path d="M12 3c3 3.2 4.5 5.8 4.5 8.2A4.5 4.5 0 0 1 12 15.5a4.5 4.5 0 0 1-4.5-4.3C7.5 9 9 6.5 12 3Z"/><path d="M4 20.5 20 16M4 16l16 4.5"/>`),
  xp: S(`<path d="M12 3.5 14.4 9l5.9.5-4.5 3.9 1.4 5.8L12 16.1l-5.2 3.1 1.4-5.8-4.5-3.9 5.9-.5Z"/>`),
  level: S(`<path d="M12 2.8 20.5 12 12 21.2 3.5 12Z"/>`),
  flask: S(`<path d="M9.5 3.5h5M10.5 3.5v5L5.5 18a2 2 0 0 0 1.8 2.8h9.4a2 2 0 0 0 1.8-2.8l-5-9.5v-5"/><path d="M7.5 14.5h9" opacity=".6"/>`) + F(`<path d="M7.6 14.5h8.8l2.1 3.9a1.6 1.6 0 0 1-1.4 2.4H6.9a1.6 1.6 0 0 1-1.4-2.4Z"/>`, .45),
  timer: S(`<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4.2l2.6 1.6M9.5 2.8h5"/>`),
  chime: S(`<path d="M6 17V11a6 6 0 0 1 12 0v6l1.5 2h-15Z"/><path d="M10 21h4"/>`),
  eye: S(`<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/>`),
  eye_off: S(`<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z" opacity=".5"/><path d="M4 20 20 4"/>`),
  sound: S(`<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4Z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/>`),
  monitor: S(`<rect x="3" y="4.5" width="18" height="12" rx="1.5"/><path d="M9 20.5h6M12 16.5v4"/>`),
  controller: S(`<path d="M7.5 7h9a4.5 4.5 0 0 1 4.4 3.6l1 5.2a2.6 2.6 0 0 1-4.6 2l-2-2.8h-6.6l-2 2.8a2.6 2.6 0 0 1-4.6-2l1-5.2A4.5 4.5 0 0 1 7.5 7Z"/><path d="M7.5 10v3.5M5.75 11.75h3.5"/><circle cx="16.3" cy="10.6" r=".6" fill="currentColor"/><circle cx="18" cy="12.6" r=".6" fill="currentColor"/>`),
  keyboard: S(`<rect x="2.5" y="6" width="19" height="12" rx="1.6"/><path d="M6 9.5h.01M9 9.5h.01M12 9.5h.01M15 9.5h.01M18 9.5h.01M6 12.5h.01M18 12.5h.01M8.5 15h7"/><path d="M9 12.5h6"/>`),
  touch: S(`<path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V11l5.2 1.2a2 2 0 0 1 1.5 2.3l-1 4.8a1.6 1.6 0 0 1-1.6 1.2h-6a2 2 0 0 1-1.7-1L5.6 15a1.5 1.5 0 0 1 2.4-1.7L9 14.4"/><path d="M6.2 6.5a4.8 4.8 0 0 1 8.6 0" opacity=".55"/>`),
  hints: S(`<rect x="3" y="7" width="8" height="8" rx="1.6"/><path d="M14 9.5h7M14 12.5h5"/><path d="M6 11h2" />`),
  accessibility: S(`<circle cx="12" cy="4.8" r="1.6"/><path d="M4.5 8.5 12 10l7.5-1.5M12 10v4.5l-3 6.5M12 14.5l3 6.5"/>`),
  globe: S(`<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.5 5.2 3.5 8.5s-1.1 6.1-3.5 8.5c-2.4-2.4-3.5-5.2-3.5-8.5S9.6 5.9 12 3.5Z"/>`),
  // ---------------------------------------------------------------- forge services
  craft: S(`<path d="m14.5 4.5 5 5M17 7l-9.5 9.5M5 21l2.5-4.5L9 18Z"/><path d="M4 8h5M6.5 5.5v5" opacity=".7"/>`),
  fuse: S(`<circle cx="8" cy="9" r="3.5"/><circle cx="16" cy="9" r="3.5"/><circle cx="12" cy="16" r="3.5"/>`) + F(`<path d="${star4(12, 11.5, 2.4)}"/>`),
  temper: S(`<path d="M12 3c3 3.2 4.5 5.8 4.5 8.2A4.5 4.5 0 0 1 12 15.5a4.5 4.5 0 0 1-4.5-4.3C7.5 9 9 6.5 12 3Z"/><path d="M12 21v-5M9.5 18.5 12 21l2.5-2.5"/>`),
  enhance: S(`<path d="M12 20.5V6M7 11l5-5 5 5"/><path d="M7 3.5h10" />`),
  reforge: S(`<path d="M5 9a7 7 0 0 1 12.5-2.5L19 8.5M19 15a7 7 0 0 1-12.5 2.5L5 15.5"/><path d="M19 4v4.5h-4.5M5 20v-4.5h4.5"/>`),
  salvage: S(`<path d="M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 13h9l1-13"/><path d="M10 11v5.5M14 11v5.5"/>`),
  celestial: F(`<path d="${star4(12, 12, 9.5, 0.22)}"/><path d="${star4(12, 12, 5, 0.22)}" transform="rotate(45 12 12)" opacity=".6"/>`),
  // ---------------------------------------------------------------- class skills (Swordmaster / Sword Saint)
  sk_quickdraw: S(`<path d="M3 17.5 19.5 5"/><path d="M14.5 5.5h5v5" opacity=".0"/><path d="M3.5 20.5h6M3 14.5c4-1.5 9.5-6 12.5-11" opacity=".55"/><path d="m16.5 9.5 3 3M18 8l3 3"/>`),
  sk_riposte: S(`<path d="M4 20 15.5 8.5M14 5l5 5M3.5 9.5a8.5 8.5 0 0 1 11-6"/><path d="m10.5 2.5 4 1-1 4"/>`),
  sk_moonarc: S(`<path d="M5 18.5A9 9 0 0 1 17.5 4.5a7.2 7.2 0 0 0-9.8 9.8A9 9 0 0 1 5 18.5Z"/><path d="M14 13.5l6.5 6.5M17 20.5l3.5-3.5" opacity=".75"/>`),
  sk_heavensedge: S(`<path d="M2.5 15.5h19"/><path d="M4 12.5h3M17 12.5h3M7 18.5h10" opacity=".55"/>`) + F(`<path d="${star4(12, 15.5, 6, 0.2)}"/>`),
  sk_flurry: S(`<path d="M4 6l10 2M4 11l14 1M4 16l10 2M15 4.5l5 4M17.5 14l2.5 5"/>`),
  // ---------------------------------------------------------------- constellation powers
  pw_bolt: F(`<path d="M13.5 2.5 5 13.5h5.5L9.5 21.5 19 9.5h-5.8Z"/>`),
  pw_aegis: S(`<path d="M5.5 11a4 4 0 0 1 4-4 5 5 0 0 1 9.4 1.6A3.3 3.3 0 0 1 18.5 15H6.5A3.5 3.5 0 0 1 5.5 11Z"/><path d="m11 15-1.5 3h3l-1.5 3.5" />`),
  pw_ridestorm: S(`<path d="M4 19.5 9 13h4l-3-5 5.5-4.5"/><path d="M15.5 3.5h4v4M18 18.5a2.5 2.5 0 1 0 0-.01" opacity=".75"/>`),
  pw_eagle: S(`<path d="M2.5 8.5c3 0 6 1.6 9.5 5 3.5-3.4 6.5-5 9.5-5-1.8 3.5-4.5 6-7.5 6.5l-2 3.5-2-3.5c-3-.5-5.7-3-7.5-6.5Z"/><path d="M12 13.5V6.5l1.8-2" />`),
  pw_titans: S(`<path d="M5 9.5a4 4 0 0 1 4-4 5 5 0 0 1 9.4 1.6A3.3 3.3 0 0 1 18 13.5H6A3.3 3.3 0 0 1 5 9.5Z"/><path d="m8 15-2 3.5h3l-1.5 3M14.5 15l-2 3.5h3l-1.5 3"/>`),
  pw_foxfire: F(`<path d="M8 21c-2.8 0-4.5-2-4.5-4.4 0-2.6 2.5-4 2.2-7.6 2.3 1.4 3.6 3.6 3.5 5.6 1-1 1.4-2.2 1.3-3.6C12.3 12.3 13 14 13 16.2 13 19 11 21 8 21Z" opacity=".95"/><path d="M17 12.5c-1.8 0-3-1.3-3-2.9 0-1.7 1.6-2.6 1.4-5 1.6.9 2.4 2.4 2.3 3.7.6-.6.9-1.4.9-2.4 1.6 1 2.1 2.2 2.1 3.6 0 1.8-1.4 3-3.7 3Z" opacity=".6"/>`),
  pw_face: S(`<path d="M5 4.5 8.5 8h7L19 4.5V13a7 7 0 0 1-14 0Z"/><path d="M9 12.5l1.5.8M15 12.5l-1.5.8M10.5 17h3"/>`),
  pw_torii: S(`<path d="M3 5.5c6 1.2 12 1.2 18 0M4.5 9h15M7 7v14M17 7v14M12 9V6.6"/>`),
  pw_wedding: S(`<path d="M3.5 11a8.5 8.5 0 0 1 17 0Z"/><path d="M12 11v8a2 2 0 0 0 4 0"/><path d="M6 15v2M9 17v2M18 15v2M15 13.5v1.5" opacity=".7"/>`),
  pw_voidstep: S(`<path d="M7 20.5c1.5-2 2-4 1.5-6s.5-4 3-5.5M13 4.5a1.6 1.6 0 1 0 0-.01"/><path d="M14 20.5c1.5-2 2-4 1.5-6s.5-4 3-5.5" opacity=".4"/><path d="M3 13h3M2.5 16.5h3" opacity=".6"/>`),
  pw_latearrival: S(`<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4.2l2.6 1.6"/><path d="M4 4.5l3 2.5M20 4.5 17 7" opacity=".7"/>`),
  pw_oar: S(`<path d="M19.5 4.5 7 17"/><path d="M5.5 15.5c-1.5 1.5-2.5 3.5-2 5 1.5.5 3.5-.5 5-2l-1.5-1.5Z" fill="currentColor" fill-opacity=".3"/><path d="m17.5 3 3.5 3.5" />`),
  pw_locked: S(`<rect x="7" y="11" width="10" height="8" rx="1.4"/><path d="M9.3 11V9a2.7 2.7 0 0 1 5.4 0v2"/>`, 'opacity=".55"'),
  // ---------------------------------------------------------------- mouse / touch glyphs (used inside keycaps)
  mouse_l: S(`<rect x="6" y="3" width="12" height="18" rx="6"/><path d="M12 3v7.5M6 10.5h12"/>`) + F(`<path d="M12 3.2V10.4H6.1V9A5.9 5.9 0 0 1 12 3.2Z"/>`),
  mouse_r: S(`<rect x="6" y="3" width="12" height="18" rx="6"/><path d="M12 3v7.5M6 10.5h12"/>`) + F(`<path d="M12 3.2V10.4H17.9V9A5.9 5.9 0 0 0 12 3.2Z"/>`),
  mouse_m: S(`<rect x="6" y="3" width="12" height="18" rx="6"/><path d="M6 10.5h12" opacity=".5"/>`) + F(`<rect x="10.6" y="5" width="2.8" height="5" rx="1.4"/>`),
  mouse_scroll: S(`<rect x="6" y="3" width="12" height="18" rx="6"/><path d="M12 6v4M10 8l2-2 2 2M10 15l2 2 2-2M12 13v4" />`),
  tap: S(`<circle cx="12" cy="9" r="3.2"/><path d="M12 3a6 6 0 0 1 6 6M6 9a6 6 0 0 1 6-6" opacity=".55"/><path d="M12 12.2v8.3"/>`),
  hold: S(`<circle cx="12" cy="9" r="3.2"/><circle cx="12" cy="9" r="6.5" stroke-dasharray="2 2.2" opacity=".7"/><path d="M12 12.2v8.3"/>`),
  swipe: S(`<path d="M4 12h14M14.5 8.5 18 12l-3.5 3.5"/><circle cx="5" cy="12" r="1.6"/>`),
  stick: S(`<circle cx="12" cy="12" r="8.5" opacity=".6"/><circle cx="12" cy="12" r="4"/>`),
  // touch buttons
  t_attack: S(`<path d="M19.5 3.5 9 14M15.5 3.5h4v4M6 11l7 7M5 19.5 8.5 16M3.5 18l2.5 2.5"/>`),
  t_block: S(`<path d="M12 3 19 5.5v6.2c0 4.4-3 7.6-7 9.3-4-1.7-7-4.9-7-9.3V5.5Z"/>`),
  t_dodge: S(`<path d="M5 12h9M10.5 7.5 15 12l-4.5 4.5"/><path d="M15.5 6.5c3 3 3 8 0 11" opacity=".7"/><path d="M3 9h3M3 15h3" opacity=".5"/>`),
  t_jump: S(`<path d="M12 20V6M6.5 11.5 12 6l5.5 5.5"/><path d="M6 3.5h12" opacity=".6"/>`),
  t_grab: S(`<path d="M7 11V6.5a1.5 1.5 0 0 1 3 0V11V5a1.5 1.5 0 0 1 3 0v6V6a1.5 1.5 0 0 1 3 0v6.5"/><path d="M16 9a1.5 1.5 0 0 1 3 0v4.5c0 4-2.7 7-6.5 7-2.6 0-4.3-1.2-5.6-3.2L4.5 13.5a1.4 1.4 0 0 1 2.4-1.5L7 12" />`),
  t_interact: S(`<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v9M7.5 12h9" opacity=".0"/><path d="M9.5 8.5 15.5 12l-6 3.5Z" fill="currentColor"/>`),
  t_lockon: S(`<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/>`),
  t_sprint: S(`<path d="M13.5 4.5a1.6 1.6 0 1 0 0-.01M9 21l2.5-5.5 3 2.5V21M11.5 15.5 13 10l-3-1-3 2.5M13 10l2.5 3.5H19"/><path d="M3 13.5h3M2.5 17h4" opacity=".5"/>`),
  t_grapple: S(`<path d="M15 9a3 3 0 1 0-3-3M12 6v3c0 4-2.5 7-6.5 7"/><path d="M5.5 16 3 18.5M5.5 16v3.5M5.5 16H2.5" /><path d="M15 9l5.5 11" stroke-dasharray="1.6 1.8" opacity=".7"/>`),
  t_realign: S(`<circle cx="12" cy="12" r="8.5" opacity=".5"/><path d="M12 3.5a8.5 8.5 0 0 1 8.5 8.5"/><path d="M18 9.5l2.5 2.5L23 9.5"/>`) + F(`<path d="${star4(12, 12, 4)}"/>`),
};

function svg(name, size = 24, color = 'currentColor', extra = '') {
  const body = icons[name];
  if (!body) throw new Error('icon missing: ' + name);
  return `<svg class="ico" ${extra} width="${size}" height="${size}" viewBox="0 0 24 24" style="color:${color}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
}

module.exports = { icons, svg, star4 };
