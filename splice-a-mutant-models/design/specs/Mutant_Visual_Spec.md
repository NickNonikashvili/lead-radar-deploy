# Mutant visual spec

What a mutant looks like for every piece of its DNA, and which part of its kit shows it. The rules behind the
DNA (power, odds, splicing) are in `logic/02_Mutants.md` and `logic/03_Splicing.md`. How the kits plug into the
code: `Integration_Spec.md`, section 2.

![Example mutants](../images/Mutant_Examples.png)

## 1. One mutant = one kit, minus what it doesn't have

Each body has a kit, `Kit_<Body>`: the body plus **every** trait, aura, element badge and the feral brows,
pre-fitted, each as its own named part. Building a mutant = cloning the kit and deleting the parts its DNA
doesn't have.

| DNA field | Values | Kit part(s) shown | Extra effect (code) |
|---|---|---|---|
| `body` | 32 bodies in 12 tiers (section 2) | `Body` (renamed `Core`), plus `Body__Neon_*` / `Body__Glass_*` if any | — |
| `traits` (up to 4) | 12 traits | `Trait_<Name>` (+ its `__Neon_` / `__Glass_` parts) | Tiny / Giant: scale only |
| `aura` (index 1–6) | Normal, Gold, Diamond, Rainbow, Shadow, Cosmic | `Aura_<Name>` (none for Normal) | palette swap, Highlight, sparkles (Diamond and up) |
| `element` (optional) | Water, Fire, Acid, Lightning | `Element_<Name>` | element particles |
| wild enemy / boss | — | `Feral` | — |

Kit names: `Body`, `Trait_*`, `Aura_*`, `Element_*`, `Feral`, `BodySlot_*`. A name may end in `__Neon_<Colour>` or
`__Glass_<Colour>_<NN>`: those are parts of the same group in another material.

## 2. Bodies (v0.3: 32 bodies in 12 tiers)

![Bodies](../../previews/sheets/MutantBodies.png)

The tiers, odds and how each body is unlocked are in `Rarity_Tiers_and_Bodies.md`. Sizes are the body alone at
kit scale 1 (traits and auras add to it).

