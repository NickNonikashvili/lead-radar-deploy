# AFTERSKY player animation data format (shared by every animation builder)

All R15 player animations — locomotion, parkour, weapon combat, class skills and constellation abilities — are
authored as **JSON keyframe files**. Tools in `_Source/animation/` then:
- render a **filmstrip preview** in Blender (`preview_anim.py`), so you can see the pose sequence;
- convert to **Luau ModuleScripts** (`json2luau.py`, written by the framework builder). In Roblox these build
  `KeyframeSequence`s for the Animation Editor/publishing, or play directly through a runtime `DataAnimator`.

## Where files go
- `Animations/Data/<Group>/<Name>.json`. Group examples: `Locomotion`, `Parkour`, `Weapons/Sword`,
  `Classes/Knight`, `Constellations/Historical/Musashi`, `Constellations/Fable/Icarus`, `Constellations/God_Tier/...`.
- Previews go to `Animations/Previews/<Group>/<Name>.png`.
- Name = PascalCase with underscores, e.g. `Sword_Light_1`, `Knight_Shield_Bash`, `Musashi_Void_Step`.

## JSON schema
```json
{
  "name": "Sword_Light_1",
  "length": 0.55,
  "loop": false,
  "priority": "Action",
  "mask": "full",
  "weapon": "sword",
  "style": "Historical",
  "markers": [ {"t": 0.16, "name": "HitStart"}, {"t": 0.28, "name": "HitEnd"}, {"t": 0.40, "name": "ComboWindow"} ],
  "keys": [
    {"t": 0.00, "ease": "Cubic", "dir": "Out",
     "pose": {"UpperTorso": {"r": [0, -35, 0]},
              "RightUpperArm": {"r": [150, 0, 25]},
              "LowerTorso": {"p": [0, -0.1, 0], "r": [0, 0, 0]}}},
    {"t": 0.20, "pose": {}}
  ],
  "notes": "Windup over the right shoulder, diagonal cut down-left. VFX: ash-spark trail on blade 0.16-0.28."
}
```
- `length`: seconds. Every key `t` lies in `[0, length]`. Looping anims must have their last key equal to their first.
- `priority`: one of `Core`, `Idle`, `Movement`, `Action`, `Action2`, `Action3`, `Action4`.
  Use Idle and Movement for locomotion, Action for attacks and abilities, Action2+ for overlays.
- `mask`: `full` | `upper` | `lower`. Upper-body attacks that should blend with running legs use `upper`.
  In that case key only waist-up joints (UpperTorso and above).
- `weapon`: the prop shown in the preview. One of `none`, `sword`, `katana`, `greatsword`, `axe`, `hammer`,
  `dagger`, `dual_dagger`, `spear`, `scythe`, `bow`, `crossbow`, `pistol`, `dual_pistol`, `musket`,
  `fist`, `staff`, `lantern`, `tome`, `sword_shield`.
- `markers`: KeyframeMarkers that game code listens for. Standard names:
  - `HitStart` / `HitEnd`: the damage window
  - `ParryStart` / `ParryEnd`
  - `IFrameStart` / `IFrameEnd`
  - `ComboWindow`
  - `Release`: projectile or power fires
  - `Footstep`
  - `FeintWindowEnd`
  - `VFX_<name>`
  - `SFX_<name>`
  - `PropDetach` / `PropAttach`: the held prop leaves the hand (thrown spear, dropped weapon) and returns.
    The preview hides the prop between them; game code spawns the projectile on `PropDetach`.
  - `ModelSwap`: a transformation swaps to another model (wolf form, fly form) at this time. (`VFX_Transform` is accepted as an alias.)
  - `Teleport`: a blink or teleport arrival; game code moves the character here.
- `ease` / `dir` (per key, optional): Roblox `EasingStyle` (`Linear`, `Constant`, `Cubic`, `Elastic`, `Bounce`)
  and `EasingDirection` (`In`, `Out`, `InOut`). The ease describes the motion *into the next key*.
- `pose`: joint name → `{"r": [x, y, z] degrees, "p": [x, y, z] studs}`.
  - Both are optional. `r` defaults to `[0,0,0]` (rest) and `p` to `[0,0,0]`.
  - A joint missing from a key is interpolated between the keys that do contain it.
  - Before its first key and after its last key, a joint holds that keyed value, in Roblox too. Pin the hands and arms back to
    rest on the first and last key unless the hold is intended.
  - A joint that appears in no key stays at rest (and is not animated in Roblox).
  - Roblox slerps each joint's rotation between keys, but the preview interpolates Euler angles. Keep every joint's turn
    between consecutive keys under ~170°; split bigger turns with an in-between key so Roblox doesn't take the short way round.
