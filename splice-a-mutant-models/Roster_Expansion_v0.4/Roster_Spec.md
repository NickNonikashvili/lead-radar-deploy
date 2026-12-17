# Grow a Mutant v0.4: 32 new bodies, 16 traits, 12 mutations

Everything here follows the live game as described in GAME_STATE.md (version 0.9.0): its 12 tiers, its numbers and its names. This is a spec with art and numbers, not code. The data is also in `1_Data/roster_v04.json` and `1_Data/RosterV04Data.lua`.

**At a glance**

- **64 bodies** (32 new). Every tier now has at least two bodies of its own, and **Divine finally has three** (Qilin, Haloray, Sunscarab), which answers open decision 2.
- **16 new traits** with 4 new trait slots (face, jaw, neck, shoulders), and 10 new secret combos.
- **12 mutations**: weather and event effects that land on a mutant in the garden, change how it looks and multiply its income, in the spirit of the 4 event marks you already have. Every kit carries all 12 as hidden parts.
- **64 new kits.** The 32 old kits are re-exported too, because they gained the new traits and the mutation parts.
- Rules that never change: tier 12 is always shown as `?@$73.gndkx!`, nothing flashes the full screen, every effect has a still version for Reduced Motion, and odds are shown exactly.

---

## 1. The 64 bodies

Income and price of a new body sit between the live bodies on either side of its power, on a log scale, so nothing jumps the economy. **New** bodies are in bold.

