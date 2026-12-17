# Grow a Mutant: Walk Animations

A walk cycle for every one of the 64 mutant bodies (the 32 from v0.3 and the 32 from the v0.4 roster
expansion). Mutants with legs really step: feet stay planted on the ground, knees bend and hips stay on the
body. The rest move in their own way: Blob and Frog hop, Slug glides, Kraken drifts on rippling tentacles,
Worm, Leviathan and Cobra slither, Reaper, Angel, Hornet, Jellyfish, Singularity and Null float, Starwhale,
Piranha, Haloray and Skyserpent swim through the air, and Ouroboros turns side-on and rolls like a hoop.

The kits are the game kits, cut into pieces at their joints. Since v0.4 they also carry the 16 new traits
and the 12 mutation overlays, and those pieces move with the joint they sit on.

## Already set up the first 32 walks?

The 32 v0.3 walks are unchanged: same joints, same keyframes, same numbers. Their published animation ids
still work. You only need to:

1. Re-import **all 64** kits from `2_Rigged_Kits/` (the old 32 gained the new trait and mutation parts), then
   run steps 3, 4 and 6 below on them.
2. Publish only the **32 new walks** (step 5): Ant, Gecko, Mole, Hornet, Piranha, Porcupine, Owl, Cobra,
   Raptor, Jellyfish, Panther, Mammoth, Basilisk, Minotaur, Manticore, Cerberus, Thunderbird, Wyvern,
   Prismstag, Shardback, Glasswing, Qilin, Haloray, Sunscarab, Orbweaver, Skyserpent, Moonbear, Singularity,
   Quasar, Chronowyrm, Worldroot and Null.
3. Copy your 32 existing ids into the new `MutantWalkData.lua`, which has an empty `animationId` for every
   body.

## Look at these first

1. `1_Previews/All_Walks.mp4`: all 64 walking side by side, in roster order.
2. `1_Previews/gif/Walk_<Body>.gif` and `1_Previews/mp4/Walk_<Body>.mp4`: one clip per mutant. The floor is a
   1-stud checker that moves at the mutant's natural speed, so you can see the feet do not slide.
3. `1_Previews/All_Walks_Sheet.png`: one still of each.

## What is in the folder

| Path | What it is |
|---|---|
| `1_Previews/` | the clips above |
| `2_Rigged_Kits/Kit_<Body>.fbx` | the 64 kits with every trait, aura, element, mutation overlay and the Feral brows, cut at the joints and carrying tiny joint markers |
| `3_Animations/MutantWalks.rbxmx` | one folder with the 64 looping walk animations, `Walk_<Body>` |
| `3_Animations/MutantWalkData.lua` (and `walk_data.json`) | numbers per mutant: natural speed, cycle length, joints, and an empty `animationId` for you to fill in |
| `4_Tools/RigSetup.lua` | the Studio command-bar tool that turns an imported kit into an animated rig |
| `4_Tools/ImportFixup.lua` | the usual material fixer (the same one as in the World Redesign) |
| `Walk_Spec.md` | how the rigs and walks are built, with every mutant's numbers |
| `CODE_SESSION_BRIEF.md` | what the game-code session has to change to play the walks |

## What you do in Studio (about an hour)

The code session can't import models or publish animations, so these steps are yours.

1. **Insert the animations.** File > Insert from File > `3_Animations/MutantWalks.rbxmx`. Move the
   `MutantWalks` folder to ServerStorage.
2. **Import the 64 rigged kits** from `2_Rigged_Kits/` with the 3D Importer, as you did for the v0.3 kits.
   Don't rotate or scale them.
3. **Fix the materials.** Select the imported kits and run `4_Tools/ImportFixup.lua` in the Command Bar
   (View > Command Bar), as before.
4. **Make the rigs.** With the kits still selected, paste `4_Tools/RigSetup.lua` into the Command Bar and
   press Enter. The Output shows one `[RigSetup] Kit_<Body>: ok` line per kit. It stops on any kit that came in
   at the wrong size, tilted or mirrored, and says why.
5. **Publish the 64 walks.** Open the Animation Editor (Avatar tab), click a kit, then ⋯ > Load >
   `Walk_<Body>` > ⋯ > Publish to Roblox. Copy the asset id into `animationId` for that body in
   `MutantWalkData.lua`. RigSetup already saved each walk where the editor looks for it.
   Roblox also offers right-click on a KeyframeSequence > Save to Roblox. Some users report that this
   uploads a model instead of an animation, so check the asset type if you try it.
6. **Swap the kits.** Put the rigged kits in `ReplicatedStorage/MutantAssets/Kits` in place of the old ones,
   with the same names (`Kit_Wolf`, …). Put `MutantWalkData.lua` in as a ModuleScript where the code session
   asks for it.
7. **Hand over.** Give the code session this folder and point it at `CODE_SESSION_BRIEF.md`.

Until the code session has made its changes, the game builds mutants the old way. The rigged kits need
those changes: their joint parts and the new joints must be kept, and only the root part may be anchored.

## Reduced Motion

With Reduced Motion on, mutants don't play the walk at all. They glide to where they are going in their
normal pose, with no hop. That is the still version.

## Good to know

- **Speed.** Each mutant has a natural speed at which its feet don't slide: about 0.8 to 4.4 studs a second
  at size 1 (Shardback and Worldroot plod; Raptor, Ant and Orbweaver scurry; Ouroboros rolls at 6.1). The game speeds the walk up or slows it down to match how fast the mutant really moves. It scales
  with size, so a Colossal mutant takes big slow steps.
- **Traits ride along.** Horns move with the head, wings flap, tails sway, and auras and slime stay with the
  body.
- **Glitch** and **Null** step in 10 sharp jumps per cycle instead of smoothly. That is on purpose.
- **Mutations ride along too.** Moss on a leg moves with that leg, frost on a wing flaps with it, and loose
  sparks and motes stay with the body.
- **Ouroboros** rolls on its bare ring, so a tall head trait (Crystal, Flame, Demon Horns) dips into the
  ground for a moment each turn. One walk can't fit every trait mix, and lifting the ring would make every
  plain Ouroboros bounce.
- **Feral monsters and bosses** use the same kits, so they walk too.
