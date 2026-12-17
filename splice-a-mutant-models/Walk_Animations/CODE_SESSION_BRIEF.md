# Code-session brief: Walk Animations

For the game-code Claude session. As you asked, this is specs, art and numbers only, with no code patches:
your module names are yours. The owner wants every mutant to walk. This folder holds the rigged kits, 64
walk animations and the numbers you need. This file says what the game has to do with them.

How the rigs and walks are built, and every body's numbers, are in `Walk_Spec.md`.

## 1. What you get

| Path | What it is |
|---|---|
| `ReplicatedStorage/MutantAssets/Kits/Kit_<Body>` | the owner replaces the kits with rigged ones (section 2); same names as before |
| `3_Animations/MutantWalkData.lua` | ModuleScript data, one entry per body: `animationId`, `naturalSpeed`, `cycle`, `family`, `stepping`, `crouch`, `bones` |
| `3_Animations/walk_data.json` | the same numbers as JSON |
| `3_Animations/MutantWalks.rbxmx` | the 64 KeyframeSequences, `Walk_<Body>` (the owner publishes them; you only need the ids) |
| `1_Previews/` | how each walk should look |

## 2. The rigged kit, after the owner's import and RigSetup

The rigged kit is the same model as before, with the same parts and part names. Each kit is cut at its
joints and holds together with joints instead of being one anchored lump.

```
Kit_Wolf (Model)                 PrimaryPart = Rig_Root, attribute Rigged = true
├─ AnimationController
│  └─ Animator
├─ Rig_Root                      invisible joint part, the ONLY anchored part, at the bottom centre (the pivot)
│  └─ Motor6D "Body"             Part0 Rig_Root, Part1 Rig_Body
├─ Rig_Body, Rig_Head, Rig_LegL1, Rig_ShinL1, …   invisible joint parts (0.2 stud cubes), each holding the
│                                Motor6Ds to its children
└─ Body, Body, Body__Neon_Ice, Trait_Horns, Aura_Gold, Element_Fire, Feral, BodySlot_tail, …
                                 the visible parts, unanchored, each with a Weld "RigWeld" to its joint part
```

- **Several visible parts share a name now.** For example, a Wolf has a `Body` part for the torso, the head
  and each leg segment. The group rules don't change: `Body`, `BodySlot_<slot>`, `Trait_<Id>`, `Aura_<Id>`,
  `Element_<Id>` and `Feral`, with the `__Neon_<c>` / `__Glass_<c>_<NN>` suffixes.
- **The main body part** is the `Body` part with the attribute `RigCore = true` (the torso; for Ouroboros, the
  ring). Use it wherever the kit build used "the first painted Body part": the core for particles and the
  Highlight, the shadow caster, and the size used for Radius.
- **Joint parts** are named `Rig_<Bone>`. Bone names are letters and digits only, for example `Body`, `Head`,
  `Tail1`, `WingL`, `LegR2`, `ShinR2`, `ArmL`, `HandL`, `Tent5`, `Ring`.

## 3. Changes to the kit build

Wherever the game turns `Kit_<Body>` into a mutant, for a kit with `Rigged = true`:

1. **Never destroy** a part whose name starts with `Rig_`, the `AnimationController`, the `Animator`, or any
   `Motor6D` / `Weld`. Rig parts are not a trait group. Dropping a visible part the DNA doesn't use is fine:
   its weld goes with it.
2. **Pivot.** Rig_Root sits at the kit's bottom centre already, where the old code put the feet after its
   shift. Place the model by its pivot (`PivotTo`) and skip the per-part shift that used the core's bottom.
   The torso no longer reaches the feet, so that shift would now lift the mutant into the air.
3. **Anchoring.** Only Rig_Root stays anchored. Leave every other part unanchored, with CanCollide off and
   CanTouch off, as before. If a mode needs physics (the `weld` option for combat), skip the old weld step,
   because the rig is already one assembly, and unanchor Rig_Root instead.
4. **Size.** Scale with the engine's `Model:ScaleTo(scale)`, not a per-part resize. ScaleTo also scales the
   joint offsets, and the Animator scales the walk's steps by the model's scale. A per-part resize would
   leave the joints at size 1 and pull the mutant apart.
5. **HoverHeight / Radius attributes.** HoverHeight = the height of the RigCore part's centre above Rig_Root,
   times scale. Radius = half the larger of the X and Z extents of the kept `Body` parts at rest, + 1 stud.
   This matches what the old single `Body` mesh gave.
6. **Facing is unchanged.** Rig_Root faces the same way as the kit always did, and the walks are written in
   the kit's own frame, so `FacingOffset` stays what it is.

Kits without `Rigged` (an old import) keep the old build path and simply don't walk.

## 4. Playing the walk

- **Where.** On the client, for the mutants that client can see. Movement can stay wherever it is now
  (server or client). A track loaded on the client plays only for that client, which is what we want.