| Body | Tier | Power | Base income | Price | How to get it | Colour |
|---|---|---|---|---|---|---|
| Blob | Common | 1 | 1 | 80 | Shop, always in stock | `#3A9C66` |
| **Ant** (new) | Common | 1.2 | 1.2 | 120 | Shop | `#B8302C` |
| Beetle | Common | 1.5 | 1.5 | 180 | Shop | `#404F80` |
| **Gecko** (new) | Common | 1.8 | 1.75 | 260 | Shop | `#4E8A44` |
| Rat | Common | 2 | 2 | 320 | Shop | `#6F6B7D` |
| Slug | Common | 2.5 | 3 | 600 | Shop, also everyone's first pet | `#4D4088` |
| **Mole** (new) | Common | 2.8 | 3.5 | 800 | Shop | `#3C4351` |
| Scorpion | Uncommon | 4 | 6 | 1.9K | Shop | `#B26D40` |
| **Hornet** (new) | Uncommon | 5 | 9 | 3.6K | Shop | `#FFD23F` |
| Crab | Uncommon | 6 | 12 | 6.4K | Shop | `#B03F3F` |
| **Piranha** (new) | Uncommon | 8 | 20 | 12K | Shop | `#4A6683` |
| Spider | Uncommon | 10 | 27 | 19K | Shop | `#3C3A4B` |
| **Porcupine** (new) | Uncommon | 11 | 32 | 25K | Shop | `#9B6A43` |
| Frog | Rare | 15 | 60 | 60K | Shop | `#386FCD` |
| **Owl** (new) | Rare | 18 | 80 | 95K | Shop | `#B98439` |
| Mantis | Rare | 22 | 110 | 150K | Shop | `#569D3D` |
| **Cobra** (new) | Rare | 26 | 140 | 220K | Shop | `#2C7B5A` |
| Shark | Rare | 30 | 180 | 300K | Shop | `#4F6987` |
| **Raptor** (new) | Rare | 35 | 240 | 450K | Shop | `#2E7D78` |
| Bat | Rare | 40 | 300 | 600K | Shop | `#605482` |
| **Jellyfish** (new) | Epic | 50 | 480 | 1.1M | Shop | `#5A2B70` |
| Wolf | Epic | 60 | 700 | 1.75M | Shop | `#444B59` |
| **Panther** (new) | Epic | 75 | 900 | 2.2M | Shop | `#221D2E` |
| Angel | Epic | 90 | 1.1K | 2.4M | Shop, only in the Celestial Clash event | `#C8C4AA` |
| Demon | Epic | 90 | 1.1K | 2.4M | Shop, only in the Celestial Clash event | `#963C46` |
| Worm | Epic | 100 | 1.5K | 5M | Shop | `#D6AA6E` |
| **Mammoth** (new) | Epic | 120 | 2K | 6M | Shop | `#C49556` |
| Axolotl | Epic | 140 | 2.5K | 7.2M | VIP Lab owners only | `#CE4F80` |
| Yeti | Legendary | 180 | 7.5K | 37M | Shop, 28% of restocks | `#A0CDF0` |
| **Basilisk** (new) | Legendary | 200 | 14K | 75M | Shop, 25% of restocks | `#9A86DA` |
| Kraken | Legendary | 240 | 38K | 260M | Shop, 22% | `#6E488E` |
| **Minotaur** (new) | Legendary | 280 | 90K | 700M | Shop, 20% | `#9A5A3A` |
| Griffin | Legendary | 320 | 190K | 1.7B | Shop, 18% | `#B0864E` |
| Hydra | Legendary | 370 | 420K | not sold | Body mutation only | `#3E8167` |
| Kitsune | Legendary | 420 | 950K | 10.5B | Shop, 14% | `#BEC8E6` |
| **Manticore** (new) | Legendary | 460 | 1.6M | not sold | Body mutation only | `#B96A2C` |
| Dragon | Mythic | 550 | 4.8M | 67B | Shop, 10% | `#3C50AF` |
| Unicorn | Mythic | 700 | 13M | 240B | Shop, 6% | `#3F52B0` |
| Phoenix | Mythic | 900 | 30M | 600B | Shop, 4% | `#D05239` |
| **Cerberus** (new) | Mythic | 1,100 | 32M | 700B | Shop, 3% | `#17151C` |
| **Thunderbird** (new) | Mythic | 1,500 | 36M | 800B | Shop, 2% | `#2A44A8` |
| **Wyvern** (new) | Mythic | 2,000 | 40M | not sold | Body mutation only | `#3F7B54` |
| Reaper | Chromatic | 2,600 | 45M | not sold | Body mutation only | `#464A5A` |
| **Prismstag** (new) | Chromatic | 2,800 | 48M | not sold | Body mutation only; also in Chromatic eggs | `#F1F1F6` |
| **Shardback** (new) | Chromatic | 3,100 | 55M | not sold | Body mutation only; also in Chromatic eggs | `#464B55` |
| Golem | Chromatic | 3,400 | 60M | not sold | Body mutation only | `#3C3A46` |
| **Glasswing** (new) | Chromatic | 4,000 | 65M | not sold | Body mutation only; also in Chromatic eggs | `#17151C` |
| **Qilin** (new) | Divine | 5,500 | 70M | not sold | Body mutation only | `#D9A21E` |
| **Haloray** (new) | Divine | 7,500 | 80M | not sold | Body mutation only | `#F3F0E4` |
| **Sunscarab** (new) | Divine | 10,000 | 90M | not sold | Body mutation only | `#D9A21E` |
| **Orbweaver** (new) | Celestial | 13,000 | 95M | not sold | Body mutation only | `#1E2B6C` |
| Moonmoth | Celestial | 14,000 | 100M | not sold | Body mutation only | `#786EBE` |
| **Skyserpent** (new) | Celestial | 17,000 | 120M | not sold | Body mutation only | `#D8DBEF` |
| Starwhale | Celestial | 20,000 | 130M | not sold | Body mutation only | `#3C4B8C` |
| **Moonbear** (new) | Celestial | 26,000 | 160M | not sold | Body mutation only | `#1E2558` |
| Leviathan | Cosmic | 35,000 | 200M | not sold | Body mutation only | `#463C6E` |
| **Singularity** (new) | Cosmic | 42,000 | 240M | not sold | Body mutation only | `#2C1352` |
| Sentinel | Cosmic | 50,000 | 260M | not sold | Body mutation only | `#505468` |
| **Quasar** (new) | Cosmic | 62,000 | 300M | not sold | Body mutation only | `#2A3670` |
| Ouroboros | Eternal | 90,000 | 400M | not sold | Body mutation only | `#EBB43C` |
| **Chronowyrm** (new) | Eternal | 120,000 | 480M | not sold | Body mutation only | `#B8913F` |
| **Worldroot** (new) | Eternal | 160,000 | 600M | not sold | Body mutation only | `#7B5B41` |
| **Null** (new) | `?@$73.gndkx!` | 210,000 | 700M | not sold | Body mutation from an Eternal body, or 1 in 400,000 on any splice | `#101014` |
| Glitch | `?@$73.gndkx!` | 250,000 | 750M | not sold | Mutation from Ouroboros, or 1 in 250,000 on any splice | `#14161C` |

