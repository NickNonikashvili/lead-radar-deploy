# Grow a Mutant · Update 3 · for the game's code session

You are the AI that writes the game's code. This pack holds the art, the animations, the numbers and the screen
designs for the owner's **Update 3** spec (`0_Spec/GrowAMutant_Update3_Spec.md`). Read the spec, then this file.

**How to work.** Do **Phase 0** first and write `DISCOVERY3.md` (section 2). Then build the items in the spec's order
(spec section 12). Every item has a feature flag (`Config.Update3.Features`). At the end write `UPDATE3_REPORT.md`:
for each item 1-14: done or not, files, how to test.

**Main focus: design and animation quality (spec item 11).** Check every visual task in Studio with a screenshot or a
clip before you call it done. No grey boxes, no T-poses, no feet sliding.

---

## 0. What is in this pack

| Folder | What | Used by items |
|---|---|---|
| `0_Spec/` | The owner's Update 3 spec | all |
| `1_Config/ReplicatedStorage/Config/Update3/` | 10 config ModuleScripts + `init.lua` (numbers; `Balance.lua` also has pure formulas) | all |
| `1_Config/update3.json` | The same data as JSON (for reading, not for the game) | - |
| `2_Mutant_Animations/` | Animation sets for all 64 bodies (rbxmx + data modules), attachment points, previews, `ANIMATIONS.md` | 2, 3, 4, 11 |
| `3_Mutant_Models_LOD0/` | Polished LOD0 mutant kits (same rig as the walk kits), gradient palette, before/after, `LOD0_MODELS.md` | 1 |
| `4_VFX/` | Effect textures, flipbooks, telegraph decals, hazard pools, projectiles, weak points, essence orbs, ability icons, `VFX.md` + `vfx_data.json` | 3, 4, 5, 7, 8, 10, 11 |
| `5_Weapons_and_Props/` | 25 swords, 15 pistols, icons, weapon VFX, Sword and Pistol Stands, Essence Shop machine, Arena Gate, `README.md` | 6, 7, 8 |
| `6_Player_Animations/` | R15 player animations: sword, pistol, all 20 abilities (`PlayerAnims.rbxmx`, `PlayerAnimData.lua`), previews | 6, 7, 10 |
| `7_UI/` | 20 screen mockups at phone size (844 x 390) + their HTML | all |
| `8_Balance/` | `BALANCE.md` (all tables and checks), `balance_u3.py`, charts | 9 |
| `tools/` | The scripts that made the numbers and the mockups (`data_u3.py` is the single source of numbers) | - |
| `9_Earlier_Packs/` | The packs this update builds on (see below) | - |

**Spec item → where it is in this guide and the pack:**

| Item | Guide | Config | Art and mockups |
|---|---|---|---|
| 1 Garden wander, better mutants | 4.1, 4.2 | `MutantMovement.Wander` | `3_Mutant_Models_LOD0/`, `7_UI/19` |
| 2 Pet animations and follow | 4.3, 5 | `MutantMovement.PetFollow` | `2_Mutant_Animations/`, `7_UI/20` |
| 3 Animation sets, fight feel | 5, 7.2, 7.3 | `AttackTypes.Feel` | `2_Mutant_Animations/`, `4_VFX/` |
| 4 Attack types | 7.1 | `AttackTypes.Types`, `MutantBodies` | `2_Mutant_Animations/`, `4_VFX/icons/attacks` |
| 5 Bosses | 9 | `Bosses` | `4_VFX/telegraphs`, `4_VFX/hazards`, `4_VFX/fbx/VFX_Boss`, `7_UI/11-12` |
| 6 Swords and pistols | 6 | `Weapons` | `5_Weapons_and_Props/`, `6_Player_Animations/`, `7_UI/01-07` |
| 7 Essence Shop | 8.1, 8.4 | `Essences.Shop`, `Essences.Mastery` | `Machine_EssenceShop`, `7_UI/08-10` |
| 8 Monster Arena | 10 | `MonsterArena` | `Arena_Gate`, `7_UI/13-15` |
| 9 Balance | 6.4, 8.5, 12 | `Balance` | `8_Balance/` |
| 10 Essence abilities | 8.2, 8.3 | `Essences.Abilities` | `6_Player_Animations/`, `4_VFX/` (`VFX.md`, icons) |
| 11 Design and animation quality | 5, 7, 14 | `AttackTypes.Feel` | all art folders |
| 12 Upgrader reel | 11.1, 11.2 | `Spins.Reel`, `Spins.Upgrader` | `7_UI/16` |
| 13 Free Quick Skips | 11.3 | `Spins.FreeSkips` | `7_UI/17` |
| 14 Splicer reel | 11.4 | `Spins.Splicer` | `7_UI/18` |

`7_UI/NN` means screen `NN_*.png` in `7_UI/`.

**What this pack expects from earlier packs** (all in `9_Earlier_Packs/`, install those first if the game does not
have them yet):

| Needed | From | Why |
|---|---|---|
| Rigged mutant kits `Kit_<Body>.fbx`, `RigSetup.lua`, walk data | `Walk_Animations/` | The new animations play on these rigs (same bones). LOD0 kits in `3_Mutant_Models_LOD0` replace the kits' look, not the rig. |
| Island data, Frozen/Abyss Wild, bosses, Upgrader, LOD, Performance rules | `Update_v0.6/` | Monster HP curve, boss list, LOD rules (full animation and VFX only at LOD0) |
| Luck, rarity, species, levels | `Big_Update_v0.5/` | Mutant damage stat `10 * X^0.36`, levels |
| World layout, gardens, boss arenas | `World_Redesign/` | Garden areas for the wander system, boss arena spots |

---

## 1. Setup

1. Put the folder `1_Config/ReplicatedStorage/Config/Update3` into `ReplicatedStorage.Config` as a ModuleScript named
   `Update3` (the file `init.lua` is its source; the other files are its children). Code reads
   `Config.Update3.Weapons.Stands`, `Config.Update3.Balance.WeaponHit(...)` and so on.
2. Every item has a flag in `Config.Update3.Features` (`U3_Weapons`, `U3_Essences`, ...). Off = the game behaves
   as before.
