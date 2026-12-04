-- AFTERSKY v3 OuterGodService (ModuleScript, ServerScriptService.Services.OuterGodService)
-- The ??? (grade Outer God, "The Emperor of the Outer Night"): design doc 3.3 and data/constellations/outer_god.json.
--   * Exactly ONE holder across every server (a cross-server claim in a DataStore, written with UpdateAsync).
--   * Earned through the hidden ending (the truck horn -> the Firmament Observatory -> The Last Night), or taken from
--     the holder in a Throne Duel. Never sold, never rumored by the Star Seer (catalog entry has Unlisted = true).
--   * Nameless: the holder's name, level, star and stats show as ??? to everyone else and they skip leaderboards.
--   * The star falls if the holder doesn't log in for 7 real days; the Final Condition then re-rolls.
-- Reference implementation: plug in your own profile, title, codex and teleport code where marked INJECT.
local DataStoreService = game:GetService("DataStoreService")
local MessagingService = game:GetService("MessagingService")
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")

local S = {}
S.Id = "???"
S.MinLevel = 2500
S.FableCodexNeeded = 24
S.GodTierCodexNeeded = 8
S.InactiveDays = 7
S.DuelCooldownDays = 7
S.ObservatoryPlaceId = 0                 -- the Firmament Observatory place (reserved servers only)
S.DuelArenaPlaceId = 0                   -- the arena under the broken moon (Even Ground levels)
S.Topic = "AfterskyThrone"

-- Final Condition pool (data: acquisition.final_condition_pool). One is active; it re-rolls when the star returns.
-- INJECT: each check gets (player, ctx); ctx comes from your world/profile services.
S.Conditions = {
	Starshower = function(_, ctx) return ctx.Weather == "Starshower" end,
	AshStorm = function(_, ctx) return ctx.Weather == "Ash Storm" end,
	Midnight = function(_, ctx) return math.abs(Lighting.ClockTime - 0) < 1 / 60 or math.abs(Lighting.ClockTime - 24) < 1 / 60 end,
	NoConstellation = function(_, ctx) return ctx.EquippedId == nil end,
	NoDamageForADay = function(_, ctx) return ctx.InGameDaysSinceDamage >= 1 end,
	EmptyFlask = function(_, ctx) return ctx.FlaskCharges == 0 end,
	NoDeathThreeDays = function(_, ctx) return os.time() - (ctx.LastDeathAt or 0) >= 3 * 86400 end,
	GraveyardEmpty = function(player, ctx) return ctx.OtherPlayersInRegion(player, "The Graveyard of Trucks") == 0 end,
}

local store = DataStoreService:GetDataStore("AfterskyOuterGod")
local Profiles, Constellations, Titles = nil, nil, nil     -- INJECT in Init
local cached = nil                                         -- last known throne record

-- The throne record: { HolderId, Since, LastSeen, Condition, LastDuelAt, Rested = { [userId] = true } }
local function read()
	local ok, rec = pcall(store.GetAsync, store, "Throne")
	if ok and rec == nil then
		ok, rec = pcall(store.UpdateAsync, store, "Throne", function(r)
			return r or { Condition = S.RollCondition() }   -- first launch: pick the condition once, for every server
		end)
	end
	if ok and rec then
		cached = rec
	end
	return cached
end

