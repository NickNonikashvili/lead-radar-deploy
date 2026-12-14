# World models

Every model in the world redesign kit. Sizes are in studs (width x depth x height, the front is the depth side facing -Z). **Parts** lists the named parts the game code can reach (each is a separate MeshPart in the import); everything else is one mesh per material.

Total: **134 models**, placed **1044** times on the three islands (plus the lab add-ons, which players place).

## W2_Hub

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Hub_HelixTower` | 26 x 26 x 88.8 | 14182 | 1 | `_Helix` | The island's landmark: a glass seed-vault drum at the base, a tapered graphite spire wrapped in a DNA helix, and a big glass seed on a crown of ribs. Top deck at 66 studs. |
| `Hub_SpawnPad` | 12.4 x 14 x 0.9 | 1016 | 3 | - | Spawn / arrival pad: a low hex pad with a cyan ring and a DNA inlay. |
| `Hub_QuestBoard` | 9.4 x 2.5 x 7.4 | 3568 | 1 | `_Board` | Quest Board: a graphite frame with a screen, a small canopy and pinned job cards. |
| `Hub_Gateway` | 46.1 x 9 x 23.4 | 12172 | 1 | `_PortalSim`, `_PortalWilds`, `_SignSim`, `_SignWilds` | Gateway: one frame with two portal rings (Mutant Simulator on the left, Feral Wilds on the right), name boards above each. |
| `Climb_Pad` | 14.1 x 4.4 x 4.4 | 692 | 7 | - | Sky Climb: round step, 4.2 across, on a bracket arm that reaches 11.9 studs back to the tower (towards the step's right, local -X). Walking surface 3 studs above the pivot. |
| `Climb_Beam` | 14.8 x 7.1 x 4.4 | 440 | 6 | - | Sky Climb: narrow beam step, 7 long and 1.6 wide, on a bracket arm that reaches 13.9 studs back to the tower (local -X). Walking surface 3 studs above the pivot. |
| `Climb_Ledge` | 15.1 x 3.5 x 4.7 | 832 | 6 | - | Sky Climb: wide ledge, 6 x 3.4, a rest stop, on a bracket arm that reaches 11.9 studs back to the tower (local -X). Walking surface 3 studs above the pivot. |
| `Hub_DailyChest` | 4.3 x 3.4 x 3.1 | 388 | 1 | `_Lid` | The Sky Climb reward chest on the tower deck: graphite and brass, glowing seams. |

## W2_Home

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Home_Lab` | 47.4 x 35.3 x 15 | 11404 | 6 | `_Bay1`, `_Bay2`, `_Bay3`, `_DexSpot`, `_Door`, `_Nest1`, `_Nest2`, `_Nest3`, `_Sign` | Player lab: a greenhouse lab with a glass barrel roof. 46 x 28 studs, 15 tall. Inside: 3 splicer bays on the back wall, a Dex niche on the left, 3 incubator nests on the right, back door to the garden. |
| `Home_Splicer` | 10.8 x 6.8 x 10.9 | 6004 | - | `_Button`, `_Core`, `_Helix`, `_PodL`, `_PodR`, `_Screen` | The splicer machine (one per bay): two glass pods feed a tall glass core with a DNA helix on top. Parts: _PodL, _PodR, _Core, _Helix, _Screen, _Button. |
| `Home_DexTerminal` | 4.6 x 3.1 x 7.7 | 2144 | - | `_Screen` | Mutant Dex terminal: a console with a big screen and a hologram projector on top. Part _Screen. Replaces the old cartoon head. |
| `Home_Incubator` | 3.5 x 3.6 x 3.3 | 1688 | - | `_Egg`, `_Glass`, `_Glow`, `_Screen` | Egg incubator (3 per lab, on the nests): a glass dome on a warm base with a timer screen. Parts: _Egg (where the egg sits), _Glass, _Screen, _Glow. |
| `Home_Pedestal` | 6.3 x 6.3 x 2.5 | 1880 | 6 | `_Plate`, `_Ring`, `_Spot` | Front-yard pedestal for the owner's best mutant: a round stepped plinth with a name plate. Parts: _Spot (top: the code stands the mutant here), _Plate (SurfaceGui), _Ring. |
| `Home_GardenWall` | 8.3 x 1.3 x 2.9 | 756 | 120 | - | Garden wall segment, 8.25 long, 2.6 high: a low concrete wall with a moss top and a glow strip, low enough to see the mutants over it. Built along X. |
| `Home_GardenPost` | 1.9 x 1.9 x 3.9 | 604 | 12 | - | Garden wall corner / gate post: a square pillar with a glowing cap, 3.6 tall. |

