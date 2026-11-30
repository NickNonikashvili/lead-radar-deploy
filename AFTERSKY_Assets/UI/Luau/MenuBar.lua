--[[
	AFTERSKY UI · MenuBar
	The always-visible row of menu buttons in the HUD (top-right). Every menu is one click / tap away and
	shows its keybind. On gamepad the row shows the Select button ("Menu"), which opens the menu wheel.
	Badges: unspent stat / skill points; a lantern dot on the Journal when a new line was written.
]]

local Theme = require(script.Parent.Theme)
local Util = require(script.Parent.Util)
local Input = require(script.Parent.Input)

local C = Theme.Colors
local MenuBar = {}
MenuBar.__index = MenuBar

MenuBar.Items = {
	{ Id = "inventory", Label = "Inventory", Short = "Bag", Action = "Inventory" },
	{ Id = "stats", Label = "Stats", Short = "Stats", Action = "Stats" },
	{ Id = "skills", Label = "Skill Tree", Short = "Skills", Action = "Skills" },
	{ Id = "constellations", Label = "Constellations", Short = "Sky", Action = "Constellations" },
	{ Id = "titles", Label = "Titles", Short = "Titles", Action = "Titles" },
	{ Id = "journal", Label = "Journal", Short = "Journal", Action = "Journal" },
	{ Id = "shop", Label = "Star Shop", Short = "Shop", Action = "Shop" },
	{ Id = "forge", Label = "Forge", Short = "Forge", Action = "Forge" },
	{ Id = "settings", Label = "Settings", Short = "Settings", Action = "Settings" },
}

function MenuBar.new(parent, onOpen)
	local self = setmetatable({}, MenuBar)
	self.onOpen = onOpen
	self.buttons = {}
	self.Instance = Util.new("Frame", { Name = "MenuBar", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 70), AutomaticSize = Enum.AutomaticSize.X, Parent = parent })
	Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Top, self.Instance)
	self.lead = Util.new("Frame", { Name = "PadLead", BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 44), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 0, Visible = false, Parent = self.Instance })
	Util.list(Enum.FillDirection.Horizontal, 6, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, self.lead)
	for i, item in ipairs(MenuBar.Items) do
		self:_makeButton(item, i)
	end
	self:Refresh()
	Input.Changed:Connect(function()
		self:Refresh()
	end)
	return self
end

function MenuBar:_makeButton(item, order)
	local b = Util.new("TextButton", {
		Name = "Menu_" .. item.Id, AutoButtonColor = false, Text = "", BorderSizePixel = 0,
		BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.4, Size = UDim2.fromOffset(44, 44), LayoutOrder = order, Parent = self.Instance,
	})
	Util.corner(Theme.Radius.M, b)
	local stroke = Util.stroke(C.Line, 1, Theme.Line.Normal, b)
	local icon = Util.icon(item.Id, 22, C.Bone100, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Parent = b })
	local keyHolder = Util.new("Frame", { Name = "Key", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, -8), Size = UDim2.fromOffset(0, 18), AutomaticSize = Enum.AutomaticSize.X, ZIndex = 3, Parent = b })
	local caption = Util.caption(item.Short or item.Label, C.Ash300, { Name = "Caption", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, 6), TextSize = 9, TextXAlignment = Enum.TextXAlignment.Center, Visible = false, Parent = b })
	local badge = Util.new("Frame", { Name = "Badge", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(1, -2, 0, 2), Size = UDim2.fromOffset(18, 18), AutomaticSize = Enum.AutomaticSize.X, BackgroundColor3 = C.Lantern, Visible = false, ZIndex = 4, Parent = b })
	Util.corner(UDim.new(0.5, 0), badge)
	Util.padding(4, 0, 4, 0, badge)
	local badgeText = Util.number("", 11, Color3.fromRGB(29, 20, 7), { Size = UDim2.fromScale(0, 1), AutomaticSize = Enum.AutomaticSize.X, TextXAlignment = Enum.TextXAlignment.Center, ZIndex = 5, Parent = badge })
	local dot = Util.new("Frame", { Name = "Dot", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -5, 0, 5), Size = UDim2.fromOffset(7, 7), BackgroundColor3 = C.Lantern, Visible = false, ZIndex = 4, Parent = b })
	Util.corner(UDim.new(0.5, 0), dot)
	local tip = Util.new("Frame", { Name = "Tooltip", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, 18), Size = UDim2.fromOffset(0, 26), AutomaticSize = Enum.AutomaticSize.X, BackgroundColor3 = C.Ash950, BackgroundTransparency = 0.08, Visible = false, ZIndex = 10, Parent = b })
	Util.corner(3, tip)
	Util.stroke(C.Line, 1, Theme.Line.Normal, tip)
	Util.padding(10, 0, 10, 0, tip)
	Util.display(item.Label, 12, C.Bone50, { Size = UDim2.fromScale(0, 1), AutomaticSize = Enum.AutomaticSize.X, ZIndex = 11, Parent = tip })
	local function focus(on)
		stroke.Color = on and C.Lantern or C.Line
		stroke.Transparency = on and 0.35 or Theme.Line.Normal
		b.BackgroundTransparency = on and 0.25 or 0.4
		if icon:IsA("ImageLabel") then
			icon.ImageColor3 = on and C.Lantern or C.Bone100
		else
			icon.TextColor3 = on and C.Lantern or C.Bone100
		end
		tip.Visible = on and Input.Mode == "KeyboardMouse"
	end
	Util.selectable(b, focus)
	b.Activated:Connect(function()
		if self.onOpen then
			self.onOpen(item.Id)
		end
	end)
	self.buttons[item.Id] = { button = b, keyHolder = keyHolder, caption = caption, badge = badge, badgeText = badgeText, dot = dot, item = item }
end

function MenuBar:Refresh()
	local mode = Input.Mode
	local size = (mode == "Touch") and 54 or 44
	for _, entry in pairs(self.buttons) do
		entry.button.Size = UDim2.fromOffset(size, size)
		for _, ch in ipairs(entry.keyHolder:GetChildren()) do
			ch:Destroy()
		end
		if mode == "KeyboardMouse" then
			local g = Input.Glyph(entry.item.Action, 18)
			g.Parent = entry.keyHolder
		end
		entry.caption.Visible = (mode == "Touch")
	end
	for _, ch in ipairs(self.lead:GetChildren()) do
		if not ch:IsA("UIListLayout") then
			ch:Destroy()
		end
	end
	self.lead.Visible = (mode == "Gamepad")
	if mode == "Gamepad" then
		local g = Input.Glyph("MenuWheel", 24)
		g.LayoutOrder = 1
		g.Parent = self.lead
		Util.caption("Menu", C.Bone100, { LayoutOrder = 2, Parent = self.lead })
	end
	self.Instance.UIListLayout.Padding = UDim.new(0, mode == "Touch" and 16 or 8)
end

-- badges: { stats = 12, skills = 4, journal = true }
function MenuBar:SetBadges(badges)
	for id, entry in pairs(self.buttons) do
		local v = badges[id]
		if type(v) == "number" and v > 0 then
			entry.badge.Visible = true
			entry.badgeText.Text = tostring(v)
			entry.dot.Visible = false
		elseif v == true then
			entry.badge.Visible = false
			entry.dot.Visible = true
		else
			entry.badge.Visible = false
			entry.dot.Visible = false
		end
	end
end

return MenuBar
