# Playtester bug list (translated from Georgian) and how to fix each

Fix all of these in **milestone 1** (see `BUILD_ORDER.md`). Numbers match the tester's list (there is no #33).
Most come from four root causes, so fix those first:

| Root cause | Bugs |
|---|---|
| **A. Movement physics:** the dash and parkour move the character through or onto geometry | 1, 3, 4, 8, 10, 16, 18, 21, 26 |
| **B. Collision shapes:** mesh collisions, stray invisible parts, wrong CollisionFidelity | 2, 5, 6, 9, 19, 27, 32 |
| **C. Monsters:** no despawn or streaming, bad leash, water AI, network ownership | 7, 12, 14, 17 |
| **D. Camera and sky:** the camera clips into geometry; the moon is a world object | 20, 22, 25, 29 |

## Root-cause fixes
**A. Movement physics (dash and parkour)**
- Dash with a `LinearVelocity` (or a scripted CFrame lerp) with a **capped** speed and a short duration. Before
  moving, `workspace:Blockcast` the character's box along the dash path and stop short of any hit. Never use an
  unlimited-force BodyVelocity. Clamp vertical velocity after a dash so you can't be launched.
- Parkour (mantle, vault, wall-run): **shapecast first, then move**. Only climb surfaces tagged `Climbable` (or with a
  clean collision box). Never set the character's CFrame into geometry; if the target spot overlaps anything
  (`GetPartBoundsInBox`), cancel the move.
- Make decorative props **anchored**, and set `CanCollide = false` on small ones, so dashes can't fling them or you.
- On a fling (speed over 200 studs/s without a dash or ability), zero the velocity and restore the last safe position.

**B. Collision shapes**
- For big meshes (houses, stairs, walls, trees) set `CollisionFidelity = Box` or `Hull` **and** add simple invisible
  blocker Parts that match the visible shape (wedges for stairs, cylinders for trunks). Turn mesh collision off
  where the blockers cover it.
- Audit every place for invisible parts with `CanCollide = true` that don't belong (search `Transparency = 1`).
- Seal the map: no gaps under stairs or terrain; set `workspace.FallenPartsDestroyHeight` and teleport fallen players
  back to the last safe spot.

**C. Monsters** (see the design spec, section 9)
- Monsters more than 350 studs from every player go dormant (no AI, not replicated); StreamingEnabled with monster
  models set to Atomic and non-persistent; spawn caps per area.
- Leash: a monster walking back stays hittable and fights back; it only regenerates after 8 s out of combat.
- The server owns monster physics (`SetNetworkOwner(nil)`); play attack animations on the server-owned Animator.

**D. Camera and sky**
- Camera occlusion: use Roblox's popper camera, and fade occluding parts to 70% transparency when they block the
  view. Close all open mesh backs (no peeking inside mountains or buildings).
- The broken moon must never touch the world: re-place it **every frame** at `camera position + direction x 8,000`
  studs (the existing `World_Build/Luau/SkyDome.client.lua` pattern), CastShadow off, never parented to the world.

## The list
**General and the Colosseum (Kindle)**
- [ ] **1.** Items float in the air in the Colosseum, and you get launched on the stairs. (A, B: snap props down
  with a raycast; wedge blockers on the stairs.)
- [ ] **2.** You can clip through the walls under the Colosseum stairs. (B)
- [ ] **3.** Dashing near objects launches you. (A)
- [ ] **4.** Parkour lets you go through walls. (A)
- [ ] **5.** The metro (Underway) has invisible walls, bad hitboxes and wall clipping; "everything needs fixing".
  (B: full collision audit of the Underway.)
- [ ] **6.** Extra boxes stick out of walls. Remove them (also better for performance). (B)
- [ ] **7.** Monsters are visible from very far away and don't despawn, so it lags. (C)
- [ ] **8.** You fly near the truck (parkour again). (A)
- [ ] **9.** Under the stairs an invisible wall takes up a big area; get in there and you're under the map seeing
  everything. (B: seal it; kill-plane plus teleport back.)
- [ ] **10.** Parkour in general. (A: rework with shapecasts and `Climbable` tags.)
- [ ] **11.** The inventory lags. (Pool the grid's cells; never rebuild the whole grid; virtualize long lists.)
- [ ] **12.** Enemies follow you to an edge, then ignore you, heal and walk back; hit them and they don't fight
  back until they're home; sometimes they just run. (C: leash rules.)

**The Drowned Coast ("Water Seven")**
- [ ] **13.** The character acts strangely in water. (Use Terrain water everywhere instead of water Parts; set
  swim animations; Tideborn get their water bonuses here.)
- [ ] **14.** Enemies in the water are badly made. (Spawn swimmers like Ash Crabs and Kelp Horrors in deep water,
  and land enemies only on roofs and shallows; give pathfinding a water cost.)
- [ ] **15.** Buildings float on the water. (Raycast each house down to the sea floor and sink it to the tide line.)
- [ ] **16.** Some buildings are cut in half but still joined; dashing inside gets you stuck. (Fix the meshes, or
  block their interiors with collision; A for the dash.)
- [ ] **17.** Enemy animations stutter in the water, and they hit you while you're up on a building at short
  range. (C: server network ownership; melee checks vertical distance, so no hits past 6 studs up or down unless
  ranged.)
- [ ] **18.** Parkour doesn't work on the buildings. (A: tag roofs, porches and chimneys `Climbable` with clean boxes.)
- [ ] **19.** You can't pass between two close buildings: there's an invisible wall. (B)

**The Frostbound Reach (mountain)**
- [ ] **20.** You can look inside the mountain and even see the events. (D; and keep mission events in private
  pockets, never inside geometry players can see into.)
- [ ] **21.** One wrong parkour move and you roll down and get sent back. (Reduce slopes on the main climb, add
  ledges and rest spots, and don't ragdoll on slopes; A.)
- [ ] **22.** Objects in front of the camera bug it (same as 20). (D)
- [ ] **23.** Extra ice objects were added; they don't fit. Remove them.
- [ ] **24.** Fir trees stand around pointlessly. (Group them along paths and valleys.)
- [ ] **25.** The moon looks stuck inside the mountain. (D)

**The Rootwild (jungle)**
- [ ] **26.** Dashing into trees makes you fly. (A, plus cylinder blockers on trunks.)
- [ ] **27.** A house has a huge hitbox underneath it. (B)
- [ ] **28.** Nothing happens in the houses; they're just decoration. (Add a monster ambush, a loot chest or a clue
  object to each, and use them as mission landmarks.)
- [ ] **29.** The moon glitches through the trees. (D)
- [ ] **30.** There isn't much to do in the jungle. (v3 places 39 constellation missions here; also add canopy
  highway time trials, World Tree boss rotations, rare elites and gathering nodes.)

**The Glasslands**
- [ ] **31.** The trip from the main land is very long and boring. (Add points of interest along the way: mirage
  events, roaming elites, a Starfall Rift spawn point and campfires for fast travel; signpost the Underway's Glass
  Line shortcut; add glide updrafts.)
- [ ] **32.** The flowers' hitbox. (Decorative flowers: `CanCollide = false`, `CanQuery = false`.)

**Controls**
- [ ] **34.** X, left mouse, B, V, C, Z, T and G do nothing. (Use `Luau/Client/InputController.client.lua`: every
  action is bound for PC, gamepad and mobile.)