## W2_LabAddons

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Feed_NectarBox` | 4.3 x 3 x 3.4 | 1184 | - | `_Food` | Nectar Box (feeding box tier 1): a timber planter box with nectar flowers and a small sipping tap. Part _Food (the nectar the code fills/empties). 4 x 3. |
| `Feed_GrowthTrough` | 6 x 2.7 x 3.4 | 652 | - | `_Food` | Growth Trough (tier 2): a long steel trough of green growth mash on legs, with a hopper. Part _Food. 6 x 2.6. |
| `Feed_MutagenBarrel` | 4 x 3 x 3.7 | 932 | - | `_Food` | Mutagen Barrel (tier 3): a tapped barrel of glowing mutagen in a steel cradle with a drip bowl. Part _Food (the glass gauge). 3.6 x 3. |
| `Feed_GiantChow` | 5 x 6.2 x 6.8 | 1296 | - | `_Food` | Giant Chow (tier 4, for big mutants): a chunky hopper silo pouring into a wide bowl. Part _Food. 5 x 5, 6 tall. |
| `Upgrade_IncomeAmplifier` | 3.6 x 3.6 x 6.3 | 1560 | - | `_Core`, `_Ring` | Income Amplifier: a coil tower with a spinning brass ring and a gold core. Parts _Ring (may spin slowly), _Core. |
| `Upgrade_LootMagnet` | 3.6 x 3.6 x 5.1 | 748 | - | `_Glow`, `_Head` | Loot Magnet: a horseshoe magnet dish on a swivel post. Parts _Head (may turn slowly), _Glow. |
| `Upgrade_PetTrainer` | 3.6 x 3.6 x 4.5 | 484 | - | `_Belt`, `_Screen` | Pet Trainer: a small treadmill pad with a coach screen arm. Parts _Belt, _Screen. |
| `Upgrade_NestWarmer` | 3.6 x 3.6 x 5.1 | 720 | - | `_Lamp` | Nest Warmer: a heat lamp hood over a straw nest ring. Parts _Lamp (glow). |
| `LabDecor_FlowerPatch` | 3.7 x 3.9 x 2.3 | 1300 | - | - | Flower Patch: a low bed of mutant flowers in a concrete edge. 4 x 4. |
| `LabDecor_GlowFern` | 3.6 x 3.9 x 2.2 | 1396 | - | - | Glow Fern: a fern clump with glowing tips. 3 across. |
| `LabDecor_LabBench` | 5 x 2 x 3.6 | 612 | - | - | Lab Bench: a steel bench with flasks, a microscope and a little goo jar. 5 x 2. |
| `LabDecor_GooLily` | 4.5 x 4.4 x 0.8 | 796 | - | - | Goo Lily: a little goo pond with glowing lily pads. 4 across. |
| `LabDecor_LampPost` | 3 x 1.5 x 5.2 | 780 | - | `_Light` | Lamp Post (garden): a short twin-pod lamp, 6 tall. Part _Light. |
| `LabDecor_GiantMushroom` | 5.1 x 5.2 x 6 | 1120 | - | - | Giant Mushroom: a purple cap mushroom with glowing gills, 6 tall. |
| `LabDecor_MutantTree` | 6.3 x 6.7 x 7.9 | 1944 | - | - | Mutant Tree: a small spiral-trunk tree with pod fruit, 7 tall. |
| `LabDecor_CrystalRock` | 2.7 x 2 x 3.6 | 142 | - | - | Crystal Rock: a basalt rock with cyan crystals. 3 across. |
| `LabDecor_TreasurePillar` | 2.2 x 2.2 x 5.5 | 428 | - | - | Treasure Pillar: a short bone-and-brass column with a glowing gem, 5 tall. |
| `LabDecor_GooFountain` | 5 x 5 x 3.8 | 664 | - | `_Goo` | Goo Fountain: a round two-tier fountain with green goo. Part _Goo (may bob gently; Reduced Motion keeps it still). 5 across. |

## W2_Street

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Street_Lamp` | 4.2 x 1.8 x 10.2 | 1732 | 16 | - | Street lamp: a hooked graphite stalk with a glowing glass pod. 10 tall. |
| `Street_Bench` | 5.9 x 1.9 x 2.5 | 768 | 4 | - | Bench: a concrete base with timber slats and a moss tuft. 6 x 2. |
| `Street_Planter` | 6.9 x 6.9 x 3.8 | 2092 | 4 | - | Planter: a round concrete planter with a glow fern and moss. 7 across. |
| `Street_Signpost` | 4.2 x 1.5 x 7.1 | 416 | 3 | `_Arm1`, `_Arm2`, `_Arm3` | Signpost: a post with three blank arrow boards. Parts _Arm1.._Arm3 (SurfaceGui: the code writes a district on each and turns it to point the way). |
| `Street_Bollard` | 1.1 x 1.1 x 2.2 | 348 | 14 | - | Bollard: a short graphite post with a glow band. Marks lane edges. 2.2 tall. |
| `Street_Railing` | 12 x 0.8 x 3 | 276 | 4 | - | Railing: a 12-stud segment of graphite railing with a verdigris top rail and a low glow strip. Built along X. |

