"""Build Animations/Spec/Creatures.md and Animations/Creatures/CreatureAnimEvents.lua from meta/*.json.
Run with the normal python3:  python3 _Source/animation/creatures/write_spec.py"""
import json, os, glob
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets"
SPEC = os.path.join(ROOT, "Animations", "Spec", "Creatures.md")
LUA = os.path.join(ROOT, "Animations", "Creatures", "CreatureAnimEvents.lua")

metas = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "meta", "*.json")))]
metas.sort(key=lambda m: m["folder"])

CLS_DESC = {
    "biped": "Biped humanoid (R15 bone names; IK-planted feet)",
    "floating": "Floating spirit (R15 upper body, robe/tail hovers)",
    "quadruped": "Quadruped (Spine/Chest/Neck/Head/Tail + 4 IK legs; incl. multi-head, trunk, wings, chest doors)",
    "serpent": "Serpent / worm / leviathan (spine chain)",
    "bird": "Bird (1-bone wings)", "bat": "Winged flyer (3-segment wings)", "gargoyle": "Winged biped-crouch (arms + legs + wings)",
    "wader": "Wading bird (long 3-bone legs)", "moth": "Insect flyer (fore/hind wings)", "ray": "Sky ray (rippling wing pairs)",
    "whale": "Sky-whale (body/jaw/flukes)", "crab": "Crab / multi-leg (IK legs + claws)", "swarm": "Swarm (six rats in one rig)",
    "horseman": "Mounted rider (horse quadruped + R15 rider)", "towking": "Mechanical crawler (hydraulic arms, boom, wheels)",
    "loco": "Vehicle: locomotive (wheels, bell)", "carriage": "Vehicle: carriage (bogies)", "heart": "Construct: beating star core",
    "choir": "Multi-head colossus (8 heads, long arms)", "wisp": "Floating construct (orbit rings)", "drone": "Mechanical drone (fans, gun)",
    "hut": "Walking hut (chicken legs, IK)", "frog": "Small hopper", "rings": "Prop: glass ring puzzle", "harborclaw": "Prop: harbour crane claw",
    "trebuchet": "Prop: siege engine", "scales": "Prop: great balance", "orrery": "Prop: clockwork orrery",
}
ROLE_SET = {
    "monster": "Idle, Move, Attack1, Hit, Death",
    "boss": "Idle, Move, Attack1, Attack2, Special, Roar (intro), Hit, Death",
    "world_boss": "Idle, Move, Attack1, Attack2, Special, Roar (intro), Hit, Death",
    "npc": "Idle, Talk, Walk, Work (where a work loop fits)",
    "mission_enemy": "Idle, Move, Attack1 (+Act where the GDD needs one), Hit, Death",
    "companion": "Idle, Move, Attack1, Hit, Death",
    "figure": "Idle, Move (if it moves), Act (+Attack1/Hit/Death where it can fight or be destroyed)",
}
PRIO = {"Idle": "Idle", "Movement": "Movement", "Action": "Action"}


def roblox_priority(a):
    n = a["name"]
    if n == "Idle":
        return "Idle"
    if n in ("Move", "Walk"):
        return "Movement"
    if n == "Hit":
        return "Action2"
    if n == "Death":
        return "Action4"
    if n in ("Roar", "Special"):
        return "Action3"
    return "Action"


def ev_str(a):
    out = []
    for m in a["markers"]:
        out.append(f"{m['frame']}:{m['name']}")
    return ", ".join(out) if out else "-"


lines = []
w = lines.append
n_actions = sum(len(m["actions"]) for m in metas)
cls_count = Counter(m["cls"] for m in metas)
role_count = Counter(m["role"] for m in metas)
w("# AFTERSKY creature, boss, NPC and mission-figure animations")
w("")
w(f"Procedural animation set for **{len(metas)} rigged models** ({n_actions} actions, one FBX per action), generated in Blender 4.0 "
  "by `_Source/animation/creatures/` from each model's own FBX armature. Player (R15) animations live in `Animations/Data` and are "
  "not covered here.")
w("")
w("## Files")
w("")
w("```")
w("Animations/Creatures/<category>/<Asset>/<Asset>_<Action>.fbx    one action per file, armature only, 30 fps, baked every frame")
w("Animations/Creatures/<category>/<Asset>/<Asset>_Events.json     length, loop, telegraph window and event markers per action")
w("Animations/Creatures/CreatureAnimEvents.lua                       the same events for every rig as one Luau ModuleScript")
w("Animations/Previews/Creatures/<category>/<Asset>.png              filmstrip: Attack1 (Idle for NPCs, Act for props) at 6 key times")
w("_Source/animation/creatures/                                      generator scripts (re-run to regenerate)")
w("```")
w("")
w("`<category>` mirrors the model folders, e.g. `Monsters/Underway/Train_Ghoul/Train_Ghoul_Attack1.fbx`.")
w("")
w("Regenerate: `cd AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/animation/creatures/run_creatures.py -- all` "
  "(or `-- Name1,Name2`, `-- cls=quadruped`, `-- role=boss`), then `python3 _Source/animation/creatures/write_spec.py`. "
  "`AKA_WITH_MESH=1` also embeds the skinned mesh in every FBX if your Studio build insists on a mesh.")
