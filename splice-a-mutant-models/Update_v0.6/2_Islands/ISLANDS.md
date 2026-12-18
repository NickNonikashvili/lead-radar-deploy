# Feral Wild II "Frozen Wild" and Feral Wild III "Abyss Wild" — art pack

Spec: `0_Spec/GrowAMutant_Update_Spec.md`, Change 2. The levels, roster and boss names below are the locked
v0.6 roster (see `1_Config`). This folder holds the 3D kit, the portals, the boss gear, the layout and the look.

Both islands copy the Feral Wilds plan: a round island (radius 262), five pie areas of 72° round a central crater,
a ring path with a level gate at the start of areas 2–5, rock ridges on every area border, and one causeway from
the arrival beach into the crater. Only the look, the monsters and the bosses change.

Rules kept from the earlier kits: pivot bottom-centre, front −Z, studs, palette texture, `__Neon_<Colour>` and
`__Glass_<Colour>_<NN>` suffixes (run `World_Redesign/5_Tools/ImportFixup.lua` after import). Monsters are
calmed (POOF), never killed. No blood.

## What is here

| Path | What |
|---|---|
| `fbx/FrozenWild/` | 15 Frozen Wild models |
| `fbx/AbyssWild/` | 19 Abyss Wild models (incl. `Abyss_TrenchEggStand` and `Abyss_StaticEgg`) |
| `fbx/Portals/` | `Portal_ToFrozen`, `Portal_ToAbyss`, `Portal_Return` |
| `fbx/BossGear/` | 14 gear pieces for monsters and bosses |
| `previews/` | one PNG per model; `previews/states/` = each portal locked and open |
| `Model_Sheet_*.png` | the three model sheets |
| `manifest.json` | name, folder, size (studs), tris, description, part names, code groups, gear attach |
| `1_Concept/` | island renders, portal locked vs open, the two final bosses dressed |
| `2_Maps/` | top-down layout of each island, and where `Portal_ToFrozen` goes in the Feral Wilds |
| `4_Placement/` | `placement_FrozenWild.json`, `placement_AbyssWild.json`, `placement_FeralWilds_portal.json` |
| `particles/` | `Snowflake.png`, `Bubble.png`, `Caustics.png` (white; tint with Color) |
| `tools/` | the scripts that made all of this (Blender modules are in `blender/sam/models_v06_*.py`) |

## Models

Size is width x depth x height in studs. Every model: pivot bottom-centre, front −Z.

**Frozen Wild (`fbx/FrozenWild/`)** — 15 models, 49866 tris in all

| Model | Size | Tris | Notes |
|---|---|---|---|
| `FrostWild_AreaGate` | 17.6 x 4.3 x 13.5 | 6032 | Level gate in a ridge gap; ice-block pylons, sign, barrier |
| `FrostWild_ArrivalSign` | 10.1 x 2.6 x 8.2 | 1532 | Arrival map board, blank face |
| `FrostWild_EggStand` | 9.8 x 8.2 x 8 | 5524 | Frost Egg stand (Blizzard Peak), 3 egg slots |
| `FrostWild_Arena_Den` | 41.5 x 40 x 6 | 7664 | Area-boss arena: Snowball Goo, The Frostbite Hydra |
| `FrostWild_Arena_BlizzardWyrm` | 48.4 x 51.5 x 11.6 | 8118 | Final-boss arena on Blizzard Peak |
| `FrostWild_Crater_FrostColossus` | 78.7 x 78.2 x 20.8 | 10400 | Server-boss crater (Frost Colossus) |
| `FrostWild_SnowPine` | 6.3 x 6.2 x 11.4 | 1142 | Snowy pine (Pine Drifts) |
| `FrostWild_IceFloe` | 9.1 x 7 x 0.9 | 472 | Ice floes (Frost Shore) |
| `FrostWild_Snowdrift` | 6.8 x 4.3 x 2.6 | 792 | Snowdrift with a buried boulder |
| `FrostWild_IcicleCluster` | 5.1 x 4.4 x 6.8 | 730 | Ice crystal growth (Ice Caverns) |
| `FrostWild_IceArch` | 14.7 x 3.3 x 8.2 | 1564 | Blue ice arch with icicles (Ice Caverns) |
| `FrostWild_AuroraCrystal` | 4.4 x 4.5 x 9.8 | 580 | Crystal with neon aurora ribbons (Aurora Fields) |
| `FrostWild_IcicleSpire` | 4 x 3.8 x 13.4 | 1300 | Wind-carved rock spire (Blizzard Peak) |
| `FrostWild_FrozenRock` | 4.7 x 3.6 x 2.5 | 624 | Frosted boulder, any area |
| `FrostWild_Ridge` | 29.4 x 9 x 14.3 | 3392 | Area border ridge and coast wall |

**Abyss Wild (`fbx/AbyssWild/`)** — 19 models, 50642 tris in all

