# AFTERSKY creature, boss, NPC and mission-figure animations

Procedural animation set for **76 rigged models** (451 actions, one FBX per action), generated in Blender 4.0 by `_Source/animation/creatures/` from each model's own FBX armature. Player (R15) animations live in `Animations/Data` and are not covered here.

## Files

```
Animations/Creatures/<category>/<Asset>/<Asset>_<Action>.fbx    one action per file, armature only, 30 fps, baked every frame
Animations/Creatures/<category>/<Asset>/<Asset>_Events.json     length, loop, telegraph window and event markers per action
Animations/Creatures/CreatureAnimEvents.lua                       the same events for every rig as one Luau ModuleScript
Animations/Previews/Creatures/<category>/<Asset>.png              filmstrip: Attack1 (Idle for NPCs, Act for props) at 6 key times
_Source/animation/creatures/                                      generator scripts (re-run to regenerate)
```

`<category>` mirrors the model folders, e.g. `Monsters/Underway/Train_Ghoul/Train_Ghoul_Attack1.fbx`.

Regenerate: `cd AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup --python _Source/animation/creatures/run_creatures.py -- all` (or `-- Name1,Name2`, `-- cls=quadruped`, `-- role=boss`), then `python3 _Source/animation/creatures/write_spec.py`. `AKA_WITH_MESH=1` also embeds the skinned mesh in every FBX if your Studio build insists on a mesh.

## Conventions

- **Export**: `apply_scale_options='FBX_SCALE_UNITS'`, `axis_forward='-Z'`, `axis_up='Y'`, `add_leaf_bones=False`, `primary_bone_axis='Y'`, `secondary_bone_axis='X'`, `armature_nodetype='NULL'`, `bake_anim=True` with only that action, 30 fps, start/end keyed. These match the model export, so the bone rest transforms in each animation FBX are identical to the model's.
- **Bones**: every bone of the rig is keyed on every frame (bones that do not move hold their rest pose), so a clip fully overrides lower-priority clips on that rig. Bone names are exactly the model's.
- **In place**: no root travel. Game code moves the model. Lunges, pounces, charges and leaps move the body a little and return; for the long ones (charges, dashes, leaps, burrow, the train ram) move the root between the marker pairs listed (`ChargeStart`/`ChargeEnd`, `DashStart`/`DashEnd`, `Leap`/`Land`, `Submerged`...).
- **Flyers** are animated at their model height (wings beat in place); gameplay sets their altitude.
- **Axes**: motion is authored in a character frame (x = right, y = up, z = back, faces -z, same as the player FORMAT.md), then converted per bone using its rest head-to-tail direction and roll (`q_local = W^T R W`). Legs use analytic two-bone IK in that frame so feet stay planted while hips move; coiled/odd parts (serpent coils, crab legs, booms, wheels) rotate about axes derived from their own rest direction.

## Combat timing (GDD 14: every attack has a telegraph that matches its power)

Telegraph = from `TelegraphStart` (frame 0) until the strike begins. Base windows, then scaled up with creature size (`0.75 + 0.25 x size factor`, big things move slower):

| Tier | Base telegraph | Used for |
|---|---|---|
| light | 0.32-0.35 s | small monsters (rats, paper shades, harpies, foxes) |
| medium | 0.45 s | regular monsters |
| heavy | 0.62-0.65 s | brutes, golems, heavy mission enemies |
| boss | 0.85 s | boss Attack1 (+0.18 s hold at the top for humanoid overheads) |
| boss2 | 1.05 s | boss Attack2 |
| special | 1.5 s (+holds) | boss Specials: always the clearest, longest wind-up of the fight |
| ultimate | 1.9 s | the King's Executioner's 'Pause' |

Bosses telegraph big moves clearly: overhead slams and stomps **hold** at the top (`hold` easing), channels tremble, the Hollow Choir counts eight voices in, the Mirror Sphinx asks its riddle before the beam, the Crater Heart's beat accelerates.

## Event markers

FBX cannot carry Roblox KeyframeMarkers, so markers are delivered in `<Asset>_Events.json`, in `CreatureAnimEvents.lua` and in the tables below (as `frame:Name` at 30 fps; seconds = frame / 30).

| Marker | Meaning |
|---|---|
| `TelegraphStart` | wind-up begins (start the warning VFX / audio cue here) |
| `HitStart / HitEnd` | damage window: enable the hitbox between them (numbered variants for multi-hit moves) |
| `Release / Release1..3` | spawn the projectile, beam, gust or burst |
| `VFX_* / SFX_*` | effect and sound cues (Impact, Shockwave, Charge, Gust, Roar, Bell...) |
| `CameraShake` | big footfall or impact |
| `Footstep` | foot plant in a locomotion loop |
| `IFrameStart / IFrameEnd` | invulnerable (leaps, burrow) |
| `ParryStart / ParryEnd` | counter window (Brass Automaton) |
| `GrabHold` | attach the grabbed player |
| `Summon` | spawn adds |
| `ChargeStart / ChargeEnd, DashStart / DashEnd, Leap / Land` | move the root here |
| `IntroStart / IntroEnd` | boss intro (Roar) bounds |
| `DeathStart / DeathGround / DeathEnd` | death: body hits the ground / clip end (despawn or ragdoll after) |
| `HitReact` | start of a hit reaction |
| `CoreExposed / CoreHidden, StunStart / StunEnd` | Mechanical Lion weak-point window |
| `RiddleAsk / RiddleAnswerWindow` | Mirror Sphinx riddle UI |
| `MountReady / MountWindowEnd` | mount seat live (wolf, elephant) |

## Importing into Roblox Studio and playing

1. **Import the model** (File > Import 3D) with the rig kept (choose the custom rig option if asked), Scale Unit = Stud. If the imported rig faces backwards, rotate the model, not the animation: clips are bone-local and do not care about world facing.
2. **Make it animatable**: give the model a PrimaryPart (the root MeshPart) and insert an `AnimationController` with an `Animator` inside it (or a `Humanoid` for the R15-named bipeds if you want Humanoid movement). Anchor only the root part for stationary NPCs/props.
3. **Import a clip**: select the model, open Avatar > Animation Editor, then `...` > Import > **From FBX Animation**, and pick `<Asset>_<Action>.fbx`. The editor matches tracks to bones by name; all names match the model exactly.
4. In the editor set **Looping** and **Priority** from the tables (Idle/Move loops; Idle priority Idle, Move/Walk Movement, attacks and acts Action, Special/Roar Action3, Hit Action2, Death Action4). Optionally add the markers as Animation Events (right-click the timeline at the listed frame > Add Animation Event) so `GetMarkerReachedSignal` works.
5. **Publish** (`...` > Publish to Roblox) and put the AnimationId in an `Animation` object.

```lua
-- play a creature clip and sync its hitbox to the spec's events without Studio-side markers
local Events = require(game.ReplicatedStorage.CreatureAnimEvents)   -- Animations/Creatures/CreatureAnimEvents.lua
local animator = model.AnimationController.Animator
local track = animator:LoadAnimation(model.Anims.Attack1)            -- an Animation with the published AnimationId
track.Priority = Enum.AnimationPriority.Action
track:Play(0.1)
for _, ev in ipairs(Events.get(model.Name, "Attack1")) do            -- {t = seconds, name = "HitStart"}
    task.delay(ev.t / track.Speed, function()
        if track.IsPlaying then onCreatureEvent(model, ev.name) end   -- enable hitbox on HitStart, disable on HitEnd ...
    end)
end
-- if you added the markers in the Animation Editor instead:
track:GetMarkerReachedSignal("HitStart"):Connect(function() hitbox.Enabled = true end)
```

- Fade/blend: 0.1-0.2 s fade for attacks, 0.3 s for Idle/Move swaps; play Hit on top of the current clip (higher priority) and let it fade out.
- Scaling a model in Studio (e.g. the Chained Titan x2): use `Model:ScaleTo()` so bone translation keys scale with it.
- Roblox bones cannot scale, so the Crater Heart's 'beat' is a jolt/twist; pulse its `_Glow` Size/Transparency in script on `SFX_Beat`.
- Glow meshes (`_Glow`) follow their bones; fade them in script at `DeathGround`/`DeathEnd` and pulse them on `VFX_Charge` for big telegraphs.

## Summary

| Class | Rigs |
|---|---|
| Biped humanoid (R15 bone names; IK-planted feet) | 32 |
| Quadruped (Spine/Chest/Neck/Head/Tail + 4 IK legs; incl. multi-head, trunk, wings, chest doors) | 11 |
| Serpent / worm / leviathan (spine chain) | 4 |
| Bird (1-bone wings) | 3 |
| Crab / multi-leg (IK legs + claws) | 2 |
| Winged flyer (3-segment wings) | 2 |
| Walking hut (chicken legs, IK) | 1 |
| Small hopper | 1 |
| Mounted rider (horse quadruped + R15 rider) | 1 |
| Prop: great balance | 1 |
| Prop: glass ring puzzle | 1 |
| Prop: harbour crane claw | 1 |
| Prop: clockwork orrery | 1 |
| Prop: siege engine | 1 |
| Multi-head colossus (8 heads, long arms) | 1 |
| Mechanical crawler (hydraulic arms, boom, wheels) | 1 |
| Wading bird (long 3-bone legs) | 1 |
| Winged biped-crouch (arms + legs + wings) | 1 |
| Insect flyer (fore/hind wings) | 1 |
| Floating construct (orbit rings) | 1 |
| Sky ray (rippling wing pairs) | 1 |
| Sky-whale (body/jaw/flukes) | 1 |
| Mechanical drone (fans, gun) | 1 |
| Construct: beating star core | 1 |
| Vehicle: carriage (bogies) | 1 |
| Vehicle: locomotive (wheels, bell) | 1 |
| Swarm (six rats in one rig) | 1 |
| Floating spirit (R15 upper body, robe/tail hovers) | 1 |

| Role | Rigs | Action set |
|---|---|---|
| boss | 35 | Idle, Move, Attack1, Attack2, Special, Roar (intro), Hit, Death |
| figure | 17 | Idle, Move (if it moves), Act (+Attack1/Hit/Death where it can fight or be destroyed) |
| monster | 15 | Idle, Move, Attack1, Hit, Death |
| companion | 5 | Idle, Move, Attack1, Hit, Death |
| mission_enemy | 2 | Idle, Move, Attack1 (+Act where the GDD needs one), Hit, Death |
| world_boss | 1 | Idle, Move, Attack1, Attack2, Special, Roar (intro), Hit, Death |
| npc | 1 | Idle, Talk, Walk, Work (where a work loop fits) |

## All rigs

