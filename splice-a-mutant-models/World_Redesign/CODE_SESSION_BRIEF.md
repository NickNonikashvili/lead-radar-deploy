# Code-session brief: World Redesign

For the game-code Claude session. As you asked, this is specs, art and numbers only, with no code patches:
your module names are yours. The owner wants the whole map redesigned because it feels crowded. The UI and
the mutants don't change. The design and its reasons are in `World_Redesign.md`; this file is what you need
to build it.

## 1. What you get

| Path | What it is |
|---|---|
| `3_Models/fbx/W2_*/<Model>.fbx` | The world kit: one FBX per model, grouped by category |
| `3_Models/previews/icons/<Model>.png` | 512 px transparent pictures of each model (handy for a build list, or for signs) |
| `3_Models/textures/Palette_Normal.png` | The shared palette texture (see 2.2) |
| `3_Models/MODELS.md` | Every model: size, triangles, the named parts you can script, and what it is |
| `4_Placement/placement.json` (+ `.csv`) | Every placed model: id, island, district, model, x / y / z, yaw |
| `4_Placement/floors.json` | Island outlines (coast polygons) and the paved floors |
| `4_Placement/zones.json` | Gardens, breakable fields, enemy areas, meteor lawns |
| `5_Tools/ImportFixup.lua` | The command-bar fixer from v0.3, regenerated with the new colours |
| `2_Maps/*.png` | Top-down maps to check your build against |
| `1_Concept/*.png` | How it should look |

## 2. Importing

### 2.1 Models
- Every model is built like the v0.3 kits:
  - the pivot is at the bottom centre
  - the front faces −Z
  - part names carry `__Neon_<Colour>` and `__Glass_<Colour>_<NN>` for the material
- Import with the 3D Importer, select the models, then run `5_Tools/ImportFixup.lua` in the command bar.
  It sets Neon, Glass, SmoothPlastic and the palette colours, and turns shadows off on glass and neon.
- If a model comes in facing +Z, they all will (they share one export): add 180° in your placement code
  once instead of re-exporting.
- Parts named `<Model>_<Role>` (for example `Zone_Gate_Barrier`) are separate MeshParts so you can script
  them. The list is in section 5 and in `MODELS.md`.

### 2.2 The palette texture
The world uses 28 new colours (Slab, Graphite, Panel, Verdigris, Moss, Basalt, Shore, Timber, Frond, Brass,
GlassGreen, …). They live in cells of the same 16 × 16 palette texture that used to be empty.

- **Old models keep working**: their UVs point at the same cells as before.
- **The new texture replaces the old one.** If you set `PALETTE_TEXTURE` to an uploaded asset id anywhere,
  upload the new `Palette_Normal.png` and use that id. With the old texture, the new world models sample
  empty (black) cells.
- 251 of the 256 cells are now used.

## 3. Placing

`placement.json` holds 1,038 placements: Main 342, Simulator 323, Wilds 373.

- x is east, z is south, y is up. The ground is at y = 4, so `y` is already absolute.
- `yaw` is the compass direction the model's front faces: 0 = north = −Z, 90 = east.
- On the model's pivot: `CFrame.new(x, y, z) * CFrame.Angles(0, math.rad(-yaw), 0)`.
- **Islands can move as a whole.** The three islands are laid out in one sea:
  - main island centred on (0, 0)
  - Simulator ring centred on (0, −700)
  - Wilds centred on (660, −150)

  To put an island elsewhere, add the same offset to all its x/z (`local_x`, `local_z` are relative to
  `island_origins`). Never move single models: the paths, gates and zones line up with each other.
- `kind` tells you what each placement is:
  - `feature`: buildings and landmarks
  - `station`: interactive things
  - `decor`
  - `wall`: garden walls
  - `bridge`
  - `dock`
  - `breakable`: sample spots that show the field; your spawner owns the real ones
  - `climb`: Sky Climb steps
  - `secret`: Lost Specimens