### 1.1 What each new body looks like

| Body | Walk | Look |
|---|---|---|
| Ant | insect6 | A soldier ant. Three armoured parts (a big wedge head, a narrow thorax, a round gaster), huge serrated mandibles, elbowed antennae, six thin hooked legs. A glowing orange acid sac shows through the gaster tip. |
| Gecko | sprawl | A sprawling gecko with a wide flat head, big lidless slit eyes, a ridge of small spikes down the back, sticky round toe pads and a thick curled tail. Glowing yellow spots along the flanks. |
| Mole | biped | A stocky star-nosed mole standing upright. Oversized shovel hands with long bone claws, a pink star of feelers around the nose, tiny glowing eyes under a bony skull plate, short legs. |
| Hornet | float | A giant hornet hovering off the ground. Black and yellow striped abdomen with a long stinger, an armoured thorax, big compound eyes, mandibles, four smoky glass wings, legs dangling. |
| Piranha | swim | A deep-bodied piranha swimming in the air. A huge underbite full of triangular teeth, a red belly, spiky fins and a forked tail, a glowing red eye. |
| Porcupine | quad | A low round porcupine whose back is a mass of long bone quills with dark tips, a few of them glowing pink. Long snout, small fierce eyes, clawed feet. |
| Owl | bird | A horned owl. Huge glowing orange eyes in a pale facial disc, sharp ear tufts, layered feathers, wings folded like a cloak, a hooked beak and heavy talons. |
| Cobra | rear | A rearing cobra. A wide hood with glowing eye markings on the back, coils resting on the ground, long fangs, banded belly scales. |
| Raptor | biped | A lean raptor in a hunting crouch. A long toothy snout, a crest of quill feathers, dark stripes, a big sickle claw on each foot, a long stiff tail. |
| Jellyfish | float | A floating jellyfish. A see-through glass bell with a glowing core inside, slit eyes on the rim, frilly oral arms and long trailing tentacles with neon tips. |
| Panther | quad | A sleek black panther prowling low. Glowing violet rosettes, sabre fangs, ear tufts, a long tail. |
| Mammoth | quad | A shaggy mammoth. A domed head, long curling bone tusks, a trunk, thick fur tufts, small ice crystals growing on the back. |
| Basilisk | sprawl | A six-legged lizard king. A bony gold crown crest, a spiky frill, armoured scales, a heavy tail and a glowing green stare. |
| Minotaur | biped | A hulking bull-headed brute on hooves. Huge curved horns, a brass nose ring, a shaggy chest, a stone belt carved with glowing maze runes. |
| Manticore | quad | A lion with bat wings and a big dark mane. A segmented scorpion tail arches over its back to a glowing green stinger. |
| Cerberus | quad | A three-headed hound. Spiked collars, lava glowing in the three open mouths and in cracks on the body. |
| Thunderbird | bird | A huge storm eagle. Lightning-bolt patterns on the wing feathers, a crest of jagged feathers, glowing yellow eyes, sparks around the wingtips. |
| Wyvern | flapwalk | A two-legged dragon whose wings are its arms. A long neck, a horned crest, a barbed tail, a glowing mint throat. |
| Prismstag | quad | A white stag with huge branching crystal antlers that split into rainbow colours, prism hooves and a glowing rune on the forehead. |
| Shardback | march | An armoured beast like an ankylosaur. Its back is a field of rainbow crystal spikes and its tail ends in a crystal club. |
| Glasswing | insect4 | A giant butterfly whose wings are stained glass in rainbow panes with dark lead lines. A slim dark body and curled antennae. |
| Qilin | quad | A regal hooved beast with golden dragon scales, a flowing white flame mane, two jade antlers and little clouds around its hooves. |
| Haloray | swim | A giant manta ray gliding with a gold halo above it, gold patterns along its wings and a long tail with a gold tip. |
| Sunscarab | insect6 | A giant golden scarab with blue wing cases edged in gold, holding a glowing sun disc up on its horn. |
| Orbweaver | arach8 | A spider whose body is a night sky with constellations. Thin silver needle legs and a ring of glowing web behind it. |
| Skyserpent | swim | A long cloud-white serpent dragon floating in S-curves. Long whiskers, cloud puffs along the spine, two small clawed arms. |
| Moonbear | ape | A big bear with a glowing crescent moon on its chest, starry fur tips and heavy claws. |
| Singularity | float | A floating creature built around a black-hole core: a glowing accretion ring, three clawed arms and a mask-like face with one eye. |
| Quasar | quad | A cosmic lynx of deep blue space with a spiral galaxy on its side and two beams of light shooting from its head. |
| Chronowyrm | quad | A clockwork dragon of time: gear plates, a clock face on its chest, an hourglass at the tip of its tail, steam vents. |
| Worldroot | march | An ancient walking tree giant. A mountain-like back with small trees and glowing mushrooms, roots for legs, a glowing heart in the trunk. |
| Null | float | A floating cube-shaped head with one huge eye, stepped pixel tendrils, and voxels drifting off it. Cyan and magenta, like the tier. |

