# Code-session brief: Roster Expansion v0.4

For the game-code Claude session. As you asked, this is specs, art and numbers only, with no code patches:
your module names are yours. The owner asked for **32 new bodies, 16 new traits and 12 mutations**. The design
and every number are in `Roster_Spec.md`; the same numbers are in `1_Data/RosterV04Data.lua` (a ModuleScript)
and `1_Data/roster_v04.json`. This file says what the game has to do with them.

Everything follows GAME_STATE.md as you sent it: the 12 live tiers, the live bodies' numbers, the live names
(Dex, garden, Biomass). Tier 12 is always shown as `?@$73.gndkx!`.

## 1. What you get

| Path | What it is |
|---|---|
| `1_Data/RosterV04Data.lua` | all numbers as one ModuleScript: tiers, the 64 bodies, body-mutation pools, the 16 traits, 10 combos, 12 mutations with their Roblox effects, mutation rules, weathers, Haunted Hour |
| `1_Data/roster_v04.json` | the same as JSON |
| `2_Icons/Bodies/Body_<Name>.png` | 64 body pictures, 512 px, transparent (the 32 old ones re-rendered, same look) |
| `2_Icons/Traits/Trait_<Id>.png` | the 16 new trait pictures |
| `2_Icons/Mutations/Mutation_<Id>.png` | the 12 mutation pictures |
| `3_Sheets/` | roster, tier, trait and mutation sheets, for the owner and for checking |
| `Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx` | **all 64 rigged kits** (the 32 old ones changed too, see section 3) |
| `Walk_Animations/3_Animations/` | `MutantWalks.rbxmx` (64 KeyframeSequences), `MutantWalkData.lua` and `walk_data.json` (64 entries) |
| `Walk_Animations/4_Tools/` | `RigSetup.lua` and `ImportFixup.lua`, unchanged |
| `fbx/MutantTraits/`, `fbx/MutantMutations/` | stand-alone trait and mutation models, fitted to a reference body (for the Dex or a shop preview) |

## 2. Bodies

1. **Add the 32 new bodies** to the body table with the power, base income, price, how-to-get and colour from
   `RosterV04Data.bodies` (entries with `new = true`). Their rarity follows power, as for every body.
2. **Shop.** 16 new bodies are sold. Commons to Epics restock like the live bodies of their tier. From
   Legendary up they join the restock odds: Basilisk 25% and Minotaur 20% (between Yeti and Griffin),
   Cerberus 3% and Thunderbird 2% (after Phoenix). The shop grows from 20 to 36 bodies; whether the window
   shows all of them or a rolling 20 is the owner's call (`Roster_Spec.md` section 6).
3. **Eggs.** The Lv. 25 Mythic egg can also hold Cerberus, Thunderbird or Wyvern; the Lv. 30 Chromatic egg can
   also hold Prismstag, Shardback or Glasswing.
4. **Body mutation.** Same rule as now (a body of the next tier, richer bodies rarer). Use
   `RosterV04Data.body_mutation_pools`, or your own curve on the same lists. Two changes: **Chromatic now leads
   to Divine** (Qilin, Haloray, Sunscarab) instead of skipping to Celestial, and **Eternal leads to Glitch or
   Null**. Angel, Demon and Axolotl stay out of the pools.
5. **Null**, the second tier-12 body: also 1 in 400,000 on any splice, rolled like Glitch's 1 in 250,000. Its
   news, glitch screen and reveal are the same as Glitch's, with its own name.
6. **Dex** gets 64 entries, in power order (the order of `RosterV04Data.bodies`).

## 3. Kits

Re-import **all 64** rigged kits from `Walk_Animations/2_Rigged_Kits` and run `RigSetup.lua` on them, exactly
as for the walk update. The 32 old kits changed too: they gained the new trait and mutation parts, and lost
two auras. The bones and joint names of the old 32 did not change, so their walk animations stay the same.

What is new in a kit:

| Part name | What it is | What the game does |
|---|---|---|
| `Trait_<Id>` for the 16 new traits | Antennae, Tusks, Bolts, Goggles, Shell, TeslaCoil, GooTank, MothWings, Antlers, Scythes, Visor, Armor, Storm, Jetpack, BlackHole, RuneRing | same as the old traits: keep the ones the DNA has, drop the rest |
| `Mutation_<Id>` for the 12 mutations | Frozen, Overgrown, Fossilized, Shocked, Moonlit, Molten, Crystallized, Ghostly, Cursed, Radiant, Galactic, Corrupted | keep the ones the mutant has (up to 3), drop the rest |
| `BodySlot_shoulders` | the Minotaur's stone shoulder plate, the only body feature in one of the 4 new slots | hide it when Scythes take the slot, like the old `BodySlot_` parts |

- **Auras in kits are Gold, Diamond, Rainbow, Shadow and Cosmic.** The old `Aura_Toxic` and `Aura_Void` parts are
  gone, because the live game has neither aura.
- **New bodies, old slots.** The new bodies' own features use the old `BodySlot_` names (the Minotaur's horns are
  `BodySlot_horns`, the Porcupine's quills `BodySlot_spine`, ...), so the existing hide rule covers them.
- **Slots.** Only the rarest trait in a slot shows. The slot of each new trait is in `RosterV04Data.traits`
  (`slot`). Face, jaw, neck and shoulders are new slots that sit next to the old ones, so a mutant can show
  Horns and Goggles at once.
