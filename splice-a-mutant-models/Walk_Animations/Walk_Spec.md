# Walk Animations: spec

How the 64 rigs and walk cycles are built, and every mutant's numbers. The owner steps are in `README.md`;
the game changes are in `CODE_SESSION_BRIEF.md`.

## 1. Rigs: rigid pieces and joints

Each mutant is a rigid-piece rig, the classic Roblox pet rig: the kit's parts are cut at the joints, every
piece is welded to an invisible joint part, and the joint parts are linked by `Motor6D`s. This is the
reliable way to animate multi-part meshes on Roblox. Skinned rigs built from many separate meshes that share
one armature import unreliably, and they would make every trait part a skinned mesh.

- **Joints per body:** 4 to 24 (median 13; Ouroboros has 4, Worm, Leviathan and Cobra 5). The main body
  (`Body`) hangs off `Rig_Root`, and the head, tail(s), wings, legs, arms, tentacles and so on hang off the
  body.
- **Legs that step are cut at the knee** into a thigh (`LegL1`) and a shin (`ShinL1`). For ape arms the cut
  is at the elbow: `ArmL` and `HandL`. The knee is the one the leg was drawn with, or the bend of its path.
  Where one long piece runs through the knee, it is cut in two with a short overlap and capped, so no gap
  opens when the knee bends.
- **Measured on the bare body.** Joints, knees, feet and the Ouroboros roll are measured on the pieces every
  mutant of that body has (`Body` and `BodySlot_*`), never on traits, auras, elements or Feral. One walk per
  body then fits every trait mix: a trait rides its joint, and a plain mutant walks the same as a decorated
  one.
- **Which piece rides on which joint:**
  - each body section goes to its named bone
  - head traits (Horns, Halo, Crown, Pumpkin, Flame, Extra Eyes, Unicorn/Demon Horns, Void, Cosmic) and
    Feral go to the head
  - tail traits go to the tail
  - wing traits go to the wings
  - Slime, Cloud, Tentacles, the ground pieces and every aura stay on `Rig_Root`, on the ground
  - element badges go to the head
  - the v0.4 traits: Antennae, Tusks, Bolts, Goggles, Visor, Antlers, Storm and Black Hole go to the head;
    Moth Wings go to the wings; Shell, Tesla Coil, Goo Tank, Jetpack, Scythes, Armor and Rune Ring go to
    `Body`
  - mutation parts (`Mutation_<Id>`): each small piece goes to the joint of the nearest point of the bare
    body, so moss on a leg moves with that leg and frost on a wing flaps with it. A piece that floats more
    than 0.3 studs off the body (a spark, a mote) goes to `Body` unless it is near the head
- **Holder joints.** Every kit has `WingL` / `WingR` joints, even a body without wings, and every kit but
  Ouroboros has `Head` and `Tail`, so the Wings, Tail and horn traits always move. Ouroboros is one ring with
  no separate head: its head and tail traits ride on `Ring`, and its element badge on `Hub`.
- **Markers in the FBX.** Each kit carries tiny cubes:
  - `Rig_Root` at the pivot
  - `Rig_<Bone>@<Parent>` at each joint
  - `Rig_Front@Root` 1 stud ahead
  - `Rig_Left@Root` 1 stud to the left

  Every visible part is named `<Group>@<Bone>[__suffix]`. `4_Tools/RigSetup.lua` turns these into the rig
  and gives the parts their normal names back.

## 2. Frames and joint maths

- **Joint parts are all turned the same way as the creature:** +Z = forward, +Y = up, +X = the creature's
  left.
- **Each Motor6D:**
  - `Part0` is the parent's joint part and `Part1` the bone's
  - `C0` is the joint's position in `Part0`'s frame (no rotation); `C1` is identity
  - so `Part1 = Part0 · C0 · Transform`
- **Poses.** Each pose's `CFrame` in the KeyframeSequence is that `Transform`: a rotation about the joint
  plus, for a few bones (body bob, crouch), a small translation.
- **Pose tree.** Poses nest like the joints: `Rig_Root` (Weight 0) > `Rig_Body` > `Rig_Head` …
- **Mirror check.** If the importer ever mirrors a kit, RigSetup refuses it, because the walk would play
  mirrored.

