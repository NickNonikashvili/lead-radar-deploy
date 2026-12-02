-- AFTERSKY entrance scene: "The Voice in the Dark"
-- ModuleScript named "EntranceScene" in ReplicatedFirst, with two child ModuleScripts:
--   EntranceConfig  (asset ids, voice lines' audio ids, settings: edit this one)
--   EntranceScript  (the speech, beat by beat: generated from _Source/scenes/entrance/entrance_script.py)
--
-- The loading screen (AfterskyLoading) calls EntranceScene.Play() on a player's first join, after the heartbeat and
-- the truck horn, while its curtain is still black. When it returns, the loading screen fades the world in on the
-- waking cab, and the GDD tutorial lines take over ("I know. The last thing you remember is the light...").
--
-- v2: one NARRATOR (an old wizard) over an original score (Config.Sounds.Score), ending on the AFTERSKY title.
-- Audio, in order of preference:
--   1. Config.Tracks[cut]: the whole scene as one sound (Narration_Full.ogg / Narration_Short.ogg). Subtitles,
--      plates and cards follow the cue times in EntranceScript. Only two uploads.
--   2. Per-line sounds: Config.VO (Wren's lines) and Config.NarratorVO (every line).
--   3. Nothing uploaded: subtitles on estimated timings.
--
-- API
--   EntranceScene.Play({ Cut = "Full" | "Short" })   yields until finished or skipped; returns true if skipped
--   EntranceScene.IsPlaying()
--   (a settings menu can call Play() again to rewatch it)
-- Sets the player attribute EntranceSeen = true when it ends (the server can save it).
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local ContentProvider = game:GetService("ContentProvider")
local SoundService = game:GetService("SoundService")
local GuiService = game:GetService("GuiService")
local RunService = game:GetService("RunService")

local Config = require(script:WaitForChild("EntranceConfig"))
local Speech = require(script:WaitForChild("EntranceScript"))
local Set, C, F = Config.Settings, Config.Colors, Config.Fonts

local M = {}
local playing = false

local function has(id)
	return type(id) == "string" and id ~= "" and id ~= "rbxassetid://0"
end
local function tween(obj, t, props, style, dir)
	local tw = TweenService:Create(obj, TweenInfo.new(t, style or Enum.EasingStyle.Sine, dir or Enum.EasingDirection.InOut), props)
	tw:Play()
	return tw
end
local function new(class, props, parent)
	local o = Instance.new(class)
	for k, v in pairs(props) do
		o[k] = v
	end
	o.Parent = parent
	return o
end
local function spaced(s)
	-- fake letter tracking for titles: "OLD BABEL" -> "O L D   B A B E L"
	local out = {}
	for i = 1, #s do
		local ch = string.sub(s, i, i)
		if ch == " " then
			table.insert(out, "  ")
		else
			table.insert(out, ch)
		end
	end
	return table.concat(out, " ")
end

function M.IsPlaying()
	return playing
end

local function pickBeats(cut)
	local out = {}
	for _, b in ipairs(Speech.Beats) do
		local lines = {}
		for _, l in ipairs(b.lines) do
			if cut ~= "Short" or l.short then
				table.insert(lines, l)
			end
		end
		if #lines > 0 then
			table.insert(out, { beat = b, lines = lines })
		end
	end
	return out
end

function M.Play(opts)
	if playing then
		return false
	end
	playing = true
	opts = opts or {}
	local cut = opts.Cut or Set.Cut
	local seq = pickBeats(cut)
	local player = Players.LocalPlayer
	local reducedMotion = false
	pcall(function()
		reducedMotion = GuiService.ReducedMotionEnabled
	end)

	-- preload the plates (never wait more than PreloadTimeout)
	local preload = {}
	for _, s in ipairs(seq) do
		local id = Config.Images[s.beat.key]
		if has(id) then
			table.insert(preload, id)
		end
	end
	if has(Config.Images.Star) then
		table.insert(preload, Config.Images.Star)
	end
	local preloaded = false
	task.spawn(function()
		pcall(function()
			ContentProvider:PreloadAsync(preload)
		end)
		preloaded = true
	end)
	local tp = os.clock()
	while not preloaded and os.clock() - tp < Set.PreloadTimeout do
		task.wait(0.1)
	end

	------------------------------------------------------------------------------------------------ build the screen
	local gui = new("ScreenGui", { Name = "AfterskyEntrance", IgnoreGuiInset = true, ResetOnSpawn = false,
		DisplayOrder = 10001, ZIndexBehavior = Enum.ZIndexBehavior.Sibling }, player:WaitForChild("PlayerGui"))
	local back = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(0, 0, 0), BorderSizePixel = 0 }, gui)
	-- everything inside "content" is laid out for a 1920x1080 reference screen and scaled to fit
	local content = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1 }, back)
	local uiScale = new("UIScale", {}, content)
	local function fit()
		local cam = workspace.CurrentCamera
		local vp = cam and cam.ViewportSize or Vector2.new(1920, 1080)
		local s = math.clamp(math.min(vp.X / 1920, vp.Y / 1080), 0.42, 1.6)
		uiScale.Scale = s
		content.Size = UDim2.fromScale(1 / s, 1 / s)
	end
	fit()
	local vpConn = workspace.CurrentCamera and workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit)

	-- plates: two layers that cross-fade, each drifting slowly (Ken Burns)
	local plateHolder = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ClipsDescendants = true }, content)
	local plates = {}
	for i = 1, 2 do
		plates[i] = new("ImageLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.fromScale(1.1, 1.1), BackgroundTransparency = 1, ImageTransparency = 1, ScaleType = Enum.ScaleType.Crop,
			ZIndex = i }, plateHolder)
	end
	-- fallback plate when an image id is still 0: a dark gradient so the scene still reads
	local fallback = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(24, 26, 32),
		BackgroundTransparency = 1, BorderSizePixel = 0, ZIndex = 3 }, plateHolder)
	new("UIGradient", { Rotation = 90, Color = ColorSequence.new(Color3.fromRGB(10, 11, 15), Color3.fromRGB(46, 50, 60)) }, fallback)

	-- shades so subtitles and cards always read
	local function shadeBand(anchorY, posY, h, rot)
		local f = new("Frame", { AnchorPoint = Vector2.new(0, anchorY), Position = UDim2.new(0, 0, posY, 0), Size = UDim2.new(1, 0, 0, h),
			BackgroundColor3 = Color3.new(0, 0, 0), BorderSizePixel = 0, ZIndex = 5 }, content)
		new("UIGradient", { Rotation = rot, Transparency = NumberSequence.new(0.1, 1) }, f)
		return f
	end
	shadeBand(0, 0, 360, 90)
	shadeBand(1, 1, 420, -90)

	-- cinematic letterbox
	local barH = Set.Letterbox and 92 or 0
	new("Frame", { Size = UDim2.new(1, 0, 0, barH), BackgroundColor3 = Color3.new(0, 0, 0), BorderSizePixel = 0, ZIndex = 6 }, content)
	new("Frame", { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.new(1, 0, 0, barH),
		BackgroundColor3 = Color3.new(0, 0, 0), BorderSizePixel = 0, ZIndex = 6 }, content)

	-- grade card: four lights in a row
	local gradeCard = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.44),
		Size = UDim2.fromOffset(1280, 360), BackgroundTransparency = 1, Visible = false, ZIndex = 4 }, content)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Center,
		VerticalAlignment = Enum.VerticalAlignment.Center, Padding = UDim.new(0, 90), SortOrder = Enum.SortOrder.LayoutOrder }, gradeCard)
	local gradeSlots = {}
	for i, g in ipairs(Config.Grades) do
		local slot = new("Frame", { Size = UDim2.fromOffset(220, 300), BackgroundTransparency = 1, LayoutOrder = i, ZIndex = 4 }, gradeCard)
		local halo = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(110, 110), Size = UDim2.fromOffset(150, 150),
			BackgroundColor3 = g.Color, BackgroundTransparency = 1, BorderSizePixel = 0, ZIndex = 4 }, slot)
		new("UICorner", { CornerRadius = UDim.new(1, 0) }, halo)
		new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 1) }) }, halo)
		local core
		if g.Key == "Void" then
			-- the ???: no light at all, a hole with a thin white edge
			core = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(110, 110), Size = UDim2.fromOffset(64, 64),
				BackgroundColor3 = Color3.new(0, 0, 0), BackgroundTransparency = 1, BorderSizePixel = 0, ZIndex = 5 }, slot)
			new("UICorner", { CornerRadius = UDim.new(1, 0) }, core)
			new("UIStroke", { Color = Color3.new(1, 1, 1), Thickness = 1.5, Transparency = 1 }, core)
		elseif has(Config.Images.Star) then
			core = new("ImageLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(110, 110), Size = UDim2.fromOffset(120, 120),
				BackgroundTransparency = 1, Image = Config.Images.Star, ImageColor3 = g.Color, ImageTransparency = 1, ZIndex = 5 }, slot)
		else
			core = new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(110, 110), Size = UDim2.fromOffset(26, 26),
				BackgroundColor3 = g.Color, BackgroundTransparency = 1, BorderSizePixel = 0, Rotation = 45, ZIndex = 5 }, slot)
		end
		local label = new("TextLabel", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromOffset(110, 214), Size = UDim2.fromOffset(240, 30),
			BackgroundTransparency = 1, Text = spaced(g.Label), FontFace = F.Small, TextSize = 18, TextColor3 = g.Key == "Void" and C.Bone or g.Color,
			TextTransparency = 1, ZIndex = 5 }, slot)
		gradeSlots[g.Key] = { halo = halo, core = core, label = label, key = g.Key }
	end
	local function lightGrade(key)
		local s = gradeSlots[key]
		if not s then
			return
		end
		tween(s.label, 1.0, { TextTransparency = 0.05 })
		if s.key == "Void" then
			tween(s.core, 1.6, { BackgroundTransparency = 0 })
			tween(s.core:FindFirstChildOfClass("UIStroke"), 1.6, { Transparency = 0 })
		else
			tween(s.halo, 1.2, { BackgroundTransparency = 0 })
			if s.core:IsA("ImageLabel") then
				tween(s.core, 0.8, { ImageTransparency = 0 })
			else
				tween(s.core, 0.8, { BackgroundTransparency = 0 })
			end
		end
	end

	-- region card (top left, clear of the moon): name, a fading rule, level band + PvP pill
	local card = new("CanvasGroup", { Position = UDim2.new(0, 110, 0, barH + 44),
		Size = UDim2.fromOffset(1000, 120), BackgroundTransparency = 1, GroupTransparency = 1, ZIndex = 7 }, content)
	local cardName = new("TextLabel", { Size = UDim2.new(1, 0, 0, 52), BackgroundTransparency = 1, Text = "", FontFace = F.Title,
		TextSize = 40, TextColor3 = C.Bone, TextXAlignment = Enum.TextXAlignment.Left, ZIndex = 7 }, card)
	local rule = new("Frame", { Position = UDim2.new(0, 0, 0, 62), Size = UDim2.fromOffset(520, 1),
		BackgroundColor3 = C.Bone, BorderSizePixel = 0, ZIndex = 7 }, card)
	new("UIGradient", { Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.15), NumberSequenceKeypoint.new(1, 1) }) }, rule)
	local cardRow = new("Frame", { Position = UDim2.new(0, 0, 0, 76), Size = UDim2.fromOffset(600, 30),
		BackgroundTransparency = 1, ZIndex = 7 }, card)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, HorizontalAlignment = Enum.HorizontalAlignment.Left,
		VerticalAlignment = Enum.VerticalAlignment.Center, Padding = UDim.new(0, 14), SortOrder = Enum.SortOrder.LayoutOrder }, cardRow)
	local cardBand = new("TextLabel", { AutomaticSize = Enum.AutomaticSize.X, Size = UDim2.fromOffset(0, 30), BackgroundTransparency = 1,
		Text = "", FontFace = F.Small, TextSize = 18, TextColor3 = C.BoneDim, LayoutOrder = 1, ZIndex = 7 }, cardRow)
	local pill = new("TextLabel", { AutomaticSize = Enum.AutomaticSize.X, Size = UDim2.fromOffset(0, 26), BackgroundColor3 = Color3.new(0, 0, 0),
		BackgroundTransparency = 0.45, Text = "", FontFace = F.Status, TextSize = 15, TextColor3 = C.Amber, LayoutOrder = 2, ZIndex = 7 }, cardRow)
	new("UICorner", { CornerRadius = UDim.new(1, 0) }, pill)
	new("UIPadding", { PaddingLeft = UDim.new(0, 12), PaddingRight = UDim.new(0, 12) }, pill)
	local pillStroke = new("UIStroke", { Thickness = 1, Color = C.Amber, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, pill)

	-- subtitles: no speaker label, ever (GDD section 3)
	local sub = new("TextLabel", { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.new(0.5, 0, 1, -(barH + 34)),
		Size = UDim2.fromOffset(Set.SubtitleWidth, 96), BackgroundTransparency = 1, Text = "", FontFace = F.Subtitle,
		TextSize = Set.SubtitleSize, TextColor3 = C.Bone, TextWrapped = true, TextYAlignment = Enum.TextYAlignment.Bottom,
		TextTransparency = 1, TextStrokeColor3 = Color3.new(0, 0, 0), TextStrokeTransparency = 1, ZIndex = 8 }, content)

	-- hold-to-skip hint (bottom right, inside the letterbox)
	local skipHint = new("TextLabel", { AnchorPoint = Vector2.new(1, 1), Position = UDim2.new(1, -48, 1, -math.max(26, barH / 2 - 8)),
		Size = UDim2.fromOffset(420, 22), BackgroundTransparency = 1, Text = "", FontFace = F.Small, TextSize = 15, TextColor3 = C.BoneDim,
		TextXAlignment = Enum.TextXAlignment.Right, TextTransparency = 1, ZIndex = 9 }, content)
	local skipTrack = new("Frame", { AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, 0, 1, 6), Size = UDim2.fromOffset(150, 2),
		BackgroundColor3 = C.Track, BackgroundTransparency = 1, BorderSizePixel = 0, ZIndex = 9 }, skipHint)
	local skipFill = new("Frame", { Size = UDim2.fromScale(0, 1), BackgroundColor3 = C.WhiteGold, BorderSizePixel = 0, ZIndex = 9 }, skipTrack)

	-- final fader
	local fader = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(0, 0, 0), BackgroundTransparency = 0,
		BorderSizePixel = 0, ZIndex = 20 }, back)

	------------------------------------------------------------------------------------------------ sounds
	local function sound(id, vol, looped)
		if not has(id) then
			return nil
		end
		return new("Sound", { SoundId = id, Volume = vol, Looped = looped or false }, SoundService)
	end
	local score = sound(Config.Sounds.Score, Set.ScoreVolume or 0.5, false)
	local bed = (not score) and sound(Config.Sounds.MusicBed, 0, true) or nil
	local wind = sound(Config.Sounds.Wind, 0, true)
	if bed then
		bed:Play()
		tween(bed, 4, { Volume = Set.MusicVolume })
	end
	if wind then
		wind:Play()
		tween(wind, 3, { Volume = Set.WindVolume })
	end
	local skipped = false
	-- single narration track (Split mode only: the track has Wren's lines in Wren's voice)
	local track = nil
	local trackId = Config.Tracks and Config.Tracks[cut]
	if Set.Narration ~= "NarratorOnly" and has(trackId) then
		track = new("Sound", { SoundId = trackId, Volume = Set.VoiceVolume }, SoundService)
		local t0 = os.clock()
		while not track.IsLoaded and os.clock() - t0 < 4 do
			task.wait(0.05)
		end
		if not track.IsLoaded then
			track:Destroy()
			track = nil
		end
	end
	local sceneT0 = os.clock()
	local function sceneTime()
		if track and track.IsPlaying and track.TimePosition > 0 then
			return track.TimePosition
		end
		return os.clock() - sceneT0
	end
	local function waitUntil(t)
		while not skipped and sceneTime() < t do
			task.wait(0.02)
		end
	end

	------------------------------------------------------------------------------------------------ skipping
	local holding = false
	local holdT = 0
	local function skipText()
		local pad = UserInputService:GetLastInputType().Name:find("Gamepad") ~= nil
		local touch = UserInputService.TouchEnabled and not UserInputService.KeyboardEnabled
		if pad then
			return "HOLD  B  TO SKIP"
		elseif touch then
			return "HOLD THE SCREEN TO SKIP"
		end
		return "HOLD  SPACE  TO SKIP"
	end
	local conns = {}
	if Set.Skippable then
		skipHint.Text = skipText()
		table.insert(conns, UserInputService.InputBegan:Connect(function(input)
			local k, t = input.KeyCode, input.UserInputType
			if k == Enum.KeyCode.Space or k == Enum.KeyCode.ButtonB or t == Enum.UserInputType.Touch or t == Enum.UserInputType.MouseButton1 then
				holding = true
				skipHint.Text = skipText()
				tween(skipHint, 0.3, { TextTransparency = 0.1 })
				tween(skipTrack, 0.3, { BackgroundTransparency = 0.2 })
			end
		end))
		table.insert(conns, UserInputService.InputEnded:Connect(function(input)
			local k, t = input.KeyCode, input.UserInputType
			if k == Enum.KeyCode.Space or k == Enum.KeyCode.ButtonB or t == Enum.UserInputType.Touch or t == Enum.UserInputType.MouseButton1 then
				holding = false
			end
		end))
		table.insert(conns, RunService.RenderStepped:Connect(function(dt)
			if holding then
				holdT = holdT + dt
			else
				holdT = math.max(0, holdT - dt * 2)
			end
			skipFill.Size = UDim2.fromScale(math.clamp(holdT / Set.HoldToSkip, 0, 1), 1)
			if holdT >= Set.HoldToSkip then
				skipped = true
			end
		end))
		task.delay(Set.ShowSkipHintAfter, function()
			if skipHint.Parent then
				tween(skipHint, 0.8, { TextTransparency = 0.35 })
				tween(skipTrack, 0.8, { BackgroundTransparency = 0.5 })
			end
		end)
	end
	local function waitOrSkip(t)
		local t0 = os.clock()
		while os.clock() - t0 < t and not skipped do
			task.wait(0.03)
		end
	end

	------------------------------------------------------------------------------------------------ voice
	local function speakTTS(text)
		-- optional placeholder voice through Roblox's text-to-speech (Settings.TextToSpeechFallback); never required
		local ok, node = pcall(function()
			local t = Instance.new("AudioTextToSpeech")
			t.Text = text
			t.VoiceId = Set.TTSVoiceId
			t.Speed = Set.TTSSpeed
			t.Volume = Set.VoiceVolume
			t.Parent = SoundService
			local out = Instance.new("AudioDeviceOutput")
			out.Parent = t
			local w = Instance.new("Wire")
			w.SourceInstance = t
			w.TargetInstance = out
			w.Parent = t
			pcall(function()
				t:LoadAsync()
			end)
			t:Play()
			return t
		end)
		if ok then
			return node
		end
		return nil
	end

	local function sayLine(line)
		local est = line.est
		local voice, tts = nil, nil
		if track and line.cue and line.cue[cut] then
			-- single-track mode: the audio is already playing; just follow the cues
			local c = line.cue[cut]
			waitUntil(c[1])
			if skipped then
				return
			end
			sub.Text = line.text
			tween(sub, 0.45, { TextTransparency = 0, TextStrokeTransparency = 0.65 })
			if line.grade then
				lightGrade(line.grade)
			end
			waitUntil(c[2])
			tween(sub, 0.35, { TextTransparency = 1, TextStrokeTransparency = 1 })
			return
		end
		local id = Config.NarratorVO[line.id]
		if Set.Narration ~= "NarratorOnly" and line.speaker == "voice" and has(Config.VO[line.id]) then
			id = Config.VO[line.id]
		end
		if has(id) then
			voice = new("Sound", { SoundId = id, Volume = Set.VoiceVolume }, SoundService)
			local t0 = os.clock()
			while not voice.IsLoaded and os.clock() - t0 < 3 do
				task.wait(0.05)
			end
			if voice.TimeLength > 0 then
				est = voice.TimeLength
			end
		elseif Set.TextToSpeechFallback then
			tts = speakTTS(line.text)
		end
		sub.Text = line.text
		tween(sub, 0.45, { TextTransparency = 0, TextStrokeTransparency = 0.65 })
		if line.grade then
			lightGrade(line.grade)
		end
		if voice then
			voice:Play()
		end
		waitOrSkip(est)
		if tts then
			-- let a slow text-to-speech voice finish (bounded)
			local t0 = os.clock()
			while not skipped and os.clock() - t0 < 4 do
				local ok, isPlaying = pcall(function()
					return tts.IsPlaying
				end)
				if not ok or not isPlaying then
					break
				end
				task.wait(0.05)
			end
		end
		tween(sub, 0.35, { TextTransparency = 1, TextStrokeTransparency = 1 })
		if voice then
			if skipped then
				voice:Stop()
			end
			task.delay(1, function()
				voice:Destroy()
			end)
		end
		if tts then
			pcall(function()
				if skipped then
					tts:Stop()
				end
			end)
			task.delay(1, function()
				tts:Destroy()
			end)
		end
		waitOrSkip(0.35 + Set.GapBetweenLines + (line.after or 0))
	end

	------------------------------------------------------------------------------------------------ the scene
	local front = 1
	local function showPlate(beat, dur)
		local id = Config.Images[beat.key]
		local incoming, outgoing = plates[3 - front], plates[front]
		tween(outgoing, Set.CrossFade, { ImageTransparency = 1 })
		if beat.image == nil then
			tween(fallback, Set.CrossFade, { BackgroundTransparency = 1 })
			return
		end
		if not has(id) then
			tween(fallback, Set.CrossFade, { BackgroundTransparency = 0 })
			return
		end
		tween(fallback, Set.CrossFade, { BackgroundTransparency = 1 })
		local p = beat.pan
		incoming.Image = id
		incoming.ZIndex = 2
		outgoing.ZIndex = 1
		incoming.Size = UDim2.fromScale(p[1], p[1])
		incoming.Position = UDim2.fromScale(0.5 + p[2], 0.5 + p[3])
		tween(incoming, Set.CrossFade, { ImageTransparency = 0 })
		if not reducedMotion then
			tween(incoming, dur + Set.CrossFade, { Size = UDim2.fromScale(p[4], p[4]), Position = UDim2.fromScale(0.5 + p[5], 0.5 + p[6]) },
				Enum.EasingStyle.Sine, Enum.EasingDirection.Out)
		end
		front = 3 - front
	end

	if score then
		-- the score leads the voice by a beat, like the trailer
		score:Play()
		waitOrSkip(Set.ScoreLeadIn or 0)
	end
	tween(fader, 1.2, { BackgroundTransparency = 1 })
	sceneT0 = os.clock()
	if track then
		track:Play()
	end
	for _, s in ipairs(seq) do
		if skipped then
			break
		end
		local beat = s.beat
		local dur = Set.LeadIn
		for _, l in ipairs(s.lines) do
			dur = dur + l.est + 0.7 + Set.GapBetweenLines + (l.after or 0)
		end
		if track and beat.cue and beat.cue[cut] then
			waitUntil(beat.cue[cut])
			if skipped then
				break
			end
		end
		showPlate(beat, dur)
		gradeCard.Visible = beat.special == "grades"
		if beat.card and Set.ShowRegionCards then
			cardName.Text = spaced(beat.card[1])
			cardBand.Text = beat.card[2]
			local pc = Config.PvpColors[beat.card[3]] or C.Amber
			pill.Text = beat.card[3]
			pill.TextColor3 = pc
			pillStroke.Color = pc
			task.delay(0.5, function()
				if not skipped then
					tween(card, 0.9, { GroupTransparency = 0 })
				end
			end)
		end
		if not track then
			waitOrSkip(Set.LeadIn)
		end
		for _, l in ipairs(s.lines) do
			if skipped then
				break
			end
			sayLine(l)
		end
		if beat.card then
			tween(card, 0.6, { GroupTransparency = 1 })
		end
		if beat.special == "title" and not skipped and has(Config.Images.Logo) then
			-- smash to title
			local logo = new("ImageLabel", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.47),
				Size = UDim2.fromOffset(1300, 380), BackgroundTransparency = 1, Image = Config.Images.Logo, ScaleType = Enum.ScaleType.Fit,
				ImageTransparency = 1, ZIndex = 15 }, content)
			local black = new("Frame", { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(0, 0, 0), BorderSizePixel = 0,
				ZIndex = 14 }, content)
			black.BackgroundTransparency = 0
			tween(logo, 0.35, { ImageTransparency = 0, Size = UDim2.fromOffset(1100, 320) }, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
			waitOrSkip(3.0)
		end
		if beat.special == "grades" then
			for _, g in pairs(gradeSlots) do
				tween(g.label, 0.6, { TextTransparency = 1 })
				tween(g.halo, 0.6, { BackgroundTransparency = 1 })
				if g.core:IsA("ImageLabel") then
					tween(g.core, 0.6, { ImageTransparency = 1 })
				else
					tween(g.core, 0.6, { BackgroundTransparency = 1 })
				end
				local st = g.core:FindFirstChildOfClass("UIStroke")
				if st then
					tween(st, 0.6, { Transparency = 1 })
				end
			end
		end
	end

	-- out: hard to black (the GDD's cut), then hand back to the loading screen
	tween(fader, skipped and 0.6 or 0.25, { BackgroundTransparency = 0 }).Completed:Wait()
	for _, snd in ipairs({ bed, wind, track, score }) do
		if snd then
			tween(snd, skipped and 0.5 or 1.6, { Volume = 0 })
		end
	end
	for _, c in ipairs(conns) do
		c:Disconnect()
	end
	if vpConn then
		vpConn:Disconnect()
	end
	task.wait(skipped and 0.4 or 1.0)
	for _, snd in ipairs({ bed, wind, track, score }) do
		if snd then
			snd:Destroy()
		end
	end
	gui:Destroy()
	player:SetAttribute("EntranceSeen", true)
	playing = false
	return skipped
end

return M
