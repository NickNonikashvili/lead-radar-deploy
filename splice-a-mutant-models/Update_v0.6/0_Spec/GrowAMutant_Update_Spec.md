# Grow a Mutant — Update Specification v1

> **მფლობელისთვის (KA):** ეს ფაილი მიეცი კოდის დამწერ AI-ს და უთხარი: „წაიკითხე მთლიანად, შემდეგ Phase 0-დან დაიწყე“. ქვემოთ ყველა შენი პუნქტი გაშლილია: რა უნდა გაკეთდეს, როგორ, რა შეიძლება გაფუჭდეს და როგორ შემოწმდეს. სადაც შენი გადაწყვეტილებაა საჭირო, მონიშნულია **OPEN QUESTION** და მითითებულია ნაგულისხმევი (default) ვარიანტი. შენი ორიგინალი ტექსტი ბოლოშია (Appendix A).

---

## 0. Instructions for the implementing AI (read first)

1. **Read the whole document before writing code.** Changes interact (rebirth ↔ doors ↔ portals ↔ level gates ↔ upgrader).
2. **Start with Phase 0 (codebase discovery).** You do not know the existing code yet. Map it first, then implement.
3. **Never break existing player saves.** Every data change goes through a versioned migration (section 9).
4. **Server is authoritative** for levels, XP, doors, portals, bosses, upgrades, cooldowns, purchases and combat. The client only renders and requests.
5. **All numbers live in config ModuleScripts** (ReplicatedStorage/Config/…), never hard-coded in logic. Values here are *defaults* to be tuned.
6. **Feature flags** for every change (`Config.Features.X = true/false`) so the owner can roll back without redeploying code.
7. Where this spec says **OPEN QUESTION**, implement the stated **default** and leave a `-- TODO(owner)` comment plus an entry in `CHANGELOG_NOTES.md`.
8. Deliver in the phase order of section 11. After each phase: list changed scripts, migration notes, and how to test it in Studio.
9. Language: code/identifiers in English; player-facing UI text in English (current game language) unless the owner says otherwise.

---

## 1. What we know about the game (context)

- Roblox experience **“Grow a Mutant”** (the Studio place / internal name may be **“Mutant Simulator”**).
- Each player has a **base / garden** where owned mutants are spawned and walk around. Mutants **attack and break objects** to earn rewards (there is an **auto** mode).
- **Eggs** hatch into mutants with rarities (COMMON → UNCOMMON → RARE → EPIC → LEGENDARY → MYTHIC → CHROMATIC → DIVINE → CELESTIAL …). The hatch animation shows a box with **“1 in X”** odds that escalates — **this stays as is**.
- **Inventory** has tabs: Mutants, Food, Potions, Eggs, Items. Egg cards currently show `"<Rarity> · 1 in X"`.
- **Mutant Wheel** (spin for mutants), **Luck potions / totems / clovers** exist.
- **Levels** + **doors/gates** that open with a *required level* **and** a *cash payment*.
- **Rebirth** system exists (resets levels).
- **Feral Wild**: a combat island with monsters and bosses (currently the last combat area).
- **Splicer**: a machine placed at each player’s base; uses **Catalyst**, **Rainbow Serum**, **Essence**.
- Server performance degrades with many players and many spawned mutants, especially during **events**.

---

## 2. Phase 0 — Codebase discovery (mandatory, before any change)

Produce a short `DISCOVERY.md` with file paths and findings for each item:

