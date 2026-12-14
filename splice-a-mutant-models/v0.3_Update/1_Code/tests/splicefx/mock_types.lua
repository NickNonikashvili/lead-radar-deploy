--!nocheck
-- Roblox datatype mock: Vector3, Vector2, CFrame (real 3x3 rotation), Color3, UDim, UDim2, NumberSequence,
-- ColorSequence, NumberRange, TweenInfo, Enum. Immutable values; wrong-type arithmetic errors like Roblox.
Mock = Mock or {}
Mock.warnings = Mock.warnings or {}
-- repeated messages are counted, keeping the time of the first
Mock.warnCount = {}
function Mock.warn(msg, noisy)
	local key = noisy and (string.gsub(msg, "%(err [^)]*%)", "")) or msg
	local c = Mock.warnCount[key]
	if c then
		c.n += 1
		return
	end
	c = { n = 1, first = Mock.now and Mock.now() or 0, msg = msg }
	Mock.warnCount[key] = c
	table.insert(Mock.warnings, c)
end
function Mock.warningLines()
	local out = {}
	for _, c in Mock.warnings do
		table.insert(out, string.format("[t=%.3f] %s%s", c.first, c.msg, c.n > 1 and string.format("  (x%d)", c.n) or ""))
	end
	return out
end

local realTypeof = typeof
local TYPE = {} -- metatable -> type name
local function tname(v)
	local mt = type(v) == "table" and getmetatable(v)
	return (mt and TYPE[mt]) or realTypeof(v)
end
typeof = tname
Mock.typeof = tname

local function isnan(x) return x ~= x end
Mock.isnan = isnan

local function badArith(op, a, b, want)
	return string.format("invalid argument to '%s' (%s expected, got %s and %s)", op, want, tname(a), tname(b))
end

local function checkNum(v, what, i, allowNil)
	if v == nil and allowNil then return 0 end
	if type(v) ~= "number" then
		error(string.format("invalid argument #%d to '%s' (number expected, got %s)", i, what, tname(v)), 3)
	end
	return v
end

-- ---------------------------------------------------------------------------------------------- Vector3
local V3 = {}
TYPE[V3] = "Vector3"
local function v3(x, y, z) return setmetatable({ _x = x, _y = y, _z = z }, V3) end
local function isV3(v) return getmetatable(v) == V3 end
Mock.isV3 = isV3
local V3m = {}
V3.__index = function(v, k)
	if k == "X" or k == "x" then return v._x end
	if k == "Y" or k == "y" then return v._y end
	if k == "Z" or k == "z" then return v._z end
	if k == "Magnitude" or k == "magnitude" then return math.sqrt(v._x * v._x + v._y * v._y + v._z * v._z) end
	if k == "Unit" or k == "unit" then
		local m = math.sqrt(v._x * v._x + v._y * v._y + v._z * v._z)
		return v3(v._x / m, v._y / m, v._z / m) -- zero vector -> NaN, as in Roblox
	end
	local f = V3m[k]
	if f then return f end
	error(tostring(k) .. " is not a valid member of Vector3", 2)
end
V3.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
V3.__add = function(a, b)
	if not (isV3(a) and isV3(b)) then error(badArith("add", a, b, "Vector3"), 2) end
	return v3(a._x + b._x, a._y + b._y, a._z + b._z)
end
V3.__sub = function(a, b)
	if not (isV3(a) and isV3(b)) then error(badArith("sub", a, b, "Vector3"), 2) end
	return v3(a._x - b._x, a._y - b._y, a._z - b._z)
end
V3.__mul = function(a, b)
	if isV3(a) and isV3(b) then return v3(a._x * b._x, a._y * b._y, a._z * b._z) end
	if isV3(a) and type(b) == "number" then return v3(a._x * b, a._y * b, a._z * b) end
	if type(a) == "number" and isV3(b) then return v3(a * b._x, a * b._y, a * b._z) end
	error(badArith("mul", a, b, "Vector3 or number"), 2)
end
V3.__div = function(a, b)
	if isV3(a) and isV3(b) then return v3(a._x / b._x, a._y / b._y, a._z / b._z) end
	if isV3(a) and type(b) == "number" then return v3(a._x / b, a._y / b, a._z / b) end
	if type(a) == "number" and isV3(b) then return v3(a / b._x, a / b._y, a / b._z) end
	error(badArith("div", a, b, "Vector3 or number"), 2)
end
V3.__idiv = function(a, b)
	local q = V3.__div(a, b)
	return v3(math.floor(q._x), math.floor(q._y), math.floor(q._z))