- `opens` names the existing UI a station opens, where it isn't obvious.

### 3.1 Ground
`floors.json`:
- `islands.<Island>.coast`: the outline of each island (Simulator: one outline per zone island).
  - Land top is at y = 4.
  - The main island has a 10-stud beach (Shore) inside the coast and grass (Moss) inside that; the Wilds have a 14-stud beach round all five areas.
  - The sides are Basalt rock down into the sea.
  - Terrain or parts, your choice; the colours are in the style guide.
- `floors`: paved areas, slabs 0.2 above the ground with a 1-stud darker trim.
  - `top_y` is each slab's top, set by its `layer`: 4.20 for the lab lanes and the Wilds ring (layer 0), 4.24 for the avenues, the lab front paths and the other paths (layer 1), 4.28 for the round plazas (layer 2). Floors that touch are never on the same layer, so where they meet the higher one covers the other (trim included) and nothing flickers. Keep it that way if you move floors.
  - At the bends of a `path` or `ring`, add a round joint (a cylinder of the path's width) 0.005 higher than the segments.
  - `circle` (c, r; `half: north` for the Gateway plaza; `inlay` = a thin Verdigris ring at 0.42 r)
  - `rect` (x0..x1, z0..z1)
  - `path` (a polyline of width w)
  - `ring` (an arc around c from compass a0 to a1, width w)
- Wilds areas: `islands.Wilds.areas` gives each area's compass range (a0..a1) and ground colour:

  | Area | Ground colour |
  |---|---|
  | Lv. 5 area | Shore |
  | Lv. 15 area | Frond |
  | Lv. 20 area | BasaltDark |
  | Lv. 25 area | OozeDark |
  | Lv. 30 area | Navy |

  The crater in the middle (radius 54) is BasaltDark.

### 3.2 Zones (`zones.json`)

| kind | Use it for |
|---|---|
| `garden` (6) | The Mutant Zone of each lab, where mutants wander. A rect turned to the lab's yaw. It already keeps 2 studs inside the garden wall. |
| `breakables` (6) | Where each Simulator zone spawns its breakables (circle) |
| `enemies` (5) | Where each Wilds area's monsters wander (circle, r 56) |
| `meteor` (5) | Where meteors may land: the Hub and the four lawns between the avenues. Never on paths, gardens or buildings. |

## 4. Old → new: where each thing moves

| Today | New model | Where (district, x, z) |
|---|---|---|
| Spawn pad | `Hub_SpawnPad` | Hub (0, 22), facing north toward the tower |
| Quest Board | `Hub_QuestBoard` | Hub (−19, 23), next to the spawn |
| Sky Climb + daily chest on a cloud | `Climb_Pad / Climb_Beam / Climb_Ledge` ×19, `Hub_DailyChest` | spiral around the Helix Tower (0, 0); chest on the top deck, y = 70 |
| 2 portals | `Hub_Gateway` (parts `_PortalSim`, `_PortalWilds`) | Gateway (0, −104): Simulator ring on the west, Wilds ring on the east |
| Sprout / Bloom / Toxic stands | `Hatch_Sprout / _Bloom / _Toxic` | Hatchery Walk (−22, 40), (22, 40), (−22, 56) |
| Gilded / Glacier / Void stands | `Hatch_Gilded / _Glacier / _Void` | Treasure Vault, Frozen Mine and Cosmic Rift islands |
| Labs 1–6 | `Home_Lab` + `Home_Pedestal` + `Home_GardenWall` + `Home_GardenPost` | west row x −124 (labs 1–3), east row x 124 (labs 4–6), z −80 / 0 / 80 |
| 2 splicers per lab | `Home_Splicer` | on the lab's bays `Home_Lab_Bay1` and `_Bay2`; `_Bay3` is for the 3rd Splicer pass |
| Dex terminal (cartoon head) | `Home_DexTerminal` | on `Home_Lab_DexSpot`, facing into the room |
| 3 incubators | `Home_Incubator` | on `Home_Lab_Nest1..3` |
| Feeding boxes, lab upgrades, 10 decor | `Feed_*`, `Upgrade_*`, `LabDecor_*` | wherever players place them, same as today |
| Specimen Shop counter (6 jars) | `Market_SpecimenCounter` | Market Hall bay 1 |
| Shopkeeper (crowned Blob) | `NPC_Shopkeeper` | behind the Specimen counter |
| Mutant Dealer | `Market_DealerBooth` | Market Hall bay 3 |
| DNA Recycler | `Market_Recycler` | Market Hall bay 4 |
| (food) | `Market_FoodCounter` | Market Hall bay 2 (feed and upgrades if foods are sold elsewhere) |
| Leaderboard | `Fame_Leaderboard` | Hall of Champions (−20, 157) |
| Prestige Portal | `Fame_PrestigePortal` | Hall of Champions (20, 157) |
| Showcase Arena (10 best) | `Fame_ShowcasePedestal` ×10 | arc around Market Square |
| Mutant Wheel | `Lucky_Wheel` | middle of the Lucky Pavilion (68, 104) |
| Robux Store / Codes / Gift Booth | `Lucky_StoreKiosk / _CodesKiosk / _GiftKiosk` | around the Wheel in the pavilion |
| VIP Room (gold statue) | `Lucky_VIPLounge` | behind the pavilion (84, 140) |
| Fishing Dock | `Dock_BaitShack`, `Dock_Pier` ×3, `Dock_PierEnd`, `Dock_FishingSpot` ×4 | south-west cove from (−66, 178) |
| Simulator zones in a row | 6 zone islands in a ring, `Zone_Bridge`, `Zone_Gate`, `Zone_Kiosk`, `Zone_Beacon` | ring around (0, −700) |
| Breakables (4 were recoloured copies) | `Smash_*` (11, all their own shapes) | the Simulator breakable fields |
| Chest Island chest | `Smash_MegaChest` (+ `Chest_Ring` ×12) | middle of Chest Island |
| Wilds fenced discs | 5 pie-slice areas, `Wild_AreaGate` ×4, `Rock_Ridge`, ring path | Wilds around (660, −150) |
| Wilds portal home | `Wild_AreaGate` (id `wilds_return`): here the curtain is the portal and is never hidden | beside the Wilds arrival pad |
| Simulator portal home | `Zone_Gate` (id `sim_return`): the curtain is the portal | beside the Simulator arrival pad |
| Boss areas | `Wild_Arena_BigGoo`, `Wild_Arena_Abomination`, `Wild_Arena_Colossus` | Lv. 5 area, Lv. 20 area, the crater |
| Mythic / Chromatic egg stands | `Wild_EggStand` ×2 (recolour the lamps) | Lv. 25 area, Lv. 30 area |
| Lost Specimens (20) | `Prop_LostSpecimen` | 8 main, 6 Simulator, 6 Wilds (`kind: secret`) |
| Meteors | `Prop_Meteor`, `Prop_MeteorCrater` | meteor zones |

## 5. Named parts and what to do with them

Every part listed here is a separate MeshPart. "Screen", "Sign", "Board" and "Plate" parts are flat faces
for a SurfaceGui; the face points the same way as the model's front.

| Part | What to do |
|---|---|
| `Home_Lab_Sign` | SurfaceGui: the owner's name and lab number |
| `Home_Lab_Bay1..3`, `_DexSpot`, `_Nest1..3` | Where the splicers, the Dex and the incubators stand (use their top centre) |
| `Home_Lab_Door` | The back door to the garden; can slide open or just be passed through |
| `Home_Splicer_PodL / _PodR / _Core / _Helix / _Screen / _Button` | Same roles as the current splicer: the two parent pods, the core where the child forms, the helix (glow while splicing), the screen (picture or SurfaceGui), the button (prompt) |
| `Home_DexTerminal_Screen` | SurfaceGui / prompt for the Dex |
| `Home_Incubator_Egg / _Glass / _Screen / _Glow` | Egg sits on `_Egg`; `_Screen` shows the timer; `_Glow` can brighten when ready |
| `Home_Pedestal_Spot / _Plate / _Ring` | Best mutant stands on `_Spot`; `_Plate` shows its name |
| `Hub_QuestBoard_Board` | SurfaceGui / prompt for the Quest Board |
| `Hub_Gateway_PortalSim`, `_PortalWilds` | Touch to travel; `_SignSim`, `_SignWilds` already say SIMULATOR and FERAL WILDS |
| `Hub_HelixTower_Helix` | The tower's helix. You may pulse its rungs. **Don't rotate it**: the Sky Climb arms pass through it |
| `Hub_DailyChest_Lid` | Opens when claimed |
| `Market_Hall_Sign1..4`, `_Header` | Bay names (Specimen Shop, Food Market, Mutant Dealer, DNA Recycler) and the hall name |
| `Market_*_Screen`, `Market_SpecimenCounter_Slot1..3` | Shop screens; the three slots show live stock (put a small kit there, not a jar) |
| `NPC_Shopkeeper_Face` | Round screen face: an animated SurfaceGui face (blink, smile). Reduced Motion: still face |
| `Lucky_Wheel_Disc / _Pointer / _Button` | The disc spins (it is a separate part centred on its axle); see `MODELS.md` for its axis |
| `Lucky_*Kiosk_Screen` | SurfaceGui / prompt |
| `Lucky_VIPLounge_Rope` | Hide or open for VIP owners |
| `Fame_Leaderboard_Board`, `Fame_Colonnade_Header` | SurfaceGui |
| `Fame_PrestigePortal_Swirl` | Slow swirl; still with Reduced Motion |
| `Fame_ShowcasePedestal_Spot / _Plate` | Showcase mutant on `_Spot`, name and rank on `_Plate` |
| `Dock_BaitShack_Board`, `Dock_FishingSpot_Bobber` | Fish log; bobber bobs when a fish bites |
| `Hatch_*_Egg1..3`, `Hatch_*_Sign` | Egg displays and the stand's name and price |
| `Zone_Gate_Barrier / _Sign / _Lamp1 / _Lamp2` | Hide `_Barrier` for players who have the level; `_Sign` shows zone and level; recolour the lamps per zone |
| `Zone_Kiosk_Screen` | Upgrade / teleport kiosk |
| `Zone_Beacon_Crystal` | Glow; you can tint it to the zone the player is in |
| `Smash_MegaChest_Lid / _BarMount` | Lid opens on break; health bar on `_BarMount` |
| `Wild_AreaGate_Barrier / _Sign / _Lamp1 / _Lamp2` | As the Simulator gates; the sign says "Lv. 15" etc. **Never an area name** |
| `Wild_ArrivalSign_Board` | Map of the five areas with their levels |
| `Wild_EggStand_Egg1..3 / _Sign / _Lamp1 / _Lamp2` | Mythic / Chromatic eggs and price; recolour the lamps per stand |
| `Wild_Arena_*_Spawn`, `Wild_Arena_Colossus_BarMount` | Boss spawn point; world-boss health bar (on the tusk arch over the north opening, facing into the arena) |
| `Prop_LostSpecimen_Glow`, `Prop_Meteor_Glow` | Glow parts |
| `Street_Signpost_Arm1..3` | Write a district on each and turn the arm about the post to point at it |

The exact list, per model, is in `MODELS.md`.

## 6. Numbers

**Sky Climb**: 19 steps.
- Step i (0–18) is at compass angle 28·i around the tower.
- Radius 16.5 (18.5 for every beam step).
- Walking surface at y = 8 + 3.35·i; the model's pivot is 3 studs lower.
- The last step's surface is 1.7 under the deck (deck surface y = 70).
- Every step's bracket arm points at the tower: keep them as they are in `placement.json`.

**Labs**: plot 70 × 86.
- Lab building 46 × 28 (8–36 studs behind the plot front).
- Garden 64 × 45 (39–84 behind the front).
- Garden wall 2.6 high; mutants stay 2 studs inside it.

**Walk times** from the spawn at 16 studs/s:

| To | Time |
|---|---|
| Labs | 6.5–7.6 s |
| Market | 5.7 s |
| Wheel | 6.5 s |
| Gateway | 8.5 s |
| Dock | 11.6 s |

If your walk speed differs, scale.

**Simulator**:
- Zone islands radius 72 (Chest Island 56), on a ring of radius 180.
- Breakable field radius = island radius − 22.
- Bridges are 20-stud segments with deck ends at y = 4.

**Wilds**:
- Island radius 250, crater radius 54, ring path radius 142 (10 wide), enemy circles radius 56.
- Arrival at compass 240, 220 from the centre.

## 7. Light, sky and sea (target values; tune by eye)

**Day**

| Setting | Value |
|---|---|
| Brightness | 2.5 |
| OutdoorAmbient | (128, 140, 150) |
| Ambient | (70, 80, 90) |
| ColorShift_Top | (255, 240, 220) |
| Atmosphere | Density 0.30, Offset 0.25, Color (199, 220, 230), Decay (106, 140, 150), Haze 1.2, Glare 0 |
| Sun | low from the south-west |

**Goo Moon night**

| Setting | Value |
|---|---|
| Brightness | 1.0 |
| OutdoorAmbient | (60, 105, 95) |
| Atmosphere Color | (120, 180, 160) |
| Moon | large pale-green moon (MoonAngularSize about 18) |

Fade between day and night over about 10 seconds; never flash.

**Sea**

| Setting | Value |
|---|---|
| WaterColor | (28, 98, 112) |
| WaterTransparency | 0.3 |
| WaterReflectance | 0.2 |
| WaterWaveSize | 0.15 |
| WaterWaveSpeed | 6 |

A lighter band (10–20 studs) around each beach if you can.

**Meteors**
- A slow pulsing warning ring on the ground before impact (static with Reduced Motion).
- No screen flash.
- Then `Prop_Meteor` lands and `Prop_MeteorCrater` stays for a while.

## 8. Take out

- the old street layout
- the floating Sky Climb and its cloud
- the rails around the labs
- the arches, bunting and stars at the shops
- the six separate Market stations and five separate Lucky Plaza stations
- the old shop counter with jars, the crowned Blob shopkeeper, the VIP gold statue, the Dex cartoon head
- the three-in-a-row Simulator islands
- the fenced Wilds discs
- the four recoloured breakables

## 9. Rules from your list that this keeps

- No Feral Wilds area name anywhere: the signs are blank boards that show "Lv. 15" etc.
- Story words stay kind.
- No full-screen flashing.
- Everything that moves has a still version for Reduced Motion:
  - Wheel spin: show the result
  - helix rungs, prestige swirl and shopkeeper face: still
  - meteor ring: static
- The Travel menu stays off: travel is only by the Gateway portals and the return gates.

## 10. Please check after building

1. Walk from the spawn to every station. All are reachable without jumping, except the Sky Climb.
2. Every ProximityPrompt is on the front of its model.
3. Sky Climb:
   - every step can be reached from the one before at your jump height
   - the last step reaches the deck through the gap in the railing
4. Labs:
   - Titan and Worldbreaker mutants fit in the gardens (gardens back onto the sea)
   - nothing blocks the lane
5. Phone frame rate on the main island with 6 full labs.
6. Reduced Motion on: nothing moves that shouldn't.