| Rig | Folder | Class | Role | Actions (seconds) |
|---|---|---|---|---|
| Anansi_Echo | Missions/Fable/Anansi | biped | boss | Idle 3.37, Move 1.47, Attack1 1.80, Attack2 3.17, Special 2.93, Roar 3.53, Hit 0.53, Death 2.10 |
| Baba_Yaga | Missions/Fable/Baba_Yaga | biped | boss | Idle 3.13, Move 1.47, Attack1 2.17, Attack2 2.53, Special 2.80, Roar 3.27, Hit 0.50, Death 1.97 |
| Hut_on_Chicken_Legs | Missions/Fable/Baba_Yaga | hut | figure | Idle 6.17, Move 2.47, Act 8.33 |
| Stepmother_Echo | Missions/Fable/Cinderella | biped | boss | Idle 3.43, Move 1.17, Attack1 1.80, Attack2 2.17, Special 2.97, Roar 3.60, Hit 0.53, Death 2.13 |
| Stepsister_Echo | Missions/Fable/Cinderella | biped | boss | Idle 3.30, Move 1.13, Attack1 1.77, Attack2 1.93, Special 3.07, Roar 3.47, Hit 0.50, Death 2.07 |
| Sibling_Echo | Missions/Fable/Hansel_and_Gretel | biped | companion | Idle 2.97, Move 0.60, Attack1 1.13, Hit 0.47, Death 1.83 |
| Witch_Echo | Missions/Fable/Hansel_and_Gretel | biped | boss | Idle 3.50, Move 1.63, Attack1 2.33, Attack2 2.00, Special 3.00, Roar 3.67, Hit 0.53, Death 2.20 |
| Bull_Headed_Forgotten | Missions/Fable/Icarus | biped | boss | Idle 4.03, Move 2.23, Attack1 2.57, Attack2 3.60, Special 4.37, Roar 4.23, Hit 0.63, Death 2.53 |
| Golden_Goose | Missions/Fable/Jack_and_the_Beanstalk | bird | figure | Idle 3.47, Move 0.87, Act 3.23 |
| The_Giant | Missions/Fable/Jack_and_the_Beanstalk | biped | boss | Idle 7.73, Move 4.20, Attack1 3.53, Attack2 3.67, Special 4.70, Roar 11.70, Hit 0.97, Death 3.87 |
| Drill_Myth_Engine | Missions/Fable/John_Henry | biped | boss | Idle 5.63, Move 2.50, Attack1 2.13, Attack2 3.27, Special 2.80, Roar 4.70, Hit 0.70, Death 3.37 |
| Traitor_Knight | Missions/Fable/King_Arthur | biped | boss | Idle 3.40, Move 1.07, Attack1 1.77, Attack2 3.20, Special 3.47, Roar 3.57, Hit 0.53, Death 2.13 |
| Medusa_Echo | Missions/Fable/Medusa | biped | boss | Idle 3.60, Move 1.23, Attack1 1.87, Attack2 2.23, Special 4.23, Roar 3.77, Hit 0.57, Death 2.23 |
| Momotaro_Dog | Missions/Fable/Momotaro | quadruped | companion | Idle 2.63, Move 0.47, Attack1 1.10, Hit 0.40, Death 1.70 |
| Momotaro_Monkey | Missions/Fable/Momotaro | biped | companion | Idle 2.57, Move 0.63, Attack1 1.03, Hit 0.40, Death 1.60 |
| Momotaro_Pheasant | Missions/Fable/Momotaro | bird | companion | Idle 2.87, Move 0.43, Attack1 1.40, Hit 0.43, Death 1.97 |
| Ogre_King | Missions/Fable/Momotaro | biped | boss | Idle 4.40, Move 2.43, Attack1 2.73, Attack2 2.30, Special 3.70, Roar 4.63, Hit 0.70, Death 2.77 |
| Ninepin_Crew_Ghost | Missions/Fable/Rip_Van_Winkle | biped | mission_enemy | Idle 3.30, Move 1.13, Attack1 1.37, Hit 0.53, Death 2.27 |
| Rumpelstiltskin | Missions/Fable/Rumpelstiltskin | biped | boss | Idle 2.87, Move 0.73, Attack1 1.60, Attack2 1.83, Special 2.63, Roar 3.00, Hit 0.47, Death 1.80 |
| Kings_Executioner | Missions/Fable/Scheherazade | biped | boss | Idle 3.90, Move 1.23, Attack1 2.77, Attack2 2.47, Special 4.00, Roar 4.10, Hit 0.60, Death 2.43 |
| Sleeping_Forgotten_King | Missions/Fable/Scheherazade | biped | figure | Idle 4.40, Act 3.43 |
| The_Big_Bad_Wolf | Missions/Fable/The_Big_Bad_Wolf | quadruped | boss | Idle 3.93, Move 1.43, Attack1 2.00, Attack2 2.60, Special 4.10, Roar 3.80, Hit 0.57, Death 2.53 |
| Ashborn_Alpha | Missions/Fable/The_Boy_Who_Cried_Wolf | quadruped | boss | Idle 4.93, Move 1.83, Attack1 2.33, Attack2 3.10, Special 4.93, Roar 4.80, Hit 0.73, Death 3.20 |
| Ghost_Sheep | Missions/Fable/The_Boy_Who_Cried_Wolf | quadruped | figure | Idle 2.33, Move 0.43, Act 2.77, Hit 0.33, Death 1.53 |
| Great_Grey_Wolf | Missions/Fable/The_Firebird | quadruped | figure | Idle 4.37, Move 0.63, Act 4.60 |
| Kashchei_the_Deathless | Missions/Fable/The_Firebird | biped | boss | Idle 3.87, Move 1.20, Attack1 1.93, Attack2 2.33, Special 3.17, Roar 4.03, Hit 0.60, Death 2.40 |
| The_Firebird | Missions/Fable/The_Firebird | bird | figure | Idle 3.70, Move 0.87, Act 3.90 |
| Frog_Prince_Echo | Missions/Fable/The_Frog_Prince | biped | companion | Idle 3.30, Move 1.13, Attack1 1.33, Hit 0.53, Death 2.07 |
| The_Frog | Missions/Fable/The_Frog_Prince | frog | figure | Idle 2.00, Move 0.80, Act 1.00 |
| Well_Witch | Missions/Fable/The_Frog_Prince | biped | boss | Idle 3.40, Move 1.60, Attack1 1.97, Attack2 2.50, Special 2.93, Roar 3.57, Hit 0.53, Death 2.13 |
| The_Headless_Horseman | Missions/Fable/The_Headless_Horseman | horseman | boss | Idle 4.07, Move 0.60, Attack1 2.23, Attack2 2.97, Special 4.90, Roar 3.43, Hit 0.60, Death 2.63 |
| The_Unwritten_Rider | Missions/Fable/The_Headless_Horseman | biped | boss | Idle 3.50, Move 1.10, Attack1 1.80, Attack2 1.97, Special 3.00, Roar 3.67, Hit 0.53, Death 2.17 |
| Fox_Lantern_Bearer | Missions/Fable/The_Kitsune | biped | figure | Idle 4.23, Move 1.33, Act 5.30 |
| The_Kitsune | Missions/Fable/The_Kitsune | quadruped | boss | Idle 3.50, Move 0.63, Attack1 2.23, Attack2 2.30, Special 3.70, Roar 3.40, Hit 0.50, Death 2.27 |
| Grandmother_of_Light | Missions/Fable/The_Little_Match_Girl | biped | figure | Idle 3.60, Act 3.00 |
| The_Cold | Missions/Fable/The_Little_Match_Girl | biped | boss | Idle 3.90, Move 2.13, Attack1 1.97, Attack2 2.33, Special 4.07, Roar 4.07, Hit 0.60, Death 2.43 |
| The_Monkey_King | Missions/Fable/The_Monkey_King | biped | boss | Idle 3.57, Move 0.90, Attack1 1.80, Attack2 2.03, Special 3.83, Roar 3.73, Hit 0.57, Death 2.23 |
| Piper_Echo | Missions/Fable/The_Pied_Piper | biped | figure | Idle 3.50, Move 1.20, Act 2.17 |
| The_Debt | Missions/Fable/The_Pied_Piper | biped | boss | Idle 4.67, Move 2.07, Attack1 1.90, Attack2 2.87, Special 3.10, Roar 3.90, Hit 0.60, Death 2.33 |
| The_Taken | Missions/Fable/The_Pied_Piper | biped | figure | Idle 3.70, Move 1.27, Act 3.47 |
| The_Snow_Queen | Missions/Fable/The_Snow_Queen | biped | boss | Idle 3.57, Move 1.23, Attack1 2.03, Attack2 2.03, Special 3.03, Roar 3.73, Hit 0.57, Death 2.23 |
| Three_Headed_Hound | Missions/God_Tier/The_Lord_Below | quadruped | mission_enemy | Idle 4.43, Move 1.63, Attack1 1.90, Hit 0.67, Death 2.87 |
| Great_Scales | Missions/God_Tier/The_Weigher_of_Hearts | scales | figure | Idle 6.00, Act 8.00 |
| Glass_Ring_Puzzle | Missions/Historical/Archimedes | rings | figure | Idle 6.00, Act 4.50 |
| Harbor_Claw | Missions/Historical/Archimedes | harborclaw | figure | Idle 5.00, Act 5.60 |
| Giant_Asp | Missions/Historical/Cleopatra | serpent | boss | Idle 5.27, Move 2.10, Attack1 2.27, Attack2 2.60, Special 4.67, Roar 4.77, Hit 0.73, Death 3.43 |
| Clockwork_Orrery | Missions/Historical/Galileo | orrery | figure | Idle 30.00, Act 6.00 |
| War_Elephant_Echo | Missions/Historical/Hannibal | quadruped | figure | Idle 4.73, Move 0.87, Attack1 2.57, Act 5.03 |
| Forgotten_Siege_Engine | Missions/Historical/Joan_of_Arc | trebuchet | figure | Idle 4.00, Act 5.00, Hit 0.60, Death 2.50 |
| Ash_Crab | Monsters/Drowned_Coast | crab | monster | Idle 2.83, Move 0.87, Attack1 1.73, Hit 0.47, Death 2.10 |
| The_Deep_Crab_Queen | Monsters/Drowned_Coast | crab | boss | Idle 4.40, Move 1.33, Attack1 2.90, Attack2 2.93, Special 6.43, Roar 5.13, Hit 0.73, Death 3.23 |
| The_Hollow_Choir | Monsters/Endless_Descent | choir | boss | Idle 8.33, Move 6.67, Attack1 3.47, Attack2 4.57, Special 8.30, Roar 6.33, Hit 1.00, Death 6.33 |
| The_Ink_Leviathan | Monsters/Endless_Descent | serpent | boss | Idle 6.30, Move 2.53, Attack1 2.57, Attack2 3.03, Special 5.60, Roar 5.67, Hit 0.87, Death 4.10 |
| Captain_Hoarfrost | Monsters/Frostbound_Reach | biped | boss | Idle 5.40, Move 3.67, Attack1 2.37, Attack2 2.57, Special 4.30, Roar 5.67, Hit 0.83, Death 3.37 |
| Sand_Leviathan_Hatchling | Monsters/Glasslands | serpent | monster | Idle 4.20, Move 1.67, Attack1 1.53, Hit 0.57, Death 2.73 |
| The_Mirror_Sphinx | Monsters/Glasslands | quadruped | boss | Idle 6.23, Move 2.93, Attack1 2.83, Attack2 3.77, Special 9.17, Roar 6.07, Hit 0.93, Death 4.03 |
| Glass_Crow | Monsters/Graveyard_of_Trucks | bat | monster | Idle 3.60, Move 0.83, Attack1 1.77, Hit 0.57, Death 2.47 |
| The_Tow_King | Monsters/Graveyard_of_Trucks | towking | boss | Idle 3.47, Move 2.87, Attack1 2.93, Attack2 2.77, Special 6.27, Roar 5.47, Hit 0.73, Death 4.33 |
| Cable_Serpent | Monsters/Old_Babel | serpent | monster | Idle 3.93, Move 1.57, Attack1 1.47, Hit 0.53, Death 2.57 |
| Crane_Stalker | Monsters/Old_Babel | wader | monster | Idle 4.23, Move 2.13, Attack1 1.67, Hit 0.67, Death 2.93 |
| Spire_Gargoyle | Monsters/Old_Babel | gargoyle | monster | Idle 3.67, Move 0.87, Attack1 1.57, Hit 0.57, Death 2.50 |
| Barkback_Boar | Monsters/Rootwild | quadruped | monster | Idle 3.27, Move 0.60, Attack1 1.43, Hit 0.47, Death 2.10 |
| Lantern_Moth | Monsters/Rootwild | moth | monster | Idle 3.50, Move 2.70, Attack1 1.63, Hit 0.50, Death 2.20 |
| Thorn_Wolf | Monsters/Rootwild | quadruped | monster | Idle 3.50, Move 0.63, Attack1 1.83, Hit 0.50, Death 2.27 |
| Gravity_Wisp | Monsters/Skyfall_Isles | wisp | monster | Idle 4.00, Move 4.00, Attack1 1.63, Hit 0.50, Death 2.00 |
| Sky_Ray | Monsters/Skyfall_Isles | ray | monster | Idle 2.37, Move 1.60, Attack1 1.57, Hit 0.40, Death 1.73 |
| The_Star_Eater | Monsters/Skyfall_Isles | whale | boss | Idle 11.63, Move 9.70, Attack1 3.63, Attack2 4.33, Special 9.23, Roar 8.93, Hit 0.97, Death 7.77 |
| Myth_Engine_Drone | Monsters/The_Wound | drone | monster | Idle 2.00, Move 2.00, Attack1 1.73, Hit 0.50, Death 1.90 |
| The_Crater_Heart | Monsters/The_Wound | heart | boss | Idle 3.60, Move 2.40, Attack1 2.57, Attack2 2.60, Special 4.80, Roar 4.00, Hit 0.60, Death 4.50 |
| Echo_Bat | Monsters/Underway | bat | monster | Idle 0.87, Move 0.70, Attack1 1.87, Hit 0.47, Death 2.07 |
| The_Last_Train_Carriage | Monsters/Underway | carriage | boss | Idle 3.00, Move 1.20, Attack1 2.90, Attack2 2.73, Special 5.23, Roar 2.40, Hit 0.60, Death 3.20 |
| The_Last_Train_Locomotive | Monsters/Underway | loco | boss | Idle 2.00, Move 1.20, Attack1 2.97, Attack2 3.53, Special 5.93, Roar 2.90, Hit 0.60, Death 3.50 |
| Train_Ghoul | Monsters/Underway | biped | monster | Idle 3.13, Move 1.27, Attack1 1.27, Hit 0.50, Death 1.97 |
| Tunnel_Rat_Swarm | Monsters/Underway | swarm | monster | Idle 2.40, Move 1.20, Attack1 1.23, Hit 0.50, Death 2.00 |
| The_Cantor | Monsters/World_Bosses | floating | world_boss | Idle 5.60, Move 3.73, Attack1 2.53, Attack2 3.23, Special 3.73, Roar 5.20, Hit 0.77, Death 3.43 |
| Two_Hands_Ozzie | NPCs | biped | npc | Idle 3.20, Talk 3.97, Walk 1.10, Work 1.23 |

## Per-rig action tables

Columns: length in seconds (frames at 30 fps), loop, Roblox priority, telegraph window in seconds, events as `frame:Name`.

### Missions/Fable/Anansi

#### Anansi_Echo  (biped, boss)

Fable final trial: the trickster spider's echo.