end
V3.__unm = function(a) return v3(-a._x, -a._y, -a._z) end
V3.__eq = function(a, b) return a._x == b._x and a._y == b._y and a._z == b._z end
V3.__tostring = function(a) return string.format("%g, %g, %g", a._x, a._y, a._z) end
local function needV3(v, fn) if not isV3(v) then error(string.format("invalid argument #1 to '%s' (Vector3 expected, got %s)", fn, tname(v)), 3) end end
function V3m.Lerp(a, b, t) needV3(b, "Lerp"); checkNum(t, "Lerp", 2); return v3(a._x + (b._x - a._x) * t, a._y + (b._y - a._y) * t, a._z + (b._z - a._z) * t) end
function V3m.Dot(a, b) needV3(b, "Dot"); return a._x * b._x + a._y * b._y + a._z * b._z end
function V3m.Cross(a, b) needV3(b, "Cross"); return v3(a._y * b._z - a._z * b._y, a._z * b._x - a._x * b._z, a._x * b._y - a._y * b._x) end
function V3m.Max(a, b) return v3(math.max(a._x, b._x), math.max(a._y, b._y), math.max(a._z, b._z)) end
function V3m.Min(a, b) return v3(math.min(a._x, b._x), math.min(a._y, b._y), math.min(a._z, b._z)) end
function V3m.Abs(a) return v3(math.abs(a._x), math.abs(a._y), math.abs(a._z)) end
function V3m.Floor(a) return v3(math.floor(a._x), math.floor(a._y), math.floor(a._z)) end
function V3m.Ceil(a) return v3(math.ceil(a._x), math.ceil(a._y), math.ceil(a._z)) end
function V3m.Sign(a) return v3(math.sign(a._x), math.sign(a._y), math.sign(a._z)) end
function V3m.FuzzyEq(a, b, eps) eps = eps or 1e-5; return math.abs(a._x - b._x) <= eps and math.abs(a._y - b._y) <= eps and math.abs(a._z - b._z) <= eps end
function V3m.Angle(a, b)
	local d = (a._x * b._x + a._y * b._y + a._z * b._z) / (a.Magnitude * b.Magnitude)
	return math.acos(math.clamp(d, -1, 1))
end
Vector3 = {
	new = function(x, y, z) return v3(checkNum(x, "Vector3.new", 1, true), checkNum(y, "Vector3.new", 2, true), checkNum(z, "Vector3.new", 3, true)) end,
	zero = v3(0, 0, 0), one = v3(1, 1, 1), xAxis = v3(1, 0, 0), yAxis = v3(0, 1, 0), zAxis = v3(0, 0, 1),
}
setmetatable(Vector3, { __index = function(_, k) error(tostring(k) .. " is not a valid member of Vector3", 2) end })

-- ---------------------------------------------------------------------------------------------- Vector2
local V2 = {}
TYPE[V2] = "Vector2"
local function v2(x, y) return setmetatable({ _x = x, _y = y }, V2) end
local function isV2(v) return getmetatable(v) == V2 end
local V2m = {}
V2.__index = function(v, k)
	if k == "X" or k == "x" then return v._x end
	if k == "Y" or k == "y" then return v._y end
	if k == "Magnitude" then return math.sqrt(v._x * v._x + v._y * v._y) end
	if k == "Unit" then local m = math.sqrt(v._x * v._x + v._y * v._y); return v2(v._x / m, v._y / m) end
	local f = V2m[k]
	if f then return f end
	error(tostring(k) .. " is not a valid member of Vector2", 2)
end
V2.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
V2.__add = function(a, b) if not (isV2(a) and isV2(b)) then error(badArith("add", a, b, "Vector2"), 2) end return v2(a._x + b._x, a._y + b._y) end
V2.__sub = function(a, b) if not (isV2(a) and isV2(b)) then error(badArith("sub", a, b, "Vector2"), 2) end return v2(a._x - b._x, a._y - b._y) end
V2.__mul = function(a, b)
	if isV2(a) and isV2(b) then return v2(a._x * b._x, a._y * b._y) end
	if isV2(a) and type(b) == "number" then return v2(a._x * b, a._y * b) end
	if type(a) == "number" and isV2(b) then return v2(a * b._x, a * b._y) end
	error(badArith("mul", a, b, "Vector2 or number"), 2)
end
V2.__div = function(a, b)
	if isV2(a) and type(b) == "number" then return v2(a._x / b, a._y / b) end
	if isV2(a) and isV2(b) then return v2(a._x / b._x, a._y / b._y) end
	error(badArith("div", a, b, "Vector2 or number"), 2)
end
V2.__unm = function(a) return v2(-a._x, -a._y) end
V2.__eq = function(a, b) return a._x == b._x and a._y == b._y end
V2.__tostring = function(a) return string.format("%g, %g", a._x, a._y) end
function V2m.Lerp(a, b, t) return v2(a._x + (b._x - a._x) * t, a._y + (b._y - a._y) * t) end
function V2m.Dot(a, b) return a._x * b._x + a._y * b._y end
function V2m.Cross(a, b) return a._x * b._y - a._y * b._x end
Vector2 = {
	new = function(x, y) return v2(checkNum(x, "Vector2.new", 1, true), checkNum(y, "Vector2.new", 2, true)) end,
	zero = v2(0, 0), one = v2(1, 1), xAxis = v2(1, 0), yAxis = v2(0, 1),
}

