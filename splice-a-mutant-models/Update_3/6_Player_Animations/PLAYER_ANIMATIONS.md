# Player animations (Update 3)

R15 animations for the swords, the pistols and the 20 essence abilities (spec items 6, 7, 10 and 11).

## What is in this folder

| File | What it is |
|---|---|
| `PlayerAnims.rbxmx` | A Folder named `PlayerAnims` with 40 KeyframeSequences. Each has a key every 1/30 s (Linear), so Roblox plays exactly what the previews show. |
| `PlayerAnimData.lua` | Numbers only: length, loop, priority, upper body or not, markers and times, which weapon or ability uses each animation, the grips and the rig numbers. Paste the published ids into `animationId`. |
| `player_anims.json` | The same data as JSON. |
| `R15_Dummy.fbx` | The R15 dummy the animations were made on: 16 box parts plus an armature with the same names. No animation. |
| `previews/1_Sword.mp4` … `6_Acid.mp4` | 640x360 videos of the dummy: the sword set, the pistol set, and one per essence (all 5 casts). A coloured glow marks each Release. |
| `previews/PlayerAnims_KeyPoses.png` | Contact sheet: the Hit or Release frame of every animation. |

## The animations

Times are in seconds. "Upper" means only the upper body is keyed, so the legs keep walking.

### Sword

| Name | Length | Loop | Priority | Body | Markers |
|---|---|---|---|---|---|
| P_Sword_Equip | 0.43 | | Action2 | upper | Show 0.10, End 0.33 |
| P_Sword_Idle | 2.40 | yes | Action | upper | |
| P_Sword_Slash1 | 0.47 | | Action2 | full | Hit 0.20, End 0.33 |
| P_Sword_Slash2 | 0.47 | | Action2 | full | Hit 0.20, End 0.33 |
| P_Sword_Slash3 | 0.50 | | Action2 | full | Hit 0.27, End 0.40 |
| P_Sword_HeavyCharge | 0.80 | yes | Action2 | full | |
| P_Sword_HeavyRelease | 0.60 | | Action2 | full | Hit 0.20, End 0.50 |
| P_Sword_Slash1_Upper | 0.47 | | Action2 | upper | Hit 0.20, End 0.33 |
| P_Sword_Slash2_Upper | 0.47 | | Action2 | upper | Hit 0.20, End 0.33 |
| P_Sword_Slash3_Upper | 0.50 | | Action2 | upper | Hit 0.27, End 0.40 |

- Slash1 cuts right to left with a step in. Slash2 cuts back left to right. Slash3 is a two-hand overhead chop with a lunge.
- Each slash starts from the pose the one before ends in, so they chain.
- HeavyCharge is a low two-hand wind-up that loops while the button is held. HeavyRelease is a 360° hop spin.
- The `_Upper` copies are extra. They are the same slashes with the legs left out. Play them while the player is moving, so the feet don't slide.

### Pistol

| Name | Length | Loop | Priority | Body | Markers |
|---|---|---|---|---|---|
| P_Pistol_Equip | 0.37 | | Action2 | upper | Show 0.10, End 0.30 |
| P_Pistol_Hold | 1.60 | yes | Action | upper | |
| P_Pistol_Shoot | 0.20 | | Action2 | upper | Release 0.03, End 0.13 |
| P_Pistol_Reload | 1.20 | | Action2 | upper | MagOut 0.30, MagIn 0.73, Rack 1.00, End 1.17 |

- Hold is a one-hand aim. The left arm is out for balance.
- Shoot is a short recoil kick. It can restart every 0.2 s.

### Essence

`P_Essence_Hold` (2.0 s, loop, Action, upper) is the ready pose when an essence is equipped.