| Model | Size | Tris | Notes |
|---|---|---|---|
| `Abyss_AreaGate` | 17.7 x 11.8 x 13.2 | 3876 | Level gate in a ridge gap; driftwood, coral, water barrier |
| `Abyss_ArrivalSign` | 11.6 x 1.5 x 8.9 | 1820 | Arrival map board, blank face |
| `Abyss_EggStand` | 9.7 x 7.9 x 7.9 | 2880 | Abyss Egg stand (Coral Maze), 3 clam cups |
| `Abyss_TrenchEggStand` | 9.7 x 7.9 x 7.9 | 2880 | Trench Egg stand (Glow Trench): same stand, deep blue and violet |
| `Abyss_Arena_Den` | 37.9 x 37.2 x 6.9 | 9602 | Area-boss arena: Old Clamjaw, The Gloom Angler |
| `Abyss_Arena_AbyssSovereign` | 48.4 x 49.2 x 16.2 | 8164 | Final-boss arena in the Abyss Rift |
| `Abyss_Crater_TheMaw` | 78.7 x 78.2 x 18.5 | 9712 | Server-boss crater (Deep Leviathan) |
| `Abyss_KelpStalk` | 3.3 x 2.7 x 12.4 | 708 | Kelp clump (Kelp Forest) |
| `Abyss_CoralBush` | 4 x 3.4 x 5 | 1098 | Branching coral (Coral Maze) |
| `Abyss_CoralFan` | 8.2 x 1.9 x 5.3 | 776 | Sea fan (Coral Maze) |
| `Abyss_BrainCoral` | 5.1 x 3.6 x 1.7 | 888 | Brain coral (Coral Maze) |
| `Abyss_GiantClam` | 4 x 3.7 x 3.5 | 536 | Open clam with a glowing pearl (`_Pearl` group) |
| `Abyss_WreckHull` | 18 x 8.7 x 10.1 | 1766 | Broken ship hull in the sand (Sunken Wrecks) |
| `Abyss_Anchor` | 6.7 x 3.7 x 7.8 | 1108 | Rusty anchor and chain (Sunken Wrecks) |
| `Abyss_BubbleVent` | 4.4 x 4.4 x 4.3 | 722 | Bubble vent; `_Emitter` part for bubbles |
| `Abyss_GlowAnemone` | 4.2 x 3.4 x 3.1 | 1756 | Glowing anemones (Glow Trench) |
| `Abyss_RiftVent` | 4.9 x 4.3 x 6.6 | 384 | Black-rock vent with blue glow (Abyss Rift); `_Emitter` |
| `Abyss_Ridge` | 29.4 x 8.7 x 15.8 | 1116 | Area border ridge and coast wall |
| `Abyss_StaticEgg` | 2.8 x 2 x 3.3 | 850 | Rare drop: The Abyss Sovereign 30%, Deep Leviathan 15%; cracked dark egg, cyan/magenta seams |

**Portals (`fbx/Portals/`)** — 3 models, 11962 tris in all

| Model | Size | Tris | Notes |
|---|---|---|---|
| `Portal_ToFrozen` | 16.2 x 8 x 15.2 | 3326 | Feral Wilds, end of the Storm rocks; ice-sealed when locked |
| `Portal_ToAbyss` | 17 x 8 x 15 | 4964 | Frozen Wild, end of Blizzard Peak; chained and padlocked when locked |
| `Portal_Return` | 15.5 x 8 x 15.2 | 3672 | One per island: back to the base / previous island |

**Boss gear (`fbx/BossGear/`)** — 14 models, 9456 tris in all

