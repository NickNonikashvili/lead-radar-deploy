# Ability upgrade plan: prototype on Musashi, Tesla and The Big Bad Wolf

Status: **built, and applied to all 57 kits (v5).** The decisions in section 6 were taken with the defaults listed there. The per-kit designs are in `Animations/Spec/Ability_Upgrades.md`; how it was rolled out is section 7.

## 1. What this plan does

Four upgrades, tried on three kits before touching the other 54:

| # | Upgrade | In one line |
|---|---|---|
| A | **Staged moves** | Every move gets a short part you commit to, optional follow-up presses, and an ending any input can cut. |
| B | **Signature rules you can see** | Each kit's special rule shows on the body, on the HUD, on the targets and in the sound. |
| C | **Setup and payoff pairs** | One move marks a target or leaves something behind; another cashes it in with a bigger hit. |
| D | **Hitstop and sound** | Real freeze-frames on contact (both fighters), and a sound for every beat. |

**Prototype kits:**
- **Musashi** (Historical): a weapon duelist with a stance dial.
- **Tesla** (Historical): a caster who marks targets and places zones and towers.
- **The Big Bad Wolf** (Fable): a brawler who grabs, breaks shields and cover, and transforms.

Between them they cover melee, ranged, grab and transformation, and they share no mechanic. The Wolf is the Fable pick because it tests the most new pieces: grabs, victim reactions, a disguise, things that break, and a big form with its own moves.

## 2. What we found in the current pack

The **ability design** (`data/constellations_v3.json`) is already deep. Every kit has:
- a signature rule, e.g. Musashi's Five Rings dial, Tesla's +/- circuits, the Wolf's Huff, Puff, Blow It Down;
- a passive;
- a hold version of each move;
- written counters;
- a combo.

The **v4 animations and effects** don't play that design yet:

1. **One clip where the design asks for several.** Musashi's C is written as five different techniques, one per ring. The v4 clip plays all five in a row: brush circle, whirl, airborne whirl, crater cut.
2. **Taps slower than the design's own timings.**
   - The Wolf's Z is a "short gust", but it lands at 1.57 s.
   - His X promises a 0.6 s soot-ring warning, but he lands 1.2 s after leaving the ground.
   - Musashi's X is a combo starter, but he is still spinning in the air when the launched target recovers.
3. **Signature state isn't visible.** Nothing on Musashi shows the lit ring or that a move has Ripened. Nothing on Tesla shows his polarity, and the marked targets carry nothing over their heads. Nothing on the Wolf shows how much Huff he has banked.
4. **Hitstop is built into the attacker's animation.** It freezes even on a miss, and the target never freezes.
5. **No sound plan at all.**
6. **Missing clips:**
   - M1 hold attacks: Musashi's quick-draw lunge, Tesla's polarity snap.
   - Passives: Musashi's cross-block catch, the Wolf's grandmother disguise.
   - The Great Wolf's own M1 and movement for its 16 s form.
   - Outcome clips, e.g. the Wolf landing in his own pot when he is hit during the drop.

So most of this plan is about making the clips, effects, sound and combat code **play the design that already exists**. A few new mechanics are added where staging creates a natural choice; they are marked **(new)**.

## 3. The system rules (same for every kit)

### A. Staged moves

Each tap move is built from three parts:

| Part | What it is | Can you act? |
|---|---|---|
| **Stage 1** | The move as the design describes it: its warning and its main effect. | No: committed. Armour or i-frames only where already marked. |
| **Recast stages** (0-2) | Press the same key again inside the window for the next stage. | Between stages you can block or dodge out instead. |
| **Tail** | The flourish from the v4 choreography (chiburi, dusting off, wiping the muzzle). | Yes: any input cuts it. It only plays if you do nothing. |

So the long, strong moves from v4 stay, but the player chooses to commit to them.

Rules:
- **Stage 1 lock:**
  - **Z and X:** at most **1.3 s**.
  - **C and V:** at most **1.5 s**.
  - **F:** keeps its cinematic, but under armour or untargetable.
  - **Awakening:** the lock ends at the model swap; the rest is tail.
- **Recast window:** **0.6-0.8 s** by default.
  - The key's hotbar button pulses gold and a soft tick plays; on mobile the same button pulses.
  - A press up to 0.15 s early is buffered.
