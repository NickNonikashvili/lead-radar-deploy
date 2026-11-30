// Collects every menu mockup page.
module.exports = Object.assign({}, require('./menus_a'), (() => { try { return require('./menus_b'); } catch (e) { if (/menus_b/.test(e.message)) return {}; throw e; } })(), (() => { try { return require('./menus_c'); } catch (e) { if (/menus_c/.test(e.message)) return {}; throw e; } })());