| Model | Size | Tris | Attachment | Notes |
|---|---|---|---|---|
| `BossGear_Ice_FrostCrown` | 1.1 x 1.2 x 0.8 | 420 | HatAttachment | Ice set: frosted band, seven ice spikes, cyan gem |
| `BossGear_Ice_IcicleSpikes` | 0.3 x 1.6 x 1 | 176 | BodyBackAttachment | Ice set: five ice spikes along the spine |
| `BossGear_Ice_ShoulderPlates` | 2.1 x 0.8 x 0.5 | 512 | NeckAttachment | Ice set: two ice pauldrons joined across the neck |
| `BossGear_Ice_SnowCap` | 1.1 x 1.1 x 0.9 | 606 | HatAttachment | Ice set: lumpy snow cap with hanging icicles |
| `BossGear_Ice_FrostRing` | 4.3 x 4.3 x 0.6 | 768 | RootAttachment | Ice set: glowing cyan ground ring (aura) with ice shards |
| `BossGear_Abyss_CoralCrown` | 1.1 x 1.3 x 0.7 | 908 | HatAttachment | Abyss set: coral band with branching twigs and pearls |
| `BossGear_Abyss_ShellArmour` | 1.2 x 1.6 x 0.5 | 924 | BodyBackAttachment | Abyss set: three ridged shell plates over the back |
| `BossGear_Abyss_AnglerLure` | 0.5 x 1.6 x 1.5 | 424 | FaceFrontAttachment | Abyss set: curved stalk with a glowing bulb (`_Bulb` group) |
| `BossGear_Abyss_BarnaclePatch` | 1 x 0.8 x 0.2 | 216 | BodyBackAttachment / sides | Abyss set: barnacle cluster on a rock crust |
| `BossGear_Abyss_KelpDrape` | 1.8 x 0.4 x 1.3 | 388 | BodyBackAttachment | Abyss set: kelp rope over the back with hanging ribbons |
| `BossGear_Abyss_BubbleHelm` | 2 x 2 x 2 | 716 | HatAttachment | Abyss set: glass bubble helmet with a brass collar |
| `BossGear_Abyss_GlowSpots` | 1 x 1 x 0.1 | 432 | BodyBackAttachment / sides | Abyss set: nine glowing mint/cyan spots |
| `BossGear_Final_BlizzardWyrmCrown` | 2 x 2.3 x 1.4 | 1166 | HatAttachment | The Blizzard Wyrm only: tall jagged ice crown, glowing gem |
| `BossGear_Final_AbyssSovereignCrown` | 1.7 x 1.7 x 1.8 | 1800 | HatAttachment | The Abyss Sovereign only: coral-and-pearl crown on a brass band |

Parts the code touches (each is its own MeshPart; names are exact):

| Part | On | Use |
|---|---|---|
| `<Gate>_Sign` | AreaGate | SurfaceGui: "Lv. 65" etc. Face is −Z. |
| `<Gate>_Barrier` (+ `__Glass_`, `__Neon_`) | AreaGate | Show for players below the level; hide (Transparency 1, CanCollide false) for players who may pass. Client-side. |
| `<Gate>_Lamp1`, `_Lamp2` | AreaGate | Neon lamps; recolour green when the player may pass. |
| `<Sign>_Board` | ArrivalSign | SurfaceGui map of the 5 areas with levels. |
| `<Stand>_Egg1..3`, `_Sign`, `_Lamp1..2` | EggStand, TrenchEggStand | Egg spots: put the matching egg from `../7_Eggs/fbx/` here (hide the placeholder sphere), sign, lamps. |
| `<Arena>_Spawn` | every arena | Boss spawn point (centre of the disc). |
| `<Crater>_BarMount` | crater | SurfaceGui health bar over the north opening. |
| `<Portal>__Locked...` | portals | Sealed look. Visible while locked. |
| `<Portal>__Open...` | portals | Glowing swirl. Visible when open. Use as the Touched / prompt part. |
| `<Portal>_Sign` | portals | SurfaceGui: "Calm <Boss> to unlock" / "Enter <Island>". Never "defeat" or "kill". |
| `Abyss_BubbleVent_Emitter`, `Abyss_RiftVent_Emitter` | vents | Parent the bubble ParticleEmitter here. |
| `Abyss_GiantClam_Pearl` | clam | Can be a pickup or hidden. |
| `BossGear_Abyss_AnglerLure_Bulb` | lure | Slow pulse only (see Reduced Motion). |

Egg stands (match `1_Config/update_v06.json` → `stands_new`): Frost Egg = `FrostWild_EggStand` in Blizzard Peak
(Lv 95); Abyss Egg = `Abyss_EggStand` in Coral Maze (Lv 140); Trench Egg = `Abyss_TrenchEggStand` in Glow Trench
(Lv 215). The Trench stand is the Abyss stand with new colours (same parts and group names):

| Part | Abyss Egg stand | Trench Egg stand |
|---|---|---|
| Plinth / sand top / step | `#2B3E55` / `#CFBD90` / `#4A6683` | `#111638` / `#2A3670` / `#1E2558` |
| Clam shells / inside | `#C7A6F7`, `#9A86DA` / `#E8DAFF` | `#2A44A8`, `#4B2380` / `#6D8CFF` |
| Coral posts and branches | `#E9634B`, `#FF8B6A`, `#FFD3B4` | `#6B3FC2`, `#A86BFF`, `#C79BFF` |
| Arches | `#3F7B54`, `#285339` | `#4B2380`, `#6E59B4` |
| Lamps (Neon) / front strip (Neon) | NeonCyan `#2EF2FF` / NeonCyan | NeonBlue `#3D7BFF` / NeonPurple `#B04DFF` |

### Portals: one model, two looks

Every portal holds both looks. Do not swap models; set Transparency:

```lua
local function setPortalOpen(portal: Model, open: boolean)
    for _, p in portal:GetDescendants() do
        if p:IsA("BasePart") then
            if string.find(p.Name, "__Locked", 1, true) then
                p.Transparency = open and 1 or p:GetAttribute("BaseT") or p.Transparency
            elseif string.find(p.Name, "__Open", 1, true) then
                p.Transparency = open and (p:GetAttribute("BaseT") or 0) or 1
            end
        end
    end
end
-- store each part's imported Transparency in an attribute "BaseT" once, after ImportFixup
```