- **Hit-confirm stages:** some recasts only open if stage 1 connected; they are marked "on hit".
- **Cooldown:** starts when the chain ends (last stage used, or the window running out). Stopping after stage 1 refunds **20%** of the cooldown, so stopping early is a real choice.
- **Holds don't change.** The hold versions keep their `_Charge` / `_Release` clips; stages apply to taps.
- **Server authority:** the server opens and closes each window, and the client only asks for the next stage.

New markers in the clips: `StageEnd`, `RecastOpen`, `RecastClose`, `TailStart`. Stage clips are named `<Kit>_<Key>_S1`, `_S2`, `_S3`, and the ending is `_Tail`. Each stage starts from the previous stage's last pose, so they chain without blending pops.

### B. Signature rules you can see

Every piece of kit state gets four things. If a player can't see it, it doesn't exist.

1. **HUD:** a small meter next to the health bar (the dial, the polarity, the three houses).
2. **Body tell:** visible to enemies from any angle, e.g. a glowing blade edge, glowing gloves, puffs at the muzzle.
3. **Marks on targets:** an icon over the head with a shrinking timer ring, visible to everyone (counterplay).
4. **Sound:** a short, distinct sound when the state changes.

### C. Setup and payoff

- A **setup** leaves a mark on a target, or an object in the arena, for a fixed time.
- A **payoff** is any hit that cashes it in. It gets three things:
  - the **Payoff** hitstop tier;
  - a **payoff sound sting**, unique per kit;
  - a bigger effect.

  That way players feel it and learn it.
- Every kit has at least three pairs, listed in its section below.

### D. Hitstop

Hitstop only happens **on contact**, and freezes the attacker and the target for the same time. Neither side gains time from it.

| Tier | Freeze | Used for |
|---|---|---|
| Light | 0.04 s | M1 hits, ticks |
| Medium | 0.07 s | most tap hits |
| Heavy | 0.10 s | launches, pins, grabs, big single blows |
| Payoff | +0.04 s on top | any hit that cashes in a setup |
| Ultimate | 0.16 s | F and Awakening finishers; plus 0.3 s of 40% slow-motion on the caster's camera only |

How it works:
- **Multi-hit moves:** each target freezes once per hit. The attacker freezes at most once per 0.15 s, so a 4-hit dash doesn't stall.
- **In Roblox:**
  - `AnimationTrack:AdjustSpeed(0)` on both fighters;
  - store and zero the target's velocity, then restore it;
  - `TimeScale = 0` on that move's particle emitters;
  - a camera shake scaled by tier.
- **In the clips:** the built-in freeze comes out of the clip compiler. In its place, each hit beat gets a `Hitstop_<Tier>` marker.

### E. Sound

- **Sound cues:** they ride the markers the effects already use (`VFX_tap_n`, `VFX_F_n`, `HitStart`, `Impact`, and so on). The cue sheet `Animations/Spec/Powers_SFX.json` has the same shape as `Powers_VFX.json`. The player module `PowerSFX` sits beside `PowerVFX`.
- **Sound groups:**

  | Group | What it is | How it plays |
  |---|---|---|
  | Warning | The move's warning sound | 3D and loud enough for enemies to react (40-60 studs) |
  | Swing | Whoosh, launch, movement | 3D |
  | Impact | By hitstop tier | 3D |
  | Payoff sting | Cashing in a setup | Unique per kit |
  | State | Ring step, polarity flip, Huff banked | Short sound on change |
  | Loops | Zones, towers, holds | Loops while active |
  | Voice | Lines on F and Awakening | Optional, see section 6 |

- **Budget:** about **25-30 sounds per kit**, plus a **shared library** of about 30: generic whooshes, impacts by tier, body falls, wall-splat, launch, landing, UI ticks.
- **Mixing:** ultimates turn other combat sound down by 30% for 1 s.

## 4. The three kits

### 4.1 Musashi: the Five Rings

**Identity:** a patient duelist turning a five-ring dial. Every swing sets up the next, and waiting makes it worse for them.

**Signature rule (already designed):** each move takes the lit ring's bonus and turns the dial: Earth > Water > Fire > Wind > Void. Not casting for 2.5 s Ripens the lit ring, doubling its bonus.

What's added so you can see it:
- **Ring colour on everything:**
  - Each ring has its own colour: Earth ochre, Water blue, Fire orange, Wind pale jade, Void black with a white edge.
  - All his slashes and trails take the lit ring's colour.
  - His katana edge glows in that colour, so enemies can read his next ring.
  - Effects-side, this is a palette override in `PowerVFX` (a `ring` colour slot).
