# Close-view mutant models (LOD0) - Update 3, item 1

Better-looking garden mutants for the **close view only** (LOD0: the full rigged kit, under 120 studs). Far away,
the LOD1 and LOD2 meshes from Update 2 (`Update_v0.6/5_Performance_LOD/`) stay exactly as they are.

## What is in this folder

| File | What |
|---|---|
| `fbx/Kit_<Body>_LOD0.fbx` (64) | The polished kits. **Same structure as** `Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx`: same parts, same part names (`<Group>@<Bone>`, `__Neon_<Colour>`, `__Glass_<Colour>_<NN>`), same `Rig_*` joint markers in the same places, same vertex counts. `ImportFixup.lua` and `RigSetup.lua` work on them unchanged, and the walks and every Update 3 animation play on them. |
| `Palette_Gradient.png` | The new shared texture: 512 px, the same 16 x 16 colour grid as `Palette_Normal.png`. |
| `aura_palettes/Palette_Gradient_<Aura>.png` (12) | The same for the aura palette swaps: Gold, Diamond, Shadow, Toxic, Void, Cosmic, Rainbow1-6. |
| `part_counts.json` | Per body: parts, neon parts, shadow-casting parts, triangles, size, hand-tuned bones, file size. |
| `Before_After_Sheet.png` | All 64 bodies, before (left) and after (right). |
| `closeups/<Body>_Before_After.png` (8) | Big side-by-side views: Wolf, Spider, Mammoth, Yeti, Minotaur, Kraken, Moonbear, Worldroot. |

The pictures use light like Roblox's: one sun with shadows plus flat ambient light, with no ambient occlusion and
no bounce light. They were rendered in Blender, not in Roblox, so check one kit in Studio before you swap all 64.

## What changed

1. **Baked light (all 64).** Each corner of the mesh gets a light value in the texture:
   - creases, armpits, the belly and the space under the chin are darker;
   - the back and the top of the head are a little lighter.

   This uses the parts' own UVs and the one shared texture, so it costs nothing at run time. Roblox has no
   ambient occlusion on meshes, so this is what gives the bodies their shape in game.
2. **Subtle colour variation (all 64).** A soft noise moves each colour slightly lighter or darker and slightly
   warmer or cooler across the body, so big areas are no longer one flat colour.
3. **Dark skins read better.** Very dark colours get a small lift on their lit side. This helps the Wolf, Panther,
   Spider, Bat, Moonbear, Reaper, Cerberus and Quasar keep their shape.
4. **Eyes, teeth and claws:**
   - eye whites and pupils stay flat and pure, so the eyes stay crisp;
   - teeth (`Bone`) never go darker than 82 %;
   - dark claws get a light sheen on their lit side, so they show against dark fur.

   The eyes already had catchlights, and those are kept.
5. **Hand-tuned proportions (12 bodies).** These had the thinnest limbs, which disappear at garden distance.

   | Body | Change |
   |---|---|
   | Wolf | legs 16 % thicker, head 6 % bigger |
   | Panther | legs 20 % thicker, head 5 % bigger |
   | Shark | arms 18 % thicker, legs 14 % thicker |
   | Raptor, Demon | arms and legs 15 % thicker |
   | Rat | arms 15 % thicker, legs 12 % thicker |
   | Beetle | legs 22 % thicker |
   | Spider, Ant, Mantis | legs 20 % thicker (Mantis scythes 10 % thicker) |
   | Unicorn, Qilin | legs 12 % thicker |

   A limb grows around its own centre line, from its joint to the next joint or the foot. **No joint and no foot
   moved**, so the walks still plant the feet in the same spots.

Not changed: the shapes of the other 52 bodies, every trait, aura, element badge and mutation look (they only get
the baked light and the colour variation), the joints, the part names, and LOD1 and LOD2.

## Budgets (measured)

| | Min | Typical | Max | Limit |
|---|---|---|---|---|
| Base body triangles (groups `Body` + `BodySlot_*`) | 4,126 (Golem) | 12,065 | 14,918 (Skyserpent) | about 16K for the close view |
| Biggest single MeshPart | | about 3,000 | 3,332 (Minotaur head) | Roblox: 20,000 per MeshPart |
| Whole kit with every trait, aura, element and mutation (only the equipped ones show) | 122,705 | about 135,000 | 138,189 | |
| FBX file | | about 4.6 MB | 4.96 MB | all 64: 282 MB |
| Materials | | | | 1 textured material (SmoothPlastic + the palette) plus Neon and, on a few bodies, Glass |

## Part count (honest)

The spec asks for about 8-12 parts per mutant. These kits are cut into **rigid parts, one per moving bone** (plus
one per neon colour, plus the `BodySlot_*` pieces that a trait can hide). A part cannot bend, so a body can never
have fewer parts than bones that move on their own. Base body parts, before traits:

- **12 bodies at 12 or fewer:**

  | Body | Parts |
  |---|---|
  | Cobra | 5 |
  | Ouroboros | 5 |
  | Blob | 7 |
  | Slug | 7 |
  | Reaper | 8 |
  | Bat | 10 |
  | Worm | 10 |
  | Leviathan | 10 |
  | Mole | 11 |
  | Frog | 11 |
  | Owl | 12 |
  | Shark | 12 |