The unlock is server truth (`profile.bossKills.FeralWild_Final` / `.Frozen_Final`, as in the developer file section 10: true once that final boss is calmed with kill credit);
the look is set on the client for that player. When a portal opens: tween the `__Open` parts in over 1.5 s with
a soft sound. No white flash. Sign text says "Calm", never "defeat" or "kill".

| Portal | Where | Locked text | Open text |
|---|---|---|---|
| `Portal_ToFrozen` | Feral Wilds, far end of the Storm area (map: `2_Maps/Map_FeralWilds_PortalToFrozen.png`). World (615.5, 59.3), yaw 12. Remove `A30_decor43` there. | Calm The Storm Tyrant to unlock | Enter Frozen Wild |
| `Portal_ToAbyss` | Frozen Wild, end of Blizzard Peak, by the coast | Calm The Blizzard Wyrm to unlock | Enter Abyss Wild |
| `Portal_Return` ×2 per island | Next to the arrival pad: one to your base, one to the previous island | (always open) | Return to Base / Return to <island> |

## Layout and placement

Maps: `2_Maps/Map_FrozenWild.png`, `2_Maps/Map_AbyssWild.png`. Every placed model, with world x/z, yaw and
local offsets, is in `4_Placement/placement_<Island>.json` (same format as `World_Redesign/4_Placement`):

```lua
model:PivotTo(CFrame.new(x, groundY + y, z) * CFrame.Angles(0, math.rad(-yaw), 0))
-- yaw = compass direction the model's front faces: 0 north (-Z), 90 east (+X)
```

Suggested centres: Frozen Wild (1500, −150), Abyss Wild (2400, −150), east of the Feral Wilds (660, −150), so
there is open sea between them. If you move an island, use `local_x` / `local_z` from the JSON. Server region
check: a circle of radius 285 round each centre.

Both islands use the same numbers (compass degrees, 0 = north, clockwise; r = studs from the centre):

| Thing | Where |
|---|---|
| Island radius / crater radius / ring path | 262 / 56 / 150 (path 10 wide, causeway 12 wide) |
| Area 1 / 2 / 3 / 4 / 5 | 204–276 / 276–348 / 348–60 / 60–132 / 132–204 |
| Arrival pad | r 232, 240° (the beach there has no cliffs); reuses `Hub_SpawnPad` from World_Redesign (a copy is in `fbx/Shared/`) |
| Map board / Portal home / Portal back | 15 to the side of the pad / 18 to the other side / r 253, 230° |
| Level gates | on the ring path at 276°, 348°, 60°, 132° (start of areas 2–5) |
| Ridges | every border line from r 66 to r 241, gap at the ring path (none between areas 5 and 1) |
| Monster circles | r 158 at each area's middle angle, radius 56 |
| Small boss arenas (areas 1 and 3) | r 200, middle + 16° |
| Final boss arena (area 5) | r 198, middle + 6° (174°) |
| Egg stands | r 108, area middle − 16°, facing the ring path. Frozen: Frost Egg in area 5 Blizzard Peak (152°). Abyss: Abyss Egg in area 2 Coral Maze (296°), Trench Egg in area 4 Glow Trench (80°) |
| Crater boss | centre; causeway from the arrival beach is the only way in |
| `Portal_ToAbyss` (Frozen only) | r 222, 192° |
| Coast | ridge / rock / ridge / spire every ~7° at r 256 |

Ground (Terrain material, colour) by area:

| Frozen Wild | Terrain | | Abyss Wild | Terrain |
|---|---|---|---|---|
| Frost Shore | Snow, Ice at the beach | | Kelp Forest | Sand (dark), LeafyGrass patches |
| Pine Drifts | Snow | | Coral Maze | Sand |
| Ice Caverns | Glacier | | Sunken Wrecks | Sand + Mud |
| Aurora Fields | Snow | | Glow Trench | Slate |
| Blizzard Peak | Slate + Snow | | Abyss Rift | Basalt |
| Crater | Ice | | The Maw | Slate |
| Sea | Terrain Water, `WaterColor #4A6683` | | Outside the coast | a drop to −40 (Basalt); no water |

The Abyss is walked like land (no swimming, no Terrain water). The "underwater" is all lighting and effects.

## Monsters (3 per area) and bosses

Enemies and bosses are normal mutant bodies, recoloured and wearing `BossGear_*`. Recolour sets are below.
Bosses use your Giant scale (the renders use ×4–5).

### Frozen Wild (portal opens once The Storm Tyrant is calmed)

