# Grow a Mutant: Mutant Reveal v3 (3D) — build spec

This is how the game shows a new mutant. It replaces the v2 reveal (`Mutant_Reveal/`). Everything before the end card
is now real 3D in the world: a glowing core blasts up a shaft and smashes through one ring-gate per rarity tier, a big
"1 in X" counter climbs tier by tier as it goes, then the core flies onto a platform, cracks, bursts, and the mutant drops
out and lands. The end card keeps the v2 look.

The preview videos in `1_Preview_Videos/` are the reference. Match their timing first, their look second.

## 0. What changed from v2

| Removed (v2) | Why |
|---|---|
| The ribbons (the banner behind the title, the "TIER UP" ribbons) | The owner asked for no ribbons. The title is now 3D letters. |
| The 2D egg (egg sprite, flips, cracks, egg halves) | The owner asked for no 2D egg. The "egg" is now a 3D core. |
| The 2D tunnel (sprite gates, speed lines, flat zones) | Replaced by a real 3D shaft with 3D gates you fly through. |
| Power, rank, income, "TIER UP" bonus chain | Rarity is now only "1 in X" (see section 1). Aura, size and mutation do not change X. |
| Full-screen white glows | No full-screen flashing (section 13). |

| Kept from v2 | Notes |
|---|---|
| The end card layout | Counter plate at the top, big rarity word under it, mutant in the middle, name + NEW! badge, chips, "Awesome!" and the again/equip button, world-news chip, "tap anywhere to skip". Same positions as v2 (section 14). |
| Tier colours | The fixed 12 tier colours (section 1). |
| Fonts | Fredoka Bold for the counter and title (Roblox: `Enum.Font.FredokaOne`), Nunito Black for small UI text (Roblox: `Enum.Font.GothamBlack` or `Enum.Font.Nunito` with Heavy weight). |
| Tap to skip | Section 10. |

## 1. The rarity number: "1 in X"

Every species has a fixed number X ("1 in X" = how rare it is). The tier is just which band X falls in. The counter in the
reveal climbs from 1 to X and passes one gate per band.

| # | Tier | Gate value (X from) | Main colour | Second colour |
|---|---|---|---|---|
| 1 | Common | 1 | `#9EA3B8` | `#6E7488` |
| 2 | Uncommon | 10 | `#5CC23A` | `#3A8F22` |
| 3 | Rare | 100 | `#4FA8FF` | `#2C74D6` |
| 4 | Epic | 1K | `#A27BFF` | `#6F45E0` |
| 5 | Legendary | 10K | `#FFB020` | `#E07A00` |
| 6 | Mythic | 100K | `#FF4F7B` | `#C21F4E` |
| 7 | Chromatic | 1M | `#78FFEB` | `#FF7AC8` |
| 8 | Divine | 10M | `#FFD54A` | `#FFF6D6` |
| 9 | Celestial | 100M | `#8FE3FF` | `#B9A2FF` |
| 10 | Cosmic | 10B | `#FF4FD8` | `#1B1446` |
| 11 | Eternal | 1T | `#FF2E4D` | `#FFB020` |
| 12 | `?@$73.gndkx!` | 1Qa | `#00F0FF` | `#FF00D4` |

* Tier 12's name is always shown scrambled as `?@$73.gndkx!` (it re-scrambles some letters every 0.08 s while it animates). Never write a readable name for it.
* Number format: whole numbers under 1,000 (`25`, `120`, `999`), then K, M, B, T, Qa, Qi with up to 3 significant digits and no trailing zeros: `1.6K`, `12K`, `125K`, `1.25M`, `400M`, `2.5B`, `1.5T`, `7.3Qa`.
* Variant badges (aura such as Gold, size such as Huge, a mutation) are stamped on the card as chips. They do **not** change X and they do not add gates.
* The examples in the previews: Crab 1 in 25 (Uncommon, placeholder value), Horned Wolf 1 in 1.6K (Epic), Gold Dragon 1 in 125K (Mythic), Moonmoth 1 in 400M (Celestial), Ouroboros 1 in 1.5T (Eternal), Glitch 1 in 7.3Qa (tier 12).

## 2. Which length plays for which tier

There are six "levels" of the reveal. A tier uses its level's timing; it breaks one gate per tier above Common (tier k has
k − 1 gates), using the first k − 1 gaps of its level. So a Rare uses the Shine timing but stops after 2 gates.

{{TIER_TABLE}}

