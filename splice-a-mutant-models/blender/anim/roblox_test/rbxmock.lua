--!nocheck
-- A small Roblox stand-in for testing RigSetup and the walk KeyframeSequences outside Studio:
-- Vector3 and CFrame with real rotation math, and Instances with Name / Parent / attributes.

local V = {}
V.__index = function(v, k)
	if k == "Magnitude" then
		return math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z)
	elseif k == "Unit" then
		local m = math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z)
		return Vector3.new(v.X / m, v.Y / m, v.Z / m)
	end
	return V[k]
end
local function vec(x, y, z)
	return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, V)
end
V.__add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
V.__sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
V.__mul = function(a, b)
	if type(a) == "number" then a, b = b, a end
	if type(b) == "number" then return vec(a.X * b, a.Y * b, a.Z * b) end
	return vec(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
V.__unm = function(a) return vec(-a.X, -a.Y, -a.Z) end
V.__tostring = function(a) return string.format("(%.3f, %.3f, %.3f)", a.X, a.Y, a.Z) end
function V.Dot(a, b) return a.X * b.X + a.Y * b.Y + a.Z * b.Z end
function V.Cross(a, b)
	return vec(a.Y * b.Z - a.Z * b.Y, a.Z * b.X - a.X * b.Z, a.X * b.Y - a.Y * b.X)
end
Vector3 = { new = vec, zero = vec(0, 0, 0), yAxis = vec(0, 1, 0), xAxis = vec(1, 0, 0), zAxis = vec(0, 0, 1) }

-- CFrame: position p and rotation rows r[1..9] (R00 R01 R02 / R10 ... / R20 ... R22); columns are X/Y/ZVector
local CF = {}
local function cf(p, r)
	return setmetatable({ p = p, r = r or { 1, 0, 0, 0, 1, 0, 0, 0, 1 } }, CF)
end
CF.__index = function(c, k)
	local r = c.r
	if k == "Position" then return c.p
	elseif k == "XVector" then return vec(r[1], r[4], r[7])
	elseif k == "YVector" then return vec(r[2], r[5], r[8])
	elseif k == "ZVector" then return vec(r[3], r[6], r[9])
	elseif k == "LookVector" then return vec(-r[3], -r[6], -r[9])
	elseif k == "Rotation" then return cf(vec(0, 0, 0), r)
	end
	return CF[k]
end
local function rmul(a, b)
	local o = {}
	for i = 0, 2 do
		for j = 0, 2 do
			o[i * 3 + j + 1] = a[i * 3 + 1] * b[j + 1] + a[i * 3 + 2] * b[3 + j + 1] + a[i * 3 + 3] * b[6 + j + 1]
		end
	end
	return o
end
local function rvec(r, v)
	return vec(r[1] * v.X + r[2] * v.Y + r[3] * v.Z, r[4] * v.X + r[5] * v.Y + r[6] * v.Z,
		r[7] * v.X + r[8] * v.Y + r[9] * v.Z)
end
local function rT(r)
	return { r[1], r[4], r[7], r[2], r[5], r[8], r[3], r[6], r[9] }
end
CF.__mul = function(a, b)
	if getmetatable(b) == V then
		return a.p + rvec(a.r, b)
	end
	return cf(a.p + rvec(a.r, b.p), rmul(a.r, b.r))
end
CF.__add = function(a, v) return cf(a.p + v, a.r) end
CF.__sub = function(a, v) return cf(a.p - v, a.r) end
function CF.Inverse(a)
	local t = rT(a.r)
	return cf(-rvec(t, a.p), t)
end
function CF.ToObjectSpace(a, b) return a:Inverse() * b end
function CF.PointToWorldSpace(a, v) return a.p + rvec(a.r, v) end
function CF.PointToObjectSpace(a, v) return rvec(rT(a.r), v - a.p) end
function CF.GetComponents(a)
	local r = a.r
	return a.p.X, a.p.Y, a.p.Z, r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9]
