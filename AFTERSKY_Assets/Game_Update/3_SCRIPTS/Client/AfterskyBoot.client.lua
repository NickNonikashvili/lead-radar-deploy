-- AFTERSKY AfterskyBoot (LocalScript, StarterPlayerScripts.AfterskyUI.AfterskyBoot): starts the interface and connects it to the game.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")
local UI = script.Parent
local player = Players.LocalPlayer

local Settings = require(UI.SettingsClient)
local Flow = require(UI.GameFlow)
local Pause = require(UI.PauseMenu)
local Death = require(UI.DeathScreen)
local MainMenu = require(UI.MainMenu)
local Toasts = require(UI.Toasts)
local Transitions = require(UI.Transitions)
local K = require(UI.UIKit)
local Feel = require(UI.Feel)
local Remotes = RS:WaitForChild("Remotes")

Settings.Start()
task.spawn(Feel.Start)

-- the loader finishes -> the game is live. Without the title screen this is the only step.
local function live()
	if player:GetAttribute("LoadingDone") and (Flow.Is("Loading") or Flow.Is("Title")) then
		Flow.Set("Play")
	end
end
player:GetAttributeChangedSignal("LoadingDone"):Connect(live)
live()

-- pause
local events = RS:FindFirstChild("ClientEvents")
if not events then
	events = Instance.new("Folder")
	events.Name = "ClientEvents"
	events.Parent = RS
end
local function clientEvent(name)
	local e = events:FindFirstChild(name)
	if not e then
		e = Instance.new("BindableEvent")
		e.Name = name
		e.Parent = events
	end
	return e
end
for _, name in ipairs({ "OpenBag", "OpenMap", "OpenJournal", "OpenPause" }) do
	clientEvent(name)
end
events.OpenPause.Event:Connect(Pause.Toggle)

-- back to the title: fade, tell the server, show the menu, then wake again at the campfire
Pause.OnTitle = function()
	local go
	Transitions.Through(function()
		go = Remotes.ReturnToTitle:InvokeServer()
		if go then
			Flow.Set("Title")
		end
	end)
	if not go then
		Toasts.Push({ Text = "You can't leave right now.", Kind = "Warn" })
		return
	end
	MainMenu.Open({ FirstJoin = false })
	Transitions.Through(function()
		MainMenu.Close(0)
		Remotes.PlayerWoke:FireServer(false)
		task.wait(0.3)
		Flow.Set("Play")
	end)
end

-- death
Remotes.Died.OnClientEvent:Connect(function(report)
	if Pause.IsOpen() then
		Pause.Close()
	end
	Death.Show(type(report) == "table" and report or {})
end)
Remotes.Revived.OnClientEvent:Connect(function()
	Death.Hide()
end)

-- server notices
Remotes.Notice.OnClientEvent:Connect(function(o)
	Toasts.Push(o)
end)

-- a touch player needs a button for the pause menu
if K.new and game:GetService("UserInputService").TouchEnabled then
	local screen = K.Screen("AfterskyMenuButton", K.Layer.Hud)
	local b = K.Button(screen.Root, "≡", "glass", { Name = "Menu", AnchorPoint = Vector2.new(1, 0), Position = UDim2.new(1, -16, 0, 14), Size = UDim2.fromOffset(52, 52), TextSize = 26 }, Pause.Toggle)
	b.BackgroundTransparency = 0.7
	screen.Gui.Enabled = Flow.Is("Play")
	game:GetService("CollectionService"):AddTag(screen.Gui, "AfterskyHud")
end

-- a soft blur behind the menus, never during play
local blur = Instance.new("BlurEffect")
blur.Name = "AfterskyMenuBlur"
blur.Size = 0
blur.Parent = Lighting
Flow.Changed:Connect(function(state)
	local on = (state == "Menu" or state == "Dead") and player:GetAttribute("S_PostEffects") ~= false
	K.Tween(blur, 0.25, { Size = on and 12 or 0 })
end)
