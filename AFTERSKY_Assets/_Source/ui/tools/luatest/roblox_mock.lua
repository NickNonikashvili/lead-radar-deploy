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
os.clock = function() _clock = _clock + 0.016 return _clock end

ERRORS = {}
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
local CFMT = {}
CFMT.__mul = function(a, b) return CFrame.new(a.Position.X + (b.Position and b.Position.X or 0), a.Position.Y, a.Position.Z) end
CFrame = {
	new = function(x, y, z) local p = Vector3.new(x, y, z) return mk("CFrame", { Position = p, LookVector = Vector3.new(0, 0, -1) }, CFMT) end,
	lookAt = function(a, b) return mk("CFrame", { Position = a, LookVector = Vector3.new(0, 0, -1) }, CFMT) end,
}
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
	local s = { conns = {} }
	function s:Connect(fn)
		assert(type(fn) == "function", "Connect expects a function")
		local c = { fn = fn, Connected = true }
		function c:Disconnect() self.Connected = false end
		table.insert(s.conns, c)
		return c
	end
	function s:Fire(...)
		for _, c in ipairs(s.conns) do
			if c.Connected then
				local ok, err = pcall(c.fn, ...)
				if not ok then report(tostring(err)) end
			end
		end
	end
	function s:Wait() return nil end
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
	BasePart = { Part = 1, MeshPart = 1 },
	LuaSourceContainer = { Script = 1, LocalScript = 1, ModuleScript = 1 },
}
local EVENTS = { CharacterAdded = 1, Activated = 1, MouseEnter = 1, MouseLeave = 1, SelectionGained = 1, SelectionLost = 1, InputBegan = 1, InputEnded = 1, FocusLost = 1, MouseButton1Click = 1, MouseButton2Click = 1, MouseButton1Down = 1, MouseButton1Up = 1, Event = 1, Changed = 1 }
-- properties that exist on GuiObjects etc. (used to flag typos on set)
local KNOWN = {}
for p in string.gmatch([[Name Parent Size Position AnchorPoint Rotation Visible ZIndex LayoutOrder BackgroundColor3 BackgroundTransparency BorderSizePixel ClipsDescendants
AutomaticSize Active Selectable SelectionImageObject NextSelectionLeft NextSelectionRight NextSelectionUp NextSelectionDown SelectionGroup Text TextColor3 TextSize
FontFace TextXAlignment TextYAlignment TextTransparency TextWrapped TextScaled RichText TextTruncate LineHeight AutoButtonColor Image ImageColor3 ImageTransparency
ScaleType SliceCenter SliceScale ImageRectOffset ImageRectSize CornerRadius Color Thickness Transparency ApplyStrokeMode Rotation Offset Enabled PaddingLeft PaddingTop
PaddingRight PaddingBottom FillDirection Padding HorizontalAlignment VerticalAlignment SortOrder CellSize CellPadding Scale MinSize MaxSize ResetOnSpawn IgnoreGuiInset
ZIndexBehavior DisplayOrder ScreenInsets Adornee AlwaysOnTop LightInfluence MaxDistance StudsOffsetWorldSpace PlaceholderText PlaceholderColor3 ClearTextOnFocus
CanvasSize AutomaticCanvasSize ScrollBarThickness ScrollBarImageColor3 Ambient LightColor LightDirection CurrentCamera FieldOfView CFrame Anchored CanCollide Material
Range Archivable Jump SelectedObject AutoSelectGuiEnabled PreferredInput]], "%S+") do KNOWN[p] = true end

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
	function api:FindFirstChildWhichIsA(cn) for _, c in ipairs(children) do if c:IsA(cn) then return c end end return nil end
	function api:WaitForChild(name) return api.FindFirstChild(inst, name) or newInstance("Folder") end
	function api:IsA(cn) return cn == className or cn == "Instance" or (ISA[cn] ~= nil and ISA[cn][className] ~= nil) end
	function api:GetPropertyChangedSignal(p) return getEvent("prop_" .. p) end
	function api:Clone() local c = newInstance(className) for k, v in pairs(props) do if k ~= "Parent" then c[k] = v end end return c end
	function api:Fire(...) getEvent("Event"):Fire(...) end
	function api:GetBoundingBox() return CFrame.new(0, 3, 0), Vector3.new(4, 6, 2) end
	function api:ChangeState() end
	inst.__children = children
	inst.__props = props
	setmetatable(inst, {
		__index = function(t, k)
			if api[k] then return api[k] end
			if EVENTS[k] then return getEvent(k) end
			if props[k] ~= nil then return props[k] end
			if k == "AbsoluteSize" then return Vector2.new(1920, 1080) end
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
			if (k == "Size" or k == "Position") and typeof(v) ~= "UDim2" and className ~= "Part" and className ~= "BlurEffect" then report("bad " .. k .. " type " .. typeof(v) .. " on " .. className) end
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
uis.__props.GetStringForKeyCode = function(_, code) return string.len(code.Name) == 1 and code.Name or "" end
MockUIS = { began = uisBegan, ended = uisEnded, last = lastInput }
svc("TweenService").__props.Create = function(_, inst, info, props)
	assert(rawget(inst, "__instance"), "Tween target must be an Instance")
	assert(typeof(info) == "TweenInfo", "TweenInfo expected")
	return { Play = function() for k, v in pairs(props) do inst[k] = v end end, Cancel = function() end }
end
local cas = svc("ContextActionService")
MockActions = {}
cas.__props.BindActionAtPriority = function(_, name, fn, touch, prio, ...)
	assert(type(name) == "string" and type(fn) == "function" and type(prio) == "number", "BindActionAtPriority args")
	MockActions[name] = { fn = fn, inputs = { ... } }
end
cas.__props.BindAction = function(_, name, fn, touch, ...) MockActions[name] = { fn = fn, inputs = { ... } } end
cas.__props.UnbindAction = function(_, name) MockActions[name] = nil end
local gs = svc("GuiService")
gs.__props.Select = function(_, inst) assert(rawget(inst, "__instance"), "Select needs an Instance") end
gs.__props.IsTenFootInterface = function() return false end
svc("StarterGui").__props.SetCoreGuiEnabled = function() end
svc("Lighting")
svc("ReplicatedStorage")
svc("MarketplaceService").__props.PromptProductPurchase = function() end
local camera = newInstance("Camera")
camera.__props.ViewportSize = Vector2.new(1920, 1080)
camera.__props.WorldToViewportPoint = function(_, v) return Vector3.new(960, 540, 1), true end
svc("Workspace", function(s) s.__props.CurrentCamera = camera end)
MockCamera = camera

game = { GetService = function(_, name) local s = services[name] if not s then error("unknown service " .. tostring(name)) end return s end }
workspace = services.Workspace

-- ------------------------------------------------------------------ task
task = {
	spawn = function(fn, ...) local ok, err = pcall(fn, ...) if not ok then report(tostring(err)) end end,
	defer = function(fn, ...) local ok, err = pcall(fn, ...) if not ok then report(tostring(err)) end end,
	delay = function(t, fn, ...) table.insert(MockDelayed, { fn = fn, args = { ... } }) end,
	wait = function() return 0 end,
}
MockDelayed = {}

-- ------------------------------------------------------------------ module tree + require
-- SOURCES[path] = code (set from JS). Module objects mimic ModuleScripts: .Name, .Parent, children by name.
local function moduleObject(name, parent, path)
	local m = { __module = path, Name = name, __kids = {} }
	TYPE[m] = "Instance"
	setmetatable(m, { __index = function(t, k)
		if k == "Parent" then return parent end
		if k == "IsA" then return function(_, cn) return cn == "ModuleScript" end end
		local kid = rawget(t, "__kids")[k]
		if kid then return kid end
		error("module tree: no child '" .. tostring(k) .. "' under " .. name)
	end })
	return m
end
function MockBuildTree(paths)
	local root = moduleObject("AFTERSKY_UI", nil, nil)
	for _, path in ipairs(paths) do
		local node = root
		local parts = {}
		for p in string.gmatch(path, "[^/]+") do table.insert(parts, p) end
		for i, p in ipairs(parts) do
			local nm = string.gsub(p, "%.lua$", "")
			if i == #parts then
				node.__kids[nm] = moduleObject(nm, node, path)
			else
				if not node.__kids[nm] then node.__kids[nm] = moduleObject(nm, node, nil) end
				node = node.__kids[nm]
			end
		end
	end
	return root
end
local loaded = {}
local realRequire = require
function require(m)
	if type(m) == "table" and rawget(m, "__module") then
		local path = rawget(m, "__module")
		if loaded[path] ~= nil then return loaded[path] end
		local src = SOURCES[path]
		assert(src, "no source for " .. path)
		local env = setmetatable({ script = m }, { __index = _G })
		local chunk, err = load(src, "@" .. path, "t", env)
		if not chunk then error(err) end
		local result = chunk()
		loaded[path] = result
		return result
	end
	return realRequire(m)
end
function MockRunScript(path, scriptObj)
	local env = setmetatable({ script = scriptObj }, { __index = _G })
	local chunk, err = load(SOURCES[path], "@" .. path, "t", env)
	if not chunk then error(err) end
	chunk()
end
MockPlayerGui = playerGui
MockPlayer = player
