# Update 3: shared design decisions (all helpers follow this file)

The owner's spec is `0_Spec/GrowAMutant_Update3_Spec.md`. This file fixes the names, ids, numbers and folders that
every part of the pack shares. If you need something not here, choose it, write it down in your own `.md`, and keep
it consistent with this file.

## House rules (from earlier packs, still true)

- Original art only. Items 7 and 10 copy the **feel** of a "fruit power" game and of water bending, never names,
  models, textures or exact designs. Two spec ability names are renamed for that reason (see Essences).
- Player text: short, simple English. Monsters are **calmed**, never "killed" or "defeated" (code ids may say Kill).
  The top tier is always shown as `?@$73.gndkx!`, never as the word for it.
- No full-screen flashes. Every animation and effect has a Reduced Motion version (shorter, no shake, fewer particles).
- Models: FBX, studs, front faces −Z in Roblox (−Y in Blender), pivot at the bottom centre unless stated (weapons:
  the grip), `__Neon_<Colour>` and `__Glass_<Colour>_<NN>` name suffixes, the shared palette texture.
- Phone first (844 x 390). Small HUD.
- Performance (Update 2): full animation and VFX only at LOD0 (under 120 studs); pool everything; cap particles
  (Low 10 / Medium 40 / High 120 per emitter).

## Folders (`splice-a-mutant-models/Update_3/`)

| Folder | Owner | What |
|---|---|---|
| `0_Spec/` | main | the owner's spec |
| `1_Config/` | main | config ModuleScripts (numbers only) |
| `2_Mutant_Animations/` | helper A | animation sets for all 64 bodies, props, attachment data, previews |
| `3_Mutant_Models_LOD0/` | helper E | polished in-game mutant models (LOD0), Roblox look guide, before/after |
| `4_VFX/` | helper D | combat VFX library: mutant attacks, bosses, hazards, arena, essences; ability icons |
| `5_Weapons_and_Props/` | helper B | 25 swords, 15 pistols, icons, stands, Essence Shop machine, arena gates, weapon VFX |
| `6_Player_Animations/` | helper C | R15 player animations: sword, pistol, essence abilities |
| `7_UI/` | main | screen mockups and UI icons |
| `8_Balance/` | main | balance simulator, DPS tables |
| `tools/` | main | scripts that made the numbers and mockups |

Helpers: write only inside your own folder (and new files under `blender/` named `*_u3*.py` or in `blender/u3/`).
Never run git. Blender renders: Cycles, `render.threads_mode = 'FIXED'`, 1 thread (5 helpers share 4 CPUs), low
samples with denoise; keep preview videos small (H.264, ≤ 720p).

## Body types and attack types (all 64 bodies)

`family` = the walk family already used by `Walk_Animations` (`blender/anim/walks.py`). `bodyType` = the spec's six
types (§3). `attack` = the `MutantAttackType` id (§4).