- **Ripening:** after 2.5 s he slides the katana half into its sheath (an upper-body overlay, new), the ring's glyph paints itself on the ground under him, and a single temple-bell note plays, audible to enemies.
- **Dial steps:** a wooden clack per step; C's two-ring jump is two clacks.
- **Passive Cross-Block (new clips):** a crossed-blades block pose, and a catch where the attacker's weapon locks in the cross. The attacker gets a "caught" stagger reaction.

**Moves:**

| Key | Stage 1 (committed) | Recast (optional) | Tail (cancellable) | Hitstop |
|---|---|---|---|---|
| Z Red Leaves Cut | Iai crouch, then the two crossing cuts that disarm (hits 0.81, 1.18). Ends 1.3 s. | none | Red leaves fall, resheathe (1.3-2.5 s) | Medium ×2 |
| X Spark from the Flint | 0.25 s crouch, 18-stud lunge, rising launch (hits 0.55, 0.92). Ends 1.0 s. | **On hit (new):** *Chasing Spark*: leap after the launched target, an airborne spin cut that keeps them up (reuses the v4 chasing spin). Window 0.6 s. On Wind the chase reaches 27 studs. | Landing low | Medium, launch Heavy; chase Medium |
| C Mountain-Sea Change | The brush-circle glyph (0-0.86 s, the warning that shows the ring), then the lit ring's own technique (5 separate clips, below). Ends 1.5-2.1 s. | none: the ring is the decision | Cross-guard | Earth Heavy · Water Medium ×3 · Fire Light ×5 · Wind Heavy · Void Payoff (all at once, 0.6 s late) |
| V The Hanging Pine of Ichijoji | Blades into the earth, the pine bursts up, branches sweep enemies into a line. Ends 1.15 s. | *String of Fish*: blur down the line, 4 cuts and a launch with i-frames (reuses v4 1.21-2.27 s). Window 0.8 s. **(new)** If he doesn't recast, the pine stays 3 s as cover that blocks projectiles. | Chiburi (shaking the blade clean) | Light ×4, launch Heavy |
| F The Oar at Ganryujima | Bow and kneel into the boat (0-1.05 s). Then the boat is **steered with the move stick** for its base 2.5 s; the hold still adds up to 3 s more. Rise and one blow at 4.31 s. | none | Standing up from the blow | Ultimate (one blow carrying five rings) |
| Awaken Reigando | Seiza, brushstrokes, rings light, model swap at 5.29 s (super armour). | none | Floating, drawing both blades, landing (5.29-8.2 s) | none |

**C's five ring clips** (they replace the single all-in-one clip):
- **Earth:** the dropped crater cut (reuses v4).
- **Water (new):** three flowing cuts along a 20-stud dash.
- **Fire:** the ground whirl extended to five cuts (reuses v4).
- **Wind:** the airborne whirl into a 40-stud cyclone slash (reuses v4).
- **Void (new):** a slow sheathe, a click, silence; the cut lands 0.6 s later.

**M1:** keep the five-hit string. Add the missing **M1 hold: quick-draw lunge** (12 studs) clip.

**Setup and payoff:**
1. **Wait 2.5 s (Ripen), then any move:** the ring's bonus doubles, the ring colour flares twice as bright, Payoff hitstop, bell plus brush-crack sting.
2. **X launch, then the X recast (Chasing Spark):** a hit-confirmed juggle.
3. **V lines them up, then the V recast, or Z on the line:** disarm the whole row.
4. **Z disarm, then his M1 string:** for 1.5 s they can't M1 back, so his string wins every trade.
5. **Perfect cross-block, then a free dial step, then C:** C fires on the ring he chose.
6. **Earth guard break, then anything:** the target is Exposed.

**Sound palette:**
- **His movement:** brush-stroke swish (every ink slash), katana draw "shing", a click of the sword's guard as he crouches into iai.
- **The dial:** wooden clack (dial steps, also the oar), temple bell (Ripen, Z hold).
- **Ring textures:** water drip (Water), crackle (Fire), gust (Wind), silence then a high "ting" (Void).
- **Warnings:**
  - iai crouch: sharp breath plus that click, audible at 40 studs;
  - pine roots: wood creak;
  - boat: oar splash every stroke.