| Area (Lv) | Monster | Body, Lv | Gear | Recolour |
|---|---|---|---|---|
| 1 Frost Shore (55) | Frost Slime | Blob 52 | SnowCap | Frost Shore |
| | Snow Crab | Crab 55 | ShoulderPlates | Frost Shore |
| | Ice Gecko | Gecko 58 | IcicleSpikes | Frost Shore |
| | **Boss: Snowball Goo** | Giant Blob 60 | SnowCap, FrostRing | Frost Shore |
| 2 Pine Drifts (65) | Tundra Wolf | Wolf 63 | IcicleSpikes, ShoulderPlates | Pine Drifts |
| | Frost Owl | Owl 66 | SnowCap | Pine Drifts |
| | Rime Spider | Spider 69 | IcicleSpikes | Pine Drifts |
| 3 Ice Caverns (75) | Ice Bat | Bat 73 | FrostCrown | Ice Caverns |
| | Glacier Mole | Mole 76 | ShoulderPlates | Ice Caverns |
| | Crystal Scorpion | Scorpion 79 | IcicleSpikes | Ice Caverns |
| | **Boss: The Frostbite Hydra** | Giant Hydra 85 | FrostCrown, IcicleSpikes, FrostRing | Ice Caverns |
| 4 Aurora Fields (85) | Aurora Moth | Moonmoth 83 | FrostCrown | Aurora Fields |
| | Frost Kitsune | Kitsune 86 | FrostCrown, FrostRing | Aurora Fields |
| | Ice Mantis | Mantis 89 | ShoulderPlates | Aurora Fields |
| 5 Blizzard Peak (95) | Blizzard Yeti | Yeti 93 | SnowCap, ShoulderPlates | Blizzard Peak |
| | Rime Griffin | Griffin 96 | IcicleSpikes, FrostCrown | Blizzard Peak |
| | Hailstorm Phoenix | Phoenix 99 | FrostCrown, FrostRing | Blizzard Peak |
| | **FINAL: The Blizzard Wyrm** | Giant Wyvern 105 | Final_BlizzardWyrmCrown, IcicleSpikes, ShoulderPlates, FrostRing | Blizzard Wyrm |
| | *Frost Egg stand (Lv 95) and Portal_ToAbyss are here* | | | |
| Frozen Crater | **Frost Colossus** (whole server) | Giant Mammoth 80 | FrostCrown, ShoulderPlates, IcicleSpikes, FrostRing | Frost Colossus |

### Abyss Wild (portal opens once The Blizzard Wyrm is calmed)

| Area (Lv) | Monster | Body, Lv | Gear | Recolour |
|---|---|---|---|---|
| 1 Kelp Forest (110) | Kelp Slug | Slug 108 | KelpDrape | Kelp Forest |
| | Reef Piranha | Piranha 112 | BarnaclePatch | Kelp Forest |
| | Bubble Frog | Frog 116 | BubbleHelm | Kelp Forest |
| | **Boss: Old Clamjaw** | Giant Crab 120 | ShellArmour, CoralCrown, BarnaclePatch | Kelp Forest |
| 2 Coral Maze (140) | Coral Jellyfish | Jellyfish 138 | CoralCrown | Coral Maze |
| | Urchin Porcupine | Porcupine 143 | CoralCrown, BarnaclePatch | Coral Maze |
| | Reef Shark | Shark 148 | BarnaclePatch | Coral Maze |
| | *Abyss Egg stand (Lv 140) is here* | | | |
| 3 Sunken Wrecks (175) | Wreck Rat | Rat 172 | BarnaclePatch, KelpDrape | Sunken Wrecks |
| | Barnacle Basilisk | Basilisk 178 | ShellArmour, BarnaclePatch ×2 | Sunken Wrecks |
| | Drowned Raptor | Raptor 184 | KelpDrape, BubbleHelm | Sunken Wrecks |
| | **Boss: The Gloom Angler** | Giant Piranha 185 | AnglerLure, GlowSpots, BarnaclePatch | Glow Trench |
| 4 Glow Trench (215) | Lantern Worm | Worm 212 | AnglerLure | Glow Trench |
| | Sea Cobra | Cobra 218 | GlowSpots | Glow Trench |
| | Glowray | Haloray 224 | GlowSpots | Glow Trench |
| | *Trench Egg stand (Lv 215) is here* | | | |
| 5 Abyss Rift (255) | Abyss Kraken | Kraken 252 | ShellArmour, GlowSpots | Abyss Rift |
| | Deep Sentinel | Sentinel 260 | BubbleHelm, BarnaclePatch | Abyss Rift |
| | Void Starwhale | Starwhale 268 | GlowSpots, KelpDrape | Abyss Rift |
| | **FINAL: The Abyss Sovereign** | Giant Kraken 290 | Final_AbyssSovereignCrown, ShellArmour, GlowSpots ×2 | Abyss Sovereign |
| The Maw (crater) | **Deep Leviathan** (whole server) | Giant Leviathan 200 | CoralCrown, BarnaclePatch, GlowSpots | Deep Leviathan |