## W2_Flora

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Flora_GlowTree` | 14.8 x 14.4 x 16.6 | 3004 | 4 | - | Glow tree: a twisted trunk, an umbrella of dark fronds and hanging glowing pods. About 15 tall. |
| `Flora_PodTree` | 8 x 8 x 11.7 | 2456 | 12 | - | Pod tree: a fat bottle trunk with clusters of big glowing seed pods. About 11 tall. |
| `Flora_SpireTree` | 5.5 x 5.4 x 15 | 670 | 12 | - | Spire tree: a tall narrow conifer-like stack of dark fronds with glowing tips. About 14 tall, 6 across. |
| `Flora_CapMushroom` | 5.4 x 4.6 x 6.9 | 1980 | 17 | - | Cap mushrooms: a cluster of three purple-cap mushrooms with glowing gills. Up to 6 tall. |
| `Flora_Fern` | 3.6 x 4.1 x 2.4 | 1356 | 11 | - | Fern: a big fern clump, 2.5 tall, 4 across. |
| `Flora_Bush` | 4.2 x 3.5 x 2.6 | 964 | 25 | - | Bush: a rounded mossy bush with a few glowing berries. 4 across, 2.5 tall. |
| `Flora_GrassClump` | 2.4 x 1.9 x 2 | 84 | 2 | - | Grass clump: tufts of tall grass blades. 3 across. |
| `Flora_Reeds` | 2.7 x 2.8 x 3.6 | 536 | 18 | - | Reeds: shore reeds with seed heads, 3.5 tall. 4 across. |

## W2_Props

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Rock_Boulder` | 4.3 x 4.1 x 3 | 420 | 65 | - | Boulder: a faceted basalt boulder with moss on top. 4 across. |
| `Rock_Cluster` | 4.1 x 3.2 x 1.7 | 360 | 76 | - | Rock cluster: three low stones. 5 across. |
| `Rock_Cliff` | 11.3 x 10 x 17 | 2020 | 37 | - | Sea cliff chunk for the north coast: a stack of basalt columns rising from the water (base 8 below the ground) to 10 above, mossy on top. 14 across. |
| `Rock_Ridge` | 29.4 x 9.3 x 15.2 | 1780 | 36 | - | Rock ridge segment for the Feral Wilds borders: a 26-long, 12-high jagged basalt wall nobody can climb over. Built along X. |
| `Prop_LostSpecimen` | 1.6 x 1.6 x 2.3 | 604 | 20 | `_Glow` | Lost Specimen (hidden collectible): a small glowing jar with a curled mutant shadow inside. Part _Glow. 2.3 tall. |
| `Prop_Meteor` | 6.1 x 4.8 x 4.6 | 298 | - | `_Glow` | Meteor (falls on the island lawns during a meteor shower): a dark rock with glowing orange cracks. Part _Glow. 5 across. |
| `Prop_MeteorCrater` | 10.2 x 10.2 x 1.5 | 392 | - | - | Meteor landing mark: a shallow scorched ring with glowing shards, 10 across. Shown under a landed meteor, then fades. |

