# Constellation powers: particles & effects (v3, recipes v2)

Every ability's animation already carries markers (`VFX_Windup`, `Release`, `HitStart`, `VFX_Impact`, `VFX_Ultimate`...). This adds the effects that fire on them: one **recipe** per ability, built from its base animation type plus its own VFX description.

* **Recipes:** `Animations/Spec/Powers_VFX.json` and `Animations/Roblox/PowerVFXMap.lua` (generated).
* **Runtime:** `Animations/Roblox/PowerVFX.lua` builds every layer from Neon parts, ParticleEmitters (built-in Roblox textures, swappable), Beams and Tweens, and plays a recipe on a DataAnimator track's markers.
* **Showcase reels:** `Animations/Previews/Constellations/<Grade>/<Kit>/<Kit>_Showcase.mp4`, about 30 seconds per kit at 24 fps: the caster in an arena with training dummies, a game camera, and every move at its real range (floor grid 10 studs, rings every 25). Dummies are hit, launched and knocked back as the move's `Strike` says, with damage numbers. `<Kit>_Abilities.gif` is the plain animation sheet.
* **Regenerate:** `python3 _Source/animation/authoring/powers_vfx_build.py`, then `json2luau.py`. Reels: `python3 _Source/animation/vfx_reel.py <out_dir> [kit names...]` (numpy + OpenCV + ffmpeg, no Blender; `AK_JOBS` workers, `AK_CRF` quality); it also writes `chapters.json` with each move's start time.

![Showcase reel frames](Powers_VFX_Samples.png)

## How a recipe is made

1. **Base layers.** Each of the 25 base animation types has a default set of layers on its markers: PALM_BLAST charges in the hand on `VFX_Windup` and fires a projectile on `Release`; GROUND_POUND throws a shockwave, cracks, debris and camera shake on `VFX_Impact`; ULT types darken the sky on `VFX_Gather` and detonate on `VFX_Ultimate`; and so on.
2. **Palette** from the colour words in the ability's VFX text ("red and gold maple leaves"), then the kit's signature colour; the grade rim (amber / silver-blue / white-gold / hairline white) is the accent. Black-first descriptions (and the ??? kit) are **inverted**: black cores with a bright rim.
3. **Element** (fire, lightning, ice, water, wind, earth, shadow, light, nature, wealth, sound, venom, mist, arcane) from keyword scores, which picks particle behaviour and the default texture.
4. **Motif:** the first particle the text names (maple leaves, feathers, coins, notes, snow, shards, embers, stars, glyphs, ink...), else the element's default.
5. **Extra shapes** the text names that the base doesn't already draw (beams, chains, meteors, ghostly soldiers, pillars, domes, cracks, lightning, spikes...), up to two, on the ability's hit marker.
6. **Sizes** from `range_studs` and `damage_tier`, at full scale: rings and zones reach the ability's range, beams run its full length, slashes are 8-48 studs across. M1 strings get one slash/punch per hit with a bigger finisher that flies; Awakenings get flash + pillar + rings + a lasting aura.
7. **Hero set-piece** (v2). The ability's text is matched against shape rules ("a serpent of water", "a colossus", "a crown of lightning", "the peak falls"...); ultimates and F moves always get one, falling back to the kit's signature or its element. It forms on `VFX_Windup` (ultimates) or `VFX_Gather` and strikes on the hit marker.
8. **Gather** (v2). Ultimates add `lift`, `rays` and `field` from the wind-up to the detonation, so the move builds up for its whole charge before it goes off.
9. **Strike and Motion** (v2). `Strike` = `{at, times, shape = cone|line|circle|point, reach, angle, width, radius, knock = up|back|pull|down|none, power}` from the base type, range and crowd control ("launch 12", "knockback 20"...). `Motion` = dash / teleport / leap / hop / rise with distance and height. `PowerVFX.GetStrike` and `GetMotion` return them for hit detection and root motion.

## Effect types