| # | Find | Why |
|---|------|-----|
| D1 | Player data module (DataStore/ProfileService/ProfileStore), save schema, current schema version | migrations |
| D2 | Level/XP system: XP formula, current level cap, where XP is granted | Change 1 |
| D3 | Door/gate system: how doors are defined, how ownership is stored, how passing is blocked (client collision? server check?) | Change 4 |
| D4 | Rebirth system: what it resets, what it keeps, rewards | Change 4 |
| D5 | Feral Wild: map folder, monster spawners, boss scripts, boss kill detection, rewards, enemy stat tables | Change 2 |
| D6 | Splicer: models in bases, server logic, UI, item definitions (Catalyst / Rainbow Serum / Essence) and their **current effects**, any in-progress splice state stored in data | Changes 3 & 8 |
| D7 | Inventory UI: where egg cards are built and where the `"· 1 in X"` text comes from | Change 5 |
| D8 | Mutant AI: targeting, attack loop, “auto” toggle, damage/break handling, who owns the loop (server/client) | Change 7 |
| D9 | Mutant spawning in gardens: per-mutant scripts, part counts, animations, replication, update loops | Change 6 |
| D10 | Event systems (spawns, particles, global effects) | Change 6 |
| D11 | MarketplaceService.ProcessReceipt handler and existing Developer Products | Change 8 |
| D12 | Island/zone list with their current **level requirements** (which island is the “level 50 island”) | Changes 1, 2, 3 |

If something in this spec contradicts what you find, **the found behavior wins for details**, the spec wins for **intent**. Document the decision.

---

## 3. Change 1 — Level cap 300 and island progression

**Owner request:** add islands; players must be able to level up to **300**.

### Goal
Raise the level cap to 300 and make sure there is meaningful content (islands, enemies, rewards, gates) across the whole 1–300 range.

### Requirements
1. `Config.Levels.MaxLevel = 300`. XP beyond the cap is not accumulated (or converts to cash — OPEN QUESTION, default: discarded, bar shows “MAX”).
2. **XP curve:** keep the existing curve **unchanged** for levels ≤ current cap (no player loses or gains levels on update). For levels above the current cap, extend it smoothly:
   - Let `C` = current cap, `X(L)` = XP needed from L to L+1.
   - For `L > C`: `X(L) = X(C) * g^(L - C)` with default `g = 1.035` (tunable). Check: X must be monotonic and continuous at C.
   - Provide a debug command / Studio script that prints total XP and **estimated hours** to reach 50 / 100 / 150 / 200 / 250 / 300 given the average XP/min of each island, so the owner can tune `g`.
3. **Island level bands** (data-driven table `Config.Islands`):

   | Island | Default recommended levels | Entry requirement |
   |---|---|---|
   | Existing starter islands/areas | 1 – 49 | existing doors |
   | **Level-50 island** (existing island whose band contains 50; found in D12) | 50 – ~99 | existing door, req level ≥ 50 |
   | Feral Wild (existing) | existing band (e.g. ~100 – 149) | existing |
   | **Feral Wild II – Frozen** (new, Change 2) | 150 – 224 | portal after Feral Wild final boss |
   | **Feral Wild III – Abyss/Underwater** (new, Change 2) | 225 – 300 | portal after Frozen final boss |

   Fit these bands to the real numbers found in D12; keep them strictly increasing. **OPEN QUESTION:** does the owner want extra non-combat islands besides the two new ones? Default: no, the two new islands + scaling fill 1–300.
4. All level-gated things (doors, portals, upgrader) read requirements from config.
5. UI: level display supports 3 digits (`Lv. 300`), XP bar shows `MAX` at cap.

### Acceptance tests
- Existing save at level N (≤ old cap) loads with the same level and XP.
- Admin-set XP can reach exactly level 300; no level 301; bar shows MAX.
- Curve printout looks sane (no jumps at the old cap).

---

## 4. Change 2 — Feral Wild II (snow) and Feral Wild III (underwater) with boss-unlocked portals

**Owner request:** at the end of Feral Wild add a portal; when you kill the last boss you can go to a similar island — same as Feral Wild but a **snow biome**, stronger monsters and bosses. Add a third island **underwater**, same structure; its portal opens when you kill the last boss of the snow island. Both new portals open **only after killing the final bosses**.

