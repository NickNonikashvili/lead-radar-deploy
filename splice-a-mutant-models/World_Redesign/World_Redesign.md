# Grow a Mutant: World Redesign

A new design for everything on the map: the main island, the Mutant Simulator and the Feral Wilds. This
covers the layout, every building and prop, the ground, sea, sky and lighting. The UI and the mutants stay
exactly as they are; the mutants only appear in the pictures to show scale.

| Folder | What is in it |
|---|---|
| `1_Concept/` | Concept renders of the new islands, plus a before/after of the main island |
| `2_Maps/` | Top-down maps with every building, path and level gate, drawn to scale |
| `3_Models/` | The new world kit: FBX models, preview icons, the palette texture, `MODELS.md` (every model, its size and the parts the code can reach) |
| `4_Placement/` | Where every model goes: `placement.json` / `.csv`, plus `floors.json` (island outlines and paved floors) and `zones.json` (gardens, breakable fields, enemy areas, meteor lawns) |
| `5_Tools/` | `ImportFixup.lua`, updated for the new colours |
| `CODE_SESSION_BRIEF.md` | The hand-off for the game-code Claude session |

---

## 1. Why the map feels crowded today

From the screenshots and `GAME_STATE.md`:

1. **Everything is in one strip.** The spawn, the Quest Board, the Sky Climb, both portals and the three
   egg stands all sit along one street. A new player sees all of it at once and none of it stands out.
2. **The Sky Climb floats over the street and the labs.** Blocks and a cloud hang over the busiest walkway,
   so the sky above the player is as busy as the ground.
3. **Everything is about the same height and the same colours.** Shops, labs, stands and the climb are all
   bright cyan and white, so nothing leads the eye. There is no landmark to find your way by.
4. **Every station is its own little building.** The Market has six separate stations and Lucky Plaza five,
   each with its own arch, sign, bunting and stars, packed into the corners of the rectangle.
5. **Rails around every lab.** White and cyan fences frame each lab and make the island look like a grid of pens.
6. **The decoration is spread evenly.** Candy stripes, bunting, stars and props are scattered everywhere, so
   there is no quiet space for the eye to rest and no "this is where the shop is" feeling.
7. **The Simulator islands sit in a row** with props scattered at random, and **the Wilds are fenced discs on
   a flat circle**, which reads more like a menu than a place.
8. **The world doesn't match the creatures.** The mutants are now "cool creatures"; the world is still
   toy-like (open decision 6 in `GAME_STATE.md`).

## 2. The fix in one page

- **One centre, clear directions.** The spawn is in a round Hub around one landmark, the **Helix Tower**.
  Four avenues lead straight out: the labs to the west and east, the Gateway (both portals) to the north,
  Market Square to the south. From the spawn you can see where everything is.
- **Group stations into buildings.** The six old Market stations and five Lucky Plaza stations become three
  buildings around one square: the **Market Hall** (4 bays in one roof), the **Lucky Pavilion** (Wheel in
  the middle, three kiosks around it, VIP lounge next door) and the **Hall of Champions** (Leaderboard,
  Prestige Portal and the 10 Showcase pedestals). Fewer, bigger, clearer things.
- **Nothing floats over a walkway.** The Sky Climb now spirals up the Helix Tower on bracket arms. The daily
  chest is on the tower's top deck, 66 studs up, so the climb is still a challenge and it doubles as the
  landmark you can see from every island.
- **A height ladder.** Tower 89 studs, then the labs and halls (12–16), then stalls and kiosks (5–8), then
  lamps and benches. Trees stand on the lawns and the coast, never in a path.
- **Open lawns on purpose.** About **54% of the land is open lawn**, up from almost none today. The lawns are
  where meteors land, where players gather, and what makes the buildings readable.
- **One accent colour per district.** The base world is warm concrete, graphite steel and bone panels with
  moss and verdigris. Each district has one neon accent, used in small doses: cyan at the Hub and Gateway,
  green at the labs and Market, gold and magenta at the Lucky Pavilion, purple at the Hall of Champions,
  pink at the hatchery, blue at the dock.
- **Gardens back onto the sea.** Each lab garden runs from the lab's back door to the coast, so a Titan or a
  Worldbreaker never stands in someone's path and big mutants have the sea behind them.

Land use on the new main island (436 × 350 studs, 132,735 studs² against 102,600 today, +29%):

