# World layout

How the three islands of v0.2 are laid out, where every model stands, and what changes from the
map that `World.lua` builds today. The maps are drawn to scale by `blender/make_design_maps.py`;
change a number there and run it again to redraw them, reprint the placement table and rewrite `WorldProps.lua`.

![World map](../images/World_Map.png)

## Conventions

* **Units and axes:** Roblox studs. `x` east, `z` south, `y` up. On every map, north (up) is **-Z**,
  towards the Mutant Simulator.
* **Ground:** the sea surface is `y = 0` and the island grass is at `Config.ISLAND_TOP = 4`.
  "Stand a model at (x, z)" means: bottom of its bounding box on `y = 4`, centre of its footprint at (x, z).
* **Facing:** every model is built facing its "front". Each row below says which way the front points.
  `WorldProps.place(model, x, z, faceX, faceZ)` in `roblox/v02/WorldProps.lua` does both (see `Integration_Spec.md`).
* **Island centres and sizes** come from `Config.Islands`. The only change is the Splice Lab: it becomes a
  **212 x 168 rectangle** (it was a circle of radius 95, so it stays about the same size). It is small on purpose:
  kids lose interest on long walks, so nothing is more than about 5 seconds from the spawn.

## What changes from the v0.2 code

These are **design decisions** for the art pass. Every one is small in code (mostly `World.lua`);
the game rules in `logic/` do not change.

| # | Change | Why | Code to touch |
|---|---|---|---|
| 1 | Splice Lab island becomes a **212 x 168 rectangle**: one street through the middle, 3 labs on each long side, shops on both short ends | The owner's map. Small so every lab and shop is a short walk from the spawn (5 seconds or less at WalkSpeed 16). | `Config.Islands.Lab.size`, `buildTerrain`, `World.islandOf`, `World.arrival` (`Integration_Spec.md` section 3) |
| 2 | **6 player labs** instead of 8, so **6 players per server** | 3 per long side. Every player needs a lab, so the server must not hold more players than labs. | `Config.LAB_PLOTS = 6`; Studio: Game Settings > Places > Server size = 6 |
| 3 | Player labs become the **`Plot_Lab` building** (39.5 x 54.7 studs, built at 0.75 of the first design): entrance, splicer room, divider with gate, Mutant Zone | The owner's lab sketch (the Mutant Zone is separate from the splicers), shrunk so 3 fit along a short street. | `World.buildLab` (replace the 22 x 22 slab and 16 pedestals) |
| 4 | **No tanks.** Mutants in zone slots (tank slots in code) **walk around in the lab's Mutant Zone** | Owner's direction: mutants live free, they don't need tanks. Income and slot rules stay exactly the same. | `World.refreshPlot` (spawn/remove roaming mutants instead of filling pedestals); `roblox/MutantWander.lua` moves them |
| 5 | Each lab has **its own Splicer** on pad 1; pad 2 holds a second Splicer for the **Triple Splicer** pass (slots 2 and 3) | Splicing becomes a "my lab" activity, and the pass is visible in the world (a locked pad sells it). | `World.buildLab` (the plaza Splicer machine moves into the labs) |
| 6 | **Shops on the short ends.** West: the **Mutant Market** (Specimen Shop, Mutant Dealer, Leaderboard). East: the **Lucky Plaza** (Mutant Wheel, Robux Store, Codes terminal). An arch with the name stands over each end of the street. | Owner's map: shop stuff on each short side. Buying mutants on one end, spins and Robux on the other. | `World.buildLab`, `WorldProps.placeAll` |
| 7 | **Spawn, both travel pads and the quest board** stand in the middle of the street | The first things a new player needs, all within 25 studs of where they appear. | `World.buildLab` pad positions |
| 8 | Mutant Simulator gates become **arches plus fence lines**; unlock kiosks move beside the arch | The 350-stud ForceField wall reads as a bug. Keep an invisible collision wall where it is now. | `World.buildSim` |
| 9 | Feral Wilds gets an island sign, **level signs** for each area and a **boss arena** at each boss spawn | Kids need to see "Lv. 10-25" before they walk in, and where a boss will appear. | `World.buildWilds` |