### Structure (both new islands mirror Feral Wild)
- Duplicate Feral Wild’s **structure**: same zone layout logic, spawners, mini-bosses (if any), final boss arena, reward flow. Re-skin:
  - **Frozen Wild (II):** snow terrain, ice props, blue lighting, snowfall particles (client-side, quality-scaled), frozen variants of monsters/bosses (recolor + ice accessories is acceptable for v1).
  - **Abyss Wild (III):** underwater look: blue-green fog/atmosphere, caustic light, bubbles, kelp/coral props, sea-creature variants. **Gameplay is on the sea floor with normal walking** (no swimming physics) unless owner asks otherwise — OPEN QUESTION, default: normal walking + underwater visuals.
- Place each island as a separate area far from others (or a separate place via TeleportService if map size/memory requires it — default: same place, separate region, StreamingEnabled).

### Difficulty and rewards (defaults, all in `Config.Islands[...]`)
Relative to Feral Wild baseline values found in D5:

| Stat | Frozen (II) | Abyss (III) |
|---|---|---|
| Monster HP | ×3 | ×9 |
| Monster damage | ×2.5 | ×6 |
| Boss HP | ×3.5 | ×11 |
| Boss damage | ×2.5 | ×6.5 |
| XP / cash rewards | ×2.5 | ×6 |
| Recommended level | 150–224 | 225–300 |

Tune so that a player at the recommended level with a typical team can kill the final boss in roughly the same time as Feral Wild’s final boss at its recommended level.

### Portal unlock rules
1. Data: `progress.bossKills = { FeralWild_Final = bool, Frozen_Final = bool, Abyss_Final = bool }` (keys from config).
2. **Kill credit:** a player gets credit if they dealt damage (≥ `Config.Bosses.MinDamageShare`, default 5% of boss max HP, or their mutants did) and were alive/in arena when the boss died. Do not give credit to players who never engaged (prevents AFK leeching).
3. Portal at the end of Feral Wild → Frozen: usable only if `FeralWild_Final == true`. Portal at end of Frozen → Abyss: usable only if `Frozen_Final == true`.
4. Locked portal: visible, dark/frozen look, ProximityPrompt shows `Defeat <Boss Name> to unlock`. Unlocked: glowing, prompt `Enter <Island>`.
5. Server validates on use (prompt triggered → server checks flag → teleports with `PivotTo` to island spawn). Never trust client.
6. **Return path:** each new island has a portal/teleport back to the previous island and to the player’s base.
7. Respawn: dying on a new island respawns at that island’s safe spawn (if unlocked) — default yes.
8. Also add **level recommendation** signs; entry is gated by boss kill only (not level) unless owner says otherwise — OPEN QUESTION, default: boss kill only.
9. Rebirth interaction: see Change 4 (default: boss-kill flags **reset** on rebirth).

### Acceptance tests
- New account cannot enter Frozen/Abyss via portal, teleport exploits, or walking (server region check teleports intruders back).
- After killing Feral Wild final boss with real damage contribution → portal unlocks instantly and persists after rejoin.
- Player who only stood near the fight does not get credit.
- Same for Frozen → Abyss.

---

## 5. Change 3 — Remove Splicer from bases; machine unlocks at level 50 on the level-50 island

**Owner request:** remove splicers from bases. The splicer unlocks at **level 50** and stands on the island where a level-50 player should be.
**Combined with Change 8:** the Splicer is **replaced by the Upgrader** (see section 10). So the result is: **one shared Upgrader machine on the level-50 island, usable from level 50.**

> OPEN QUESTION: should the old Splicer keep existing somewhere (moved to the level-50 island) *and* the Upgrader be added? Default: **Splicer is fully replaced by the Upgrader** (owner wrote “instead of splicer add upgrader”). Keep the old splicer code behind `Config.Features.LegacySplicer = false` for rollback.

### Requirements
1. Delete splicer models/prompts from **all base templates** and from already-spawned bases on server start.
2. **Data cleanup/migration** (very important):
   - Any mutant currently inside a splicer (in-progress splice) → returned to the owner’s inventory, or the splice completed instantly if that is how the old system resolved — choose the option that never deletes a mutant.
   - Ingredients (Catalyst, Rainbow Serum, Essence) stay in inventory.
   - Remove obsolete splicer fields from the profile only after migration succeeded.
