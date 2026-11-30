# AFTERSKY asset build conventions (read fully before building)

We are producing **every 3D model needed to build AFTERSKY in Roblox Studio**, procedurally in Blender 4.0
(headless), at a **near-realistic** quality bar: believable proportions, real-world construction detail,
bevelled edges, smooth shading, and baked PBR textures (Color / Normal / Roughness / Metalness) that Roblox
uses through `SurfaceAppearance`.

- Design doc (plain text): `/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/AFTERSKY_GDD.txt`
- Toolkit: `_Source/aftersky_kit/core.py` (geometry + export) and `_Source/aftersky_kit/materials.py` (materials).
  **Do not edit these two files** (other builders use them at the same time). If something is broken,
  work around it in your own generator and mention it in your final report.
- Worked examples: `_Source/examples/example_assets.py` (weapon, organic rigged creature, vehicle prop).
  Their renders are in `_Previews/_Examples/`.
- Output root: `/workspace/lead-radar-deploy/AFTERSKY_Assets` (all paths below are relative to it).

## Art direction (from the GDD, "Ash and Starlight")
- Post-apocalyptic Earth ~10,000 years after the end, which players mistake for a fantasy world.
  Ruins, rust, bone, faded paint and ash. The world is **desaturated**. Strong colour comes only
  from light: constellation powers and the few lamps that still burn.
- Grade light colours: Historical = amber/bronze (`glow_amber`, `glow_bronze`). Fable = silver-blue
  (`glow_silverblue`). God Tier = white-gold (`glow_whitegold`, `glow_star`). ??? = black light with a
  thin white edge (`void` plus `glow_void_edge`).
- Rarity: Common is scrap and found objects. Uncommon is cleaner. Rare adds a better material and
  accents. Epic is ornate. Legendary has a unique silhouette and fine materials. Mythic adds a few
  `glow_*` accents (it "glows"). Celestial is the most refined: white-gold metal plus `glow_whitegold` /
  `glow_star` starlight accents.
- Most items are **made from the old world**: rebar, stop signs, car doors, pipes, PVC and so on.
  Read each item's name and effect and model it so a player can tell what it is at a glance.
- **No blood or gore** (Roblox rules): hits spark ash and ink. No real-world brand logos or text.

## Toolkit cheat-sheet
```python
import sys, os; sys.path.insert(0, "/workspace/lead-radar-deploy/AFTERSKY_Assets/_Source")
from aftersky_kit import core as K
from aftersky_kit.core import (box, cyl, cone, sphere, ico, tube, blade, slab, lathe, torus, rock, sheet,
    wedge, skin_body, make_bone, smooth, add_noise, subdivide, bend, taper, move, dup, mirror, safe_name)
```
- Units: **1 Blender unit = 1 stud**. Z is up. `rot=` angles are in degrees. `color=` takes a **material preset**.
- Primitives: `box(size, loc, rot, color, bevel, taper)`, `cyl(r, h, ..., r_top, segs)`, `cone`,
  `sphere`, `ico`, `rock(seed=)`, `torus(R, r, arc=)`, `lathe([(radius, z), ...])` (handles, pommels,
  bottles, lamps, columns), `tube(points, radius|[radii], smooth=N, flat=)` (cables, limbs, horns,
  bow limbs, roots, tentacles), `slab(outline2d, thickness)` (flat shapes such as signs and plates),
  `blade(outline2d, thickness, spine=, flat=)` (sharpened edges), `sheet(w, h, shape=f(u, v))`
  (cloaks, banners, cloth), `wedge`.
- Organic shapes: `skin_body(nodes, edges, radii, color, subdiv=2, lumpy=0.03)` builds a smooth
  creature, tree or root from a skeleton graph. **Use it for every creature body, limb and organic shape.**
  `smooth(ob, levels)` rounds off any primitive. `add_noise(ob, amount)` gives an organic surface.
  `subdivide` + `bend` / `taper` shape the geometry.
- Helpers: `move(ob, loc, rot, scale)` bakes a transform in (rotation is about the world origin, so
  rotate first, then translate). `dup(ob, ...)`, `mirror(ob, "X")`.
