# Writing a v4 power kit

AFTERSKY's constellation powers are being re-animated. The designer's brief, in their words: **"redo the whole
animation pack, make every ability unique, don't use base animations at all, make them a lot stronger and long
lasting, make it interesting."**

v3 sorted all 1,077 power clips into 25 shared base motions plus a little jitter, so abilities looked alike. v4
throws that out. Every M1 hit, every Z X C V F and every Awakening is its own choreography: a sequence of key poses
written by hand in one Python file per kit, from that ability's text and the legend behind it. The compiler only
solves the poses (IK, floor, weapon grips) and checks the result. It never adds a motion of its own.

Read first:

1. This file.
2. `kits/Musashi.py`, the finished reference kit. Copy its **structure**, never its poses. Your kits must not
   resemble Musashi's moves or each other's.
3. The kit's entry in `AFTERSKY_Assets/Redesign_v3/data/constellations_v3.json`, which you are animating:
   - `m1` (the basic string), `moves` (Z X C V F: `name`, `effect`, `hold`, `vfx`, `story_link`, `range_studs`,
     `cc`, `counter`) and `awakening`;
   - plus `legend`, `fantasy` and `signature_color` for the character's voice.
4. `../powers_v4_lib.py`, the API: `S`, `K`, `FX`, `Clip`, `Move`, `Kit`, stance helpers, motion and strike helpers.
   Its docstrings are the reference.

## The file

`kits/<Slug>.py` (Slug as `check_kit.py` prints it: `Joan_Of_Arc`, `The_Big_Bad_Wolf`, `Thunder_Sovereign`,
`Outer_God`). It must define `KIT = Kit("<exact kit name>", M1=[...], Z=Move(...), X=..., C=..., V=..., F=...,
Awaken=Clip(...))`. Start with a docstring listing what each clip does, one line each, like Musashi's.

```python
from powers_v4_lib import *  # noqa: F401,F403

GUARD = S(...)                       # name only the poses you really reuse

M1 = [Clip([K(...), K(...), K(...)], notes="..."), ...]   # one Clip per hit of the basic string
Z = Move(tap=Clip([...]), strike=strike("cone", knock="back", power=10, reach=14, angle=70),
         motion=dash("VFX_Dash", "HitEnd", 18), hold_fx=[FX(...), FX(...)])
...
AWAKEN = Clip([...])
KIT = Kit("Joan of Arc", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
```

Check it, and look at it:

```bash
cd AFTERSKY_Assets/_Source/animation/authoring/v4
python3 check_kit.py Joan_Of_Arc            # compile + validate (about 30 s); exit code 1 on a hard error
python3 check_kit.py Joan_Of_Arc --sheet    # also draws v4/_out/sheets/<Slug>/<clip>.png contact sheets
python3 uniq.py --kit Joan_Of_Arc           # no two clips closer than 22 degrees (compares every compiled kit)
```

Open the contact sheets (the Read tool shows PNGs) and look at your clips: red limbs are the right side, blue the left,
the floor grid is 3 studs, and the shadow shows height. **Look at least at Z, X, C, V, F and the Awakening before
you call a kit done.**

## Length and feel targets

| Clip | Target length | What it should be |
|---|---|---|
| M1 hit | 0.55-1.4 s (a 0.38 s settle is added) | one distinct strike per hit: different direction, level, footwork. The last hit is the big finisher |
| Z X C V tap | 1.8-4.5 s | a small scene of 3-6 phases: gather, the build-up, the strike(s), follow-ups, an aftermath held so the effect reads |
| F (ultimate) | 4.5-9 s | a full set-piece: a long gather, a transformation of the space, airtime, the colossal blow, a long aftermath |
| Awakening | 6-10.5 s | a ritual: the stillness, the build, the change (`ModelSwap`), the new form shown off, landing ready |
| Charge (hold loop) | auto | built from the beat you label `"gather"`, so make that beat a strong held pose |
| Release (hold version) | auto | the tap replayed from the beat you label `"release"` (or the beat after `"gather"`), bigger and held longer |

**Stronger** means bigger poses and real commitment:

- full lunges, deep crouches and back-arched wind-ups;
- airtime up to 4 studs;
- full 360 and 720 spins and somersaults;
- trembling holds before release, snap and overshoot into every strike;
- a hit-stop on every impact (`hitstop=0.06` for an M1, 0.12-0.2 for a move, 0.25-0.35 for an F);
- effects sized to the ability's `range_studs`.

**Long-lasting** means the clip doesn't end at the hit: follow-up strikes, a second phase, then a held finish
(zanshin, a pose of defiance, a casting hand still raised while the effect plays out).

**Interesting** means it tells its story. The ability text says "rows a phantom boat", so he kneels and rows. "Plays a
tune", so the staff becomes a pipe at the lips and he sways. "Rings a bell", "reads a scroll", "pulls a sword from a
stone": act it out. Use the legend.

## Uniqueness rules (checked)

- Every clip in the kit is different from every other: the M1 hits differ from each other and from the moves.
- No clip may resemble another kit's clip. `uniq.py` flags any pair under 22 degrees of mean body-part difference.
  v3's shared-base clips sat at 4-15.
- Vary the things that make motion read differently:
  - **direction**: forward, up, down, sideways, behind, around;
  - **level**: ground, crouch, kneel, air;
  - **rhythm**: one big blow vs. a flurry, slow-fast vs. fast-slow;
  - **which hand leads**, spins, flips, and the stance.
- Don't build a kit from a "standard" set (a punch, a slam, a beam, a dash, a spin). If two of your abilities are
  both "a slam", make one a knee-drop from a backflip and the other an overhead two-fisted hammer from a hop.

## Coordinates (character space)

X is right, Y is up, **-Z is forward**. Angles are in degrees, distances in studs.

- `R` / `L` = `(dx, dy, dz, ext)`: the hand goes from its shoulder along that direction to `ext` (0-1) of full reach.
  - `(0, 0, -1, 1)` punches straight ahead. `(0, 1, 0, 1)` is straight up. `(1, 0, 0, 1)` is out to the right.
  - `(-0.5, 0, -0.8, 0.8)` reaches across the body to the left-front.
  - `(0.25, -1, 0.05, 0.95)` hangs at the side.
  - Hands on hips or at the chest: low `ext` (0.45-0.6) with the direction toward that spot.
- `aim` (armed kits only) is where the weapon points:
  - `(0, 0, -1)` forward, `(0, 1, 0.3)` up and slightly back, `(0, -0.8, -0.5)` down-forward (a downward chop's
    end), `(0.3, 0.5, 0.8)` back over the right shoulder (the wind-up).
  - Leave it out and the weapon follows the forearm.
- `lt=(x, y, z)` turns the whole body:
  - **-x** leans forward (-40 is a deep lunge lean), +x arches back.
  - **+y** turns to its left, -y to its right.
  - z tilts sideways.
- `ut` is the chest on top of `lt`: -x hunches, +x arches, +y twists left. The head auto-stabilises (it keeps
  looking forward); `head=` adds to that, -x looks down.
- `lt_p=(x, y, z)` is the root offset:
  - y below 0 crouches: -0.3 bent knees, -0.5 a low stance, -0.8 the deepest the rig goes (knees reach the floor;
    deeper values are lifted automatically).
  - y above 0 is airborne, up to +4.
  - x and z shift the weight only (max ±0.8). Real travel across the arena is the move's `motion`, not the root.
- `feet`: use the helpers.
  - `stand()`, `wide(w)` (horse stance), `lunge("L"|"R", reach)` (front foot named), `kneel("R"|"L")` (that knee
    down), `squat()`, `tiptoe()`, `one_leg("L")`, `air(spread, tuck)`.
  - Or a dict `{"R": (x, z, lift, toe_pitch, yaw), "L": ...}` with z positive *behind*.
- `legs=` sets explicit leg rotations when IK can't express the pose:
  - presets `TUCK`, `SPLIT_AIR`, `STAR_AIR`, `DIVE_AIR`, `SEATED` (a chair), `SEIZA` (kneeling on the heels),
    `CROSS_LEGGED`, and `knee_lift("R")`;
  - or your own `{"RightUpperLeg": (x, y, z), ...}` (+x swings the thigh forward, the knee bends with -x).
