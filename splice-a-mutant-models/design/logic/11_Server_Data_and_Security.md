# 11 — Server, Data and Security

How the code is organised, how the client talks to the server, what is saved and how, and which
rules keep the server in charge. Written for developers; the owner can read sections 1, 7 and 9.

Zone slots (tank slots in code) appear in the save as `tanks` and `tankSlots`.

---

## 1. Architecture

```
ReplicatedStorage/MutantShared/        shared by server and client (ModuleScripts)
  Config          every number, table and Robux ID
  DNA             mutant maths: power, rarity, buffs, splice, fromTier, formatting
  MutantFactory   DNA -> 3D model from built-in shapes (swap meshes here)

ServerScriptService/MutantServer       Script: entry point, remotes, actions, loops
  PlayerData      DataStore, session lock, inventory helpers, pass checks, receipts
  Progression     XP, levels, stats, multipliers, health/speed, leaderstats
  World           terrain, 3 islands, labs, pads, machines, zone gates, "where is X"
  Entities        registry of everything hittable + health bars
  Pets            pet damage loop (server maths only)
  Breakables      Mutant Simulator objects
  Combat          enemies, AI, bosses, punching, rewards, drops
  Quests          quests
  Shop            specimens + global Mutant Dealer
  Spin            wheel, odds, pity

StarterPlayer/StarterPlayerScripts/MutantClient   LocalScript: client entry, holds the state
  UI              HUD, side menu, 9 panels, toasts (rebuilds a panel only when its signature changes)
  PetRenderer     draws everyone's pets from player attributes
  Controls        click/tap targeting, F to punch, double jump, local gate collision
  Effects         damage numbers, level-up banner, rings
```

### 1.1 The ctx pattern

`MutantServer` builds one shared table, `ctx`, and hands it to every service. Services call each
other only through it, never by `require`, so there are no circular requires. Server modules only
require the shared modules (`Config`, `DNA`, `MutantFactory`).

| ctx member | What it is |
|---|---|
| `ctx.Data`, `ctx.Progression`, `ctx.World`, `ctx.Entities`, `ctx.Pets`, `ctx.Breakables`, `ctx.Combat`, `ctx.Quests`, `ctx.Shop`, `ctx.Spin` | the modules |
| `ctx.toast(player, message, kind)` / `ctx.announce(message, kind)` | `Toast` event to one player / to everyone |
| `ctx.hit(player, position, amount, kind)` | `Hit` event (floating numbers) |
| `ctx.effect(player, name, payload)` | `Effect` event |
| `ctx.open(player, panel)` | `Open` event (opens a UI panel) |
| `ctx.markStats(player)` / `ctx.markFull(player)` | mark the player's state dirty (section 4) |
| `ctx.travel(player, island)` / `ctx.unlockZone(player, zone)` | used by world prompts; failures become a toast |

> **Code vs handoff:** the handoff says "every service has init(ctx)". `PlayerData` has no `init`; `MutantServer` requires it directly and exposes it as `ctx.Data`. The other nine services do have `init(ctx)`.

### 1.2 Start-up order (`MutantServer`)

1. Require the modules. Destroy any old `ReplicatedStorage.MutantRemotes` folder and create a new one
   with `Request` (RemoteFunction) and `Sync`, `Toast`, `Hit`, `Effect`, `Open` (RemoteEvents).
2. Build `ctx`; call `init(ctx)` on Progression, World, Entities, Pets, Breakables, Combat, Quests,
   Shop, Spin.
3. `World.build()` (clears terrain and the default Baseplate/SpawnLocation when
   `Config.BUILD_WORLD = true`, then builds the map), `Breakables.start()`, `Combat.start()`,
   `Pets.start()`. The world is built before any player is handled.
4. Connect `PlayerAdded` / `PlayerRemoving`, and handle players already in the server (Studio).
5. Start the loops (1.3) and `BindToClose`.

### 1.3 Loops

| Loop | Interval | Does | Where |
|---|---|---|---|
| Sync flush | 0.2 s | sends dirty state to each player | `MutantServer` |
| Income / island / regen | 1 s | adds zone-slot income to `pending` (marks stats), updates the player's island, applies regen | `MutantServer`, `Progression.regenTick` |
| Pets | 0.5 s | pet damage, Auto Target | `Pets.start` |
| Enemy AI | 0.1 s | chase, bite, leash, wander | `Combat.start` |
| Bosses | one loop per boss | first spawn at 90 s, then every 6 / 12 min | `bossLoop` |
| Respawns | 3 s (breakables), 8 s (enemies) | `task.delay` after each death | `Breakables`, `Combat` |
| Autosave | 90 s | saves every player (lock kept) | `MutantServer` |
| Full refresh | 30 s | marks every player full, so timers stay right | `MutantServer` |

## 2. The Request remote and every action