-- ---------------------------------------------------------------------------------------------- CFrame
-- rotation: row-major 3x3 {m1..m9}; columns are RightVector, UpVector, BackVector (= -LookVector)
local CF = {}
TYPE[CF] = "CFrame"
local I3 = { 1, 0, 0, 0, 1, 0, 0, 0, 1 }
local function cf(x, y, z, m) return setmetatable({ _x = x, _y = y, _z = z, _m = m or I3 }, CF) end
local function isCF(v) return getmetatable(v) == CF end
Mock.isCF = isCF
local function mm(a, b)
	return {
		a[1] * b[1] + a[2] * b[4] + a[3] * b[7], a[1] * b[2] + a[2] * b[5] + a[3] * b[8], a[1] * b[3] + a[2] * b[6] + a[3] * b[9],
		a[4] * b[1] + a[5] * b[4] + a[6] * b[7], a[4] * b[2] + a[5] * b[5] + a[6] * b[8], a[4] * b[3] + a[5] * b[6] + a[6] * b[9],
		a[7] * b[1] + a[8] * b[4] + a[9] * b[7], a[7] * b[2] + a[8] * b[5] + a[9] * b[8], a[7] * b[3] + a[8] * b[6] + a[9] * b[9],
	}
end
local function mv(m, x, y, z) return m[1] * x + m[2] * y + m[3] * z, m[4] * x + m[5] * y + m[6] * z, m[7] * x + m[8] * y + m[9] * z end
local function tr(m) return { m[1], m[4], m[7], m[2], m[5], m[8], m[3], m[6], m[9] } end
local function fromCols(r, u, b) -- column vectors
	return { r._x, u._x, b._x, r._y, u._y, b._y, r._z, u._z, b._z }
end
local function axisAngleM(ax, ay, az, t)
	local m = math.sqrt(ax * ax + ay * ay + az * az)
	ax, ay, az = ax / m, ay / m, az / m
	local c, s = math.cos(t), math.sin(t)
	local C = 1 - c
	return {
		c + ax * ax * C, ax * ay * C - az * s, ax * az * C + ay * s,
		ay * ax * C + az * s, c + ay * ay * C, ay * az * C - ax * s,
		az * ax * C - ay * s, az * ay * C + ax * s, c + az * az * C,
	}
end
local function Rx(a) local c, s = math.cos(a), math.sin(a); return { 1, 0, 0, 0, c, -s, 0, s, c } end
local function Ry(a) local c, s = math.cos(a), math.sin(a); return { c, 0, s, 0, 1, 0, -s, 0, c } end
local function Rz(a) local c, s = math.cos(a), math.sin(a); return { c, -s, 0, s, c, 0, 0, 0, 1 } end
local function toAxisAngle(m)
	local tr3 = m[1] + m[5] + m[9]
	local ang = math.acos(math.clamp((tr3 - 1) / 2, -1, 1))
	if ang < 1e-9 then return v3(1, 0, 0), 0 end
	local x, y, z = m[8] - m[6], m[3] - m[7], m[4] - m[2]
	local n = math.sqrt(x * x + y * y + z * z)
	if n < 1e-9 then -- 180 degrees
		local xx, yy, zz = (m[1] + 1) / 2, (m[5] + 1) / 2, (m[9] + 1) / 2
		if xx >= yy and xx >= zz then x = math.sqrt(xx); y = m[2] / (2 * x); z = m[3] / (2 * x)
		elseif yy >= zz then y = math.sqrt(yy); x = m[2] / (2 * y); z = m[6] / (2 * y)
		else z = math.sqrt(zz); x = m[3] / (2 * z); y = m[6] / (2 * z) end
		return v3(x, y, z), ang
	end
	return v3(x / n, y / n, z / n), ang
end
local CFm = {}
CF.__index = function(c, k)
	if k == "Position" or k == "p" then return v3(c._x, c._y, c._z) end
	if k == "X" or k == "x" then return c._x end
	if k == "Y" or k == "y" then return c._y end
	if k == "Z" or k == "z" then return c._z end
	local m = c._m
	if k == "LookVector" or k == "lookVector" then return v3(-m[3], -m[6], -m[9]) end
	if k == "RightVector" or k == "XVector" then return v3(m[1], m[4], m[7]) end
	if k == "UpVector" or k == "YVector" then return v3(m[2], m[5], m[8]) end
	if k == "ZVector" then return v3(m[3], m[6], m[9]) end
	if k == "Rotation" then return cf(0, 0, 0, m) end
	local f = CFm[k]
	if f then return f end
	error(tostring(k) .. " is not a valid member of CFrame", 2)
