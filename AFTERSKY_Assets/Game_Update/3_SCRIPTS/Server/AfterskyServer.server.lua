-- AFTERSKY AfterskyServer (Script, ServerScriptService): makes the remotes and starts the services of this update.
-- If the game already has a boot script, move these lines into it and delete this one: there must be only one.
local RS = game:GetService("ReplicatedStorage")
local Services = game:GetService("ServerScriptService"):WaitForChild("Services")

local remotes = RS:FindFirstChild("Remotes")
if not remotes then
	remotes = Instance.new("Folder")
	remotes.Name = "Remotes"
	remotes.Parent = RS
end
local function make(class, names)
	for _, name in ipairs(names) do
		if not remotes:FindFirstChild(name) then
			local r = Instance.new(class)
			r.Name = name
			r.Parent = remotes
		end
	end
end
make("RemoteEvent", { "Action", "SettingsSave", "PlayerWoke", "Respawn", "Died", "Revived", "Notice", "Unstuck" })
make("UnreliableRemoteEvent", { "DamageShown" })             -- losing one number is fine; lag is not
make("RemoteFunction", { "SettingsLoad", "TitleData", "ReturnToTitle", "RedeemCode" })

-- INJECT: replace this stand-in with the game's real profile service (the one RaceService and the others use).
-- The stand-in forgets everything when the server closes.
local memory = {}
local Profiles = {
	Get = function(player)
		memory[player] = memory[player] or {}
		return memory[player]
	end,
}

local Settings = require(Services.SettingsService)
local Session = require(Services.SessionService)
local Codes = require(Services.CodesService)
Settings.Init(Profiles, remotes)
Codes.Init(Profiles, remotes)
Session.GetProfile = Profiles.Get
Session.Init(remotes)