3. Place the Upgrader on the level-50 island near its spawn (one or several identical machines if many players crowd it). Per-player UI, so many players can use one machine simultaneously.
4. Gate: server checks `level >= Config.Upgrader.RequiredLevel (50)` on every request. Below 50: prompt shows `Reach level 50 to use the Upgrader`.

### Acceptance tests
- No splicer in any base (new or existing player).
- Player with a mutant mid-splice before update → after update the mutant is in inventory, nothing lost.
- Level 49 cannot use upgrader (UI and server); level 50 can.

---

## 6. Change 4 — Rebirth must re-lock doors (bug fix)

**Owner request:** rebirth works, but after levels reset the player can still walk through every door they already bought. After rebirth the player must again reach the required level **and pay** to open each door.

### Requirements
1. On rebirth (server, inside the same save transaction as the level reset):
   - `doorsUnlocked = {}` (clear all purchased doors).
   - Default also reset: `bossKills` / portal unlocks (Change 2). **OPEN QUESTION** — default **reset** (rebirth = fresh progression); config flag `Config.Rebirth.ResetPortals = true`.
   - Upgrader is level-gated, so it naturally re-locks until level 50 again. Upgrader **cooldown is NOT reset** by rebirth (prevents cooldown-skip exploit).
   - Teleport the player to their base/spawn after rebirth.
2. **Door enforcement must be per-player and server-validated:**
   - Visual/collision: client receives its unlocked-door list and sets door barrier `CanCollide`/transparency locally (or collision groups per player).
   - Server check: each door defines the zone behind it. Server checks player positions periodically (e.g. 2–4 Hz, cheap AABB/region check) and teleports a player who is inside a zone they have not unlocked back to the door front. This also fixes noclip/exploit passing.
3. **Door purchase:** server validates `level >= door.RequiredLevel` and `cash >= door.Price`, deducts cash, sets flag, saves, then notifies the client.
4. After rebirth the client must immediately refresh all door visuals (no stale open doors until rejoin).

### Acceptance tests
- Buy doors 1–3, rebirth → all three closed, cannot pass (walk, jump, noclip test → teleported back).
- Reach level again + pay → door opens. Paying without level → rejected with message.
- Rejoin after rebirth → doors still closed.

---

## 7. Change 5 — Hide odds on eggs in the inventory

**Owner request:** in the inventory, eggs show “1 in X”, which tells you directly what comes out — not interesting. Remove the odds from eggs in the inventory; leave everything else as it is.

### Requirements
1. Inventory → Eggs tab → each egg card: change `"<Rarity> · 1 in X"` to just `"<Rarity>"` (e.g. `Epic`, `Celestial`). Keep name, icon, timer, count, hatch buttons, layout and colors unchanged. Also apply to the featured incubator egg card (e.g. `Starwhale — Celestial`).
2. **Do NOT remove odds from:** the hatch animation (“1 in X” box escalating while the egg opens), the reveal card chips, and any **shop / purchase screen**.
3. **Compliance guardrail:** if eggs (or anything that produces random results) can be obtained with Robux directly or with currency bought with Robux, Roblox requires that the actual numerical odds are shown **before purchase**. Keep/ensure an odds panel at the purchase point (shop / egg stand “i” button). Hiding odds only inside the inventory is fine. Reference: https://create.roblox.com/docs/production/monetization/paid-random-items
4. Use `PolicyService:GetPolicyInfoForPlayerAsync(player).ArePaidRandomItemsRestricted` if paid random items exist; when true, block the Robux path for those items for that player.

### Acceptance tests
- Eggs tab shows no “1 in” anywhere; everything else pixel-identical.
- Hatch animation still shows odds.

---

## 8. Change 6 — Performance optimization (lag with many players, many mutants, events)

**Owner request:** the game often lags, especially during events and when many players are on a server with many mutants spawned in gardens.