end
CF.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
CF.__mul = function(a, b)
	if isCF(a) and isCF(b) then
		local x, y, z = mv(a._m, b._x, b._y, b._z)
		return cf(a._x + x, a._y + y, a._z + z, mm(a._m, b._m))
	elseif isCF(a) and isV3(b) then
		local x, y, z = mv(a._m, b._x, b._y, b._z)
		return v3(a._x + x, a._y + y, a._z + z)
	end
	error(badArith("mul", a, b, "CFrame * CFrame or CFrame * Vector3"), 2)
end
CF.__add = function(a, b)
	if isCF(a) and isV3(b) then return cf(a._x + b._x, a._y + b._y, a._z + b._z, a._m) end
	error(badArith("add", a, b, "CFrame + Vector3"), 2)
end
CF.__sub = function(a, b)
	if isCF(a) and isV3(b) then return cf(a._x - b._x, a._y - b._y, a._z - b._z, a._m) end
	error(badArith("sub", a, b, "CFrame - Vector3"), 2)
end
CF.__eq = function(a, b)
	if a._x ~= b._x or a._y ~= b._y or a._z ~= b._z then return false end
	for i = 1, 9 do if a._m[i] ~= b._m[i] then return false end end
	return true
end
CF.__tostring = function(c)
	local m = c._m
	return string.format("%g, %g, %g, %g, %g, %g, %g, %g, %g, %g, %g, %g", c._x, c._y, c._z, m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9])
end
function CFm.Inverse(c)
	local t = tr(c._m)
	local x, y, z = mv(t, -c._x, -c._y, -c._z)
	return cf(x, y, z, t)
end
function CFm.ToWorldSpace(a, b) return a * b end
function CFm.ToObjectSpace(a, b) return a:Inverse() * b end
function CFm.PointToWorldSpace(a, v) return a * v end
function CFm.PointToObjectSpace(a, v) return a:Inverse() * v end
function CFm.VectorToWorldSpace(a, v) local x, y, z = mv(a._m, v._x, v._y, v._z); return v3(x, y, z) end
function CFm.VectorToObjectSpace(a, v) local x, y, z = mv(tr(a._m), v._x, v._y, v._z); return v3(x, y, z) end
function CFm.GetComponents(c) local m = c._m; return c._x, c._y, c._z, m[1], m[2], m[3], m[4], m[5], m[6], m[7], m[8], m[9] end
CFm.components = CFm.GetComponents
function CFm.ToAxisAngle(c) return toAxisAngle(c._m) end
function CFm.Lerp(a, b, t)
	if not isCF(b) then error("invalid argument #1 to 'Lerp' (CFrame expected, got " .. tname(b) .. ")", 2) end
	local rel = mm(tr(a._m), b._m)
	local ax, ang = toAxisAngle(rel)
	local r = (ang == 0) and a._m or mm(a._m, axisAngleM(ax._x, ax._y, ax._z, ang * t))
	return cf(a._x + (b._x - a._x) * t, a._y + (b._y - a._y) * t, a._z + (b._z - a._z) * t, r)
end
function CFm.ToEulerAnglesXYZ(c)
	local m = c._m
	local y = math.asin(math.clamp(m[3], -1, 1))
	local x = math.atan2(-m[6], m[9])
	local z = math.atan2(-m[2], m[1])
	return x, y, z
end
function CFm.FuzzyEq(a, b, eps)
	eps = eps or 1e-5
	if math.abs(a._x - b._x) > eps or math.abs(a._y - b._y) > eps or math.abs(a._z - b._z) > eps then return false end
	for i = 1, 9 do if math.abs(a._m[i] - b._m[i]) > eps then return false end end
	return true
end
Mock.cfHasNaN = function(c)
	if isnan(c._x) or isnan(c._y) or isnan(c._z) then return true end
	for i = 1, 9 do if isnan(c._m[i]) then return true end end
	return false
end
Mock.cfOrthoError = function(c) -- how far the rotation is from orthonormal
	local m = c._m
	local p = mm(tr(m), m)
	local e = 0
	for i = 1, 9 do e = math.max(e, math.abs(p[i] - I3[i])) end
	return e
end

-- Gram-Schmidt on the columns (right, up, back), like the engine does when a part's CFrame is stored
function Mock.orthonormalize(c)
	local m = c._m
	local rx, ry, rz = m[1], m[4], m[7]
	local l = math.sqrt(rx * rx + ry * ry + rz * rz)
	rx, ry, rz = rx / l, ry / l, rz / l
	local ux, uy, uz = m[2], m[5], m[8]
	local d = ux * rx + uy * ry + uz * rz
	ux, uy, uz = ux - d * rx, uy - d * ry, uz - d * rz
	l = math.sqrt(ux * ux + uy * uy + uz * uz)
	ux, uy, uz = ux / l, uy / l, uz / l
	local bx, by, bz = ry * uz - rz * uy, rz * ux - rx * uz, rx * uy - ry * ux
	return cf(c._x, c._y, c._z, { rx, ux, bx, ry, uy, by, rz, uz, bz })
end