## Placement table

Positions are footprint centres in studs. "Faces the street" means the model's front points straight at the
street's centre line (z = 0); "faces the spawn" means it points at (0, 0); "faces the arrival point" means it
points at that island's arrival point. `WorldProps.lua` holds the same numbers.
| Island | What | Model | x | z | Notes |
|---|---|---|---|---|---|
| Lab | Spawn | `Plaza_SpawnPad` | 0.0 | 0.0 | players spawn here, facing north |
| Lab | Travel pad to Mutant Simulator | `World_TravelPad` | -24.0 | 0.0 | faces the spawn |
| Lab | Travel pad to Feral Wilds | `World_TravelPad` | 24.0 | 0.0 | faces the spawn; sign shows Lv. 5+ |
| Lab | Quest board | `World_QuestBoard` | -14.0 | -10.5 | faces the street, next to the spawn |
| Lab | Mutant Market arch | `Plaza_MarketArch` | -68.0 | 0.0 | over the street, name on both sides |
| Lab | Specimen Shop | `Shop_Stall` | -89.0 | 0.0 | end of the street, faces east |
| Lab | Mutant Dealer | `Shop_DealerStall` | -79.0 | -24.0 | faces the street axis; 4 stock pedestals |
| Lab | Leaderboard | `Plaza_Leaderboard` | -79.0 | 24.0 | optional: top coins / level on this server |
| Lab | Lucky Plaza arch | `Plaza_MarketArch` | 68.0 | 0.0 | over the street, name on both sides |
| Lab | Mutant Wheel | `Lab_SpinWheel` | 89.0 | 0.0 | end of the street, faces west |
| Lab | Robux Store | `Shop_StoreStall` | 79.0 | -24.0 | faces the street axis; opens the Store panel |
| Lab | Codes terminal | `Plaza_CodesTerminal` | 79.0 | 24.0 | faces the street axis; opens the Codes panel |
| Lab | Player lab 1 | `Plot_Lab` | -44.5 | -43.4 | north side, entrance faces the street |
| Lab | Player lab 2 | `Plot_Lab` | 0.0 | -43.4 | north side, entrance faces the street |
| Lab | Player lab 3 | `Plot_Lab` | 44.5 | -43.4 | north side, entrance faces the street |
| Lab | Player lab 4 | `Plot_Lab` | -44.5 | 43.4 | south side, entrance faces the street |
| Lab | Player lab 5 | `Plot_Lab` | 0.0 | 43.4 | south side, entrance faces the street |
| Lab | Player lab 6 | `Plot_Lab` | 44.5 | 43.4 | south side, entrance faces the street |
| Sim | Arrival point | `-` | 0.0 | -220.0 | World.arrival('Sim') |
| Sim | Travel pad to Splice Lab | `World_TravelPad` | -14.0 | -214.0 | as in World.lua |
| Sim | Travel pad to Feral Wilds | `World_TravelPad` | 14.0 | -214.0 | as in World.lua |
| Sim | Quest board | `World_QuestBoard` | 30.0 | -220.0 | faces (0, -228), as in World.lua |
| Sim | Island sign | `World_IslandSign` | -26.0 | -224.0 | faces the arrival point |
| Sim | Goo Marsh gate arch | `Sim_ZoneGate` | 0.0 | -300.0 | faces +Z (the Crystal Field side) |
| Sim | Goo Marsh unlock kiosk | `Sim_UnlockKiosk` | 16.0 | -295.0 | moved out of the gate opening |
| Sim | Treasure Vault gate arch | `Sim_ZoneGate` | 0.0 | -385.0 | faces +Z (the Goo Marsh side) |
| Sim | Treasure Vault unlock kiosk | `Sim_UnlockKiosk` | 16.0 | -380.0 | moved out of the gate opening |
| Wilds | Arrival point | `-` | 253.3 | -119.6 | World.arrival('Wilds') |
| Wilds | Travel pad to Splice Lab | `World_TravelPad` | 236.4 | -122.7 | as in World.lua |
| Wilds | Travel pad to Mutant Simulator | `World_TravelPad` | 244.9 | -104.6 | as in World.lua |
| Wilds | Quest board | `World_QuestBoard` | 240.3 | -137.8 | as in World.lua |
| Wilds | Island sign | `World_IslandSign` | 258.0 | -90.9 | faces the arrival point |
| Wilds | Shore sign (Lv. 1-10) | `Wilds_AreaSign` | 277.3 | -111.0 | faces the arrival point |
| Wilds | Jungle sign (Lv. 10-25) | `Wilds_AreaSign` | 317.8 | -161.1 | on the Shore / Jungle border |
| Wilds | Crater sign (Lv. 25-40) | `Wilds_AreaSign` | 393.7 | -197.0 | on the Jungle / Crater border |
| Wilds | Big Goo arena | `Wilds_BossAltar_BigGoo` | 283.1 | -133.7 | Shore anchor: the boss spawns at its centre |
| Wilds | Abomination arena | `Wilds_BossAltar_Abomination` | 436.9 | -206.3 | Crater anchor: the boss spawns at its centre |

