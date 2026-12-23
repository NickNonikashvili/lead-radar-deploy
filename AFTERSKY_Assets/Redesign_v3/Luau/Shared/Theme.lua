-- AFTERSKY v3 Theme (ModuleScript, ReplicatedStorage.Shared.Theme)
-- The v3 UI design system: rounded, modern, fantasy (design doc 10). Every value mirrors UI_Mockups/html/ui.css,
-- so the mockups are the visual spec and this module is how to build them in Roblox.
local rgb = Color3.fromRGB
local T = {}

T.Colors = {
	Glass = rgb(16, 18, 26), GlassAlpha = 0.26,          -- panel background: Color + BackgroundTransparency
	GlassStrong = rgb(13, 15, 22), GlassStrongAlpha = 0.10,
	Stroke = rgb(255, 255, 255), StrokeAlpha = 0.90,      -- UIStroke Transparency 0.90 (= 10% white)
	StrokeStrongAlpha = 0.80,
	Gold = rgb(243, 196, 110), GoldSoft = rgb(255, 230, 168), GoldDeep = rgb(184, 134, 47),
	Text = rgb(246, 242, 234), Muted = rgb(185, 180, 170), Dim = rgb(126, 122, 114),
	Health1 = rgb(255, 79, 115), Health2 = rgb(255, 154, 102),
	Energy1 = rgb(69, 211, 255), Energy2 = rgb(125, 134, 255),
	Will = rgb(197, 139, 255), Xp = rgb(255, 210, 92),
}
T.Grades = { Historical = rgb(255, 179, 71), Fable = rgb(156, 199, 255), ["God Tier"] = rgb(255, 241, 193),
	["Outer God"] = rgb(240, 240, 255) }                -- the ??? : a hairline white rim...
T.OuterGodBody = rgb(4, 4, 8)                          -- ...around starless black (a hole cut in the screen)
T.HiddenText = "???"                                   -- what others see for the ??? holder's name, level, star and stats
T.Rarity = {
	Common = rgb(170, 170, 178), Uncommon = rgb(92, 200, 110), Rare = rgb(70, 150, 255), Epic = rgb(176, 100, 255),
	Legendary = rgb(255, 160, 40), Mythic = rgb(255, 70, 80), Celestial = rgb(255, 226, 140),
}
T.Pvp = { Safe = rgb(110, 200, 120), On = rgb(255, 180, 70), Deadzone = rgb(240, 80, 70) }

-- Corner radii (UICorner.CornerRadius) at 1080p; scale with a UIScale on the ScreenGui
T.Radius = { XL = UDim.new(0, 28), L = UDim.new(0, 20), M = UDim.new(0, 14), S = UDim.new(0, 10), Pill = UDim.new(1, 0) }

-- Fonts: Merriweather (headings, UPPERCASE, wide tracking) + Builder Sans (body) are both in Roblox's font library
local function f(name, weight, style)
	local ok, font = pcall(function()
		return Font.fromName(name, weight or Enum.FontWeight.Regular, style or Enum.FontStyle.Normal)
	end)
	return ok and font or Font.fromEnum(Enum.Font.GothamMedium)
end
T.Fonts = {
	Heading = f("Merriweather", Enum.FontWeight.Heavy),
	Body = f("BuilderSans", Enum.FontWeight.Medium),
	BodyBold = f("BuilderSans", Enum.FontWeight.Bold),
	Number = f("BuilderSans", Enum.FontWeight.ExtraBold),
}
T.TextSize = { H1 = 30, H2 = 22, H3 = 18, Body = 16, Small = 13, Tiny = 11 }

-- Builders: small helpers so every panel/button looks the same
local function new(class, props, parent)
	local o = Instance.new(class)
	for k, v in pairs(props or {}) do
		o[k] = v
	end
	o.Parent = parent
	return o
end
T.new = new

