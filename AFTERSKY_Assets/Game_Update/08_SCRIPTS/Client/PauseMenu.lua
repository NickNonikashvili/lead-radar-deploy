-- AFTERSKY PauseMenu (ModuleScript, StarterPlayerScripts.AfterskyUI.PauseMenu)
-- P on a keyboard, hold View on a gamepad, the menu button on touch. The world keeps moving, and the menu says so.
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SocialService = game:GetService("SocialService")
local K = require(script.Parent.UIKit)
local Flow = require(script.Parent.GameFlow)
local Settings = require(script.Parent.SettingsMenu)
local Pages = require(script.Parent.Pages)
local Dialog = require(script.Parent.Dialog)
local Toasts = require(script.Parent.Toasts)
local Theme = require(RS:WaitForChild("Shared"):WaitForChild("Theme"))
local player = Players.LocalPlayer
local C = Theme.Colors
local M = {}
local screen, unbind
M.OnTitle = nil                        -- set by the boot script: goes back to the title screen

function M.IsOpen()
	return screen ~= nil
end

function M.Close(after)
	if not screen then
		return
	end
	local s = screen
	screen = nil
	unbind()
	K.FadeOut(s, 0.15)
	if Flow.Is("Menu") then
		Flow.Set("Play")
	end
	if type(after) == "function" then
		after()
	end
end

local function openEvent(name)
	return function()
		M.Close(function()
			local e = RS:FindFirstChild("ClientEvents")
			local ev = e and e:FindFirstChild(name)
			if ev then
				ev:Fire()
			end
		end)
	end
end

function M.Open()
	if screen or not Flow.Is("Play") then
		return
	end
	Flow.Set("Menu")
	screen = K.Screen("AfterskyPause", K.Layer.Pause, { Modal = true })
	local s, phone = screen, screen.Phone
	K.Backdrop(s, 0.4)
	local w = phone and 520 or 440
	local p = K.Panel(s.Root, { Name = "Pause", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(w, phone and 360 or 604),
		BackgroundTransparency = C.GlassStrongAlpha }, true)
	K.Text(p, "Resting", "H1", { Position = UDim2.fromOffset(0, phone and 12 or 30), TextXAlignment = Enum.TextXAlignment.Center })
	K.Text(p, "The world keeps moving while this is open.", "Small", { Position = UDim2.fromOffset(0, phone and 48 or 74), TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = C.Muted })
	local list = K.new("Frame", { Name = "List", BackgroundTransparency = 1, Position = UDim2.fromOffset(40, phone and 84 or 118), Size = UDim2.new(1, -80, 1, -140) }, p)
	if phone then
		K.new("UIGridLayout", { CellSize = UDim2.fromOffset(214, 52), CellPadding = UDim2.fromOffset(12, 12), SortOrder = Enum.SortOrder.LayoutOrder, FillDirectionMaxCells = 2 }, list)
	else
		K.List(list, 4)
	end
	local n = 0
	local function add(name, text, kind, fn)
		n = n + 1
		if phone or kind == "gold" then
			return (K.Button(list, text, kind, { Name = name, Size = UDim2.new(1, 0, 0, 56), LayoutOrder = n }, fn))
		end
		return (K.MenuItem(list, text, { Name = name, Size = UDim2.new(1, 0, 0, 52), LayoutOrder = n }, fn))
	end
	local first = add("Resume", "Resume", "gold", function()
		M.Close()
	end)
	add("Bag", "Bag", "glass", openEvent("OpenBag"))
	add("Map", "Map", "glass", openEvent("OpenMap"))
	local settings
	settings = add("Settings", "Settings", "glass", function()
		p.Visible = false
		Settings.Open(K.Layer.Settings, function()
			p.Visible = true
			K.Focus(settings)
		end)
	end)
	add("Invite", "Invite friends", "glass", function()
		pcall(function()
			if SocialService:CanSendGameInviteAsync(player) then
				SocialService:PromptGameInvite(player)
			end
		end)
	end)
	local news
	news = add("News", "What's new", "glass", function()
		p.Visible = false
		Pages.News(K.Layer.Settings, function()
			p.Visible = true
			K.Focus(news)
		end)
	end)
	add("Stuck", "I'm stuck", "glass", function()
		Dialog.Ask({ Title = "Go to your last campfire?", Body = "You keep everything. It takes five seconds and stops if you are hit.", Yes = "Go", No = "Stay" }, function(yes)
			if yes then
				M.Close()
				local r = RS.Remotes:FindFirstChild("Unstuck")
				if r then
					r:FireServer()
				end
			end
		end)
	end)
	add("Title", "Return to title", "quiet", function()
		if player:GetAttribute("InCombat") then
			Toasts.Push({ Text = "You can't leave during a fight.", Kind = "Warn" })
			return
		end
		Dialog.Ask({ Title = "Return to the title?", Body = "Your progress is saved. You wake at your last campfire next time.", Yes = "Return", No = "Stay" }, function(yes)
			if yes then
				M.Close()
				if M.OnTitle then
					task.spawn(M.OnTitle)
				end
			end
		end)
	end)
	unbind = K.OnBack(function()
		M.Close()
	end)
	K.FadeIn(s, 0.2)
	K.Focus(first)
end

function M.Toggle()
	if Settings.IsOpen() or Dialog.IsOpen() then
		return
	end
	if screen then
		M.Close()
	else
		M.Open()
	end
end

return M