### Step 1 — Measure first (record numbers before/after)
- Test setup: Studio **Local Server with 8 players** (and a live test server at max players). Stress script: spawn `N` mutants per garden (N = max allowed) and start an event.
- Record: server heartbeat (Developer Console → Server stats), **MicroProfiler** (Ctrl+F6) client & server dumps, **Script Performance** (top scripts by activity), memory by category, network in/out (KB/s), part/instance count in workspace, number of active RenderStepped/Heartbeat connections.
- Write results to `PERF_REPORT.md` with the top 10 offenders.

### Step 2 — Likely fixes (apply those confirmed by profiling)
**Mutants in gardens**
1. Server keeps **only data** for garden mutants (id, type, position target, state). **Visual models, walking and animations are client-side** (each client renders mutants itself). No server-side Humanoids for garden mutants; no server physics.
2. If mutants must exist on the server: anchored root, `CanCollide/CanTouch/CanQuery = false` on visual parts, no per-mutant `while true do wait()` loops — use **one central scheduler** (a single `Heartbeat` loop that updates all mutants in batches at 5–10 Hz).
3. **LOD / culling on the client:** full model + animations within ~120 studs; simplified (no animation, low parts) 120–300; hidden beyond 300 or when in another player’s garden outside view. Cap animated mutants per client (e.g. 60) by distance.
4. Reduce parts per mutant model (merge meshes, remove hidden welded parts, use `MeshPart` with low collision fidelity “Box”, `RenderFidelity = Automatic`).
5. Use `AnimationController` + `Animator` (not Humanoid) for visual mutants.
6. Object pooling for damage numbers, drops, coin pickups, VFX — no `Instance.new`/`Destroy` per hit.

**Networking**
7. Batch replication: one RemoteEvent message per tick containing all changes, not one remote per mutant/hit. Use compact payloads (ids/numbers). Never send whole inventories on every change — send deltas.
8. Rate-limit all client→server remotes (per player token bucket) — also anti-exploit.

**Events**
9. Global event effects (sky, particles, screen effects) **client-side only**, scaled by a **graphics quality setting**. Cap `ParticleEmitter.Rate` and count; disable emitters far from the camera.
10. Event spawns: hard cap of concurrent event entities per server; cleanup on event end (verify no leftover connections/instances — check memory doesn’t grow over 3 consecutive events).

**General**
11. Enable/verify `Workspace.StreamingEnabled` with sensible radii; mark the player’s own base as persistent if needed (`ModelStreamingMode`).
12. Disconnect connections when players leave / mutants despawn (memory leaks). Use a Maid/Trove pattern.
13. Add a **“Low graphics / Performance mode”** toggle in settings: hides other players’ garden mutants beyond a small radius, disables non-essential particles, reduces shadows/effects.
14. Consider Parallel Luau (Actors) only for heavy, independent computations found in profiling.

### Targets (acceptance)
- Server heartbeat ≥ 55 Hz average with max players, max mutants, during an event.
- Mid-range PC client ≥ 60 FPS in own garden; ≥ 45 FPS during events; low-end with Performance mode ≥ 30 FPS.
- No memory growth trend over 30 minutes with repeated events.
- Network receive per client during normal play < 50 KB/s (target, tune after measuring).

---

## 9. Change 7 — Mutant attack: 1.5 s cooldown after each break (nerf auto)

**Owner request:** remove auto when mutants hit — it is too OP. Or better: after breaking each object, wait **1.5 s** before hitting another object. The cooldown belongs to the **mutant(s)**, not the player.

### Decision (default)
Keep auto mode, but add a **per-mutant post-break cooldown of 1.5 s**. Flag `Config.Combat.AutoAttackEnabled = true` lets the owner disable auto completely if still too strong (OPEN QUESTION).

### Requirements
1. Each mutant has its own state machine (server authoritative):
   `Idle → SeekTarget → Attacking → (target broken) → Cooldown(1.5 s) → SeekTarget`.