| Ability | Key | Cast | Length | Markers | Extra animation |
|---|---|---|---|---|---|
| Fire_1 Blaze Shot | Z | P_Fire_1 | 0.50 | Release 0.23, End 0.40 | |
| Fire_2 Flame Dash | X | P_Fire_2 | 0.47 | Release 0.10, DashEnd 0.37, End 0.40 | |
| Fire_3 Fire Pillar | C | P_Fire_3 | 0.70 | Release 0.37, End 0.57 | |
| Fire_4 Blaze Barrage | V | P_Fire_4 | 0.37 | End 0.30 | P_Fire_4_Hold 0.40 loop: Release 0.07 and 0.27 (one per fireball) |
| Fire_5 Inferno Meteor | F | P_Fire_5 | 1.20 | Release 0.80, End 1.07 | |
| Lightning_1 Spark Bolt | Z | P_Lightning_1 | 0.40 | Release 0.17, End 0.30 | |
| Lightning_2 Thunder Step | X | P_Lightning_2 | 0.37 | Release 0.10, End 0.30 | |
| Lightning_3 Chain Lightning | C | P_Lightning_3 | 0.60 | Release 0.27, End 0.47 | |
| Lightning_4 Storm Strike | V | P_Lightning_4 | 0.90 | Release 0.53, End 0.73 | |
| Lightning_5 Storm Form | F | P_Lightning_5 | 1.10 | Release 0.60, End 0.90 | P_Lightning_5_Form 1.20 loop, upper, Action (play for the 6 s form) |
| Water_1 Water Whip | Z | P_Water_1 | 0.70 | Release 0.20, Release 0.47, End 0.60 | |
| Water_2 Tidal Push | X | P_Water_2 | 0.60 | Release 0.27, End 0.47 | |
| Water_3 Ice Spikes | C | P_Water_3 | 0.67 | Release 0.33, End 0.53 | |
| Water_4 Water Orbs | V | P_Water_4 | 0.50 | Release 0.30 (orbs appear), End 0.40 | P_Water_4_Hold 1.20 loop, upper; P_Water_4_Fire 0.37 (Release 0.13, End 0.27) when the key is let go |
| Water_5 Tsunami | F | P_Water_5 | 1.20 | Release 0.80, End 1.07 | |
| Acid_1 Acid Spit | Z | P_Acid_1 | 0.50 | Release 0.27, End 0.40 | |
| Acid_2 Corrosion Cloud | X | P_Acid_2 | 0.60 | Release 0.30, End 0.47 | |
| Acid_3 Toxic Geyser | C | P_Acid_3 | 0.70 | Release 0.37, End 0.57 | |
| Acid_4 Melt Beam | V | P_Acid_4 | 0.40 | Release 0.33 (beam starts), End 0.40 | P_Acid_4_Channel 0.60 loop while the beam is held |
| Acid_5 Acid Apocalypse | F | P_Acid_5 | 1.10 | Release 0.70, End 0.93 | |

All essence casts are full body and use priority Action3. The ability hold loops are Action3 too.

## Markers

Use `track:GetMarkerReachedSignal("Release"):Connect(...)`.

| Marker | Meaning |
|---|---|
| `Show` | Make the weapon visible in the hand (equip animations). |
| `Hit` | Sword damage frame. Do the hitbox check here. |
| `Release` | Spawn the shot or the ability effect. Water_1 has two: the whip goes out, then cracks. Fire_4_Hold has one per fireball. |
| `End` | The player gets control back. The next combo hit or the next ability may start here. Fade the rest out. |
| `DashEnd` | Fire_2 only: stop moving the player. |
| `MagOut`, `MagIn`, `Rack` | Reload sounds. |

The server should not wait for these signals. They fire on the client that plays the animation. On the server, use the marker times in `PlayerAnimData` instead. Use the signals on the client for effects and sounds.

## Priorities (and why they differ a little from the brief)

The brief asked for Action on attacks and Action2 or higher on casts. These priorities keep that order and add one level for the holds:

- **Action**: the holds (`P_Sword_Idle`, `P_Pistol_Hold`, `P_Essence_Hold`, `P_Lightning_5_Form`). Action beats the arm swing of the default walk and run.
- **Action2**: sword and pistol attacks, the equips, the reload and the heavy charge. They play over the hold. Keep the hold running underneath, and it shows again when the attack fades.
- **Action3**: the essence casts and their hold loops. A cast always wins over a weapon pose.

## Grips

Weapons are modelled with the grip at the origin and the blade or barrel along −Z. Weld the weapon to `RightHand` with:

| Weapon | Grip CFrame (in RightHand space) | Result |
|---|---|---|
| Sword | `CFrame.new(0, -0.05, 0)` | The blade comes out of the thumb side of the fist (hand −Z). The edge faces the way the fingertips point (hand −Y). |
| Pistol | `CFrame.new(0, -0.1, 0) * CFrame.Angles(math.rad(-90), 0, 0)` | The barrel points the way the fingertips point (hand −Y). The top of the gun faces the thumb side (hand −Z). |

- **Motor6D or Weld:** `Part0 = RightHand`, `Part1 = Handle`, `C0 = GRIP`, `C1 = CFrame.new()`.
  - If the mesh import moved the handle's origin to the centre of the mesh, put the grip offset in `C1`.
- **Tool:** set `Tool.Grip = GRIP:Inverse() * RightHand.RightGripAttachment.CFrame`.
- **Check:** play `P_Sword_Idle` and compare it with `1_Sword.mp4`. The blade should point up and forward. If it does not, turn the grip in 90° steps until it does.

## How to import into Roblox

1. In Studio, use Avatar > Rig Builder > R15 Block Rig, or use your own R15 character.
2. Right-click ServerStorage > Insert from File > `PlayerAnims.rbxmx`. You get a Folder of 40 KeyframeSequences.
3. Pick one of these two ways to publish:
   - Right-click a KeyframeSequence > **Save to Roblox**. This is the quickest way.
   - Or put the KeyframeSequences in the rig's `AnimSaves` folder (create it if it is missing). In the Animation Editor, use **… > Load**, then **… > Publish to Roblox**.
