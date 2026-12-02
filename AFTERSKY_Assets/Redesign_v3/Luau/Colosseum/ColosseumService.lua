-- AFTERSKY v3 ColosseumService (ModuleScript in the SEPARATE Colosseum place of the same universe; design doc 07)
-- Players arrive from the Colosseum Gate in Kindle (TeleportService). Two kinds of people are here:
--   * DUELISTS: queue for a 1v1 (2v2 later). Matched by rating. The winner gets a fixed Star Dust prize from the
--     arena (not from other players), plus Glory.
--   * SPECTATORS: sit in the stands and bet on each duel during a short betting window (pool betting, "pari-mutuel").
--     Duelists may also bet, but only on THEMSELVES (so nobody can profit from throwing a match).
--
-- POLICY SWITCH (read design doc 11 before changing): bets use GLORY by default, a currency earned only by playing
-- the Colosseum, never sold for Robux and never convertible to Star Dust. Wagering a currency that can be bought with
-- Robux (Star Dust, if you sell Star Dust packs) risks breaking Roblox's gambling rules. Only set
-- AllowStarDustBets = true if Star Dust is NOT sold for Robux and you have checked the current Roblox policy.
local Players = game:GetService("Players")

local C = {}
C.BetCurrency = "Glory"
C.AllowStarDustBets = false
C.HouseFee = 0.05
C.BettingWindow = 25                -- seconds before each duel
C.DuelTime = 150                    -- seconds; then sudden death (damage x1.5) for 30 s; then the higher health % wins
C.MaxBetFraction = 0.25             -- you can bet at most 25% of your Glory on one duel...
C.MaxBetAbsolute = 5000             -- ...and never more than this
C.PrizeStarDust = function(avgLevel) return math.floor(2000 + avgLevel * 50) end
C.WinGlory, C.LossGlory = 120, 30
C.SamePairCooldown = 600            -- the same two players can't be matched again for 10 minutes (anti-collusion)
C.RatingK = 32

local Profiles, Economy, Arena = nil, nil, nil   -- Arena: spawns the duelists in the ring and reports the winner
local queue = {}
local current = nil                  -- { A, B, Bets = { [player] = { Side, Amount } }, Open, Started }
local lastPair = {}

local function rating(player)
	return (Profiles.Get(player).ColosseumRating or 1500)
end

function C.JoinQueue(player)
	for _, p in ipairs(queue) do
		if p == player then
			return false
		end
	end
	table.insert(queue, player)
	return true
end

function C.LeaveQueue(player)
	for i, p in ipairs(queue) do
		if p == player then
			table.remove(queue, i)
			return true
		end
	end
	return false
end

local function pairKey(a, b)
	local x, y = a.UserId, b.UserId
	if x > y then
		x, y = y, x
	end
	return x .. ":" .. y
end

-- Closest ratings that haven't fought each other recently
local function makePair()
	if #queue < 2 then
		return nil
	end
	table.sort(queue, function(a, b) return rating(a) < rating(b) end)
	for i = 1, #queue - 1 do
		local a, b = queue[i], queue[i + 1]
		local k = pairKey(a, b)
		if not lastPair[k] or os.clock() - lastPair[k] > C.SamePairCooldown then
			table.remove(queue, i + 1)
			table.remove(queue, i)
			lastPair[k] = os.clock()
			return a, b
		end
	end
	return nil
end

-- Pool odds for the UI: each side's pool and the payout per 1 bet if that side wins
function C.GetPools()
	if not current then
		return nil
	end
	local pa, pb = 0, 0
	for _, bet in pairs(current.Bets) do
		if bet.Side == "A" then
			pa = pa + bet.Amount
		else
			pb = pb + bet.Amount
		end
	end
	local total = (pa + pb) * (1 - C.HouseFee)
	return { A = pa, B = pb, PayA = pa > 0 and total / pa or 0, PayB = pb > 0 and total / pb or 0 }
