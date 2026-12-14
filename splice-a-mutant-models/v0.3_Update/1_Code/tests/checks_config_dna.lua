-- v0.3 Config + DNA checks, run against the real v0.2 modules with the v0.3 edits applied
local Config = load("Config")
local DNA = load("DNA", "Config")
local OldConfig = load("ConfigOld")
local OldDNA = load("DNAOld", "ConfigOld")
local pass, fail = 0, 0
local function check(cond, msg)
	if cond then pass += 1; print("ok    " .. msg) else fail += 1; print("FAIL  " .. msg) end
end
local function near(a, b, tol) return math.abs(a - b) <= tol end

-- 1. Tables
check(#Config.BodyOrder == 32, "32 bodies in BodyOrder")
local missing = 0
for _, n in ipairs(Config.BodyOrder) do if not Config.Bodies[n] then missing += 1 end end
check(missing == 0, "every BodyOrder name has a Config.Bodies entry")
local nb = 0; for _ in pairs(Config.Bodies) do nb += 1 end
check(nb == 32, "Config.Bodies has exactly 32 entries")
check(#Config.Rarities == 12, "12 rarities")
local asc = true
for i = 2, 12 do if Config.Rarities[i].minPower <= Config.Rarities[i - 1].minPower then asc = false end end
check(asc, "rarity minimums go up")
local bottoms = true
for _, n in ipairs(Config.BodyOrder) do
	local m = DNA.new(1, n, {}, 1, nil)
	if DNA.rarityIndex(m) ~= Config.Bodies[n].tier then bottoms = false; print("   ", n, DNA.rarityIndex(m), Config.Bodies[n].tier) end
end
check(bottoms, "a plain body's rarity equals its tier field")
local perTier = {}
for _, n in ipairs(Config.BodyOrder) do local t = Config.Bodies[n].tier; perTier[t] = (perTier[t] or 0) + 1 end
local every = true; for t = 1, 12 do if not perTier[t] then every = false end end
check(every, "every tier has at least one body")
check(#Config.Spin.Tiers == 8, "8 spin tiers")
local names, w = true, 0
for i, t in ipairs(Config.Spin.Tiers) do
	if t.name ~= Config.Rarities[i].name then names = false end
	w += t.weight
	for _, b in ipairs(t.bodies) do if not Config.Bodies[b] then names = false; print("   unknown spin body", b) end end
end
check(names, "spin row i is rarity i, all spin bodies exist")
check(near(w, 100, 1e-9), "spin weights add up to 100 (" .. w .. ")")
check(Config.Spin.Tiers[Config.Spin.PITY_TIER].name == "Epic", "pity tier is still Epic")
local mono, prev = true, 0
for _, s in ipairs(Config.Specimens) do
	assert(Config.Bodies[s.body], s.body)
	local payback = s.price / (Config.Bodies[s.body].power * Config.TANK_INCOME_PER_POWER)
	if payback < prev then mono = false; print("   payback drops at", s.body, payback, prev) end
	prev = payback
end
check(mono, "specimen payback time never drops as bodies get stronger")
check(Config.DATASTORE == "SpliceAMutant_v2", "DataStore name unchanged (saves kept)")
check(Config.GAME_NAME == "Grow a Mutant" and Config.VERSION == "0.3.0", "name and version")
for _, key in ipairs({ "Dealer", "Codes", "Passes", "Products", "Enemies", "Bosses", "Quests", "Traits", "Auras" }) do
	assert(Config[key], key)
end
check(Config.Spin.COST_BASE == 400 and Config.Spin.PITY == 40, "other Spin fields kept")

-- 2. Old saves: the six v0.2 bodies give the same power as before
local same = true
for _, b in ipairs(OldConfig.BodyOrder) do
	for aura = 1, 6 do
		local m = { body = b, traits = { "Wings", "Glow" }, aura = aura, element = "Fire" }
		if not near(DNA.power(m), OldDNA.power(m), 1e-9) then same = false end
		local r1, r2 = DNA.rarity(m).name, OldDNA.rarity(m).name
		if DNA.power(m) < 1500 and r1 ~= r2 then same = false; print("   rarity changed", b, aura, r1, r2) end
	end
end
check(same, "v0.2 mutants keep their power (and rarity below Secret)")

-- 3. Spin: every template lands in its own tier, every body appears
for i, tier in ipairs(Config.Spin.Tiers) do
	local exact, n, seen = 0, 3000, {}
	for _ = 1, n do
		local m = DNA.fromTier(1, tier)
		if DNA.rarityIndex(m) == i then exact += 1 end
		seen[m.body] = (seen[m.body] or 0) + 1
	end
	local all = true
	for _, b in ipairs(tier.bodies) do if (seen[b] or 0) < n * 0.08 then all = false end end
	check(exact == n and all, string.format("spin %-9s lands in its tier %d/%d, every body >= 8%%", tier.name, exact, n))
end
local maxSpin = 0
for i = 1, #Config.Spin.Tiers do maxSpin = i end
check(maxSpin <= 8, "the wheel never offers Celestial or higher")

-- 4. Splicing never makes things worse; body mutation only climbs
local bodies = Config.BodyOrder
local worse, climbs, badClimb = 0, 0, 0
for k = 1, 20000 do
	local a = DNA.new(1, bodies[math.random(1, 31)], { DNA.randomTrait({}) }, math.random(1, 6), nil)
	local b = DNA.new(1, bodies[math.random(1, 31)], {}, math.random(1, 6), (math.random() < 0.5) and "Fire" or nil)
	local child, duration, info = DNA.splice(1, a, b, { luck = math.random() * 0.6 })
	local pa, pb = Config.Bodies[a.body].power, Config.Bodies[b.body].power
	if Config.Bodies[child.body].power < math.max(pa, pb) then worse += 1 end
	if child.aura < math.max(a.aura, b.aura) then worse += 1 end
	if info.bodyMutated then
		climbs += 1
		local strong = (pa >= pb) and a.body or b.body
		if DNA.bodyTier(child.body) ~= DNA.bodyTier(strong) + 1 and not info.glitch then badClimb += 1 end
		local plain = DNA.spliceDuration({ body = strong, traits = child.traits, aura = child.aura, element = child.element })
		if duration ~= plain then badClimb += 1 end
	end
end
check(worse == 0, "20,000 splices: never a weaker body or a lower aura")
check(climbs > 0 and badClimb == 0, "body mutations go exactly one tier up and keep the un-mutated timer (" .. climbs .. " seen)")

-- 5. Body-mutation chances match the spec
local function rate(bodyA, bodyB, luck, n)
	local hits = 0
	for _ = 1, n do
		local a = DNA.new(1, bodyA, {}, 1, nil)
		local b = DNA.new(1, bodyB, {}, 1, nil)
		local _, _, info = DNA.splice(1, a, b, { luck = luck })
		if info.bodyMutated and not info.glitch then hits += 1 end
	end
	return hits / n
end
check(near(rate("Crab", "Blob", 0, 40000), 0.06, 0.006), "Uncommon body, different parents: 6%")
check(near(rate("Crab", "Crab", 0, 40000), 0.12, 0.008), "same body doubles it: 12%")
check(near(rate("Crab", "Crab", 0.5, 40000), 0.18, 0.01), "luck 0.5 multiplies by 1.5: 18%")
check(near(rate("Dragon", "Blob", 0, 40000), 0.04, 0.005), "Mythic body: 4%")
check(near(rate("Ouroboros", "Ouroboros", 0, 40000), 0.02, 0.004), "two Ouroboros: 2% Glitch")
check(near(DNA.bodyMutationChance("Ouroboros", { body = "Ouroboros" }, { body = "Ouroboros" }, 5), 0.04, 1e-9),
	"luck is capped: two Ouroboros never pass 4%")
check(DNA.bodyMutationChance("Blob", { body = "Blob" }, { body = "Blob" }, 1) <= Config.Splice.MUTATION_CAP, "cap holds")
check(rate("Glitch", "Glitch", 1, 5000) == 0, "Glitch never mutates")
local into = {}
for _ = 1, 4000 do
	local nb2 = DNA.rollBodyMutation("Wolf", { body = "Wolf" }, { body = "Wolf" }, 10)
	if nb2 then into[nb2] = true end
end
check(into.Kraken and into.Griffin and into.Hydra and not into.Wolf, "an Epic body mutates into any Legendary body")

-- 6. The 1-in-250,000 glitch: forced with a fake Random
local fake = { NextInteger = function(_, a, b) return 1 end, NextNumber = function() return 0.99 end }
local g, isGlitch = DNA.rollBodyMutation("Blob", { body = "Blob" }, { body = "Rat" }, 0, fake)
check(g == "Glitch" and isGlitch == true, "the glitch roll gives the Glitch body from any splice")
local never = { NextInteger = function(_, a, b) return b end, NextNumber = function() return 0.999 end }
check(DNA.rollBodyMutation("Blob", { body = "Blob" }, { body = "Rat" }, 0, never) == nil, "no glitch, no mutation on a high roll")

-- 7. Numbers quoted in the docs
local top = { body = "Glitch", traits = { "Void", "Giant", "Crystal", "Wings" }, aura = 6, element = "Fire" }
print("   strongest:", DNA.power(top), DNA.short(DNA.power(top)), DNA.rarity(top).name)
check(near(DNA.power(top), 16453125, 1e-6) and DNA.rarityIndex(top) == 12, "strongest mutant = 16,453,125 power, Glitched")
print("   short:", DNA.short(16453125), " plain Glitch dissolves for:", DNA.dissolveValue({ body = "Glitch", traits = {}, aura = 1 }))
check(Config.Rarities[12].shown == "?@$73.gndkx!", "Glitched shows as ?@$73.gndkx!")

print(string.format("\n%d passed, %d failed", pass, fail))
