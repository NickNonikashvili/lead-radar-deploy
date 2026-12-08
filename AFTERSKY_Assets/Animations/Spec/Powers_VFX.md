# Constellation powers: effects (v5)

Every ability's effects are written into its own choreography: each beat of the animation can carry effect cues (`FX(...)`), which become a marker on the clip plus a layer in the recipe. So the effects are staged with the motion: a gather cue on the wind-up, the burst on the hit, follow-ups on later hits, an aftermath during the held finish. Palette, element and motif per ability carry over from v3 (picked from the ability's own VFX description).

* **Recipes:** `Animations/Spec/Powers_VFX.json` and `Animations/Roblox/PowerVFXMap.lua` (generated).
* **Runtime:** `Animations/Roblox/PowerVFX.lua` plays a recipe on a DataAnimator track's markers. `Phase = "Release"` plays `ReleaseLayers` (the hold version: the same cues, 35% bigger), `Phase = "Charge"` loops the `Hold` layers until stopped.
* **Strike / Motion:** `PowerVFX.GetStrike(kit, key, hit, phase)` and `GetMotion(kit, key)` return what the hits do (shape, reach, knock, one time per hit window) and how the caster travels.
* **Regenerate:** `python3 _Source/animation/authoring/powers_v4_build.py`, then `json2luau.py`.

Effect types and their parameters: `_Source/animation/authoring/v4/V4_AUTHORING.md`.

