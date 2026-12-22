# Upgrading a kit to v5: staged moves, visible signature rules, setup/payoff, hitstop and sound

The designer's brief: **"upgrade all the designs to make them look way better."** The v4 pack made every ability its
own long, strong choreography. v5 makes those clips *play the design*: the player commits to a short first stage,
chooses whether to recast into the next one, and can cancel the flourish at the end; hits freeze both fighters
only on contact; every kit's special rule shows on the body, the HUD, the targets and in sound; and every kit has
setup/payoff pairs that feel different when cashed in.

Read first, in this order:

1. This file.
2. `AFTERSKY_Assets/Redesign_v3/ABILITY_UPGRADE_PLAN.md`: section 3 (the system rules) and section 4 (three kits
   worked through: Musashi, Tesla, The Big Bad Wolf). Section 4 is the level of thinking each kit gets.
3. `kits/Musashi.py` and `plans/Musashi.json`: the finished v5 reference. Copy the **structure**, never the poses.
4. `V4_AUTHORING.md`: the choreography format (poses, beats, effects, markers). Everything in it still holds,
   except where this file says otherwise.
5. Your kit's entry in `AFTERSKY_Assets/Redesign_v3/data/constellations_v3.json`: `signature`, `passive`, `m1`,
   each move's `effect`, `hold`, `cc`, `counter`, `range_studs`, the `awakening` and the `combo`.

## Decisions already made by the designer

1. **Cooldown:** it starts when the chain ends. Stopping after stage 1 refunds 20%.
2. **New mechanics are approved.** Add recasts where staging creates a natural choice, and mark them `"new": true`
   in the plan file.
3. **No recorded voice lines.** Text cues only. Don't put spoken lines in the sound palette.
4. **Sound:** we ship a cue sheet now (sound ids with descriptions), and real sounds come later.

## What changed in the library

| v4 | v5 |
|---|---|
| `hitstop=` froze the clip with a shudder | On a **contact** beat (`hit=`, or an `Impact` / `GrabStart` / `Throw` mark) nothing is frozen any more. The beat gets a `Hitstop_<Tier>` marker, and game code freezes attacker and target together, on contact only. Tier from `hitstop=`: up to 0.08 Light, 0.15 Medium, 0.24 Heavy, above that Ultimate (F and Awakening only; a tap tops out at Heavy). `tier="Heavy"` overrides it. On beats with no contact, `hitstop=` still freezes, as a pose accent. |
| | `payoff=True` on a beat: a `Payoff` marker, which adds freeze time and plays the kit's payoff sting. Use it on hits that cash in a setup. |
| one tap clip per move | `Cut("Name", window=0.7, on_hit=False, strike=, motion=, notes="...")` inside a tap's beats splits it into **stages**: the compiler writes `<Kit>_<Key>_S1`, `_S2` ... cut out of the solved tap. `Tail("...")` marks where the cancellable ending starts. The full `<Kit>_<Key>` clip stays (stages and tail back to back). |
| | `SFX("<kid>/<sound>", delay=)`, or a plain id string, in `K(..., sfx=[...])`: the kit's own sound cues. |
| | `Extra("Name", Clip(...), role, key=None, strike=, motion=)` in `Kit(..., extras=[...])`: clips the design needs beyond the moves. |
| | `Move(variants={"Water": Move(tap=Clip(...), strike=, motion=)}, selector="ring", tap_variant="Earth")`: alternative taps chosen by kit state. |
| | `Clip(..., mask="upper")`: an upper-body overlay played over walking. |
| | `Move(long_lock="reason")`: lets a stage 1 run over the lock limit, as a warning. Use it only with a real reason. |

`check_kit.py` now also prints each move's stages and checks your plan file and every sound id. The markers
`StageEnd RecastOpen RecastClose TailStart Payoff Hitstop_*` are written for you; don't put them in `mark=`.

## The checklist, per kit

### A. Stages: every Z, X, C and V

- **Stage 1 lock**: from the press to the first `Cut`, or to the `Tail` when there is no Cut.
  - Z and X: at most **1.3 s**. C and V: at most **1.5 s**.
  - Over the limit is a hard error. To fix it:
    - shorten the gather (the hold version keeps the big gather: it starts from the `"gather"` beat);
    - move flourishes behind the `Tail()`;
    - or `Cut` the second phase into a recast.