- **Every part rides on a bone already**: new traits on the head, body or wing bones; each piece of a mutation
  on the bone of the body surface it sits on.

## 4. Traits

1. Add the 16 traits to the trait table: id, shown name, rarity, slot, bonus % (adds to income and power) and
   pet perk, from `RosterV04Data.traits`. Every perk is one you already have (luck, punch, health, XP,
   Biomass, double jump).
2. **Draw odds:** give each new trait the same weight as the live traits of its rarity, so the chance of rolling
   a trait *of each rarity* does not change.
3. Add the **10 new secret combos** from `RosterV04Data.combos` (name, two traits, extra bonus %).
4. Icons: `2_Icons/Traits/Trait_<Id>.png`, in the trait's rarity colour like the old ones.

## 5. Mutations (a new system)

A mutation is a lasting mark that a mutant picks up in the garden from weather or an event. It shows as its
`Mutation_<Id>` part and multiplies **income only**.

1. **Save data.** A list of up to 3 mutation ids per mutant.
2. **The 4 event marks become mutations.** Irradiated ×1.5, Drenched ×1.3, Blooming ×1.4 and Starlit ×2 keep
   their numbers and sources and join the same list and the same limit of 3. They have no model part.
   Migration: a mutant with more than 3 marks keeps its 3 strongest.
3. **Income:** multiplier = 1 + the sum of (mult − 1) over the mutant's mutations, applied where the event marks
   multiply income today (it replaces their product). Power and the shown rarity do not change.
4. **A fourth mutation** replaces the weakest one, and only if it is stronger.
5. **Sources and odds** are in `RosterV04Data.mutations[].how`. Each rolls only for mutants in the garden
   (Crystallized, Galactic and Cursed: the pets that broke or fought) and only while the owner is in the server.
6. **New weathers**: one roll per in-game day (20 minutes) for the server: Clear 40%, Snowfall 20%, Sandstorm
   18%, Thunderstorm 20%, Solar Eclipse 2%. Each lasts 3 minutes (the eclipse 2). Show it as a tint and a few
   particles, never a flash. A banner states the exact odds, for example "Snowfall: each mutant in your garden
   has a 2% chance per minute to freeze."
7. **Haunted Hour**: a new lab event every 2 hours for 3 minutes (the lab lights dim green, wisps drift
   through the gardens).
8. **Thunderstorm lightning** hits one random mutant in each garden every 90 seconds: a short bolt and a spark
   at the mutant, never at players, never a full-screen flash.
9. **Splicing:** the child keeps the best mutation of either parent with a 25% chance; the rest are lost.
10. **Effects:** each mutation has particle and light settings in `RosterV04Data.mutations[].fx` (texture idea,
    colours, rate, lifetime, size, speed, acceleration, where to attach). They are kept light (fewer than about 8
    particles alive per mutant, lights without shadows, lights only for mutants near the camera). **Reduced
    Motion:** keep the part, turn the particles off and hold every light steady. No light changes brightness
    more than 3 times a second.
11. **UI:** mutation cards and the Dex list mutations under the traits, each in its own colour with its
    multiplier; icons are in `2_Icons/Mutations/`.

## 6. Walks

`MutantWalks.rbxmx` holds 64 KeyframeSequences, `Walk_<Body>`. The owner publishes the **32 new ones**
(the bodies with `new = true`) and pastes the ids into `MutantWalkData.lua`; the 32 old ones are unchanged and keep their ids.
Everything else works as in the walk update (`Walk_Animations/CODE_SESSION_BRIEF.md`): natural speed, cycle,
the `stepping` flag, the Reduced Motion rule.

New in the walk data: floating and swimming bodies with tentacles (Jellyfish, Null) sway them, and the
six-legged Basilisk steps with all three pairs.

## 7. Order of work

1. Bodies, shop, eggs, Dex (section 2), with the 64 icons.
2. The 64 rigged kits and the new part rules (section 3).
3. Traits and combos (section 4).
4. Mutations with the event marks folded in, then the weathers and Haunted Hour (section 5).
5. Body-mutation pools, Null (section 2.4, 2.5).
6. The 32 new walk animations (section 6).

## 8. Checklist

- [ ] All 64 bodies are in the Dex in power order, with the right tier colour; Null and Glitch show as `?@$73.gndkx!`.
- [ ] A Basilisk turns up in the shop about one restock in four; a Thunderbird about one in fifty.
- [ ] A Chromatic splice with a body mutation gives a Qilin, Haloray or Sunscarab.
- [ ] A Wolf with Goggles and Horns shows both. A Minotaur with Antlers hides its own horns (`BodySlot_horns`).
- [ ] No kit has an `Aura_Toxic` or `Aura_Void` part.
- [ ] A mutant with Frozen and Shocked earns ×2.3 income and its power does not change.
- [ ] An old mutant with all 4 event marks keeps its 3 strongest after migration.
- [ ] During a Snowfall the banner shows the exact odds; nothing flashes the screen.
- [ ] With Reduced Motion on, the mutation parts show, no particles play and lights do not flicker.
- [ ] A Jellyfish walks (floats) with its tentacles swaying; a Basilisk walks without sliding feet.