**Animation work:** about **20 clips**:
- re-cut: Z, X, V, F, Awaken;
- new: X chase, 2 new C rings (plus 3 trimmed from v4), C opening, Ripen overlay and loop, cross-block and catch, M1 hold, F steering loop.

### 4.2 Tesla: Alternating Current

**Identity:** paint the field in plus and minus, then close the circuit.

**Signature rule (already designed):**
- His hits charge targets + or − for 6 s, and his polarity flips after every move.
- Hitting an opposite charge completes a circuit: +30% damage, and lightning chains to every charged enemy within 20 studs.
- Hitting the same charge repels the target 14 studs.

What's added so you can see it:
- **Polarity on his hands:** gloves glow cyan (+) or violet (−), visible from any angle. Each flip comes with a relay click and a glove colour swap. The hand-flip (M1 hold) gets a **0.3 s snap clip (new)**.
- **Marks on targets:** a + or − glyph over the head with a 6 s timer ring, in his glove colours, visible to everyone (counterplay: spread out).
- **Circuit (the payoff):**
  - arcs jump between every charged target;
  - Payoff hitstop on each target;
  - a heavy "CLACK-ZZT" like a switch slamming shut.
- **Repel:** a magnetic "thoom", plus a wall-splat crunch if they hit a wall.
- **Passive pass-through:** enemy M1s pass through him as sparks with a "bzzt", and the attacker gets his opposite mark (effects and sound only, no clip).

**Moves:**

| Key | Stage 1 (committed) | Recast (optional) | Tail (cancellable) | Hitstop |
|---|---|---|---|---|
| Z War of the Currents | Finger to the sky, whip down, bolt at 0.8 s. Ends 1.0 s. | **On hit (new):** *Alternate*: the violet flick (v4 beat at 1.27 s) throws a small bolt (tier 1) of his new, flipped polarity, so it completes a circuit on whatever stage 1 just charged. Window 0.6 s. | Tugs his lapels | Medium; circuit Payoff |
| X Earthquake Machine | Lift and slam the oscillator, first pulse at 0.67 s. Ends 0.85 s. **He's free after**: the machine fires pulses 2 and 3 by itself, 0.4 s apart. | **(new)** *Ride the Pulse*: recast before the 3rd pulse to hop onto the machine and get launched with everyone it throws, for air M1s (reuses v4 "springs off the third pulse"). | Covers his ears | Medium per pulse, launch Heavy |
| C Rotating Magnetic Field | Draw the circle with a fingertip; the field appears at 0.7 s. Ends 0.75 s. **He's free while it spins 3 s.** | **(new)** *Yank*: recast any time while it spins: roll the arms and yank (v4 beats) to fire the final strike now, at the moment + and − are paired. Otherwise it fires at 3 s. | none | Final strike Medium; arcs Payoff |
| V World Wireless System | Palm on the earth, lift the tower (up at 1.4 s). **He's free while it stands 3 s** (pulses every 0.5 s). | **(new)** *Conduct*: recast to conduct for up to 1.5 s, standing still; pulses come every **0.25 s** while he conducts. | Folds his arms | Light per pulse (pulses are frequent) |
| F Teleforce | Rise on a column of current and cup the charge (0-2.77 s, super armour). The beam lasts 2 s and is **aimed by the player**. | **(new)** *Rip it apart*: recast F during the beam to end it early with the final flip's knockback. | Dusts off | No hitstop on ticks; final rip Ultimate |
| Awaken The White Pigeon's Light | The pigeon lifted into the light; model swap at 2.92 s. | none | Floats, turns, lands, touches the pigeon (2.92-7.2 s) | none |

**M1:** keep. Add the missing **M1 hold: polarity snap** clip.

**Setup and payoff:**
1. **Opposite charge, then a hit:** circuit and chain. This is the core loop: M1×3 (+), flip, Z (−).
2. **Same charge, then repel into a wall:** wall-splat (0.5 s stun), then a follow-up.
3. **C sorts + to the centre and − to the edge, then the Yank:** fire it when pairs touch.
4. **V's live plate:** every pulse completes circuits on anyone standing on it. C pulls the + targets onto the plate; X's launch makes them skip a pulse (that's the counter, so it's a trade).
5. **Being hit (passive) charges the attacker, then his next hit:** a circuit on them. He's rewarded for being hit.

**Sound palette:**
- **Signature sounds:**
  - a soft mains hum on the gloves (60 Hz);
  - relay click on each flip;
  - arc crackle on each bolt;
  - "CLACK-ZZT" on a circuit.
