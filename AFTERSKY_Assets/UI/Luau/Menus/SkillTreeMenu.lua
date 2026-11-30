--[[
	AFTERSKY UI · SkillTreeMenu (GDD section 7)
	3 branches x 5 nodes (passive 10 ranks, skill 5 ranks, capstone 1 rank), taken top to bottom.
	Evolution (Lv 250, choose one: a fourth branch with a new skill), Starborn Art (Lv 2,500),
	and the endless Starpath once the tree is full (each rank costs 1 point, +1 every 100 ranks).
	Skills can be assigned to hotbar keys 1-4 from the detail panel.
]]

local Modules = script.Parent.Parent
local Theme = require(Modules.Theme)
local Util = require(Modules.Util)
local NumberFormat = require(Modules.NumberFormat)

local C = Theme.Colors
local SkillTreeMenu = {
	Id = "skills", Title = "Skill Tree", Action = "Skills",
	DataKeys = { "Skills" },
}

local ui = {}
local selected = { kind = "star", index = 1 } -- { kind = "node", branch, index } | { kind = "evo" } | { kind = "star", index }

local function nodeColors(node, available)
	if node.Rank >= node.Max then
		return C.Lantern, 0.25, true
	elseif node.Rank > 0 then
		return C.Bone100, 0.45, false
	elseif available then
		return C.Bone200, 0.65, false
	end
	return C.Ash500, 0.86, false
end

local function makeNode(parent, node, available, order, onClick)
	local kind = node.Kind
	local size = (kind == "Capstone") and 52 or ((kind == "Skill") and 58 or 50)
	local holder = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(170, size + 44), LayoutOrder = order, Parent = parent })
	local col, strokeT, maxed = nodeColors(node, available)
	local b = Util.new("TextButton", {
		Name = "Node", AutoButtonColor = false, Text = "", AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 0),
		Size = UDim2.fromOffset(size, size), BackgroundColor3 = maxed and Color3.fromRGB(48, 40, 26) or C.Ash900, Rotation = (kind == "Capstone") and 45 or 0, Parent = holder,
	})
	if kind == "Passive" then
		Util.corner(UDim.new(0.5, 0), b)
	elseif kind == "Skill" then
		Util.corner(10, b)
	else
		Util.corner(6, b)
	end
	local stroke = Util.stroke(col, 1.5, strokeT, b)
	local iconName = (kind == "Passive") and "passive" or ((kind == "Capstone") and "celestial" or (node.Icon or "sk_quickdraw"))
	Util.icon(iconName, kind == "Skill" and 30 or 24, col, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.new(0.5, 0, 0, size / 2), Parent = holder })
	if node.Assigned then
		Util.keycap(tostring(node.Assigned), 18, { AnchorPoint = Vector2.new(0, 0), Position = UDim2.new(0.5, size / 2 - 8, 0, -8), Parent = holder })
	end
	Util.text({ Text = node.Name, FontFace = Theme.Fonts.UIBold, TextSize = 12, TextColor3 = (node.Rank > 0) and C.Bone50 or C.Ash400, AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, size + 6), TextXAlignment = Enum.TextXAlignment.Center, Parent = holder })
	Util.number(string.format("%d / %d", node.Rank, node.Max), 12, maxed and C.Lantern or C.Ash400, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, size + 24), TextXAlignment = Enum.TextXAlignment.Center, Parent = holder })
	Util.selectable(b, function(on)
		stroke.Transparency = on and 0 or strokeT
		stroke.Color = on and C.Lantern or col
	end)
	b.Activated:Connect(onClick)
	return holder, b
end