## Island 1: Splice Lab (spawn)

![Splice Lab layout](../images/Lab_Island_Layout.png)

![Splice Lab island in 3D](../../previews/lab/Lab_Island_Overview.png)

* **Shape:** a 212 x 168 rectangle, long side east-west, centred on (0, 0). 8 studs of sand around the edge,
  grass inside. North (-Z) looks across the sea at the Mutant Simulator.
* **The street** (28 wide, x -66 to 66) runs through the middle. It is the only path a player needs: spawn in
  the middle, labs on both sides, shops at both ends. Floor parts: `WorldProps.FLOORS` / `WorldProps.buildFloors`.
* **Middle of the street:** `Plaza_SpawnPad` at (0, 0); players spawn facing north. The travel pads stand 24
  studs west (to the Mutant Simulator) and 24 studs east (to the Feral Wilds), both turned towards the spawn.
  The quest board stands just north-west of the spawn, facing the street.
* **Six player labs:** labs 1-3 on the north side, 4-6 on the south side, numbered west to east, centres at
  x = -44.5, 0 and 44.5. Every **entrance faces the street**; porches start 2 studs from the street edge.
  5-stud alleys between labs, 5 studs of lawn behind them.
* **Mutant Market (west end):** a `Plaza_MarketArch` over the street at x = -68 with "MUTANT MARKET" on both
  sides of its board. Behind it a cream court (x -94 to -66, 60 wide): the **Specimen Shop** at the end of the
  street (-89, 0) facing east, the **Mutant Dealer** on the north side (-79, -24) and the **Leaderboard** on the
  south side (-79, 24), both facing the middle of the court.
* **Lucky Plaza (east end):** the same arch at x = 68 with "LUCKY PLAZA", the **Mutant Wheel** at the end of the
  street (89, 0) facing west, the **Robux Store** (`Shop_StoreStall`, opens the Store panel) on the north side
  (79, -24) and the **Codes terminal** on the south side (79, 24).
* **Walking times** at the default WalkSpeed 16: spawn to any lab entrance 47 studs or less (3 seconds), spawn to
  the Specimen Shop or the Mutant Wheel 86 studs (about 5 seconds), one end of the street to the other 172 studs
  (11 seconds).
* **Free labs** show "Free Lab" on `Plot_Lab_Sign`, the gate closed and an empty zone. When a player joins,
  `World.assignPlot` writes their name on the sign.
* **Decor** (keep it light, the island is small): `Decor_LampPost` at the 4 alley mouths (x = +-22.25,
  z = +-17) and on the 4 outer corners of the courts; `Decor_Flowers` along both street edges between the
  porches; `Decor_Bush` in the alleys and behind the labs (too narrow for trees); in each of the 4 island corners
  beside the courts, 2 or 3 `Decor_TreeRound` and a `Decor_Bench`. `Plaza_Fountain` is not used (no room at the
  spawn). Keep 4 studs clear around every stall, pad and lab entrance.