| Kit | Key | Ability | Layers | Effects |
|---|---|---|---|---|
| Musashi | Z | Red Leaves Cut | 12 | charge, ring, slash, shake, burst, cone |
| Musashi | X | Spark from the Flint | 12 | charge, trail, burst, flash, shake, slash, ring |
| Musashi | C | Mountain-Sea Change | 7 | hero(sigil), ring, cracks, debris, burst, shake |
| Musashi | V | The Hanging Pine of Ichijoji | 18 | cracks, hero(pine), shake, tether, cone, trail, slash, burst |
| Musashi | F | The Oar at Ganryujima | 22 | darken, field, ring, summon, trail, burst, hero(oar), rays, lift, flash, pillar, cracks, debris, zone, shake |
| Musashi | C_Water | Mountain-Sea Change (Water) | 10 | hero(sigil), ring, trail, slash, burst |
| Musashi | C_Fire | Mountain-Sea Change (Fire) | 11 | hero(sigil), ring, slash, cyclone, burst |
| Musashi | C_Wind | Mountain-Sea Change (Wind) | 6 | hero(sigil), ring, cyclone, slash, cone, shake |
| Musashi | C_Void | Mountain-Sea Change (Void) | 7 | hero(sigil), ring, darken, slash, flash |
| Musashi | M1Hold | M1Hold | 2 | trail, slash |
| Musashi | CrossBlock | CrossBlock | 0 |  |
| Musashi | CrossCatch | CrossCatch | 3 | burst, flash, slash |
| Musashi | Ripen | Ripen | 2 | hero(sigil), ring |
| Musashi | RipenIdle | RipenIdle | 0 |  |
| Musashi | M1 | M1 string | 12 | slash, burst, shake |
| Musashi | Awaken | Reigando: The Way of the Void | 19 | darken, aura, hero(sigil), ring, lift, rays, flash, pillar, burst, shake, field |
| Leonidas | Z | Othismos | 15 | charge, ring, hero(army), trail, burst, shake, debris, flash |
| Leonidas | X | Molon Labe | 14 | zone, burst, charge, spikes, cone, flash, shake, slash, ring |
| Leonidas | C | Fight in the Shade | 14 | darken, hero(arrows), zone, shield, ring, burst, charge, projectile, hero(spear), shake |
| Leonidas | V | Spear, Sword, Bare Hands | 17 | charge, ring, slash, cone, burst, shake, hero(hand) |
| Leonidas | F | Go Tell the Spartans | 29 | darken, field, ring, burst, cyclone, flash, shake, cracks, hero(colossus), pillar, rays, lift, debris, slash, aura |
| Leonidas | M1 | M1 string | 9 | cone, burst, ring, shake |
| Leonidas | Awaken | The Stone Lion of Thermopylae | 17 | darken, aura, lift, charge, ring, flash, hero(lion), pillar, burst, shake, trail, debris |
| Joan of Arc | Z | Jhesus Maria | 12 | charge, rays, slash, burst, shake, tether, cyclone, ring |
| Joan of Arc | X | All Is Yours, Go In! | 11 | charge, trail, burst, flash, shake, slash, ring, aura |
| Joan of Arc | C | The Bolt at Les Tourelles | 11 | burst, charge, pillar, flash, ring, projectile, beam, shake |
| Joan of Arc | V | The Bells of Orleans | 18 | hero(halo), charge, zone, cracks, ring, burst, shake, flash |
| Joan of Arc | F | Crowned at Reims | 29 | darken, field, hero(sigil), ring, rays, lift, flash, pillar, cyclone, burst, aura, shake, zone |
| Joan of Arc | M1 | M1 string | 10 | cone, burst, slash, pillar, shake |
| Joan of Arc | Awaken | The Heart That Would Not Burn | 16 | darken, aura, pillar, charge, flash, hero(angel), burst, ring, shake, rays, cyclone |
| Tesla | Z | War of the Currents | 10 | lightning, charge, projectile, flash, shake, burst |
| Tesla | X | Earthquake Machine | 13 | charge, ring, cracks, burst, shake, spikes, debris, flash |
| Tesla | C | Rotating Magnetic Field | 11 | charge, hero(gear), zone, ring, cyclone, slash, lightning, burst, shake |
| Tesla | V | World Wireless System | 16 | zone, cracks, charge, hero(lattice), lightning, ring, shake, flash, burst |
| Tesla | F | Teleforce | 23 | darken, pillar, lift, field, charge, tether, hero(eye), beam, flash, shake, cracks, lightning, burst, ring |
| Tesla | M1 | M1 string | 12 | burst, lightning, cone, charge, flash, shake |
| Tesla | Awaken | The White Pigeon's Light | 16 | darken, charge, hero(dove), pillar, rays, flash, lightning, burst, ring, shake, aura, cyclone |
| Archimedes | Z | Dos Moi Pou Sto | 9 | hero(sigil), charge, cracks, debris, burst, pillar, ring, shake |
| Archimedes | X | The Iron Hand | 10 | hero(claw), tether, burst, shake, ring, debris |
| Archimedes | C | Noli Turbare Circulos Meos | 10 | zone, burst, ring, spikes, shake |
| Archimedes | V | Mirrors of Syracuse | 20 | rays, summon, pillar, shake, charge, beam, zone, flash, burst |
| Archimedes | F | Move the Earth | 19 | darken, field, burst, cracks, hero(lever), rays, lift, debris, spikes, shake, ring, flash |
| Archimedes | M1 | M1 string | 10 | cone, burst, slash, ring, shake |
| Archimedes | Awaken | The Sphere and the Cylinder | 14 | darken, ring, charge, flash, hero(sun), pillar, burst, shake, aura, slash |
| Boudica | Z | The Hare from Her Cloak | 10 | charge, projectile, hero(fox), burst, shake, ring |
| Boudica | X | Tribe After Tribe | 12 | hero(horse), burst, ring, trail, cracks, shake |
| Boudica | C | Andraste's Grove | 12 | zone, cracks, hero(oak), pillar, shake, cyclone, burst, ring, debris |
| Boudica | V | Londinium Burns | 11 | charge, projectile, shake, hero(colonnade), cracks, pillar, meteor, ring, burst, zone |
| Boudica | F | Win or Perish | 32 | darken, ring, field, charge, projectile, shake, hero(fox), hero(avatar), aura, pillar, flash, cracks, burst, debris |
| Boudica | M1 | M1 string | 9 | cone, burst, ring, slash, shake |
| Boudica | Awaken | Andraste Answers | 15 | darken, burst, rays, charge, pillar, flash, hero(fox), ring, shake, aura |
| Sun Tzu | Z | Feign Inability | 17 | flash, burst, charge, cone, slash, shake |
| Sun Tzu | X | Fall Like a Thunderbolt | 16 | darken, charge, lightning, trail, flash, slash, burst, shake |
| Sun Tzu | C | Half Across the River | 16 | charge, zone, slash, burst, hero(wave), flash, shake, ring |
| Sun Tzu | V | Gongs, Drums, Banners and Flags | 23 | pillar, burst, zone, charge, projectile, ring, shake, flash |
| Sun Tzu | F | The Thirteen Chapters | 34 | darken, field, charge, burst, rays, flash, pillar, shake, hero(eye), ring |
| Sun Tzu | M1 | M1 string | 13 | slash, burst, cone, ring, shake |
| Sun Tzu | Awaken | The Fall of Ying | 26 | darken, burst, charge, hero(ghosts), flash, ring, shake, aura, cyclone, pillar, slash, cracks |
| Hannibal | Z | Surus | 15 | ring, burst, hero(elephant), shake, debris, cracks |
| Hannibal | X | Torches on the Horns | 14 | charge, burst, hero(ox), flash, cracks, debris, shake, ring |
| Hannibal | C | Find a Way or Make One | 11 | burst, charge, trail, spikes, debris, flash, shake, zone |
| Hannibal | V | Cannae | 16 | hero(wall), zone, tether, burst, slash, shake, hero(horse), cone, ring, flash |
| Hannibal | F | Hannibal at the Gates | 23 | darken, field, ring, shake, hero(elephant), cracks, flash, aura, burst, slash |
| Hannibal | M1 | M1 string | 10 | slash, burst, ring, shake |
| Hannibal | Awaken | The Oath at the Altar | 19 | darken, burst, charge, pillar, cyclone, hero(storm), flash, ring, aura, shake, slash |
| Spartacus | Z | Shackles of Capua | 13 | charge, ring, tether, burst, flash, shake, cracks, debris |
| Spartacus | X | Kitchen Knives and Spits | 8 | charge, burst, projectile, flash, ring |
| Spartacus | C | Vines of Vesuvius | 11 | slash, tether, burst, trail, ring, cracks, shake |
| Spartacus | V | The Fasces of Varinius | 14 | charge, hero(axe), zone, ring, cracks, debris, flash, shake, spikes, burst |
| Spartacus | F | The Charge at the Silarus | 31 | darken, burst, field, cracks, lift, ring, shake, spikes, flash, trail, slash, cyclone, hero(chains), rays, pillar, debris, zone |
| Spartacus | M1 | M1 string | 10 | slash, burst, ring, shake |
| Spartacus | Awaken | The Army of the Unchained | 20 | darken, aura, charge, lift, tether, rays, flash, pillar, burst, hero(army), ring, shake |
| Nzinga | Z | The Seat at Luanda | 11 | charge, zone, cracks, pillar, debris, burst, ring, shake, slash |
| Nzinga | X | Two Axes, One River | 11 | charge, projectile, burst, tether, shake |
| Nzinga | C | A Mat for the Governor | 8 | charge, projectile, tether, burst, ring, shake |
| Nzinga | V | Kindonga Islands | 16 | ring, zone, spikes, shake, charge, burst, slash, pillar |
| Nzinga | F | Queen of Ndongo and Matamba | 25 | darken, ring, shake, field, lift, rays, tether, cone, burst, hero(axe), charge, flash, meteor, cracks, zone |
| Nzinga | M1 | M1 string | 13 | slash, burst, ring, tether, projectile, shake |
| Nzinga | Awaken | Ngola of Two Kingdoms | 15 | darken, aura, lift, charge, rays, cyclone, flash, hero(crown), pillar, burst, ring, shake, zone |
| Alexander | Z | Gordian Cut | 8 | hero(sigil), charge, slash, burst, cone, flash, shake |
| Alexander | X | Ox-Head's Charge | 11 | flash, hero(horse), trail, burst, ring, cracks, shake |
| Alexander | C | Barley-Meal City | 10 | zone, burst, cone, hero(dove), cyclone |
| Alexander | V | The Gap at Gaugamela | 14 | tether, charge, hero(army), trail, burst, cone, beam, flash, shake, ring |
| Alexander | F | To the Strongest | 21 | darken, burst, rays, field, charge, slash, cracks, summon, ring, shake, trail, hero(sun), flash, pillar, zone |
| Alexander | M1 | M1 string | 9 | slash, burst, ring, beam, shake |
| Alexander | Awaken | Lord of Asia | 15 | darken, aura, burst, charge, lift, flash, pillar, hero(army), ring, shake, cyclone, slash |
| Cleopatra | Z | Rolled in the Bedroll | 9 | charge, trail, burst, cyclone, ring, flash |
| Cleopatra | X | Basket of Figs | 10 | burst, projectile, ring |
| Cleopatra | C | Pearl in Vinegar | 10 | burst, ring, aura, charge, projectile |
| Cleopatra | V | Purple Sails at Tarsus | 11 | hero(wave), summon, trail, burst, tether, cone, ring, shake |
| Cleopatra | F | Queen of Kings | 19 | darken, field, cyclone, pillar, lift, ring, flash, burst, aura, shake, hero(serpent), cone |
| Cleopatra | M1 | M1 string | 10 | tether, burst, slash, beam, shake |
| Cleopatra | Awaken | Descended of So Many Kings | 14 | darken, aura, lift, charge, rays, flash, hero(wings), pillar, burst, ring, shake, summon |
| Rasputin | Z | Cakes and Madeira | 9 | burst, charge, projectile |
| Rasputin | X | The Torn Epaulette | 15 | aura, burst, flash, trail, tether, ring, shake |
| Rasputin | C | Hole in the Ice | 20 | charge, cracks, burst, ring, shake, trail, pillar, debris |
| Rasputin | V | Letter to the Tsar | 12 | charge, burst, zone, cyclone, ring, spikes, flash, shake |
| Rasputin | F | The Raised Hand | 37 | darken, charge, lift, cracks, ring, field, flash, shake, burst, trail, spikes, pillar, hero(hand), rays, slash, zone |
| Rasputin | M1 | M1 string | 13 | burst, ring, slash, charge, cone, shake |
| Rasputin | Awaken | The Fourth Death | 21 | darken, aura, burst, shake, lift, charge, rays, flash, hero(halo), pillar, ring |
| Houdini | Z | Bess on the Trunk | 17 | cyclone, burst, projectile, tether, charge, ring, pillar, flash |
| Houdini | X | The Mirror Cuffs | 12 | burst, flash, ring, charge, slash, projectile, tether |
| Houdini | C | Walking Through a Brick Wall | 13 | hero(wall), debris, burst, trail, ring, shake |
| Houdini | V | Overboard Box | 16 | zone, burst, pillar, meteor, ring, shake, flash, debris |
| Houdini | F | Rosabelle, Believe | 36 | darken, rays, charge, field, ring, burst, flash, shake, hero(cage), pillar, slash, cone, zone |
| Houdini | M1 | M1 string | 11 | slash, burst, ring, charge, cone, shake |
| Houdini | Awaken | The Handcuff King | 14 | darken, aura, charge, lift, flash, hero(halo), burst, pillar, ring, shake |
| Leonardo | Z | Thirty-Three Barrels | 10 | burst, summon, charge, cone, ring, shake |
| Leonardo | X | Carro Armato | 13 | burst, zone, summon, shield, ring, shake, debris |
| Leonardo | C | Ornithopter | 15 | burst, ring, charge, trail, zone, shake |
| Leonardo | V | Balestra Gigante | 12 | slash, burst, beam, summon, charge, projectile, ring, flash, shake |
| Leonardo | F | Lion of Lilies | 25 | darken, field, burst, slash, lift, hero(lion), pillar, ring, flash, shake, cone, charge, zone |
| Leonardo | M1 | M1 string | 11 | slash, burst, cone, ring, shake |
| Leonardo | Awaken | The Vitruvian Man | 15 | darken, burst, zone, charge, rays, flash, hero(sigil), pillar, ring, shake, aura, slash |
| Galileo | Z | Starry Messenger | 13 | ring, burst, charge, projectile, flash, shake |
| Galileo | X | Pendulum of Pisa | 15 | charge, tether, slash, burst, ring, cracks, shake |
| Galileo | C | Inclined Plane | 18 | beam, burst, shield, charge, aura, trail, ring, flash, shake, debris |
| Galileo | V | Projecting the Sun | 24 | burst, charge, rays, ring, hero(sun), zone, flash |
| Galileo | F | Jupiter Descends | 26 | darken, field, charge, hero(moon), lift, rays, ring, tether, slash, burst, flash, pillar, cracks, debris, shake, zone |
| Galileo | M1 | M1 string | 13 | burst, ring, slash, cone, shake |
| Galileo | Awaken | The Sun at the Center | 19 | darken, ring, shake, hero(sun), charge, lift, flash, pillar, burst, aura, field |
| Ada Lovelace | Z | Jacquard Cards | 13 | burst, charge, projectile, cone, shake, hero(gear) |
| Ada Lovelace | X | Flyology | 12 | hero(wings), burst, ring, debris, cracks, shake |
| Ada Lovelace | C | No Pretensions to Originate | 13 | charge, burst, projectile, tether, shake, ring |
| Ada Lovelace | V | Twenty-Four Thousand Cards | 22 | zone, ring, hero(sigil), burst, slash, flash, shake |
| Ada Lovelace | F | Note G | 29 | darken, hero(tower), lift, rays, burst, cone, summon, charge, flash, beam, ring, pillar, shake, zone |
| Ada Lovelace | M1 | M1 string | 11 | tether, slash, burst, shake |
| Ada Lovelace | Awaken | The Engine That Was Built | 17 | darken, burst, cyclone, aura, lift, flash, pillar, ring, hero(gear), shake, field |
| Mansa Musa | Z | The Atlas Nugget | 11 | charge, burst, projectile, ring, zone, shake |
| Mansa Musa | X | Staffs of Gold Before Him | 11 | summon, burst, charge, trail, spikes, ring, zone, shake |
| Mansa Musa | C | The Cairo Market | 16 | burst, zone, ring, shake, pillar, flash, slash |
| Mansa Musa | V | The Caravan Circles the King | 20 | hero(horse), ring, burst, charge, shake, zone |
| Mansa Musa | F | Twelve Years of Cheap Gold | 22 | field, lift, rays, hero(coins), burst, aura, ring, flash, meteor, debris, shake, zone |
| Mansa Musa | M1 | M1 string | 10 | burst, ring, slash, shake |
| Mansa Musa | Awaken | The King on the Catalan Atlas | 14 | rays, hero(crown), charge, flash, pillar, burst, ring, shake, hero(sun), aura, lift, field |
| Ching Shih | Z | Bow Chaser | 12 | summon, charge, projectile, burst, flash, shake, ring, debris |
| Ching Shih | X | Grapnels from the Rail | 11 | slash, tether, burst, shake, ring |
| Ching Shih | C | Taken for Ransom | 14 | summon, burst, tether, slash, ring, debris, shake, charge, flash |
| Ching Shih | V | Battle of the Tiger's Mouth | 26 | hero(wave), darken, burst, charge, cone, shake, trail, ring, debris |
| Ching Shih | F | Six Flags of the Confederation | 33 | darken, pillar, flash, field, shake, ring, hero(wave), cone, burst, rays, cracks, debris, zone |
| Ching Shih | M1 | M1 string | 11 | slash, burst, ring, shake |
| Ching Shih | Awaken | Retired Undefeated | 13 | darken, burst, cyclone, aura, flash, pillar, ring, shake, hero(wave), field |
| Tomoe Gozen | Z | Kabura-ya | 12 | charge, burst, projectile, flash, shake, ring, cone, slash |
| Tomoe Gozen | X | Down the Steepest Slope | 14 | hero(horse), burst, charge, trail, slash, ring, shake |
| Tomoe Gozen | C | Against the Saddle | 16 | charge, tether, trail, burst, hero(horse), ring, slash, debris, shake |
| Tomoe Gozen | V | Ikki Tosen | 20 | spikes, ring, shake, burst, slash, cyclone, trail |
| Tomoe Gozen | F | The Charge at Awazu | 31 | darken, field, hero(ghosts), ring, burst, summon, flash, trail, slash, tether, rays, pillar, cracks, debris, shake, zone |
| Tomoe Gozen | M1 | M1 string | 10 | slash, burst, ring, shake |
| Tomoe Gozen | Awaken | The Pine Grove at Awazu | 17 | darken, burst, zone, charge, flash, hero(horse), pillar, ring, shake, summon, aura, trail |
| The Tortoise | Z | Plod On | 16 | ring, charge, cone, burst, shake |
| The Tortoise | X | The Fox Drops the Flag | 14 | cracks, burst, summon, tether, flash, ring, shake |
| The Tortoise | C | Never Once Stopped | 14 | ring, charge, burst, cracks, shield, shake |
| The Tortoise | V | The Hare Wakes Too Late | 15 | hero(fox), zone, burst, ring, flash, shake |
| The Tortoise | F | The Winning Post | 27 | darken, slash, field, ring, burst, shake, charge, flash, hero(colossus), pillar, cracks, spikes, debris, aura |
| The Tortoise | M1 | M1 string | 15 | ring, burst, shake, slash, cone, cracks |
| The Tortoise | Awaken | The One Who Won Slowly | 18 | darken, zone, burst, lift, charge, flash, hero(crown), pillar, ring, shake, aura, cracks |
| Icarus | Z | Leap from the Cretan Cliff | 14 | burst, charge, ring, cyclone, shake, trail, hero(wings), flash |
| Icarus | X | Wax Softened by His Thumb | 9 | charge, burst, projectile, ring, cracks |
| Icarus | C | Neither Sea Nor Sun | 13 | aura, burst, charge, ring, flash, shake |
| Icarus | V | Drawn to the Open Sky | 16 | rays, charge, cyclone, trail, burst, zone, aura, pillar, ring, flash, shake |
| Icarus | F | The Wax Gives Way | 27 | darken, ring, rays, aura, charge, flash, trail, burst, hero(meteor), cyclone, pillar, cracks, debris, shake, zone |
| Icarus | M1 | M1 string | 11 | slash, burst, ring, cone, shake |
| Icarus | Awaken | The Boy Who Touched the Sun | 17 | darken, burst, ring, hero(sun), flash, pillar, aura, shake, trail |
| The Big Bad Wolf | Z | I'll Huff | 11 | charge, ring, burst, cone, flash, shake |
| The Big Bad Wolf | X | Down the Chimney | 14 | charge, ring, burst, trail, pillar, cracks, debris, shake |
| The Big Bad Wolf | C | Little Pig, Let Me Come In | 19 | burst, ring, charge, cone, hero(tornado), shake, debris, flash |
| The Big Bad Wolf | V | All the Better to Eat You With | 14 | aura, burst, flash, charge, ring, shake, hero(wolf), trail, cone |
| The Big Bad Wolf | F | Then I'll Blow Your House In | 30 | darken, field, lift, ring, charge, shake, flash, hero(wolf), pillar, burst, debris, cone, zone |
| The Big Bad Wolf | M1 | M1 string | 19 | slash, burst, trail, ring, shake |
| The Big Bad Wolf | Awaken | The Wolf Who Blew Down Brick | 19 | darken, aura, charge, hero(wall), ring, shake, lift, flash, cone, burst, rays |
| The Monkey King | Z | The Needle Behind His Ear | 9 | charge, burst, projectile, flash, ring, slash |
| The Monkey King | X | The Sea-Stilling Pillar | 14 | burst, ring, cracks, charge, shake, hero(pillar), pillar, slash |
| The Monkey King | C | A Mouthful of Plucked Hairs | 9 | burst, charge, cone, summon, shake |
| The Monkey King | V | A Hundred Thousand Heavenly Soldiers | 13 | charge, slash, ring, cyclone, burst, shake |
| The Monkey King | F | The Great Sage Was Here | 32 | darken, field, charge, burst, ring, trail, hero(spear), rays, flash, pillar, cracks, debris, shake, zone |
| The Monkey King | M1 | M1 string | 14 | burst, ring, slash, trail, shake |
| The Monkey King | Awaken | Victorious Fighting Buddha | 18 | darken, hero(egg), cracks, charge, burst, flash, pillar, ring, shake, aura, rays |
| The Boy Who Cried Wolf | Z | Cry from the Hilltop | 9 | charge, ring, cone, summon, shake, burst |
| The Boy Who Cried Wolf | X | The Villagers Come Running | 11 | burst, ring, charge, hero(army), cracks, shake |
| The Boy Who Cried Wolf | C | This Time It's Real | 11 | charge, slash, ring, burst, flash, shake |
| The Boy Who Cried Wolf | V | The Wolf Scatters the Flock | 14 | charge, ring, burst, hero(wolf), trail, shake |
| The Boy Who Cried Wolf | F | Nobody Came | 21 | charge, darken, field, ring, shake, rays, summon, hero(wolf), burst, flash, debris, slash, zone |
| The Boy Who Cried Wolf | M1 | M1 string | 10 | slash, burst, tether, ring, shake |
| The Boy Who Cried Wolf | Awaken | The Warning Heard | 16 | darken, aura, ring, burst, charge, flash, hero(beacon), pillar, shake, cyclone, rays |
| Baba Yaga | Z | Mortar, Pestle and Broom | 13 | charge, burst, trail, ring, shake |
| Baba Yaga | X | Three Pairs of Hands | 13 | burst, charge, cone, hero(hand), summon, cracks, ring, debris, shake |
| Baba Yaga | C | The Skull Lantern | 14 | charge, burst, beam, flash, ring, zone |
| Baba Yaga | V | Little Hut, Turn Around | 11 | burst, cyclone, hero(hut), cracks, ring, debris, shake |
| Baba Yaga | F | My Bright Day, My Red Sun, My Dark Night | 29 | darken, field, spikes, zone, ring, shake, flash, rays, summon, trail, charge, cyclone, hero(horse), burst, pillar, slash |
| Baba Yaga | M1 | M1 string | 11 | burst, ring, trail, slash, debris, shake |
| Baba Yaga | Awaken | The Bone Mother | 22 | darken, charge, zone, burst, lift, rays, flash, hero(avatar), pillar, ring, shake, aura, cyclone, cracks, debris |
| The Snow Queen | Z | A Splinter in the Eye | 10 | burst, charge, flash, ring, trail, projectile |
| The Snow Queen | X | The Great White Sleigh | 12 | charge, burst, hero(swan), trail, tether, ring, shake |
| The Snow Queen | C | It Slipped and Shattered | 14 | charge, burst, flash, ring, shake, zone, cracks |
| The Snow Queen | V | The Word Was Eternity | 16 | cracks, charge, zone, spikes, burst, flash, ring, shake |
| The Snow Queen | F | A Hundred Halls of Drifted Snow | 20 | darken, rays, field, lift, spikes, zone, ring, shake, summon, trail, hero(crystal), charge, flash, projectile, burst |
| The Snow Queen | M1 | M1 string | 10 | slash, burst, ring, flash |
| The Snow Queen | Awaken | Queen of the Mirror of Reason | 18 | darken, zone, cracks, ring, charge, rays, flash, hero(crown), pillar, burst, shake, aura, cyclone, lift |
| The Headless Horseman | Z | Hurled from the Stirrups | 8 | charge, burst, projectile, ring |
| The Headless Horseman | X | Gallop for the Church Bridge | 16 | zone, pillar, charge, trail, ring, burst, slash, shake |
| The Headless Horseman | C | Something Huge in the Gloom | 12 | darken, burst, hero(avatar), charge, ring, flash, shake, slash, zone |
| The Headless Horseman | V | The Shattered Pumpkin | 11 | burst, charge, cracks, ring, debris, flash, shake, slash, aura |
| The Headless Horseman | F | Every Night He Rides | 28 | darken, charge, flash, ring, field, shake, hero(horse), pillar, burst, aura, trail, slash, rays, cracks, debris, zone |
| The Headless Horseman | M1 | M1 string | 14 | slash, burst, ring, debris, shake |
| The Headless Horseman | Awaken | The Rider Without a Name | 19 | darken, burst, charge, flash, hero(moon), pillar, ring, shake, trail, aura, rays |
| The Pied Piper | Z | Three Shrill Notes | 12 | burst, ring, charge, projectile, summon, tether |
| The Pied Piper | X | The Children Followed, Skipping | 11 | burst, ring, charge, cone, shake |
| The Pied Piper | C | Down into the Weser | 12 | summon, hero(wave), burst, charge, trail, ring, pillar, shake |
| The Pied Piper | V | The Door in the Koppen Hill | 13 | burst, hero(stone), rays, flash, zone, ring, debris, shake |
| The Pied Piper | F | The Day of Saints John and Paul | 22 | darken, cyclone, burst, flash, field, ring, summon, rays, lift, hero(coins), cracks, shake, zone |
| The Pied Piper | M1 | M1 string | 10 | slash, burst, ring, projectile |
| The Pied Piper | Awaken | The Piper Who Was Never Paid | 17 | darken, burst, charge, ring, lift, flash, hero(ghosts), aura, cyclone, pillar |
| Rip Van Winkle | Z | Thunder Down the Hollow | 14 | charge, lightning, projectile, burst, ring, flash, shake, trail |
| Rip Van Winkle | X | The Stranger's Keg | 12 | charge, burst, projectile, shake, ring, lightning |
| Rip Van Winkle | C | Asleep in the Glen | 12 | burst, zone, aura, ring, cyclone, shake |
| Rip Van Winkle | V | Hudson's Crew at Ninepins | 19 | darken, burst, hero(ghosts), zone, ring, shake, lightning, spikes, debris |
| Rip Van Winkle | F | The Sign Over the Inn | 25 | darken, lightning, ring, shake, field, hero(clock), aura, burst, spikes, rays, flash, charge, pillar, cracks |
| Rip Van Winkle | M1 | M1 string | 10 | slash, burst, ring, lightning, cone, shake |
| Rip Van Winkle | Awaken | Patriarch of the Village | 18 | darken, aura, ring, burst, hero(ghosts), lightning, rays, flash, pillar, shake |
| The Kitsune | Z | The Star Ball | 15 | charge, burst, ring, slash, projectile, shake, trail, aura |
| The Kitsune | X | The Lamps Go Out | 14 | cyclone, darken, ring, charge, aura, flash, burst, pillar, shake, rays, zone |
| The Kitsune | C | Rain from a Clear Sky | 17 | rays, burst, spikes, charge, tether, trail, ring, flash, shake |
| The Kitsune | V | The Killing Stone | 12 | darken, zone, hero(mountain), tether, shake, ring, debris, cracks, burst |
| The Kitsune | F | Golden Fur, White Face | 22 | darken, charge, cyclone, ring, flash, hero(fox), burst, pillar, shake, aura, trail, cracks |
| The Kitsune | M1 | M1 string | 10 | slash, burst, cone, shake |
| The Kitsune | Awaken | Tenko, the Heavenly Fox | 19 | darken, aura, burst, ring, lift, rays, flash, hero(fox), pillar, shake |
| The Little Match Girl | Z | Struck Against the Wall | 11 | burst, charge, projectile, slash, flash, ring, aura |
| The Little Match Girl | X | The Great Iron Stove | 13 | summon, burst, charge, cone, flash, shake, aura, ring |
| The Little Match Girl | C | The Goose with Knife and Fork | 13 | burst, summon, trail, debris, ring, rays, aura |
| The Little Match Girl | V | Candles That Became Stars | 14 | hero(fir), zone, charge, burst, rays, flash, meteor, pillar, ring, shake |
| The Little Match Girl | F | The Whole Bundle at Once | 22 | darken, burst, ring, charge, field, slash, flash, pillar, hero(avatar), shake, rays, lift, aura, meteor |
| The Little Match Girl | M1 | M1 string | 10 | beam, burst, slash, cone, shake |
| The Little Match Girl | Awaken | No Cold, No Hunger, No Fear | 20 | darken, burst, charge, ring, rays, lift, flash, hero(sun), pillar, shake, aura |
| King Arthur | Z | Rightwise King Born | 20 | charge, ring, projectile, burst, shake, debris, trail, slash, flash, rays |
| King Arthur | X | Kneel, Rise a Knight | 11 | charge, burst, ring, flash, aura |
| King Arthur | C | The Grail Comes to Camelot | 14 | darken, charge, flash, lightning, pillar, zone, shake, summon, burst, ring, rays |
| King Arthur | V | The Table with No Head | 14 | zone, ring, cracks, shake, hero(army), spikes, burst, flash |
| King Arthur | F | Thrice Brandished Above the Mere | 24 | darken, charge, pillar, field, ring, hero(hand), slash, burst, shake, flash |
| King Arthur | M1 | M1 string | 10 | slash, burst, beam, cone, shake |
| King Arthur | Awaken | Rex Quondam, Rexque Futurus | 19 | darken, burst, field, ring, rays, charge, flash, hero(crown), pillar, shake, aura, cyclone |
| Anansi | Z | Strings to Every Feast | 19 | charge, burst, tether, slash, ring, shake |
| Anansi | X | Osebo's Covered Pit | 13 | charge, burst, projectile, slash, zone, pillar, ring, shake |
| Anansi | C | The Gum Doll and the Yam Bowl | 11 | summon, burst, charge, aura, ring, shake |
| Anansi | V | Shelter in My Calabash | 15 | burst, ring, trail, charge, projectile, slash, zone, meteor, darken |
| Anansi | F | Nyame's Box of Stories | 24 | darken, field, ring, burst, pillar, flash, aura, debris, shake, hero(cage), charge, cracks |
| Anansi | M1 | M1 string | 12 | cone, ring, burst, trail, slash, shake |
| Anansi | Awaken | Anansesem | 16 | darken, rays, burst, charge, flash, hero(sigil), ring, cyclone, aura |
| Scheherazade | Z | The Jinni in the Fisherman's Jar | 11 | burst, aura, charge, ring, projectile, slash |
| Scheherazade | X | The Ebony Horse | 19 | hero(horse), trail, charge, burst, ring, cone, debris, shake |
| Scheherazade | C | Morning Overtook Her | 11 | darken, shield, ring, burst, cone |
| Scheherazade | V | The Palace Built in a Night | 12 | burst, charge, pillar, hero(tower), ring, zone, shake, aura |
| Scheherazade | F | Dawn After the Thousand and First Night | 21 | darken, charge, field, ring, burst, rays, hero(sun), flash, shake |
| Scheherazade | M1 | M1 string | 12 | slash, burst, ring, cone, shake |
| Scheherazade | Awaken | Queen of a Thousand and One Nights | 15 | darken, burst, charge, ring, cyclone, hero(moon), flash, aura, trail |
| Medusa | Z | Turned at a Glance | 12 | burst, charge, ring, flash, cone, shake, cracks |
| Medusa | X | Every Strand a Serpent | 11 | burst, charge, ring, projectile, slash, tether, flash |
| Medusa | C | Golden Wings of the Gorgons | 13 | charge, ring, burst, debris, shake, trail |
| Medusa | V | The Road of Statues | 12 | cone, cracks, charge, spikes, hero(army), burst, shake, flash, aura |
| Medusa | F | Seen Only in the Mirrored Shield | 21 | darken, aura, spikes, ring, shake, hero(eye), flash, burst, cone |
| Medusa | M1 | M1 string | 12 | slash, burst, cyclone, cone, ring, shake |
| Medusa | Awaken | The Face on Every Shield | 15 | darken, aura, cracks, burst, hero(halo), ring, flash |
| Jack and the Beanstalk | Z | Right Up to the Sky | 15 | charge, cracks, burst, ring, debris, shake, hero(vine), pillar, flash, slash |
| Jack and the Beanstalk | X | Bags of the Giant's Gold | 10 | charge, slash, burst, projectile, ring, zone, shake |
| Jack and the Beanstalk | C | Under the Copper Lid | 13 | shield, ring, burst, shake, slash |
| Jack and the Beanstalk | V | Master! Master! | 12 | hero(sigil), ring, burst, pillar, flash, shake, darken, hero(storm) |
| Jack and the Beanstalk | F | Give Me an Axe! | 32 | darken, field, charge, cracks, burst, pillar, spikes, debris, shake, hero(colossus), ring, slash, flash, zone |
| Jack and the Beanstalk | M1 | M1 string | 10 | slash, burst, cracks, projectile, ring |
| Jack and the Beanstalk | Awaken | Lord of the Castle in the Clouds | 16 | darken, aura, lift, burst, rays, flash, hero(tower), pillar, ring, shake, slash |
| Hansel and Gretel | Z | Hansel Took Her by the Hand | 11 | tether, charge, burst, cyclone, flash, slash, shake, cone, ring |
| Hansel and Gretel | X | Pebbles Like Silver Coins | 12 | burst, tether, spikes, flash, shake, slash, ring |
| Hansel and Gretel | C | One at a Time on the White Duck | 9 | hero(swan), trail, burst, ring, pillar, shake |
| Hansel and Gretel | V | Nibble, Nibble, Little Mouse | 11 | burst, hero(dove), ring, cracks, hero(gingerbread), debris, shake |
| Hansel and Gretel | F | The Iron Door Slams Shut | 22 | darken, hero(oven), field, zone, tether, lift, charge, burst, slash, flash, ring, pillar, cone, shake |
| Hansel and Gretel | M1 | M1 string | 11 | slash, projectile, burst, cone, ring |
| Hansel and Gretel | Awaken | Home with Pockets Full of Pearls | 17 | darken, aura, charge, ring, lift, flash, hero(moon), pillar, burst, shake, cyclone |
| Rumpelstiltskin | Z | Whirr, Whirr, Whirr | 10 | hero(gear), ring, burst, projectile, cone |
| Rumpelstiltskin | X | A Bigger Room Every Night | 12 | burst, charge, projectile, spikes, zone, flash, ring, shake |
| Rumpelstiltskin | C | Give Me What You Promised | 12 | burst, zone, tether, shake, ring |
| Rumpelstiltskin | V | By Morning, All Was Gold | 13 | hero(gear), ring, slash, tether, cyclone, flash, burst, shake |
| Rumpelstiltskin | F | Little Does My Lady Dream | 22 | darken, field, charge, pillar, burst, meteor, hero(letters), rays, flash, ring, cracks, debris, shake |
| Rumpelstiltskin | M1 | M1 string | 11 | slash, burst, ring, charge, beam |
| Rumpelstiltskin | Awaken | The Name Nobody Guessed | 16 | darken, aura, burst, charge, lift, cyclone, slash, flash, hero(tornado), pillar, ring, shake |
| The Frog Prince | Z | Plitsch, Platsch Up the Marble Stairs | 16 | charge, trail, burst, ring, zone, shake |
| The Frog Prince | X | Her Favorite Plaything | 16 | burst, charge, projectile, ring |
| The Frog Prince | C | Wait! Take Me With You! | 18 | charge, tether, burst, trail, hero(crown), shake, ring |
| The Frog Prince | V | So Deep No One Could See the Bottom | 17 | ring, spikes, cracks, charge, zone, projectile, burst, pillar, flash, shake |
| The Frog Prince | F | Henry, the Carriage Is Breaking! | 34 | darken, ring, field, summon, rays, trail, burst, flash, pillar, aura, slash, beam, shake, cyclone, charge, hero(chains), cracks |
| The Frog Prince | M1 | M1 string | 13 | slash, burst, ring, shake, charge, tether |
| The Frog Prince | Awaken | Home in the Carriage of Eight White Horses | 19 | darken, summon, aura, trail, burst, charge, lift, flash, hero(horse), pillar, ring, shake |
| Cinderella | Z | Lentils in the Ashes | 14 | burst, charge, cone, shake, hero(dove), ring |
| Cinderella | X | It Would Not Fit the Sisters | 6 | burst, charge, cyclone, projectile |
| Cinderella | C | You Shall Go to the Ball! | 11 | charge, burst, flash, ring, shake, cyclone, zone |
| Cinderella | V | Twelve Strokes of the Palace Clock | 32 | hero(clock), zone, darken, ring, burst, pillar, flash, shake |
| Cinderella | F | If the Slipper Fits | 31 | darken, flash, rays, ring, field, burst, pillar, hero(crown), cyclone, shake, aura, zone |
| Cinderella | M1 | M1 string | 12 | slash, burst, cone, ring |
| Cinderella | Awaken | Kind as She Was Beautiful | 18 | darken, burst, lift, ring, aura, flash, hero(stars), cyclone, pillar, shake |
| Momotaro | Z | Donburako, Donburako | 14 | ring, burst, charge, projectile, slash, pillar |
| Momotaro | X | The Iron Gate of Onigashima | 12 | charge, aura, hero(wall), spikes, cracks, burst, shake, cone, ring, flash |
| Momotaro | C | Strength of a Hundred | 17 | burst, aura, flash, ring, shake, trail, pillar, cracks |
| Momotaro | V | The Ogre Chief Bows | 13 | zone, ring, tether, burst, pillar, shake |
| Momotaro | F | Storming Onigashima | 33 | darken, field, pillar, ring, rays, shake, summon, burst, tether, charge, lift, hero(sword), slash, flash, cracks, zone |
| Momotaro | M1 | M1 string | 12 | cone, burst, slash, ring, cracks, trail, shake |
| Momotaro | Awaken | Home with the Ogres' Treasure | 17 | darken, hero(egg), aura, charge, flash, burst, pillar, ring, shake, tether, rays |
| John Henry | Z | Twenty Pounds in Each Hand | 11 | charge, slash, ring, cracks, debris, shake, burst |
| John Henry | X | Shaker, Hold That Steel | 12 | charge, projectile, burst, zone, ring, pillar, shake |
| John Henry | C | The Steam Drill Busted | 12 | summon, burst, charge, projectile, flash, shake, ring |
| John Henry | V | Through the Big Bend Mountain | 17 | darken, charge, ring, spikes, cracks, debris, flash, shake, pillar, burst |
| John Henry | F | Fifteen Feet to the Drill's Nine | 31 | darken, summon, pillar, field, burst, ring, charge, lift, trail, hero(hammer), cracks, debris, flash, shake, aura, rays |
| John Henry | M1 | M1 string | 14 | ring, burst, shake, slash, cracks, cone, flash |
| John Henry | Awaken | The Steel-Driving Legend | 20 | darken, aura, burst, lift, charge, flash, hero(avatar), pillar, ring, shake |
| The Firebird | Z | Ivan Caught Only a Feather | 13 | charge, aura, projectile, cone, burst, shake, trail, ring, pillar |
| The Firebird | X | Take the Bird, Not the Cage | 12 | charge, burst, projectile, hero(birdcage), shake, ring, pillar, flash |
| The Firebird | C | Every Feather Flies Home | 14 | ring, charge, tether, beam, burst, flash, shake, slash, cone, aura |
| The Firebird | V | Dance of the Enchanted Court | 14 | ring, zone, aura, slash, cyclone, burst, flash, shake |
| The Firebird | F | Lullaby for the Deathless Court | 25 | darken, field, charge, rays, meteor, burst, ring, hero(egg), flash, shake, pillar, spikes |
| The Firebird | M1 | M1 string | 11 | slash, burst, pillar, ring, shake |
| The Firebird | Awaken | Dawn over the Thrice-Tenth Kingdom | 18 | darken, charge, ring, lift, pillar, rays, flash, hero(phoenix), burst, shake, trail, aura |
| The Thunder Sovereign | Z | Bolt for the Sun-Chariot | 12 | lightning, charge, flash, slash, projectile, beam, shake, ring, burst |
| The Thunder Sovereign | X | Down from the High Summit | 16 | charge, lightning, pillar, trail, ring, shake, burst, cracks, debris, flash |
| The Thunder Sovereign | C | Three Hundred Stones | 14 | cracks, summon, shake, hero(colossus), darken, meteor, ring, debris, burst |
| The Thunder Sovereign | V | Mountain on the Storm-Giant | 14 | cracks, shake, debris, lift, hero(mountain), zone, cone, ring, burst |
| The Thunder Sovereign | F | Thunder That Ended the Titans | 29 | darken, field, lightning, flash, hero(crown), pillar, lift, ring, shake, charge, rays, cracks, debris, burst |
| The Thunder Sovereign | M1 | M1 string | 11 | burst, lightning, ring, slash, charge, cracks, shake |
| The Thunder Sovereign | Awaken | Victor of the Titans | 18 | darken, burst, pillar, lightning, flash, aura, rays, lift, hero(crown), ring, shake, hero(eagle) |
| The One-Eyed Wanderer | Z | Thrown Over the Host | 9 | charge, burst, projectile, shake, ring |
| The One-Eyed Wanderer | X | Eight Hooves Over the Gate | 12 | hero(horse), burst, trail, ring, shake, slash |
| The One-Eyed Wanderer | C | Nine Nights on the Windy Tree | 14 | zone, cracks, hero(ash), pillar, burst, shake, cyclone, ring, flash, aura |
| The One-Eyed Wanderer | V | Choosers of the Slain | 14 | ring, rays, hero(riders), pillar, meteor, shake, burst, flash |
| The One-Eyed Wanderer | F | Song of the Eighteen Charms | 22 | darken, hero(world), field, ring, meteor, slash, rays, charge, flash, pillar, zone, burst, cracks, shake |
| The One-Eyed Wanderer | M1 | M1 string | 12 | burst, ring, slash, beam, charge, shake |
| The One-Eyed Wanderer | Awaken | The Allfather on the High Seat | 14 | darken, zone, burst, flash, hero(raven), ring, pillar, shake, aura, rays |
| The Weigher of Hearts | Z | Feather of Truth | 8 | burst, charge, projectile, ring, zone, hero(scale) |
| The Weigher of Hearts | X | Between the Gates of the Dead | 10 | hero(pylon), pillar, burst, charge, trail, beam, shake |
| The Weigher of Hearts | C | The Forty-Two Judges | 10 | ring, summon, hero(judges), zone, pillar, flash, shake, burst |
| The Weigher of Hearts | V | Jaws of the Devourer | 12 | cracks, zone, hero(lion), burst, ring, debris, flash, shake |
| The Weigher of Hearts | F | Hall of Two Truths | 21 | darken, rays, field, zone, pillar, hero(avatar), flash, ring, shake, slash, cracks, burst, aura |
| The Weigher of Hearts | M1 | M1 string | 10 | slash, burst, pillar, ring, shake |
| The Weigher of Hearts | Awaken | Guardian of the Scales | 16 | darken, charge, burst, flash, hero(scale), pillar, ring, shake, aura |
| The World Serpent | Z | The Ninth Step | 12 | charge, projectile, burst, ring |
| The World Serpent | X | Cast into the Deep | 12 | zone, ring, charge, trail, hero(serpent), burst, pillar, shake |
| The World Serpent | C | The Giant-King's Grey Cat | 11 | hero(fox), burst, shield, ring, slash, zone, shake |
| The World Serpent | V | Hooked on the Ox-Head | 15 | tether, burst, shake, hero(serpent), cracks, zone, ring, debris, flash |
| The World Serpent | F | Girdle of the World | 26 | darken, burst, ring, field, rays, charge, hero(serpent), flash, shake, pillar, slash, meteor, aura |
| The World Serpent | M1 | M1 string | 12 | slash, burst, ring, shake, charge, trail |
| The World Serpent | Awaken | Risen at the World's End | 16 | darken, zone, burst, charge, flash, hero(serpent), pillar, ring, shake, aura, cone, meteor |
| The Broken Moon | Z | Light on the Lost Road | 8 | charge, burst, zone, pillar, ring |
| The Broken Moon | X | The Pieces Fell Upward | 12 | ring, charge, trail, burst, cracks, flash, shake |
| The Broken Moon | C | Turn Your Face | 11 | shield, burst, ring, cracks, flash, shake |
| The Broken Moon | V | Belt of Broken Light | 12 | lift, zone, hero(halo), debris, ring, burst, flash, shake |
| The Broken Moon | F | The Night She Broke | 23 | darken, charge, field, shield, rays, flash, beam, ring, shake, hero(moon), burst, meteor, cracks, debris, aura |
| The Broken Moon | M1 | M1 string | 10 | slash, burst, pillar, ring, cone, cracks, shake |
| The Broken Moon | Awaken | Whole for One Night | 15 | darken, zone, ring, charge, flash, hero(moon), pillar, burst, shake, aura |
| The Fire-Thief | Z | The Ember in the Fennel | 7 | charge, burst, trail, tether |
| The Fire-Thief | X | Down from the Hearth of Heaven | 10 | burst, charge, trail, pillar, shake, ring |
| The Fire-Thief | C | Fire for the Clay-Born | 8 | charge, burst, projectile, ring |
| The Fire-Thief | V | Chained on the Caucasus | 15 | cracks, hero(peak), ring, shake, tether, hero(chains), burst, hero(eagle), debris, flash |
| The Fire-Thief | F | Torch Lit at the Sun's Wheel | 20 | darken, rays, hero(gear), field, pillar, slash, shake, cracks, charge, ring, burst, flash, aura |
| The Fire-Thief | M1 | M1 string | 11 | slash, burst, trail, tether, shake |
| The Fire-Thief | Awaken | Unchained by the Hero's Arrow | 15 | darken, hero(chains), burst, hero(eagle), flash, pillar, ring, shake, aura |
| The Lord Below | Z | Six Seeds Eaten Below | 13 | charge, burst, cone, projectile, ring |
| The Lord Below | X | Helm of the Unseen | 15 | charge, burst, flash, zone, ring, trail, pillar, debris, shake, slash |
| The Lord Below | C | The Narcissus Meadow | 14 | ring, burst, cracks, tether, shake, darken, zone |
| The Lord Below | V | The Earth Gaped Open | 17 | charge, cracks, ring, shake, spikes, debris, burst, hero(horse), zone |
| The Lord Below | F | Where the Five Rivers Meet | 36 | darken, cracks, field, charge, lift, burst, ring, shake, hero(hand), rays, flash, pillar, debris, zone |
| The Lord Below | M1 | M1 string | 11 | cone, burst, slash, ring, cracks, shake |
| The Lord Below | Awaken | King in the Halls of the Earth | 22 | darken, aura, burst, ring, hero(crown), lift, rays, flash, pillar, shake, charge, zone, cracks |
| The Grey-Eyed Strategist | Z | She Guided the Spear Home | 8 | charge, burst, projectile, tether, ring |
| The Grey-Eyed Strategist | X | The Sky Trembled at Her Birth | 15 | shield, zone, charge, flash, burst, ring, lightning, shake, trail, debris, darken |
| The Grey-Eyed Strategist | C | The Polished Shield | 9 | shield, burst, flash, projectile, cone, shake |
| The Grey-Eyed Strategist | V | The Horse Left at the Gates | 14 | ring, hero(horse), burst, debris, cracks, shake, summon, hero(army), flash |
| The Grey-Eyed Strategist | F | Victory in Her Right Hand | 22 | field, ring, rays, charge, hero(eagle), burst, flash, pillar, slash, zone, shake |
| The Grey-Eyed Strategist | M1 | M1 string | 15 | slash, cone, burst, ring, shake, trail |
| The Grey-Eyed Strategist | Awaken | Guardian of the City | 15 | darken, burst, hero(olive), lift, rays, cyclone, flash, pillar, ring, shake, aura |
| The Smith of the Burning Mountain | Z | Struck on the Anvil | 12 | burst, ring, charge, cone, slash, flash, shake |
| The Smith of the Burning Mountain | X | A Whole Day Falling | 17 | charge, ring, flash, pillar, trail, burst, cracks, debris, zone, shake |
| The Smith of the Burning Mountain | C | The Shield with the World on It | 13 | charge, burst, ring, hero(sigil), flash, projectile, shield |
| The Smith of the Burning Mountain | V | A Throne for the Queen of Heaven | 9 | summon, hero(crown), burst, hero(chains), tether, ring, shake |
| The Smith of the Burning Mountain | F | The Bronze Giant of Crete | 24 | darken, cracks, ring, burst, flash, shake, hero(colossus), lift, rays, debris, projectile, charge, aura, pillar, zone |
| The Smith of the Burning Mountain | M1 | M1 string | 11 | slash, burst, tether, ring, cone, shake |
| The Smith of the Burning Mountain | Awaken | Brought Back to Heaven | 17 | darken, aura, rays, burst, ring, lift, charge, hero(gear), flash, pillar, cracks, shake, summon |
| The Feathered Serpent | Z | Sweeping the Road for the Rain | 11 | cone, burst, charge, projectile, hero(serpent), shake |
| The Feathered Serpent | X | Raft of Serpents | 11 | burst, cyclone, summon, trail, ring, flash, shake |
| The Feathered Serpent | C | Bones from the Dead Land | 11 | charge, ring, burst, spikes, debris, cracks, shake, zone |
| The Feathered Serpent | V | The Pyre by the Eastern Sea | 16 | pillar, aura, burst, flash, trail, ring, cracks, shake |
| The Feathered Serpent | F | The Promised Return | 20 | field, rays, ring, flash, cyclone, burst, hero(serpent), trail, pillar, cracks, shake, cone, aura |
| The Feathered Serpent | M1 | M1 string | 10 | slash, burst, cyclone, cone, ring |
| The Feathered Serpent | Awaken | Dawn of the Fifth Sun | 17 | darken, burst, charge, hero(sun), lift, rays, flash, pillar, ring, shake, aura |
| The Shapeshifting Trickster | Z | Too Young to Swear | 7 | burst, charge, projectile, flash |
| The Shapeshifting Trickster | X | Skin After Skin | 12 | charge, trail, burst, flash, ring, cracks, shake, aura |
| The Shapeshifting Trickster | C | Insults at the Sea-Giant's Feast | 10 | burst, charge, cone, ring, shake |
| The Shapeshifting Trickster | V | The Net He Wove | 11 | ring, charge, projectile, zone, burst, tether |
| The Shapeshifting Trickster | F | Bound Beneath the Serpent | 27 | flash, hero(serpent), darken, tether, field, shake, ring, cracks, burst, charge, zone, aura, pillar |
| The Shapeshifting Trickster | M1 | M1 string | 11 | slash, burst, trail, charge, cone, ring |
| The Shapeshifting Trickster | Awaken | Unbound at the World's End | 17 | darken, tether, burst, aura, charge, hero(chains), flash, pillar, ring, shake, trail |
| The Sun Who Sails | Z | Spear at the Prow | 10 | burst, pillar, charge, projectile, beam, shake, cracks |
| The Sun Who Sails | X | Barque of Morning, Barque of Night | 11 | summon, burst, trail, ring, flash, shake |
| The Sun Who Sails | C | The Eye Sent Forth | 13 | charge, hero(lion), burst, flash, slash, ring, cracks, shake |
| The Sun Who Sails | V | Knives in the Seventh Hour | 15 | spikes, debris, ring, shake, zone, burst, meteor, pillar, cracks, flash |
| The Sun Who Sails | F | Through the Twelve Gates | 27 | darken, field, ring, summon, trail, spikes, debris, beam, burst, shake, flash, pillar, hero(sun), rays, meteor, charge, aura |
| The Sun Who Sails | M1 | M1 string | 13 | burst, ring, slash, charge, shake |
| The Sun Who Sails | Awaken | Boat of a Million Years | 14 | darken, aura, burst, shield, charge, rays, lift, hero(crown), flash, pillar, ring, shake |
| ??? | Z | Emperor's Night | 8 | darken, burst, charge, zone, ring, shake |
| ??? | X | The Door Behind the Stars | 6 | burst, ring, zone, slash |
| ??? | C | Tithe of Light | 8 | tether, burst, charge, aura |
| ??? | V | Every Lamp Goes Out | 8 | darken, charge, burst, slash, cone, shake |
| ??? | F | The Eye Behind the Sky | 22 | darken, field, ring, hero(eye), flash, pillar, shake, charge, cracks, burst, aura |
| ??? | M1 | M1 string | 11 | slash, burst, beam, trail, ring |
| ??? | Awaken | The Night Unmasked | 12 | darken, burst, hero(crown), flash, pillar, ring, shake, aura |