Rare drop from The Abyss Sovereign (30%) and Deep Leviathan (15%), per player with kill credit: **Static Egg** = `Abyss_StaticEgg` (a dark egg in offset slices with cyan
and magenta seams, ~3 studs). Do not show the word "Glitched" anywhere; if a label is needed use the scrambled
text the game already uses (`?@$73.gndkx!`).

### Boss looks

- **Snowball Goo** — a huge snow-white blob with a lumpy snow cap and a cyan frost ring on the ground.
- **The Frostbite Hydra** — deep ice-blue hydra, frost crown, a ridge of ice spikes down the back, frost ring.
- **Frost Colossus** — pale frost mammoth, crown of ice spikes, ice pauldrons, back spikes, wide frost ring.
- **The Blizzard Wyrm (FINAL)** — snow-white wyvern with the tall jagged ice crown (cyan heart crystal, horns
  sweeping back), back spikes, ice pauldrons, frost ring. See `1_Concept/Concept_gear_wyrm.png`.
- **Old Clamjaw** — kelp-green giant crab with a ridged shell plate, coral crown and barnacles.
- **The Gloom Angler** — dark navy giant piranha, glowing angler lure hanging in front of its face, glow spots.
- **Deep Leviathan** — deep-blue leviathan with a coral crown, barnacles and glow spots.
- **The Abyss Sovereign (FINAL)** — violet kraken with the coral-and-pearl crown (glowing pearl in a scallop
  shell), shell armour and mint glow spots. See `1_Concept/Concept_gear_sovereign.png`.

### Recolour sets (hex)

Use your existing recolour path (palette swap / variant texture). Primary = main body, Secondary = belly, limbs
and fins, Dark = claws, shells, stripes, Neon = any glowing part. If you only have one tint, use Primary.

| Set | Primary | Secondary | Dark | Neon |
|---|---|---|---|---|
| Frost Shore | `#9ADFFF` | `#DDF6FF` | `#93A7BA` | NeonCyan `#2EF2FF` |
| Pine Drifts | `#F7FCFF` | `#93A7BA` | `#285339` | NeonCyan `#2EF2FF` |
| Ice Caverns | `#39C3E6` | `#9ADFFF` | `#2A3670` | NeonCyan `#2EF2FF` |
| Aurora Fields | `#E8DAFF` | `#7FE0B0` | `#2C1352` | NeonMint `#3DFFB5` |
| Blizzard Peak | `#DCE6EE` | `#9ADFFF` | `#151B3D` | NeonCyan `#2EF2FF` |
| Frost Colossus | `#DCE6EE` | `#9ADFFF` | `#2A3670` | NeonCyan `#2EF2FF` |
| Blizzard Wyrm | `#F7FCFF` | `#9ADFFF` | `#151B3D` | NeonCyan `#2EF2FF` |
| Kelp Forest | `#3F7B54` | `#2EC4B6` | `#285339` | NeonMint `#3DFFB5` |
| Coral Maze | `#FF8B6A` | `#FF8DB6` | `#952352` | NeonPink `#FF3DB8` |
| Sunken Wrecks | `#2E7D78` | `#9A5A3A` | `#2B3E55` | NeonCyan `#2EF2FF` |
| Glow Trench | `#1E2B6C` | `#40287F` | `#101845` | NeonMint `#3DFFB5` |
| Abyss Rift | `#17151C` | `#34303D` | `#101014` | NeonBlue `#3D7BFF` |
| Deep Leviathan | `#1E2B6C` | `#2EC4B6` | `#151B3D` | NeonCyan `#2EF2FF` |
| Abyss Sovereign | `#40287F` | `#2EC4B6` | `#231552` | NeonMint `#3DFFB5` (+ NeonPink spots) |

Optional extra for frozen bosses only: switch on the kit's existing `Trait_Frostbite` parts. Do not use the
`Mutation_Frozen` overlay on enemies (players would read it as a mutation drop).

### Boss gear: how to attach

Every gear piece is modelled for a 1× mutant and its pivot is its attach point. Read the anchor from the kit's
trait part of the same body (every kit has them, hidden), put the gear's pivot there, then scale.

```lua
-- s = the monster's scale (1 for normal monsters, your Giant scale for bosses)
-- anchor = the kit part named below (it exists even when the trait is off)
gear:PivotTo(anchorCFrame)            -- built facing -Z like the body
gear:ScaleTo(s * fit)
```