The client calls `Request:InvokeServer(action, payload)`. The server (`RequestFn.OnServerInvoke`):

1. Profile not loaded yet: `{ ok = false, err = "Still loading…" }`.
2. Rate limit (section 5) empty: `{ ok = false }` with no message.
3. Unknown action name: "Unknown action". Payload not nil and not a table: "Bad request".
4. Runs `Actions[action](player, data, payload or {})` inside `pcall`. An error is logged and
   returns "Something went wrong".
5. On success (except `GetState`): `Target` and `AttackNearest` mark stats; every other action marks
   full.

Every action returns `{ ok = true, ... }` or `{ ok = false, err = text }`. The client shows `err` as
a red toast. If the call itself fails, the client shows "Connection problem — try again".

| Action | Payload | Server checks | What it changes |
|---|---|---|---|
| `GetState` | — | — | returns the full state |
| `Collect` | — | at least 1 coin pending | pending → coins |
| `Equip` | `id` | owned; not splicing; free equip slot | moves the mutant to `equipped` |
| `Unequip` | `id` | is equipped | makes it idle |
| `Tank` | `id` | owned; not splicing; an empty unlocked zone slot | moves it to the first empty slot |
| `Untank` | `id` | is in a zone slot | makes it idle |
| `Dissolve` | `id` | owned; not splicing; not the last mutant | deletes it; + shards |
| `DissolveBelow` | `rarity` (clamped 1–3) | only idle mutants; keeps at least one | deletes them; + shards |
| `StartSplice` | `a, b, catalyst, essence` | see `03_Splicing.md` section 2 | rolls and stores the child; uses items; parents into the Splicer |
| `ClaimSplice` | `index` | exists; finished | deletes parents; adds child; XP; quest; auto-place |
| `Rush` | `index` | exists; not finished; has an Instant Splice | finish = now |
| `UseSerum` | `id` | owned; has a Serum; aura below Cosmic | aura +1 |
| `Craft` | `item` = Catalyst / Serum | enough shards | shards → item |
| `BuySpecimen` | `index` | valid; level; coins; inventory | − coins; + plain mutant |
| `BuyDealer` | `slot` | in stock; not bought this rotation; coins; inventory | − coins; + copy; marks slot bought |
| `Spin` | — | inventory; free spin / credit / coins | pays; rolls; + mutant; pity |
| `AcceptQuest` | `id` | exists; level; zone open (break quests) | sets the active quest |
| `AbandonQuest` | — | a quest is active | clears it |
| `Allocate` | `stat, amount` | valid stat; amount ≥ 1; points left | moves points (capped at what is left) |
| `Target` | `id` (entity) | alive; hittable (zone open) | sets the pet target; punches if in reach |
| `AttackNearest` | — | has a character; something in reach | sets the pet target; punches |
| `Travel` | `island` | valid; level; 3 s cooldown; has a character | teleports; clears the pet target |
| `UnlockZone` | `zone` | valid; not open; coins | − coins; opens the zone |
| `BuyTankSlot` | — | fewer than 12 bought; coins | − coins; + 1 zone slot |
| `RedeemCode` | `code` | exists; not used | grants the reward; marks the code used |

This matches the handoff's list of 25 actions. Robux purchases do not go through `Request`;
they use `MarketplaceService.ProcessReceipt` (`10_Monetization.md`, section 6).

## 3. Events

| Event | Direction | Arguments | Used for |
|---|---|---|---|
| `Sync` | server → one client | state table (full when `full = true`, else stats only) | all numbers and lists the UI shows |
| `Toast` | server → one or all | `message, kind` | kinds: info, good, bad, level, quest, drop, unlock, legendary, boss, announce |
| `Hit` | server → one | `position, amount, kind` | floating numbers: pet, punch, coins, xp (max 40 at once on screen) |
| `Effect` | server → one | `name, payload` | `Punch` (ring), `LevelUp` (banner + ring), `QuestComplete` (banner), `Unlock` (banner), `Travel` (fade) |
| `Open` | server → one | `panel` | machines open Splicer / Shop / Spin; quest boards open Quests |

Player attributes (replicated to every client, no events needed):

| Attribute | Set by | Meaning |
|---|---|---|
| `Pets` | `Pets.publish` | JSON of the equipped mutants (compact DNA) |
| `PetTarget` | `Pets.setTarget` | entity id the pets attack, or "" |
| `Island` | travel, the 1 s loop, respawn | "Lab", "Sim" or "Wilds" |
| `DoubleJump` | `Progression.applyCharacter` | true if a Wings mutant is equipped |
| `Level` | `Progression.applyCharacter` | the player's level |

Entity models carry `EntityId`, `Kind` and `Element`; zone gates carry `Zone`.

## 4. State and batching

