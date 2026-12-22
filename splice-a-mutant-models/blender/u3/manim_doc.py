"""
Write Update_3/2_Mutant_Animations/ANIMATIONS.md from the export notes.

    python3 u3/manim_doc.py OUT_DIR
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sam.roster_v04 import BODY_ORDER_V04 as ORDER  # noqa: E402

WHAT = {
    "Idle": "breathing, small head moves, tail and wing sway",
    "Fidget": "looks left and right, then settles (pets, garden)",
    "Walk": "the v0.4 walk, unchanged",
    "Run": "faster gait with a bigger stride, more lean and bob (gallop for the fast quads)",
    "Jump": "crouch, push off, tuck (in place: the game moves the model)",
    "Fall": "airborne loop, legs reach down",
    "Land": "squash on touchdown, then recover",
    "Happy": "hop with a spin or a wiggle (heavy bodies: a shimmy)",
    "Hit": "flinch back and recover, 0.3 s",
    "Death": "falls over, collapses or sinks; ends lying still on the ground",
    "Dodge": "quick hop back and to the side (flyers: a barrel roll), returns to place",
    "Hover": "flyers and swimmers: hold in the air, wings or fins beating",
    "Fly": "flyers and swimmers: fast flight forward, leaning in",
}
ATTACKS = {
    "ClawBite": ("Attack1: claw swipe (Raptor: sickle-claw kick); Attack2: bite lunge", "Hit"),
    "Tongue": ("Attack1: tongue whip straight out; Attack2: tongue lash to the side", "Release (tongue out), Hit"),
    "Web": ("Attack1: rear up and flick a web shot; Attack2: bite", "Attack1 Release; Attack2 Hit"),
    "Pincer": ("Attack1: one big snap; Attack2: double snap (Scorpion: tail sting over the back; Ant, Sunscarab: "
               "mandibles)", "Hit (double snap: two Hits)"),
    "Dive": ("Attack1: dive at the target from the air; Attack2: wing buffet and peck", "Hit"),
    "Ram": ("Attack1: charge (head down, lunge); Attack2: bite", "Hit"),
    "Electric": ("Attack1: gather, then burst a shock pulse (Quasar: rear up and stomp a shock ring); "
                 "Attack2: quick zap", "Attack1 Hit (the AoE); Attack2 Release (the bolt)"),
    "Slam": ("Attack1: rise and slam the ground (Mammoth rears up and crashes down); Attack2: swipe (apes), "
             "tentacle sweep (Kraken), stomp (Worldroot), tusk swipe (Mammoth)", "Hit (Attack1: the shockwave)"),
    "Spikes": ("Attack1: hunker and flick a volley of three spikes; Attack2: tail sting (Manticore), backward "
               "quill ram (Porcupine), shoulder charge (Shardback)", "Attack1: three Releases; Attack2 Hit"),
    "Strike": ("Attack1: coil and strike; Attack2: venom spit (Cobra), side heads strike in turn (Hydra), "
               "tail whip (Basilisk)", "Hit (Cobra Attack2: Release; Hydra Attack2: two Hits)"),
    "Default": ("Attack1: headbutt or horn thrust (Blob: hop slam; Slug: lunge); Attack2: rear up and stomp "
                "(quads), double shove (Beetle), double bounce (Blob), slime spit (Slug)",
                "Hit (double moves: two Hits; Slug Attack2: Release)"),
    "Sword": ("Attack1: horizontal slash; Attack2: backhand; Attack3: overhead chop; AttackHeavy: charge, then a "
              "wide arc (Reaper: a full spin)", "Hit (AttackHeavy: two Hits)"),
}


def kb(path):
    return os.path.getsize(path) / 1024.0 if os.path.exists(path) else 0


def main():
    out = sys.argv[1]
    files = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(out, "data", "_index", "*.json"))}
    idx = {b: json.load(open(files[b])) for b in ORDER if b in files}
    L = []
    w = L.append
    w("# Mutant animations (Update 3)\n")
    w("Animations for all %d mutant bodies. They play on the rigged kits from `Walk_Animations` (same `Rig_<Bone>` "
      "joints, set up by `Walk_Animations/4_Tools/RigSetup.lua`). Made in Blender by `blender/u3/manim_*.py`.\n"
      % len(idx))
    w("## Files\n")
    w("| File | What |")
    w("|---|---|")
    w("| `data/MutantAnimData/<Body>.lua` | every animation of one body as keys (ModuleScript, data only). "
      "**The main way to play them** (no uploads). |")
    w("| `data/MutantAnimIndex.lua` | per body: family, body type, attack, `walkSpeed`, `runSpeed`, `hoverHeight`, "
      "and each animation's length, loop flag, priority and markers |")
    w("| `data/MutantAttachPoints.lua`, `attach_points.json` | attachment points per body (bone + offset) |")
    w("| `rbxmx/MutantAnims_<Body>.rbxmx` | the same animations as KeyframeSequences, if you prefer to upload |")
    w("| `Prop_Sentinel_Blade.fbx` (+ `.png`) | Sentinel's blade, welded to its right arm for the Sword attacks |")
    w("| `previews/Anims_<family>_<Body>.mp4` | one clip per walk family: every animation of one body in a row, "
      "its name on screen, markers flash as tags |")
    w("| `previews/Sheet_<BodyType>.png` | one contact sheet per body type: every body of that type in its key "
      "poses |")
    w("| `checks.json` | the automatic checks per body and animation (see the end) |")
    w("")
    w("## The animations\n")
    w("Every body has these 11, plus its attack set. Flyers and Swimmers also have `Hover` and `Fly`.\n")
    w("| Name | Loop | Priority | Length (s) | What it does |")
    w("|---|---|---|---|---|")
    ex = idx.get("Wolf") or next(iter(idx.values()))
    exs = {a["name"]: a for a in ex["anims"]}
    allanims = {}
    for b, d in idx.items():
        for a in d["anims"]:
            allanims.setdefault(a["name"], []).append(a["length"])
    for name in ("Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge",
                 "Hover", "Fly"):
        ls = allanims.get(name, [0])
        rng = "%.2f" % ls[0] if max(ls) - min(ls) < 0.01 else "%.2f-%.2f" % (min(ls), max(ls))
        a = exs.get(name) or next(x for d in idx.values() for x in d["anims"] if x["name"] == name)
        w("| `%s` | %s | %s | %s | %s |" % (name, "yes" if a["loop"] else "no", a["priority"], rng, WHAT[name]))
    w("| `Attack1`, `Attack2` | no | Action | 0.55-0.95 | the attack set of the body's attack type (below) |")
    w("| `Attack3`, `AttackHeavy` | no | Action | 0.7 / 1.1 | Sword bodies only (Sentinel, Reaper) |")
    w("")
    w("Every attack has a wind-up, a fast strike and a recovery. Lengths are the same for every body of an attack type.\n")
    w("| Attack type | Animations | Markers |")
    w("|---|---|---|")
    for k, (txt, mk) in ATTACKS.items():
        w("| %s | %s | %s |" % (k, txt, mk))
    w("")
    w("### Markers\n")
    w("Times are in `MutantAnimIndex.lua` (`markers = { { name = \"Hit\", time = 0.31 } ... }`) and, in the rbxmx, "
      "as `KeyframeMarker`s (use `AnimationTrack:GetMarkerReachedSignal`).\n")
    w("- `Hit`: deal the damage now. Two `Hit`s (double snap, combo) mean split the damage.")
    w("- `Release`: spawn the projectile or beam now (Web, Spikes, Tongue reach). Spawn it at the attachment "
      "point given under Attachment points.")
    w("- `Step`: a front foot lands in `Walk` and `Run` (value = leg name). For dust puffs and footstep sounds.")
    w("- `Land`: touchdown in `Land`.\n")
    w("## How to play them (data player)\n")
    w("Each `MutantAnimData/<Body>.lua` returns:\n")
    w("```lua\n{ body = \"Wolf\", anims = {\n  Idle = { length = 2.4, loop = true, easing = \"Linear\", dt = 0.0667, "
      "n = 37, bones = {\n    Body = { q = { x,y,z,w, x,y,z,w, ... }, p = { x,y,z, x,y,z, ... } },\n"
      "    Head = { q = { ... } },   -- no p: this bone only turns\n  } },\n  ...\n} }\n```\n")
    w("- Key `i` (from 0) is at time `i * dt`; there are `n` keys from 0 to `length`. A loop's last key equals its "
      "first.")
    w("- Each key is the `Motor6D.Transform` of joint `Rig_<Bone>`: `CFrame.new(px, py, pz, qx, qy, qz, qw)`. "
      "Bones not in the list stay at identity. Frames are the walk kit frames (X = the creature's left, Y = up, "
      "Z = forward).")
    w("- Quaternions of neighbouring keys are already in the same hemisphere, so a plain lerp + normalise is safe.")
    w("- `easing = \"Constant\"` (Glitch only): snap to key `i`, no lerp (its jerky look).")
    w("- Ouroboros `Walk` and `Run`: the ring turns a full circle per loop, so the ring's last quaternion is the "
      "negative of its first. That is the same rotation; never lerp from the last key back to the first.\n")
    w("**Player, per mutant (client, `RunService.RenderStepped`, LOD0 only, i.e. under 120 studs):**\n")
    w("```lua\nlocal function sample(anim, bone, t, scale)\n"
      "\tlocal i = math.floor(t / anim.dt)\n"
      "\tif i >= anim.n - 1 then i, t = anim.n - 2, anim.length end\n"
      "\tlocal f = (anim.easing == \"Constant\") and 0 or math.clamp(t / anim.dt - i, 0, 1)\n"
      "\tlocal q, p = bone.q, bone.p\n"
      "\tlocal a, b = i * 4, (i + 1) * 4\n"
      "\tlocal qx = q[a+1] + (q[b+1] - q[a+1]) * f   -- same for qy, qz, qw\n"
      "\tlocal qy = q[a+2] + (q[b+2] - q[a+2]) * f\n"
      "\tlocal qz = q[a+3] + (q[b+3] - q[a+3]) * f\n"
      "\tlocal qw = q[a+4] + (q[b+4] - q[a+4]) * f\n"
      "\tlocal m = math.sqrt(qx*qx + qy*qy + qz*qz + qw*qw)\n"
      "\tlocal x, y, z = 0, 0, 0\n"
      "\tif p then\n"
      "\t\tlocal c, d = i * 3, (i + 1) * 3\n"
      "\t\tx = (p[c+1] + (p[d+1] - p[c+1]) * f) * scale   -- positions grow with the model\n"
      "\t\ty = (p[c+2] + (p[d+2] - p[c+2]) * f) * scale\n"
      "\t\tz = (p[c+3] + (p[d+3] - p[c+3]) * f) * scale\n"
      "\tend\n"
      "\treturn CFrame.new(x, y, z, qx / m, qy / m, qz / m, qw / m)\nend\n```\n")
    w("1. **Spawn:** set every joint to `Idle` at time 0 straight away (no blend), so a mutant never shows its "
      "rest pose (T-pose).")
    w("2. **Each frame:** advance the current track's time by `dt * rate` (loops: `t % length`; one-shots stop at "
      "`length`). For every joint: `cur = sample(...)` (identity if the bone is not in the animation).")
    w("3. **Blending (0.15 s):** when you switch animations, keep the old track running and fade: "
      "`Transform = old:Lerp(cur, alpha)` with `alpha` going 0 to 1 over 0.15 s (0.3 s into or out of "
      "`Walk`, `Run` and `Attack1` for Ouroboros, whose hub turns 90° in those). If a new switch comes mid-fade, "
      "freeze the blended pose as the new `old`.")
    w("4. **One-shots** (`Fidget`, `Jump`, `Land`, `Happy`, `Hit`, `Dodge`, attacks) go back to the movement "
      "loop when they end. `Death` holds its last key. Fire markers when the track time passes them.")
    w("5. **Outside LOD0** (over 120 studs) stop updating; at LOD1/LOD2 the model is the static mesh anyway.")
    w("6. **Scale:** the keys are for model scale 1. Multiply positions (`p`) and speeds by the mutant's scale; "
      "rotations need no change.")
    w("7. **Reduced Motion:** never play `Fidget` or `Happy` (stay in `Idle`); multiply positions by 0.5 in "
      "`Idle`, `Walk`, `Run`, `Hover` and `Fly` (smaller bob); keep the rest (they are short and show game "
      "state).\n")
    w("**Animations are in place.** The root never moves: the game moves the model. Lunges, charges and dodges move "
      "the body a little and bring it back. Flyers in combat (Owl, Bat, Phoenix, Thunderbird, Wyvern, Glasswing, "
      "Moonmoth) lift their body by `hoverHeight` inside `Hover`, `Fly`, `Hit`, `Dodge`, their attacks and the "
      "start of `Death` (which falls to the ground), so keep their root on the ground. They walk on the ground "
      "in the garden and as pets.\n")
    w("## Speed blending (Walk / Run)\n")
    w("- `walkSpeed` and `runSpeed` (studs/s, scale 1) are the ground speeds at which the feet do not slide at "
      "playback rate 1. Multiply both by the mutant's scale.")
    w("- `v` = the mutant's ground speed. `v < 0.1`: `Idle`. Start running when `v > 1.35 * walkSpeed`, go back to "
      "walking when `v < 1.2 * walkSpeed` (the gap stops flicker).")
    w("- Playback rate = `v / walkSpeed` in `Walk`, `v / runSpeed` in `Run`, clamped to 0.6-1.6.")
    w("- Walk to Run and back cross-fade over 0.15 s.")
    w("- Flyers and Swimmers in combat: `Hover` when slow, `Fly` when moving (rate 1, blend 0.15 s). Elsewhere "
      "(garden, following the player) they use `Idle`, `Walk` and `Run` like everyone else; Swimmers already "
      "float in those.\n")
    w("## Uploading the rbxmx instead\n")
    w("If you prefer real Roblox animations: drag `rbxmx/MutantAnims_<Body>.rbxmx` into Studio. It is a Folder "
      "with one `KeyframeSequence` per animation (named like the table above, `Loop` and `Priority` set, "
      "`KeyframeMarker`s in place). Right-click each one, Save to Roblox, and keep the ids in a table. Poses are "
      "named `Rig_<Bone>` like the walk kits, so they play through the same Motor6Ds with "
      "`Animator:LoadAnimation`. That is about %d uploads; the data player above needs none.\n"
      % sum(len(d["anims"]) for d in idx.values()))
    w("## Body types\n")
    types = {}
    for b, d in idx.items():
        types.setdefault(d["bodyType"], []).append(b)
    w("| Body type | Bodies | Extra animations |")
    w("|---|---|---|")
    for t, bs in types.items():
        extra = "Hover, Fly" if t in ("Flyer", "Swimmer") else "-"
        w("| %s (%d) | %s | %s |" % (t, len(bs), ", ".join(bs), extra))
    w("")
    w("### Every body\n")
    w("| Body | Family | Type | Attack | walkSpeed | runSpeed | hoverHeight | Anims | Data KB | Notes |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    notes = {
        "Ouroboros": "hub turned 90° in Walk, Run, Attack1: fade 0.3 s",
        "Glitch": "Constant easing (jerky on purpose), 12 keys/s",
        "Sentinel": "Sword: needs Prop_Sentinel_Blade on ArmR",
        "Reaper": "Sword: swings its own scythe (the arm in weaponArm)",
        "Cobra": "Death: slumps sideways, head flops down",
        "Worm": "Death: slumps sideways, head flops down",
        "Leviathan": "Death: slumps sideways, head flops down",
        "Jellyfish": "Death: sinks, tentacles splay",
        "Kraken": "Death: sinks, tentacles splay",
    }
    for b, d in idx.items():
        w("| %s | %s | %s | %s | %.2f | %.2f | %s | %d | %.0f | %s |" % (
            b, d["family"], d["bodyType"], d["attack"], d["walkSpeed"], d["runSpeed"],
            ("%.2f" % d["hoverHeight"]) if d["hoverHeight"] else "-", len(d["anims"]),
            kb(os.path.join(out, "data", "MutantAnimData", b + ".lua")), notes.get(b, "")))
    w("")
    w("## Attachment points\n")
    w("`MutantAttachPoints.lua` (and `attach_points.json`) give, per body, points on the rig for VFX, projectiles "
      "and hit effects. Each is `{ bone = \"Head\", offset = { x, y, z }, rest = { x, y, z } }`: put an "
      "`Attachment` in the joint part `Rig_<bone>` with `Position = Vector3.new(offset) * scale`. It then moves "
      "with the animation. `rest` is the same point from the model origin in the rest pose. Frame: X = left, "
      "Y = up, Z = forward, studs at scale 1.\n")
    w("| Point | Where | Use |")
    w("|---|---|---|")
    w("| `Mouth` | front of the head, a little low | bite, spit, Tongue and Web `Release` |")
    w("| `HeadTop` | top of the head | name tag, status icons, stun stars |")
    w("| `Chest` | front half of the body | Electric charge, Spikes `Release` (with `TailTip` for tail volleys) |")
    w("| `HitCentre` | middle of the whole body | where hits land: damage numbers, hit sparks, homing target |")
    w("| `TailTip` | tip of the last tail piece (bodies with a tail) | tail whip trails |")
    w("| `ClawL`, `ClawR` | tips of the arms or front feet (if any) | claw swipe trails, Pincer snaps |")
    w("| `Stinger` | Scorpion, Hornet, Manticore | sting VFX, poison |")
    w("| `Spinner` | Spider, Orbweaver: back of the abdomen | alt web origin |")
    w("| `FeetCentre` | on the ground under the feet (bone `Root`) | dust, landing rings, shadow, slam shockwave |")
    w("| `WeaponGrip` | Sentinel, Reaper: the hand that holds the weapon | blade weld, sword trail start |")
    w("| `WeaponTip` | Reaper: the scythe tip | sword trail end |")
    w("")
    w("Note: Web, Tongue and Spikes `Release` should spawn at `Mouth` (Web, Tongue) or `Chest` / `TailTip` "
      "(Spikes: Porcupine and Shardback from `Chest`, Manticore from `Stinger`).\n")
    w("## Sentinel's blade\n")
    w("`Prop_Sentinel_Blade.fbx`: an armoured energy blade, 3.3 studs from grip to tip, Titan colours with a "
      "NeonCyan edge (`__Neon_NeonCyan`). Like the weapons, the grip is at the origin and the blade points "
      "forward, -Z in Roblox. It has three parts: the blade, its neon edge and a tiny `Grip` marker cube at the "
      "grip.\n")
    w("1. Weld the blade and the neon part to `Grip` (WeldConstraint), make `Grip` invisible, all massless and "
      "CanCollide off.")
    w("2. Add a `Weld` (or `Motor6D`): `Part0 = Rig_ArmR` (Sentinel's right arm joint part), `Part1 = Grip`, "
      "`C0 = CFrame.new(WeaponGrip.offset * scale) * CFrame.Angles(math.rad(-35), math.pi, 0)`, `C1 = identity`. "
      "The half turn is there because the joint parts face +Z forward and the mesh faces -Z; the -35° raises the "
      "tip so the blade is held ready instead of dragging on the floor (the previews use exactly this).")
    w("3. Show it while Sentinel fights (it rides the arm through `Attack1-3` and `AttackHeavy`), hide it in the "
      "garden if you like.\n")
    w("## Checks done\n")
    w("Each body was built in Blender with the walk rig and every animation sampled through the same joint maths as "
      "the walks. `checks.json` has, per animation: the fastest joint turn (degrees per second), how far the "
      "lowest point goes under the ground, for loops the gap between the first and last key (all 0), and for "
      "`Death` the final height (all on the ground). Key poses were rendered and looked at (see `previews/`).\n")
    w("Known limits:\n")
    w("- The pieces are rigid (like the walk rigs), so squash and stretch is shown by crouching and bending, not "
      "by scaling meshes.")
    w("- Toe tips of rigid shins dip a little into the ground at the back of a stride, as in the v0.4 walks "
      "(worst in tall upright walkers like Worldroot and Sentinel, about 0.3-0.4 studs). Idle has no dip.")
    w("- Glitch's low head dips up to about 0.35 studs into the ground at one moment of `Run` (0.19 in its v0.4 "
      "walk); its jerky Constant easing hides most of it.")
    w("- Squash moments (`Land`, `Dodge`) of heavy bodies (Worldroot, Shardback, Manticore, Cerberus) can dip a "
      "toe 0.2-0.3 studs for a frame or two.")
    w("- The preview clips use a quick flat-shaded renderer (Cycles with one shared thread was too slow for 4,000 "
      "frames); the contact sheets are Cycles renders.")
    w("- The animations were checked in Blender, not yet inside Roblox.")
    with open(os.path.join(out, "ANIMATIONS.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("wrote ANIMATIONS.md", len(L), "lines")


if __name__ == "__main__":
    main()