| Slot | Gear | Anchor point on the kit (body space) | fit |
|---|---|---|---|
| hat (HatAttachment) | Ice_FrostCrown, Ice_SnowCap, Abyss_CoralCrown, Final_BlizzardWyrmCrown, Final_AbyssSovereignCrown | centre of `Trait_Crown`, 20% up from its bottom | clamp(Trait_Crown width / 0.9, 0.6, 1.3) |
| hat | Abyss_BubbleHelm | centre of the head, 10% up from the head's bottom (`Body@Head`) | clamp(max(head width, head height) / 1.6, 0.6, 2.0) |
| back (BodyBackAttachment) | Ice_IcicleSpikes, Abyss_KelpDrape | `Trait_Spikes` (Body): front end, 45% down from its top; the piece runs toward the tail (+Z in Roblox) | clamp(Trait_Spikes length / 1.2, 0.6, 1.6) |
| back | Abyss_ShellArmour | `Trait_Shell` front end, tilted 25° nose-down | clamp(Trait_Shell length / 1.2, 0.6, 1.6) |
| shoulders (NeckAttachment) | Ice_ShoulderPlates | top of `Trait_Armor`, front third | clamp(Trait_Armor width / 1.4, 0.6, 1.6) |
| patch | Abyss_BarnaclePatch, Abyss_GlowSpots | body side (`Body@Body` ±X face, 60% up) turned to face out, or `Trait_Glow` | clamp(body height / 1.6, 0.6, 1.6) |
| face (FaceFrontAttachment) | Abyss_AnglerLure | base of `Trait_UnicornHorn` | 1 |
| ground (RootAttachment) | Ice_FrostRing | body pivot, on the ground | clamp(body footprint / 1.6, 0.8, 2.0) |

Weld gear to the part it sits on (Head / Body) so it follows the walk animation. Gear is cosmetic: CanCollide,
CanTouch and CanQuery false, Massless true.

## Lighting and atmosphere

Apply on the client when the player enters the island (server region → RemoteEvent, or a client region check),
tweened over 1.5 s; restore the Feral Wilds / main preset on leaving. One preset per island, small overrides per
area.

### Frozen Wild

| Lighting | Value | | Atmosphere | Value |
|---|---|---|---|---|
| ClockTime | 15.5 | | Density | 0.36 |
| Brightness | 2.4 | | Offset | 0.12 |
| Ambient | `#6E7FA0` | | Color | `#D8E8F5` |
| OutdoorAmbient | `#A9C4E0` | | Decay | `#8FA8C8` |
| ColorShift_Top | `#E8F4FF` | | Glare | 0.25 |
| ColorShift_Bottom | `#9DB8D6` | | Haze | 1.6 |
| EnvironmentDiffuseScale / SpecularScale | 0.6 / 0.6 | | | |
| ExposureCompensation | 0.1 | | | |
| ColorCorrection | TintColor `#F2F8FF`, Saturation −0.05, Contrast 0.05 | | Bloom | Intensity 0.6, Size 24, Threshold 1.6 |

Area overrides: Ice Caverns — Atmosphere Density 0.42, Color `#BFE3F5`. Aurora Fields — ColorCorrection
TintColor `#EEF0FF`, Atmosphere Color `#D6DDF5`. Blizzard Peak — Density 0.5, Haze 2.4, snow ×2 with wind.

**Snowfall** (client only). One ParticleEmitter on an invisible, anchored, non-colliding part 120 × 1 × 120 that
follows the camera 40 studs above it (update its position every frame or every 0.2 s).

| Property | Value |
|---|---|
| Texture | `particles/Snowflake.png` |
| Rate | High 60, Medium 30, Low 10, Performance 0 (Blizzard Peak: 120 / 60 / 20 / 0) |
| Lifetime | 7–9 |
| Speed | 4–6 (Blizzard Peak 8–12) |
| EmissionDirection | Bottom; SpreadAngle (20, 20) |
| Acceleration | (1.2, −1.5, 0) (Blizzard Peak (6, −2, 0)) |
| Size | 0.15–0.35 (NumberSequence 0.25 ± 0.1) |
| Transparency | 0 → 0.1 at 0.85 → 1 at 1 |
| Rotation / RotSpeed | 0–360 / −40–40 |
| Drag | 0.5 |
| LightEmission / LightInfluence | 0.3 / 0.6 |

### Abyss Wild

| Lighting | Value | | Atmosphere | Value |
|---|---|---|---|---|
| ClockTime | 12 (light from straight above) | | Density | 0.55 |
| Brightness | 1.2 | | Offset | 0 |
| Ambient | `#1F4A66` | | Color | `#1B5A7A` |
| OutdoorAmbient | `#2E6C8A` | | Decay | `#0B2433` |
| ColorShift_Top | `#4FB8D8` | | Glare | 0 |
| ColorShift_Bottom | `#0E2A3C` | | Haze | 2.5 |
| EnvironmentDiffuseScale / SpecularScale | 0.3 / 0.5 | | | |
| ExposureCompensation | −0.1 | | Sky | CelestialBodiesShown false, StarCount 0 |
| ColorCorrection | TintColor `#CFF2FF`, Saturation 0.1, Contrast 0.08 | | Bloom | Intensity 0.9, Size 30, Threshold 1.2 |