w("")
w("## Conventions")
w("")
w("- **Export**: `apply_scale_options='FBX_SCALE_UNITS'`, `axis_forward='-Z'`, `axis_up='Y'`, `add_leaf_bones=False`, "
  "`primary_bone_axis='Y'`, `secondary_bone_axis='X'`, `armature_nodetype='NULL'`, `bake_anim=True` with only that action, 30 fps, "
  "start/end keyed. These match the model export, so the bone rest transforms in each animation FBX are identical to the model's.")
w("- **Rest pose**: each file is written while parked on a rest-pose key outside the exported range, so the FBX's default bone transforms "
  "equal the model's rest pose (an armature-only FBX has no bind pose). Verified by re-importing exported files into Blender together with the "
  "model FBX: same bone names, rest transforms equal to 1e-5 and identical poses when the imported action plays on the model's own armature "
  "(`_Source/animation/creatures/verify_roundtrip.py`). FBX header: TimeMode 30 fps, UnitScaleFactor 100 (same as the models), "
  "one AnimationStack per file whose LocalStop equals the clip length.")
w("- **Bones**: every bone of the rig is keyed on every frame (bones that do not move hold their rest pose), so a clip fully "
  "overrides lower-priority clips on that rig. Bone names are exactly the model's.")
w("- **In place**: no root travel. Game code moves the model. Lunges, pounces, charges and leaps move the body a little and return; "
  "for the long ones (charges, dashes, leaps, burrow, the train ram) move the root between the marker pairs listed "
  "(`ChargeStart`/`ChargeEnd`, `DashStart`/`DashEnd`, `Leap`/`Land`, `Submerged`...).")
w("- **Flyers** are animated at their model height (wings beat in place); gameplay sets their altitude.")
w("- **Axes**: motion is authored in a character frame (x = right, y = up, z = back, faces -z, same as the player FORMAT.md), "
  "then converted per bone using its rest head-to-tail direction and roll (`q_local = W^T R W`). Legs use analytic two-bone IK "
  "in that frame so feet stay planted while hips move; coiled/odd parts (serpent coils, crab legs, booms, wheels) rotate about axes "
  "derived from their own rest direction.")
w("")
w("## Combat timing (GDD 14: every attack has a telegraph that matches its power)")
w("")
w("Telegraph = from `TelegraphStart` (frame 0) until the strike begins. Base windows, then scaled up with creature size "
  "(`0.75 + 0.25 x size factor`, big things move slower):")
w("")
w("| Tier | Base telegraph | Used for |")
w("|---|---|---|")
w("| light | 0.32-0.35 s | small monsters (rats, paper shades, harpies, foxes) |")
w("| medium | 0.45 s | regular monsters |")
w("| heavy | 0.62-0.65 s | brutes, golems, heavy mission enemies |")
w("| boss | 0.85 s | boss Attack1 (+0.18 s hold at the top for humanoid overheads) |")
w("| boss2 | 1.05 s | boss Attack2 |")
w("| special | 1.5 s (+holds) | boss Specials: always the clearest, longest wind-up of the fight |")
w("| ultimate | 1.9 s | the King's Executioner's 'Pause' |")
w("")
w("Bosses telegraph big moves clearly: overhead slams and stomps **hold** at the top (`hold` easing), channels tremble, "
  "the Hollow Choir counts eight voices in, the Mirror Sphinx asks its riddle before the beam, the Crater Heart's beat accelerates.")
w("")
w("## Event markers")
w("")
w("FBX cannot carry Roblox KeyframeMarkers, so markers are delivered in `<Asset>_Events.json`, in `CreatureAnimEvents.lua` and in the "
  "tables below (as `frame:Name` at 30 fps; seconds = frame / 30).")