## 3. The walk cycles

- **Keyframes.** 24 keyframes per cycle plus a closing one equal to the first (Glitch and Null: 10). Linear
  easing (Glitch and Null: Constant), Loop on, Priority Movement.
- **Stepping families** (quad, sprawl, insect6, insect4, arach8, biped, bird, march, flapwalk, ape):
  - each foot is planted for the first part of its own cycle (β = 0.52 to 0.66) and swings forward,
    lifted, for the rest
  - the body bobs, rolls a little toward the planted side and sways; heads nod; tails and wings follow
  - legs are solved with two-joint IK, so the hip stays on the body and the planted foot does not move
  - nearly straight legs get a slight crouch (at most 10% of hip height) so they can bend
  - upright walkers step around a point under the hip
- **Gaits:**
  - four-legged walkers move diagonal pairs together (Wolf, Dragon, …)
  - six-legged insects use a tripod
  - eight-legged ones move four at a time
  - Axolotl moves one foot at a time (left hind, left front, right hind, right front)
  - two-legged walkers alternate
- **Natural speed** = stride ÷ (β × cycle): at that ground speed the planted feet don't slide.
- **Other families:**
  - hop (Blob, Frog): crouch, leap 0.5 to 0.7 studs, land
  - glide (Slug)
  - tentacle drift (Kraken): the tentacles ripple in a wave around the body
  - rear (Worm, Leviathan, Cobra): slither upright
  - float (Reaper, Angel, Hornet, Jellyfish, Singularity, Null). Jellyfish bobs upward from its rest pose, so
    its trailing tentacles never sink into the ground, and its tentacles ripple like Kraken's
  - swim (Starwhale, Piranha, Haloray, Skyserpent). Piranha and Skyserpent sweep their tails side to side,
    like fish; Starwhale and Haloray beat theirs up and down
  - Manticore walks as a quad, with its scorpion tail held curled over its back
  - roll (Ouroboros): the hub turns 90° and the ring rolls one turn per cycle. It is lifted each moment so its
    lowest point touches the ground, and its natural speed is the ring's mean circumference per cycle.
    This is fitted to the bare ring. Its head and tail traits ride the ring, and the tall ones (Crystal, Flame,
    Demon Horns, Void, Frostbite) dip up to about 0.4 studs into the ground for a moment each turn. Lifting
    the ring for them would make every plain Ouroboros bounce.

## 4. Every mutant

