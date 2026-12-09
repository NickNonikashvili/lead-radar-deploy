# 10 — Monetization

Game passes, developer products, codes, the policy rules the design follows, and how Robux
purchases are processed. Code: `Config.Passes`, `Config.Products`, `Config.Codes`; grants and
receipts in `MutantServer`; pass checks in `PlayerData`; store buttons in the client UI.

One pass adds **zone slots (tank slots in code)**; "zone slots" is used below.

**All IDs are 0 in v0.2.** With id 0, a pass counts as not owned (`PlayerData.hasPass` returns
false), a product cannot be granted, and the UI shows "Soon" (products: toast "X is coming soon").
Paste the real Roblox IDs into `Config` to switch them on.

---

## 1. Game passes (`Config.Passes`)

| Key | Name | Price (Robux) | Store text | Exact effect in code | Where in code |
|---|---|---|---|---|---|
| `ExtraSplicer` | Triple Splicer | 199 | Run 3 splices at once | Splicer slots 1 → 3 | `splicerSlots()` |
| `AutoTarget` | Auto Target | 349 | Pets pick their own targets | When pets have no valid target, they pick the nearest hittable breakable or enemy within 60 studs, every 0.5 s | `Pets.tick` |
| `ExtraEquip` | +1 Equip Slot | 249 | Bring one more mutant along | Equip slots +1 (max 4) | `Progression.equipSlots` |
| `ExtraTanks` | +4 Tanks | 199 | Four more earning tanks | Zone slots +4, capped at 16 | `PlayerData.tankSlots` |
| `OfflineStorage` | 24h Offline | 149 | Tanks earn for 24 h offline | Pending-coin cap 8 h → 24 h, online and offline | `offlineCap()` |
| `DoubleCoins` | 2x Coins | 399 | Double all coins, forever | Coin multiplier ×2 (all coin rewards and zone-slot income; not codes) | `Progression.coinMult` |
| `DoubleXP` | 2x XP | 299 | Double all XP, forever | XP multiplier ×2 | `Progression.xpMult` |
| `VIP` | VIP | 499 | +10% luck, +10% coins, VIP tag | Luck +0.1 (added); coin multiplier ×1.1 | `Progression.luck`, `Progression.coinMult` |

How ownership is checked (`PlayerData.hasPass`): the first time a pass matters in a session, the
server calls `UserOwnsGamePassAsync` and caches the answer for the session. Buying a pass in game
fires `PromptGamePassPurchaseFinished`, which marks it owned at once (`PlayerData.grantPass`) and
shows "Thank you! <name> is active."

> **Check:** the VIP pass promises a "VIP tag" in its store text, but no code shows a tag anywhere.

> **Check:** if the ownership call fails (a Roblox error), "not owned" is cached for the rest of the session. A paying player then loses the pass's effect (for example zone slots 13–16 stop earning and are hidden) until they rejoin.

## 2. Developer products (`Config.Products`)

| Key | Name | Price | Store text | Exact effect in code (`Grants`) |
|---|---|---|---|---|
| `Spin1` | 1 Spin | 49 | One spin of the Mutant Wheel | +1 spin credit |
| `Spin10` | 10 Spins | 399 | Ten spins, 20% off | +10 spin credits |
| `Catalyst` | Catalyst | 49 | Guaranteed new trait next splice | +1 Catalyst |
| `EssencePack` | Essence Pack | 79 | 3 random element essences | 3 essences, each element picked at random (25% each) |
| `InstantSplice` | Instant Splice | 25 | Finish your oldest splice now | +1 Instant Splice; if a splice is running, the first running one finishes now and the credit is used. Otherwise it is kept. |
| `StatReset` | Stat Reset | 99 | Re-spend all your stat points | All spent stat points come back (`Progression.resetStats`) |
| `CoinBoost` | 2x Coins (30m) | 59 | Double coins for 30 minutes | Coin boost end time = max(now, current end) + 1,800 s. Stacks in time. |
| `XPBoost` | 2x XP (30m) | 59 | Double XP for 30 minutes | Same for XP |

A boost and the matching pass multiply: 2x Coins pass + 2x Coins boost = ×4. The HUD shows a timer
("2x Coins m:ss").

> **Check:** "10 Spins, 20% off" is really 18.6% off: 399 Robux against 10 × 49 = 490.

## 3. Where each item is offered in the UI

| Place | What it offers |
|---|---|
| **Store** panel (side menu) | All 8 passes ("Owned" when owned) and all 8 products |
| **Spin** panel | 1 Spin and 10 Spins buttons, under the odds |
| **Splicer** panel | "Finish now" on a running splice opens Instant Splice when the player has no Instant Splices left |
| **Stats** panel | "Reset stats · R$ 99" |
| Toast when picking a Catalyst without one | "No Catalyst — craft one below or buy in the Store" |

