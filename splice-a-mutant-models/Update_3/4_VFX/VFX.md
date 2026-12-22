# Update 3: VFX library (for the code session)

Effects for the mutant attacks, hits, calm-downs, the 20 Essence abilities, the bosses and the Monster Arena.
Everything here is original art made for this game (maths, noise and hand-drawn shapes). The feel of the abilities
follows the owner's spec; no names, textures or designs are copied from any game.

The numbers below are also in **`vfx_data.json`** (same ids, machine-readable). Build the effects from that file or
from this page; they say the same thing.

## 1. What is in this folder

| Folder | What | Count |
|---|---|---|
| `textures/` | Particle sprites, flipbooks, beam strips and decals (PNG with alpha) | 32 |
| `telegraphs/` | Boss telegraph decals: Circle, Ring, Line, Cone90, Cone60; outline + fill; red and colour-blind (`_CB`) | 20 |
| `hazards/` | Pool decals (fire, ice, acid) and tileable floors (fire, ice, acid, lava) | 7 |
| `fbx/VFX_Projectiles/` | Proj_Fireball, Proj_Meteor, Proj_IceSpike, Proj_AcidOrb, Proj_WaterOrb, Proj_Spike, Proj_WebBall | 7 |
| `fbx/VFX_Boss/` | WeakPoint_Feral, WeakPoint_Frozen, WeakPoint_Abyss, Aura_Enrage | 4 |
| `fbx/VFX_Orbs/` | Orb_Fire, Orb_Lightning, Orb_Water, Orb_Acid (shop display and the orb by the player's hand) | 4 |
| `icons/abilities/` | `Icon_<Essence>_<1-5>` (20) | 20 |
| `icons/essences/` | `Icon_Essence_<Essence>` (4) | 4 |
| `icons/mastery/` | `Icon_Mastery_<15/30/45/60>`: the badge for each unlock step, with its key | 4 |
| `icons/attacks/` | `Icon_Attack_<Type>`: the 12 MutantAttackTypes, for the Stats and Index UI | 12 |
| `previews/` | Labelled sheets of everything, mesh renders, and `VFX_Montage.mp4` (every ability, mocked in 2D) | |
| `tools/` | The scripts that made all of it (Python + numpy + PIL; icons with a headless browser) | |
| `vfx_data.json` | Every effect: layers, numbers per quality, sounds, camera shake, Reduced Motion | 55 effects |

## 2. Rules for every effect

- **Upload** each PNG once as a Decal/Image asset and keep a table `VfxTextures[name] = "rbxassetid://..."`. The
  meshes import with the same FBX pipeline as earlier packs; run `ImportFixup.lua`
  (`9_Earlier_Packs/Walk_Animations/4_Tools/`) once after import (`__Neon_` parts become
  Neon, `__Glass_<Colour>_<NN>` parts become Glass with Transparency NN/100).
- **Pool everything** (emitters, beams, projectile meshes, decal parts, damage numbers). No `Instance.new` in a hit.
  Pre-make the effect templates in `ReplicatedStorage.VFX`, clone them into pools on join.
- **Client only.** The server sends "effect id + position/target + size"; every client draws it. Hits and damage
  stay on the server.
- **LOD:** full effects only within 120 studs of the camera (LOD0). From 120 to 250 studs: only beams, projectile
  meshes and the hit flash. Past 250 studs: nothing. Damage numbers have `MaxDistance` 120.
- **Quality caps** (alive particles per emitter): **High 120 / Medium 40 / Low 10**. Every emitter below has its
  burst or rate for High / Medium / Low, already checked against these caps (alive = burst + rate x max lifetime).
  Use the player's graphics quality (or the game's Performance mode from Update 2: Performance mode = Low).
- **Reduced Motion** (Settings toggle): no camera shake, no light flashes, particles x0.5, plus the change listed
  for each effect. **No effect ever flashes or covers the whole screen.**
- **Camera shake** only for the local player's own abilities and for boss events: offset the camera by a decaying
  random vector (amplitude in studs, `frequency` Hz, over `duration` s). Never for pets or other players.
- **Flat particles** (marked "flat on the ground"): `Orientation = VelocityPerpendicular`, `EmissionDirection =
  Top`, `Speed = 0.01`, `SpreadAngle = 0`, `LockedToPart = true`, on a level part. Then the sprite lies on the
  ground (rings, cracks, splats, summon circles).
- **Flipbooks:** 4x4 grids of 256 px cells in a 1024 px image; set `FlipbookLayout = Grid4x4`. OneShot flipbooks
  play once over the particle's lifetime; Loop uses `FlipbookFramerate`.
- **Beams:** the texture's X axis runs along the beam (left edge at Attachment0, right edge at Attachment1).
  The long strip textures (`*Beam*`) are only for Beams and Trails. Roblox draws every particle on a square, so all
  particle textures here are square (thin shapes such as `VFX_SparkStreak` sit inside a square image).
- **Tinting:** most textures are white or grey; `Color` tints them. Coloured textures (use Color white):
  `VFX_Fire_4x4`, `VFX_TongueBeam`, `VFX_IceShard`, `VFX_GroundCrack` (dark), all `HZ_*` hazards and the red
  telegraphs.
- **Flames:** `VFX_Fire_4x4` and `VFX_FireMask_4x4` point up. Keep Rotation between -10 and 10 for standing
  flames; use a random rotation only for blasts and trails.
- **Mutant sizes:** mutant attack effects are sized for a 4-stud mutant. Multiply Size, Speed and Shape radius by
  (mutant height / 4); giants and bosses use the same effects scaled up.
- **Attachments (mutants):** `2_Mutant_Animations/data/_index/<Body>.json` (key `attach`) gives `Mouth`, `HeadTop`,
  `Chest`, `HitCentre`, `FeetCentre`, `ClawL`, `ClawR`, `TailTip`, `Stinger`, `Spinner` (not every body has all).
  Hit effects go on the target's `HitCentre`; Tongue beam and bites on `Mouth`; Web shots on `Spinner` (else
  `Mouth`); Strike on `Stinger` (else `Mouth`); claw marks on `ClawL`/`ClawR`; slams, dust and ground rings on
  `FeetCentre`; Electric on `Chest`; Spikes on `TailTip` (else `Chest`); Sword trails on the blade prop.
- **Attachments (player):** Player abilities use `RightHand`/`LeftHand` attachments
  (`RightGripAttachment`), and the cast markers in `6_Player_Animations/` (`Release`, `Hit`, `End`).
- **Hit-stop** (0.05 s) and knockback are gameplay (the spec); the matching effects are `Hit_Flash` and
  `Knockback_Puff`.

## 3. Boss telegraphs (spec 5)

Two flat parts on the ground per telegraph, each with a Decal on its Top face: the **outline** (whole danger area,
appears at once) and the **fill** (grows during the wind-up, 0.8-1.2 s from the boss config). At the hit, the fill
goes solid for 0.06 s, then both fade out in 0.15 s.

| Shape | Image | How the fill grows |
|---|---|---|
| Circle | `TG_Circle_*` 512 x 512 | scale about the centre, 0 -> full |
| Ring (donut, safe middle = 45% of the radius) | `TG_Ring_*` 512 x 512 | full size; Decal.Transparency 0.9 -> 0.35 |
| Line (charge path) | `TG_Line_*` 256 x 1024, far end at the top, chevrons point that way | from the start edge to the far end |
| Cone 90 / Cone 60 | `TG_Cone90_*` 724 x 512, `TG_Cone60_*` 512 x 512; apex at the bottom centre, radius = image height | scale about the apex |

Colour-blind mode (a Settings toggle) swaps every telegraph to its `_CB` texture: yellow and white stripes with a
dark edge, readable without red.

## 4. Meshes

| Mesh | Size (studs) | Pivot | Use |
|---|---|---|---|
| Proj_Fireball | 0.9 x 1.6 x 0.9 | centre; flies -Z | Blaze Shot, Blaze Barrage (x0.7), fire bosses |
| Proj_Meteor | 5.5 across | centre; leading face -Z | Inferno Meteor, boss meteor drops |
| Proj_IceSpike | 0.6 x 2.6 | centre; points -Z | Ice Spikes (stand them up), Frost bosses, frost pistols |
| Proj_AcidOrb | 1.0 x 1.7 | centre; flies -Z | Acid Spit, acid bosses |
| Proj_WaterOrb | 1.3 across | centre | Water Orbs, Water Whip tip, bubble pistols |
| Proj_Spike | 0.3 x 1.5 | centre; points -Z | Spike volleys (mutants and bosses) |
| Proj_WebBall | 1.3 across | centre | Web shots |
| WeakPoint_Feral / _Frozen / _Abyss | 2.6 wide x 1.9 tall / 2.4 x 3.0 / 2.4 x 2.5 | bottom; glow up | weld 2-4 onto each boss, up = out of the skin; scale with the boss |
| Aura_Enrage | 10 across | centre | boss enrage shell: Material ForceField, scale 1.2 x boss |
| Orb_Fire / _Lightning / _Water / _Acid | 1.4 across | centre | Essence Shop display, the orb floating by the hand |

All meshes are small and cheap (124 to 1,840 triangles). Neon parts glow on their own; add the listed emitters.

## 5. Icons

All icons are 512 x 512 PNG with transparent corners, bold enough to read at 64 px and 40 px
(`previews/Sheet_Icons_PhoneSize.png`). The UI puts the key (Z X C V F) and the cooldown sweep on top of the
ability icons; the icons do not include them.