function SkillTreeMenu.Build(content, ctx)
	ui.tree = Util.panel({ Name = "Tree", Size = UDim2.new(1, -428, 1, -168), Parent = content })
	Util.padding(24, 22, 24, 22, ui.tree)
	ui.columns = Util.new("Frame", { Name = "Columns", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = ui.tree })
	Util.list(Enum.FillDirection.Horizontal, 22, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Top, ui.columns)
	ui.detail = Util.panel({ Name = "Detail", AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), Size = UDim2.new(0, 400, 1, -168), Parent = content })
	Util.padding(24, 24, 24, 24, ui.detail)
	local sp = Util.panel({ Name = "Starpath", AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 146), Parent = content })
	Util.padding(18, 14, 18, 14, sp)
	local head = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 22), Parent = sp })
	Util.list(Enum.FillDirection.Horizontal, 12, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, head)
	Util.display("The Starpath", 14, C.Bone100, { LayoutOrder = 1, Wide = true, Parent = head })
	Util.caption("Endless ranks once the tree is full \194\183 cost +1 point every 100 ranks", C.Ash400, { LayoutOrder = 2, Parent = head })
	ui.stars = Util.new("Frame", { Name = "Stars", BackgroundTransparency = 1, Position = UDim2.fromOffset(0, 32), Size = UDim2.new(1, 0, 1, -32), Parent = sp })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, ui.stars)
end

function SkillTreeMenu.HeaderRight(holder, ctx)
	local s = ctx.DataProvider.Get("Skills")
	Util.list(Enum.FillDirection.Horizontal, 24, Enum.HorizontalAlignment.Right, Enum.VerticalAlignment.Center, holder)
	local pas = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(0, 44), AutomaticSize = Enum.AutomaticSize.X, LayoutOrder = 1, Parent = holder })
	Util.caption("Class passive", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextSize = 9, Parent = pas })
	Util.text({ Text = s.Passive, FontFace = Theme.Fonts.UISemi, TextSize = 12, TextColor3 = C.Bone200, AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 18), TextXAlignment = Enum.TextXAlignment.Right, Parent = pas })
	local pts = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(120, 48), LayoutOrder = 2, Parent = holder })
	ui.headerPoints = Util.number(tostring(s.Points), 30, C.Lantern, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextXAlignment = Enum.TextXAlignment.Right, Parent = pts })
	Util.caption("Skill points", C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 0, 34), TextSize = 9, Parent = pts })
end

local function treeFull(s)
	for _, br in ipairs(s.Branches) do
		for _, n in ipairs(br.Nodes) do
			if n.Rank < n.Max then
				return false
			end
		end
	end
	return true
end