- `air=True` for airborne poses. Give the pose before a flip some height too.
- `rw` / `lw` are wrist rotations, for bare hands only (`(-60, 0, 0)` flicks the palm forward).

**Spins and flips** are a property of the beat, not the pose:

- `K(0.3, pose, spin=-360)` turns the whole body one full turn to its right while travelling to `pose`. Facing is
  kept afterwards.
- `flip=-360` is a forward somersault and needs the body in the air: `lt_p` y of at least 1.5 on both this pose and
  the one before. The legs tuck automatically.
- Keep the turn speed believable: about 0.2-0.4 s per 360.

## Beats

`K(dt, spec, ease="out", hold=0, tremble=0, snap=0, hitstop=0, spin=0, flip=0, mark=None, hit=None, fx=None, label=None)`

| Parameter | Meaning |
|---|---|
| `dt` | Seconds to travel from the previous beat. Strikes 0.06-0.12, wind-ups 0.15-0.35, big gathers 0.4-1.0 |
| `ease` | How it arrives. `"out"` (fast then settle, the default for strikes), `"in"` (accelerating: drops, falls, slams), `"inout"` (smooth: gathers, rising, floating), `"linear"`, `"const"` (a snap with no in-between), `"elastic"`, `"bounce"` |
| `snap` | 0.1-0.3 overshoot past the pose, then a settle. Use it on strikes |
| `hitstop` | The freeze-with-shudder after an impact |
| `hold` / `tremble` | Stay in the pose; tremble in degrees (1-3) for straining, gathering or pouring power out |
| `mark` | Marker name(s) at arrival, `"Name@+0.15"` to offset. See the list below |
| `hit` | `True` opens a damage window at arrival (to the end of hitstop + hold, at least 0.1 s); `(start, end)` gives offsets in seconds from arrival. Negative values put the window inside a spin |
| `fx` | `[FX(...), ...]` fired at arrival (each may carry `delay=`, which can be negative to start during the travel) |
| `label` | `"gather"` marks the hold-loop pose. `"release"` is where the hold version resumes |

**The ??? (Outer_God)** hovers automatically (+0.45) with a permanently wrong head tilt. Pass `ground=True` to touch
down. Give him `"const"` eases (skipped frames), impossible stillness, wrong-way joints within reason, and slow
inevitability, never effort. His scepter is one-handed.

## Markers

Use these names only. Anything else must start with `VFX_` or `SFX_`:

`HitStart HitEnd` (via `hit=`), `Release` (a projectile leaves the hand: **required** for every projectile or thrown
ability), `Teleport`, `ModelSwap` (**required** once in the Awakening, at the moment of change; Form kits'
transform moves use it too), `IFrameStart IFrameEnd`, `SuperArmorStart SuperArmorEnd`, `ParryStart ParryEnd`, `Impact`,
`Land`, `ComboWindow` (M1s: put it about 0.1 s after the hit), `GrabStart GrabEnd`, `Throw`, `PropAttach PropDetach`.

Pairs (`IFrame`, `SuperArmor`, `Parry`, `Grab`) must balance. `VFX_` markers are named for you from fx cues.
Name one yourself (`mark="VFX_Dash"`) when `motion` or `strike` needs to point at it.

## Effects (`FX`)

The effect runtime (`Animations/Roblox/PowerVFX.lua`) builds these from parts and particles, in the ability's palette.

- **Colours** are palette keys: `main second accent rim core dark`. The palette, element and motif carry over from
  each ability's existing recipe (`v4/vfx_identity.json`), so read that ability's `text` there: it describes what
  the effect should look like.
- **Anchors:** `feet root front hand_r hand_l hands tip head`. `front` uses `dist` studs ahead. `tip` is the weapon
  tip, or the right hand if unarmed.
- **Motifs** (particle shapes): bolt bubble card coin drop dust ember feather glyph ink leaf note petal rock shard
  smoke snow spark star.

