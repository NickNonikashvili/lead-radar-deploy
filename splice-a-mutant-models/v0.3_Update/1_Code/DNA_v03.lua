--[[
	Grow a Mutant v0.3 - DNA changes
	File to change: ReplicatedStorage/MutantShared/DNA (ModuleScript)

	Two edits. Nothing else in DNA changes: DNA.rarityIndex already loops over Config.Rarities,
	DNA.short already writes 16.5M, DNA.fromTier works with the new Spin templates.
	Spec: design/specs/Rarity_Tiers_and_Bodies.md section 4 (body mutation).
]]

-- EDIT 1. ADD these four functions right after DNA.rarity(m).

-- Tier of a body (1..12). Unknown bodies count as tier 1.
function DNA.bodyTier(name)
	local b = Config.Bodies[name]
	return (b and b.tier) or 1
end

-- Every body of one tier, in Config.BodyOrder order.
function DNA.bodiesOfTier(tier)
	local list = {}
	for _, name in ipairs(Config.BodyOrder) do
		if DNA.bodyTier(name) == tier then
			table.insert(list, name)
		end
	end
	return list
end

-- The chance that a splice whose chosen body is `body` mutates it (see Config.Splice).
function DNA.bodyMutationChance(body, a, b, luck)
	local s = Config.Splice
	local base = s.BODY_MUTATION and s.BODY_MUTATION[DNA.bodyTier(body)]
	if not base or base <= 0 then
		return 0
	end
	local chance = base
	if a and b and a.body == b.body then
		chance *= s.SAME_BODY_MULT or 1
	end
	chance *= 1 + math.clamp(luck or 0, 0, 1)
	return math.min(chance, s.MUTATION_CAP or 1)
end

-- Rolls the body mutation. Returns the new body name (or nil) and whether it was the 1-in-250,000 glitch.
function DNA.rollBodyMutation(body, a, b, luck, r)
	r = r or rng
	local s = Config.Splice
	if s.GLITCH_ODDS and s.GLITCH_BODY and body ~= s.GLITCH_BODY and r:NextInteger(1, s.GLITCH_ODDS) == 1 then
		return s.GLITCH_BODY, true
	end
	if r:NextNumber() >= DNA.bodyMutationChance(body, a, b, luck) then
		return nil, false
	end
	local options = DNA.bodiesOfTier(DNA.bodyTier(body) + 1)
	if #options == 0 then
		return nil, false
	end
	return options[r:NextInteger(1, #options)], false
end

-- EDIT 2. In DNA.splice, REPLACE its last two lines
--
--	local child = DNA.new(userId, body, traits, aura, element)
--	return child, DNA.spliceDuration(child), info
--
-- with the block below. The timer is worked out BEFORE the mutation, so a long timer never gives
-- the surprise away. The child keeps its traits, aura and element; only the body changes.
-- StartSplice passes the player's luck in opts.luck (see MutantServer_v03.lua).

	-- 6. body mutation (v0.3): rolled when the splice starts, stored with it, never re-rolled
	local duration = DNA.spliceDuration({ body = body, traits = traits, aura = aura, element = element })
	local mutatedBody, glitch = DNA.rollBodyMutation(body, a, b, opts.luck)
	info.bodyMutated = false
	if mutatedBody then
		body = mutatedBody
		info.bodyMutated = true
		info.glitch = glitch
	end

	local child = DNA.new(userId, body, traits, aura, element)
	return child, duration, info
