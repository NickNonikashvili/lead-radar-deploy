-- AFTERSKY MainMenu (ModuleScript, StarterPlayerScripts.AfterskyUI.MainMenu)
-- The title screen. It uses the loading screen's own background (LoadingConfig), so loading turns into the menu without a cut.
--   MainMenu.Open({ FirstJoin = true })   -- returns when the player presses Begin or Continue
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local SocialService = game:GetService("SocialService")
local SoundService = game:GetService("SoundService")
local K = require(script.Parent.UIKit)
local Flow = require(script.Parent.GameFlow)
local Settings = require(script.Parent.SettingsMenu)
local Pages = require(script.Parent.Pages)
local Dialog = require(script.Parent.Dialog)
local Toasts = require(script.Parent.Toasts)
local Shared = RS:WaitForChild("Shared")
local Theme = require(Shared:WaitForChild("Theme"))
local Info = require(Shared:WaitForChild("GameInfo"))
local player = Players.LocalPlayer
local C = Theme.Colors
local rgb = Color3.fromRGB
local M = {}
M.MusicId = "rbxassetid://0"           -- the title theme (loops)

local function loadingConfig()
	local s = ReplicatedFirst:FindFirstChild("AfterskyLoading")
	local m = s and s:FindFirstChild("LoadingConfig")
	return m and require(m) or { Images = {} }
end
local function has(id)
	return type(id) == "string" and id ~= "" and id ~= "rbxassetid://0"
end

local function remote(name)
	local r = RS:FindFirstChild("Remotes")
	return r and r:FindFirstChild(name)
end

local function hours(seconds)
	local h = math.floor(seconds / 3600)
	return h > 0 and (h .. " h " .. math.floor(seconds % 3600 / 60) .. " min") or (math.floor(seconds / 60) .. " min")
end

-- level, star and resting place: a returning player sees where they left off
local function card(screen, data)
	local phone = screen.Phone
	local p = K.Panel(screen.Front, { Name = "Traveler", AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, phone and -20 or -72, 1, phone and -16 or -72),
		Size = UDim2.fromOffset(phone and 300 or 400, phone and 150 or 188) }, true)
	local x = phone and 20 or 30
	K.Text(p, player.DisplayName, "H2", { Position = UDim2.fromOffset(x, phone and 14 or 22), Size = UDim2.new(1, -x * 2, 0, 32), TextTruncate = Enum.TextTruncate.AtEnd })
	K.Text(p, "Level " .. K.Number(data.Level or 1) .. (data.Race and ("  ·  " .. data.Race) or ""), "Body", { Position = UDim2.fromOffset(x, phone and 46 or 58), TextColor3 = C.Muted })
	local grade = Theme.Grades[data.StarGrade or ""] or C.GoldSoft
	K.Text(p, data.Star or "No star yet", "Bold", { Position = UDim2.fromOffset(x, phone and 74 or 94), TextColor3 = grade, TextTruncate = Enum.TextTruncate.AtEnd, Size = UDim2.new(1, -x * 2, 0, 26) })
	K.Text(p, "Resting at " .. (data.Campfire or "the first campfire"), "Small", { Position = UDim2.fromOffset(x, phone and 100 or 124), TextColor3 = C.Muted })
	if not phone then
		K.Text(p, hours(data.PlayTime or 0) .. " in this world", "Small", { Position = UDim2.fromOffset(x, 148), TextColor3 = C.Dim })
	end
end