function S.RollCondition(except)
	local keys = {}
	for k in pairs(S.Conditions) do
		if k ~= except then
			table.insert(keys, k)
		end
	end
	table.sort(keys)
	return keys[Random.new():NextInteger(1, #keys)]
end

function S.IsHolder(player)
	return cached ~= nil and cached.HolderId == player.UserId
end

local function setNameless(player, on)
	player:SetAttribute("Nameless", on)           -- UI shows Theme.HiddenText; leaderboards and Inspect skip this player
	workspace:SetAttribute("LightlessStar", on)   -- the extra black star in this server's sky (Worthy players see it pulse)
end

-- Atomic claim: succeeds only if the throne is empty. Returns true if `player` now holds it.
local function claim(player)
	local won = false
	local ok = pcall(store.UpdateAsync, store, "Throne", function(rec)
		rec = rec or { Condition = S.RollCondition() }
		if rec.HolderId then
			won = false
			return nil                           -- someone else is already remembered: keep the record as is
		end
		rec.HolderId, rec.Since, rec.LastSeen = player.UserId, os.time(), os.time()
		won = true
		return rec
	end)
	return ok and won
end

-- The star falls: clear the holder, re-roll the condition, show every server the line of black light
local function fall(reason)
	local old = nil
	pcall(store.UpdateAsync, store, "Throne", function(rec)
		if not rec or not rec.HolderId then
			return nil
		end
		old = rec.HolderId
		rec.HolderId, rec.Since = nil, nil
		rec.Condition = S.RollCondition(rec.Condition)
		return rec
	end)
	if old then
		pcall(MessagingService.PublishAsync, MessagingService, S.Topic, { Event = "Fall", UserId = old, Reason = reason })
	end
	return old
end

-- Hidden requirements (data: acquisition.requirements). ctx is built by the truck/horn interaction. INJECT ctx fields.
function S.MeetsRequirements(player, ctx)
	local rec = cached or read()
	local cond = rec and S.Conditions[rec.Condition]
	return ctx.Level >= S.MinLevel
		and ctx.FableCodex >= S.FableCodexNeeded
		and ctx.GodTierCodex >= S.GodTierCodexNeeded
		and ctx.InOwnTruckDriverSeat
		and ctx.IsNight
		and cond ~= nil and cond(player, ctx)
end

-- The horn. If every requirement is true, the horn plays the first sound of the game and the player goes to the
-- Observatory; otherwise it's just a horn (never tell the player why).
function S.OnHorn(player, ctx)
	if not S.MeetsRequirements(player, ctx) then
		return false
	end
	ctx.TeleportToReserved(player, S.ObservatoryPlaceId, { Mission = "TheLastNight" })   -- INJECT
	return true
end

-- Called by the Observatory place when the player beats The Last Night
function S.CompleteFinalMission(player)
	if claim(player) then
		read()
		Constellations.EquipThrone(player, true)
		setNameless(player, true)
		return "throne"
	end
	Titles.Grant(player, "Worthy")             -- the dome opens on an empty sky and the note from ???
	return "worthy"
end

-- Throne Duel result (run in the duel arena place). The holder can't decline; once per real week per challenger.
function S.ResolveDuel(holderId, challenger, challengerWon)
	if not challengerWon then
		return false
	end
	local moved = false
	pcall(store.UpdateAsync, store, "Throne", function(rec)
		if not rec or rec.HolderId ~= holderId then
			return nil                           -- the throne changed hands meanwhile: void the duel
		end
		rec.HolderId, rec.Since, rec.LastSeen, rec.LastDuelAt = challenger.UserId, os.time(), os.time(), os.time()
		rec.Rested = rec.Rested or {}
		rec.Rested[tostring(holderId)] = true    -- the old holder gets the Rested title on their next join
		moved = true
		return rec
	end)
	if moved then
		pcall(MessagingService.PublishAsync, MessagingService, S.Topic, { Event = "Passed", From = holderId, To = challenger.UserId })
	end
	return moved
end

local function onJoin(player)
	local rec = read()
	if not rec then
		return
	end
	if rec.Rested and rec.Rested[tostring(player.UserId)] then
		Titles.Grant(player, "Rested")
	end
	if rec.HolderId == player.UserId then
		pcall(store.UpdateAsync, store, "Throne", function(r)
			if r and r.HolderId == player.UserId then
				r.LastSeen = os.time()
				return r
			end
			return nil
		end)
		setNameless(player, true)
	end
end

function S.Init(profiles, constellationService, titles)
	Profiles, Constellations, Titles = profiles, constellationService, titles
	Constellations.SetOuterGod(S)
	read()
	Players.PlayerAdded:Connect(onJoin)
	Players.PlayerRemoving:Connect(function(player)
		if S.IsHolder(player) then
			workspace:SetAttribute("LightlessStar", false)
		end
	end)
	pcall(MessagingService.SubscribeAsync, MessagingService, S.Topic, function(msg)
		local d = msg.Data
		read()
		if d.Event == "Fall" or d.Event == "Passed" then
			local old = Players:GetPlayerByUserId(d.Event == "Fall" and d.UserId or d.From)
			if old then
				Constellations.RemoveThrone(old)
				setNameless(old, false)
			end
			if d.Event == "Fall" then
				workspace:SetAttribute("StarFallAt", os.time())   -- client: one long line of black light falls from the sky
			end
		end
	end)
	-- Inactivity check: any server may notice that the holder has been gone 7 real days
	task.spawn(function()
		while true do
			local rec = read()
			if rec and rec.HolderId and os.time() - (rec.LastSeen or 0) > S.InactiveDays * 86400 then
				fall("inactive")
			end
			task.wait(600)
		end
	end)
end

return S
