# Art style guide

How everything in *Splice a Mutant* should look, so that new models, UI and effects match the ones already
made. The audience is young players on phones: every rule below serves "cute, bright, readable at a glance".

![Showcase](../../previews/showcase/showcase.png)

## 1. Pillars

1. **Chunky toys.** Everything looks like a soft vinyl or clay toy: fat rounded shapes, bevelled edges,
   no thin or sharp parts. Even horns, spikes and claws are rounded.
2. **Candy colours.** Bright, saturated, light. Dark colours are only for outlines, pupils, screens and the
   night-sky auras.
3. **Friendly first.** Mutants are pets, not monsters. Big shiny eyes, a small smile and blush on every body.
   "Gross" ideas (slime, goo, fungus) are drawn as candy: shiny, bubbly, cheerful.
4. **Readable on a phone.** A shape must read as a silhouette at 100 pixels. One idea per part, big shapes,
   strong colour contrast between neighbours.
5. **One look everywhere.** Mutants, machines, islands, icons and UI share one palette, one light and one font family.

## 2. Shapes

* **Proportions:** mutants are about 60% head and body. Eyes are big (a fifth to a third of the head width).
  Legs and arms are short stubs.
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
| Faces | EyeWhite `#FFFFFF`, Pupil `#231A30`, Mouth `#5B2338`, Tongue `#FF7B93`, Blush `#FF9DB5` |
| Mutant bodies | SlimeMint `#7BE8B3`, Lilac `#C7A6F7`, Coral `#FF8B6A`, Frog `#8EDB5C`, Plum `#9A86DA`, Worm `#FFB0BE` (each with a Dark and a Light) |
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
* **Rarity colours** (`Config.Rarities`: grey, green, blue, purple, gold, pink-red) are UI-only. Mutants never
  wear rarity colours; their colour belongs to the body and the aura.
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

* **Eyes:** white ball, big dark pupil looking slightly forward and down, two white highlights (big upper-left,
  small lower-right). Never draw lids that half-close the eye.
* **Mouth:** a small smile curve in Mouth `#5B2338`, a tongue tip on happy bodies. No teeth except two tiny
  white fangs on the Bat.
* **Blush:** two soft pink ovals under the eyes, on every body.
* **Feral:** only the `Feral` brows (thick, charcoal, inner ends low) change the mood. Keep the smile: wild
  mutants are grumpy, not evil.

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

* Particles are round and soft (circles, stars, hearts, bubbles), never smoke-realistic.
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
| Round, chunky, bevelled | Thin, sharp, spiky |
| Big eyes, smile, blush | Teeth, blood, skulls, scary eyes |
| Goo and slime as shiny candy | Realistic slime, rot or gore |
| A few bright Neon accents | Whole objects in Neon |
| One idea per part | Lots of tiny details |
| Palette colours | New one-off colours or textures |
| Text on boards, short words | Long text in the world |
