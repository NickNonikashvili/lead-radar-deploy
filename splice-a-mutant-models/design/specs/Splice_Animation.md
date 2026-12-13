# Grow a Mutant — Splice Animation ("Toss into the Splicer")

Status: **v0.3 design + client code**. Code: `roblox/ui/SpliceToss.lua` and `roblox/ui/GlitchName.lua`.
Preview: `marketing/splice/Splice_Toss.mp4`, which shows three splices (Epic, a body mutation to Secret,
and a body mutation to Glitched) and the tier card. The storyboard is `marketing/splice/Splice_Storyboard.png`.

The idea: you **throw** your two parents into the Splicer. It **gulps** them, shakes and **charges
up** while its core light climbs through the rarity colours. Then the child **bursts out** of the
top, **lands in front of you** and gets its **rarity reveal**. The rarer the child, the longer the
climb and the bigger the reveal. The tier colours and names are in `Rarity_Tiers_and_Bodies.md`.

---

## 1. When it plays

A splice runs on a timer (`03_Splicing.md` §4: 30–600 s), and the client does not know the child
until it is claimed. So the animation has two halves with an idle in between:

| Moment | Server action | Client call | What you see |
|---|---|---|---|
| Splice starts | `StartSplice` ok | `SpliceToss.tossIn` | the parents are thrown into the pods and gulped |
| While the timer runs | — | `SpliceToss.brew(splicer)` → `stop()` | soft white core glow, the helix turns slowly |
| OPEN | `ClaimSplice` ok (child, `info.bodyMutated`) | `stop()`, then `SpliceToss.open` | charge-up and rarity climb, burst, landing, reveal |

`SpliceToss.play` runs both halves back to back. It is used for previews and tests.

- Only the splicing player sees it. Everyone else sees the Splicer's normal state and the usual
  server message for rare results (`Rarity_Tiers_and_Bodies.md` §6).
- The child is in the save before `open` starts, so leaving mid-animation loses nothing.
- Opening several finished splices at once plays them one after another, and each tap skips one.

---

## 2. The beats

Times are for one splice at normal speed. `T` is `SpliceToss.Timing`.

| # | Beat | Length | What happens |
|---|---|---|---|
| 1 | Wind-up | 0.25 s | both parents stand beside you, crouch (−12 % height) and spring |
| 2 | Toss | 0.85 s | each flies in a high arc (about 7 studs above the nozzle) with one forward flip, shrinking to 70 %. Parent B leaves 0.3 s after A |
| 3 | Portal | 0.45 s | a ring opens over each pod nozzle as its parent arrives: pink on the left, blue on the right |
| 4 | Suck | 0.22 s | the parent squeezes into the nozzle (thin and tall) and vanishes in a puff of pod-colour sparks |
| 5 | Gulp | 0.32 s | the Splicer bumps 3.5 % bigger and the pod flashes |
| 6 | DNA pulse | 0.45 s | a glowing ball in the pod colour arcs from each pod into the centre chamber |
| — | *(tossIn ends here; the brew idle runs until OPEN)* | | |
| 7 | Charge | 1.7–4.2 s | the core grows and steps through the tier colours with a tick on each step. The Splicer shakes more and more, and the helix spins faster and faster (2 → 24 rad/s). A tier-coloured Highlight sits on the whole Splicer |
| 7b | Overload | 1.2 s | **body mutation only**: see §4 |
| 8 | Burst | 0.35 s | a white flash at the top, a floor shockwave ring in the tier colour (2 → 34 studs), 40 sparks, and a screen shake (stronger from Celestial up) |
| 9 | Flight | 0.8 s | the child shoots out of the top in an arc (apex 9 studs) with one full spin, growing from 45 % to 100 % |
| 10 | Landing | 0.36 s | thud, dust ring and smoke puff, a squash and settle, and a small shake |
| 11 | Reveal | 2.6 s | a beam in the tier colour, a floor ring and the tier card (§3), a "roar" pulse on the child (+8 % and back), and the tier effect |

Total length, from `play()` to `onDone`. These are measured in a frame-by-frame test of `SpliceToss.lua` at 60 fps, and include the card's 0.27 s shrink at the end:

| Result | Plain | By body mutation |
|---|---|---|
| Common | 7.9 s | — |
| Rare | 8.3 s | 9.3 s |
| Epic | 8.6 s | 9.5 s |
| Mythic | 9.0 s | 10.0 s |
| Secret | 9.2 s | 10.2 s |
| Celestial | 9.7 s | 10.6 s |
| Glitched | 10.3 s | 11.3 s |

Splitting it: `tossIn` takes 2.1 s, and `open` takes the rest. From the burst to the card is 1.2 s, and the card is on screen for 2.9 s.

Mutants pivot on the centre of their Core part, not their feet, so the module lifts each parent and
the child by `pivot − lowest point` to stand them on the floor (as MutantWander does).

### 2.1 The charge and the rarity climb

