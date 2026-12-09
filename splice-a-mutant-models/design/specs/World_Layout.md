# World layout

How the three islands of v0.2 are laid out, where every model stands, and what changes from the
map that `World.lua` builds today. The maps are drawn to scale by `blender/make_design_maps.py`;
change a number there and run it again to redraw them and reprint the placement table.

![World map](../images/World_Map.png)

## Conventions

* **Units and axes:** Roblox studs. `x` east, `z` south, `y` up. On every map, north (up) is **-Z**,
  towards the Mutant Simulator.
* **Ground:** the sea surface is `y = 0` and the island grass is at `Config.ISLAND_TOP = 4`.
  "Stand a model at (x, z)" means: bottom of its bounding box on `y = 4`, centre of its footprint at (x, z).
* **Facing:** every model is built facing its "front". Each row below says which way the front points.
  `WorldProps.place(model, x, z, faceX, faceZ)` in `roblox/v02/WorldProps.lua` does both (see `Integration_Spec.md`).
* **Island centres and sizes** come from `Config.Islands`. The only size change is the Splice Lab
  (radius 95 to 150) so that eight full player labs fit.

## What changes from the v0.2 code

These are **design decisions** for the art pass. Every one is small in code (mostly `World.lua`);
the game rules in `logic/` do not change.

| # | Change | Why | Code to touch |
|---|---|---|---|
| 1 | Splice Lab island radius 95 to **150** | Eight `Plot_Lab` buildings (52.7 x 73 studs each) need the room. Gaps to the other islands stay above 40 studs of sea. | `Config.Islands.Lab.radius` |
| 2 | Player labs become the **`Plot_Lab` building**: entrance, splicer room, divider with gate, Mutant Zone | The owner's lab sketch: the Mutant Zone is separate from the splicers. | `World.buildLab` (replace the 22 x 22 slab and 16 pedestals) |
| 3 | **No tanks.** Mutants in zone slots (tank slots in code) **walk around in the lab's Mutant Zone** | Owner's direction: mutants live free, they don't need tanks. Income and slot rules stay exactly the same. | `World.refreshPlot` (spawn/remove roaming mutants instead of filling pedestals); `roblox/MutantWander.lua` moves them |
| 4 | Each lab has **its own Splicer** on pad 1; pad 2 holds a second Splicer for the **Triple Splicer** pass (slots 2 and 3) | Splicing becomes a "my lab" activity, and the pass is visible in the world (a locked pad sells it). | `World.buildLab` (the plaza Splicer machine moves into the labs) |
| 5 | The plaza gets its own **Mutant Dealer stall**, the **Mutant Wheel**, a quest board, a codes terminal and a leaderboard | Each panel has a place to walk to; the Dealer's four stock mutants stand on display. | `World.buildLab` |
| 6 | Travel pads move **into the plaza** (radius 30) | Radius 82 is now inside the ring of labs. | `World.buildLab` pad positions |
| 7 | Mutant Simulator gates become **arches plus fence lines**; unlock kiosks move beside the arch | The 350-stud ForceField wall reads as a bug. Keep an invisible collision wall where it is now. | `World.buildSim` |
| 8 | Feral Wilds gets an island sign, **level signs** for each area and a **boss arena** at each boss spawn | Kids need to see "Lv. 10-25" before they walk in, and where a boss will appear. | `World.buildWilds` |

## Placement table

Positions are footprint centres in studs. "Faces the plaza" means the model's front points at the plaza
centre (0, 0); "faces the arrival point" means it points at that island's arrival point.
| Island | What | Model | x | z | Notes |
|---|---|---|---|---|---|
| Lab | Spawn | `Plaza_SpawnPad` | 0.0 | 12.0 | players spawn here, facing -Z |
| Lab | Fountain | `Plaza_Fountain` | 0.0 | 0.0 | centre piece |
| Lab | Travel pad to Mutant Simulator | `World_TravelPad` | 0.0 | -30.0 | towards the Sim island |
| Lab | Travel pad to Feral Wilds | `World_TravelPad` | 27.1 | -12.8 | towards the Wilds; sign shows Lv. 5+ |
| Lab | Specimen Shop | `Shop_Stall` | 28.2 | 10.3 | opens the Shop panel (Specimens tab) |
| Lab | Mutant Dealer | `Shop_DealerStall` | 0.0 | 30.0 | opens the Shop panel (Dealer tab); 4 stock pedestals |
| Lab | Mutant Wheel | `Lab_SpinWheel` | -28.2 | 10.3 | opens the Spin panel |
| Lab | Quest board | `World_QuestBoard` | -24.6 | -17.2 | Lab quests (splice3) |
| Lab | Codes terminal | `Plaza_CodesTerminal` | -17.2 | 24.6 | opens the Codes panel |
| Lab | Leaderboard | `Plaza_Leaderboard` | 17.2 | 24.6 | optional: top coins / level on this server |
| Lab | Player lab 1 | `Plot_Lab` | 88.6 | 36.7 | angle 22.5 deg, entrance faces the plaza |
| Lab | Player lab 2 | `Plot_Lab` | 36.7 | 88.6 | angle 67.5 deg, entrance faces the plaza |
| Lab | Player lab 3 | `Plot_Lab` | -36.7 | 88.6 | angle 112.5 deg, entrance faces the plaza |
| Lab | Player lab 4 | `Plot_Lab` | -88.6 | 36.7 | angle 157.5 deg, entrance faces the plaza |
| Lab | Player lab 5 | `Plot_Lab` | -88.6 | -36.7 | angle 202.5 deg, entrance faces the plaza |
| Lab | Player lab 6 | `Plot_Lab` | -36.7 | -88.6 | angle 247.5 deg, entrance faces the plaza |
| Lab | Player lab 7 | `Plot_Lab` | 36.7 | -88.6 | angle 292.5 deg, entrance faces the plaza |
| Lab | Player lab 8 | `Plot_Lab` | 88.6 | -36.7 | angle 337.5 deg, entrance faces the plaza |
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

