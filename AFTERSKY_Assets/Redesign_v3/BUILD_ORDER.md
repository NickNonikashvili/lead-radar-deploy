# AFTERSKY v3 build order

Build in this order: each milestone is playable and testable before the next. Check every acceptance box before
moving on. Section numbers refer to `AFTERSKY_v3_Design.md`.

## M0. Project setup
- Universe with places: **Main** (the world), **Colosseum**, and later reserved places for the **Endless Descent** and
  **God Tier raids**.
- ReplicatedStorage: `Shared/` (Progression, Theme, Races, RegionPalettes, ConstellationCatalog + `Constellations/`
  folder), `Remotes/`, `ClientEvents/`, `RaceParts/`. ServerScriptService: `Services/` (the Server modules) plus one
  bootstrap Script that requires and `Init`s them. ServerStorage: `MissionPockets/`.
- A profile store with session locking (ProfileService or similar), shared across places. Workspace: StreamingEnabled.
- [ ] All Luau modules load without errors; the profile saves and loads across a teleport to the Colosseum place.

## M1. Core feel and bug fixes (sections 6.3, 7.1, 7.5; `BUG_FIXES.md`)
- `InputController` for PC, gamepad and mobile; the held-slot model (1 weapon, 2 constellation, 3-4 items).
- Install the animation pack and start `AnimationReplication` and `PowerVFX` (`BUILD_POWER_ANIMATIONS.md`, step 1).
- M1 strings, dash with i-frames, block and parry, hit-stop, screen shake, damage numbers, Breakaway.
- Server hit detection with lag compensation. A parkour rework (shapecasts, `Climbable` tags).
- Monster leash, dormancy and streaming; network ownership.
- [ ] Every key in the controls table does something; the tester's list is closed; 60 fps on a mid-range phone in
  Old Babel; no flings from dashing into props, trees or stairs.

## M2. Progression and monsters (section 9)
- Wire `Progression.lua` into damage and XP; monster ranks; "TOO STRONG" feedback; the 10% damage-share XP rule.
- [ ] A level 20 player beats a level 23 monster only with dodging, can't beat a level 28, and does almost nothing
  to a level 500. Killing a monster 25+ levels up awards at least 1 level per 5 levels of gap.

## M3. The constellation system (section 3)
- `ConstellationService` (Star Pouch, Vault, bonding, loss warning, auto-bond, mastery unlocks).
- Implement **6 kits end to end** from the catalog: Musashi and Tesla (Historical), The Snow Queen and The Big Bad
  Wolf (Fable), The Thunder Sovereign and The Broken Moon (God Tier). Use the existing animations and models.
- Build `PowerCombat` (input, tap/hold, hits from marker times, knock, CC, movement, M1 strings, Awakenings) as in
  `BUILD_POWER_ANIMATIONS.md`, steps 2-5. Each of the 6 kits must match its pages in `AFTERSKY_Power_Animations.pdf`.
- Robux developer products for permanent stars (test in Studio with test purchases).
- [ ] Every move of the 6 kits passes the checklist in `BUILD_POWER_ANIMATIONS.md`, step 7 (clip, effects, set-piece,
  hit shape, knock, movement, tap and hold) against the design file and the kit's showcase reel.
- [ ] Bonding a physical star while holding another physical star loses the old one (after a confirmation);
  permanent stars swap freely; mastery is kept after a loss; X/C/V/F unlock at 25/75/150/300 mastery.

## M4. The Star Seer and missions (section 4)
- `StarSeerService` with the odds UI and pity; `MissionDirector` with vicinity, clues, anchors and pockets.
- Templates T1 to T7 (T8 raids in M10). Place anchors for the 24 missions of the 6 kits from M3.
- [ ] Buy a rumor, see the odds first, follow the circle, unlock clues 2 and 3, finish all 4 variants of each of
  the 6 stars and receive the physical star. Failing keeps the rumor and applies the retry cooldown.

