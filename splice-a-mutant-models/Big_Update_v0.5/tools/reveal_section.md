The obtain animation is rebuilt in **real 3D**. The full build spec, with timings, camera formulas, every effect and
its colour, and the Lua counter function, is `../Mutant_Reveal_v3/Mutant_Reveal_v3_Spec.md`. The videos in
`../Mutant_Reveal_v3/1_Preview_Videos/` are the reference: match their timing first and their look second.

**What it is.** A glowing 3D core blasts up a shaft and smashes through **one ring-gate per tier** (a Mythic
breaks 5 gates). A big **"1 in X" counter plate** climbs tier by tier as it goes: 1 → 10 → 100 → 1K → ...,
reaching each gate's number exactly as that gate breaks. The tier word flips over and the colours change at
every hit. After the last gate, the core arcs onto a summit platform. The counter rolls on to the species' X
and locks with a pop, then the core cracks and bursts, and the mutant drops out and lands. The **end card keeps
the v2 look** (counter at the top, rarity word, mutant, name + NEW!, chips, buttons, world-news chip).

**What is gone.** The ribbons (the title is now 3D letters that slam in), the 2D egg, the 2D tunnel, Power,
Rank and "TIER UP", and full-screen flashes. The card chips are now "1 in X", the variants (aura, size,
mutation) and the source (stand name or "Spliced"). There are no income or damage chips on the reveal; those
show in the Inventory.

**Slower, rank by rank.** The first gates come fast (about 0.6 s apart). Later gaps grow to 2.1 s, or 2.9 s
for tier 12, with a "strain" beat before each hard hit. Six timing levels; a tier uses its level's timing and
stops after its own number of gates.

| Level (preview video) | Used for | Length |
|---|---|---|
| `1_Pop_Uncommon` | Common, Uncommon | 5.8 s |
| `2_Shine_Epic` | Rare, Epic | 8.9 s |
| `3_Climb_Mythic` | Legendary, Mythic | 12.2 s |
| `4_Ascend_Celestial` | Chromatic, Divine, Celestial | 17.0 s |
| `5_Legend_Eternal` | Cosmic, Eternal | 20.5 s |
| `6_Glitch_Tier12` | `?@$73.gndkx!` | 24.2 s |

**How to build it.**
- Build the stage on the client, far from the map (for example at y = 4000), so each player sees only their own reveal.
- The camera is `Scriptable` and is set every frame. There are 7 shot types (launch, chase, orbit, top, fly-by,
  summit wide and summit hero), with shake from smooth noise.
- 3D props are in `../Mutant_Reveal_v3/3_Models/` (`Reveal_Core`, `Reveal_GateRing`, `Reveal_CounterPlate` and others).
- The counter is a `SurfaceGui` on `Reveal_CounterPlate`, placed in front of the camera every frame. Make the
  small tier word on it bigger if it reads too small on phones.
- The previews are low-resolution renders with no motion blur. In the game these are live parts and will look
  sharper.

**Rules kept.**
- Tap anywhere to skip, which jumps to the end card.
- Tier 12 is always scrambled as `?@$73.gndkx!`.
- No full-screen flashing.
- Exact "1 in X" on the card.
- A Reduced Motion version of about 2.5 s: no shaft, no flying and no shake. The camera cuts straight to the
  summit, the counter counts 1 → X in 0.8 s, and the core opens with a 0.3 s fade. See the spec.
- Common and Uncommon reveals stay short (under 6 s), so cheap hatches never get in the way. A setting "Skip
  reveals below: [tier]" is a good extra.
