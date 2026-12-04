-- AFTERSKY v3 ConstellationService (ModuleScript, ServerScriptService.Services.ConstellationService)
-- The new constellation ownership model (design doc 03):
--   * PHYSICAL stars are items. You get one by finishing a constellation mission (or from a drop/trade). You can
--     keep up to PouchSize of them in your Star Pouch, or BOND one, which equips it. A physical star is consumed
--     when bonded. If you later bond or equip anything else, the physical star you had equipped is LOST,
--     unless you also own that constellation permanently.
--   * PERMANENT constellations are bought with Robux only. They live in the Vault and can be equipped any time.
--   * Mastery is saved per constellation, so losing a physical star never loses your mastery with it.
--
-- Data lives in the player's profile (any profile system: pass one in with ConstellationService.Init):
--   profile.Constellations = {
--     Equipped  = { Id = "Musashi", Source = "physical" | "permanent" | "throne" } | nil,
--     Pouch     = { { Uid = "...", Id = "Tesla", From = "mission", At = os.time() }, ... },
--     Permanent = { ["Musashi"] = true, ... },
--     Mastery   = { ["Musashi"] = 312, ... },
--   }
local Players = game:GetService("Players")
local MarketplaceService = game:GetService("MarketplaceService")
local HttpService = game:GetService("HttpService")

local Catalog = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("ConstellationCatalog"))

local S = {}
S.BasePouchSize = 3
S.PouchGamepassBonus = 2                      -- "Bigger Star Pouch" gamepass
S.PouchGamepassId = 0                         -- set your gamepass id
S.AutoBondSeconds = 20                        -- a mission star auto-bonds if the player doesn't choose in time

local Profiles = nil                           -- injected: { Get = function(player) return profileTable end, Save = function(player) end }
local Remotes = nil                            -- injected: folder of RemoteEvents/RemoteFunctions
local pending = {}                             -- [player] = { Uid, Id, Deadline } star waiting for Bond / Store choice

local function data(player)
	local p = Profiles.Get(player)
	if not p then
		return nil
	end
	p.Constellations = p.Constellations or {}
	local c = p.Constellations
	c.Pouch = c.Pouch or {}
	c.Permanent = c.Permanent or {}
	c.Mastery = c.Mastery or {}
	return c
end

local function pouchSize(player)
	local size = S.BasePouchSize
	if S.PouchGamepassId ~= 0 then
		local ok, owns = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, S.PouchGamepassId)
		if ok and owns then
			size = size + S.PouchGamepassBonus
		end
	end
	return size
end

local function publish(player)
	-- the client UI (Vault screen, HUD) reads these; the full lists go through the GetState remote
	local c = data(player)
	if not c then
		return
	end
	player:SetAttribute("ConstellationId", c.Equipped and c.Equipped.Id or "")
	player:SetAttribute("ConstellationSource", c.Equipped and c.Equipped.Source or "")
	player:SetAttribute("ConstellationMastery", c.Equipped and (c.Mastery[c.Equipped.Id] or 0) or 0)
	if Remotes and Remotes:FindFirstChild("ConstellationChanged") then
		Remotes.ConstellationChanged:FireClient(player, S.GetState(player))
	end
end

-- What the current equip would cost: true if equipping something else now would destroy a physical star
function S.WouldLoseCurrent(player)
	local c = data(player)
	if not c or not c.Equipped then
		return false
	end
	return c.Equipped.Source == "physical" and not c.Permanent[c.Equipped.Id]
end

local function replaceEquipped(c, newId, newSource)
	local lost = nil
	if c.Equipped and c.Equipped.Source == "physical" and not c.Permanent[c.Equipped.Id] then
		lost = c.Equipped.Id                   -- gone for good (the profile keeps its mastery)
	end
	c.Equipped = { Id = newId, Source = newSource }
	return lost
end

function S.GetState(player)
	local c = data(player)
	if not c then
		return nil
	end
	return {
		Equipped = c.Equipped,
		Pouch = c.Pouch,
		PouchSize = pouchSize(player),
		Permanent = c.Permanent,
		Mastery = c.Mastery,
		Pending = pending[player] and { Id = pending[player].Id, Deadline = pending[player].Deadline } or nil,
	}
end

-- A finished mission (or a drop) gives a physical star. The player chooses Bond or Store; Bond happens on its own
-- after AutoBondSeconds, matching "you get it in physical form and it will be equipped".
function S.ReceiveStar(player, id, from)
	assert(Catalog[id], "unknown constellation " .. tostring(id))
	local star = { Uid = HttpService:GenerateGUID(false), Id = id, From = from or "mission", At = os.time() }
	pending[player] = { Uid = star.Uid, Id = id, Star = star, Deadline = os.time() + S.AutoBondSeconds }
	publish(player)
	task.delay(S.AutoBondSeconds + 0.5, function()
		local p = pending[player]
		if p and p.Uid == star.Uid then
			S.ResolvePending(player, "bond", true)
		end
	end)
	return star
end

-- choice = "bond" or "store". confirmLoss must be true when bonding would destroy the current physical star.
function S.ResolvePending(player, choice, confirmLoss)
	local p = pending[player]
	local c = data(player)
	if not p or not c then
		return false, "nothing pending"
	end
	if choice == "store" then
		if #c.Pouch >= pouchSize(player) then
			return false, "pouch full"
		end
		table.insert(c.Pouch, p.Star)
		pending[player] = nil
		publish(player)
		return true
	end
	if S.WouldLoseCurrent(player) and not confirmLoss then
		return false, "confirm"
	end
	local lost = replaceEquipped(c, p.Id, "physical")
	pending[player] = nil
	publish(player)
	return true, lost
end

