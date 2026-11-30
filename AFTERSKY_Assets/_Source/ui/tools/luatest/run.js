// Smoke test: runs the AFTERSKY UI bootstrap under fengari with the Roblox mock, opens every menu in every
// input mode, presses every button and key, and reports runtime errors.
const fs = require('fs');
const path = require('path');
const { lua, lauxlib, lualib, to_luastring, to_jsstring } = require('fengari');
const LUAU = '/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/Luau/';
const files = [];
(function walk(dir, rel) {
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) walk(full, rel + f + '/');
    else if (f.endsWith('.lua')) files.push(rel + f);
  }
})(LUAU, '');
const L = lauxlib.luaL_newstate();
lualib.luaL_openlibs(L);
function run(code, name) {
  if (lauxlib.luaL_loadbuffer(L, to_luastring(code), null, to_luastring(name)) !== lua.LUA_OK || lua.lua_pcall(L, 0, 0, 0) !== lua.LUA_OK) {
    console.log('LUA ERROR in ' + name + ': ' + to_jsstring(lua.lua_tostring(L, -1)));
    process.exitCode = 1;
    lua.lua_pop(L, 1);
    return false;
  }
  return true;
}
lua.lua_newtable(L);
for (const f of files) {
  lua.lua_pushstring(L, to_luastring(f));
  lua.lua_pushstring(L, to_luastring(fs.readFileSync(LUAU + f, 'utf8')));
  lua.lua_settable(L, -3);
}
lua.lua_setglobal(L, to_luastring('SOURCES'));
run(fs.readFileSync(path.join(__dirname, 'roblox_mock.lua'), 'utf8'), 'roblox_mock.lua');
const modules = files.filter(f => !f.endsWith('.client.lua')).map(f => `"${f}"`).join(',');
run(fs.readFileSync(path.join(__dirname, 'scenario.lua'), 'utf8').replace('__MODULES__', modules), 'scenario.lua');
