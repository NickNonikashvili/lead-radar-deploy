--[[
	AFTERSKY UI · JournalMenu (GDD section 13)
	The journal stays empty until a mission has begun; then it writes one line in first person
	("I can hear bowling in the mountains."). No markers, no progress, no places to go: finished lines are
	struck through and keep their grade's star. Also: Chronicle Pages / Margin Notes kept in your Sky,
	Lamplighter Contracts (plain hunting jobs, so progress is fine) and your Remembered count.
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local JournalMenu = {
	Id = "journal", Title = "Journal", Action = "Journal",
	Subtitle = "Written in your own hand",
	DataKeys = { "Journal" },
}

local ui = {}
local ROMAN = { "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII" }
local PAPER_L = Color3.fromRGB(20, 18, 15)
local PAPER_R = Color3.fromRGB(26, 23, 19)

function JournalMenu.Build(content, ctx)
	local note = Util.panel({ Name = "Note", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(0, 240, 0, 140), Parent = content })
	Util.padding(16, 16, 16, 16, note)
	Util.text({ Text = "The journal never shows progress or places. A line appears when something has begun. Finished lines are struck through and keep their star.", TextSize = 12, TextColor3 = C.Ash300, TextWrapped = true, AutomaticSize = Enum.AutomaticSize.None, Size = UDim2.fromScale(1, 1), TextYAlignment = Enum.TextYAlignment.Top, Parent = note })
	local book = Util.new("Frame", { Name = "Book", BackgroundColor3 = PAPER_L, Position = UDim2.fromOffset(268, 0), Size = UDim2.new(1, -268, 1, 0), ClipsDescendants = true, Parent = content })
	Util.corner(6, book)
	Util.stroke(C.Line, 1, Theme.Line.Normal, book)
	local leftPage = Util.new("Frame", { Name = "Lines", BackgroundTransparency = 1, Size = UDim2.new(0.53, 0, 1, 0), Parent = book })
	Util.padding(44, 34, 44, 34, leftPage)
	Util.display("Lines", 16, C.Bone100, { Wide = true, Parent = leftPage })
	Util.caption("Written when something begins \194\183 never a map", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 4), TextSize = 9, Parent = leftPage })
	ui.lines = Util.new("ScrollingFrame", { BackgroundTransparency = 1, BorderSizePixel = 0, Position = UDim2.fromOffset(0, 36), Size = UDim2.new(1, 0, 1, -36), CanvasSize = UDim2.new(0, 0, 0, 0), AutomaticCanvasSize = Enum.AutomaticSize.Y, ScrollBarThickness = 3, ScrollBarImageColor3 = C.Ash500, Parent = leftPage })
	Util.list(Enum.FillDirection.Vertical, 0, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.lines)
	local spine = Util.new("Frame", { Name = "Spine", BackgroundColor3 = Color3.fromRGB(0, 0, 0), BorderSizePixel = 0, Position = UDim2.fromScale(0.53, 0), Size = UDim2.new(0, 2, 1, 0), Parent = book })
	Util.new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, Color3.new(0, 0, 0)), ColorSequenceKeypoint.new(0.5, Color3.fromRGB(42, 37, 29)), ColorSequenceKeypoint.new(1, Color3.new(0, 0, 0)) }), Parent = spine })
	local rightPage = Util.new("Frame", { Name = "Right", BackgroundColor3 = PAPER_R, BorderSizePixel = 0, Position = UDim2.new(0.53, 2, 0, 0), Size = UDim2.new(0.47, -2, 1, 0), Parent = book })
	Util.padding(40, 34, 40, 34, rightPage)
	ui.right = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = rightPage })
	Util.list(Enum.FillDirection.Vertical, 16, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.right)
end

