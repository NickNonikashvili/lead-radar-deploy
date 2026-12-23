-- AFTERSKY SettingsSchema (ModuleScript, ReplicatedStorage.Shared.SettingsSchema)
-- The single list of every setting. The menu is drawn from it, the client applies from it and the server checks
-- saves against it, so a new setting is one new line here plus one line in SettingsClient.Apply.
--
-- Kind: "Toggle" (true/false), "Slider" (Min, Max, Step, Unit), "Choice" (Options = { {value, label}, ... }).
-- Every value is mirrored on the player as the attribute "S_" .. Id, so any script can read or watch it.
local S = {}

S.Version = 1

S.Tabs = {
	{ Id = "Gameplay", Label = "Gameplay" },
	{ Id = "Controls", Label = "Controls" },
	{ Id = "Graphics", Label = "Graphics" },
	{ Id = "Audio", Label = "Audio" },
	{ Id = "Interface", Label = "Interface" },
	{ Id = "Accessibility", Label = "Accessibility" },
	{ Id = "Privacy", Label = "Privacy" },
}

S.Items = {
	-- Gameplay
	{ Id = "CameraShake", Tab = "Gameplay", Kind = "Slider", Default = 100, Min = 0, Max = 100, Step = 10, Unit = "%",
		Label = "Camera shake", Help = "How strongly big hits and explosions move the camera." },
	{ Id = "DamageNumbers", Tab = "Gameplay", Kind = "Choice", Default = "Mine", Options = { { "All", "All" }, { "Mine", "Mine" }, { "Off", "Off" } },
		Label = "Damage numbers", Help = "Mine shows only the damage you deal and take." },
	{ Id = "CameraDistance", Tab = "Gameplay", Kind = "Slider", Default = 14, Min = 8, Max = 24, Step = 1, Unit = " studs",
		Label = "Camera distance", Help = "How far the camera sits behind you. You can still zoom." },
	{ Id = "AimAssist", Tab = "Gameplay", Kind = "Toggle", Default = true, Device = "GamepadTouch",
		Label = "Aim assist", Help = "Turns ranged moves gently toward the enemy you face. Gamepad and touch only." },
	{ Id = "TutorialTips", Tab = "Gameplay", Kind = "Toggle", Default = true,
		Label = "Tips for new things", Help = "A short tip the first time you meet something new. Never spoils a secret." },
	{ Id = "AutoFoldTracker", Tab = "Gameplay", Kind = "Toggle", Default = true,
		Label = "Fold the mission panel in fights", Help = "It opens again six seconds after the last hit." },

	-- Controls (key bindings are drawn under these by the menu)
	{ Id = "CameraSensitivity", Tab = "Controls", Kind = "Slider", Default = 100, Min = 20, Max = 300, Step = 10, Unit = "%",
		Label = "Camera sensitivity", Help = "Added on top of the speed set in the Roblox menu." },
	{ Id = "BlockMode", Tab = "Controls", Kind = "Choice", Default = "Hold", Options = { { "Hold", "Hold" }, { "Toggle", "Toggle" } },
		Label = "Block", Help = "Toggle keeps your guard up until you press the button again." },
	{ Id = "SprintMode", Tab = "Controls", Kind = "Choice", Default = "Auto", Options = { { "Auto", "Auto" }, { "Hold", "Hold" }, { "Toggle", "Toggle" } },
		Label = "Sprint", Help = "Auto starts to sprint after one second of running." },
	{ Id = "Vibration", Tab = "Controls", Kind = "Toggle", Default = true, Device = "GamepadTouch",
		Label = "Vibration", Help = "Short pulses on hits, parries and finishers." },
	{ Id = "TouchSize", Tab = "Controls", Kind = "Slider", Default = 100, Min = 80, Max = 150, Step = 10, Unit = "%", Device = "Touch",
		Label = "Touch button size", Help = "Size of the combat buttons on phones and tablets." },
	{ Id = "TouchOpacity", Tab = "Controls", Kind = "Slider", Default = 80, Min = 30, Max = 100, Step = 10, Unit = "%", Device = "Touch",
		Label = "Touch button strength", Help = "Lower it to see more of the world." },
	{ Id = "LeftHanded", Tab = "Controls", Kind = "Toggle", Default = false, Device = "Touch",
		Label = "Left-handed layout", Help = "Swaps the move stick and the combat buttons." },

	-- Graphics (Roblox's own quality slider stays in the Roblox menu; games cannot change it)
	{ Id = "GraphicsPreset", Tab = "Graphics", Kind = "Choice", Default = "Auto",
		Options = { { "Auto", "Auto" }, { "Low", "Low" }, { "Medium", "Medium" }, { "High", "High" }, { "Custom", "Custom" } },
		Label = "Quality", Help = "Auto picks a level for your device. The Roblox menu has one more slider for overall quality." },
	{ Id = "Shadows", Tab = "Graphics", Kind = "Toggle", Default = true, Preset = true,
		Label = "Shadows", Help = "Turning this off helps older devices the most." },
	{ Id = "EffectsDetail", Tab = "Graphics", Kind = "Choice", Default = "Full", Preset = true, Options = { { "Full", "Full" }, { "Reduced", "Reduced" }, { "Minimal", "Minimal" } },
		Label = "Ability effects", Help = "Telegraphs always show in full. Only decoration gets lighter." },
	{ Id = "OthersEffects", Tab = "Graphics", Kind = "Choice", Default = "Full", Preset = true, Options = { { "Full", "Full" }, { "Reduced", "Reduced" }, { "Minimal", "Minimal" } },
		Label = "Other players' effects", Help = "Lower this for busy fights." },
	{ Id = "Weather", Tab = "Graphics", Kind = "Toggle", Default = true, Preset = true,
		Label = "Weather and ash", Help = "Falling ash, snow, rain and leaves around you." },
	{ Id = "PostEffects", Tab = "Graphics", Kind = "Toggle", Default = true, Preset = true,
		Label = "Glow and depth", Help = "Bloom, sun rays and distance blur." },
	{ Id = "FieldOfView", Tab = "Graphics", Kind = "Slider", Default = 70, Min = 60, Max = 90, Step = 5, Unit = "°",
		Label = "Field of view", Help = "Wider shows more around you." },

	-- Audio
	{ Id = "MasterVolume", Tab = "Audio", Kind = "Slider", Default = 80, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "Master volume", Help = "Everything." },
	{ Id = "MusicVolume", Tab = "Audio", Kind = "Slider", Default = 60, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "Music", Help = "Region themes, boss themes and the title theme." },
	{ Id = "EffectsVolume", Tab = "Audio", Kind = "Slider", Default = 80, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "Combat and effects", Help = "Hits, abilities, monsters and footsteps." },
	{ Id = "AmbienceVolume", Tab = "Audio", Kind = "Slider", Default = 70, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "World", Help = "Wind, water, trains and birds." },
	{ Id = "VoiceVolume", Tab = "Audio", Kind = "Slider", Default = 90, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "Voices", Help = "Story lines and characters." },
	{ Id = "InterfaceVolume", Tab = "Audio", Kind = "Slider", Default = 60, Min = 0, Max = 100, Step = 5, Unit = "%", Label = "Menus", Help = "Clicks, tabs and notices." },
	{ Id = "MuteUnfocused", Tab = "Audio", Kind = "Toggle", Default = true, Label = "Mute in the background", Help = "Silence while another window is in front." },

	-- Interface
	{ Id = "HudScale", Tab = "Interface", Kind = "Slider", Default = 100, Min = 80, Max = 130, Step = 5, Unit = "%", Label = "HUD size", Help = "Health, hotbar, map and mission panel." },
	{ Id = "HudOpacity", Tab = "Interface", Kind = "Slider", Default = 100, Min = 40, Max = 100, Step = 10, Unit = "%", Label = "HUD strength", Help = "Lower it for a clearer view." },
	{ Id = "ControlHints", Tab = "Interface", Kind = "Toggle", Default = true, Label = "Control hints", Help = "Shows the buttons for what you can do right now." },
	{ Id = "MinimapRotates", Tab = "Interface", Kind = "Toggle", Default = false, Label = "Minimap turns with you", Help = "Off keeps north at the top." },
	{ Id = "PickupFeed", Tab = "Interface", Kind = "Toggle", Default = true, Label = "Pickup list", Help = "Names what you just picked up." },
	{ Id = "NumberStyle", Tab = "Interface", Kind = "Choice", Default = "Short", Options = { { "Short", "12.5K" }, { "Full", "12,500" } }, Label = "Big numbers", Help = "How large amounts are written." },
	{ Id = "ShowPing", Tab = "Interface", Kind = "Toggle", Default = false, Label = "Connection and frame rate", Help = "A small readout in the corner." },

	-- Accessibility
	{ Id = "ReduceMotion", Tab = "Accessibility", Kind = "Choice", Default = "Roblox", Options = { { "Roblox", "Same as Roblox" }, { "On", "On" }, { "Off", "Off" } },
		Label = "Reduce motion", Help = "Menus fade instead of sliding. No camera shake, zoom punches or drifting backgrounds." },
	{ Id = "ReduceFlashes", Tab = "Accessibility", Kind = "Toggle", Default = false, Label = "Reduce flashes", Help = "Softens white flashes, lightning and strobing effects." },
	{ Id = "ColorHelp", Tab = "Accessibility", Kind = "Choice", Default = "Off", Options = { { "Off", "Off" }, { "RedGreen", "Red-green" }, { "BlueYellow", "Blue-yellow" } },
		Label = "Colour help", Help = "Changes danger zones, health bars and rarity colours, and adds shapes to them." },
	{ Id = "HighContrast", Tab = "Accessibility", Kind = "Toggle", Default = false, Label = "Stronger contrast", Help = "Solid panels and brighter text." },
	{ Id = "Subtitles", Tab = "Accessibility", Kind = "Toggle", Default = true, Label = "Subtitles", Help = "Text for every spoken line." },
	{ Id = "SoundCaptions", Tab = "Accessibility", Kind = "Toggle", Default = false, Label = "Sound captions", Help = "Names important sounds, with an arrow to where they come from." },
	{ Id = "TextSize", Tab = "Accessibility", Kind = "Choice", Default = "Roblox", Options = { { "Roblox", "Same as Roblox" }, { "Large", "Large" }, { "Largest", "Largest" } },
		Label = "Text size", Help = "Menus, subtitles and dialog." },
	{ Id = "HoldInsteadOfMash", Tab = "Accessibility", Kind = "Toggle", Default = false, Label = "Hold instead of tapping fast", Help = "Break Free and forge steps accept one long press." },

	-- Privacy
	{ Id = "PartyInvites", Tab = "Privacy", Kind = "Choice", Default = "Everyone", Options = { { "Everyone", "Everyone" }, { "Friends", "Friends" }, { "Nobody", "Nobody" } }, Label = "Party invites", Help = "Who may invite you." },
	{ Id = "DuelRequests", Tab = "Privacy", Kind = "Choice", Default = "Everyone", Options = { { "Everyone", "Everyone" }, { "Friends", "Friends" }, { "Nobody", "Nobody" } }, Label = "Duel requests", Help = "Who may challenge you in Safe zones." },
	{ Id = "TradeRequests", Tab = "Privacy", Kind = "Choice", Default = "Friends", Options = { { "Everyone", "Everyone" }, { "Friends", "Friends" }, { "Nobody", "Nobody" } }, Label = "Trade requests", Help = "Who may ask to trade items." },
	{ Id = "ShowProfile", Tab = "Privacy", Kind = "Toggle", Default = true, Label = "Let others inspect me", Help = "Shows your race, class and star when someone looks at you." },
}

-- what each quality level sets
S.Presets = {
	Low = { Shadows = false, EffectsDetail = "Reduced", OthersEffects = "Minimal", Weather = false, PostEffects = false },
	Medium = { Shadows = true, EffectsDetail = "Full", OthersEffects = "Reduced", Weather = true, PostEffects = false },
	High = { Shadows = true, EffectsDetail = "Full", OthersEffects = "Full", Weather = true, PostEffects = true },
}

S.ById = {}
for order, item in ipairs(S.Items) do
	item.Order = order
	S.ById[item.Id] = item
end

function S.Defaults()
	local t = {}
	for _, item in ipairs(S.Items) do
		t[item.Id] = item.Default
	end
	return t
end

-- returns a legal value for this setting, or nil when the input makes no sense
function S.Clean(id, value)
	local item = S.ById[id]
	if not item then
		return nil
	end
	if item.Kind == "Toggle" then
		if type(value) == "boolean" then
			return value
		end
	elseif item.Kind == "Slider" then
		if type(value) == "number" and value == value then
			local v = math.clamp(value, item.Min, item.Max)
			return item.Min + math.floor((v - item.Min) / item.Step + 0.5) * item.Step
		end
	elseif item.Kind == "Choice" then
		for _, o in ipairs(item.Options) do
			if o[1] == value then
				return value
			end
		end
	end
	return nil
end

-- the text shown beside the control
function S.Format(id, value)
	local item = S.ById[id]
	if item.Kind == "Slider" then
		return tostring(value) .. (item.Unit or "")
	elseif item.Kind == "Toggle" then
		return value and "On" or "Off"
	end
	for _, o in ipairs(item.Options) do
		if o[1] == value then
			return o[2]
		end
	end
	return tostring(value)
end

return S