### Player lab (`Plot_Lab`)

![Lab plan](../../previews/lab/Lab_Plan.png)

The lab is 39.5 x 54.7 studs and 11.3 tall (the design shrunk to 0.75 so three fit along the street). The
`Lab_Splicer` is shrunk by the same amount (12.2 x 6.7, 8.9 tall) so it still fits its pad.

| Part | Where (lab space, studs; entrance = front) | Use |
|---|---|---|
| `Plot_Lab_Sign` | board over the entrance | Owner's name (SurfaceGui on its front side) |
| `Plot_Lab_SplicerPad1` | left of the walkway, radius 6.45, top 0.9 above the floor | A `Lab_Splicer`, turned 90 degrees to face the walkway. Opens the Splicer panel (slot 1). |
| `Plot_Lab_SplicerPad2` | right of the walkway | Second `Lab_Splicer` for slots 2 and 3 when the player owns **Triple Splicer**. Without the pass: show a locked hologram (semi-transparent Splicer + padlock) and a ProximityPrompt that offers the pass. |
| `Plot_Lab_GateLeft`, `Plot_Lab_GateRight` | the 6-stud gate in the divider | Saloon doors. CanCollide off for players. They swing open (Tween, 0.25 s) when the owner comes within 8 studs. |
| `Plot_Lab_ZoneSign` | over the gate | "MUTANT ZONE". Add a BillboardGui under it with the slot count, e.g. `7 / 9`. |
| `Plot_Lab_MutantSpawn` | just inside the gate | A newly placed mutant appears here with a sparkle, then starts wandering. |
| `Plot_Lab_MutantZone` | the 36 x 30 lawn | The only area mutants walk in. `MutantWander` picks targets 3.5 studs or more from its edges. |

* **Zone slots (tank slots in code):** every mutant the player puts in a slot walks around the zone.
  Up to 16 at once fit. Each shows a small nameplate: name, then `+12.5/s` in its rarity colour
  (the same text `World.refreshPlot` puts on pedestals today). Locked slots are not shown in the world;
  the counter on the zone sign and the Mutants panel show them.
* **Pets vs zone:** equipped pets follow the player everywhere; zone mutants stay home. A mutant is never
  in both places (the code already prevents tanking an equipped mutant).
* **Scale:** zone mutants use `Factory.build(m, { scale = 0.75 })` as pedestals do now. Mutants keep their
  size; only the building got smaller, so the zone looks busy and cosy rather than empty.

## Island 2: Mutant Simulator

![Mutant Simulator layout](../images/Sim_Island_Layout.png)

* **Zones** run away from the Lab along -Z, exactly as `Config.Zones` says: Crystal Field (z -228 to -300, free),
  Goo Marsh (-300 to -385, 2,500 coins), Treasure Vault (-385 to -455, 60,000 coins). The coloured floors that
  `World.buildSim` makes stay.
* **Gates:** at the start of each paid zone (z = -300 and z = -385) stand a `Sim_ZoneGate` arch at x = 0 and a
  line of `Sim_ZoneFence` segments (16 studs each) out to the grass edge on both sides. Keep the existing
  invisible collision wall (`Gate_<id>`, set `Transparency = 1`). When the player unlocks a zone, hide the arch's
  `_Barrier` and `_Lock` parts **for that player only** (the client already handles gate collision locally).
* **Kiosks:** a `Sim_UnlockKiosk` stands 16 studs east of each arch, 5 studs on the near side. Its screen shows
  the zone name and price; its ProximityPrompt calls `UnlockZone`.
* **Breakables** spawn where `World.randomZonePoint` puts them: inside each zone, at most 108 studs from the
  island centre. Models: `Breakable_Crystal`, `Breakable_BigCrystal` (Crystal Field), `Breakable_GooPod`,
  `Breakable_GooMound` (Goo Marsh), `Breakable_CoinPile`, `Breakable_VaultChest` (Treasure Vault).