function JournalMenu.Refresh(ctx)
	if not ui.lines then
		return
	end
	local D = ctx.DataProvider
	local j = D.Get("Journal")
	Util.clear(ui.lines, true)
	for i, l in ipairs(j.Lines) do
		local row = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, -8, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = i, Parent = ui.lines })
		Util.padding(0, 18, 0, 18, row)
		Util.new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 1), BackgroundColor3 = C.Line, BackgroundTransparency = 0.92, BorderSizePixel = 0, Parent = row })
		if l.Done then
			local g = Theme.Grade[l.Done]
			Util.text({ Text = g.Glyph, FontFace = Theme.Fonts.Fallback, TextSize = 18, TextColor3 = g.Color, Position = UDim2.fromOffset(0, 4), Parent = row })
		elseif l.New then
			local dot = Util.new("Frame", { BackgroundColor3 = C.Lantern, Position = UDim2.fromOffset(4, 10), Size = UDim2.fromOffset(8, 8), Parent = row })
			Util.corner(UDim.new(0.5, 0), dot)
		else
			Util.new("Frame", { BackgroundColor3 = C.Ash500, Rotation = 45, Position = UDim2.fromOffset(5, 11), Size = UDim2.fromOffset(6, 6), Parent = row })
		end
		local textCol = l.Done and C.Ash300 or C.Bone50
		local text = l.Done and ("<s>" .. l.Text .. "</s>") or l.Text
		local line = Util.text({ Text = text, RichText = true, FontFace = Theme.Fonts.Lore, TextSize = l.New and 22 or 18, TextColor3 = textCol, TextWrapped = true, Size = UDim2.new(1, -38, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, Position = UDim2.fromOffset(38, 0), Parent = row })
		line.LineHeight = 1.15
		Util.caption(l.Where .. " \194\183 " .. l.When, l.New and C.TitleGold or C.Ash400, { TextSize = 9, Position = UDim2.new(0, 38, 1, 6), Parent = row })
	end
	-- right page
	Util.clear(ui.right, true)
	local head = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 22), LayoutOrder = 1, Parent = ui.right })
	Util.display("Chronicle Pages", 16, C.Bone100, { Wide = true, Parent = head })
	local have = 0
	for i = 1, 12 do
		if j.Pages[i] then
			have = have + 1
		end
	end
	Util.number(have .. " / 12", 14, C.Bone100, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Parent = head })
	local grid = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 160), LayoutOrder = 2, Parent = ui.right })
	Util.new("UIGridLayout", { CellSize = UDim2.new(1 / 6, -9, 0, 74), CellPadding = UDim2.fromOffset(10, 10), SortOrder = Enum.SortOrder.LayoutOrder, Parent = grid })
	local featured = nil
	for i = 1, 12 do
		local pg = j.Pages[i]
		local cell = Util.new("TextButton", { Name = "Page" .. i, AutoButtonColor = false, Text = "", BackgroundColor3 = pg and C.SilverBlue or C.Black, BackgroundTransparency = pg and 0.92 or 0.8, LayoutOrder = i, Parent = grid })
		Util.corner(4, cell)
		local st = Util.stroke(pg and C.SilverBlue or C.Line, 1, pg and 0.6 or 0.92, cell)
		Util.text({ Text = ROMAN[i], FontFace = Theme.Fonts.LoreRegular, TextSize = 18, TextColor3 = pg and Color3.fromRGB(220, 234, 255) or C.Ash600, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, pg and 14 or 24), TextXAlignment = Enum.TextXAlignment.Center, Parent = cell })
		if pg then
			Util.caption(pg.Title, C.SilverBlue, { TextSize = 7, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 46), TextXAlignment = Enum.TextXAlignment.Center, Parent = cell })
			if pg.Excerpt then
				featured = { n = i, page = pg }
			end
			Util.selectable(cell, function(on)
				st.Transparency = on and 0.1 or 0.6
			end)
			cell.Activated:Connect(function()
				ctx.Toast("Page " .. ROMAN[i] .. ": " .. pg.Title .. " (from " .. pg.From .. ")")
			end)
		else
			cell.Selectable = false
		end
	end
	if featured then
		local card = Util.new("Frame", { BackgroundColor3 = C.SilverBlue, BackgroundTransparency = 0.95, Size = UDim2.new(1, 0, 0, 130), LayoutOrder = 3, Parent = ui.right })
		Util.corner(4, card)
		Util.stroke(C.SilverBlue, 1, 0.75, card)
		Util.padding(22, 18, 22, 18, card)
		Util.display("Page " .. ROMAN[featured.n] .. " \194\183 " .. featured.page.Title, 14, Color3.fromRGB(207, 226, 255), { Parent = card })
		Util.caption("From " .. featured.page.From, C.SilverBlue, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextSize = 8, Parent = card })
		Util.text({ Text = featured.page.Excerpt, FontFace = Theme.Fonts.Lore, TextSize = 17, TextColor3 = Color3.fromRGB(232, 238, 248), TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, Position = UDim2.fromOffset(0, 30), Parent = card })
	end
	local ch = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 22), LayoutOrder = 4, Parent = ui.right })
	Util.display("Lamplighter Contracts", 16, C.Bone100, { Wide = true, Parent = ch })
	Util.caption("Plain hunting jobs", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 4), TextSize = 9, Parent = ch })
	for i, c in ipairs(j.Contracts) do
		local r = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 24), LayoutOrder = 4 + i, Parent = ui.right })
		Util.text({ Text = c.Name, FontFace = Theme.Fonts.UIBold, TextSize = 13, TextColor3 = C.Bone100, Position = UDim2.fromOffset(0, 3), Parent = r })
		local tr = Util.new("Frame", { BackgroundColor3 = C.White, BackgroundTransparency = 0.92, BorderSizePixel = 0, AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -170, 0.5, 0), Size = UDim2.fromOffset(130, 4), Parent = r })
		Util.new("Frame", { BackgroundColor3 = C.Lantern, BorderSizePixel = 0, Size = UDim2.fromScale(c.Progress / c.Goal, 1), Parent = tr })
		Util.number(c.Progress .. " / " .. c.Goal, 13, C.Bone100, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, -90, 0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = r })
		Util.number(NumberFormat.short(c.Reward), 13, C.StarDust, { AnchorPoint = Vector2.new(1, 0.5), Position = UDim2.new(1, 0, 0.5, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = r })
	end
	local rem = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 22), LayoutOrder = 20, Parent = ui.right })
	Util.display("Remembered", 14, C.Bone100, { Wide = true, Parent = rem })
	Util.text({ Text = "Names written in your list \194\183 " .. j.Remembered, TextSize = 12, TextColor3 = C.Ash400, AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Parent = rem })
end

function JournalMenu.OnOpen(ctx)
	ctx.DataProvider.MarkJournalRead()
end

function JournalMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.Thumbstick2 } }, "Scroll" } }
	end
	return { { { kbm = Enum.UserInputType.MouseWheel }, "Scroll" } }
end

return JournalMenu