Walk families are the ones in `Walk_Animations/Walk_Spec.md`. The models use only colours that are already on the shared palette texture (it is full), so no texture changes.

### 1.2 Shop

16 new bodies are sold in the Specimen Shop. Commons to Epics restock like the live ones of their tier. From Legendary up they join the restock odds:

| Body | Restock chance | Next to |
|---|---|---|
| Yeti | 28% (as now) | |
| **Basilisk** | 25% | between Yeti and Kraken |
| Kraken | 22% (as now) | |
| **Minotaur** | 20% | between Kraken and Griffin |
| Griffin, Kitsune, Dragon, Unicorn, Phoenix | 18%, 14%, 10%, 6%, 4% (as now) | |
| **Cerberus** | 3% | after Phoenix |
| **Thunderbird** | 2% | the rarest shop body |

The shop goes from 20 to 36 bodies. If the window gets too long, show the 20 that rolled in this restock and keep the rest for the next one (owner's call, see section 6).

**Eggs.** The Lv. 25 Mythic egg can also hold Cerberus, Thunderbird or Wyvern; the Lv. 30 Chromatic egg can also hold Prismstag, Shardback or Glasswing.

### 1.3 Body mutation

The rule stays: a body mutation gives a body of the next tier, and richer bodies are rarer inside the tier. What changes:

- **Chromatic now mutates into Divine** (Qilin, Haloray, Sunscarab) instead of skipping to Celestial, and Divine mutates into Celestial.
- **Eternal mutates into Glitch or Null.** Null is the second tier-12 body: 210,000 power, 700M income, 1 in 400,000 on any splice (Glitch stays 1 in 250,000).
- Mutation chances per tier stay as they are.

Suggested weights inside each tier (100 for the poorest body; weight = 100 × √(poorest income ÷ income)). Angel, Demon and Axolotl stay out of the draw. Use your own curve if you prefer it.

| A body mutation into | Bodies (weight) |
|---|---|
| Uncommon | Scorpion 100, **Hornet** 82, Crab 71, **Piranha** 55, Spider 47, **Porcupine** 43 |
| Rare | Frog 100, **Owl** 87, Mantis 74, **Cobra** 65, Shark 58, **Raptor** 50, Bat 45 |
| Epic | **Jellyfish** 100, Wolf 83, **Panther** 73, Worm 57, **Mammoth** 49 |
| Legendary | Yeti 100, **Basilisk** 73, Kraken 44, **Minotaur** 29, Griffin 20, Hydra 13, Kitsune 9, **Manticore** 7 |
| Mythic | Dragon 100, Unicorn 61, Phoenix 40, **Cerberus** 39, **Thunderbird** 37, **Wyvern** 35 |
| Chromatic | Reaper 100, **Prismstag** 97, **Shardback** 90, Golem 87, **Glasswing** 83 |
| Divine | **Qilin** 100, **Haloray** 94, **Sunscarab** 88 |
| Celestial | **Orbweaver** 100, Moonmoth 97, **Skyserpent** 89, Starwhale 85, **Moonbear** 77 |
| Cosmic | Leviathan 100, **Singularity** 91, Sentinel 88, **Quasar** 82 |
| Eternal | Ouroboros 100, **Chronowyrm** 91, **Worldroot** 82 |
| `?@$73.gndkx!` | **Null** 100, Glitch 97 |

---

## 2. The 16 new traits

They work like the live traits: the bonus adds to income and power, the perk works while the mutant is your pet, at most 4 per mutant, and only the rarest trait in a slot shows on the model.

| Trait | Rarity | Slot | Bonus | Pet perk | Look |
|---|---|---|---|---|---|
| Antennae | Common | horns | +12% | luck | two long segmented feelers from the forehead, bent at the elbow, with glowing bulb tips |
| Tusks | Common | jaw | +16% | punch | a pair of curved bone tusks jutting up from the lower jaw, with dark rings |
| Neck Bolts | Common | neck | +20% | health | two steel bolts in the sides of the head with sparking tips, and a stitched scar across the top |
| Goggles | Uncommon | face | +31% | XP | brass lab goggles with glowing green lenses on a strap around the head |
| Shell | Uncommon | spine | +33% | health | a spiral snail shell on the back, ridged, with a glowing rim |
| Tesla Coil | Uncommon | back left | +37% | punch | a copper coil on a little tower on the back, with a glowing ball and electric arcs |
| Goo Tank | Uncommon | back right | +42% | Biomass | a glass tank of glowing green goo strapped on the back, with tubes running into the body |
| Moth Wings | Rare | wings | +46% | double jump | two pairs of broad furry moth wings with big glowing eye spots |
| Antlers | Rare | horns | +52% | luck | big branching antlers with glowing tips |
| Scythes | Rare | shoulders | +56% | punch | two curved bone scythe blades rising from the shoulders |
| Cyber Visor | Rare | face | +58% | XP | a sleek dark visor across the eyes with a glowing neon strip |
| Armor | Epic | waist | +78% | health | riveted steel armour plates belted around the body, with a glowing badge |
| Storm Cloud | Epic | halo | +82% | punch | a small dark thundercloud floating over the head, with lightning bolts dropping from it |
| Jetpack | Epic | wings | +88% | double jump | twin rocket thrusters strapped on the back, with neon flames |
| Black Hole | Legendary | orbit | +115% | Biomass | a tiny black hole circling the head, with a glowing accretion ring |
| Rune Ring | Legendary | waist | +125% | luck | two glowing rune rings floating around the body at different tilts |

**4 new slots.** Face (Goggles, Cyber Visor), jaw (Tusks), neck (Neck Bolts) and shoulders (Scythes) are new. They sit next to the old slots, so a mutant can show Horns and Goggles at once. The Minotaur's stone shoulder plate is its own `BodySlot_shoulders` part and gives way to Scythes. Other body features near a new slot are part of the body (the Mammoth's tusks, the Owl's face disc): they stay, and the trait is fitted around them.

**Odds.** Add each new trait to the draw of its rarity with the same weight as the live traits of that rarity, so the chance of rolling *a* trait of each rarity does not change.

**10 new secret combos** (two traits on one mutant):

| Combo | Traits | Extra bonus |
|---|---|---|
| Mad Scientist | Goggles + Goo Tank | +25% |
| Frankenmutant | Neck Bolts + Tesla Coil | +25% |
| Forest King | Antlers + Mane | +30% |
| Night Flyer | Moth Wings + Glow | +30% |
| Grim Harvest | Scythes + Horns | +35% |
| Cyborg | Cyber Visor + Armor | +40% |
| Thunder God | Storm Cloud + Tesla Coil | +45% |
| Rocketeer | Jetpack + Goggles | +45% |
| Event Horizon | Black Hole + Void | +60% |
| Archmage | Rune Ring + Crown | +60% |

---

## 3. The 12 mutations

A mutation is a lasting mark a mutant picks up in the garden from the weather or an event. It changes how the mutant looks and multiplies its income. It is not a body mutation (that one changes the body, in a splice).

| Mutation | Income | How a mutant gets it | Look |
|---|---|---|---|
| Frozen | ×1.5 | Snowfall weather (new): every minute, 2% for each mutant in the garden | an icy crust on the top of the body, icicles hanging underneath, frost on the tips |
| Overgrown | ×1.4 | Resting next to plant decor (Flower Patch, Glow Fern, Goo Lily, Giant Mushroom, Mutant Tree): 1% every 10 minutes | moss patches, creeping vines and a few small glowing flowers |
| Fossilized | ×1.7 | Sandstorm weather (new): every minute, 2% for each mutant in the garden | stone crust plates with spiral fossil prints and cracks |
| Shocked | ×1.8 | Thunderstorm weather (new): lightning strikes one random mutant in each garden every 90 seconds | yellow lightning arcs crawling over the body, with spark points |
| Moonlit | ×2 | Goo Moon nights: every minute, 0.2% for each mutant in the garden | silver crescent marks on the body and small moon motes floating around it |
| Molten | ×2.2 | Meteor showers: a garden mutant within 12 studs of an impact | glowing lava cracks, patches of cooled black rock and ember drips |
| Crystallized | ×2.5 | Pets smashing Big Crystals or Frost Geodes: 1 in 300 per break | clusters of pink and blue crystals growing out of the back and shoulders |
| Ghostly | ×3 | Haunted Hour lab event (new, every 2 hours for 3 minutes): 1 in 50 for each garden mutant | pale glowing wisps curling around the body and a faint ghost flame on the back |
| Cursed | ×4 | Beating The Abomination: 3% for each pet that fought | dark chains wrapped around the body, glowing purple runes and wisps of purple smoke |
| Radiant | ×5 | Solar Eclipse weather (new, very rare, 2 minutes): every minute, 1% for each garden mutant | a golden sun corona behind the head and gold veins glowing on the body |
| Galactic | ×6 | Pets smashing Star Shards or Void Geodes in the Cosmic Rift: 1 in 1,000 per break; 1% of mutants bought at the Void stand | star speckles and nebula patches across the body, with tiny stars circling it |
| Corrupted | ×10 | When anyone in the server breaks reality (a tier 12 birth): 2% for each garden mutant in that server | cyan and magenta voxel cubes drifting off the body and dead-pixel squares on it |

**Rules**

- **Income only.** Mutations do not add power, so they never change the shown rarity.
- **They add up**, like Grow a Garden: total = 1 + the sum of (multiplier − 1). Frozen (×1.5) and Shocked (×1.8) together make ×2.3.
- **At most 3 per mutant.** A fourth replaces the weakest one only if it is stronger.
- **The 4 event marks count as mutations** (Irradiated ×1.5, Drenched ×1.3, Blooming ×1.4, Starlit ×2). They keep their numbers and join the same limit of 3.
- **Splicing:** the child keeps the best mutation of either parent with a 25% chance; the others are lost.
- **Offline:** chances roll only while the owner is in the server, so nobody farms mutations while away.
- **Odds shown exactly**: every weather banner says the chance per minute, e.g. "Snowfall: each mutant in your garden has a 2% chance per minute to freeze."
- **New weathers:** Snowfall, Sandstorm, Thunderstorm and Solar Eclipse (very rare, 2 minutes). Haunted Hour is a new lab event every 2 hours for 3 minutes. Thunderstorm lightning hits only mutants, never players, and the strike is a short bolt and a spark at the mutant, never a full-screen flash.
- **Where it shows:** the Dex and mutant cards list mutations under the traits, each in its own colour, with its multiplier.
- **The rates are a first pass**, set so that the stronger a mutation is, the rarer it is (from a few percent per mutant per hour for Overgrown and Frozen, down to well under 0.1% for Radiant). Tune them with real play data.

**Weather.** At the start of each in-game day (20 minutes) the server rolls one weather:

| Weather | Chance per day | Lasts | What happens |
|---|---|---|---|
| Clear | 40% | | nothing |
| Snowfall | 20% | 3 min | snow drifts over the island; garden mutants can freeze (Frozen) |
| Sandstorm | 18% | 3 min | a sand haze rolls in; garden mutants can fossilize (Fossilized) |
| Thunderstorm | 20% | 3 min | dark clouds and rain; lightning strikes garden mutants (Shocked) |
| Solar Eclipse | 2% | 2 min | the sun goes dark with a gold ring; garden mutants can turn Radiant |

Weather shows as a tint and a few particles over the island, never a flash. Thunderstorm lightning is a short bolt at the struck mutant. **Haunted Hour** is a new lab event every 120 minutes for 3 minutes: the lab lights dim green, ghost wisps drift through the gardens; mutants can turn Ghostly.

### 3.1 Effects in Roblox

Each mutation is a mesh overlay part in every kit (section 4) plus the particles and lights below. Reduced Motion: keep the mesh overlay, turn the particles off and hold every light steady. No light ever changes brightness more than 3 times a second.

Kept light: with about 150 mutants on screen, each mutant keeps fewer than about 8 particles alive, lights have Shadows off, and lights are switched on only for mutants near the camera (within about 60 studs, or the player's own garden). Sizes are in studs at Blob scale: multiply by the mutant's scale. Every setting (colours, rate, lifetime, size, speed, acceleration, attachment) is in `roster_v04.json` under `mutations[].fx`.

| Mutation | What it does | Particles (per second, lifetime) | Light |
|---|---|---|---|
| Frozen | Snow drifting down around it; no light (ice is not a light source). | soft six-armed snowflake (white, faint blue rim) (3/s, 1.6–2.4 s) | none |
| Overgrown | Pollen floating up from the flowers, now and then a leaf falling. | small soft glowing pollen dot (2/s, 2–3 s); tiny leaf silhouette (0.5/s, 2–2.5 s) | none |
| Fossilized | Grit trickling off the stone crust. No light. | small dusty grit puff (1.5/s, 1–1.5 s) | none |
| Shocked | Spark bursts plus a flickering yellow light (the light flicker is the cheapest strong effect). | sharp four-point spark (5/s, 0.15–0.3 s) | NeonYellow, brightness 1.4, range 7 (flicker it gently: a new random brightness 0.6..1.6 every 0.35 s (never more than 3 changes a second); steady at 1.0 with Reduced Motion) |
| Moonlit | More motes drifting slowly upward; a soft silver glow. | soft round glow (1.5/s, 3–4 s) | Lunar, brightness 0.6, range 6 |
| Molten | Embers and a thin smoke rising, warm orange light. | small soft ember dot (4/s, 0.8–1.4 s); soft smoke puff (1/s, 1.2–1.8 s) | NeonOrange, brightness 1, range 6 (a slow pulse (0.7..1.1, 1.5 s) reads as heat) |
| Crystallized | Glints popping on the crystals. | four-point twinkle star (2/s, 0.4–0.7 s) | CrystalPink, brightness 0.5, range 5 |
| Ghostly | Wisps rising from the ghost flame; optional: tween the Mutation part's Transparency 0..0.3 slowly for a fading look. | soft curled wisp (2/s, 1.5–2.5 s) | NeonMint, brightness 0.6, range 6 |
| Cursed | Purple smoke curling up and a rune now and then floating off. | soft smoke puff (2/s, 1.5–2 s); glowing rune glyph (0.5/s, 1–1.4 s) | NeonPurple, brightness 0.7, range 6 |
| Radiant | Sparkles off the corona and a warm gold light. Optional: slowly spin the corona (it is centred behind the head) - only if it gets its own part. | four-point twinkle star (3/s, 0.6–1 s) | NeonGold, brightness 1.2, range 8 |
| Galactic | Twinkling stars all around it and a violet glow. | four-point twinkle star (3/s, 0.8–1.5 s) | NebulaLight, brightness 0.6, range 6 |
| Corrupted | Pixels breaking off upward. Optional cheap glitch: every 1-3 s move the Mutation part 0.1 stud sideways for one frame. | hard-edged square pixel (5/s, 0.5–1 s) | NeonMagenta, brightness 0.6, range 5 (dip it to 0.2 for 0.15 s every 1-3 s; steady with Reduced Motion) |

---

## 4. What changes in the models

- Every kit is still `Kit_<Body>` with its pivot at the bottom centre, and the same part names: `Body`, `BodySlot_<slot>`, `Trait_<Id>`, `Aura_<Id>`, `Element_<Id>`, `Feral`, with the `__Neon_` and `__Glass_` suffixes.
- **New parts:** `Trait_<Id>` for the 16 new traits and **`Mutation_<Id>`** for the 12 mutations, in every kit. Hide them all at spawn, like the traits, and show the ones the mutant has.
- **Auras in kits:** Gold, Diamond, Rainbow, Shadow and Cosmic. The old Toxic and Void aura parts are gone from the kits, because the live game has neither aura.
- **`BodySlot_` parts** work as before: a body's own feature in a trait slot hides when a trait takes that slot. The new bodies use the old slot names (the Minotaur's horns are `BodySlot_horns`, so Antlers replace them), and one uses a new slot: the Minotaur's stone shoulder plate is `BodySlot_shoulders`.
- **Icons:** `Body_<Name>.png` for all 64 bodies, `Trait_<Id>.png` for the 16 new traits and `Mutation_<Id>.png` for the 12 mutations: 512 px, transparent.
- **Walks:** the 32 new bodies have rigs and walk cycles; all 64 rigged kits and the walk animations are re-exported, because the kits changed.

---

## 5. Suggested order

1. Swap in the 64 new kits and icons, and add the 16 new bodies to the shop and eggs.
2. Add the 16 traits, the 4 slots and the 10 combos.
3. Add the mutation system with the 4 event marks folded in, then the 4 weathers and Haunted Hour.
4. Point the Chromatic body mutation at Divine and the Eternal one at Glitch or Null.

## 6. Open decisions for the owner

1. **A 36-body shop.** Show all of them, or a rolling 20 per restock?
2. **Null's odds.** 1 in 400,000 on any splice, next to Glitch's 1 in 250,000. Too rare, or right for a second tier-12 body?
3. **Top incomes again** (open decision 4 in GAME_STATE): Worldroot 600M and Null 700M fit between Ouroboros (400M) and Glitch (750M), but they make the top end fuller.
4. **Corrupted ×10.** It can only happen when someone in the server rolls tier 12, so it is very rare, but it is the biggest multiplier in the game.