- **Load once per model:** an `Animation` with `MutantWalkData[body].animationId`, loaded on the model's
  `AnimationController.Animator`. The tracks loop and use the Movement priority, both set in the animation.
- **Start / stop.** Start the walk (fade in 0.2 s) when the mutant starts moving faster than 0.3 studs/s on
  the ground. Stop it (fade out 0.25 s) when it stops. Nothing else is needed for idle: the rest pose is the
  kit itself.
- **Match the speed every frame while walking:**
  `playbackSpeed = groundSpeed / (naturalSpeed × modelScale)`, clamped to 0.5 … 3.
  - `groundSpeed` is the mutant's horizontal speed in studs/s (measured, or the speed your movement code
    asked for).
  - `modelScale` is the scale you passed to ScaleTo.
  - At playback 1 the feet don't slide. Above 3 they slide a little, which reads fine at running speed.
- **Turning on the spot:** keep the walk playing at 0.6 while the mutant turns, then go back to matching speed.
- **No extra hop.** While a walk track plays, the movement code must not add its own hop or bob (hop height
  0). The walk has its own bounce, and Blob and Frog hop inside their animation. Floaters (Reaper, Angel,
  Starwhale) bob inside theirs too.
- **No root motion.** The animations never move Rig_Root. Keep moving the model as you do now.
- **Pets that follow at running speed** use the same rule and simply hit the playback cap.
- **Wander speed (suggestion).** In the lab garden, set each mutant's wander speed to about 1.0 to 1.3 ×
  `naturalSpeed × modelScale` (the numbers are in the data, 1.4 to 3.9 studs/s at size 1). Then the
  garden walks play near speed 1 and look their best. Today's 5 studs/s for everyone is fine too: it plays
  at 1.3 to 3 times speed.

## 5. Reduced Motion: the still version

With Reduced Motion on, never load or play walk tracks, and don't hop. Mutants glide between points in
their rest pose. If the setting changes while tracks play, stop them all with a 0 s fade.

## 6. Performance (about 150 mutants on screen)

- Play walks only for mutants within 120 studs of the camera. Stop the rest with a 0 s fade (they freeze in
  the rest pose), and start them again when they come back into range.
- Rigs have 4 to 24 joints (median 13). Load a model's track once and reuse it. Don't create Animations or
  Animators every frame.
- Moving the model with `PivotTo` each frame, as now, moves the whole rig: only Rig_Root is anchored.

## 7. Special cases

| Body | What to know |
|---|---|
| Ouroboros | While walking, the animation turns it side-on and rolls the ring like a hoop. The fade-out turns it back to face forward. Its natural speed is high (6.1 studs/s), so at garden speeds it rolls slowly. The roll is fitted to the bare ring, so tall head traits (Crystal, Flame, Demon Horns) dip into the ground for a moment each turn. That is expected. |
| Glitch, Null | The walk jumps between 10 poses a cycle instead of easing (Constant easing). That is on purpose. |
| Blob, Frog | The walk is a hop. Turn off any procedural hop (section 4). |
| Slug, Worm, Leviathan, Cobra, Kraken, Reaper, Angel, Hornet, Jellyfish, Singularity, Null, Starwhale, Piranha, Haloray, Skyserpent | No feet. The body sways, slithers, drifts or swims. Playback still follows the speed rule. |
| Unicorn | One front leg stays raised in a prance and steps in the air. That is on purpose. |
| Jellyfish | The bell bobs up from its rest pose, so the trailing tentacles never sink into the lawn. |
| Manticore | The scorpion tail stays curled over its back while it walks. |
| Statues, shop jars, pedestals, the Splicer toss | Don't play the walk. The rest pose is the model as before. |

## 8. Studio testing before the owner publishes

`KeyframeSequenceProvider:RegisterKeyframeSequence(kfs)` gives a temporary id that plays in Studio
play-tests only. You can use it with `MutantWalks.Walk_<Body>` until the real `animationId`s are filled in.

## 9. Check list

- [ ] RigSetup printed `ok` for all 64 kits. The kits sit in `MutantAssets/Kits` with `Rigged = true`.
- [ ] A Wolf in the garden walks and its feet don't slide on the lawn. Its legs, head, tail and traits stay
      attached.
- [ ] Tiny, Giant, Colossal and Titan mutants walk with scaled steps and nothing comes apart.
- [ ] Traits ride along: Wings flap, Horns follow the head, Slime and auras stay on the ground under the body.
- [ ] Mutation parts ride along: a Frozen or Overgrown Wolf's legs keep their ice and moss while stepping.
- [ ] With Reduced Motion on, `Animator:GetPlayingAnimationTracks()` is empty for every mutant and nobody hops.
- [ ] Ouroboros rolls, Glitch and Null stutter, Blob and Frog hop once per cycle (no double hop).
- [ ] With 150 mutants in a full lab, only the nearby ones animate and the frame rate holds.
- [ ] Feral monsters and bosses walk too.