- `notes`: intent, VFX, SFX and camera notes. These go into the spec doc.
- `style` values: `Core`, `Weapon`, `Class`, `Historical`, `Fable`, `God Tier`, `???`.

## Layering rule: stance overlays vs actions
`*_Style_Stance` / `*_Stance_Idle` overlays (upper mask) play continuously over locomotion. **While any
attack, skill or power with priority `Action` or higher is playing, the controller fades the stance overlay
to weight 0** (0.08 s fade), then fades it back afterwards. The `DataAnimator` implements this, so author
stances at any priority and actions at `Action`/`Action2`; you do not need to juggle priorities.

## Joints (R15 part names; each rotates about its joint with its parent)
`LowerTorso` (Root: whole body, the only joint where `p` is normally used, for crouch, bob and lean),
`UpperTorso` (Waist), `Head` (Neck),
`RightUpperArm` (Shoulder), `RightLowerArm` (Elbow), `RightHand` (Wrist), and the `Left*` equivalents,
`RightUpperLeg` (Hip), `RightLowerLeg` (Knee), `RightFoot` (Ankle), and the `Left*` equivalents.

## Axis conventions (Roblox: X = character's right, Y = up, Z = back; the character faces -Z)
`r` is applied as `CFrame.Angles(rad(x), rad(y), rad(z))` in the parent's frame at the joint. At rest:

| Motion | Rotation |
|---|---|
| Raise an arm **forward** (shoulder flexion) | **+X** on `*UpperArm` (+90 = arm horizontal in front, +180 = straight up) |
| Raise the **right** arm out to the side | **+Z** on `RightUpperArm` |
| Raise the **left** arm out to the side | **-Z** on `LeftUpperArm` |
| Bend the elbow (forearm comes forward/up) | **+X** on `*LowerArm` (0..150) |
| Lift the thigh forward (hip flexion) | **+X** on `*UpperLeg` |
| Swing the leg back | **-X** on `*UpperLeg` |
| Bend the knee (shin goes back) | **-X** on `*LowerLeg` (0..-150) |
| Lean the torso **forward** | **-X** on `UpperTorso`; whole body: `LowerTorso` |
| Lean back | **+X** |
| Look down | **-X** on `Head` |
| Turn the torso / head **left** (counter-clockwise from above) | **+Y** |
| Turn right | **-Y** |
| Tilt the torso to its right side | **-Z** |
| Crouch | `LowerTorso` `p: [0, -0.8, 0]`, plus hip flexion and knee bend so the feet stay planted |

Animations are **in place**: no root travel in X/Z. Gameplay code moves the character; dashes and lunges are
done with physics. Vertical `p.y` is allowed for bobs, crouches and jumps (keep it under ±2 studs).
Held tools point **forward (-Z)** from the hand when the arm hangs down (Roblox default grip).

## Quality and style rules
- Every attack follows **anticipation → action → follow-through → recovery**. The telegraph (windup) length
  matches the attack's power: lights 0.12–0.2 s, medium skills 0.2–0.35 s, heavies 0.35–0.6 s,
  ultimates 0.6–1.5 s. Stances and parries open within 0.2 s. The GDD law is that
  every attack's telegraph matches its power.
- Use overlapping action: the torso leads, the arms follow 1–2 frames later, and the head stabilises.
- Feet stay planted unless stepping. Weight shifts show in `LowerTorso` `p` and the hip and knee angles.
- Style per grade:
  - **Historical**: grounded, weighty, martial-arts real.
  - **Fable**: storybook-floaty, exaggerated arcs, a little theatrical.
  - **God Tier**: slow, immense, held poses with a sudden release (hit-stop).
  - **???**: wrong. Stutter frames (`Constant` easing), impossible holds, frames that skip.
- Mark `HitStart`/`HitEnd` on every damaging animation, `Release` on every projectile or power, and
  `IFrameStart`/`IFrameEnd` on dodges.

## Preview
```
cd /workspace/lead-radar-deploy/AFTERSKY_Assets
xvfb-run -a blender -b --factory-startup --python _Source/animation/preview_anim.py -- Animations/Data/<Group>
#   (a directory = every *.json under it, recursively; or pass individual .json files)
```
Each preview writes `Animations/Previews/<Group>/<Name>.png`: 8 figures sampled across the animation from a
3/4 front view, with the time and any markers under each figure. **Open your previews and check the poses read
correctly before moving on.** Wrong-axis mistakes show up immediately.