## W2_Market

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Market_Hall` | 60 x 36.1 x 15.6 | 10932 | 1 | `_Header`, `_Sign1`, `_Sign2`, `_Sign3`, `_Sign4` | Mutant Market: one covered hall, 60 x 36, open front with five columns, a sawtooth roof with glass faces looking out over the square. Four empty bays (counters are separate models). Parts: _Header, _Sign1..4 (SurfaceGui). |
| `Market_SpecimenCounter` | 11 x 4.9 x 6.9 | 3588 | 1 | `_Screen`, `_Slot1`, `_Slot2`, `_Slot3` | Specimen Shop counter, 11 x 5: three glass display tubes in front (live stock stands on _Slot1..3), counter behind, screen on posts. Replaces the jar counter. |
| `Market_FoodCounter` | 11 x 4.3 x 5.8 | 3244 | 1 | `_Screen` | Food Market counter, 11 x 5: tilted produce crates on the front, feed sacks on the counter, screen on posts. |
| `Market_DealerBooth` | 11 x 3.2 x 6 | 1316 | 1 | `_Pad`, `_Screen` | Mutant Dealer booth, 11 x 5: brass balance scale, an appraisal pad on the counter (_Pad: the mutant being priced stands here), screen on posts. |
| `Market_Recycler` | 10.8 x 5.1 x 9.1 | 4828 | 1 | `_Hopper`, `_Screen` | DNA Recycler, 11 x 5: hopper on top (_Hopper: mutants go in here), a helix coil in a glass column, output tray at the front right, screen on the body. |
| `NPC_Shopkeeper` | 2.9 x 2.5 x 6.5 | 3280 | 1 | `_Face` | The market's vendor robot (replaces the crowned Blob): bone body on one wheel, round screen face (_Face: SurfaceGui for the animated face), verdigris visor and apron, two arms, antenna. About 6 tall. |

## W2_Lucky

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Lucky_Pavilion` | 41.6 x 41.6 x 13.8 | 9792 | 1 | - | Lucky Pavilion, round, 42 across: a low platform, 8 slim columns, a ring roof of gold glass with an open centre (the Wheel rises through it). Kiosks and Wheel are separate models. |
| `Lucky_Wheel` | 13.4 x 5.3 x 16.9 | 5644 | 1 | `_Button`, `_Disc`, `_Pointer` | Mutant Wheel, 15 x 6, 16 tall: a big upright prize wheel on an A-frame. Parts: _Disc (spins about its local Y axis), _Pointer (top), _Button (the spin button, front right). |
| `Lucky_StoreKiosk` | 5.8 x 4 x 9.2 | 894 | 1 | `_Screen` | Robux Store kiosk, 6 x 4: screen (_Screen) under a pink gem. |
| `Lucky_CodesKiosk` | 5.8 x 3.8 x 9.4 | 1388 | 1 | `_Screen` | Codes kiosk, 6 x 4: screen (_Screen) under a keypad. |
| `Lucky_GiftKiosk` | 5.8 x 3.9 x 8.9 | 1392 | 1 | `_Screen` | Gift / Trade kiosk, 6 x 4: screen (_Screen) under a wrapped gift. |
| `Lucky_VIPLounge` | 20 x 16 x 11 | 6284 | 1 | `_Rope` | VIP Room, 20 x 16: a small lounge with velvet panels, brass trim and a gold glass front. Velvet rope across the door (_Rope: hide it for VIP owners). Replaces the gold statue. |

