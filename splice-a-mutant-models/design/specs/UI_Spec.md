# Grow a Mutant v0.2 — UI Specification

Source: the v0.2.0 installer (Config, MutantServer, MutantClient, UI, PetRenderer, Controls, Effects, plus the World,
Entities, Combat, Breakables, Quests, Shop, Spin and DNA modules where they produce UI). Written 2026-12-09.
Readers: UI artists, UI scripters and QA. Players are kids aged 8+, mostly on phones.

## How to read this file

- **Current (code)** means what v0.2 does today. Names in `code font` are real functions, variables or strings.
- **Recommended** means a proposal for the art pass. All proposals are in section 21. Nothing here changes code.
- `> **Check:**` marks a bug or a client/server mismatch found while writing this spec. Section 23 lists them all.
- **Zone slot (tank slot in code).** The art no longer uses glass tanks or pedestals. Mutants that the code puts in
  "tanks" now walk around freely in the Mutant Zone of the player's lab. This spec says "zone slot (tank slot in
  code)". Code names (`Tank`, `Untank`, `BuyTankSlot`, `data.tanks`, `s.tankSlots`) stay as they are.
- **px** = code offset units before `UIScale`. **pt** = the size a player sees on a phone (px × scale).
  On a typical phone in landscape the scale is about 0.54 (see 3.3).

---

## 1. How the UI works — Current (code)

### 1.1 Client files

| Module (StarterPlayerScripts/MutantClient) | Job |
|---|---|
| `MutantClient` (LocalScript) | Holds `App.state`, `App.request`, `App.serverNow`. Connects the remotes. Asks for the first state. |
| `UI` | One `ScreenGui` named `MutantUI`: HUD, side menu, quest tracker, Collect and Attack buttons, toasts, banner, fade, 9 panels. |
| `PetRenderer` | Draws every player's equipped mutants from player attributes. |
| `Controls` | Click/tap targeting, F to punch, double jump, local gate collision. |
| `Effects` | Floating numbers, rings, banners for level-up, quest, zone unlock; travel fade. |

`MutantUI` settings: `ResetOnSpawn = false`, `ZIndexBehavior = Sibling`, `IgnoreGuiInset = false` (so y = 0 is just
below the Roblox top bar). One `UIScale` on the `ScreenGui` (see 3.3).

### 1.2 Remotes

| Remote | Direction | Data | Client handler |
|---|---|---|---|
| `Request` (RemoteFunction) | client asks | `(action, payload)` returns `{ ok, err, ... }` | `App.request` wraps it in `pcall`. A failed call returns `{ ok = false, err = "Connection problem — try again" }`. |
| `Sync` | server to one player | full state (`full = true`) or stats-only state | `apply` then `UI.onState()` and `Controls.onState()` |
| `Toast` | server to one player, or to all (`ctx.announce`) | `(message, kind)` | `UI.toast` |
| `Hit` | server to the player who caused it | `(position, amount, kind)` | `Effects.hit` |
| `Effect` | server to one player | `(name, payload)` | `Effects.effect` |
| `Open` | server to one player | `(panelName)` | `UI.open` |

Server-side request rules (`RequestFn.OnServerInvoke`):
- Not loaded yet: `"Still loading…"`.
- Rate limit: token bucket per player (30 tokens, refills 15 per second). When empty it returns `{ ok = false }`
  with no message, so nothing is shown.
- Unknown action: `"Unknown action"`. Payload not a table: `"Bad request"`. Handler crash: `"Something went wrong"`.
- Every successful action except `GetState` calls `ctx.markFull`. `Target` and `AttackNearest` call `ctx.markStats`.

### 1.3 State and refresh rules

| Rule | Current (code) |
|---|---|
| Batching | `flush` runs every 0.2 s per player. Sends the full state if `dirtyFull`, else stats-only if `dirtyStats`. |
| Full refresh | Every 30 s every player gets `markFull` (keeps dealer, spin and boost timers right). |
| Zone income | Every 1 s: `pending` grows by income and `markStats` is called while `pending < cap`. So a stats Sync arrives about once a second while a player earns. |
| Stats-only fields | `serverTime, coins, shards, level, xp, xpNeed, statPoints, pending, quest, essences, catalysts, serums, rushes` |
| Full-only fields | `version, mutants, stats, equipped, equipSlots, nextEquipLevel, tankSlots, tanks, canBuyTank, nextTankCost, income, pendingCap, splices, splicerSlots, zones, questsDone, spin, dealer, boosts, passes, buffs, multipliers, dex, counters, island, bosses` |
| Client merge | A full state replaces `App.state` and computes `absolute` times (`freeAt`, `dealerAt`, `coinsBoostAt`, `xpBoostAt`). A stats-only state is merged key by key. Stats that arrive before the first full state are ignored. |
| HUD | `UI.onState` runs `updateHud()` and `UI.refresh(false)` on every Sync. |
| Tick | `tick()` every 0.5 s: island label, Attack button, Collect button, boost line, Spin menu dot, panel timers, then `UI.refresh(false)`. |
| Every frame | `RunService.Heartbeat` only rewrites the Collect button text (interpolated pending coins). |
| Panel rebuild | A panel rebuilds only when its `signature()` string changes, or on `UI.refresh(true)` after a local choice (select a card, toggle Catalyst, switch tab). A rebuild destroys all content and footer children, hides the footer and runs each timer once. |
| First state | `GetState` is retried up to 30 times, 1 s apart. |

State fields the UI never shows:

> **Check:** The server sends `bosses`, `dex`, `counters`, `nextEquipLevel` and the `discovered` list from `ClaimSplice`, but no UI element uses them (no boss status, no Dex, no "new discovery", no "Lv. 15 unlocks slot 3").

---

## 2. Screen inventory — Current (code)

| ID | Element | Type and size (px) | Position | Shown when | Code |
|---|---|---|---|---|---|
| H1 | Level badge | circle 64×64, purple, white stroke 2 | top-left (14, 14) | always | `buildHud` |
| H2 | Stat points chip "+N" | 30×22, red | top-right corner of H1 | `statPoints > 0` | `updateHud` |
| H3 | XP bar with text | 240×20 | (90, 20) | always; full bar and "MAX LEVEL" at Lv. 40 | `updateHud` |
| H4 | Coins | text 24 px, gold | (90, 44) | always | `updateHud` |
| H5 | Resources line | text 13 px | (90, 74) | always | `updateHud` |
| H6 | Boost line | text 12 px, green | (90, 94) | a boost is running | `tick` |
| H7 | Island label | 260×26, 15 px | top-right, 14 px in | always | `tick` |
| H8 | Quest tracker | TextButton 400×54 | top-centre, y 12 | always | `buildQuestTracker`, `updateHud` |
| H9 | Side menu (9 buttons) | 66×54 each, 6 px gap | left, from (14, 124) | always | `buildMenu` |
| H10 | Collect button | 300×52, gold | bottom-centre, 20 px up | interpolated pending ≥ 1 | `tick`, Heartbeat |
| H11 | Attack / Smash button | circle 104×104, red | bottom-right, 24 px in | island is `Sim` or `Wilds` | `tick` |
| H12 | Attack hint | 220×20, 13 px | above H11 | same as H11 and not `TouchEnabled` | `tick` |
| H13 | Toast stack | holder 500×300, max 5 toasts | top-centre, y 74 | on toast | `UI.toast` |
| H14 | Banner | 700×90 label, 64 px text | centre, 36 % down | on banner | `UI.banner` |
| H15 | Fade | full screen black, ZIndex 50 | full screen | after travel | `UI.fade` |
| P0 | Panel frame | 780×520 | centre, offset (+30, +14) | a panel is open | `buildPanel` |
| P1–P9 | Panels | see sections 6–14 | inside P0 | one at a time | `Panels.*` |
| W | World UI | billboards, signs, prompts, nameplates | 3D world | see section 16 | World, Entities, MutantFactory |
| E | Effects | floating numbers, rings | 3D world | see section 17 | Effects |
| — | Roblox defaults | top bar, chat, player list (leaderstats `Level`, `Coins`), health bar, mobile thumbstick and Jump button | Roblox | — | — |

---

## 3. HUD — Current (code)

### 3.1 Elements

| ID | Content (exact) | Notes |
|---|---|---|
| H1 | `"LEVEL"` (10 px) over the level number (28 px, GothamBlack) | Not tappable. |
| H2 | `"+" .. statPoints` | Not tappable. The Stats menu button also gets a red dot. |
| H3 | `"1,234 / 2,000 XP"` (comma format); `"MAX LEVEL"` at cap | Blue fill (`T.blue`). |
| H4 | `"🪙 " .. comma(coins)` | Gold, text stroke. |
| H5 | `"🧬 " .. short(shards) .. " ✨ " .. catalysts .. " 🔮 " .. totalEssences` | Shards, Catalysts, all essences added up. Serums and Instant Splices are not shown. |
| H6 | `"⚡ 2x Coins 12:34 2x XP 5:00"` | Only running boosts. Empty text otherwise. |
| H7 | `ISLAND_ICON[island] .. " " .. name`: `"🧪 Splice Lab"`, `"💎 Mutant Simulator"`, `"⚔️ Feral Wilds"` | Starts as `"📍 Splice Lab"`. Reads the player attribute `Island`. |
| H8 | Quest title (15 px), orange progress bar, `"3/8"`; no quest: `"📜 No quest — tap to pick one"` | Tap opens Quests. |
| H10 | `"💰 Collect 1,234 (+5.2/s)"` | Pending coins are interpolated every frame: `localPending + income × elapsed`, capped at `pendingCap`. Tap sends `Collect`. |
| H11 | `"⚔️\nATTACK"` on Feral Wilds, `"💥\nSMASH"` on Mutant Simulator | Hidden in the Lab. Tap calls `Controls.attackNearest()`. |
| H12 | `"Click enemies · F to punch"` | Shown on both Sim and Wilds (PC only). |

Collect action:

| Control | Sends | Server answer | Client feedback |
|---|---|---|---|
| H10 Collect | `Collect` (no payload) | `{ ok, collected }`; error `"Nothing to collect yet"` | Toast good `"+1,234 coins from your tanks"`; `localPending = 0` |

### 3.2 Wireframe: phone landscape — Current (code)

Schematic, not to scale. Phone 844×390 pt; the code canvas is about 1558 × 612–653 px at scale 0.54.

```
+----------------------------------------------------------------------------------------------+
|  Roblox top bar (menu, chat)                                                                  |
+----------------------------------------------------------------------------------------------+
| ( LEVEL )+3 [===== 1,234 / 2,000 XP =====]  +------------------------------+ [ ⚔️ Feral Wilds ]|
| (  12   )   🪙 12,345                        | Defeat 8 Goo Slimes          |                  |
|             🧬 120 ✨ 1 🔮 3                  | [##########---------]   3/8  |                  |
|             ⚡ 2x XP 12:34                    +------------------------------+                  |
| +---------+                                 [ toast: +1 Fire Essence       ]                  |
| |🧬MUTANTS|                                 [ toast: Quest: Defeat 8 ...   ]                  |
| |⚗️SPLICER|•                                                                                  |
| |🛒 SHOP  |                                      L E V E L   1 3 !                           |
| |🎰 SPIN  |•                                     (banner, 36 % down)                          |
| |📜QUESTS |                                                                                   |
| |📊 STATS |•                                                     Click enemies · F to punch   |
| |💎 STORE |                                                                       .--------.  |
| |🗺️TRAVEL |   ( Roblox thumbstick zone )                                         | ⚔️     |  |
| |🎁 CODES |  <- cut off    [ 💰 Collect 1,234 (+5.2/s) ]                          | ATTACK |  |
+-+---------+----------------------------------------------------------------------'--------'--+
                                                         Roblox Jump button sits under ATTACK
```

Each menu button is really a 66×54 px tile: emoji icon on top (24 px), label below (10 px, in the button colour),
red dot top-right.

### 3.3 Size on phones — Current (code)

`buildScaler`: `scale = clamp(min(viewportX / 1150, viewportY / 720), 0.5, 1)`.

| Device (landscape) | Viewport (pt) | Scale |
|---|---|---|
| Small Android phone | 780×360 | 0.50 |
| iPhone 13/14 | 844×390 | 0.54 |
| Large phone | 932×430 | 0.60 |
| iPad / PC 1150×720 or bigger | — | 1.00 |