end

function C.PlaceBet(player, side, amount)
	if not current or not current.Open then
		return false, "closed"
	end
	if side ~= "A" and side ~= "B" then
		return false, "side"
	end
	-- duelists may only back themselves
	if player == current.A and side ~= "A" then
		return false, "self only"
	end
	if player == current.B and side ~= "B" then
		return false, "self only"
	end
	local currency = (C.AllowStarDustBets and C.BetCurrency == "StarDust") and "StarDust" or "Glory"
	local have = Economy.Balance(player, currency)
	amount = math.floor(tonumber(amount) or 0)
	local cap = math.min(C.MaxBetAbsolute, math.floor(have * C.MaxBetFraction))
	if amount <= 0 or amount > cap then
		return false, "amount"
	end
	if current.Bets[player] then
		return false, "already bet"
	end
	if not Economy.Spend(player, currency, amount) then
		return false, "funds"
	end
	current.Bets[player] = { Side = side, Amount = amount, Currency = currency }
	return true, C.GetPools()
end

local function settle(winnerSide)
	local pools = C.GetPools()
	for player, bet in pairs(current.Bets) do
		if player.Parent then
			if winnerSide == nil then
				Economy.Give(player, bet.Currency, bet.Amount)                       -- draw / cancelled: refund
			elseif (winnerSide == "A" and pools.B == 0) or (winnerSide == "B" and pools.A == 0) then
				Economy.Give(player, bet.Currency, bet.Amount)                       -- nobody on the other side: refund
			elseif bet.Side == winnerSide then
				local pay = winnerSide == "A" and pools.PayA or pools.PayB
				Economy.Give(player, bet.Currency, math.floor(bet.Amount * pay))
			end
		end
	end
end

local function updateRatings(winner, loser)
	local pw, pl = Profiles.Get(winner), Profiles.Get(loser)
	local rw, rl = pw.ColosseumRating or 1500, pl.ColosseumRating or 1500
	local expected = 1 / (1 + 10 ^ ((rl - rw) / 400))
	local delta = math.floor(C.RatingK * (1 - expected) + 0.5)
	pw.ColosseumRating, pl.ColosseumRating = rw + delta, rl - delta
end

-- One duel cycle: pair -> betting window -> fight -> settle
local function runDuel(a, b)
	current = { A = a, B = b, Bets = {}, Open = true }
	task.wait(C.BettingWindow)
	current.Open = false
	local winner = Arena.RunDuel(a, b, C.DuelTime)     -- yields; returns the winning Player or nil (draw/leave)
	local side = winner == a and "A" or (winner == b and "B" or nil)
	settle(side)
	if winner then
		local loser = winner == a and b or a
		local avg = ((Profiles.Get(a).Level or 1) + (Profiles.Get(b).Level or 1)) / 2
		Economy.Give(winner, "StarDust", C.PrizeStarDust(avg))
		Economy.Give(winner, "Glory", C.WinGlory)
		if loser.Parent then
			Economy.Give(loser, "Glory", C.LossGlory)
		end
		updateRatings(winner, loser)
	end
	current = nil
end

function C.Init(profiles, economy, arena, remotes)
	Profiles, Economy, Arena = profiles, economy, arena
	task.spawn(function()
		while true do
			local a, b = makePair()
			if a and b and a.Parent and b.Parent then
				runDuel(a, b)
			else
				task.wait(2)
			end
		end
	end)
	Players.PlayerRemoving:Connect(C.LeaveQueue)
	if remotes then
		remotes.ColosseumQueue.OnServerInvoke = function(player, join)
			return join and C.JoinQueue(player) or C.LeaveQueue(player)
		end
		remotes.ColosseumBet.OnServerInvoke = function(player, side, amount)
			return C.PlaceBet(player, side, amount)
		end
		remotes.ColosseumPools.OnServerInvoke = function()
			return C.GetPools()
		end
	end
end

return C