end
CFrame = {
	identity = cf(vec(0, 0, 0)),
	new = function(x, ...)
		if type(x) == "table" then return cf(x) end
		local a = { ... }
		if #a == 11 then
			return cf(vec(x, a[1], a[2]), { a[3], a[4], a[5], a[6], a[7], a[8], a[9], a[10], a[11] })
		end
		return cf(vec(x or 0, a[1] or 0, a[2] or 0))
	end,
	lookAt = function(at, target, up)
		up = up or vec(0, 1, 0)
		local z = (at - target).Unit -- ZVector = -look
		local x = up:Cross(z).Unit
		local y = z:Cross(x)
		return cf(at, { x.X, y.X, z.X, x.Y, y.Y, z.Y, x.Z, y.Z, z.Z })
	end,
	Angles = function(rx, ry, rz)
		local function X(a) local c, s = math.cos(a), math.sin(a) return { 1, 0, 0, 0, c, -s, 0, s, c } end
		local function Y(a) local c, s = math.cos(a), math.sin(a) return { c, 0, s, 0, 1, 0, -s, 0, c } end
		local function Z(a) local c, s = math.cos(a), math.sin(a) return { c, -s, 0, s, c, 0, 0, 0, 1 } end
		return cf(vec(0, 0, 0), rmul(rmul(X(rx), Y(ry)), Z(rz)))
	end,
}

-- Instances
local ISA = {
	MeshPart = { "MeshPart", "BasePart", "Instance" },
	Part = { "Part", "BasePart", "Instance" },
	Motor6D = { "Motor6D", "JointInstance", "Instance" },
	Weld = { "Weld", "JointInstance", "Instance" },
	Model = { "Model", "PVInstance", "Instance" },
	Folder = { "Folder", "Instance" },
	ObjectValue = { "ObjectValue", "Instance" },
	AnimationController = { "AnimationController", "Instance" },
	Animator = { "Animator", "Instance" },
	KeyframeSequence = { "KeyframeSequence", "Instance" },
}
local I = {}
local function new(class)
	local o = { ClassName = class, Name = class, _children = {}, _attr = {}, _props = {} }
	return setmetatable(o, I)
end
I.__index = function(o, k)
	if I[k] then return I[k] end
	local p = rawget(o, "_props")
	if k == "Parent" then return rawget(o, "_parent") end
	if k == "Position" and p.CFrame then return p.CFrame.Position end
	local own = rawget(o, "_children")
	for _, c in ipairs(own) do
		if c.Name == k then return c end
	end
	return p[k]
end
I.__newindex = function(o, k, v)
	if k == "Parent" then
		local old = rawget(o, "_parent")
		if old then
			local t = rawget(old, "_children")
			for i, c in ipairs(t) do
				if c == o then table.remove(t, i) break end
			end
		end
		rawset(o, "_parent", v)
		if v then table.insert(rawget(v, "_children"), o) end
	elseif k == "Name" or k == "ClassName" then
		rawset(o, k, v)
	else
		rawget(o, "_props")[k] = v
	end
end
function I:IsA(c)
	for _, x in ipairs(ISA[self.ClassName] or { self.ClassName }) do
		if x == c then return true end
	end
	return false
end
function I:GetChildren()
	local t = {}
	for _, c in ipairs(rawget(self, "_children")) do table.insert(t, c) end
	return t
end
function I:GetDescendants()
	local t = {}
	local function rec(o)
		for _, c in ipairs(rawget(o, "_children")) do
			table.insert(t, c)
			rec(c)
		end
	end
	rec(self)
	return t
end
function I:FindFirstChild(n, recursive)
	for _, c in ipairs(recursive and self:GetDescendants() or self:GetChildren()) do
		if c.Name == n then return c end
	end
	return nil
end
function I:FindFirstChildOfClass(cl)
	for _, c in ipairs(self:GetChildren()) do
		if c.ClassName == cl then return c end
	end
	return nil
end
function I:SetAttribute(k, v) rawget(self, "_attr")[k] = v end
function I:GetAttribute(k) return rawget(self, "_attr")[k] end
function I:GetFullName() return self.Name end
function I:Destroy() self.Parent = nil end
function I:Clone()
	local o = new(self.ClassName)
	o.Name = self.Name
	return o
end
Instance = { new = function(c) return new(c) end }

-- services
local services = {}
for _, n in ipairs({ "ServerStorage", "ReplicatedStorage" }) do
	services[n] = new("Folder")
	services[n].Name = n
end
workspace = new("Folder")
workspace.Name = "Workspace"
SELECTION = {}
services.Selection = { Get = function() return SELECTION end }
game = { GetService = function(_, n) return services[n] end }
WARNINGS = {}
function warn(...)
	local s = table.concat({ ... }, " ")
	table.insert(WARNINGS, s)
	print("WARN " .. s)
end