2. The cooldown starts **when the object this mutant was hitting breaks** (whether or not this mutant landed the final hit — default: every mutant that was attacking that object enters cooldown). During cooldown the mutant does not acquire or damage targets; it plays idle/walk animation.
3. **Per mutant:** if mutant A is cooling down, mutant B (not involved) keeps attacking. No player-wide cooldown.
4. Applies in both auto and manual modes. Value in `Config.Combat.PostBreakCooldown = 1.5`.
5. Server enforces timing using `os.clock()` timestamps per mutant; client requests (if any) to attack during cooldown are ignored.
6. Optional UI: small cooldown ring above the mutant (client-only, can be disabled in Performance mode).

### Acceptance tests
- Single mutant: break → measured gap until next damage ≥ 1.5 s.
- Two mutants on different targets: one breaking doesn’t pause the other.
- Exploit test: spamming attack remote during cooldown does nothing.

---

## 10. Change 8 — Upgrader (replaces the Splicer)

**Owner request:** instead of the splicer add an **upgrader** where we can upgrade a mutant. Usable **once per hour**; **skip the cooldown for 19 Robux**. Keep **Catalyst, Rainbow Serum, Essence** — they can be used when inserting a mutant into the upgrader.

### Location & access
- Level-50 island (Change 3), requires level ≥ 50. ProximityPrompt → opens Upgrader UI.

### What “upgrade” does (default design — OPEN QUESTION for exact numbers)
- Each mutant instance gets `upgradeLevel` (0 … `Config.Upgrader.MaxLevel`, default 10), shown as stars on the mutant card and above the mutant.
- Each upgrade level: `+Config.Upgrader.StatBonusPerLevel` (default **+10%**) to the mutant’s main stats (income/production and damage). Bonuses are multiplicative with existing multipliers; apply in the central stat calculator (one place).
- Base result of an upgrade: **+1 upgrade level, always succeeds** (default; no failure, no mutant loss).

### Ingredients (optional, 0–3 slots, max 1 of each per upgrade)
First reuse each item’s **existing effect** from the old Splicer (found in D6) translated to the upgrade. If no sensible mapping exists, use these defaults:

| Item | Default effect in Upgrader |
|---|---|
| **Essence** | +1 extra upgrade level (this upgrade gives +2) |
| **Catalyst** | upgrade bonus for this level is doubled (e.g. +20% instead of +10%) |
| **Rainbow Serum** | applies the **Rainbow** variant/mutation to the mutant if the game has variants (otherwise +50% bonus for this level) |

- Ingredients are consumed only when the upgrade is executed successfully on the server.
- Cannot exceed `MaxLevel` (Essence capped; UI warns).
- **If any upgrade outcome is random** (e.g. chance-based Rainbow), show the exact odds in the Upgrader UI **before** the player confirms — the cooldown skip is a Robux purchase, so this counts as a paid random item. Default design above is deterministic to avoid that.

### Cooldown
- **Per player**, 3600 s, starts when an upgrade is executed.
- Stored as `upgrader.readyAt` (Unix time, `os.time()`), saved in the profile → survives rejoin and server changes.
- UI shows countdown `Ready in 42:17`.
- Rebirth does **not** reset it.

### 19 Robux skip
- Developer Product `UpgraderCooldownSkip`, price **19 R$** (set in Creator Dashboard; product id in `Config.Products.UpgraderSkip`).
- Button visible only while on cooldown: `Skip — 19 R$` → `MarketplaceService:PromptProductPurchase`.
- `ProcessReceipt` (single central handler):
  1. Find player; if not in server return `NotProcessedYet`.
  2. Idempotency: if `receipt.PurchaseId` already in `profile.processedPurchases` → `PurchaseGranted`.
  3. If player is on cooldown → set `readyAt = os.time()`. If not on cooldown (bought twice / race) → add `upgrader.skipCredits += 1` (consumed automatically next time a cooldown would start).
  4. Record PurchaseId, **save**, then return `PurchaseGranted`. Never return granted before the save succeeds.
- Log purchases for analytics.

