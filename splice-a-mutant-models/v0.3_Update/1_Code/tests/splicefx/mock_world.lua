--!nocheck
-- Roblox engine mock: virtual clock + task library + signals + Instance tree with typed properties,
-- Model pivot/scale/bounding box, services (Players, RunService, TweenService, Lighting, Debris), require().
local typeof = Mock.typeof
local G = getfenv(1) -- the script's global table (the luau CLI sandboxes _G)

-- ---------------------------------------------------------------------------------------------- errors / threads
Mock.errors = {}
function Mock.recordError(err, tb)
	table.insert(Mock.errors, string.format("[t=%.3f] %s\n%s", Mock.now(), tostring(err), tb or ""))
end
local function resume(co, ...)
	local ok, err = coroutine.resume(co, ...)
	if not ok then
		Mock.recordError(err, debug.traceback(co))
	end
end
Mock.resume = resume

-- ---------------------------------------------------------------------------------------------- clock + task
local now = 0
local DT = 1 / 60
Mock.DT = DT
Mock.frame = 0
local queue = {}
local seq = 0
function Mock.now() return now end
function Mock.setDT(dt) DT = dt; Mock.DT = dt end
local function schedule(delay, item)
	seq += 1
	item.t = now + math.max(tonumber(delay) or 0, 0)
	item.seq = seq
	table.insert(queue, item)
	return item
end
local cancelled = setmetatable({}, { __mode = "k" })
task = {}
function task.spawn(f, ...)
	if type(f) == "thread" then
		resume(f, ...)
		return f
	end
	local co = coroutine.create(f)
	resume(co, ...)
	return co
end
function task.defer(f, ...)
	local co = type(f) == "thread" and f or coroutine.create(f)
	schedule(0, { co = co, args = table.pack(...), defer = true })
	return co
end
function task.delay(d, f, ...)
	if type(d) ~= "number" and d ~= nil then error("invalid argument #1 to 'delay' (number expected)", 2) end
	local co = type(f) == "thread" and f or coroutine.create(f)
	schedule(d, { co = co, args = table.pack(...) })
	return co
end
function task.wait(d)
	if not coroutine.isyieldable() then error("attempt to yield from outside a coroutine", 2) end
	schedule(d, { co = coroutine.running(), wait = true, start = now })
	return coroutine.yield()
end
function task.cancel(co)
	cancelled[co] = true
	for i = #queue, 1, -1 do
		if queue[i].co == co then table.remove(queue, i) end
	end
	if coroutine.status(co) == "suspended" then coroutine.close(co) end
end
function Mock.pendingTasks()
	local n, internal = 0, 0
	for _, it in queue do
		if it.internal then internal += 1 else n += 1 end
	end
	return n, internal
end
function Mock.pendingList()
	local out = {}
	for _, it in queue do
		if not it.internal then table.insert(out, string.format("t=%.3f %s", it.t, it.wait and "wait" or (it.defer and "defer" or "delay"))) end
	end
	return out
end

local function processQueue()
	local frameSeq = seq
	local guard = 0
	while true do
		local best, bi = nil, nil
		for i, it in queue do
			if it.t <= now + 1e-9 and (it.defer or it.seq <= frameSeq) then
				if not best or it.t < best.t or (it.t == best.t and it.seq < best.seq) then best, bi = it, i end
			end
		end
		if not best then break end
		table.remove(queue, bi)
		if best.fn then
			best.fn()
		elseif not cancelled[best.co] and coroutine.status(best.co) == "suspended" then
			if best.wait then
				resume(best.co, now - best.start)
			else
				resume(best.co, table.unpack(best.args, 1, best.args.n))
			end
		end
		guard += 1
		if guard > 100000 then error("runaway scheduler") end
	end
end

-- ---------------------------------------------------------------------------------------------- signals
local SigMt = {}
SigMt.__index = SigMt
local ConnMt = {}
ConnMt.__index = ConnMt
local function newSignal(name)
	return setmetatable({ _name = name, _conns = {}, _waiting = {} }, SigMt)
end
Mock.newSignal = newSignal
function SigMt:Connect(fn)
	if type(fn) ~= "function" then error("Attempt to connect failed: Passed value is not a function", 2) end
	local c = setmetatable({ Connected = true, _fn = fn, _sig = self }, ConnMt)
	table.insert(self._conns, c)
	return c
end
function SigMt:Once(fn)
	local c
	c = self:Connect(function(...)
		c:Disconnect()
		fn(...)
	end)
	return c
end
function SigMt:Wait()
	if not coroutine.isyieldable() then error("attempt to yield from outside a coroutine", 2) end
	table.insert(self._waiting, coroutine.running())
	return coroutine.yield()
end
function ConnMt:Disconnect()
	if not self.Connected then return end
	self.Connected = false
	local list = self._sig._conns
	local i = table.find(list, self)
	if i then table.remove(list, i) end
end
function Mock.fire(sig, ...)
	if #sig._conns > 0 then
		for _, c in table.clone(sig._conns) do
			if c.Connected then
				task.spawn(c._fn, ...)
			end
		end
	end
	if #sig._waiting > 0 then
		local w = sig._waiting
		sig._waiting = {}
		for _, co in w do
			if not cancelled[co] and coroutine.status(co) == "suspended" then resume(co, ...) end
		end
	end
end
function Mock.disconnectAll(sig)
	for _, c in table.clone(sig._conns) do c:Disconnect() end
end
function Mock.connCount(sig) return #sig._conns end
function Mock.waitCount(sig) return #sig._waiting end

-- ---------------------------------------------------------------------------------------------- classes
local Classes = {}
Mock.Classes = Classes
local InstMt = {}
local function isInstance(v) return getmetatable(v) == InstMt end
Mock.isInstance = isInstance

