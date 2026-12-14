--[[
	Grow a Mutant v0.3 - client changes
	Files to change: StarterPlayerScripts/MutantClient (LocalScript) and its UI and Effects modules.
	New module:      MutantClient/SpliceFx  (1_Code/SpliceFx.lua)
	Specs: design/specs/Splice_Animation.md, design/specs/Rarity_Tiers_and_Bodies.md section 2.

	Each edit names the code it replaces. The snippets are written as small functions so this file
	parses; paste only what is inside them. Plain Lua 5.1 + compound operators.
]]

-- ============================================================================================
-- EDIT 1 (MutantClient). Load SpliceFx next to the other modules and keep Splicers brewing.
-- ============================================================================================
-- After   local Effects     = require(script.Effects)
--	local SpliceFx    = require(script.SpliceFx)
-- After   App.UI, App.PetRenderer, App.Controls, App.Effects = UI, PetRenderer, Controls, Effects
--	App.SpliceFx = SpliceFx
--	SpliceFx.init(App)
-- In apply(s), inside `if s.full then ... end`, after `App.state = s`:
--	SpliceFx.resume(s)

-- ============================================================================================
-- EDIT 2 (Effects.effect). ADD one more branch before the final `end` of the if-chain:
-- ============================================================================================
local function effectsBranch(App, name, payload)
	if name == "GlitchScreen" then
		App.SpliceFx.glitchScreen(nil, payload.name)
	end
end

-- ============================================================================================
-- EDIT 3 (UI, Splicer panel, the "START SPLICE" button). After `if r.ok then`, ADD as the first line:
-- ============================================================================================
local function startSpliceOk(App, a, b, r)
	App.SpliceFx.started(a, b, r.slot)   -- a, b are the parents' DNA (the panel's local a, b)
end

-- ============================================================================================
-- EDIT 4 (UI, Splicer panel, the "OPEN" button). REPLACE the whole `if r.ok then ... elseif` body,
-- from `local extra = ""` to `UI.toast("Born: " ...)`, with the body of this function. The old
-- banner and toasts now wait for the animation; the panel closes so the player sees the Splicer.
-- ============================================================================================
local function openOk(App, UI, Config, DNA, r)
	UI.close()
	App.SpliceFx.claimed(r, function()
		local extra = ""
		if r.info and r.info.mutated then
			extra ..= "  🧬 New trait!"
		end
		if r.info and r.info.upgraded then
			extra ..= "  ✨ Aura up!"
		end
		if r.info and r.info.newElement then
			extra ..= "  🔥 New element!"
		end
		if r.info and r.info.bodyMutated then
			extra ..= "  ☢️ Body mutation!"
		end
		local tierIndex = r.tierIndex or DNA.tierIndexByName(r.rarity)
		UI.banner(App.SpliceFx.tierName(tierIndex), Config.Rarities[tierIndex].color, tierIndex)
		UI.toast("Born: " .. r.name .. " (⚡" .. DNA.short(r.power) .. ")" .. extra, "good")
	end)
end

-- ============================================================================================
-- EDIT 5 (UI). REPLACE UI.banner so a Glitched banner scrambles. Same behaviour for every other tier.
-- (shown as a local function; in UI it stays `function UI.banner(text, color, tierIndex)`)
-- ============================================================================================
local stopBannerGlitch = nil
local function banner(App, UI, Config, T, TweenService, bannerLabel, text, color, tierIndex)
	if stopBannerGlitch then
		stopBannerGlitch()
		stopBannerGlitch = nil
	end
	bannerLabel.Text = text
	bannerLabel.TextColor3 = color or T.gold
	bannerLabel.TextTransparency = 0
	bannerLabel.TextStrokeTransparency = 0.2
	bannerLabel.Size = UDim2.fromOffset(500, 70)
	TweenService:Create(bannerLabel, TweenInfo.new(0.25, Enum.EasingStyle.Back), { Size = UDim2.fromOffset(700, 90) }):Play()
	if tierIndex and Config.Rarities[tierIndex] and Config.Rarities[tierIndex].shown then
		stopBannerGlitch = App.SpliceFx.tierText(bannerLabel, tierIndex)
	end
	task.delay(1.4, function()
		TweenService:Create(bannerLabel, TweenInfo.new(0.5), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
		task.wait(0.5)
		if stopBannerGlitch then
			stopBannerGlitch()
			stopBannerGlitch = nil
		end
	end)
end
-- UI.spin: pass the tier index too:
--	UI.banner(App.SpliceFx.tierName(r.result.tierIndex) .. "!", tierColor, r.result.tierIndex)

-- ============================================================================================
-- EDIT 6 (UI). Tier names and card colours. The Glitched tier must never show the word "Glitched".
-- ============================================================================================
-- a) Wherever a rarity name is shown as text (mutantCard, the selected-mutant label, the Dealer card,
--    the last-spin card, the Index), write `(r.shown or r.name)` instead of `r.name`. On long-lived
--    labels you may use App.SpliceFx.tierText(label, index) instead: it scrambles the Glitched name.
-- b) mutantCard: dark tiers (Secret, Cosmic, Glitched) have their own card colour and edge:
--	BackgroundColor3 = selected and T.card2 or (r.card or T.card)
--	stroke(selected and T.text or (r.edge or r.color), selected and 3 or 1.5)
-- c) The rest of the tier look (shine, pulse, stars, nebula, molten, glitch, as named by
--    Config.Rarities[i].fx) is in design/specs/Rarity_Tiers_and_Bodies.md section 2 and the UI design
--    package. It is cosmetic: do a/b first, the effects later.

-- ============================================================================================
-- EDIT 7 (UI). Cross-server news gets a big gold toast.
-- ============================================================================================
-- In TOAST_COLOR add:   global = T.gold,
-- In UI.toast change:   local big = kind == "legendary" or kind == "boss" or kind == "level" or kind == "global"

return { effectsBranch = effectsBranch, startSpliceOk = startSpliceOk, openOk = openOk, banner = banner }