`ctx.markStats` and `ctx.markFull` only set flags in the session (`dirtyStats`, `dirtyFull`). Every
0.2 s, `flush()`:

- **dirtyFull:** refreshes buffs, republishes pets, redraws the player's lab, re-applies health and
  speed, then sends the **full state**.
- **only dirtyStats:** updates leaderstats and sends the **stats state**.

| Stats state | serverTime, coins, shards, level, xp, xpNeed (0 at the cap), statPoints, pending, quest, essences, catalysts, serums, rushes |
|---|---|
| **Full state adds** | full, version, mutants (with `where`), stats, equipped, equipSlots, nextEquipLevel, tankSlots, tanks, canBuyTank, nextTankCost, income, pendingCap, splices (index, a, b, finish only), splicerSlots, zones, questsDone, spin, dealer, boosts (seconds left), passes, buffs, multipliers, dex, counters, island, bosses |

The client (`MutantClient.apply`) replaces its state on a full sync and merges a stats sync into
it. Timers (free spin, Dealer, boosts) are turned into absolute times on each full sync so stats
syncs cannot skew them. `dex`, `counters` and `bosses` are sent but no panel uses them yet.

## 5. Rate limit

A token bucket per player (`allow(session)`): up to **30** tokens, refilled at **15 per second**;
each request costs 1. An empty bucket fails the request silently. Separate limits apply on top:
punch cooldown 0.35 s, travel cooldown 3 s.

## 6. The save

DataStore `SpliceAMutant_v2` (`Config.DATASTORE`), key `p_<userId>`, written with `UpdateAsync`.

| Field | Type | New player | Meaning |
|---|---|---|---|
| `schema` | number | 2 | save format version |
| `coins` | number | 150 | coins |
| `shards` | number | 0 | DNA Shards |
| `level`, `xp` | number | 1, 0 | level and XP into it |
| `statPoints` | number | 0 | unspent points |
| `stats` | {Power, Vitality, Fortune} | all 0 | spent points |
| `mutants` | map id → DNA | a Blob and a Slug | every mutant owned |
| `equipped` | list of ids | the Slug | equipped mutants, in order |
| `tanks` | list of 16 strings | Blob in slot 1, others "" | zone-slot contents ("" = empty) |
| `tankSlots` | number | 3 | zone slots unlocked by coins (3–12; the pass adds 4 at run time) |
| `pending` | number (fractional) | 0 | coins waiting to be collected |
| `splices` | list of {a, b, finish, child, info} | empty | running splices with the pre-rolled child |
| `essences` | {Water, Fire, Acid, Lightning} | all 0 | essences |
| `catalysts`, `serums`, `rushes` | number | 1, 0, 0 | items |
| `zones` | map zone → true | Crystal | unlocked zones |
| `quest` | {id, progress} or nil | nil | active quest |
| `questsDone` | map id → count | empty | completions per quest |
| `spin` | {pity, lastFree, credits} | 0, 0, 0 | pity counter, last free spin time, Robux credits |
| `dealer` | {rotation, bought} | 0, {} | which slots were bought in which rotation |
| `dex` | {bodies, traits, auras, elements} | Blob, Slug, Normal | collection record |
| `codes` | map code → true | empty | used codes |
| `boosts` | {coins, xp} | 0, 0 | unix time each 2x boost ends |
| `receipts` | map purchaseId → true | empty | processed Robux receipts |
| `receiptLog` | list | empty | the last 60 receipt ids (older ones are dropped from `receipts`) |
| `counters` | {kills, breaks, splices, spins, bosses} | all 0 | lifetime counters |
| `lastSeen` | unix time | now | updated at every save; drives offline income |
| `created` | unix time | now | when the save was made |
| `lock` | {job, time} or nil | — | session lock (section 7) |

> **Code vs handoff:** the handoff's list of saved fields leaves out `schema`, `receiptLog` and `created`, which the code saves too; `quest` and `lock` are only present when in use.

### 6.1 `migrate()`

Runs on every loaded save (`PlayerData.migrate`):

1. Any missing top-level field gets the new-player default.
2. Inside `stats`, `essences`, `spin`, `dealer`, `dex`, `boosts`, `counters`: missing sub-fields get
   their defaults (or the whole table if it is not a table).
3. `tanks` slots 1–16 that are not strings become "".
4. Zone slots and `equipped` entries that point to mutants that no longer exist are removed.
5. `schema` is set to 2.

It does not check `splices`, `quest` or `zones` against the current Config.

## 7. Session locking

The lock stops two servers from writing the same save, for example when a player hops servers
quickly. `LOCK_TIMEOUT = 150` s in `PlayerData`.

**Loading** (`PlayerData.load` → `claim`):

- `UpdateAsync` reads the save. If it has a lock from **another** server that is less than 150 s
  old, the load counts as "locked" and nothing is written.
