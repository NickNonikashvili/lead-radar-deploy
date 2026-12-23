-- AFTERSKY Transitions (ModuleScript, StarterPlayerScripts.AfterskyUI.Transitions)
-- No cut in the game is ever sudden: fast travel, respawn, the Colosseum and going back to the title all go through black.
--   Transitions.Through(function() ... move things, wait for streaming ... end, "Lantern Square")
local K = require(script.Parent.UIKit)
local Theme = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Theme"))
local T = {}
local busy = false

function T.Through(work, title, holdFor)
	while busy do
		task.wait(0.05)
	end
	busy = true
	local screen = K.Screen("AfterskyFade", K.Layer.Fade)
	local black = K.Backdrop(screen, 1, Color3.fromRGB(0, 0, 0))
	local label
	if title then
		label = K.Text(screen.Root, string.upper(title), "H1", { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(0.9, 0.2),
			TextXAlignment = Enum.TextXAlignment.Center, TextColor3 = Theme.Colors.GoldSoft, TextTransparency = 1 })
	end
	local start = os.clock()
	K.Tween(black, 0.35, { BackgroundTransparency = 0 }, Enum.EasingStyle.Sine)
	task.wait(0.35)
	if label then
		K.Tween(label, 0.3, { TextTransparency = 0 })
	end
	local ok, err = pcall(work)                        -- an error here must never leave the player on a black screen
	if not ok then
		warn("[Transitions] " .. tostring(err))
	end
	while os.clock() - start < (holdFor or (title and 1.4 or 0.5)) do
		task.wait(0.05)
	end
	if label then
		K.Tween(label, 0.25, { TextTransparency = 1 })
	end
	K.Tween(black, 0.5, { BackgroundTransparency = 1 }, Enum.EasingStyle.Sine)
	task.wait(0.5)
	screen:Destroy()
	busy = false
	return ok
end

return T