| Key | Fire | Lightning | Water | Acid |
|---|---|---|---|---|
| Z (0) | `Icon_Fire_1` Blaze Shot | `Icon_Lightning_1` Spark Bolt | `Icon_Water_1` Water Whip | `Icon_Acid_1` Acid Spit |
| X (15) | `Icon_Fire_2` Flame Dash | `Icon_Lightning_2` Thunder Step | `Icon_Water_2` Tidal Push | `Icon_Acid_2` Corrosion Cloud |
| C (30) | `Icon_Fire_3` Fire Pillar | `Icon_Lightning_3` Chain Lightning | `Icon_Water_3` Ice Spikes | `Icon_Acid_3` Toxic Geyser |
| V (45) | `Icon_Fire_4` Blaze Barrage | `Icon_Lightning_4` Storm Strike | `Icon_Water_4` Water Orbs | `Icon_Acid_4` Melt Beam |
| F (60) | `Icon_Fire_5` Inferno Meteor | `Icon_Lightning_5` Storm Form | `Icon_Water_5` Tsunami | `Icon_Acid_5` Acid Apocalypse |

Mastery badges show the key that unlocks at that step: `Icon_Mastery_15` (X, bronze), `_30` (C, silver), `_45` (V,
gold), `_60` (F, prismatic). Attack-type icons: `Icon_Attack_<Sword|Tongue|Web|ClawBite|Strike|Pincer|Dive|Ram|
Electric|Slam|Spikes|Default>`.

## 6. Effects

Each effect lists its layers. Counts are **High / Medium / Low**. Sizes are in studs. "Sound" is a short brief for
the sound designer (no files in this pack).


### 6.1 Combat feedback (every fight)

#### `Hit_Flash`: Hit flash on the target (every hit)

*When:* the `Hit` marker of any attack animation.

- **Highlight**: fill #FFFFFF at 0.35, outline 1, 0.12 s. *Pool at most 8 Highlights per client (Roblox draws only 31); tween FillTransparency 0.35 -> 1 over 0.12 s, then park the Highlight.*
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.8 -> 4.2 · transp 0 -> 0.2 -> 1 · colour #FFFFFF · light 1
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFFFFF · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* short soft smack; pitch up 5% per combo hit. *Camera shake:* none. *Reduced Motion:* Highlight at 0.6 only, no star or sparks.

#### `Knockback_Puff`: Dust puff at the feet when a target is knocked back

*When:* when the knockback starts.

- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 5/2/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1.5 -> 3.5 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 3/1/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1 -> 2.4 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- *Sound:* light whoosh + scuff. *Camera shake:* none. *Reduced Motion:* One puff of 2 particles.

#### `Death_Dissolve`: Calm-down dissolve: the monster falls asleep and fades into soft sparkles (never called a 'death' in player text)

*When:* the end of the Death animation (it ends lying still): fade all parts 0 -> 1 over 0.8 s with the sparkles.

- **Sparkles** (particles): `VFX_Mote.png` · burst 30/10/2 (High/Med/Low) · life 0.8 to 1.3 s · speed 1 to 3 · size 0.6 -> 0.1 · transp 0 -> 1 · colour #BDF4FF · light 1 · accel 0,6,0. *Shape Box sized to the model's bounding box; Color = the mutant's main colour*
- **DissolveCard** (particles): `VFX_Dissolve_4x4.png` · Grid4x4 OneShot · burst 1/1/1 (High/Med/Low) · life 0.8 s · size 4 -> 4.5 · transp 0.2 -> 0.6 · colour #FFFFFF · light 0.6 · rotation 0. *Size = model height; optional, it reads best on small monsters*
- **GroundRing** (particles): `VFX_RingThin.png` · burst 1/1/1 (High/Med/Low) · life 0.6 s · size 2 -> 6 · transp 0.1 -> 0.5 -> 1 · colour #BDF4FF · light 0.8 · flat on the ground · rotation 0
- *Sound:* soft chime going down + small 'poof'. *Camera shake:* none. *Reduced Motion:* Fade the parts only (Transparency 0 -> 1 over 0.8 s) with 5 sparkles.

#### `DamageNumber_Pop`: Damage number (pooled BillboardGui, 20 per client)

*When:* every damage event on the client that sees it (merge hits on the same target within 0.1 s).

- **Number** (BillboardGui, pool 20): font FredokaOne (Enum.Font.FredokaOne), UDim2 4 x 2 studs, offset [0, 2.5, 0], AlwaysOnTop, MaxDistance 120. TextLabel scale 0 -> 1.25 in 0.08 s (Back out) -> 1.0 in 0.08 s; rise 3 studs and fade over 0.6 s; random X offset +-1 stud. Colours: normal #FFFFFF, crit_or_weakpoint #FFD23F, essence essence main colour, poison_tick #86FF3D (70% size), pet #BDF4FF (80% size), player_hurt #FF5B5B. UIStroke 2 px #14121C. short form: 1.2K, 3.4M, 5.6B.
- *Sound:* none (the hit sound covers it). *Camera shake:* none. *Reduced Motion:* No scale pop: fade in place, rise 1 stud.

#### `Poison_Tick`: Poison damage over time (Strike attacks, Acid essence)

*When:* while the DoT runs.

- **PoisonBubbles** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 6/2/1 per s (High/Med/Low) · life 0.5 to 0.7 s · speed 1 to 2 · size 0.6 -> 0.9 · transp 0.1 -> 0.6 · colour #86FF3D · light 0.4 · accel 0,2,0 · locked to part
- **Highlight**: fill #86FF3D at 0.85, outline 0.4. *while poisoned; outline green*
- *Sound:* tiny fizz on each tick. *Camera shake:* none. *Reduced Motion:* Outline only, no bubbles.

#### `Slow_Debuff`: Web slow (-30% for 2 s)

*When:* when a Web hit lands.

- **WebSplat** (ground decal): `VFX_WebSplat.png` · 1.6 x target width · 2.0 s · colour #F4F4FF. *flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; fade Decal.Transparency 0 -> 1 over the last 30%*
- **WebBits** (particles): `VFX_WebSplat.png` · burst 3/1/1 (High/Med/Low) · life 2 s · size 1.5 · transp 0.2 -> 0.3 -> 1 · colour #F4F4FF · rotation -40 to 40 · locked to part
- **Highlight**: fill #D8DEE6 at 0.7, outline 1. *while slowed*
- *Sound:* sticky stretch. *Camera shake:* none. *Reduced Motion:* Decal only.


### 6.2 Mutant attack types (spec 4)

#### `Atk_Default`: Headbutt / body slam (Default)

*When:* Attack1 / Attack2 `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.56 -> 3.64 · transp 0 -> 0.2 -> 1 · colour #FFFFFF · light 1
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 4/1/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1.5 -> 3.5 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 5/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFF4DC · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* cartoon 'bonk' thump. *Camera shake:* none. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Atk_ClawBite`: Claw swipe + bite lunge (ClawBite)

*When:* Attack1 = claw, Attack2 = bite lunge; `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **ClawMarks** (particles): `VFX_SparkStreak.png` · burst 3/1/1 (High/Med/Low) · life 0.16 to 0.2 s · size 2.6 -> 2.2 · transp 0 -> 0.2 -> 1 · colour #FFFFFF -> #FF5B5B · light 1 · rotation -38 to -32 · squash -0.4. *spawn 3 marks side by side 0.5 studs apart (Attack1 = claws)*
- **BiteSnap** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.1 to 0.12 s · size 1.6 -> 3 · transp 0 -> 1 · colour #FF5B5B · light 1. *Attack2 = bite*
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FF8A7A · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* swipe 'shhk' (claw), wet chomp (bite). *Camera shake:* none. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Atk_Tongue`: Tongue whip (Tongue): pulls small targets

*When:* Attack1 `Release` -> `Hit`. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **Tongue** (Beam): `VFX_TongueBeam.png` · width 0.55 -> 0.4 · colour #FFFFFF · light 0 · Stretch · CurveSize 1.5 / -1 · segments 12. *Attachment0 = the `Mouth` attachment, Attachment1 = a tip Attachment that the code moves: out to the target in 0.12 s, holds 0.05 s, back in 0.15 s. Tween CurveSize0 1.5 -> 0 while it goes out.*
- **TipSplat** (particles): `VFX_SlimeSplat.png` · burst 1/1/1 (High/Med/Low) · life 0.25 s · size 0.8 -> 1.6 · transp 0 -> 1 · colour #FF7B93
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.2 -> 2.8 · transp 0 -> 0.2 -> 1 · colour #FF7B93 · light 1
- *Sound:* elastic 'thwip' out, wet 'slurp' back. *Camera shake:* none. *Reduced Motion:* Beam only, no splat.

#### `Atk_Web`: Web shot (slows 30% for 2 s) + bite (Web)