* **Plaza:** a round floor of radius 44 around the centre, with the fountain in the middle and the spawn pad just
  south of it. Every plaza machine stands on a ring of radius 30 and faces the centre, so a player who spawns
  sees the Dealer behind them, the Shop on the right and the Wheel on the left.
* **Eight player labs** stand on a ring around the plaza at the same angles `World.lua` uses today:
  `(i - 0.5) / 8 * 360` degrees for lab `i`. Each lab's origin is 100 studs from the centre (its footprint
  centre 95.9 studs), with the **entrance facing the plaza**. The porch starts 59 studs out, so every lab has
  15 studs of open lawn between it and the plaza.
* **Alleys:** eight sand paths, 7 studs wide, run outward between the labs at 0, 45, 90 ... degrees.
  The path at 270 degrees points at the Mutant Simulator. No lab blocks the view across the sea to it.
* **Free labs** show "Free Lab" on `Plot_Lab_Sign`, the gate closed and an empty zone. When a player joins,
  `World.assignPlot` writes their name on the sign.
* **Decor:** `Decor_LampPost` at each alley mouth (radius 46, 8 total), two `Decor_Bench` facing the
  fountain, `Decor_TreeRound` and `Decor_Bush` in the outer ends of the alleys (radius 125 to 140, 2 per alley),
  `Decor_Flowers` along the plaza edge. Keep 6 studs clear around every machine, pad and lab entrance.

### Player lab (`Plot_Lab`)

![Lab plan](../../previews/lab/Lab_Plan.png)

| Part | Where (lab space, studs; entrance = front) | Use |
|---|---|---|
| `Plot_Lab_Sign` | board over the entrance | Owner's name (SurfaceGui on its front side) |
| `Plot_Lab_SplicerPad1` | left of the walkway, radius 8.6, top 1.2 above the floor | A `Lab_Splicer`, turned 90 degrees to face the walkway. Opens the Splicer panel (slot 1). |
| `Plot_Lab_SplicerPad2` | right of the walkway | Second `Lab_Splicer` for slots 2 and 3 when the player owns **Triple Splicer**. Without the pass: show a locked hologram (semi-transparent Splicer + padlock) and a ProximityPrompt that offers the pass. |
| `Plot_Lab_GateLeft`, `Plot_Lab_GateRight` | the 8-stud gate in the divider | Saloon doors. CanCollide off for players. They swing open (Tween, 0.25 s) when the owner comes within 8 studs. |
| `Plot_Lab_ZoneSign` | over the gate | "MUTANT ZONE". Add a BillboardGui under it with the slot count, e.g. `7 / 9`. |
| `Plot_Lab_MutantSpawn` | just inside the gate | A newly placed mutant appears here with a sparkle, then starts wandering. |
| `Plot_Lab_MutantZone` | the 48 x 40 lawn | The only area mutants walk in. `MutantWander` picks targets 5 studs or more from its edges. |

* **Zone slots (tank slots in code):** every mutant the player puts in a slot walks around the zone.
  Up to 16 at once fit comfortably. Each shows a small nameplate: name, then `+12.5/s` in its rarity colour
  (the same text `World.refreshPlot` puts on pedestals today). Locked slots are not shown in the world;
  the counter on the zone sign and the Mutants panel show them.
* **Pets vs zone:** equipped pets follow the player everywhere; zone mutants stay home. A mutant is never
  in both places (the code already prevents tanking an equipped mutant).
* **Scale:** zone mutants use `Factory.build(m, { scale = 0.75 })` as pedestals do now.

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
| Triangles visible at once | 400k or less | One `Plot_Lab` is 50k; 8 labs + plaza about 500k on the Lab island, so turn on **StreamingEnabled** (radius 256) and let far labs stream out. |
| Parts per model | 30 or less | The FBX models are already joined by material. |
| Decor instances per island | 120 or less | Reuse the same MeshId; Roblox instances share the mesh. |
| Neon parts | keep small | Neon is cheap but bright; it is the "glow" of the style. |
| Point lights | 0 per decor, 1 per machine | Phones pay for every light. |
| Roaming mutants | 16 per lab, 128 per server | Animate them on the client (MutantWander from a LocalScript) so nothing replicates per frame. |

## Lighting and sky

Keep the code's lighting (`ClockTime 14.5`, soft fog from 400 to 1600, light-blue fog colour). For the toy look:
`Lighting.Technology = Future` on PC is optional; `ShadowSoftness 0.4`; add `ColorCorrection` with
`Saturation 0.15`, `Contrast 0.05`; `Bloom` with `Intensity 0.6`, `Size 24`, `Threshold 1.6` so Neon parts glow
without washing out; a bright cartoon skybox with puffy clouds (no sun texture).
