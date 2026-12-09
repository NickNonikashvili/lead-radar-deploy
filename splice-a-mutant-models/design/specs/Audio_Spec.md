# Splice a Mutant — Audio Specification (planned for v0.4)

Source: the v0.2.0 installer. Written 2026-12-09. Sounds and music are on the roadmap for v0.4.
v0.2 plays no sounds of its own (only Roblox defaults). This file lists every moment in the code that should make a
sound, where to hook it, and what it should sound like. Players are kids aged 8+, mostly on phones.

## How to read this file

- **Trigger** names the code that already fires at that moment (module and function, remote event, toast kind or
  UI handler). The sound should play on the client when that happens.
- **needs hook** means there is no clean client signal today. Section 5 lists the smallest code addition for each.
- **Priority:** `must` = needed for the v0.4 launch. `nice` = add if there is time.
- **Max** = longest length of the sound file.
- **Group:** `SFX` (game world), `UI` (menus, toasts, rewards), `Music` (loops and musical stingers).
- Feel for every sound: bright, bouncy, cartoon, toy-like. Nothing scary, no screams, no harsh buzzers.

---

## 1. Mixing setup (Recommended)

| SoundGroup (under SoundService) | Default volume | Contains |
|---|---|---|
| `Music` | 0.35 | Island loops, boss themes, musical stingers |
| `SFX` | 0.70 | Combat, breakables, coins, world, ambience |
| `UI` | 0.60 | Buttons, panels, toasts, reveals, purchases |