What the player sees at scale 0.54:

| Element | Code size | On phone | Minimum target (Apple 44 pt, Android 48 dp) |
|---|---|---|---|
| Menu button | 66×54 px, label 10 px | 36×29 pt, label 5.4 pt | too small |
| Panel buttons | about 150×38 px, text 14 px | 81×21 pt, text 7.6 pt | too small (height) |
| Close ✕ | 38×38 px | 21×21 pt | too small |
| Hint text | 12 px | 6.5 pt | unreadable for kids |
| Mutant card | 124×158 px | 67×85 pt | OK as a target, text inside 6.5 pt |
| Collect | 300×52 px | 162×28 pt | height too small |
| Attack | 104×104 px | 56×56 pt | OK |
| Level number / coins | 28 px / 24 px | 15 pt / 13 pt | OK |
| Panel | 780×520 px | 421×281 pt | — |

> **Check:** At the phone scale (about 0.54) most tap targets are 21–29 pt tall and most text is 5–8 pt, well below the 44 pt touch minimum and a readable size for 8-year-olds.

> **Check:** The side menu ends at y = 658 px, but a 390 pt phone only has about 612–653 px of canvas below the top bar, so the CODES button is cut off; the lower buttons also sit in the Roblox thumbstick zone.

> **Check:** The Attack button (bottom-right, 24 px in, 56 pt on phones) covers the same corner as Roblox's default mobile Jump button, so the two overlap.

> **Check:** On PC the HUD block and side menu sit top-left, where Roblox's default chat window opens, so they collide when chat is open.

---

## 4. Side menu — Current (code)

`MENU` list, built by `buildMenu`. Tap opens the panel; tapping the button of the open panel closes it. There is no
"selected" look for the open panel.

| Order | Key / label | Icon | Colour (stroke and label) | Red dot rule |
|---|---|---|---|---|
| 1 | Mutants / `MUTANTS` | 🧬 | `T.accent` #6EE6A0 | never |
| 2 | Splicer / `SPLICER` | ⚗️ | `T.purple` #A582FF | any splice with `finish <= serverNow()` (checked in `updateHud`) |
| 3 | Shop / `SHOP` | 🛒 | `T.gold` #FFCD50 | never |
| 4 | Spin / `SPIN` | 🎰 | `T.pink` #FF78C8 | daily free spin ready (checked in `tick`) |
| 5 | Quests / `QUESTS` | 📜 | #FFAA5A | never |
| 6 | Stats / `STATS` | 📊 | `T.red` #FF6464 | `statPoints > 0` |
| 7 | Store / `STORE` | 💎 | `T.blue` #5AAAFF | never |
| 8 | Travel / `TRAVEL` | 🗺️ | #78D2E6 | never |
| 9 | Codes / `CODES` | 🎁 | #C8C8D7 | never |

Button: 66×54, background `T.bg` at 15 % transparency, corner 12, stroke 2 in the item colour. Dot: 14×14 red,
white stroke 1.5, at the top-right corner.

> **Check:** The Splicer dot is only re-checked when a Sync arrives (inside `updateHud`), not in the 0.5 s `tick`, so a player with no zone income can see it up to 30 s late.

---

## 5. Panel frame and shared parts — Current (code)

### 5.1 Frame

| Part | Current (code) |
|---|---|
| Frame | 780×520, `T.panel` #1B1E2C, corner 18, stroke 2 `T.line`, `ZIndex = 5`, centred with offset (+30, +14). No dimmed backdrop. |
| Title | (20, 12), 24 px GothamBlack, left-aligned. Text from `def.title`. |
| Close | "✕" 38×38, `T.card2`, top-right (−12, 12). Calls `UI.close()`. |
| Content | `ScrollingFrame` from y 56, vertical list gap 10, padding 6/20/16/20, scroll bar 6 px, auto canvas height. Inner width 740 px. |
| Footer | 74 px tall, `T.bg`, corner 18, padding 10/20. Only the Mutants panel uses it (selected mutant). Content shrinks by 74 px when shown. |

### 5.2 Opening and closing

| Way | Current (code) |
|---|---|
| Menu button | `UI.open(key)`; same key again closes. |
| `Open` event | `ctx.open(player, panel)` from World prompts: `"Splicer"`, `"Shop"`, `"Spin"` (Lab machines) and `"Quests"` (quest boards). |
| Quest tracker | `UI.open("Quests")` |
| `UI.open(name)` | If a different panel was open: clears `ui.selected` and `ui.confirm`. Shows the frame, forces a rebuild. |
| `UI.close()` | Hides the frame, clears timers. Other local choices (`ui.spliceA/B`, `ui.catalyst`, `ui.essence`, `ui.shopTab`, `ui.lastSpin`) are kept. |
| Animation | None. The frame appears and disappears instantly. |

### 5.3 States shared by all panels

| State | Current (code) |
|---|---|
| Loading | Before the first full state `UI.refresh` returns early, so an opened panel shows an empty frame with no title. |
| Error (server) | `act()` shows `result.err` as a "bad" toast. Rate-limited calls are silent. |
| Error (connection) | `"Connection problem — try again"` toast. |
| Error (build) | `pcall(def.build)` logs `[UI] <panel> failed: …` to Output. The panel stays partly empty. No message to the player. |
| Success | `act(action, payload, okText)` shows `okText` as a "good" toast when given. Many actions have no success toast; the panel simply rebuilds after the Sync. |

> **Check:** Opening a panel before the first full state shows an empty, untitled frame, and the quest tracker shows an empty box with "0/0"; if all 30 `GetState` tries fail there is no message at all.

### 5.4 Mutant card (`mutantCard`)

Used in Mutants and Splicer grids. Grid cell 124×158, gap 8, so 5 cards per row.

| Part | Current (code) |
|---|---|
| Card | TextButton, `T.card` (selected: `T.card2`), corner 12, stroke 1.5 in the rarity colour (selected: white, 3). |
| Thumbnail | `ViewportFrame` 96×96 at the top centre, a live 3D model built with `Factory.build(m, { effects = false })`, camera FOV 40. |
| Name | `DNA.displayName(m)`, 12 px GothamBold, 2 lines max. Format: `[Aura if not Normal] [Element] [last trait] Body`, e.g. "Gold Fire Wings Bat". |
| Power line | `"⚡" .. short(power) .. " " .. rarityName`, 12 px, rarity colour. |
| Place badge | 70×16 at the top-left, 10 px, ink text: `EQUIPPED` (green), `TANK` (gold), `SPLICING` (purple), or an override (`PARENT A` / `PARENT B`, purple). |
| Element dot | 14×14 circle in the element colour, white stroke, top-right. |

### 5.5 Kit helpers

| Helper | Default |
|---|---|
| `button(text, color, onClick, props)` | 150×38, GothamBlack 14, corner 10, `AutoButtonColor`. Text is ink if the colour is light (`darkText`: luminance > 0.55), else white. Uses `MouseButton1Click`. |
| `label` | Gotham (or GothamBold) 14, height = size + 6, wraps. |
| `section` | GothamBlack 15, gold by default. |
| `hint` | Gotham 12, `T.dim`. |
| `progressBar` | `T.dark` back, coloured fill, pill corners. |
| `thumbnail(m, size)` | ViewportFrame, `T.dark` back, corner 8. |

---

## 6. Mutants panel (inventory) — Current (code)

**Purpose:** see every mutant; equip, put in a zone slot (tank slot in code), use a Serum, dissolve for DNA Shards,
buy more zone slots.
**Opens from:** menu only. Title `"🧬 Mutants"`.

### 6.1 Elements (top to bottom)

1. Header line: `"Equipped %d/%d · Tanks %d/%d · Mutants %d/%d"` (equipped/`equipSlots`, zone mutants/`tankSlots`, count/`INVENTORY_LIMIT` 80).
2. Tool row: `"+ Tank · 1.2K 🪙"` (170×36; gold if affordable, grey if not; hidden when `canBuyTank` is false),
   `"Dissolve idle Commons"` and `"Dissolve idle ≤ Uncommon"` (200×36 each).
3. Section `"EQUIPPED — follow you, fight, give buffs"` + grid, or hint `"Nothing equipped. Pick a mutant below and press Equip."`
4. Section `"TANKS — earn coins, even offline"` + grid, or hint `"Empty. Mutants in tanks earn coins while you're away."`
5. Section `"INVENTORY"` + grid of idle mutants, then splicing mutants, or hint `"No spare mutants. Buy them in the Shop or spin the wheel."`
6. Footer (only when a card is selected): name and `"⚡power"` in rarity colour (15 px), buff text (11 px) from
   `describeBuffs`, e.g. `"Wings: double jump · Fire: +15% punch"` or `"No equip buffs"`; action buttons on the right.

Each grid is sorted by power (highest first), then by id.

### 6.2 Actions

| Control | Sends `Request(action, payload)` | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| Card tap | — (local) | — | — | Toggles `ui.selected`, clears `ui.confirm`, rebuilds |
| `+ Tank · cost 🪙` | `BuyTankSlot` | `{ ok }` | `"You have every tank you can buy"`, `"Needs 1,200 coins"` | Toast `"New tank unlocked!"` |
| `Dissolve idle Commons` / `≤ Uncommon` | 1st tap: none. 2nd tap: `DissolveBelow { rarity = 1 or 2 }` | `{ ok, shards, count }` | `"No idle mutants of that rarity"` | 1st tap: button turns red, `"Tap again to confirm"`, resets after 3 s. Success toast `"Dissolved N mutants → +X DNA Shards"` |
| `Equip` (green, 90) | `Equip { id }` | `{ ok }` | `"Mutant not found"`, `"That mutant is in the Splicer"`, `"All 2 equip slots are full — Lv. 15 unlocks another"` | none (badge changes) |
| `Unequip` (grey, 100) | `Unequip { id }` | `{ ok }` | `"Not equipped"` | none |
| `To tank` (gold, 90) | `Tank { id }` | `{ ok, slot }` | `"Mutant not found"`, `"That mutant is in the Splicer"`, `"All 3 tanks are full — buy another tank in your Lab"` | none |
| `Take out` (grey, 100) | `Untank { id }` | `{ ok }` | `"Not in a tank"` | none |
| `Serum (N)` (pink, 110) — only if `serums > 0` and aura < Cosmic | `UseSerum { id }` | `{ ok, aura }` | `"You have no Rainbow Serum"`, `"Already the highest aura"` | Toast `"Aura is now Diamond!"` |
| `Dissolve +N🧬` (red, 130) | 1st tap: none. 2nd tap: `Dissolve { id }` | `{ ok, shards }` | `"You can't dissolve your last mutant"`, `"That mutant is in the Splicer"` | 1st tap: text `"Confirm?"` (no timeout). Success toast `"+N DNA Shards"`, deselects |
| Splicing mutant selected | — | — | — | Footer shows `"In the Splicer"` (purple) and no buttons |

Server notes: `Equip` and `Tank` move a mutant out of its old place first (`Data.unplace`). `DissolveBelow` only
touches idle mutants (not equipped, not in a zone slot, not splicing) and the server clamps `rarity` to 1–3.
`Dissolve` works on equipped and zone mutants. DNA Shards per mutant = `floor(power ^ 0.6)`, at least 1.

> **Check:** The tank-full error says "buy another tank in your Lab", but there is nothing to buy in the lab; the only buy button is "+ Tank" in this panel.

> **Check:** When the player has a Serum, the footer buttons (438–448 px) are wider than their 429 px frame, so they spill left over the name and buff text.

### 6.3 States

| State | Current (code) |
|---|---|
| Empty sections | Hints listed in 6.1. |
| Locked | `+ Tank` grey when unaffordable (still clickable; the server answers "Needs …"). Hidden when all 12 bought slots are owned. |
| Confirm | Bulk dissolve: red "Tap again to confirm" for 3 s. Single dissolve: "Confirm?" until another tap. |
| Inventory full | Not shown here. Other panels show `"Inventory full (80) — dissolve some mutants"`. |

### 6.4 Refresh

`signature` = `mutantsSig()` (id, place, aura, trait count, element of every mutant) + `ui.selected` + `ui.confirm` +
`equipSlots` + `tankSlots` + `canBuyTank` + `coins >= nextTankCost` + `serums`. So the panel (and all 3D
thumbnails) rebuild when the "+ Tank" button becomes affordable or not.