## M5. Races, classes, stats, Will and factions (sections 5, 6, 7.3, 7.4)
- `RaceService` with avatar parts and the reroll odds screen; race skills on T; Race Trials I and II.
- The class arts remap (Z X C V when the weapon is held), class evolution, the 5 stats.
- The Iron Will and Foresight trainers; PvP zones; Lamplighters vs Rust Choir; bounty board; death drops.
- [ ] A new player gets a race with the published odds; each race's V1 passive and T skill work; Element users
  ignore M1s until the attacker uses Iron Will.

## M6. The UI overhaul and the map (sections 11, 12)
- Build every screen from `UI_Mockups/png` with `Theme.lua`: HUD, Bag (rarity cards), Constellations, Star Seer,
  Character, Map.
- The hotbar is `Luau/Client/Hotbar.lua` (drop-in, spec `09_hotbar.png`): feed it from the held slot, the bonded star's
  moves and mastery, and the server's cooldowns; send its taps through the same `Move` remote as InputController.
- The mission tracker is `Luau/Client/MissionTracker.lua` (spec `10_tracker.png`): feed it the tracked rumor from
  `RumorsChanged`, call `Combat()` on every hit dealt or taken, and save its `Toggled` choice with the player's settings.
- Render rarity cards for all remaining items with the icon scripts. The map from tiles + `map_labels.json`, with
  fog, rumor circles and campfire fast travel.
- [ ] The hotbar is about 90 px tall at 1080p and splits for thumbs on a phone; cooldowns and holds show on the right slot.
- [ ] The mission tracker folds and opens from its header, remembers the choice after a rejoin, folds in a fight and
  comes back 6 s after it.
- [ ] Every screen matches its mockup on PC and phone; the Bag opens in under 100 ms with 60 items.

## M7. The Forge (section 10)
- `ForgeStationService` plus the client minigame; anvils in Kindle, the Glasslands, the Frostbound Reach and the
  Celestial Forge; `ForgeRecipes`.
- [ ] Choose, heat, hammer, quench and result all work; 5 stars gives a Masterwork; edited client timestamps can't
  force a perfect score.

## M8. The Colosseum place (section 8)
- Teleport gate in Kindle; arena and stands; `ColosseumService`; duel arena logic with Even Ground scaling; Glory.
- [ ] Two players duel while three spectators bet; payouts match the pools minus 5%; duelists can only back
  themselves; refunds when one side has no bets.

## M9. The art pass: ash and color (section 2)
- `RegionLighting`, terrain and water recolors, skyboxes per region, foliage, banners and particles; the Ash Zone
  stays grey.
- [ ] Walking from Kindle into Old Babel, the Rootwild and the Coast matches the concept art in `Art/Regions`.

## M10. Content at scale
- The remaining 50 kits and 200 missions from the catalog; T8 raids; the Endless Descent place; more items through
  the Forge.
- [ ] All 56 stars are obtainable through all 4 of their variants.
- [ ] All 57 kits (the ??? included) pass the `BUILD_POWER_ANIMATIONS.md` step 7 checklist.
- The ??? (Outer God, spec 3.3): `OuterGodService` (cross-server claim, Nameless, 7-day fall, Throne Duel), the truck
  horn, the Firmament Observatory place with The Last Night and its new ending, the Signal Flare consumable.
- [ ] Emperor's Night blinds every enemy within 100 studs for 6 s (HUD hidden, sound kept) and its holder sees
  through it; a Signal Flare cuts a 12-stud hole of sight. Cooldown 90 s.
- [ ] Two test servers can't both claim the ??? (UpdateAsync race); other players see ??? for the holder's name,
  level, star and stats; the Star Seer never rolls it.

## M11. Polish and live operations
- Anti-cheat (speed, teleport and damage sanity checks), analytics events (rumor buys, mission funnels, deaths by
  cause), balance passes on kits and the Seer odds, monetization setup, the Experience Guidelines questionnaire.
- [ ] A balance report per grade; every paid random item shows odds; no Robux-bought currency can be wagered.