## W2_Fame

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Fame_Colonnade` | 61.6 x 16.3 x 16.8 | 10084 | 1 | `_Header` | Hall of Champions, 62 x 18: a curved colonnade opening toward the square, nine bone columns, a continuous roof, banner niches on the back wall. Part: _Header (SurfaceGui). |
| `Fame_Leaderboard` | 14 x 2.8 x 13.9 | 1556 | 1 | `_Board` | Leaderboard, 14 x 3: a tall board on two legs (_Board: SurfaceGui), purple trim, small trophy on top. |
| `Fame_PrestigePortal` | 11.2 x 11.2 x 11.8 | 3910 | 1 | `_Swirl` | Prestige Portal, round, 12 across: a ring portal on a stepped plinth. Part: _Swirl (the portal face; may turn slowly, still in Reduced Motion). |
| `Fame_ShowcasePedestal` | 5 x 5 x 3.1 | 1384 | 10 | `_Plate`, `_Spot` | Showcase pedestal (10 in an arc): a top-10 mutant stands on _Spot; its name goes on _Plate (SurfaceGui, front). |

## W2_Dock

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Dock_Pier` | 7.9 x 18 x 11.2 | 3100 | 3 | - | Pier segment, 8 x 18 (laid end to end): timber deck, deck top 2.4 above the origin, piles down to -6, rope rails both sides. |
| `Dock_PierEnd` | 15.9 x 9.9 x 14.4 | 4896 | 1 | - | Pier end, 16 x 10: a wider platform at the end of the pier (the pier joins its back edge), same deck height, rope rails, a lantern post, a coil of rope. |
| `Dock_BaitShack` | 9 x 7 x 8.9 | 2856 | 1 | `_Board` | Bait shack, 9 x 7: timber shack with a serving window, rod rack, bait cooler, the fish log board (_Board: SurfaceGui) and a blue neon fish sign. |
| `Dock_FishingSpot` | 5.3 x 5.3 x 2.2 | 1808 | 4 | `_Bobber` | Fishing spot marker, floats on the sea (origin = water level): a ring buoy with a small blue light, ripple rings, and the bobber (_Bobber) in the middle. |

## W2_Hatch

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Hatch_Sprout` | 11 x 9 x 10.9 | 4528 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Sprout stand: timber and leaves. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |
| `Hatch_Bloom` | 11 x 9 x 10.9 | 3852 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Bloom stand: a fan of rose petals. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |
| `Hatch_Toxic` | 11 x 9 x 10.9 | 4020 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Toxic stand: graphite canopy, toxic barrels, green drips. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |
| `Hatch_Gilded` | 11 x 9 x 10.9 | 3572 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Gilded stand: a brass vault canopy, gold coins. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |
| `Hatch_Glacier` | 11 x 9 x 10.9 | 2492 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Glacier stand: an ice canopy with icicles and crystals. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |
| `Hatch_Void` | 11 x 9 x 10.9 | 2824 | 1 | `_Egg1`, `_Egg2`, `_Egg3`, `_Sign` | Egg stand, 11 x 9. Void stand: a dark canopy dotted with tiny lights, purple glass. Three egg cradles on the counter (_Egg1..3: the game puts the eggs there), sign board above (_Sign: SurfaceGui), pink neon stand line. |

## W2_Zone

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Zone_Gate` | 16.8 x 4 x 12.9 | 2852 | 6 | `_Barrier`, `_Lamp1`, `_Lamp2`, `_Sign` | Level gate at a bridge head: two pylons and a lintel, 16 x 4, 12 tall. The energy curtain (Zone_Gate_Barrier) hides for players who unlocked the zone; the code writes the zone name and level on Zone_Gate_Sign and can recolour the two lamps. |
| `Zone_Kiosk` | 3.7 x 2.6 x 7.5 | 912 | 5 | `_Screen` | Zone kiosk: a small terminal (upgrades / teleport) with a tilted screen (Zone_Kiosk_Screen). 4 x 3, 6 tall. |
| `Zone_Bridge` | 8.6 x 20 x 11.7 | 3196 | 11 | - | Bridge segment, 10 x 20, laid along Y. The deck is 0.6 up at both ends (flat there, so segments line up end to end) and rises to 1.2 in the middle. A pier under the middle reaches 8 studs below the deck. |
| `Zone_Beacon` | 21.1 x 16.2 x 45.9 | 3356 | 1 | `_Crystal` | The Beacon: a basalt sea stack in the middle of the Simulator ring, rising from 10 below the waterline to 33 tall, with a glowing cyan crystal cluster on top (Zone_Beacon_Crystal). Seen from every zone. |

