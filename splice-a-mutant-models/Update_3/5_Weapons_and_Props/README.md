# 5 · Weapons and props (spec item 6, plus the Essence Shop and Arena gate)

Original models in the game's chunky style, the shared palette texture, sizes in studs.

## What is where

| Path | What |
|---|---|
| `fbx/Swords/Sword_<Name>.fbx` | 25 swords (5 Sword Stands x 5 rarities) |
| `fbx/Pistols/Pistol_<Name>.fbx` | 15 pistols (3 Pistol Stands x 5 rarities) |
| `fbx/WeaponProps/` | `Stand_Sword_Island1/4/7/10/12`, `Stand_Pistol_Feral/Frozen/Abyss`, `Machine_EssenceShop`, `Arena_Gate` |
| `icons/Icon_<Id>.png` | 40 weapon icons, 512 px, transparent |
| `Swords_Sheet.png`, `Pistols_Sheet.png` | every weapon with its rarity and trail / tracer colours |
| `previews/<Prop>.png` | prop renders (the weapons on the stands are preview-only, not in the FBX) |
| `vfx/` | weapon effect textures, white so the game can tint them; `VFX_Weapons_Sheet.png` shows them tinted |
| `weapons_art.json` | per weapon: name, stand, rarity, colours, size, tris, marker offsets; per prop: size, parts, slots |
| `models_u3.json` | raw build data (sizes, every part name, tris) |
| `textures/` | the shared palette (same as earlier packs) |

Rebuild: `python blender/u3/weapons_u3.py --out Update_3/5_Weapons_and_Props` (needs `bpy`), then
`u3/weapon_sheets_u3.py`, `u3/weapon_vfx_u3.py` and `u3/weapons_json_u3.py` with the same folder.

## Import

Same as the earlier packs: 3D Importer, then run `ImportFixup.lua` (Update_v0.6 `tools/`) on the model. It turns
`__Neon_<Colour>` parts into Neon and `__Glass_<Colour>_<NN>` parts into Glass, and keeps the palette texture on the rest.

## Weapons

- **Grip at the origin.** The blade or barrel points forward. Sword blades are flat: the sharp edge is down, the
  flat sides face left and right.
- **Lengths:** swords 3.6 (Rusty Blade) to 5.3 studs (Omega Mutant Blade); pistols 1.1 to 1.85; the Leviathan
  Cannon is 2.4. Bigger rarity = bigger and more glow. Commons have no Neon (Magma Brand and Cosmic Edge have tiny
  glowing cracks / stars).
- **Triangles:** 670 to 5,600 per weapon (most 1,200 to 2,800).
- **Marker parts** (tiny cubes): `<Id>_Att_Grip`, `<Id>_Att_BladeBase`, `<Id>_Att_BladeTip` (swords),
  `<Id>_Att_Muzzle` (pistols). Put an Attachment at each one's centre, then delete or hide the cube
  (Transparency 1, CanCollide/CanQuery/CanTouch off). Weld every other part to one Handle part.
- **Holding:** the `Grip` attachment goes on the right hand's grip (`RightGripAttachment`). Swords point forward
  out of the fist; pistols point forward with the grip in the palm.

### Effects (use the colours in `weapons_art.json`)

| Effect | Texture | Setup |
|---|---|---|
| Sword trail | `vfx/Sword_Trail.png` | `Trail` from `BladeBase` to `BladeTip`. Color = `trail.start` -> `trail.finish`, LightEmission 1, Lifetime 0.18 s, Transparency 0 -> 1. On only while swinging. |
| Slash | `vfx/Slash_Arc_4x4.png` (Grid4x4) | one particle per swing, 0.2 s, Size 6-8, colour `trail.start`, in front of the player, rotated to the swing |
| Heavy slash | `vfx/Slash_Heavy_Arc.png` | the last hit of the combo / charged hit: one wide arc, 0.3 s, Size 10-12 |
| Muzzle flash | `vfx/Muzzle_Flash_2x2.png` (Grid2x2) | `:Emit(1)` at `Muzzle` per shot, Lifetime 0.06 s, Size 0.8-1.2, colour `muzzleFlash` |
| Tracer | `vfx/Tracer.png` | a `Beam` from `Muzzle` to the hit point for 0.08 s, Width 0.15, colour `tracer.start` -> `tracer.finish`, head (bright end) at the hit |
| Hit sparks | `vfx/Impact_Sparks_4x4.png` (Grid4x4) | one particle at the hit point, 0.25 s, Size 2-3, colour `hitSpark` |
| Duplicate = +1 level | `vfx/LevelUp_Burst_4x4.png` (Grid4x4) + `vfx/LevelUp_Sparkle.png` | burst once on the weapon icon / model, 0.6 s, colour = rarity colour; a few sparkles twinkle after |

All effects come from pools (no new instances per shot). **Reduced Motion:** no slash flipbook (keep the trail,
Lifetime 0.1 s), muzzle flash half size, no light flash, one spark particle, no screen shake. Never flash the screen.
A PointLight on the muzzle, if used, stays small (Range 6, Brightness 1) and is off in Reduced Motion.

## Props

All have the pivot at the bottom centre and the front facing forward. Parts the code uses are named by suffix:

| Model | Size (w x d x h) | Parts for the code |
|---|---|---|
| `Stand_Sword_Island<N>` (N = 1, 4, 7, 10, 12) | 12.5 x 8.9 x 10.7 | `_Slot1`..`_Slot5`: where each sword's grip goes, blade up, flat side to the front, sword shown at 1.2x (`Model:ScaleTo(1.2)`); Slot1 = Common (left, lowest pad) to Slot5 = Legendary (right, highest). `_Beam1`..`_Beam5`: glass light columns (tint to the rarity colour). `_Accent`: neon trim and sword emblem. `_Sign`: face for the SurfaceGui (name, odds, price). `_Button`: roll button (ProximityPrompt). |
| `Stand_Pistol_Feral/Frozen/Abyss` | 10 x 7.8 x 8.4 | `_Slot1`..`_Slot5`: the centre of each hanging pistol (use its bounding-box centre, not the grip), barrel to the right, left side to the front, shown at 1.5x. Top row Common, Uncommon, Rare; bottom row Epic, Legendary. `_Accent`, `_Sign`, `_Button` as above. |
| `Machine_EssenceShop` | 11 x 11 x 8.3 | `_Chamber` (glass), `_Core` (spin it; tint it the rolled essence), `_Ring` (spins on top), `_Orb_Fire/_Orb_Lightning/_Orb_Water/_Orb_Acid` (light the rolled one, dim the rest), `_Pipe_<Essence>`, `_Button`, `_Sign` |
| `Arena_Gate` | 12.6 x 3.4 x 10 | `_Door` (slide up 7 studs to release a wave, 0.6 s), `_Void` (dark back), `_Trim` (neon red), `_Light1`, `_Light2` (slow pulse when a wave starts, never a strobe) |

Island accents of the Sword Stands: Island 1 NeonCyan with crystals, 4 NeonBlue with ice, 7 NeonYellow with
lightning rods, 10 NeonOrange with coral, 12 NeonPurple with void orbs. Pistol Stands: Feral NeonOrange (bone tusks,
moss), Frozen NeonCyan (icicles, ice crystals), Abyss NeonPurple (coral, glowing pearls).
Essence colours on the machine: Fire NeonOrange, Lightning NeonYellow, Water NeonBlue, Acid ToxicGreen.