```
stopAt = bodyMutated and tier − 1 or tier            -- the overload pushes it the last step
chargeTime = min(1.7 + 0.22 × (stopAt − 1), 4.2)      -- seconds
tick i (1..stopAt) at  (s_i − s_1) / (s_stopAt − s_1) × chargeTime × 0.85
       where s_i = Σ_{j=1..i} 1 / (1 + 0.35 (j − 1))   -- each step comes sooner than the last
```

The result shows at 85 % of the charge, so the last 15 % holds on the final colour while the shake
peaks. Tick pitch rises 0.07 per tier. A Common gets one tick and a short hum. A Legendary climbs
through five colours and has to be watched.

### 2.2 Where things are

| Point | Source | Fallback without the attachment |
|---|---|---|
| `SAM_PodL`, `SAM_PodR` | Attachments just above the two pod nozzles. PodL is the pink pod, on the player's left; parent A goes there | bounding box: ±32 % of the width, 58 % of the height |
| `SAM_Core` | Attachment in the middle of the centre chamber | 42 % of the height |
| `SAM_Top` | Attachment on top of the centre chamber, under the helix | 86 % of the height |
| Landing point | 40 % of the way from the Splicer's front (5 studs out) to the player, at the player's feet | — |
| Parent start | beside the player, 2.6 studs left and right, 1 stud toward the Splicer | — |

"Front" points from the Splicer toward the player, so it works from any angle. The helix is the
Splicer part named `Lab_Splicer_Helix`.

**Studio task (once):** add the four Attachments to `Lab_Splicer` in the plot template. The positions
below are for the exported model, measured from the bottom centre of its footprint in studs (Y up,
the front faces +Z):

| Attachment | Position |
|---|---|
| `SAM_PodL` | (−3.9, 5.0, 0) |
| `SAM_PodR` | (3.9, 5.0, 0) |
| `SAM_Core` | (0, 3.3, −0.45) |
| `SAM_Top` | (0, 6.2, −0.45) |

Check them against the real model. The pods' nozzles are where the two pipes leave the pods, and
the core is the middle of the glass chamber.

---

## 3. The reveal

The card is a BillboardGui 2.2 studs above the child's head, always on top. It pops in with a
Back ease over 0.45 s and shrinks away at the end. It shows:

1. **The tier name**: big, in the tier colour with an outline in the edge colour. Dark-card tiers
   (Secret, Cosmic and Glitched) get a black outline and a dark plate behind the name, with a
   3 px stroke in the tier colour.
2. **The body name**, in white.
3. **The power**: ⚡ counts up from 0 over 0.9 s, with thousands separators.

The beam is a Neon cylinder in the tier colour, 60 studs tall. Its peak width is
2.4 + 0.18 × tier studs. It widens fast, then thins and fades out over 1.6 s.

Tier effects stack on top of the beam and card:

| Tier | Extra |
|---|---|
| Common–Epic | — |
| Legendary and up | a burst of 30 + 4 × tier sparks in the tier colour |
| Secret | mint smoke rolls out at the feet |
| Divine | a gold halo ring opens above the head |
| Celestial | 50 white star motes drift out around the head |
| Cosmic | FOV punch (−10° and back over 0.7 s) and a purple nebula cloud |
| Eternal | an ember storm: 70 rising fire embers |
| Glitched | §5 |
| Secret, and Cosmic and up | the world dims for 1.2 s: ColorCorrection brightness down to −0.28, tinted 25 % toward the tier colour |

The glow colour of each tier is the colour the core, beam and text use. It is the main colour,
except on dark-card tiers, where it is the edge colour. Divine uses `#FFE17A`, between its pale main
and its gold edge, so the beam is not plain white.

| Tier | Glow |
|---|---|
| Common | `#9EA3B8` |
| Uncommon | `#5CC23A` |
| Rare | `#4FA8FF` |
| Epic | `#A27BFF` |
| Legendary | `#FFB020` |
| Mythic | `#FF4F7B` |
| Secret | `#3DFFB5` |
| Divine | `#FFE17A` |
| Celestial | `#8FE3FF` |
| Cosmic | `#FF4FD8` |
| Eternal | `#FF2E4D` |
| Glitched | `#00F0FF` + `#FF00D4` |

---

## 4. Body mutation: the overload

When `info.bodyMutated` is true (`Rarity_Tiers_and_Bodies.md` §4):

1. The climb **stops one tier short**, so the player thinks they got e.g. a Mythic. (A Common
   result has no tier below it, so it never plays the overload.)
2. **OVERLOAD (1.2 s):**
   - The Splicer's Highlight blinks red (`#FF2846`) 9 times a second, whatever the frame rate.
   - The shake jumps, growing from 0.12 to 0.37 studs.
   - Steam puffs come out of the pods, one every 0.11 s.
   - An alarm sound plays.
   - The banner **BODY MUTATION!** slams in (2.2× down to 1×, Back ease) at 30 % screen height, in
     red with a dark outline. It fades out after 1.4 s.
3. The core jumps **one more tier** with a big tick and a shake, then the burst follows.
4. The child that lands has a different body from both parents. That is the surprise.

---

## 5. Glitched