Preview: `Animations/Previews/Creatures/Missions/Fable/Anansi/Anansi_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.37 (101) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 1.47 (44) | yes | Movement | - | 0:Footstep, 22:Footstep | Predatory low stalk, arms forward and ready. |
| Attack1 | 1.80 (54) | no | Action | 0.00-0.86 | 0:TelegraphStart, 27:HitStart, 33:HitEnd | Rears back with both arms raised (0.86s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 3.17 (95) | no | Action | 0.00-1.06 | 0:TelegraphStart, 33:HitStart, 39:HitEnd, 48:TelegraphStart2, 61:HitStart2, 66:HitEnd2 | Two-hit combo: wide sweep (1.06s telegraph) flowing straight into a rising overhead chop (second telegraph 0.37s after a 0.37s beat). Two separate hit windows. |
| Special | 2.93 (88) | no | Action3 | 0.00-1.62 | 0:TelegraphStart, 46:VFX_Charge, 51:CameraShake, 51:Release, 51:Summon | Web of Stories: Throws a hand to the sky and drives it down: web strands snare the arena. Raises one hand to the sky and holds (1.52s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Roar | 3.53 (106) | no | Action3 | - | 0:IntroStart, 33:CameraShake, 33:SFX_Roar, 106:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.10 (63) | no | Action4 | - | 0:DeathStart, 36:DeathGround, 63:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Baba_Yaga

#### Baba_Yaga  (biped, boss)

Fable final trial: the witch with her pestle.

Preview: `Animations/Previews/Creatures/Missions/Fable/Baba_Yaga/Baba_Yaga.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.13 (94) | yes | Idle | - | - | Hunched breathing loop. |
| Move | 1.47 (44) | yes | Movement | - | 0:Footstep, 22:Footstep | Limping walk favouring the left leg. |
| Attack1 | 2.17 (65) | no | Action | 0.00-1.02 | 0:TelegraphStart, 33:HitStart, 35:VFX_Impact, 37:HitEnd | Overhead smash: rises up and back with a step (1.02s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 2.53 (76) | no | Action | 0.00-1.29 | 0:TelegraphStart, 43:HitStart, 44:CameraShake, 44:VFX_Shockwave, 49:HitEnd | Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS (1.29s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave). |
| Special | 2.80 (84) | no | Action3 | 0.00-1.49 | 0:TelegraphStart, 13:VFX_Charge, 49:CameraShake, 49:HitStart, 49:Release, 58:HitEnd | Bone Curse: Crouches over the pestle, then flings a curse ring outward. Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable wind-up (1.49s telegraph), then releases an area burst (Release). |
| Roar | 3.27 (98) | no | Action3 | - | 0:IntroStart, 31:CameraShake, 31:SFX_Roar, 98:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 1.97 (59) | no | Action4 | - | 0:DeathStart, 34:DeathGround, 59:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Hut_on_Chicken_Legs  (hut, figure)

Wandering hut; turns and kneels when addressed.

Preview: `Animations/Previews/Creatures/Missions/Fable/Baba_Yaga/Hut_on_Chicken_Legs.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 6.17 (185) | yes | Idle | - | - | Idle: the hut shifts its weight from leg to leg, settling and creaking; now and then a foot scratches. |
| Move | 2.47 (74) | yes | Movement | - | 0:CameraShake, 0:Footstep, 37:Footstep | Chicken walk: high-stepping clawed strides, the whole hut bobbing and rolling. |
| Act | 8.33 (250) | no | Action | - | 0:TurnStart, 93:Kneeled, 185:Rising | 'Turn your front to me': (rotate the model to face the player in script during TurnStart..Kneeled) the hut folds its legs and kneels so the door is reachable, holds, then rises. |

### Missions/Fable/Cinderella

#### Stepmother_Echo  (biped, boss)

Cinderella final trial (one of three bosses).

Preview: `Animations/Previews/Creatures/Missions/Fable/Cinderella/Stepmother_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.43 (103) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 1.17 (35) | yes | Movement | - | 0:Footstep, 18:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 1.80 (54) | no | Action | 0.00-0.86 | 0:TelegraphStart, 27:HitStart, 33:HitEnd | Rears back with both arms raised (0.87s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 2.17 (65) | no | Action | 0.00-1.07 | 0:TelegraphStart, 16:VFX_Charge, 36:Release | Cast: draws both hands in to the chest, trembling with gathered light (1.07s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Special | 2.97 (89) | no | Action3 | 0.00-1.63 | 0:TelegraphStart, 46:VFX_Charge, 52:CameraShake, 52:Release, 52:Summon | Ash Chores: Points to the floor: ash brooms and buckets rise to attack. Raises one hand to the sky and holds (1.53s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Roar | 3.60 (108) | no | Action3 | - | 0:IntroStart, 34:CameraShake, 34:SFX_Roar, 108:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.13 (64) | no | Action4 | - | 0:DeathStart, 37:DeathGround, 64:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Stepsister_Echo  (biped, boss)

Cinderella final trial (two instances).

Preview: `Animations/Previews/Creatures/Missions/Fable/Cinderella/Stepsister_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.30 (99) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 1.13 (34) | yes | Movement | - | 0:Footstep, 17:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 1.77 (53) | no | Action | 0.00-0.86 | 0:TelegraphStart, 27:HitStart, 32:HitEnd | Rears back with both arms raised (0.86s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 1.93 (58) | no | Action | 0.00-1.06 | 0:TelegraphStart, 33:HitStart, 38:HitEnd | Chambers the right knee (1.06s telegraph) and snaps a front kick. |
| Special | 3.07 (92) | no | Action3 | 0.00-1.51 | 0:TelegraphStart, 45:HitStart, 45:VFX_SpinTrail, 62:HitEnd | Ballroom Twirl: A furious twirl in the ash-stained gown; spinning ring hitbox. Whirlwind: coils with arms/weapon out (1.51s telegraph), then spins 360 degrees; hitbox is a ring around the body. |
| Roar | 3.47 (104) | no | Action3 | - | 0:IntroStart, 32:CameraShake, 32:SFX_Roar, 104:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.07 (62) | no | Action4 | - | 0:DeathStart, 36:DeathGround, 62:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Hansel_and_Gretel

#### Sibling_Echo  (biped, companion)

Hansel/Gretel AI sibling companion.

Preview: `Animations/Previews/Creatures/Missions/Fable/Hansel_and_Gretel/Sibling_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.97 (89) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 0.60 (18) | yes | Movement | - | 0:Footstep, 9:Footstep | Run cycle with flight phase, leaning hard into the move. |
| Attack1 | 1.13 (34) | no | Action | 0.00-0.31 | 0:TelegraphStart, 11:HitStart, 14:VFX_Impact, 16:HitEnd | Wound-up straight punch: shoulder and hip coil back (0.31s telegraph), then the whole body drives the fist forward. |
| Hit | 0.47 (14) | no | Action2 | - | 0:HitReact | Stagger: snaps back from the blow and recovers. Additive-safe (Action priority). |
| Death | 1.83 (55) | no | Action4 | - | 0:DeathStart, 32:DeathGround, 55:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Witch_Echo  (biped, boss)

Hansel and Gretel final trial: near-sighted witch with her bread peel.

Preview: `Animations/Previews/Creatures/Missions/Fable/Hansel_and_Gretel/Witch_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Hunched breathing loop. |
| Move | 1.63 (49) | yes | Movement | - | 0:Footstep, 25:Footstep | Limping walk favouring the left leg. |
| Attack1 | 2.33 (70) | no | Action | 0.00-1.07 | 0:TelegraphStart, 34:HitStart, 36:VFX_Impact, 38:HitEnd | Overhead two-handed smash: rises up and back with a step (1.07s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 2.00 (60) | no | Action | 0.00-1.08 | 0:TelegraphStart, 34:HitStart, 39:HitEnd | Lunging thrust: draws the weapon/arm back and sinks the hips (1.08s telegraph), then drives straight forward with a long step. Narrow, long hitbox in front. |
| Special | 3.00 (90) | no | Action3 | 0.00-1.54 | 0:TelegraphStart, 14:VFX_Charge, 50:CameraShake, 50:HitStart, 50:Release, 60:HitEnd | Oven Heat: Gathers the oven's heat and breathes it out in a wave. Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable wind-up (1.54s telegraph), then releases an area burst (Release). |
| Roar | 3.67 (110) | no | Action3 | - | 0:IntroStart, 35:CameraShake, 35:SFX_Roar, 110:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.20 (66) | no | Action4 | - | 0:DeathStart, 38:DeathGround, 66:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Icarus

#### Bull_Headed_Forgotten  (biped, boss)

Icarus final trial: bull-headed Forgotten with a labrys.

Preview: `Animations/Previews/Creatures/Missions/Fable/Icarus/Bull_Headed_Forgotten.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.03 (121) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 2.23 (67) | yes | Movement | - | 0:Footstep, 34:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 2.57 (77) | no | Action | 0.00-1.13 | 0:TelegraphStart, 36:HitStart, 39:VFX_Impact, 41:HitEnd | Overhead smash: rises up and back with a step (1.13s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 3.60 (108) | no | Action | 0.00-1.12 | 0:TelegraphStart, 35:HitStart, 41:HitEnd, 52:TelegraphStart2, 68:HitStart2, 73:HitEnd2 | Two-hit combo: wide sweep (1.12s telegraph) flowing straight into a rising overhead chop (second telegraph 0.44s after a 0.44s beat). Two separate hit windows. |
| Special | 4.37 (131) | no | Action3 | 0.00-1.58 | 0:TelegraphStart, 19:SFX_Scrape, 40:SFX_Scrape, 47:ChargeStart, 47:HitStart, 100:ChargeEnd, 100:HitEnd | Labyrinth Charge: Paws the ground twice, head down, then rushes horns-first. Paws the ground twice with the head lowered (1.58s telegraph), then rushes horns-first (run cycle in place for 1.77s: game code drives the root forward between ChargeStart and ChargeEnd). |
| Roar | 4.23 (127) | no | Action3 | - | 0:IntroStart, 40:CameraShake, 40:SFX_Roar, 127:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.63 (19) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.53 (76) | no | Action4 | - | 0:DeathStart, 44:DeathGround, 76:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Jack_and_the_Beanstalk

#### Golden_Goose  (bird, figure)

Stealable treasure; lays golden eggs.

Preview: `Animations/Previews/Creatures/Missions/Fable/Jack_and_the_Beanstalk/Golden_Goose.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.47 (104) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 0.87 (26) | yes | Movement | - | 0:Footstep, 13:Footstep | Waddle: side-to-side rocking walk, neck pumping. |
| Act | 3.23 (97) | no | Action | - | 52:EggLaid | Squats, ruffles its wings and lays a golden egg (spawn it at EggLaid). |

#### The_Giant  (biped, boss)

Jack final boss: the cloud-castle giant who hunts by smell.

Preview: `Animations/Previews/Creatures/Missions/Fable/Jack_and_the_Beanstalk/The_Giant.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 7.73 (232) | yes | Idle | - | - | Deep, slow breathing; shoulders roll. |
| Move | 4.20 (126) | yes | Movement | - | 0:Footstep, 63:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 3.53 (106) | no | Action | 0.00-1.40 | 0:TelegraphStart, 44:HitStart, 47:CameraShake, 47:VFX_Impact, 51:HitEnd | Overhead smash: rises up and back with a step (1.40s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 3.67 (110) | no | Action | 0.00-1.68 | 0:TelegraphStart, 56:HitStart, 57:CameraShake, 57:VFX_Shockwave, 64:HitEnd | Lifts the right leg high and hangs there (1.68s telegraph), then stamps. Ground shockwave ring. |
| Special | 4.70 (141) | no | Action3 | 0.00-2.33 | 0:TelegraphStart, 75:HitStart, 77:CameraShake, 77:VFX_Shockwave, 86:HitEnd | Telegraph-Pole Smash: Both hands on the club, raised to the clouds, then a shockwave smash. Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS (2.33s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave). |
| Roar | 11.70 (351) | no | Action3 | - | 0:IntroStart, 32:SFX_Sniff, 73:SFX_Sniff, 113:SFX_Sniff, 218:CameraShake, 218:SFX_Roar, 351:IntroEnd | Intro: raises the head and sniffs the air three times (hunting by smell), then roars with arms wide. |
| Hit | 0.97 (29) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 3.87 (116) | no | Action4 | - | 0:DeathStart, 67:CameraShake, 67:DeathGround, 116:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/John_Henry

#### Drill_Myth_Engine  (biped, boss)

John Henry final trial: the steam drill rebuilt as a Myth Engine.

Preview: `Animations/Previews/Creatures/Missions/Fable/John_Henry/Drill_Myth_Engine.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 5.63 (169) | yes | Idle | - | - | Deep, slow breathing; shoulders roll. |
| Move | 2.50 (75) | yes | Movement | - | 0:Footstep, 37:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 2.13 (64) | no | Action | 0.00-0.94 | 0:TelegraphStart, 30:HitStart, 33:VFX_Impact, 36:HitEnd | Wound-up straight punch: shoulder and hip coil back (0.94s telegraph), then the whole body drives the fist forward. |
| Attack2 | 3.27 (98) | no | Action | 0.00-1.51 | 0:TelegraphStart, 50:HitStart, 51:CameraShake, 51:VFX_Shockwave, 58:HitEnd | Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS (1.51s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave). |
| Special | 2.80 (84) | no | Action3 | 0.00-1.65 | 0:TelegraphStart, 51:HitStart, 58:HitEnd | Drill Rush: Long wind-up, then drives the drill arm forward with its whole weight. Lunging thrust: draws the weapon/arm back and sinks the hips (1.65s telegraph), then drives straight forward with a long step. Narrow, long hitbox in front. |
| Roar | 4.70 (141) | no | Action3 | - | 0:IntroStart, 44:CameraShake, 44:SFX_Roar, 141:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.70 (21) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 3.37 (101) | no | Action4 | - | 0:DeathStart, 38:VFX_Crumble, 63:CameraShake, 63:DeathGround, 101:DeathEnd | Seizes, then the knees go and it collapses forward into a kneeling heap of parts (crumble VFX). |

### Missions/Fable/King_Arthur

#### Traitor_Knight  (biped, boss)

King Arthur final trial: wields your sword's dark twin.

Preview: `Animations/Previews/Creatures/Missions/Fable/King_Arthur/Traitor_Knight.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.40 (102) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 1.07 (32) | yes | Movement | - | 0:Footstep, 16:Footstep | Upright military march. |
| Attack1 | 1.77 (53) | no | Action | 0.00-0.86 | 0:TelegraphStart, 27:HitStart, 33:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (0.86s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Attack2 | 3.20 (96) | no | Action | 0.00-1.07 | 0:TelegraphStart, 33:HitStart, 39:HitEnd, 48:TelegraphStart2, 61:HitStart2, 66:HitEnd2 | Two-hit combo: wide sweep (1.07s telegraph) flowing straight into a rising overhead chop (second telegraph 0.37s after a 0.37s beat). Two separate hit windows. |
| Special | 3.47 (104) | no | Action3 | 0.00-1.52 | 0:TelegraphStart, 46:IFrameStart, 67:HitStart, 67:IFrameEnd, 69:CameraShake, 69:VFX_Shockwave, 73:HitEnd | Dark Twin Plunge: Leaps and drives the dark twin blade into the ground. Leap slam: deep crouch (1.52s telegraph), leaps ~3 rig-scaled studs up and crashes down weapon-first. Moves forward ~1.4 scaled studs in place; game code should tween the root toward the target during the air time. |
| Roar | 3.57 (107) | no | Action3 | - | 0:IntroStart, 33:CameraShake, 33:SFX_Roar, 107:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.13 (64) | no | Action4 | - | 0:DeathStart, 37:DeathGround, 64:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Medusa

#### Medusa_Echo  (biped, boss)

Medusa final trial: fought through the shield's reflection.

Preview: `Animations/Previews/Creatures/Missions/Fable/Medusa/Medusa_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.60 (108) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 1.23 (37) | yes | Movement | - | 0:Footstep, 19:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 1.87 (56) | no | Action | 0.00-0.88 | 0:TelegraphStart, 28:HitStart, 33:HitEnd | Rears back with both arms raised (0.88s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 2.23 (67) | no | Action | 0.00-1.08 | 0:TelegraphStart, 16:VFX_Charge, 37:Release | Cast: draws the hand in to the chest, trembling with gathered light (1.08s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Special | 4.23 (127) | no | Action3 | 0.00-1.55 | 0:TelegraphStart, 51:HitStart, 51:VFX_Gaze, 98:HitEnd | Petrifying Gaze: Bows, then snaps upright and stares; look away or be stone. Bows the head and draws the arms in (1.55s telegraph), then snaps upright and STARES for 1.6s (gaze/beam active between HitStart and HitEnd; looking at her during the window petrifies). |
| Roar | 3.77 (113) | no | Action3 | - | 0:IntroStart, 35:CameraShake, 35:SFX_Roar, 113:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.23 (67) | no | Action4 | - | 0:DeathStart, 39:DeathGround, 67:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Momotaro

#### Momotaro_Dog  (quadruped, companion)

Companion: tracks and bites.

Preview: `Animations/Previews/Creatures/Missions/Fable/Momotaro/Momotaro_Dog.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.63 (79) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.47 (14) | yes | Movement | - | 0:Footstep, 7:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 1.10 (33) | no | Action | 0.00-0.33 | 0:TelegraphStart, 12:HitStart, 15:SFX_Snap, 15:HitEnd | Bite: draws the head back with a snarl (0.33s telegraph), lunges and snaps. |
| Hit | 0.40 (12) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 1.70 (51) | no | Action4 | - | 0:DeathStart, 29:DeathGround, 51:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

#### Momotaro_Monkey  (biped, companion)

Companion: climbs, steals buffs.

Preview: `Animations/Previews/Creatures/Missions/Fable/Momotaro/Momotaro_Monkey.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.57 (77) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 0.63 (19) | yes | Movement | - | 0:Footstep, 10:Footstep | Bouncy skipping hop. |
| Attack1 | 1.03 (31) | no | Action | 0.00-0.30 | 0:TelegraphStart, 10:HitStart, 15:HitEnd | Rears back with both arms raised (0.30s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Hit | 0.40 (12) | no | Action2 | - | 0:HitReact | Stagger: snaps back from the blow and recovers. Additive-safe (Action priority). |
| Death | 1.60 (48) | no | Action4 | - | 0:DeathStart, 28:DeathGround, 48:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Momotaro_Pheasant  (bird, companion)

Companion: dive-pecks from above.

Preview: `Animations/Previews/Creatures/Missions/Fable/Momotaro/Momotaro_Pheasant.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.87 (86) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 0.43 (13) | yes | Movement | - | 0:SFX_Flap | Flight loop in place: full wingbeats (wings unfold from the folded rest), body pitched forward, legs tucked. |
| Attack1 | 1.40 (42) | no | Action | 0.00-0.34 | 0:TelegraphStart, 14:HitStart, 18:HitEnd | Dive: rears up with wings high (0.34s telegraph), then stoops forward beak first and strikes. |
| Hit | 0.43 (13) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 1.97 (59) | no | Action4 | - | 0:DeathStart, 32:DeathGround, 59:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding. |

#### Ogre_King  (biped, boss)

Momotaro final trial: the Ogre King in scrap armour.

Preview: `Animations/Previews/Creatures/Missions/Fable/Momotaro/Ogre_King.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.40 (132) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 2.43 (73) | yes | Movement | - | 0:Footstep, 37:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 2.73 (82) | no | Action | 0.00-1.18 | 0:TelegraphStart, 37:HitStart, 40:CameraShake, 40:VFX_Impact, 43:HitEnd | Overhead two-handed smash: rises up and back with a step (1.18s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 2.30 (69) | no | Action | 0.00-1.15 | 0:TelegraphStart, 36:HitStart, 42:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (1.15s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Special | 3.70 (111) | no | Action3 | 0.00-1.99 | 0:TelegraphStart, 64:HitStart, 66:CameraShake, 66:VFX_Shockwave, 72:HitEnd | Lamp-Post Quake: Two-handed lamp-post club slam with a shockwave. Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS (1.99s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave). |
| Roar | 4.63 (139) | no | Action3 | - | 0:IntroStart, 43:CameraShake, 43:SFX_Roar, 139:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.70 (21) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.77 (83) | no | Action4 | - | 0:DeathStart, 48:CameraShake, 48:DeathGround, 83:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Rip_Van_Winkle

#### Ninepin_Crew_Ghost  (biped, mission_enemy)

Rip Van Winkle: the ghostly ninepin crew bowls at the player.

Preview: `Animations/Previews/Creatures/Missions/Fable/Rip_Van_Winkle/Ninepin_Crew_Ghost.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.30 (99) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 1.13 (34) | yes | Movement | - | 0:Footstep, 17:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 1.37 (41) | no | Action | 0.00-0.45 | 0:TelegraphStart, 17:Release | Underhand bowl: winds the arm back with a step (0.45s telegraph); spawn the projectile on Release. |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Stagger: snaps back from the blow and recovers. Additive-safe (Action priority). |
| Death | 2.27 (68) | no | Action4 | - | 0:DeathStart, 8:SFX_Wail, 22:VFX_Dissolve, 68:DeathEnd | Convulses upright, then folds and sinks through the floor while dissolving (fade the mesh from VFX_Dissolve; despawn at DeathEnd). |

### Missions/Fable/Rumpelstiltskin

#### Rumpelstiltskin  (biped, boss)

Rumpelstiltskin final trial: a small Forgotten man mid-dance.

Preview: `Animations/Previews/Creatures/Missions/Fable/Rumpelstiltskin/Rumpelstiltskin.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.87 (86) | yes | Idle | - | - | Breathing loop with sudden Hollowed head/shoulder twitches. |
| Move | 0.73 (22) | yes | Movement | - | 0:Footstep, 11:Footstep | Bouncy skipping hop. |
| Attack1 | 1.60 (48) | no | Action | 0.00-0.83 | 0:TelegraphStart, 26:HitStart, 31:HitEnd | Chambers the right knee (0.83s telegraph) and snaps a front kick. |
| Attack2 | 1.83 (55) | no | Action | 0.00-1.02 | 0:TelegraphStart, 32:HitStart, 37:HitEnd | Rears back with both arms raised (1.02s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Special | 2.63 (79) | no | Action3 | 0.00-1.64 | 0:TelegraphStart, 54:HitStart, 55:CameraShake, 55:VFX_Shockwave, 58:HitEnd | Name Stamp: Stamps so hard he splits the floor (the tale's ending). Lifts the right leg high and hangs there (1.64s telegraph), then stamps. Ground shockwave ring. |
| Roar | 3.00 (90) | no | Action3 | - | 0:IntroStart, 28:CameraShake, 28:SFX_Roar, 90:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.47 (14) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 1.80 (54) | no | Action4 | - | 0:DeathStart, 31:DeathGround, 54:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/Scheherazade

#### Kings_Executioner  (biped, boss)

Scheherazade final trial: the story pauses before each killing blow.

Preview: `Animations/Previews/Creatures/Missions/Fable/Scheherazade/Kings_Executioner.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.90 (117) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 1.23 (37) | yes | Movement | - | 0:Footstep, 18:Footstep | Upright military march. |
| Attack1 | 2.77 (83) | no | Action | 0.00-1.39 | 0:TelegraphStart, 44:HitStart, 46:VFX_Impact, 48:HitEnd | Overhead two-handed smash: rises up and back with a step (1.39s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Attack2 | 2.47 (74) | no | Action | 0.00-1.44 | 0:TelegraphStart, 45:HitStart, 50:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (1.44s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Special | 4.00 (120) | no | Action3 | 0.00-2.61 | 0:TelegraphStart, 80:HitStart, 83:VFX_Impact, 85:HitEnd | The Pause: Raises the great scimitar and the story pauses: the longest hold in the game, then the killing blow. Overhead smash: rises up and back with a step (2.61s telegraph), chops down through the target and digs in, then recovers. |
| Roar | 4.10 (123) | no | Action3 | - | 0:IntroStart, 38:CameraShake, 38:SFX_Roar, 123:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.43 (73) | no | Action4 | - | 0:DeathStart, 42:DeathGround, 73:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Sleeping_Forgotten_King  (biped, figure)

Seated sleeping king; wakes each night to demand a story.

Preview: `Animations/Previews/Creatures/Missions/Fable/Scheherazade/Sleeping_Forgotten_King.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.40 (132) | yes | Idle | - | - | Asleep on the throne: chin on chest, slow deep breaths. |
| Act | 3.43 (103) | no | Action | - | 47:SFX_Wake | Wakes on the throne: head lifts from the chest, gestures with the right hand to demand a story. |

### Missions/Fable/The_Big_Bad_Wolf

#### The_Big_Bad_Wolf  (quadruped, boss)

Big Bad Wolf final boss; invisible hunt phase.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Big_Bad_Wolf/The_Big_Bad_Wolf.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.93 (118) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 1.43 (43) | yes | Movement | - | 0:Footstep, 22:Footstep | Walk cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 2.00 (60) | no | Action | 0.00-0.88 | 0:TelegraphStart, 29:HitStart, 33:SFX_Snap, 33:HitEnd | Bite: draws the head back with a snarl (0.88s telegraph), lunges and snaps. |
| Attack2 | 2.60 (78) | no | Action | 0.00-1.09 | 0:TelegraphStart, 33:Leap, 42:HitStart, 44:Land, 48:HitEnd | Pounce: sinks onto the haunches (1.09s telegraph), leaps forelegs-first ~0.9 hip-heights forward and bites on landing. In place: tween the root forward during Leap..Land. |
| Special | 4.10 (123) | no | Action3 | 0.00-1.56 | 0:TelegraphStart, 7:SFX_Inhale, 52:HitStart, 52:VFX_Gust, 92:HitEnd | Huff and Puff: Huge inhale, then a gale of breath that blows players back. Huff and Puff: rears the head back and swells the chest in a huge inhale (1.56s telegraph), then blasts a cone of wind for 1.5s (knockback; blows down straw/stick houses). |
| Roar | 3.80 (114) | no | Action3 | - | 0:IntroStart, 33:CameraShake, 33:SFX_Roar, 114:IntroEnd | Intro/roar: drops the head low, then rears the chest and roars at the sky, jaws wide, shaking. |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.53 (76) | no | Action4 | - | 0:DeathStart, 43:DeathGround, 76:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Missions/Fable/The_Boy_Who_Cried_Wolf

#### Ashborn_Alpha  (quadruped, boss)

Boy Who Cried Wolf final trial: truck-sized alpha.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Boy_Who_Cried_Wolf/Ashborn_Alpha.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.93 (148) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 1.83 (55) | yes | Movement | - | 0:Footstep, 27:Footstep | Walk cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 2.33 (70) | no | Action | 0.00-0.95 | 0:TelegraphStart, 32:HitStart, 36:SFX_Snap, 36:HitEnd | Bite: draws the head back with a snarl (0.95s telegraph), lunges and snaps. |
| Attack2 | 3.10 (93) | no | Action | 0.00-1.17 | 0:TelegraphStart, 35:Leap, 47:HitStart, 49:Land, 54:HitEnd | Pounce: sinks onto the haunches (1.17s telegraph), leaps forelegs-first ~0.9 hip-heights forward and bites on landing. In place: tween the root forward during Leap..Land. |
| Special | 4.93 (148) | no | Action3 | 0.00-1.17 | 0:TelegraphStart, 35:CameraShake, 35:SFX_Howl, 77:Summon | Pack Howl: Throws its head back and howls; the pack answers. Pack Howl: sits back, throws the head to the sky and howls (2.3s). The pack answers on Summon. |
| Roar | 4.80 (144) | no | Action3 | - | 0:IntroStart, 41:CameraShake, 41:SFX_Roar, 144:IntroEnd | Intro/roar: drops the head low, then rears the chest and roars at the sky, jaws wide, shaking. |
| Hit | 0.73 (22) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 3.20 (96) | no | Action4 | - | 0:DeathStart, 55:DeathGround, 96:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

#### Ghost_Sheep  (quadruped, figure)

Ghostly flock member (defend-the-flock).

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Boy_Who_Cried_Wolf/Ghost_Sheep.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.33 (70) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.43 (13) | yes | Movement | - | 0:Footstep, 6:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Act | 2.77 (83) | yes | Action | - | 21:SFX_Chew | Grazing loop: head down, nibbling. |
| Hit | 0.33 (10) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 1.53 (46) | no | Action4 | - | 0:DeathStart, 26:DeathGround, 46:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Missions/Fable/The_Firebird

#### Great_Grey_Wolf  (quadruped, figure)

Mount: carries the player across the Reach.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Firebird/Great_Grey_Wolf.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.37 (131) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.63 (19) | yes | Movement | - | 0:Footstep, 10:Footstep | Gallop (rotary) cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Act | 4.60 (138) | no | Action | - | 46:MountReady, 92:MountWindowEnd | Lowers itself (front knees fold) so the player can mount; holds; rises. Seat is live between MountReady and MountWindowEnd. |

#### Kashchei_the_Deathless  (biped, boss)

Firebird final trial: can't die while the needle is whole.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Firebird/Kashchei_the_Deathless.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.87 (116) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 1.20 (36) | yes | Movement | - | 0:Footstep, 18:Footstep | Upright military march. |
| Attack1 | 1.93 (58) | no | Action | 0.00-0.89 | 0:TelegraphStart, 28:HitStart, 34:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (0.89s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Attack2 | 2.33 (70) | no | Action | 0.00-1.10 | 0:TelegraphStart, 17:VFX_Charge, 38:Release | Cast: draws both hands in to the chest, trembling with gathered light (1.10s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Special | 3.17 (95) | no | Action3 | 0.00-1.70 | 0:TelegraphStart, 47:VFX_Charge, 53:CameraShake, 53:Release, 53:Summon | Deathless Rise: Raises a hand: fallen Forgotten rise again to fight. Raises one hand to the sky and holds (1.58s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Roar | 4.03 (121) | no | Action3 | - | 0:IntroStart, 38:CameraShake, 38:SFX_Roar, 121:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.40 (72) | no | Action4 | - | 0:DeathStart, 42:DeathGround, 72:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### The_Firebird  (bird, figure)

Lands in the orchard on the third night.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Firebird/The_Firebird.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.70 (111) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 0.87 (26) | yes | Movement | - | 0:SFX_Flap | Flight loop in place: full wingbeats, body pitched forward, legs tucked. |
| Act | 3.90 (117) | no | Action | - | 28:VFX_Flare | Spreads its burning wings wide and holds them up, feathers shimmering. |

### Missions/Fable/The_Frog_Prince

#### Frog_Prince_Echo  (biped, companion)

Ally echo: fights beside the player.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Frog_Prince/Frog_Prince_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.30 (99) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 1.13 (34) | yes | Movement | - | 0:Footstep, 17:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 1.33 (40) | no | Action | 0.00-0.45 | 0:TelegraphStart, 15:HitStart, 20:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (0.45s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Stagger: snaps back from the blow and recovers. Additive-safe (Action priority). |
| Death | 2.07 (62) | no | Action4 | - | 0:DeathStart, 36:DeathGround, 62:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### The_Frog  (frog, figure)

Carried frog; thrown at the wall to break the curse.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Frog_Prince/The_Frog.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.00 (60) | yes | Idle | - | - | Idle: throat pulsing, occasional blink-bob. |
| Move | 0.80 (24) | yes | Movement | - | 0:HopStart, 20:Land | Hop loop: crouch, spring with the hind legs, land. |
| Act | 1.00 (30) | yes | Action | - | - | Struggle while carried: all four legs kicking, body twisting. |

#### Well_Witch  (biped, boss)

Frog Prince final trial: the drowned witch.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Frog_Prince/Well_Witch.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.40 (102) | yes | Idle | - | - | Hunched breathing loop. |
| Move | 1.60 (48) | yes | Movement | - | 0:Footstep, 24:Footstep | Limping walk favouring the left leg. |
| Attack1 | 1.97 (59) | no | Action | 0.00-0.86 | 0:TelegraphStart, 13:VFX_Charge, 30:Release | Cast: draws both hands in to the chest, trembling with gathered light (0.86s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Attack2 | 2.50 (75) | no | Action | 0.00-1.26 | 0:TelegraphStart, 40:HitStart, 42:VFX_Impact, 44:HitEnd | Overhead smash: rises up and back with a step (1.26s telegraph, held at the top), chops down through the target and digs in, then recovers. |
| Special | 2.93 (88) | no | Action3 | 0.00-1.63 | 0:TelegraphStart, 46:VFX_Charge, 51:CameraShake, 51:Release, 51:Summon | Drowning Call: Raises the driftwood staff; well-water hands rise around the player. Raises one hand to the sky and holds (1.52s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Roar | 3.57 (107) | no | Action3 | - | 0:IntroStart, 33:CameraShake, 33:SFX_Roar, 107:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.13 (64) | no | Action4 | - | 0:DeathStart, 37:DeathGround, 64:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/The_Headless_Horseman

#### The_Headless_Horseman  (horseman, boss)

Headless Horseman: mounted boss (horse + rider rig).

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Headless_Horseman/The_Headless_Horseman.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.07 (122) | yes | Idle | - | - | Idle: the horse breathes and paws, the headless rider turns slowly in the saddle as if looking. |
| Move | 0.60 (18) | yes | Movement | - | 0:Footstep, 9:Footstep | Gallop: rotary gallop in place; the rider leans forward and rides the rhythm, reins in the left hand. |
| Attack1 | 2.23 (67) | no | Action | 0.00-0.89 | 0:TelegraphStart, 28:HitStart, 33:HitEnd | Saddle sweep: the rider twists back with the blade high (0.89s telegraph), then cuts a wide low arc from horseback. |
| Attack2 | 2.97 (89) | no | Action | 0.00-1.46 | 0:TelegraphStart, 48:HitStart, 50:CameraShake, 50:VFX_Shockwave, 55:HitEnd | Trample: rears up on the hind legs, forelegs pawing the air, and hangs at the top (1.46s telegraph), then slams both forefeet down. Shockwave ring at impact. |
| Special | 4.90 (147) | no | Action3 | 0.00-1.67 | 0:TelegraphStart, 20:SFX_Scrape, 41:SFX_Scrape, 50:ChargeStart, 50:HitStart, 107:ChargeEnd, 116:HitEnd | Midnight Charge: Midnight Charge: lowers the head and paws the ground twice (1.67s telegraph), then gallops in place for 1.91s (game code drives the root between ChargeStart and ChargeEnd) and finishes with an upward toss. The rider holds the blade high throughout. |
| Roar | 3.43 (103) | no | Action3 | - | 0:IntroStart, 15:SFX_Neigh, 103:IntroEnd | Intro: the horse rears and screams while the rider lifts the blade to the moon, then crashes down. |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.63 (79) | no | Action4 | - | 0:DeathStart, 45:DeathGround, 79:DeathEnd | Death: the horse buckles and rolls onto its side; the rider slumps with it and the ink unravels (VFX). |

#### The_Unwritten_Rider  (biped, boss)

Headless Horseman final trial: the first Unwritten players meet.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Headless_Horseman/The_Unwritten_Rider.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 1.10 (33) | yes | Movement | - | 0:Footstep, 16:Footstep | Upright military march. |
| Attack1 | 1.80 (54) | no | Action | 0.00-0.87 | 0:TelegraphStart, 27:HitStart, 33:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (0.87s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Attack2 | 1.97 (59) | no | Action | 0.00-1.07 | 0:TelegraphStart, 34:HitStart, 39:HitEnd | Lunging thrust: draws the weapon/arm back and sinks the hips (1.07s telegraph), then drives straight forward with a long step. Narrow, long hitbox in front. |
| Special | 3.00 (90) | no | Action3 | 0.00-1.53 | 0:TelegraphStart, 14:VFX_Charge, 50:CameraShake, 50:HitStart, 50:Release, 60:HitEnd | Unwriting: Draws ink from the void where its head should be and bursts it outward. Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable wind-up (1.53s telegraph), then releases an area burst (Release). |
| Roar | 3.67 (110) | no | Action3 | - | 0:IntroStart, 34:CameraShake, 34:SFX_Roar, 110:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.17 (65) | no | Action4 | - | 0:DeathStart, 38:DeathGround, 65:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/The_Kitsune

#### Fox_Lantern_Bearer  (biped, figure)

Fox lantern wedding procession.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Kitsune/Fox_Lantern_Bearer.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.23 (127) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 1.33 (40) | yes | Movement | - | 0:Footstep, 20:Footstep | Upright military march. |
| Act | 5.30 (159) | no | Action | - | 56:LookBack | Procession beat: pauses, turns head and shoulders to look back over the left shoulder, holds, then faces front again. |

#### The_Kitsune  (quadruped, boss)

Kitsune true form (the shadow with tails).

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Kitsune/The_Kitsune.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.63 (19) | yes | Movement | - | 0:Footstep, 10:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 2.23 (67) | no | Action | 0.00-0.86 | 0:TelegraphStart, 26:Leap, 34:HitStart, 36:Land, 39:HitEnd | Pounce: sinks onto the haunches (0.86s telegraph), leaps forelegs-first ~0.9 hip-heights forward and bites on landing. In place: tween the root forward during Leap..Land. |
| Attack2 | 2.30 (69) | no | Action | 0.00-1.06 | 0:TelegraphStart, 34:HitStart, 40:HitEnd | Tail lash: crouches and fans the tails low (1.06s telegraph), then whips them up and over its back to strike in front. |
| Special | 3.70 (111) | no | Action3 | 0.00-1.51 | 0:TelegraphStart, 18:VFX_Charge, 49:Release | Nine-Tail Foxfire: Fans all nine tails and releases foxfire. Nine-Tail Foxfire: crouches and fans all nine tails into a trembling crown (1.51s telegraph), then flares them: foxfire on Release. |
| Roar | 3.40 (102) | no | Action3 | - | 0:IntroStart, 29:CameraShake, 29:SFX_Roar, 102:IntroEnd | Intro/roar: drops the head low, then rears the chest and roars at the sky, jaws wide, shaking. |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.27 (68) | no | Action4 | - | 0:DeathStart, 39:DeathGround, 68:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Missions/Fable/The_Little_Match_Girl

#### Grandmother_of_Light  (biped, figure)

Vision reaching out a hand of light.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Little_Match_Girl/Grandmother_of_Light.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.60 (108) | yes | Idle | - | - | Hovering bob with drifting arms and trailing robe/tail. |
| Act | 3.00 (90) | yes | Action | - | - | Reaches out a hand, palm up, and holds it there gently (loop). |

#### The_Cold  (biped, boss)

Little Match Girl final trial: a blizzard in the shape of a person.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Little_Match_Girl/The_Cold.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.90 (117) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 2.13 (64) | yes | Movement | - | 0:Footstep, 32:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 1.97 (59) | no | Action | 0.00-0.90 | 0:TelegraphStart, 28:HitStart, 34:HitEnd | Rears back with both arms raised (0.90s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 2.33 (70) | no | Action | 0.00-1.11 | 0:TelegraphStart, 17:VFX_Charge, 38:Release | Cast: draws both hands in to the chest, trembling with gathered light (1.11s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Special | 4.07 (122) | no | Action3 | 0.00-1.58 | 0:TelegraphStart, 47:HitStart, 47:VFX_SpinTrail, 87:HitEnd | Blizzard: Becomes the storm: a double whirl that pulls the snow into a ring. Whirlwind: coils with arms/weapon out (1.58s telegraph), then spins 720 degrees; hitbox is a ring around the body. |
| Roar | 4.07 (122) | no | Action3 | - | 0:IntroStart, 38:CameraShake, 38:SFX_Roar, 122:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.43 (73) | no | Action4 | - | 0:DeathStart, 42:DeathGround, 73:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/The_Monkey_King

#### The_Monkey_King  (biped, boss)

Monkey King final trial.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Monkey_King/The_Monkey_King.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.57 (107) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 0.90 (27) | yes | Movement | - | 0:Footstep, 13:Footstep | Bouncy skipping hop. |
| Attack1 | 1.80 (54) | no | Action | 0.00-0.87 | 0:TelegraphStart, 28:HitStart, 33:HitEnd | Lunging thrust: draws the weapon/arm back and sinks the hips (0.87s telegraph), then drives straight forward with a long step. Narrow, long hitbox in front. |
| Attack2 | 2.03 (61) | no | Action | 0.00-1.08 | 0:TelegraphStart, 34:HitStart, 39:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (1.08s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Special | 3.83 (115) | no | Action3 | 0.00-1.54 | 0:TelegraphStart, 46:HitStart, 46:VFX_SpinTrail, 83:HitEnd | Ruyi Sweep: Extends the staff (40 studs) and sweeps twice around. Whirlwind: coils with arms/weapon out (1.54s telegraph), then spins 720 degrees; hitbox is a ring around the body. |
| Roar | 3.73 (112) | no | Action3 | - | 0:IntroStart, 35:CameraShake, 35:SFX_Roar, 112:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.23 (67) | no | Action4 | - | 0:DeathStart, 38:DeathGround, 67:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/Fable/The_Pied_Piper

#### Piper_Echo  (biped, figure)

Guide: walks ahead playing; never speaks.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Pied_Piper/Piper_Echo.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 1.20 (36) | yes | Movement | - | 0:Footstep, 18:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Act | 2.17 (65) | yes | Action | - | 0:SFX_Tune | Plays the pipe: both hands at the mouth, fingers working, swaying to the tune. |

#### The_Debt  (biped, boss)

Pied Piper final trial: a Forgotten made of coins and rats.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Pied_Piper/The_Debt.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.67 (140) | yes | Idle | - | - | Deep, slow breathing; shoulders roll. |
| Move | 2.07 (62) | yes | Movement | - | 0:Footstep, 31:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 1.90 (57) | no | Action | 0.00-0.89 | 0:TelegraphStart, 28:HitStart, 34:HitEnd | Rears back with both arms raised (0.89s telegraph), then lunges and rakes both hands down. Short frontal hitbox. |
| Attack2 | 2.87 (86) | no | Action | 0.00-1.39 | 0:TelegraphStart, 46:HitStart, 47:CameraShake, 47:VFX_Shockwave, 53:HitEnd | Double-fist/weapon ground slam: crouches, rises to full height with both arms overhead and HOLDS (1.39s telegraph), then crashes down. Circular shockwave at impact (VFX_Shockwave). |
| Special | 3.10 (93) | no | Action3 | 0.00-1.68 | 0:TelegraphStart, 47:VFX_Charge, 53:CameraShake, 53:Release, 53:Summon | Collection: Drives a hand into the ground: the rats and coins swarm out. Raises one hand to the sky and holds (1.56s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Roar | 3.90 (117) | no | Action3 | - | 0:IntroStart, 37:CameraShake, 37:SFX_Roar, 117:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.33 (70) | no | Action4 | - | 0:DeathStart, 40:DeathGround, 70:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### The_Taken  (biped, figure)

Echoes of the taken children, waiting.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Pied_Piper/The_Taken.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.70 (111) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Move | 1.27 (38) | yes | Movement | - | 0:Footstep, 19:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Act | 3.47 (104) | yes | Action | - | - | Reaches out a hand, palm up, and holds it there gently (loop). |

### Missions/Fable/The_Snow_Queen

#### The_Snow_Queen  (biped, boss)

Snow Queen final trial on a zero-friction lake.

Preview: `Animations/Previews/Creatures/Missions/Fable/The_Snow_Queen/The_Snow_Queen.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.57 (107) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 1.23 (37) | yes | Movement | - | 0:Footstep, 18:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Attack1 | 2.03 (61) | no | Action | 0.00-0.87 | 0:TelegraphStart, 13:VFX_Charge, 31:Release | Cast: draws both hands in to the chest, trembling with gathered light (0.87s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Attack2 | 2.03 (61) | no | Action | 0.00-1.08 | 0:TelegraphStart, 34:HitStart, 39:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (1.08s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Special | 3.03 (91) | no | Action3 | 0.00-1.54 | 0:TelegraphStart, 14:VFX_Charge, 51:CameraShake, 51:HitStart, 51:Release, 61:HitEnd | Mirror Storm: Raises the mirror shard; a storm of ice splinters bursts out. Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable wind-up (1.54s telegraph), then releases an area burst (Release). |
| Roar | 3.73 (112) | no | Action3 | - | 0:IntroStart, 35:CameraShake, 35:SFX_Roar, 112:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 2.23 (67) | no | Action4 | - | 0:DeathStart, 38:DeathGround, 67:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Missions/God_Tier/The_Lord_Below

#### Three_Headed_Hound  (quadruped, mission_enemy)

Guardian hound; each head acts alone.

Preview: `Animations/Previews/Creatures/Missions/God_Tier/The_Lord_Below/Three_Headed_Hound.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.43 (133) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 1.63 (49) | yes | Movement | - | 0:Footstep, 24:Footstep | Walk cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 1.90 (57) | no | Action | 0.00-0.67 | 0:TelegraphStart, 23:HitStart, 27:SFX_Snap, 27:HitEnd | Bite: draws the head back with a snarl (0.67s telegraph), lunges and snaps. |
| Hit | 0.67 (20) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.87 (86) | no | Action4 | - | 0:DeathStart, 49:DeathGround, 86:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Missions/God_Tier/The_Weigher_of_Hearts

#### Great_Scales  (scales, figure)

The balance that tips with the player's weight.

Preview: `Animations/Previews/Creatures/Missions/God_Tier/The_Weigher_of_Hearts/Great_Scales.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 6.00 (180) | yes | Idle | - | - | Idle: the beam sways a few degrees; the pans hang level. |
| Act | 8.00 (240) | no | Action | - | 42:TippedLeft, 138:TippedRight, 240:Level | Tip cycle: tips 15 degrees toward the feather pan with a settling wobble, holds, swings over to the heart pan, holds, levels. In game, drive the Beam roll from the players' weight and counter-roll both pans. |

### Missions/Historical/Archimedes

#### Glass_Ring_Puzzle  (rings, figure)

Rotate the rings until their shadows form a circle.

Preview: `Animations/Previews/Creatures/Missions/Historical/Archimedes/Glass_Ring_Puzzle.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 6.00 (180) | yes | Idle | - | - | Idle: the rings rock gently on their pins. |
| Act | 4.50 (135) | no | Action | - | 30:SFX_Click, 60:SFX_Click, 90:Aligned, 90:SFX_Click | Solve demo: each ring turns a quarter on its pins in turn until the shadows align (Aligned), then resets. In game drive each ring bone directly. |

#### Harbor_Claw  (harborclaw, figure)

The Claw of Archimedes in the harbour wall.

Preview: `Animations/Previews/Creatures/Missions/Historical/Archimedes/Harbor_Claw.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 5.00 (150) | yes | Idle | - | - | Idle: the boom creaks and the claw sways on its chain. |
| Act | 5.60 (168) | no | Action | - | 78:ClawDown, 87:Grab, 120:Lifted | Grab cycle: swings the boom out over the water, pays out the chain, the claw bites (Grab), hauls up and swings back. In game, drive Boom (yaw/pitch) and Chain (translate along its axis) from player input. |

### Missions/Historical/Cleopatra

#### Giant_Asp  (serpent, boss)

Cleopatra final trial: the giant asp.

Preview: `Animations/Previews/Creatures/Missions/Historical/Cleopatra/Giant_Asp.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 5.27 (158) | yes | Idle | - | - | Idle: slow breathing undulation along the body, head sways, tongue/jaw flicks. |
| Move | 2.10 (63) | yes | Movement | - | 0:SFX_Slither | Slither: lateral S-wave travelling head-to-tail, head held steady. |
| Attack1 | 2.27 (68) | no | Action | 0.00-0.92 | 0:TelegraphStart, 31:HitStart, 35:HitEnd | Strike: rears the front third into an S-coil and opens the jaws (0.92s telegraph), then lunges forward and snaps. |
| Attack2 | 2.60 (78) | no | Action | 0.00-1.13 | 0:TelegraphStart, 39:Release | Spit: rears and draws the head back (1.13s telegraph), then jerks forward with the jaws wide: projectile on Release. |
| Special | 4.67 (140) | no | Action3 | 0.00-1.62 | 0:TelegraphStart, 52:HitStart1, 56:HitEnd1, 70:HitStart2, 74:HitEnd2, 89:HitStart3, 93:HitEnd3 | Venom Flurry: Three lightning strikes; the poison drain ticks faster while it is reared. Venom Flurry: rears (1.62s telegraph) and strikes three times, left, right, centre. |
| Roar | 4.77 (143) | no | Action3 | - | 0:IntroStart, 42:CameraShake, 42:SFX_Roar, 143:IntroEnd | Intro: coils low, then rears tall with jaws wide and screams, body shivering. |
| Hit | 0.73 (22) | no | Action2 | - | 0:HitReact | Recoils: the body kinks away, head snaps back. |
| Death | 3.43 (103) | no | Action4 | - | 0:DeathStart, 55:CameraShake, 55:DeathGround, 103:DeathEnd | Death: rears in a last spasm, convulses, then the coils go slack and the head drops. |

### Missions/Historical/Galileo

#### Clockwork_Orrery  (orrery, figure)

Final-trial arena centrepiece: orbiting worlds.

Preview: `Animations/Previews/Creatures/Missions/Historical/Galileo/Clockwork_Orrery.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 30.00 (900) | yes | Idle | - | - | Orbit loop: six worlds turn round the sun at 5:4:3:2:2:1 revolutions per 30 s (seamless). |
| Act | 6.00 (180) | no | Action | - | 0:PhaseShift, 180:PhaseEnd | Phase shift: the orbits accelerate sharply for 6 s (arena hazard), then return to the idle rate. |

### Missions/Historical/Hannibal

#### War_Elephant_Echo  (quadruped, figure)

Elephant echo that kneels to be mounted.

Preview: `Animations/Previews/Creatures/Missions/Historical/Hannibal/War_Elephant_Echo.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.73 (142) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.87 (26) | yes | Movement | - | 0:Footstep, 13:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 2.57 (77) | no | Action | 0.00-0.82 | 0:TelegraphStart, 29:HitStart, 31:CameraShake, 31:VFX_Shockwave, 37:HitEnd | Rear-up stomp: rears up on the hind legs, forelegs pawing the air, and hangs at the top (0.82s telegraph), then slams both forefeet down. Shockwave ring at impact. |
| Act | 5.03 (151) | no | Action | - | 50:MountReady, 100:MountWindowEnd | Lowers itself (front knees fold) so the player can mount; holds; rises. Seat is live between MountReady and MountWindowEnd. |

### Missions/Historical/Joan_of_Arc

#### Forgotten_Siege_Engine  (trebuchet, figure)

Destructible trebuchet bombarding the plaza.

Preview: `Animations/Previews/Creatures/Missions/Historical/Joan_of_Arc/Forgotten_Siege_Engine.png` (Act).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.00 (120) | yes | Idle | - | - | Idle: cocked and creaking, the sling swaying. |
| Act | 5.00 (150) | no | Action | 0.00-0.60 | 0:TelegraphStart, 18:SFX_Creak, 30:Release, 60:ReloadStart, 150:Loaded | Fire: the arm shudders, then the counterweight drops and the arm whips over the top; the sling releases its paper-wrapped shot (Release ~1.0 s), then it is slowly cranked back down. |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Frame shudders. |
| Death | 2.50 (75) | no | Action4 | - | 0:DeathStart, 60:DeathGround, 75:DeathEnd | Destroyed: the frame cracks and topples sideways, the arm flopping. |

### Monsters/Drowned_Coast

#### Ash_Crab  (crab, monster)

Preview: `Animations/Previews/Creatures/Monsters/Drowned_Coast/Ash_Crab.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.83 (85) | yes | Idle | - | - | Idle: breathing bob under the shell, eyestalks swivelling, pincers flexing. |
| Move | 0.87 (26) | yes | Movement | - | 0:Footstep, 13:Footstep | Scuttle: alternating tripods of legs, claws held up and open, shell rocking. |
| Attack1 | 1.73 (52) | no | Action | 0.00-0.61 | 0:TelegraphStart, 22:HitStart, 23:VFX_Impact, 27:HitEnd | Claw slam: raises the big right claw high, pincer gaping, then hammers it down on the target. |
| Hit | 0.47 (14) | no | Action2 | - | 0:HitReact | Jolts; eyestalks duck, claws flinch up. |
| Death | 2.10 (63) | no | Action4 | - | 0:DeathStart, 34:DeathGround, 63:DeathEnd | Death: claws jerk up, then the legs give out and curl in; the shell slumps to the ground, eyestalks drooping. |

#### The_Deep_Crab_Queen  (crab, boss)

Drowned Coast boss: burrows under the flooded streets.

Preview: `Animations/Previews/Creatures/Monsters/Drowned_Coast/The_Deep_Crab_Queen.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.40 (132) | yes | Idle | - | - | Idle: breathing bob under the shell, eyestalks swivelling, pincers flexing. |
| Move | 1.33 (40) | yes | Movement | - | 0:Footstep, 20:Footstep | Scuttle: alternating tripods of legs, claws held up and open, shell rocking. |
| Attack1 | 2.90 (87) | no | Action | 0.00-1.24 | 0:TelegraphStart, 41:HitStart, 43:CameraShake, 43:VFX_Impact, 47:HitEnd | Claw slam: raises the big right claw high, pincer gaping, then hammers it down on the target. |
| Attack2 | 2.93 (88) | no | Action | 0.00-1.17 | 0:TelegraphStart, 38:HitStart, 43:HitEnd | Scissor: spreads both claws wide with pincers open (1.17s telegraph), then scissors them shut in front. |
| Special | 6.43 (193) | no | Action3 | 0.00-2.05 | 0:TelegraphStart, 9:VFX_Dig, 61:IFrameStart, 61:Submerged, 105:VFX_EruptWarning, 123:CameraShake, 123:HitStart, 123:IFrameEnd, 136:HitEnd | Burrow: shudders and digs straight down until submerged (2.0s), stays under (game code moves her to the target and shows bubbles at VFX_EruptWarning, 0.6s before), then erupts claws-first. |
| Roar | 5.13 (154) | no | Action3 | - | 0:IntroStart, 40:CameraShake, 40:SFX_Roar, 154:IntroEnd | Intro: rears the front of the carapace up, both claws raised wide and gaping, eyestalks erect. |
| Hit | 0.73 (22) | no | Action2 | - | 0:HitReact | Jolts; eyestalks duck, claws flinch up. |
| Death | 3.23 (97) | no | Action4 | - | 0:DeathStart, 53:CameraShake, 53:DeathGround, 97:DeathEnd | Death: claws jerk up, then the legs give out and curl in; the shell slumps to the ground, eyestalks drooping. |

### Monsters/Endless_Descent

#### The_Hollow_Choir  (choir, boss)

Depth Lord: a choir of mouths.

Preview: `Animations/Previews/Creatures/Monsters/Endless_Descent/The_Hollow_Choir.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 8.33 (250) | yes | Idle | - | - | Idle: eight singers sway on their own phases; the great body breathes and drifts; long arms hang and stir. |
| Move | 6.67 (200) | yes | Movement | - | 0:SFX_Choir | Glide: leans into the move and drifts, arms trailing behind, heads still murmuring. |
| Attack1 | 3.47 (104) | no | Action | 0.00-1.24 | 0:TelegraphStart, 42:HitStart, 44:CameraShake, 44:VFX_Shockwave, 48:HitEnd | Double hammer: raises both long arms high, holds, then brings them crashing down in front. |
| Attack2 | 4.57 (137) | no | Action | 0.00-1.22 | 0:TelegraphStart, 41:HitStart, 41:Release, 97:HitEnd | Chord: every head bows and inhales (1.22s telegraph), then all eight throw back and sing one note: a sustained cone of sound. |
| Special | 8.30 (249) | no | Action3 | 0.00-4.29 | 0:SFX_Voice1, 0:TelegraphStart, 15:SFX_Voice2, 30:SFX_Voice3, 45:SFX_Voice4, 60:SFX_Voice5, 75:SFX_Voice6, 90:SFX_Voice7, 105:SFX_Voice8, 129:CameraShake, 129:HitStart, 129:Release, 189:HitEnd | Discord: the heads rise and open one by one, each adding a voice (eight SFX_Voice markers, 4.3s telegraph that players can count), then the full choir screams with arms flung wide: arena-wide blast; break line of sight before Release. |
| Roar | 6.33 (190) | no | Action3 | - | 0:IntroStart, 50:CameraShake, 50:SFX_Choir, 190:IntroEnd | Intro: the choir lifts its heads together and sings the opening chord. |
| Hit | 1.00 (30) | no | Action2 | - | 0:HitReact | Recoils; heads flinch. |
| Death | 6.33 (190) | no | Action4 | - | 0:DeathStart, 170:DeathGround, 190:DeathEnd | Death: the voices fall silent one at a time (heads drop in sequence), then the body sinks and folds. |

#### The_Ink_Leviathan  (serpent, boss)

Depth Lord: 60-stud ink serpent swimming through air.

Preview: `Animations/Previews/Creatures/Monsters/Endless_Descent/The_Ink_Leviathan.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 6.30 (189) | yes | Idle | - | - | Idle: slow breathing undulation along the body, head sways, tongue/jaw flicks, hovering bob. |
| Move | 2.53 (76) | yes | Movement | - | 0:SFX_Slither | Swim through the air: lateral S-wave travelling head-to-tail, head held steady. |
| Attack1 | 2.57 (77) | no | Action | 0.00-0.97 | 0:TelegraphStart, 33:HitStart, 38:HitEnd | Strike: rears the front third into an S-coil and opens the jaws (0.97s telegraph), then lunges forward and snaps. |
| Attack2 | 3.03 (91) | no | Action | 0.00-1.20 | 0:TelegraphStart, 38:HitStart, 45:HitEnd | Tail whip: lifts and cocks the tail (1.20s telegraph), then lashes it across in a travelling wave. |
| Special | 5.60 (168) | no | Action3 | 0.00-3.13 | 0:TelegraphStart, 51:VFX_Shadow, 99:HitStart, 101:CameraShake, 105:HitEnd | Ink Tide: Rears over the floor and plunges through it in a wave of ink. Ink Tide: rises tall over the target, jaws gaping, casting its shadow (3.13s telegraph), then plunges down mouth-first and snaps shut. |
| Roar | 5.67 (170) | no | Action3 | - | 0:IntroStart, 50:CameraShake, 50:SFX_Roar, 170:IntroEnd | Intro: coils low, then rears tall with jaws wide and screams, body shivering. |
| Hit | 0.87 (26) | no | Action2 | - | 0:HitReact | Recoils: the body kinks away, head snaps back. |
| Death | 4.10 (123) | no | Action4 | - | 0:DeathStart, 66:CameraShake, 66:DeathGround, 123:DeathEnd | Death: rears in a last spasm, convulses, then the coils go slack and the head drops as it falls from the air. |

### Monsters/Frostbound_Reach

#### Captain_Hoarfrost  (biped, boss)

Frostbound boss: captain of the crashed sky-ship, still at the wheel.

Preview: `Animations/Previews/Creatures/Monsters/Frostbound_Reach/Captain_Hoarfrost.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 5.40 (162) | yes | Idle | - | - | Upright, chest out, slow breathing. |
| Move | 3.67 (110) | yes | Movement | - | 0:Footstep, 55:Footstep | Heavy stomping walk: big hip drop and sway on every footfall (camera shake on Footstep for big rigs). |
| Attack1 | 2.37 (71) | no | Action | 0.00-1.00 | 0:TelegraphStart, 31:HitStart, 38:HitEnd | Wide horizontal sweep right-to-left: coils the torso to the right with the weapon arm back (1.00s telegraph), steps in and unwinds through ~150 degrees in front. Hitbox is a frontal arc. |
| Attack2 | 2.57 (77) | no | Action | 0.00-1.23 | 0:TelegraphStart, 38:HitStart, 46:HitEnd | Lunging thrust: draws the weapon/arm back and sinks the hips (1.23s telegraph), then drives straight forward with a long step. Narrow, long hitbox in front. |
| Special | 4.30 (129) | no | Action3 | 0.00-1.76 | 0:TelegraphStart, 53:HitStart, 53:VFX_SpinTrail, 81:HitEnd | Hoarfrost Gale: Spins with the sabre out, a ring of freezing gale. Whirlwind: coils with arms/weapon out (1.76s telegraph), then spins 360 degrees; hitbox is a ring around the body. |
| Roar | 5.67 (170) | no | Action3 | - | 0:IntroStart, 53:CameraShake, 53:SFX_Roar, 170:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.83 (25) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 3.37 (101) | no | Action4 | - | 0:DeathStart, 58:CameraShake, 58:DeathGround, 101:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

### Monsters/Glasslands

#### Sand_Leviathan_Hatchling  (serpent, monster)

Preview: `Animations/Previews/Creatures/Monsters/Glasslands/Sand_Leviathan_Hatchling.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.20 (126) | yes | Idle | - | - | Idle: slow breathing undulation along the body, head sways, tongue/jaw flicks. |
| Move | 1.67 (50) | yes | Movement | - | 0:SFX_Slither | Slither: lateral S-wave travelling head-to-tail, head held steady. |
| Attack1 | 1.53 (46) | no | Action | 0.00-0.46 | 0:TelegraphStart, 16:HitStart, 20:HitEnd | Strike: rears the front third into an S-coil and opens the jaws (0.46s telegraph), then lunges forward and snaps. |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Recoils: the body kinks away, head snaps back. |
| Death | 2.73 (82) | no | Action4 | - | 0:DeathStart, 44:DeathGround, 82:DeathEnd | Death: rears in a last spasm, convulses, then the coils go slack and the head drops. |

#### The_Mirror_Sphinx  (quadruped, boss)

Glasslands boss: asks riddles mid-fight.

Preview: `Animations/Previews/Creatures/Monsters/Glasslands/The_Mirror_Sphinx.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 6.23 (187) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 2.93 (88) | yes | Movement | - | 0:CameraShake, 0:Footstep, 44:CameraShake, 44:Footstep | Heavy walk cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 2.83 (85) | no | Action | 0.00-1.03 | 0:TelegraphStart, 32:HitStart, 36:CameraShake, 39:HitEnd | Paw swipe: rocks back and raises the right forepaw (1.03s telegraph), rakes it across to the left. |
| Attack2 | 3.77 (113) | no | Action | 0.00-1.27 | 0:TelegraphStart, 42:HitStart, 45:VFX_Gust, 69:VFX_Gust, 72:HitEnd | Wing buffet: spreads and lifts both wings (1.27s telegraph), then beats them forward twice: two gust cones (knockback). |
| Special | 9.17 (275) | no | Action3 | 0.00-4.86 | 0:TelegraphStart, 44:RiddleAsk, 132:RiddleAnswerWindow, 146:CameraShake, 146:HitStart, 146:Release, 220:HitEnd | The Riddle: Sits back, wings spread, tilts its mirror face to ask; a wrong answer is punished with a beam. The Riddle: settles back on its haunches, wings half-spread, tilting the mirror face side to side while it asks (RiddleAsk..RiddleAnswerWindow, 2.9s). A wrong answer: the head snaps level and a mirror beam fires (Release). |
| Roar | 6.07 (182) | no | Action3 | - | 0:IntroStart, 52:CameraShake, 52:SFX_Roar, 182:IntroEnd | Intro/roar: drops the head low, then rears the chest and roars at the sky, jaws wide, shaking. |
| Hit | 0.93 (28) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 4.03 (121) | no | Action4 | - | 0:DeathStart, 69:CameraShake, 69:DeathGround, 121:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Monsters/Graveyard_of_Trucks

#### Glass_Crow  (bat, monster)

Preview: `Animations/Previews/Creatures/Monsters/Graveyard_of_Trucks/Glass_Crow.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.60 (108) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 0.83 (25) | yes | Movement | - | 0:SFX_Flap | Flight loop in place: full wingbeats, body pitched forward, legs tucked. |
| Attack1 | 1.77 (53) | no | Action | 0.00-0.46 | 0:TelegraphStart, 18:HitStart, 23:HitEnd | Dive: rears up with wings high (0.46s telegraph), then stoops forward beak first and strikes. |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 2.47 (74) | no | Action4 | - | 0:DeathStart, 40:DeathGround, 74:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding. |

#### The_Tow_King  (towking, boss)

Graveyard boss: tow truck rebuilt into a crawling scrap giant.

Preview: `Animations/Previews/Creatures/Monsters/Graveyard_of_Trucks/The_Tow_King.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.47 (104) | yes | Idle | - | - | Idle: engine shudder, cab-head scanning with its headlights, bumper-jaw clacking, tow hook swinging. |
| Move | 2.87 (86) | yes | Movement | - | 0:CameraShake, 0:Footstep, 43:Footstep | Crawl: the hydraulic arms reach and drag alternately while the rear wheels grind round; the cab-head lurches. |
| Attack1 | 2.93 (88) | no | Action | 0.00-1.16 | 0:TelegraphStart, 39:HitStart, 41:CameraShake, 41:VFX_Shockwave, 45:HitEnd | Scrap hammer: hauls the right hydraulic arm high, holds, then hammers it down (shockwave). |
| Attack2 | 2.77 (83) | no | Action | 0.00-1.17 | 0:TelegraphStart, 38:HitStart, 43:HitEnd | Bumper bite: rears the cab back, bumper-jaw dropping open (1.17s telegraph), then lunges and crunches it shut. |
| Special | 6.27 (188) | no | Action3 | 0.00-1.67 | 0:TelegraphStart, 0:VFX_BeaconFlash, 63:HitStart, 63:Release, 106:GrabHold, 149:HitEnd | Tow Hook: the beacon flashes and the crane boom cranks up and back (1.66s telegraph), then whips forward and down to fling the hook (Release): a grabbed player is reeled in until HitEnd. |
| Roar | 5.47 (164) | no | Action3 | - | 0:IntroStart, 43:CameraShake, 43:SFX_Horn, 164:IntroEnd | Intro: digs in the outriggers and rears the cab up, arms spread, bumper-jaw open, blaring its horn. |
| Hit | 0.73 (22) | no | Action2 | - | 0:HitReact | Chassis jolts; cab-head snaps aside. |
| Death | 4.33 (130) | no | Action4 | - | 0:DeathStart, 69:CameraShake, 69:DeathGround, 130:DeathEnd | Death: rears in a last horn-blast, then the arms splay, the chassis drops and the boom crashes down; lights die (fade _Glow). |

### Monsters/Old_Babel

#### Cable_Serpent  (serpent, monster)

Preview: `Animations/Previews/Creatures/Monsters/Old_Babel/Cable_Serpent.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.93 (118) | yes | Idle | - | - | Idle: slow breathing undulation along the body, head sways, tongue/jaw flicks. |
| Move | 1.57 (47) | yes | Movement | - | 0:SFX_Slither | Slither: lateral S-wave travelling head-to-tail, head held steady. |
| Attack1 | 1.47 (44) | no | Action | 0.00-0.45 | 0:TelegraphStart, 16:HitStart, 20:HitEnd | Strike: rears the front third into an S-coil and opens the jaws (0.45s telegraph), then lunges forward and snaps. |
| Hit | 0.53 (16) | no | Action2 | - | 0:HitReact | Recoils: the body kinks away, head snaps back. |
| Death | 2.57 (77) | no | Action4 | - | 0:DeathStart, 41:DeathGround, 77:DeathEnd | Death: rears in a last spasm, convulses, then the coils go slack and the head drops. |

#### Crane_Stalker  (wader, monster)

Preview: `Animations/Previews/Creatures/Monsters/Old_Babel/Crane_Stalker.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.23 (127) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 2.13 (64) | yes | Movement | - | 0:Footstep, 32:Footstep | Wading stalk: long high-stepping strides, head pumping forward and back with each step. |
| Attack1 | 1.67 (50) | no | Action | 0.00-0.49 | 0:TelegraphStart, 17:HitStart, 20:HitEnd | Spear-beak stab: coils the long neck back into an S (0.49s telegraph), then spears forward and down. |
| Hit | 0.67 (20) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 2.93 (88) | no | Action4 | - | 0:DeathStart, 48:DeathGround, 88:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding. |

#### Spire_Gargoyle  (gargoyle, monster)

Preview: `Animations/Previews/Creatures/Monsters/Old_Babel/Spire_Gargoyle.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.67 (110) | yes | Idle | - | - | Perched idle: breathing, quick bird-like head turns, an occasional wing ruffle. |
| Move | 0.87 (26) | yes | Movement | - | 0:SFX_Flap | Flight loop in place: full wingbeats, body pitched forward, legs tucked. |
| Attack1 | 1.57 (47) | no | Action | 0.00-0.47 | 0:TelegraphStart, 16:HitStart, 20:HitEnd | Rises out of its crouch, wings flared and talon raised (0.47s telegraph), then rakes down. |
| Hit | 0.57 (17) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 2.50 (75) | no | Action4 | - | 0:DeathStart, 41:DeathGround, 75:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding. |

### Monsters/Rootwild

#### Barkback_Boar  (quadruped, monster)

Preview: `Animations/Previews/Creatures/Monsters/Rootwild/Barkback_Boar.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.27 (98) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.60 (18) | yes | Movement | - | 0:Footstep, 9:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 1.43 (43) | no | Action | 0.00-0.45 | 0:TelegraphStart, 10:SFX_Scrape, 16:HitStart, 21:HitEnd | Gore: lowers the head and scrapes a forefoot (0.45s telegraph), drives forward and tosses the head up and sideways (launch). |
| Hit | 0.47 (14) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.10 (63) | no | Action4 | - | 0:DeathStart, 36:DeathGround, 63:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

#### Lantern_Moth  (moth, monster)

Preview: `Animations/Previews/Creatures/Monsters/Rootwild/Lantern_Moth.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Hover: rapid wing beats (fore/hind slightly out of phase), lazy drift, lantern abdomen swaying. |
| Move | 2.70 (81) | yes | Movement | - | - | Forward flight: body tipped forward, full-amplitude beats. |
| Attack1 | 1.63 (49) | no | Action | 0.00-0.45 | 0:TelegraphStart, 7:VFX_Glow, 19:HitStart, 19:Release, 31:HitEnd | Lantern dust: rises and lifts the wings high, the abdomen brightening (0.45s telegraph), then claps them down in a burst of dust (cone, Release). |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 2.20 (66) | no | Action4 | - | 0:DeathStart, 36:DeathGround, 66:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding as it falls. |

#### Thorn_Wolf  (quadruped, monster)

Preview: `Animations/Previews/Creatures/Monsters/Rootwild/Thorn_Wolf.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.50 (105) | yes | Idle | - | - | Breathing loop: ribcage swell, head scanning, tail sway (each head looks on its own for multi-head rigs). |
| Move | 0.63 (19) | yes | Movement | - | 0:Footstep, 10:Footstep | Trot cycle in place with IK-planted paws, spine flex and head/tail counter-motion. |
| Attack1 | 1.83 (55) | no | Action | 0.00-0.45 | 0:TelegraphStart, 14:Leap, 22:HitStart, 24:Land, 27:HitEnd | Pounce: sinks onto the haunches (0.45s telegraph), leaps forelegs-first ~0.9 hip-heights forward and bites on landing. In place: tween the root forward during Leap..Land. |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Flinch: body jolts sideways, head snaps away from the blow. |
| Death | 2.27 (68) | no | Action4 | - | 0:DeathStart, 39:DeathGround, 68:DeathEnd | Death: a last snap of the jaws, the legs buckle and it rolls onto its side; legs go limp. |

### Monsters/Skyfall_Isles

#### Gravity_Wisp  (wisp, monster)

Preview: `Animations/Previews/Creatures/Monsters/Skyfall_Isles/Gravity_Wisp.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 4.00 (120) | yes | Idle | - | - | Floating: the three orbit rings turn on tilted axes at different speeds around a bobbing core. |
| Move | 4.00 (120) | yes | Movement | - | - | Drift: tilts into the move, rings spinning twice as fast. |
| Attack1 | 1.63 (49) | no | Action | 0.00-0.44 | 0:TelegraphStart, 13:HitStart, 13:Release, 22:HitEnd | Gravity Pulse: the rings spin up and the core sinks (0.44s telegraph), then it pops up and releases a gravity pulse (pull/launch). |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Core knocked aside. |
| Death | 2.00 (60) | no | Action4 | - | 0:DeathStart, 54:DeathGround, 60:DeathEnd | Death: the rings wind down and the core drops. |

#### Sky_Ray  (ray, monster)

Preview: `Animations/Previews/Creatures/Monsters/Skyfall_Isles/Sky_Ray.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.37 (71) | yes | Idle | - | - | Glide hover: slow rippling wingbeats, tail streaming. |
| Move | 1.60 (48) | yes | Movement | - | - | Glide-flap: big rippling manta wingbeats that travel from root to tip. |
| Attack1 | 1.57 (47) | no | Action | 0.00-0.59 | 0:TelegraphStart, 20:HitStart, 24:HitEnd | Banking wing-slap: rolls away and lifts the wing (0.59s telegraph), then rolls back and slaps down across the target; tail barb follows. |
| Hit | 0.40 (12) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 1.73 (52) | no | Action4 | - | 0:DeathStart, 29:DeathGround, 52:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding as it falls. |

#### The_Star_Eater  (whale, boss)

Skyfall boss: a sky-whale that swallows falling stars.

Preview: `Animations/Previews/Creatures/Monsters/Skyfall_Isles/The_Star_Eater.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 11.63 (349) | yes | Idle | - | - | Drifting idle: slow breathing roll, fins paddling, tail flukes rising and falling. |
| Move | 9.70 (291) | yes | Movement | - | 0:SFX_WhaleSong | Sky-swim: vertical undulation through the body to the flukes, fins sculling. |
| Attack1 | 3.63 (109) | no | Action | 0.00-1.05 | 0:TelegraphStart, 36:HitStart, 39:CameraShake, 42:HitEnd | Maw snap: the great jaw drops open as it noses in (1.05s telegraph), then slams shut. |
| Attack2 | 4.33 (130) | no | Action | 0.00-1.30 | 0:TelegraphStart, 44:HitStart, 49:CameraShake, 49:VFX_Shockwave, 52:HitEnd | Fluke slam: arches and raises the tail flukes high (1.30s telegraph), then brings them crashing down. |
| Special | 9.23 (277) | no | Action3 | 0.00-1.85 | 0:TelegraphStart, 56:HitStart, 56:VFX_Inhale, 172:HitEnd, 187:CameraShake | Swallow the Sky: lifts its head and opens the maw wide (1.85s telegraph), inhaling falling stars and players for 3.9s (pull-in between HitStart and HitEnd), then clamps shut. |
| Roar | 8.93 (268) | no | Action3 | - | 0:IntroStart, 70:CameraShake, 70:SFX_WhaleSong, 268:IntroEnd | Intro: arches its whole length and sings, jaw open, flukes raised. |
| Hit | 0.97 (29) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 7.77 (233) | no | Action4 | - | 0:DeathStart, 35:SFX_WhaleSong, 233:DeathEnd | Death: a final arching cry, then it rolls slowly belly-up and sinks; the swallowed stars spill out (VFX). |

### Monsters/The_Wound

#### Myth_Engine_Drone  (drone, monster)

Preview: `Animations/Previews/Creatures/Monsters/The_Wound/Myth_Engine_Drone.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.00 (60) | yes | Idle | - | - | Hover: fans spinning (24 rev/s), body bobbing and trimming, gun turret scanning. |
| Move | 2.00 (60) | yes | Movement | - | - | Fly: pitched nose-down into the move, fans spinning. |
| Attack1 | 1.73 (52) | no | Action | 0.00-0.44 | 0:TelegraphStart, 0:VFX_AimLight, 15:Release1, 21:Release2, 27:Release3 | Burst fire: tips the gun down at the target with the amber eye flaring (0.44s telegraph), then three recoiling shots. |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Knocked off-trim. |
| Death | 1.90 (57) | no | Action4 | - | 0:DeathStart, 48:DeathGround, 57:DeathEnd | Death: sparks, spins out of control and crashes. |

#### The_Crater_Heart  (heart, boss)

Wound boss: the still-beating core of the first fallen star.

Preview: `Animations/Previews/Creatures/Monsters/The_Wound/The_Crater_Heart.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.60 (108) | yes | Idle | - | 3:SFX_Beat, 39:SFX_Beat, 75:SFX_Beat | Heartbeat: a lub-dub every 1.2 s (core jolts up and twists), arteries breathe, the orbit ring turns once per loop. Roblox bones cannot scale, so add a Size/Transparency pulse on the core's _Glow in script at each SFX_Beat. |
| Move | 2.40 (72) | yes | Movement | - | 2:SFX_Beat, 20:SFX_Beat, 38:SFX_Beat, 56:SFX_Beat | Agitated loop (the Heart is anchored and never travels; use this as its 'combat idle'): racing heartbeat, ring spinning fast. |
| Attack1 | 2.57 (77) | no | Action | 0.00-0.97 | 0:TelegraphStart, 31:HitStart, 43:HitEnd | Artery Lash: the arteries curl back and tremble (0.97s telegraph), then whip outward in all four directions (ring hitbox). |
| Attack2 | 2.60 (78) | no | Action | 0.00-1.20 | 0:TelegraphStart, 36:CameraShake, 36:HitStart, 36:Release, 36:VFX_Shockwave, 45:HitEnd | Pulse Wave: the beat quickens (1.20s telegraph), then one enormous beat sends an expanding shockwave ring. |
| Special | 4.80 (144) | no | Action3 | 0.00-2.39 | 0:TelegraphStart, 0:VFX_Charge, 72:CameraShake, 72:HitStart, 72:Release, 90:HitEnd | Starburst: the heartbeat accelerates to a roar and the orbit ring spins up while the core rises (2.39s telegraph, the longest in the Wound), then it bursts: white-gold star fire across the whole crater. |
| Roar | 4.00 (120) | no | Action3 | - | 0:IntroStart, 33:CameraShake, 33:SFX_Beat, 120:IntroEnd | Intro: still, then the first great beat; the ring starts to turn and the arteries rise. |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Core flinches; arteries jerk. |
| Death | 4.50 (135) | no | Action4 | - | 0:DeathStart, 105:DeathGround, 135:DeathEnd | Death: the beat slows and stops, the arteries droop, the ring grinds to a halt and the core sinks into its cradle. |

### Monsters/Underway

#### Echo_Bat  (bat, monster)

Preview: `Animations/Previews/Creatures/Monsters/Underway/Echo_Bat.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 0.87 (26) | yes | Idle | - | - | Hovering idle: steady wingbeats, legs hanging, holding position. |
| Move | 0.70 (21) | yes | Movement | - | 0:SFX_Flap | Flight loop in place: full wingbeats, body pitched forward, legs tucked. |
| Attack1 | 1.87 (56) | no | Action | 0.00-0.44 | 0:TelegraphStart, 16:HitStart, 16:Release, 36:HitEnd | Screech: flares the wings and rears the head (0.44s telegraph), then a sonic cone (0.8s). |
| Hit | 0.47 (14) | no | Action2 | - | 0:HitReact | Jolts back, wings jerking open. |
| Death | 2.07 (62) | no | Action4 | - | 0:DeathStart, 34:DeathGround, 62:DeathEnd | Death: a last wing-flare, then it crumples onto its side, wings folding as it falls. |

#### The_Last_Train_Carriage  (carriage, boss)

Underway boss (rear): the carriage players fight inside and on.

Preview: `Animations/Previews/Creatures/Monsters/Underway/The_Last_Train_Carriage.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.00 (90) | yes | Idle | - | - | Idle: a slow ghostly sway on the bogies. |
| Move | 1.20 (36) | yes | Movement | - | 0:SFX_RailJoint, 18:SFX_RailJoint | Running: rocking and rattling over the joints, bogies hunting side to side. |
| Attack1 | 2.90 (87) | no | Action | 0.00-0.92 | 0:TelegraphStart, 32:HitStart, 36:CameraShake, 57:HitEnd | Lurch: leans one way, groaning (0.92s telegraph), then throws itself hard to the other side; anyone on the roof slides off, anyone inside is thrown. |
| Attack2 | 2.73 (82) | no | Action | 0.00-1.13 | 0:TelegraphStart, 43:HitStart, 55:CameraShake, 56:HitEnd | Buck: dips its tail (1.13s telegraph), then bucks the front up and slams down (launches roof riders). |
| Special | 5.23 (157) | no | Action3 | 0.00-1.62 | 0:TelegraphStart, 49:HitStart, 118:CameraShake, 118:HitEnd | Derail Shake: rattles harder and harder (1.62s telegraph), shakes violently for 2s, then heaves over to one side. |
| Roar | 2.40 (72) | no | Action3 | - | 0:IntroStart, 12:SFX_Groan, 72:IntroEnd | Intro: shudders awake, windows flaring (VFX). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Carriage shudders. |
| Death | 3.20 (96) | no | Action4 | - | 0:DeathStart, 72:CameraShake, 72:DeathGround, 96:DeathEnd | Death: groans and topples off the rails onto its side. |

#### The_Last_Train_Locomotive  (loco, boss)

Underway boss (front): the ghost locomotive.

Preview: `Animations/Previews/Creatures/Monsters/Underway/The_Last_Train_Locomotive.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.00 (60) | yes | Idle | - | 0:SFX_Chuff, 30:SFX_Chuff | Idle: idling chuff (the boiler breathes), the bell swaying. |
| Move | 1.20 (36) | yes | Movement | - | 0:SFX_Chuff, 9:SFX_Chuff, 18:SFX_Chuff, 27:SFX_Chuff | Running: driving wheels turn one revolution per loop, the engine rocks and bounces, bell swinging. |
| Attack1 | 2.97 (89) | no | Action | 0.00-0.95 | 0:TelegraphStart, 0:VFX_SteamBuild, 33:HitStart, 33:Release, 33:SFX_Whistle, 60:HitEnd | Ghost Whistle: steam builds and the engine rears slightly (0.95s telegraph), then the bell clangs and a whistle shockwave rolls out of the front (cone). |
| Attack2 | 3.53 (106) | no | Action | 0.00-1.18 | 0:TelegraphStart, 40:HitStart, 51:CameraShake, 53:HitEnd | Buffer Ram: rolls back a length (1.18s telegraph), then slams forward ~2.4 rig-scaled studs with the wheels spinning and eases back. |
| Special | 5.93 (178) | no | Action3 | 0.00-1.68 | 0:TelegraphStart, 0:VFX_Firebox, 50:CameraShake, 50:ChargeStart, 50:HitStart, 148:ChargeEnd, 148:HitEnd | Full Steam: the firebox roars and the wheels slip faster and faster (1.68s telegraph), then it charges down the line for 3.3s (drive the train between ChargeStart and ChargeEnd; everything on the track is hit). |
| Roar | 2.90 (87) | no | Action3 | - | 0:IntroStart, 9:SFX_Bell, 27:SFX_Bell, 45:SFX_Bell, 63:SFX_Whistle, 87:IntroEnd | Intro: the bell tolls three times and the ghost whistle screams; headlamp flares (VFX). |
| Hit | 0.60 (18) | no | Action2 | - | 0:HitReact | Hull shudders. |
| Death | 3.50 (105) | no | Action4 | - | 0:DeathStart, 66:CameraShake, 66:DeathGround, 105:DeathEnd | Death: derails - lurches, then rolls onto its side off the rails; the ghost-light gutters out. |

#### Train_Ghoul  (biped, monster)

Preview: `Animations/Previews/Creatures/Monsters/Underway/Train_Ghoul.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.13 (94) | yes | Idle | - | - | Combat-ready crouch, arms loose, slow breathing. |
| Move | 1.27 (38) | yes | Movement | - | 0:Footstep, 19:Footstep | Knuckle-walk: torso pitched forward, long arms swinging to the ground. |
| Attack1 | 1.27 (38) | no | Action | 0.00-0.45 | 0:TelegraphStart, 15:HitStart, 19:HitEnd | Rears the head back, arms wide (0.45s telegraph), then lunges jaws-first. |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Stagger: snaps back from the blow and recovers. Additive-safe (Action priority). |
| Death | 1.97 (59) | no | Action4 | - | 0:DeathStart, 34:DeathGround, 59:DeathEnd | Reels from the blow, knees buckle, then topples backwards and lies still (ash/ink burst at DeathGround). |

#### Tunnel_Rat_Swarm  (swarm, monster)

Preview: `Animations/Previews/Creatures/Monsters/Underway/Tunnel_Rat_Swarm.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 2.40 (72) | yes | Idle | - | - | Idle: six rats sniffing on their own rhythms, tails flicking. |
| Move | 1.20 (36) | yes | Movement | - | 0:SFX_Scurry | Swarm scurry: every rat scampers on its own phase, weaving around the pack centre. |
| Attack1 | 1.23 (37) | no | Action | 0.00-0.21 | 0:TelegraphStart, 10:HitStart, 21:HitEnd | Swarm bite: the pack bunches and rears (0.21s telegraph), then rats lunge in a rippling wave. |
| Hit | 0.50 (15) | no | Action2 | - | 0:HitReact | Pack flinches and scatters a step. |
| Death | 2.00 (60) | no | Action4 | - | 0:DeathStart, 42:DeathGround, 60:DeathEnd | Death: the rats scatter outward and flip onto their backs. |

### Monsters/World_Bosses

#### The_Cantor  (floating, world_boss)

Leader of the Rust Choir on Choir Nights.

Preview: `Animations/Previews/Creatures/Monsters/World_Bosses/The_Cantor.png` (Attack1).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 5.60 (168) | yes | Idle | - | - | Hovering bob with drifting arms and trailing robe/tail. |
| Move | 3.73 (112) | yes | Movement | - | - | Glide: hover drifting forward, body pitched into the move, robe/tail trailing. |
| Attack1 | 2.53 (76) | no | Action | 0.00-0.97 | 0:TelegraphStart, 15:VFX_Charge, 34:Release | Cast: draws the hand in to the chest, trembling with gathered light (0.97s telegraph), then thrusts forward. Spawn the projectile/beam on Release. |
| Attack2 | 3.23 (97) | no | Action | 0.00-1.35 | 0:TelegraphStart, 36:VFX_Charge, 42:CameraShake, 42:Release, 42:Summon | Raises one hand to the sky and holds (1.20s telegraph), then drives it down: spawn adds / ground effect on Summon. |
| Special | 3.73 (112) | no | Action3 | 0.00-1.71 | 0:TelegraphStart, 15:VFX_Charge, 56:CameraShake, 56:HitStart, 56:Release, 70:HitEnd | Dimming Hymn: Sings: rises with arms flung wide; stars dim; releases a pulse. Channel: gathers power at the chest, then rises with arms flung skyward, trembling for a long, unmistakable wind-up (1.71s telegraph), then releases an area burst (Release). |
| Roar | 5.20 (156) | no | Action3 | - | 0:IntroStart, 49:CameraShake, 49:SFX_Roar, 156:IntroEnd | Intro/roar: hunches and gathers, then throws the chest open, arms wide, head back, roaring (shake while held). |
| Hit | 0.77 (23) | no | Action2 | - | 0:HitReact | Heavy flinch: barely staggers. Additive-safe (Action priority). |
| Death | 3.43 (103) | no | Action4 | - | 0:DeathStart, 12:SFX_Wail, 33:VFX_Dissolve, 103:DeathEnd | Convulses upright, then folds and sinks through the floor while dissolving (fade the mesh from VFX_Dissolve; despawn at DeathEnd). |

### NPCs

#### Two_Hands_Ozzie  (biped, npc)

Kindle Forge: hammering at the anvil.

Preview: `Animations/Previews/Creatures/NPCs/Two_Hands_Ozzie.png` (Idle).

| Action | Length (frames) | Loop | Priority | Telegraph (s) | Events (frame:Name) | Notes |
|---|---|---|---|---|---|---|
| Idle | 3.20 (96) | yes | Idle | - | - | Breathing loop with a slow weight shift and look-around. |
| Talk | 3.97 (119) | yes | Action | - | 0:TalkLoop | Conversation loop: alternating right/left hand gestures, nods and small weight shifts. |
| Walk | 1.10 (33) | yes | Movement | - | 0:Footstep, 16:Footstep | Walk cycle, planted IK feet, counter-rotating shoulders. |
| Work | 1.23 (37) | yes | Action | - | 23:SFX_Anvil, 23:VFX_Sparks | Forge loop: raises the hammer and strikes the anvil (anvil top ~waist height, in front of the right hand), left hand steadies the work with tongs. |
