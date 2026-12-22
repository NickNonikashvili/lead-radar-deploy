# Mutant animations (Update 3)

Animations for all 64 mutant bodies. They play on the rigged kits from `Walk_Animations` (same `Rig_<Bone>` joints, set up by `Walk_Animations/4_Tools/RigSetup.lua`). Made in Blender by `blender/u3/manim_*.py`.

## Files

| File | What |
|---|---|
| `data/MutantAnimData/<Body>.lua` | every animation of one body as keys (ModuleScript, data only). **The main way to play them** (no uploads). |
| `data/MutantAnimIndex.lua` | per body: family, body type, attack, `walkSpeed`, `runSpeed`, `hoverHeight`, and each animation's length, loop flag, priority and markers |
| `data/MutantAttachPoints.lua`, `attach_points.json` | attachment points per body (bone + offset) |
| `rbxmx/MutantAnims_<Body>.rbxmx` | the same animations as KeyframeSequences, if you prefer to upload |
| `Prop_Sentinel_Blade.fbx` (+ `.png`) | Sentinel's blade, welded to its right arm for the Sword attacks |
| `previews/Anims_<family>_<Body>.mp4` | one clip per walk family: every animation of one body in a row, its name on screen, markers flash as tags |
| `previews/Sheet_<BodyType>.png` | one contact sheet per body type: every body of that type in its key poses |
| `checks.json` | the automatic checks per body and animation (see the end) |

## The animations

Every body has these 11, plus its attack set. Flyers and Swimmers also have `Hover` and `Fly`.

| Name | Loop | Priority | Length (s) | What it does |
|---|---|---|---|---|
| `Idle` | yes | Idle | 2.00-3.00 | breathing, small head moves, tail and wing sway |
| `Fidget` | no | Idle | 2.20 | looks left and right, then settles (pets, garden) |
| `Walk` | yes | Movement | 0.38-2.80 | the v0.4 walk, unchanged |
| `Run` | yes | Movement | 0.23-1.68 | faster gait with a bigger stride, more lean and bob (gallop for the fast quads) |
| `Jump` | no | Movement | 0.45-0.55 | crouch, push off, tuck (in place: the game moves the model) |
| `Fall` | yes | Movement | 0.60 | airborne loop, legs reach down |
| `Land` | no | Movement | 0.45-0.55 | squash on touchdown, then recover |
| `Happy` | no | Action | 1.30 | hop with a spin or a wiggle (heavy bodies: a shimmy) |
| `Hit` | no | Action | 0.30 | flinch back and recover, 0.3 s |
| `Death` | no | Action | 1.30 | falls over, collapses or sinks; ends lying still on the ground |
| `Dodge` | no | Action | 0.40 | quick hop back and to the side (flyers: a barrel roll), returns to place |
| `Hover` | yes | Movement | 0.80-2.00 | flyers and swimmers: hold in the air, wings or fins beating |
| `Fly` | yes | Movement | 0.70-1.00 | flyers and swimmers: fast flight forward, leaning in |
| `Attack1`, `Attack2` | no | Action | 0.55-0.95 | the attack set of the body's attack type (below) |
| `Attack3`, `AttackHeavy` | no | Action | 0.7 / 1.1 | Sword bodies only (Sentinel, Reaper) |

Every attack has a wind-up, a fast strike and a recovery. Lengths are the same for every body of an attack type.