-- The picture lives: embers rise from the ground and now and then a star falls. Stops by itself when the title closes.
function M.Alive(screen)
	local sky = K.new("Frame", { Name = "Alive", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 0 }, screen.Root)
	local Linear, Sine, InOut = Enum.EasingStyle.Linear, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut
	for i = 1, screen.Phone and 10 or 20 do
		task.spawn(function()
			local size = math.random(3, 6)
			local e = K.new("Frame", { Name = "Ember", BackgroundColor3 = rgb(255, math.random(150, 205), 90), BackgroundTransparency = 1, BorderSizePixel = 0, Size = UDim2.fromOffset(size, size), ZIndex = 0 }, sky)
			K.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, e)
			task.wait(i * 0.4)
			while screen.Open do
				local x, y, t = 0.35 + math.random() * 0.62, 0.7 + math.random() * 0.3, 6 + math.random() * 6
				e.Position = UDim2.fromScale(x, y)
				K.Tween(e, t, { Position = UDim2.fromScale(x - 0.03 - math.random() * 0.06, y - 0.25 - math.random() * 0.25) }, Sine, InOut)
				K.Tween(e, t * 0.3, { BackgroundTransparency = 0.25 }, Linear)
				task.wait(t * 0.6)
				K.Tween(e, t * 0.4, { BackgroundTransparency = 1 }, Linear)
				task.wait(t * 0.4 + math.random())
			end
		end)
	end
	task.spawn(function()
		local star = K.new("Frame", { Name = "FallingStar", AnchorPoint = Vector2.new(0, 0.5), BackgroundColor3 = rgb(255, 232, 190), BackgroundTransparency = 1, BorderSizePixel = 0,
			Size = UDim2.fromOffset(320, 2), Rotation = -32, ZIndex = 0 }, sky)
		K.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, star)
		K.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.15, 0.35), NumberSequenceKeypoint.new(1, 1) }) }, star)
		task.wait(3)
		while screen.Open do
			local x, y = 0.44 + math.random() * 0.24, 0.05 + math.random() * 0.12      -- left of the moon
			star.Position = UDim2.fromScale(x, y)
			K.Tween(star, 0.2, { BackgroundTransparency = 0 }, Linear)
			K.Tween(star, 1.1, { Position = UDim2.fromScale(x - 0.2, y + 0.222) }, Linear)
			task.wait(0.7)
			K.Tween(star, 0.4, { BackgroundTransparency = 1 }, Linear)
			task.wait(6 + math.random() * 7)
		end
	end)
end