w("")
w("| Marker | Meaning |")
w("|---|---|")
for k, v in [("TelegraphStart", "wind-up begins (start the warning VFX / audio cue here)"), ("HitStart / HitEnd", "damage window: enable the hitbox between them (numbered variants for multi-hit moves)"),
             ("Release / Release1..3", "spawn the projectile, beam, gust or burst"), ("VFX_* / SFX_*", "effect and sound cues (Impact, Shockwave, Charge, Gust, Roar, Bell...)"),
             ("CameraShake", "big footfall or impact"), ("Footstep", "foot plant in a locomotion loop"), ("IFrameStart / IFrameEnd", "invulnerable (leaps, burrow)"),
             ("ParryStart / ParryEnd", "counter window (Brass Automaton)"), ("GrabHold", "attach the grabbed player"), ("Summon", "spawn adds"),
             ("ChargeStart / ChargeEnd, DashStart / DashEnd, Leap / Land", "move the root here"), ("IntroStart / IntroEnd", "boss intro (Roar) bounds"),
             ("DeathStart / DeathGround / DeathEnd", "death: body hits the ground / clip end (despawn or ragdoll after)"),
             ("HitReact", "start of a hit reaction"), ("CoreExposed / CoreHidden, StunStart / StunEnd", "Mechanical Lion weak-point window"),
             ("RiddleAsk / RiddleAnswerWindow", "Mirror Sphinx riddle UI"), ("MountReady / MountWindowEnd", "mount seat live (wolf, elephant)")]:
    w(f"| `{k}` | {v} |")
w("")
w("## Importing into Roblox Studio and playing")
w("")
w("1. **Import the model** (File > Import 3D) with the rig kept (choose the custom rig option if asked), Scale Unit = Stud. "
  "If the imported rig faces backwards, rotate the model, not the animation: clips are bone-local and do not care about world facing.")
w("2. **Make it animatable**: give the model a PrimaryPart (the root MeshPart) and insert an `AnimationController` with an `Animator` "
  "inside it (or a `Humanoid` for the R15-named bipeds if you want Humanoid movement). Anchor only the root part for stationary NPCs/props.")
w("3. **Import a clip**: select the model, open Avatar > Animation Editor, then `...` > Import > **From FBX Animation**, and pick "
  "`<Asset>_<Action>.fbx`. The editor matches tracks to bones by name; all names match the model exactly.")
w("4. In the editor set **Looping** and **Priority** from the tables (Idle/Move loops; Idle priority Idle, Move/Walk Movement, attacks "
  "and acts Action, Special/Roar Action3, Hit Action2, Death Action4). Optionally add the markers as Animation Events "
  "(right-click the timeline at the listed frame > Add Animation Event) so `GetMarkerReachedSignal` works.")
w("5. **Publish** (`...` > Publish to Roblox) and put the AnimationId in an `Animation` object.")
w("")
w("```lua")
w("-- play a creature clip and sync its hitbox to the spec's events without Studio-side markers")
w("local Events = require(game.ReplicatedStorage.CreatureAnimEvents)   -- Animations/Creatures/CreatureAnimEvents.lua")
w("local animator = model.AnimationController.Animator")
w("local track = animator:LoadAnimation(model.Anims.Attack1)            -- an Animation with the published AnimationId")
w("track.Priority = Enum.AnimationPriority.Action")
w("track:Play(0.1)")
w("for _, ev in ipairs(Events.get(model.Name, \"Attack1\")) do            -- {t = seconds, name = \"HitStart\"}")
w("    task.delay(ev.t / track.Speed, function()")
w("        if track.IsPlaying then onCreatureEvent(model, ev.name) end   -- enable hitbox on HitStart, disable on HitEnd ...")
w("    end)")
w("end")
w("-- if you added the markers in the Animation Editor instead:")
w("track:GetMarkerReachedSignal(\"HitStart\"):Connect(function() hitbox.Enabled = true end)")
w("```")
w("")
w("- Fade/blend: 0.1-0.2 s fade for attacks, 0.3 s for Idle/Move swaps; play Hit on top of the current clip (higher priority) and let it fade out.")
w("- Scaling a model in Studio (e.g. the Chained Titan x2): use `Model:ScaleTo()` so bone translation keys scale with it.")
w("- Roblox bones cannot scale, so the Crater Heart's 'beat' is a jolt/twist; pulse its `_Glow` Size/Transparency in script on `SFX_Beat`.")
w("- Glow meshes (`_Glow`) follow their bones; fade them in script at `DeathGround`/`DeathEnd` and pulse them on `VFX_Charge` for big telegraphs.")
w("")
w("## Known issues and limits")
w("")
for k in [
    "Procedural, generic-quality motion: readable and weighted, but hand-keyed polish (secondary cloth, fingers, faces) is not included.",
    "Motions are relative to each model's rest pose. Rigs built in unusual rest poses (Chained Titan climbing, Atlas holding the globe, Rumpelstiltskin mid-dance, "
    "weapon-forward guards) keep that pose as their neutral; big swings use absolute arm targets so they still read.",
    "Skinning limits: some parts are rigid to a bone while the surrounding mesh is auto-weighted to the torso. The Hollow Choir's arms are damped to small motions "
    "(larger rotations tear the hand coils away from the arm tubes). The Star Eater's fins, chest and mid-tail bones, the Sky Ray's Tail2 and the Ice Wraith's WingL2/WingR2 "
    "have no vertices dominated by them, so those keys have little visible effect.",
    "Ring-posed serpents (Serpent of Chaos, World Serpent Echo) only rear from the neck end; the coils stretch a little between loops when they rise.",
    "The Headless Horseman's horse front legs fold elbow-style (joint back) because of the rig's rest bend.",
    "Rig weighting limits on two props: the Glass Ring Puzzle's base is skinned 1/3 to each ring bone (they share one pivot), so its Act uses small, "
    "balanced ring turns; the Forgotten Siege Engine's A-frame is largely skinned to the Arm bone, so the throwing arm only kicks ~10 degrees and the sling "
    "does the whipping. Re-weighting those parts to Root/Frame in the model would allow full turns (models were not modified here).",
    "Roblox bones cannot scale: the Crater Heart's beat is a jolt/twist; pulse its glow in script.",
    "Event markers are not embedded in the FBX (the format has no KeyframeMarkers): use the tables, `_Events.json` or `CreatureAnimEvents.lua`.",
    "Animation FBX files contain the armature only. If a Studio build insists on a mesh, regenerate with `AKA_WITH_MESH=1`.",
    "Flyers and floating spirits animate at model height; altitude, travel and root motion for charges/leaps/dashes are gameplay code.",
]:
    w(f"- {k}")