- **A `Tail()` in every Z, X, C and V**, before the flourish: the held finish, a resheathe, dusting off, the casting
  hand still raised. Tails run about 0.4-1.0 s. Damage hits go *before* the Tail.
  - The one exception is a delayed hit that game code times from a marker: give the strike `at=` that marker,
    like Musashi's Void cut, `strike(..., at="VFX_Void")`.
- **The design's own timings must be true.** If the text says "0.6 s telegraph", "lands 0.6 s later" or "pulses
  every 0.4 s", the clip must match it. This was the biggest v4 problem: taps slower than their own text.
- **End every stage in a ready pose** that can be held. The compiler holds a slightly settled copy of that last
  pose through the recast window, then returns to rest; the next stage starts from it. Grounded is best. Mid-air
  only on purpose.

### B. Recasts (new mechanics)

- Give **at least 2** of Z X C V F a recast stage. Pick moves whose v4 choreography already has a natural second
  phase: a follow-up strike, a detonation, a juggle, a second blast, a pounce, closing a trap. Musashi's V is the
  model: the v4 beats "four cuts down the line" became the recast *String of Fish*.
- A recast must be a **real choice**: the player either recasts or takes something else.
  - Things to give up: the cooldown refund (20%), a lingering effect (Musashi's pine stays as cover if he doesn't
    recast), position, safety.
  - Things to gain: damage, a juggle, a payoff.
- `on_hit=True` for follow-ups that only make sense after a hit (juggles, chases, grabs).
- `window` 0.5-0.8 s. At most 2 Cuts per move.
- Give the Cut its own `strike=` / `motion=` when that stage hits or travels differently. The Cut's `notes` is one
  line telling the player what the recast does.

**Library additions (use them instead of a note to game code):**

| Need | Write |
|---|---|
| A hit window that deals no damage (a nudge, a blessing, a trap arming, a take-off gust) | `strike(..., knock="none", power=0, damage=False)` on that stage: the `Move` strike covers stage 1, each `Cut(strike=)` its own stage, `Extra(strike=)` an extra. It holds for every hit of that stage. If stage 1 is harmless and the hold version isn't, give the Move a `release_strike=`. |
| The hold version hits differently (another shape, reach or knock) | `Move(..., release_strike=strike(...))` |
| The hold version travels differently, or only the hold version travels | `Move(..., release_motion=dash("VFX_Rush", "Land", 40))`: its markers must be in the **release** clip. `release_motion=False`: the hold version stays put. |
| The design keeps the recast open longer than 1.5 s | `Cut("Name", window=1.5, reoffer=4.0, ...)`: seconds in total. The caster may walk and use other moves meanwhile. |

### C. F and the Awakening

- **F** keeps its cinematic. Make sure the committed part is under `SuperArmorStart/End` or `IFrameStart/End`. Put a
  `Tail()` before the final recovery. F may get a recast: an aimed second blast, cutting the beam early, a
  follow-through.
- **The Awakening** needs nothing: its lock ends at `ModelSwap` automatically. Add `sfx=` for its signature moments.

### D. Hitstop

- Check every contact beat's tier:
  - launches, pins, grabs and big single blows: Heavy (`tier="Heavy"`);
  - the F finisher: Ultimate;
  - flurries and ticks: Light;
  - most other move hits: Medium.
- `payoff=True` on hits that cash in a setup inside the clip itself, e.g. a recast juggle hit, or detonating a mark
  the move just left. (State-based payoffs, like a Ripened ring, are decided by game code; list them in the plan's
  `pairs`.)

### E. Sound

**The palette** goes in the plan's `sounds`:

- 14-25 kit sounds, each `{ "id": "<kid>/<name>", "group": ..., "desc": "one line" }`.
- `<kid>` is the slug in lower case: `musashi`, `the_big_bad_wolf`, `joan_of_arc`.
- Groups:
  - `telegraph`: the warning, heard 40-60 studs away;
  - `swing`, `impact`, `payoff`, `state`, `loop`.
- It **must** include:
  - `<kid>/payoff`, the payoff sting, unique to the kit;
  - `<kid>/hero_<Name>` for every key whose clips use a `hero` effect (Z X C V F Awaken), and for every extra
    with a hero effect, using the extra's name.