function SkillTreeMenu.Refresh(ctx)
	local D = ctx.DataProvider
	local s = D.Get("Skills")
	SkillTreeMenu.HeaderTitle = s.Class
	SkillTreeMenu.Subtitle = s.Role
	if ui.headerPoints then
		ui.headerPoints.Text = tostring(s.Points)
	end
	local assigned = {}
	for slot, name in pairs(s.Assigned) do
		assigned[name] = slot
	end
	Util.clear(ui.columns, true)
	ui.firstNode = nil
	for bi, br in ipairs(s.Branches) do
		local col = Util.new("Frame", { Name = "Branch" .. bi, BackgroundTransparency = 1, Size = UDim2.fromOffset(200, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = bi * 2, Parent = ui.columns })
		Util.list(Enum.FillDirection.Vertical, 0, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Top, col)
		local head = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(200, 50), LayoutOrder = 0, Parent = col })
		Util.display(br.Name, 17, C.Bone100, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), TextXAlignment = Enum.TextXAlignment.Center, Wide = true, Parent = head })
		Util.caption(br.Sub, C.Ash400, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 0, 24), TextXAlignment = Enum.TextXAlignment.Center, TextSize = 9, Parent = head })
		for ni, node in ipairs(br.Nodes) do
			local available = (ni == 1) or (br.Nodes[ni - 1].Rank >= 1)
			node.Assigned = assigned[node.Name]
			local _, button = makeNode(col, node, available, ni * 2, function()
				selected = { kind = "node", branch = bi, index = ni }
				SkillTreeMenu.Refresh(ctx)
			end)
			if not ui.firstNode then
				ui.firstNode = button
			end
			if ni < #br.Nodes then
				Util.new("Frame", { BackgroundColor3 = C.Lantern, BackgroundTransparency = (br.Nodes[ni + 1].Rank > 0) and 0.35 or 0.85, BorderSizePixel = 0, Size = UDim2.fromOffset(2, 10), LayoutOrder = ni * 2 + 1, Parent = col })
			end
		end
		Util.new("Frame", { BackgroundColor3 = C.Line, BackgroundTransparency = Theme.Line.Faint, BorderSizePixel = 0, Size = UDim2.new(0, 1, 0, 620), LayoutOrder = bi * 2 + 1, Parent = ui.columns })
	end
	-- evolution column
	local evo = Util.new("Frame", { Name = "Evolution", BackgroundTransparency = 1, Size = UDim2.fromOffset(330, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = 20, Parent = ui.columns })
	Util.list(Enum.FillDirection.Vertical, 12, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, evo)
	Util.display("Evolution", 17, C.Bone100, { LayoutOrder = 0, Wide = true, Parent = evo })
	Util.caption("Lv " .. s.Evolution.Level .. " \194\183 choose one \194\183 4th branch", C.Ash400, { LayoutOrder = 1, TextSize = 9, Parent = evo })
	for i, opt in ipairs(s.Evolution.Options) do
		local chosen = (i == s.Evolution.Chosen)
		local card = Util.new("TextButton", { Name = "Option" .. i, AutoButtonColor = false, Text = "", BackgroundColor3 = chosen and C.Lantern or C.White, BackgroundTransparency = chosen and 0.92 or 0.985, Size = UDim2.new(1, 0, 0, chosen and 170 or 76), LayoutOrder = 1 + i, Parent = evo })
		Util.corner(5, card)
		local st = Util.stroke(chosen and C.Lantern or C.Line, 1, chosen and 0.4 or Theme.Line.Faint, card)
		Util.padding(16, 14, 16, 14, card)
		Util.display(opt.Name, 16, chosen and C.Lantern or C.Bone200, { Parent = card })
		Util.caption(chosen and "Chosen" or "Not chosen", chosen and C.TitleGold or C.Ash400, { AnchorPoint = Vector2.new(1, 0), Position = UDim2.fromScale(1, 0), TextSize = 9, Parent = card })
		Util.text({ Text = opt.Desc .. (chosen and "" or (" New skill: " .. opt.Skill.Name .. ".")), TextSize = 12, TextColor3 = chosen and C.Bone200 or C.Ash400, TextWrapped = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, Position = UDim2.fromOffset(0, 26), Parent = card })
		if chosen then
			opt.Skill.Assigned = assigned[opt.Skill.Name]
			local holder = makeNode(card, opt.Skill, true, 1, function()
				selected = { kind = "evo" }
				SkillTreeMenu.Refresh(ctx)
			end)
			holder.Position = UDim2.fromOffset(-20, 52)
		end
		Util.selectable(card, function(on)
			st.Transparency = on and 0.1 or (chosen and 0.4 or Theme.Line.Faint)
		end)
		card.Activated:Connect(function()
			selected = { kind = "evo" }
			SkillTreeMenu.Refresh(ctx)
		end)
	end
	local star = Util.new("Frame", { Name = "Starborn", BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 58), LayoutOrder = 10, Parent = evo })
	Util.corner(5, star)
	Util.new("UIStroke", { Color = C.WhiteGold, Thickness = 1, Transparency = 0.7, Parent = star })
	local unlocked = D.Get("Player").Level >= s.Starborn.Level
	Util.icon(unlocked and "celestial" or "lock", 18, unlocked and C.WhiteGold or C.Ash400, { Position = UDim2.fromOffset(16, 20), Parent = star })
	Util.display("Starborn Art \194\183 " .. s.Starborn.Name, 14, C.Bone200, { Position = UDim2.fromOffset(46, 10), Parent = star })
	Util.caption(unlocked and "Unlocked" or ("Unlocks at Lv " .. NumberFormat.commas(s.Starborn.Level)), C.Ash400, { Position = UDim2.fromOffset(46, 34), TextSize = 9, Parent = star })

	-- starpath
	Util.clear(ui.stars, true)
	local full = treeFull(s)
	for i, st in ipairs(s.Starpath) do
		local sel = (selected.kind == "star" and selected.index == i)
		local b = Util.new("TextButton", { Name = "Star_" .. st.Id, AutoButtonColor = false, Text = "", BackgroundColor3 = sel and C.Lantern or C.White, BackgroundTransparency = sel and 0.92 or 0.98, Size = UDim2.new(1 / #s.Starpath, -9, 1, -6), LayoutOrder = i, Parent = ui.stars })
		Util.corner(5, b)
		local stroke = Util.stroke(sel and C.Lantern or C.Line, 1, sel and 0.2 or Theme.Line.Faint, b)
		Util.icon("sparkle", 22, C.WhiteGold, { Position = UDim2.fromOffset(12, 30), Parent = b })
		Util.display(st.Name, 13, full and C.Bone100 or C.Ash400, { Position = UDim2.fromOffset(44, 12), Parent = b })
		Util.text({ Text = st.Per, FontFace = Theme.Fonts.UISemi, TextSize = 11, TextColor3 = C.Ash400, Position = UDim2.fromOffset(44, 34), Parent = b })
		local cap = st.Cap and NumberFormat.percent(st.Cap, 0) or "none"
		Util.number(string.format("Rank %s \194\183 cap %s \194\183 next %d pt", NumberFormat.commas(st.Rank), cap, D.StarpathCost(st.Rank)), 12, C.Bone200, { Position = UDim2.fromOffset(44, 54), Parent = b })
		Util.selectable(b, function(on)
			stroke.Transparency = on and 0.1 or (sel and 0.2 or Theme.Line.Faint)
		end)
		b.Activated:Connect(function()
			selected = { kind = "star", index = i }
			SkillTreeMenu.Refresh(ctx)
		end)
	end
	SkillTreeMenu._detail(ctx, s, full)
end

function SkillTreeMenu._detail(ctx, s, full)
	local D = ctx.DataProvider
	local d = ui.detail
	Util.clear(d, true)
	local list = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), Parent = d })
	Util.list(Enum.FillDirection.Vertical, 12, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Top, list)
	local function para(text, order, color)
		return Util.text({ Text = text, TextSize = 14, TextColor3 = color or C.Bone100, TextWrapped = true, RichText = true, Size = UDim2.new(1, 0, 0, 0), AutomaticSize = Enum.AutomaticSize.Y, LayoutOrder = order, Parent = list })
	end
	local actions = Util.new("Frame", { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, 44), Parent = d })
	Util.list(Enum.FillDirection.Horizontal, 10, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, actions)
	if selected.kind == "star" then
		local st = s.Starpath[selected.index]
		Util.caption("Selected \194\183 the Starpath", C.Ash400, { LayoutOrder = 1, Parent = list })
		Util.display(st.Name, 22, C.Bone50, { LayoutOrder = 2, Parent = list })
		Util.caption(st.Cap and ("Cap " .. NumberFormat.percent(st.Cap, 0)) or "Endless \194\183 no cap", C.TitleGold, { LayoutOrder = 3, TextSize = 10, Parent = list })
		para(string.format('Every rank adds <font color="#ffd27a">%s</font>. Each rank costs 1 point, plus 1 more for every 100 ranks.', st.Per), 4)
		para(string.format('Rank %s  \226\134\146  <font color="#ffd27a">%s</font>   \194\183   total %s  \226\134\146  <font color="#ffd27a">%s</font>   \194\183   cost %d pts',
			NumberFormat.commas(st.Rank), NumberFormat.commas(st.Rank + 1), NumberFormat.percent(st.Rank * st.PerValue, 1), NumberFormat.percent((st.Rank + 1) * st.PerValue, 1), D.StarpathCost(st.Rank)), 5, C.Bone200)
		if not full then
			para("Fill every node of your class tree first.", 6, C.Ash400)
		end
		Util.button("Learn \195\15110", "ghost", { Size = UDim2.new(0.4, -5, 1, 0), LayoutOrder = 1, Parent = actions }, function()
			local ok, msg = D.LearnStarpath(st.Id, 10)
			ctx.Toast(ok and ("+" .. msg .. " ranks") or msg, ok)
		end)
		local _, learn = Util.button("Learn \194\183 " .. D.StarpathCost(st.Rank) .. " pts", "primary", { Size = UDim2.new(0.6, -5, 1, 0), LayoutOrder = 2, Parent = actions }, function()
			local ok, msg = D.LearnStarpath(st.Id, 1)
			ctx.Toast(ok and (st.Name .. " rank " .. NumberFormat.commas(st.Rank)) or msg, ok)
		end)
		learn.SetEnabled(full and s.Points >= D.StarpathCost(st.Rank))
		return
	end
	local node, branchName, bi, ni
	if selected.kind == "evo" then
		local opt = s.Evolution.Options[s.Evolution.Chosen]
		node, branchName = opt.Skill, "Evolution \194\183 " .. opt.Name
	else
		bi, ni = selected.branch, selected.index
		node = s.Branches[bi].Nodes[ni]
		branchName = s.Branches[bi].Name
	end
	Util.caption("Selected \194\183 " .. branchName, C.Ash400, { LayoutOrder = 1, Parent = list })
	Util.display(node.Name, 22, C.Bone50, { LayoutOrder = 2, Parent = list })
	Util.caption(node.Kind .. " \194\183 " .. node.Max .. (node.Max == 1 and " rank" or " ranks"), C.TitleGold, { LayoutOrder = 3, TextSize = 10, Parent = list })
	para(node.Desc, 4)
	para(string.format("Rank %d / %d", node.Rank, node.Max), 5, C.Bone200)
	if node.Kind == "Skill" then
		Util.caption("Assign to hotbar", C.Ash400, { LayoutOrder = 6, Parent = list })
		local keys = Util.new("Frame", { BackgroundTransparency = 1, Size = UDim2.new(1, 0, 0, 34), LayoutOrder = 7, Parent = list })
		Util.list(Enum.FillDirection.Horizontal, 8, Enum.HorizontalAlignment.Left, Enum.VerticalAlignment.Center, keys)
		for slot = 1, 4 do
			local on = s.Assigned[slot] == node.Name
			Util.button(tostring(slot), on and "primary" or "secondary", { Size = UDim2.fromOffset(44, 34), LayoutOrder = slot, Parent = keys }, function()
				if node.Rank < 1 then
					ctx.Toast("Learn it first", false)
					return
				end
				D.AssignSkill(node.Name, slot)
				ctx.Toast(node.Name .. " on " .. slot)
			end)
		end
	end
	if bi then
		local _, learn = Util.button("Learn \194\183 1 pt", "primary", { Size = UDim2.new(1, 0, 1, 0), LayoutOrder = 1, Parent = actions }, function()
			local ok, msg = D.LearnNode(bi, ni)
			ctx.Toast(ok and (node.Name .. " " .. node.Rank .. " / " .. node.Max) or msg, ok)
		end)
		learn.SetEnabled(node.Rank < node.Max and s.Points > 0)
	end
end

function SkillTreeMenu.FirstSelection()
	return ui.firstNode
end

function SkillTreeMenu.Hints(mode)
	if mode == "Gamepad" then
		return { { { pad = { Enum.KeyCode.ButtonY } }, "Assign to hotbar" } }
	end
	return { { { kbm = { Enum.KeyCode.One, Enum.KeyCode.Two, Enum.KeyCode.Three, Enum.KeyCode.Four } }, "Assign skill (detail panel)" } }
end

return SkillTreeMenu
