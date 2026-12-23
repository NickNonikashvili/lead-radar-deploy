-- AFTERSKY LoadingConfig (ModuleScript, child of the AfterskyLoading LocalScript in ReplicatedFirst)
-- Upload the PNGs in UI/LoadingScreen/ and paste their asset ids below. Any id left at 0 uses a built-in fallback,
-- so the screen works before anything is uploaded.
local C = {}

C.Images = {
	-- The background of the loading AND title screen. Roblox shrinks every picture to 1024 pixels, so upload the six
	-- pieces from UI/LoadingScreen/KeyArt_Tiles/ (1 2 3 on top, 4 5 6 below): the script joins them, sharp on any display.
	KeyArt1 = "rbxassetid://0", KeyArt2 = "rbxassetid://0", KeyArt3 = "rbxassetid://0",
	KeyArt4 = "rbxassetid://0", KeyArt5 = "rbxassetid://0", KeyArt6 = "rbxassetid://0",
	KeyArt = "rbxassetid://0",      -- or only this: Loading_KeyArt.png as one picture (softer)
	Logo = "rbxassetid://0",        -- Loading_Logo.png (transparent wordmark)
	Star = "rbxassetid://0",        -- Loading_Star.png (progress star)
	Vignette = "rbxassetid://0",    -- Loading_Vignette.png (optional; gradients are used when 0)
}

-- GDD opening: "BLACK. A heartbeat. Then a truck horn, stretched long and low, like a whale calling across a dead ocean."
C.Sounds = {
	Ambience = "rbxassetid://0",    -- low wind over the valley, loops while loading
	Heartbeat = "rbxassetid://0",   -- one heartbeat (played twice on wake)
	TruckHorn = "rbxassetid://0",   -- the long, low horn
	Chime = "rbxassetid://0",       -- soft chime when loading is done
}

C.Tagline = "The stars fell. You woke up. Remember them."

-- Status lines cycle under the progress bar while loading (no gameplay hints: GDD section 13).
C.StatusLines = {
	"Remembering",
	"Counting the fallen stars",
	"The Lantern is still burning",
	"Listening for the horn",
	"Waking the Strays",
}

-- Lore lines fade in and out at the bottom. Mood only: never a hint or a secret.
C.LoreLines = {
	"The sky is empty because every star has fallen, and each one was a legend.",
	"Everyone remembers the light.",
	"There used to be so many. You'd have loved it.",
	"There's a town over the ridge. Follow the only light.",
	"A forgotten story does not simply end.",
	"Somewhere, right now, a star is falling.",
}

C.UseMainMenu = true         -- after "press any key", show the title screen (AfterskyUI.MainMenu)
C.WakePrompt = { First = "wake", Returning = "continue" }

C.MinimumShowTime = 4        -- seconds the screen stays up even on a fast load
C.Timeout = 25               -- after this, the wake prompt appears even if loading isn't finished
C.StreamRadiusWait = 10      -- seconds to wait for StreamingEnabled content around the spawn
C.KenBurnsSeconds = 45

-- Content to preload (asset ids or instances). The four loading images are always preloaded first.
C.PreloadIds = {
	-- add UI kit image ids, the HUD font faces, the spawn area's key textures, ambience sounds...
}

local rgb = Color3.fromRGB
C.Colors = {
	Ink = rgb(8, 9, 12), Bone = rgb(232, 226, 212), BoneDim = rgb(170, 164, 152),
	WhiteGold = rgb(255, 241, 193), Amber = rgb(255, 179, 71), Track = rgb(70, 68, 64),
}

local function family(name, weight, style)
	local ok, f = pcall(function()
		return Font.fromName(name, weight or Enum.FontWeight.Regular, style or Enum.FontStyle.Normal)
	end)
	if ok and f then
		return f
	end
	return Font.fromEnum(Enum.Font.GothamMedium)