local function P(t, default, extra)
	local p = extra or {}
	p.type, p.default = t, default
	return p
end
local function RO(t, get) return { type = t, ro = true, get = get } end

local function defClass(name, super, def)
	def = def or {}
	def.name = name
	def.super = super and assert(Classes[super], "no class " .. super)
	def.props = def.props or {}
	def.methods = def.methods or {}
	def.events = def.events or {}
	for mname, f in def.methods do
		def.methods[mname] = function(self, ...)
			if not isInstance(self) then error("Expected ':' not '.' calling member function " .. mname, 2) end
			return f(self, ...)
		end
	end
	Classes[name] = def
	return def
end
local function resolved(def)
	local r = def._r
	if r then return r end
	r = { props = {}, methods = {}, events = {} }
	local chain = {}
	local d = def
	while d do table.insert(chain, 1, d); d = d.super end
	for _, c in chain do
		for k, v in c.props do r.props[k] = v end
		for k, v in c.methods do r.methods[k] = v end
		for _, e in c.events do r.events[e] = true end
	end
	def._r = r
	return r
end
local function isA(inst, cname)
	local d = inst._def
	while d do
		if d.name == cname then return true end
		d = d.super
	end
	return false
end

local function fullName(inst)
	local parts = {}
	local i = inst
	while i and i._def.name ~= "DataModel" do
		table.insert(parts, 1, i._p.Name)
		i = i._parent
	end
	return table.concat(parts, ".")
end
Mock.fullName = fullName

local function sig(self, name)
	local s = self._sig[name]
	if not s then
		s = newSignal(name)
		self._sig[name] = s
	end
	return s
end
local function fireIf(self, name, ...)
	local s = self._sig[name]
	if s then Mock.fire(s, ...) end
end

Mock.onNew, Mock.onSet, Mock.onDestroy, Mock.onParent = {}, {}, {}, {}

local function newInst(className)
	local def = Classes[className]
	local self = setmetatable({ _def = def, _p = {}, _c = {}, _sig = {}, _attrs = {} }, InstMt)
	for k, p in resolved(def).props do
		if p.default ~= nil then self._p[k] = p.default end
	end
	self._p.Name = className
	return self
end

local function isDescendantOf(a, b)
	local p = a._parent
	while p do
		if p == b then return true end
		p = p._parent
	end
	return false
end

local function setParentRaw(self, v)
	local old = self._parent
	if old then
		local i = table.find(old._c, self)
		if i then table.remove(old._c, i) end
		fireIf(old, "ChildRemoved", self)
	end
	self._parent = v
	if v then
		table.insert(v._c, self)
		fireIf(v, "ChildAdded", self)
	end
	fireIf(self, "AncestryChanged", self, v)
	for _, h in Mock.onParent do h(self, v, old) end
end

local function setParent(self, v)
	if self._locked then
		error(string.format("The Parent property of %s is locked, current parent: NULL, new parent %s", self._p.Name, v and v._p.Name or "NULL"), 3)
	end
	if v ~= nil and not isInstance(v) then error("Unable to assign property Parent. Object expected, got " .. typeof(v), 3) end
	if v == self then error("Attempt to set " .. fullName(self) .. " as its own parent", 3) end
	if v and isDescendantOf(v, self) then
		error(string.format("Attempt to set parent of %s to %s would result in circular reference", fullName(self), fullName(v)), 3)
	end
	if self._parent == v then return end
	if v and v._destroyed then
		Mock.warn(string.format("%s %q parented into destroyed %s %q", self._def.name, self._p.Name, v._def.name, v._p.Name))
	end
	setParentRaw(self, v)
end

local function coerce(p, v, k)
	local t = p.type
	local ok = false
	if t == "number" or t == "int" then
		ok = type(v) == "number"
		if t == "int" and ok then v = math.floor(v) end
	elseif t == "bool" then
		ok = type(v) == "boolean"
	elseif t == "string" or t == "Content" then
		if type(v) == "number" then v = tostring(v) end
		ok = type(v) == "string"
	elseif t == "Instance" then
		ok = v == nil or isInstance(v)
	elseif string.sub(t, 1, 5) == "Enum:" then
		local en = string.sub(t, 6)
		if Mock.isEnumItem(v, en) then
			ok = true
		elseif type(v) == "number" or type(v) == "string" then
			for _, it in Mock.enumByName(en):GetEnumItems() do
				if it.Value == v or it.Name == v then v = it; ok = true end
			end
		end
	else
		ok = typeof(v) == t
	end
	if not ok then
		error(string.format("Unable to assign property %s. %s expected, got %s", k, t, typeof(v)), 4)
	end
	return v
end

InstMt.__index = function(self, k)
	if type(k) == "string" and string.byte(k, 1) == 95 then return nil end -- internal _fields
	local r = resolved(self._def)
	local m = r.methods[k]
	if m then return m end
	local p = r.props[k]
	if p then
		if p.get then return p.get(self) end
		return self._p[k]
	end
	if k == "Parent" then return self._parent end
	if k == "ClassName" then return self._def.name end
	if r.events[k] then return sig(self, k) end
	for _, c in self._c do
		if c._p.Name == k then return c end
	end
	error(string.format("%s is not a valid member of %s \"%s\"", tostring(k), self._def.name, fullName(self)), 2)