| Body | Tier | Power | Look | Size (W × D × H studs) |
|---|---|---|---|---|
| Blob | Common | 1 | toxic ooze leaning forward, jagged maw, glowing cracks, swallowed bones | 4.0 × 3.9 × 3.0 |
| Beetle | Common | 1.5 | armoured rhino beetle, glossy split wing cases with a neon seam, big forked horn | 3.8 × 4.2 × 3.2 |
| Rat | Common | 2 | hunched sewer rat, yellowed incisors, torn ear, red glowing eyes, whip tail | 2.8 × 4.0 × 2.9 |
| Slug | Common | 2.5 | spiny sea-slug, rows of neon-tipped cerata, stalk eyes, ridged rhinophores | 1.7 × 3.9 × 2.8 |
| Scorpion | Uncommon | 4 | sand scorpion, plated back, big pincers, arched tail with a neon stinger | 3.8 × 4.7 × 3.4 |
| Crab | Uncommon | 6 | armoured crab, one huge crusher claw, spiked shell edge, eyes on stalks | 4.4 × 3.6 × 3.5 |
| Axolotl | Uncommon | 8 | sleek axolotl, neon gill fronds, jagged crest, finned tail, toothy mouth | 3.2 × 4.0 × 2.9 |
| Spider | Uncommon | 10 | long-legged widow, neon hourglass, glowing eye cluster, fangs, bristles | 4.0 × 4.5 × 3.1 |
| Frog | Rare | 15 | crouched poison-dart frog with slit eyes, toxin glands, black spots and neon stripes | 3.3 × 3.1 × 2.8 |
| Mantis | Rare | 22 | tall mantis with serrated scythe arms, a triangle head and glowing compound eyes | 2.4 × 3.4 × 4.1 |
| Shark | Rare | 30 | land shark on two clawed legs, open jaw with rows of teeth, gills and a scar | 2.4 × 3.8 × 3.5 |
| Bat | Rare | 40 | crouched vampire bat with raised leathery wings, huge ears, fangs and red glowing eyes | 4.6 × 1.9 × 3.6 |
| Wolf | Epic | 60 | dire wolf with a spiked mane, glowing eyes, shoulder plates and neon scars | 1.5 × 4.4 × 3.2 |
| Worm | Epic | 100 | armoured sandworm rearing out of the sand, round maw ringed with teeth, back spikes | 3.0 × 4.0 × 4.1 |
| Yeti | Epic | 130 | hulking horned yeti with ice-crystal shoulder armour, long clawed arms and glowing eyes | 4.1 × 2.4 × 3.7 |
| Kraken | Legendary | 180 | abyssal octopus with a bone beak, hooked tentacles and glowing pink suckers | 3.8 × 3.8 × 4.1 |
| Griffin | Legendary | 280 | eagle-headed lion with a hooked gold beak, big folded wings and gold talons | 2.3 × 4.2 × 3.9 |
| Hydra | Legendary | 420 | three fanged serpent heads with frills and horns on a squat clawed body | 3.7 × 3.9 × 4.2 |
| Kitsune | Mythic | 600 | sleek spirit fox, red war paint, three tails tipped with cyan spirit flames | 3.0 × 4.3 × 4.2 |
| Unicorn | Mythic | 850 | armoured war unicorn in royal and gold barding with a crystal horn and blade mane | 1.2 × 4.1 × 4.2 |
| Dragon | Mythic | 1,200 | royal-blue dragon with gold horns, a glowing furnace chest and huge wings | 4.2 × 4.5 × 4.5 |
| Reaper | Secret | 1,800 | floating hooded wraith in a tattered cloak, glowing eyes in the dark hood, bony claws and a scythe | 3.8 × 3.8 × 4.4 |
| Golem | Secret | 2,600 | hulking obsidian golem of faceted rock, lava cracks, a glowing chest core and obsidian shards | 4.2 × 2.2 × 3.7 |
| Demon | Secret | 3,600 | horned demon on hooves with bat wings, a spade tail, black armour and burning eyes | 3.7 × 2.5 × 4.4 |
| Angel | Divine | 5,500 | armoured seraph with a glowing visor, four blade-feathered wings, a sun halo, a radiant sword and an orb of light | 4.5 × 2.2 × 4.4 |
| Phoenix | Divine | 8,000 | fire bird with a flaming crest, swept burning wings and long blazing tail plumes | 3.8 × 3.4 × 4.5 |
| Moonmoth | Celestial | 14,000 | furry lunar moth with huge night wings, neon crescent moons, feathery antennae and glowing compound eyes | 4.4 × 2.8 × 4.3 |
| Starwhale | Celestial | 20,000 | floating whale with neon constellations, a crystal horn, stern toothy jaw and a stardust trail to the ground | 3.9 × 4.4 × 3.9 |
| Leviathan | Cosmic | 35,000 | coiled cosmic sea-serpent rearing up, horned fanged head, nebula fins, neon pink markings and star specks | 3.3 × 3.5 × 4.6 |
| Sentinel | Cosmic | 50,000 | floating armoured titan around a black-hole core, one cyan visor, big clawed gauntlets and hovering legs | 3.9 × 1.9 × 4.3 |
| Ouroboros | Eternal | 90,000 | golden horned serpent biting its own tail, an upright living ring of scutes and glowing runes around a floating sun orb | 4.5 × 1.2 × 4.4 |
| Glitch | Glitched (`?@$73.gndkx!`) | 250,000 | corrupted voxel beast of shifted slices, cyan/magenta RGB ghosts, a missing-texture patch and broken cubes coming off it | 2.3 × 4.8 × 3.8 |

* **Cool creatures, not toys.** Sharp, angular shapes, slit or glowing eyes, fangs, claws, horns and armour
  plates; deep body colours with neon accents (`Art_Style_Guide.md`). No blush, no smiles, no round gumdrop
  shapes. The world stays chunky and bright; the mutants are what look dangerous.