4. Copy each new id into `animationId` in `PlayerAnimData.lua`, as `"rbxassetid://123456"`.
5. Publish under the group that owns the game. Otherwise the animations will not play in it.

## Blending

- Fade in about 0.12 s and fade out about 0.15 s (`fadeIn` and `fadeOut` in the data file). Keep fades between 0.1 and 0.15 s.
- Combo: start the next slash at the `End` marker with a 0.08 s fade (`comboFade`). Accept the next button press up to about 0.15 s before End and queue it.
- HeavyCharge to HeavyRelease: a 0.06 s fade keeps the snap.
- Full-body casts: slow or stop the player from the cast start until `End`.
  - The animations stay in place, so move the character in code. Fire_2 moves from Release to DashEnd, and Lightning_2 teleports at Release.
- Do not speed up casts by more than 1.3x, or the wind-up is lost.

## Mobile notes

- Load every track once when the weapon or essence is equipped, and keep the tracks. Loading at the moment of attack makes phones hitch.
- Start attacks when the button is pressed, not when it is let go. The exception is Water_4, where letting go fires the orbs.
- The upper-body holds and the `_Upper` slashes let players keep running with the thumbstick.
- Keep the Release effects small and cheap. The glow in the previews is only a placeholder.

## Reduced Motion

The animations stay the same. With Reduced Motion on:

- no camera shake or camera punch on Hit or Release;
- no FOV kick;
- smaller glows.

There are never full-screen flashes.

## Rig numbers

The dummy's HumanoidRootPart is at (0, 3, 0). Sizes are in studs. Roblox axes: X right, Y up, the character faces −Z. No Motor6D C0 or C1 has a rotation.

| Part | Size | Centre |
|---|---|---|
| HumanoidRootPart | 2 x 2 x 1 | 0, 3, 0 |
| LowerTorso | 2 x 0.4 x 1 | 0, 2.2, 0 |
| UpperTorso | 2 x 1.6 x 1 | 0, 3.2, 0 |
| Head | 1.2 x 1.2 x 1.2 | 0, 4.6, 0 |
| Right/LeftUpperArm | 1 x 1.169 x 1 | ±1.5, 3.369, 0 |
| Right/LeftLowerArm | 1 x 1.052 x 1 | ±1.5, 2.776, 0 |
| Right/LeftHand | 1 x 0.3 x 1 | ±1.5, 2.15, 0 |
| Right/LeftUpperLeg | 1 x 1.217 x 1 | ±0.5, 1.55, 0 |
| Right/LeftLowerLeg | 1 x 1.193 x 1 | ±0.5, 0.78, 0 |
| Right/LeftFoot | 1 x 0.3 x 1 | ±0.5, 0.15, 0 |

| Motor6D | Part0 > Part1 | C0 position | C1 position |
|---|---|---|---|
| Root | HumanoidRootPart > LowerTorso | 0, -1, 0 | 0, -0.2, 0 |
| Waist | LowerTorso > UpperTorso | 0, 0.2, 0 | 0, -0.8, 0 |
| Neck | UpperTorso > Head | 0, 0.8, 0 | 0, -0.6, 0 |
| Right/LeftShoulder | UpperTorso > UpperArm | ±1, 0.563, 0 | ∓0.5, 0.394, 0 |
| Right/LeftElbow | UpperArm > LowerArm | 0, -0.334, 0 | 0, 0.259, 0 |
| Right/LeftWrist | LowerArm > Hand | 0, -0.501, 0 | 0, 0.125, 0 |
| Right/LeftHip | LowerTorso > UpperLeg | ±0.5, -0.2, 0 | 0, 0.45, 0 |
| Right/LeftKnee | UpperLeg > LowerLeg | 0, -0.4, 0 | 0, 0.37, 0 |
| Right/LeftAnkle | LowerLeg > Foot | 0, -0.48, 0 | 0, 0.15, 0 |

The poses store only the joint rotation (the Motor6D `Transform`). The Root pose also stores the body's bob, dip and lean. So the animations fit any normal R15 body, Rthro included. Very long arms reach a little further.

## Rebuilding

The scripts are in `blender/u3/`:

| Script | What it does |
|---|---|
| `r15_rig.py` | The rig, the IK and the sampler. |
| `r15_anims.py` | Every pose and timing. |
| `r15_export.py` | Writes the rbxmx, Lua and JSON files. |
| `r15_render.py` | Blender preview frames and the dummy FBX. |
| `r15_timeline.py` | Which clips each video plays. |
| `r15_video.py` | Captions, mp4s and the contact sheet. |
| `r15_check.py`, `r15_overview.py` | Quick check sheets. |

To rebuild the data, run this from `blender/u3`:

```
python3 r15_export.py ../../Update_3/6_Player_Animations
```
