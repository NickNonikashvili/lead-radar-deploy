--[[
	AFTERSKY UI · Theme
	"Ash and Starlight": the interface is ash; colour only comes from light, rarity and grade.

	Everything is drawn with native UI objects (Frame, UICorner, UIStroke, UIGradient, TextLabel).
	The PNG kit in UI/Kit is an optional upgrade: upload the images, paste the ids into Theme.Images
	and set Theme.UseImages = true. Empty ids always fall back to the native look.
]]

local Theme = {}

local function hex(s)
	s = string.gsub(s, "#", "")
	return Color3.fromRGB(tonumber(string.sub(s, 1, 2), 16), tonumber(string.sub(s, 3, 4), 16), tonumber(string.sub(s, 5, 6), 16))
end
Theme.hex = hex

-- ------------------------------------------------------------------ colours
Theme.Colors = {
	Ash950 = hex("0a0b0d"), Ash900 = hex("111215"), Ash850 = hex("16181b"), Ash800 = hex("1c1e22"),
	Ash700 = hex("272a2f"), Ash600 = hex("373a40"), Ash500 = hex("4f535a"), Ash400 = hex("787c83"), Ash300 = hex("a2a4a7"),
	Bone200 = hex("c9c3b6"), Bone100 = hex("e4dfd3"), Bone50 = hex("f4f1ea"),
	Line = hex("e4dfd3"), -- used with LineTransparency
	Black = Color3.new(0, 0, 0),
	White = Color3.new(1, 1, 1),

	-- light (the only saturated colours outside rarity/grade)
	Lantern = hex("ffd27a"), Amber = hex("ffb347"), Bronze = hex("cd7f32"), SilverBlue = hex("9cc7ff"),
	WhiteGold = hex("fff1c1"), Gold = hex("ffd447"), Star = hex("fff8e0"), Ember = hex("ff5a1f"),
	StarDust = hex("c9d8ff"), Void = hex("050505"), TitleGold = hex("d9c08f"),

	-- functional
	Health0 = hex("a83a2e"), Health1 = hex("dd5a43"), HealthChip = hex("e9d9c4"),
	Stamina0 = hex("bdb6a6"), Stamina1 = hex("efe9dc"),
	Posture0 = hex("d98a2b"), Posture1 = hex("ffb347"), Exposed = hex("fff1c1"),
	Xp0 = hex("c99a45"), Xp1 = hex("ffd27a"),
	Good = hex("86c08a"), Bad = hex("e0644a"), Hostile = hex("f2a08f"),
}

-- line alphas (transparency values for bone lines on ash)
Theme.Line = { Faint = 0.87, Normal = 0.78, Strong = 0.62 }
Theme.PanelTransparency = 0.1

-- ------------------------------------------------------------------ rarity (GDD section 9) and grade (section 2)
Theme.RarityOrder = { "Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Celestial" }
Theme.Rarity = {
	Common = { Color = hex("9a9a9a"), Text = hex("b4b4b4"), Mult = 1.00, Substats = 0, Sockets = 0 },
	Uncommon = { Color = hex("4caf50"), Text = hex("6cc970"), Mult = 1.15, Substats = 1, Sockets = 0 },
	Rare = { Color = hex("3d7bd9"), Text = hex("6a9cf0"), Mult = 1.35, Substats = 2, Sockets = 0 },
	Epic = { Color = hex("9b4dd6"), Text = hex("b47ae6"), Mult = 1.60, Substats = 3, Sockets = 1 },
	Legendary = { Color = hex("ff8c1a"), Text = hex("ffa54d"), Mult = 1.90, Substats = 4, Sockets = 2 },
	Mythic = { Color = hex("e0313b"), Text = hex("f05a62"), Mult = 2.30, Substats = 4, Sockets = 3, Glow = true },
	Celestial = { Color = hex("ffe9a8"), Text = hex("fff1c1"), Mult = 2.80, Substats = 5, Sockets = 3, Glow = true },
}

Theme.Grade = {
	Historical = { Color = hex("ffb347"), Edge = hex("cd7f32"), Label = "Historical", Mult = 1.0, Glyph = "\226\156\166" },
	Fable = { Color = hex("9cc7ff"), Edge = hex("6f9fdc"), Label = "Fable", Mult = 1.6, Glyph = "\226\152\190" },
	GodTier = { Color = hex("fff1c1"), Edge = hex("ffd447"), Label = "God Tier", Mult = 2.5, Glyph = "\226\156\180" },
	Unknown = { Color = hex("050505"), Edge = hex("ffffff"), Label = "???", Mult = 5.0, Glyph = "\226\151\143" },
}

-- ------------------------------------------------------------------ type (fonts that ship with Roblox)
local function family(name, weight, style)
	local ok, f = pcall(function()
		return Font.fromName(name, weight or Enum.FontWeight.Regular, style or Enum.FontStyle.Normal)
	end)
	if ok and f then
		return f
	end
	return Font.fromEnum(Enum.Font.GothamMedium)
end

Theme.Fonts = {
	Display = family("Oswald", Enum.FontWeight.Medium),
	DisplayBold = family("Oswald", Enum.FontWeight.SemiBold),
	UI = family("Montserrat", Enum.FontWeight.Medium),
	UISemi = family("Montserrat", Enum.FontWeight.SemiBold),
	UIBold = family("Montserrat", Enum.FontWeight.Bold),
	Lore = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	LoreRegular = family("Merriweather", Enum.FontWeight.Regular, Enum.FontStyle.Italic),
	Fallback = family("BuilderSans", Enum.FontWeight.Medium),
}