w("")
w("## Summary")
w("")
w("| Class | Rigs |")
w("|---|---|")
for c, k in sorted(cls_count.items(), key=lambda x: -x[1]):
    w(f"| {CLS_DESC.get(c, c)} | {k} |")
w("")
w("| Role | Rigs | Action set |")
w("|---|---|---|")
for r, k in sorted(role_count.items(), key=lambda x: -x[1]):
    w(f"| {r} | {k} | {ROLE_SET.get(r, '')} |")
w("")
w("## All rigs")
w("")
w("| Rig | Folder | Class | Role | Actions (seconds) |")
w("|---|---|---|---|---|")
for m in metas:
    acts = ", ".join(f"{a['name']} {a['length']:.2f}" for a in m["actions"])
    w(f"| {m['name']} | {os.path.dirname(m['folder'])} | {m['cls']} | {m['role']} | {acts} |")
w("")
w("## Per-rig action tables")
w("")
w("Columns: length in seconds (frames at 30 fps), loop, Roblox priority, telegraph window in seconds, events as `frame:Name`.")
cur_cat = None
for m in metas:
    cat = os.path.dirname(m["folder"])
    if cat != cur_cat:
        w("")
        w(f"### {cat}")
        cur_cat = cat
    w("")
    w(f"#### {m['name']}  ({m['cls']}, {m['role']})")
    if m.get("summary"):
        w("")
        w(m["summary"])
    w("")
    w(f"Preview: `{m['preview']}` ({m['preview_action']}).")
    w("")
    w("| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |")
    w("|---|---|---|---|---|---|---|")
    for a in m["actions"]:
        tele = f"{a['telegraph'][0]:.2f}-{a['telegraph'][1]:.2f}" if a.get("telegraph") else "-"
        notes = a["notes"].replace("|", "/")
        w(f"| {a['name']} | {a['length']:.2f} ({a['frames']}) | {'yes' if a['loop'] else 'no'} | {roblox_priority(a)} | {tele} | {ev_str(a)} | {notes} |")
os.makedirs(os.path.dirname(SPEC), exist_ok=True)
open(SPEC, "w").write("\n".join(lines) + "\n")

# Luau module
L = ["-- AFTERSKY creature animation events (generated by _Source/animation/creatures/write_spec.py)",
     "-- Events.get(assetName, actionName) -> { {t = seconds, name = \"HitStart\"}, ... }",
     "local Events = {}", "local DATA = {"]
for m in metas:
    L.append(f"\t[\"{m['name']}\"] = {{")
    for a in m["actions"]:
        evs = ", ".join(f"{{t={x['t']:.3f}, name=\"{x['name']}\"}}" for x in a["markers"])
        tele = f"{{{a['telegraph'][0]:.3f}, {a['telegraph'][1]:.3f}}}" if a.get("telegraph") else "nil"
        L.append(f"\t\t[\"{a['name']}\"] = {{length={a['length']:.3f}, loop={'true' if a['loop'] else 'false'}, telegraph={tele}, events={{{evs}}}}},")
    L.append("\t},")
L += ["}", "", "function Events.get(asset, action)", "\tlocal a = DATA[asset] and DATA[asset][action]", "\treturn a and a.events or {}", "end", "",
      "function Events.info(asset, action)", "\treturn DATA[asset] and DATA[asset][action]", "end", "", "Events.DATA = DATA", "return Events", ""]
open(LUA, "w").write("\n".join(L))
print(f"spec: {SPEC} ({len(metas)} rigs, {n_actions} actions); lua: {LUA}")
