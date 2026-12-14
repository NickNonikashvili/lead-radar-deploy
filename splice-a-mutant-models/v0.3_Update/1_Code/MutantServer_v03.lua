--[[
	Grow a Mutant v0.3 - server changes
	Files to change: ServerScriptService/MutantServer (Script), and the services named per edit.
	Spec: design/specs/Rarity_Tiers_and_Bodies.md sections 4 and 6, Splice_Animation.md section 1.
	Plain Lua 5.1 + compound operators. Every edit is small; nothing else in these files changes.
]]

-- ============================================================================================
-- EDIT 1 (MutantServer). ADD with the other GetService lines at the top.
-- ============================================================================================
local MessagingService = game:GetService("MessagingService")

-- ============================================================================================
-- EDIT 2 (MutantServer). ADD right after `function ctx.effect(player, name, payload) ... end`.
-- ============================================================================================

-- An Effect for every player on this server (the Glitch screen when a Glitch is born).
function ctx.effectAll(name, payload)
	EffectEvent:FireAllClients(name, payload or {})
end

-- Cross-server news, at most one message every Config.GLOBAL_EVERY seconds from this server.
-- If MessagingService fails (or in a Studio test), this server still hears it.
local globalQueue, globalBusy = {}, false
local function publishGlobal(text, tierIndex)
	table.insert(globalQueue, { text = text, tier = tierIndex })
	if globalBusy then
		return
	end
	globalBusy = true
	task.spawn(function()
		while #globalQueue > 0 do
			local item = table.remove(globalQueue, 1)
			local ok = pcall(function()
				MessagingService:PublishAsync(Config.GLOBAL_TOPIC, item)
			end)
			if not ok then
				ctx.announce(item.text, "global")
			end
			task.wait(Config.GLOBAL_EVERY)
		end
		globalBusy = false
	end)
end

-- Tells people about a rare mutant. Legendary-Secret: this server. Divine and up: every server.
-- The Glitched tier is never named: its `shown` text is used instead ("?@$73.gndkx!").
-- icon: an emoji; verb: "spliced", "spun", "bought", "found"; from: optional source ("Big Goo").
function ctx.hatchNews(player, m, tierIndex, icon, verb, from)
	tierIndex = tierIndex or DNA.rarityIndex(m)
	if tierIndex < Config.ANNOUNCE_TIER then
		return
	end
	local r = Config.Rarities[tierIndex]
	local text = icon .. " " .. player.DisplayName .. " " .. verb .. " a " .. (r.shown or string.upper(r.name))
		.. " " .. DNA.displayName(m)
	if from then
		text ..= " from " .. from
	end
	text ..= "!"
	if tierIndex >= Config.GLOBAL_TIER then
		publishGlobal(text, tierIndex)
	else
		ctx.announce(text, "legendary")
	end
end

-- ============================================================================================
-- EDIT 3 (MutantServer). ADD once, after the remotes exist (for example just before the
-- PlayerAdded hookup): every server shows the cross-server news, including the one that sent it.
-- ============================================================================================
task.spawn(function()
	local ok, err = pcall(function()
		MessagingService:SubscribeAsync(Config.GLOBAL_TOPIC, function(message)
			local d = message.Data
			if type(d) == "table" and type(d.text) == "string" then
				ToastEvent:FireAllClients(d.text, "global")
			end
		end)
	end)
	if not ok then
		warn("GlobalHatch subscribe failed: " .. tostring(err))
	end
end)

-- ============================================================================================
-- EDIT 4 (MutantServer, Actions.StartSplice). REPLACE the DNA.splice line
--
--	local child, duration, info = DNA.splice(player.UserId, a, b, { catalyst = useCatalyst, essence = essence })
--
-- with this one (the player's luck now feeds the body-mutation roll):
-- ============================================================================================
--	local child, duration, info = DNA.splice(player.UserId, a, b,
--		{ catalyst = useCatalyst, essence = essence, luck = Progression.luck(player, data) })
--
-- Also add `slot = #data.splices` to its return table (after the table.insert), so the client knows
-- which Splicer pad to animate:
--	return { ok = true, duration = duration, overflow = info.overflow, refunded = refunded, slot = #data.splices }
--
-- Do NOT return info.bodyMutated here: the surprise is kept for OPEN.

-- ============================================================================================
-- EDIT 5 (MutantServer, Actions.ClaimSplice). REPLACE the announce block at the end
--
--	if DNA.rarityIndex(child) >= DNA.tierIndexByName("Legendary") then
--		ctx.announce("🧬 " .. player.DisplayName .. " spliced a " .. DNA.rarity(child).name:upper()
--			.. " " .. DNA.displayName(child) .. "!", "legendary")
--	end
--	return {
--		ok = true, child = child, info = sp.info, discovered = found,
--		name = DNA.displayName(child), power = DNA.power(child), rarity = DNA.rarity(child).name,
--	}
--
-- with the function body below (shown as a function so this file parses; paste only its inside).
-- ============================================================================================
local function claimSpliceEnding(player, child, sp, found, index)
	local tierIndex = DNA.rarityIndex(child)
	ctx.hatchNews(player, child, tierIndex, "🧬", "spliced")
	if child.body == Config.Splice.GLITCH_BODY then
		ctx.effectAll("GlitchScreen", { name = player.DisplayName })
	end
	return {
		ok = true, child = child, info = sp.info, discovered = found,
		name = DNA.displayName(child), power = DNA.power(child), rarity = DNA.rarity(child).name,
		tierIndex = tierIndex, slot = index,
	}
end

-- ============================================================================================
-- EDIT 6 (Spin, Shop, Combat). The three other announcements use ctx.hatchNews too, so Divine
-- spins reach every server and the Glitched name never shows. Each REPLACE is the whole if-block.
-- ============================================================================================
-- Spin.spin:   if index >= DNA.tierIndexByName("Legendary") then ctx.announce("🎰 " .. ...) end
--         ->   ctx.hatchNews(player, m, index, "🎰", "spun")
-- Shop.buyDealer: if DNA.rarityIndex(m) >= DNA.tierIndexByName("Legendary") then ctx.announce("💎 " .. ...) end
--         ->   ctx.hatchNews(player, m, nil, "💎", "bought", "the Dealer")
-- Combat (boss legendary drop): ctx.announce("🏆 " .. player.DisplayName .. " got a LEGENDARY " .. ...)
--         ->   ctx.hatchNews(player, m, nil, "🏆", "got", e.name)
-- (ctx is shared, so the services can call ctx.hatchNews like ctx.announce.)

-- ============================================================================================
-- EDIT 7 (World). The client needs to find its own Splicer. Two attributes:
-- ============================================================================================
-- In World.assignPlot, after `plot.owner = player`:
--	plot.model:SetAttribute("OwnerId", player.UserId)
-- In World.releasePlot, after `plot.owner = nil`:
--	plot.model:SetAttribute("OwnerId", nil)
-- Where each plot's Lab_Splicer is placed (Integration_Spec.md section 3, the `for k = 1, 2` loop):
--	splicer:SetAttribute("SplicerPad", k)     -- pad 1 = splice slot 1, pad 2 = slots 2 and 3
-- While the plots are still the v0.2 block floors (no Lab_Splicer per plot), skip the SplicerPad line:
-- the client then uses the shared "Splicer" machine in the Lab.