local function lookAtM(at, target, up)
	up = up or v3(0, 1, 0)
	local d = target - at
	local mag = d.Magnitude
	if mag == 0 or isnan(mag) then
		Mock.warn("CFrame.lookAt with a zero-length direction")
		return I3
	end
	local look = d / mag
	local u = up.Unit
	if math.abs(look:Dot(u)) > 0.9999 then -- looking straight along up: pick another up (Roblox does not return NaN)
		u = (math.abs(look:Dot(v3(0, 0, 1))) < 0.9) and v3(0, 0, 1) or v3(1, 0, 0)
	end
	local z = -look
	local x = u:Cross(z).Unit
	local y = z:Cross(x)
	return fromCols(x, y, z)
end

CFrame = {
	new = function(...)
		local n = select("#", ...)
		local a1, a2 = ...
		if n == 0 then return cf(0, 0, 0) end
		if n == 1 then
			if not isV3(a1) then error("invalid argument #1 to 'new' (Vector3 expected, got " .. tname(a1) .. ")", 2) end
			return cf(a1._x, a1._y, a1._z)
		end
		if n == 2 then
			if not (isV3(a1) and isV3(a2)) then error("invalid arguments to CFrame.new (Vector3, Vector3 expected)", 2) end
			return cf(a1._x, a1._y, a1._z, lookAtM(a1, a2))
		end
		local args = { ... }
		for i = 1, n do if type(args[i]) ~= "number" then error(string.format("invalid argument #%d to 'new' (number expected, got %s)", i, tname(args[i])), 2) end end
		if n == 3 then return cf(args[1], args[2], args[3]) end
		if n == 7 then
			local qx, qy, qz, qw = args[4], args[5], args[6], args[7]
			local l = math.sqrt(qx * qx + qy * qy + qz * qz + qw * qw)
			qx, qy, qz, qw = qx / l, qy / l, qz / l, qw / l
			return cf(args[1], args[2], args[3], {
				1 - 2 * (qy * qy + qz * qz), 2 * (qx * qy - qz * qw), 2 * (qx * qz + qy * qw),
				2 * (qx * qy + qz * qw), 1 - 2 * (qx * qx + qz * qz), 2 * (qy * qz - qx * qw),
				2 * (qx * qz - qy * qw), 2 * (qy * qz + qx * qw), 1 - 2 * (qx * qx + qy * qy),
			})
		end
		if n == 12 then return cf(args[1], args[2], args[3], { table.unpack(args, 4, 12) }) end
		error("invalid number of arguments to CFrame.new: " .. n, 2)
	end,
	lookAt = function(at, target, up)
		if not (isV3(at) and isV3(target)) then error("invalid arguments to CFrame.lookAt (Vector3 expected)", 2) end
		return cf(at._x, at._y, at._z, lookAtM(at, target, up))
	end,
	Angles = function(rx, ry, rz)
		return cf(0, 0, 0, mm(mm(Rx(checkNum(rx, "Angles", 1, true)), Ry(checkNum(ry, "Angles", 2, true))), Rz(checkNum(rz, "Angles", 3, true))))
	end,
	fromEulerAnglesYXZ = function(rx, ry, rz) return cf(0, 0, 0, mm(mm(Ry(ry or 0), Rx(rx or 0)), Rz(rz or 0))) end,
	fromAxisAngle = function(axis, angle)
		if not isV3(axis) then error("invalid argument #1 to 'fromAxisAngle' (Vector3 expected, got " .. tname(axis) .. ")", 2) end
		checkNum(angle, "fromAxisAngle", 2)
		local r = axisAngleM(axis._x, axis._y, axis._z, angle)
		for i = 1, 9 do if isnan(r[i]) then Mock.warn("CFrame.fromAxisAngle produced NaN (axis " .. tostring(axis) .. ")"); break end end
		return cf(0, 0, 0, r)
	end,
	fromMatrix = function(pos, vx, vy, vz)
		vz = vz or vx:Cross(vy).Unit
		return cf(pos._x, pos._y, pos._z, fromCols(vx, vy, vz))
	end,
	identity = cf(0, 0, 0),
}
CFrame.fromEulerAnglesXYZ = CFrame.Angles
CFrame.fromOrientation = CFrame.fromEulerAnglesYXZ
setmetatable(CFrame, { __index = function(_, k) error(tostring(k) .. " is not a valid member of CFrame", 2) end })

-- ---------------------------------------------------------------------------------------------- Color3
local C3 = {}
TYPE[C3] = "Color3"
local function c3(r, g, b) return setmetatable({ _r = r, _g = g, _b = b }, C3) end
local function isC3(v) return getmetatable(v) == C3 end
Mock.isC3 = isC3
local C3m = {}
C3.__index = function(c, k)
	if k == "R" or k == "r" then return c._r end
	if k == "G" or k == "g" then return c._g end
	if k == "B" or k == "b" then return c._b end
	local f = C3m[k]
	if f then return f end
	error(tostring(k) .. " is not a valid member of Color3", 2)
