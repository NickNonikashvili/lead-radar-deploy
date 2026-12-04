-- AFTERSKY v3 Progression (ModuleScript, ReplicatedStorage.Shared.Progression)
-- Levels, XP and the level-gap rules. Used by the server for every damage and XP calculation, and by the
-- client only for display. Tuned with _Source/redesign/progression_sim.py (same formulas; change both together).
--
-- Goals (design doc 08):
--   * A player can fight monsters up to ~5 levels above them with real effort; 8+ above is a wall.
--   * A level 20 player cannot meaningfully hurt a level 500 monster.
--   * Killing something far above you (an "upset") pays out a LOT of XP: at least 1 level per 5 levels of gap.
local P = {}

-- XP needed to go from level L to L + 1
function P.XpToNext(L)
	return math.floor(120 * L ^ 1.6 + 380)
end

-- How many same-level kills a level takes (grows slowly: 22 at L10, 33 at L100, 44 at L1000)
function P.KillsPerLevel(L)
	return 10 + 5 * math.log(L + 1)
end

-- XP for one kill of a level-mL monster by an equal-level player
function P.BaseXp(mL)
	return P.XpToNext(mL) / P.KillsPerLevel(mL)
end

-- XP multiplier by level gap (gap = monster level - player level)
function P.GapBonus(gap)
	if gap <= -10 then
		return 0.25
	elseif gap <= 0 then
		return 1 + gap * 0.075
	elseif gap <= 25 then
		return 1 + 0.12 * gap
	end
	return 4 + 0.04 * (gap - 25)
end

-- XP needed to climb n levels from L
function P.XpForLevels(L, n)
	local total = 0
	for i = 0, n - 1 do
		total = total + P.XpToNext(L + i)
	end
	return total
end

-- XP awarded to one player for a kill. share = this player's share of the damage (0..1).
-- Players who dealt < 10% of the damage get nothing (stops carrying low levels through high zones).
function P.KillXp(playerLevel, monsterLevel, share)
	share = share or 1
	if share < 0.10 then
		return 0
	end
	local gap = monsterLevel - playerLevel
	local xp = P.BaseXp(monsterLevel) * P.GapBonus(gap)
	if gap >= 25 then
		-- the upset rule: at least 1 level for every 5 levels of gap
		xp = math.max(xp, P.XpForLevels(playerLevel, math.floor(gap / 5)))
	end
	return math.floor(xp * share)
end

-- Damage multiplier when a player hits a monster (gap = monster level - player level)
function P.DamageOutMult(gap)
	if gap <= 0 then
		return 1
	end
	return 1 / (1 + (gap / 6) ^ 2.2)
end

-- Damage multiplier when a monster hits a player
function P.DamageInMult(gap)
	if gap <= 0 then
		return math.max(0.6, 1 + gap * 0.02)
	elseif gap <= 25 then
		return 1 + 0.08 * gap
	end
	return 3 + 0.02 * (gap - 25)
end

-- At this gap the hit shows "TOO STRONG" instead of a number (clear feedback instead of silent 0s)
P.TooStrongGap = 12

-- Baseline stats (before gear, stats and constellation): keep monsters and players on the same curve
function P.PlayerBaseHit(L)
	return 10 + L
end
function P.PlayerBaseHealth(L)
	return 100 + 22 * L
end
function P.MonsterHealth(L, rank)
	-- rank: "normal" 1, "elite" 4, "boss" 25, "world" 120
	local m = ({ normal = 1, elite = 4, boss = 25, world = 120 })[rank or "normal"] or 1
	return math.floor(P.PlayerBaseHit(L) * 14 * m)
end
function P.MonsterHit(L, rank)
	local m = ({ normal = 1, elite = 1.4, boss = 2.2, world = 3 })[rank or "normal"] or 1
	return math.floor(P.PlayerBaseHealth(L) * 0.065 * m)
end

-- Stat points: 3 per level (5 stats: Strength, Vitality, Stellar, Agility, Will). Soft cap is applied by the stat
-- formulas in CombatConfig, not here.
P.StatPointsPerLevel = 3

-- PvP: in the Wilds you can't attack a player below 70% of your level unless they are Outlawed or hit you first.
P.PvpProtectRatio = 0.70

-- Constellation move damage (design doc 7.2): BaseHit(level) x tier x grade. Tier 6 = God Tier ultimates only.
P.MoveTierMult = { [1] = 1.0, [2] = 1.8, [3] = 2.8, [4] = 4.0, [5] = 5.5, [6] = 7.5 }
P.GradeMult = { Historical = 1.0, Fable = 1.3, ["God Tier"] = 1.7, ["Outer God"] = 2.2 }
-- An ultimate (F) can't deal more than this share of a same-level player's max health in one cast
P.UltimatePvpCap = { Historical = 0.55, Fable = 0.60, ["God Tier"] = 0.65, ["Outer God"] = 0.70 }
P.MaxHardStun = 1.2          -- seconds (an F may reach P.MaxUltimateStun)
P.MaxUltimateStun = 1.5
P.MaxRoot = 2.0

-- The ??? (Outer God) passive "Eyes Older Than Light": x1.3 to the FINAL value of all five stats (after gear, titles,
-- buffs and soft caps, so it is always a true x1.3). Stats stolen with Tithe of Light are added after this, unmultiplied.
P.OuterGodStatMult = 1.3
function P.FinalStat(softCappedValue, equippedGrade, stolen)
	local v = softCappedValue
	if equippedGrade == "Outer God" then
		v = v * P.OuterGodStatMult
	end
	return v + (stolen or 0)
end

function P.BaseHit(L)
	return 10 + L
end

-- Damage of one constellation move hit before stats, resistances and the level-gap multiplier
function P.MoveDamage(L, tier, grade)
	return P.BaseHit(L) * (P.MoveTierMult[tier] or 1) * (P.GradeMult[grade] or 1)
end

-- Clamp an ultimate's total damage to a player target (call per cast, with the running total for that target)
function P.ClampUltimateVsPlayer(grade, targetMaxHealth, dealtSoFar, nextHit)
	local cap = targetMaxHealth * (P.UltimatePvpCap[grade] or 0.55)
	return math.max(0, math.min(nextHit, cap - dealtSoFar))
end

return P