* **The tier shows in the accents, not the size.** Higher tiers get more neon, glass and floating parts (the
  Celestial and Cosmic bodies float or carry their own light; the Glitched body breaks apart into voxels).
  Bigger power does **not** mean a bigger body: size comes only from Tiny / Giant and the code's scale.
* Every body stands on z = 0 and fits 4.8 × 5.0 studs on the ground, so any kit fits any plot slot. The
  Sentinel hovers 0.07 studs over its thrusters.
* All 32 kits work with the same drop-in: add the body to `Config.Bodies` (its tier comes from
  `MutantKits.BodyTier`) and import its kit.

## 3. Traits

![Traits on the Blob](../images/Mutant_Traits.png)

| Trait | Kit part | Sits on (slot) | Looks like | v0.2 mult / buff |
|---|---|---|---|---|
| Tiny | (none) | — | the whole mutant × 0.7 | +10%, speed +1 |
| Horns | `Trait_Horns` | top of the head | two ivory horns | +15%, punch +8% |
| ExtraEyes | `Trait_ExtraEyes` | head | three extra eyes on stalks | +20%, luck +3% |
| Tail | `Trait_Tail` | back, low | curly tail with a tuft | +22%, speed +2 |
| Slime | `Trait_Slime` (+ `__Glass_Bubble_45`) | the ground | slime puddle, drips and bubbles | +25%, regen +1 |
| Glow | `Trait_Glow` (+ `__Neon_Star`) | forehead | angler lure and freckles that glow | +30%, coins +4% |
| Spikes | `Trait_Spikes` | spine | soft yellow back spikes | +35%, punch +12% |
| Fungus | `Trait_Fungus` | back left | three red mushrooms | +40%, XP +8% |
| Wings | `Trait_Wings` (+ `__Glass_Sky_50`) | back | fairy wings, see-through | +45%, double jump |
| Crystal | `Trait_Crystal` | back right | crystal cluster | +60%, luck +6% |
| Giant | (none) | — | the whole mutant × 1.45 | +80%, health +40 |
| Void | `Trait_Void` (+ `__Neon_Magenta`) | above the head (halo) | floating void halo with shards | +120%, coins +12% |

* The 10 mesh traits are all in **different slots**, so every v0.2 mutant shows all its traits. The slot rule
  (the better trait wins a slot) only matters for the event and mythic traits that a later update may add.
* Tiny and Giant multiply: Tiny + Giant = × 1.015.
* Trait parts use the **body's own colours** where they grow from it (spikes, tail tuft) and fixed colours where
  they are objects (mushrooms, crystals, horns).

## 4. Auras

![Auras on the Frog](../images/Mutant_Auras.png)

An aura shows in four ways at once: the ring at the feet, the body recoloured with the aura palette, a coloured
outline, and (from Diamond up) sparkles.

| # | Aura | Power | Ring (`Aura_<Name>`) | Body palette | Outline / sparkle colour (`Config.Auras`) | Sparkles |
|---|---|---|---|---|---|---|
| 1 | Normal | × 1 | none | Normal | — | no |
| 2 | Gold | × 1.8 | gold ring with sparkle stars | `Palette_Gold` (golden body) | (255, 205, 70) | no |
| 3 | Diamond | × 3 | ice ring, 8 diamonds on it, 5 floating diamonds | `Palette_Diamond` (ice-blue) | (140, 235, 255) | yes |
| 4 | Rainbow | × 5 | rainbow ring with hearts and stars | `Palette_Rainbow1..6`, cycling 4× a second | (255, 120, 210) | yes |
| 5 | Shadow | × 8 | dark ring with 10 purple flames | `Palette_Shadow` (deep purple) | (120, 70, 190) | yes |
| 6 | Cosmic | × 13 | cosmic ring with stars and little planets | `Palette_Cosmic` (night-sky blue) | (90, 220, 255) | yes |