<!-- BODY TABLE -->
| Body | Family | Motion | Cycle (s) | Natural speed (studs/s) | Stride (studs) | Joints | Notes |
|---|---|---|---|---|---|---|---|
| Blob | hop | hops: squash, leap, land | 0.95 | 2.00 | - | 7 | arms fling up on each hop |
| Ant | insect6 | tripod gait: three legs down, three swinging | 0.38 | 4.39 | 0.87 | 18 |  |
| Beetle | insect6 | tripod gait: three legs down, three swinging | 0.56 | 2.69 | 0.78 | 17 |  |
| Gecko | sprawl | lizard walk, one foot at a time, body wiggles | 0.86 | 1.70 | 0.96 | 13 |  |
| Rat | biped | two-legged walk with arm swing and a little sway | 0.46 | 2.52 | 0.70 | 11 |  |
| Slug | glide | glides on its foot, eye stalks bob | 1.40 | 1.60 | - | 7 |  |
| Mole | biped | two-legged walk with arm swing and a little sway | 0.62 | 1.36 | 0.50 | 11 |  |
| Scorpion | arach8 | eight legs, four down and four swinging | 0.62 | 2.70 | 0.87 | 24 | tail segments wave |
| Hornet | float | floats and bobs; robes, wings and frills sway | 1.50 | 3.20 | - | 7 | hovers on buzzing wings, the stinger swings |
| Crab | arach8 | eight legs, four down and four swinging | 0.62 | 1.63 | 0.53 | 23 |  |
| Piranha | swim | swims through the air, tail beating | 1.50 | 3.20 | - | 9 | the tail sweeps side to side like a real fish |
| Spider | arach8 | eight legs, four down and four swinging | 0.62 | 3.88 | 1.25 | 22 | abdomen bobs and sways |
| Porcupine | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.70 | 0.92 | 0.40 | 13 |  |
| Frog | hop | hops: squash, leap, land | 0.80 | 2.80 | - | 9 | big leap with a leg kick |
| Owl | bird | bird walk, head bobbing forward and back | 0.86 | 1.16 | 0.60 | 9 |  |
| Mantis | insect4 | four walking legs in diagonal pairs; forelegs held up | 0.66 | 2.94 | 1.08 | 16 |  |
| Cobra | rear | slithers upright, swaying | 1.60 | 2.40 | - | 5 | rears up, hood swaying |
| Shark | biped | two-legged walk with arm swing and a little sway | 0.80 | 2.04 | 0.98 | 11 |  |
| Raptor | biped | two-legged walk with arm swing and a little sway | 0.56 | 4.42 | 1.49 | 11 |  |
| Bat | flapwalk | crouched waddle with wing flaps | 0.58 | 1.85 | 0.64 | 9 | wings beat as it waddles |
| Jellyfish | float | floats and bobs; robes, wings and frills sway | 2.20 | 3.20 | - | 21 | the bell rises and sinks, tentacles trail in a wave |
| Wolf | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.72 | 1.87 | 0.84 | 13 |  |
| Panther | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.86 | 1.52 | 0.86 | 13 |  |
| Angel | float | floats and bobs; robes, wings and frills sway | 1.80 | 3.20 | - | 9 |  |
| Demon | biped | two-legged walk with arm swing and a little sway | 0.82 | 2.82 | 1.39 | 11 |  |
| Worm | rear | slithers upright, swaying | 1.40 | 2.40 | - | 5 | the sand mound stays on the ground |
| Mammoth | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 1.08 | 1.28 | 0.86 | 13 |  |
| Axolotl | sprawl | lizard walk, one foot at a time, body wiggles | 0.90 | 1.43 | 0.85 | 13 |  |
| Yeti | ape | knuckle walk: the arms are the front legs | 0.92 | 2.10 | 1.20 | 13 |  |
| Basilisk | sprawl | lizard walk, one foot at a time, body wiggles | 1.00 | 1.62 | 1.07 | 17 |  |
| Kraken | tentacle | drifts on rippling tentacles | 1.30 | 2.40 | - | 13 |  |
| Minotaur | biped | two-legged walk with arm swing and a little sway | 0.96 | 2.14 | 1.23 | 11 |  |
| Griffin | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.76 | 2.37 | 1.12 | 13 |  |
| Hydra | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.80 | 1.86 | 0.92 | 15 | the three heads sway out of step |
| Kitsune | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.72 | 1.88 | 0.84 | 15 | the three tails sway out of step |
| Manticore | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.86 | 2.06 | 1.10 | 15 | the scorpion tail stays curled over its back |
| Dragon | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.78 | 2.08 | 1.01 | 13 |  |
| Unicorn | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.76 | 1.82 | 0.86 | 13 | one front leg stays raised in a prance and steps in the air |
| Phoenix | bird | bird walk, head bobbing forward and back | 0.70 | 2.48 | 1.04 | 9 |  |
| Cerberus | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.68 | 2.66 | 1.12 | 15 |  |
| Thunderbird | bird | bird walk, head bobbing forward and back | 0.80 | 1.15 | 0.55 | 9 |  |
| Wyvern | flapwalk | crouched waddle with wing flaps | 0.92 | 1.76 | 0.97 | 9 |  |
| Reaper | float | floats and bobs; robes, wings and frills sway | 1.80 | 3.20 | - | 7 |  |
| Prismstag | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.80 | 1.40 | 0.70 | 13 |  |
| Shardback | march | heavy two-legged march | 1.12 | 0.78 | 0.53 | 13 | slow and heavy on purpose |
| Golem | ape | knuckle walk: the arms are the front legs | 1.00 | 1.95 | 1.21 | 13 |  |
| Glasswing | insect4 | four walking legs in diagonal pairs; forelegs held up | 0.60 | 3.14 | 1.05 | 15 |  |
| Qilin | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.60 | 2.01 | 0.75 | 13 |  |
| Haloray | swim | swims through the air, tail beating | 2.60 | 2.40 | - | 7 |  |
| Sunscarab | insect6 | tripod gait: three legs down, three swinging | 0.62 | 2.25 | 0.73 | 17 |  |
| Orbweaver | arach8 | eight legs, four down and four swinging | 0.50 | 4.30 | 1.12 | 22 |  |
| Moonmoth | insect4 | four walking legs in diagonal pairs; forelegs held up | 0.66 | 2.92 | 1.08 | 15 | raised forelegs and wings beat slowly |
| Skyserpent | swim | swims through the air, tail beating | 2.40 | 2.60 | - | 9 | the long body sweeps side to side like a ribbon |
| Starwhale | swim | swims through the air, tail beating | 2.00 | 3.20 | - | 7 | the stardust ring stays on the ground |
| Moonbear | ape | knuckle walk: the arms are the front legs | 1.05 | 1.79 | 1.17 | 13 |  |
| Leviathan | rear | slithers upright, swaying | 1.70 | 2.40 | - | 5 |  |
| Singularity | float | floats and bobs; robes, wings and frills sway | 2.80 | 1.90 | - | 13 |  |
| Sentinel | march | heavy two-legged march | 0.85 | 1.43 | 0.73 | 11 |  |
| Quasar | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.86 | 1.92 | 1.02 | 13 |  |
| Ouroboros | roll | turns side-on and rolls like a hoop | 2.40 | 6.10 | - | 4 | rolls; speed = ring circumference per cycle |
| Chronowyrm | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.92 | 1.36 | 0.78 | 13 |  |
| Worldroot | march | heavy two-legged march | 1.25 | 0.83 | 0.62 | 11 | slow and heavy on purpose; the branch arms swing |
| Null | float | floats and bobs; robes, wings and frills sway | 1.60 | 2.80 | - | 11 | jumps between 10 poses a cycle, like Glitch |
| Glitch | quad | four-legged walk, diagonal pairs together; head nods, tail sways | 0.72 | 2.34 | 1.05 | 13 | 10 poses a cycle, Constant easing (choppy on purpose) |
<!-- /BODY TABLE -->