-- A glass panel with a gold hairline + diamond on top (the "ornate" panel in the mockups)
function T.Panel(parent, props, ornate)
	local p = new("Frame", {
		BackgroundColor3 = T.Colors.Glass, BackgroundTransparency = T.Colors.GlassAlpha, BorderSizePixel = 0,
	}, parent)
	for k, v in pairs(props or {}) do
		p[k] = v
	end
	new("UICorner", { CornerRadius = T.Radius.XL }, p)
	new("UIStroke", { Color = T.Colors.Stroke, Transparency = T.Colors.StrokeAlpha, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, p)
	if ornate then
		local line = new("Frame", { Size = UDim2.new(1, -72, 0, 2), Position = UDim2.new(0, 36, 0, -1), BorderSizePixel = 0,
			BackgroundColor3 = T.Colors.GoldSoft, ZIndex = p.ZIndex + 1 }, p)
		new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.2, 0.1),
			NumberSequenceKeypoint.new(0.8, 0.1), NumberSequenceKeypoint.new(1, 1) }) }, line)
		local gem = new("Frame", { Size = UDim2.fromOffset(12, 12), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0.5, 0, 0, 0),
			Rotation = 45, BackgroundColor3 = T.Colors.GoldSoft, BorderSizePixel = 0, ZIndex = p.ZIndex + 2 }, p)
		new("UICorner", { CornerRadius = UDim.new(0, 2) }, gem)
	end
	return p
end

-- Pill buttons: "gold" (primary), "glass" (secondary), "danger"
function T.Button(parent, text, kind, props)
	local b = new("TextButton", {
		Text = text, FontFace = T.Fonts.BodyBold, TextSize = 16, AutoButtonColor = true, BorderSizePixel = 0,
		Size = UDim2.fromOffset(200, 52), TextColor3 = kind == "gold" and rgb(42, 28, 6) or T.Colors.Text,
		BackgroundColor3 = kind == "gold" and rgb(255, 255, 255) or (kind == "danger" and rgb(224, 74, 90) or rgb(255, 255, 255)),
		BackgroundTransparency = (kind == "gold" or kind == "danger") and 0 or 0.92,
	}, parent)
	for k, v in pairs(props or {}) do
		b[k] = v
	end
	new("UICorner", { CornerRadius = T.Radius.Pill }, b)
	new("UIStroke", { Color = kind == "gold" and rgb(255, 231, 166) or T.Colors.Stroke, Transparency = kind == "gold" and 0 or 0.8,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, b)
	if kind == "gold" then       -- the gradient multiplies with the background, so that stays white
		new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, rgb(255, 231, 166)),
			ColorSequenceKeypoint.new(0.55, rgb(240, 183, 85)), ColorSequenceKeypoint.new(1, rgb(200, 137, 46)) }) }, b)
	end
	return b
end

-- Key cap (control hints everywhere: "Q Dash", "T Race skill"...)
function T.KeyCap(parent, key)
	local k = new("TextLabel", { Text = key, FontFace = T.Fonts.BodyBold, TextSize = 13, TextColor3 = T.Colors.Text,
		BackgroundColor3 = rgb(255, 255, 255), BackgroundTransparency = 0.88, Size = UDim2.fromOffset(math.max(26, #key * 9 + 12), 26),
		BorderSizePixel = 0 }, parent)
	new("UICorner", { CornerRadius = UDim.new(0, 8) }, k)
	new("UIStroke", { Color = T.Colors.Stroke, Transparency = 0.8 }, k)
	return k
end

-- Inventory icon: the rarity cards in Art/Icons/cards are already framed; just round the ImageLabel to match
function T.ItemCard(parent, imageId, props)
	local i = new("ImageLabel", { Image = imageId, BackgroundTransparency = 1, Size = UDim2.fromOffset(96, 96), ScaleType = Enum.ScaleType.Fit }, parent)
	for k, v in pairs(props or {}) do
		i[k] = v
	end
	new("UICorner", { CornerRadius = UDim.new(0.19, 0) }, i)
	return i
end

return T
