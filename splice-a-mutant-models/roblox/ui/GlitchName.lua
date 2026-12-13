--[[
	Splice a Mutant - GlitchName

	The top rarity tier is stored as "Glitched" but never shown by that name. Wherever a tier name is
	shown, attach this to the TextLabel: it shows "?@$73.gndkx!" and keeps scrambling it
	(design/specs/Rarity_Tiers_and_Bodies.md, section 1.1). Client only.

		local GlitchName = require(ReplicatedStorage.GlitchName)
		local stop = GlitchName.attach(label)   -- stop() ends it; it also ends when the label is removed
]]

local REST = "?@$73.gndkx!"
local POOL = "?@$73.gndkx!,&/)#%*<>{}|~"
local STEP = 0.07 -- seconds between scrambles
local SNAP_EVERY, SNAP_FOR = 1.2, 0.15 -- snaps back to the resting text so it reads as one word

local GlitchName = {}
GlitchName.REST = REST

function GlitchName.attach(label: TextLabel): () -> ()
	local alive, t = true, 0
	task.spawn(function()
		while alive and label.Parent do
			t += STEP
			if t % SNAP_EVERY < SNAP_FOR then
				label.Text = REST
			else
				local chars = string.split(REST, "")
				for _ = 1, math.random(1, 3) do
					local i, j = math.random(1, #chars), math.random(1, #POOL)
					chars[i] = string.sub(POOL, j, j)
				end
				label.Text = table.concat(chars)
			end
			task.wait(STEP)
		end
		if label.Parent then
			label.Text = REST
		end
	end)
	return function()
		alive = false
	end
end

return GlitchName