### UI flow
1. Select a mutant (from inventory list; filter/sort by rarity; mutants at MaxLevel disabled).
2. Optional ingredient slots show owned counts.
3. Preview panel: current stars/stats → after upgrade stars/stats.
4. `UPGRADE` button (disabled on cooldown / below level 50). Server re-validates everything: ownership, level, cooldown, ingredient counts, MaxLevel.
5. Result animation (reuse splicer VFX re-themed), update mutant everywhere (garden model, inventory card).

### Acceptance tests
- Level 50+, no cooldown → upgrade works, +1 star, stats +10%, cooldown 60:00 starts.
- Second upgrade within the hour → blocked (UI + server).
- Buy skip → cooldown cleared instantly, upgrade possible; rejoin keeps state; re-processing the same receipt doesn’t double-grant.
- Ingredients consumed only on success; effects match table.
- Mutant traded/sold/deleted keeps/loses its upgrade level consistently (upgradeLevel is part of the mutant instance data).

---

## 11. Implementation order (phases)

1. **Phase 0** – Discovery (section 2).
2. **Phase 1 – Safe fixes:** Change 5 (inventory odds), Change 4 (rebirth doors), Change 7 (mutant cooldown).
3. **Phase 2 – Performance:** Change 6 (measure → fix → re-measure).
4. **Phase 3 – Progression:** Change 1 (level 300 + config), data migration v+1.
5. **Phase 4 – Content:** Change 2 (Frozen + Abyss islands, bosses, portals).
6. **Phase 5 – Economy:** Change 3 + Change 8 (remove splicer, upgrader, dev product).
7. **Phase 6 – Full regression** (section 13) and balancing pass.

---

## 12. Data schema changes (consolidated) & migration

Bump profile `version` by 1. Migration function runs once on load, is idempotent, and logs.

```lua
-- new / changed fields (defaults)
profile.level            -- unchanged values; cap now 300
profile.doorsUnlocked    = profile.doorsUnlocked or {}      -- cleared on rebirth
profile.bossKills        = { FeralWild_Final = false, Frozen_Final = false, Abyss_Final = false }
profile.upgrader         = { readyAt = 0, skipCredits = 0 }
profile.processedPurchases = profile.processedPurchases or {} -- PurchaseId set (trim old entries)
-- per mutant instance
mutant.upgradeLevel      = mutant.upgradeLevel or 0
-- removed after successful migration
profile.splicer          = nil  -- in-progress splices resolved first (Change 3)
```

Rules: never delete a mutant or item during migration; write a migration log entry; keep a backup copy of the pre-migration profile (or rely on versioned DataStore keys) for at least 30 days.

---

## 13. Master QA checklist

- [ ] Old saves load (levels, mutants, items, cash identical).
- [ ] Level 300 reachable, MAX state correct.
- [ ] Portals locked/unlocked correctly; region checks stop walk-ins/exploits.
- [ ] Frozen & Abyss: monsters/bosses spawn, scale, drop rewards, return portals work.
- [ ] No splicer at any base; upgrader works only on level-50 island from level 50.
- [ ] Rebirth: doors (and portals if flag) re-locked; teleported to base; upgrader cooldown kept.
- [ ] Inventory eggs: no odds; hatch animation odds still shown; shop odds shown before purchase.
- [ ] Mutant 1.5 s per-mutant cooldown verified with timestamps.
- [ ] Upgrader: cooldown, skip purchase (Studio test purchases), idempotent receipts, ingredients.
- [ ] Performance targets met, `PERF_REPORT.md` before/after.
- [ ] All remotes validated and rate-limited.
- [ ] Feature flags can turn each change off.

---

## 14. Open questions for the owner (defaults already implemented)