### 6.5 Wireframe — Current (code)

```
+------------------------------------------------------------------------------+
| 🧬 Mutants                                                             [ ✕ ] |
+------------------------------------------------------------------------------+
| Equipped 1/2 · Tanks 3/3 · Mutants 12/80                                     |
| [+ Tank · 1.2K 🪙] [Dissolve idle Commons] [Dissolve idle ≤ Uncommon]         |
| EQUIPPED — follow you, fight, give buffs                                     |
| +--------+                                                                   |
| |EQUIPPED|o   o = element dot                                                |
| | [3D]   |                                                                   |
| |Fire Bat|                                                                   |
| |⚡50 Epic|                                                                  |
| +--------+                                                                   |
| TANKS — earn coins, even offline                                             |
| [ TANK ][ TANK ][ TANK ]                                                     |
| INVENTORY                                                                    |
| [card  ][card  ][card  ][card  ][card  ]     5 cards per row, 124x158        |
| [card  ][SPLICING]                                                           |
+------------------------------------------------------------------------------+
| Gold Fire Wings Bat · ⚡130        [Equip][To tank][Serum (1)][Dissolve +18🧬]|
| Wings: double jump · Fire: +15% punch                                        |
+------------------------------------------------------------------------------+
```

---

## 7. Splicer panel — Current (code)

**Purpose:** pick two parents, add a Catalyst or an essence, start a splice, claim finished splices, craft Catalysts
and Rainbow Serums from DNA Shards.
**Opens from:** menu; the Splicer machine in the Lab (ProximityPrompt "Open" → `Open "Splicer"`). Title `"⚗️ Splicer"`.

### 7.1 Elements (top to bottom)

1. Hint: `"A splice NEVER makes things worse: the child keeps the stronger body, every trait (up to 4) and the higher aura. The only gamble is upside."`
2. `"IN PROGRESS"` (only if splices exist). One row per splice (56 px): `"Crab × Blob → ???"`, timer
   `"Growing… 1:23"` or `"Ready!"`, and one button: `OPEN` (ready), `"⚡ Finish now (N)"` (has Instant Splices),
   or `"⚡ Finish now"` (none; opens a Robux purchase).
3. `"PICK TWO PARENTS"`: two 124×158 slots. Empty slot: `"Parent A\n\nPick below"`. Filled slot: mutant card with
   badge `PARENT A` / `PARENT B`. Right of the slots, the preview:
   - with both parents: `"Body: Crab"`, `"Aura: Gold (never lower)"`, `"Element: Fire"` (+ `" (essence)"`),
     `"New trait chance: 25%"` (100 % with Catalyst), then `"✓ Every trait carries over"` or
     `"⚠ 1 trait(s) will be lost at random (max 4)"` in red;
   - otherwise: `"Choose two mutants from the list below. Tip: splice your best mutant with a cheap one — it keeps everything the best one has."`
4. Options row: `"Catalyst (N)"` (140×36, green with "✓ " when on) and four essence toggles `"Water 0"`, `"Fire 2"`,
   `"Acid 0"`, `"Lightning 1"` (112×36, element colour when on).
5. `"🧬 START SPLICE"` (220×44, purple when ready, grey otherwise; `"Splicer busy"` when all slots are used) and
   `"Slots 0/1"`.
6. `"CRAFT WITH DNA SHARDS (you have 320)"`: `"Catalyst · 150 🧬"` (gold if affordable) and
   `"Rainbow Serum · 400 🧬"` (pink if affordable).
7. `"YOUR MUTANTS"`: grid of every mutant that is not splicing and not already picked (equipped and zone mutants
   included). No empty-state text.

### 7.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| Grid card tap | — (local) | — | — | Fills Parent A, or Parent B if A is set (replaces B if both are set) |
| Parent card tap | — (local) | — | — | Empties that slot |
| Catalyst toggle | — (local) | — | — | With 0 Catalysts: toast `"No Catalyst — craft one below or buy in the Store"` |
| Essence toggle | — (local) | — | — | With 0: toast `"No Fire Essence — beat Fire enemies on the Feral Wilds"` |
| `🧬 START SPLICE` | `StartSplice { a, b, catalyst, essence }` | `{ ok, duration, overflow, refunded }` | `"Pick two different mutants"`, `"Mutant not found"`, `"One of them is already splicing"`, `"Your Splicer is busy"`, `"You have no Catalyst"`, `"Unknown essence"`, `"You have no Fire Essence"` | Client guard: `"Pick two parents first"`. Success toast `"Splicing… ready in 1:23"`; plus bad toast `"Some traits were lost — more than 4 in total"` if `overflow`; plus info toast `"Catalyst refunded — nothing better to roll"` if `refunded`. Clears parents, Catalyst and essence. |
| `OPEN` | `ClaimSplice { index }` | `{ ok, child, info { mutated, upgraded, overflow, newElement, catalystUsed }, discovered, name, power, rarity }` | `"No such splice"`, `"Not ready yet — 0:42"` | Banner `RARITY` (rarity colour). Toast `"Born: Gold Fire Wings Bat (⚡130)"` + `" 🧬 New trait!"` / `" ✨ Aura up!"` / `" 🔥 New element!"` |
| `⚡ Finish now (N)` | `Rush { index }` | `{ ok }` | `"No such splice"`, `"No Instant Splices left"`, `"It's already done"` | none |
| `⚡ Finish now` (0 left) | `UI.buyProduct("InstantSplice")` | Receipt: finishes the oldest unfinished splice (`Grants.InstantSplice`) | — | id 0: toast `"Instant Splice is coming soon"` |
| `Catalyst · 150 🧬` | `Craft { item = "Catalyst" }` | `{ ok }` | `"Needs 150 DNA Shards"` | Toast `"Catalyst crafted!"` |
| `Rainbow Serum · 400 🧬` | `Craft { item = "Serum" }` | `{ ok }` | `"Needs 400 DNA Shards"` | Toast `"Rainbow Serum crafted!"` |

What else the server does on `ClaimSplice`: removes both parents, adds the child, gives XP (`15 + sqrt(power) × 4`),
counts the `splice` quest, puts the child in the first free zone slot (tank slot in code), and for Legendary or
better sends a server-wide toast `"🧬 <Name> spliced a LEGENDARY <mutant>!"` (kind `legendary`).

Splice time: `30 + sqrt(childPower) × 8` seconds, between 30 s and 10 min. Slots: 1, or 3 with Triple Splicer.

> **Check:** The preview's "New trait chance" uses `#a.traits + #b.traits`, but `DNA.splice` uses the de-duplicated union, so when both parents share a trait the panel shows a chance that is too low (even 0 %).

> **Check:** The parent grid offers equipped and zone mutants, and `StartSplice` silently takes them out of their slot (losing buffs or income) with no warning on the card.

### 7.3 States

| State | Current (code) |
|---|---|
| Empty | No "IN PROGRESS" section; two empty parent slots; preview hint. |
| Running | Row with live timer (`registerTimer`, updated every 0.5 s). |
| Ready | `"Ready!"`, green `OPEN`; Splicer menu dot on. |
| Busy | Start button grey, `"Splicer busy"`; it still sends the request (server answers "Your Splicer is busy"). |
| Locked (pass) | `"Slots 1/1"`. Triple Splicer raises it to 3. No upsell on this screen. |

### 7.4 Refresh

`signature` = `mutantsSig()` + both parent ids + Catalyst on/off + essence + ready flags of all splices (`R`/`W`) +
`splicerSlots` + `catalysts` + `rushes` + essence counts + "can craft Catalyst" + "can craft Serum". Because the ready
flags are part of it, the 0.5 s tick rebuilds the panel the moment a splice finishes.

### 7.5 Wireframe — Current (code)

```
+------------------------------------------------------------------------------+
| ⚗️ Splicer                                                             [ ✕ ] |
+------------------------------------------------------------------------------+
| A splice NEVER makes things worse: the child keeps the stronger body,        |
| every trait (up to 4) and the higher aura. The only gamble is upside.        |
| IN PROGRESS                                                                  |
| +--------------------------------------------------------------------------+ |
| | Crab × Blob → ???                               [ ⚡ Finish now (1) ]     | |
| | Growing… 1:23                                                            | |
| +--------------------------------------------------------------------------+ |
| | Frog × Slug → ???                                          [ OPEN ]      | |
| | Ready!                                                                   | |
| +--------------------------------------------------------------------------+ |
| PICK TWO PARENTS                                                             |
| +------------+ +------------+  Body: Crab                                    |
| |PARENT A    | |PARENT B    |  Aura: Gold (never lower)                      |
| |   [3D]     | |   [3D]     |  Element: Fire (essence)                       |
| |Gold Crab   | |Slime Slug  |  New trait chance: 25%                         |
| |⚡10 Uncommon| |⚡3.1 Uncomm.|  ✓ Every trait carries over                   |
| +------------+ +------------+                                                |
| (empty slot reads "Parent B / Pick below"; the preview then shows the tip)   |
| [Catalyst (1)] [Water 0] [✓ Fire 2] [Acid 0] [Lightning 1]                   |
| [   🧬 START SPLICE   ]  Slots 2/3   (Triple Splicer; all slots used: "Splicer busy") |
| CRAFT WITH DNA SHARDS (you have 320)                                         |
| [ Catalyst · 150 🧬 ] [ Rainbow Serum · 400 🧬 ]                              |
| YOUR MUTANTS                                                                 |
| [card][card][card][card][card]                                               |
+------------------------------------------------------------------------------+
```

---

## 8. Shop panel — Current (code)

**Purpose:** buy mutants with coins. Two tabs: the Mutant Dealer (4 rotating slots, same on every server, new stock
every hour, one buy per slot per player per hour) and Specimens (plain bodies, always in stock, unlocked by level).
**Opens from:** menu; the Shop stall in the Lab (prompt "Open" → `Open "Shop"`). Title `"🛒 Shop"`. Default tab: Dealer.

### 8.1 Elements

- Tabs: `"💎 Mutant Dealer"` and `"🧪 Specimens"` (190×38; gold when selected, grey otherwise).
- Dealer tab: timer `"Same stock on every server · New stock in 42:10"`; grid of 4 cards (170×236, gap 12, 4 per row).
  Card: stroke 2 in rarity colour, 3D thumbnail 120, name (13 px, centred), `"⚡62 Epic"` (rarity colour), buy button
  `"12.4K 🪙"` (green if affordable, grey if not) or `"Bought ✓"` (grey).
- Specimens tab: hint `"Plain specimens — no traits. Perfect splice feedstock. Better bodies unlock with level."`
  then 6 rows (70 px): 3D thumbnail 56, `"Blob ⚡1"`, then `"Earns 0.2 🪙/s in a tank"` or `"🔒 Unlocks at Lv. 5"`
  (red), and a 150×40 button `"60 🪙"` or `"Locked"`.

Specimens (Config): Blob 60 (Lv 1), Slug 250 (Lv 1), Crab 1,500 (Lv 5), Frog 8,000 (Lv 12), Bat 40,000 (Lv 20),
Worm 200,000 (Lv 30). Dealer price = `floor(power ^ 1.1 × 160 / 10) × 10`.

### 8.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| Tab | — (local `ui.shopTab`) | — | — | Rebuild |
| Dealer buy | `BuyDealer { slot }` | `{ ok, name }` | `"That slot is empty"`, `"Already bought — new stock in 42:10"`, `"Not enough coins"`, `"Inventory full (80) — dissolve some mutants"` | Toast `"Bought <name on the card>!"`. Legendary+: server-wide `"💎 <Name> bought a LEGENDARY … from the Dealer!"` |
| `Bought ✓` | — | — | — | Nothing |
| Specimen buy | `BuySpecimen { index }` | `{ ok, name }` | `"Unknown specimen"`, `"Unlocks at Lv. 12"`, `"Not enough coins"`, inventory full | Toast `"Bought a Blob!"`. The `Locked` button still sends the request. |

> **Check:** For up to 30 s after the hourly rotation the panel still shows the old stock (and "New stock in 0:00"), but `BuyDealer` buys whatever is in that slot now, at its new price, while the toast names the old mutant.

> **Check:** The "Earns X 🪙/s" line here and the income tag on lab mutants use `DNA.income` (base), while the HUD Collect rate uses `income × coinMult`, so the numbers never add up for players with coin bonuses.

