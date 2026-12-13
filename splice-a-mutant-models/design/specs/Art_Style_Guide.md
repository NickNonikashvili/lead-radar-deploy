# Art style guide

How everything in *Splice a Mutant* should look, so that new models, UI and effects match the ones already
made. The audience plays on phones. The **world** is a bright, chunky toy, and since v0.3 the **mutants**
are cool creatures that live in it: sharp, fanged and neon-lit, but never gory. Every rule below serves
"bright world, cool creatures, readable at a glance".

![Showcase](../../previews/showcase/showcase.png)

## 1. Pillars

1. **A toy world.** Islands, machines, props and buildings look like soft vinyl or clay toys: fat rounded
   shapes, bevelled edges and bright candy colours.
2. **Cool creatures.** Mutants are the exception. They are the creatures you collect, and they should look
   like it:
   - angular shapes and longer limbs
   - small slit or glowing eyes
   - fangs, claws, horns and armour plates
   - deep body colours with a few neon accents
   They are mean-looking, not gross: no blood, gore or skulls.
3. **Rarer looks rarer.** A Common is a scrappy critter. Higher tiers get bigger silhouettes, more armour,
   more neon and stranger anatomy, up to the Glitch, which looks broken on purpose
   (`Rarity_Tiers_and_Bodies.md`).
4. **Readable on a phone.** A shape must read as a silhouette at 100 pixels. One idea per part, big shapes,
   strong colour contrast between neighbours.
5. **One palette everywhere.** Mutants, machines, islands, icons and UI share one palette texture, one light
   and one font family.

## 2. Shapes

* **Mutant proportions:**
  - The head is a third of the height or less.
  - Eyes are small: about a tenth to a sixth of the head width, as almonds tilted up at the outer corners.
  - Legs have a thigh, a knee and a clawed foot.
  - Necks, tails and wings are long enough to read from the side.
* **Edges on mutants:** spikes, horns, claws, fangs and plates come to real points (faceted cones), but
  nothing gets thinner than the minimum thickness below. Bodies stay smooth or lightly faceted.
* **Bevels everywhere.** Boxes get a bevel of about 10% of their smallest side; tubes have rounded ends.
  No hard 90° edge is visible on anything a player walks past.
* **Minimum thickness** about 0.15 studs at final scale (pets are scale 0.62, so 0.25 studs in a kit).
  Anything thinner flickers on phones.
* **Lean and squash:** props lean a few degrees and bulge slightly (signs, crystals, mushrooms) so nothing looks
  machine-straight. Buildings stay square, with rounded trim.
* **Silhouettes:** each body and each trait must be recognisable in black against white (see the contact sheets
  in `previews/sheets/`).

## 3. Colour

![Palette](../images/Palette.png)

The whole game uses **one 512 px palette texture** (`textures/Palette_Normal.png`): every face's UVs point
at one flat swatch. Change a swatch and every model that uses it changes. Aura variants of the texture
(`Palette_Gold`, `_Diamond`, `_Rainbow1..6`, `_Shadow`, `_Cosmic`) recolour mutants.

Key colours:

| Use | Swatches |
|---|---|
| Mutant faces | Pupil `#231A30` (eye rims), Bone `#E9E2CF` (fangs, claws, horn tips), Maw `#2A0D18`, Gum, NeonWhite eye cores |
| Mutant bodies | deep body sets, each with a Dark and a Light: Ooze, Carapace, Rat, Nudi, Sandstone, Crimson, Widow, Dart, Mantis, Shark, Vamp, Dire, Dune, Frost, Abyss, Talon, Hydra, Spirit, Steed, Royal, Wraith, Infernal, Seraph, Blaze, Lunar, Night, Starwhale, Nebula, Titan, Aurum, Glitch |
| Mutant accents | Neon set for eyes, runes, cracks and tips: NeonGreen, NeonCyan, NeonPink, NeonOrange, NeonPurple, NeonRed, NeonYellow, NeonBlue, NeonMint, NeonGold, NeonWhite, NeonMagenta; Obsidian `#17151C` and Claw for horns and claws |
| Lab (clean science) | LabWhite `#EEF4F7`, LabTeal `#46C2C6`, LabTealDark `#2A8E9B`, Steel `#B9C6D2`, Screen `#1F2B3A`, ScreenGlow `#6BFFB8` |
| Slime / DNA (the game's signature) | Biomass `#7DFF6A`, SlimeGreen `#9DF26B`, DNA `#6FE7FF`, DNAPink `#FF7AD9` |
| Islands | Grass `#7FD35B`, Sand `#F4DFA6`, Path `#EBD7A9`, Water `#6CCBFF`, Stone `#C2BDB1` |
| Mutant Simulator zones | Crystal Field: Crystal `#7FF0FF` / IceBlue `#9ADFFF`; Goo Marsh: ToxicGreen `#86FF3D` / Bubble `#A8FF7A`; Treasure Vault: Gold `#F7BC2F` / Velvet `#D2304F` |
| Feral Wilds areas | Shore: Sand `#F4DFA6`; Jungle: Leaf `#62C653` / LeafDark `#3E9442`; Crater: StoneDark `#959084`, Orange `#FF9E40` lava |
| Elements | Water Blue `#5BB8FF`, Fire Orange `#FF9E40`, Acid ToxicGreen `#86FF3D`, Lightning Yellow `#FFD84A` |
| UI ink and paper | Ink `#302858` (logo outline, text on cream), Cream `#FFF4DC` (boards, panels) |

Rules:

* **Two neighbours never share a value.** A Coral crab on Sand gets a CoralDark rim, a white plate on LabWhite
  gets a LabTeal trim.
* **Shading lives in the colours, not the light.** Each body uses three swatches: Light (belly, cheeks), main,
  Dark (feet, spots, under-shadow). Don't rely on Roblox lighting to separate parts.
* **Rarity colours** (the 12 tiers in `Rarity_Tiers_and_Bodies.md` §2) are for UI and effects only. Mutants
  never wear rarity colours; their colour belongs to the body and the aura.
* New colours: add a named swatch to `PALETTE` in `blender/sam/core.py` (the texture has room for 256).

## 4. Materials

| Material | When | How it's marked |
|---|---|---|
| SmoothPlastic + palette texture | everything by default | plain part name |
| Neon | things that glow: screens, lures, aura rings, lava, sparks. Small areas only: Neon is the "glow" of the style, and too much washes the screen white with Bloom on. | `__Neon_<Colour>` |
| Glass | jars, domes, bubbles, wings, crystals that must be see-through, at 25–60% opacity | `__Glass_<Colour>_<NN>` |

No other materials. No realistic textures, no SurfaceAppearance, no PBR maps: the toy look comes from
colour and shape. `roblox/ImportFixup.lua` sets all of this from the names.

## 5. Faces and expressions

* **Eyes** (`Builder.eye(style="slit" | "glow")`, `mutant_base.fierce_eye`):
  - an almond in a dark rim, tilted up at the outer corners
  - a neon iris with a slit pupil (`slit`), or a solid neon glow with a white core (`glow`)
  - one small glint
  - an optional heavy lid or brow ridge
  - no blush and no round "cute" eyes
* **Mouth** (`mutant_base.maw`): a dark maw with gums and a row of Bone teeth. Fangs are long cones. Most
  bodies show teeth; ghost-like bodies (Reaper, Moonmoth) use a glow instead of a mouth.
* **Feral:** the `Feral` brows (thick, charcoal, inner ends low) still mark wild mutants. They sit over the
  fierce eyes, so a feral mutant looks even angrier.

## 6. Light, camera and post (Roblox)

From `World_Layout.md`: `ClockTime 14.5`, soft fog from 400 to 1600, `ShadowSoftness 0.4`,
`ColorCorrection` saturation +0.15 / contrast +0.05, `Bloom` intensity 0.6 / size 24 / threshold 1.6, and a
bright cartoon sky with puffy clouds. Keep shadows on for big things (buildings, trees, mutant bodies) and off
for small decor and particles.

## 7. Icons and 2D art

* **3D renders are the icons.** `previews/icons/<Model>.png`: 512 px, transparent, 3/4 view from the front-right
  and slightly above, soft contact shadow. Every new model gets one from `build.py --render`.
* UI icons (stats, elements, currencies, passes) use the same models (`Icon_*`, `Item_Essence_*`, `Item_Coin`, ...), so a
  coin in the HUD is the same coin that pops out of a breakable.
* **Fonts:** Titan One for the logo and big headings (in Roblox, Fredoka One if Titan One isn't available),
  Fredoka One for buttons and labels, Gotham for small body text.
* **UI look** (details in `UI_Spec.md` section 21): cream panels with a thick ink outline, pill buttons with a
  darker "lip" underneath, rarity-coloured card frames, bouncy open and close animations.

## 8. Effects

* World particles (coins, bubbles, stars) are round and soft. Mutant and rarity effects may be sharp: sparks,
  shards, embers and neon rings. Nothing is smoke-realistic.
* Colours come from the element / aura / rarity tables in `Config`.
* Short and bouncy: pop-ins scale 0 → 110% → 100% in about 0.25 s. Coins arc and bounce.
* Phones: at most about 20 particles per emitter per second, at most one emitter per small object.

## 9. Technical rules for new models

| Rule | Value |
|---|---|
| Units | 1 Blender unit = 1 stud; a Roblox avatar is about 5 studs tall |
| Up and front | Z up, front faces −Y in Blender; stands on z = 0, centred on x/y |
| Triangles | props 1–8k; mutant body 3–6k; at most 10k per MeshPart; buildings may split into several parts |
| Parts per model | 30 or fewer: one part per material per group |
| Script parts | own part, named `<Model>_<Role>`: `_Screen`, `_Sign`, `_Board`, `_Timer`, `_Tag<N>`, `_Button`, `_Pad`, `_Main`, `_Lid`, `_Slot<N>`, `_Spawn` |
| UVs | every face on one palette swatch (the builder does this) |
| Collision | big props: `CanCollide` on; decor smaller than a player and everything in the Wilds except tree trunks: off |

## 10. Do and don't

| Do | Don't |
|---|---|
| World: round, chunky, bevelled | World: thin, sharp, spiky props |
| Mutants: sharp, fanged, armoured, neon-lit | Mutants: blush, round cute eyes, smiles |
| Fangs, claws, glowing eyes | Blood, gore, skulls, wounds |
| Goo and slime as glossy, dark ooze with neon | Realistic rot |
| A few bright Neon accents | Whole objects in Neon |
| One idea per part | Lots of tiny details |
| Palette colours | New one-off colours or textures |
| Text on boards, short words | Long text in the world |