- **27 bodies at 13-20** (most four-legged and two-legged bodies; for example Wolf 14, Mammoth 15, Dragon 18).
- **25 bodies above 20.** These are the many-legged and glowing ones:

  | Body | Parts |
  |---|---|
  | Shardback | 52 |
  | Prismstag | 44 |
  | Jellyfish | 38 |
  | Orbweaver | 35 |
  | Glasswing | 34 |
  | Spider | 30 |
  | Scorpion | 25 |
  | Crab | 23 |

  Most of the extra parts are neon pieces in several colours.

Two ways to go lower. Neither is done here, because neither can be tested outside Roblox:

1. **One neon part per bone.** This brings 14 bodies to 12 or fewer, with a median of 17. It needs a Neon MeshPart
   that takes its colours from a texture. Test one in Studio first: if Neon ignores the texture there, keep the
   neon parts as they are. The `neon_if_one_per_bone` and `parts_if_neon_merged` numbers in `part_counts.json` show
   the gain.
2. **Skinned meshes.** One mesh per material (and per hideable `BodySlot_*` piece), bent by Bones instead of
   Motor6D parts, would bring every body to a handful of parts. It needs a new export with an armature, a Studio
   test of the 3D Importer, and the animation player driving `Bone.Transform` instead of `Motor6D.Transform` (the pose data is the same). This is the right
   next step if part count turns out to matter in testing. It is not done in this pack.

Every LOD0 paint part uses the same texture, so many copies of the same mutant share meshes and draw cheaply. The
Update 2 caps (60 animated kits per client, LOD1 past the cap) still apply.

## How to swap them in

1. Upload `Palette_Gradient.png` and the 12 `aura_palettes/Palette_Gradient_<Aura>.png` as Images. Note the ids.
2. Import `fbx/Kit_<Body>_LOD0.fbx` with the 3D Importer, exactly like the walk kits. In `ImportFixup.lua`, set
   `PALETTE_TEXTURE` to the `Palette_Gradient` id, run it, then run `RigSetup.lua` (it reads the body name from
   `Kit_<Body>`, so the `_LOD0` ending is fine). Rename the model to `Kit_<Body>` and put it where the walk kits
   were. Nothing else in the game needs to know about the change.
3. **Auras:** the full model's aura swap now uses `Palette_Gradient_<Aura>` instead of `Palette_<Aura>`. LOD1 and
   LOD2 keep `MutantPalette_<Aura>`, because their UVs point at the middle of each colour cell, and the middle of a
   gradient cell is about 20 % darker.
4. **Shadows (close view only):**
   - `CastShadow = true` only on the kit's paint parts (no `__Neon_` or `__Glass_` in the name) of the groups
     `Body`, `BodySlot_*` and `Trait_*` that are at least 0.5 studs long in some direction;
   - `CastShadow = false` on neon, glass, `Aura_*`, `Element_*` and `Mutation_*` parts, on parts under 0.5 studs,
     and on the invisible `Rig_*` joint parts (RigSetup already turns those off);
   - LOD1 and LOD2 never cast shadows (Update 2).

   That is 1 to 22 shadow-casting parts per base body (11 on average; the `cast_shadow` count in
   `part_counts.json`). Set it once when you prepare the kits in Studio, not at run time.

If an old flat palette is used by mistake, nothing breaks: every UV still sits inside its own colour cell, so the
colours are right and only the shading is lost.

## Checks done

- Each LOD0 kit was compared with its walk kit: part names, vertex count in every part, `Rig_*` marker positions
  and the colour cells used by every part.
  - **62 of 64 match exactly** (only the UVs inside each cell moved).
  - **2 kits differ in one mutation overlay**, because that overlay's random scatter came out a little different
    in this build:
    - Qilin `Mutation_Frozen`: the ice bits sit in slightly different spots, and one piece rides on `LegL1` and
      `Root` instead of `ShinL1`;
    - Raptor `Mutation_Shocked`: different neon spark pieces.

    These parts still ride on valid bones and look the same in kind. RigSetup handles them like any other part.
- No joint marker moved in any kit, including the 12 hand-tuned bodies.
- The before/after pictures of all 64 bodies were checked by eye, plus the eight big close-ups.

## Limits

- **This is a polish pass, not a new sculpt.** The shapes are the v0.4 shapes, except for the 12 tuned bodies.
  The biggest gain is the shading, which shows most on big plain bodies: Mammoth, Yeti, Minotaur, Kraken, Moonbear
  and Worldroot. Small or busy bodies (insects, crystal and voxel bodies) change little.
- **The light is baked at the rest pose.** When a leg swings away from the body, the inside of the leg stays a
  little darker than it would be. In practice this is hard to see.
- **Roblox may reduce texture quality** on low-end phones. The gradients then get softer, but the colours stay
  correct.
- **Part counts are as listed above.** About 8-12 parts per mutant for every body needs the skinned-mesh step.

## Rebuild

From `splice-a-mutant-models/blender`, using a Python that has `bpy`:

```bash
python u3/lod0_palette.py <dir>                 # Palette_Gradient*.png
python u3/lod0_polish.py <out> all              # kits + before/after renders
python u3/lod0_sheets.py <render dir> <out> Wolf,Spider,...
```

`lod0_polish.py` builds each kit with the same code as `anim/export_walks.py`. It joins the parts with bmesh
instead of `bpy.ops.object.join`, which gives the same result about 12 times faster. Then it hand-tunes the listed
bodies (the `TUNE` table), bakes the light into the UVs (14 rays per corner against the body), and exports.