### 8.3 States

| State | Current (code) |
|---|---|
| Loading / error | Shared rules (5.3). |
| Locked specimen | Red `"🔒 Unlocks at Lv. N"`, grey `"Locked"` button. |
| Unaffordable | Grey buy button (still clickable). |
| Bought | `"Bought ✓"` until the next rotation. |
| Empty | Not possible: the dealer always has 4 slots. |

### 8.4 Refresh

`signature` = tab + level + for each dealer slot (mutant id, bought, affordable) + for each specimen (affordable).
The timer label updates every 0.5 s without a rebuild.

### 8.5 Wireframe — Current (code)

```
+------------------------------------------------------------------------------+
| 🛒 Shop                                                                [ ✕ ] |
+------------------------------------------------------------------------------+
| [ 💎 Mutant Dealer ] [ 🧪 Specimens ]                                         |
| Same stock on every server · New stock in 42:10                              |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| |    [ 3D ]     | |    [ 3D ]     | |    [ 3D ]     | |    [ 3D ]     |      |
| |   (120x120)   | |               | |               | |               |      |
| |Fire Horns Frog| |   Gold Crab   | |Diamond Wings  | |  Slime Slug   |      |
| |   ⚡21 Rare    | | ⚡10 Uncommon  | |Bat ⚡174 Legen.| | ⚡3.1 Uncommon |      |
| | [ 4.69K 🪙 ]  | | [ Bought ✓ ]  | | [ 46.63K 🪙 ] | | [  560 🪙  ]  |      |
| +---------------+ +---------------+ +---------------+ +---------------+      |
+------------------------------------------------------------------------------+
  Specimens tab:
| Plain specimens — no traits. Perfect splice feedstock. Better bodies ...     |
| +--------------------------------------------------------------------------+ |
| | [3D] Blob ⚡1                                              [  60 🪙  ]    | |
| |      Earns 0.2 🪙/s in a tank                                            | |
| +--------------------------------------------------------------------------+ |
| | [3D] Crab ⚡6                                              [ Locked ]     | |
| |      🔒 Unlocks at Lv. 5                                                 | |
| +--------------------------------------------------------------------------+ |
```

---

## 9. Spin panel ("Mutant Wheel") — Current (code)

**Purpose:** gacha. One spin gives one mutant of a rolled rarity. Shows odds with the player's luck before every
spin (Roblox rule for paid random items). Pity: Epic or better within 40 spins.
**Opens from:** menu; the Spin wheel in the Lab (prompt "Open" → `Open "Spin"`). Title `"🎰 Mutant Wheel"`.

### 9.1 Elements

1. Reel box (full width × 180, pink stroke 2). Before any spin: `"Spin to get a mutant!"`; while waiting: `"Spinning…"`.
   After a spin: 3D thumbnail 150, tier name in capitals (32 px, rarity colour), `"<Name> ⚡123"` (18 px),
   buff text (12 px). There is no wheel graphic and no animation.
2. Row: spin button (260×48) and a timer label: `"Next free spin in 12:34:56"` or `"Your daily free spin is ready!"`.
   Button text, chosen in the same order as the server (free > credit > coins):
   - `"🎁 FREE SPIN"` (green) when free;
   - `"SPIN (N paid left)"` (pink) when spin credits > 0;
   - `"SPIN · 1,100 🪙"` (pink, grey if unaffordable) otherwise;
   - `"…"` while spinning.
3. `"Epic or better guaranteed within 23 spins"` (purple) and a 10 px purple pity bar (`pity / pityMax`).
4. `"ODDS (with your luck +3.5%)"` and a grid of 6 cells (118×46, 5 per row): `"Common\n44.81%"` etc., in rarity colours.
5. `"MORE SPINS"`: `"1 Spin · R$ 49"` (blue) and `"10 Spins · R$ 399"` (gold).
6. Hint: `"Odds are shown before every spin and include your current luck. Fortune stat, VIP and some traits raise luck. The coin price rises with your level; Robux spins and the daily free spin don't."`

### 9.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| Spin button | `UI.spin()` → `Spin` (no payload) | `{ ok, result { tier, tierIndex, mutant, paidWith, pity } }` | `"Inventory full (80) — dissolve some mutants"`, `"Not enough coins (1,100)"` | Shows "Spinning…" for at least 1.1 s. Then banner `"LEGENDARY!"` in rarity colour, reel shows the mutant. Toast `"Pity guarantee triggered!"` if `pity`. Legendary+: server-wide `"🎰 <Name> spun a LEGENDARY …!"` |
| `1 Spin · R$ 49` | `UI.buyProduct("Spin1")` | Receipt adds 1 credit | — | id 0: `"1 Spin is coming soon"` |
| `10 Spins · R$ 399` | `UI.buyProduct("Spin10")` | Receipt adds 10 credits | — | id 0: `"10 Spins is coming soon"` |

Coin price: `400 × 1.2^(level − 1)`, rounded down to 2 significant digits. Free spin every 24 h.
Spin results are added to the inventory (not to a zone slot).

> **Check:** On the pity spin (39 spins without Epic+) the server rolls Epic or better only, but the odds grid still shows the normal odds, including Common.

> **Check:** The Spin and Stats panels show "R$ 49" / "R$ 99" on products whose id is still 0, while the Store shows "Soon" for the same products; tapping only gives a "coming soon" toast.

### 9.3 States

| State | Current (code) |
|---|---|
| Idle | `"Spin to get a mutant!"` |
| Spinning | `"Spinning…"`, button `"…"` (taps ignored by `ui.spinning`). |
| Result | Mutant shown until the next spin or a rejoin (`ui.lastSpin` survives closing the panel). |
| Free ready | Green button, menu dot. |
| Error | Bad toast; reel goes back to idle text. |

### 9.4 Refresh

`signature` = free ready + credits + pity + affordable + spinning + last result id + luck (3 decimals).

### 9.5 Wireframe — Current (code)

```
+------------------------------------------------------------------------------+
| 🎰 Mutant Wheel                                                        [ ✕ ] |
+------------------------------------------------------------------------------+
| +--------------------------------------------------------------------------+ |
| | +---------+   LEGENDARY                                                  | |
| | |  [3D]   |   Diamond Wings Bat ⚡174                                    | |
| | | 150x150 |   Wings: double jump                                         | |
| | +---------+                                                              | |
| +--------------------------------------------------------------------------+ |
| [      🎁 FREE SPIN      ]   Next free spin in 12:34:56                      |
| Epic or better guaranteed within 23 spins                                    |
| [==============-------------------------------------------------]  (pity)    |
| ODDS (with your luck +3.5%)                                                  |
| [Common  ][Uncommon][Rare    ][Epic    ][Legendary]                          |
| [ 44.81% ][ 26.89% ][ 15.93% ][  8.25% ][  3.30%  ]                          |
| [Mythic  ]                                                                   |
| [  0.82% ]                                                                   |
| MORE SPINS                                                                   |
| [ 1 Spin · R$ 49 ] [ 10 Spins · R$ 399 ]                                     |
| Odds are shown before every spin and include your current luck. ...          |
+------------------------------------------------------------------------------+
```

---

## 10. Quests panel — Current (code)

**Purpose:** Blox Fruits-style quests. One active quest at a time, repeatable.
**Opens from:** menu; the quest tracker (H8); Quest Boards on Mutant Simulator and Feral Wilds (prompt "Quests" →
`Open "Quests"`). Title `"📜 Quests"`.

### 10.1 Elements

1. Active quest box (only with a quest; 86 px, orange stroke 2): `"ACTIVE: Defeat 8 Goo Slimes"`, progress bar (70 %
   width), `"3 / 8 · +72 XP +144 🪙"`, `Abandon` button (110×36).
2. For each island (Splice Lab, Mutant Simulator, Feral Wilds): section with the island name in capitals, then one
   row per quest (50 px): `"⭐ "` (recommended: not locked and `minLevel >= level − 6`) + title, then
   `"Lv. 6+ · +1.6K XP +2.2K 🪙 · done ×2"`, and a 120×34 button `Accept` (green), `Active` or `Locked` (grey).
   Locked rows use a darker card and dim text.
3. Locked means level too low, or (for break quests) the zone with that breakable is not unlocked.

Quest titles (client `questName`): `"Defeat 8 Goo Slimes"`, `"Defeat Big Goo"`, `"Break 25 Crystals"`,
`"Complete 3 splices"`. 16 quests: 4 break + 1 splice + 9 enemy + 2 boss.

### 10.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| `Accept` | `AcceptQuest { id }` | `{ ok }` | `"Unknown quest"`, `"Reach Lv. 6 first"`, `"Unlock Goo Marsh first"` | Server toast `"Quest: Defeat 8 Goo Slimes"` (kind `quest`) |
| `Abandon` | `AbandonQuest` | `{ ok }` | `"No active quest"` | None. No confirm. |
| `Active` / `Locked` | — | — | — | Nothing (no reason shown) |

Progress and completion come from the server: progress is a stats Sync; completion sends toast
`"✅ Quest complete! +72 XP · +144 coins"` (kind `quest`) and Effect `QuestComplete` (banner).

### 10.3 Refresh

`signature` = level + active quest id + progress + unlocked zones.

---

## 11. Stats panel — Current (code)

**Purpose:** spend stat points (3 per level) and see what the player has now.
**Opens from:** menu (red dot when points are waiting). Title `"📊 Stats"`.

### 11.1 Elements

1. `"Stat points: 3 (you get 3 every level)"` (18 px, gold if > 0).
2. Three cards (64 px): `"Power 4"` (stat colour, 20 px), the description from Config, buttons `+1`, `+5`, `+10`
   (70×38, stat colour if points > 0, grey otherwise).
3. `"WHAT YOU HAVE NOW"`: four lines — `"Punch damage: 26 Pet damage: ×1.06"`,
   `"Max health: 180 Regen: +1 HP/s Speed: +2"`, `"Coins: ×1.10 XP: ×1.00 Luck: +3.5%"`,
   `"Double jump: YES (from Wings)"` or `"Double jump: no — equip a mutant with Wings"`.
4. `"Reset stats · R$ 99"` (220×38, grey) → `UI.buyProduct("StatReset")`.

### 11.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| `+1` / `+5` / `+10` | `Allocate { stat, amount }` | `{ ok, added }` (amount is capped at the points left) | `"Unknown stat"`, `"Nothing to add"`, `"No stat points left — level up to earn more"` | none (numbers change) |
| `Reset stats · R$ 99` | `UI.buyProduct("StatReset")` | Receipt resets all stats | — | id 0: `"Stat Reset is coming soon"` |

### 11.3 Refresh

`signature` = points, the three stats, level, the six multipliers, double jump, speed and regen buffs.

---

## 12. Store panel — Current (code)

**Purpose:** Robux game passes and developer products.
**Opens from:** menu only. Purchases also start from Splicer ("⚡ Finish now"), Spin (spin packs) and Stats (reset).
Title `"💎 Store"`.

### 12.1 Elements

1. `"GAME PASSES — yours forever"` (blue) and a grid of 8 cards (170×130, gap 10, 4 per row, blue stroke 1.5):
   name (15 px), description (12 px), full-width button: `"Owned ✓"` (grey), `"Soon"` (grey, id 0) or
   `"R$ 199"` (green).
2. `"ITEMS"` (gold) and a grid of 8 cards (170×116, gold stroke 1.5): name, description, button `"Soon"` or
   `"R$ 49"` (gold).

No icons. No "best value" marks. All ids are 0 today, so every button reads "Soon".

| Game pass (key) | Name / description | R$ |
|---|---|---|
| ExtraSplicer | Triple Splicer / Run 3 splices at once | 199 |
| AutoTarget | Auto Target / Pets pick their own targets | 349 |
| ExtraEquip | +1 Equip Slot / Bring one more mutant along | 249 |
| ExtraTanks | +4 Tanks / Four more earning tanks | 199 |
| OfflineStorage | 24h Offline / Tanks earn for 24 h offline | 149 |
| DoubleCoins | 2x Coins / Double all coins, forever | 399 |
| DoubleXP | 2x XP / Double all XP, forever | 299 |
| VIP | VIP / +10% luck, +10% coins, VIP tag | 499 |