Area overrides: Glow Trench — Brightness 0.7, Ambient `#142A4A`, Atmosphere Density 0.62, Color `#12385A`.
Abyss Rift — Brightness 0.5, Ambient `#10162A`, Atmosphere Density 0.68, Color `#0D1B33`, Decay `#05080F`,
ColorCorrection TintColor `#B8D4FF`. The Maw — like Glow Trench.

**Caustic light** (client only). An invisible, anchored, non-colliding part 80 × 0.2 × 80 that follows the
player 0.1 studs above the sea floor, with a `Texture` on Face Top: `particles/Caustics.png`, StudsPerTileU/V 24,
Color3 (0.6, 1, 0.95), Transparency 0.75. Scroll OffsetStudsU/V slowly (0.5 studs/s). High: two textures
scrolling different ways (second at StudsPerTile 37, Transparency 0.85). Medium: one. Low / Performance: off.

**Bubbles.** ParticleEmitter on every `Abyss_BubbleVent_Emitter` and `Abyss_RiftVent_Emitter` part; enable
only within 120 studs of the camera.

| Property | Vent bubbles | Ambient (camera-following, like snow) |
|---|---|---|
| Texture | `particles/Bubble.png` | `particles/Bubble.png` |
| Rate | High 6, Medium 3, Low 1, Performance 0 | High 8, Medium 4, Low 0 |
| Lifetime | 4–6 | 6–8 |
| Speed | 3–6, EmissionDirection Top, SpreadAngle (10, 10) | 1–2, Top, SpreadAngle (180, 180) |
| Acceleration | (0, 2, 0) | (0, 0.5, 0) |
| Size | 0.25–0.6 | 0.1–0.25 |
| Transparency | 0.2 → 1 at the end | 0.4 → 1 |
| Drag / LightEmission | 0.8 / 0.2 (Rift vents: Color `#3D7BFF`, LightEmission 0.6) | 0.5 / 0.2 |

**Kelp sway**: tween `Abyss_KelpStalk` ±4° about its base over 3–4 s (sine, random phase), client only, only
within 150 studs.

## Reduced Motion and no flashing

- Nothing flashes. Glows (lamps, the angler bulb, glow spots, portals) may pulse at most once per second, as a
  smooth sine, ±30% brightness. No strobe when a boss spawns or is calmed; a boss arrives with a slow fade-in.
- Portal unlock: the `__Open` parts fade in over 1.5 s. No screen flash.
- Reduced Motion on: snowfall at 30% rate, no Blizzard Peak gusts (use the normal snow); ambient bubbles off,
  vent bubbles at half rate; caustic textures still (no scroll); kelp sway off; FrostRing does not spin; glow
  pulses off (steady glow); camera shake off.
- Performance mode / Low graphics: snow 0–10, caustics off, bubbles only on the nearest vents. Atmosphere and
  ColorCorrection stay (they are cheap).

## Renders

| File | What |
|---|---|
| `1_Concept/Concept_frozen_overview.png` | Frozen Wild from above (snowfall, fog) |
| `1_Concept/Concept_frozen_pines.png` | Pine Drifts toward the Ice Caverns gate, with monsters |
| `1_Concept/Concept_frozen_peak.png` | Blizzard Peak: the Wyrm's arena and Portal_ToAbyss (locked) |
| `1_Concept/Concept_gear_wyrm.png` | The Blizzard Wyrm in its arena, wearing its gear |
| `1_Concept/Concept_Portal_ToAbyss_LockedVsOpen.png` | the same portal locked and open |
| `1_Concept/Concept_abyss_overview.png` | Abyss Wild from above (fog, caustics, light shafts, bubbles) |
| `1_Concept/Concept_abyss_reef.png` | Coral Maze with monsters |
| `1_Concept/Concept_abyss_rift.png` | Abyss Rift: the Sovereign's arena |
| `1_Concept/Concept_gear_sovereign.png` | The Abyss Sovereign wearing its gear |

The renders show the intended mood. In Roblox the look comes from the presets above, not from these images.

## Rebuild

```
nice -n 5 <blender-python> Update_v0.6/2_Islands/tools/build_v06.py --modules v06_frost,v06_abyss,v06_portals,v06_gear \
    --render --res 512 --samples 24 --manifest OUT/manifest_raw.json --out OUT
python tools/finalize_kit.py OUT Update_v0.6/2_Islands
<blender-python> tools/render_portal_states.py previews/states
python tools/make_sheets.py .          python tools/make_island_maps.py 2_Maps
python -c "import sys; sys.path.insert(0,'tools'); import islands_layout as IL; IL.write_json('4_Placement')"
nice -n 5 <blender-python> tools/assemble_islands.py --island FrozenWild --out 1_Concept      (and AbyssWild)
```