| Use | Area | Share of the land (beach not counted) |
|---|---|---|
| Open lawn | 64,900 studs² | 54% |
| Paved (Hub, avenues, lab lanes, squares, paths) | 23,700 | 20% |
| Lab gardens | 14,800 | 12% |
| Buildings and stations | 15,300 | 13% |

Walk times from the spawn at the game's walk speed (16 studs/s):

| To | Studs | Seconds |
|---|---|---|
| Quest Board | 19 | 1.2 |
| Hatchery Walk (Sprout, Bloom, Toxic stands) | 24 | 1.5 |
| Lab 2 / Lab 5 entrance | 105 | 6.5 |
| Lab 1 / 3 / 4 / 6 entrance | 122 | 7.6 |
| Specimen Shop counter | 91 | 5.7 |
| Mutant Wheel | 103 | 6.5 |
| Hall of Champions | 128 | 8.0 |
| Gateway portals | 135 | 8.5 |
| Fishing Dock | 186 | 11.6 |

![Before and after](1_Concept/Before_After_Main.png)

---

## 3. Style guide: "overgrown bio-lab outpost"

The world now looks like a lab outpost that nature is slowly taking back: solid, slightly worn, alive. It
still has the chunky bevelled shapes that read well on a phone, but its colours move toward the creatures.

**Base colours** (all in the shared palette texture, so every model is one texture):

| Swatch | Hex | Used for |
|---|---|---|
| Slab / SlabDark / SlabLight | `#B5AFA4` / `#8B857B` / `#D3CEC3` | paving, plinths, kerbs |
| Graphite / GraphiteDark | `#3C4351` / `#272C36` | steel frames, machines, posts |
| Panel / PanelDark | `#DED8CA` / `#B5AD9C` | bone-coloured wall panels, helix strands |
| Verdigris / VerdigrisLight | `#2E7D78` / `#5BA89F` | trim, caps, couplings, sign frames |
| Moss / MossDark / MossLight | `#4E8A44` / `#34642F` / `#7BAF5B` | grass, moss on tops of things |
| Frond / FrondDark | `#3F7B54` / `#285339` | leaves, ferns |
| Timber / TimberDark | `#7B5B41` / `#523C2B` | trunks, the dock, benches |
| Basalt / BasaltDark / BasaltLight | `#464B55` / `#2D3139` / `#6B717C` | rocks, cliffs, island sides |
| Shore / ShoreDark | `#CFBD90` / `#A6936A` | beaches |
| Brass / BrassDark | `#B8913F` / `#7E6127` | the Lucky Pavilion and VIP trim |
| Cap / CapLight / Stalk | `#5B3E7C` / `#9C72C9` / `#CFC6AE` | mutant mushrooms |
| GlassGreen | `#7FE0B0` | greenhouse glass, tanks, lamp pods |

**District accents** (neon, small doses: strips, rings, lamp pods, never whole walls):

| District | Accent |
|---|---|
| Hub, Gateway, Simulator gates | NeonCyan `#2EF2FF` |
| Labs, Market | NeonGreen `#39FF88` |
| Lucky Pavilion | NeonGold `#FFC93D` + NeonMagenta `#FF00D4` |
| Hall of Champions | NeonPurple `#B04DFF` |
| Hatchery stands | NeonPink `#FF3DB8` |
| Fishing Dock | NeonBlue `#3D7BFF` |
| Feral Wilds gates | NeonOrange `#FF7A1A` |

**Rules**
- No candy stripes, bunting, stars or floating clouds. Yellow-black hazard bands only on machine skirts.
- Nothing hangs over a path. Signs sit on posts or on the building.
- Every building has one clear front with its sign and its glow. The backs are plainer.
- Moss and vines on tops and corners, never on screens or signs.
- Glass is tinted green and stays translucent; neon is for light, not for colour.
- Text is only on SurfaceGui faces the code fills in (shop names, levels, owner names). The few neon words
  built into models are "QUESTS", "SIMULATOR", "FERAL WILDS" and "VIP". **No Feral Wilds area is named
  anywhere**: those signs are blank boards that show "Lv. 15" and so on.

---

## 4. Main island: Splice Lab

![Main island map](2_Maps/Map_SpliceLab.png)