| Body | family | bodyType | attack |
|---|---|---|---|
| Blob | hop | Quadruped | Default |
| Ant | insect6 | MultiLeg | Pincer |
| Beetle | insect6 | MultiLeg | Default |
| Gecko | sprawl | Quadruped | Tongue |
| Rat | biped | Biped | ClawBite |
| Slug | glide | Snake | Default |
| Mole | biped | Biped | ClawBite |
| Scorpion | arach8 | MultiLeg | Pincer |
| Hornet | float | Flyer | Dive |
| Crab | arach8 | MultiLeg | Pincer |
| Piranha | swim | Swimmer | Ram |
| Spider | arach8 | MultiLeg | Web |
| Porcupine | quad | Quadruped | Spikes |
| Frog | hop | Quadruped | Tongue |
| Owl | bird | Flyer | Dive |
| Mantis | insect4 | MultiLeg | Pincer |
| Cobra | rear | Snake | Strike |
| Shark | biped | Biped | Ram |
| Raptor | biped | Biped | ClawBite |
| Bat | flapwalk | Flyer | Dive |
| Jellyfish | float | Swimmer | Electric |
| Wolf | quad | Quadruped | ClawBite |
| Panther | quad | Quadruped | ClawBite |
| Angel | float | Flyer | Dive |
| Demon | biped | Biped | ClawBite |
| Worm | rear | Snake | Ram |
| Mammoth | quad | Quadruped | Slam |
| Axolotl | sprawl | Quadruped | Tongue |
| Yeti | ape | Biped | Slam |
| Basilisk | sprawl | Quadruped | Strike |
| Kraken | tentacle | Swimmer | Slam |
| Minotaur | biped | Biped | Ram |
| Griffin | quad | Quadruped | ClawBite |
| Hydra | quad | Quadruped | Strike |
| Kitsune | quad | Quadruped | ClawBite |
| Manticore | quad | Quadruped | Spikes |
| Dragon | quad | Quadruped | ClawBite |
| Unicorn | quad | Quadruped | Default |
| Phoenix | bird | Flyer | Dive |
| Cerberus | quad | Quadruped | ClawBite |
| Thunderbird | bird | Flyer | Dive |
| Wyvern | flapwalk | Flyer | Dive |
| Reaper | float | Swimmer | Sword |
| Prismstag | quad | Quadruped | Default |
| Shardback | march | Quadruped | Spikes |
| Golem | ape | Biped | Slam |
| Glasswing | insect4 | Flyer | Dive |
| Qilin | quad | Quadruped | Default |
| Haloray | swim | Swimmer | Electric |
| Sunscarab | insect6 | MultiLeg | Pincer |
| Orbweaver | arach8 | MultiLeg | Web |
| Moonmoth | insect4 | Flyer | Dive |
| Skyserpent | swim | Snake | Ram |
| Starwhale | swim | Swimmer | Ram |
| Moonbear | ape | Biped | Slam |
| Leviathan | rear | Snake | Ram |
| Singularity | float | Swimmer | Electric |
| Sentinel | march | Biped | Sword |
| Quasar | quad | Quadruped | Electric |
| Ouroboros | roll | Snake | Ram |
| Chronowyrm | quad | Quadruped | ClawBite |
| Worldroot | march | Biped | Slam |
| Null | float | Swimmer | Electric |
| Glitch | quad | Quadruped | ClawBite |

"Swimmer" is the spec's Floater/Swimmer type (it hovers above the ground). Flyers walk on the ground in the garden and
as pets, and take off to fight (Hover, Fly, Dive).

Attack types (spec §4 names): `Sword` (robot/mech: 3-hit combo, last one a wide arc), `Tongue` (whip, long reach,
pulls small enemies), `Web` (projectile, slows 30% for 2 s, plus a bite), `ClawBite` (claw swipes plus a bite lunge),
`Strike` (fast strike plus poison), `Pincer` (pincer or blade snaps), `Dive` (dive from the air), `Ram` (charge plus
bite), `Electric` (sting AoE), `Slam` (ground slam AoE, shockwave), `Spikes` (spike volley projectiles), `Default`
(headbutt or body slam). Sentinel has no blade in its model: helper A makes a separate prop `Prop_Sentinel_Blade`.

## Animation names (mutants, helper A)

Every body: `Idle` (loop), `Fidget` (look around, one-shot), `Walk` (loop; keep the v0.4 walks), `Run` (loop),
`Jump`, `Fall` (loop), `Land`, `Happy` (one-shot with a little turn), `Hit`, `Death` (ends lying still), `Dodge`
(quick step back), and the attack set of its type: `Attack1`, `Attack2` (and `Attack3` for Sword), plus `AttackHeavy`
for Sword. Flyers and Swimmers also get `Hover` (loop) and `Fly` (loop). Keyframe markers: `Hit` (damage frame),
`Release` (projectile leaves), `Step` (footstep), `Land`.

## Player animation names (R15, helper C)

`P_Sword_Equip`, `P_Sword_Idle` (loop, upper body), `P_Sword_Slash1/2/3`, `P_Sword_HeavyCharge` (loop),
`P_Sword_HeavyRelease`, `P_Pistol_Equip`, `P_Pistol_Hold` (loop, upper body), `P_Pistol_Shoot`, `P_Pistol_Reload`,
`P_Essence_Hold` (loop), and `P_<Essence>_<1..5>` for every ability, plus loops for held abilities:
`P_Fire_4_Hold`, `P_Water_4_Hold`, `P_Acid_4_Channel`, `P_Lightning_5_Form` (6 s form idle). Markers: `Release`,
`Hit`, `End`.

## Weapons (helper B models them; main sets the numbers)