## W2_SimDecor

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Crystal_Spire` | 5.2 x 4.2 x 10.1 | 210 | 11 | - | Crystal Field: a tall cyan crystal shard on a rock, 9 tall. |
| `Crystal_Cluster` | 5.8 x 5.1 x 5 | 326 | 11 | - | Crystal Field: a low cluster of cyan crystals, 4 tall. |
| `Crystal_Arch` | 15.3 x 5.8 x 16.9 | 1400 | 1 | - | Crystal Field landmark: a natural rock arch crusted with cyan crystals, 16 tall. Players walk through it along Y (7 wide, 11 clear). |
| `Goo_Mangrove` | 5.4 x 5.4 x 10.3 | 3032 | 8 | - | Goo Marsh: a mangrove on stilt roots over a goo puddle, dripping glowing goo. 9 tall. |
| `Goo_BubblePool` | 6 x 5.5 x 1 | 1868 | 7 | - | Goo Marsh: a flat goo pool in a ring of mossy stones with glowing bubbles. Mostly at ground level (under 1.5 tall). |
| `Goo_Stalk` | 5.1 x 3.7 x 9.3 | 1698 | 7 | - | Goo Marsh: three tall goo stalks with glowing bulbs, on a goo mound. 8 tall. |
| `Vault_Column` | 4.6 x 4.6 x 6.4 | 884 | 11 | - | Treasure Vault: a broken sandstone column with a gold band and a fallen drum. 6 tall. |
| `Vault_GoldHeap` | 4.8 x 5.1 x 3 | 1376 | 11 | - | Treasure Vault: a heap of gold coins with a goblet and a gem. 3 tall. |
| `Vault_Idol` | 11 x 8 x 14 | 3844 | 1 | - | Treasure Vault landmark: a big abstract sandstone mask on a stepped plinth, gold crest and glowing gold eyes. About 14 tall. |
| `Frost_IcePine` | 4.8 x 4.8 x 9.4 | 462 | 8 | - | Frozen Mine: a frosted pine with snow caps and icicles. 9 tall. |
| `Frost_IceSpire` | 4.4 x 4.1 x 8.8 | 380 | 7 | - | Frozen Mine: a slim, pale ice spire with snow drifts at its foot. 8 tall. |
| `Frost_MineCart` | 3.7 x 6 x 4 | 1160 | 7 | - | Frozen Mine: an old mine cart on a short piece of track, loaded with ore and ice crystals. 3.5 tall, track along Y. |
| `Rift_Monolith` | 12.5 x 13.5 x 16.5 | 1558 | 1 | - | Cosmic Rift landmark: a tall dark monolith with glowing rune lines and a floating rune ring around it. 16 tall. |
| `Rift_FloatRock` | 3.1 x 2.8 x 8.1 | 1078 | 11 | - | Cosmic Rift: a rock floating 4 studs up over a small shard, tied to it by a glow beam. 8 tall. |
| `Rift_StarPlant` | 3.4 x 3.2 x 4.4 | 1780 | 11 | - | Cosmic Rift: an alien plant of curling purple stems with glowing bulbs. 5 tall. |
| `Chest_Torch` | 2.1 x 2.1 x 6.9 | 1004 | 6 | - | Chest Island: a brass brazier on a graphite post with a magenta flame. 6 tall. |
| `Chest_Banner` | 3.3 x 1.6 x 9.8 | 742 | 6 | - | Chest Island: a magenta cloth banner with a gold border and key emblem, on a graphite pole. 9 tall. |
| `Chest_Ring` | 10.2 x 2.1 x 3.8 | 480 | 12 | - | Chest Island: one straight segment of the low arena wall around the Mega Chest, 10 x 2, 3 tall. The layout sets 12 of them around a circle. |

## W2_Smash

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Smash_Crystal` | 3.3 x 3.3 x 4.1 | 190 | 12 | - | Breakable (Crystal Field): a cyan crystal cluster on a rock. 3.5 tall. |
| `Smash_BigCrystal` | 6 x 5 x 7.4 | 774 | 4 | - | Breakable (Crystal Field): a big crystal cluster. 6 tall. |
| `Smash_GooPod` | 3.7 x 3.8 x 3.8 | 974 | 12 | - | Breakable (Goo Marsh): a veined goo pod on a puddle, glowing spots. 3.5 tall. |
| `Smash_GooMound` | 4.8 x 4.4 x 4.2 | 1206 | 4 | - | Breakable (Goo Marsh): a big goo mound with three pods. 4.5 tall. |
| `Smash_CoinPile` | 4 x 3.9 x 2.4 | 788 | 12 | - | Breakable (Treasure Vault): a pile of gold coins with a glinting coin. 3 tall. |
| `Smash_VaultChest` | 3.9 x 2.8 x 2.6 | 648 | 4 | - | Breakable (Treasure Vault): a small timber chest with gold bands and a glowing keyhole, on spilled coins. 3 tall. |
| `Smash_IceShard` | 4.1 x 3.6 x 4.8 | 230 | 12 | - | Breakable (Frozen Mine): angular ice shards on a snow drift. 4.5 tall. |
| `Smash_FrostGeode` | 3.3 x 4.6 x 3.2 | 400 | 4 | - | Breakable (Frozen Mine): a frosted rock geode cracked open at the front, ice crystals showing inside. 3.5 tall. |
| `Smash_StarShard` | 3.5 x 2.9 x 5.6 | 178 | 12 | - | Breakable (Cosmic Rift): a deep-blue cosmic shard (a twisted bipyramid) with small satellite shards and glowing chips. 5 tall. |
| `Smash_VoidGeode` | 3.9 x 4.1 x 4.3 | 240 | 4 | - | Breakable (Cosmic Rift): a dark obsidian geode split in two, purple crystals bursting up from the cleft. 4 tall. |
| `Smash_MegaChest` | 12 x 9 x 11.7 | 2244 | 1 | `_BarMount`, `_Lid` | Chest Island: the huge shared chest (1.2M health), 12 x 9, 10 tall. Lid (Smash_MegaChest_Lid) hinges at the back top edge; the health bar goes on Smash_MegaChest_BarMount above it. |