| District | Where (x, z) | What is there |
|---|---|---|
| **Hub** | centre, round, r 34 | Helix Tower (0, 0) with the Sky Climb around it; spawn pad (0, 22) facing north; Quest Board (−19, 23) beside the spawn; lamps, planters and benches only on the rim |
| **Gateway** | north, (0, −104) | One frame with two portal rings: Mutant Simulator (west ring), Feral Wilds (east ring). Half-round plaza, railings toward the cliff edge |
| **Labs 1–3** | west row, x −102 to −188, z −80 / 0 / 80 | Lab building facing the lane, pedestal in the front yard, garden behind with a low wall, back to the sea |
| **Labs 4–6** | east row, mirror of the west | Same |
| **Market Square** | south, centre (0, 104), r 42 | Paved square with an inlay ring and three buildings around it |
| — Mutant Market | west side of the square (−62, 104) | Market Hall: Specimen Shop, Food Market, Mutant Dealer, DNA Recycler in four bays; the new shopkeeper robot behind the Specimen counter |
| — Lucky Pavilion | east side (64, 104) | Round open pavilion: Mutant Wheel in the middle, Robux Store, Codes and Gift kiosks around it; VIP lounge just behind (84, 140) |
| — Hall of Champions | south rim (0, 162) | Curved colonnade; Leaderboard and Prestige Portal in front; the 10 Showcase pedestals on an arc around the square |
| **Hatchery Walk** | south avenue, z 40–56 | Sprout, Bloom and Toxic egg stands, two on the left, one on the right, with signposts |
| **Fishing Dock** | south-west cove (−80, 182) | Path from the square, bait shack, three pier segments and a T-end, four fishing spots on the water |
| **Coast** | all around | 10-stud beach; basalt cliffs along the north coast behind the Gateway; groves of trees on the lawns |

**Labs in detail.** Each plot is 70 wide and 86 deep: a 2-stud front path, the yard with the pedestal, the
lab building (46 × 28, a glass barrel-vault greenhouse), then the garden (64 × 45) to the sea. Inside the lab:
three splicer bays on the back wall (bay 3 is for the 3rd Splicer pass), the Dex terminal on the left, three
incubator nests on the right, and the back door to the garden. The garden's low wall (2.6 high) keeps
mutants in and lets everyone see them. Feeding boxes, lab upgrades and decor have new models too.

**Sky Climb.** 19 platforms spiral clockwise up the tower from the north side, 28° apart, each 3.35 studs
higher than the last (the old jump height). The pattern repeats round pad, narrow beam, wide ledge (a rest
stop). Every platform hangs on a bracket arm from the tower. The last one is 1.7 studs under the top deck,
where a landing arm and an opening in the railing lead to the daily chest.

**Meteors.** Meteor showers hit the Hub and the four open lawns between the avenues (the meteor zones in
`zones.json`), never paths, gardens or buildings. A meteor is `Prop_Meteor`; the burn mark it leaves is
`Prop_MeteorCrater` (fades after a while). Before impact, show a slow pulsing ring on the ground (still, with
Reduced Motion on). No screen flash.

**Lost Specimens.** 8 hidden jars on the main island, 6 in the Simulator and 6 in the Wilds (20, as today).
Their spots are in `placement.json` (`kind: secret`).

## 5. Mutant Simulator

![Simulator map](2_Maps/Map_Simulator.png)

