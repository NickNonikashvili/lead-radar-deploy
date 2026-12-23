-- AFTERSKY DeathScreen (ModuleScript, StarterPlayerScripts.AfterskyUI.DeathScreen)
-- Says what happened, what it cost and where you wake. The server sends the facts and decides when you may rise.
--   report = { By = "Ash Wolf", Level = 14, Dropped = 1250, Banked = 40000, Campfire = "Lantern Square", Wait = 3, Auto = 20, Revive = false }
local RS = game:GetService("ReplicatedStorage")
local K = require(script.Parent.UIKit)
local Flow = require(script.Parent.GameFlow)
local Theme = require(RS:WaitForChild("Shared"):WaitForChild("Theme"))
local C = Theme.Colors
local M = {}
local screen

function M.Show(report)
	if screen then
		return
	end
	if not Flow.Set("Dead") then
		return
	end
	screen = K.Screen("AfterskyDeath", K.Layer.Death, { Modal = true })
	local s = screen
	K.Backdrop(s, 0.35, Color3.fromRGB(6, 6, 10))
	local phone = s.Phone
	local box = K.new("Frame", { Name = "Box", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(720, phone and 330 or 460) }, s.Root)
	K.List(box, phone and 8 or 14, false, Enum.HorizontalAlignment.Center, Enum.VerticalAlignment.Center)
	local center = Enum.TextXAlignment.Center
	K.Text(box, "The light goes out", "H1", { TextXAlignment = center, LayoutOrder = 1, TextSize = phone and 36 or 54, Size = UDim2.new(1, 0, 0, phone and 46 or 68) })
	if report.By then
		K.Text(box, "Defeated by " .. report.By .. (report.Level and ("  ·  Level " .. report.Level) or ""), "Body", { TextXAlignment = center, TextColor3 = C.Muted, LayoutOrder = 2 })
	end
	local p = K.Panel(box, { Name = "Cost", Size = UDim2.fromOffset(520, 104), LayoutOrder = 3 }, true)
	local dropped = report.Dropped or 0
	K.Text(p, dropped > 0 and ("You dropped " .. K.Number(dropped) .. " Star Dust") or "You lost nothing", "Bold", { Position = UDim2.fromOffset(0, 23), TextXAlignment = center,
		TextColor3 = dropped > 0 and Theme.Pvp.On or Theme.Pvp.Safe })
	K.Text(p, report.Banked and (K.Number(report.Banked) .. " in the bank is safe") or "Your gear and star are safe", "Small", { Position = UDim2.fromOffset(0, 55), TextXAlignment = center, TextColor3 = C.Muted })
	K.Text(box, "You will wake at " .. (report.Campfire or "your last campfire"), "Body", { TextXAlignment = center, LayoutOrder = 4 })
	local asked = false
	local b, api = K.Button(box, "Rise", "gold", { Name = "Rise", Size = UDim2.fromOffset(260, 58), LayoutOrder = 5 }, function()
		if not asked then
			asked = true
			RS.Remotes.Respawn:FireServer()
		end
	end)
	K.FadeIn(s, 0.6)
	api:SetEnabled(false)
	task.spawn(function()
		for left = math.ceil(report.Wait or 3), 1, -1 do
			if screen ~= s then
				return
			end
			b.Text = "Rise in " .. left
			task.wait(1)
		end
		if screen == s then
			b.Text = "Rise"
			api:SetEnabled(true)
			K.Focus(b)
		end
	end)
end

function M.Hide()
	if screen then
		local s = screen
		screen = nil
		K.FadeOut(s, 0.3)
		Flow.Set("Play")
	end
end

return M