end
C3.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
C3.__eq = function(a, b) return a._r == b._r and a._g == b._g and a._b == b._b end
C3.__tostring = function(c) return string.format("%g, %g, %g", c._r, c._g, c._b) end
function C3m.Lerp(a, b, t)
	if not isC3(b) then error("invalid argument #1 to 'Lerp' (Color3 expected, got " .. tname(b) .. ")", 2) end
	checkNum(t, "Lerp", 2)
	return c3(a._r + (b._r - a._r) * t, a._g + (b._g - a._g) * t, a._b + (b._b - a._b) * t)
end
function C3m.ToHex(c)
	local function h(x) return string.format("%02X", math.clamp(math.floor(x * 255 + 0.5), 0, 255)) end
	return h(c._r) .. h(c._g) .. h(c._b)
end
Color3 = {
	new = function(r, g, b) return c3(checkNum(r, "Color3.new", 1, true), checkNum(g, "Color3.new", 2, true), checkNum(b, "Color3.new", 3, true)) end,
	fromRGB = function(r, g, b) return c3((r or 0) / 255, (g or 0) / 255, (b or 0) / 255) end,
	fromHex = function(s)
		if type(s) ~= "string" then error("invalid argument #1 to 'fromHex' (string expected, got " .. tname(s) .. ")", 2) end
		local h = s:gsub("^#", "")
		if #h == 3 then h = h:sub(1, 1):rep(2) .. h:sub(2, 2):rep(2) .. h:sub(3, 3):rep(2) end
		if #h ~= 6 or h:find("[^%x]") then error("Unable to convert characters to hex value", 2) end
		return c3(tonumber(h:sub(1, 2), 16) / 255, tonumber(h:sub(3, 4), 16) / 255, tonumber(h:sub(5, 6), 16) / 255)
	end,
	fromHSV = function(h, s, v)
		local i = math.floor(h * 6)
		local f = h * 6 - i
		local p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
		i = i % 6
		if i == 0 then return c3(v, t, p) elseif i == 1 then return c3(q, v, p) elseif i == 2 then return c3(p, v, t)
		elseif i == 3 then return c3(p, q, v) elseif i == 4 then return c3(t, p, v) else return c3(v, p, q) end
	end,
}

-- ---------------------------------------------------------------------------------------------- UDim / UDim2
local UD = {}
TYPE[UD] = "UDim"
local function udim(s, o) return setmetatable({ Scale = s, Offset = o }, UD) end
UD.__index = function(_, k) error(tostring(k) .. " is not a valid member of UDim", 2) end
UD.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
UD.__eq = function(a, b) return a.Scale == b.Scale and a.Offset == b.Offset end
UD.__add = function(a, b) return udim(a.Scale + b.Scale, a.Offset + b.Offset) end
UD.__sub = function(a, b) return udim(a.Scale - b.Scale, a.Offset - b.Offset) end
UDim = { new = function(s, o) return udim(checkNum(s, "UDim.new", 1, true), checkNum(o, "UDim.new", 2, true)) end }
local UD2 = {}
TYPE[UD2] = "UDim2"
local function ud2(xs, xo, ys, yo) return setmetatable({ X = udim(xs, xo), Y = udim(ys, yo) }, UD2) end
local UD2m = {}
UD2.__index = function(u, k)
	if k == "Width" then return rawget(u, "X") end
	if k == "Height" then return rawget(u, "Y") end
	local f = UD2m[k]
	if f then return f end
	error(tostring(k) .. " is not a valid member of UDim2", 2)
end
UD2.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
UD2.__eq = function(a, b) return a.X == b.X and a.Y == b.Y end
UD2.__add = function(a, b) return ud2(a.X.Scale + b.X.Scale, a.X.Offset + b.X.Offset, a.Y.Scale + b.Y.Scale, a.Y.Offset + b.Y.Offset) end
UD2.__sub = function(a, b) return ud2(a.X.Scale - b.X.Scale, a.X.Offset - b.X.Offset, a.Y.Scale - b.Y.Scale, a.Y.Offset - b.Y.Offset) end
UD2.__tostring = function(a) return string.format("{%g, %g}, {%g, %g}", a.X.Scale, a.X.Offset, a.Y.Scale, a.Y.Offset) end
function UD2m.Lerp(a, b, t)
	return ud2(a.X.Scale + (b.X.Scale - a.X.Scale) * t, a.X.Offset + (b.X.Offset - a.X.Offset) * t,
		a.Y.Scale + (b.Y.Scale - a.Y.Scale) * t, a.Y.Offset + (b.Y.Offset - a.Y.Offset) * t)