The top tier breaks the animation on purpose:

- **Name:** `GlitchName.attach(label)` scrambles the tier label. Every 0.07 s it swaps 1–3
  characters of `?@$73.gndkx!` with characters from `?@$73.gndkx!,&/)#%*<>{}|~`. Every 1.2 s it
  snaps back to the clean text for 0.15 s. The same rule runs on the card, the climb label and
  anywhere else the tier name shows.
- **Ghosts:** for 2.2 s, two Neon copies of the child, one cyan (`#00F0FF`) and one magenta
  (`#FF00D4`), 55 % transparent, sit ±0.12 studs either side. On about 30 % of frames they jump out
  to ±0.35 studs.
- **Screen tear:** for 2.2 s, a cyan or magenta line 2–16 px tall flashes across the screen at a
  random height on about 35 % of frames.
- **Sound:** bit-crushed noise under the reveal chord.
- The preview video adds what a ScreenGui can't do cheaply: an RGB split, scanlines and torn slices
  of the whole picture.
- It always comes with the overload (Ouroboros → Glitch is a body mutation). The 1-in-250,000 glitch
  on any splice also plays the overload.

---

## 6. Skip, reduced motion and low effects

| Situation | Behaviour |
|---|---|
| Tap / click / button A before the reveal | `run.skip()`: everything before the reveal plays 4× faster. The reveal always plays at normal speed, so you always see what you got |
| Tap during the reveal | `run.skip()` after the card has shown for 0.8 s closes it early (the child is already yours) |
| Reduced Motion on (`GuiService.ReducedMotionEnabled`, the same check as UIAnim; `UserGameSettings.ReducedMotion` as a fallback) | no Splicer shake, no helix spin, no screen shake, no FOV punch, no screen tear, and the Glitched ghosts stay close; the colours, card and sounds stay |
| `opts.lowEffects = true` (pass your "Low effects" setting) | no particles and no screen tear |
| `run.cancel()` | stops at the next frame and cleans up (e.g. the player resets). Nothing after it plays: no burst, banner, sounds or card. `onDone` still fires (with the child, from `open`/`play`) so you can place it |

Everything the module makes lives in one `SpliceTossFX` Folder that is destroyed at the end. The
Splicer's pivot, scale and helix are put back.

---

## 7. Sounds

`SpliceToss.DefaultSounds` lists the keys. An empty id skips that sound. The preview video uses
synthesised stand-ins, and these are the briefs for the real ones (add them to `Audio_Spec.md` §4.4):

| Key | When | Brief | Length |
|---|---|---|---|
| `whoosh` | each parent leaves | airy throw whoosh, ±10 % pitch | 0.5 s |
| `gulp` | each parent enters a nozzle | wet cartoon gulp, low | 0.25 s |
| `charge` | start of the charge | rising machine hum that loops until the burst | 1.7–4.2 s |
| `tick` | each tier step | clean glassy tick; pitch rises 0.07 per tier | 0.1 s |
| `overload` | body mutation | two-tone alarm, a little distorted | 1.2 s |
| `burst` | the burst | deep boom + glass pop | 0.9 s |
| `land` | the landing | heavy thud with dust | 0.3 s |
| `reveal` | the reveal | a major chord stab that rises with the tier (pitch 0.9 + 0.03 × tier) | 1.2 s |
| `glitch` | Glitched reveal | bit-crushed noise bursts | 1.8 s |

---

## 8. Code checklist

1. Put `SpliceToss.lua` and `GlitchName.lua` in ReplicatedStorage next to `UIAnim`.
2. Set `SpliceToss.FRONT_IS_PLUS_Z` to the same value as `MutantFactory` `Kits.FRONT_IS_PLUS_Z`.
3. Splicer panel, after `StartSplice` succeeds:
   - Build display copies of both parents.
   - Call `tossIn`.
   - In `onDone`, start `brew` and keep its `stop` per Splicer.
4. On OPEN, after `ClaimSplice` succeeds:
   - Close the panel.
   - Call `stop()` on the brew.
   - Build the child.
   - Call `open` with `tier = DNA.rarityIndex(child)`, `bodyMutated = info.bodyMutated` and the power.
   - In `onDone`, parent the child to the plot as a wandering pet (`MutantWander.Spawn`).
   - Then show the existing claim toasts (new trait, aura up, element), 0.3 s apart.
5. Bind a full-screen tap / `ButtonA` to `run.skip()` while it plays.
6. Add the four Splicer attachments in Studio (§2.2).
7. Upload the sounds and fill in `SpliceToss.DefaultSounds`.

---

## 9. The preview video

`blender/make_splice_video.py` builds the lab scene with the real Splicer, a stand-in avatar and
the real mutant kits, and plays the same beats with the same timing. To rebuild it:

```
python make_splice_video.py render      # 3D frames (Cycles, 1280×720, 24 fps)
python make_splice_video.py compose     # text, glitch post, end card, sound → marketing/splice/
```

Set `SAM_SPLICE_TEST=1` to use only Blob and Wolf, for a quick test before the whole roster is built.