| Product (key) | Name / description | R$ |
|---|---|---|
| Spin1 | 1 Spin / One spin of the Mutant Wheel | 49 |
| Spin10 | 10 Spins / Ten spins, 20% off | 399 |
| Catalyst | Catalyst / Guaranteed new trait next splice | 49 |
| EssencePack | Essence Pack / 3 random element essences | 79 |
| InstantSplice | Instant Splice / Finish your oldest splice now | 25 |
| StatReset | Stat Reset / Re-spend all your stat points | 99 |
| CoinBoost | 2x Coins (30m) / Double coins for 30 minutes | 59 |
| XPBoost | 2x XP (30m) / Double XP for 30 minutes | 59 |

### 12.2 Actions

| Control | Sends | Server answer | Client feedback |
|---|---|---|---|
| Pass `R$ …` | `MarketplaceService:PromptGamePassPurchase(player, id)` (skipped if owned or id 0) | `PromptGamePassPurchaseFinished` → `Data.grantPass`, `markFull` | Toast `"Thank you! VIP is active."` (good), card turns `"Owned ✓"` |
| Product `R$ …` | `UI.buyProduct(key)` → `PromptProductPurchase` | `ProcessReceipt` → grant, save, `markFull` | Toast `"Thank you! Catalyst received."` (good) |

> **Check:** The VIP pass promises a "VIP tag", but no code creates one (no overhead tag, chat tag or player-list mark).

### 12.3 Refresh

`signature` = owned flag of each pass.

### 12.4 Wireframe — Current (code)

```
+------------------------------------------------------------------------------+
| 💎 Store                                                               [ ✕ ] |
+------------------------------------------------------------------------------+
| GAME PASSES — yours forever                                                  |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| |Triple Splicer | |Auto Target    | |+1 Equip Slot  | |+4 Tanks       |      |
| |Run 3 splices  | |Pets pick their| |Bring one more | |Four more      |      |
| |at once        | |own targets    | |mutant along   | |earning tanks  |      |
| |[   R$ 199    ]| |[    Soon     ]| |[  Owned ✓    ]| |[   R$ 199    ]|      |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| |24h Offline    | |2x Coins       | |2x XP          | |VIP            |      |
| | ...           | | ...           | | ...           | | ...           |      |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| ITEMS                                                                        |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| |1 Spin         | |10 Spins       | |Catalyst       | |Essence Pack   |      |
| |One spin of ...| |Ten spins, 20% | |Guaranteed ... | |3 random ...   |      |
| |[   R$ 49     ]| |[   R$ 399    ]| |[   R$ 49     ]| |[   R$ 79     ]|      |
| +---------------+ +---------------+ +---------------+ +---------------+      |
| (Instant Splice, Stat Reset, 2x Coins (30m), 2x XP (30m))                    |
+------------------------------------------------------------------------------+
```

---

## 13. Travel panel — Current (code)

**Purpose:** move between the 3 islands and unlock Mutant Simulator zones.
**Opens from:** menu only (travel pads in the world do the same). Title `"🗺️ Travel"`.

### 13.1 Elements

1. One card per island (84 px): `"1. Splice Lab"` (20 px), the blurb, and a 150×40 button: `Travel` (green),
   `"You're here"` (grey) or `"🔒 Lv. 5"` (grey).
   Blurbs: `"Your lab: splice, shop, spin, and grow mutants in tanks."`,
   `"Send your mutants to smash crystals and loot for coins."`, `"Fight wild mutants, level up, and hunt bosses."`
2. `"MUTANT SIMULATOR ZONES"`: one row per paid zone (Goo Marsh, Treasure Vault): name in the zone colour, button
   `"Unlock · 2.5K 🪙"` (gold if affordable) or `"Open ✓"` (grey). Crystal Field is free and not listed.
3. Hint `"Tip: travel pads on every island do the same thing."`

### 13.2 Actions

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| `Travel` | `Travel { island }` | `{ ok }` | `"Unknown island"`, `"Feral Wilds unlocks at Lv. 5 — level up on the Mutant Simulator"`, `"Wait a moment before travelling again"` (3 s cooldown), `"No character"` | Panel closes. Server teleports and sends Effect `Travel` (black fade-in 0.6 s). Pet target is cleared. |
| `Unlock · …` | `UnlockZone { zone }` | `{ ok }` | `"Unknown zone"`, `"Goo Marsh is already open"`, `"You need 2,500 coins for Goo Marsh"` | Server toast `"🔓 Goo Marsh unlocked!"` (kind `unlock`) and Effect `Unlock` (banner `"ZONE UNLOCKED"`). Gate turns see-through for this player. |
| `You're here` / `🔒 Lv. 5` / `Open ✓` | — | — | — | Nothing |

### 13.3 Refresh

`signature` = level + `Island` attribute + for each zone (open, affordable).

---

## 14. Codes panel — Current (code)

**Purpose:** redeem codes (`Config.Codes`: RELEASE, SPLICE, WILDS).
**Opens from:** menu only. Title `"🎁 Codes"`.

Elements: `"Codes give free coins, spins, Catalysts and boosts."`; a 340×44 TextBox (placeholder `"Enter a code…"`,
keeps text on focus); `Redeem` (130×44, green); hint `"New codes drop on our socials at every update."`

| Control | Sends | Server answer (ok) | Server errors (exact) | Client feedback |
|---|---|---|---|---|
| `Redeem` | `RedeemCode { code = box.Text }` (server removes spaces, uppercases) | `{ ok, message }`, e.g. `"Code redeemed: +1,000 coins, +1 spin"` | `"That code doesn't exist (or has expired)"`, `"You've already used that code"` | Toast with the message (good); box cleared |

Refresh: `signature` is the constant `"codes"`, so the panel never rebuilds while open (the typed text is kept).

---

## 15. Toasts, banner and fade — Current (code)

### 15.1 Toasts (`UI.toast(message, kind)`)

Holder 500×300 at the top centre (y 74), list centred, gap 6. At most 5 toasts: the 6th removes the oldest.
Toast: `T.bg` at 10 % transparency, corner 10, stroke in the kind colour. Normal: 36 px tall, 14 px GothamBold white
text, stroke 1.5, lives 3.4 s. Big (`legendary`, `boss`, `level`): 46 px, 17 px GothamBlack in the kind colour,
stroke 2.5, lives 5 s. Fade-out 0.3 s.

| Kind | Colour | Big | Sent by (examples, exact) |
|---|---|---|---|
| `good` | `T.accent` #6EE6A0 | no | Client success toasts; `"Thank you! Catalyst received."`; offline earnings `"While you were away (2:14:05) your tanks made 4.3K coins — press Collect!"` |
| `bad` | `T.red` #FF6464 | no | Every server error; travel and unlock errors from world prompts; `"⚠️ Progress can't be saved right now (DataStore unavailable)."` |
| `info` | `T.blue` #5AAAFF | no | Default kind; `"Catalyst refunded — nothing better to roll"`; `"Big Goo slipped back into the wild…"` (to all); `"… is coming soon"` |
| `level` | `T.gold` #FFCD50 | yes | `"LEVEL UP! Lv. 15 (+3 stat points) · Equip slot 3 unlocked!"` |
| `quest` | #FFAA5A | no | `"Quest: Defeat 8 Goo Slimes"`, `"✅ Quest complete! +72 XP · +144 coins"` |
| `drop` | `T.purple` #A582FF | no | `"+1 Fire Essence"`, `"+3 random Essence"`, `"+1 Catalyst from Big Goo!"` |
| `legendary` | `T.gold` #FFCD50 | yes | To all players: `"🧬 … spliced a LEGENDARY …!"`, `"🎰 … spun a …"`, `"💎 … bought a …"`, `"🏆 … got a LEGENDARY … from The Abomination!"` |
| `boss` | `T.red` #FF6464 | yes | To all: `"👑 Big Goo (Lv. 12) has appeared in the Shore!"`, `"⚔️ Big Goo has been defeated!"` |
| `unlock` | `T.blue` #5AAAFF | no | `"🔓 Goo Marsh unlocked!"` |
| `announce` | `T.blue` #5AAAFF | no | Default for `ctx.announce`; not used by any call today |

> **Check:** For enemies without an element (Lab Rat, The Abomination) the drop toast says "+1 random Essence" instead of naming the element the player actually got.

### 15.2 Banner (`UI.banner(text, color)`)

One shared label, 64 px GothamBlack, text stroke, at 36 % of the screen height. It pops from 500×70 to 700×90 in
0.25 s (Back easing), stays 1.4 s, fades in 0.5 s. A new banner replaces the current one.

| Text | Colour | Source |
|---|---|---|
| `"LEVEL 13!"` | #FFD750 | Effect `LevelUp` (`Progression.addXP`) |
| `"QUEST COMPLETE"` | #6EE6A0 | Effect `QuestComplete` (`Quests.complete`) |
| `"ZONE UNLOCKED"` | #78C8FF | Effect `Unlock` (`unlockZone`) |
| `"LEGENDARY"` (rarity name) | rarity colour | Splicer `OPEN` |
| `"LEGENDARY!"` (tier name + "!") | rarity colour | `UI.spin` result |

> **Check:** Toasts and the banner have ZIndex 1 while the open panel has ZIndex 5 (Sibling mode), so they draw behind the panel: errors, "Born: …", the rarity banner and "ZONE UNLOCKED" are hidden while a panel is open (on phones every toast row is covered).

> **Check:** Only one banner label exists, so when a quest or splice reward levels the player up, "LEVEL N!" is replaced at once by "QUEST COMPLETE" or the rarity banner.

### 15.3 Fade (`UI.fade`)

Full-screen black frame (ZIndex 50) set to opaque, then faded out over 0.6 s. Runs on Effect `Travel`, after the
teleport, so it hides the jump.

---

## 16. World UI: prompts, billboards, signs, nameplates — Current (code)

All ProximityPrompts: `MaxActivationDistance = 12`, `RequiresLineOfSight = false`, default Roblox style and keys
(E on keyboard, X on gamepad, tap on touch).

### 16.1 ProximityPrompts

| Where | ActionText / ObjectText | Hold | Does |
|---|---|---|---|
| Splicer machine (Lab) | `Open` / `⚗️ SPLICER` | 0 | `ctx.open(player, "Splicer")` |
| Shop stall (Lab) | `Open` / `🛒 SHOP` | 0 | `ctx.open(player, "Shop")` |
| Spin wheel (Lab) | `Open` / `🎰 SPIN` | 0 | `ctx.open(player, "Spin")` |
| Travel pads (2 per island) | `Travel` / island name | 0.25 s | `ctx.travel` (errors as bad toasts) |
| Quest Boards (Sim, Wilds) | `Quests` / `Quest Board` | 0 | `ctx.open(player, "Quests")` |
| Zone unlock kiosks (Goo Marsh, Treasure Vault) | `Unlock` / `2,500 coins` | 0.3 s | `ctx.unlockZone` |

There is no prompt in the player's own lab (no "buy zone slot", no "collect").

### 16.2 Billboards and signs