## 5. Checks that were run

- **Foot slide** (`blender/anim/check_slip.py`). The feet were pushed through the joint chain while the body
  moves at its natural speed. Planted feet slide 0% for all 46 stepping bodies, and foot height stays
  constant through each stance.
- **The Roblox side** (`blender/anim/roblox_test/`), checked without Studio:
  - each exported FBX is read back and mapped to Roblox axes
  - `RigSetup.lua` runs in Luau against a small Roblox stand-in
  - the `Walk_<Body>` keyframes from `MutantWalks.rbxmx` play through the Motor6Ds with Roblox's joint formula

  Result, for all 64 kits:
  - the rest pose is exact
  - only Rig_Root is anchored
  - every pose sits under its Motor6D's parent
  - planted feet slide 0%
  - the same holds for a kit imported turned half round
  - a mirrored import is refused
  - after RigSetup, each kit's walk sits in `ServerStorage.RBX_ANIMSAVES`, where the Animation Editor finds it
- **Ouroboros.** The ring touches the ground at every moment of the roll, and it rolls the right way. A
  backwards roll would skid the contact point at twice the ground speed; it skids about 10% (median), which
  comes from its head bump.

## 6. Making it again

From `splice-a-mutant-models/blender`, with Blender's Python (`bpy`):

```
python anim/seg_check.py OUT                 # colour-per-bone sheets of every rig
python anim/check_slip.py                    # foot-slide numbers
python anim/preview.py FRAMES [Body,...]     # preview frames on a 1-stud checker floor
python3 anim/make_videos.py FRAMES Walk_Animations/1_Previews
python anim/export_walks.py Walk_Animations  # rigged FBX kits, MutantWalks.rbxmx, walk data
python anim/roblox_test/test_chain.py Walk_Animations LUAU_BINARY
python3 anim/make_walk_docs.py Walk_Animations
```

The rig of each body is described in `anim/rigs.py`, the walk parameters per family and body in
`anim/walks.py`, and the knee cut in `anim/knees.py`.