- Add a Settings toggle for Music and SFX (parents and kids both ask for it). Save it per player.
- World sounds are 3D: put the `Sound` on an `Attachment` at the event position (`RollOffMode = InverseTapered`,
  `RollOffMaxDistance` 80 studs; bosses 200). UI and music are 2D (parent to `SoundService` or the player's GUI).
- Ducking: lower `Music` by 6–8 dB under level-up, quest complete, boss and Epic-or-better reveal stingers.
- Voice budget: at most 24 sounds playing at once. Drop the quietest new sound when full.
- `Hit` events reach only the player who caused them (`ctx.hit` uses `FireClient`), so damage and coin sounds are
  only for the player's own actions. Other players' fights are silent unless a server-side 3D sound is added.

## 2. Global throttling rules (Recommended)

| What | Rule |
|---|---|
| Coin ticks (`Hit` kind `coins`) | At most 1 per 80 ms. In a combo raise the pitch 1 semitone per tick, up to +6; reset after 0.6 s without coins. At most 4 voices. |
| Pet hits (`Hit` kind `pet`) | Arrive every 0.5 s per target. At most 1 per 0.25 s, 8 dB quieter than a punch. |
| XP sparkles (`Hit` kind `xp`) | At most 1 per 150 ms. |
| Error sound (toast kind `bad`) | At most 1 per 0.5 s. Rate-limited requests return no error, so they stay silent. |
| Toast sounds | At most 1 per 0.25 s. If a specific sound for the same moment played in the last 0.3 s, skip the toast sound. Priority: legendary/boss > level > quest > drop > good > bad > info. |
| Button clicks | At most 1 per 50 ms. |
| Reveals and stingers | Never two at once: queue them (for example LEVEL UP after QUEST COMPLETE). |
| Collect button | The text updates every frame (`Heartbeat`): never tie a sound to the text, only to the tap result. |
| Random pitch | ±5–10 % on repeated SFX (punch, hits, coins) so they don't sound robotic. |

## 3. Client signals that exist today

| Signal | Where it arrives | Carries |
|---|---|---|
| `Hit` event | `Effects.hit(position, amount, kind)` | kind `pet`, `punch`, `coins`, `xp` |
| `Effect` event | `Effects.effect(name, payload)` | `Punch` (position), `LevelUp` (level), `QuestComplete`, `Unlock` (zone), `Travel` (island) |
| `Toast` event | `UI.toast(message, kind)` | kinds `good`, `bad`, `info`, `level`, `quest`, `drop`, `legendary`, `boss`, `unlock`, `announce` |
| `Request` results | button handlers in `UI` (`act`, `UI.spin`, Splicer `OPEN`, Collect) | `ok`, `err` and the action's data |
| Player attributes | `Island`, `PetTarget`, `Pets`, `DoubleJump` | island id, entity id, equipped pets, double jump on |
| Entity models | `workspace.MutantWorld.Entities` children | attributes `EntityId`, `Kind` (`enemy` / `breakable`), `Element`; model `Name` is the key (`Crystal`, `GooPod`, `AcidToad`, `BigGoo`, …) |
| Humanoid | the local character | `HealthChanged`, `Died`, `StateChanged` |
| ProximityPrompt | client `ProximityPromptService` | `PromptTriggered`, `PromptButtonHoldBegan` |

---

## 4. Sound list

### 4.1 Combat

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| C01 | Punch lands | `Effects.effect("Punch")` ← `Combat.punch` (`ctx.effect`), at `payload.position` | Rubbery cartoon "bonk/pow" | must | 0.3 s | SFX (3D) | Server cooldown 0.35 s is enough. The punch floating number stays silent. |
| C02 | Punch with nothing in reach | `Controls.attackNearest` when `AttackNearest` returns `ok = false` (the client ignores the result today) | Light air swish | nice | 0.25 s | SFX | 1 per 0.35 s. Client must read the result. |
| C03 | Pets hit an enemy | `Effects.hit` kind `pet`, when the `PetTarget` model has `Kind = "enemy"` | Small chomp / scratch | must | 0.2 s | SFX (3D) | 1 per 0.25 s, −8 dB |
| C04 | Enemy defeated | needs hook (`Combat.onDeath`); stand-in: `Effects.hit` kind `xp` | Cartoon "poof" + squeaky "eep" | must | 0.6 s | SFX (3D) | Once per enemy |
| C05 | Boss appears | Toast kind `boss` with a message starting "👑" ← `Combat` `bossLoop` (`ctx.announce`) | Cartoon horn + drum roll, heroic, not scary | must | 2.5 s | Music (stinger) | Once per announce; duck music; then boss music (6.3) |
| C06 | Boss defeated | Toast kind `boss` starting "⚔️" ← `Combat.onDeath` | Victory fanfare | must | 3 s | Music (stinger) | Ends boss music |
| C07 | Boss leaves | Toast kind `info` "… slipped back into the wild…" ← `bossLoop` | Descending slide whistle | nice | 1.5 s | UI | Ends boss music |
| C08 | Player gets hit | Client `Humanoid.HealthChanged` going down ← `Combat` `think` (`humanoid:TakeDamage`) | Soft cartoon "oof" thump | must | 0.3 s | SFX | 1 per 0.4 s; ignore regen ticks |
| C09 | Low health | `HealthChanged` below 25 % of `MaxHealth` | Gentle heartbeat loop | nice | loop | SFX | Stop above 35 % or on death |
| C10 | Player knocked out | `Humanoid.Died` | Cartoon deflate "wah-wah" | must | 1.2 s | SFX | Replaces the Roblox default |
| C11 | Enemy attacks | needs hook (`Combat` `think`, when it deals damage) | Small snap or growl, bigger for bigger enemies | nice | 0.4 s | SFX (3D) | Server-side 3D sound so everyone hears it; at most every 1.4 s per enemy |
| C12 | Enemy spots the player | needs hook (`Combat` `think`, target found) | Little "!" squeak | nice | 0.3 s | SFX (3D) | Once per chase |
| C13 | Double jump | `Controls` `onJumpRequest` (second jump) | Wing flap whoosh | must | 0.4 s | SFX | Once per air time |

### 4.2 Breakables and coins

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| B01 | Hit on a breakable | `Effects.hit` kind `pet` or `punch`, when the `PetTarget` model has `Kind = "breakable"`; pick by model `Name` | `Crystal`, `BigCrystal`: glassy clink. `GooPod`, `GooMound`: squelch. `CoinPile`: coin clatter. `VaultChest`: wood knock | must | 0.25 s | SFX (3D) | 1 per 0.25 s; pitch ±10 % |
| B02 | Breakable breaks | needs hook (`Breakables.onBroken`); stand-in: child removed from `MutantWorld.Entities` with `Kind = "breakable"` | Crystal shatter / goo splat / coin burst / chest pops open; "Big" and chest versions louder and longer | must | 0.7 s | SFX (3D) | At most 3 per 0.2 s |
| B03 | Coins gained | `Effects.hit` kind `coins` ← `Breakables.onBroken`, `Combat.onDeath` | Bright coin "ding" | must | 0.15 s | SFX | Combo pitch rule (section 2) |
| B04 | XP gained | `Effects.hit` kind `xp` ← `Combat.onDeath` | Soft sparkle chime | nice | 0.3 s | SFX | 1 per 150 ms |
| B05 | Tap on a locked zone's breakable | Bad toast `"Unlock Goo Marsh first (2,500 coins)"` ← `Actions.Target` | The `bad` toast sound (4.11) plus a short "locked" clunk | nice | 0.3 s | UI | Error throttle |

### 4.3 Progression

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| P01 | Level up | `Effects.effect("LevelUp")` ← `Progression.addXP` | Rising arpeggio + kids' "yay!" | must | 2.5 s | Music (stinger) | Several levels at once: play once. Duck music. |
| P02 | Equip slot unlocked | Level toast text contains "Equip slot" ← `Progression.addXP` | Unlock chime | nice | 1 s | UI | 0.8 s after P01 |
| P03 | Stat point spent | Stats panel `+1/+5/+10` → `Allocate` ok | Pop; low pitch Power, mid Vitality, high Fortune | must | 0.2 s | UI | Button throttle |
| P04 | Max level reached | `updateHud` shows "MAX LEVEL" for the first time | Big fanfare | nice | 3 s | Music (stinger) | Once ever per save |

### 4.4 Splicer

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| S01 | Parent picked | Splicer grid card tap (local) | Soft "bloop" into a pod | nice | 0.2 s | UI | — |
| S02 | Catalyst or essence switched on | Splicer option toggles (local) | Catalyst: magic shimmer. Essence: Water bloop, Fire whoosh, Acid fizz, Lightning zap | nice | 0.4 s | UI | — |
| S03 | Splice starts | `🧬 START SPLICE` → `StartSplice` ok | Machine whirr + bubbles + DNA "zip" | must | 1.5 s | SFX | — |
| S04 | Traits will be lost | `overflow` toast after `StartSplice` | Friendly warning "boop-boop" | nice | 0.4 s | UI | — |
| S05 | Catalyst refunded | `refunded` toast after `StartSplice` | Coin-back clink | nice | 0.4 s | UI | — |
| S06 | Splice finished (ready) | needs hook (client): a splice's `finish` passes (`spliceSig` flag `W` → `R`, or the Splicer menu dot turning on) | "Ding! Ready!" bell | must | 1 s | UI | Once per splice, panel open or not |
| S07 | Finish now | `Rush` ok, or Instant Splice receipt toast | Fast-forward zip | nice | 0.6 s | UI | — |
| S08 | Claim (OPEN) | `OPEN` → `ClaimSplice` ok | Pod hiss + pop, then the rarity reveal (4.5) | must | 0.8 s | SFX | Reveal follows |
| S09 | Claim bonus | `ClaimSplice` `info.mutated` / `info.upgraded` / `info.newElement` | New trait: "bling". Aura up: rising shimmer. New element: the element sound | nice | 0.8 s each | UI | After the reveal, 0.3 s apart |
| S10 | Craft | `Craft` ok (Catalyst or Rainbow Serum) | Bubbling flask + pop | must | 1 s | UI | — |
| S11 | Dissolve | `Dissolve` / `DissolveBelow` ok | Goo slurp + shard tinkle (bulk: longer tinkle) | must | 0.8 s (bulk 1.2 s) | UI | — |
| S12 | Rainbow Serum used | `UseSerum` ok | Rainbow shimmer + aura whoosh | must | 1.2 s | UI | — |

### 4.5 Rarity reveal by tier

Used by: Splicer `OPEN` (`ClaimSplice`, banner with the rarity), `UI.spin` result (banner "TIER!"),
and (nice) Dealer buys and the boss's Legendary drop.

| ID | Tier | Sound | Priority | Max | Group | Notes |
|---|---|---|---|---|---|---|
| R1 | Common | Soft pop + tiny chime | must | 0.6 s | UI | — |
| R2 | Uncommon | Two-note chime | must | 0.8 s | UI | — |
| R3 | Rare | Three rising bells | must | 1.2 s | UI | — |
| R4 | Epic | Magic swell + sparkle burst | must | 1.8 s | UI | Duck music |
| R5 | Legendary | Brass fanfare + crowd "ooh!" | must | 2.5 s | UI | Duck music |
| R6 | Mythic | Big choir and brass fanfare + firework pops | must | 3.5 s | UI | Duck music |

Rule: one reveal at a time; the next waits. Keep the tiers clearly different so a kid knows the rarity by ear.

### 4.6 Spin (Mutant Wheel)

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| W01 | Spin starts | `UI.spin` begins | Lever pull + clack | must | 0.3 s | UI | — |
| W02 | Wheel ticks | During the wait in `UI.spin` (today at least 1.1 s; the Recommended wheel spins 2–2.5 s) | Wooden ratchet tick | must | 0.05 s each | UI | 10–20 ticks, slowing down; never faster than 1 per 50 ms |
| W03 | Wheel stops | Just before the result is shown | Clunk stop | must | 0.3 s | UI | Then the tier reveal (4.5) |
| W04 | Pity triggered | Toast `"Pity guarantee triggered!"` | "Guaranteed!" bell | nice | 1 s | UI | — |
| W05 | Free spin ready | Spin menu dot turns on (`tick`) | Gift chime | nice | 1 s | UI | Once per change to "ready" |
| W06 | Spin refused | Bad toast (`"Not enough coins (1,100)"`, `"Inventory full (80) — dissolve some mutants"`) | Error sound | must | 0.3 s | UI | Error throttle |

### 4.7 Shop, coins and Robux

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| $01 | Bought with coins | `BuyDealer`, `BuySpecimen`, `BuyTankSlot` ok | Cash register "ka-ching" | must | 0.8 s | UI | — |
| $02 | Collect zone income | Collect button → `Collect` ok | Coin cascade; 3 sizes by amount (under 1K, under 100K, more) | must | 1.5 s | UI | — |
| $03 | Welcome back | Join toast `"While you were away (…) …"` ← `onPlayerAdded` | Warm welcome-back chime | nice | 1.5 s | UI | Once per join |
| $04 | Robux purchase done | Toast `"Thank you! … received."` (`ProcessReceipt`) or `"Thank you! … is active."` (`PromptGamePassPurchaseFinished`) | Celebration jingle + sparkle | must | 2 s | UI | Better: a `Purchase` effect (section 5) |
| $05 | Dealer restock | Dealer timer reaches 0 while the Shop is open | Shop bell | nice | 1 s | UI | Once per hour |
| $06 | Shop tab switch | Shop tabs (local) | Paper tick | nice | 0.1 s | UI | Button throttle |
| $07 | Code redeemed | `RedeemCode` ok | Gift unwrap + chime | must | 1.5 s | UI | — |

### 4.8 Quests

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| Q01 | Quest accepted | Toast kind `quest` `"Quest: …"` ← `Quests.accept` | Paper unroll + stamp | must | 0.8 s | UI | — |
| Q02 | Quest progress | `updateHud` sees `quest.progress` go up | Tiny tick-up | nice | 0.15 s | UI | 1 per 0.3 s |
| Q03 | Quest complete | `Effects.effect("QuestComplete")` ← `Quests.complete` | Short victory jingle | must | 2 s | Music (stinger) | If a level-up comes with it, play P01 after Q03 |
| Q04 | Quest abandoned | `AbandonQuest` ok | Paper crumple | nice | 0.5 s | UI | — |

### 4.9 World and travel

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| T01 | Travel | `Effects.effect("Travel")` ← `MutantServer` `travel` | Warp whoosh | must | 1 s | SFX | Music changes with the island (6.3) |
| T02 | Travel pad hold | `PromptButtonHoldBegan` on a travel pad prompt (hold 0.25 s) | Short charge-up hum | nice | 0.3 s | SFX | — |
| T03 | Prompt used (Open, Quests) | `PromptTriggered` on machine and quest board prompts | Soft pop | nice | 0.2 s | UI | — |
| T04 | Zone unlocked | `Effects.effect("Unlock")` ← `unlockZone` (kiosk or Travel panel) | Force field powers down + chime + "yay" | must | 2 s | SFX | Duck music |
| T05 | Water | Humanoid state `Swimming` starts | Splash | nice | 0.6 s | SFX | 1 per 1 s |

### 4.10 Drops and announcements

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| D01 | Essence drop | Toast kind `drop` `"+1 Fire Essence"` ← `Combat` `dropEssence` | Water bloop, Fire crackle, Acid fizz, Lightning zap; "random" → generic sparkle | must | 0.8 s | SFX | — |
| D02 | Catalyst drop | Toast kind `drop` `"+1 Catalyst from …!"` ← `Combat.onDeath` | Magic jar sparkle | must | 1 s | SFX | — |
| D03 | Own Legendary from a boss | Toast kind `legendary` `"🏆 <you> got a LEGENDARY …"` ← `Combat.onDeath` | Legendary reveal (R5) | must | 2.5 s | UI | Compare the name in the text with the local player's `DisplayName` |
| D04 | Another player's Legendary | Toast kind `legendary` about someone else (splice, spin, dealer, boss) | Short distant fanfare | nice | 1.5 s | UI | 1 per 5 s |

### 4.11 Toast kinds (default sounds)

Played only when no more specific sound from the lists above played in the last 0.3 s.

| Kind | Sound | Priority | Max | Group |
|---|---|---|---|---|
| `good` | Soft positive blip | must | 0.3 s | UI |
| `bad` (all errors) | Gentle low "bonk-boop", never a harsh buzzer | must | 0.3 s | UI (1 per 0.5 s) |
| `info` | Neutral pop | nice | 0.2 s | UI |
| `level` | Silent (P01 covers it) | — | — | — |
| `quest` | Silent (Q01, Q03) | — | — | — |
| `drop` | Silent (D01, D02) | — | — | — |
| `legendary` | D03 or D04 | — | — | — |
| `boss` | C05 or C06 | — | — | — |
| `unlock` | Silent (T04) | — | — | — |
| `announce` | Neutral pop (not used by the code today) | nice | 0.2 s | UI |

### 4.12 General UI

| ID | Moment | Trigger (module · function) | Sound | Priority | Max | Group | Throttle / notes |
|---|---|---|---|---|---|---|---|
| U01 | Button press | Every `button()` and menu tile (`MouseButton1Click`) | Soft rubbery click | must | 0.1 s | UI | 1 per 50 ms |
| U02 | Panel opens | `UI.open` | Pop up | must | 0.25 s | UI | — |
| U03 | Panel closes | `UI.close` | Pop down | must | 0.2 s | UI | — |
| U04 | Card selected | `mutantCard` tap | Soft tap, pitch up with rarity | nice | 0.15 s | UI | — |
| U05 | Confirm needed | Button shows `"Tap again to confirm"` or `"Confirm?"` | Friendly double beep | must | 0.3 s | UI | — |
| U06 | Equip | `Equip` ok | Happy pet chirp | must | 0.4 s | UI | — |
| U07 | Unequip | `Unequip` ok | Whistle down | nice | 0.3 s | UI | — |
| U08 | Send to Zone / Bring Back | `Tank` / `Untank` ok (zone slot, tank slot in code) | Teleport bloop / reverse bloop | nice | 0.4 s | UI | — |
| U09 | Tap on a disabled button | `Locked`, `🔒 Lv. 5`, `Active`, `Owned ✓`, `Bought ✓` (no request sent) | Muted thud | nice | 0.15 s | UI | Button throttle |

### 4.13 Ambience

| ID | Where | Sound | Priority | Max | Group | Notes |
|---|---|---|---|---|---|---|
| A01 | Splice Lab | Soft machine hum, bubbling beakers, distant birds | nice | 60 s loop | SFX | 2D bed, fades with island change |
| A02 | Mutant Simulator | Breeze and crystal chimes; Goo Marsh adds bubbling; Treasure Vault adds faint coin jingles | nice | 60 s loop | SFX | Layer by zone (`Config.Zones` z ranges) |
| A03 | Feral Wilds | Shore: waves and gulls; Jungle: friendly birds and insects; Crater: lava bubbling and a low rumble | nice | 60 s loop | SFX | Layer by area (`Config.Areas`) |
| A04 | Mutant Zone (own lab) | Cute squeaks and little hop sounds from the walking mutants | nice | 0.4 s each | SFX (3D) | Random every 8–15 s per mutant, only within 30 studs |

---

## 5. Hooks to add (needs hook)

| Moment | Today | Smallest addition |
|---|---|---|
| Enemy defeated (C04) | Only `Hit` kind `xp` reaches contributors | `ctx.effect(player, "Kill", { position, key })` in `Combat.onDeath` |
| Breakable breaks (B02) | Only `Hit` kind `coins` | `ctx.effect(player, "Break", { position, key })` in `Breakables.onBroken` |
| Boss appears / defeated (C05, C06) | Recognised by toast text ("👑", "⚔️") | `EffectEvent:FireAllClients("Boss", { key, state = "spawn" / "defeated" / "left" })` in `bossLoop` and `Combat.onDeath` |
| Enemy attacks / spots player (C11, C12) | Server only | A `Sound` in each enemy model, played by the server in `think` |
| Splice ready (S06) | Client knows `finish` times | Compare `sp.finish` with `serverNow()` in the UI `tick` and remember which splices already rang |
| Robux purchase ($04) | Toast text only | `ctx.effect(player, "Purchase", { key })` next to the "Thank you!" toasts |
| Punch miss (C02) | `Controls.attackNearest` ignores the result | Read `result.ok` in `Controls.attackNearest` |
| Player hurt (C08) | — | Client only: `Humanoid.HealthChanged` (no server change) |

---

## 6. Music

### 6.1 Island tracks

| ID | Where | Title idea | Mood and instruments | Tempo | Length |
|---|---|---|---|---|---|
| M1 | Splice Lab (`Island = "Lab"`) | "Bubbly Lab" | Playful, curious, cosy. Marimba, pizzicato strings, bubbly synth blips, light shaker. Home base: calm enough to idle for hours. | 100–108 BPM, major | 90–120 s seamless loop |
| M2 | Mutant Simulator (`"Sim"`) | "Crystal Rush" | Upbeat, sparkly, "let's farm" energy. Glockenspiel, plucked synths, light drums. Stems per zone: Crystal Field (chimes), Goo Marsh (squishy bass and bubbles), Treasure Vault (brass stabs and coin shimmer). | 118–124 BPM, major | 90–120 s loop + 3 stems |
| M3 | Feral Wilds (`"Wilds"`) | "Wild Romp" | Adventurous, bouncy and heroic, never scary. Toy drums, ukulele, whistles, hand claps. Intensity layers: Shore light, Jungle adds percussion, Crater adds low brass and a rumble. | 120–128 BPM | 90–120 s loop + 3 layers |
| M4 | Boss: Big Goo (Lv 12, Shore) | "Big Goo Wobble" | Goofy-epic. Tuba, wobbly synth bass, big cartoon drums. | about 130 BPM | 60 s loop |
| M5 | Boss: The Abomination (Lv 40, Crater) | "The Abomination" | Bigger and dramatic but cartoony. Choir "ooh", brass, timpani, a silly motif hidden in it. | about 135 BPM | 60–90 s loop |
| M6 | Spin panel open (optional) | "Lucky Wheel" | Light, cheeky, game-show feel | about 110 BPM | 30–45 s loop |
| M7 | Loading / first join (optional) | "Splice a Mutant Theme" | The main theme, built from M1's melody | — | 30–60 s |

### 6.2 Musical stingers

| Stinger | Used by | Max |
|---|---|---|
| Level up | P01 | 2.5 s |
| Quest complete | Q03 | 2 s |
| Zone unlocked | T04 | 2 s |
| Boss appears | C05 | 2.5 s |
| Boss defeated | C06 | 3 s |
| Rarity reveals Common to Mythic | R1–R6 | 0.6–3.5 s |
| Max level | P04 | 3 s |

Write the stingers in the key of the island loops (or key-neutral) so they sit well over a ducked loop.

### 6.3 Rules

| Rule | Recommended |
|---|---|
| Which track | From the player attribute `Island` (`Lab`, `Sim`, `Wilds`). The server updates it once a second and on travel. |
| Switch | Crossfade 1.5 s. A `Travel` effect starts the crossfade right away. |
| Layers and stems | Check the player's position against `Config.Zones` (z ranges) on the Sim and `Config.Areas` on the Wilds once a second; fade stems in or out over 1 s. |
| Boss music | When `state.bosses[key]` is true (full state, at least every 30 s, or the Boss effect from section 5) and the player is on the Wilds within about 120 studs of the boss's area (Shore for Big Goo, Crater for The Abomination): crossfade to M4 or M5. Return after C06 or C07. |
| Ducking | −6 to −8 dB under stingers and Epic+ reveals; optional −3 dB while a panel is open. |
| Death and respawn | Keep the music playing; respawn puts the player in the Lab, so M1 follows. |
| Silence | Never fully silent: if a track fails to load, keep the ambience bed. |

---

## 7. Delivery

| Item | Spec |
|---|---|
| Files | `.ogg` or `.mp3`, 44.1 kHz. Music stereo. 3D SFX mono. UI may be stereo. |
| Loudness | Music about −18 LUFS integrated. SFX and UI peaks at most −1 dBTP. Trim silence at both ends. |
| Loops | Seamless loop points; no fade at the ends of loop files. |
| Naming | `SFX_Combat_Punch_01`, `SFX_Break_Crystal_01`, `UI_Button_Click_01`, `UI_Reveal_Legendary`, `STG_LevelUp`, `MUS_Lab_Loop`, `MUS_Sim_Stem_Goo` |
| Variations | 3 variations for punch, pet hit, breakable hit and coin tick |
| Rights | Original or licensed for use on Roblox. Upload under the account or group that owns the experience so it can play. |
| Kid-safe | No screams, no horror stingers, no realistic violence sounds, no harsh alarm buzzers, nothing louder than the reveal fanfares. |