* **Decor bands:** put decor only in the ring between 108 and 118 studs from the centre, so it never blocks
  a breakable: 10 `Decor_CrystalRock` in the Crystal Field, 10 `Decor_GooLily` + 6 `Decor_SlimePuddle` in the
  Goo Marsh, 6 `Decor_TreasurePillar` + 8 `Decor_GemPile` in the Treasure Vault. Trees stay where the code puts
  them (only on the arrival side).
* **Arrival:** travel pads, the quest board and the island sign sit at the Lab end, as in the table.

## Island 3: Feral Wilds (Lv. 5+)

![Feral Wilds layout](../images/Wilds_Island_Layout.png)

* **Areas** lie on the line from the island centre towards the Lab: Shore (85 studs towards the Lab, Lv. 1-10),
  Jungle (centre, Lv. 10-25), Crater (85 studs away from the Lab, Lv. 25-40). Each is a disc of radius 45
  (`Config.Areas`). Enemies wander inside their area; bosses spawn at the area centre (`World.areaAnchor`).
* **Signs:** a `World_IslandSign` and the Shore `Wilds_AreaSign` greet arrivals; the Jungle and Crater signs
  stand on the borders players cross. Sign text: `Jungle · Lv. 10-25`.
* **Boss arenas:** `Wilds_BossAltar_BigGoo` (radius 15) at the Shore centre, `Wilds_BossAltar_Abomination`
  (radius 17) at the Crater centre. The `_Timer` board shows "Big Goo in 4:12" while the boss is away and
  "BIG GOO IS HERE!" while it is alive (`Config.Bosses[...].every` / `lifetime`). Normal enemies still roam
  through the arena; that is fine.
* **Decor per area** (replace the plain parts `World.buildWilds` makes today):

| Area | Models (count) | Replaces |
|---|---|---|
| Shore | `Decor_PalmTree` (8), `Decor_BeachShells` (8), `Decor_Rocks` (6) | 8 sand-coloured rocks |
| Jungle | `Decor_JungleTree` (16), `Decor_Fern` (20), `Decor_Bush` (8) | 16 ball trees |
| Crater | `Decor_VolcanicRock` (10), `Decor_LavaPool` (5), `Decor_SmokingVent` (4) | 10 dark rocks, 5 neon lava discs |

* Keep decor at least 6 studs from arenas, pads and signs. Set **CanCollide off** on all Wilds decor except tree
  trunks: enemies move by CFrame and would clip through it anyway, and players should never get stuck mid-fight.

## Performance budget (phones)

| Item | Budget | Notes |
|---|---|---|
| Triangles visible at once | 400k or less | One `Plot_Lab` is 50k; 6 labs + the shops about 400k. The Lab island is small, so most of it is in view at once: keep **StreamingEnabled** on (radius 256) so the other islands stream out, and on slow phones drop the decor first. |
| Parts per model | 30 or less | The FBX models are already joined by material. |
| Decor instances per island | 120 or less | Reuse the same MeshId; Roblox instances share the mesh. |
| Neon parts | keep small | Neon is cheap but bright; it is the "glow" of the style. |
| Point lights | 0 per decor, 1 per machine | Phones pay for every light. |
| Roaming mutants | 16 per lab, 96 per server | Animate them on the client (MutantWander from a LocalScript) so nothing replicates per frame. |

## Lighting and sky

Keep the code's lighting (`ClockTime 14.5`, soft fog from 400 to 1600, light-blue fog colour). For the toy look:
`Lighting.Technology = Future` on PC is optional; `ShadowSoftness 0.4`; add `ColorCorrection` with
`Saturation 0.15`, `Contrast 0.05`; `Bloom` with `Intensity 0.6`, `Size 24`, `Threshold 1.6` so Neon parts glow
without washing out; a bright cartoon skybox with puffy clouds (no sun texture).