| Attack type | Animations | Markers |
|---|---|---|
| ClawBite | Attack1: claw swipe (Raptor: sickle-claw kick); Attack2: bite lunge | Hit |
| Tongue | Attack1: tongue whip straight out; Attack2: tongue lash to the side | Release (tongue out), Hit |
| Web | Attack1: rear up and flick a web shot; Attack2: bite | Attack1 Release; Attack2 Hit |
| Pincer | Attack1: one big snap; Attack2: double snap (Scorpion: tail sting over the back; Ant, Sunscarab: mandibles) | Hit (double snap: two Hits) |
| Dive | Attack1: dive at the target from the air; Attack2: wing buffet and peck | Hit |
| Ram | Attack1: charge (head down, lunge); Attack2: bite | Hit |
| Electric | Attack1: gather, then burst a shock pulse (Quasar: rear up and stomp a shock ring); Attack2: quick zap | Attack1 Hit (the AoE); Attack2 Release (the bolt) |
| Slam | Attack1: rise and slam the ground (Mammoth rears up and crashes down); Attack2: swipe (apes), tentacle sweep (Kraken), stomp (Worldroot), tusk swipe (Mammoth) | Hit (Attack1: the shockwave) |
| Spikes | Attack1: hunker and flick a volley of three spikes; Attack2: tail sting (Manticore), backward quill ram (Porcupine), shoulder charge (Shardback) | Attack1: three Releases; Attack2 Hit |
| Strike | Attack1: coil and strike; Attack2: venom spit (Cobra), side heads strike in turn (Hydra), tail whip (Basilisk) | Hit (Cobra Attack2: Release; Hydra Attack2: two Hits) |
| Default | Attack1: headbutt or horn thrust (Blob: hop slam; Slug: lunge); Attack2: rear up and stomp (quads), double shove (Beetle), double bounce (Blob), slime spit (Slug) | Hit (double moves: two Hits; Slug Attack2: Release) |
| Sword | Attack1: horizontal slash; Attack2: backhand; Attack3: overhead chop; AttackHeavy: charge, then a wide arc (Reaper: a full spin) | Hit (AttackHeavy: two Hits) |

### Markers

Times are in `MutantAnimIndex.lua` (`markers = { { name = "Hit", time = 0.31 } ... }`) and, in the rbxmx, as `KeyframeMarker`s (use `AnimationTrack:GetMarkerReachedSignal`).

- `Hit`: deal the damage now. Two `Hit`s (double snap, combo) mean split the damage.
- `Release`: spawn the projectile or beam now (Web, Spikes, Tongue reach). Spawn it at the attachment point given under Attachment points.
- `Step`: a front foot lands in `Walk` and `Run` (value = leg name). For dust puffs and footstep sounds.
- `Land`: touchdown in `Land`.

## How to play them (data player)

Each `MutantAnimData/<Body>.lua` returns:

```lua
{ body = "Wolf", anims = {
  Idle = { length = 2.4, loop = true, easing = "Linear", dt = 0.0667, n = 37, bones = {
    Body = { q = { x,y,z,w, x,y,z,w, ... }, p = { x,y,z, x,y,z, ... } },
    Head = { q = { ... } },   -- no p: this bone only turns
  } },
  ...
} }
```