3. Numbers live only in config. If you need a new number, add it to the config, not to code. The owner's numbers
   (weapon names, powers, odds, cooldowns, mastery steps) are kept exactly.
4. Server decides everything that matters: damage, rolls, currencies, cooldowns, mastery, rewards. The client
   animates and shows.

---

## 2. Phase 0: discovery (write `DISCOVERY3.md`)

Answer these from the live code before you build. Where the answer changes a number in this pack, change the config
and say so in `DISCOVERY3.md`.

| # | Find out | Why it matters here |
|---|---|---|
| 1 | How mutant models are built and spawned (gardens, pets, Feral Wild); Motor6D rig or not; which kit files are used | The animations need the `Walk_Animations` rig (RigSetup). If the game still uses unrigged models, rig them first. |
| 2 | The existing animation system (Animator, AnimationController, uploaded ids, `MutantWalkData`) | Decide: data player (no uploads) or uploaded animations (section 5.3) |
| 3 | The pet follow code | Item 2 replaces its movement and animation part |
| 4 | Feral Wild combat loop: how pets pick targets, attack timing, damage formula, monster HP, enemy and boss AI | Items 3, 4, 5. Check that monster HP matches `Balance.MonsterHp` (v0.6 curve). |
| 5 | The player's "attack" button: damage, rate, what it hits on main islands (crystals) and in the Wilds | Item 6. Set `Balance.MainIslandSwordMult` (section 6.6). |
| 6 | Does the player have HP in the Wilds and arenas? | Boss attacks and arena enemies hit players for a % of max HP (section 7, 10). |
| 7 | Portal code and portal UI | Item 6 loadout |
| 8 | **Mutant Arena** and **Monster Arena**: where, how a fight works today, rewards | Items 7, 8. Not in our earlier packs: we only know their names. |
| 9 | Currencies: Biomass (cash) and **DNA Shards** (dissolving mutants, `floor(power ^ 0.6)` in v0.3) | Essence spin cost (item 7), duplicate weapons at Lv 5 |
| 10 | Stats UI | New Sword, Pistol, Essence rows |
| 11 | **Upgrader** and **Splicer**: code, odds tables, the Splicer side panel | Items 12-14. See the conflict note below. |
| 12 | Egg stand purchase flow (prompt, roll, reveal, Inventory) | Weapon stands reuse it |
| 13 | How many main islands the game has (our data: 12, Crystal Field ... Black Hole) | Sword Stand 5 is "island 13"; with 12 islands it goes on the last island (Black Hole) |
| 14 | Safe zones (where combat and abilities are off) | Essences not usable in safe zones |

**Known conflicts with Update 2 (v0.6) to settle in Phase 0:**

- **Upgrader.** Our Update 2 pack designed a star Upgrader (0-10 stars, +10% each) that replaced the Splicer. The
  owner's Update 3 describes the live Upgrader as giving **Common / Uncommon / Epic / Legendary** results, and a live
  **Splicer** with odds on a side panel. So the live game differs from our Update 2 design. Build items 12-14 on
  **the live machines**: the reel reads the live odds table, whatever it is. Our numbers in `Spins.Upgrader.Example`
  are only an example.
- **Essences.** Update 2 used Essence *items* (Fire, Water, Acid, Lightning) as Upgrader ingredients. Update 3's
  Essence *powers* are a different thing. Keep both if both exist: in player text call the new ones "Essence power"
  only where the two could be confused (Inventory), otherwise "Essence".
- **Boss HP.** Update 3 lowers boss HP (`Balance.BossHpX`: 20 / 16 / 14 instead of 30) because players now add
  weapon and essence damage and must dodge telegraphs. See `8_Balance/BALANCE.md`.

---

## 3. Data changes (spec 11), save version +1

Exactly the spec's migration, plus one extra field (keeps mastery per essence type, see 8.2):

```lua
profile.weapons = profile.weapons or { swords = {}, pistols = {}, equippedSword = nil, equippedPistol = nil, freeStarterClaimed = false }
profile.essence = profile.essence or { type = nil, mastery = 0 }
profile.essence.masteryByType = profile.essence.masteryByType or {}   -- extra: { Fire = 37, Water = 12 }
profile.upgrader.freeSkips = profile.upgrader.freeSkips or 3
profile.upgrader.freeSkipsResetAt = profile.upgrader.freeSkipsResetAt or 0
profile.monsterArena = profile.monsterArena or { bestWave = 0 }
-- mutant instance: bodyType / attackType come from Config.Update3.MutantBodies, never from the save
```

`weapons.swords` / `weapons.pistols`: map of weapon id to level, e.g. `{ Sword_RustyBlade = 3, Sword_IronSword = 1 }`.
Idempotent: running the migration twice changes nothing.

---

## 4. Items 1 and 2: garden mutants and pets

### 4.1 Garden wander (item 1) · `Config.Update3.MutantMovement.Wander` · mockup `7_UI/19_Garden_Wander.png`

- **Spread from the start.** Spawn positions: Poisson-disc over the whole garden area (`MinSpacing` 6 studs, 30
  attempts per point). The garden area comes from `World_Redesign/4_Placement/zones.json` (gardens) or the live
  garden part. Keep `EdgeMargin` 2 studs from walls; never on parts tagged `Path`, `Structure`, `Pedestal`, `Wall`.
- **Loop per mutant:** pick a point 6-18 studs away (valid as above) → walk there with `Walk` (speed-matched, 5.3) →
  idle 2-6 s (`Idle`; 35% chance of `Fidget`, 8% `Happy`; turn the head/body to a player within 14 studs) → repeat.
- **No clumps:** each step, steer away from any mutant closer than 4 studs (`SeparationStrength` 6).
- **Client only**, 15 Hz movement update; the server only stores which mutants are in the garden (as Update 2).
  Beyond LOD0 distance: move but do not animate (Update 2 LOD rules).

### 4.2 Better-looking mutants (item 1) · `3_Mutant_Models_LOD0/`

