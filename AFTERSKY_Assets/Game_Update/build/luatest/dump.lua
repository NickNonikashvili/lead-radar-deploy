-- MockDump(name): writes the current interface as JSON, so render.js can draw exactly what the scripts built
local function esc(s) return (s:gsub('[%c"\\]', function(c) return string.format("\\u%04x", c:byte()) end)) end
local function enc(v)
	local t = typeof(v)
	if t == "number" then return v ~= v and "0" or (v == math.huge and "9999" or string.format("%.5g", v)) end
	if t == "string" then return '"' .. esc(v) .. '"' end
	if t == "boolean" then return tostring(v) end
	if t == "UDim2" then return "[" .. enc(v.X.Scale) .. "," .. enc(v.X.Offset) .. "," .. enc(v.Y.Scale) .. "," .. enc(v.Y.Offset) .. "]" end
	if t == "UDim" then return "[" .. enc(v.Scale) .. "," .. enc(v.Offset) .. "]" end
	if t == "Vector2" then return "[" .. enc(v.X) .. "," .. enc(v.Y) .. "]" end
	if t == "Color3" then return "[" .. enc(v.R * 255) .. "," .. enc(v.G * 255) .. "," .. enc(v.B * 255) .. "]" end
	if t == "EnumItem" then return '"' .. v.Name .. '"' end
	if t == "Font" then return '["' .. tostring(v.Family or "Gotham") .. '","' .. (v.Weight and v.Weight.Name or "Regular") .. '","' .. (v.Style and v.Style.Name or "Normal") .. '"]' end
	if t == "ColorSequence" or t == "NumberSequence" then
		local o = {}
		for i, k in ipairs(v) do
			if type(k) == "table" and k.Time then o[i] = "[" .. enc(k.Time) .. "," .. enc(k.Value) .. "]" else o[i] = "[" .. (i - 1) .. "," .. enc(k) .. "]" end
		end
		return "[" .. table.concat(o, ",") .. "]"
	end
	return nil
end
local function node(i)
	local o = {}
	for k, v in pairs(i.__props) do
		if k ~= "Parent" and k ~= "SelectionImageObject" and k:sub(1, 2) ~= "__" then local e = enc(v) if e then table.insert(o, '"' .. k .. '":' .. e) end end
	end
	local kids = {}
	for _, c in ipairs(i.__children) do table.insert(kids, node(c)) end
	return "{" .. table.concat(o, ",") .. ',"kids":[' .. table.concat(kids, ",") .. "]}"
end
function MockDump(name, guis)
	local v = MockCamera.ViewportSize
	local l = {}
	for _, g in ipairs(MockPlayerGui:GetChildren()) do if g.Enabled ~= false and (not guis or guis[g.Name]) then table.insert(l, node(g)) end end
	print('DUMP {"name":"' .. name .. '","w":' .. v.X .. ',"h":' .. v.Y .. ',"guis":[' .. table.concat(l, ",") .. "]}")
end