* **What keeps its colour:** eyes, mouths, the aura ring itself, the element badge, and every Neon / Glass part.
  Only the painted body and trait parts take the aura palette.
* `Aura_Toxic` and `Aura_Void` are spares from the first design (not in v0.2). They can become event auras later.
* The aura ring is flat (about 0.3 studs high) and as wide as the body's footprint, so mutants can still stand
  close together in the Mutant Zone.
* Highlights: Roblox draws at most 31 at once. Keep them for the player's own pets and the Dealer's stock; zone
  mutants of other players can go without (the palette and ring already read).

## 5. Elements

![Element badges on the Frog](../images/Mutant_Elements.png)

The element is a **round badge floating beside the head** (on the mutant's right, slightly in front, turned 20°
towards the viewer), about 1 stud across at kit scale. Same symbols as the UI icons (`Icon_Element_*`) and the
essence flasks (`Item_Essence_*`), so kids learn one picture per element.

| Element | Symbol | Badge colours | Beats | Particles (code) |
|---|---|---|---|---|
| Water | drop | blue drop, ice face, dark blue rim | Fire | slow rising bubbles |
| Fire | flame | orange flame with a yellow core, peach face | Acid | fast rising sparks |
| Acid | bubbling splat | toxic green, pale green face | Lightning | dripping blobs |
| Lightning | zig-zag bolt | yellow bolt, cream face, gold rim | Water | quick flickers |

The cycle Water → Fire → Acid → Lightning → Water is shown in the UI (see `UI_Spec.md`); the badge only shows the
mutant's own element. Mutants with no element have no badge.

## 6. Feral (wild enemies and bosses)

![Feral brows](../images/Mutant_Feral.png)

Wild enemies use the same kits as pets. To tell them apart at a glance:

* **Feral brows** (`Feral` part): two thick charcoal brows over the two biggest eyes, inner ends low. Grumpy, not
  scary.
* The nameplate is in the element colour (or grey) with the level: "Lv. 12 Swamp Frog". Bosses get a crown icon.
* Bosses use the Diamond aura (aura 3 in `Combat`) and their `def.scale`.
* Never use feral brows on a mutant a player owns: a captured enemy loses them.

## 7. Scales in the game

| Where | Scale | Notes |
|---|---|---|
| Pet following the player | 0.62 | `PetRenderer` |
| Mutant Zone in the lab | 0.75 | `World.refreshPlot` |
| Dealer stock pedestal | 0.6 | `Shop_DealerStall_Slot1..4` |
| Wild enemy | `def.scale` | bosses are bigger |
| UI cards | camera fit | `effects = false` |

## 8. Rules that keep it readable

1. A mutant is at most **one body + 4 traits + 1 aura + 1 element badge (+ brows)**. Nothing else gets attached.
2. The **face is never covered**: traits sit on the head top, back, tail or ground, never over the eyes and mouth.
3. **Colour tells rarity, shape tells traits.** Rarity colours (`Config.Rarities`) appear only in UI frames and
   nameplates, never on the mutant itself. On the mutant, colour belongs to the aura.
4. The aura is the loudest thing on a mutant, then the element, then traits. An all-Normal mutant looks calm.
5. Every part is chunky and rounded and reads at phone size: nothing thinner than about 0.15 studs at kit scale.

## 9. Adding a body, trait, aura or element later

* **Body:** `blender/sam/mutant_base.py` lists what a body must report (head centre and size, wing and tail anchors,
  footprint, eye positions) so that every trait, aura, element badge and the brows fit it automatically.
* **Trait:** a function in `blender/sam/traits_*.py`, a `TRAIT_INFO` entry (slot, rarity, bonus), then rebuild the kits.
* **Aura:** a ring function in `AURAS`, a palette ramp in `core.AURA_RAMPS`, the name in `AURA_ORDER`, then rebuild.
  Upload the new `Palette_<Name>.png` and add its id.
* **Element:** a symbol in `blender/sam/elements.py` (`ELEMENTS`, `ELEMENT_COLORS`, a polygon); the kits, essences
  and icons pick it up.