*When:* Attack1 = web shot (`Release`), Attack2 = bite (use Atk_ClawBite's BiteSnap). *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **Projectile** (mesh): `fbx/VFX_Projectiles/Proj_WebBall.fbx`. *flies 45 studs/s from the mouth `Release` marker; spin 360 deg/s; pooled (8)*
- **WebTrail** (Trail): `VFX_WebStrandBeam.png` · lifetime 0.25 · colour #F4F4FF · light 0.2 · two attachments 0.4 studs apart across the moving part
- **ImpactStrands** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.3 to 0.4 s · speed 6 to 10 · size 1.2 -> 0.6 · transp 0 -> 1 · colour #F4F4FF · VelocityParallel · shape Sphere
- **+ Slow_Debuff**: on hit, play Slow_Debuff
- *Sound:* 'pfft' shot, sticky splat. *Camera shake:* none. *Reduced Motion:* Projectile only; decal on hit.

#### `Atk_Strike`: Fast strike + poison (Strike)

*When:* Attack1 / Attack2 `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **LungeLines** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.12 to 0.18 s · speed 20 to 30 · size 1.2 -> 0.2 · transp 0.1 -> 1 · colour #E2FFB0 · light 0.8 · VelocityParallel · emit Back · spread 10. *emitted backwards from the head*
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.44 -> 3.36 · transp 0 -> 0.2 -> 1 · colour #86FF3D · light 1
- **VenomBurst** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · burst 5/2/1 (High/Med/Low) · life 0.35 to 0.5 s · speed 4 to 8 · size 0.5 -> 0.8 · transp 0 -> 1 · colour #86FF3D · light 0.5 · shape Sphere
- **+ Poison_Tick**: the DoT that follows
- *Sound:* hiss + snap. *Camera shake:* none. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Atk_Pincer`: Pincer / blade snap (Pincer)

*When:* Attack1 / Attack2 `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **SnapArcs** (particles): `VFX_SparkStreak.png` · burst 2/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 2 -> 1.4 · transp 0 -> 1 · colour #FFD3B4 · light 1 · rotation 60 · squash -0.3. *two marks mirrored: Rotation 60 and -60 (second emitter)*
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.44 -> 3.36 · transp 0 -> 0.2 -> 1 · colour #FF8B6A · light 1
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFD3B4 · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* hard 'clack'. *Camera shake:* none. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Atk_Dive`: Dive from the air (Dive)

*When:* Attack1 starts the dive; `Hit` at the ground. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **DiveTrail** (Trail): `VFX_EnergyBeam.png` · lifetime 0.22 · colour #FFFFFF -> #8FE3FF · light 0.8 · two attachments 1.4 studs apart across the moving part
- **SpeedLines** (particles): `VFX_SparkStreak.png` · rate 30/9.9/2.4 per s (High/Med/Low) · life 0.12 to 0.2 s · speed 25 to 35 · size 1.4 -> 0.2 · transp 0.2 -> 1 · colour #FFFFFF · light 0.6 · VelocityParallel · emit Back · spread 15. *only while diving*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.35 s · size 1 -> 7 · transp 0.1 -> 0.5 -> 1 · colour #8FE3FF · light 1 · flat on the ground · rotation 0
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 6/2/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1.5 -> 3.5 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.56 -> 3.64 · transp 0 -> 0.2 -> 1 · colour #8FE3FF · light 1
- *Sound:* rising whistle, then thud. *Camera shake:* none. *Reduced Motion:* Trail and ring only.

#### `Atk_Ram`: Charge / ram + bite (Ram)

*When:* Attack1 = charge (impact `Hit`), Attack2 = bite (ClawBite BiteSnap). *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **ChargeDust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 2 to 4 · size 1.2 -> 2.6 · transp 0.4 -> 1 · colour #C9BFAE · drag 3 · emit Back · spread 30. *at the feet while charging*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.3 s · size 1 -> 6 · transp 0.1 -> 0.5 -> 1 · colour #FFB020 · light 1 · flat on the ground · rotation 0
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.8 -> 4.2 · transp 0 -> 0.2 -> 1 · colour #FFB020 · light 1
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 8/3/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFE58A · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* hoof drum roll, heavy thump. *Camera shake:* none. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Atk_Electric`: Electric sting AoE (Electric)

*When:* Attack1 `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **Arcs** (particles): `VFX_Electric_4x4.png` · Grid4x4 Random · burst 8/3/1 (High/Med/Low) · life 0.12 to 0.2 s · size 2 -> 2.6 · transp 0 -> 1 · colour #FFFFFF -> #7FDBFF · light 1 · shape Sphere. *Shape radius = AoE radius (base 6)*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.3 s · size 1 -> 12 · transp 0.1 -> 0.5 -> 1 · colour #7FDBFF · light 1 · flat on the ground · rotation 0
- **Light** (PointLight): #7FDBFF, brightness 3, range 12, 0.15 s. *tween Brightness to 0 over `time` s*
- *Sound:* electric crackle + zap. *Camera shake:* none. *Reduced Motion:* Ring only, no light flash.

#### `Atk_Slam`: Ground slam AoE (Slam)

*When:* Attack1 `Hit` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **Crack** (particles): `VFX_GroundCrack.png` · burst 1/1/1 (High/Med/Low) · life 1.2 s · size 8 · transp 0.1 -> 0.2 -> 1 · colour #FFFFFF · flat on the ground. *Size = AoE diameter (base 8)*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.35 s · size 1 -> 9 · transp 0.1 -> 0.5 -> 1 · colour #FFE6C2 · light 1 · flat on the ground · rotation 0
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 12/4/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1.5 -> 4 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **Rocks** (particles): `VFX_Spike.png` · burst 6/2/1 (High/Med/Low) · life 0.5 to 0.7 s · speed 10 to 16 · size 0.6 -> 0.4 · transp 0 -> 0 -> 1 · colour #8A7B6A · accel 0,-50,0 · rotspeed -200 to 200 · spread 35
- *Sound:* deep 'whump' + rubble. *Camera shake:* none. *Reduced Motion:* Crack and ring only.

#### `Atk_Spikes`: Spike volley (Spikes)

*When:* Attack1 `Release` marker. *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **Projectile** (mesh): `fbx/VFX_Projectiles/Proj_Spike.fbx`. *5 spikes in a 30-degree fan, 60 studs/s, pooled (20)*
- **SpikeTrail** (Trail): `VFX_EnergyBeam.png` · lifetime 0.12 · colour #E9E2CF · light 0.5 · two attachments 0.25 studs apart across the moving part
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 0.96 -> 2.24 · transp 0 -> 0.2 -> 1 · colour #E9E2CF · light 1
- *Sound:* quick 'fft-fft-fft'. *Camera shake:* none. *Reduced Motion:* 3 spikes, no trails.

#### `Atk_Sword`: Blade combo, 3 hits, the last one wide (Sword: Reaper, Sentinel)

*When:* Attack1/2/3, AttackHeavy (wide arc: add the ring). *Size:* Sizes are for a 4-stud mutant: multiply every Size, Speed and radius by (mutant height / 4).

- **BladeTrail** (Trail): `VFX_EnergyBeam.png` · lifetime 0.18 · colour #FFFFFF -> #B04DFF · light 1 · two attachments blade length studs apart across the moving part. *Attachments at the blade's base and tip (Reaper scythe, Prop_Sentinel_Blade). Enable from the wind-up end to the `Hit` marker.*
- **HitStar** (particles): `VFX_HitStar.png` · burst 1/1/1 (High/Med/Low) · life 0.12 to 0.14 s · size 1.56 -> 3.64 · transp 0 -> 0.2 -> 1 · colour #E8DAFF · light 1
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #E8DAFF · light 1 · VelocityParallel · shape Sphere · drag 6
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.3 s · size 1 -> 10 · transp 0.1 -> 0.5 -> 1 · colour #B04DFF · light 1 · flat on the ground · rotation 0
- *Sound:* steel swish x3, the last one heavier. *Camera shake:* none. *Reduced Motion:* Trail only.


### 6.3 Essence abilities (spec 7 and 10)

#### `Fire_1`: Blaze Shot: fireball

*When:* P_Fire_1 `Release` marker. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base hit radius 4.

- **CastFlash** (particles): `VFX_SoftGlow.png` · burst 1/1/1 (High/Med/Low) · life 0.15 s · size 1.5 -> 3 · transp 0 -> 1 · colour #FFD23F · light 1. *at the RightHand attachment*
- **Projectile** (mesh): `fbx/VFX_Projectiles/Proj_Fireball.fbx`. *80 studs/s, range 70; pooled (6)*
- **FlameTrail** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 32 fps · rate 40/13.2/3.2 per s (High/Med/Low) · life 0.25 to 0.35 s · speed 1 to 3 · size 1.6 -> 0.2 · transp 0.05 -> 1 · colour #FFD23F -> #FF7A1A -> #C2260B · light 0.9
- **Smoke** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · rate 10/3.3/1 per s (High/Med/Low) · life 0.5 to 0.8 s · speed 2 to 5 · size 0.8 -> 2.2 · transp 0.4 -> 1 · colour #4A4552 · drag 2 · accel 0,3,0 · rotspeed -30 to 30
- **Light** (PointLight): #FF7A1A, brightness 2, range 10. *on the projectile, steady*
- **FireBurst** (particles): `VFX_Fire_4x4.png` · Grid4x4 OneShot · burst 10/3/1 (High/Med/Low) · life 0.35 to 0.55 s · speed 8 to 14 · size 1.5 -> 3.5 · transp 0 -> 1 · colour #FFFFFF · light 0.8 · shape Sphere · drag 5
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 12/4/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel · shape Sphere · drag 6
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.3 s · size 1 -> 8 · transp 0.1 -> 0.5 -> 1 · colour #FF7A1A · light 1 · flat on the ground · rotation 0
- **Scorch** (ground decal): `VFX_GroundCrackGlow.png` · 5 x 5 · 1.5 s · colour #FF7A1A. *flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; fade Decal.Transparency 0 -> 1 over the last 30%*
- *Sound:* whoosh on cast, soft boom on hit. *Camera shake:* 0.15 studs, 0.1 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Fire_2`: Flame Dash: dash with a fire trail

*When:* P_Fire_2 `Release`. *Size:* Dash 20 studs in 0.25 s.

- **DashTrail** (Trail): `VFX_EnergyBeam.png` · lifetime 0.35 · colour #FFD23F -> #C2260B · light 1 · two attachments 2.5 studs apart across the moving part. *on the UpperTorso, 2.5 studs between the attachments*
- **FirePatch** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 30 fps · rate 12/4/1 per s (High/Med/Low) · life 0.5 to 0.8 s · speed 2 to 4 · size 1.8 -> 0.4 · transp 0.1 -> 1 · colour #FFD23F -> #C2260B · light 0.9 · shape Disc · rotation -10 to 10. *one emitter per patch: drop a patch every 2.5 studs along the dash (8 patches max), each lives 2 s*
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 4/1/1 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 1.5 -> 3.5 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **Light** (PointLight): #FF7A1A, brightness 2, range 12, 0.4 s. *tween Brightness to 0 over `time` s*
- *Sound:* roaring whoosh. *Camera shake:* 0.1 studs, 0.15 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Fire_3`: Fire Pillar: eruption under the target

*When:* P_Fire_3 `Release` (+0.35 s). *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 5.

- **Warn** (particles): `VFX_RingThin.png` · burst 1/1/1 (High/Med/Low) · life 0.35 s · size 10 -> 9 · transp 0.6 -> 0.2 · colour #FF7A1A · light 1 · flat on the ground · rotation 0. *0.35 s warning ring; player abilities never use the red boss telegraph*
- **Pillar** (particles): `VFX_Fire_4x4.png` · Grid4x4 Loop 24 to 32 fps · rate 110/36.3/8.8 per s (High/Med/Low) · life 0.55 to 0.7 s · speed 30 to 40 · size 4 -> 1.2 · transp 0 -> 0.2 -> 1 · colour #FFFFFF · light 0.9 · shape Cylinder · rotation -10 to 10. *runs 0.6 s; Shape radius 5*
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 20/7/2 (High/Med/Low) · life 0.18 to 0.32 s · speed 20 to 35 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel · shape Sphere · drag 6
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.4 s · size 2 -> 12 · transp 0.1 -> 0.5 -> 1 · colour #FF7A1A · light 1 · flat on the ground · rotation 0
- **Light** (PointLight): #FF7A1A, brightness 5, range 18, 0.6 s. *tween Brightness to 0 over `time` s*
- **Scorch** (ground decal): `VFX_GroundCrackGlow.png` · 10 x 10 · 2.0 s · colour #FF7A1A. *flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; fade Decal.Transparency 0 -> 1 over the last 30%*
- *Sound:* rumble, then a roaring burst. *Camera shake:* 0.3 studs, 0.2 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Fire_4`: Blaze Barrage: hold to fire rapid fireballs

*When:* P_Fire_4_Hold loop; one shot per 0.12 s. *Size:* Hit radius per fireball 2.5.

- **HandFlame** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 30 fps · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.25 to 0.4 s · speed 1 to 2 · size 1.2 -> 0.2 · transp 0 -> 1 · colour #FFD23F -> #C2260B · light 1 · rotation -10 to 10 · locked to part. *on both hands while held*
- **Projectile** (mesh): `fbx/VFX_Projectiles/Proj_Fireball.fbx`. *scale 0.7; one every 0.12 s while held (max 2.4 s = 20 shots); 90 studs/s; pooled (10)*
- **FlameTrail** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 32 fps · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.25 to 0.35 s · speed 1 to 3 · size 1.1 -> 0.2 · transp 0.05 -> 1 · colour #FFD23F -> #FF7A1A -> #C2260B · light 0.9
- **FireBurst** (particles): `VFX_Fire_4x4.png` · Grid4x4 OneShot · burst 4/1/1 (High/Med/Low) · life 0.35 to 0.55 s · speed 8 to 14 · size 1 -> 2.4 · transp 0 -> 1 · colour #FFFFFF · light 0.8 · shape Sphere · drag 5
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel · shape Sphere · drag 6
- *Sound:* rapid 'fwoom' loop, small pops. *Camera shake:* 0.05 studs, 0.05 s, 18 Hz. *Reduced Motion:* Every 2nd fireball has a trail; no shake.

#### `Fire_5`: Inferno Meteor: a huge meteor

*When:* P_Fire_5 `Release`. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 14.

- **Warn** (particles): `VFX_RingThin.png` · burst 1/1/1 (High/Med/Low) · life 1 s · size 30 -> 28 · transp 0.7 -> 0.2 · colour #FF7A1A · light 1 · flat on the ground · rotation 0
- **Meteor** (mesh): `fbx/VFX_Projectiles/Proj_Meteor.fbx`. *starts 60 studs up and 35 degrees back, lands in 0.9 s, spins 90 deg/s*
- **MeteorFlames** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 32 fps · rate 80/26.4/6.4 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 4 to 8 · size 6 -> 1 · transp 0 -> 1 · colour #FFD23F -> #FF7A1A -> #C2260B · light 1 · shape Sphere
- **Smoke** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · rate 30/9.9/2.4 per s (High/Med/Low) · life 1 to 1.4 s · speed 2 to 5 · size 3 -> 8 · transp 0.4 -> 1 · colour #4A4552 · drag 2 · accel 0,3,0 · rotspeed -30 to 30
- **Light** (PointLight): #FF7A1A, brightness 6, range 40. *on the meteor*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.45 s · size 3 -> 32 · transp 0.1 -> 0.5 -> 1 · colour #FFD23F · light 1 · flat on the ground · rotation 0
- **FireBurst** (particles): `VFX_Fire_4x4.png` · Grid4x4 OneShot · burst 40/13/3 (High/Med/Low) · life 0.35 to 0.55 s · speed 8 to 14 · size 3 -> 7 · transp 0 -> 1 · colour #FFFFFF · light 0.8 · shape Sphere · drag 5
- **Smoke** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 30/10/2 (High/Med/Low) · life 0.9 to 1.3 s · speed 2 to 5 · size 4 -> 10 · transp 0.4 -> 1 · colour #4A4552 · drag 2 · accel 0,3,0 · rotspeed -30 to 30
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 40/13/3 (High/Med/Low) · life 0.18 to 0.32 s · speed 30 to 55 · size 1.2 -> 0.05 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel · shape Sphere · drag 6
- **Crater** (ground decal): `VFX_GroundCrackGlow.png` · 28 x 28 · 3.0 s · colour #FF7A1A. *flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; fade Decal.Transparency 0 -> 1 over the last 30%*
- **LingerFire** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 30 fps · rate 10/3.3/1 per s (High/Med/Low) · life 0.6 to 0.9 s · speed 2 to 4 · size 2.5 -> 0.5 · transp 0.1 -> 1 · colour #FFD23F -> #C2260B · light 0.9 · shape Cylinder · rotation -10 to 10. *3 s after the impact, Shape radius 12*
- *Sound:* falling roar that grows, then a huge boom. *Camera shake:* 0.8 studs, 0.5 s, 18 Hz. *Reduced Motion:* No shake; 50% particles; the light does not flash.

#### `Lightning_1`: Spark Bolt: instant bolt

*When:* P_Lightning_1 `Release`. *Size:* Range 60, instant.

- **Bolt** (Beam): `VFX_BoltBeam_A.png` · width 1.2 -> 0.5 · colour #FFFFFF -> #FFE83D · light 1 · Stretch · segments 1 · lives 0.2 s. *hand -> target; swap Texture between VFX_BoltBeam_A and _B every 0.05 s; tween Width0 1.2 -> 0.3 and Transparency 0 -> 1 over 0.2 s*
- **ImpactArcs** (particles): `VFX_Electric_4x4.png` · Grid4x4 Random · burst 3/1/1 (High/Med/Low) · life 0.12 to 0.18 s · size 2.5 -> 3 · transp 0 -> 1 · colour #FFFFFF -> #7FDBFF · light 1 · shape Sphere
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 10/3/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 15 to 25 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFE83D · light 1 · VelocityParallel · shape Sphere · drag 6
- **Light** (PointLight): #7FDBFF, brightness 4, range 14, 0.12 s. *tween Brightness to 0 over `time` s*
- *Sound:* sharp crack. *Camera shake:* 0.1 studs, 0.08 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Lightning_2`: Thunder Step: flash dash

*When:* P_Lightning_2 `Release`. *Size:* Teleport-dash 25 studs.

- **Flash** (particles): `VFX_SoftGlow.png` · burst 1/1/1 (High/Med/Low) · life 0.15 s · size 6 -> 9 · transp 0.2 -> 1 · colour #FFE83D · light 1. *at the start point and again at the end point*
- **Arcs** (particles): `VFX_Electric_4x4.png` · Grid4x4 Random · burst 4/1/1 (High/Med/Low) · life 0.12 to 0.2 s · size 2.5 -> 3 · transp 0 -> 1 · colour #FFFFFF -> #7FDBFF · light 1
- **Streak** (Beam): `VFX_BoltBeam_B.png` · width 2 -> 2 · colour #FFE83D · light 1 · Stretch · segments 1 · lives 0.15 s. *start -> end point*
- **Afterimages** x2: 2 afterimages: clone the avatar's visible parts (pooled), Material ForceField, Color #FFE83D, fade 0.25 s, 0.06 s apart
- **Light** (PointLight): #7FDBFF, brightness 3, range 12, 0.15 s. *tween Brightness to 0 over `time` s*
- *Sound:* 'zip' + small thunder pop. *Camera shake:* 0.12 studs, 0.1 s, 18 Hz. *Reduced Motion:* No ghosts; one flash.

#### `Lightning_3`: Chain Lightning: jumps to 4 targets

*When:* P_Lightning_3 `Release`. *Size:* Jump range 18 studs.

- **ChainBolt** (Beam): `VFX_BoltBeam_A.png` · width 1 -> 0.8 · colour #FFFFFF -> #FFE83D · light 1 · Stretch · segments 1 · lives 0.25 s. *one beam per jump, 0.08 s apart: hand -> 1 -> 2 -> 3 -> 4; swap A/B textures every 0.05 s*
- **ImpactArcs** (particles): `VFX_Electric_4x4.png` · Grid4x4 Random · burst 3/1/1 (High/Med/Low) · life 0.12 to 0.18 s · size 2.2 -> 2.8 · transp 0 -> 1 · colour #FFFFFF -> #7FDBFF · light 1 · shape Sphere. *on every target*
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 8/3/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFE83D · light 1 · VelocityParallel · shape Sphere · drag 6
- **Light** (PointLight): #7FDBFF, brightness 3, range 12, 0.12 s. *one per target*
- *Sound:* crackle that jumps (4 quick zaps, rising pitch). *Camera shake:* 0.12 studs, 0.15 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Lightning_4`: Storm Strike: lightning rain

*When:* P_Lightning_4 `Release`. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 12.

- **StormCloud** (particles): `VFX_FogSheet.png` · rate 8/2.6/1 per s (High/Med/Low) · life 2 to 3 s · speed 0.5 to 1 · size 12 -> 18 · transp 1 -> 0.35 -> 0.35 -> 1 · colour #2A3670 · shape Disc · rotspeed -10 to 10. *30 studs above the target point; Shape radius 14; runs 2 s*
- **StrikeBolt** (Beam): `VFX_BoltBeam_B.png` · width 1.6 -> 1 · colour #7FDBFF -> #FFFFFF · light 1 · Stretch · segments 1 · lives 0.12 s. *every 0.15 s for 2 s: cloud -> a random point within radius 12 (13 bolts)*
- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.25 s · size 1 -> 6 · transp 0.1 -> 0.5 -> 1 · colour #7FDBFF · light 1 · flat on the ground · rotation 0
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 6/2/1 (High/Med/Low) · life 0.18 to 0.32 s · speed 12 to 20 · size 0.5 -> 0.05 · transp 0 -> 1 · colour #FFE83D · light 1 · VelocityParallel · shape Sphere · drag 6
- **Light** (PointLight): #7FDBFF, brightness 4, range 16, 0.12 s. *per bolt*
- *Sound:* rolling thunder + crack per bolt. *Camera shake:* 0.15 studs, 2 s, 10 Hz. *Reduced Motion:* 5 bolts, no light flashes, no shake.

#### `Lightning_5`: Storm Form: 6 s form, every attack chains

*When:* P_Lightning_5 `Release`; P_Lightning_5_Form loops.

- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.45 s · size 2 -> 20 · transp 0.1 -> 0.5 -> 1 · colour #FFE83D · light 1 · flat on the ground · rotation 0
- **EnterFlash** (particles): `VFX_SoftGlow.png` · burst 1/1/1 (High/Med/Low) · life 0.25 s · size 6 -> 14 · transp 0.3 -> 1 · colour #FFE83D · light 1
- **BodyArcs** (particles): `VFX_Electric_4x4.png` · Grid4x4 Random · rate 14/4.6/1.1 per s (High/Med/Low) · life 0.15 to 0.25 s · size 2 -> 3 · transp 0 -> 1 · colour #FFFFFF -> #7FDBFF · light 1 · locked to part. *Shape = the avatar's box; 6 s*
- **Motes** (particles): `VFX_Mote.png` · rate 10/3.3/1 per s (High/Med/Low) · life 0.6 to 1 s · speed 1 to 3 · size 0.5 -> 0.1 · transp 0 -> 1 · colour #FFE83D · light 1 · accel 0,4,0
- **Highlight**: fill #FFE83D at 0.85, outline 0.2, 6 s. *for the 6 s*
- **Light** (PointLight): #FFE83D, brightness 2, range 14. *steady for 6 s*
- **+ Lightning_3**: every attack in the form adds a 2-jump chain
- *Sound:* power-up roar of thunder, then a buzzing hum loop. *Camera shake:* 0.4 studs, 0.3 s, 18 Hz. *Reduced Motion:* Outline only plus 3 arcs per second.

#### `Water_1`: Water Whip: 2-hit lash

*When:* P_Water_1 `Hit` markers (2). *Size:* Reach 14 studs.

- **Whip** (Beam): `VFX_WaterTrailBeam.png` · width 1 -> 0.35 · colour #BDF4FF -> #3DA9FF · light 0.3 · Wrap · TextureSpeed 3, TextureLength 6 · CurveSize 6 / -4 · segments 16 · lives 0.3 s. *hand -> a tip attachment the code swings through the arc; tween CurveSize0 6 -> -4 over 0.18 s; the 2nd hit mirrors the curve*
- **TipSplash** (particles): `VFX_WaterSplash_4x4.png` · Grid4x4 OneShot · burst 1/1/1 (High/Med/Low) · life 0.3 s · size 2 -> 3 · transp 0 -> 1 · colour #3DA9FF · light 0.2 · rotation 0
- **Droplets** (particles): `VFX_Bubble.png` · burst 6/2/1 (High/Med/Low) · life 0.3 to 0.5 s · speed 8 to 14 · size 0.35 -> 0.2 · transp 0 -> 1 · colour #BDF4FF · shape Sphere · accel 0,-40,0
- *Sound:* wet whip-crack x2. *Camera shake:* 0.08 studs, 0.06 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Water_2`: Tidal Push: wave knockback

*When:* P_Water_2 `Release`. *Size:* Wave 12 wide, travels 15 studs.

- **WaveWall** (particles): `VFX_WaterSplash_4x4.png` · Grid4x4 OneShot · rate 60/19.8/4.8 per s (High/Med/Low) · life 0.3 to 0.4 s · speed 2 to 4 · size 3 -> 4.5 · transp 0 -> 1 · colour #3DA9FF · light 0.2 · rotation 0. *on an invisible Part (12 x 1 x 1) that moves forward 30 studs/s for 0.5 s*
- **Foam** (particles): `VFX_SoftGlow.png` · rate 40/13.2/3.2 per s (High/Med/Low) · life 0.3 to 0.4 s · speed 1 to 3 · size 1.5 -> 0.4 · transp 0.3 -> 1 · colour #FFFFFF · light 0.3
- **+ Knockback_Puff**: on every target hit
- *Sound:* rushing wave whoosh. *Camera shake:* 0.15 studs, 0.2 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Water_3`: Ice Spikes: freezing line (slow)

*When:* P_Water_3 `Release`. *Size:* Line 30 studs long, 5 wide.

- **Spikes** (mesh): `fbx/VFX_Projectiles/Proj_IceSpike.fbx`. *8 spikes pointing up along a 30-stud line, 0.05 s apart; each rises out of the ground in 0.1 s, tilt +-15 deg, scale 1.2-1.8; shatter after 1.0 s*
- **FrostPuff** (particles): `VFX_FrostMist_4x4.png` · Grid4x4 OneShot · burst 4/1/1 (High/Med/Low) · life 0.6 to 0.9 s · speed 1 to 3 · size 2 -> 4 · transp 0.3 -> 1 · colour #BDF4FF. *per spike*
- **Shatter** (particles): `VFX_IceShard.png` · burst 8/3/1 (High/Med/Low) · life 0.4 to 0.6 s · speed 10 to 18 · size 0.6 -> 0.3 · transp 0 -> 1 · colour #FFFFFF · shape Sphere · accel 0,-40,0 · rotspeed -300 to 300. *per spike when it breaks*
- **Highlight**: fill #8FE3FF at 0.7, outline 0.3. *on slowed targets for the slow time*
- *Sound:* crackling freeze, glassy shatter. *Camera shake:* 0.12 studs, 0.15 s, 18 Hz. *Reduced Motion:* 4 spikes, no shatter shards.

#### `Water_4`: Water Orbs: orbiting orbs, fire on release

*When:* P_Water_4_Hold loop, release on key up.

- **Orbs** (mesh): `fbx/VFX_Projectiles/Proj_WaterOrb.fbx`. *up to 5 orbs orbit the player (radius 4, 1 turn/s, one more every 0.4 s while held); on release each flies to the aim point at 70 studs/s, 0.05 s apart*
- **OrbTrail** (Trail): `VFX_WaterTrailBeam.png` · lifetime 0.2 · colour #BDF4FF · light 0.3 · two attachments 0.8 studs apart across the moving part
- **OrbBubbles** (particles): `VFX_Bubble.png` · rate 4/1.3/1 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 0.5 to 1.5 · size 0.3 -> 0.1 · transp 0.2 -> 1 · colour #BDF4FF · shape Sphere. *per orb*
- **Splash** (particles): `VFX_WaterSplash_4x4.png` · Grid4x4 OneShot · burst 1/1/1 (High/Med/Low) · life 0.35 s · size 2.5 -> 3.5 · transp 0 -> 1 · colour #3DA9FF · rotation 0. *per hit*
- **SplashDrops** (particles): `VFX_Bubble.png` · burst 6/2/1 (High/Med/Low) · life 0.3 to 0.5 s · speed 8 to 14 · size 0.35 -> 0.2 · transp 0 -> 1 · colour #BDF4FF · shape Sphere · accel 0,-40,0
- *Sound:* bubbling hum while held, 'plip' per orb, splash on hits. *Camera shake:* none. *Reduced Motion:* Orbs and splash only.

#### `Water_5`: Tsunami: a giant wave

*When:* P_Water_5 `Release`. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base width 32.

- **WaveWall** (particles): `VFX_WaterSplash_4x4.png` · Grid4x4 OneShot · rate 90/29.7/7.2 per s (High/Med/Low) · life 0.35 to 0.5 s · speed 4 to 8 · size 6 -> 9 · transp 0 -> 1 · colour #3DA9FF · light 0.2 · rotation 0. *on an invisible Part 32 x 2 x 2 moving forward 40 studs over 1.2 s*
- **Spray** (particles): `VFX_FogSheet.png` · rate 30/9.9/2.4 per s (High/Med/Low) · life 0.6 to 0.8 s · speed 4 to 8 · size 6 -> 12 · transp 0.4 -> 1 · colour #FFFFFF · accel 0,6,0
- **Drops** (particles): `VFX_Bubble.png` · rate 40/13.2/3.2 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 10 to 18 · size 0.5 -> 0.25 · transp 0 -> 1 · colour #BDF4FF · accel 0,-40,0
- **WetGround** (ground decal): `HZ_IcePool.png` · 32 x 40 (stretched) · 2.0 s · colour #9FD8FF. *optional: a fading wet sheet on the path, Transparency 0.6 -> 1*
- *Sound:* deep rumble rising into a crash. *Camera shake:* 0.5 studs, 0.6 s, 18 Hz. *Reduced Motion:* Half the wall particles, no spray, no shake.

#### `Acid_1`: Acid Spit: a puddle that burns

*When:* P_Acid_1 `Release`. *Size:* Puddle radius 3.

- **Projectile** (mesh): `fbx/VFX_Projectiles/Proj_AcidOrb.fbx`. *lobbed arc, 60 studs/s; pooled (6)*
- **SpitTrail** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 15/5/1.2 per s (High/Med/Low) · life 0.3 to 0.5 s · speed 1 to 2 · size 0.6 -> 0.3 · transp 0.1 -> 1 · colour #86FF3D · light 0.4
- **Puddle** (particles): `VFX_SlimeSplat.png` · burst 1/1/1 (High/Med/Low) · life 3 s · size 2 -> 6 -> 6 · transp 0.1 -> 0.2 -> 1 · colour #86FF3D · light 0.3 · flat on the ground. *the burning puddle, 3 s*
- **PuddleBubbles** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 6/2/1 per s (High/Med/Low) · life 0.5 to 0.7 s · speed 0.5 to 1 · size 0.7 -> 1 · transp 0.1 -> 0.6 · colour #86FF3D · light 0.4 · shape Disc. *3 s, Shape radius 2.5*
- *Sound:* wet 'ptoo', sizzle loop for the puddle. *Camera shake:* 0.06 studs, 0.06 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Acid_2`: Corrosion Cloud: damage cloud, armour shred

*When:* P_Acid_2 `Release`. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 8.

- **Cloud** (particles): `VFX_PoisonCloud_4x4.png` · Grid4x4 OneShot · rate 12/4/1 per s (High/Med/Low) · life 2 to 2.6 s · speed 0.5 to 1.5 · size 6 -> 9 · transp 0.9 -> 0.35 -> 0.45 -> 1 · colour #86FF3D -> #3FA81E · light 0.2 · shape Cylinder · rotspeed -20 to 20. *4 s; Shape radius 8, height 3*
- **Motes** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 8/2.6/1 per s (High/Med/Low) · life 0.6 to 0.9 s · speed 1 to 2 · size 0.5 -> 0.7 · transp 0.1 -> 1 · colour #E2FFB0 · light 0.5 · shape Cylinder · accel 0,2,0
- **Highlight**: fill #86FF3D at 0.85, outline 0.3. *on shredded targets while the shred lasts*
- *Sound:* hissing cloud loop. *Camera shake:* none. *Reduced Motion:* Half the cloud particles.

#### `Acid_3`: Toxic Geyser: knock-up and damage over time

*When:* P_Acid_3 `Release` (+0.4 s). *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 4.

- **Warn** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · burst 6/2/1 (High/Med/Low) · life 0.4 s · speed 0.5 to 1 · size 1 -> 1.4 · transp 0.1 -> 0.5 · colour #86FF3D · light 0.4 · shape Disc. *0.4 s bubbling before the burst*
- **Jet** (particles): `VFX_WaterSplash_4x4.png` · Grid4x4 OneShot · rate 80/26.4/6.4 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 35 to 45 · size 2.5 -> 4 · transp 0 -> 1 · colour #86FF3D · light 0.4 · shape Cylinder · rotation 0 · spread 8. *0.5 s; Shape radius 3*
- **Drops** (particles): `VFX_Bubble.png` · burst 20/7/2 (High/Med/Low) · life 0.6 to 0.9 s · speed 20 to 35 · size 0.6 -> 0.3 · transp 0 -> 1 · colour #86FF3D · accel 0,-60,0 · spread 35
- **Splat** (particles): `VFX_SlimeSplat.png` · burst 1/1/1 (High/Med/Low) · life 2 s · size 3 -> 8 -> 8 · transp 0.1 -> 0.2 -> 1 · colour #86FF3D · light 0.3 · flat on the ground
- *Sound:* bubbling, then a big 'fwoosh' blast. *Camera shake:* 0.25 studs, 0.2 s, 18 Hz. *Reduced Motion:* Particles x0.5, no camera shake, no light flash.

#### `Acid_4`: Melt Beam: channelled beam, damage ramps up

*When:* P_Acid_4_Channel loop. *Size:* Range 40.

- **Core** (Beam): `VFX_EnergyBeam.png` · width 1.2 -> 1.2 · colour #E2FFB0 · light 1 · Wrap · TextureSpeed 2, TextureLength 8 · segments 1. *hand -> hit point, up to 3 s; Width x (1 + 0.5 x time / 3) as damage ramps*
- **Outer** (Beam): `VFX_EnergyBeam.png` · width 3 -> 3 · colour #86FF3D · light 0.8 · Wrap · TextureSpeed -1.5, TextureLength 10 · segments 1
- **HitBubbles** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.3 to 0.5 s · speed 3 to 6 · size 0.8 -> 1.2 · transp 0 -> 1 · colour #86FF3D · light 0.6 · shape Sphere
- **Drips** (particles): `VFX_Bubble.png` · rate 10/3.3/1 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 0 to 1 · size 0.4 -> 0.25 · transp 0 -> 1 · colour #86FF3D · accel 0,-30,0. *on a thin Part stretched along the beam*
- **Light** (PointLight): #86FF3D, brightness 2, range 12. *at the hit point*
- *Sound:* sizzling hum, pitch rises with the ramp. *Camera shake:* 0.04 studs, 3 s, 25 Hz. *Reduced Motion:* Core beam only, no drips.

#### `Acid_5`: Acid Apocalypse: acid rain

*When:* P_Acid_5 `Release`. *Size:* Sizes are for the base radius named here; scale Size and Shape by (config radius / base radius). Base radius 18.

- **Cloud** (particles): `VFX_FogSheet.png` · rate 6/2/1 per s (High/Med/Low) · life 3 to 4 s · speed 0.5 to 1 · size 18 -> 26 · transp 1 -> 0.3 -> 0.3 -> 1 · colour #1E5A2A · shape Disc · rotspeed -8 to 8. *28 studs above the area; Shape radius 18; 5 s*
- **Rain** (particles): `VFX_SparkStreak.png` · rate 100/33/8 per s (High/Med/Low) · life 0.4 to 0.6 s · speed 60 to 70 · size 1.2 · transp 0.2 -> 0.4 · colour #86FF3D · light 0.5 · VelocityParallel · shape Disc · emit Bottom · spread 5. *from the cloud; 5 s*
- **GroundHits** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.3 to 0.5 s · speed 1 to 2 · size 0.8 -> 1.2 · transp 0.1 -> 1 · colour #86FF3D · light 0.4 · shape Disc. *on the ground, Shape radius 18*
- **Puddles** (ground decal): `VFX_SlimeSplat.png` · 5 decals, 5-8 studs, random · 5.0 s · colour #86FF3D. *flat Part (Transparency 1, CanCollide/CanQuery/CanTouch false) with a Decal on Top; fade Decal.Transparency 0 -> 1 over the last 30%*
- *Sound:* thunder rumble + heavy acid rain hiss. *Camera shake:* 0.3 studs, 0.3 s, 18 Hz. *Reduced Motion:* Rain x0.3, no ground hits, no shake.


### 6.4 Bosses (spec 5)

#### `Telegraph_Circle`: Boss telegraph: Circle

*When:* the boss attack's wind-up start.

- **Telegraph**: outline `TG_Circle_Outline.png`, fill `TG_Circle_Fill.png`; colour-blind `TG_Circle_Outline_CB.png` / `TG_Circle_Fill_CB.png`. two flat Parts 0.05 thick on the ground (Transparency 1, no collisions, no queries) with a Decal on Top; the fill Part sits 0.01 above the outline. Timing: outline fades in over 0.12 s; the fill grows over the wind-up (0.8-1.2 s, from the boss config); at the hit the fill goes to Transparency 0 for 0.06 s, then both fade out in 0.15 s. Grow: Fill Part scales from 0 to full size about the centre. Settings toggle 'Colour-blind telegraphs' swaps to the _CB textures.
- *Sound:* rising whine during the wind-up; a tick at 0.3 s left. *Camera shake:* none. *Reduced Motion:* Same telegraph (it is gameplay information); no pulsing.

#### `Telegraph_Line`: Boss telegraph: Line

*When:* the boss attack's wind-up start.

- **Telegraph**: outline `TG_Line_Outline.png`, fill `TG_Line_Fill.png`; colour-blind `TG_Line_Outline_CB.png` / `TG_Line_Fill_CB.png`. two flat Parts 0.05 thick on the ground (Transparency 1, no collisions, no queries) with a Decal on Top; the fill Part sits 0.01 above the outline. Timing: outline fades in over 0.12 s; the fill grows over the wind-up (0.8-1.2 s, from the boss config); at the hit the fill goes to Transparency 0 for 0.06 s, then both fade out in 0.15 s. Grow: Fill Part grows from the start edge to the far end (scale Z 0 -> 1 and move its centre forward by half the growth). Settings toggle 'Colour-blind telegraphs' swaps to the _CB textures.
- *Sound:* rising whine during the wind-up; a tick at 0.3 s left. *Camera shake:* none. *Reduced Motion:* Same telegraph (it is gameplay information); no pulsing.

#### `Telegraph_Cone`: Boss telegraph: Cone

*When:* the boss attack's wind-up start.

- **Telegraph**: outline `TG_Cone90_Outline.png`, fill `TG_Cone90_Fill.png`; colour-blind `TG_Cone90_Outline_CB.png` / `TG_Cone90_Fill_CB.png`. two flat Parts 0.05 thick on the ground (Transparency 1, no collisions, no queries) with a Decal on Top; the fill Part sits 0.01 above the outline. Timing: outline fades in over 0.12 s; the fill grows over the wind-up (0.8-1.2 s, from the boss config); at the hit the fill goes to Transparency 0 for 0.06 s, then both fade out in 0.15 s. Grow: Fill Part scales from the apex (pivot the Part at the apex); use TG_Cone60_* for 60-degree cones. Settings toggle 'Colour-blind telegraphs' swaps to the _CB textures.
- *Sound:* rising whine during the wind-up; a tick at 0.3 s left. *Camera shake:* none. *Reduced Motion:* Same telegraph (it is gameplay information); no pulsing.

#### `Telegraph_Ring`: Boss telegraph: Ring

*When:* the boss attack's wind-up start.

- **Telegraph**: outline `TG_Ring_Outline.png`, fill `TG_Ring_Fill.png`; colour-blind `TG_Ring_Outline_CB.png` / `TG_Ring_Fill_CB.png`. two flat Parts 0.05 thick on the ground (Transparency 1, no collisions, no queries) with a Decal on Top; the fill Part sits 0.01 above the outline. Timing: outline fades in over 0.12 s; the fill grows over the wind-up (0.8-1.2 s, from the boss config); at the hit the fill goes to Transparency 0 for 0.06 s, then both fade out in 0.15 s. Grow: Fill stays full size; tween its Decal.Transparency 0.9 -> 0.35 (a ring cannot grow from the centre). Settings toggle 'Colour-blind telegraphs' swaps to the _CB textures.
- *Sound:* rising whine during the wind-up; a tick at 0.3 s left. *Camera shake:* none. *Reduced Motion:* Same telegraph (it is gameplay information); no pulsing.

#### `Hazard_Fire`: Area denial pool: Fire

*When:* when the pool lands. *Size:* Shape radius = pool radius.

- **Pool** (ground decal): `HZ_FirePool.png` · pool diameter (config) · pool time (config) s · colour #FFFFFF. *flat Part + Decal on Top; Decal.Transparency pulses 0.1 <-> 0.3 at 1 Hz; fade in 0.3 s, out 0.5 s*
- **Flames** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 30 fps · rate 10/3.3/1 per s (High/Med/Low) · life 0.6 to 0.9 s · speed 2 to 4 · size 2.2 -> 0.5 · transp 0.1 -> 1 · colour #FFD23F -> #C2260B · light 0.9 · shape Cylinder · rotation -10 to 10
- **Light** (PointLight): #FF7A1A, brightness 1.5, range 14. *steady*
- *Sound:* crackling fire loop. *Camera shake:* none. *Reduced Motion:* No pulse; half the particles.

#### `Hazard_Ice`: Area denial pool: Ice

*When:* when the pool lands. *Size:* Shape radius = pool radius.

- **Pool** (ground decal): `HZ_IcePool.png` · pool diameter (config) · pool time (config) s · colour #FFFFFF. *flat Part + Decal on Top; Decal.Transparency pulses 0.1 <-> 0.3 at 1 Hz; fade in 0.3 s, out 0.5 s*
- **Mist** (particles): `VFX_FrostMist_4x4.png` · Grid4x4 OneShot · rate 4/1.3/1 per s (High/Med/Low) · life 1.5 to 2 s · speed 0.5 to 1 · size 4 -> 7 · transp 0.6 -> 1 · colour #BDF4FF · shape Cylinder
- **Glints** (particles): `VFX_Mote.png` · rate 3/1/1 per s (High/Med/Low) · life 0.5 to 0.8 s · size 0.6 -> 1 -> 0 · transp 0 -> 1 · colour #FFFFFF · light 1 · shape Cylinder
- *Sound:* cold wind + ice creak. *Camera shake:* none. *Reduced Motion:* No pulse; half the particles.

#### `Hazard_Acid`: Area denial pool: Acid

*When:* when the pool lands. *Size:* Shape radius = pool radius.

- **Pool** (ground decal): `HZ_AcidPool.png` · pool diameter (config) · pool time (config) s · colour #FFFFFF. *flat Part + Decal on Top; Decal.Transparency pulses 0.1 <-> 0.3 at 1 Hz; fade in 0.3 s, out 0.5 s*
- **Bubbles** (particles): `VFX_AcidBubble_4x4.png` · Grid4x4 OneShot · rate 6/2/1 per s (High/Med/Low) · life 0.5 to 0.7 s · speed 0.5 to 1 · size 0.8 -> 1.2 · transp 0.1 -> 0.6 · colour #86FF3D · light 0.4 · shape Cylinder
- **Light** (PointLight): #86FF3D, brightness 1, range 12. *steady*
- *Sound:* bubbling hiss loop. *Camera shake:* none. *Reduced Motion:* No pulse; half the particles.

#### `Boss_IntroRoar`: Boss intro roar (with the name banner from the UI)

*When:* the boss Intro animation `Roar` marker.

- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.6 s · size 4 -> 60 · transp 0.1 -> 0.5 -> 1 · colour #FFFFFF · light 1 · flat on the ground · rotation 0
- **Dust** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 30/10/2 (High/Med/Low) · life 0.45 to 0.65 s · speed 4 to 8 · size 4 -> 10 · transp 0.35 -> 1 · colour #C9BFAE · shape Disc · drag 4 · rotspeed -40 to 40 · spread 90
- **MouthGlow** (particles): `VFX_SoftGlow.png` · burst 1/1/1 (High/Med/Low) · life 0.8 s · size 4 -> 8 -> 6 · transp 0.3 -> 1 · colour #FF7A1A · light 1. *at the head; colour = island accent*
- *Sound:* deep roar + low bass hit. *Camera shake:* 1 studs, 0.6 s, 14 Hz. *Reduced Motion:* Ring only; no shake.

#### `Boss_Enrage`: Enrage look (phase 3 and enraged Monster Arena bosses)

*When:* phase 3 starts (25% HP).

- **Shell** (mesh): `fbx/VFX_Boss/Aura_Enrage.fbx`. *Material ForceField, Color #FF2846, Transparency 0.4; scale to 1.2 x the boss; spin 20 deg/s*
- **RageFlames** (particles): `VFX_FireMask_4x4.png` · Grid4x4 Loop 24 to 30 fps · rate 20/6.6/1.6 per s (High/Med/Low) · life 0.5 to 0.8 s · speed 3 to 6 · size 3 -> 0.5 · transp 0.2 -> 1 · colour #FF8A7A -> #B8302C · light 0.9 · rotation -10 to 10 · locked to part
- **Light** (PointLight): #FF2846, brightness 2, range 24. *steady*
- **Recolour**: eye and neon parts -> NeonRed (#FF2846)
- *Sound:* low growl loop under the music. *Camera shake:* none. *Reduced Motion:* Shell without spin; flames x0.3.

#### `Boss_PhaseBurst`: Phase change burst (at 60% and 25% HP)

*When:* HP crosses 60% or 25%.

- **GroundRing** (particles): `VFX_Shockwave.png` · burst 1/1/1 (High/Med/Low) · life 0.5 s · size 4 -> 50 · transp 0.1 -> 0.5 -> 1 · colour #FFFFFF · light 1 · flat on the ground · rotation 0
- **Sparks** (particles): `VFX_SparkStreak.png` · burst 40/13/3 (High/Med/Low) · life 0.18 to 0.32 s · speed 30 to 50 · size 1.4 -> 0.05 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel · shape Sphere · drag 6
- **Flash** (particles): `VFX_SoftGlow.png` · burst 1/1/1 (High/Med/Low) · life 0.25 s · size 10 -> 22 · transp 0.3 -> 1 · colour #FFFFFF · light 1. *local to the boss, never full-screen*
- *Sound:* roar + heavy bass hit. *Camera shake:* 0.6 studs, 0.4 s, 18 Hz. *Reduced Motion:* Ring only, no shake.

#### `Boss_WeakPoint`: Glowing weak points

*When:* always on while the boss is alive.

- **WeakPoint** (mesh): `fbx/VFX_Boss/WeakPoint_<Feral|Frozen|Abyss>.fbx`. *weld 2-4 per boss with up (+Y in Roblox) out of the skin; pulse the Neon parts' Transparency 0 <-> 0.25 at 1.5 Hz*
- **Motes** (particles): `VFX_Mote.png` · rate 3/1/1 per s (High/Med/Low) · life 0.8 to 1.2 s · speed 1 to 2 · size 0.6 -> 0.1 · transp 0 -> 1 · colour #FFE15C · light 1 · shape Sphere
- **+ Hit_Flash**: on a weak-point hit use HitStar x1.5 and the crit damage colour
- *Sound:* a glassy 'ting' on weak-point hits. *Camera shake:* none. *Reduced Motion:* No pulse.

#### `Boss_Summon`: Minion summon circle

*When:* the boss Summon attack.

- **Circle** (particles): `VFX_SummonCircle.png` · burst 1/1/1 (High/Med/Low) · life 1.2 s · size 2 -> 8 -> 8 · transp 0.2 -> 0.3 -> 1 · colour #FF3B3B · light 1 · flat on the ground · rotspeed 90. *one per minion; Color = island accent (Feral #8CF06E, Frozen #AAE1FF, Abyss #3DFFB5)*
- **Smoke** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 8/3/1 (High/Med/Low) · life 0.9 to 1.3 s · speed 2 to 5 · size 2 -> 5 · transp 0.4 -> 1 · colour #2A2A33 · drag 2 · accel 0,3,0 · rotspeed -30 to 30
- *Sound:* rising magical hum, pop as the minion appears. *Camera shake:* none. *Reduced Motion:* No rotation.


### 6.5 Monster Arena (spec 8)

#### `Event_LowGravity`: Low gravity event

*When:* event start; ends with the event. *Note:* Workspace.Gravity 196.2 -> 70 over 1 s (gameplay, not VFX).

- **FloatMotes** (particles): `VFX_Mote.png` · rate 20/6.6/1.6 per s (High/Med/Low) · life 4 to 6 s · speed 0.5 to 1 · size 0.4 -> 0.7 -> 0.2 · transp 1 -> 0.2 -> 0.2 -> 1 · colour #BDF4FF · light 1 · accel 0,1.5,0. *Shape = the arena floor box, 6 studs tall*
- *Sound:* airy chime on start; quiet whoosh loop. *Camera shake:* none. *Reduced Motion:* Rate 8.

#### `Event_LavaFloor`: Lava floor event

*When:* event start (after a 3 s warning).

- **Floor texture**: `HZ_LavaTile.png`, 16 studs per tile. *on the arena floor's Top face; 3 s warning: Transparency 1 -> 0.4, then 0; scroll OffsetStudsU by 1.5 studs/s; safe platforms get VFX_RingThin rings tinted #8CF06E*
- **Embers** (particles): `VFX_Mote.png` · rate 8/2.6/1 per s (High/Med/Low) · life 1.5 to 2.5 s · speed 2 to 4 · size 0.4 -> 0.1 · transp 0 -> 1 · colour #FFD23F · light 1 · accel 0,3,0
- **Light** (PointLight): #FF7A1A, brightness 1, range 30. *2-3 steady lights spread over the floor*
- *Sound:* warning rumble, then lava bubbling loop. *Camera shake:* none. *Reduced Motion:* No scrolling, no embers.

#### `Event_DoubleDamage`: Double damage event

*When:* event start. *Note:* damage numbers turn orange and 20% bigger while it lasts.

- **PowerAura** (particles): `VFX_SoftGlow.png` · rate 4/1.3/1 per s (High/Med/Low) · life 0.6 to 0.9 s · speed 1 to 2 · size 2 -> 3 · transp 0.6 -> 1 · colour #FF7A1A · light 1 · locked to part. *on every player*
- **RisingSparks** (particles): `VFX_SparkStreak.png` · rate 6/2/1 per s (High/Med/Low) · life 0.5 to 0.8 s · speed 3 to 6 · size 0.6 -> 0.1 · transp 0 -> 1 · colour #FFD23F · light 1 · VelocityParallel
- *Sound:* power-up sting on start. *Camera shake:* none. *Reduced Motion:* Aura only.

#### `Event_Fog`: Fog event

*When:* event start.

- **Atmosphere**: Density 0.45, Haze 2, Color #9AA6B8, 2 s in, 2 s out
- **FogBanks** (particles): `VFX_FogSheet.png` · rate 6/2/1 per s (High/Med/Low) · life 6 to 8 s · speed 0.5 to 1 · size 30 -> 40 · transp 1 -> 0.75 -> 0.75 -> 1 · colour #C8D0DC · rotspeed -3 to 3
- *Sound:* soft wind loop. *Camera shake:* none. *Reduced Motion:* Atmosphere only.

#### `Arena_EnemySpawn`: Enemy spawn at the arena gates

*When:* each enemy spawn.

- **Circle** (particles): `VFX_SummonCircle.png` · burst 1/1/1 (High/Med/Low) · life 1 s · size 2 -> 6 -> 6 · transp 0.2 -> 0.3 -> 1 · colour #B04DFF · light 1 · flat on the ground · rotspeed 120
- **Smoke** (particles): `VFX_Smoke_4x4.png` · Grid4x4 OneShot · burst 6/2/1 (High/Med/Low) · life 0.9 to 1.3 s · speed 2 to 5 · size 2 -> 4 · transp 0.4 -> 1 · colour #2A2A33 · drag 2 · accel 0,3,0 · rotspeed -30 to 30
- *Sound:* short portal 'vwoom'. *Camera shake:* none. *Reduced Motion:* No rotation.


## 7. Texture list

| Texture | Size | Kind | Used by |
|---|---|---|---|
| `textures/VFX_AcidBubble_4x4.png` | 1024 x 1024 | flipbook 4x4 | Acid_1, Acid_2, Acid_3, Acid_4, Acid_5, Atk_Strike ... |
| `textures/VFX_BoltBeam_A.png` | 1024 x 128 | beam strip | Lightning_1, Lightning_3 |
| `textures/VFX_BoltBeam_B.png` | 1024 x 128 | beam strip | Lightning_2, Lightning_4 |
| `textures/VFX_Bubble.png` | 256 x 256 | sprite / decal | Acid_3, Acid_4, Water_1, Water_4, Water_5 |
| `textures/VFX_DissolveNoise.png` | 256 x 256 | sprite / decal | spare |
| `textures/VFX_Dissolve_4x4.png` | 1024 x 1024 | flipbook 4x4 | Death_Dissolve |
| `textures/VFX_Electric_4x4.png` | 1024 x 1024 | flipbook 4x4 | Atk_Electric, Lightning_1, Lightning_2, Lightning_3, Lightning_5 |
| `textures/VFX_EnergyBeam.png` | 512 x 128 | beam strip | Acid_4, Atk_Dive, Atk_Spikes, Atk_Sword, Fire_2 |
| `textures/VFX_FireMask_4x4.png` | 1024 x 1024 | flipbook 4x4 | Boss_Enrage, Fire_1, Fire_2, Fire_4, Fire_5, Hazard_Fire |
| `textures/VFX_Fire_4x4.png` | 1024 x 1024 | flipbook 4x4 | Fire_1, Fire_3, Fire_4, Fire_5 |
| `textures/VFX_FogSheet.png` | 512 x 512 | sprite / decal | Acid_5, Event_Fog, Lightning_4, Water_5 |
| `textures/VFX_FrostMist_4x4.png` | 1024 x 1024 | flipbook 4x4 | Hazard_Ice, Water_3 |
| `textures/VFX_GroundCrack.png` | 512 x 512 | sprite / decal | Atk_Slam |
| `textures/VFX_GroundCrackGlow.png` | 512 x 512 | sprite / decal | Fire_1, Fire_3, Fire_5 |
| `textures/VFX_HitStar.png` | 256 x 256 | sprite / decal | Atk_ClawBite, Atk_Default, Atk_Dive, Atk_Pincer, Atk_Ram, Atk_Spikes ... |
| `textures/VFX_IceShard.png` | 256 x 256 | sprite / decal | Water_3 |
| `textures/VFX_Mote.png` | 128 x 128 | sprite / decal | Boss_WeakPoint, Death_Dissolve, Event_LavaFloor, Event_LowGravity, Hazard_Ice, Lightning_5 |
| `textures/VFX_PoisonCloud_4x4.png` | 1024 x 1024 | flipbook 4x4 | Acid_2 |
| `textures/VFX_RingThin.png` | 512 x 512 | sprite / decal | Death_Dissolve, Fire_3, Fire_5 |
| `textures/VFX_Shockwave.png` | 512 x 512 | sprite / decal | Atk_Dive, Atk_Electric, Atk_Ram, Atk_Slam, Atk_Sword, Boss_IntroRoar ... |
| `textures/VFX_SlimeSplat.png` | 512 x 512 | sprite / decal | Acid_1, Acid_3, Acid_5, Atk_Tongue |
| `textures/VFX_Smoke_4x4.png` | 1024 x 1024 | flipbook 4x4 | Arena_EnemySpawn, Atk_Default, Atk_Dive, Atk_Ram, Atk_Slam, Boss_IntroRoar ... |
| `textures/VFX_SoftGlow.png` | 256 x 256 | sprite / decal | Boss_IntroRoar, Boss_PhaseBurst, Event_DoubleDamage, Fire_1, Lightning_2, Lightning_5 ... |
| `textures/VFX_Spark.png` | 256 x 256 | sprite / decal | spare |
| `textures/VFX_SparkStreak.png` | 256 x 256 | sprite / decal | Acid_5, Atk_ClawBite, Atk_Default, Atk_Dive, Atk_Pincer, Atk_Ram ... |
| `textures/VFX_Spike.png` | 256 x 256 | sprite / decal | Atk_Slam |
| `textures/VFX_SummonCircle.png` | 512 x 512 | sprite / decal | Arena_EnemySpawn, Boss_Summon |
| `textures/VFX_TongueBeam.png` | 512 x 128 | beam strip | Atk_Tongue |
| `textures/VFX_WaterSplash_4x4.png` | 1024 x 1024 | flipbook 4x4 | Acid_3, Water_1, Water_2, Water_4, Water_5 |
| `textures/VFX_WaterTrailBeam.png` | 512 x 128 | beam strip | Water_1, Water_4 |
| `textures/VFX_WebSplat.png` | 512 x 512 | sprite / decal | Slow_Debuff |
| `textures/VFX_WebStrandBeam.png` | 512 x 64 | beam strip | Atk_Web |
| `telegraphs/TG_Circle_Fill.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Circle_Fill_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Circle_Outline.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Circle_Outline_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone60_Fill.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone60_Fill_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone60_Outline.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone60_Outline_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone90_Fill.png` | 724 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone90_Fill_CB.png` | 724 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone90_Outline.png` | 724 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Cone90_Outline_CB.png` | 724 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Line_Fill.png` | 256 x 1024 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Line_Fill_CB.png` | 256 x 1024 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Line_Outline.png` | 256 x 1024 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Line_Outline_CB.png` | 256 x 1024 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Ring_Fill.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Ring_Fill_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Ring_Outline.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `telegraphs/TG_Ring_Outline_CB.png` | 512 x 512 | telegraph decal | Telegraph_* |
| `hazards/HZ_AcidPool.png` | 512 x 512 | pool decal | Hazard_Acid |
| `hazards/HZ_AcidTile.png` | 512 x 512 | tileable floor | spare |
| `hazards/HZ_FirePool.png` | 512 x 512 | pool decal | Hazard_Fire |
| `hazards/HZ_FireTile.png` | 512 x 512 | tileable floor | spare |
| `hazards/HZ_IcePool.png` | 512 x 512 | pool decal | Hazard_Ice, Water_5 |
| `hazards/HZ_IceTile.png` | 512 x 512 | tileable floor | spare |
| `hazards/HZ_LavaTile.png` | 512 x 512 | tileable floor | Event_LavaFloor |

## 8. Remaking or changing the art

All of it is made by the scripts in `tools/` (run from that folder):

```
python3 make_textures.py      # textures/
python3 make_decals.py        # telegraphs/ and hazards/
python3 make_icons.py && node render_icons.js   # icons/ (needs Node + Playwright)
python3 make_vfx_data.py      # vfx_data.json (checks the particle caps and file paths)
python3 make_vfx_md.py        # this page
python3 sheets.py all && python3 make_montage.py   # previews/
```

The meshes are built by the shared Blender kit: `blender/sam/models_u3_vfx.py` (`python build.py --modules u3_vfx --render`).