- **Warnings:**
  - a transformer whine rising over Teleforce's 1.5 s charge, heard far away;
  - the oscillator's thrum rising in pitch before its 3rd pulse;
  - the tower gives a high tick **0.1 s before each pulse** (the cue to jump).
- **Loops:** the magnetic field's "whum-whum", the tower buzz.
- **Awakening:** a pigeon coo into a bright chime.

**Animation work:** about **14 clips**:
- re-cut: Z, X, C, V, F, Awaken;
- new: Z flick, X ride, C yank, V conduct loop, F aim loop, polarity snap overlay, M1 hold.

### 4.3 The Big Bad Wolf: Huff, Puff, Blow It Down

**Identity:** nothing they hide behind survives your breath. Blow away the shield, then the guard, then the wall, and eat whoever is left.

**Signature rule (already designed):**
- He banks up to 3 Huff: Z hold inhales them, and every 3rd M1 hit banks one.
- Blow moves spend Huff on "houses":
  - **Straw** strips shields;
  - **Sticks** also breaks guard;
  - **Bricks** also flattens cover, constructs and summons.

What's added so you can see it:
- **Banked Huff on his body:** 1-3 small frosty clouds circle his muzzle. At 3 his chest stays swollen (an upper-body overlay, new).
- **HUD:** three house icons (straw, sticks, bricks) that light as he banks.
- **Banking sound:** a short sniff-inhale each time Huff is banked, audible to enemies.
- **Each Blow shows which house it spent:**
  - Straw: wisps fly out with a rustle;
  - Sticks: twigs fly out with a crack;
  - Bricks: bricks fly out with a crumble.
- **Passive disguise (new clips):** after 6 s calm he becomes the grandmother: nightcap and shawl, a hunched idle and a shuffling walk, no name tag. While disguised he hums sweetly, audible only within 20 studs, which is the fair tell. The nightcap rip at the start of V doubles as the reveal.

**Moves:**