Weapons are modelled with the **grip at the origin** and the blade or barrel pointing **forward (−Z in Roblox)**.
Sizes: swords 3.6-5 studs long, pistols about 1.2 long. Each weapon: its own silhouette, colours, trail colour
(swords) or muzzle-flash and tracer colour (pistols). Rarity frame colours: Common `#9EA3B8`, Uncommon `#5CC23A`,
Rare `#4FA8FF`, Epic `#A27BFF`, Legendary `#FFB020`.

| Stand (island) | Common | Uncommon | Rare | Epic | Legendary |
|---|---|---|---|---|---|
| Sword 1 (Crystal Field) | Rusty Blade | Bone Knife | Slime Saber | Toxic Katana | Mutant Cleaver |
| Sword 2 (Frozen Mine) | Iron Sword | Spore Blade | Crystal Edge | Venom Fang | Gene Splitter |
| Sword 3 (Thunder Peak) | Magma Brand | Obsidian Edge | Frost Rapier | Plasma Saber | DNA Helix Blade |
| Sword 4 (Coral Kingdom) | Storm Blade | Void Cutter | Neon Katana | Dragonbone | Celestial Sword |
| Sword 5 (Black Hole) | Cosmic Edge | Nebula Saber | Star Splitter | Black Hole Blade | Omega Mutant Blade |
| Pistol 1 (Feral Wilds) | Slime Pistol | Spore Shooter | Acid Blaster | Toxin Revolver | Gene Gun |
| Pistol 2 (Frozen Wild) | Frost Pistol | Icicle Launcher | Blizzard Blaster | Cryo Revolver | Absolute Zero |
| Pistol 3 (Abyss Wild) | Bubble Gun | Coral Shooter | Tide Blaster | Abyss Revolver | Leviathan Cannon |

The game has 12 main islands, so the spec's "every 3rd island (1, 4, 7, 10, 13)" becomes islands 1, 4, 7, 10 and
the last one, 12 (Black Hole). Model ids: `Sword_<NameNoSpaces>` (e.g. `Sword_RustyBlade`), `Pistol_<Name>`.
Stands: `Stand_Sword` (one model, accent colour per island), `Stand_Pistol` (per island theme). Other props:
`Machine_EssenceShop` (Mutant Arena), `Arena_Gate` (Monster Arena spawn gate).

## Essences (helper D makes the VFX and icons, helper C the casts, main the numbers)

| Key | Fire | Lightning | Water | Acid |
|---|---|---|---|---|
| Z (mastery 0) | Blaze Shot: fireball | Spark Bolt: instant bolt | Water Whip: 2-hit lash | Acid Spit: puddle that burns |
| X (15) | Flame Dash: dash with a fire trail | Thunder Step: flash dash | Tidal Push: wave knockback | Corrosion Cloud: damage cloud, armour shred |
| C (30) | Fire Pillar: eruption under target | Chain Lightning: jumps to 4 | Ice Spikes: freezing line (slow) | Toxic Geyser: knock-up and damage over time |
| V (45) | Blaze Barrage: hold for rapid fireballs | Storm Strike: lightning rain | Water Orbs: orbiting orbs, fire on release | Melt Beam: channelled beam, damage ramps up |
| F (60) | Inferno Meteor: huge meteor | Storm Form: 6 s form, every attack chains | Tsunami: giant wave | Acid Apocalypse: acid rain |

Renamed from the spec (too close to existing names): "Fire Fist" is **Blaze Shot**; "Thunder God" is **Storm Form**.
Colours: Fire `#FF7A1A` / `#FFD23F`; Lightning `#FFE83D` / `#7FDBFF`; Water `#3DA9FF` / `#BDF4FF`; Acid `#86FF3D` /
`#3FA81E`. Ids: `Fire_1` ... `Acid_5`.

## Bosses (helper D: looks; main: numbers)

Feral Wilds: Big Goo (Blob, Lv 10), The Abomination (Lv 40), The Storm Tyrant (Lv 65), Feral Colossus (server).
Frozen Wild: Snowball Goo, The Frostbite Hydra, The Blizzard Wyrm, Frost Colossus (server). Abyss Wild: Old Clamjaw,
The Gloom Angler, The Abyss Sovereign, Deep Leviathan (server). Bodies and gear: `Update_v0.6/2_Islands/ISLANDS.md`
and `World_Redesign`. Each boss gets glowing weak points, telegraph decals (circle, line, cone, ring), a hazard pool
of its island theme (Feral: fire, Frozen: ice, Abyss: acid-green toxic water), and an enrage look.