end
UDim2 = {
	new = function(a, b, c, d)
		if getmetatable(a) == UD then return ud2(a.Scale, a.Offset, b.Scale, b.Offset) end
		return ud2(checkNum(a, "UDim2.new", 1, true), checkNum(b, "UDim2.new", 2, true), checkNum(c, "UDim2.new", 3, true), checkNum(d, "UDim2.new", 4, true))
	end,
	fromScale = function(x, y) return ud2(checkNum(x, "fromScale", 1, true), 0, checkNum(y, "fromScale", 2, true), 0) end,
	fromOffset = function(x, y) return ud2(0, checkNum(x, "fromOffset", 1, true), 0, checkNum(y, "fromOffset", 2, true)) end,
}

-- ---------------------------------------------------------------------------------------------- sequences / ranges
local NSK, NS, CSK, CS, NR = {}, {}, {}, {}, {}
TYPE[NSK], TYPE[NS], TYPE[CSK], TYPE[CS], TYPE[NR] = "NumberSequenceKeypoint", "NumberSequence", "ColorSequenceKeypoint", "ColorSequence", "NumberRange"
for _, mt in { NSK, NS, CSK, CS, NR } do
	mt.__index = function(_, k) error(tostring(k) .. " is not a valid member of " .. TYPE[mt], 2) end
	mt.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
