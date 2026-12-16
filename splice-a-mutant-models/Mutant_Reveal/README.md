# Mutant Reveal

A new "you got a mutant" animation for Grow a Mutant. It is quick for weak mutants and becomes a full show for strong ones. Every level shows the POWER counter on top, climbing through the tiers and staying on the final card.

| Level | Tiers | Preview |
|---|---|---|
| 1 Pop | Common, Uncommon | `1_Preview_Videos/1_Pop_Common.mp4` |
| 2 Shine | Rare, Epic | `1_Preview_Videos/2_Shine_Epic.mp4` |
| 3 Climb | Legendary, Mythic | `1_Preview_Videos/3_Climb_Mythic.mp4` |
| 4 The Run | Chromatic, Divine, Celestial | `1_Preview_Videos/4_Run_Chromatic.mp4` |
| 5 Legend | Cosmic, Eternal | `1_Preview_Videos/5_Legend_Eternal.mp4` |
| Tier 12 | `?@$73.gndkx!` (the Legend, glitched) | `1_Preview_Videos/6_Glitch_Tier12.mp4` |

`1_Preview_Videos/0_All_Levels.mp4` plays all six back to back.

## Contents

- `Mutant_Reveal_Spec.md`: what to build, for the game-code session. It covers:
  - which level plays for each tier and source,
  - beat-by-beat timings,
  - layout, colours and sprites,
  - sounds,
  - the tier 12 version,
  - the safety rules: no full-screen flashing, a Reduced Motion version, and tap to skip.
- `2_Sprites/`: 32 tintable PNGs (glows, rays, rings, lightning, gates, egg layers, shards, confetti).
- `3_Storyboards/`: one sheet per level, with a frame and its time at every beat.
- `tools/`: the preview engine and the scripts that render the videos and storyboards (section 9 of the spec).

The previews use six sample mutants rendered from the game's own kits with `blender/render_reveal_portraits.py`. The sprites come from `blender/make_reveal_sprites.py`.