end
C.Fonts = {
	Title = family("Merriweather", Enum.FontWeight.Bold),
	Tagline = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	Lore = family("Merriweather", Enum.FontWeight.Light, Enum.FontStyle.Italic),
	Status = family("Montserrat", Enum.FontWeight.SemiBold),
	Small = family("Montserrat", Enum.FontWeight.Medium),
}

-- The server can publish the Lantern's Count (stars remembered across all servers) as a ReplicatedStorage attribute.
C.CountAttribute = "StarsRemembered"
-- The server can set this player attribute (true / false) from the saved profile. If it's unset, the player is treated as new.
C.FirstJoinAttribute = "FirstJoin"
-- Optional RemoteEvent the screen fires when the player wakes (server can start the waking-cab sequence).
C.WokeRemotePath = { "Remotes", "PlayerWoke" }      -- under ReplicatedStorage; must match AfterskyServer
-- First join only: after the heartbeat and horn, play the entrance scene (Story/EntranceScene) if its
-- ModuleScript is in ReplicatedFirst. The world fades in on the cab when it ends.
C.PlayEntranceScene = true
C.EntranceModuleName = "EntranceScene"

-- Draws the background in parent: it always fills the whole frame, is never stretched, and starts invisible.
-- Returns nil when no picture is set, else { Holder = frame to zoom, Images = labels to fade in }.
function C.DrawKeyArt(parent, zoom)
	local function has(id)
		return type(id) == "string" and id ~= "" and id ~= "rbxassetid://0"
	end
	local ids = {}
	for i = 1, 6 do
		if has(C.Images["KeyArt" .. i]) then
			table.insert(ids, C.Images["KeyArt" .. i])
		end
	end
	local columns, rows = 3, 2
	if #ids < 6 then
		ids, columns, rows = { C.Images.KeyArt }, 1, 1
		if not has(ids[1]) then
			return nil
		end
	end
	local function frame(name, size, to)
		local f = Instance.new("Frame")
		f.Name = name
		f.BackgroundTransparency = 1
		f.BorderSizePixel = 0
		f.AnchorPoint = Vector2.new(0.5, 0.5)
		f.Position = UDim2.fromScale(0.5, 0.5)
		f.Size = size
		f.ZIndex = 0
		f.Parent = to
		return f
	end
	local holder = frame("Art", UDim2.fromScale(zoom, zoom), parent)
	holder.AnchorPoint, holder.Position = Vector2.new(0.5, 0), UDim2.fromScale(0.5, 0)      -- zooms from the top, so the moon stays whole
	local cover = frame("Cover", UDim2.fromScale(1, 1), holder)
	cover.AnchorPoint, cover.Position = Vector2.new(0.85, 0), UDim2.fromScale(0.85, 0)       -- what doesn't fit is cut from the left and the bottom
	local images = {}
	for i, id in ipairs(ids) do
		local x, y = (i - 1) % columns, math.floor((i - 1) / columns)
		local m = Instance.new("ImageLabel")
		m.Name = "Piece" .. i
		m.Image = id
		m.ImageTransparency = 1
		m.BackgroundTransparency = 1
		m.BorderSizePixel = 0
		m.Position = UDim2.fromScale(x / columns, y / rows)
		m.Size = UDim2.new(1 / columns, x < columns - 1 and 1 or 0, 1 / rows, y < rows - 1 and 1 or 0)      -- 1 px overlap: no seams
		m.Parent = cover
		table.insert(images, m)
	end
	local function fit()
		local v = parent.AbsoluteSize
		if v.X < 1 or v.Y < 1 then
			v = workspace.CurrentCamera.ViewportSize
		end
		local shape = (v.X / v.Y) / (16 / 9)
		cover.Size = shape > 1 and UDim2.fromScale(1, shape) or UDim2.fromScale(1 / shape, 1)
	end
	fit()
	parent:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
	return { Holder = holder, Images = images }
end

return C