## W2_Wilds

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Wild_AreaGate` | 17.6 x 4.3 x 13.6 | 5640 | 5 | `_Barrier`, `_Lamp1`, `_Lamp2`, `_Sign` | Level gate in a ridge gap: two basalt pylons with timber posts, a lashed log lintel, a bone crest, a blank sign board (the code writes the level) and a glowing barrier curtain the code hides when the player has the level. 18 x 5, about 13 tall. |
| `Wild_ArrivalSign` | 10 x 2.5 x 9.3 | 1768 | 1 | `_Board` | Arrival map board: a big blank board (the code draws the five areas with their levels; names left blank) in a timber frame under a mossy plank roof. 10 x 3. |
| `Wild_EggStand` | 10 x 7.7 x 7.9 | 5200 | 2 | `_Egg1`, `_Egg2`, `_Egg3`, `_Lamp1`, `_Lamp2`, `_Sign` | Rugged egg stand (Mythic and Chromatic egg stands): a stacked-rock plinth, three claw cradles with egg spots, a blank sign and two tusk arches with lamps the code recolours. 10 x 8. |
| `Wild_Arena_BigGoo` | 37.2 x 37.2 x 4.3 | 3876 | 1 | `_Spawn` | Boss arena (Lv. 5 area): a slightly sunken sand floor ringed by half-buried rocks and driftwood with three wide openings, goo puddles, and a spawn disc in the middle. Circle 19. |
| `Wild_Arena_Abomination` | 37.2 x 37.2 x 5 | 3176 | 1 | `_Spawn` | Boss arena (Lv. 20 area): a cracked dark basalt floor with glowing orange cracks, a broken rock ring with three openings, vents, and a spawn disc. Circle 19. |
| `Wild_Arena_Colossus` | 78.7 x 78.2 x 20.8 | 8084 | 1 | `_BarMount`, `_Spawn` | World-boss crater in the island centre: a big round basalt floor with glowing cracks, a low stepped rim (2 tall, players see in) with four wide openings (the main one at the front, towards the causeway), four tall bone-and-rock pylons with ember tips at the diagonals, and a tusk arch over the north opening carrying a blank board for the health bar. Circle 40. |

## W2_WildsDecor

| Model | Size | Triangles | Placed | Parts for code | What it is |
|---|---|---|---|---|---|
| `Shore_Palm` | 6.1 x 6.1 x 11.3 | 1624 | 11 | - | Curved palm on a sand mound, with a glowing fruit. About 11 tall. |
| `Shore_Driftwood` | 5.7 x 4.2 x 1.7 | 702 | 11 | - | Pile of bleached driftwood with seaweed and a pebble. Low. |
| `Shore_TidePool` | 6.3 x 6.8 x 1.1 | 584 | 11 | - | Rock pool: a ring of flat rocks around clear water with a small glowing anemone. Ground level. |
| `Jungle_Giant` | 7 x 7.8 x 15 | 2918 | 18 | - | Giant jungle tree: buttress roots, a thick trunk, a broad layered canopy and hanging vines with glowing pods. About 16 tall. |
| `Jungle_Vines` | 6.6 x 6.6 x 4.4 | 2084 | 9 | - | Broken stump draped in vines with glowing pods and big leaves. About 4 tall. |
| `Jungle_Fern` | 6.8 x 6.9 x 3.5 | 1130 | 10 | - | Big fern clump with two curled fiddleheads. About 2.6 tall. |
| `Ember_Rock` | 6.2 x 5.8 x 5.6 | 456 | 22 | - | Jagged basalt shards with glowing orange veins and cracks. About 5 tall. |
| `Ember_Vent` | 6.5 x 6.2 x 2.7 | 472 | 11 | - | Volcanic vent: a faceted basalt cone with a glowing crater and cracks down its sides. About 2.6 tall. |
| `Ember_LavaPool` | 6.7 x 7 x 0.7 | 416 | 11 | - | Glowing lava pool with floating crust and a rim of dark rocks. Ground level. |
| `Bog_Tree` | 5.3 x 5.6 x 10.1 | 1844 | 22 | - | Twisted dead bog tree with hanging moss and glowing toxic shelf fungus. About 9 tall. |
| `Bog_Stalk` | 5.3 x 4.2 x 7.9 | 2300 | 11 | - | Three tall purple-capped stalks with glowing toxic undersides and spots, on a bog mound. About 8 tall. |
| `Bog_Bubbles` | 6 x 6.5 x 1.8 | 1448 | 11 | - | Flat toxic puddle with glowing bubbles, a mud rim and dead reeds. Ground level. |
| `Storm_Crystal` | 5.5 x 4.7 x 7.5 | 512 | 22 | - | Dark blue crystal spires with electric-blue glowing cores. About 7 tall. |
| `Storm_Rock` | 4.9 x 3.8 x 4.1 | 400 | 11 | - | Dark rock with dark blue crystal growth and glowing tips. About 3.5 tall. |
| `Storm_Rod` | 4.1 x 3.5 x 11.9 | 448 | 11 | - | Natural lightning-rod spire: stacked dark rock with glowing blue veins and a crown of glowing prongs. About 12 tall. |