- Key `i` (from 0) is at time `i * dt`; there are `n` keys from 0 to `length`. A loop's last key equals its first.
- Each key is the `Motor6D.Transform` of joint `Rig_<Bone>`: `CFrame.new(px, py, pz, qx, qy, qz, qw)`. Bones not in the list stay at identity. Frames are the walk kit frames (X = the creature's left, Y = up, Z = forward).
- Quaternions of neighbouring keys are already in the same hemisphere, so a plain lerp + normalise is safe.
- `easing = "Constant"` (Glitch only): snap to key `i`, no lerp (its jerky look).
- Ouroboros `Walk` and `Run`: the ring turns a full circle per loop, so the ring's last quaternion is the negative of its first. That is the same rotation; never lerp from the last key back to the first.

**Player, per mutant (client, `RunService.RenderStepped`, LOD0 only, i.e. under 120 studs):**

```lua
local function sample(anim, bone, t, scale)
	local i = math.floor(t / anim.dt)
	if i >= anim.n - 1 then i, t = anim.n - 2, anim.length end
	local f = (anim.easing == "Constant") and 0 or math.clamp(t / anim.dt - i, 0, 1)
	local q, p = bone.q, bone.p
	local a, b = i * 4, (i + 1) * 4
	local qx = q[a+1] + (q[b+1] - q[a+1]) * f   -- same for qy, qz, qw
	local qy = q[a+2] + (q[b+2] - q[a+2]) * f
	local qz = q[a+3] + (q[b+3] - q[a+3]) * f
	local qw = q[a+4] + (q[b+4] - q[a+4]) * f
	local m = math.sqrt(qx*qx + qy*qy + qz*qz + qw*qw)
	local x, y, z = 0, 0, 0
	if p then
		local c, d = i * 3, (i + 1) * 3
		x = (p[c+1] + (p[d+1] - p[c+1]) * f) * scale   -- positions grow with the model
		y = (p[c+2] + (p[d+2] - p[c+2]) * f) * scale
		z = (p[c+3] + (p[d+3] - p[c+3]) * f) * scale
	end
	return CFrame.new(x, y, z, qx / m, qy / m, qz / m, qw / m)
end
```

1. **Spawn:** set every joint to `Idle` at time 0 straight away (no blend), so a mutant never shows its rest pose (T-pose).
2. **Each frame:** advance the current track's time by `dt * rate` (loops: `t % length`; one-shots stop at `length`). For every joint: `cur = sample(...)` (identity if the bone is not in the animation).
3. **Blending (0.15 s):** when you switch animations, keep the old track running and fade: `Transform = old:Lerp(cur, alpha)` with `alpha` going 0 to 1 over 0.15 s (0.3 s into or out of `Walk`, `Run` and `Attack1` for Ouroboros, whose hub turns 90° in those). If a new switch comes mid-fade, freeze the blended pose as the new `old`.
4. **One-shots** (`Fidget`, `Jump`, `Land`, `Happy`, `Hit`, `Dodge`, attacks) go back to the movement loop when they end. `Death` holds its last key. Fire markers when the track time passes them.
5. **Outside LOD0** (over 120 studs) stop updating; at LOD1/LOD2 the model is the static mesh anyway.
6. **Scale:** the keys are for model scale 1. Multiply positions (`p`) and speeds by the mutant's scale; rotations need no change.
7. **Reduced Motion:** never play `Fidget` or `Happy` (stay in `Idle`); multiply positions by 0.5 in `Idle`, `Walk`, `Run`, `Hover` and `Fly` (smaller bob); keep the rest (they are short and show game state).

**Animations are in place.** The root never moves: the game moves the model. Lunges, charges and dodges move the body a little and bring it back. Flyers in combat (Owl, Bat, Phoenix, Thunderbird, Wyvern, Glasswing, Moonmoth) lift their body by `hoverHeight` inside `Hover`, `Fly`, `Hit`, `Dodge`, their attacks and the start of `Death` (which falls to the ground), so keep their root on the ground. They walk on the ground in the garden and as pets.

## Speed blending (Walk / Run)

- `walkSpeed` and `runSpeed` (studs/s, scale 1) are the ground speeds at which the feet do not slide at playback rate 1. Multiply both by the mutant's scale.
- `v` = the mutant's ground speed. `v < 0.1`: `Idle`. Start running when `v > 1.35 * walkSpeed`, go back to walking when `v < 1.2 * walkSpeed` (the gap stops flicker).
- Playback rate = `v / walkSpeed` in `Walk`, `v / runSpeed` in `Run`, clamped to 0.6-1.6.
- Walk to Run and back cross-fade over 0.15 s.
- Flyers and Swimmers in combat: `Hover` when slow, `Fly` when moving (rate 1, blend 0.15 s). Elsewhere (garden, following the player) they use `Idle`, `Walk` and `Run` like everyone else; Swimmers already float in those.

## Uploading the rbxmx instead

If you prefer real Roblox animations: drag `rbxmx/MutantAnims_<Body>.rbxmx` into Studio. It is a Folder with one `KeyframeSequence` per animation (named like the table above, `Loop` and `Priority` set, `KeyframeMarker`s in place). Right-click each one, Save to Roblox, and keep the ids in a table. Poses are named `Rig_<Bone>` like the walk kits, so they play through the same Motor6Ds with `Animator:LoadAnimation`. That is about 870 uploads; the data player above needs none.

## Body types

| Body type | Bodies | Extra animations |
|---|---|---|
| Quadruped (22) | Blob, Gecko, Porcupine, Frog, Wolf, Panther, Mammoth, Axolotl, Basilisk, Griffin, Hydra, Kitsune, Manticore, Dragon, Unicorn, Cerberus, Prismstag, Shardback, Qilin, Quasar, Chronowyrm, Glitch | - |
| MultiLeg (8) | Ant, Beetle, Scorpion, Crab, Spider, Mantis, Sunscarab, Orbweaver | - |
| Biped (11) | Rat, Mole, Shark, Raptor, Demon, Yeti, Minotaur, Golem, Moonbear, Sentinel, Worldroot | - |
| Snake (6) | Slug, Cobra, Worm, Skyserpent, Leviathan, Ouroboros | - |
| Flyer (9) | Hornet, Owl, Bat, Angel, Phoenix, Thunderbird, Wyvern, Glasswing, Moonmoth | Hover, Fly |
| Swimmer (8) | Piranha, Jellyfish, Kraken, Reaper, Haloray, Starwhale, Singularity, Null | Hover, Fly |

### Every body

| Body | Family | Type | Attack | walkSpeed | runSpeed | hoverHeight | Anims | Data KB | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Blob | hop | Quadruped | Default | 2.00 | 3.80 | - | 13 | 30 |  |
| Ant | insect6 | MultiLeg | Pincer | 4.39 | 9.48 | - | 13 | 90 |  |
| Beetle | insect6 | MultiLeg | Default | 2.69 | 5.79 | - | 13 | 85 |  |
| Gecko | sprawl | Quadruped | Tongue | 1.70 | 3.86 | - | 13 | 68 |  |
| Rat | biped | Biped | ClawBite | 2.52 | 7.03 | - | 13 | 57 |  |
| Slug | glide | Snake | Default | 1.60 | 2.88 | - | 13 | 27 |  |
| Mole | biped | Biped | ClawBite | 1.36 | 3.81 | - | 13 | 57 |  |
| Scorpion | arach8 | MultiLeg | Pincer | 2.70 | 5.82 | - | 13 | 109 |  |
| Hornet | float | Flyer | Dive | 3.20 | 6.08 | - | 15 | 42 |  |
| Crab | arach8 | MultiLeg | Pincer | 1.63 | 3.38 | - | 13 | 110 |  |
| Piranha | swim | Swimmer | Ram | 3.20 | 6.08 | - | 15 | 50 |  |
| Spider | arach8 | MultiLeg | Web | 3.88 | 8.37 | - | 13 | 102 |  |
| Porcupine | quad | Quadruped | Spikes | 0.92 | 1.48 | - | 13 | 75 |  |
| Frog | hop | Quadruped | Tongue | 2.80 | 5.32 | - | 13 | 31 |  |
| Owl | bird | Flyer | Dive | 1.16 | 3.67 | 2.61 | 15 | 58 |  |
| Mantis | insect4 | MultiLeg | Pincer | 2.94 | 6.52 | - | 13 | 75 |  |
| Cobra | rear | Snake | Strike | 2.40 | 4.32 | - | 13 | 23 | Death: slumps sideways, head flops down |
| Shark | biped | Biped | Ram | 2.04 | 5.69 | - | 13 | 55 |  |
| Raptor | biped | Biped | ClawBite | 4.42 | 11.74 | - | 13 | 57 |  |
| Bat | flapwalk | Flyer | Dive | 1.85 | 4.90 | 2.46 | 15 | 57 |  |
| Jellyfish | float | Swimmer | Electric | 3.20 | 6.08 | - | 15 | 151 | Death: sinks, tentacles splay |
| Wolf | quad | Quadruped | ClawBite | 1.87 | 5.50 | - | 13 | 70 |  |
| Panther | quad | Quadruped | ClawBite | 1.52 | 4.72 | - | 13 | 71 |  |
| Angel | float | Flyer | Dive | 3.20 | 6.08 | - | 15 | 49 |  |
| Demon | biped | Biped | ClawBite | 2.82 | 7.86 | - | 13 | 57 |  |
| Worm | rear | Snake | Ram | 2.40 | 4.32 | - | 13 | 21 | Death: slumps sideways, head flops down |
| Mammoth | quad | Quadruped | Slam | 1.28 | 2.64 | - | 13 | 78 |  |
| Axolotl | sprawl | Quadruped | Tongue | 1.43 | 3.30 | - | 13 | 70 |  |
| Yeti | ape | Biped | Slam | 2.10 | 3.68 | - | 13 | 76 |  |
| Basilisk | sprawl | Quadruped | Strike | 1.62 | 4.11 | - | 13 | 90 |  |
| Kraken | tentacle | Swimmer | Slam | 2.40 | 4.32 | 1.39 | 15 | 87 | Death: sinks, tentacles splay |
| Minotaur | biped | Biped | Ram | 2.14 | 3.64 | - | 13 | 57 |  |
| Griffin | quad | Quadruped | ClawBite | 2.37 | 6.69 | - | 13 | 69 |  |
| Hydra | quad | Quadruped | Strike | 1.86 | 5.42 | - | 13 | 78 |  |
| Kitsune | quad | Quadruped | ClawBite | 1.88 | 5.69 | - | 13 | 80 |  |
| Manticore | quad | Quadruped | Spikes | 2.06 | 5.99 | - | 13 | 79 |  |
| Dragon | quad | Quadruped | ClawBite | 2.08 | 6.06 | - | 13 | 71 |  |
| Unicorn | quad | Quadruped | Default | 1.82 | 5.94 | - | 13 | 70 |  |
| Phoenix | bird | Flyer | Dive | 2.48 | 6.76 | 2.95 | 15 | 58 |  |
| Cerberus | quad | Quadruped | ClawBite | 2.66 | 7.73 | - | 13 | 80 |  |
| Thunderbird | bird | Flyer | Dive | 1.15 | 3.38 | 2.87 | 15 | 59 |  |
| Wyvern | flapwalk | Flyer | Dive | 1.76 | 4.67 | 2.89 | 15 | 57 |  |
| Reaper | float | Swimmer | Sword | 3.20 | 6.08 | - | 17 | 50 | Sword: swings its own scythe (the arm in weaponArm) |
| Prismstag | quad | Quadruped | Default | 1.40 | 4.67 | - | 13 | 70 |  |
| Shardback | march | Quadruped | Spikes | 0.78 | 1.56 | - | 13 | 76 |  |
| Golem | ape | Biped | Slam | 1.95 | 3.43 | - | 13 | 76 |  |
| Glasswing | insect4 | Flyer | Dive | 3.14 | 6.97 | 2.67 | 15 | 90 |  |
| Qilin | quad | Quadruped | Default | 2.01 | 7.20 | - | 13 | 71 |  |
| Haloray | swim | Swimmer | Electric | 2.40 | 4.56 | - | 15 | 41 |  |
| Sunscarab | insect6 | MultiLeg | Pincer | 2.25 | 4.86 | - | 13 | 87 |  |
| Orbweaver | arach8 | MultiLeg | Web | 4.30 | 9.28 | - | 13 | 103 |  |
| Moonmoth | insect4 | Flyer | Dive | 2.92 | 6.47 | 2.84 | 15 | 91 |  |
| Skyserpent | swim | Snake | Ram | 2.60 | 4.94 | - | 13 | 45 |  |
| Starwhale | swim | Swimmer | Ram | 3.20 | 6.08 | - | 15 | 41 |  |
| Moonbear | ape | Biped | Slam | 1.79 | 3.33 | - | 13 | 77 |  |
| Leviathan | rear | Snake | Ram | 2.40 | 4.32 | - | 13 | 23 | Death: slumps sideways, head flops down |
| Singularity | float | Swimmer | Electric | 1.90 | 3.61 | - | 15 | 75 |  |
| Sentinel | march | Biped | Sword | 1.43 | 3.15 | - | 15 | 70 | Sword: needs Prop_Sentinel_Blade on ArmR |
| Quasar | quad | Quadruped | Electric | 1.92 | 5.69 | - | 13 | 72 |  |
| Ouroboros | roll | Snake | Ram | 6.10 | 10.16 | - | 13 | 18 | hub turned 90° in Walk, Run, Attack1: fade 0.3 s |
| Chronowyrm | quad | Quadruped | ClawBite | 1.36 | 3.98 | - | 13 | 71 |  |
| Worldroot | march | Biped | Slam | 0.82 | 1.73 | - | 13 | 61 |  |
| Null | float | Swimmer | Electric | 2.80 | 5.32 | - | 15 | 74 |  |
| Glitch | quad | Quadruped | ClawBite | 2.34 | 7.50 | - | 13 | 53 | Constant easing (jerky on purpose), 12 keys/s |

## Attachment points

`MutantAttachPoints.lua` (and `attach_points.json`) give, per body, points on the rig for VFX, projectiles and hit effects. Each is `{ bone = "Head", offset = { x, y, z }, rest = { x, y, z } }`: put an `Attachment` in the joint part `Rig_<bone>` with `Position = Vector3.new(offset) * scale`. It then moves with the animation. `rest` is the same point from the model origin in the rest pose. Frame: X = left, Y = up, Z = forward, studs at scale 1.

| Point | Where | Use |
|---|---|---|
| `Mouth` | front of the head, a little low | bite, spit, Tongue and Web `Release` |
| `HeadTop` | top of the head | name tag, status icons, stun stars |
| `Chest` | front half of the body | Electric charge, Spikes `Release` (with `TailTip` for tail volleys) |
| `HitCentre` | middle of the whole body | where hits land: damage numbers, hit sparks, homing target |
| `TailTip` | tip of the last tail piece (bodies with a tail) | tail whip trails |
| `ClawL`, `ClawR` | tips of the arms or front feet (if any) | claw swipe trails, Pincer snaps |
| `Stinger` | Scorpion, Hornet, Manticore | sting VFX, poison |
| `Spinner` | Spider, Orbweaver: back of the abdomen | alt web origin |
| `FeetCentre` | on the ground under the feet (bone `Root`) | dust, landing rings, shadow, slam shockwave |
| `WeaponGrip` | Sentinel, Reaper: the hand that holds the weapon | blade weld, sword trail start |
| `WeaponTip` | Reaper: the scythe tip | sword trail end |

Note: Web, Tongue and Spikes `Release` should spawn at `Mouth` (Web, Tongue) or `Chest` / `TailTip` (Spikes: Porcupine and Shardback from `Chest`, Manticore from `Stinger`).

## Sentinel's blade

`Prop_Sentinel_Blade.fbx`: an armoured energy blade, 3.3 studs from grip to tip, Titan colours with a NeonCyan edge (`__Neon_NeonCyan`). Like the weapons, the grip is at the origin and the blade points forward, -Z in Roblox. It has three parts: the blade, its neon edge and a tiny `Grip` marker cube at the grip.

1. Weld the blade and the neon part to `Grip` (WeldConstraint), make `Grip` invisible, all massless and CanCollide off.
2. Add a `Weld` (or `Motor6D`): `Part0 = Rig_ArmR` (Sentinel's right arm joint part), `Part1 = Grip`, `C0 = CFrame.new(WeaponGrip.offset * scale) * CFrame.Angles(math.rad(-35), math.pi, 0)`, `C1 = identity`. The half turn is there because the joint parts face +Z forward and the mesh faces -Z; the -35° raises the tip so the blade is held ready instead of dragging on the floor (the previews use exactly this).
3. Show it while Sentinel fights (it rides the arm through `Attack1-3` and `AttackHeavy`), hide it in the garden if you like.

## Checks done

Each body was built in Blender with the walk rig and every animation sampled through the same joint maths as the walks. `checks.json` has, per animation: the fastest joint turn (degrees per second), how far the lowest point goes under the ground, for loops the gap between the first and last key (all 0), and for `Death` the final height (all on the ground). Key poses were rendered and looked at (see `previews/`).

Known limits:

- The pieces are rigid (like the walk rigs), so squash and stretch is shown by crouching and bending, not by scaling meshes.
- Toe tips of rigid shins dip a little into the ground at the back of a stride, as in the v0.4 walks (worst in tall upright walkers like Worldroot and Sentinel, about 0.3-0.4 studs). Idle has no dip.
- Glitch's low head dips up to about 0.35 studs into the ground at one moment of `Run` (0.19 in its v0.4 walk); its jerky Constant easing hides most of it.
- Squash moments (`Land`, `Dodge`) of heavy bodies (Worldroot, Shardback, Manticore, Cerberus) can dip a toe 0.2-0.3 studs for a frame or two.
- The preview clips use a quick flat-shaded renderer (Cycles with one shared thread was too slow for 4,000 frames); the contact sheets are Cycles renders.
- The animations were checked in Blender, not yet inside Roblox.