Six zone islands in a ring (radius 180 around the Simulator's centre), in level order clockwise:

| Zone | Level | Ground | Landmark | Breakables | Egg stand |
|---|---|---|---|---|---|
| Crystal Field (arrival) | free | teal-green with crystals | Crystal Arch | Crystal, Big Crystal | |
| Goo Marsh | 7 | dark ooze | | Goo Pod, Goo Mound | |
| Treasure Vault | 12 | pale sandstone | Vault Idol | Coin Pile, Vault Chest | Gilded |
| Frozen Mine | 17 | snow | | Ice Shard, Frost Geode | Glacier |
| Cosmic Rift | 22 | dark nebula | Rift Monolith | Star Shard, Void Geode | Void |
| Chest Island | 30 | sandstone arena | arena ring | the huge shared chest (1.2M health, every 15 min) | |

- Each island has a round **breakable field** in the middle (radius = island radius − 22), a ring of zone
  decor between the field and the shore, and nothing in the field except breakables.
- **Bridges** join each island to the next. A **level gate** and an upgrade/teleport kiosk stand at the near
  end of each bridge; the gate's curtain hides for players who have the level.
- The ring is open between Chest Island and Crystal Field, so the Lv. 30 island is the end of the road.
- A basalt **sea stack with a glowing crystal** (the Beacon) stands in the middle of the ring: every zone can
  see it, so you always know which way the others are.
- You arrive on Crystal Field at a pad with a return gate to the main island.
- **Every breakable now has its own model** (the last four were recoloured copies before).

## 6. Feral Wilds

![Feral Wilds map](2_Maps/Map_Wilds.png)

One round island (radius 250) split like a pie into **five areas** of 72° each around a central crater. The
areas are named by level only: the owner names them.

| Area | Ground | Decor | Extra |
|---|---|---|---|
| "Lv. 5 area" (arrival) | sand | palms, driftwood, tide pools | Big Goo arena |
| "Lv. 15 area" | jungle green | giant trees, ferns, vines | |
| "Lv. 20 area" | dark basalt, orange cracks | jagged rocks, vents, lava pools | The Abomination arena |
| "Lv. 25 area" | toxic bog | dead trees, glowing stalks, bubbling puddles | Mythic egg stand |
| "Lv. 30 area" | dark blue storm rock | crystal spires, lightning rods | Chromatic egg stand |
| World boss crater | black rock, centre | | Feral Colossus arena, open to every level |

- A **ring path** runs through the areas in level order. Each area starts with a **level gate** on the path;
  rock ridges close the rest of each border, so the gate is the only way in.
- The border between the Lv. 30 area and the Lv. 5 area is a solid ridge: no shortcut back.
- A straight **causeway** runs from the arrival pad to the crater, so new players can join a world boss fight.
- Each area has one big **enemy circle** (radius 56) where its monsters wander; bosses have their own round
  arenas near the outer edge of their area.
- At the arrival: a big blank map board of the five areas and their levels, and the portal home.
- Basalt cliffs and boulders line the coast all round, except at the arrival beach.

## 7. The world map

![World map](2_Maps/Map_World.png)

The three islands in one sea: the main island in the middle, the Simulator ring to the north, the Wilds to
the east. Portals move players between them (the Travel menu is off, so nothing here depends on it). The
Helix Tower is tall enough to be seen from the other islands.

---

## 8. Light, sky, sea and night

- **Day:** warm low sun from the south-west, soft blue-teal sky, light distance haze so the far islands read
  as soft silhouettes.
- **Night / Goo Moon (5 of every 20 minutes):** a large pale-green moon low in the north sky; the ambient
  light shifts to teal-green; the district neon accents and the glass lamp pods become the main light,
  which is what they are for. No colour flashing at the switch: fade over about 10 seconds.
- **Sea:** deep teal-blue, a lighter band (10–20 studs) around each island's beach, slow small waves.
- **Island sides:** basalt cliffs, darker toward the water line.

## 9. Performance

- Every model is under 10,000 triangles per part (most decor is 300–3,000). The full world kit is
  in `3_Models/MODELS.md` with exact counts.
- Bevels are kept to a single chamfer on world models, so they stay chunky but light.
- Glass and neon parts should not cast shadows (ImportFixup already sets that).
- The three islands are far apart, so streaming (StreamingEnabled) can load the island you are on first.
- Decor is placed in clusters, so each district can be loaded or hidden as a group.

## 10. What to take out of the current map

- The street strip and its layout (spawn, Quest Board, portals and stands move to their new places).
- The floating Sky Climb blocks and the cloud with the daily chest.
- The rails around every lab, the arches, the bunting and the stars at the shops.
- The six separate Market stations and the five separate Lucky Plaza stations (they move into the three
  new buildings).
- The old shop counter with the six cute jars, the crowned Blob shopkeeper, the VIP gold statue and the
  cartoon head on the Dex terminal (each has a new model: `Market_SpecimenCounter`, `NPC_Shopkeeper`,
  `Lucky_VIPLounge`, `Home_DexTerminal`).
- The three-in-a-row Simulator islands and their scattered props.
- The fenced discs of the Feral Wilds.
- The recoloured Ice Shard, Frost Geode, Star Shard and Void Geode.

## 11. Questions for the owner

1. **Respawn at your own lab?** Players join at the Hub (best first impression), but after a trip it could
   be nicer to come back to your own lab. The design works either way.
2. **Keep "Splice Lab" as the island's name?** (Open decision 5.) Nothing in the new models depends on it.
3. **The fifth Simulator bridge.** The ring is left open between Chest Island and Crystal Field so the Lv. 30
   island is a dead end. A sixth bridge would close the loop if you prefer.
4. **The Food Market bay.** If foods are bought somewhere else, this bay can hold the feeding boxes and
   lab upgrades instead. The model is a general counter with crates.
5. **Names for the five Feral Wilds areas**, when you have them: they go on the blank signs, nothing else
   changes.