Close-view (LOD0) versions of all 64 kits: same part names, same joints, same vertex counts as the walk kits, so
`ImportFixup.lua`, `RigSetup.lua` and every animation work unchanged (62 of 64 are identical in structure; Qilin and
Raptor differ only in one mutation overlay's scatter). What is better:

- **Baked shading** on all 64: darker creases and undersides, lighter tops, in one shared gradient texture
  (`Palette_Gradient.png`, plus 12 aura versions). Roblox gives meshes no such shading, so this is what gives the
  bodies shape up close (see `Before_After_Sheet.png` and `closeups/`).
- Colour variation on big areas, a lit-side lift on very dark skins, brighter teeth, a sheen on dark claws.
- **Thicker limbs** on 12 thin bodies (Wolf, Panther, Shark, Raptor, Beetle, Spider, Ant, Demon, Rat, Unicorn, Qilin,
  Mantis); Wolf and Panther also have slightly bigger heads.

How to swap them in (upload the palette, set `PALETTE_TEXTURE` in ImportFixup, run RigSetup, rename to
`Kit_<Body>`), auras and shadows: `3_Mutant_Models_LOD0/LOD0_MODELS.md`. Use them for LOD0 only (within 120 studs);
LOD1 and LOD2 from Update 2 stay. **Shadows:** `CastShadow` only on LOD0 paint parts of 0.5 studs or more (1-22 per
body), never on neon, glass, auras, mutations or LOD1/2.

**Honest limits:** this is a shading and proportion pass, not a new sculpt: 52 bodies keep their shapes. The spec's
8-12 parts per mutant is met by 12 bodies (base body: 5-52 parts, median 18). In Phase 0, import one kit (Mammoth) and
check it in Studio before swapping all 64; if part count costs too much frame time, merging neon pieces per bone is the
next step (test it first).

### 4.3 Pets (item 2) · `Config.Update3.MutantMovement.PetFollow` · mockup `7_UI/20_Pet_Follow.png`

- **Slots** 4-6 studs from the player by pet count (angles from the player's back: 1 pet 180°; 2: 140°, 220°;
  3: 180°, 125°, 235°; 4: 150°, 210°, 105°, 255°).
- **Moving:** critically damped spring to the slot (4 Hz); top speed 1.25x the player's; turn at most 540°/s.
  Walk/Run blend by speed (5.3). Teleport to the slot when more than 60 studs away.
- **Stopped:** settle into the slot, face the player's direction after 1.5 s, `Idle` with a small bob.
- **Jump:** when the player jumps and the pet is within 8 studs, the pet plays `Jump` 0.15 s later, `Fall` while in
  the air, `Land` on touch-down.
- **Happy:** on equip, on the player's level-up, and 20% every 6 s while idle.

---

## 5. Items 3 and 11: animations for all 64 mutants · `2_Mutant_Animations/`

### 5.1 Body types

Every body has a body type and an attack type in `Config.Update3.MutantBodies` (never saved):

| Body type | Bodies |
|---|---|
| Quadruped | Blob, Gecko, Porcupine, Frog, Wolf, Panther, Mammoth, Axolotl, Basilisk, Griffin, Hydra, Kitsune, Manticore, Dragon, Unicorn, Cerberus, Prismstag, Shardback, Qilin, Quasar, Chronowyrm, Glitch |
| Biped | Rat, Mole, Shark, Raptor, Demon, Yeti, Minotaur, Golem, Moonbear, Sentinel, Worldroot |
| MultiLeg | Ant, Beetle, Scorpion, Crab, Spider, Mantis, Sunscarab, Orbweaver |
| Snake | Slug, Cobra, Worm, Skyserpent, Leviathan, Ouroboros |
| Flyer | Hornet, Owl, Bat, Angel, Phoenix, Thunderbird, Wyvern, Glasswing, Moonmoth |
| Swimmer (spec: Floater/Swimmer) | Piranha, Jellyfish, Kraken, Reaper, Haloray, Starwhale, Singularity, Null |

### 5.2 The animation set

Every body has: `Idle` (loop), `Fidget`, `Walk` (loop), `Run` (loop), `Jump`, `Fall` (loop), `Land`, `Happy`, `Hit`,
`Death`, `Dodge`, and its attack set (`Attack1`, `Attack2`; the Sword type also `Attack3`, `AttackHeavy`). Flyers and
Swimmers also have `Hover` and `Fly` (loops). Markers: `Hit` (damage frame), `Release` (projectile leaves), `Step`
(footfall), `Land`. Full list, lengths and markers: `2_Mutant_Animations/ANIMATIONS.md`.

### 5.3 Playing them

Two ways, both supplied:

- **Data player (recommended, no uploads):** `2_Mutant_Animations/data/` has one ModuleScript per body with the keys
  of every animation, plus `MutantAnimIndex.lua`. A client script samples the keys and sets `Motor6D.Transform` on
  `RenderStepped`, for LOD0 models only. ~900 animations need no uploading this way. Algorithm in `ANIMATIONS.md`.
- **Uploaded animations:** `rbxmx/MutantAnims_<Body>.rbxmx` holds the same animations as KeyframeSequences. Upload
  and put the ids in a table if you prefer `Animator:LoadAnimation`.

Rules for both (spec item 3):

- **Blend 0.15 s** between states (`AttackTypes.Feel.BlendSeconds`). Never snap.
- **No T-pose, ever:** start `Idle` the frame the model appears; preload before showing.
- **No sliding:** Walk below the run threshold, Run above (`PetFollow.RunAboveSpeedRatio` 1.35 x the walk speed);
  playback rate = ground speed / the animation's natural speed (from `MutantAnimIndex`), clamped 0.6-1.6.
- **Flyers and Swimmers** use `Hover` (slow) and `Fly` (moving) **in combat** only. In the garden and as pets they use `Idle`, `Walk` and `Run` like everyone else (Swimmers already float in those). Animations are **in place**: the root never moves, the game moves the model. Legged flyers lift themselves by `hoverHeight` inside the animation, so keep their root on the ground.
- **Reduced Motion:** never play `Fidget` or `Happy`; halve the bob (positions x0.5) in `Idle`, `Walk`, `Run`, `Hover` and `Fly`. Keep the rest: they are short and show game state.
- **Special bodies** (read `ANIMATIONS.md`, table "Every body"): Ouroboros needs a 0.3 s fade into and out of `Walk`, `Run` and `Attack1`; Glitch uses Constant easing; Sentinel holds `Prop_Sentinel_Blade` (weld in the doc); Reaper swings its own scythe.
- **LOD:** full animation at LOD0 only (Update 2). LOD1: `Walk`/`Idle` at 15 Hz. LOD2: none.

---

## 6. Item 6: swords and pistols · `Config.Update3.Weapons` · `5_Weapons_and_Props/`

### 6.1 Where they work

- **Main islands: swords only.** The sword replaces the old attack button there (it breaks crystals).
- **Wild islands (Feral, Frozen, Abyss): sword and pistol.** Swap with Q (PC), Y (gamepad) or the small buttons by
  the attack button (phone).
- **Portal:** when the player goes through a Wild portal, their chosen sword and pistol are equipped automatically.
  The portal screen gets a loadout strip to switch them (`7_UI/05_Portal_Loadout.png`). Leaving the Wilds restores
  the main-island loadout.

### 6.2 Stands (same flow as egg stands)

| Stand | Where | Level | Price per roll | Weapons (Power) |
|---|---|---|---|---|
| SwordStand1 | Crystal Field (island 1) | 1 | 3K (first Rusty Blade free) | Rusty Blade 10, Bone Knife 13, Slime Saber 17, Toxic Katana 22, Mutant Cleaver 30 |
| SwordStand2 | Frozen Mine (island 4) | 13 | 3.5M | Iron Sword 30, Spore Blade 38, Crystal Edge 48, Venom Fang 62, Gene Splitter 85 |
| SwordStand3 | Thunder Peak (island 7) | 30 | 71M | Magma Brand 85, Obsidian Edge 105, Frost Rapier 130, Plasma Saber 165, DNA Helix Blade 220 |
| SwordStand4 | Coral Kingdom (island 10) | 60 | 9.4B | Storm Blade 220, Void Cutter 270, Neon Katana 330, Dragonbone 410, Celestial Sword 550 |
| SwordStand5 | Black Hole (island "13": the last island) | 95 | 560B | Cosmic Edge 550, Nebula Saber 680, Star Splitter 840, Black Hole Blade 1050, Omega Mutant Blade 1400 |
| PistolStand1 | Feral Wilds, Shore | 5 | 100K | Slime Pistol 40, Spore Shooter 50, Acid Blaster 64, Toxin Revolver 82, Gene Gun 110 |
| PistolStand2 | Frozen Wild, Frost Shore | 55 | 5B | Frost Pistol 110, Icicle Launcher 138, Blizzard Blaster 175, Cryo Revolver 225, Absolute Zero 300 |
| PistolStand3 | Abyss Wild, Kelp Forest | 110 | 3.8T | Bubble Gun 300, Coral Shooter 375, Tide Blaster 470, Abyss Revolver 600, Leviathan Cannon 800 |

The prices above are the config values (`Weapons.Stands[i].Price`, 20 minutes of a typical player's income at that
level; "tune" per the spec).

- **Odds at every stand:** Common 60%, Uncommon 28%, Rare 9%, Epic 2.7%, Legendary 0.3%. Show them on the stand
  **before** paying (mockup `01_Sword_Stand.png`).
- **Roll:** server takes the price, rolls, saves; client plays the reel (`02_Weapon_Roll.png`, same reel as 11.1).
- **Duplicates:** +1 weapon level, max 5, +8% damage per level above 1. A duplicate at Lv 5 gives DNA Shards
  (`DuplicateAtMaxShards` 2 / 5 / 15 / 50 / 200 by rarity, times the stand number) (`03_Weapon_Duplicate.png`).
- **Free starter:** SwordStand1 shows "Claim free Rusty Blade" until `weapons.freeStarterClaimed` is true.
- Stand models (`5_Weapons_and_Props/fbx/WeaponProps/`): `Stand_Sword_Island1/4/7/10/12` (accent colour per island) and `Stand_Pistol_Feral/Frozen/Abyss`. Put a copy of each weapon model on `_Slot1`..`_Slot5` (Common on the left; swords grip down, blade up, scale 1.2; pistols centred, pointing right, scale 1.5). `_Button` is the ProximityPrompt spot, `_Sign` the name board, `_Beam1..5` light the slots in the rarity colours. Model ids per stand: `Weapons.Stands[i].Model`; weapon colours (trail, muzzle flash, tracer, hit spark) are in each weapon's config row. Weapon models: grip at the origin, blade or barrel toward -Z, markers `_Att_Grip`, `_Att_BladeBase`, `_Att_BladeTip`, `_Att_Muzzle` become Attachments. Details: `5_Weapons_and_Props/README.md`.

### 6.3 Using them

- **Sword:** tap = 3-hit combo (hits x1, x1, x1.5; the third is a 200° wide arc); combo resets after 0.8 s without a
  tap. Hold 0.6 s = heavy (x2.5, 9-stud circle, up to 6 targets). Up to 3 targets per normal swing. Player
  animations `P_Sword_*` (`6_Player_Animations`); trail colours per weapon in `5_Weapons_and_Props/weapons_art.json`.
- **Pistol:** 3 shots a second, 12-shot magazine, 1.2 s reload (auto when empty, or R / reload button), 70-stud
  range, projectile speed 260. Aim assist: mouse 4°, gamepad 10°, touch 14° with lock-on to the nearest enemy in
  front within 60 studs (`07_Wilds_HUD_Pistol.png`). Muzzle flash and tracer colours per pistol in `weapons_art.json`.
- Hit-stop 0.05 s and bigger damage numbers on big hits (section 7.3).

### 6.3b Player animations · `6_Player_Animations/`

40 R15 animations in `PlayerAnims.rbxmx` (a Folder of KeyframeSequences: upload each, keep the ids) and
`PlayerAnimData.lua` (lengths, loops, priorities, markers, grips, blend times). Full list: `PLAYER_ANIMATIONS.md`.

- **Sword (10):** `P_Sword_Equip`, `_Idle`, `_Slash1..3`, `_HeavyCharge` (loop while held), `_HeavyRelease`, and
  `_Slash1..3_Upper` (upper body only: use them when the player attacks while moving, so the legs keep walking).
- **Pistol (4):** `P_Pistol_Equip`, `_Hold`, `_Shoot`, `_Reload` (markers `MagOut`, `MagIn`, `Rack` for sounds).
- **Essence (26):** `P_Essence_Hold` (ready pose), `P_<Essence>_1..5` casts, and the hold or form loops
  `P_Fire_4_Hold`, `P_Water_4_Hold`, `P_Water_4_Fire`, `P_Acid_4_Channel`, `P_Lightning_5_Form`.
- **Priorities:** hold poses `Action` (they override the walk's arm swing); weapon attacks, equips and reload
  `Action2`; essence casts and their loops `Action3`.
- **Markers:** damage on `Hit` (weapons), effects and projectiles on `Release` (abilities), `Show` = make the weapon
  visible during equip, `End` = the next action may start.
- **Moves stay in place:** the code moves the player. Flame Dash: move 18 studs between `Release` and `DashEnd`.
  Thunder Step: teleport at `Release`.
- **Hold abilities:** Blaze Barrage: `P_Fire_4` starts it, then `P_Fire_4_Hold` loops and each fireball fires on its
  `Release`. Water Orbs: `P_Water_4_Hold` loops while held; play `P_Water_4_Fire` when the key is let go.
- **Grips** (RightHand space): sword `CFrame.new(0, -0.05, 0)`; pistol
  `CFrame.new(0, -0.1, 0) * CFrame.Angles(math.rad(-90), 0, 0)`. Check against `previews/1_Sword.mp4`.

### 6.4 Damage

```
sword hit   = Power * (1 + 0.08 * (weaponLevel - 1)) * Balance.WeaponScale("Sword", playerLevel) * comboMult
pistol shot = Power * (1 + 0.08 * (weaponLevel - 1)) * Balance.WeaponScale("Pistol", playerLevel)
```

Use `Config.Update3.Balance.WeaponHit(kind, power, weaponLevel, playerLevel, mult)`. Why a level scale: monster HP
grows x1.148 per level (Update 2 curve), far faster than the owner's weapon numbers. The scale makes an **on-level
weapon** (the Uncommon of the newest stand) add about the pets' damage (sword 1.15x, pistol 0.8x), so weapons always
matter, a new stand gives a big jump, and an old weapon slowly falls behind. Tables: `8_Balance/BALANCE.md`.

### 6.5 Stats UI (`04_Stats_Weapons_Essence.png`)

New rows: **Sword** (name, rarity, level, Power, "hits for" = the real hit at the player's level, DPS), **Pistol**
(same; on main islands show "Wilds only"), **Essence** (type, mastery, next unlock).

### 6.6 Main islands (crystals)

On main islands the sword hits breakables. Damage = the sword hit (6.4) x `Balance.MainIslandSwordMult`. Set that
number in Phase 0 so an on-level Uncommon sword breaks a zone's crystals about as fast as today's attack button does
at that level. Better swords then break faster; the PostBreakCooldown (Update 2) still applies.

---

## 7. Items 4 and 3: fights in the Feral Wild · `Config.Update3.AttackTypes`

### 7.1 Attack types (item 4)

| Type | What it does | Bodies |
|---|---|---|
| Sword | 3-hit blade combo, last a wide arc (3 targets) | Reaper, Sentinel (blade prop `Prop_Sentinel_Blade`) |
| Tongue | Whip, 14-stud reach, pulls small enemies 6 studs (not bosses; "small" = HP below 3x its own) | Gecko, Frog, Axolotl |
| Web | Web shot (26 studs, slows 30% for 2 s), then bites | Spider, Orbweaver |
| ClawBite | Two claw swipes, then a bite lunge (6 studs) | Rat, Mole, Raptor, Wolf, Panther, Demon, Griffin, Kitsune, Dragon, Cerberus, Chronowyrm, Glitch |
| Strike | Fast strike + poison (40% extra over 4 s, refreshes) | Cobra, Basilisk, Hydra |
| Pincer | Fast snaps, then a crush | Ant, Scorpion, Crab, Mantis, Sunscarab |
| Dive | Dives from 8 studs up | Hornet, Owl, Bat, Angel, Phoenix, Thunderbird, Wyvern, Glasswing, Moonmoth |
| Ram | Backs off, charges 10 studs, bites | Piranha, Shark, Worm, Minotaur, Skyserpent, Starwhale, Leviathan, Ouroboros |
| Electric | Sting around itself, 8 studs, up to 5 targets | Jellyfish, Haloray, Singularity, Quasar, Null |
| Slam | Ground slam, 10-stud shockwave, up to 6 targets | Mammoth, Yeti, Kraken, Golem, Moonbear, Worldroot |
| Spikes | Volley of 5 spikes in a 40° cone, 16-stud range | Porcupine, Manticore, Shardback |
| Default | Headbutt, then body slam | Blob, Beetle, Slug, Unicorn, Prismstag, Qilin |

Damage per hit = the mutant's damage stat (v0.5: `10 * X^0.36`) x the hit's `Mult`. Each type's cycle lists the
animation, mult and seconds; single-target DPS is 1.0 for melee types, about 0.85-0.9 for ranged, 0.6-0.7 for AoE
(more in total on groups). Each attack plays its animation and VFX (`4_VFX/VFX.md`, ids = the type names) and deals
damage on the animation's `Hit` marker (or `Release` + travel for projectiles). Hitboxes: `Range`, `Radius`, `Arc`.
Use the attachment points in `2_Mutant_Animations/attach_points.json` for where effects start (Mouth for tongues and
webs, StrikeTip, Stinger, HitCentre for damage numbers).

### 7.2 How a fight looks

- Mutants **move to range** (attack range - 0.5 studs; ranged types keep their distance), **face the target**
  (540°/s), then attack. Small strafes between attacks.
- **Dodge:** after being hit, 15% chance (4 s cooldown) to play `Dodge` and step back 4 studs (0.25 s no damage).
- **Hit reaction** on every hit: `Hit` animation + white flash 0.12 s (Highlight) + knockback 3 studs (6 for heavy
  hits; bosses never move).
- **Death:** `Death` animation, then the dissolve effect (1.2 s, `4_VFX`), then remove. Player text says "calmed".

### 7.3 Damage numbers and hit-stop

- Pooled BillboardGuis (24 per client), 0.9 s life, short format (1.2K, 3.4M). At most 6 per second per target
  (merge the rest).
- **Big hits** (10% or more of the target's max HP, heavy attacks, ultimates): 1.5x size, gold, and a **hit-stop**
  of 0.05 s (attacker and target animations pause, client only). Reduced Motion: keep the number, no hit-stop.

---

## 8. Items 7, 9, 10: Essence powers · `Config.Update3.Essences`

### 8.1 Essence Shop (Mutant Arena) · `08_Essence_Shop.png`, `09_Essence_Confirm.png`

- Machine model `Machine_EssenceShop` (`5_Weapons_and_Props/fbx/WeaponProps/`), placed in the Mutant Arena. Parts: `_Chamber`, `_Core` (glows in the rolled colour), `_Ring` (spins during the reel), `_Orb_Fire`, `_Orb_Lightning`, `_Orb_Water`, `_Orb_Acid` (light up one by one as the reel passes them), `_Pipe_<Essence>`, `_Button` (prompt).
- **Cost per spin:** 25% of the player's current Biomass **and** 25% of current DNA Shards, at least 10K Biomass and
  50 DNA Shards. Show both numbers and the odds (25% each: Fire, Lightning, Water, Acid) before the spin. The button
  text updates as Biomass changes.
- Server rolls; client plays the reel over the 4 orbs.
- **One slot.** If the player has an Essence, ask first (`09`). A different result replaces it. The old type's
  mastery is kept in `essence.masteryByType` and comes back if they get that type again later
  (`KeepMasteryPerType`, an owner question in the spec; this is our default). Same type again: keep it, +5 mastery.

### 8.2 Using an Essence (item 10)

- The equipped Essence works like a tool: abilities on **Z, X, C, V, F** (gamepad: X, Y, B, D-pad up/down; phone:
  5 round buttons around the attack button, `06_Wilds_HUD_Sword.png`). Cooldown shown as a dark sweep + seconds.
  Locked abilities show the mastery that opens them.
- Usable in the Wilds, both arenas and boss fights; not in safe zones, the hub or gardens.
- Hold-type abilities (Blaze Barrage, Water Orbs, Melt Beam) charge while held; release (or the time limit) fires.

### 8.3 The 20 abilities

| Key (mastery) | Fire | Lightning | Water | Acid |
|---|---|---|---|---|
| Z (0) | **Blaze Shot**: fireball, small splash · 4 s | **Spark Bolt**: instant bolt · 4 s | **Water Whip**: 2-hit lash, 14 studs · 4 s | **Acid Spit**: spit + burning puddle 3 s · 4 s |
| X (15) | **Flame Dash**: dash 18 studs, fire trail 3 s · 8 s | **Thunder Step**: flash-dash 20 studs, shock on landing · 7 s | **Tidal Push**: cone wave, knockback 10 · 8 s | **Corrosion Cloud**: 5 s cloud, +15% damage taken · 9 s |
| C (30) | **Fire Pillar**: eruption under target, knock-up · 12 s | **Chain Lightning**: jumps to 4 (80% each) · 11 s | **Ice Spikes**: 24-stud line, slow 40% 2.5 s · 12 s | **Toxic Geyser**: knock-up + poison · 12 s |
| V (45) | **Blaze Barrage**: hold, up to 10 fireballs · 16 s | **Storm Strike**: 6 bolts over 1.5 s · 16 s | **Water Orbs**: 4 orbs circle you, release to fire · 16 s | **Melt Beam**: channel 3 s, damage x1 to x2.5 · 16 s |
| F (60) | **Inferno Meteor**: huge meteor, 14-stud blast · 25 s | **Storm Form**: 6 s form, +20% damage, hits chain to 2 · 25 s | **Tsunami**: giant wave 40 studs · 25 s | **Acid Apocalypse**: acid rain, 16 studs, 4 s · 25 s |

Two spec names were renamed because they are too close to existing names (spec rule 5): "Fire Fist" → **Blaze Shot**,
"Thunder God" → **Storm Form**. Every ability: R15 cast animation (`6_Player_Animations`, `P_<Essence>_<n>`; spawn
the effect on the `Release` marker), particles + light + sound + small camera shake on the big ones (`4_VFX/VFX.md`;
no shake with Reduced Motion), icon (`4_VFX`).

**Damage:** `Balance.EssenceDamage(coef, playerLevel, mastery)` per target per cast (split it over the ability's
hits or ticks). `coef` per ability is in `Essences.Abilities`. AoE abilities hit every target in the area for that
amount. Mastery adds +0.5% per point (cap 100).

### 8.4 Mastery (items 7, 9)

- Points per hit = `100 * damage / target max HP`, x1 if the target is less than 10 levels below the player, x0.5
  below 25, x0.1 below that; +10 when an ability lands the calming hit. Bosses count normally.
- Points for the next mastery level: `Essences.Mastery.CostToNext[m + 1]` (= `287 * (1 + m / 25)`, rounded).
- Unlocks: ability 1 at 0, 2 at 15, 3 at 30, 4 at 45, 5 at 60; cap 100.
- Pace: mastery 60 in about **2.5 hours** of fighting at the player's level (`8_Balance/BALANCE.md`, chart
  `mastery_hours.png`).
- Unlock toast (`10_Mastery_Unlock.png`), 4 s, no flash.

### 8.5 Balance target (item 9)

Casting each unlocked ability when ready and swinging the sword in between gives 1.2x the sword-only damage at
mastery 0, then 1.3 / 1.4 / 1.5 / **1.6x** as abilities 2-5 unlock (spec: essence 1.2-1.6x sword DPS).

---

## 9. Item 5: Feral Wild bosses · `Config.Update3.Bosses` · `11_Boss_Intro.png`, `12_Boss_Fight.png`

- **12 bosses:** Big Goo, The Abomination, The Storm Tyrant, Feral Colossus (Feral Wilds); Snowball Goo, The Frostbite
  Hydra, The Blizzard Wyrm, Frost Colossus (Frozen Wild); Old Clamjaw, The Gloom Angler, The Abyss Sovereign, Deep
  Leviathan (Abyss Wild). HP = `Balance.BossHp(level, island, wholeServer)`.
- **Looks:** bigger and more detailed: the boss gear from Update 2 plus glowing **weak points** (`WeakPoint_Feral`,
  `_Frozen`, `_Abyss` in `4_VFX/fbx`): 2-3 per boss, weld on the back, head or tail. Hits on a weak point deal
  x1.5 and make it flash.
- **Intro** (2.5 s, boss cannot be hit): name banner, roar, camera shake 0.6 s (none with Reduced Motion), then the
  health bar drops in.
- **Health bar** with marks at 60% and 25% (3 phases). At each mark: 1.5 s roar and push-back (no damage), new
  attacks, faster. Phase 3: enraged (aura `Aura_Enrage`, bar turns red-orange, attacks faster, telegraphs 0.8 s).

| Phase | HP | Attacks | Cooldowns | Move speed | Telegraph |
|---|---|---|---|---|---|
| 1 | 100-60% | Slam, Charge, Signature | x1.0 | x1.0 | 1.0-1.2 s |
| 2 | 60-25% | + Barrage, Summon 3-5 minions | x0.85 | x1.15 | 1.0-1.2 s |
| 3 | 25-0% | + hazard Pools, Leap | x0.7 | x1.3 | x0.8 |

- **Telegraphs** (spec): red ground marks (circle, line, cone, ring; `4_VFX/telegraphs`) that fill from the centre
  over 0.8-1.2 s, then the hit lands. Colour-blind setting: striped marks. Attacks hit players for a share of their
  max HP (Slam 30%, Charge 25%, Barrage 15% per circle, Leap 28%, Ring 22%) and pets for a multiple of the Update 2
  boss damage. **Hazard pools** by island: Fire (Feral, 6% max HP a second), Ice (Frozen, 4% + 40% slow), Acid (Abyss,
  5% + take 15% more damage).
- **Each boss's signature attack** (`Bosses.Bosses[i].Signature`): e.g. Big Goo "Goo Bounce" (leap), The Storm
  Tyrant "Thunder Rain" (barrage), The Frostbite Hydra "Triple Frost Breath" (cone), The Abyss Sovereign "Tentacle
  Storm" (ring).
- **Movement:** never wanders. Chases the highest-threat target (damage in the last 8 s; switches when another has
  1.3x more), dashes (70 studs/s, 5 s cooldown) when the target is more than 25 studs away, leaps in phase 3. Waits
  0.6-1.0 s between attacks.
- **Rewards** need 5% or more of the damage (Update 2 rule); show "Your share 14% · reward ✓".
- **Balance:** solo at the boss's level with the typical kit: 90-111 s; 3 players: 30-37 s; whole-server bosses
  about 34-39 s with 6 players (`BALANCE.md`).

---

## 10. Item 8: Monster Arena · `Config.Update3.MonsterArena` · `13`-`15` mockups

Replaces today's fight type with **wave survival**:

- **Enemies** at the party's average level (at most the lowest member's level + 5), from 4 gates (`Arena_Gate` model: `_Door` slides up 7 studs when a wave starts, `_Light1/2` pulse slowly, no strobe). Wave n: `4 + floor(1.2 n)`
  enemies (max 24, at most 14 alive), HP x1.07 and damage x1.05 per wave. Roles: Melee (HP 1, speed 16), Ranged (HP
  0.7, keeps 25 studs), Fast (HP 0.5, speed 26, from wave 3), Tank (HP 3, speed 10, from wave 4). Use the Wild
  monster bodies of the matching level with these roles.
- **Mini-boss every 5th wave:** 12x HP, telegraphed Slam / Charge / Barrage (same system as bosses).
- **Break 10 s** between waves: heal 35%, Break Shop with 3 random cards bought with Arena Coins earned this run
  (Heal, Sharpen +10% damage, Swift +15% speed, Tough +20% max HP, Second Wind = one revive, Pet Frenzy +20% pet
  damage). "Ready" skips the rest of the break when everyone is ready.
- **Events** from wave 3, 40% chance per wave, never twice in a row, never on mini-boss waves: Low gravity (gravity
  70), Lava floor (rises over 20 s to leave 45% of the floor; 10% max HP a second), Double damage (everyone), Fog
  (45-stud visibility, enemies within 25 studs outlined). Show the event as a chip under the wave counter.
- **Co-op:** up to 6 players; enemy HP x players^0.8. A player at 0 HP is out until the run ends (unless Second Wind).
- **Rewards** per wave cleared (paid at the end, also when leaving): Biomass and XP = 0.5x the Wild calm rewards of
  the wave's enemies, growing 4% a wave; 4 DNA Shards per mini-boss. **Leaderboard:** best wave
  (`profile.monsterArena.bestWave`, OrderedDataStore, top 50).
- Players use swords, pistols, essences and their pets.

---

## 11. Items 12-14: reel spins and free skips · `Config.Update3.Spins`

### 11.1 The reel (shared by the Upgrader, the Splicer, weapon stands and the Essence Shop)

- **Server first:** roll the result with the real odds table and save it. Then the client builds 48 tiles drawn with
  the same odds, puts the result at tile 42, and scrolls there in 3.4 s (Quint out, a small 12% overshoot back), one
  tick sound per tile with slowly rising pitch, then a flash in the rarity colour **behind the result tile only**
  (no full-screen flash). Reduced Motion: 0.8 s, no overshoot, no scale-up.
- Mockups: `16_Upgrader_Reel.png`, `18_Splicer_Reel.png`.

### 11.2 Upgrader (item 12)

The reel shows the live Upgrader outcomes (Common / Uncommon / Epic / Legendary in the owner's game) with the live
odds. `Spins.Upgrader.Example` is an example only.

### 11.3 Free Quick Skips (item 13) · `17_Upgrader_Free_Skips.png`

- 3 free skips per 24 h, **rolling from the first use**: when a skip is used and `freeSkipsResetAt == 0`, set
  `freeSkipsResetAt = now + 86400`. When `now >= freeSkipsResetAt`: `freeSkips = 3`, `freeSkipsResetAt = 0`.
- Free skips are used **before** the 19 R$ option (the paid button is dimmed while a free skip is left).
- UI: `Free skips: 2/3` and `Refills in 14:22:05` (hidden at 3/3). Server time only.

### 11.4 Splicer (item 14)

The reel holds exactly the outcomes and odds of the Splicer's side panel, and the server rolls with that same table
(one table in config, read by both).

---

## 12. Balance summary (item 9) · `8_Balance/BALANCE.md`

| Spec target | Result |
|---|---|
| Normal monster 3-6 s at the recommended level | 3.9-5.9 s with the typical kit in all 15 Wild areas |
| Boss 60-120 s solo, 30-60 s with 3 | 90-111 s solo, 30-37 s with 3 |
| Weapons x2.6-2.8 between stands | the owner's numbers kept (x2.5-3.0) |
| Enemy HP x2.5 per island | the game's level curve is kept; weapon hits scale with player level instead |
| Essence 1.2-1.6x sword DPS | exactly 1.2 ... 1.6 as abilities unlock |
| Mastery 60 in 2-3 h | 2.5 h |

- **Wilds pace:** fights get faster, so Biomass, XP and drop chances **per calm** in the Wilds are x0.7
  (`Balance.WildRewardPerCalmMult`). Per minute the Wilds pay about what they paid in Update 2.
- **Studio DPS command** (spec item 9): a Studio-only command (for example the chat command `/dps` for the owner, or a
  `ServerScript` run from the command bar) that prints `Config.Update3.Balance.Table({1, 10, 30, 60, 95, 150, 300})`
  as a table: level, monster HP, pets DPS, sword hit and pistol shot per 1 Power. Multiply by a weapon's Power for its
  hit.

---

## 13. Player text (short, simple English)

Never "kill", "killed", "defeat" or "defeated" in player text: monsters are **calmed**. The top tier is always shown
as `?@$73.gndkx!`.

| Where | Text |
|---|---|
| Stand button | `Roll · 3K Biomass` · `Claim free Rusty Blade` |
| Stand note | `Odds are shown before you pay. A weapon you already have goes up one level (max Lv 5, +8% damage each).` |
| Roll result | `EPIC! Toxic Katana` · `Power 22 · hits for 21 at your level` |
| Duplicate | `Duplicate!` · `Lv 3 → Lv 4` · `+8% damage (now +24%)` · at Lv 5: `Max level! +10 DNA Shards` |
| Not enough | `You need 3.5M Biomass` |
| Pistol on a main island | `Pistols work in the Wilds only` |
| Portal | `Your sword and pistol are equipped when you go through. Tap one to switch.` |
| Essence shop | `Spin cost: 25% of your Biomass and 25% of your DNA Shards` |
| Essence confirm | `Replace your Essence?` · `If you get a different Essence, it replaces Fire. Your Fire mastery (37) is kept for later.` |
| Essence result | `You got Water!` · same type: `Fire again! +5 mastery` |
| Locked ability | `Opens at mastery 45` |
| Unlock toast | `Mastery 45! New: Water Orbs` |
| Safe zone | `Essences rest here. Use them in the Wilds and arenas.` |
| Boss | banner `THE STORM TYRANT` · `Watch the red marks on the ground!` · `Phase 2` · `Enraged!` · `Your share 14% · reward ✓` · `Deal 5% of the damage to get a reward` |
| Boss calmed | `The Storm Tyrant is calmed!` |
| Arena | `Wave 7` · `Mini-boss!` · `Low gravity!` · `Lava is rising!` · `Double damage!` · `Fog!` · `Break: 10` · `Run over · wave 27` · `New best!` |
| Free skips | `Free skips: 2/3` · `Refills in 14:22:05` · `Quick Skip · free` |
| Reels | `Rolling...` · `EPIC upgrade!` · `LEGENDARY child!` |

---

## 14. Rules that apply everywhere

- **Original assets only** (spec rule 5). Everything in this pack is original. Copy the feel of the fruit-power and
  water-bending games the owner named, never their names, models, textures or sounds.
- **No full-screen flashes.** Flashes stay behind a tile, on a model or on a small area.
- **Reduced Motion** setting: no camera shake, no hit-stop, shorter reels, fewer particles; the animations still play.
- **Odds** are shown before every paid roll (weapon stands, Essence Shop, Upgrader, Splicer).
- **Performance** (Update 2): full animation and VFX only at LOD0 (within 120 studs); pool damage numbers,
  projectiles and effects; particle caps per quality (Low 10 / Medium 40 / High 120 per emitter); batch remotes
  (one remote per action, damage events batched at 10 Hz).
- **Phone first** (844 x 390 points). Ability buttons at least 44 points.

---

## 15. Test checklist (for `UPDATE3_REPORT.md`)

1. Garden with 12 mutants: none closer than 4 studs after 2 minutes; none stand on paths; they walk, idle, fidget.
2. Equip 3 pets: run, stop, jump, run 70 studs away (teleport). Feet never slide (watch Run at top speed).
3. One mutant of each body type in the Wilds: walk, run, attack, get hit, get calmed. No T-pose on spawn or respawn.
4. One mutant of each attack type: the attack reads clearly; tongue pulls a small monster; web slows; poison ticks.
5. Each Feral boss: intro, 3 phases, telegraph timing, minions, pools, enrage; 5% share rule.
6. Roll each stand 20 times (Studio test currency): odds roughly right, duplicates level up, Lv 5 gives shards.
   Free Rusty Blade once only. Portal loadout swaps and restores.
7. Essence Shop: costs with 0 Biomass and 0 DNA Shards (floors), confirm dialog, masteryByType kept.
8. Each of the 20 abilities: animation, effect on `Release`, cooldown, damage roughly `EssenceDamage`.
9. Mastery: give test points; unlocks at 15/30/45/60; toast.
10. Monster Arena: waves 1-11 solo and with 2 players; events; break shop; leaderboard.
11. Upgrader and Splicer reels land on the server result; free skips count down and refill (fake the clock).
12. Studio DPS command prints the table. `Balance.lua` numbers match `8_Balance/BALANCE.md`.
13. Performance: 30 players' worth of pets and effects in one Wild area at 60 FPS on a mid phone (Update 2 test).
