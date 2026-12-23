-- Minimal Roblox API mock for smoke-testing the AFTERSKY UI under a plain Lua VM (fengari, Lua 5.3).
-- It is permissive (any property can be set) but strict about calling missing methods, and records errors.

unpack = unpack or table.unpack
math.log10 = math.log10 or function(x) return math.log(x, 10) end
math.clamp = function(x, a, b)
	assert(type(x) == "number" and type(a) == "number" and type(b) == "number", "math.clamp expects numbers")
	if x < a then return a end
	if x > b then return b end
	return x
end
local _clock = 0
os.clock = function() return _clock end
os.time = os.time

ERRORS = {}
STATES = {}
function api_state(ev, s) ev("StateChanged"):Fire(nil, s) end
local ready = {}                       -- { at, co, args }
local function resume(co, ...)
	local ok, err = coroutine.resume(co, ...)
	if not ok then table.insert(ERRORS, tostring(err) .. "\n" .. debug.traceback(co)) end
end
local function schedule(at, co, ...) table.insert(ready, { at = at, co = co, args = { ... }, n = #ready }) end
function MockAdvance(seconds)
	local stop = _clock + seconds
	while true do
		local best, bi
		for i, r in ipairs(ready) do if r.at <= stop and (not best or r.at < best.at) then best, bi = r, i end end
		if not best then break end
		table.remove(ready, bi)
		_clock = math.max(_clock, best.at)
		resume(best.co, table.unpack(best.args))
	end
	_clock = stop
end
function warn(...) local t = {} for i, v in ipairs({ ... }) do t[i] = tostring(v) end table.insert(WARNINGS, table.concat(t, " ")) end
WARNINGS = {}

local function report(msg)
	table.insert(ERRORS, msg)
end

-- ------------------------------------------------------------------ typeof / datatypes
local TYPE = setmetatable({}, { __mode = "k" })
function typeof(v)
	if type(v) == "table" and TYPE[v] then return TYPE[v] end
	if type(v) == "table" and rawget(v, "__instance") then return "Instance" end
	return type(v)
end

local function mk(tname, t, mt)
	TYPE[t] = tname
	return setmetatable(t, mt)
end

local UDimMT = {}
UDim = { new = function(s, o) return mk("UDim", { Scale = s or 0, Offset = o or 0 }, UDimMT) end }
local UDim2MT = {}
UDim2MT.__add = function(a, b) return UDim2.new(a.X.Scale + b.X.Scale, a.X.Offset + b.X.Offset, a.Y.Scale + b.Y.Scale, a.Y.Offset + b.Y.Offset) end
UDim2 = {
	new = function(xs, xo, ys, yo)
		for _, n in ipairs({ xs or 0, xo or 0, ys or 0, yo or 0 }) do assert(type(n) == "number", "UDim2.new expects numbers") end
		return mk("UDim2", { X = UDim.new(xs, xo), Y = UDim.new(ys, yo) }, UDim2MT)
	end,
	fromScale = function(x, y) assert(type(x) == "number" and type(y) == "number", "UDim2.fromScale expects numbers") return UDim2.new(x, 0, y, 0) end,
	fromOffset = function(x, y) assert(type(x) == "number" and type(y) == "number", "UDim2.fromOffset expects numbers") return UDim2.new(0, x, 0, y) end,
}
local V2MT = {}
V2MT.__index = function(t, k) if k == "Magnitude" then return math.sqrt(t.X * t.X + t.Y * t.Y) end end
V2MT.__add = function(a, b) return Vector2.new(a.X + b.X, a.Y + b.Y) end
V2MT.__sub = function(a, b) return Vector2.new(a.X - b.X, a.Y - b.Y) end
V2MT.__div = function(a, b) if type(b) == "number" then return Vector2.new(a.X / b, a.Y / b) end return Vector2.new(a.X / b.X, a.Y / b.Y) end
V2MT.__mul = function(a, b) if type(b) == "number" then return Vector2.new(a.X * b, a.Y * b) end return Vector2.new(a.X * b.X, a.Y * b.Y) end
Vector2 = { new = function(x, y) return mk("Vector2", { X = x or 0, Y = y or 0 }, V2MT) end }
local V3MT = {}
V3MT.__index = function(t, k) if k == "Magnitude" then return math.sqrt(t.X * t.X + t.Y * t.Y + t.Z * t.Z) end end
V3MT.__add = function(a, b) return Vector3.new(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
V3MT.__sub = function(a, b) return Vector3.new(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
V3MT.__mul = function(a, b) if type(b) == "number" then return Vector3.new(a.X * b, a.Y * b, a.Z * b) end if type(a) == "number" then return Vector3.new(b.X * a, b.Y * a, b.Z * a) end return Vector3.new(a.X * b.X, a.Y * b.Y, a.Z * b.Z) end
Vector3 = { new = function(x, y, z) return mk("Vector3", { X = x or 0, Y = y or 0, Z = z or 0 }, V3MT) end }
V3MT.__div = function(a, b) return Vector3.new(a.X / b, a.Y / b, a.Z / b) end
V3MT.__unm = function(a) return Vector3.new(-a.X, -a.Y, -a.Z) end
local v3idx = V3MT.__index
V3MT.__index = function(t, k)
	if k == "Min" then return function(a, b) return Vector3.new(math.min(a.X, b.X), math.min(a.Y, b.Y), math.min(a.Z, b.Z)) end end
	if k == "Max" then return function(a, b) return Vector3.new(math.max(a.X, b.X), math.max(a.Y, b.Y), math.max(a.Z, b.Z)) end end
	return v3idx(t, k)
end
local CFMT = {}
local function cf(p, r) return mk("CFrame", { Position = p, r = r, LookVector = Vector3.new(-r[3], -r[6], -r[9]) }, CFMT) end
local function rot(r, v) return Vector3.new(r[1]*v.X+r[2]*v.Y+r[3]*v.Z, r[4]*v.X+r[5]*v.Y+r[6]*v.Z, r[7]*v.X+r[8]*v.Y+r[9]*v.Z) end
local I3 = { 1,0,0, 0,1,0, 0,0,1 }
CFMT.__index = function(t, k)
	if k == "Rotation" then return cf(Vector3.new(0, 0, 0), t.r) end
	if k == "Inverse" then return function(a) local r = a.r local q = { r[1],r[4],r[7], r[2],r[5],r[8], r[3],r[6],r[9] } return cf(-rot(q, a.Position), q) end end
	if k == "PointToObjectSpace" then return function(a, v) return (a:Inverse() * CFrame.new(v)).Position end end
end
CFMT.__mul = function(a, b)
	local o = {}
	for i = 0, 2 do for j = 0, 2 do o[i*3+j+1] = a.r[i*3+1]*b.r[j+1] + a.r[i*3+2]*b.r[j+4] + a.r[i*3+3]*b.r[j+7] end end
	return cf(rot(a.r, b.Position) + a.Position, o)
end
CFMT.__add = function(a, v) return cf(a.Position + v, a.r) end
CFrame = {
	new = function(x, y, z) if type(x) == "table" then return cf(x, I3) end return cf(Vector3.new(x, y, z), I3) end,
	Angles = function(x, y, z) local c, s2 = math.cos(y), math.sin(y) local cx, sx = math.cos(x), math.sin(x)
		return cf(Vector3.new(0, 0, 0), { 1,0,0, 0,cx,-sx, 0,sx,cx }) * cf(Vector3.new(0, 0, 0), { c,0,s2, 0,1,0, -s2,0,c }) end,
	lookAt = function(a) return cf(a, I3) end,
}
function ScaleOffset(c, k) return cf(c.Position * k, c.r) end
SENT = {}
local C3MT = {}
C3MT.__index = { Lerp = function(a, b, t) return Color3.new(a.R + (b.R - a.R) * t, a.G + (b.G - a.G) * t, a.B + (b.B - a.B) * t) end }
Color3 = {
	new = function(r, g, b) return mk("Color3", { R = r or 0, G = g or 0, B = b or 0 }, C3MT) end,
	fromRGB = function(r, g, b)
		assert(type(r) == "number" and type(g) == "number" and type(b) == "number", "Color3.fromRGB expects numbers")
		return Color3.new(r / 255, g / 255, b / 255)
	end,
}
local function isColor(c) return typeof(c) == "Color3" end
ColorSequenceKeypoint = { new = function(t, c) assert(isColor(c), "ColorSequenceKeypoint needs Color3") return mk("ColorSequenceKeypoint", { Time = t, Value = c }, {}) end }
ColorSequence = { new = function(a, b)
	if typeof(a) == "Color3" then assert(b == nil or isColor(b), "ColorSequence.new(c0, c1) needs Color3") return mk("ColorSequence", { a, b or a }, {}) end
	assert(type(a) == "table" and #a >= 2, "ColorSequence keypoints")
	for i, k in ipairs(a) do assert(typeof(k) == "ColorSequenceKeypoint", "keypoint " .. i) end
	assert(a[1].Time == 0 and a[#a].Time == 1, "ColorSequence must start at 0 and end at 1")
	return mk("ColorSequence", a, {})
end }
NumberSequenceKeypoint = { new = function(t, v) assert(type(t) == "number" and type(v) == "number", "NumberSequenceKeypoint numbers") return mk("NumberSequenceKeypoint", { Time = t, Value = v }, {}) end }
NumberSequence = { new = function(a, b)
	if type(a) == "number" then return mk("NumberSequence", { a, b or a }, {}) end
	assert(type(a) == "table" and #a >= 2, "NumberSequence keypoints")
	local last = -1
	for _, k in ipairs(a) do assert(k.Time > last, "NumberSequence times must increase") last = k.Time end
	assert(a[1].Time == 0 and a[#a].Time == 1, "NumberSequence must start at 0 and end at 1")
	assert(#a <= 20, "max 20 keypoints")
	return mk("NumberSequence", a, {})
end }
Rect = { new = function(a, b, c, d) return mk("Rect", { a, b, c, d }, {}) end }
TweenInfo = { new = function(...) return mk("TweenInfo", { ... }, {}) end }
Font = {
	fromName = function(n, w, s) assert(type(n) == "string", "Font.fromName name") return mk("Font", { Family = n, Weight = w, Style = s }, {}) end,
	fromEnum = function(e) return mk("Font", { Enum = e }, {}) end,
	new = function(f, w, s) return mk("Font", { Family = f }, {}) end,
}

-- ------------------------------------------------------------------ Enum
local enumCache = {}
local function enumItem(typeName, name)
	local key = typeName .. "." .. name
	if not enumCache[key] then
		local item = { Name = name, Value = 0 }
		TYPE[item] = "EnumItem"
		setmetatable(item, { __tostring = function() return "Enum." .. key end, __index = function(t, k) if k == "EnumType" then return Enum[typeName] end end })
		enumCache[key] = item
	end
	return enumCache[key]
end
local enumTypes = {}
Enum = setmetatable({}, { __index = function(_, typeName)
	if not enumTypes[typeName] then
		enumTypes[typeName] = setmetatable({}, { __index = function(_, name) return enumItem(typeName, name) end })
	end
	return enumTypes[typeName]
end })

-- ------------------------------------------------------------------ signals
local function Signal()
	local s = { conns = {}, waiting = {} }
	function s:Connect(fn)
		assert(type(fn) == "function", "Connect expects a function")
		local c = { fn = fn, Connected = true }
		function c:Disconnect() self.Connected = false end
		table.insert(s.conns, c)
		return c
	end
	function s:Once(fn) local c c = s:Connect(function(...) c:Disconnect() fn(...) end) return c end
	function s:Fire(...)
		for _, c in ipairs({ table.unpack(s.conns) }) do
			if c.Connected then resume(coroutine.create(c.fn), ...) end
		end
		local w = s.waiting
		s.waiting = {}
		for _, co in ipairs(w) do resume(co, ...) end
	end
	function s:Wait() table.insert(s.waiting, (coroutine.running())) return coroutine.yield() end
	return s
end
MockSignal = Signal

-- ------------------------------------------------------------------ instances
local ISA = {
	GuiObject = { Frame = 1, TextLabel = 1, TextButton = 1, ImageLabel = 1, ImageButton = 1, ScrollingFrame = 1, TextBox = 1, ViewportFrame = 1, CanvasGroup = 1 },
	GuiButton = { TextButton = 1, ImageButton = 1 },
	GuiBase2d = { Frame = 1, TextLabel = 1, TextButton = 1, ImageLabel = 1, ImageButton = 1, ScrollingFrame = 1, TextBox = 1, ViewportFrame = 1, ScreenGui = 1, BillboardGui = 1 },
	UIGridStyleLayout = { UIListLayout = 1, UIGridLayout = 1 },
	LayerCollector = { ScreenGui = 1, BillboardGui = 1, SurfaceGui = 1 },
	BasePart = { Part = 1, MeshPart = 1 }, BloomEffect = { BloomEffect = 1 },
	LuaSourceContainer = { Script = 1, LocalScript = 1, ModuleScript = 1 },
}
local EVENTS = { CharacterAdded = 1, Activated = 1, MouseEnter = 1, MouseLeave = 1, SelectionGained = 1, SelectionLost = 1, Destroying = 1, ChildAdded = 1, PlayerAdded = 1, PlayerRemoving = 1, Died = 1, OnServerEvent = 1, OnClientEvent = 1, WindowFocused = 1, StateChanged = 1, JumpRequest = 1, WindowFocusReleased = 1, InputChanged = 1, InputBegan = 1, InputEnded = 1, FocusLost = 1, MouseButton1Click = 1, MouseButton2Click = 1, MouseButton1Down = 1, MouseButton1Up = 1, Event = 1, Changed = 1 }
-- properties that exist on GuiObjects etc. (used to flag typos on set)
local KNOWN = {}
for p in string.gmatch([[Name Parent Size Position AnchorPoint Rotation Visible ZIndex LayoutOrder BackgroundColor3 BackgroundTransparency BorderSizePixel ClipsDescendants
AutomaticSize Active Selectable SelectionImageObject NextSelectionLeft NextSelectionRight NextSelectionUp NextSelectionDown SelectionGroup Text TextColor3 TextSize
FontFace TextXAlignment TextYAlignment TextTransparency TextWrapped TextScaled RichText TextTruncate LineHeight AutoButtonColor Image ImageColor3 ImageTransparency
ScaleType SliceCenter SliceScale ImageRectOffset ImageRectSize CornerRadius Color Thickness Transparency ApplyStrokeMode Rotation Offset Enabled PaddingLeft PaddingTop
PaddingRight PaddingBottom FillDirection Padding HorizontalAlignment VerticalAlignment SortOrder CellSize CellPadding Scale MinSize MaxSize ResetOnSpawn IgnoreGuiInset
ZIndexBehavior DisplayOrder ScreenInsets Adornee AlwaysOnTop LightInfluence MaxDistance StudsOffsetWorldSpace PlaceholderText PlaceholderColor3 ClearTextOnFocus
CanvasSize AutomaticCanvasSize ScrollBarThickness ScrollBarImageColor3 Ambient LightColor LightDirection CurrentCamera FieldOfView CFrame Anchored CanCollide Material
Range Archivable Jump Modal ClipToDeviceSafeArea GroupTransparency CanvasPosition Volume Looped SoundId SoundGroup FillDirectionMaxCells CharacterAutoLoads CameraMinZoomDistance CameraMaxZoomDistance GlobalShadows MouseDeltaSensitivity OnServerInvoke CanTouch CanQuery Massless Part0 Part1 PrimaryPart TextStrokeColor3 TextStrokeTransparency Health SelectedObject AutoSelectGuiEnabled PreferredInput]], "%S+") do KNOWN[p] = true end

local function newInstance(className)
	local props = { ClassName = className, Name = className, Archivable = true }
	if ISA.GuiObject[className] then
		props.ZIndex = 1
		props.Visible = true
		props.LayoutOrder = 0
		props.Rotation = 0
		props.BackgroundTransparency = 0
		props.Size = UDim2.new(0, 100, 0, 100)
		props.Position = UDim2.new(0, 0, 0, 0)
		props.TextSize = 14
		props.Selectable = false
		props.Active = true
	end
	if className == "ScreenGui" then props.Enabled = true end
	local children = {}
	local events = {}
	local inst = { __instance = true }
	local api = {}
	local function getEvent(k) if not events[k] then events[k] = Signal() end return events[k] end
	function api:Destroy()
		if props.Parent then
			local pc = props.Parent.__children
			for i, c in ipairs(pc) do if c == inst then table.remove(pc, i) break end end
		end
		props.Parent = nil
		for _, c in ipairs({ unpack(children) }) do c:Destroy() end
		getEvent("Destroying"):Fire()
	end
	function api:ClearAllChildren() for _, c in ipairs({ unpack(children) }) do c:Destroy() end end
	function api:GetChildren() return { unpack(children) } end
	function api:GetDescendants()
		local out = {}
		local function walk(list) for _, c in ipairs(list) do table.insert(out, c) walk(c.__children) end end
		walk(children)
		return out
	end
	function api:FindFirstChild(name, rec)
		for _, c in ipairs(children) do if c.Name == name then return c end end
		if rec then for _, c in ipairs(children) do local f = c:FindFirstChild(name, true) if f then return f end end end
		return nil
	end
	function api:FindFirstChildOfClass(cn) for _, c in ipairs(children) do if c.ClassName == cn then return c end end return nil end
	function api:FindFirstChildWhichIsA(cn, rec) for _, c in ipairs(rec and api.GetDescendants(inst) or children) do if c:IsA(cn) then return c end end return nil end
	function api:WaitForChild(name, t)
		local start = os.clock()
		while true do
			local f = api.FindFirstChild(inst, name)
			if f then return f end
			if os.clock() - start >= (t or 60) then if not t then error("infinite yield on " .. props.Name .. "." .. name) end return nil end
			task.wait(0.05)
		end
	end
	function api:IsA(cn) return cn == className or cn == "Instance" or (ISA[cn] ~= nil and ISA[cn][className] ~= nil) end
	function api:GetPropertyChangedSignal(p) return getEvent("prop_" .. p) end
	function api:Clone() local c = newInstance(className) for k, v in pairs(props) do if k ~= "Parent" then c[k] = v end end return c end
	function api:Fire(...) getEvent("Event"):Fire(...) end
	function api:GetBoundingBox() return CFrame.new(0, 3, 0), Vector3.new(4, 6, 2) end
	function api:ChangeState(s) props.__state = s table.insert(STATES, s.Name) api_state(getEvent, s) end
	function api:GetState() return props.__state or Enum.HumanoidStateType.Running end
	local attrs = {}
	function api:SetAttribute(k, v) assert(type(k) == "string", "attribute name") if attrs[k] ~= v then attrs[k] = v getEvent("attr_" .. k):Fire() end end
	function api:GetAttribute(k) return attrs[k] end
	function api:GetAttributeChangedSignal(k) return getEvent("attr_" .. k) end
	function api:GetFullName() return props.Name end
	function api:Play() end
	function api:Enable() self.__props.On = true end
	function api:Disable() self.__props.On = false end
	-- models
	function api:GetScale() return props.__scale or 1 end
	function api:GetPivot() return props.__pivot or CFrame.new(0, 0, 0) end
	function api:ScaleTo(v)
		local r, piv = v / api.GetScale(inst), api.GetPivot(inst)
		for _, p in ipairs(api.GetDescendants(inst)) do if p:IsA("BasePart") then p.__props.Size = p.Size * r p.__props.CFrame = piv * ScaleOffset(piv:Inverse() * p.CFrame, r) end end
		props.__scale = v
	end
	function api:PivotTo(cf)
		local d = cf * api.GetPivot(inst):Inverse()
		for _, p in ipairs(api.GetDescendants(inst)) do if p:IsA("BasePart") then p.__props.CFrame = d * p.CFrame end end
		props.__pivot = cf
	end
	-- remotes, both sides in one place
	function api:FireServer(...) table.insert(SENT, { props.Name, ... }) getEvent("OnServerEvent"):Fire(MockPlayer, ...) end
	function api:FireClient(p, ...) assert(p == MockPlayer, "FireClient needs the player") getEvent("OnClientEvent"):Fire(...) end
	function api:InvokeServer(...) assert(type(props.OnServerInvoke) == "function", props.Name .. " has no handler") return props.OnServerInvoke(MockPlayer, ...) end
	function api:LoadCharacter() MockSpawnCharacter() end
	function api:IsFriendsWith(id) return id == 7 end
	inst.__children = children
	inst.__props = props
	setmetatable(inst, {
		__index = function(t, k)
			if api[k] then return api[k] end
			if className == "Folder" then for _, c in ipairs(children) do if c.Name == k then return c end end end
			if EVENTS[k] then return getEvent(k) end
			if props[k] ~= nil then return props[k] end
			if k == "AbsoluteSize" then return MockCamera and MockCamera.ViewportSize or Vector2.new(1920, 1080) end
			if k == "AbsolutePosition" then return Vector2.new(0, 0) end
			if k == "ViewportSize" then return Vector2.new(1920, 1080) end
			for _, c in ipairs(children) do if c.Name == k then return c end end
			if k == "Text" then return "" end
			return nil
		end,
		__newindex = function(t, k, v)
			if k == "Parent" then
				if props.Parent then
					local pc = props.Parent.__children
					for i, c in ipairs(pc) do if c == inst then table.remove(pc, i) break end end
				end
				props.Parent = v
				if v then assert(rawget(v, "__instance"), "Parent must be an Instance") table.insert(v.__children, inst) end
				return
			end
			if not KNOWN[k] and not string.find(className, "Value") then
				report("unknown property set: " .. className .. "." .. tostring(k))
			end
			if (k == "TextSize" or k == "Thickness" or k == "ZIndex" or k == "LayoutOrder") and type(v) ~= "number" then report("bad " .. k .. " on " .. className) end
			if (k == "Size" or k == "Position") and typeof(v) ~= "UDim2" and className ~= "Part" and className ~= "MeshPart" and className ~= "BlurEffect" then report("bad " .. k .. " type " .. typeof(v) .. " on " .. className) end
			if className == "UIGradient" and k == "Color" then
				if typeof(v) ~= "ColorSequence" then report("UIGradient.Color must be ColorSequence") end
			elseif className == "UIGradient" and k == "Transparency" then
				if typeof(v) ~= "NumberSequence" then report("UIGradient.Transparency must be NumberSequence") end
			elseif (k == "BackgroundColor3" or k == "TextColor3" or k == "ImageColor3" or k == "Color") and typeof(v) ~= "Color3" then report("bad color " .. k .. " on " .. className .. ": " .. typeof(v)) end
			if k == "CornerRadius" and typeof(v) ~= "UDim" then report("CornerRadius must be UDim") end
			if (k == "Padding" or string.sub(k, 1, 7) == "Padding") and typeof(v) ~= "UDim" then report(k .. " must be UDim") end
			if k == "Text" and type(v) ~= "string" then report("Text must be a string on " .. className .. ": " .. type(v)) end
			if k == "FontFace" and typeof(v) ~= "Font" then report("FontFace must be Font") end
			if k == "AnchorPoint" and typeof(v) ~= "Vector2" then report("AnchorPoint must be Vector2") end
			props[k] = v
			if events["prop_" .. k] then events["prop_" .. k]:Fire() end
		end,
		__tostring = function() return props.Name end,
	})
	TYPE[inst] = "Instance"
	return inst
end
Instance = { new = function(cn, parent) local i = newInstance(cn) if parent then i.Parent = parent end return i end }
MockNewInstance = newInstance

-- ------------------------------------------------------------------ services
local services = {}
local function svc(name, setup)
	local s = newInstance(name)
	if setup then setup(s) end
	services[name] = s
	return s
end
local playerGui = newInstance("PlayerGui")
local player = newInstance("Player")
rawset(player, "__x", 1)
player.__props.Name = "Wren"
player.__props.PlayerGui = playerGui
player.__children[#player.__children + 1] = playerGui
playerGui.__props.Parent = player
playerGui.__props.Name = "PlayerGui"
svc("Players", function(s) s.__props.LocalPlayer = player end)
local heartbeat = Signal()
svc("RunService", function(s) s.__props.Heartbeat = heartbeat s.__props.RenderStepped = Signal() end)
MockHeartbeat = heartbeat
local uisBegan, uisEnded, lastInput = Signal(), Signal(), Signal()
svc("UserInputService", function(s)
	s.__props.InputBegan = uisBegan
	s.__props.InputEnded = uisEnded
	s.__props.LastInputTypeChanged = lastInput
	s.__props.KeyboardEnabled = true
	s.__props.MouseEnabled = true
	s.__props.TouchEnabled = false
	s.__props.GamepadEnabled = false
	rawset(s, "GetLastInputType", function() return Enum.UserInputType.Keyboard end)
end)
local uis = services.UserInputService
-- methods need to be reachable through __index: put them in props as functions
uis.__props.GetLastInputType = function() return Enum.UserInputType.Keyboard end
uis.__props.GetImageForKeyCode = function(_, code) assert(typeof(code) == "EnumItem", "GetImageForKeyCode needs a KeyCode") return "rbxasset://textures/ui/Controls/" .. code.Name .. ".png" end
uis.__props.GetFocusedTextBox = function() return nil end
uis.__props.GetMouseLocation = function() return Vector2.new(0, 0) end
uis.__props.PreferredInput = Enum.PreferredInput.KeyboardAndMouse
uis.__props.WindowFocusReleased = nil
uis.__props.GetStringForKeyCode = function(_, code) return string.len(code.Name) == 1 and code.Name or "" end
MockUIS = { began = uisBegan, ended = uisEnded, last = lastInput }
TweenInfo.new = function(t, ...) assert(type(t) == "number", "TweenInfo time") return setmetatable({ Time = t, __ti = true }, {}) end
svc("TweenService").__props.Create = function(_, inst, info, props)
	assert(rawget(inst, "__instance"), "Tween target must be an Instance")
	assert(info.__ti, "TweenInfo expected")
	local tw = { Completed = Signal() }
	function tw:Play() task.delay(info.Time, function() for k, v in pairs(props) do inst[k] = v end tw.Completed:Fire() end) end
	function tw:Cancel() end
	return tw
end
local cas = svc("ContextActionService")
MockActions = {}
cas.__props.BindActionAtPriority = function(_, name, fn, touch, prio, ...)
	assert(type(name) == "string" and type(fn) == "function" and type(prio) == "number", "BindActionAtPriority args")
	MockActions[name] = { fn = fn, inputs = { ... } }
end
cas.__props.BindAction = function(_, name, fn, touch, ...) MockActions[name] = { fn = fn, inputs = { ... } } end
cas.__props.SetTitle = function() end
cas.__props.UnbindAction = function(_, name) MockActions[name] = nil end
local gs = svc("GuiService")
gs.__props.Select = function(_, inst) assert(rawget(inst, "__instance"), "Select needs an Instance") end
gs.__props.IsTenFootInterface = function() return false end
svc("StarterGui").__props.SetCoreGuiEnabled = function() end
svc("Lighting")
svc("ReplicatedStorage")
svc("ReplicatedFirst").__props.RemoveDefaultLoadingScreen = function() end
svc("SoundService").__props.PlayLocalSound = function() end
svc("ContentProvider").__props.PreloadAsync = function() end
svc("ServerScriptService")
svc("ServerStorage")
svc("HapticService").__props.IsVibrationSupported = function() return true end
services.HapticService.__props.SetMotor = function(_, _, _, v) VIBRATED = math.max(VIBRATED or 0, v) end
svc("SocialService").__props.CanSendGameInviteAsync = function() return true end
services.SocialService.__props.PromptGameInvite = function() INVITED = true end
local tags = {}
local cs = svc("CollectionService")
cs.__props.GetTagged = function(_, t) return tags[t] or {} end
cs.__props.AddTag = function(_, i, t) tags[t] = tags[t] or {} table.insert(tags[t], i) end
local tagSignal = Signal()
cs.__props.GetInstanceAddedSignal = function() return tagSignal end
services.Players.__props.GetPlayers = function() return { player } end
player.__props.DisplayName = "Wren"
player.__props.UserId = 1
player.__props.Parent = services.Players
svc("MarketplaceService").__props.PromptProductPurchase = function() end
local camera = newInstance("Camera")
camera.__props.ViewportSize = Vector2.new(1920, 1080)
camera.__props.WorldToViewportPoint = function(_, v) return Vector3.new(960, 540, 1), true end
svc("Workspace", function(s) s.__props.CurrentCamera = camera end)
camera.__props.CFrame = CFrame.new(0, 5, 10)
MockCamera = camera

game = { GetService = function(_, name) local s = services[name] if not s then error("unknown service " .. tostring(name)) end return s end }
workspace = services.Workspace

-- ------------------------------------------------------------------ task
task = {
	spawn = function(fn, ...) resume(coroutine.create(fn), ...) end,
	defer = function(fn, ...) schedule(_clock, coroutine.create(fn), ...) end,
	delay = function(t, fn, ...) schedule(_clock + t, coroutine.create(fn), ...) end,
	wait = function(t) schedule(_clock + math.max(t or 0, 0.016), (coroutine.running())) coroutine.yield() return t end,
}
MockDelayed = {}


local loaded, realRequire = {}, require
function MockScript(class, name, parent, path)
	local i = newInstance(class) i.__props.Name = name i.__props.__path = path i.Parent = parent return i
end
local function chunkOf(i)
	local path = i.__props.__path
	local env = setmetatable({ script = i }, { __index = _G })
	local chunk, err = load(assert(SOURCES[path], "no source " .. tostring(path)), "@" .. path, "t", env)
	if not chunk then error(err) end
	return chunk
end
function require(m)
	if type(m) == "table" and rawget(m, "__instance") then
		if m.__props.__fake then return m.__props.__fake end
		if loaded[m] == nil then loaded[m] = chunkOf(m)() end
		return loaded[m]
	end
	return realRequire(m)
end
function MockRun(i) task.spawn(chunkOf(i)) end
MockPlayerGui, MockPlayer, MockServices = playerGui, player, services
function UserSettings() return { GetService = function() return { SavedQualityLevel = { Value = 0 } } end } end
CHARACTERS = 0
function MockSpawnCharacter()
	CHARACTERS = CHARACTERS + 1
	local old = player.Character
	if old then old:Destroy() end
	local c = newInstance("Model") c.__props.Name = "Wren"
	local r = newInstance("Part") r.__props.Name = "HumanoidRootPart" r.__props.Size = Vector3.new(2, 2, 1) r.__props.CFrame = CFrame.new(0, 3, 0) r.Parent = c
	local h = newInstance("Humanoid") h.__props.Health = 100 h.__props.Name = "Humanoid" h.Parent = c
	c.Parent = services.Workspace
	player.__props.Character = c
	player.CharacterAdded:Fire(c)
end
