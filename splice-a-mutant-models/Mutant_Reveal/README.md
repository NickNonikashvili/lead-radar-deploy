# Mutant Reveal

The "you got a mutant" animation for Grow a Mutant. It is short for weak mutants and becomes a full show for strong ones.

Every level shows the mutant's power on top as a multiplier, such as "10x", "1,139x" or "2,300,000x". The number climbs slowly from 0.0x, rolling like an odometer, through every tier on the way, and stays on the final card.

| Level | Tiers | Preview (with sound) | Length |
|---|---|---|---|
| 1 Pop | Common, Uncommon | `1_Preview_Videos/1_Pop_Uncommon.mp4` | 8.4 s |
| 2 Shine | Rare, Epic | `1_Preview_Videos/2_Shine_Epic.mp4` | 11.7 s |
| 3 Climb | Legendary, Mythic | `1_Preview_Videos/3_Climb_Mythic.mp4` | 14.4 s |
| 4 The Run | Chromatic, Divine, Celestial | `1_Preview_Videos/4_Run_Chromatic.mp4` | 20.5 s |
| 5 Legend | Cosmic, Eternal | `1_Preview_Videos/5_Legend_Eternal.mp4` | 23.0 s |
| Tier 12 | `?@$73.gndkx!` (the Legend, glitched) | `1_Preview_Videos/6_Glitch_Tier12.mp4` | 22.9 s |

`1_Preview_Videos/0_All_Levels.mp4` plays all six back to back. Each length includes 2.4 s of the finished card, which waits for a tap in game.

## Contents

- `Mutant_Reveal_Spec.md`: what to build, for the game-code session. It covers:
  - which level plays for each tier and source,
  - the number on top, and how it climbs and rolls,
  - beat-by-beat timings,
  - layout, colours, the tunnel, the camera and the sprites,
  - the spinning 3D mutant,
  - sounds,
  - the tier 12 version,
  - the safety rules: no full-screen flashing, a Reduced Motion version, and tap to skip.
- `2_Sprites/`: 42 tintable PNGs (glows, rays, sunburst, rings, crack beams, lightning, gates, pedestal, ribbon, egg layers with cap and bottom, shards, confetti).
- `3_Storyboards/`: one sheet per level, with a frame and its time at every beat.
- `tools/`: the preview engine, the video and storyboard renderers, the sound maker, and the mutant turntables (section 9 of the spec).

The previews use six sample mutants rendered from the game's own kits: turntables (72 views each) with `blender/render_reveal_turntables.py`, and still portraits with `blender/render_reveal_portraits.py`. The sprites come from `blender/make_reveal_sprites.py`.