| fx | What it is | Key parameters (typical range) |
|---|---|---|
| `charge` | Particles sucked into a growing glow | anchor, size 1.5-10, dur 0.3-1.8 |
| `burst` | Flash sphere plus a spray of motif particles | anchor, dist, size 0.8-10, count 5-55, dur 0.25-1.8, motif |
| `slash` | A crescent arc round the body | radius 7-40, arc 150-360, tilt -90..90 (0 flat, 90 vertical, negative is the mirrored diagonal), spin ±1 (sweep direction), width 0.7-5, dur 0.15-0.8, particles, fly (studs it travels) |
| `ring` | Expanding shockwave ring | anchor, dist, radius 6-140, width 0.8-8, count 1-5, dur 0.35-1.2, air=True (vertical/air ring) |
| `pillar` | A column of light up from the ground (`sky=True` crashes down) | radius 2.5-14, height 28-160, dur 0.5-1.0, dist |
| `zone` | A glowing ground circle (`dome`, `runes`) | radius 10-100, dist, dur 1.6-3 |
| `field` | Ultimate gather: a huge ground sigil that grows | radius 40-135, dur 2-6 |
| `lift` | Ultimate gather: rocks and motes float up | radius 24-80, count ~34, dur 0.6-2.2 |
| `rays` | God-rays fanning from above | radius 20-70, count 7-9, height ~160, dur 1.6-2.2 |
| `aura` | Flames or motes clinging to the body | size 1.4-2.6, dur 1.4-5, persist=True (until the form ends) |
| `trail` | A dash ribbon plus afterimages | dur 0.2-1, width 2-6, afterimages 0-7 |
| `tether` | A line from the hands to a point ahead (`hand=True` adds a grasping hand) | dist 9-40, width 0.7-1.8, dur 0.4-0.8 |
| `beam` | A straight beam from the hands or weapon | length 22-130, width 3.5-7, dur 0.45-0.8, impact |
| `cone` | A fan-shaped blast in front | length 14-90, angle ~60, dur ~0.45 |
| `projectile` | A glowing orb flying out (`lob=True` arcs it) | size 2.8-6.8, range 30-110, speed 65-225, trail, impact. **Mark `Release` on the same beat** |
| `summon` | A portal plus figures rising | dist, count 1-5, size 1.5-10, dur 1.4-3 |
| `meteor` | Things falling from the sky onto an area | dist 20-40, radius 19-48, count 11-15, size 3-6, dur ~1 |
| `lightning` | Jagged bolts (`sky=True` from above) | dist 11-40, count 4-5, dur ~0.35 |
| `cracks` | Glowing ground cracks | dist, radius 9-75, dur 1.2-2.4 |
| `debris` | Ground chunks thrown up | dist, count 12-26, size 1.6-2.7, dur ~0.9-1.8 |
| `spikes` | Spikes or crystals erupting | pattern "line" or "ring", length 20-63, count 8-10, height 8-12, dur 1-1.2 |
| `cyclone` | A spinning funnel round the body | radius 8-30, height 10-16, dur 0.7-1 |
| `shield` | A bubble round the body | radius ~6, dur 0.3-0.5 (or the guard window) |
| `flash` | A full-screen colour flash | intensity 0.25-0.9, dur 0.1-0.35 |
| `darken` | The sky darkens | intensity 0.3-0.75, dur 1.5-7 |
| `shake` | Camera shake | intensity 0.2-1.2, dur 0.2-0.9 |
| `hero` | **The set-piece**, a giant shape | shape (below), species, anchor, dist 0-90 ahead, size 7-260, strike (seconds until it lands), dur 1.7-5.5, color, color2 |

**Hero shapes and species used so far:**

| Shape | Species |
|---|---|
| serpent | dragon, serpent, vine |
| bird | eagle, phoenix, dove, owl, swan |
| beast | horse, wolf, lion, fox, boar, monkey, ox, elephant, frog |
| giant | avatar, colossus |
| hand | hand, claw |
| eye | |
| blade | sword, axe, oar |
| meteor | meteor, mountain |
| rain | arrows, stars, coins |
| wave, tornado, storm | |
| army | army, ghosts |
| wings, cage, chains, tree, wall, tower | |
| emblem | sigil, crown, gear, halo, clock |
| orb | sun, moon, egg |

Each F and Awakening should have one `hero`, timed so it lands on the big hit. Moves get one where the text names a
giant shape.