- Otherwise the server writes its own lock `{ job = JobId, time = now }` and takes the data. A
  brand-new player has no save yet; nothing is written until the first save.
- Up to **6 attempts** (2 in Studio), 2 s apart. On the **last attempt the lock is taken over** by
  force ("the other server is almost certainly gone").
- An error whose text contains "access", "403" or "publish" (no API access, unpublished place) stops
  the retries at once.

**Saving** (`PlayerData.save`):

- Sets `lastSeen = now`. If another server holds a fresh lock, the write is skipped ("don't clobber
  it"). Otherwise it writes the data with the lock refreshed, or with the lock removed when the
  player is leaving (`release`).
- Up to 3 attempts, 1 s apart.
- When it runs: every 90 s (autosave; this also keeps the lock fresh), when the player leaves, at
  server shutdown, and right after each Robux purchase.

> **Check:** the forced takeover on the last load attempt comes after about 10 s. If the old server's final save is slower than that, the new server plays on the older data, and the old server's late save is then refused, so that progress is lost.

`save` returns success even when the write was skipped because of another server's lock (see the
Check in `10_Monetization.md`, section 6).

**Shutdown** (`BindToClose`): saves every player with release; waits up to 25 s. In Studio the saves
run one after another.

## 8. Failed loads

If the DataStore cannot be reached at start, or all load attempts fail with errors:

- The profile is marked `loadFailed` and the player gets a **fresh new-player save** for this session.
- It is **never saved**, so the outage cannot overwrite the real save.
- The player sees "Progress can't be saved right now (DataStore unavailable)."
- Robux receipts are still granted in memory and confirmed without saving (the "Code vs handoff"
  note in `10_Monetization.md`).

If the player leaves while their save is still loading, the server saves (when the load worked)
and releases the lock straight away.

## 9. Server-authority rules

The rule (design rule 7): the server decides everything; the client only asks.

| Decided only on the server | Left to the client |
|---|---|
| Coins, shards, items, XP, levels, stat points | Drawing pets, moving them, attack circles |
| Every random roll: splice results (at start), spins, Dealer stock, drops, trait picks | Double jump (reads the `DoubleJump` attribute) |
| All damage, health of enemies and breakables, rewards and shares | Making paid gates non-solid for the local player |
| Prices, level gates, inventory limit, zone ownership | Damage numbers, banners, fades, the Collect counter between syncs |
| Pass ownership (Roblox API) and receipt idempotency | Which panel is open and what is selected |
| Travel teleport, walk speed, max health | Raycasting a click to an entity id |

Other protections in code:

- Every id in a payload is looked up in the player's own save; the client cannot name another
  player's mutant.
- Payload must be a table; numbers are passed through `tonumber` and clamped where needed
  (`DissolveBelow`, `Allocate`).
- Splice children are hidden from the client until claimed.
- Range checks use the character's position on the server: punch reach, pet range (75 studs),
  `AttackNearest` (20 / 18 studs), proximity prompts (12 studs). Roblox lets each client simulate
  its own character, so these limit honest players but do not stop teleport exploits.

## 10. Numbers that are not in Config

The handoff says "all numbers live in Config". These balance numbers are written directly in the
modules:

| Number | Where |
|---|---|
| Triple Splicer gives 3 slots | `splicerSlots()` in `MutantServer` |
| +4 zone slots, +1 equip slot from passes | `PlayerData.tankSlots`, `Progression.equipSlots` |
| VIP +0.1 luck and ×1.1 coins; ×2 for passes and boosts | `Progression` |
| Boost length 1,800 s; Essence Pack size 3 | `Grants` in `MutantServer` |
| Splice claim XP `15 + sqrt(power) × 4` | `Actions.ClaimSplice` |
| Dissolve exponent 0.6; Dealer price exponent 1.1 and seed `rotation × 7919 + 1337` | `DNA.dissolveValue`, `Shop` |
| Punch ×0.5 on breakables | `Combat.punch` |
| Boss aura 3, aggro ×1.4, speed ×0.8, attack interval ×1.2, first spawn at 90 s | `Combat` |
| Wander every 3–6 s within 10 studs at 45% speed | `Combat` |
| Rate limit 30 tokens / 15 per s; sync 0.2 s; autosave 90 s; refresh 30 s; offline minimum 30 s | `MutantServer` |
| Lock timeout 150 s; 6 load attempts (2 in Studio); 60 receipts kept | `PlayerData` |
| 60 sampling attempts, 20 nudge steps | `DNA.fromTier` |
| `AttackNearest` reach +6 / +4 studs | `Actions.AttackNearest` |

> **Code vs handoff:** the handoff says all numbers live in `Config`, but these live in the modules. A balance simulation that reads only `Config.lua` (as the handoff describes `tools/sim_economy.py`) will not see changes to them.