end
NumberSequenceKeypoint = { new = function(t, v, e)
	return setmetatable({ Time = checkNum(t, "NumberSequenceKeypoint.new", 1), Value = checkNum(v, "NumberSequenceKeypoint.new", 2), Envelope = e or 0 }, NSK)
end }
ColorSequenceKeypoint = { new = function(t, c)
	checkNum(t, "ColorSequenceKeypoint.new", 1)
	if not isC3(c) then error("invalid argument #2 to 'ColorSequenceKeypoint.new' (Color3 expected, got " .. tname(c) .. ")", 2) end
	return setmetatable({ Time = t, Value = c }, CSK)
end }
local function checkKeys(kps, what, kpmt)
	if type(kps) ~= "table" then error(what .. ": invalid argument", 3) end
	if #kps < 2 then error(what .. ": requires at least 2 keypoints", 3) end
	if #kps > 20 then error(what .. ": table is too long.", 3) end
	for i, k in kps do
		if getmetatable(k) ~= kpmt then error(what .. ": table must contain only keypoints", 3) end
		if i > 1 and k.Time < kps[i - 1].Time then error(what .. ": all keypoints must be ordered by time", 3) end
	end
	if math.abs(kps[1].Time) > 1e-4 or math.abs(kps[#kps].Time - 1) > 1e-4 then
		error(what .. " must start at time=0.0 and end at time=1.0", 3)
	end
end
NumberSequence = { new = function(a, b)
	if type(a) == "number" then
		b = b or a
		return setmetatable({ Keypoints = { NumberSequenceKeypoint.new(0, a), NumberSequenceKeypoint.new(1, b) } }, NS)
	end
	checkKeys(a, "NumberSequence", NSK)
	return setmetatable({ Keypoints = table.clone(a) }, NS)
end }
ColorSequence = { new = function(a, b)
	if isC3(a) then
		b = b or a
		return setmetatable({ Keypoints = { ColorSequenceKeypoint.new(0, a), ColorSequenceKeypoint.new(1, b) } }, CS)
	end
	checkKeys(a, "ColorSequence", CSK)
	return setmetatable({ Keypoints = table.clone(a) }, CS)
end }
NumberRange = { new = function(mn, mx)
	checkNum(mn, "NumberRange.new", 1)
	mx = mx or mn
	checkNum(mx, "NumberRange.new", 2)
	if mx < mn then error("NumberRange: invalid range", 2) end
	return setmetatable({ Min = mn, Max = mx }, NR)
end }

-- ---------------------------------------------------------------------------------------------- Enum
local EnumMt, ItemMt, EnumsMt = {}, {}, {}
TYPE[EnumMt], TYPE[ItemMt], TYPE[EnumsMt] = "Enum", "EnumItem", "Enums"
ItemMt.__index = function(it, k)
	if k == "IsA" then return function(self, n) return rawget(self, "EnumType")._name == n end end
	error(tostring(k) .. " is not a valid member of \"" .. tostring(it) .. "\"", 2)
end
ItemMt.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
ItemMt.__tostring = function(it) return "Enum." .. it.EnumType._name .. "." .. it.Name end
EnumMt.__index = function(e, k)
	if k == "GetEnumItems" then return function(self) local t = {} for _, v in rawget(self, "_items") do table.insert(t, v) end return t end end
	local it = rawget(e, "_items")[k]
	if it then return it end
	error(tostring(k) .. " is not a valid member of \"Enum." .. rawget(e, "_name") .. "\"", 2)
end
EnumMt.__tostring = function(e) return rawget(e, "_name") end
Enum = setmetatable({}, EnumsMt)
EnumsMt.__index = function(_, k) error(tostring(k) .. " is not a valid member of \"Enum\"", 2) end
local function defEnum(name, items)
	local e = setmetatable({ _name = name, _items = {} }, EnumMt)
	for n, v in items do rawget(e, "_items")[n] = setmetatable({ Name = n, Value = v, EnumType = e }, ItemMt) end
	rawset(Enum, name, e)
end
Mock.isEnumItem = function(v, enumName) return getmetatable(v) == ItemMt and (enumName == nil or v.EnumType._name == enumName) end
Mock.enumByName = function(enumName) return rawget(Enum, enumName) end
defEnum("Material", { Plastic = 256, SmoothPlastic = 272, Neon = 288, Wood = 512, Metal = 1088, Glass = 1568, ForceField = 1584 })
defEnum("SurfaceType", { Smooth = 0, Glue = 1, Weld = 2, Studs = 3, Inlet = 4, Universal = 5, Hinge = 6, Motor = 7, SteppingMotor = 8, SmoothNoOutlines = 10 })
defEnum("PartType", { Ball = 0, Block = 1, Cylinder = 2, Wedge = 3, CornerWedge = 4 })
defEnum("HighlightDepthMode", { AlwaysOnTop = 0, Occluded = 1 })
defEnum("RenderPriority", { First = 0, Input = 100, Camera = 200, Character = 300, Last = 2000 })
defEnum("EasingStyle", { Linear = 0, Sine = 1, Back = 2, Quad = 3, Quart = 4, Quint = 5, Bounce = 6, Elastic = 7, Exponential = 8, Circular = 9, Cubic = 10 })
defEnum("EasingDirection", { In = 0, Out = 1, InOut = 2 })
defEnum("Font", { Legacy = 0, Arial = 1, ArialBold = 2, SourceSans = 3, SourceSansBold = 4, Cartoon = 9, Gotham = 17, GothamBold = 18, GothamBlack = 19, FredokaOne = 37, LuckiestGuy = 41, Bangers = 43 })
defEnum("PlaybackState", { Begin = 0, Delayed = 1, Playing = 2, Paused = 3, Completed = 4, Cancelled = 5 })
defEnum("NormalId", { Right = 0, Top = 1, Back = 2, Left = 3, Bottom = 4, Front = 5 })
defEnum("ZIndexBehavior", { Global = 0, Sibling = 1 })
defEnum("ApplyStrokeMode", { Contextual = 0, Border = 1 })
defEnum("CameraType", { Fixed = 0, Attach = 1, Watch = 2, Track = 3, Follow = 4, Custom = 5, Scriptable = 6, Orbital = 7 })
defEnum("TextXAlignment", { Left = 0, Right = 1, Center = 2 })
defEnum("TextYAlignment", { Top = 0, Center = 1, Bottom = 2 })

-- ---------------------------------------------------------------------------------------------- TweenInfo
local TI = {}
TYPE[TI] = "TweenInfo"
TI.__index = function(_, k) error(tostring(k) .. " is not a valid member of TweenInfo", 2) end
TI.__newindex = function(_, k) error(tostring(k) .. " cannot be assigned to", 2) end
TweenInfo = { new = function(time, style, dir, rep, rev, delay)
	if time ~= nil and type(time) ~= "number" then error("invalid argument #1 to 'new' (number expected, got " .. tname(time) .. ")", 2) end
	if style ~= nil and not Mock.isEnumItem(style, "EasingStyle") then error("invalid argument #2 to 'new' (EasingStyle expected, got " .. tname(style) .. ")", 2) end
	if dir ~= nil and not Mock.isEnumItem(dir, "EasingDirection") then error("invalid argument #3 to 'new' (EasingDirection expected, got " .. tname(dir) .. ")", 2) end
	if time and (time ~= time or time == math.huge) then Mock.warn("TweenInfo with non-finite time " .. tostring(time)) end
	return setmetatable({ Time = time or 1, EasingStyle = style or Enum.EasingStyle.Quad, EasingDirection = dir or Enum.EasingDirection.Out,
		RepeatCount = rep or 0, Reverses = rev or false, DelayTime = delay or 0 }, TI)
end }

-- easing (Roblox curves; Bounce/Elastic approximated)
local s = 1.70158
local IN = {
	Linear = function(t) return t end,
	Sine = function(t) return 1 - math.cos(t * math.pi / 2) end,
	Quad = function(t) return t * t end,
	Cubic = function(t) return t * t * t end,
	Quart = function(t) return t ^ 4 end,
	Quint = function(t) return t ^ 5 end,
	Exponential = function(t) return t == 0 and 0 or 2 ^ (10 * t - 10) end,
	Circular = function(t) return 1 - math.sqrt(1 - t * t) end,
	Back = function(t) return t * t * ((s + 1) * t - s) end,
	Bounce = function(t) return t * t end,
	Elastic = function(t) return t * t end,
}
function Mock.ease(style, dir, t)
	local f = IN[style.Name]
	if dir.Name == "In" then return f(t) end
	if dir.Name == "Out" then return 1 - f(1 - t) end
	if t < 0.5 then return f(2 * t) / 2 end
	return 1 - f(2 - 2 * t) / 2
end