| # | Question | Default |
|---|---|---|
| Q1 | XP above level 300 | discarded, shows MAX |
| Q2 | Extra non-combat islands besides Frozen/Abyss? | no |
| Q3 | Underwater: swimming or walking? | walking on sea floor |
| Q4 | Portal entry also needs a level? | boss kill only |
| Q5 | Rebirth resets boss/portal unlocks? | yes |
| Q6 | Keep old splicer somewhere? | no, replaced by upgrader |
| Q7 | Disable auto attack completely? | no, 1.5 s per-mutant cooldown |
| Q8 | Upgrade max level and bonus | 10 levels, +10% each |
| Q9 | Exact ingredient effects | old splicer effects, else table in §10 |
| Q10 | Island level bands | §3 table, fitted to real data |

---

## Appendix A — Original requests (Georgian, verbatim)

1) მინდა რომ დაამატო mutant simulator-ში კუნძულები 300 ლეველამდე უნდა აივიდნენ მოთამაშეები.
2) feral wild-ის ბოლოს დაამატე პორტალი როცა ბოლო ბოსს მოკლავ შეგეძლოს გადასვლა მსგავს კუნძულზე. იქ ყველაფერი feral wild-ის მსგავსად იყოს. ოღონდ თოვლიანი ბიომი იყოს. უფრო ძლიერი მონსტრებითა და ბოსებით. დაამატე მესამე აილენდიც. მანდ პორტალი გეხსნება მაშინ როდესაც მეორე feral wild-ის კუნძულის ბოლო ბოსს მოკლავ. მესამე აილენდი იქნება წყალქვეშ. წინა ორის მსგავსად გააკეთე. გახსოვდეს ახალი ორი პორტალი იხსნება მაშინ როდესაც ბოლო ბოსებს მოკლავ.
3) slpice-ები მოაშორე ბაზებიდან. splice-ები გაიხსნას როდესაც იქნბი ლეველ 50ზე. იმ კუნძლზე იდგეს სადაც წესით ლეველ 50-ის მოთამაშე უნდა იყოს.
4) რებირსები მუშაობს მარა პრობლემაა. პრობლემა ისაა რომ ლეველების რესეტის შემდეგ ყველა კარში შეგიძლია თავისუფლად გავლა რომლებიც უკვე ნაყიდი გაქვს. ხელახლა უნდა მოახდინოს მოთამაშემ საჭირო ლეველის აგროვება და საჭირო თანხის გადახდა და კარები ისე გააღოს.
5) ინმენტორიში კვერცხებს აწერიათ ერთი შეფარდებული რაღაცასთან. პირდაპირ ამბობენ რა ამოდის. ასე არაა საინტერესო მოაშორე ინმენტორიში კვერცხებს შანსები და დანარჩენი დატოვე ისე როგორცაა.
6) თამაში ხშირად ჭედავს განსაკუთრებით სხვადასხვა ივენთებზე. შეიძლება ჩემი კომპიუტერის ბრალიციაა, მაგრამ მინდა სცადო რომ თამაშს ოპტიმიზაცია გაუკეთო. განსაკუთრებით მაშინ ჭედავს როცა ბევრი მოთამაშეა სერვერზე და ბევრი მუტანტები ყავთ გარდენში დასპაუნებული
7) როდესაც მუტანტები ურტყავენ ავტო მოაშორე. ძალიან op-ად შეიძლება მისი გამოყენება. ანკიდე ვფიქრობ კარგი იქნება მსგავსი რამე თამაშში იყოს მოკლედ თითო რაღაცის გატეხვის შემდეგ 1.5 წამი მოიცადოს სანამ სხვა ობიექტს დაარტყავს. ქულდაუნი უნდა ქოდეს მუტანტს ან მუტანტებს ფლეიერს არა.
8) splicer-ის მაგივრად დავამატოთ upgrader დავამატოთ. სადაც შეგვეძლება მუტანტი დავაავგრეიდოთ. ქულდაუნი საათში ერთხელ შეიძლებოდეს მისი გამოენება. ქულდაუნის დასკიპვა 19 რობუქსი. catalyst, rainbow serum, essence. ესენი დატოვე ჩაყტისდროს შეიძლებოდეს მათი გამოყენება. upgrader-ს ვგულისხმობ.