| Object | Text (exact) | Style | Max distance |
|---|---|---|---|
| Lab machines | `⚗️ SPLICER` (#9682FF), `🛒 SHOP` (#FFCD50), `🎰 SPIN` (#FF78C8) | BillboardGui 200×44, 7 studs up, GothamBlack scaled, not on top | 90 |
| Travel pads | `→ Mutant Simulator`, `→ Feral Wilds (Lv. 5+)`, `→ Splice Lab` | white, 260×44, 4.5 studs up | 140 |
| Sim zone names | `Crystal Field`, `Goo Marsh · 2,500 coins`, `Treasure Vault · 60,000 coins` | zone colour mixed 35 % with white, 360×44, 14 studs up | 260 |
| Zone gates (SurfaceGui) | front `🔒 Goo Marsh · 2,500 coins`, back `🔒 Goo Marsh` | white; disabled locally once unlocked | — |
| Unlock kiosks | `Unlock Goo Marsh` | #FFE178, 240×44 | 60 |
| Wilds areas | `Shore · Lv. 1–10`, `Jungle · Lv. 10–25`, `Crater · Lv. 25–40` | area colour mixed 40 % with white, 340×44, 16 studs up | 260 |
| Quest Boards (SurfaceGui) | `📜 QUESTS` | #FFE696 on wood | — |
| Lab sign (SurfaceGui) | `Free Lab` or `<DisplayName>'s Lab` | #78E6BE on dark board | — |

### 16.3 Nameplates and health bars

| Object | Title | Subtitle / bar | Style | Max distance | Code |
|---|---|---|---|---|---|
| Enemy | `"Lv. 12 Acid Toad"` in the element colour (no element: #EBEBF0) | red bar #F05050 on #191920 | BillboardGui 150×34, always on top, title 16 px tall, bar 80 % × 9 px | 70 | `Combat` spawn, `Entities.attachBar` |
| Boss | `"👑 Lv. 12 Big Goo"` in gold #FFD75A | red bar | same | 70 | same |
| Breakable | `"Big Crystal"` in white | green bar #6EE696 | same | 45 | `Breakables.spawn` |
| Mutant in a zone slot (tank slot in code) | `DNA.displayName(m)` in rarity colour | `"+12/s"` (`DNA.income`) | BillboardGui 200×50, always on top, GothamBlack/GothamBold scaled | 50 | `World.refreshPlot` → `Factory.nameplate` |
| Equipped pets | none | — | — | — | — |
| Players | Roblox default name; leaderstats `Level` and `Coins` in the player list | — | — | — | `Progression.setupLeaderstats` |

Lab display today: 16 pedestals per lab (4×4 grid, 4.9 studs apart). Unlocked: grey-blue #505668. Locked: light grey
#96969E at 60 % transparency. A zone mutant stands on its pedestal at scale 0.75. The art direction replaces this
with mutants walking freely in the Mutant Zone (see 21.11).

> **Check:** `World.refreshPlot` only rebuilds a lab mutant when the mutant id changes, so after a Rainbow Serum the zone mutant keeps its old look, name and income tag until it leaves the slot.

---

## 17. Effects: floating numbers, rings, banners — Current (code)

### 17.1 Floating numbers (`Effects.hit(position, amount, kind)`)

Sent only to the player who caused them (`ctx.hit` uses `FireClient`). BillboardGui 160×44, always on top, max
distance 120, random offset ±1.5 studs sideways and 0–1 up. Rises from 2 to 5 studs and fades over 0.85 s, removed
after 0.9 s. At most 40 on screen (`MAX_LIVE`). Text uses `DNA.short` (1.2K, 3.4M).

| Kind | Text | Colour | Size | Sent by |
|---|---|---|---|---|
| `pet` | `"52"` | #EBF0FF | 26 | `Pets` tick, every 0.5 s while pets have a target (all pets added together) |
| `punch` | `"18"` | #FFA046 | 34 | `Combat.punch` |
| `coins` | `"+50 🪙"` | #FFD750 | 28 | `Breakables.onBroken`, `Combat.onDeath` |
| `xp` | `"+40 XP"` | #6EDCFF | 28 | `Combat.onDeath` (breakables give XP below Lv. 10 but show no XP number) |

### 17.2 Rings and screen effects (`Effects.effect(name, payload)`)

| Effect name | What the player sees | Sent by |
|---|---|---|
| `Punch` | Orange neon ring #FFAA50 at the target, grows to 7 studs in 0.3 s | `Combat.punch` |
| `LevelUp` | Banner `"LEVEL N!"` + gold ring #FFD750 at the feet, 16 studs | `Progression.addXP` |
| `QuestComplete` | Banner `"QUEST COMPLETE"` | `Quests.complete` |
| `Unlock` | Banner `"ZONE UNLOCKED"` | `unlockZone` |
| `Travel` | Black fade-in 0.6 s | `travel` |

All 5 names the server sends are handled. There is no effect for enemy death, breakable break, boss spawn or purchases.

---

## 18. Controls — Current (code)

| Input | PC | Phone / tablet | Gamepad |
|---|---|---|---|
| Move / camera / jump | Roblox default | Roblox default thumbstick and Jump button | Roblox default |
| Target (send pets, punch if close) | Left click on an enemy or breakable | Tap on it (`TouchTap`) | **none** |
| Punch nearest | `F` | Attack / Smash button | **none** |
| Double jump | Space again while falling | Jump button again while falling | A again while falling |
| World prompts | E (hold where set) | Tap the prompt | X (Roblox default) |
| Panels | Mouse | Tap | Only Roblox's UI selection mode; no custom navigation, no B to close |

Targeting (`Controls.pick`): a 600-stud ray from the camera through the click point. It ignores the player's own
character and all pets, walks up to the first Model with an `EntityId` attribute, and sends `Target { id }`. Clicks
and taps that hit GUI are ignored. Server (`Actions.Target`): sets the pets' target and punches if the player is
within `PUNCH_RANGE` 14 + the entity's radius (cooldown 0.35 s). A breakable in a locked zone answers
`"Unlock Goo Marsh first (2,500 coins)"` (bad toast). Other failures are silent.

Attack nearest (`Actions.AttackNearest`): the nearest enemy within 20 studs; if none, the nearest breakable the pets
may hit within 18 studs. Punches it and sets the pet target. Silent if nothing is near.

Double jump (`onJumpRequest`): only when the player attribute `DoubleJump` is true (an equipped mutant with Wings).
Works once per air time while in Freefall, with a 0.2 s guard. Sets vertical speed to 52. Resets on Landed or Running.

Gate collision (`Controls.onState`, every Sync): for each part in `MutantWorld.Map.MutantSimulator.Gates`, if
`state.zones[gate.Zone]` is true the gate gets `CanCollide = false`, `Transparency = 0.9` and its SurfaceGuis are
disabled, for this player only. Locked gates: `CanCollide = true`, `Transparency = 0.25`.

> **Check:** There are no gamepad bindings at all: no button punches, nothing can target an enemy or breakable, and F is keyboard-only.

---

## 19. Pet rendering — Current (code)

| Rule | Current (code) |
|---|---|
| Data | Server sets player attribute `Pets` = JSON list of compact DNA (`{ id, b, t, a, e }`) of equipped mutants (`Pets.publish`, on every full Sync), and `PetTarget` = entity id or `""` (`Pets.setTarget`). |
| Who draws | Every client draws every player's pets (`PetRenderer.track` for all players). |
| Rebuild | When the `Pets` attribute string changes: all of that player's pet models are destroyed and rebuilt. |
| Model | `Factory.build(m, { scale = 0.62, weld = true })`. Giant ×1.45, Tiny ×0.7. Aura > Normal adds a `Highlight` in the aura colour; Diamond and up add sparkles. Parts have `CanQuery = false` (clicks pass through) and no shadows. Stored in `workspace.MutantPets`. |
| Update rate | Every frame (`RenderStepped`), for all players. Smoothing `alpha = 1 − e^(−9·dt)`. Snaps if more than 60 studs away (teleport). |
| Follow formation | Offsets from the owner's root (local space, +Z is behind): 1 (−3.6, 0, 3.4), 2 (3.6, 0, 3.4), 3 (−6.2, 0, 6.4), 4 (6.2, 0, 6.4), 5 (0, 0, 8). Height = ground + `HoverHeight` + bob `sin(4t + i) × 0.25`. Pets face their moving direction. |
| Attack | If `PetTarget` names a live entity within 85 studs of the owner: pets circle it at radius `max(size X, Z)/2 + 2.6`, turning 0.7 rad/s, spread evenly, each lunging in and out up to 1.2 studs (`sin(9t + 1.7i)`), facing the target. |
| Server damage | Every 0.5 s (`PET_HIT_INTERVAL`) if the target is within 75 studs (`PET_RANGE`). Auto Target pass: picks the nearest hittable entity within 60 studs. |
| Nameplates | None on pets. |

> **Check:** `Factory.build` adds one `Highlight` per mutant with an aura above Normal (pets, lab displays, bosses), but Roblox draws at most 31 Highlights at once, so in a full server some aura glows will silently disappear.

---

## 20. Visual language — Current (code)

### 20.1 Colours from Config (source of truth for game meaning)

| Group | Name | RGB | Hex |
|---|---|---|---|
| Rarity | Common (power < 3) | 185, 190, 200 | #B9BEC8 |
| Rarity | Uncommon (3+) | 110, 220, 120 | #6EDC78 |
| Rarity | Rare (12+) | 90, 165, 255 | #5AA5FF |
| Rarity | Epic (45+) | 185, 110, 255 | #B96EFF |
| Rarity | Legendary (150+) | 255, 195, 60 | #FFC33C |
| Rarity | Mythic (500+) | 255, 80, 125 | #FF507D |
| Element | Water (beats Fire) | 80, 170, 255 | #50AAFF |
| Element | Fire (beats Acid) | 255, 120, 50 | #FF7832 |
| Element | Acid (beats Lightning) | 140, 240, 70 | #8CF046 |
| Element | Lightning (beats Water) | 255, 230, 80 | #FFE650 |
| Stat | Power | 255, 120, 90 | #FF785A |
| Stat | Vitality | 110, 220, 130 | #6EDC82 |
| Stat | Fortune | 255, 205, 80 | #FFCD50 |
| Aura | Normal ×1 | 255, 255, 255 | #FFFFFF |
| Aura | Gold ×1.8 | 255, 205, 70 | #FFCD46 |
| Aura | Diamond ×3 | 140, 235, 255 | #8CEBFF |
| Aura | Rainbow ×5 | 255, 120, 210 | #FF78D2 |
| Aura | Shadow ×8 | 120, 70, 190 | #7846BE |
| Aura | Cosmic ×13 | 90, 220, 255 | #5ADCFF |
| Body | Blob / Slug / Crab | — | #96DC82 / #C8AAE1 / #EB7D64 |
| Body | Frog / Bat / Worm | — | #6ECDB4 / #7D73B4 / #F5C878 |
| Sim zone | Crystal Field / Goo Marsh / Treasure Vault | — | #96D7FF / #96E66E / #FFD76E |
| Wilds area | Shore / Jungle / Crater | — | #EBDCA0 / #5AAA50 / #5F463C |

### 20.2 UI theme `T` (in `UI`)

| Token | Hex | Use |
|---|---|---|
| `bg` | #12141E | menu buttons, toasts, footer, island label |
| `panel` | #1B1E2C | panel frame |
| `card` | #262A3C | cards |
| `card2` | #2E3348 | selected card, grey buttons |
| `dark` | #141620 | thumbnails, bar backs, text box |
| `line` | #3E445E | panel stroke, XP bar stroke |
| `accent` | #6EE6A0 | go / equip / good |
| `gold` | #FFCD50 | coins, sections, buy |
| `purple` | #A582FF | splicer, level badge, drops |
| `red` | #FF6464 | errors, dissolve, attack, dots |
| `blue` | #5AAAFF | XP fill, Store, info |
| `pink` | #FF78C8 | spin, serum |
| `text` | #F0F2FA | main text |
| `dim` | #969EB6 | hints |
| `ink` | #10121A | text on light buttons |
| (menu) | #FFAA5A / #78D2E6 / #C8C8D7 | Quests / Travel / Codes |

### 20.3 Fonts, corners, strokes, sizes

| Item | Current (code) |
|---|---|
| Fonts | Gotham (body), GothamBold (labels), GothamBlack (titles, buttons, numbers). Emoji used as icons everywhere. No Titan One. |
| Text sizes (px) | banner 64, damage numbers 26–34, level 28, coins 24, panel title 24, spin tier 32, big toast 17, section 15, label 14, button 14 (16–18 on main buttons), hint 12, card text 12, badge and menu label 10 |
| Corner radius | panel 18, menu 12, cards 12, buttons 10, toasts 10, thumbnails 8, badges 6, circles = half size |
| Strokes | default 1.5; panel 2 (`line`); menu 2 (item colour); cards 1.5 rarity, 3 white when selected; dealer card 2; level badge 2 white; Collect 2 white; Attack 3 white; big toast 2.5 |
| Button sizes (px) | default 150×38; tabs 190×38; START SPLICE 220×44; Spin 260×48; Collect 300×52; Attack 104×104; close 38×38; stat buttons 70×38; footer 90–130×38 |
| Touch targets | No minimum in code. See 3.3 for real sizes on phones. |

---

## 21. Recommended changes for the art pass

Everything in this section is **Recommended**. It is not in the code yet.

### 21.1 Principles

1. Look like the 3D models: chunky, rounded, candy colours, thick dark outlines, nothing scary.
2. Phone first. Design the phone layout, then let PC scale up.
3. Big targets, big text, few words. Icons instead of emoji.
4. Colour carries meaning (rarity, element, stat) and always comes with a word or an icon too.
5. Every reward gets a moment: pop, sparkle, sound.

### 21.2 Palette (Recommended)

Keep the Config colours (20.1) for rarity, element, stat and aura. Replace the dark navy chrome with light toy chrome
taken from the first logo (lime #B0F878, butter yellow #F8F078, purple outline #302858). The v0.3 Grow a Mutant
logo (`marketing/Logo.png`) is darker, toxic lime on near-black; the menus keep these toy colours so they stay
easy to read.

| Role | Face | Lip / shadow | Text |
|---|---|---|---|
| Ink outline (all frames, text strokes) | #302858 | — | — |
| Panel body | #FFF6DF (cream) | #E8D9B5 | #302858 |
| Card body | #FFFFFF | rarity colour frame | #302858 |
| Primary (go, equip, claim) | #7ED957 | #4FA83A | white + ink stroke |
| Coins / buy with coins | #FFD23F | #E0A21B | #302858 |
| Splice | #A27BFF | #6E4FC9 | white + ink stroke |
| Spin | #FF7AC8 | #D94A9C | white + ink stroke |
| Robux / Store | #4FA8FF | #2F74C9 | white + ink stroke |
| Danger (dissolve, abandon) | #FF6B6B | #C94545 | white + ink stroke |
| Neutral / disabled | #D9DCE8 | #A9AEC2 | #7A7F96 |
| HUD pills | #302858 at 85 % | — | white |

Rarity frames: face in the rarity colour, lip 25 % darker, 4 px ink outline. Mythic and Legendary frames get a
moving `UIGradient` shine.

### 21.3 Typography (Recommended)

| Use | Font | Size on phone |
|---|---|---|
| Panel titles, banners, rarity names, big buttons | Titan One (matches the logo and models). Roblox only offers fonts from its own library (no custom font upload at the time of writing): check that library for Titan One. If it is missing, use Fredoka One (`Enum.Font.FredokaOne`, built in), or bake fixed titles into images in Titan One. | 22–28 pt (banner 40 pt) |
| Numbers (coins, levels, prices, damage) | Fredoka One | 16–22 pt |
| Body text, descriptions | Builder Sans Bold or Fredoka One | at least 14 pt |
| Button labels | Fredoka One | at least 16 pt |

All light text gets a 2–3 px ink `UIStroke` (`ApplyStrokeMode = Contextual`). No Gotham Regular for kids' text.

### 21.4 Shape (Recommended)

| Item | Recommended |
|---|---|
| Outline | 3–4 px ink #302858 on panels, cards, buttons, pills |
| Corner radius | panels 24, cards 16, buttons full pill or 14, pills full |
| Depth | Buttons and cards get a 6 px darker "lip" under the face (toy look). Pressed: face moves down 4 px. |
| Shadows | Soft drop shadow image under panels (8 px, 25 % ink) |
| Icons | 3D-rendered PNGs (see section 22), never emoji |

### 21.5 Size and scale (Recommended)

| Rule | Recommended |
|---|---|
| Two layouts | Phone (touch and short side under 500 pt): design at 844×390 pt with `UIScale` ≈ 1 (`clamp(viewportY / 390, 0.9, 1.2)`). PC and tablet: keep the 1150×720 design, minimum scale 0.75. |
| Tap targets | Phone at least 44×44 pt (aim for 48). PC at least 36 px. |
| Text | Phone body 14 pt minimum, buttons 16 pt, headings 22 pt. |
| Panels on phones | Near full screen: about 790×330 pt, centred in the safe area, with the side menu hidden while open. 44×44 pt close button. |
| Cards | Phone mutant card about 120×150 pt (5–6 per row). |
| Safe zones | Keep the bottom-left 40 % × 50 % free for the thumbstick. Keep a 140×140 pt area at the bottom right for Jump. Leave the top-left free on PC for chat. |

### 21.6 HUD layout, phone landscape (Recommended)

```
+----------------------------------------------------------------------------------------------+
|  Roblox top bar                                                                               |
+----------------------------------------------------------------------------------------------+
| (12)[====== XP ======]  [🪙 12,345 (+)] [◆ 120]   +----------------------------+ [⚔️ Feral Wilds]|
|  ^ tap = Stats          [ Collect 1,234 ]          | 📜 Defeat 8 Goo Slimes 3/8 | [2x XP 12:34]  |
| +----++----++----+                                 +----------------------------+                |
| |MUT ||SPL•||SHOP|     menu: 3x3 grid, 48x48 pt tiles,                                          |
| +----++----++----+     icon + short label, dot shows a count                                    |
| |SPIN||QST ||STAT|                                                                              |
| +----++----++----+                                                                              |
| |STOR||TRVL||CODE|                          [ toasts slide down here, above panels ]            |
| +----++----++----+                                                                              |
|                                                                                 .------.        |
|   ( thumbstick zone kept clear )                                               ( ATTACK )       |
|                                                                                 '------'  (JUMP)|
+----------------------------------------------------------------------------------------------+
```

| Element | Recommended |
|---|---|
| Level badge | 52 pt circle, Titan One number, tap opens Stats; "+3" chip bounces |
| XP bar | 160×16 pt, outlined, fill gradient blue, number inside |
| Currency pills | Coin icon + number (Fredoka One 18 pt), "+" opens Store; second pill for DNA Shards; Catalysts and essences move into the Splicer |
| Collect | Small pill under the coins: "Collect 1,234"; wiggles when pending is above 10 % of the cap; coins fly into the coin pill |
| Quest tracker | 240×40 pt, scroll icon, title and "3/8"; flashes green on progress |
| Island chip and boosts | Top right, island icon + name; boost chips with timers below |
| Menu | 3×3 grid of 48 pt tiles under the HUD; the open panel's tile is highlighted; dots can show numbers (e.g. "2" ready splices) |
| Attack | 76 pt circle above-left of the Roblox Jump button (about 120 pt from the right, 110 pt from the bottom); punch cooldown ring; icon fist (Wilds) or hammer (Sim) |
| Toasts and banner | Above panels (ZIndex higher than the panel), see 21.8 |

### 21.7 Components (Recommended)

| Component | Recommended |
|---|---|
| Button | Pill, face + lip, ink outline, Titan One or Fredoka One label with stroke, icon on the left. States: normal, pressed (down 4 px, scale 0.95), disabled (neutral colours, no lip), busy (spinner). Use `Activated` (covers mouse, touch and gamepad). |
| Mutant card | White body, rarity-coloured 4 px frame, rarity ribbon at the bottom with the rarity name, element icon top-right, place chip top-left ("EQUIPPED", "IN ZONE", "SPLICING"), trait icons in a row under the name, income "+12/s" on zone mutants. Selected: thicker frame + bounce. |
| Thumbnails | Keep a live `ViewportFrame` only for the selected mutant, the Splicer parents and reveals. Grids use a cheap image: body icon (`Body_*.png`) tinted for the aura + trait chips. This avoids 80 live 3D models on a phone. |
| Tabs | Big pill tabs with icons; selected tab is raised and coloured. |
| Panel | Cream body, coloured header band in the menu colour with the title in Titan One, 44 pt close button with a red face. Pop-in animation. Optional dimmed backdrop that closes the panel on tap. |
| Confirm | Destructive actions (Dissolve, Abandon) use a small confirm pop-up with the reward shown ("Dissolve Gold Bat for 13 DNA Shards?"), not a changing button label. |
| Toast | Pill with an icon per kind, slides down from the top with a bounce, stacks up to 3 on phones. |
| Reveal | Full-screen moment for splice claims, spins and Legendary+ drops (21.8). |

### 21.8 Motion (Recommended)

| Moment | Recommended |
|---|---|
| Panel open / close | Scale 0.85 → 1.0 with Back-out 0.22 s / scale to 0.9 and fade 0.12 s |
| Button press | Scale 0.92 on press, Back-out to 1.0 in 0.15 s |
| Coins change | Number rolls to the new value in 0.4 s, pill bumps to 1.1 |
| Dots | Gentle pulse (1.0 → 1.15, 0.8 s loop) |
| Toasts | Slide down 20 pt + fade in 0.18 s, fade out 0.25 s |
| Rarity reveal | Dim screen 60 %, pod or capsule shakes (longer for higher tiers), flash in the rarity colour, card pops in over a rotating sunburst, rarity name in Titan One. Common 0.8 s … Mythic 3 s. Confetti for Legendary and Mythic. Tap to skip. Drawn above panels. |
| Spin | A real wheel with 6 wedges sized by the shown odds, pointer at the top. Start spinning on tap, land on the server's tier when the answer arrives (2–2.5 s total), tick per wedge, then the reveal. |
| Level up | Banner over a sunburst, the level badge bounces, gold ring stays. Queue banners instead of replacing them. |
| Reduced motion | If Roblox reports reduced motion, skip shakes and confetti. |

### 21.9 Wording changes for zone slots (Recommended)

The UI must not talk about tanks. Code names stay.

| Where (code) | Current text | Recommended text |
|---|---|---|
| `UI` `WHERE.tank` badge | `TANK` | `IN ZONE` |
| `UI` Mutants header | `Equipped 1/2 · Tanks 3/3 · Mutants 12/80` | `Equipped 1/2 · Zone 3/3 · Mutants 12/80` |
| `UI` Mutants tools | `+ Tank · 1.2K 🪙` | `+ Zone Slot · 1.2K` (coin icon) |
| `UI` Mutants section | `TANKS — earn coins, even offline` | `MUTANT ZONE — they roam your lab and earn coins, even offline` |
| `UI` Mutants empty hint | `Empty. Mutants in tanks earn coins while you're away.` | `Your Mutant Zone is empty. Send mutants here to earn coins, even while you're away.` |
| `UI` footer button | `To tank` | `Send to Zone` |
| `UI` footer button | `Take out` | `Bring Back` |
| `UI` success toast | `New tank unlocked!` | `New zone slot unlocked!` |
| `UI` Collect toast | `+1,234 coins from your tanks` | `+1,234 coins from your Mutant Zone` |
| `UI` Specimens line | `Earns 0.2 🪙/s in a tank` | `Earns 0.2/s in your Zone` |
| `MutantServer` offline toast | `While you were away (…) your tanks made … coins — press Collect!` | `While you were away (…) your Mutant Zone made … coins — tap Collect!` |
| `MutantServer` `Actions.Tank` error | `All 3 tanks are full — buy another tank in your Lab` | `Your Mutant Zone is full (3/3) — get another slot in Mutants` |
| `MutantServer` `Actions.Untank` error | `Not in a tank` | `That mutant isn't in your Zone` |
| `MutantServer` `Actions.BuyTankSlot` error | `You have every tank you can buy` | `Your Zone has every slot you can buy` |
| `Config.Passes` ExtraTanks | `+4 Tanks` / `Four more earning tanks` | `+4 Zone Slots` / `Four more mutants roaming your Zone` |
| `Config.Passes` OfflineStorage | `Tanks earn for 24 h offline` | `Your Zone earns for 24 h offline` |
| `Config.Islands.Lab.blurb` | `Your lab: splice, shop, spin, and grow mutants in tanks.` | `Your lab: splice, shop, spin, and let mutants roam your Mutant Zone.` |

Other wording:

| Where (code) | Current text | Recommended text |
|---|---|---|
| `UI` Spin button | `SPIN (N paid left)` (credits also come from codes) | `SPIN (N spins left)` |
| `UI` attack hint on Mutant Simulator | `Click enemies · F to punch` | `Click crystals · F to smash` |
| `UI` Mutants bulk buttons | `Dissolve idle Commons` | `Dissolve spare Commons` |
| `Combat` drop toast, no element | `+1 random Essence` | name the element received |
| `UI` Quests locked button | `Locked` | `🔒 Lv. 6` or `🔒 Goo Marsh` (say why) |

### 21.10 Per panel (Recommended)

| Panel | Recommended |
|---|---|
| Mutants | Filter chips (All, Equipped, Zone, Spare) and sort (Power, Rarity, Newest). Show "+X/s" on zone cards. Show the next equip unlock ("Lv. 15 unlocks slot 3", from `nextEquipLevel`). Show an inventory bar that turns orange at 70/80. Add a "Splice" shortcut on the footer. Show the zone slot grid as 16 small slots (owned, empty, buyable, pass) so "+ Zone Slot" has a clear home. |
| Splicer | Two big pods for the parents with a "+" when empty. Show all odds: new trait %, aura climb %, 4 % surprise element when neither parent has one. Warn on the parent card when it is equipped or in the Zone. Ready splices glow with a big green OPEN. Use the reveal (21.8). Say "Your new mutant went to your Mutant Zone" after a claim. Show the R$ price on "Finish now". Upsell the Triple Splicer pass next to "Slots 1/1". |
| Shop | Dealer cards with rarity frames, a countdown chip and a "SOLD" stamp when bought. Show income and buffs on each card. Refresh the stock when the timer hits 0 (no stale cards). Specimens as a grid of 6 cards with lock overlays and "Lv. 12" chips. |
| Spin | Real wheel (21.8). Pity bar as a chunky meter "Epic+ in 23". Odds always visible next to the wheel (Roblox rule), and show "Epic+ only" on the pity spin. Result card with "Equip" and "Send to Zone". |
| Quests | Quest cards with an icon per kind (fist, crystal, DNA), reward chips, "Recommended" ribbon instead of "⭐". Locked cards say why. Confirm before Abandon. |
| Stats | Big stat cards with icons (fist, heart, clover), buttons "+1", "+5", "MAX". Preview the new number before tapping. |
| Store | Icon on every card (section 22). "BEST VALUE" on 10 Spins, "POPULAR" on 2x Coins. Owned passes get a green check stamp. Hide "Soon" items in a live build. Use the Roblox Robux icon. |
| Travel | Island cards with a preview picture and level chip. Zone cards with lock, price and a preview. |
| Codes | Big text box (48 pt), big Redeem button, confetti and a reward list on success. |
| New: Dex | The server already tracks bodies, traits, auras and elements found (`dex`, `discovered`). A Dex page with silhouettes and "NEW!" flags is a cheap retention win (use `Lab_DexTerminal` as the world entry). |
| New: Boss status | Show "Big Goo is here!" with a Travel button while a boss is alive (`bosses` in the full state). |

### 21.11 World UI (Recommended)

| Object | Recommended |
|---|---|
| Mutants in the Mutant Zone | Mutants walk freely (`roblox/MutantWander.lua`). Nameplate: compact pill over the mutant, name in rarity colour, coin chip "+12/s" (include the coin multiplier). Show only in the owner's lab, within 40 studs. Rebuild when aura, traits or element change, not only the id. |
| Zone slots | Replace pedestals: a "Zone 3/16" sign at the Mutant Zone gate, plus a "Buy Zone Slot" ProximityPrompt there (matches the server error text). |
| Enemies | Blox Fruits style "Lv. 12 Acid Toad". Level pill coloured by danger vs the player's level (green easier, yellow close, red much higher). Element icon before the name. Chunky outlined health bar. Bosses: crown icon and a wider bar. |
| Breakables | Coin reward chip above the bar ("+50"). Locked zone breakables show a lock instead of a bar. |
| Machines | Put the titles on the 3D models' own screens (`Lab_Splicer_Screen`, `Shop_Stall_Sign`) in Titan One; show the splice timer on the Splicer screen. |
| ProximityPrompts | `Style = Custom` with the toy button style, 48 pt, icon per action. |
| Floating numbers | Fredoka One with ink stroke. Group pet hits into one number per 0.5 s (already the case). Crits or element advantage in a bigger, coloured style. |

### 21.12 Gamepad (Recommended)

| Button | Action |
|---|---|
| R2 | Attack nearest (same as F) |
| L2 | Cycle target among nearby enemies or breakables (shows a ring under the target) |
| Y | Open or close the menu grid |
| B | Close the open panel |
| X | ProximityPrompts (Roblox default) |
| D-pad / stick in menus | `GuiService.SelectedObject` navigation; set `NextSelection*` on grids; open panels select their first button |

---

## 22. 2D UI asset list (art pass)

Sizes are upload sizes. Author at 2×, export PNG with transparency. Roblox game pass and developer product icons are
512×512 (shown in a circle). Existing renders in `previews/icons/` are 512×512 with transparent backgrounds and can be
downscaled for UI use.

### 22.1 Icons

| Asset | Size (px) | Used in | Source |
|---|---|---|---|
| Coin | 128 | HUD coin pill, prices, Collect, floating "+50" | New (no coin render exists; `Item_Biomass` is a slime drop, not a coin) |
| DNA Shard | 128 | HUD, Dissolve, Craft | `Item_DNAShard.png` |
| Catalyst | 128 | Splicer option, Craft, Store, drop toast | `Item_Catalyst.png` |
| Rainbow Serum | 128 | Mutants footer, Craft | `Item_RainbowSerum.png` |
| Instant Splice | 128 | Splicer "Finish now", Store | `Item_InstantSplice.png` |
| Essence × 4 (Water, Fire, Acid, Lightning) | 128 | Splicer toggles, HUD, drop toasts, Essence Pack | New |
| Element badge × 4 | 48 | Card corner, enemy nameplate | New (simplified essence icons) |
| Aura badge × 6 | 64 | Card, Splicer preview | `Aura_Gold.png`, `Aura_Rainbow.png`, `Aura_Cosmic.png` exist; Diamond and Shadow are new (`Aura_Toxic` and `Aura_Void` do not match code names); Normal needs none |
| Trait chip × 12 | 64 | Card trait row, buff list, Splicer preview | `Trait_*.png` for Horns, ExtraEyes, Tail, Slime, Glow, Spikes, Fungus, Wings, Crystal, Void; Tiny and Giant are new (scale traits have no mesh) |
| Body × 6 | 128 | Specimens, grid thumbnails, Splicer "Body:" | `Body_Blob/Slug/Crab/Frog/Bat/Worm.png` |
| Buff × 8 (speed, luck, coins, XP, punch, max HP, regen, double jump) | 64 | Footer buffs, Spin result, Stats | New |
| Stat × 3 (Power fist, Vitality heart, Fortune clover) | 128 | Stats panel | New |
| Menu × 9 | 128 | Side menu tiles | Mutants: `Item_DNAHelix.png`; Splicer: `Lab_Splicer.png`; Shop: `Shop_Stall.png`; Codes: `Plaza_CodesTerminal.png`; Spin, Quests, Stats, Store, Travel: new |
| Island × 3 | 128 | Island chip, Travel | New |
| Quest kind × 3 (kill, break, splice) | 64 | Quest cards, tracker | New |
| Boss × 2 (Big Goo, The Abomination) | 128 | Boss toasts, boss status | New (render the boss models) |
| Lock, check, plus, close, info, warning | 64 | Everywhere | New |
| Robux | — | Prices | Use Roblox's official Robux icon; do not redraw |
| Attack fist / Smash hammer | 192 | Attack button | New |

### 22.2 Pass and product icons (512 for Roblox, 128 in the Store)

| Item | Source |
|---|---|
| Triple Splicer | `Icon_ExtraSplicer.png` (shows twin pods; relabel "x3" if needed) |
| Auto Target | New |
| +1 Equip Slot | New |
| +4 Zone Slots (ExtraTanks) | `Icon_ExtraTanks.png` shows a tank and "+12": needs a new zone icon (README suggests reusing it for a "bigger Mutant Zone" pass) |
| 24h Offline | `Icon_OfflineStorage.png` |
| 2x Coins (pass) | `Icon_2xBiomass.png` shows biomass: redo with a coin |
| 2x XP (pass) | New |
| VIP | `Icon_VIP.png` |
| 1 Spin / 10 Spins | New spin token (10-pack variant with a stack and ribbon) |
| Catalyst | `Item_Catalyst.png` |
| Essence Pack | New (3 essences in a crate; `Item_SpecimenCrate.png` can be a base) |
| Instant Splice | `Item_InstantSplice.png` |
| Stat Reset | New |
| 2x Coins (30m) / 2x XP (30m) | `Item_Boost2x.png` plus a coin or XP variant |

### 22.3 Frames, buttons and backgrounds

| Asset | Size (px) | Used in |
|---|---|---|
| Panel frame, 9-slice | 512×512 | All panels |
| Panel header band, 9-slice (tinted per panel) | 256×96 | Panel titles |
| Card frame per rarity × 6, 9-slice | 256×320 | Mutant, dealer, spin result cards |
| Rarity ribbon per rarity × 6, 9-slice | 192×48 | Card bottoms, reveal |
| Button face + lip, 9-slice × 7 (primary, coins, splice, spin, Robux, danger, neutral) + pressed | 256×96 each | All buttons |
| Tab, 9-slice, on and off | 256×80 | Shop tabs, filters |
| Close button | 96×96 | Panels |
| HUD pill, 9-slice | 256×72 | Currency, island, boosts |
| Level badge | 160×160 | HUD |
| XP bar frame and fill, 9-slice | 512×48 | HUD |
| Quest tracker frame, 9-slice | 512×96 | HUD |
| Toast pill, 9-slice | 512×96 | Toasts (stroke tinted by kind) |
| Notification dot | 48×48 | Menu tiles |
| Cooldown ring | 256×256 | Attack button |
| Health bar frame and fill, 9-slice | 256×32 | Enemy and breakable nameplates |
| Nameplate pill, 9-slice | 256×64 | Zone mutants, enemies |
| Spin wheel (6 wedges, recoloured in code) | 1024×1024 | Spin panel |
| Wheel pointer | 128×192 | Spin panel |
| Sunburst | 1024×1024 | Reveal, level-up banner |
| Confetti and sparkle sprites | 64–128 | Reveal, Codes success |
| Island preview pictures × 3 | 512×256 | Travel panel |
| Zone preview pictures × 3 | 512×256 | Travel zones |
| Loading screen | 1920×1080 | First load (reuse `marketing/Thumbnail_1920x1080.png` and `Logo.png`) |

---

## 23. Index of Check notes

| # | Section | Check |
|---|---|---|
| 1 | 1.3 | Server sends `bosses`, `dex`, `counters`, `nextEquipLevel` and `discovered`, but no UI shows them. |
| 2 | 3.3 | On phones (scale about 0.54) tap targets are 21–29 pt and text 5–8 pt, below the 44 pt minimum and readable size. |
| 3 | 3.3 | The side menu (ends at y 658 px) is taller than a 390 pt phone's canvas, so CODES is cut off; lower buttons sit in the thumbstick zone. |
| 4 | 3.3 | The Attack button overlaps Roblox's mobile Jump button in the bottom-right corner. |
| 5 | 3.3 | On PC the top-left HUD and menu collide with the default chat window. |
| 6 | 4 | The Splicer menu dot is only re-checked when a Sync arrives, so it can be up to 30 s late without zone income. |
| 7 | 5.3 | Before the first full state a panel opens empty and untitled; if `GetState` fails 30 times there is no message. |
| 8 | 6.2 | The tank-full error says "buy another tank in your Lab", but the only buy button is in the Mutants panel. |
| 9 | 6.2 | With a Serum, the footer buttons are wider than their frame and overlap the name and buff text. |
| 10 | 7.2 | The Splicer's "New trait chance" counts shared traits twice, so it shows too low a chance (even 0 %). |
| 11 | 7.2 | Splicing an equipped or zone mutant silently removes it from its slot, with no warning. |
| 12 | 8.2 | For up to 30 s after the hourly rotation the Dealer shows old stock, but buying gets the new slot's mutant and price while the toast names the old one. |
| 13 | 8.2 | "Earns X/s" and lab income tags use base income, the HUD uses income × coin multiplier. |
| 14 | 9.2 | On the pity spin the odds grid still shows normal odds although only Epic+ can roll. |
| 15 | 9.2 | Spin and Stats show "R$" prices for products with id 0, while the Store shows "Soon". |
| 16 | 12.2 | The VIP pass promises a "VIP tag" that no code creates. |
| 17 | 15.1 | Elementless enemies give "+1 random Essence" instead of naming the element received. |
| 18 | 15.2 | Toasts and the banner render behind an open panel (ZIndex 1 vs 5), hiding results of panel actions. |
| 19 | 15.2 | One shared banner: "LEVEL N!" is instantly replaced by "QUEST COMPLETE" or a rarity banner. |
| 20 | 16.3 | Lab displays rebuild only on a new mutant id, so a Serum'd zone mutant keeps its old look and income tag. |
| 21 | 18 | No gamepad bindings: no punch, no targeting. |
| 22 | 19 | One `Highlight` per aura mutant; Roblox draws at most 31, so glows vanish in full servers. |