| Key | Stage 1 (committed) | Recast (optional) | Tail (cancellable) | Hitstop |
|---|---|---|---|---|
| Z I'll Huff | **Re-timed:** a 0.35 s chest swell, then one roaring blow. Ends about 0.75 s (v4 was 1.57 s to the hit). The sniff and the big swell move into the hold (the inhale), where they fit. | none | Wipes his muzzle | Medium; +Payoff when 3 Huff are spent |
| X Down the Chimney | Crouch, spring up out of sight at 0.7 s; the soot ring marks the target; the drop lands **0.6 s later (1.3 s)**. 0.8 s pin. | none (X then V is the payoff) | Quick crouch recover | Heavy (pin) |
| C Little Pig, Let Me Come In | Knock-knock and "little pig, little pig" (the warning), then puff 1. Ends about 1.25 s. | **(new)** each recast spends 1 Huff for the next, bigger puff, up to the Huff banked: Straw (strip shields), Sticks (guard break), Bricks (flatten cover, knockdown). Windows 0.5 s. The v4 clip already has these three puffs: sumo, deeper, lunging hurricane. | Dusts off | 0.05 / 0.07 / 0.10, rising |
| V All the Better to Eat You With | Cap rip, 0.6 s growl (the design's warning), 25-stud lunge, grab. Ends about 1.0 s. The "sweet grandmother" opening now only plays from the disguise. | **(new)** *Spit*: during the 1.2 s swallow, recast and aim to choose where they're spat (30 studs): into a wall for a wall-splat, or into C's lane. Otherwise he spits straight ahead. | Belly pat, wipe | Grab Heavy; spit Medium |
| F Then I'll Blow Your House In | Howl (1.2 s warning) and leap into the Great Wolf (model swap 2.22 s, super armour). | **(new)** the three breaths become **three aimed recasts within 4 s**: Straw, Sticks, Bricks. Any not used fire straight ahead. | Prowl | 0.08 / 0.10 / Ultimate |
| Awaken The Wolf Who Blew Down Brick | Asleep, sniff, palms on the brick wall, the inhale; model swap at 4.79 s. | none | V-armed howl, prowl (4.79-8.27 s) | none |

**Outcome clip:** if he's hit while dropping during X, he lands in his own boiling pot: a **scalded hop, stunned 0.6 s** (that part of the v4 X clip moves here).

**Great Wolf form (16 s), new clips:**
- **M1:** three 15-stud claw sweeps.
- **Movement:** idle, run, jump and land, all at the big scale.

**Setup and payoff:**
1. **Bank Huff** (M1 3rd hit, Z inhale, the disguise), **then a Blow:** the house tier shows and sounds, and 3 Huff gets the Payoff hitstop.
2. **Straw strips the shield, or Bricks flattens the cover, then X drops on them:** nothing left to hide behind.
3. **X's 0.8 s pin, then V:** the pin guarantees the grab (the designed combo).
4. **6 s disguise, then a Blow:** his first Blow counts as 3 Huff. Or the V hold ambush: a reveal sting, then the bite.
5. **V spit (aimed), then a wall or C's lane:** wall-splat, or straight into the hurricane.

**Sound palette:**
- **Breath and banking:** sniff, deep wheezing inhale, gale roar.
- **Houses:** straw rustle, stick crack, brick crumble.
- **C:** wooden door knock-knock, then a muffled "little pig, little pig".
- **Disguise:** grandmother humming, which only nearby enemies can hear.
- **V:** growl (warning, loud and 3D), then the "what big teeth" line (already in the design's counter text), jaw snap, gulp, belly rumble, a cartoon "ptoo" spit.
- **F:** howl (warning, wide), Great Wolf footfalls.

**Animation work:** about **22 clips**:
- re-cut: Z, X, C, V, F, Awaken;
- new: X pot outcome, C puff 2 and 3 stages, V swallow loop and aimed spit, F aimed breath ×3, Great Wolf M1 ×3, Great Wolf idle/run/jump, grandmother idle and walk, swollen-chest overlay.

## 5. Building and testing the prototype

**Data:**
- **Stages:** each move's entry gets a `Stages` list in `Powers_Manifest.json`: clip, window, on-hit only, cooldown refund, tail.
- **Sound:** `Powers_SFX.json` (cue sheet).
- **Status marks:** `Powers_Status.json`: ring, polarity, Huff, Disarm, Pin, Swallowed, with icon, duration and sound.

**Clips:** about 56 for the three kits (above), written in the v4 kit files and compiled with:
- hitstop markers in place of the built-in freeze;
- the new stage markers;
- a stage splitter that cuts a v4 clip at a beat boundary, so most stages reuse beats that already exist.

**Effects:**
- Musashi's ring-colour override;
- Tesla's polarity marks and chain arcs;
- the Wolf's house debris;
- a shared target-mark widget.

**Game code** (Luau reference modules for the builder):
- `PowerCombat` stage machine: windows, buffering, cooldown refund, cancelling the tail;
- `PowerStatus`: marks, timers, the payoff check;
- `PowerHitstop`;
- `PowerSFX`;
- three HUD widgets: the ring dial, the polarity, the houses.

**Test place:**
- an arena with dummies that can block or dodge;
- walls for wall-splats;
- breakable cover for Bricks;
- water and metal for Tesla's passive.

**Previews:** re-render the three kits' reels showing the stage recasts and hitstop. With sound, if placeholder sounds exist (see section 6).

**When the prototype is good:**
- **Locks:** no Z or X stage 1 locks for more than 1.3 s; no C or V for more than 1.5 s.
- **Warnings:** every warning and counter time written in the design is true in the clip, e.g. the Wolf's 0.6 s soot ring, Tesla's 0.4 s pulses.
- **Five-second test:** a new player watching a fight can say Musashi's next ring, Tesla's polarity and the Wolf's Huff count.
- **Recast use:** in playtests, recasts are used on roughly 40-70% of casts.
  - Near 100% means the recast is free: give it a cost.
  - Near 0% means it isn't worth it: make it stronger.
- **Hitstop:** players prefer it on, in a blind on/off test.

**Then:** turn this into a per-kit template, and convert the other 54 kits in batches of about 10 with the same stage table, signature visuals, pairs and sound palette.

## 6. Decisions (taken)

Taken as follows for every kit; each can still be changed per kit later:

| # | Decision | Taken |
|---|---|---|
| 1 | Cooldown rule | The cooldown starts when the chain ends; stopping after stage 1 refunds 20%. |
| 2 | New mechanics | All **(new)** items approved, in the three prototype kits and in the other 54. |
| 3 | Voice lines | None recorded: kits show their lines as text cues. |
| 4 | Sounds | A sound cue sheet now (`Spec/Powers_SFX.json`: every sound with an id, group and description, on every clip's markers); the audio itself comes later. |

The questions as they were asked:

1. **Cooldown rule:** cooldown starts when the chain ends, and stopping after stage 1 refunds 20%. OK, or prefer the cooldown always starting at stage 1?
2. **New mechanics:** approve all the **(new)** items, or pick:
   - Musashi: X Chasing Spark, the pine staying as cover;
   - Tesla: Z Alternate, X Ride the Pulse, C Yank, V Conduct, F Rip it apart;
   - Wolf: C staged puffs, V aimed spit, F aimed breaths.
3. **Voice lines:** record them, use text-to-speech, or skip for now? This covers "Little pig, little pig" and "What big teeth".
4. **Sounds:**
   - pick from the Roblox Creator Store's free audio;
   - commission a sound designer;
   - or let me synthesize **placeholder sounds** for the prototype so the reels and the test place have audio right away, to be replaced later.

## 7. Rolled out to all 57 kits

The three prototypes became the template, and every other kit was converted with it. What the pack holds now:

| | Count |
|---|---|
| Power clips | **1,684** (v4 had 1,077) |
| Moves with a follow-up press | 172 of 285 (6 of them have two follow-ups) |
| ...that need the first part to hit | 62 |
| ...that stay available past the 1.5 s window, up to 30 s | 46 |
| Clips chosen by a kit state (Musashi's rings, ...) | 23 |
| Extra clips | 234: 6 hold-M1 attacks, 46 passive actions, 71 upper-body overlays, 51 moves of a transformed form, 44 special outcomes, 16 held loops |
| Moves whose hold version hits differently / travels differently | 205 / 47 |
| Abilities with a harmless moment (`damage = false`) | 85 |
| Sounds in the cue sheet / status marks | 1,391 / 508 |

**Stage 1 lock** (how long a press holds the player):

| Key | Average | Longest | Limit |
|---|---|---|---|
| Z | 1.08 s | 1.27 s | 1.3 s |
| X | 1.18 s | 3.32 s | 1.3 s |
| C | 1.24 s | 1.49 s | 1.5 s |
| V | 1.34 s | 1.49 s | 1.5 s |
| F | 3.69 s | 7.05 s | none (super armor or i-frames) |

The one move over its limit is the Smith of the Burning Mountain's X (3.3 s), on purpose: he falls from the sky and can't be hit until he lands.

**Checked on every kit:** feet and body stay above the floor, no joint flips, the locks above, every hit and movement marker exists, every sound is in the cue sheet, and no two clips in the pack move alike (the closest pair differs by 22.1 degrees on average per body part; the limit is 22).

**Not tested yet:**

- The Roblox modules (`PowerStages`, `PowerHitstop`, `PowerSFX`, `PowerStatus`, `PowerVFX`) have not been run in Roblox Studio. Test them on one kit first (Musashi), then the rest.
- The targets in section 5 that need players (recast use, the five-second test, hitstop on or off) still need a playtest.
- No audio exists yet: the cue sheet lists what to record or pick.

**Left for game code.** The data covers hits, travel and timing. These few things it can't express:

| Kit | What game code does |
|---|---|
| Cinderella | Z hold: the doves can catch projectiles; check for incoming ones while the clip plays. |
| Hansel and Gretel | X hold: the rope stays taut for 3 s after the clip; keep its trip zone alive from a timer. |
| Houdini | F: the clip swaps through three Trunks; with more on the field, repeat the swap strike once per extra Trunk. |
| Jack and the Beanstalk | V hold: he carries the harp for 5 s; keep its effect on him from a timer. |
| Rip Van Winkle | X hold: the scramble happens during the charge loop; move him 40 studs while the key is held. |
| Scheherazade | Z hold: the jar trap waits 6 s; the clip marks only its landing (harmless), so its trigger is a timer and a zone. |
| The Headless Horseman | C hold: start the move at the head's position, not the body's. |
| The Kitsune | C hold: turn off enemy lock-on during the 2 s walk; use the stronger burst with 6 or more wisps. |
| The Little Match Girl | X: the implosion comes 3 s after the shove (effect and sound are cued); deal that hit from a timer. |
| The Pied Piper | C hold: the ride covers 60 studs; add 15 studs for each note spent. |
| Tomoe Gozen | C hold: when the thrown enemy lands, use stage 2's knockdown circle; the hold's own strike only covers the lunge. |