Effects should be **bigger and longer than v3's**, and staged across the clip: a gather cue early, the main burst on
the hit, follow-up cues on later hits, and an aftermath cue (falling leaves, embers, a lingering zone) during the
held finish. Scale radii to the ability's `range_studs`.

`hold_fx=[...]` on a Move: the 2-3 looping layers shown while the key is held. Give each `loop=True` and `dur=0.4`.

## Move-level data

- `strike=strike(shape, knock, power, ...)` says what the hits do. Shape is `"cone"` (reach, angle), `"line"` (reach,
  width), `"circle"` (radius, centre = studs ahead) or `"point"`. Knock is back, up, down, pull or none.
  - Take `reach` and `radius` from `range_studs`.
  - `at` defaults to the first HitStart. The hit times are filled in from your HitStart markers.
  - Leave `strike` out for pure buffs, guards and summons that deal no damage.
- `motion=...` says how the caster travels; game code moves the character.
  - `dash(from_marker, to_marker, dist)`, `leap(from, to, dist, height)`, `hop(from, height, dur)`,
    `rise(from, to, height, hold)`, `teleport(from, dist)`.
  - Point them at markers your clip has (name them with `mark=`).
- Moves whose kit entry has a `hold` text get an automatic Charge loop and Release clip. Give them a `label="gather"`
  beat (a strong, held, trembling pose) and a `hold_fx`. To hand-author either, pass `charge=Clip([...], loop=True)`
  or `release=Clip([...])`. The charge must contain a beat with `mark="VFX_ChargeLoop"`.

## Weapons

The kit's weapon is in the right hand (`WEAPON` in powers_v4_lib.py). Spear, staff, axe, hammer and musket are held
two-handed automatically. Pass `one_hand=True` in a pose to free the left hand: spear thrown one-handed, staff
raised in one hand. Unarmed kits use both hands freely and can use wrists (`rw`/`lw`).

## Known limits (found while writing the 57 kits)

- **Flips.** A `flip=` beat pitches the body during its travel; a finished +-360 flip now leaves later poses grounded
  and floor-checked (before this fix every later pose stayed tucked and airborne, so older kits build rolls by hand
  with helpers such as `planted()` / `roll()` and `end_rest=False`; both ways work).
- **Previews vs the game.** Contact sheets, `uniq.py` and the floor check blend raw Euler angles; Roblox blends
  rotations (shortest arc). Keep every joint under about 135 degrees between keys and keep flip angles running one
  way, and the two agree.
- **Arm IK twist.** Near-straight arms (`ext` above about 0.93), weapon aims parallel to the forearm, straight-up or
  straight-down aims, and big swings under a still arm can flip the wrist or elbow ("slerp hazard"). Tilt aims off
  vertical, keep `ext` at 0.95 or less, add an in-between beat.
- **In-between keys.** Where the straight blend would push a foot through the floor, the compiler adds an IK
  in-between; it samples the middle of the segment, so a dip right at the start of a fast `out`/snap beat can slip
  past. Prefer `inout` on take-offs and let the torso lead big hip turns on planted feet.
- **Arm directions are in character space**, not relative to the torso; the head counter-turns 75% of the body yaw on
  its own, so keep extra head yaw small in turned poses.
- **Explicit legs vs IK feet.** Sitting, kneeling or lying (`legs=`) blended straight into standing can dip a foot;
  pass through a squat or knees-up beat. A `feet` dict must name both feet even when `legs=` poses one.
- **Hands meeting.** Shoulders sit at +-1.5 and arm reach is about 1.93 studs: hands at the face or chest need inward
  x and `ext` 0.8-0.9; two hands cannot meet overhead or at full arm's length in front.

## Done means

- `check_kit.py <Slug>` prints `OK: no hard errors`, and every clip length is inside the target, or there is a
  reason you can state.
- `uniq.py --kit <Slug>` shows no pair under 22.
- You looked at the contact sheets of every Z X C V F and the Awakening, and fixed what looked wrong: limbs through
  the body, a strike that doesn't read, a pose that's too timid.
- Family-friendly (Roblox): fantasy combat, no gore, nothing cruel.
- You changed only your own `kits/<Slug>.py` files. If the library blocks you, describe the problem in your report
  instead of editing it.
