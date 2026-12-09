# Mutant visual spec

What a mutant looks like for every piece of its DNA, and which part of its kit shows it. The rules behind the
DNA (power, odds, splicing) are in `logic/02_Mutants.md` and `logic/03_Splicing.md`. How the kits plug into the
code: `Integration_Spec.md`, section 2.

![Example mutants](../images/Mutant_Examples.png)

## 1. One mutant = one kit, minus what it doesn't have

Each body has a kit, `Kit_<Body>`: the body plus **every** trait, aura, element badge and the feral brows,
pre-fitted, each as its own named part. Building a mutant = cloning the kit and deleting the parts its DNA
doesn't have.

| DNA field | v0.2 values | Kit part(s) shown | Extra effect (code) |
|---|---|---|---|
| `body` | Blob, Slug, Crab, Frog, Bat, Worm | `Body` (renamed `Core`), plus `Body__Neon_*` / `Body__Glass_*` if any | — |
| `traits` (up to 4) | 12 traits | `Trait_<Name>` (+ its `__Neon_` / `__Glass_` parts) | Tiny / Giant: scale only |
| `aura` (index 1–6) | Normal, Gold, Diamond, Rainbow, Shadow, Cosmic | `Aura_<Name>` (none for Normal) | palette swap, Highlight, sparkles (Diamond and up) |
| `element` (optional) | Water, Fire, Acid, Lightning | `Element_<Name>` | element particles |
| wild enemy / boss | — | `Feral` | — |

Kit names: `Body`, `Trait_*`, `Aura_*`, `Element_*`, `Feral`, `BodySlot_*`. A name may end in `__Neon_<Colour>` or
`__Glass_<Colour>_<NN>`: those are parts of the same group in another material.

## 2. Bodies (v0.2)

![Bodies](../../previews/sheets/MutantBodies.png)

| Body | Power | Look | Size (W × D × H studs, kit scale 1) | Main colour (palette) | `Config.Bodies` colour today |
|---|---|---|---|---|---|
| Blob | 1 | mint gumdrop slime with a curl on top | 3.3 × 3.3 × 3.1 | `#7BE8B3` SlimeMint | (150, 220, 130) |
| Slug | 2.5 | lilac slug with eye stalks | 2.1 × 4.6 × 3.8 | `#C7A6F7` Lilac | (200, 170, 225) |
| Crab | 6 | coral crab with big mitten claws | 5.1 × 3.5 × 3.1 | `#FF8B6A` Coral | (235, 125, 100) |
| Frog | 15 | chubby green frog | 3.2 × 2.7 × 2.6 | `#8EDB5C` Frog | (110, 205, 180) |
| Bat | 40 | round plum bat with tiny fangs | 4.6 × 2.3 × 3.2 | `#9A86DA` Plum | (125, 115, 180) |
| Worm | 100 | pink banded worm rising up | 2.0 × 3.9 × 3.6 | `#FFB0BE` Worm | (245, 200, 120) |

* **Change `Config.Bodies[...].color` to the palette colour** in the table, so UI chips, the built-in fallback shapes
  and the meshes agree. The Frog (teal in code, green mesh) and the Worm (sand in code, pink mesh) differ most.
* Every body has big shiny eyes, a small smile and blush cheeks. Bodies are **friendly in every state**: the
  feral brows (section 6) are the only "angry" signal.
* Bigger power does **not** mean a bigger body. Size comes only from Tiny / Giant and the code's scale.
* The kits for the extra bodies (Axolotl, and the mythic pack: Yeti, Kraken, Griffin, Kitsune, Dragon, Unicorn,
  Phoenix, Angel, Demon) are ready for a later update. They work with the same drop-in: add them to
  `Config.Bodies` and import their kits.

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