- Materials, by kind:
  - Metal: `steel`, `steel_dark`, `steel_light`, `iron`, `gunmetal`, `chrome`, `silver`, `gold`,
    `brass`, `bronze`, `copper`, `lead`, `verdigris`
  - Rust: `rust`, `rust_dark`, `rust_light`
  - Paint: `paint_red`, `paint_yellow`, `paint_white`, `paint_blue`, `paint_green`, `paint_orange`,
    `hivis`, `hivis_orange`
  - Wood and organic: `wood`, `wood_dark`, `wood_light`, `driftwood`, `bark`, `bark_dark`, `thorn`,
    `leaf*`, `moss`, `grass`, `kelp`, `mushroom`
  - Leather and fabric: `leather`, `leather_dark`, `cloth_red`, `cloth_blue`, `cloth_green`,
    `cloth_grey`, `cloth_black`, `cloth_white`, `cloth_purple`, `cloth_brown`, `burlap`, `canvas`,
    `tarp_blue`, `tape_grey`
  - Stone and ground: `stone`, `stone_dark`, `concrete`, `concrete_dark`, `asphalt`, `sand`, `dirt`,
    `mud`, `coral`, `ash*`, `soot`, `charcoal`, `dust`
  - Glass and ice: `glass`, `glass_dark`, `glass_green`, `glass_amber`, `crystal`, `obsidian`,
    `glass_sand`, `mirror`, `ice`, `ice_dark`, `frost`, `snow`, `water`, `brine`
  - Plastic and rubber: `plastic_white`, `plastic_grey`, `plastic_black`, `pvc`, `traffic_cone`, `rubber`
  - Creature: `skin_pale`, `skin_tan`, `skin_dark`, `flesh_ash`, `hollow_grey`, `fur_grey`,
    `fur_dark`, `fur_white`, `fur_red`, `chitin`, `chitin_red`, `feather`, `feather_white`, `bone`,
    `bone_dark`, `bone_white`, `horn`, `tooth`
  - Paper, ink and wax: `paper`, `ink`, `wax`
  - Rarity enamel: `r_common`, `r_uncommon`, `r_rare`, `r_epic`, `r_legendary`, `r_mythic`, `r_celestial`
  - Gems: `ruby`, `sapphire`, `emerald`, `topaz`, `amethyst`, `onyx`, `opal`, `diamond`, `jade`, `pearl`
  - Glow (always split into a separate Neon mesh): `glow_amber`, `glow_bronze`, `glow_silverblue`,
    `glow_whitegold`, `glow_star`, `glow_void_edge`, `glow_ember`, `glow_fire`, `glow_lantern`,
    `glow_cyan`, `glow_stardust`, `glow_red`, `glow_purple`, `glow_green`, `glow_ice`, `glow_ink`,
    `glow_gold`, `glow_pink`, `glow_aurora`, `glow_white`
  - Black: `void`
  - New presets: `K.define_material("tow_paint", "painted", "b5651d", rust=0.6)`. The kinds are
    metal, rust, painted, patina, wood, leather, fabric, stone, concrete, asphalt, ash, sand, soil,
    glass, ice, snow, water, plastic, rubber, enamel, skin, fur, chitin, feather, bone, bark, plant,
    paper, ink, gem, wax, glow and void. Parameters include `rough=`, `rust=`, `tarnish=`, `weave=`,
    `coarse=` and `weathered=`. Define presets at module level and give them unique names prefixed
    with your group, e.g. `wpn_ozzie_steel`.