end
InstMt.__newindex = function(self, k, v)
	if type(k) == "string" and string.byte(k, 1) == 95 then return rawset(self, k, v) end -- internal _fields
	if k == "Parent" then return setParent(self, v) end
	local p = resolved(self._def).props[k]
	if not p then
		error(string.format("%s is not a valid member of %s \"%s\"", tostring(k), self._def.name, fullName(self)), 2)
	end
	if p.ro then error("Unable to assign property " .. k .. ". Property is read only", 2) end
	v = coerce(p, v, k)
	local before = (#Mock.onSet > 0) and (p.get and p.get(self) or self._p[k]) or nil
	if p.set then p.set(self, v) else self._p[k] = v end
	for _, h in Mock.onSet do h(self, k, v, before) end
	local s = self._sig.Changed
	if s then Mock.fire(s, k) end
end
InstMt.__tostring = function(self) return self._p.Name end
InstMt.__eq = rawequal

-- descendants in pre-order
local function descendants(self, out)
	out = out or {}
	for _, c in self._c do
		table.insert(out, c)
		descendants(c, out)
	end
	return out
end
Mock.descendants = descendants

local InstanceMethods = {
	FindFirstChild = function(self, name, recursive)
		for _, c in self._c do
			if c._p.Name == name then return c end
		end
		if recursive then
			for _, c in self._c do
				local f = c:FindFirstChild(name, true)
				if f then return f end
			end
		end
		return nil
	end,
	FindFirstChildOfClass = function(self, cname)
		for _, c in self._c do
			if c._def.name == cname then return c end
		end
		return nil
	end,
	FindFirstChildWhichIsA = function(self, cname, recursive)
		for _, c in self._c do
			if isA(c, cname) then return c end
		end
		if recursive then
			for _, c in self._c do
				local f = c:FindFirstChildWhichIsA(cname, true)
				if f then return f end
			end
		end
		return nil
	end,
	FindFirstAncestor = function(self, name)
		local p = self._parent
		while p do
			if p._p.Name == name then return p end
			p = p._parent
		end
		return nil
	end,
	FindFirstAncestorWhichIsA = function(self, cname)
		local p = self._parent
		while p do
			if isA(p, cname) then return p end
			p = p._parent
		end
		return nil
	end,
	GetChildren = function(self) return table.clone(self._c) end,
	GetDescendants = function(self) return descendants(self) end,
	IsA = function(self, cname) return isA(self, cname) end,
	IsDescendantOf = function(self, other) return isDescendantOf(self, other) end,
	IsAncestorOf = function(self, other) return isDescendantOf(other, self) end,
	GetFullName = function(self) return fullName(self) end,
	GetAttribute = function(self, n) return self._attrs[n] end,
	SetAttribute = function(self, n, v) self._attrs[n] = v end,
	GetAttributes = function(self) return table.clone(self._attrs) end,
	GetPropertyChangedSignal = function(self, prop) return sig(self, "Prop_" .. prop) end,
	WaitForChild = function(self, name, timeout)
		local c = self:FindFirstChild(name)
		if c then return c end
		local start, warned = now, false
		while true do
			task.wait()
			c = self:FindFirstChild(name)
			if c then return c end
			if timeout and now - start >= timeout then return nil end
			if not timeout and not warned and now - start >= 5 then
				warned = true
				Mock.warn("Infinite yield possible on '" .. fullName(self) .. ":WaitForChild(\"" .. name .. "\")'")
			end
		end
	end,
	ClearAllChildren = function(self)
		for _, c in table.clone(self._c) do c:Destroy() end
	end,
	Clone = function(self)
		if not self._p.Archivable then return nil end
		local map = {}
		local function copy(src)
			if not src._p.Archivable then return nil end
			local c = newInst(src._def.name)
			map[src] = c
			for k, v in src._p do c._p[k] = v end
			c._attrs = table.clone(src._attrs)
			c._scale, c._pivotSet, c._source = src._scale, src._pivotSet, src._source
			for _, ch in src._c do
				local cc = copy(ch)
				if cc then
					cc._parent = c
					table.insert(c._c, cc)
				end
			end
			return c
		end
		local root = copy(self)
		for _, c in map do
			for k, v in c._p do
				if isInstance(v) and map[v] then c._p[k] = map[v] end
			end
		end
		for _, h in Mock.onNew do
			for _, c in map do h(c, true) end
		end
		return root
	end,
	Destroy = function(self)
		if self._destroyed then return end
		self._destroyed = true
		fireIf(self, "Destroying")
		for _, h in Mock.onDestroy do h(self) end
		if self._parent then setParentRaw(self, nil) end
		self._locked = true
		for _, c in table.clone(self._c) do c:Destroy() end
		for _, s in self._sig do
			Mock.disconnectAll(s)
		end
	end,
}

defClass("Instance", nil, {
	props = {
		Name = P("string", "Instance"),
		Archivable = P("bool", true),
	},
	methods = InstanceMethods,
	events = { "ChildAdded", "ChildRemoved", "AncestryChanged", "Destroying", "Changed", "DescendantAdded", "DescendantRemoving", "AttributeChanged" },
})

-- ---------------------------------------------------------------------------------------------- PVInstance / parts / models
local function primaryPart(m)
	local pp = m._p.PrimaryPart
	if pp and not pp._destroyed and isDescendantOf(pp, m) then return pp end
	return nil
end
local function descParts(m)
	local out = {}
	for _, d in descendants(m) do
		if isA(d, "BasePart") then table.insert(out, d) end
	end
	return out
end
local function bbox(m, orient)
	local parts = descParts(m)
	local R = orient and orient.Rotation or CFrame.identity
	if #parts == 0 then return R, Vector3.zero end
	local inv = R:Inverse()
	local mnx, mny, mnz, mxx, mxy, mxz = math.huge, math.huge, math.huge, -math.huge, -math.huge, -math.huge
	for _, p in parts do
		local c, s = p._p.CFrame, p._p.Size
		for _, sx in { -0.5, 0.5 } do
			for _, sy in { -0.5, 0.5 } do
				for _, sz in { -0.5, 0.5 } do
					local w = inv * (c * Vector3.new(s.X * sx, s.Y * sy, s.Z * sz))
					mnx, mny, mnz = math.min(mnx, w.X), math.min(mny, w.Y), math.min(mnz, w.Z)
					mxx, mxy, mxz = math.max(mxx, w.X), math.max(mxy, w.Y), math.max(mxz, w.Z)
				end
			end
		end
	end
	local center = Vector3.new((mnx + mxx) / 2, (mny + mxy) / 2, (mnz + mxz) / 2)
	return R * CFrame.new(center), Vector3.new(mxx - mnx, mxy - mny, mxz - mnz)
end
local function modelPivot(m)
	local pp = primaryPart(m)
	if pp then return pp._p.CFrame * pp._p.PivotOffset end
	if m._pivotSet then return m._p.WorldPivot end
	local c = bbox(m, nil)
	return CFrame.new(c.Position)
end
local function getPivot(self)
	if isA(self, "BasePart") then return self._p.CFrame * self._p.PivotOffset end
	if isA(self, "Model") then return modelPivot(self) end
	return self._p.CFrame or CFrame.identity
end
local function checkCF(self, v, what)
	if Mock.cfHasNaN(v) then Mock.warn(string.format("NaN %s assigned to %s %q", what, self._def.name, fullName(self)), true) end
	if Mock.cfOrthoError(v) > 1e-3 then Mock.warn(string.format("non-orthonormal %s assigned to %s %q (err %.3g)", what, self._def.name, fullName(self), Mock.cfOrthoError(v)), true) end
end
local function setPartCF(part, v)
	checkCF(part, v, "CFrame")
	local before = part._p.CFrame
	part._p.CFrame = Mock.orthonormalize(v)
	for _, h in Mock.onSet do h(part, "CFrame", v, before) end
end

defClass("PVInstance", "Instance", {
	methods = {
		GetPivot = function(self) return getPivot(self) end,
		PivotTo = function(self, cf)
			if typeof(cf) ~= "CFrame" then error("Unable to cast " .. typeof(cf) .. " to CoordinateFrame", 2) end
			checkCF(self, cf, "pivot")
			if isA(self, "BasePart") then
				setPartCF(self, cf * self._p.PivotOffset:Inverse())
				return
			end
			if isA(self, "Model") then
				local old = modelPivot(self)
				local delta = cf * old:Inverse()
				for _, d in descendants(self) do
					if isA(d, "BasePart") then
						setPartCF(d, delta * d._p.CFrame)
					elseif isA(d, "Model") and d._pivotSet then
						d._p.WorldPivot = delta * d._p.WorldPivot
					end
				end
				if not primaryPart(self) then
					self._p.WorldPivot = cf
					self._pivotSet = true
				end
				return
			end
			self._p.CFrame = cf
		end,
	},
})

local function sizeSet(self, v)
	local x, y, z = v.X, v.Y, v.Z
	if Mock.isnan(x) or Mock.isnan(y) or Mock.isnan(z) then Mock.warn("NaN Size assigned to " .. self._p.Name) end
	if x < 0.001 or y < 0.001 or z < 0.001 then
		x, y, z = math.max(x, 0.001), math.max(y, 0.001), math.max(z, 0.001)
		self._sizeClamped = true
	end
	self._p.Size = Vector3.new(x, y, z)
end

defClass("BasePart", "PVInstance", {
	props = {
		CFrame = P("CFrame", CFrame.identity, { set = function(self, v) checkCF(self, v, "CFrame"); self._p.CFrame = Mock.orthonormalize(v) end }),
		Position = { type = "Vector3", get = function(self) return self._p.CFrame.Position end,
			set = function(self, v) local c = self._p.CFrame; self._p.CFrame = CFrame.new(v) * c.Rotation end },
		Size = P("Vector3", Vector3.new(4, 1, 2), { set = sizeSet }),
		PivotOffset = P("CFrame", CFrame.identity),
		Anchored = P("bool", false), CanCollide = P("bool", true), CanQuery = P("bool", true), CanTouch = P("bool", true),
		CastShadow = P("bool", true), Locked = P("bool", false), Massless = P("bool", false),
		Material = P("Enum:Material", Enum.Material.Plastic),
		Color = P("Color3", Color3.fromRGB(163, 162, 165)),
		Transparency = P("number", 0), Reflectance = P("number", 0),
		TopSurface = P("Enum:SurfaceType", Enum.SurfaceType.Smooth), BottomSurface = P("Enum:SurfaceType", Enum.SurfaceType.Smooth),
	},
	events = { "Touched" },
})
defClass("Part", "BasePart", { props = { Shape = P("Enum:PartType", Enum.PartType.Block) } })
defClass("MeshPart", "BasePart", { props = { MeshId = P("Content", ""), TextureID = P("Content", "") } })

local function scaleTo(self, s)
	if type(s) ~= "number" then error("Unable to cast " .. typeof(s) .. " to float", 2) end
	if s ~= s or s <= 0 then error("ScaleTo: scale factor must be greater than 0", 2) end
	local f = s / (self._scale or 1)
	local P0 = modelPivot(self)
	local inv = P0:Inverse()
	for _, d in descendants(self) do
		if isA(d, "BasePart") then
			local rel = inv * d._p.CFrame
			setPartCF(d, P0 * (CFrame.new(rel.Position * f) * rel.Rotation))
			sizeSet(d, d._p.Size * f)
			local po = d._p.PivotOffset
			d._p.PivotOffset = CFrame.new(po.Position * f) * po.Rotation
		elseif isA(d, "Attachment") then
			local c = d._p.CFrame
			d._p.CFrame = CFrame.new(c.Position * f) * c.Rotation
		elseif isA(d, "Model") then
			if d._pivotSet then
				local rel = inv * d._p.WorldPivot
				d._p.WorldPivot = P0 * (CFrame.new(rel.Position * f) * rel.Rotation)
			end
			d._scale = (d._scale or 1) * f
		end
	end
	self._scale = s
end

defClass("Model", "PVInstance", {
	props = {
		PrimaryPart = P("Instance", nil),
		WorldPivot = { type = "CFrame", get = function(self) return modelPivot(self) end,
			set = function(self, v) self._p.WorldPivot = v; self._pivotSet = true end },
	},
	methods = {
		GetBoundingBox = function(self)
			local pp = primaryPart(self)
			local orient = pp and pp._p.CFrame or (self._pivotSet and self._p.WorldPivot) or nil
			return bbox(self, orient)
		end,
		GetExtentsSize = function(self)
			local _, s = bbox(self, primaryPart(self) and primaryPart(self)._p.CFrame or nil)
			return s
		end,
		GetScale = function(self) return self._scale or 1 end,
		ScaleTo = scaleTo,
		GetPrimaryPartCFrame = function(self) local pp = primaryPart(self); return pp and pp._p.CFrame end,
	},
})
defClass("Workspace", "Model", { props = { CurrentCamera = P("Instance", nil), Gravity = P("number", 196.2) } })
defClass("Camera", "PVInstance", {
	props = {
		CFrame = P("CFrame", CFrame.new(0, 10, 30)),
		Focus = P("CFrame", CFrame.identity),
		FieldOfView = P("number", 70, { set = function(self, v) self._p.FieldOfView = math.clamp(v, 1, 120) end }),
		CameraType = P("Enum:CameraType", Enum.CameraType.Custom),
		CameraSubject = P("Instance", nil),
		ViewportSize = RO("Vector2", function() return Vector2.new(1280, 720) end),
	},
})
defClass("Attachment", "Instance", {
	props = {
		CFrame = P("CFrame", CFrame.identity),
		Position = { type = "Vector3", get = function(self) return self._p.CFrame.Position end,
			set = function(self, v) self._p.CFrame = CFrame.new(v) * self._p.CFrame.Rotation end },
		WorldPosition = RO("Vector3", function(self)
			local par = self._parent
			if par and isA(par, "BasePart") then return par._p.CFrame * self._p.CFrame.Position end
			Mock.warn("Attachment " .. self._p.Name .. " is not under a BasePart: WorldPosition is its local Position")
			return self._p.CFrame.Position
		end),
		WorldCFrame = RO("CFrame", function(self)
			local par = self._parent
			if par and isA(par, "BasePart") then return par._p.CFrame * self._p.CFrame end
			return self._p.CFrame
		end),
		Visible = P("bool", false),
	},
})
defClass("Folder", "Instance")
defClass("WeldConstraint", "Instance", { props = { Part0 = P("Instance", nil), Part1 = P("Instance", nil), Enabled = P("bool", true) } })
defClass("Decal", "Instance", { props = { Texture = P("Content", ""), Color3 = P("Color3", Color3.new(1, 1, 1)), Transparency = P("number", 0),
	Face = P("Enum:NormalId", Enum.NormalId.Front), ZIndex = P("int", 1) } })
defClass("Texture", "Decal")
defClass("SurfaceAppearance", "Instance", { props = { ColorMap = P("Content", "") } })
defClass("Humanoid", "Instance", { props = { HipHeight = P("number", 2) } })

-- ---------------------------------------------------------------------------------------------- sounds, lights, effects
Mock.soundLog = {}
defClass("Sound", "Instance", {
	props = {
		SoundId = P("Content", ""), PlaybackSpeed = P("number", 1), Volume = P("number", 0.5, { set = function(self, v) self._p.Volume = math.clamp(v, 0, 10) end }),
		Looped = P("bool", false), Playing = P("bool", false), TimePosition = P("number", 0),
	},
	methods = {
		Play = function(self)
			self._p.Playing = true
			table.insert(Mock.soundLog, { t = now, id = self._p.SoundId, speed = self._p.PlaybackSpeed, inst = self, inWorld = self:IsDescendantOf(game) })
		end,
		Stop = function(self) self._p.Playing = false end,
		Pause = function(self) self._p.Playing = false end,
		Resume = function(self) self._p.Playing = true end,
	},
	events = { "Ended" },
})
Mock.emitLog = {}
defClass("ParticleEmitter", "Instance", {
	props = {
		Texture = P("Content", "rbxasset://textures/particles/sparkles_main.dds"),
		Color = P("ColorSequence", ColorSequence.new(Color3.new(1, 1, 1))),
		LightEmission = P("number", 0), LightInfluence = P("number", 0),
		Size = P("NumberSequence", NumberSequence.new(1)), Transparency = P("NumberSequence", NumberSequence.new(0)),
		Lifetime = P("NumberRange", NumberRange.new(5, 10)), Speed = P("NumberRange", NumberRange.new(5)),
		Rotation = P("NumberRange", NumberRange.new(0)), RotSpeed = P("NumberRange", NumberRange.new(0)),
		SpreadAngle = P("Vector2", Vector2.zero), Acceleration = P("Vector3", Vector3.zero),
		Drag = P("number", 0), Rate = P("number", 20), Enabled = P("bool", true), ZOffset = P("number", 0),
		LockedToPart = P("bool", false), EmissionDirection = P("Enum:NormalId", Enum.NormalId.Top),
	},
	methods = {
		Emit = function(self, n)
			if type(n) ~= "number" then error("Unable to cast " .. typeof(n) .. " to int", 2) end
			table.insert(Mock.emitLog, { t = now, n = n, inst = self })
		end,
		Clear = function() end,
	},
})
defClass("Light", "Instance", { props = { Brightness = P("number", 1), Color = P("Color3", Color3.new(1, 1, 1)), Enabled = P("bool", true), Shadows = P("bool", false) } })
defClass("PointLight", "Light", { props = { Range = P("number", 8, { set = function(self, v) self._p.Range = math.clamp(v, 0, 60) end }) } })
defClass("Highlight", "Instance", {
	props = {
		Adornee = P("Instance", nil), DepthMode = P("Enum:HighlightDepthMode", Enum.HighlightDepthMode.AlwaysOnTop),
		FillColor = P("Color3", Color3.new(1, 0, 0)), FillTransparency = P("number", 0.5),
		OutlineColor = P("Color3", Color3.new(1, 1, 1)), OutlineTransparency = P("number", 0), Enabled = P("bool", true),
	},
})
defClass("PostEffect", "Instance", { props = { Enabled = P("bool", true) } })
defClass("ColorCorrectionEffect", "PostEffect", { props = { Brightness = P("number", 0), Contrast = P("number", 0), Saturation = P("number", 0),
	TintColor = P("Color3", Color3.new(1, 1, 1)) } })

-- ---------------------------------------------------------------------------------------------- GUI
defClass("GuiBase2d", "Instance", {
	props = {
		AbsoluteSize = RO("Vector2", function() return Vector2.new(100, 100) end),
		AbsolutePosition = RO("Vector2", function() return Vector2.zero end),
	},
})
defClass("LayerCollector", "GuiBase2d", { props = { Enabled = P("bool", true), ResetOnSpawn = P("bool", true),
	ZIndexBehavior = P("Enum:ZIndexBehavior", Enum.ZIndexBehavior.Sibling) } })
defClass("ScreenGui", "LayerCollector", { props = { IgnoreGuiInset = P("bool", false), DisplayOrder = P("int", 0) } })
defClass("BillboardGui", "LayerCollector", {
	props = {
		Adornee = P("Instance", nil), AlwaysOnTop = P("bool", false), LightInfluence = P("number", 1), Brightness = P("number", 1),
		Size = P("UDim2", UDim2.new()), SizeOffset = P("Vector2", Vector2.zero), StudsOffset = P("Vector3", Vector3.zero),
		StudsOffsetWorldSpace = P("Vector3", Vector3.zero), ExtentsOffset = P("Vector3", Vector3.zero),
		ExtentsOffsetWorldSpace = P("Vector3", Vector3.zero), MaxDistance = P("number", math.huge), ClipsDescendants = P("bool", false),
		Active = P("bool", false),
	},
})
defClass("GuiObject", "GuiBase2d", {
	props = {
		Size = P("UDim2", UDim2.new()), Position = P("UDim2", UDim2.new()), AnchorPoint = P("Vector2", Vector2.zero),
		BackgroundColor3 = P("Color3", Color3.fromRGB(163, 162, 165)), BackgroundTransparency = P("number", 0),
		BorderSizePixel = P("int", 1), BorderColor3 = P("Color3", Color3.fromRGB(27, 42, 53)), Visible = P("bool", true),
		ZIndex = P("int", 1), Rotation = P("number", 0), LayoutOrder = P("int", 0), ClipsDescendants = P("bool", false),
		Active = P("bool", false),
	},
})
defClass("Frame", "GuiObject")
defClass("TextLabel", "GuiObject", {
	props = {
		Text = P("string", "Label"), TextColor3 = P("Color3", Color3.fromRGB(27, 42, 53)), TextScaled = P("bool", false),
		TextSize = P("number", 14), Font = P("Enum:Font", Enum.Font.Legacy), TextStrokeColor3 = P("Color3", Color3.new(0, 0, 0)),
		TextStrokeTransparency = P("number", 1), TextTransparency = P("number", 0), TextWrapped = P("bool", false),
		TextXAlignment = P("Enum:TextXAlignment", Enum.TextXAlignment.Center), TextYAlignment = P("Enum:TextYAlignment", Enum.TextYAlignment.Center),
		RichText = P("bool", false),
	},
})
defClass("UIComponent", "Instance")
defClass("UIScale", "UIComponent", { props = { Scale = P("number", 1) } })
defClass("UICorner", "UIComponent", { props = { CornerRadius = P("UDim", UDim.new(0, 8)) } })
defClass("UIStroke", "UIComponent", { props = { Color = P("Color3", Color3.new(0, 0, 0)), Thickness = P("number", 1), Transparency = P("number", 0),
	ApplyStrokeMode = P("Enum:ApplyStrokeMode", Enum.ApplyStrokeMode.Contextual), Enabled = P("bool", true) } })

-- ---------------------------------------------------------------------------------------------- scripts / players / services
defClass("ModuleScript", "Instance")
defClass("Player", "Instance", { props = { Character = P("Instance", nil), UserId = P("number", 1), DisplayName = P("string", "Tester") } })
defClass("PlayerGui", "Instance")
defClass("ServiceProvider", "Instance")
defClass("DataModel", "ServiceProvider", {
	props = { Workspace = RO("Instance", function(self) return self:FindFirstChildOfClass("Workspace") end) },
	methods = {
		GetService = function(self, name)
			local s = self:FindFirstChildOfClass(name)
			if not s then error("'" .. tostring(name) .. "' is not a valid Service name", 2) end
			return s
		end,
	},
})
game = nil
defClass("Players", "Instance", { props = { LocalPlayer = RO("Instance", function(self) return self._p.LocalPlayer end) } })
defClass("Lighting", "Instance", { props = { Brightness = P("number", 2), ClockTime = P("number", 14) } })
defClass("ReplicatedStorage", "Instance")
defClass("StarterGui", "Instance")

local bindings = {}
Mock.unbindMisses = {}
defClass("RunService", "Instance", {
	methods = {
		BindToRenderStep = function(self, name, prio, fn)
			if type(name) ~= "string" then error("BindToRenderStep: name must be a string", 2) end
			if type(prio) ~= "number" then error("Unable to cast " .. typeof(prio) .. " to int", 2) end
			if type(fn) ~= "function" then error("BindToRenderStep: function expected", 2) end
			table.insert(bindings, { name = name, prio = prio, fn = fn, seq = #bindings + 1 })
		end,
		UnbindFromRenderStep = function(self, name)
			for i = #bindings, 1, -1 do
				if bindings[i].name == name then
					table.remove(bindings, i)
					return
				end
			end
			table.insert(Mock.unbindMisses, name)
		end,
		IsClient = function() return true end,
		IsServer = function() return false end,
		IsStudio = function() return false end,
	},
	events = { "RenderStepped", "Heartbeat", "Stepped", "PreRender", "PostSimulation" },
})
function Mock.bindings()
	local t = {}
	for _, b in bindings do table.insert(t, b.name) end
	return t
end

-- tweens
local active = {}
local tweenable = { number = true, int = true, bool = true, CFrame = true, Color3 = true, UDim = true, UDim2 = true, Vector2 = true, Vector3 = true }
local function interp(a, b, e)
	local t = typeof(b)
	if t == "number" then return a + (b - a) * e end
	if t == "boolean" then return e >= 1 and b or a end
	if t == "UDim" then return UDim.new(a.Scale + (b.Scale - a.Scale) * e, a.Offset + (b.Offset - a.Offset) * e) end
	return a:Lerp(b, e)
end
defClass("Tween", "Instance", {
	props = { PlaybackState = RO("EnumItem", function(self) return self._st.state end), Instance = RO("Instance", function(self) return self._st.inst end) },
	methods = {
		Play = function(self)
			local st = self._st
			if st.playing then return end
			for _, other in table.clone(active) do
				if other ~= self and other._st.inst == st.inst then
					for k in st.props do
						if other._st.props[k] ~= nil then
							other:Cancel()
							break
						end
					end
				end
			end
			st.start = now
			st.from = {}
			for k in st.props do st.from[k] = st.inst._p[k] end
			st.playing = true
			st.state = Enum.PlaybackState.Playing
			table.insert(active, self)
		end,
		Cancel = function(self)
			local st = self._st
			if not st.playing then return end
			st.playing = false
			st.state = Enum.PlaybackState.Cancelled
			local i = table.find(active, self)
			if i then table.remove(active, i) end
			fireIf(self, "Completed", Enum.PlaybackState.Cancelled)
		end,
		Pause = function(self) self:Cancel() end,
	},
	events = { "Completed" },
})
local function updateTweens()
	for _, tw in table.clone(active) do
		local st = tw._st
		if st.playing then
			local info = st.info
			local el = now - st.start - info.DelayTime
			if el >= 0 then
				local a = info.Time > 0 and math.min(el / info.Time, 1) or 1
				local e = Mock.ease(info.EasingStyle, info.EasingDirection, a)
				for k, goal in st.props do
					local ok, err = pcall(function() st.inst[k] = interp(st.from[k], goal, e) end)
					if not ok then Mock.recordError("tween set " .. k .. ": " .. tostring(err)) end
				end
				if a >= 1 then
					st.playing = false
					st.state = Enum.PlaybackState.Completed
					local i = table.find(active, tw)
					if i then table.remove(active, i) end
					fireIf(tw, "Completed", Enum.PlaybackState.Completed)
				end
			end
		end
	end
end
Mock.tweenLog = {}
defClass("TweenService", "Instance", {
	methods = {
		Create = function(self, inst, info, props)
			if not isInstance(inst) then error("Unable to cast value to Object", 2) end
			if typeof(info) ~= "TweenInfo" then error("Unable to cast value to TweenInfo", 2) end
			if type(props) ~= "table" then error("Unable to cast value to Dictionary", 2) end
			local r = resolved(inst._def)
			for k, v in props do
				local p = r.props[k]
				if not p then error(string.format("TweenService:Create no property named '%s' for object '%s'", tostring(k), inst._p.Name), 2) end
				if not tweenable[p.type] then error(string.format("TweenService:Create property named '%s' on object '%s' is not a data type that can be tweened", k, inst._p.Name), 2) end
				local want = (p.type == "int") and "number" or (p.type == "bool" and "boolean" or p.type)
				if typeof(v) ~= want then
					error(string.format("TweenService:Create property named '%s' cannot be tweened due to type mismatch (property is a '%s', but given type is '%s')", k, p.type, typeof(v)), 2)
				end
			end
			if info.RepeatCount ~= 0 or info.Reverses then Mock.warn("mock: tween repeat/reverse not simulated") end
			local tw = newInst("Tween")
			tw._st = { inst = inst, info = info, props = table.clone(props), playing = false, state = Enum.PlaybackState.Begin }
			table.insert(Mock.tweenLog, { t = now, inst = inst, props = props, info = info })
			return tw
		end,
		GetValue = function(self, a, style, dir) return Mock.ease(style, dir, a) end,
	},
})
defClass("Debris", "Instance", {
	methods = {
		AddItem = function(self, item, life)
			if not isInstance(item) then error("Unable to cast value to Object", 2) end
			schedule(life or 10, { fn = function() item:Destroy() end, internal = true })
		end,
	},
})
defClass("UserSettings", "ServiceProvider", {
	methods = {
		GetService = function(self, name)
			local s = self:FindFirstChildOfClass(name)
			if not s then error("'" .. tostring(name) .. "' is not a valid Service name", 2) end
			return s
		end,
	},
})
defClass("UserGameSettings", "Instance", { props = { ReducedMotion = P("bool", false) } })
defClass("GuiService", "Instance", { props = { ReducedMotionEnabled = P("bool", false) } })

Instance = {
	new = function(className, parent)
		local def = Classes[className]
		if not def or def.notCreatable then error("Unable to create an Instance of type \"" .. tostring(className) .. "\"", 2) end
		local i = newInst(className)
		for _, h in Mock.onNew do h(i, false) end
		if parent ~= nil then i.Parent = parent end
		return i
	end,
}
for _, n in { "Instance", "PVInstance", "BasePart", "GuiBase2d", "LayerCollector", "GuiObject", "UIComponent", "PostEffect", "Light",
	"ServiceProvider", "DataModel", "Workspace", "Players", "Lighting", "ReplicatedStorage", "RunService", "TweenService", "Debris",
	"UserSettings", "UserGameSettings", "GuiService", "Tween", "PlayerGui", "Player", "StarterGui" } do
	Classes[n].notCreatable = true
end

-- ---------------------------------------------------------------------------------------------- world
local userSettings
function UserSettings() return userSettings end

Mock.frameHooks = {}
function Mock.step()
	now += DT
	Mock.frame += 1
	local RunService = game:GetService("RunService")
	-- PreRender: bound functions in priority order, then RenderStepped
	local list = table.clone(bindings)
	table.sort(list, function(a, b) if a.prio ~= b.prio then return a.prio < b.prio end return a.seq < b.seq end)
	for _, b in list do
		local co = coroutine.create(b.fn)
		resume(co, DT)
		if coroutine.status(co) == "suspended" then Mock.recordError("render-step function " .. b.name .. " yielded") end
	end
	Mock.fire(RunService.RenderStepped, DT)
	Mock.fire(RunService.PreRender, DT)
	for _, h in Mock.frameHooks do h() end
	processQueue()
	updateTweens()
	Mock.fire(RunService.Stepped, now, DT)
	Mock.fire(RunService.Heartbeat, DT)
end
function Mock.advance(dt)
	local stop = now + dt
	while now < stop - 1e-9 do Mock.step() end
end
function Mock.advanceUntil(pred, maxT)
	local stop = now + (maxT or 60)
	while not pred() do
		if now >= stop then return false end
		Mock.step()
	end
	return true
end

-- require: ModuleScript instances carry their source in _source
local loaded = {}
function Mock.require(ms)
	if not isInstance(ms) or ms._def.name ~= "ModuleScript" then
		error("Attempted to call require with invalid argument(s).", 2)
	end
	if loaded[ms] ~= nil then return loaded[ms] end
	local fn, err = loadstring(ms._source, "=" .. ms._p.Name)
	if not fn then error("Module code did not compile: " .. tostring(err), 2) end
	local env = setmetatable({ script = ms, require = Mock.require }, { __index = G })
	setfenv(fn, env)
	local res = table.pack(fn())
	if res.n ~= 1 then error("Module code did not return exactly one value", 2) end
	loaded[ms] = res[1]
	return res[1]
end

-- builds a fresh DataModel (services, camera, player with PlayerGui). Clears bindings and tweens; the clock keeps going.
function Mock.newWorld()
	table.clear(bindings)
	table.clear(active)
	table.clear(queue)
	table.clear(Mock.errors)
	table.clear(Mock.warnings)
	table.clear(Mock.warnCount)
	table.clear(Mock.soundLog)
	table.clear(Mock.emitLog)
	table.clear(Mock.tweenLog)
	table.clear(Mock.unbindMisses)
	table.clear(Mock.onNew)
	table.clear(Mock.onSet)
	table.clear(Mock.onDestroy)
	table.clear(Mock.onParent)
	table.clear(Mock.frameHooks)
	local dm = newInst("DataModel")
	dm._p.Name = "Game"
	game = dm
	local function svc(c, name)
		local s = newInst(c)
		s._p.Name = name or c
		setParentRaw(s, dm)
		return s
	end
	local ws = svc("Workspace")
	workspace = ws
	svc("Players")
	svc("Lighting")
	svc("ReplicatedStorage")
	svc("RunService")
	svc("TweenService")
	svc("Debris")
	svc("StarterGui")
	svc("GuiService")
	local cam = newInst("Camera")
	cam._p.Name = "Camera"
	setParentRaw(cam, ws)
	ws._p.CurrentCamera = cam
	local plr = newInst("Player")
	plr._p.Name = "Tester"
	setParentRaw(plr, game:GetService("Players"))
	game:GetService("Players")._p.LocalPlayer = plr
	local pg = newInst("PlayerGui")
	pg._p.Name = "PlayerGui"
	setParentRaw(pg, plr)
	userSettings = newInst("UserSettings")
	local ugs = newInst("UserGameSettings")
	setParentRaw(ugs, userSettings)
	-- the default camera script: sets the camera every frame at RenderPriority.Camera
	Mock.camBase = CFrame.lookAt(Vector3.new(0, 12, 34), Vector3.new(0, 3, 0))
	cam._p.CFrame = Mock.camBase
	table.insert(bindings, { name = "cameraRenderUpdate", prio = Enum.RenderPriority.Camera.Value, seq = 0, fn = function()
		cam.CFrame = Mock.camBase
	end })
	return dm
end
