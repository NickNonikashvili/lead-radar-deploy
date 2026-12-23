-- AFTERSKY GameFlow (ModuleScript, StarterPlayerScripts.AfterskyUI.GameFlow)
-- One answer to "what is the player doing right now?". Every other script asks this instead of guessing.
--   Loading -> Title -> Play <-> Menu, Play -> Dead -> Play, Play -> Travel -> Play, Play -> Title
-- The state is on the player as the attribute "GameState". Movement, combat input and the HUD follow it.
local Players = game:GetService("Players")
local CollectionService = game:GetService("CollectionService")
local player = Players.LocalPlayer
local F = {}

F.Allowed = {
	Loading = { Title = true, Play = true },
	Title = { Play = true },
	Play = { Menu = true, Dead = true, Travel = true, Title = true },
	Menu = { Play = true, Dead = true, Travel = true, Title = true },
	Dead = { Play = true, Title = true },
	Travel = { Play = true, Dead = true },
}
F.State = "Loading"
local changed = Instance.new("BindableEvent")
F.Changed = changed.Event

local controls
local function getControls()
	if not controls then
		pcall(function()
			controls = require(player:WaitForChild("PlayerScripts"):WaitForChild("PlayerModule")):GetControls()
		end)
	end
	return controls
end

-- Give every HUD ScreenGui the tag "AfterskyHud". It then hides in menus, on the title and when dead.
local function hud()
	local on = F.State == "Play"
	for _, g in ipairs(CollectionService:GetTagged("AfterskyHud")) do
		g.Enabled = on
	end
end
CollectionService:GetInstanceAddedSignal("AfterskyHud"):Connect(function()
	task.defer(hud)
end)

function F.Is(state)
	return F.State == state
end

function F.Set(state)
	if state == F.State then
		return true
	end
	if not (F.Allowed[F.State] and F.Allowed[F.State][state]) then
		warn("[GameFlow] " .. F.State .. " cannot go to " .. state)
		return false
	end
	local from = F.State
	F.State = state
	player:SetAttribute("GameState", state)
	local c = getControls()
	if c then
		pcall(function()
			if state == "Play" then
				c:Enable()
			else
				c:Disable()
			end
		end)
	end
	hud()
	changed:Fire(state, from)
	return true
end

player:SetAttribute("GameState", F.State)
return F
