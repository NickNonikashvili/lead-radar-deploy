# Mutant Reveal v3 (3D)

The new "you got a mutant" animation. A real 3D reveal instead of the v2 2D one: a glowing core blasts up a shaft and
smashes through one ring-gate per rarity tier while a big **1 in X** counter climbs tier by tier, then it flies onto a
platform, cracks, bursts, and the mutant drops out and lands. It ends on the v2-style end card. No ribbons, no 2D egg,
no 2D tunnel.

Start with `1_Preview_Videos/0_All_Levels.mp4`, then read `Mutant_Reveal_v3_Spec.md`.

## What is in this folder

| File | What | Size |
|---|---|---|
| `README.md` | this file | |
| `Mutant_Reveal_v3_Spec.md` | **the Roblox build spec**: tiers and lengths, beat sheets, camera, counter, every part and colour, sounds, card UI, skip, sources, tier 12, Reduced Motion, no flashing, phones, performance budget, files | 59 KB |
| `1_Preview_Videos/0_All_Levels.mp4` | 88.6 s, 1280 × 720, 30 fps, with sound. All six back to back, in tier order. | 37.5 MB |
| `1_Preview_Videos/1_Pop_Uncommon.mp4` | 5.8 s, 1280 × 720, 30 fps, with sound. Crab, 1 in 25 (Uncommon), from Sprout Stand. 1 gate. | 2.1 MB |
| `1_Preview_Videos/2_Shine_Epic.mp4` | 8.9 s, 1280 × 720, 30 fps, with sound. Horned Wolf, 1 in 1.6K (Epic), from Bloom Stand. 3 gates. | 3.4 MB |
| `1_Preview_Videos/3_Climb_Mythic.mp4` | 12.2 s, 1280 × 720, 30 fps, with sound. Gold Dragon, 1 in 125K (Mythic), from a Mythic Egg. 5 gates. | 5.2 MB |
| `1_Preview_Videos/4_Ascend_Celestial.mp4` | 17.0 s, 1280 × 720, 30 fps, with sound. Moonmoth, 1 in 400M (Celestial), spliced. 8 gates, world news. | 7.3 MB |
| `1_Preview_Videos/5_Legend_Eternal.mp4` | 20.5 s, 1280 × 720, 30 fps, with sound. Ouroboros (Huge), 1 in 1.5T (Eternal), spliced. 10 gates, world news. | 8.7 MB |
| `1_Preview_Videos/6_Glitch_Tier12.mp4` | 24.2 s, 1280 × 720, 30 fps, with sound. Glitch, 1 in 7.3Qa (tier 12), spliced. 11 gates; the world tears at the last one. | 10.7 MB |
| `2_Storyboards/1_Pop_Uncommon_Storyboard.png` | key frames of that video with their beat times | 1.7 MB |
| `2_Storyboards/2_Shine_Epic_Storyboard.png` | key frames of that video with their beat times | 2.0 MB |
| `2_Storyboards/3_Climb_Mythic_Storyboard.png` | key frames of that video with their beat times | 2.5 MB |
| `2_Storyboards/4_Ascend_Celestial_Storyboard.png` | key frames of that video with their beat times | 2.6 MB |
| `2_Storyboards/5_Legend_Eternal_Storyboard.png` | key frames of that video with their beat times | 2.9 MB |
| `2_Storyboards/6_Glitch_Tier12_Storyboard.png` | key frames of that video with their beat times | 2.8 MB |
| `3_Models/Reveal_*.fbx` | 12 props: gate ring (16 segments), gate skin, gate chunk, core (14 shards, heart, cage), shockwave ring, launch pad, summit platform, beam, sunburst blade, shaft bits (rail, hoop, rock, crystal), counter plate (with a SurfaceGui face), 3D glyphs (A–Z, 0–9, symbols). The model table is at the end of the spec. | 1.4 MB total |
| `3_Models/previews/` | one PNG per prop, plus `0_All_Props.png` | 2.7 MB total |
| `tools/` | the scripts that made everything (below), the fonts, and the six `timeline.json` files | 682 KB total |

## How it was made (to change it and render again)

All in `tools/`. Needs Blender 5.x as the `bpy` Python module, Node with Playwright (Chromium), ffmpeg, numpy and Pillow.

1. `python tools/reveal3d.py LEVEL --res 800x450 --samples 6 --nomb --out tools/out/final_LEVEL` renders the 3D frames
   and `timeline.json` (every beat time) for one level (`pop`, `shine`, `climb`, `ascend`, `legend`, `glitch`). The
   levels, mutants, X values and gate gaps are in `LEVELS` at the top of the script. It uses the repo's
   `blender/make_marketing.py` and `blender/sam/core.py` for the mutant kits. About 4–8 s a frame on 4 CPU cores.
2. `python tools/finish.py LEVEL` draws the 2D card UI (`tools/overlay/`, in a headless browser), makes the sound
   (`tools/make_sound3.py`), composites and encodes the video into `1_Preview_Videos/`, and makes the storyboard.
   `python tools/finish.py --reel` joins the six videos into `0_All_Levels.mp4`.
3. `python tools/export_props.py tools/out/props` builds the props (FBX, preview PNGs and `props.txt`); copy them to
   `3_Models/`.
4. From inside `tools/`: `python tier_table.py` then `python build_spec.py ../Mutant_Reveal_v3_Spec.md out` rebuilds
   the spec from `spec_template.md`, with the tier, beat and model tables taken from the timelines and `out/props/props.txt`.

Fonts: Fredoka (SIL Open Font License, `tools/OFL_Fredoka.txt`; `Fredoka-Bold.ttf` is the bold instance of the variable
font) and Nunito (SIL OFL, `tools/overlay/fonts/`). Everything else (models, sounds, effects) is original and made by these
scripts.