- `check_kit.py` lists any id that is used but missing.

**On the beats:**

- put `sfx=` on every move's **warning** (the telegraph sound enemies react to);
- on the signature **state changes** (a dial step, a polarity flip, Huff banked);
- and on the distinctive swings.
- Don't add generic whooshes, impacts by tier, landings, dashes or the model swap: those are automatic.

### F. Extras: the clips the design needs that v4 lacks

| role | When | Example |
|---|---|---|
| `m1_hold` | the kit's `m1` text describes a hold attack | Musashi's quick-draw lunge |
| `passive` | the passive has a visible action: a block, a catch, a stance, a disguise idle | Musashi's Cross-Block (loop) and Cross-Catch |
| `overlay` | a body tell for the signature state, when it's a pose. `Clip(mask="upper")`, `end_rest=False` or `loop=True` | Musashi's Ripen |
| `form` | a move turns him into a form with its own attacks or movement | the Great Wolf's M1 and run |
| `outcome` | the design describes a special interrupted or failed outcome | the Wolf landing in his own pot |
| `loop` | an open-ended held state a recast needs: aiming, conducting | Tesla's beam aim |

- Usually **2-5 extras** per kit. Don't pad.
- Each extra must be as distinct as any move, because `uniq.py` compares it.
- Name extras with letters and digits only.

### G. Variants (optional)

Only when the kit's signature rule switches a move's *technique* by state, like Musashi's C per ring. Each variant
is a full tap: it may have a Tail, but no Cut.

### H. The plan file: `plans/<Slug>.json`

Copy the shape of `plans/Musashi.json`:

```
kit, identity (one line)
signature: name, rule (one line), hud, body_tell, marks, sound
passive: what's added so it shows (clips, effects, sound)
m1: what's kept or added
moves: Z X C V F Awaken -> stage1, recasts [{name, desc, new}], tail, hitstop, warning
pairs: at least 3 x {setup, payoff, result}
status: the marks and states this kit puts on itself or on targets -> {id, on: self|target|zone, icon, duration_s,
        sound, desc}
sounds: the palette (above)
```

Write it as the designer would read it: plain, concrete, short sentences. A new player should be able to read
the kit's state from across the arena (see section B of the plan). Every `body_tell` must be visible to *enemies*
from any angle, and every target mark gets an icon with a timer ring.

## Commands

```bash
cd AFTERSKY_Assets/_Source/animation/authoring/v4
python3 check_kit.py <Slug>                     # compile + validate + plan and sound checks (exit 1 on a hard error)
python3 check_kit.py <Slug> --sheet --only X,V  # contact sheets for some clips (v4/_out/sheets/<Slug>/)
python3 uniq.py --kit <Slug>                    # no pair under 22 degrees
```

## Traps found while upgrading Musashi

- **The floor check samples 60 moments per clip.** Stage clips are sampled on their own, so a bad in-between that
  the full clip's sampling missed can show up in `_S2`. Fix the pose; don't hope.
  - The usual cause is **swapping the lead leg in under 0.15 s**: `lunge("L")` then `lunge("R")` on 0.1 s beats.
    Keep one lead leg through a fast flurry, and turn the torso and arms instead.
- **Removing the baked freeze shifts every later beat earlier.** A pose that used to have 0.15 s to settle may now
  arrive straight into the next swing. Re-check the slerp and floor errors after converting.
- **Big arm sweeps across the body** (right side to far left in one 0.14 s beat) flip the shoulder: add an
  in-between beat with the arm straight forward.
- **Ending on a hand-at-the-hip "sheathed" pose** can flip the wrist on the way back to rest. Add a last tail beat
  with the hand lowered.

## Done means

- `check_kit.py <Slug>` prints `OK: no hard errors`. That covers the lock limits, the plan file and the sound ids.
- `uniq.py --kit <Slug>` shows no pair under 22.
- You looked at the contact sheets of every new or changed clip (stages, recasts, extras, variants), and they read
  as the design says.
- You changed only `kits/<Slug>.py` and `plans/<Slug>.json`. If the library blocks you, describe the problem in
  your report instead of editing it.
- Family-friendly (Roblox), original, no gore.
