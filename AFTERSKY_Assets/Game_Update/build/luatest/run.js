// Runs the update's scripts, client and server together, in a stand-in for Roblox (fengari, plain Lua 5.3).
// It is NOT Roblox: it finds crashes, wrong calls and broken logic, not how things look or feel.
const fs = require('fs'), path = require('path');
const M = '/workspace/lead-radar-deploy/AFTERSKY_Assets/';
const { lua, lauxlib, lualib, to_luastring, to_jsstring } = require(M + '_Source/ui/tools/luatest/node_modules/fengari');
const src = {};
const add = (k, f) => { src[k] = fs.readFileSync(f, 'utf8'); };
for (const d of ['Shared', 'Client', 'Server', 'ReplicatedFirst']) for (const f of fs.readdirSync(M + 'Game_Update/3_SCRIPTS/' + d)) if (f.endsWith('.lua')) add(d + '/' + f, M + 'Game_Update/3_SCRIPTS/' + d + '/' + f);
add('Install.lua', M + 'Game_Update/3_SCRIPTS/Install.lua');
add('Shared/Theme.lua', M + 'Redesign_v3/Luau/Shared/Theme.lua');
const L = lauxlib.luaL_newstate(); lualib.luaL_openlibs(L);
const run = (code, name) => { if (lauxlib.luaL_loadbuffer(L, to_luastring(code), null, to_luastring('@' + name)) || lua.lua_pcall(L, 0, 0, 0)) { console.log('LUA ERROR', name, to_jsstring(lua.lua_tostring(L, -1))); process.exitCode = 1; return false; } return true; };
lua.lua_newtable(L);
for (const k in src) { lua.lua_pushstring(L, to_luastring(k)); lua.lua_pushstring(L, to_luastring(src[k])); lua.lua_settable(L, -3); }
lua.lua_setglobal(L, to_luastring('SOURCES'));
run(fs.readFileSync(path.join(__dirname, 'roblox_mock.lua'), 'utf8'), 'mock') && (run(fs.readFileSync(path.join(__dirname, process.argv[2] || 'scenario.lua'), 'utf8'), 'scenario') || run('for i = 1, math.min(#ERRORS, 10) do print("  ERROR " .. ERRORS[i]:sub(1, 500)) end for i = 1, math.min(#WARNINGS, 10) do print("  warn " .. WARNINGS[i]:sub(1, 300)) end', 'dump'));