| fx | what it draws |
|---|---|
| `charge` | Particles pulled in to a growing glow at the anchor (hand, weapon tip or body) during the wind-up. |
| `projectile` | A glowing orb (with the ability's motif trailing behind) flying forward `range` studs at `speed`; `lob` arcs it; `impact` bursts where it lands. |
| `beam` | A straight beam from the hands/weapon, `length` x `width`, with a white-hot core and an impact burst. |
| `cone` | A fan-shaped blast in front: a translucent wedge on the ground plus a spray of motif particles. |
| `slash` | A crescent arc around the body: `radius`, `arc` degrees, `tilt` (0 = flat, 90 = vertical), `spin` direction; `particles` sheds motif particles along the arc. |
| `ring` | An expanding shockwave ring on the ground (or in the air with `air`), `count` rings in a row. |
| `pillar` | A column of light rising from the ground, or crashing down from the sky with `sky`. |
| `zone` | A glowing circle on the ground with a bright rim (`runes` adds orbiting glyphs, `dome` a half-sphere). |
| `shield` | A translucent bubble round the body for the guard window. |
| `aura` | Flames/motes clinging to the body for `dur` seconds (`persist` keeps it until the form ends). |
| `burst` | A flash sphere plus an outward spray of `count` motif particles. |
| `trail` | A dash ribbon behind the body plus `afterimages` fading silhouettes. |
| `tether` | A line from the hand to a point `dist` studs ahead (`hand` adds a grasping hand at the end). |
| `summon` | A portal on the ground and `count` ghostly figures rising out of it. |
| `meteor` | `count` fireballs/shapes falling from the sky onto an area of `radius`. |
| `lightning` | Jagged bolts, from the sky (`sky`) or from the hand to the target point. |
| `cracks` | Glowing cracks spreading across the ground from the impact. |
| `debris` | Chunks of ground thrown up and falling back. |
| `spikes` | Spikes/crystals bursting up in a `line` ahead or a `ring` around. |
| `cyclone` | A spinning funnel of streaks round the body. |
| `flash` | A brief full-screen colour flash (local player's screen). |
| `darken` | The screen/sky darkens (ultimates, the ??? dome). |
| `shake` | Camera shake of `intensity` (0-1) for `dur` seconds. |
| `hero` | **Set-piece** picked from the description: `shape` is one of serpent, bird, beast, giant, hand, eye, blade, meteor, rain, wave, tornado, army, storm, wings, cage, chains, tree, wall, tower, emblem, orb; `species` refines it (dragon, phoenix, wolf, stone giant, crown, sun...). It forms at `at`, lands at `at + strike` `dist` studs ahead, `size` studs big. |
| `lift` | Ultimate gather: rocks and motes float up off the ground in a `radius` round the caster. |
| `rays` | Ultimate gather: god-rays fan out from above the caster. |
| `field` | Ultimate gather: a huge glowing ground sigil that grows under the caster until the detonation. |

Common fields: `at` (marker), `delay`, `dur`, `anchor` (`hand_r`, `hand_l`, `hands`, `tip` = weapon tip, `root`, `head`, `feet` = ground under the root, `front` = ground point `dist` studs ahead), `color` (palette key), `motif` (override).

## Per ability

| Kit | Key | Ability | Base | Element | Motif | Palette | Layers |
|---|---|---|---|---|---|---|---|
| Musashi | Z | Red Leaves Cut | SWEEP_ARC | shadow | leaf | `#f6f6ff` `#f02828` `#ffc440` | slash, burst |
| Musashi | X | Spark from the Flint | LUNGE_DASH | shadow | spark | `#f6f6ff` `#ffa828` `#b9c3d2` | burst, trail, slash, cracks*, tether* |
| Musashi | C | Mountain-Sea Change | GROUND_POUND | earth | glyph | `#965f32` `#3c82ff` `#ff821e` | charge, ring, cracks, debris, burst, shake, slash*, hero(sigil)* |
| Musashi | V | The Hanging Pine of Ichijoji | EARTH_RAISE | shadow (inv.) | ink | `#f6f6ff` `#b9c3d2` `#ffa828` | spikes, debris, ring, shake, hero(tree)* |
| Musashi | F | The Oar at Ganryujima | ULT_GROUND | shadow (inv.) | ink | `#ffa828` `#b9c3d2` `#f6f6ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(sword)*, lift, rays, field |
| Musashi | M1 | M1 string | M1_WEAPON | shadow | leaf | `#f6f6ff` `#f02828` `#ffc440` | slash, burst, ring, shake |
| Musashi | Awaken | Reigando: The Way of the Void | AWAKEN | shadow (inv.) | ink | `#b9c3d2` `#f6f6ff` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(halo)*, lift, rays, field |
| Leonidas | Z | Othismos | LUNGE_DASH | fire | ember | `#e1143c` `#d68436` `#ffa828` | burst, trail, slash, summon*, hero(army)* |
| Leonidas | X | Molon Labe | PALM_BLAST | light | star | `#d68436` `#e1143c` `#ffa828` | charge, burst, cone, zone*, hero(sigil)* |
| Leonidas | C | Fight in the Shade | COUNTER_GUARD | light | star | `#d68436` `#e1143c` `#ffa828` | shield, slash, burst, flash, zone*, meteor*, hero(arrows)* |
| Leonidas | V | Spear, Sword, Bare Hands | SWEEP_ARC | light | rock | `#d68436` `#e1143c` `#ffa828` | slash, burst, summon*, ring*, hero(colossus)* |
| Leonidas | F | Go Tell the Spartans | TRANSFORM_BURST | light | snow | `#d68436` `#e1143c` `#ffa828` | charge, flash, burst, pillar, ring, aura, shake, cracks*, summon*, hero(wings)*, lift, rays, field |
| Leonidas | M1 | M1 string | M1_WEAPON | light | rock | `#e1143c` `#d68436` `#ffa828` | slash, burst, ring, shake |
| Leonidas | Awaken | The Stone Lion of Thermopylae | AWAKEN | light | rock | `#e1143c` `#d68436` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(lion)*, lift, rays, field |
| Joan of Arc | Z | Jhesus Maria | SWEEP_ARC | light | petal | `#f6f6ff` `#ffc440` `#549aff` | slash, burst |
| Joan of Arc | X | All Is Yours, Go In! | LUNGE_DASH | light | star | `#f6f6ff` `#3c82ff` `#ffc440` | burst, trail, slash, flash* |
| Joan of Arc | C | The Bolt at Les Tourelles | POWER_SURGE | nature | drop | `#fbd88c` `#549aff` `#f8f8ff` | charge, burst, ring, pillar, aura |
| Joan of Arc | V | The Bells of Orleans | PLANT_SIGIL | nature | petal | `#ffc440` `#549aff` `#f8f8ff` | charge, zone, pillar, burst, ring* |
| Joan of Arc | F | Crowned at Reims | ULT_GROUND | light | shard | `#1e50e6` `#e11446` `#ffc440` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, beam*, hero(vine)*, lift, rays, field |
| Joan of Arc | M1 | M1 string | M1_WEAPON | nature | petal | `#f6f6ff` `#ffc440` `#549aff` | slash, burst, ring, shake |
| Joan of Arc | Awaken | The Heart That Would Not Burn | AWAKEN | fire | ember | `#f6f6ff` `#ffc440` `#549aff` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Tesla | Z | War of the Currents | PALM_BLAST | lightning | bolt | `#1ee6ff` `#a050ff` `#ffa828` | charge, burst, projectile, lightning*, cracks* |
| Tesla | X | Earthquake Machine | GROUND_POUND | lightning | spark | `#dcb650` `#1ee6ff` `#a050ff` | charge, ring, cracks, debris, burst, shake |
| Tesla | C | Rotating Magnetic Field | PLANT_SIGIL | light | star | `#1ee6ff` `#a050ff` `#ffa828` | charge, zone, pillar, burst, ring*, cyclone* |
| Tesla | V | World Wireless System | EARTH_RAISE | lightning | spark | `#e0a487` `#6c8cff` `#1ee6ff` | spikes, debris, ring, shake, pillar*, zone*, hero(tower)* |
| Tesla | F | Teleforce | ULT_ASCEND | light | shard | `#1ee6ff` `#a050ff` `#ffa828` | charge, darken, flash, ring, burst, shake, pillar, beam*, tether*, hero(dragon)*, lift, rays, field |
| Tesla | M1 | M1 string | M1_STRIKE | lightning | bolt | `#1ee6ff` `#a050ff` `#ffa828` | burst, ring, shake |
| Tesla | Awaken | The White Pigeon's Light | AWAKEN | lightning | bolt | `#f6f6ff` `#1ee6ff` `#a050ff` | charge, flash, pillar, ring, burst, aura, shake, hero(dove)*, lift, rays, field |
| Archimedes | Z | Dos Moi Pou Sto | RISING_LAUNCH | earth | drop | `#d68436` `#ffc440` `#f6f6ff` | slash, pillar, ring, beam* |
| Archimedes | X | The Iron Hand | GRAB_HAUL | shadow | smoke | `#d68436` `#ffc440` `#f6f6ff` | charge, tether, burst, ring, hero(claw)* |
| Archimedes | C | Noli Turbare Circulos Meos | PLANT_SIGIL | arcane | glyph | `#ffc440` `#f6f6ff` `#ffa828` | charge, zone, pillar, burst, cyclone*, flash*, hero(sigil)* |
| Archimedes | V | Mirrors of Syracuse | TWIN_BEAM | light | star | `#d68436` `#fbd88c` `#ffc236` | charge, beam, burst, shake |
| Archimedes | F | Move the Earth | ULT_GROUND | earth | dust | `#ffc440` `#f6f6ff` `#ffa828` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(sun)*, lift, rays, field |
| Archimedes | M1 | M1 string | M1_WEAPON | earth | drop | `#d68436` `#ffc440` `#f6f6ff` | slash, burst, ring, shake |
| Archimedes | Awaken | The Sphere and the Cylinder | AWAKEN | light | drop | `#ffc440` `#f6f6ff` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Boudica | Z | The Hare from Her Cloak | SUMMON_COMMAND | fire | ember | `#3c82ff` `#ff821e` `#ffa828` | charge, summon, burst, ring, hero(boar)* |
| Boudica | X | Tribe After Tribe | MOUNT_CHARGE | fire | ember | `#3c72eb` `#ff821e` `#ffc440` | burst, trail, hero(horse)* |
| Boudica | C | Andraste's Grove | EARTH_RAISE | nature | dust | `#3c72eb` `#ff821e` `#ffa828` | spikes, debris, ring, shake, hero(boar)* |
| Boudica | V | Londinium Burns | HURL_OVERHEAD | fire | ember | `#ff821e` `#3c82ff` `#ffa828` | charge, projectile, ring, summon* |
| Boudica | F | Win or Perish | TRANSFORM_BURST | fire | ember | `#ff821e` `#3c72eb` `#ffc440` | charge, flash, burst, pillar, ring, aura, shake, cyclone*, zone*, hero(sun)*, lift, rays, field |
| Boudica | M1 | M1 string | M1_WEAPON | fire | ember | `#3c82ff` `#ff821e` `#ffa828` | slash, burst, ring, shake |
| Boudica | Awaken | Andraste Answers | AWAKEN | fire | ember | `#ff821e` `#ffc440` `#f6f6ff` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Sun Tzu | Z | Feign Inability | COUNTER_GUARD | mist | smoke | `#f02828` `#28c882` `#ffa828` | shield, slash, burst, flash |
| Sun Tzu | X | Fall Like a Thunderbolt | LUNGE_DASH | lightning | bolt | `#28c882` `#ffa828` `#94e4c0` | burst, trail, slash, lightning* |
| Sun Tzu | C | Half Across the River | PLANT_SIGIL | shadow | ink | `#28c882` `#ffa828` `#94e4c0` | charge, zone, pillar, burst, tether*, ring*, hero(wave)* |
| Sun Tzu | V | Gongs, Drums, Banners and Flags | SKY_CALL | shadow | ink | `#28c882` `#ffa828` `#94e4c0` | charge, pillar, ring, burst, shake, cracks*, hero(arrows)* |
| Sun Tzu | F | The Thirteen Chapters | ULT_GROUND | light | ink | `#28c882` `#ffa828` `#94e4c0` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(wall)*, lift, rays, field |
| Sun Tzu | M1 | M1 string | M1_STRIKE | shadow | smoke | `#f02828` `#28c882` `#ffa828` | burst, ring, shake |
| Sun Tzu | Awaken | The Fall of Ying | AWAKEN | mist | smoke | `#28c882` `#ffa828` `#94e4c0` | charge, flash, pillar, ring, burst, aura, shake, hero(sigil)*, lift, rays, field |
| Hannibal | Z | Surus | SUMMON_COMMAND | ice | snow | `#d0a8f5` `#ffc440` `#e8f4ff` | charge, summon, burst, ring, hero(colossus)* |
| Hannibal | X | Torches on the Horns | SUMMON_COMMAND | ice | ember | `#d0a8f5` `#ff821e` `#e8f4ff` | charge, summon, burst, ring, hero(ox)* |
| Hannibal | C | Find a Way or Make One | LUNGE_DASH | ice | shard | `#e8f4ff` `#9632e6` `#ffa828` | burst, trail, slash, hero(wall)* |
| Hannibal | V | Cannae | PLANT_SIGIL | wind | feather | `#9632e6` `#f6f6ff` `#d68436` | charge, zone, pillar, burst, summon*, slash*, hero(horse)* |
| Hannibal | F | Hannibal at the Gates | TRANSFORM_BURST | fire | shard | `#e8f4ff` `#9632e6` `#ffc440` | charge, flash, burst, pillar, ring, aura, shake, cracks*, hero(elephant)*, lift, rays, field |
| Hannibal | M1 | M1 string | M1_WEAPON | ice | snow | `#d0a8f5` `#ffc440` `#e8f4ff` | slash, burst, ring, shake |
| Hannibal | Awaken | The Oath at the Altar | AWAKEN | ice | snow | `#9632e6` `#f6f6ff` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Spartacus | Z | Shackles of Capua | POWER_SURGE | nature | spark | `#ff862a` `#ffa828` `#ffc294` | charge, burst, ring, pillar, aura, hero(sun)* |
| Spartacus | X | Kitchen Knives and Spits | HURL_OVERHEAD | nature | spark | `#ff821e` `#ffa828` `#ffc08e` | charge, projectile, ring, flash* |
| Spartacus | C | Vines of Vesuvius | GRAB_HAUL | nature | leaf | `#46dc64` `#ff821e` `#ffa828` | charge, tether, burst, ring, hero(tree)* |
| Spartacus | V | The Fasces of Varinius | GROUND_POUND | nature | spark | `#e1143c` `#d68436` `#ffa828` | charge, ring, cracks, debris, burst, shake, cyclone* |
| Spartacus | F | The Charge at the Silarus | ULT_GROUND | light | spark | `#ff821e` `#ffa828` `#ffc08e` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, tether*, hero(chains)*, lift, rays, field |
| Spartacus | M1 | M1 string | M1_WEAPON | nature | spark | `#ff862a` `#ffa828` `#ffc294` | slash, burst, ring, shake |
| Spartacus | Awaken | The Army of the Unchained | AWAKEN | nature | spark | `#ff821e` `#ffa828` `#ffc08e` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Nzinga | Z | The Seat at Luanda | EARTH_RAISE | water | rock | `#00beaf` `#ffc440` `#f02828` | spikes, debris, ring, shake |
| Nzinga | X | Two Axes, One River | HURL_OVERHEAD | water | star | `#ffc440` `#00beaf` `#ffa828` | charge, projectile, ring, cyclone*, tether* |
| Nzinga | C | A Mat for the Governor | GRAB_HAUL | earth | drop | `#ffc440` `#00beaf` `#ffa828` | charge, tether, burst, ring, cracks* |
| Nzinga | V | Kindonga Islands | PLANT_SIGIL | water | drop | `#00beaf` `#ffc440` `#ffa828` | charge, zone, pillar, burst, ring*, hero(crown)* |
| Nzinga | F | Queen of Ndongo and Matamba | ULT_GROUND | light | rock | `#99c26c` `#ffc440` `#00beaf` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(axe)*, lift, rays, field |
| Nzinga | M1 | M1 string | M1_WEAPON | water | rock | `#00beaf` `#ffc440` `#f02828` | slash, burst, ring, shake |
| Nzinga | Awaken | Ngola of Two Kingdoms | AWAKEN | water | rock | `#ffc440` `#00beaf` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| Alexander | Z | Gordian Cut | RISING_LAUNCH | earth | rock | `#d68436` `#ffc440` `#e1143c` | slash, pillar, ring, cracks*, tether* |
| Alexander | X | Ox-Head's Charge | MOUNT_CHARGE | shadow (inv.) | ink | `#e1143c` `#d68436` `#ffa828` | burst, trail |
| Alexander | C | Barley-Meal City | PLANT_SIGIL | light | star | `#ffdc8c` `#f6f6ff` `#ffc440` | charge, zone, pillar, burst, cyclone*, hero(eagle)* |
| Alexander | V | The Gap at Gaugamela | LUNGE_DASH | fire | ember | `#ffcd5d` `#da5738` `#ffa828` | burst, trail, slash, summon*, cracks*, hero(army)* |
| Alexander | F | To the Strongest | ULT_GROUND | light | star | `#d68436` `#e1143c` `#ffc440` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, beam*, summon*, hero(army)*, lift, rays, field |
| Alexander | M1 | M1 string | M1_WEAPON | light | ink | `#d68436` `#ffc440` `#e1143c` | slash, burst, ring, shake |
| Alexander | Awaken | Lord of Asia | AWAKEN | light | ink | `#9632e6` `#e1143c` `#d68436` | charge, flash, pillar, ring, burst, aura, shake, hero(lion)*, lift, rays, field |
| Cleopatra | Z | Rolled in the Bedroll | LUNGE_DASH | nature | dust | `#a99a80` `#ffc440` `#285ae1` | burst, trail, slash |
| Cleopatra | X | Basket of Figs | HURL_OVERHEAD | light | shard | `#9632e6` `#1ed26e` `#285ae1` | charge, projectile, ring, zone* |
| Cleopatra | C | Pearl in Vinegar | POWER_SURGE | light | note | `#f6f6ff` `#ffc440` `#285ae1` | charge, burst, ring, pillar, aura, hero(stars)* |
| Cleopatra | V | Purple Sails at Tarsus | SUMMON_COMMAND | light | smoke | `#ffc440` `#9632e6` `#cdd6e6` | charge, summon, burst, ring |
| Cleopatra | F | Queen of Kings | TRANSFORM_BURST | shadow | petal | `#a99a80` `#ffc440` `#285ae1` | charge, flash, burst, pillar, ring, aura, shake, tether*, hero(crown)*, lift, rays, field |
| Cleopatra | M1 | M1 string | M1_STRIKE | light | dust | `#a99a80` `#ffc440` `#285ae1` | burst, ring, shake |
| Cleopatra | Awaken | Descended of So Many Kings | AWAKEN | light | dust | `#ffc440` `#285ae1` `#9632e6` | charge, flash, pillar, ring, burst, aura, shake, hero(eagle)*, lift, rays, field |
| Rasputin | Z | Cakes and Madeira | PALM_BLAST | ice | drop | `#ff82c8` `#a050ff` `#00beaf` | charge, burst, projectile, cyclone* |
| Rasputin | X | The Torn Epaulette | GRAB_HAUL | ice | snow | `#ffc852` `#a050ff` `#00beaf` | charge, tether, burst, ring, hero(hand)* |
| Rasputin | C | Hole in the Ice | FLASH_STEP | shadow | drop | `#00beaf` `#a050ff` `#ffc852` | burst, trail, slash, cracks*, pillar*, hero(tower)* |
| Rasputin | V | Letter to the Tsar | WAR_CRY | ice | shard | `#a050ff` `#00beaf` `#ffc852` | ring, aura, shake, cyclone* |
| Rasputin | F | The Raised Hand | ULT_GROUND | shadow | shard | `#00beaf` `#ae6aff` `#ffc852` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(hand)*, lift, rays, field |
| Rasputin | M1 | M1 string | M1_WEAPON | ice | drop | `#ff82c8` `#a050ff` `#00beaf` | slash, burst, ring, shake |
| Rasputin | Awaken | The Fourth Death | AWAKEN | fire (inv.) | snow | `#00beaf` `#a050ff` `#ffc852` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Houdini | Z | Bess on the Trunk | FLASH_STEP | mist | smoke | `#dcb650` `#f02828` `#c8a0ff` | burst, trail, slash, tether*, hero(chains)* |
| Houdini | X | The Mirror Cuffs | HURL_OVERHEAD | mist | smoke | `#cdd6e6` `#ffc440` `#f02828` | charge, projectile, ring, cyclone*, slash*, hero(chains)* |
| Houdini | C | Walking Through a Brick Wall | EARTH_RAISE | mist | rock | `#f02828` `#c8a0ff` `#ffc440` | spikes, debris, ring, shake |
| Houdini | V | Overboard Box | SKY_CALL | water | drop | `#f6f6ff` `#c8a0ff` `#ffc440` | charge, pillar, ring, burst, shake, hero(tree)* |
| Houdini | F | Rosabelle, Believe | ULT_GROUND | mist | smoke | `#f02828` `#ffc440` `#c8a0ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(ghosts)*, lift, rays, field |
| Houdini | M1 | M1 string | M1_STRIKE | mist | smoke | `#dcb650` `#f02828` `#c8a0ff` | burst, ring, shake |
| Houdini | Awaken | The Handcuff King | AWAKEN | light | leaf | `#ffc440` `#c8a0ff` `#f02828` | charge, flash, pillar, ring, burst, aura, shake, hero(chains)*, lift, rays, field |
| Leonardo | Z | Thirty-Three Barrels | SUMMON_COMMAND | mist | ink | `#dcb650` `#a57046` `#3c82ff` | charge, summon, burst, ring |
| Leonardo | X | Carro Armato | CYCLONE_SPIN | mist | smoke | `#dcb650` `#a57046` `#3c82ff` | cyclone, slash, ring*, hero(tree)* |
| Leonardo | C | Ornithopter | LEAP_SLAM | shadow | card | `#dcb650` `#fff4cd` `#a57046` | trail, ring, cracks, debris, burst, shake |
| Leonardo | V | Balestra Gigante | PLANT_SIGIL | shadow | bolt | `#dcb650` `#a57046` `#3c82ff` | charge, zone, pillar, burst, lightning*, hero(tree)* |
| Leonardo | F | Lion of Lilies | TRANSFORM_BURST | arcane | petal | `#dcb650` `#d26e37` `#f6f6ff` | charge, flash, burst, pillar, ring, aura, shake, zone*, cyclone*, hero(sigil)*, lift, rays, field |
| Leonardo | M1 | M1 string | M1_STRIKE | arcane | ink | `#dcb650` `#a57046` `#3c82ff` | burst, ring, shake |
| Leonardo | Awaken | The Vitruvian Man | AWAKEN | shadow | ink | `#ffc440` `#a57046` `#3c82ff` | charge, flash, pillar, ring, burst, aura, shake, hero(sigil)*, lift, rays, field |
| Galileo | Z | Starry Messenger | PALM_BLAST | sound | shard | `#ff821e` `#967660` `#5a3ce6` | charge, burst, projectile, cyclone*, ring*, hero(moon)* |
| Galileo | X | Pendulum of Pisa | SWEEP_ARC | lightning | spark | `#5a3ce6` `#fff4cd` `#d68436` | slash, burst, tether*, ring* |
| Galileo | C | Inclined Plane | LUNGE_DASH | light | star | `#5a3ce6` `#dcb650` `#ffa828` | burst, trail, slash |
| Galileo | V | Projecting the Sun | SKY_CALL | shadow | spark | `#dcb650` `#fbd88c` `#5a3ce6` | charge, pillar, ring, burst, shake |
| Galileo | F | Jupiter Descends | ULT_GROUND | light | star | `#ffb064` `#5a3ce6` `#ffa828` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(moon)*, lift, rays, field |
| Galileo | M1 | M1 string | M1_WEAPON | light | shard | `#ff821e` `#967660` `#5a3ce6` | slash, burst, ring, shake |
| Galileo | Awaken | The Sun at the Center | AWAKEN | light | star | `#4432b6` `#ffb064` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(sun)*, lift, rays, field |
| Ada Lovelace | Z | Jacquard Cards | PALM_BLAST | arcane | card | `#fffae4` `#ffc440` `#46b996` | charge, burst, projectile, summon*, pillar*, hero(tower)* |
| Ada Lovelace | X | Flyology | LEAP_SLAM | mist | card | `#fff4cd` `#dcb650` `#46b996` | trail, ring, cracks, debris, burst, shake, tether*, hero(horse)* |
| Ada Lovelace | C | No Pretensions to Originate | SWEEP_ARC | arcane | card | `#ffc440` `#fffae4` `#46b996` | slash, burst, tether*, cyclone* |
| Ada Lovelace | V | Twenty-Four Thousand Cards | SKY_CALL | arcane | card | `#fffae4` `#ffc440` `#46b996` | charge, pillar, ring, burst, shake, cyclone*, tether* |
| Ada Lovelace | F | Note G | ULT_GROUND | arcane | card | `#ffc440` `#fffae4` `#46b996` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, tether*, summon*, hero(stars)*, lift, rays, field |
| Ada Lovelace | M1 | M1 string | M1_STRIKE | arcane | card | `#fffae4` `#ffc440` `#46b996` | burst, ring, shake |
| Ada Lovelace | Awaken | The Engine That Was Built | AWAKEN | arcane | card | `#ffc440` `#fffae4` `#46b996` | charge, flash, pillar, ring, burst, aura, shake, hero(gear)*, lift, rays, field |
| Mansa Musa | Z | The Atlas Nugget | HURL_OVERHEAD | earth | dust | `#ffc440` `#d28c28` `#5a3ce6` | charge, projectile, ring, cyclone* |
| Mansa Musa | X | Staffs of Gold Before Him | FLASH_STEP | light | star | `#5a3ce6` `#ffc440` `#d28c28` | burst, trail, slash |
| Mansa Musa | C | The Cairo Market | RISING_LAUNCH | wealth | coin | `#f02828` `#ffc440` `#d28c28` | slash, pillar, ring, cyclone*, hero(sigil)* |
| Mansa Musa | V | The Caravan Circles the King | SUMMON_COMMAND | wealth | dust | `#ffc440` `#5a3ce6` `#d28c28` | charge, summon, burst, ring, hero(gear)* |
| Mansa Musa | F | Twelve Years of Cheap Gold | ULT_ASCEND | wealth | coin | `#ffc440` `#d28c28` `#5a3ce6` | charge, darken, flash, ring, burst, shake, pillar, hero(coins)*, lift, rays, field |
| Mansa Musa | M1 | M1 string | M1_WEAPON | wealth | dust | `#ffc440` `#d28c28` `#5a3ce6` | slash, burst, ring, shake |
| Mansa Musa | Awaken | The King on the Catalan Atlas | AWAKEN | light | dust | `#ffc440` `#d28c28` `#5a3ce6` | charge, flash, pillar, ring, burst, aura, shake, hero(hand)*, lift, rays, field |
| Ching Shih | Z | Bow Chaser | PALM_BLAST | wind | feather | `#f02828` `#28c882` `#d28c28` | charge, burst, projectile, summon*, flash*, hero(chains)* |
| Ching Shih | X | Grapnels from the Rail | GRAB_HAUL | water | drop | `#f02828` `#28c882` `#d28c28` | charge, tether, burst, ring |
| Ching Shih | C | Taken for Ransom | GRAB_HAUL | fire | ember | `#f02828` `#28c882` `#d28c28` | charge, tether, burst, ring, summon* |
| Ching Shih | V | Battle of the Tiger's Mouth | SUMMON_COMMAND | fire | ember | `#f02828` `#28c882` `#9698a5` | charge, summon, burst, ring, hero(wave)* |
| Ching Shih | F | Six Flags of the Confederation | ULT_GROUND | water | smoke | `#f02828` `#28c882` `#d28c28` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, summon*, hero(wave)*, lift, rays, field |
| Ching Shih | M1 | M1 string | M1_WEAPON | water | drop | `#f02828` `#28c882` `#d28c28` | slash, burst, ring, shake |
| Ching Shih | Awaken | Retired Undefeated | AWAKEN | fire | drop | `#ffc440` `#f02828` `#28c882` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Tomoe Gozen | Z | Kabura-ya | PALM_BLAST | nature | leaf | `#f02828` `#cdd6e6` `#ffa828` | charge, burst, projectile, hero(eagle)* |
| Tomoe Gozen | X | Down the Steepest Slope | MOUNT_CHARGE | nature (inv.) | petal | `#e1143c` `#ffb4c8` `#ffa828` | burst, trail, hero(horse)* |
| Tomoe Gozen | C | Against the Saddle | GRAB_HAUL | nature | petal | `#e1143c` `#ffb4c8` `#ffa828` | charge, tether, burst, ring, flash*, summon* |
| Tomoe Gozen | V | Ikki Tosen | WAR_CRY | lightning | petal | `#e1143c` `#cdd6e6` `#ffa828` | ring, aura, shake, cyclone*, slash* |
| Tomoe Gozen | F | The Charge at Awazu | ULT_GROUND | lightning | petal | `#e1143c` `#cdd6e6` `#ffa828` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, summon*, slash*, hero(army)*, lift, rays, field |
| Tomoe Gozen | M1 | M1 string | M1_WEAPON | nature | leaf | `#f02828` `#cdd6e6` `#ffa828` | slash, burst, ring, shake |
| Tomoe Gozen | Awaken | The Pine Grove at Awazu | AWAKEN | shadow | petal | `#f6f6ff` `#e1143c` `#ffb4c8` | charge, flash, pillar, ring, burst, aura, shake, hero(horse)*, lift, rays, field |
| The Tortoise | Z | Plod On | GROUND_POUND | light | dust | `#28c882` `#ffc440` `#76a4f5` | charge, ring, cracks, debris, burst, shake |
| The Tortoise | X | The Fox Drops the Flag | SUMMON_COMMAND | nature | dust | `#cdd6e6` `#f5c658` `#28c882` | charge, summon, burst, ring, hero(fox)* |
| The Tortoise | C | Never Once Stopped | LEAP_SLAM | nature | dust | `#f5c658` `#28c882` `#76a4f5` | trail, ring, cracks, debris, burst, shake |
| The Tortoise | V | The Hare Wakes Too Late | EARTH_RAISE | earth | star | `#acb1bf` `#28c882` `#e6c87d` | spikes, debris, ring, shake, hero(tree)* |
| The Tortoise | F | The Winning Post | TRANSFORM_BURST | nature | leaf | `#28c882` `#ffc440` `#76a4f5` | charge, flash, burst, pillar, ring, aura, shake, summon*, tether*, hero(colossus)*, lift, rays, field |
| The Tortoise | M1 | M1 string | M1_STRIKE | nature | dust | `#28c882` `#ffc440` `#76a4f5` | burst, ring, shake |
| The Tortoise | Awaken | The One Who Won Slowly | AWAKEN | nature | dust | `#28c882` `#e6c87d` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| Icarus | Z | Leap from the Cretan Cliff | LEAP_SLAM | wind | feather | `#ffc236` `#f6f6ff` `#549aff` | trail, ring, cracks, debris, burst, shake, flash*, hero(swan)* |
| Icarus | X | Wax Softened by His Thumb | PALM_BLAST | earth | drop | `#ffd636` `#549aff` `#76a4f5` | charge, burst, projectile, cracks* |
| Icarus | C | Neither Sea Nor Sun | POWER_SURGE | nature | smoke | `#f6f6ff` `#3482ed` `#ff9a22` | charge, burst, ring, pillar, aura |
| Icarus | V | Drawn to the Open Sky | SKY_CALL | light | star | `#fbd88c` `#ffa828` `#549aff` | charge, pillar, ring, burst, shake |
| Icarus | F | The Wax Gives Way | ULT_ASCEND | fire | ember | `#f6f6ff` `#ff9a22` `#3482ed` | charge, darken, flash, ring, burst, shake, pillar, cyclone*, meteor*, hero(meteor)*, lift, rays, field |
| Icarus | M1 | M1 string | M1_STRIKE | fire | feather | `#ffc236` `#f6f6ff` `#549aff` | burst, ring, shake |
| Icarus | Awaken | The Boy Who Touched the Sun | AWAKEN | fire | feather | `#ffc440` `#549aff` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Big Bad Wolf | Z | I'll Huff | WAR_CRY | wind | rock | `#f6f6ff` `#868c9d` `#ffa828` | ring, aura, shake |
| The Big Bad Wolf | X | Down the Chimney | LEAP_SLAM | mist | smoke | `#868c9d` `#f6f6ff` `#ffa828` | trail, ring, cracks, debris, burst, shake, pillar*, hero(tower)* |
| The Big Bad Wolf | C | Little Pig, Let Me Come In | TWIN_BEAM | earth | dust | `#d0d0db` `#868c9d` `#ffa828` | charge, beam, burst, shake, hero(wolf)* |
| The Big Bad Wolf | V | All the Better to Eat You With | GRAB_HAUL | wind | dust | `#ffa828` `#9698a5` `#f6f6ff` | charge, tether, burst, ring, hero(wolf)* |
| The Big Bad Wolf | F | Then I'll Blow Your House In | TRANSFORM_BURST | wind | rock | `#868c9d` `#f6f6ff` `#ffa828` | charge, flash, burst, pillar, ring, aura, shake, hero(wolf)*, lift, rays, field |
| The Big Bad Wolf | M1 | M1 string | M1_STRIKE | wind | rock | `#f6f6ff` `#868c9d` `#ffa828` | burst, ring, shake |
| The Big Bad Wolf | Awaken | The Wolf Who Blew Down Brick | AWAKEN | fire | dust | `#868c9d` `#f6f6ff` `#ffa828` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Monkey King | Z | The Needle Behind His Ear | PALM_BLAST | light | spark | `#ffc440` `#e1143c` `#ffba8c` | charge, burst, projectile, pillar*, hero(tower)* |
| The Monkey King | X | The Sea-Stilling Pillar | RISING_LAUNCH | water | drop | `#3c82ff` `#ffc440` `#ffba8c` | slash, pillar, ring, hero(dragon)* |
| The Monkey King | C | A Mouthful of Plucked Hairs | SUMMON_COMMAND | mist | smoke | `#ffc440` `#ffba8c` `#ff82c8` | charge, summon, burst, ring, cyclone*, hero(monkey)* |
| The Monkey King | V | A Hundred Thousand Heavenly Soldiers | CYCLONE_SPIN | light | smoke | `#ffc440` `#e1143c` `#ffba8c` | cyclone, slash, ring*, zone*, hero(tower)* |
| The Monkey King | F | The Great Sage Was Here | ULT_ASCEND | nature | ink | `#ffc440` `#ffba8c` `#ff82c8` | charge, darken, flash, ring, burst, shake, pillar, hero(tower)*, lift, rays, field |
| The Monkey King | M1 | M1 string | M1_WEAPON | light | spark | `#ffc440` `#e1143c` `#ffba8c` | slash, burst, ring, shake |
| The Monkey King | Awaken | Victorious Fighting Buddha | AWAKEN | fire | feather | `#ffc440` `#ffba8c` `#ff82c8` | charge, flash, pillar, ring, burst, aura, shake, hero(phoenix)*, lift, rays, field |
| The Boy Who Cried Wolf | Z | Cry from the Hilltop | WAR_CRY | shadow | smoke | `#f02828` `#f6f6ff` `#46dc64` | ring, aura, shake, hero(wolf)* |
| The Boy Who Cried Wolf | X | The Villagers Come Running | SUMMON_COMMAND | fire | ember | `#f02828` `#f6f6ff` `#46dc64` | charge, summon, burst, ring |
| The Boy Who Cried Wolf | C | This Time It's Real | PLANT_SIGIL | sound | smoke | `#e1143c` `#f6f6ff` `#46dc64` | charge, zone, pillar, burst, flash* |
| The Boy Who Cried Wolf | V | The Wolf Scatters the Flock | SUMMON_COMMAND | lightning | dust | `#f02828` `#f6f6ff` `#46dc64` | charge, summon, burst, ring, lightning*, flash*, hero(wolf)* |
| The Boy Who Cried Wolf | F | Nobody Came | ULT_GROUND | fire | smoke | `#e1143c` `#9698a5` `#f6f6ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(wolf)*, lift, rays, field |
| The Boy Who Cried Wolf | M1 | M1 string | M1_WEAPON | fire | smoke | `#f02828` `#f6f6ff` `#46dc64` | slash, burst, ring, shake |
| The Boy Who Cried Wolf | Awaken | The Warning Heard | AWAKEN | sound | smoke | `#f02828` `#f6f6ff` `#46dc64` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Baba Yaga | Z | Mortar, Pestle and Broom | MOUNT_CHARGE | earth | dust | `#46dc64` `#f6f6ff` `#965f32` | burst, trail |
| Baba Yaga | X | Three Pairs of Hands | SWEEP_ARC | nature | drop | `#9698a5` `#f6f6ff` `#46dc64` | slash, burst, hero(hand)* |
| Baba Yaga | C | The Skull Lantern | WAR_CRY | light | star | `#b0ecc1` `#46dc64` `#f6f6ff` | ring, aura, shake, beam* |
| Baba Yaga | V | Little Hut, Turn Around | SUMMON_COMMAND | light | star | `#ffe632` `#f6f6ff` `#46dc64` | charge, summon, burst, ring |
| Baba Yaga | F | My Bright Day, My Red Sun, My Dark Night | ULT_GROUND | light | ember | `#f6f6ff` `#f02828` `#46dc64` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(horse)*, lift, rays, field |
| Baba Yaga | M1 | M1 string | M1_WEAPON | light | dust | `#46dc64` `#f6f6ff` `#965f32` | slash, burst, ring, shake |
| Baba Yaga | Awaken | The Bone Mother | AWAKEN | light | dust | `#46dc64` `#f6f6ff` `#965f32` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Snow Queen | Z | A Splinter in the Eye | PALM_BLAST | ice | spark | `#cdd6e6` `#8ab4ff` `#3c82ff` | charge, burst, projectile, flash*, cracks* |
| The Snow Queen | X | The Great White Sleigh | MOUNT_CHARGE | ice | shard | `#f6f6ff` `#a050ff` `#3c82ff` | burst, trail, tether*, hero(swan)* |
| The Snow Queen | C | It Slipped and Shattered | POWER_SURGE | lightning | star | `#bba0f0` `#3c82ff` `#a050ff` | charge, burst, ring, pillar, aura, hero(hand)* |
| The Snow Queen | V | The Word Was Eternity | RISING_LAUNCH | ice | shard | `#3c82ff` `#a050ff` `#cdd6e6` | slash, pillar, ring |
| The Snow Queen | F | A Hundred Halls of Drifted Snow | ULT_GROUND | ice | snow | `#46dc64` `#a050ff` `#3c82ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, slash*, hero(wolf)*, lift, rays, field |
| The Snow Queen | M1 | M1 string | M1_STRIKE | ice | spark | `#cdd6e6` `#8ab4ff` `#3c82ff` | burst, ring, shake |
| The Snow Queen | Awaken | Queen of the Mirror of Reason | AWAKEN | ice | shard | `#3c82ff` `#a050ff` `#cdd6e6` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| The Headless Horseman | Z | Hurled from the Stirrups | HURL_OVERHEAD | shadow | ember | `#46dc64` `#ff821e` `#76a4f5` | charge, projectile, ring, slash*, summon* |
| The Headless Horseman | X | Gallop for the Church Bridge | MOUNT_CHARGE | shadow | smoke | `#46dc64` `#ff821e` `#76a4f5` | burst, trail |
| The Headless Horseman | C | Something Huge in the Gloom | WAR_CRY | shadow (inv.) | ember | `#46dc64` `#ff821e` `#76a4f5` | ring, aura, shake, summon* |
| The Headless Horseman | V | The Shattered Pumpkin | SUMMON_COMMAND | nature | ember | `#ff821e` `#46dc64` `#76a4f5` | charge, summon, burst, ring, cracks* |
| The Headless Horseman | F | Every Night He Rides | TRANSFORM_BURST | shadow (inv.) | smoke | `#46dc64` `#ff821e` `#76a4f5` | charge, flash, burst, pillar, ring, aura, shake, zone*, hero(horse)*, lift, rays, field |
| The Headless Horseman | M1 | M1 string | M1_WEAPON | shadow | ember | `#46dc64` `#ff821e` `#76a4f5` | slash, burst, ring, shake |
| The Headless Horseman | Awaken | The Rider Without a Name | AWAKEN | fire (inv.) | leaf | `#46dc64` `#ff821e` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(horse)*, lift, rays, field |
| The Pied Piper | Z | Three Shrill Notes | PALM_BLAST | earth | glyph | `#ffcd5d` `#9698a5` `#76a4f5` | charge, burst, projectile, summon*, cracks* |
| The Pied Piper | X | The Children Followed, Skipping | WAR_CRY | light | star | `#f02828` `#ffe632` `#ffdc8c` | ring, aura, shake, tether* |
| The Pied Piper | C | Down into the Weser | SUMMON_COMMAND | water | note | `#9698a5` `#ffc440` `#3c82ff` | charge, summon, burst, ring, hero(wave)* |
| The Pied Piper | V | The Door in the Koppen Hill | EARTH_RAISE | light | rock | `#ffc440` `#9698a5` `#76a4f5` | spikes, debris, ring, shake, cracks* |
| The Pied Piper | F | The Day of Saints John and Paul | ULT_GROUND | water | drop | `#46dc64` `#f02828` `#ffc440` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(wave)*, lift, rays, field |
| The Pied Piper | M1 | M1 string | M1_WEAPON | water | glyph | `#ffcd5d` `#9698a5` `#76a4f5` | slash, burst, ring, shake |
| The Pied Piper | Awaken | The Piper Who Was Never Paid | AWAKEN | light | glyph | `#f99a2e` `#9698a5` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Rip Van Winkle | Z | Thunder Down the Hollow | PALM_BLAST | lightning | bolt | `#ffc440` `#b7bdcc` `#b95023` | charge, burst, projectile, lightning*, flash* |
| Rip Van Winkle | X | The Stranger's Keg | HURL_OVERHEAD | lightning | drop | `#ffa828` `#9698a5` `#b95023` | charge, projectile, ring |
| Rip Van Winkle | C | Asleep in the Glen | PLANT_SIGIL | nature | leaf | `#ffa828` `#f6f6ff` `#9698a5` | charge, zone, pillar, burst |
| Rip Van Winkle | V | Hudson's Crew at Ninepins | SUMMON_COMMAND | lightning | bolt | `#ffc440` `#9698a5` `#b95023` | charge, summon, burst, ring, lightning* |
| Rip Van Winkle | F | The Sign Over the Inn | ULT_GROUND | lightning | spark | `#f6f6ff` `#ffc440` `#9698a5` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(mountain)*, lift, rays, field |
| Rip Van Winkle | M1 | M1 string | M1_WEAPON | lightning | bolt | `#ffc440` `#b7bdcc` `#b95023` | slash, burst, ring, shake |
| Rip Van Winkle | Awaken | Patriarch of the Village | AWAKEN | mist | smoke | `#cdd6e6` `#ffa828` `#9698a5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Kitsune | Z | The Star Ball | HURL_OVERHEAD | light | star | `#f6f6ff` `#3c82ff` `#eb3c1e` | charge, projectile, ring, cyclone*, tether* |
| The Kitsune | X | The Lamps Go Out | POWER_SURGE | light | star | `#f4f2f3` `#ffc440` `#3c82ff` | charge, burst, ring, pillar, aura |
| The Kitsune | C | Rain from a Clear Sky | PLANT_SIGIL | water | drop | `#eb3c1e` `#3c82ff` `#ffc440` | charge, zone, pillar, burst, tether*, hero(fox)* |
| The Kitsune | V | The Killing Stone | SKY_CALL | earth (inv.) | rock | `#ffe632` `#a050ff` `#3c82ff` | charge, pillar, ring, burst, shake, tether* |
| The Kitsune | F | Golden Fur, White Face | TRANSFORM_BURST | light | ember | `#ffc440` `#f6f6ff` `#3c82ff` | charge, flash, burst, pillar, ring, aura, shake, hero(fox)*, lift, rays, field |
| The Kitsune | M1 | M1 string | M1_STRIKE | light | drop | `#f6f6ff` `#3c82ff` `#eb3c1e` | burst, ring, shake |
| The Kitsune | Awaken | Tenko, the Heavenly Fox | AWAKEN | light | star | `#ffc440` `#3c82ff` `#eb3c1e` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Little Match Girl | Z | Struck Against the Wall | SWEEP_ARC | shadow | spark | `#fa241e` `#ffc440` `#f4f7ff` | slash, burst, flash*, summon* |
| The Little Match Girl | X | The Great Iron Stove | TWIN_BEAM | light (inv.) | snow | `#dcb650` `#f0f8ff` `#f66632` | charge, beam, burst, shake |
| The Little Match Girl | C | The Goose with Knife and Fork | SUMMON_COMMAND | light | star | `#c08738` `#fa241e` `#ffc852` | charge, summon, burst, ring |
| The Little Match Girl | V | Candles That Became Stars | EARTH_RAISE | fire | ember | `#ffc440` `#f6f6ff` `#fa241e` | spikes, debris, ring, shake, hero(tree)* |
| The Little Match Girl | F | The Whole Bundle at Once | ULT_GROUND | ice | snow | `#ffae3e` `#f6f6ff` `#fa241e` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(hand)*, lift, rays, field |
| The Little Match Girl | M1 | M1 string | M1_STRIKE | ice | spark | `#fa241e` `#ffc440` `#f4f7ff` | burst, ring, shake |
| The Little Match Girl | Awaken | No Cold, No Hunger, No Fear | AWAKEN | light | snow | `#fa241e` `#ffc852` `#f4f7ff` | charge, flash, pillar, ring, burst, aura, shake, hero(halo)*, lift, rays, field |
| King Arthur | Z | Rightwise King Born | HURL_OVERHEAD | earth | smoke | `#ffc440` `#9698a5` `#f6f6ff` | charge, projectile, ring, cyclone*, slash* |
| King Arthur | X | Kneel, Rise a Knight | SWEEP_ARC | light | star | `#cdd6e6` `#ffc440` `#f02828` | slash, burst, flash*, ring*, hero(dragon)* |
| King Arthur | C | The Grail Comes to Camelot | SKY_CALL | light | star | `#fbd88c` `#f6f6ff` `#ffc440` | charge, pillar, ring, burst, shake, summon*, hero(tower)* |
| King Arthur | V | The Table with No Head | GROUND_POUND | light | glyph | `#ffc440` `#76a4f5` `#b9c3d2` | charge, ring, cracks, debris, burst, shake, slash*, hero(army)* |
| King Arthur | F | Thrice Brandished Above the Mere | ULT_GROUND | light | drop | `#f6f6ff` `#ffbc56` `#76a4f5` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, slash*, hero(tower)*, lift, rays, field |
| King Arthur | M1 | M1 string | M1_WEAPON | light | smoke | `#ffc440` `#9698a5` `#f6f6ff` | slash, burst, ring, shake |
| King Arthur | Awaken | Rex Quondam, Rexque Futurus | AWAKEN | nature | petal | `#cdd6e6` `#f02828` `#ffc236` | charge, flash, pillar, ring, burst, aura, shake, hero(dragon)*, lift, rays, field |
| Anansi | Z | Strings to Every Feast | GRAB_HAUL | mist | smoke | `#ffc440` `#a050ff` `#76a4f5` | charge, tether, burst, ring |
| Anansi | X | Osebo's Covered Pit | PALM_BLAST | nature | leaf | `#ffc440` `#a050ff` `#76a4f5` | charge, burst, projectile, tether*, cyclone* |
| Anansi | C | The Gum Doll and the Yam Bowl | PLANT_SIGIL | arcane | glyph | `#ffa828` `#a050ff` `#76a4f5` | charge, zone, pillar, burst, tether* |
| Anansi | V | Shelter in My Calabash | HURL_OVERHEAD | water | drop | `#608bdb` `#a050ff` `#ffc440` | charge, projectile, ring, cyclone* |
| Anansi | F | Nyame's Box of Stories | TRANSFORM_BURST | arcane | glyph | `#ffc440` `#a050ff` `#76a4f5` | charge, flash, burst, pillar, ring, aura, shake, hero(eye)*, lift, rays, field |
| Anansi | M1 | M1 string | M1_STRIKE | arcane | smoke | `#ffc440` `#a050ff` `#76a4f5` | burst, ring, shake |
| Anansi | Awaken | Anansesem | AWAKEN | arcane | card | `#a050ff` `#ffc440` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Scheherazade | Z | The Jinni in the Fisherman's Jar | HURL_OVERHEAD | mist | smoke | `#dcb650` `#a050ff` `#4432b6` | charge, projectile, ring, hero(sigil)* |
| Scheherazade | X | The Ebony Horse | MOUNT_CHARGE | shadow (inv.) | spark | `#ffc440` `#fffae4` `#2e58b1` | burst, trail, hero(horse)* |
| Scheherazade | C | Morning Overtook Her | COUNTER_GUARD | ice | ink | `#ffc440` `#4432b6` `#ff781e` | shield, slash, burst, flash, cyclone*, hero(eagle)* |
| Scheherazade | V | The Palace Built in a Night | EARTH_RAISE | earth | dust | `#ffc440` `#78beff` `#a050ff` | spikes, debris, ring, shake, zone*, hero(hand)* |
| Scheherazade | F | Dawn After the Thousand and First Night | ULT_GROUND | light (inv.) | ink | `#ffc440` `#ff9c92` `#4432b6` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(dove)*, lift, rays, field |
| Scheherazade | M1 | M1 string | M1_STRIKE | mist | smoke | `#dcb650` `#a050ff` `#4432b6` | burst, ring, shake |
| Scheherazade | Awaken | Queen of a Thousand and One Nights | AWAKEN | mist | smoke | `#5a3ce6` `#ff781e` `#ffc440` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| Medusa | Z | Turned at a Glance | WAR_CRY | light | snow | `#1ed26e` `#90eaa2` `#e8e6e1` | ring, aura, shake, flash*, zone* |
| Medusa | X | Every Strand a Serpent | GRAB_HAUL | arcane | glyph | `#1ed26e` `#f0f0f3` `#ffc440` | charge, tether, burst, ring, hero(serpent)* |
| Medusa | C | Golden Wings of the Gorgons | LEAP_SLAM | light | star | `#ffc440` `#90eaa2` `#46b996` | trail, ring, cracks, debris, burst, shake, hero(wings)* |
| Medusa | V | The Road of Statues | SWEEP_ARC | ice | snow | `#e8e6e1` `#b5ce4e` `#46b996` | slash, burst, cracks* |
| Medusa | F | Seen Only in the Mirrored Shield | TRANSFORM_BURST | light | snow | `#d68436` `#46dc64` `#e8e6e1` | charge, flash, burst, pillar, ring, aura, shake, hero(sword)*, lift, rays, field |
| Medusa | M1 | M1 string | M1_STRIKE | light | snow | `#1ed26e` `#90eaa2` `#e8e6e1` | burst, ring, shake |
| Medusa | Awaken | The Face on Every Shield | AWAKEN | light | snow | `#ffc440` `#d68436` `#1ed26e` | charge, flash, pillar, ring, burst, aura, shake, hero(serpent)*, lift, rays, field |
| Jack and the Beanstalk | Z | Right Up to the Sky | EARTH_RAISE | nature | leaf | `#46dc64` `#ffc440` `#6e7a91` | spikes, debris, ring, shake, cracks* |
| Jack and the Beanstalk | X | Bags of the Giant's Gold | HURL_OVERHEAD | wealth | coin | `#ffc440` `#46dc64` `#6e7a91` | charge, projectile, ring, pillar* |
| Jack and the Beanstalk | C | Under the Copper Lid | COUNTER_GUARD | light | star | `#d26e37` `#ffc440` `#46dc64` | shield, slash, burst, flash, ring* |
| Jack and the Beanstalk | V | Master! Master! | PLANT_SIGIL | sound | note | `#ffc440` `#46dc64` `#6e7a91` | charge, zone, pillar, burst, hero(storm)* |
| Jack and the Beanstalk | F | Give Me an Axe! | ULT_GROUND | nature | leaf | `#46dc64` `#e3e3e9` `#ffc440` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(storm)*, lift, rays, field |
| Jack and the Beanstalk | M1 | M1 string | M1_WEAPON | nature | leaf | `#46dc64` `#ffc440` `#6e7a91` | slash, burst, ring, shake |
| Jack and the Beanstalk | Awaken | Lord of the Castle in the Clouds | AWAKEN | nature | smoke | `#ffc440` `#46dc64` `#6e7a91` | charge, flash, pillar, ring, burst, aura, shake, hero(egg)*, lift, rays, field |
| Hansel and Gretel | Z | Hansel Took Her by the Hand | FLASH_STEP | earth | smoke | `#f6f6ff` `#ffa828` `#ff82c8` | burst, trail, slash |
| Hansel and Gretel | X | Pebbles Like Silver Coins | SUMMON_COMMAND | earth | star | `#f6f6ff` `#ffa828` `#ff82c8` | charge, summon, burst, ring, tether*, hero(chains)* |
| Hansel and Gretel | C | One at a Time on the White Duck | MOUNT_CHARGE | water | snow | `#f4f7ff` `#ff821e` `#ff82c8` | burst, trail, tether* |
| Hansel and Gretel | V | Nibble, Nibble, Little Mouse | EARTH_RAISE | ice | note | `#f7f7ff` `#ff82c8` `#ffa828` | spikes, debris, ring, shake, zone*, hero(eagle)* |
| Hansel and Gretel | F | The Iron Door Slams Shut | ULT_GROUND | earth (inv.) | smoke | `#ffa828` `#46dc64` `#ff82c8` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(moon)*, lift, rays, field |
| Hansel and Gretel | M1 | M1 string | M1_STRIKE | water | smoke | `#f6f6ff` `#ffa828` `#ff82c8` | burst, ring, shake |
| Hansel and Gretel | Awaken | Home with Pockets Full of Pearls | AWAKEN | earth | smoke | `#f0ece2` `#ffa828` `#ff82c8` | charge, flash, pillar, ring, burst, aura, shake, hero(moon)*, lift, rays, field |
| Rumpelstiltskin | Z | Whirr, Whirr, Whirr | PALM_BLAST | nature | leaf | `#ffe632` `#5a3ce6` `#76a4f5` | charge, burst, projectile, cyclone*, tether*, hero(gear)* |
| Rumpelstiltskin | X | A Bigger Room Every Night | HURL_OVERHEAD | nature | star | `#ffc440` `#5a3ce6` `#76a4f5` | charge, projectile, ring, flash*, hero(wall)* |
| Rumpelstiltskin | C | Give Me What You Promised | GRAB_HAUL | nature | card | `#ffc440` `#5a3ce6` `#76a4f5` | charge, tether, burst, ring |
| Rumpelstiltskin | V | By Morning, All Was Gold | EARTH_RAISE | fire | spark | `#ffc440` `#5a3ce6` `#76a4f5` | spikes, debris, ring, shake, tether*, flash*, hero(gear)* |
| Rumpelstiltskin | F | Little Does My Lady Dream | ULT_GROUND | fire | glyph | `#ffc440` `#5a3ce6` `#76a4f5` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(tree)*, lift, rays, field |
| Rumpelstiltskin | M1 | M1 string | M1_STRIKE | nature | leaf | `#ffe632` `#5a3ce6` `#76a4f5` | burst, ring, shake |
| Rumpelstiltskin | Awaken | The Name Nobody Guessed | AWAKEN | nature | leaf | `#ffc440` `#5a3ce6` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Frog Prince | Z | Plitsch, Platsch Up the Marble Stairs | LEAP_SLAM | light | leaf | `#fafaff` `#46dc64` `#ffc440` | trail, ring, cracks, debris, burst, shake, tether* |
| The Frog Prince | X | Her Favorite Plaything | HURL_OVERHEAD | light | star | `#ffc440` `#46dc64` `#fafaff` | charge, projectile, ring, slash*, hero(stars)* |
| The Frog Prince | C | Wait! Take Me With You! | GRAB_HAUL | light | spark | `#ff82c8` `#ffc440` `#9698a5` | charge, tether, burst, ring, cracks*, hero(crown)* |
| The Frog Prince | V | So Deep No One Could See the Bottom | PLANT_SIGIL | water | rock | `#3c82ff` `#ffc440` `#fafaff` | charge, zone, pillar, burst, ring*, hero(sigil)* |
| The Frog Prince | F | Henry, the Carriage Is Breaking! | TRANSFORM_BURST | light | star | `#f6f6ff` `#ffc440` `#9698a5` | charge, flash, burst, pillar, ring, aura, shake, tether*, cracks*, hero(horse)*, lift, rays, field |
| The Frog Prince | M1 | M1 string | M1_STRIKE | light | leaf | `#fafaff` `#46dc64` `#ffc440` | burst, ring, shake |
| The Frog Prince | Awaken | Home in the Carriage of Eight White Horses | AWAKEN | light | petal | `#ffc440` `#fafaff` `#46dc64` | charge, flash, pillar, ring, burst, aura, shake, hero(frog)*, lift, rays, field |
| Cinderella | Z | Lentils in the Ashes | SWEEP_ARC | light | smoke | `#9698a5` `#f6f6ff` `#76a4f5` | slash, burst, hero(dove)* |
| Cinderella | X | It Would Not Fit the Sisters | HURL_OVERHEAD | light | shard | `#3c82ff` `#325cc5` `#9698a5` | charge, projectile, ring, cyclone* |
| Cinderella | C | You Shall Go to the Ball! | TRANSFORM_BURST | nature | star | `#cdd6e6` `#ffc440` `#9698a5` | charge, flash, burst, pillar, ring, aura, shake, cyclone*, hero(horse)* |
| Cinderella | V | Twelve Strokes of the Palace Clock | PLANT_SIGIL | light | shard | `#cdd6e6` `#325cc5` `#9698a5` | charge, zone, pillar, burst, ring*, hero(clock)* |
| Cinderella | F | If the Slipper Fits | TRANSFORM_BURST | light | star | `#325cc5` `#9698a5` `#ffc440` | charge, flash, burst, pillar, ring, aura, shake, hero(sword)*, lift, rays, field |
| Cinderella | M1 | M1 string | M1_WEAPON | light | smoke | `#9698a5` `#f6f6ff` `#76a4f5` | slash, burst, ring, shake |
| Cinderella | Awaken | Kind as She Was Beautiful | AWAKEN | light | dust | `#cdd0d9` `#325cc5` `#9698a5` | charge, flash, pillar, ring, burst, aura, shake, hero(hand)*, lift, rays, field |
| Momotaro | Z | Donburako, Donburako | SWEEP_ARC | light | petal | `#ffba8c` `#f6f6ff` `#ff82c8` | slash, burst, tether*, cracks* |
| Momotaro | X | The Iron Gate of Onigashima | GROUND_POUND | light | star | `#ffbc56` `#ff82c8` `#76a4f5` | charge, ring, cracks, debris, burst, shake, slash*, flash*, hero(monkey)* |
| Momotaro | C | Strength of a Hundred | POWER_SURGE | nature | petal | `#ff98b0` `#7eb052` `#ffbc56` | charge, burst, ring, pillar, aura, meteor*, hero(meteor)* |
| Momotaro | V | The Ogre Chief Bows | SUMMON_COMMAND | wealth | drop | `#f6f6ff` `#ffc440` `#d26e37` | charge, summon, burst, ring, hero(monkey)* |
| Momotaro | F | Storming Onigashima | ULT_GROUND | light | ink | `#f6f6ff` `#ffba8c` `#d26e37` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, slash*, hero(sun)*, lift, rays, field |
| Momotaro | M1 | M1 string | M1_WEAPON | light | petal | `#ffba8c` `#f6f6ff` `#ff82c8` | slash, burst, ring, shake |
| Momotaro | Awaken | Home with the Ogres' Treasure | AWAKEN | wealth | coin | `#ff98b0` `#ffbc56` `#76a4f5` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| John Henry | Z | Twenty Pounds in Each Hand | CYCLONE_SPIN | light | spark | `#ff821e` `#6e9ced` `#b9c3d2` | cyclone, slash, ring*, cracks* |
| John Henry | X | Shaker, Hold That Steel | HURL_OVERHEAD | light | spark | `#b9c3d2` `#ff821e` `#6e9ced` | charge, projectile, ring, spikes*, pillar* |
| John Henry | C | The Steam Drill Busted | SWEEP_ARC | mist | smoke | `#dcb650` `#b9c3d2` `#f6f6ff` | slash, burst, summon*, cyclone*, hero(gear)* |
| John Henry | V | Through the Big Bend Mountain | GROUND_POUND | earth | drop | `#ff821e` `#3c82ff` `#b9c3d2` | charge, ring, cracks, debris, burst, shake, hero(mountain)* |
| John Henry | F | Fifteen Feet to the Drill's Nine | ULT_GROUND | light | smoke | `#ff821e` `#87a9e4` `#cdd6e6` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, summon*, hero(gear)*, lift, rays, field |
| John Henry | M1 | M1 string | M1_WEAPON | light | spark | `#ff821e` `#6e9ced` `#b9c3d2` | slash, burst, ring, shake |
| John Henry | Awaken | The Steel-Driving Legend | AWAKEN | light | spark | `#cdd6e6` `#ffc440` `#3c82ff` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Firebird | Z | Ivan Caught Only a Feather | PALM_BLAST | fire | feather | `#f66632` `#ffae3e` `#fffaeb` | charge, burst, projectile, meteor*, tether*, hero(meteor)* |
| The Firebird | X | Take the Bird, Not the Cage | HURL_OVERHEAD | fire | ember | `#ed3030` `#ffae3e` `#fffaeb` | charge, projectile, ring, hero(cage)* |
| The Firebird | C | Every Feather Flies Home | GRAB_HAUL | light | feather | `#e1143c` `#ffc440` `#fffaeb` | charge, tether, burst, ring, zone* |
| The Firebird | V | Dance of the Enchanted Court | CYCLONE_SPIN | fire | ember | `#e1143c` `#ffc440` `#fffaeb` | cyclone, slash, ring* |
| The Firebird | F | Lullaby for the Deathless Court | ULT_ASCEND | light | note | `#ffc440` `#ed3030` `#fffaeb` | charge, darken, flash, ring, burst, shake, pillar, cracks*, hero(egg)*, lift, rays, field |
| The Firebird | M1 | M1 string | M1_STRIKE | fire | feather | `#f66632` `#ffae3e` `#fffaeb` | burst, ring, shake |
| The Firebird | Awaken | Dawn over the Thrice-Tenth Kingdom | AWAKEN | light | feather | `#fffaeb` `#ed3030` `#ffae3e` | charge, flash, pillar, ring, burst, aura, shake, hero(eagle)*, lift, rays, field |
| The Thunder Sovereign | Z | Bolt for the Sun-Chariot | TWIN_BEAM | lightning | spark | `#fae2b3` `#8c61d3` `#ffc440` | charge, beam, burst, shake, cracks*, ring* |
| The Thunder Sovereign | X | Down from the High Summit | LEAP_SLAM | lightning | bolt | `#ffc440` `#a050ff` `#fae2b3` | trail, ring, cracks, debris, burst, shake, lightning* |
| The Thunder Sovereign | C | Three Hundred Stones | EARTH_RAISE | earth | rock | `#9698a5` `#a050ff` `#ffc440` | spikes, debris, ring, shake, lightning*, hero(colossus)* |
| The Thunder Sovereign | V | Mountain on the Storm-Giant | HURL_OVERHEAD | shadow | dust | `#9a7bc9` `#ff821e` `#ffc440` | charge, projectile, ring, hero(mountain)* |
| The Thunder Sovereign | F | Thunder That Ended the Titans | ULT_ASCEND | lightning | bolt | `#8c61d3` `#fae2b3` `#fbd88c` | charge, darken, flash, ring, burst, shake, pillar, lightning*, hero(crown)*, lift, rays, field |
| The Thunder Sovereign | M1 | M1 string | M1_STRIKE | lightning | spark | `#fae2b3` `#8c61d3` `#ffc440` | burst, ring, shake |
| The Thunder Sovereign | Awaken | Victor of the Titans | AWAKEN | lightning | bolt | `#ffc440` `#8c61d3` `#fae2b3` | charge, flash, pillar, ring, burst, aura, shake, hero(eagle)*, lift, rays, field |
| The One-Eyed Wanderer | Z | Thrown Over the Host | HURL_OVERHEAD | arcane | dust | `#9698a5` `#3c82ff` `#8ab4ff` | charge, projectile, ring |
| The One-Eyed Wanderer | X | Eight Hooves Over the Gate | MOUNT_CHARGE | nature | smoke | `#c0c1c9` `#3c82ff` `#fbd88c` | burst, trail, summon*, slash*, hero(horse)* |
| The One-Eyed Wanderer | C | Nine Nights on the Windy Tree | EARTH_RAISE | arcane | dust | `#3c82ff` `#9698a5` `#fbd88c` | spikes, debris, ring, shake, zone*, hero(sigil)* |
| The One-Eyed Wanderer | V | Choosers of the Slain | SKY_CALL | light | star | `#fbd88c` `#3c82ff` `#9698a5` | charge, pillar, ring, burst, shake, summon*, cyclone*, hero(army)* |
| The One-Eyed Wanderer | F | Song of the Eighteen Charms | ULT_GROUND | arcane | glyph | `#3c82ff` `#9698a5` `#fbd88c` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, meteor*, hero(arrows)*, lift, rays, field |
| The One-Eyed Wanderer | M1 | M1 string | M1_WEAPON | arcane | dust | `#9698a5` `#3c82ff` `#8ab4ff` | slash, burst, ring, shake |
| The One-Eyed Wanderer | Awaken | The Allfather on the High Seat | AWAKEN | arcane | star | `#3c82ff` `#9698a5` `#fbd88c` | charge, flash, pillar, ring, burst, aura, shake, hero(eagle)*, lift, rays, field |
| The Weigher of Hearts | Z | Feather of Truth | PALM_BLAST | shadow | feather | `#ffc440` `#285ae1` `#fbd88c` | charge, burst, projectile, cyclone*, zone*, hero(sigil)* |
| The Weigher of Hearts | X | Between the Gates of the Dead | EARTH_RAISE | earth (inv.) | dust | `#285ae1` `#ffc440` `#fbd88c` | spikes, debris, ring, shake |
| The Weigher of Hearts | C | The Forty-Two Judges | PLANT_SIGIL | shadow (inv.) | shard | `#ffc440` `#285ae1` `#fbd88c` | charge, zone, pillar, burst, hero(sigil)* |
| The Weigher of Hearts | V | Jaws of the Devourer | GRAB_HAUL | fire | ember | `#ffc440` `#285ae1` `#fbd88c` | charge, tether, burst, ring, hero(wolf)* |
| The Weigher of Hearts | F | Hall of Two Truths | TRANSFORM_BURST | shadow (inv.) | smoke | `#285ae1` `#ffc440` `#fbd88c` | charge, flash, burst, pillar, ring, aura, shake, hero(serpent)*, lift, rays, field |
| The Weigher of Hearts | M1 | M1 string | M1_STRIKE | shadow | feather | `#ffc440` `#285ae1` `#fbd88c` | burst, ring, shake |
| The Weigher of Hearts | Awaken | Guardian of the Scales | AWAKEN | shadow | feather | `#285ae1` `#ffc440` `#fbd88c` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The World Serpent | Z | The Ninth Step | PALM_BLAST | venom | drop | `#46dc64` `#2882d2` `#00beaf` | charge, burst, projectile, zone*, hero(sigil)* |
| The World Serpent | X | Cast into the Deep | LUNGE_DASH | light | shard | `#99c26c` `#3ab890` `#2882d2` | burst, trail, slash, ring*, hero(serpent)* |
| The World Serpent | C | The Giant-King's Grey Cat | COUNTER_GUARD | light | smoke | `#9698a5` `#3ab890` `#2882d2` | shield, slash, burst, flash, hero(fox)* |
| The World Serpent | V | Hooked on the Ox-Head | LEAP_SLAM | light | drop | `#00beaf` `#d68436` `#ffc440` | trail, ring, cracks, debris, burst, shake, pillar*, zone*, hero(tower)* |
| The World Serpent | F | Girdle of the World | TRANSFORM_BURST | water | drop | `#00beaf` `#ffc440` `#46dc64` | charge, flash, burst, pillar, ring, aura, shake, hero(serpent)*, lift, rays, field |
| The World Serpent | M1 | M1 string | M1_STRIKE | water | drop | `#46dc64` `#2882d2` `#00beaf` | burst, ring, shake |
| The World Serpent | Awaken | Risen at the World's End | AWAKEN | venom | shard | `#2ca3a3` `#ffc440` `#46dc64` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Broken Moon | Z | Light on the Lost Road | SKY_CALL | light | shard | `#e1e6f0` `#a050ff` `#fbd88c` | charge, pillar, ring, burst, shake, tether*, hero(tower)* |
| The Broken Moon | X | The Pieces Fell Upward | LEAP_SLAM | earth | dust | `#a050ff` `#cdd6e6` `#fbd88c` | trail, ring, cracks, debris, burst, shake, zone*, slash* |
| The Broken Moon | C | Turn Your Face | POWER_SURGE | earth | rock | `#cdd6e6` `#a050ff` `#fbd88c` | charge, burst, ring, pillar, aura |
| The Broken Moon | V | Belt of Broken Light | CYCLONE_SPIN | wind | star | `#cdd6e6` `#ff6496` `#a050ff` | cyclone, slash, hero(halo)* |
| The Broken Moon | F | The Night She Broke | ULT_GROUND | light | ember | `#f6f6ff` `#a050ff` `#fbd88c` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, beam*, hero(moon)*, lift, rays, field |
| The Broken Moon | M1 | M1 string | M1_STRIKE | earth | shard | `#e1e6f0` `#a050ff` `#fbd88c` | burst, ring, shake |
| The Broken Moon | Awaken | Whole for One Night | AWAKEN | earth | shard | `#cdd6e6` `#a050ff` `#fbd88c` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| The Fire-Thief | Z | The Ember in the Fennel | GRAB_HAUL | fire | ember | `#acc8ff` `#ff821e` `#46dc64` | charge, tether, burst, ring, hero(hand)* |
| The Fire-Thief | X | Down from the Hearth of Heaven | LUNGE_DASH | fire | ember | `#ff821e` `#acc8ff` `#ffc440` | burst, trail, slash, meteor*, tether*, hero(meteor)* |
| The Fire-Thief | C | Fire for the Clay-Born | PALM_BLAST | fire | ember | `#ff821e` `#3c82ff` `#f02828` | charge, burst, cone, slash*, ring* |
| The Fire-Thief | V | Chained on the Caucasus | EARTH_RAISE | fire | ember | `#9698a5` `#d68436` `#acc8ff` | spikes, debris, ring, shake, tether*, hero(phoenix)* |
| The Fire-Thief | F | Torch Lit at the Sun's Wheel | ULT_GROUND | fire | ember | `#ffc440` `#ff821e` `#acc8ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, cyclone*, hero(gear)*, lift, rays, field |
| The Fire-Thief | M1 | M1 string | M1_STRIKE | fire | ember | `#acc8ff` `#ff821e` `#46dc64` | burst, ring, shake |
| The Fire-Thief | Awaken | Unchained by the Hero's Arrow | AWAKEN | fire | rock | `#9698a5` `#ffc440` `#ff6e1e` | charge, flash, pillar, ring, burst, aura, shake, hero(chains)*, lift, rays, field |
| The Lord Below | Z | Six Seeds Eaten Below | PALM_BLAST | wealth | spark | `#b9193c` `#482772` `#1ed26e` | charge, burst, projectile |
| The Lord Below | X | Helm of the Unseen | FLASH_STEP | light | drop | `#d68436` `#1ed26e` `#482772` | burst, trail, slash |
| The Lord Below | C | The Narcissus Meadow | GRAB_HAUL | nature | petal | `#f6f6ff` `#a050ff` `#482772` | charge, tether, burst, ring |
| The Lord Below | V | The Earth Gaped Open | GROUND_POUND | shadow | drop | `#482772` `#f6f6ff` `#1ed26e` | charge, ring, cracks, debris, burst, shake, hero(horse)* |
| The Lord Below | F | Where the Five Rivers Meet | ULT_GROUND | shadow (inv.) | shard | `#f02828` `#c0876f` `#a050ff` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(sun)*, lift, rays, field |
| The Lord Below | M1 | M1 string | M1_WEAPON | shadow | spark | `#b9193c` `#482772` `#1ed26e` | slash, burst, ring, shake |
| The Lord Below | Awaken | King in the Halls of the Earth | AWAKEN | fire | snow | `#1ed26e` `#482772` `#b9193c` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| The Grey-Eyed Strategist | Z | She Guided the Spear Home | PALM_BLAST | arcane | glyph | `#cdd6e6` `#9698a5` `#d68436` | charge, burst, cone, tether*, flash*, hero(owl)* |
| The Grey-Eyed Strategist | X | The Sky Trembled at Her Birth | LUNGE_DASH | light | smoke | `#ffc440` `#d68436` `#cdd6e6` | burst, trail, slash, zone*, cracks* |
| The Grey-Eyed Strategist | C | The Polished Shield | COUNTER_GUARD | light | star | `#d68436` `#cdd6e6` `#9698a5` | shield, slash, burst, flash, summon* |
| The Grey-Eyed Strategist | V | The Horse Left at the Gates | SUMMON_COMMAND | light | star | `#d68436` `#828c32` `#cdd6e6` | charge, summon, burst, ring, hero(horse)* |
| The Grey-Eyed Strategist | F | Victory in Her Right Hand | ULT_GROUND | nature | leaf | `#fbd88c` `#ffc440` `#9698a5` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, slash*, hero(eagle)*, lift, rays, field |
| The Grey-Eyed Strategist | M1 | M1 string | M1_WEAPON | light | glyph | `#cdd6e6` `#9698a5` `#d68436` | slash, burst, ring, shake |
| The Grey-Eyed Strategist | Awaken | Guardian of the City | AWAKEN | nature | leaf | `#ffc440` `#828c32` `#9698a5` | charge, flash, pillar, ring, burst, aura, shake, hero(owl)*, lift, rays, field |
| The Smith of the Burning Mountain | Z | Struck on the Anvil | GROUND_POUND | fire | spark | `#fffaeb` `#ff821e` `#ffc440` | charge, ring, cracks, debris, burst, shake |
| The Smith of the Burning Mountain | X | A Whole Day Falling | LEAP_SLAM | fire | ember | `#ff821e` `#ffc440` `#f6f6ff` | trail, ring, cracks, debris, burst, shake, flash*, meteor*, hero(meteor)* |
| The Smith of the Burning Mountain | C | The Shield with the World on It | POWER_SURGE | water | spark | `#d68436` `#ffc440` `#3c82ff` | charge, burst, ring, pillar, aura, hero(stars)* |
| The Smith of the Burning Mountain | V | A Throne for the Queen of Heaven | PLANT_SIGIL | fire | ember | `#ffc440` `#d68436` `#f6f6ff` | charge, zone, pillar, burst, flash*, tether*, hero(lion)* |
| The Smith of the Burning Mountain | F | The Bronze Giant of Crete | ULT_GROUND | fire | rock | `#d68436` `#f02828` `#ffc440` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, hero(dragon)*, lift, rays, field |
| The Smith of the Burning Mountain | M1 | M1 string | M1_WEAPON | fire | spark | `#fffaeb` `#ff821e` `#ffc440` | slash, burst, ring, shake |
| The Smith of the Burning Mountain | Awaken | Brought Back to Heaven | AWAKEN | fire | spark | `#ffc440` `#ff821e` `#f6f6ff` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Feathered Serpent | Z | Sweeping the Road for the Rain | PALM_BLAST | wind | feather | `#28c882` `#3ce1cd` `#ffc440` | charge, burst, projectile, cyclone*, hero(serpent)* |
| The Feathered Serpent | X | Raft of Serpents | FLASH_STEP | wind | feather | `#28c882` `#ffc440` `#3ce1cd` | burst, trail, slash, hero(serpent)* |
| The Feathered Serpent | C | Bones from the Dead Land | WAR_CRY | earth | glyph | `#28c882` `#3ce1cd` `#ffc440` | ring, aura, shake, cracks* |
| The Feathered Serpent | V | The Pyre by the Eastern Sea | RISING_LAUNCH | fire | ember | `#3ce1cd` `#ffc440` `#fcde9d` | slash, pillar, ring, meteor*, hero(phoenix)* |
| The Feathered Serpent | F | The Promised Return | TRANSFORM_BURST | light | feather | `#28c882` `#3ce1cd` `#ffc440` | charge, flash, burst, pillar, ring, aura, shake, hero(serpent)*, lift, rays, field |
| The Feathered Serpent | M1 | M1 string | M1_STRIKE | fire | feather | `#28c882` `#3ce1cd` `#ffc440` | burst, ring, shake |
| The Feathered Serpent | Awaken | Dawn of the Fifth Sun | AWAKEN | fire | feather | `#28c882` `#ffc440` `#3ce1cd` | charge, flash, pillar, ring, burst, aura, shake, hero(avatar)*, lift, rays, field |
| The Shapeshifting Trickster | Z | Too Young to Swear | PALM_BLAST | ice | spark | `#46dc64` `#f6f6ff` `#ff821e` | charge, burst, projectile, cracks* |
| The Shapeshifting Trickster | X | Skin After Skin | TRANSFORM_BURST | fire | smoke | `#b5a63a` `#cdd6e6` `#9698a5` | charge, flash, burst, pillar, ring, aura, shake, hero(sigil)* |
| The Shapeshifting Trickster | C | Insults at the Sea-Giant's Feast | WAR_CRY | arcane | glyph | `#ff821e` `#9698a5` `#46dc64` | ring, aura, shake |
| The Shapeshifting Trickster | V | The Net He Wove | HURL_OVERHEAD | fire | dust | `#46dc64` `#ff821e` `#fbd88c` | charge, projectile, ring, tether*, flash* |
| The Shapeshifting Trickster | F | Bound Beneath the Serpent | ULT_GROUND | earth | rock | `#46dc64` `#b5a63a` `#ff821e` | charge, darken, flash, ring, burst, shake, zone, cracks, pillar, tether*, hero(serpent)*, lift, rays, field |
| The Shapeshifting Trickster | M1 | M1 string | M1_WEAPON | earth | spark | `#46dc64` `#f6f6ff` `#ff821e` | slash, burst, ring, shake |
| The Shapeshifting Trickster | Awaken | Unbound at the World's End | AWAKEN | fire | spark | `#46dc64` `#ff821e` `#fbd88c` | charge, flash, pillar, ring, burst, aura, shake, hero(chains)*, lift, rays, field |
| The Sun Who Sails | Z | Spear at the Prow | HURL_OVERHEAD | shadow | star | `#fbd88c` `#3472f3` `#ffc440` | charge, projectile, ring, tether* |
| The Sun Who Sails | X | Barque of Morning, Barque of Night | MOUNT_CHARGE | light | star | `#ffc440` `#1c40a2` `#ff821e` | burst, trail, tether*, hero(ox)* |
| The Sun Who Sails | C | The Eye Sent Forth | SUMMON_COMMAND | light | ember | `#ff821e` `#ffc440` `#3c82ff` | charge, summon, burst, ring, hero(sun)* |
| The Sun Who Sails | V | Knives in the Seventh Hour | EARTH_RAISE | light | dust | `#e6c87d` `#ff821e` `#3472f3` | spikes, debris, ring, shake, slash*, hero(serpent)* |
| The Sun Who Sails | F | Through the Twelve Gates | TRANSFORM_BURST | shadow | smoke | `#1c40a2` `#ffc440` `#ff821e` | charge, flash, burst, pillar, ring, aura, shake, hero(serpent)*, lift, rays, field |
| The Sun Who Sails | M1 | M1 string | M1_STRIKE | light | star | `#fbd88c` `#3472f3` `#ffc440` | burst, ring, shake |
| The Sun Who Sails | Awaken | Boat of a Million Years | AWAKEN | shadow | star | `#ffc440` `#285ae1` `#ff821e` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |
| ??? | Z | Emperor's Night | WAR_CRY | shadow (inv.) | smoke | `#f6f6ff` `#c4c8ff` `#9684ff` | ring, aura, shake, darken, zone* |
| ??? | X | The Door Behind the Stars | FLASH_STEP | shadow (inv.) | card | `#f6f6ff` `#c4c8ff` `#9684ff` | burst, trail, slash |
| ??? | C | Tithe of Light | GRAB_HAUL | shadow (inv.) | smoke | `#f6f6ff` `#c4c8ff` `#9684ff` | charge, tether, burst, ring, darken*, hero(hand)* |
| ??? | V | Every Lamp Goes Out | SKY_CALL | shadow (inv.) | star | `#f6f6ff` `#c4c8ff` `#9684ff` | charge, pillar, ring, burst, shake, darken* |
| ??? | F | The Eye Behind the Sky | ULT_ASCEND | shadow (inv.) | star | `#f6f6ff` `#c4c8ff` `#9684ff` | charge, darken, flash, ring, burst, shake, pillar, hero(eye)*, lift, rays, field |
| ??? | M1 | M1 string | M1_WEAPON | shadow (inv.) | card | `#f6f6ff` `#c4c8ff` `#9684ff` | slash, burst, ring, shake |
| ??? | Awaken | The Night Unmasked | AWAKEN | shadow (inv.) | star | `#f6f6ff` `#c4c8ff` `#9684ff` | charge, flash, pillar, ring, burst, aura, shake, hero(crown)*, lift, rays, field |

`*` = shape added because the ability's own description names it.