No pass or product is pushed in a pop-up; every purchase starts from a button the player presses.

## 4. Codes (`Config.Codes`)

| Code | Reward |
|---|---|
| `RELEASE` | 1,000 coins (not multiplied) and 1 spin credit |
| `SPLICE` | 1 Catalyst |
| `WILDS` | 2x XP boost for 15 minutes (stacks with a bought boost) |

Rules (`Actions.RedeemCode`): spaces are removed and the code is upper-cased, so "release " works.
Each code works once per player (`data.codes`). Unknown codes: "That code doesn't exist (or has
expired)". To retire a code, remove it from `Config.Codes`.

## 5. Policy rules and how the code follows them

### 5.1 Paid random items show their odds first (design rule 5)

- The Spin panel always shows the odds for each rarity with the player's current luck, before the
  spin button (`06_Spin.md`, section 8). Pity is shown as "Epic or better guaranteed within N spins".

> **Check:** the Essence Pack is a paid random item (3 random elements, 25% each) and shows no odds anywhere before purchase.

> **Check:** the Store panel sells 1 Spin and 10 Spins without showing the odds there; they appear only in the Spin panel.

### 5.2 The strongest mutants are not sold for Robux (design rule 4)

| What Robux can buy | Top reachable |
|---|---|
| Spins | Mythic rarity, but aura at most Rainbow (Mythic template: Worm, 3–4 traits, aura Diamond–Rainbow), power up to about 2,531 |
| Catalysts | better traits through splicing |
| Essences | an element of choice in a splice |
| Instant Splices, Triple Splicer | faster splicing |
| Coins / XP / luck passes and boosts | faster progress |

Shadow and Cosmic auras (power up to 6,581) can only come from splicing or from the Rainbow Serum,
which is crafted from DNA Shards and cannot be bought directly. The Mutant Dealer sells for coins
only.

> **Check:** a Robux spin can still land a Mythic (0.8% base), the highest rarity label, so players may see "Mythic" as a top item bought with Robux. Separately, shards from dissolving Robux-spun mutants (about 4.6 per spin) can be crafted into Rainbow Serums, which climb all the way to Cosmic (`03_Splicing.md`, section 6).

### 5.3 No PvP wagering of mutants (design rule 6)

v0.2 has no PvP, no trading and no way to take another player's mutant. Planned PvP (v0.3) must
"never take the loser's mutant".

### 5.4 Free paths

Most paid items also have a free path: Catalysts (crafting, bosses, code, 1 at start), spins (free
spin every 24 h, coins, code), essences (enemy and boss drops), the XP boost (code WILDS, 15 min).
Instant Splices, Stat Reset, the coin boost and the passes have no free path.

## 6. Receipt handling (`MarketplaceService.ProcessReceipt`)

Steps for each developer-product receipt:

1. Find the player and their loaded profile. If the player is not in this server or the profile
   is not loaded yet: return **NotProcessedYet** (Roblox retries later).
2. If the receipt's `PurchaseId` is already in `data.receipts`: return **PurchaseGranted** (it was
   already given; this makes purchases idempotent).
3. Look up the product by id. Unknown id: warn and return **NotProcessedYet**.
4. Run the grant inside `pcall`. Error: return **NotProcessedYet**.
5. Record the receipt (`Data.markReceipt`: kept in `receipts`, with the last 60 in `receiptLog`;
   older ones are forgotten), toast "Thank you! <name> received.", full sync.
6. **Save immediately** (`Data.save`). If the save fails: return **NotProcessedYet**, so Roblox
   retries and the receipt check in step 2 prevents a double grant. If it succeeds: return
   **PurchaseGranted**.

> **Code vs handoff:** the handoff says purchases are "saved before being confirmed". When the player's profile failed to load (DataStore outage), step 6 is skipped and the purchase is confirmed even though this session is never saved. The player pays and loses the item when they leave.

> **Check:** `Data.save` reports success even when it wrote nothing because another server holds the session lock (section 7 of `11_Server_Data_and_Security.md`), so in that rare case a purchase can be confirmed without being saved.

Game passes need no receipt: ownership is permanent on Roblox and is checked again each session.

## 7. Prices at a glance

| Passes | Robux | Products | Robux |
|---|---|---|---|
| Triple Splicer | 199 | 1 Spin | 49 |
| Auto Target | 349 | 10 Spins | 399 |
| +1 Equip Slot | 249 | Catalyst | 49 |
| +4 Tanks | 199 | Essence Pack | 79 |
| 24h Offline | 149 | Instant Splice | 25 |
| 2x Coins | 399 | Stat Reset | 99 |
| 2x XP | 299 | 2x Coins (30m) | 59 |
| VIP | 499 | 2x XP (30m) | 59 |
| **All passes** | **2,342** | | |