The gaps between gates get longer as the tiers get rarer: the first gates come fast (about 0.6 s apart), the last ones
slow right down (up to 2.1 s, and 2.9 s for tier 12) with a "strain" beat before the hit. That is the "slower, rank by
rank" climb.

Level gap lists (seconds between gates, in order), and the other timings:

| Level | Gaps | Launch at | Arc | Roll | Crack | Card hold |
|---|---|---|---|---|---|---|
{{LEVEL_TABLE}}

How the beats are built from these (all levels): `hit[i] = launch + gap[1] + … + gap[i]`; arc = last hit → +arc;
lock = arc end + roll; burst = lock + crack; land = burst + 0.42; card = land + 0.5; end = card + hold.
A gate gets a strain beat when its gap is longer than 1.05 s: strain = clamp((gap − 0.85) × 0.5, 0, 0.7) seconds before
the hit (tier 12's last gate: 1.2 s).

## 3. The stage (all sizes in studs)

Build the stage on the client (LocalScript), far from the map, e.g. at `StageOrigin = (0, 4000, 0)`, so every player
sees only their own reveal. "Up" below is +Y. Distances "to the side" are along +Z.

| Part | Where | Size / notes | Model (in `3_Models/`) |
|---|---|---|---|
| Launch pad | top at StageOrigin | radius 3.8 top, 0.7 thick, cone under it | `Reveal_LaunchPad` |
| Core start | 1.6 above the pad | bobs ±0.12 | `Reveal_Core` |
| Shaft rails | 4 per zone, radius 8.6 round the shaft, each 17 tall | glow in that zone's tier colour | `Reveal_ShaftRail` |
| Shaft hoops | one every 5.5 up the shaft, radius 8.6 | glow, zone colour | `Reveal_ShaftHoop` |
| Rocks and crystals | ~40 floating outside radius 11 | dark rock `#15102A`, crystals glow zone colour | `Reveal_Rock`, `Reveal_Crystal` |
| Gate *i* (tier *i* + 1) | centred on the shaft at height G = 12 + 17 × (i − 1) | ring radius 6.0, tube 0.55, 16 segments | `Reveal_GateRing` |
| Gate skin | same height | dome radius 5.5, 1.6 high, Glass | `Reveal_GateSkin` |
| Summit platform | top at height S = last gate + 6, 11 studs to the side | radius 5.4 top | `Reveal_Platform` |
| Core hover point | 5.2 above the platform top | | |
| Sunburst | behind the platform: 26 back, 6 up | 20 blades, 22 long | `Reveal_SunburstBlade` |
| Back beams | 7 beams on the back half of the platform (15°–165°) | 0.22 radius, 40 tall | `Reveal_Beam` |

Zones: the space between two gates is a zone. Below gate 1 is Common; between gate *i* and gate *i* + 1 is tier *i* + 1;
above the last gate is the final tier. The rails, hoops, crystals and fog of a zone use that tier's colour.

Background: no skybox; a vertical gradient from `#030208` (bottom) to `#1A0E3C` (top) (tier 12: `#030208` → `#0B1426`),
plus about 400 small white stars. In Roblox: a big inside-out sphere with a gradient texture, or `Lighting.Ambient = #15102A`,
`Atmosphere` off, and the sky set to a plain dark skybox.

## 4. Beat sheets

Times are seconds from the start. "Counter" is the 1-in-X plate (section 6). Each level's preview video plays exactly this.

{{BEATS}}

## 5. Camera

The camera is `Scriptable` for the whole reveal and set every frame (`RenderStepped`) from the formulas below. `t` is the
reveal time, `u` the time since the shot started, `core` the core's position, `pad` the launch pad top. FOV values are
Roblox's vertical `FieldOfView`.

| Shot | Position | Looks at | FOV | Roll |
|---|---|---|---|---|
| Launch | angle a = −112° + 14°/s × u; radius 8.0 shrinking to 6.8 by the launch; height 1.4 + 0.42 × (core height − 1.6) | (0, core height + 0.8, 0), rising 2.5 more in the 0.4 s after launch | 43° | 0 |
| Chase | inside the shaft: radius 3.3 round the centre, angle −60° + 48°/s × u (+37° per shot); height = core height 0.09 s ago − 4.6 | (0, core height + 6.5, 0) | 49° | 8° × sin(1.7 u) |
| Orbit | radius 10.5 round the shaft, angle −30° + 62°/s × u; height core + 1.4 | core + 1.6 up | 46° | −6° |
| Top | radius 3.2, 9.5 above the gate (sinking 0.5/s) | 4 below the gate, 35 % of the way to the core | 49° | 12° × sin(u) |
| Fly-by | radius 15.5 (shrinking 1.3/s), angle −95° + 23° × gate + 6°/s × u, 3.8 below the gate (rising 0.4/s) | gate centre + 0.6 up, 30 % toward the core | 43° | 0 |
| Summit (wide) | 19 from the platform, 6.5 up, angle −58° → −48° | between the platform (+3.5 up) and the core | 46° | 0 |
| Summit (hero) | eases from wide to: 12.8 from the platform, 2.9 up, angle −24° drifting +9° to the end | platform + 2.75 up | 37° | 0 |

* The blend wide → hero runs from burst − 0.25 to land + 0.35 (ease in-out). At the burst the camera also punches 12 % of the way toward its target in 0.12 s and eases back over 0.6 s.
* Cuts: a new shot starts 0.42 s after the last gate of the previous shot breaks. The summit shot starts 0.42 s after the last gate.
* Shake (added to the position): each gate hit 0.18 + 0.025 × tier studs, fading over 0.5 s; launch 0.15; burst 0.42; land 0.5 (0.6 s each); a tremble of 0.05 → 0.13 during a strain; 0.04 → 0.14 while the core cracks. Use smooth noise (three sines), not random jumps.
* Tier 12's last gate: the fly-by camera jumps in small blocks every 0.11 s (±0.15 studs).

## 6. The 1-in-X counter

The counter is a 3D plate that hangs in front of the camera (re-place it every frame at a fixed offset from the camera, so it
moves with the shake). Model: `Reveal_CounterPlate` (dark plate `#2B1E5E` → `#170E3A`, glowing rim in the current tier
colour, and a flat `Reveal_CounterPlate_Screen` face for a `SurfaceGui`).

* Text, line 1: `1 in ` + number. "1 in " is the tier colour mixed 25 % with white; the number is white with a dark outline (`#1C0F47`, `UIStroke` 3 px). Font FredokaOne.
* Text, line 2: the tier word in capitals in the tier colour (tier 12: white, scrambled), smaller (about half the height of the number).
* Screen position: centred, 15 % from the top while climbing (scale 1.25), moving to 10 % from the top at the card (scale 0.82). It drops in with a springy scale over 0.05–0.4 s at the start.
* It sways gently (±6° tilt) while climbing and holds still on the card.

How it climbs:

1. 1 until the launch.
2. Between gates it climbs on a **log scale** (each step ×10 feels the same length) with an ease in-out, so it reaches each gate's number exactly when that gate breaks: launch → gate 1 goes 1 → 10, gate 1 → gate 2 goes 10 → 100, and so on (Cosmic: 100M → 10B, Eternal: 10B → 1T, tier 12: 1T → 1Qa).
3. Each gate hit is a beat: the number pops (+16 % size for 0.3 s, a small tilt), the tier word flips over (0.3 s; the new word appears halfway), the plate rim and "1 in" change to the new tier colour.
4. After the last gate it keeps rolling on the log scale from the last gate's number to X with an ease-out (fast, then slower and slower) and **locks on X** at the lock beat with one more pop. The ticks slow down with it.
5. Show the number with the format of section 1 at every frame (so it reads 9.84K, 9.91K, 10K …).

```lua
-- t = reveal time; hits = gate times; V = {1, 10, 100, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e10, 1e12, 1e15}
local function lerpLog(a, b, k) return math.exp(math.log(a) + (math.log(b) - math.log(a)) * k) end
local function counterValue(t)
	if t <= launch then return 1 end
	local prevT, prevV = launch, 1
	for i, h in ipairs(hits) do
		if t < h then
			local k = (t - prevT) / (h - prevT)
			return lerpLog(prevV, V[i + 1], -(math.cos(math.pi * k) - 1) / 2)   -- ease in-out sine
		end
		prevT, prevV = h, V[i + 1]
	end
	if t < lock then
		local k = (t - prevT) / (lock - prevT)
		return lerpLog(prevV, X, 1 - (1 - k) ^ 3)                               -- ease-out cubic
	end
	return X
end
```

Tier 12: from the last gate's strain until 0.15 s after the lock, about a third of the digits are swapped for `# % & ? $`
every 0.07 s, and "1 in" flips between cyan and magenta every 0.25 s.

## 7. Every part and effect

Tier colour = the tier's main colour (section 1); "light" = mixed with white by the amount given.

### Launch pad (0 → launch + 1.5 s)
| Effect | How | Colour |
|---|---|---|
| Pad | `Reveal_LaunchPad`, metal | `#1C1736` |
| 3 pad rings | Neon rings, light up one by one 0.12 s apart, fade to 40 % after launch | Common mixed 30 % with white |
| Charge specks | 26 small Neon balls spiralling into the core before the launch (or a `ParticleEmitter` with negative speed) | white |
| Pad shockwave | `Reveal_Shockwave`, radius 0.5 → 9 in 0.8 s (ease-out), fading | white |
| Smoke puffs | 10 puffs (or `ParticleEmitter`, 0.6 s burst of 20), grey | `#B9B2D8`, 60 → 0 % |

### The core (start → burst)
| Effect | How | Colour |
|---|---|---|
| Shell | `Reveal_Core` shards (14), dark with a glowing edge (Fresnel look: `SurfaceAppearance` or a slightly bigger Neon copy at 85 % transparency) | `#2A1F55`, edge in the current tier colour |
| Heart | `Reveal_Core_Heart`, Neon, pulses | tier colour mixed 65 % with white |
| Halo | a soft glow ball round it: `PointLight` (Range 12, Brightness 3) + a `BillboardGui` glow image | tier colour, 50 % |
| Cage | 3 Neon rings (`Reveal_Core_Cage`) spinning on different axes, plus 12 beads | tier colour mixed 30 % with white |
| Trail | a `Trail` (0.35 s, width 2 → 0) while it flies | tier colour |
| Cracks | from the lock: the shards part a little (gap grows 0 → 0.12), heart brightness × 2.6, light leaks (Neon slits) | tier colour |
| Feed beams | 6 thin `Beam`s from the platform rim into the hovering core, from the arc end to the burst, thickening as it cracks | tier colour light 35 % (tier 12: cyan/magenta) |

The core moves: launch → each gate in a straight line up the shaft. Between gates it eases (accelerates out of the gate
it just broke). With a strain it reaches 2.6 below the gate early, then presses through slowly (ease-in cubic) during the
strain. After the last gate it flies a curve (quadratic Bézier: from the gate, up to 15 above the summit, down to the
hover point) during the arc time, then bobs ±0.18.

### Gates (one per tier above Common)
| Effect | How | Colour |
|---|---|---|
| Ring | `Reveal_GateRing`: 16 segments, metal frame + `__Neon_NeonWhite` strip | frame `#221A40` (tier 12: `#0A0A10`); strip = the gate's tier colour (tier 12: segments alternate cyan `#00F0FF` / magenta `#FF00D4`) |
| Skin | `Reveal_GateSkin` (Glass, 75 % transparent), bulges up 0.6 during a strain, pops at the hit | tier colour, 22 % |
| Shatter | at the hit, each segment flies outward 9–16 studs/s (+2–9 up), spins, falls with gravity, fades over 1.2 s | |
| Chunks | 6 `Reveal_GateChunk`s flung out with the segments | tier colour edge |
| Sparks | `ParticleEmitter`: one burst of 22, speed 14–30, lifetime 0.5, streak shape | tier colour mixed 50 % with white |
| Shockwave | `Reveal_Shockwave` flat at the gate, radius 6 → 30 in 0.75 s (ease-out), fading | tier colour light 30 % |
| Flash | a soft glow ball at the gate, scale 0.8 → 3.2 in 0.25 s, **max 35 % opacity** (tier 12: 20 %) | tier colour light 40 % |
| Light | `PointLight` Range 18, Brightness 2 → 8 for 0.2 s at the hit | tier colour |

### Shaft
| Effect | How | Colour |
|---|---|---|
| Rails, hoops | Neon, zone colour, 60 % transparent | zone colour |
| Speed streaks | `ParticleEmitter` round the shaft wall, rate 60/s, lifetime 0.4, long thin streaks moving down past the camera | white 55 % |
| Rocks, crystals | slowly spinning; rocks dark, crystals Neon in zone colour | `#15102A` / zone colour |
| Zone fog | `Atmosphere` is off; tint a big inside-out cylinder per zone, 92 % transparent | zone colour |

### Summit (arc → end)
| Effect | How | Colour |
|---|---|---|
| Platform | `Reveal_Platform`: metal, 3 Neon rings on top, 12 Neon lamps round the rim | metal `#1C1736`, rings/lamps tier colour |
| Back beams | 7 `Reveal_Beam`s on the back half of the rim (15° → 165°), radius 6.2; grow to 34 tall as the core arrives (0.05 s apart), get 70 % thicker and brighter for 0.8 s at the burst; fade toward the top | tier colour (tier 12: cyan/magenta alternating) |
| Sunburst | 20 `Reveal_SunburstBlade`s round a centre 26 behind and 6 above the platform, facing the camera, turning about 7°/s, opening at the burst | alternating tier colour / tier colour light 45 % (Chromatic: `#4FF0FF`, `#FF5FC8`, `#FFE14A`; Cosmic: `#FF4FD8`, `#8E6BFF`; Eternal: `#FF2E4D`, `#FFB020`; tier 12: cyan/magenta); 76 % transparent (Common, Divine, Celestial 85 %; tier 12 87 %) |
| Glow disc | a soft glow behind the sunburst centre, scale 0 → 14 in 0.5 s after the burst, 32 % → 0 | tier colour light 30 % |
| Dashed rings | 3 thin dashed Neon rings round the mutant (heights 0.9, 1.65, 2.4), nearly flat, spinning, pop in at the landing | tier colour / light |
| Landing wave | `Reveal_Shockwave` on the floor, radius 1 → 15 in 0.8 s (ease-out), fading | tier colour light 40 % |
| Dust | `ParticleEmitter` burst of 14 soft puffs round the feet | `#CFC8F0` |
| Floor bits | 16 small chunks flung up 5–11 studs and out 4–9, falling back | tier colour edge |
| Confetti (Epic and up) | `ParticleEmitter` 140 quads from above the platform, falling and fluttering, 3 s | tier colour, second colour, white, `#FFD23F`, tier light 50 % (Chromatic: `#78FFEB #FF7AC8 #FFE66B #FFFFFF #A27BFF`; tier 12: cyan, magenta, white) |
| Lights | key `#FFF4E8` from the front-left, two rim lights in the tier colour from behind, fill = tier colour mixed 50 % with `#8A7CFF` | |

### The mutant (burst → end)
* Appears at the burst just under the hover point, scale 0.25 → 1 (springy overshoot) in 0.18 s, falls to the platform with an ease-in over 0.42 s while it spins 1.5 turns (the spin eases out until land + 0.25 s), then wobbles on landing: height × (1 − 0.18 w), width × (1 + 0.12 w), w = e^(−7q) cos(22q), q = time since landing. Then it idles (its walk idle if it has one), turned 24°–32° toward the camera.
* Size: scale the kit so it is about 4–5 studs tall (Huge/size variants scale on top).

### Title (the card)
* The rarity word in capitals plus `!` (Celestial and up: `!!`); tier 12: `?@$73.gndkx!`.
* 3D letters (`Reveal_Glyphs`), each Neon in the tier colour with a dark `#1C0F47` copy 1.1× behind as the outline. Chromatic: each letter a different rainbow colour. Eternal letters `#FFE7A0` → `#FF2E4D`; Cosmic `#FFD6F6` → `#FF4FD8`; tier 12 `#E8FFFF` → cyan.
* Letters slam in one by one, 0.055 s apart, from card + 0.05: each one comes from 9 % of the screen higher and closer to the camera, scale 3 → 1 with an overshoot, twisting ±26° → 0, in 0.16 s, then bobs very slightly. Tier 12's letters scramble, then lock in place left to right.
* They sit centred at 23 % from the top of the screen, under the counter plate, above the mutant's head. Build them in front of the camera like the counter (or a `BillboardGui` of `ImageLabel`s if meshes are too costly).

## 8. Sounds

The previews have the full track (`tools/make_sound3.py` makes it from the timeline). In the game, play these from
`SoundService` at the same beats. Dark and loud: low drones, heavy slams, a heartbeat, war horns. Keep the music volume
ducked (−8 dB) during the reveal.

| Cue | When | What it sounds like | Volume |
|---|---|---|---|
| `Reveal_Drone` | whole reveal (loop) | low detuned saw drone in A; steps up a note at each gate (minor pentatonic: half-steps 0, 1.5, 2.5, 3.5, 5, 6, 7.5, 8.5, 9.5, 11, 12, 13.5); filter opens as it climbs; drops to 45 % after the burst | 0.5 |
| `Reveal_Rumble` | launch → burst | sub rumble, growing | 0.4 |
| `Reveal_Charge` | 0.5 s before the launch | rising whoosh | 0.6 |
| `Reveal_Launch` | launch | big sub kick + low crash | 1.0 |
| `Reveal_PreWhoosh` | 0.25–0.4 s before each gate | rising whoosh into the hit | 0.6 |
| `Reveal_Slam` | each gate hit | sub kick (100 → 30 Hz) + crash + glass shatter, a bit bigger each gate | 1.0 |
| `Reveal_Gong_<tier>` | each gate hit | dark metal gong on the new tier's note (one pitch per tier, or one sound with `PlaybackSpeed` = 2^(semitones/12)) | 0.7 |
| `Reveal_Tick` | while the number climbs, 13 per second; slowing to 3.5/s as it rolls onto X | tiny dark click, a note higher each tier | 0.25 |
| `Reveal_Heartbeat` | from the first gap longer than 1.05 s until the lock, every 0.78 s speeding up to 0.45 s; every 0.34 s while cracking | lub-dub, very low | 0.8 |
| `Reveal_ArcWhoosh` | arc | long falling whoosh | 0.6 |
| `Reveal_Riser` | arc end → burst | noise + tone climbing, trembling faster | 0.7 |
| `Reveal_Lock` | lock | slam + crash | 1.0 |
| `Reveal_Horn` | lock (Mythic and up: a short blast, then a long one 0.48 s later) | war horn: brassy saw stack, filter opens on the attack, slow vibrato; tier 12 goes out of tune | 0.9 |
| `Reveal_Crack` | 4–13 times from the lock to the burst, closer and closer | crisp snaps with a thud | 0.6 |
| `Reveal_Burst` | burst | huge boom (75 → 24 Hz, 3 s) + noise blast + low gong | 1.0 |
| `Reveal_Land` | land | heavy kick + low crash | 1.0 |
| `Reveal_Letter` | each title letter | short low punch, pitch up 8 Hz per letter | 0.5 |
| `Reveal_HornChord` | after the last letter | horn chord (root, fifth, octave, octave below) + gong | 0.8 |
| `Reveal_Confetti` | land (Epic and up) | 10 little pops | 0.3 |
| `Reveal_News` | news chip (Divine and up) | two-note chime | 0.5 |
| `Reveal_Glitch` | tier 12: the torn-bar pulses, the last gate, the burst, the landing | torn square-wave blips, bit-crushed | 0.6 |

Master: everything goes through a `ReverbSoundEffect` (dark hall, DecayTime 1.5, WetLevel −8 dB) and a
`CompressorSoundEffect` (Threshold −12, Ratio 4) on the reveal's `SoundGroup`. Respect the player's sound settings.

## 9. Card UI (2D, same as v2)

Only the bottom part of the card is 2D (`ScreenGui`): name, NEW! badge, chips, buttons, news chip, skip hint. The counter
plate and the title are 3D (sections 6, 7). Positions at 1280 × 720 (scale with the screen; see section 14 for phones):

| Item | Where | Look | In at |
|---|---|---|---|
| Dark band | bottom 200 px, transparent → 62 % `#080418` | helps white text read over the bright platform | card − 0.1 → +0.4 |
| Name | centre, y 594 | Fredoka 40 px, white → `#F1EEFF`, side `#9C92D6`, outline `#1C0F47` | card + 0.3 → +0.75, slides up from below (springy) |
| NEW! badge | left of the name, tilted −10°, pulsing ±6 % | `#FF4F7B` rounded box, `#1C0F47` outline, white "NEW!" | with the name |
| Chips | centre row, y 638 | 1: "1 in X" in the tier colour mixed 45 % with white (tier 12: `#00F0FF`); then variant chips (aura, size, mutation) in `#E9E4FF`; last: the source ("Sprout Stand", "Mythic Egg", "Spliced", "Wheel") in `#FFF6DF`. Nunito Black 17 px, ink `#302858` | with the name |
| Buttons | y 686: "Awesome!" (green `#7ED957`) at x 535, the second button (purple `#A27BFF`) at x 745, 190 × 46 | second button: "Hatch again" for stands/eggs, "Equip" for rare pulls and splices, "Spin again" for the wheel | card + 0.65 → +1.0 |
| World news | top right, 400 × 44, cream `#FFF6DF` with a dark-red base (`#7A0A1E`; tier 12 `#B0009A`) | "★ (player) got a (species)!"; tier 12: "★ (player) broke reality". Divine and up only. Also sent to every server's chat. | card + 0.5 → +0.85, leaves 0.3 s before closing |
| Skip hint | bottom right | "tap anywhere to skip", white 80 %, pulsing | from 0.6 s |

## 10. Skip on tap

* Any tap/click after 0.6 s skips. Skipping jumps straight to the card's finished state: the 3D stage is built at the summit, the mutant standing on the platform, counter showing the final X, title letters in place, the info and buttons already up (no fly-ins). The card sound (`Reveal_HornChord`) plays once; all other reveal sounds stop with a 0.15 s fade.
* A second tap on the card does nothing; only the buttons close it.
* The first time a player ever gets a tier (their first Legendary, first Mythic …), skipping is allowed only from the lock beat on.

## 11. Eggs, stands, wheel and splice claims

All four use the same reveal. Only the start and the source chip change.

| Source | Before the reveal | Source chip | Second button |
|---|---|---|---|
| Egg (hatching) | the egg model in the world shakes 0.4 s and cracks; then fade to the stage (0.25 s dip to `#030208`, not white) | the egg's name, e.g. "Mythic Egg" | "Hatch again" (or "Equip" for Mythic and up) |
| Stand (buying from a stand) | the stand's item flies into the camera (0.3 s); fade to the stage | the stand's name, e.g. "Sprout Stand" | "Hatch again" |
| Wheel | after the wheel stops and the prize slot glows for 0.5 s; fade to the stage | "Wheel" | "Spin again" |
| Splice claim | after the splicer animation; the splice pod's light goes into the core | "Spliced" | "Equip" |

* Several results at once (multi-hatch): play the reveal for the rarest one in full; for the others show only their cards, one after another, each with a 0.25 s slide (left to right).
* Auto-hatch or "fast reveals" setting: Common to Epic go straight to the card (1.2 s, with a short gate-burst sound and the counter rolling 1 → X in 0.6 s). Legendary and up always play in full.
* Close: "Awesome!" closes (0.2 s fade back to the game camera); the second button closes and repeats the action.

## 12. Tier 12

Plays the Glitch level (24.2 s). Everything as above, plus:

* Zone colours: cyan and magenta; the last gate's segments alternate cyan/magenta; the frame is near black `#0A0A10`.
* The last gate (gap 2.9 s) has a 1.2 s strain: the world **tears** — rocks, streaks and hoops jump sideways in blocks (every 0.1 s, offsets up to 0.6 studs), the camera jumps in small blocks, and torn bars (8 thin cyan/magenta bars, 1–5 % of the screen high) slide across. The bars come in **three slow pulses only** (0.45–0.6 s each): as the last gate strains, at its hit, and at the landing.
* The counter scrambles digits (section 6); the tier word is always `?@$73.gndkx!`, scrambling some letters every 0.08 s.
* The core's shell turns near black `#14161C` after the last gate; the heart flickers cyan/magenta.
* The mutant tears in: two colour ghosts (cyan and magenta copies, additive) start about 1 stud to the camera's left and right at 65 % opacity and converge onto it from land − 0.1 to land + 1.1 s, fading out. The mutant itself jitters sideways (±0.3, new offset every 0.09 s) for 0.9 s after landing. Afterwards, every 0.08 s there is a 6 % chance the ghosts kick out 0.35 studs at 18 % for one step.
* Horns and chords go out of tune (a slow ±2–3 % pitch wobble).
* News: "★ (player) broke reality".
* No full-screen effects: the torn bars cover at most a quarter of the screen at once, there is no white flash, no strobe.

## 13. No full-screen flashing

* No effect covers the whole screen with a bright colour. The brightest moments (gate flash, burst glow) are glows in the world, at most 35 % opacity, never more than about 60 % of the screen.
* At most 3 slow pulses of any repeating brightness change in one reveal (tier 12's torn bars), each at least 0.45 s long, nothing faster than 3 per second.
* Shake stays small (≤ 0.5 studs) and fades within 0.6 s.

### Reduced Motion version (setting, and the OS "reduce motion" flag where Roblox exposes it)
A still version, about 2.5 s:
1. 0.0 s: cut straight to the summit hero shot (no shaft, no flying, no shake). The core hovers, cracked, glowing in the final tier colour.
2. 0.0–0.8 s: the counter fades in already at the final tier word and counts 1 → X in 0.8 s (no pops, no tilt), with soft ticks.
3. 0.8 s: the core opens with a 0.3 s fade (no shards flying), the mutant fades in standing on the platform (no spin, no squash), sunburst static (not turning).
4. 1.1 s: title letters fade in together (no slam); info and buttons fade in at 1.4 s.
5. Sounds: drone, one soft gong per tier passed (not stacked: 0.08 s apart), the horn chord at 1.1 s. No heartbeat, no slams.
6. Tier 12: same, with the scrambled name shown statically and no torn bars or ghosts.

## 14. Phones (844 × 390) and safe areas

* Design in scale, not pixels. Keep everything inside the safe area (`GuiService:GetGuiInset()` at the top, plus 44 px side margins on phones for notches).
* Phone layout at 844 × 390 (landscape):

| Item | Desktop 1280 × 720 | Phone 844 × 390 |
|---|---|---|
| Counter plate (card) | centre, top at 36 px, about 320 × 110 | centre, top at 40 px (below the Roblox top bar), about 230 × 70 |
| Title | centre at y 167 | centre at y 112, about 40 px tall letters |
| Mutant | feet at y ≈ 570, about 280 tall | feet at y ≈ 282, about 150 tall (camera FOV 40° on phones) |
| Name + NEW! | y 594, 40 px | y 296, 26 px |
| Chips | y 638, 17 px text | y 322, 14 px text (chips wrap to 2 rows if wider than 600 px) |
| Buttons | y 686, 190 × 46 | y 357, 170 × 44 (44 px is the minimum tap height) |
| World news | top right, 400 × 44 | top right under the top bar, 300 × 36, 13 px text |
| Skip hint | bottom right | bottom right, 12 px, inside the side margin |

* During the climb the counter sits at 15 % from the top on desktop and 18 % on phones (to clear the top bar).
* Test on 844 × 390 and 1280 × 720 at least; nothing may be cut off.

## 15. Performance budget

Everything is client-side and built from a pool when the reveal opens; it is destroyed (or returned to the pool) when the card closes.

| What | Budget |
|---|---|
| Parts alive at once | ≤ 250 (build gates 3 ahead of the core and remove gates 2 behind it; a full gate is 16 segments + 6 chunks + skin + shockwave = 24 parts) |
| MeshParts with `__Neon_` | ≤ 120 |
| Triangles on screen | ≤ 60k (gate ring 2.5k, platform 2.2k, core 1.9k, glyphs ≈ 550 each) |
| Lights | ≤ 4 `PointLight`s (core, current gate, two at the summit); `Shadows` off on all |
| Particle emitters active | ≤ 6 |
| Particle rate | ≤ 400 particles/s total (streaks 60/s; sparks 22 per gate burst; confetti 140 in one burst; dust 16) |
| Beams | ≤ 14 (6 feed + 7 back beams + 1 trail) |
| Sounds playing at once | ≤ 8 |
| Frame time | the reveal must hold 60 fps on a mid phone; if the frame time is over 20 ms for 0.5 s, drop the rocks, the streak rate (to 20/s) and the confetti (to 60) |

* Move things with `CFrame` set every frame from the formulas (like the previews), not with physics. One `RenderStepped` connection drives the whole reveal from `t`.
* Text is two `SurfaceGui`s (counter) and the glyph meshes (title): never rebuild meshes per frame; only change `Text`, `Color` and `Transparency`.

## 16. Files

| Path | What |
|---|---|
| `1_Preview_Videos/` | the six levels and the all-levels reel (1280 × 720, 30 fps, with sound) |
| `2_Storyboards/` | one sheet per video: key frames with their beat times |
| `3_Models/` | FBX props (`Reveal_*.fbx`) and `previews/` (one PNG each; Neon parts are shown white, the code tints them) |
| `tools/` | the scripts that made all of this (see `README.md`): `reveal3d.py` (the Blender 3D scene, renders the frames and `timeline.json`), `overlay/` (the 2D card UI drawn in a browser), `make_sound3.py` (the sound), `finish.py` (composite, encode, storyboards, reel), `export_props.py` (the models), `build_spec.py` + `spec_template.md` + `beats_md.py` + `tier_table.py` (this spec's tables) |

Model rules (same as all other kits): 1 unit = 1 stud, the front faces −Z in Roblox, pivot at the bottom centre, one palette
texture, glowing parts `<Name>__Neon_<Colour>` (set Material Neon and Color), glass parts `<Name>__Glass_<Colour>_<NN>`
(Glass at NN % opacity). Parts named `__Neon_NeonWhite` are tinted per tier by code.

{{MODEL_TABLE}}