-- Bond a stored physical star from the pouch
function S.BondFromPouch(player, uid, confirmLoss)
	local c = data(player)
	if not c then
		return false, "no data"
	end
	for i, star in ipairs(c.Pouch) do
		if star.Uid == uid then
			if S.WouldLoseCurrent(player) and not confirmLoss then
				return false, "confirm"
			end
			table.remove(c.Pouch, i)
			local lost = replaceEquipped(c, star.Id, "physical")
			publish(player)
			return true, lost
		end
	end
	return false, "not in pouch"
end

-- Equip a permanent (Robux) constellation from the vault
function S.EquipPermanent(player, id, confirmLoss)
	local c = data(player)
	if not c or not c.Permanent[id] then
		return false, "not owned"
	end
	if c.Equipped and c.Equipped.Id == id then
		return true
	end
	if S.WouldLoseCurrent(player) and not confirmLoss then
		return false, "confirm"
	end
	local lost = replaceEquipped(c, id, "permanent")
	publish(player)
	return true, lost
end

-- Equip the ??? (Outer God). Only the current global holder may (OuterGodService.IsHolder). It is never stored in
-- Permanent: it belongs to the throne, and leaves the moment the throne passes on.
local OuterGod = nil                           -- injected by OuterGodService.Init via S.SetOuterGod
function S.SetOuterGod(service)
	OuterGod = service
end
function S.EquipThrone(player, confirmLoss)
	local c = data(player)
	if not c or not OuterGod or not OuterGod.IsHolder(player) then
		return false, "not the holder"
	end
	if c.Equipped and c.Equipped.Id == "???" then
		return true
	end
	if S.WouldLoseCurrent(player) and not confirmLoss then
		return false, "confirm"
	end
	local lost = replaceEquipped(c, "???", "throne")
	publish(player)
	return true, lost
end
-- Called by OuterGodService when the throne passes on (Throne Duel) or the star falls (7 days without a login)
function S.RemoveThrone(player)
	local c = data(player)
	if c and c.Equipped and c.Equipped.Source == "throne" then
		c.Equipped = nil
		publish(player)
	end
end

-- Throw away a stored star (it drops as a world item other players can pick up for 60 s, or is destroyed)
function S.DiscardFromPouch(player, uid)
	local c = data(player)
	if not c then
		return false
	end
	for i, star in ipairs(c.Pouch) do
		if star.Uid == uid then
			table.remove(c.Pouch, i)
			publish(player)
			return true, star
		end
	end
	return false
end

function S.GrantPermanent(player, id)
	local c = data(player)
	if not c or not Catalog[id] then
		return false
	end
	c.Permanent[id] = true
	publish(player)
	return true
end

function S.AddMastery(player, amount)
	local c = data(player)
	if not c or not c.Equipped then
		return
	end
	local id = c.Equipped.Id
	c.Mastery[id] = math.min(600, (c.Mastery[id] or 0) + amount)
	player:SetAttribute("ConstellationMastery", c.Mastery[id])
end

-- Moves unlock with mastery (Z 1, X 25, C 75, V 150, F 300; Awakening at 500)
S.Unlocks = { Z = 1, X = 25, C = 75, V = 150, F = 300, Awakening = 500 }
function S.CanUse(player, key)
	local c = data(player)
	if not c or not c.Equipped then
		return false
	end
	local entry = Catalog[c.Equipped.Id]
	if entry and entry.NoMasteryGates and key ~= "Awakening" then
		return true                            -- the ??? : every move from the moment the throne is taken
	end
	return (c.Mastery[c.Equipped.Id] or 0) >= (S.Unlocks[key] or math.huge)
end

-- Robux: one developer product per permanent constellation (ids live in ConstellationCatalog[id].ProductId)
local productToId = {}
local function onReceipt(info)
	local player = Players:GetPlayerByUserId(info.PlayerId)
	local id = productToId[info.ProductId]
	if not player or not id then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	if S.GrantPermanent(player, id) then
		if Profiles.Save then
			Profiles.Save(player)
		end
		return Enum.ProductPurchaseDecision.PurchaseGranted
	end
	return Enum.ProductPurchaseDecision.NotProcessedYet
end

function S.Init(profiles, remotes, receiptRouter)
	Profiles, Remotes = profiles, remotes
	for id, entry in pairs(Catalog) do
		if entry.ProductId and entry.ProductId ~= 0 then
			productToId[entry.ProductId] = id
		end
	end
	-- ProcessReceipt can only have ONE handler per place: register through your receipt router if you have one
	if receiptRouter then
		receiptRouter.Register(productToId, onReceipt)
	else
		MarketplaceService.ProcessReceipt = onReceipt
	end
	if remotes then
		remotes.GetConstellationState.OnServerInvoke = function(player)
			return S.GetState(player)
		end
		remotes.ConstellationAction.OnServerInvoke = function(player, action, arg, confirm)
			if action == "resolve" then
				return S.ResolvePending(player, arg, confirm == true)
			elseif action == "bond" then
				return S.BondFromPouch(player, arg, confirm == true)
			elseif action == "equip" then
				return S.EquipPermanent(player, arg, confirm == true)
			elseif action == "discard" then
				return S.DiscardFromPouch(player, arg)
			end
			return false, "unknown action"
		end
	end
	Players.PlayerRemoving:Connect(function(player)
		local p = pending[player]
		if p then
			-- leaving with a choice open: keep the star safe in the pouch if there's room, else bond it
			local c = data(player)
			if c and #c.Pouch < S.BasePouchSize then
				table.insert(c.Pouch, p.Star)
			elseif c then
				replaceEquipped(c, p.Id, "physical")
			end
			pending[player] = nil
		end
	end)
end

return S