- Export: `K.export_asset(parts, name, category, origin=..., rig=..., roblox="usage note", tex=None)`.
  It bevels, smooths, unwraps, bakes the PBR maps, writes the FBX and textures to `<category>/<name>/`
  and the preview to `_Previews/<category>/<name>.png`, then appends to the manifest.
  Triangles are automatically limited to 18.5k per mesh. Textures default to 512 for assets under
  6 studs and 1024 otherwise (Roblox's maximum is 1024).
- Batches: write one builder function per asset, then call
  `K.run_batch([(name, fn), ...])` at the end of your script. Run it with
  `cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/generators/<yours>.py 2>&1 | grep -E "\[AK\]|Error|Traceback|line "`
  - `AK_ONLY="Name1,Name2"` rebuilds only those builders.
  - `AK_TEX=128` gives a fast draft bake while you iterate on shapes. **The final run must not set AK_TEX.**
  - Run **only one Blender process at a time**. Several builders share 4 CPU cores.
- Review: `python3 _Source/tools/contact_sheet.py _Previews/<your category> /tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/<you>_sheet.png 5 220`,
  then open the PNG with the Read tool and **look at it**. Fix anything unrecognisable, broken,
  floating, inside-out or badly proportioned, and re-run those builders.

## Naming, folders, pivots
- Asset name = `safe_name("<exact GDD item name>")`, e.g. `Clerks_Letter_Opener` or `Broken_Watch_312`.
- Every asset goes into its own folder: `<Category>/<Name>/<Name>.fbx` plus its textures. Use only
  the category folders you were assigned.
- **Characters and creatures**: face **-Y**, feet on z=0, `origin="bottom"`. Humanoids are about
  5–7 studs tall (a player is ~5.2). Scale everything else from the GDD description ("ash moths
  the size of cars": a car is ~16 studs long).
- **Melee weapons, staves and spears**: grip centre at the origin (`origin=(0, 0, 0)`, so build
  around it), shaft or blade pointing **+Z**, cutting edge facing **-Y**. One-handed swords are
  ~4–4.5 studs long overall, greatswords 6–7, daggers ~2, spears 7–9, scythes ~6.
- **Guns and crossbows**: grip at the origin, barrel pointing **-Y**, top facing +Z. Pistols are ~1.6
  studs long, rifles 4–5. **Bows**: limbs along Z, string toward +Y, grip at the origin, about 4.5
  studs tall.
- **Shields**: outer face toward **-Y**, origin at the arm grip on the back.
- **Paired gear** (gloves, gauntlets, boots): export two assets, `<Name>_L` and `<Name>_R`.
- **Wearables** are rigid accessories. Build them around this R15 reference body (feet at z=0,
  facing -Y). Set `origin=` to the named attachment point and put that name in `roblox=`, e.g.
  `roblox="Accessory, HatAttachment"`. In Studio the Accessory Fitting Tool can refit them.
  - Head: centre (0, 0, 4.6), cube ~1.2. Its top (HatAttachment) is at (0, 0, 5.2). FaceFront is at
    (0, -0.6, 4.6) and Neck at (0, 0, 4.0).
  - UpperTorso: centre (0, 0, 3.2), size 2 wide × 1 deep × 1.6 tall. BodyFront is at (0, -0.5, 3.2),
    BodyBack at (0, 0.5, 3.2) and the shoulders at (±1.0, 0, 3.85).
  - WaistCenter: (0, 0, 2.2). Arms hang at x=±1.5, and the hands are centred near (±1.5, 0, 1.7).
  - Feet: centred at (±0.5, 0, 0.2), about 1 × 1.2 × 0.4.
- **Static props and buildings**: `origin="bottom"`, to be anchored in Studio. Use real-world scale
  (door ~7–8 studs high, storey ~12–14 studs, road lane ~12 studs, car ~16 studs long, semi-truck cab
  ~10 studs high). Large structures should be split into **modular assets of ≤ ~40 studs** so the
  texture density stays good: wall and floor modules, tower segments, bridge spans and so on. They
  snap together on a stud grid, and their sizes go in `notes=`. Ground and mountains are Roblox
  Terrain, so don't model them. Model only rock formations, cliffs and props.
- **Creatures**: use a rig. `make_bone(name, head, tail, parent, parts=[rigid parts])`. Any part not
  listed in a bone (the skin_body) is weighted automatically. Name humanoid bones like R15 (Root,
  LowerTorso, UpperTorso, Head, LeftUpperArm, LeftLowerArm, LeftHand, RightUpperArm, ...,
  LeftUpperLeg, LeftLowerLeg, LeftFoot, ...). Name animal bones descriptively (Spine, Chest, Neck,
  Head, Jaw, Tail1..n, LegFL_Upper, LegFL_Lower, WingL...). Eyes and other glowing bits use `glow_*`.
- Glow parts become `<Name>_Glow` meshes (set to Neon in Studio). Use them sparingly and for a reason.

## Quality bar
- Recognisable at a glance and true to the GDD description. Several distinct parts and materials,
  with real construction detail: rivets, wraps, straps, seams, bolts, panel lines, chips.
- No floating parts, no z-fighting coplanar faces, no inside-out geometry. Parts should overlap or
  interpenetrate slightly so they look attached.
- Silhouette first, then mid-detail, then small detail. Prefer more `lathe`/`tube`/`skin_body`
  segments over blocky boxes for anything curved or organic.
- Budgets: small items 0.5–4k triangles, held items and wearables 1.5–8k, creatures 5–18k, and
  bosses and buildings up to 18.5k per asset.

## Final report (your last message)
Report how many assets you built and where. List any GDD items you could not build and why, any
toolkit problems you hit, and the 3–5 assets you're least happy with.