Theme.TextSize = { Caption = 11, Small = 12, Body = 14, Label = 15, H3 = 18, H2 = 24, H1 = 40, Number = 16 }

-- letter-spacing is not a TextLabel property: display caps are tracked with thin spaces (turn off if a font lacks them)
Theme.Tracking = true

-- ------------------------------------------------------------------ layout (pixels at the 1920x1080 reference, scaled by UIScale)
Theme.Space = { XS = 4, S = 8, M = 12, L = 16, XL = 24, XXL = 32, Huge = 48 }
Theme.Radius = { S = 3, M = 6, L = 10 }
Theme.Margin = { PC = 36, Phone = 24 }
Theme.Reference = Vector2.new(1920, 1080)
Theme.Scale = {
	Min = 0.55, -- never shrink the HUD below this
	Max = 1.5,
	TouchBoost = 1.25, -- phones: bigger hit targets (44 px+ after scaling)
	ConsoleBoost = 1.1, -- TV distance
	User = 1.0, -- Settings > HUD scale
}

-- ------------------------------------------------------------------ native glyph fallbacks (used when Theme.Images ids are empty)
Theme.Glyphs = {
	inventory = "\226\150\163", stats = "\226\172\161", skills = "\226\156\165", constellations = "\226\156\166",
	titles = "\226\157\150", journal = "\226\156\142", shop = "\226\152\133", forge = "\226\154\146", settings = "\226\154\153",
	vitality = "\226\153\165", strength = "\226\154\146", blade = "\226\154\148", marksman = "\226\158\182",
	stellar = "\226\156\166", agility = "\194\187", fortune = "\226\152\152",
	stardust = "\226\156\166", lock = "\226\128\162", plus = "+", minus = "\226\136\146", check = "\226\156\147",
	slot_mainhand = "\226\154\148", slot_offhand = "\226\155\168", slot_head = "\226\140\130", slot_chest = "\226\150\163",
	slot_cloak = "\226\150\189", slot_hands = "\226\151\167", slot_feet = "\226\150\130", slot_ring = "\226\151\175",
	slot_amulet = "\226\151\138", slot_relic = "\226\167\151", socket = "\226\151\134",
	flask = "\226\154\151", posture = "\226\155\168", exposed = "\226\156\150", hostile = "\226\154\148",
	haven = "\226\156\167", campfire = "\226\156\167", xp = "\226\152\133", passive = "\226\151\142", celestial = "\226\156\166",
}

-- ------------------------------------------------------------------ optional image kit (paste uploaded ids here)
-- Keys match UI/Kit paths. SliceCenter data lives in KitMap (generated from kit_map.json).
Theme.UseImages = false
Theme.Images = {
	["Frames/panel.png"] = "rbxassetid://0",
	["Frames/panel_glass.png"] = "rbxassetid://0",
	["Frames/button.png"] = "rbxassetid://0",
	["Frames/button_primary.png"] = "rbxassetid://0",
	["Frames/slot.png"] = "rbxassetid://0",
	["Frames/tooltip.png"] = "rbxassetid://0",
	["Frames/keycap.png"] = "rbxassetid://0",
	["Frames/focus_ring.png"] = "rbxassetid://0",
	["Bars/bar_track.png"] = "rbxassetid://0",
	["Bars/bar_fill.png"] = "rbxassetid://0",
	["Cooldown/cooldown_sheet_8x8.png"] = "rbxassetid://0",
	["Touch/touch_button.png"] = "rbxassetid://0",
	["Touch/touch_button_attack.png"] = "rbxassetid://0",
	["Touch/thumbstick_base.png"] = "rbxassetid://0",
	-- icons: "Icons/Menu/inventory.png", "Icons/Stats/vitality.png", "Icons/Slots/slot_head.png", "Icons/stardust.png" ...
	-- rarity frames: "Rarity/rarity_mythic.png" ... grade glyphs: "Grades/grade_fable.png" ...
}
-- Item and constellation art: id lookup by item id (server should send ids only for things the player owns).
Theme.ItemImages = {}
Theme.ConstellationImages = {}

function Theme.image(path)
	if not Theme.UseImages then
		return nil
	end
	local id = Theme.Images[path]
	if id == nil or id == "" or id == "rbxassetid://0" then
		return nil
	end
	return id
end

function Theme.iconPath(name)
	if name == "stardust" then
		return "Icons/stardust.png"
	end
	local stats = { vitality = true, strength = true, blade = true, marksman = true, stellar = true, agility = true, fortune = true }
	local menus = { inventory = true, stats = true, skills = true, constellations = true, titles = true, journal = true, shop = true, forge = true, settings = true, menu = true, close = true }
	if stats[name] then
		return "Icons/Stats/" .. name .. ".png"
	elseif menus[name] then
		return "Icons/Menu/" .. name .. ".png"
	elseif string.sub(name, 1, 5) == "slot_" or string.sub(name, 1, 6) == "socket" then
		return "Icons/Slots/" .. name .. ".png"
	elseif string.sub(name, 1, 3) == "sk_" or string.sub(name, 1, 3) == "pw_" then
		return "Icons/Skills/" .. name .. ".png"
	elseif string.sub(name, 1, 2) == "t_" then
		return "Icons/Input/" .. name .. ".png"
	end
	return "Icons/" .. name .. ".png"
end

-- ------------------------------------------------------------------ motion
Theme.Motion = {
	Fast = TweenInfo.new(0.12, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
	Normal = TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
	Slow = TweenInfo.new(0.45, Enum.EasingStyle.Sine, Enum.EasingDirection.Out),
}

return Theme