function M.Open(opts)
	opts = opts or {}
	Flow.Set("Title")
	local cfg = loadingConfig()
	local screen = K.Screen("AfterskyTitle", K.Layer.Title, { Modal = true })
	local root, phone = screen.Root, screen.Phone
	K.Backdrop(screen, 0, rgb(8, 9, 12))
	local art = cfg.DrawKeyArt and cfg.DrawKeyArt(root, phone and 1.2 or 1)      -- phones: 1.2 also covers the strip beside the notch
	if art then
		for _, piece in ipairs(art.Images) do
			piece.ImageTransparency = 0
		end
		if not K.ReducedMotion() then
			local z = phone and 1.26 or 1.06
			K.Tween(art.Holder, 45, { Size = UDim2.fromScale(z, z) }, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
			M.Alive(screen)
		end
	else
		local sky = K.new("Frame", { Name = "Art", BackgroundColor3 = rgb(255, 255, 255), BorderSizePixel = 0, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.new(1, 400, 1, 400), ZIndex = 0 }, root)
		K.new("UIGradient", { Rotation = 90, Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, rgb(6, 7, 11)), ColorSequenceKeypoint.new(0.6, rgb(22, 26, 40)),
			ColorSequenceKeypoint.new(1, rgb(74, 52, 34)) }) }, sky)
	end
	-- dark on the left, so the menu reads on any picture; wider on phones and tablets, where the menu covers more of it
	local wide = phone or screen.Width / screen.Height < 1.6
	local shade = K.new("Frame", { Name = "Shade", BackgroundColor3 = rgb(6, 7, 11), BorderSizePixel = 0, Position = UDim2.fromOffset(-200, -200), Size = UDim2.new(wide and 0.72 or 0.62, 200, 1, 400), ZIndex = 0 }, root)
	K.new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, wide and 0.15 or 0.35), NumberSequenceKeypoint.new(wide and 0.7 or 0.45, wide and 0.4 or 0.6), NumberSequenceKeypoint.new(1, 1) }) }, shade)

	local front = K.new("Frame", { Name = "Front", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1) }, root)
	screen.Front = front                                  -- hidden while a page is open, so nothing shines through
	local x = phone and 40 or 120
	if has(cfg.Images.Logo) then
		K.new("ImageLabel", { Name = "Logo", Image = cfg.Images.Logo, BackgroundTransparency = 1, ScaleType = Enum.ScaleType.Fit, Position = UDim2.fromOffset(x - (phone and 38 or 76), phone and 10 or 118),
			Size = phone and UDim2.fromOffset(330, 90) or UDim2.fromOffset(660, 180) }, front)
	else
		K.Text(front, "AFTERSKY", "H1", { Name = "Logo", Position = UDim2.fromOffset(x, phone and 18 or 130), TextSize = phone and 48 or 96, Size = UDim2.fromOffset(700, phone and 60 or 120) })
	end

	local menu = K.new("Frame", { Name = "Menu", BackgroundTransparency = 1, Position = UDim2.fromOffset(x, phone and 112 or 366), Size = UDim2.fromOffset(phone and 420 or 380, 500) }, front)
	if phone then
		K.new("UIGridLayout", { CellSize = UDim2.fromOffset(200, 52), CellPadding = UDim2.fromOffset(12, 12), SortOrder = Enum.SortOrder.LayoutOrder, FillDirectionMaxCells = 2 }, menu)
	else
		K.List(menu, 6)
	end
	local finished = Instance.new("BindableEvent")
	local music
	if has(M.MusicId) then
		music = K.new("Sound", { SoundId = M.MusicId, Looped = true, Volume = 0, SoundGroup = SoundService:FindFirstChild("Music", true) }, SoundService)
		music:Play()
		K.Tween(music, 2, { Volume = 0.6 }, Enum.EasingStyle.Sine)
	end

	local buttons = {}
	local function add(name, text, kind, fn)
		local b, api
		if phone or kind == "gold" then
			b, api = K.Button(menu, text, kind, { Name = name, Size = UDim2.fromOffset(300, 62), LayoutOrder = #buttons + 1, TextSize = 19 }, fn)
		else
			b, api = K.MenuItem(menu, text, { Name = name, LayoutOrder = #buttons + 1 }, fn)
		end
		table.insert(buttons, api)
		return b, api
	end
	local function page(open, b)
		front.Visible = false
		open(K.Layer.SettingsOverTitle, function()
			front.Visible = true
			K.Focus(b)
		end)
	end
	local started = false
	local play = add("Play", opts.FirstJoin and "Begin" or "Continue", "gold", function()
		if not started then
			started = true
			finished:Fire()
		end
	end)
	local b2, b3, b4, b5, b6
	b2 = add("Settings", "Settings", "glass", function()
		page(Settings.Open, b2)
	end)
	b3 = add("News", "What's new", "glass", function()
		page(Pages.News, b3)
	end)
	b4 = add("Codes", "Enter a code", "glass", function()
		Dialog.Input({ Title = "Enter a code", Body = "Codes give small gifts. They work once each.", Placeholder = "CODE", Yes = "Redeem", No = "Close" }, function(text)
			K.Focus(b4)
			local r = remote("RedeemCode")
			if text and text ~= "" and r then
				local ok, good, message = pcall(function()
					return r:InvokeServer(text)
				end)
				Toasts.Push({ Text = ok and message or "The code could not be checked. Try again in a moment.", Kind = ok and good and "Good" or "Warn", Time = 5 })
			end
		end)
	end)
	b5 = add("Invite", "Invite friends", "glass", function()
		pcall(function()
			if SocialService:CanSendGameInviteAsync(player) then
				SocialService:PromptGameInvite(player)
			end
		end)
	end)
	b6 = add("Credits", "Credits", "glass", function()
		page(Pages.Credits, b6)
	end)
	if not phone then
		-- a little air between the big button and the quiet lines
		K.new("Frame", { Name = "Space", BackgroundTransparency = 1, Size = UDim2.fromOffset(10, 10), LayoutOrder = 1 }, menu)
	end
	do
		K.Text(root, "Version " .. Info.Version, "Small", { Name = "Version", AnchorPoint = Vector2.new(0, 1), Position = UDim2.new(0, x, 1, phone and -10 or -40), Size = UDim2.fromOffset(300, 22), TextColor3 = C.Dim })
	end

	-- a returning player's card arrives when the server answers; the menu never waits for it
	if not opts.FirstJoin then
		task.spawn(function()
			local r = remote("TitleData")
			local ok, data = pcall(function()
				return r and r:InvokeServer()
			end)
			if ok and type(data) == "table" and screen.Open then
				card(screen, data)
			end
		end)
	end

	K.FadeIn(screen, 0.6)
	K.Focus(play)
	finished.Event:Wait()
	for _, api in ipairs(buttons) do
		api:SetEnabled(false)
	end
	if music then
		K.Tween(music, 1.2, { Volume = 0 }, Enum.EasingStyle.Sine)
		task.delay(1.3, function()
			music:Destroy()
		end)
	end
	M.Close = function(t)
		K.FadeOut(screen, t or 0.4)
	end
	return true
end

return M
