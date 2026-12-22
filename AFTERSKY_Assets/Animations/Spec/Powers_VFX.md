# Constellation powers: effects (v5)

Every ability's effects are written into its own choreography: each beat of the animation can carry effect cues (`FX(...)`), which become a marker on the clip plus a layer in the recipe. So the effects are staged with the motion: a gather cue on the wind-up, the burst on the hit, follow-ups on later hits, an aftermath during the held finish. Palette, element and motif per ability carry over from v3 (picked from the ability's own VFX description).

* **Recipes:** `Animations/Spec/Powers_VFX.json` and `Animations/Roblox/PowerVFXMap.lua` (generated).
* **Runtime:** `Animations/Roblox/PowerVFX.lua` plays a recipe on a DataAnimator track's markers. `Phase = "Release"` plays `ReleaseLayers` (the hold version: the same cues, 35% bigger), `Phase = "Charge"` loops the `Hold` layers until stopped.
* **Strike / Motion:** `PowerVFX.GetStrike(kit, key, hit, phase)` and `GetMotion(kit, key)` return what the hits do (shape, reach, knock, one time per hit window) and how the caster travels. Pass phase `"Release"` for the hold version. A strike with `damage = false` marks a harmless moment (a nudge, a blessing, a trap arming): apply the effect, deal no damage, skip the hitstop.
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
| Leonidas | X | Molon Labe | 12 | charge, spikes, cone, burst, flash, shake, slash, ring |
| Leonidas | C | Fight in the Shade | 14 | darken, hero(arrows), zone, shield, ring, burst, charge, projectile, hero(spear), shake |
| Leonidas | V | Spear, Sword, Bare Hands | 17 | charge, ring, slash, cone, burst, shake, hero(hand) |
| Leonidas | F | Go Tell the Spartans | 29 | darken, field, ring, burst, cyclone, flash, shake, cracks, hero(colossus), pillar, rays, lift, debris, slash, aura |
| Leonidas | ShieldWall | ShieldWall | 1 | ring |
| Leonidas | LastStand | LastStand | 0 |  |
| Leonidas | CoverTwo | CoverTwo | 2 | shield, burst |
| Leonidas | ColossusSweep | ColossusSweep | 4 | slash, ring, burst, shake |
| Leonidas | M1 | M1 string | 9 | cone, burst, ring, shake |
| Leonidas | Awaken | The Stone Lion of Thermopylae | 17 | darken, aura, lift, charge, ring, flash, hero(lion), pillar, burst, shake, trail, debris |
| Joan of Arc | Z | Jhesus Maria | 12 | charge, rays, slash, burst, shake, tether, cyclone, ring |
| Joan of Arc | X | All Is Yours, Go In! | 11 | charge, trail, burst, flash, shake, slash, ring, aura |
| Joan of Arc | C | The Bolt at Les Tourelles | 11 | burst, charge, pillar, flash, ring, projectile, beam, shake |
| Joan of Arc | V | The Bells of Orleans | 18 | hero(halo), charge, zone, cracks, ring, burst, shake, flash |
| Joan of Arc | F | Crowned at Reims | 28 | darken, field, hero(sigil), ring, rays, lift, flash, pillar, cyclone, burst, aura, shake, zone |
| Joan of Arc | Z_Heard | Jhesus Maria (Heard) | 7 | ring, charge, slash, cyclone, burst, shake |
| Joan of Arc | FlagGuard | FlagGuard | 2 | cyclone, burst |
| Joan of Arc | SaintSpeaks | SaintSpeaks | 2 | ring, burst |
| Joan of Arc | BannerAblaze | BannerAblaze | 1 | burst |
| Joan of Arc | Toll | Toll | 3 | ring, burst, shake |
| Joan of Arc | M1 | M1 string | 10 | cone, burst, slash, pillar, shake |
| Joan of Arc | Awaken | The Heart That Would Not Burn | 16 | darken, aura, pillar, charge, flash, hero(angel), burst, ring, shake, rays, cyclone |
| Tesla | Z | War of the Currents | 11 | lightning, charge, projectile, flash, shake, burst |
| Tesla | X | Earthquake Machine | 11 | charge, ring, cracks, burst, shake, spikes, debris, flash |
| Tesla | C | Rotating Magnetic Field | 11 | charge, hero(gear), zone, ring, cyclone, lightning, burst, shake |
| Tesla | V | World Wireless System | 22 | zone, cracks, charge, hero(lattice), lightning, ring, shake, flash, burst |
| Tesla | F | Teleforce | 20 | darken, pillar, lift, field, charge, tether, hero(eye), beam, cracks, flash, shake, burst, ring, lightning |
| Tesla | M1Hold | M1Hold | 4 | charge, flash, burst, ring |
| Tesla | FlipTell | FlipTell | 1 | burst |
| Tesla | BeamAim | BeamAim | 0 |  |
| Tesla | M1 | M1 string | 12 | burst, lightning, cone, charge, flash, shake |
| Tesla | Awaken | The White Pigeon's Light | 16 | darken, charge, hero(dove), pillar, rays, flash, lightning, burst, ring, shake, aura, cyclone |
| Archimedes | Z | Dos Moi Pou Sto | 9 | hero(sigil), charge, cracks, debris, burst, pillar, ring, shake |
| Archimedes | X | The Iron Hand | 8 | hero(claw), tether, burst, shake, ring, debris |
| Archimedes | C | Noli Turbare Circulos Meos | 10 | zone, burst, ring, spikes, shake |
| Archimedes | V | Mirrors of Syracuse | 18 | rays, summon, pillar, shake, charge, beam, zone, flash, burst |
| Archimedes | F | Move the Earth | 19 | darken, field, burst, cracks, hero(lever), rays, lift, debris, spikes, shake, ring, flash |
| Archimedes | Sunbeam | Sunbeam | 3 | beam, charge, burst |
| Archimedes | Refract | Refract | 2 | burst, ring |
| Archimedes | QED | QED | 1 | burst |
| Archimedes | VertexSwing | VertexSwing | 5 | burst, ring, debris, shake |
| Archimedes | M1 | M1 string | 10 | cone, burst, slash, ring, shake |
| Archimedes | Awaken | The Sphere and the Cylinder | 14 | darken, ring, charge, flash, hero(sun), pillar, burst, shake, aura, slash |
| Boudica | Z | The Hare from Her Cloak | 11 | charge, projectile, hero(fox), burst, shake, trail, ring |
| Boudica | X | Tribe After Tribe | 13 | hero(horse), burst, ring, trail, cracks, shake |
| Boudica | C | Andraste's Grove | 11 | zone, cracks, hero(oak), pillar, shake, cyclone, ring, debris, burst |
| Boudica | V | Londinium Burns | 11 | charge, projectile, shake, hero(colonnade), cracks, spikes, meteor, ring, burst, zone |
| Boudica | F | Win or Perish | 26 | darken, ring, field, charge, projectile, shake, hero(fox), hero(avatar), aura, pillar, flash, burst |
| Boudica | Finale | Finale | 7 | ring, cracks, burst, debris, flash, shake |
| Boudica | EmberPass | EmberPass | 2 | burst |
| Boudica | RebellionHigh | RebellionHigh | 1 | burst |
| Boudica | M1 | M1 string | 9 | cone, burst, ring, slash, shake |
| Boudica | Awaken | Andraste Answers | 15 | darken, burst, rays, charge, pillar, flash, hero(fox), ring, shake, aura |
| Sun Tzu | Z | Feign Inability | 17 | flash, burst, charge, cone, slash, shake |
| Sun Tzu | X | Fall Like a Thunderbolt | 16 | darken, charge, lightning, trail, flash, slash, burst, shake |
| Sun Tzu | C | Half Across the River | 15 | charge, zone, slash, burst, hero(wave), flash, shake, ring |
| Sun Tzu | V | Gongs, Drums, Banners and Flags | 23 | pillar, burst, zone, charge, projectile, ring, shake, flash |
| Sun Tzu | F | The Thirteen Chapters | 65 | darken, field, charge, burst, zone, rays, flash, pillar, shake, hero(eye), ring |
| Sun Tzu | M1Hold | M1Hold | 2 | projectile, burst |
| Sun Tzu | Feint | Feint | 1 | burst |
| Sun Tzu | KnowingLook | KnowingLook | 1 | burst |
| Sun Tzu | M1 | M1 string | 13 | slash, burst, cone, ring, shake |
| Sun Tzu | Awaken | The Fall of Ying | 26 | darken, burst, charge, hero(ghosts), flash, ring, shake, aura, cyclone, pillar, slash, cracks |
| Hannibal | Z | Surus | 15 | ring, burst, hero(elephant), shake, debris, cracks |
| Hannibal | X | Torches on the Horns | 19 | charge, burst, hero(ox), flash, shake, cracks, debris, ring |
| Hannibal | C | Find a Way or Make One | 18 | burst, charge, trail, spikes, debris, flash, shake, zone, ring |
| Hannibal | V | Cannae | 16 | hero(wall), zone, tether, burst, slash, shake, hero(horse), cone, ring, flash |
| Hannibal | F | Hannibal at the Gates | 18 | darken, field, ring, shake, hero(elephant), cracks, flash, aura, burst |
| Hannibal | TuskSweep | TuskSweep | 3 | slash, burst, shake |
| Hannibal | TrunkToss | TrunkToss | 3 | burst, ring, shake |
| Hannibal | Stampede | Stampede | 9 | burst, trail, ring, flash, shake |
| Hannibal | SlopeSlam | SlopeSlam | 6 | burst, trail, ring, shake |
| Hannibal | OverTheAlps | OverTheAlps | 5 | burst, debris, flash, shake |
| Hannibal | PincerGuard | PincerGuard | 1 | burst |
| Hannibal | RideSurus | RideSurus | 0 |  |
| Hannibal | M1 | M1 string | 10 | slash, burst, ring, shake |
| Hannibal | Awaken | The Oath at the Altar | 19 | darken, burst, charge, pillar, cyclone, hero(storm), flash, ring, aura, shake, slash |
| Spartacus | Z | Shackles of Capua | 13 | charge, ring, tether, burst, flash, shake, cracks, debris |
| Spartacus | X | Kitchen Knives and Spits | 13 | charge, burst, projectile, flash, ring, tether, slash, shake |
| Spartacus | C | Vines of Vesuvius | 11 | slash, tether, burst, trail, ring, cracks, shake |
| Spartacus | V | The Fasces of Varinius | 14 | charge, hero(axe), zone, ring, cracks, debris, flash, shake, spikes, burst |
| Spartacus | F | The Charge at the Silarus | 31 | darken, burst, field, cracks, lift, ring, shake, spikes, flash, trail, slash, cyclone, hero(chains), rays, pillar, debris, zone |
| Spartacus | BreakFree | BreakFree | 5 | charge, burst, ring, flash, shake |
| Spartacus | ChainsTaken | ChainsTaken | 2 | tether, burst |
| Spartacus | Unchained | Unchained | 1 | burst |
| Spartacus | M1 | M1 string | 10 | slash, burst, ring, shake |
| Spartacus | Awaken | The Army of the Unchained | 20 | darken, aura, charge, lift, tether, rays, flash, pillar, burst, hero(army), ring, shake |
| Nzinga | Z | The Seat at Luanda | 16 | charge, zone, cracks, pillar, debris, burst, ring, shake, slash, trail |
| Nzinga | X | Two Axes, One River | 12 | charge, cone, projectile, burst, tether, shake |
| Nzinga | C | A Mat for the Governor | 8 | charge, projectile, tether, burst, ring, shake |
| Nzinga | V | Kindonga Islands | 16 | ring, zone, spikes, shake, charge, burst, slash, pillar |
| Nzinga | F | Queen of Ndongo and Matamba | 25 | darken, ring, shake, field, lift, rays, tether, cone, burst, hero(axe), charge, flash, meteor, cracks, zone |
| Nzinga | CordSnap | CordSnap | 6 | tether, burst, ring, shake |
| Nzinga | Stumble | Stumble | 3 | burst, ring |
| Nzinga | Decreed | Decreed | 2 | aura, burst |
| Nzinga | M1 | M1 string | 13 | slash, burst, ring, tether, projectile, shake |
| Nzinga | Awaken | Ngola of Two Kingdoms | 15 | darken, aura, lift, charge, rays, cyclone, flash, hero(crown), pillar, burst, ring, shake, zone |
| Alexander | Z | Gordian Cut | 9 | hero(sigil), charge, cone, slash, burst, flash, shake |
| Alexander | X | Ox-Head's Charge | 12 | flash, hero(horse), cone, trail, burst, ring, cracks, shake |
| Alexander | C | Barley-Meal City | 10 | zone, burst, cone, hero(dove), cyclone |
| Alexander | V | The Gap at Gaugamela | 17 | tether, charge, hero(army), trail, burst, cone, beam, flash, shake, ring |
| Alexander | F | To the Strongest | 21 | darken, burst, rays, field, charge, slash, cracks, summon, trail, ring, shake, hero(sun), flash, pillar, zone |
| Alexander | Weep | Weep | 4 | aura, burst, rays, flash |
| Alexander | WorldSized | WorldSized | 2 | burst, aura |
| Alexander | MallianWall | MallianWall | 2 | shield, ring |
| Alexander | Ride | Ride | 2 | trail, burst |
| Alexander | MountedThrust | MountedThrust | 2 | beam, burst |
| Alexander | Caught | Caught | 3 | spikes, burst, shake |
| Alexander | M1 | M1 string | 9 | slash, burst, ring, beam, shake |
| Alexander | Awaken | Lord of Asia | 15 | darken, aura, burst, charge, lift, flash, pillar, hero(army), ring, shake, cyclone, slash |
| Cleopatra | Z | Rolled in the Bedroll | 12 | charge, trail, burst, cyclone, ring, flash |
| Cleopatra | X | Basket of Figs | 14 | burst, projectile, zone, ring |
| Cleopatra | C | Pearl in Vinegar | 9 | burst, ring, aura, charge |
| Cleopatra | V | Purple Sails at Tarsus | 14 | hero(wave), cone, summon, trail, burst, tether, ring, shake |
| Cleopatra | F | Queen of Kings | 23 | darken, field, cyclone, pillar, lift, ring, flash, hero(serpent), burst, aura, shake, cone, charge, beam |
| Cleopatra | Redirect | Redirect | 2 | slash, burst |
| Cleopatra | Charming | Charming | 2 | aura, burst |
| Cleopatra | NineTongues | NineTongues | 3 | ring, burst |
| Cleopatra | Sail | Sail | 2 | burst, trail |
| Cleopatra | FangStrike | FangStrike | 2 | beam, burst |
| Cleopatra | M1 | M1 string | 10 | tether, burst, slash, beam, shake |
| Cleopatra | Awaken | Descended of So Many Kings | 14 | darken, aura, lift, charge, rays, flash, hero(wings), pillar, burst, ring, shake, summon |
| Rasputin | Z | Cakes and Madeira | 10 | charge, burst, projectile |
| Rasputin | X | The Torn Epaulette | 18 | aura, burst, flash, trail, tether, ring, shake |
| Rasputin | C | Hole in the Ice | 23 | charge, cracks, burst, ring, shake, trail, pillar, debris |
| Rasputin | V | Letter to the Tsar | 15 | charge, burst, zone, ring, flash, cyclone, spikes, shake |
| Rasputin | F | The Raised Hand | 38 | darken, charge, cracks, lift, ring, field, flash, shake, burst, trail, spikes, pillar, hero(hand), rays, slash, zone |
| Rasputin | DeathSave | DeathSave | 9 | shield, burst, ring, flash, shake, tether |
| Rasputin | Telegram | Telegram | 3 | charge, burst |
| Rasputin | M1 | M1 string | 13 | burst, ring, slash, charge, cone, shake |
| Rasputin | Awaken | The Fourth Death | 21 | darken, aura, burst, shake, lift, charge, rays, flash, hero(halo), pillar, ring |
| Houdini | Z | Bess on the Trunk | 12 | cyclone, burst, projectile, tether, pillar, flash, ring |
| Houdini | X | The Mirror Cuffs | 10 | ring, charge, slash, projectile, burst, tether |
| Houdini | C | Walking Through a Brick Wall | 10 | hero(wall), debris, burst, cracks, ring, shake |
| Houdini | V | Overboard Box | 16 | zone, pillar, burst, meteor, ring, shake, flash, debris |
| Houdini | F | Rosabelle, Believe | 37 | darken, rays, ring, charge, field, burst, flash, shake, hero(cage), pillar, slash, cone, zone |
| Houdini | Expose | Expose | 3 | burst, tether |
| Houdini | KeyTwirl | KeyTwirl | 1 | burst |
| Houdini | M1 | M1 string | 11 | slash, burst, ring, charge, cone, shake |
| Houdini | Awaken | The Handcuff King | 14 | darken, aura, charge, lift, flash, hero(halo), burst, pillar, ring, shake |
| Leonardo | Z | Thirty-Three Barrels | 16 | slash, burst, charge, cone, zone, shake, summon, ring |
| Leonardo | X | Carro Armato | 12 | burst, zone, ring, shake, summon, shield, debris |
| Leonardo | C | Ornithopter | 17 | burst, ring, zone, charge, trail, shake |
| Leonardo | V | Balestra Gigante | 19 | slash, burst, beam, summon, charge, projectile, shake, debris, ring, flash |
| Leonardo | F | Lion of Lilies | 23 | darken, field, burst, slash, lift, hero(lion), pillar, ring, flash, shake, cone, charge, zone |
| Leonardo | C_Build | Ornithopter (Build) | 6 | summon, burst, ring, trail |
| Leonardo | Scribble | Scribble | 1 | burst |
| Leonardo | LionSwipe | LionSwipe | 2 | slash |
| Leonardo | LionPounce | LionPounce | 4 | trail, ring, debris, shake |
| Leonardo | LionRoar | LionRoar | 3 | cone, ring, shake |
| Leonardo | Pilot | Pilot | 1 | burst |
| Leonardo | M1 | M1 string | 11 | slash, burst, cone, ring, shake |
| Leonardo | Awaken | The Vitruvian Man | 15 | darken, burst, zone, charge, rays, flash, hero(sigil), pillar, ring, shake, aura, slash |
| Galileo | Z | Starry Messenger | 11 | ring, burst, charge, projectile, flash, shake |
| Galileo | X | Pendulum of Pisa | 15 | charge, tether, slash, burst, ring, cracks, shake |
| Galileo | C | Inclined Plane | 18 | beam, burst, shield, charge, aura, trail, ring, flash, shake, debris |
| Galileo | V | Projecting the Sun | 24 | burst, charge, rays, ring, hero(sun), zone, flash |
| Galileo | F | Jupiter Descends | 26 | darken, field, charge, hero(moon), lift, rays, ring, tether, slash, burst, flash, pillar, cracks, debris, shake, zone |
| Galileo | MoonCatch | MoonCatch | 2 | burst, ring |
| Galileo | SoftLanding | SoftLanding | 3 | ring, burst |
| Galileo | M1 | M1 string | 13 | burst, ring, slash, cone, shake |
| Galileo | Awaken | The Sun at the Center | 19 | darken, ring, shake, hero(sun), charge, lift, flash, pillar, burst, aura, field |
| Ada Lovelace | Z | Jacquard Cards | 11 | burst, charge, projectile, cone, shake, ring |
| Ada Lovelace | X | Flyology | 17 | hero(wings), burst, ring, debris, cracks, shake, trail |
| Ada Lovelace | C | No Pretensions to Originate | 15 | charge, burst, projectile, tether, shake, ring |
| Ada Lovelace | V | Twenty-Four Thousand Cards | 22 | zone, ring, hero(sigil), burst, slash, flash, shake |
| Ada Lovelace | F | Note G | 29 | darken, hero(tower), lift, rays, burst, cone, summon, charge, flash, beam, ring, pillar, shake, zone |
| Ada Lovelace | Z_Run | Jacquard Cards (Run) | 10 | hero(gear), burst, charge, projectile, cone, shake, ring |
| Ada Lovelace | Recording | Recording | 2 | burst |
| Ada Lovelace | CardPunched | CardPunched | 3 | burst, trail |
| Ada Lovelace | M1 | M1 string | 11 | tether, slash, burst, shake |
| Ada Lovelace | Awaken | The Engine That Was Built | 17 | darken, burst, cyclone, aura, lift, flash, pillar, ring, hero(gear), shake, field |
| Mansa Musa | Z | The Atlas Nugget | 11 | charge, burst, projectile, ring, zone, shake |
| Mansa Musa | X | Staffs of Gold Before Him | 11 | summon, burst, charge, trail, spikes, ring, zone, shake |
| Mansa Musa | C | The Cairo Market | 16 | burst, zone, ring, shake, pillar, flash, slash |
| Mansa Musa | V | The Caravan Circles the King | 20 | hero(horse), ring, burst, charge, shake, zone |
| Mansa Musa | F | Twelve Years of Cheap Gold | 26 | field, lift, rays, hero(coins), burst, aura, ring, flash, meteor, debris, shake, zone |
| Mansa Musa | Payment | Payment | 3 | burst |
| Mansa Musa | InDebt | InDebt | 1 | burst |
| Mansa Musa | DustSlip | DustSlip | 2 | burst, trail |
| Mansa Musa | M1 | M1 string | 10 | burst, ring, slash, shake |
| Mansa Musa | Awaken | The King on the Catalan Atlas | 14 | rays, hero(crown), charge, flash, pillar, burst, ring, shake, hero(sun), aura, lift, field |
| Ching Shih | Z | Bow Chaser | 13 | summon, ring, charge, projectile, burst, flash, shake, debris |
| Ching Shih | X | Grapnels from the Rail | 11 | slash, summon, tether, burst, shake, ring |
| Ching Shih | C | Taken for Ransom | 14 | summon, burst, tether, slash, ring, debris, shake, charge, flash |
| Ching Shih | V | Battle of the Tiger's Mouth | 26 | hero(wave), darken, burst, charge, cone, shake, trail, ring, debris |
| Ching Shih | F | Six Flags of the Confederation | 33 | darken, pillar, flash, field, shake, ring, hero(wave), cone, burst, rays, cracks, debris, zone |
| Ching Shih | FlagMark | FlagMark | 1 | burst |
| Ching Shih | Blocked | Blocked | 1 | burst |
| Ching Shih | M1 | M1 string | 11 | slash, burst, ring, shake |
| Ching Shih | Awaken | Retired Undefeated | 13 | darken, burst, cyclone, aura, flash, pillar, ring, shake, hero(wave), field |
| Tomoe Gozen | Z | Kabura-ya | 12 | charge, burst, projectile, flash, shake, ring, cone, slash |
| Tomoe Gozen | X | Down the Steepest Slope | 14 | hero(horse), burst, charge, trail, slash, ring, shake |
| Tomoe Gozen | C | Against the Saddle | 16 | charge, tether, trail, burst, hero(horse), ring, slash, debris, shake |
| Tomoe Gozen | V | Ikki Tosen | 12 | spikes, ring, shake, burst, slash, cyclone |
| Tomoe Gozen | F | The Charge at Awazu | 31 | darken, field, hero(ghosts), ring, burst, summon, flash, trail, slash, tether, rays, pillar, cracks, debris, shake, zone |
| Tomoe Gozen | X_Duel | Down the Steepest Slope (Duel) | 14 | hero(horse), burst, charge, trail, ring, shake |
| Tomoe Gozen | C_Duel | Against the Saddle (Duel) | 13 | charge, tether, trail, burst, hero(horse), ring, cracks, shake |
| Tomoe Gozen | V_Duel | Ikki Tosen (Duel) | 15 | spikes, ring, shake, burst, trail, slash |
| Tomoe Gozen | CrowdSweep | CrowdSweep | 4 | slash, burst, ring |
| Tomoe Gozen | MountedRide | MountedRide | 0 |  |
| Tomoe Gozen | MountedSweep | MountedSweep | 2 | slash, burst |
| Tomoe Gozen | Unbroken | Unbroken | 2 | ring, burst |
| Tomoe Gozen | Nanori | Nanori | 2 | burst, ring |
| Tomoe Gozen | M1 | M1 string | 10 | slash, burst, ring, shake |
| Tomoe Gozen | Awaken | The Pine Grove at Awazu | 17 | darken, burst, zone, charge, flash, hero(horse), pillar, ring, shake, summon, aura, trail |
| The Tortoise | Z | Plod On | 16 | charge, ring, cone, burst, shake |
| The Tortoise | X | The Fox Drops the Flag | 18 | summon, burst, cracks, tether, flash, ring, charge, shake, spikes |
| The Tortoise | C | Never Once Stopped | 14 | ring, charge, burst, cracks, shield, shake |
| The Tortoise | V | The Hare Wakes Too Late | 17 | hero(fox), zone, burst, ring, flash, shake |
| The Tortoise | F | The Winning Post | 36 | darken, slash, field, charge, ring, flash, hero(colossus), burst, pillar, spikes, shake, cracks, debris, aura |
| The Tortoise | Hush | Hush | 1 | burst |
| The Tortoise | Unhurried | Unhurried | 2 | ring, burst |
| The Tortoise | ChampionStomp | ChampionStomp | 4 | ring, burst, cracks, shake |
| The Tortoise | M1 | M1 string | 15 | ring, burst, shake, slash, cone, cracks |
| The Tortoise | Awaken | The One Who Won Slowly | 18 | darken, zone, burst, lift, charge, flash, hero(crown), pillar, ring, shake, aura, cracks |
| Icarus | Z | Leap from the Cretan Cliff | 15 | burst, ring, charge, cyclone, shake, trail, hero(wings), flash |
| Icarus | X | Wax Softened by His Thumb | 9 | charge, burst, projectile, ring, cracks |
| Icarus | C | Neither Sea Nor Sun | 13 | aura, burst, charge, ring, flash, shake |
| Icarus | V | Drawn to the Open Sky | 22 | rays, charge, zone, cyclone, trail, burst, aura, pillar, ring, flash, shake |
| Icarus | F | The Wax Gives Way | 29 | darken, ring, rays, aura, charge, flash, trail, burst, hero(meteor), cyclone, zone, pillar, cracks, debris, shake |
| Icarus | Z_Air | Leap from the Cretan Cliff (Air) | 10 | charge, burst, trail, cone, shake, ring |
| Icarus | AirSlash1 | AirSlash1 | 2 | slash, burst |
| Icarus | AirSlash2 | AirSlash2 | 2 | slash, burst |
| Icarus | AirSlash3 | AirSlash3 | 2 | slash, burst |
| Icarus | AirSpike | AirSpike | 4 | cone, ring, burst, shake |
| Icarus | Meltdown | Meltdown | 9 | burst, flash, trail, ring, cracks, shake |
| Icarus | M1 | M1 string | 11 | slash, burst, ring, cone, shake |
| Icarus | Awaken | The Boy Who Touched the Sun | 17 | darken, burst, ring, hero(sun), flash, pillar, aura, shake, trail |
| The Big Bad Wolf | Z | I'll Huff | 10 | charge, burst, cone, flash, shake, ring |
| The Big Bad Wolf | X | Down the Chimney | 14 | charge, burst, ring, trail, pillar, cracks, debris, shake |
| The Big Bad Wolf | C | Little Pig, Let Me Come In | 19 | burst, ring, charge, cone, hero(tornado), shake, debris, flash |
| The Big Bad Wolf | V | All the Better to Eat You With | 13 | burst, flash, charge, ring, shake, hero(wolf), trail, cone |
| The Big Bad Wolf | F | Then I'll Blow Your House In | 30 | darken, field, lift, ring, charge, shake, flash, hero(wolf), pillar, burst, debris, cone, zone |
| The Big Bad Wolf | ScaldedHop | ScaldedHop | 4 | burst, ring |
| The Big Bad Wolf | GreatClaw1 | GreatClaw1 | 5 | slash, burst, shake |
| The Big Bad Wolf | GreatClaw2 | GreatClaw2 | 5 | slash, burst, shake |
| The Big Bad Wolf | GreatClaw3 | GreatClaw3 | 9 | slash, ring, burst, shake |
| The Big Bad Wolf | GreatIdle | GreatIdle | 0 |  |
| The Big Bad Wolf | GreatRun | GreatRun | 0 |  |
| The Big Bad Wolf | GreatJump | GreatJump | 4 | burst, ring, debris, shake |
| The Big Bad Wolf | GrannyIdle | GrannyIdle | 0 |  |
| The Big Bad Wolf | GrannyWalk | GrannyWalk | 0 |  |
| The Big Bad Wolf | SwollenChest | SwollenChest | 0 |  |
| The Big Bad Wolf | Swallow | Swallow | 0 |  |
| The Big Bad Wolf | M1 | M1 string | 19 | slash, burst, trail, ring, shake |
| The Big Bad Wolf | Awaken | The Wolf Who Blew Down Brick | 19 | darken, aura, charge, hero(wall), ring, shake, lift, flash, cone, burst, rays |
| The Monkey King | Z | The Needle Behind His Ear | 10 | charge, burst, projectile, flash, trail, ring, slash |
| The Monkey King | X | The Sea-Stilling Pillar | 14 | burst, ring, cracks, charge, shake, hero(pillar), pillar, slash |
| The Monkey King | C | A Mouthful of Plucked Hairs | 10 | burst, charge, cone, summon, shake, ring |
| The Monkey King | V | A Hundred Thousand Heavenly Soldiers | 13 | charge, slash, ring, cyclone, burst, shake |
| The Monkey King | F | The Great Sage Was Here | 36 | darken, field, charge, burst, ring, trail, hero(spear), rays, flash, pillar, cracks, debris, shake, zone |
| The Monkey King | CloudSomersault | CloudSomersault | 6 | burst, ring, trail, charge |
| The Monkey King | GrowStaff | GrowStaff | 3 | flash, burst, ring |
| The Monkey King | M1 | M1 string | 14 | burst, ring, slash, trail, shake |
| The Monkey King | Awaken | Victorious Fighting Buddha | 18 | darken, hero(egg), cracks, charge, burst, flash, pillar, ring, shake, aura, rays |
| The Boy Who Cried Wolf | Z | Cry from the Hilltop | 11 | charge, ring, cone, summon, burst, shake, trail |
| The Boy Who Cried Wolf | X | The Villagers Come Running | 10 | burst, ring, charge, hero(army), cracks, shake |
| The Boy Who Cried Wolf | C | This Time It's Real | 11 | charge, slash, ring, burst, flash, shake |
| The Boy Who Cried Wolf | V | The Wolf Scatters the Flock | 17 | charge, ring, burst, hero(wolf), trail, shake |
| The Boy Who Cried Wolf | F | Nobody Came | 21 | charge, darken, field, ring, shake, rays, summon, hero(wolf), burst, flash, debris, slash, zone |
| The Boy Who Cried Wolf | CrossedFingers | CrossedFingers | 1 | burst |
| The Boy Who Cried Wolf | CryFails | CryFails | 2 | ring, burst |
| The Boy Who Cried Wolf | M1 | M1 string | 10 | slash, burst, tether, ring, shake |
| The Boy Who Cried Wolf | Awaken | The Warning Heard | 16 | darken, aura, ring, burst, charge, flash, hero(beacon), pillar, shake, cyclone, rays |
| Baba Yaga | Z | Mortar, Pestle and Broom | 14 | charge, burst, trail, ring, shake |
| Baba Yaga | X | Three Pairs of Hands | 5 | burst, charge, cone |
| Baba Yaga | C | The Skull Lantern | 11 | charge, burst, beam, flash |
| Baba Yaga | V | Little Hut, Turn Around | 14 | zone, cracks, burst, cyclone, hero(hut), ring, debris, shake |
| Baba Yaga | F | My Bright Day, My Red Sun, My Dark Night | 29 | darken, field, spikes, zone, ring, shake, flash, rays, summon, trail, charge, cyclone, hero(horse), burst, pillar, slash |
| Baba Yaga | MortarRide | MortarRide | 4 | trail, burst |
| Baba Yaga | SniffOut | SniffOut | 3 | lift, trail, burst |
| Baba Yaga | M1 | M1 string | 11 | burst, ring, trail, slash, debris, shake |
| Baba Yaga | Awaken | The Bone Mother | 22 | darken, charge, zone, burst, lift, rays, flash, hero(avatar), pillar, ring, shake, aura, cyclone, cracks, debris |
| The Snow Queen | Z | A Splinter in the Eye | 10 | burst, charge, flash, ring, trail, projectile |
| The Snow Queen | X | The Great White Sleigh | 12 | charge, burst, hero(swan), trail, tether, ring, shake |
| The Snow Queen | C | It Slipped and Shattered | 14 | charge, burst, flash, ring, shake, zone, cracks |
| The Snow Queen | V | The Word Was Eternity | 16 | cracks, charge, zone, spikes, burst, flash, ring, shake |
| The Snow Queen | F | A Hundred Halls of Drifted Snow | 20 | darken, rays, field, lift, spikes, zone, ring, shake, summon, trail, hero(crystal), charge, flash, projectile, burst |
| The Snow Queen | SleighTow | SleighTow | 3 | trail, tether, burst |
| The Snow Queen | SecondKiss | SecondKiss | 3 | charge, burst, ring |
| The Snow Queen | M1 | M1 string | 10 | slash, burst, ring, flash |
| The Snow Queen | Awaken | Queen of the Mirror of Reason | 18 | darken, zone, cracks, ring, charge, rays, flash, hero(crown), pillar, burst, shake, aura, cyclone, lift |
| The Headless Horseman | Z | Hurled from the Stirrups | 11 | charge, burst, projectile, tether, shake |
| The Headless Horseman | X | Gallop for the Church Bridge | 18 | zone, pillar, charge, trail, ring, burst, slash, shake |
| The Headless Horseman | C | Something Huge in the Gloom | 13 | darken, burst, hero(avatar), charge, ring, flash, shake, slash, zone |
| The Headless Horseman | V | The Shattered Pumpkin | 12 | charge, burst, cracks, ring, debris, flash, shake, slash, aura |
| The Headless Horseman | F | Every Night He Rides | 28 | darken, charge, flash, ring, field, shake, hero(horse), pillar, burst, aura, trail, slash, rays, cracks, debris, zone |
| The Headless Horseman | HeadAway | HeadAway | 2 | aura, burst |
| The Headless Horseman | Regrow | Regrow | 3 | burst, charge, flash |
| The Headless Horseman | Unhorsed | Unhorsed | 2 | burst, ring |
| The Headless Horseman | Remount | Remount | 3 | burst, trail, ring |
| The Headless Horseman | HessianCut | HessianCut | 3 | slash, burst, shake |
| The Headless Horseman | Daybreak | Daybreak | 14 | trail, rays, burst, ring, shake, flash, pillar |
| The Headless Horseman | M1 | M1 string | 14 | slash, burst, ring, debris, shake |
| The Headless Horseman | Awaken | The Rider Without a Name | 19 | darken, burst, charge, flash, hero(moon), pillar, ring, shake, trail, aura, rays |
| The Pied Piper | Z | Three Shrill Notes | 10 | burst, ring, charge, projectile, summon, tether |
| The Pied Piper | X | The Children Followed, Skipping | 16 | burst, ring, charge, cone, shake, trail, tether |
| The Pied Piper | C | Down into the Weser | 12 | summon, hero(wave), burst, charge, trail, ring, pillar, shake |
| The Pied Piper | V | The Door in the Koppen Hill | 13 | burst, hero(stone), rays, flash, zone, ring, debris, shake |
| The Pied Piper | F | The Day of Saints John and Paul | 12 | darken, cyclone, burst, flash, hero(clock), field, ring, summon |
| The Pied Piper | Tempo | Tempo | 4 | ring, burst |
| The Pied Piper | Collect | Collect | 3 | tether, burst, flash |
| The Pied Piper | PassThrough | PassThrough | 2 | burst, ring |
| The Pied Piper | HuntsmanPlay | HuntsmanPlay | 2 | ring |
| The Pied Piper | LastNote | LastNote | 10 | rays, lift, hero(coins), flash, ring, burst, cracks, shake, zone |
| The Pied Piper | M1 | M1 string | 10 | slash, burst, ring, projectile |
| The Pied Piper | Awaken | The Piper Who Was Never Paid | 17 | darken, burst, charge, ring, lift, flash, hero(ghosts), aura, cyclone, pillar |
| Rip Van Winkle | Z | Thunder Down the Hollow | 16 | charge, lightning, projectile, burst, ring, flash, shake, trail |
| Rip Van Winkle | X | The Stranger's Keg | 10 | charge, burst, projectile, shake, ring, lightning |
| Rip Van Winkle | C | Asleep in the Glen | 12 | zone, burst, aura, ring, cyclone, shake |
| Rip Van Winkle | V | Hudson's Crew at Ninepins | 17 | darken, zone, burst, hero(ghosts), ring, lightning, shake, spikes, debris |
| Rip Van Winkle | F | The Sign Over the Inn | 25 | darken, lightning, ring, shake, field, hero(clock), aura, burst, spikes, rays, flash, charge, pillar, cracks |
| Rip Van Winkle | MistBody | MistBody | 3 | burst, trail |
| Rip Van Winkle | CrewBall | CrewBall | 2 | lightning, burst |
| Rip Van Winkle | Yawn | Yawn | 1 | burst |
| Rip Van Winkle | WokenUp | WokenUp | 2 | burst |
| Rip Van Winkle | M1 | M1 string | 10 | slash, burst, ring, lightning, cone, shake |
| Rip Van Winkle | Awaken | Patriarch of the Village | 18 | darken, aura, ring, burst, hero(ghosts), lightning, rays, flash, pillar, shake |
| The Kitsune | Z | The Star Ball | 14 | charge, burst, ring, slash, projectile, shake, trail, aura |
| The Kitsune | X | The Lamps Go Out | 13 | darken, cyclone, ring, charge, flash, burst, pillar, shake, aura, rays, zone |
| The Kitsune | C | Rain from a Clear Sky | 17 | rays, burst, spikes, charge, tether, trail, ring, flash, shake |
| The Kitsune | V | The Killing Stone | 17 | darken, zone, hero(mountain), tether, shake, ring, debris, cracks, burst |
| The Kitsune | F | Golden Fur, White Face | 16 | darken, charge, cyclone, ring, flash, hero(fox), burst, pillar, slash, shake, aura |
| The Kitsune | Possess | Possess | 3 | charge, burst, trail |
| The Kitsune | NineTails | NineTails | 2 | aura, burst |
| The Kitsune | TailLoss | TailLoss | 2 | burst |
| The Kitsune | PearlPickup | PearlPickup | 3 | trail, burst, aura |
| The Kitsune | TailSweep | TailSweep | 2 | slash, burst |
| The Kitsune | Bound | Bound | 5 | trail, ring, burst, shake |
| The Kitsune | NinthBound | NinthBound | 9 | charge, ring, trail, flash, pillar, burst, cracks, shake |
| The Kitsune | M1 | M1 string | 10 | slash, burst, cone, shake |
| The Kitsune | Awaken | Tenko, the Heavenly Fox | 19 | darken, aura, burst, ring, lift, rays, flash, hero(fox), pillar, shake |
| The Little Match Girl | Z | Struck Against the Wall | 14 | burst, charge, projectile, slash, flash, spikes, ring, aura |
| The Little Match Girl | X | The Great Iron Stove | 14 | summon, burst, charge, cone, flash, shake, aura, ring |
| The Little Match Girl | C | The Goose with Knife and Fork | 14 | burst, summon, zone, trail, debris, ring, rays, aura |
| The Little Match Girl | V | Candles That Became Stars | 14 | hero(fir), zone, charge, burst, rays, flash, meteor, pillar, ring, shake |
| The Little Match Girl | F | The Whole Bundle at Once | 21 | darken, burst, ring, charge, field, slash, flash, pillar, hero(avatar), shake, rays, lift, aura, meteor |
| The Little Match Girl | SparkPass | SparkPass | 3 | burst, trail |
| The Little Match Girl | Blaze | Blaze | 6 | charge, burst, ring, flash, aura |
| The Little Match Girl | Grandmother | Grandmother | 5 | flash, burst, hero(avatar), aura, ring |
| The Little Match Girl | Starlight | Starlight | 4 | meteor, burst |
| The Little Match Girl | SetDown | SetDown | 7 | rays, burst, ring, pillar, shake, aura |
| The Little Match Girl | M1 | M1 string | 10 | beam, burst, slash, cone, shake |
| The Little Match Girl | Awaken | No Cold, No Hunger, No Fear | 20 | darken, burst, charge, ring, rays, lift, flash, hero(sun), pillar, shake, aura |
| King Arthur | Z | Rightwise King Born | 19 | charge, ring, projectile, burst, shake, debris, trail, slash, flash, rays |
| King Arthur | X | Kneel, Rise a Knight | 10 | charge, burst, ring, flash, aura |
| King Arthur | C | The Grail Comes to Camelot | 15 | darken, ring, charge, flash, lightning, pillar, zone, shake, summon, burst, rays |
| King Arthur | V | The Table with No Head | 15 | zone, ring, hero(army), cracks, shake, spikes, burst, pillar, flash |
| King Arthur | F | Thrice Brandished Above the Mere | 28 | darken, charge, pillar, field, ring, burst, hero(hand), slash, shake, flash |
| King Arthur | ScabbardWard | ScabbardWard | 3 | shield, flash, burst |
| King Arthur | SeatKnight | SeatKnight | 2 | burst, summon |
| King Arthur | Recall | Recall | 4 | tether, charge, burst, flash |
| King Arthur | M1 | M1 string | 10 | slash, burst, beam, cone, shake |
| King Arthur | Awaken | Rex Quondam, Rexque Futurus | 19 | darken, burst, field, ring, rays, charge, flash, hero(crown), pillar, shake, aura, cyclone |
| Anansi | Z | Strings to Every Feast | 18 | charge, burst, tether, slash, ring, shake |
| Anansi | X | Osebo's Covered Pit | 13 | charge, burst, projectile, slash, zone, pillar, ring, shake |
| Anansi | C | The Gum Doll and the Yam Bowl | 6 | summon, burst, ring, charge, aura |
| Anansi | V | Shelter in My Calabash | 15 | burst, ring, trail, charge, projectile, slash, darken, zone, meteor |
| Anansi | F | Nyame's Box of Stories | 13 | darken, field, ring, burst, pillar, flash, aura, debris, shake |
| Anansi | Rafters | Rafters | 2 | burst, ring |
| Anansi | StealStory | StealStory | 3 | burst, flash |
| Anansi | TellStory | TellStory | 3 | burst, trail |
| Anansi | Pop | Pop | 5 | ring, burst, shake |
| Anansi | BoxSnap | BoxSnap | 8 | hero(box), charge, ring, burst, cracks, flash, shake |
| Anansi | Scuttle | Scuttle | 2 | ring |
| Anansi | M1 | M1 string | 12 | cone, ring, burst, trail, slash, shake |
| Anansi | Awaken | Anansesem | 16 | darken, rays, burst, charge, flash, hero(sigil), ring, cyclone, aura |
| Scheherazade | Z | The Jinni in the Fisherman's Jar | 16 | burst, aura, charge, ring, projectile, slash, hero(avatar), pillar, shake |
| Scheherazade | X | The Ebony Horse | 21 | hero(horse), trail, burst, ring, charge, cone, debris, shake |
| Scheherazade | C | Morning Overtook Her | 12 | darken, shield, ring, burst, cone, cyclone |
| Scheherazade | V | The Palace Built in a Night | 18 | burst, charge, pillar, hero(tower), ring, zone, shake, aura, hero(avatar), lift, debris |
| Scheherazade | F | Dawn After the Thousand and First Night | 21 | darken, charge, field, ring, burst, rays, hero(sun), flash, shake |
| Scheherazade | SmokeSlip | SmokeSlip | 3 | burst, ring |
| Scheherazade | Bookmark | Bookmark | 2 | ring, burst |
| Scheherazade | Cliffhanger | Cliffhanger | 0 |  |
| Scheherazade | Unheard | Unheard | 1 | burst |
| Scheherazade | M1 | M1 string | 12 | slash, burst, ring, cone, shake |
| Scheherazade | Awaken | Queen of a Thousand and One Nights | 15 | darken, burst, charge, ring, cyclone, hero(moon), flash, aura, trail |
| Medusa | Z | Turned at a Glance | 11 | burst, charge, ring, flash, cone, cracks |
| Medusa | X | Every Strand a Serpent | 12 | burst, charge, ring, projectile, slash, tether, flash |
| Medusa | C | Golden Wings of the Gorgons | 13 | charge, ring, burst, debris, shake, trail |
| Medusa | V | The Road of Statues | 12 | cracks, cone, charge, spikes, hero(army), burst, shake, flash, aura |
| Medusa | F | Seen Only in the Mirrored Shield | 21 | darken, aura, spikes, ring, shake, hero(eye), flash, burst, cone |
| Medusa | BackGlare | BackGlare | 2 | burst, ring |
| Medusa | Hover | Hover | 2 | zone, burst |
| Medusa | Reflected | Reflected | 3 | flash, burst |
| Medusa | M1 | M1 string | 12 | slash, burst, cyclone, cone, ring, shake |
| Medusa | Awaken | The Face on Every Shield | 15 | darken, aura, cracks, burst, hero(halo), ring, flash |
| Jack and the Beanstalk | Z | Right Up to the Sky | 21 | charge, cracks, burst, ring, debris, shake, hero(vine), pillar, flash, slash |
| Jack and the Beanstalk | X | Bags of the Giant's Gold | 13 | charge, slash, burst, projectile, ring, zone, shake |
| Jack and the Beanstalk | C | Under the Copper Lid | 9 | shield, ring, slash, burst, shake |
| Jack and the Beanstalk | V | Master! Master! | 12 | hero(sigil), ring, burst, pillar, flash, shake, darken, hero(storm) |
| Jack and the Beanstalk | F | Give Me an Axe! | 33 | darken, field, charge, cracks, burst, pillar, spikes, debris, shake, hero(colossus), ring, slash, flash, zone |
| Jack and the Beanstalk | Bong | Bong | 3 | ring, burst, shake |
| Jack and the Beanstalk | Earmuffs | Earmuffs | 0 |  |
| Jack and the Beanstalk | Hidden | Hidden | 1 | burst |
| Jack and the Beanstalk | Fum | Fum | 1 | burst |
| Jack and the Beanstalk | M1 | M1 string | 10 | slash, burst, cracks, projectile, ring |
| Jack and the Beanstalk | Awaken | Lord of the Castle in the Clouds | 16 | darken, aura, lift, burst, rays, flash, hero(tower), pillar, ring, shake, slash |
| Hansel and Gretel | Z | Hansel Took Her by the Hand | 11 | tether, charge, burst, cyclone, flash, slash, shake, cone, ring |
| Hansel and Gretel | X | Pebbles Like Silver Coins | 13 | burst, tether, spikes, flash, shake, slash, ring |
| Hansel and Gretel | C | One at a Time on the White Duck | 9 | hero(swan), trail, burst, ring, pillar, shake |
| Hansel and Gretel | V | Nibble, Nibble, Little Mouse | 14 | burst, hero(dove), ring, cracks, hero(gingerbread), debris, shake, zone |
| Hansel and Gretel | F | The Iron Door Slams Shut | 22 | darken, hero(oven), field, zone, tether, lift, charge, burst, slash, flash, ring, pillar, cone, shake |
| Hansel and Gretel | Z_Hansel | Hansel Took Her by the Hand (Hansel) | 10 | tether, burst, cyclone, flash, charge, projectile |
| Hansel and Gretel | Peel1 | Peel1 | 2 | cone, burst |
| Hansel and Gretel | Peel2 | Peel2 | 2 | slash, burst |
| Hansel and Gretel | Peel3 | Peel3 | 3 | slash, ring, burst |
| Hansel and Gretel | Broom | Broom | 3 | slash, ring, burst |
| Hansel and Gretel | LittleBone | LittleBone | 3 | burst, trail |
| Hansel and Gretel | M1 | M1 string | 11 | slash, projectile, burst, cone, ring |
| Hansel and Gretel | Awaken | Home with Pockets Full of Pearls | 17 | darken, aura, charge, ring, lift, flash, hero(moon), pillar, burst, shake, cyclone |
| Rumpelstiltskin | Z | Whirr, Whirr, Whirr | 14 | hero(gear), ring, burst, projectile, cone, tether, shake |
| Rumpelstiltskin | X | A Bigger Room Every Night | 12 | burst, charge, projectile, spikes, zone, flash, ring, shake |
| Rumpelstiltskin | C | Give Me What You Promised | 12 | burst, zone, tether, shake, ring |
| Rumpelstiltskin | V | By Morning, All Was Gold | 13 | hero(gear), ring, slash, tether, cyclone, flash, burst, shake |
| Rumpelstiltskin | F | Little Does My Lady Dream | 23 | darken, field, charge, pillar, burst, hero(letters), meteor, rays, flash, ring, cracks, debris, shake |
| Rumpelstiltskin | Guessed | Guessed | 7 | flash, burst, cracks, shake |
| Rumpelstiltskin | Whirl | Whirl | 2 | cyclone, burst |
| Rumpelstiltskin | Pocket | Pocket | 1 | burst |
| Rumpelstiltskin | M1 | M1 string | 11 | slash, burst, ring, charge, beam |
| Rumpelstiltskin | Awaken | The Name Nobody Guessed | 16 | darken, aura, burst, charge, lift, cyclone, slash, flash, hero(tornado), pillar, ring, shake |
| The Frog Prince | Z | Plitsch, Platsch Up the Marble Stairs | 16 | charge, trail, burst, ring, zone, shake |
| The Frog Prince | X | Her Favorite Plaything | 17 | burst, charge, projectile, ring |
| The Frog Prince | C | Wait! Take Me With You! | 17 | charge, tether, burst, trail, hero(crown), shake, ring |
| The Frog Prince | V | So Deep No One Could See the Bottom | 17 | ring, spikes, cracks, charge, zone, projectile, burst, pillar, flash, shake |
| The Frog Prince | F | Henry, the Carriage Is Breaking! | 34 | darken, ring, field, summon, rays, trail, burst, flash, pillar, aura, slash, beam, shake, cyclone, charge, hero(chains), cracks |
| The Frog Prince | Z_Prince | Plitsch, Platsch Up the Marble Stairs (Prince) | 8 | beam, trail, burst, slash |
| The Frog Prince | X_Prince | Her Favorite Plaything (Prince) | 6 | burst, projectile, ring |
| The Frog Prince | C_Prince | Wait! Take Me With You! (Prince) | 3 | pillar, shield, ring |
| The Frog Prince | Rapier1 | Rapier1 | 2 | beam, burst |
| The Frog Prince | Rapier2 | Rapier2 | 1 | slash |
| The Frog Prince | Rapier3 | Rapier3 | 1 | slash |
| The Frog Prince | Rapier4 | Rapier4 | 4 | beam, cone, ring, shake |
| The Frog Prince | CurseBreaks | CurseBreaks | 8 | flash, burst, pillar, ring, slash |
| The Frog Prince | CurseReturns | CurseReturns | 2 | burst |
| The Frog Prince | M1 | M1 string | 13 | slash, burst, ring, shake, charge, tether |
| The Frog Prince | Awaken | Home in the Carriage of Eight White Horses | 19 | darken, summon, aura, trail, burst, charge, lift, flash, hero(horse), pillar, ring, shake |
| Cinderella | Z | Lentils in the Ashes | 13 | burst, charge, cone, shake, hero(dove), ring |
| Cinderella | X | It Would Not Fit the Sisters | 8 | burst, charge, cyclone, projectile, ring |
| Cinderella | C | You Shall Go to the Ball! | 11 | charge, burst, flash, ring, shake, cyclone, zone |
| Cinderella | V | Twelve Strokes of the Palace Clock | 32 | hero(clock), zone, darken, ring, burst, pillar, flash, shake |
| Cinderella | F | If the Slipper Fits | 31 | darken, flash, rays, ring, field, burst, pillar, hero(crown), cyclone, shake, aura, zone |
| Cinderella | X_Ball | It Would Not Fit the Sisters (Ball) | 6 | charge, projectile, burst |
| Cinderella | C_Ball | You Shall Go to the Ball! (Ball) | 6 | charge, slash, ring, burst, flash, shake |
| Cinderella | Kick1 | Kick1 | 1 | burst |
| Cinderella | Kick2 | Kick2 | 2 | slash, burst |
| Cinderella | Kick3 | Kick3 | 2 | slash, burst |
| Cinderella | Kick4 | Kick4 | 5 | cyclone, burst, ring, shake |
| Cinderella | Midnight | Midnight | 4 | ring, burst |
| Cinderella | SlipperStep | SlipperStep | 3 | cyclone, burst, ring |
| Cinderella | M1 | M1 string | 12 | slash, burst, cone, ring |
| Cinderella | Awaken | Kind as She Was Beautiful | 18 | darken, burst, lift, ring, aura, flash, hero(stars), cyclone, pillar, shake |
| Momotaro | Z | Donburako, Donburako | 13 | ring, burst, charge, projectile, slash, pillar |
| Momotaro | X | The Iron Gate of Onigashima | 12 | charge, aura, hero(wall), spikes, cracks, burst, shake, cone, ring, flash |
| Momotaro | C | Strength of a Hundred | 15 | burst, aura, flash, ring, shake, trail, pillar, cracks |
| Momotaro | V | The Ogre Chief Bows | 13 | zone, ring, tether, burst, pillar, shake |
| Momotaro | F | Storming Onigashima | 33 | darken, field, pillar, ring, rays, shake, summon, burst, tether, charge, lift, hero(sword), slash, flash, cracks, zone |
| Momotaro | StrongSmash | StrongSmash | 5 | charge, ring, burst, cracks, shake |
| Momotaro | DumplingToss | DumplingToss | 2 | projectile, burst |
| Momotaro | PouchPat | PouchPat | 1 | burst |
| Momotaro | PeachBrace | PeachBrace | 4 | burst, shield, trail |
| Momotaro | M1 | M1 string | 12 | cone, burst, slash, ring, cracks, trail, shake |
| Momotaro | Awaken | Home with the Ogres' Treasure | 17 | darken, hero(egg), aura, charge, flash, burst, pillar, ring, shake, tether, rays |
| John Henry | Z | Twenty Pounds in Each Hand | 7 | charge, slash, ring, burst |
| John Henry | X | Shaker, Hold That Steel | 12 | charge, projectile, burst, zone, ring, pillar, shake |
| John Henry | C | The Steam Drill Busted | 12 | summon, burst, charge, projectile, flash, shake, ring |
| John Henry | V | Through the Big Bend Mountain | 17 | darken, charge, ring, spikes, cracks, debris, flash, shake, pillar, burst |
| John Henry | F | Fifteen Feet to the Drill's Nine | 17 | darken, summon, pillar, field, burst, ring |
| John Henry | Z_Ahead | Twenty Pounds in Each Hand (Ahead) | 11 | charge, slash, ring, cracks, debris, shake, burst |
| John Henry | C_Behind | The Steam Drill Busted (Behind) | 9 | summon, burst, charge, flash, trail, cone |
| John Henry | Finale | Finale | 14 | charge, lift, trail, hero(hammer), ring, cracks, pillar, debris, flash, shake, burst, aura, rays |
| John Henry | BareFists | BareFists | 3 | burst, cone |
| John Henry | PollyAnn | PollyAnn | 2 | ring, burst |
| John Henry | GoAhead | GoAhead | 2 | burst, ring |
| John Henry | M1 | M1 string | 14 | ring, burst, shake, slash, cracks, cone, flash |
| John Henry | Awaken | The Steel-Driving Legend | 20 | darken, aura, burst, lift, charge, flash, hero(avatar), pillar, ring, shake |
| The Firebird | Z | Ivan Caught Only a Feather | 17 | charge, aura, projectile, cone, burst, shake, trail, pillar, ring, flash |
| The Firebird | X | Take the Bird, Not the Cage | 12 | charge, burst, projectile, hero(birdcage), shake, ring, pillar, flash |
| The Firebird | C | Every Feather Flies Home | 17 | ring, charge, tether, beam, burst, flash, shake, aura, slash, cone |
| The Firebird | V | Dance of the Enchanted Court | 13 | ring, zone, aura, slash, cyclone, burst, flash, shake |
| The Firebird | F | Lullaby for the Deathless Court | 26 | darken, field, charge, rays, meteor, burst, ring, hero(egg), flash, shake, pillar, spikes |
| The Firebird | Flight | Flight | 2 | trail, burst |
| The Firebird | Flicker | Flicker | 3 | trail, burst, aura |
| The Firebird | WingShake | WingShake | 2 | burst, ring |
| The Firebird | Answer | Answer | 7 | charge, trail, burst, ring, flash, aura |
| The Firebird | M1 | M1 string | 11 | slash, burst, pillar, ring, shake |
| The Firebird | Awaken | Dawn over the Thrice-Tenth Kingdom | 18 | darken, charge, ring, lift, pillar, rays, flash, hero(phoenix), burst, shake, trail, aura |
| The Thunder Sovereign | Z | Bolt for the Sun-Chariot | 14 | lightning, charge, flash, slash, projectile, beam, shake, pillar, ring, burst |
| The Thunder Sovereign | X | Down from the High Summit | 22 | charge, lightning, pillar, trail, ring, shake, burst, cracks, debris, flash |
| The Thunder Sovereign | C | Three Hundred Stones | 15 | cracks, zone, summon, shake, hero(colossus), darken, meteor, ring, debris, burst |
| The Thunder Sovereign | V | Mountain on the Storm-Giant | 15 | cracks, shake, debris, lift, hero(mountain), zone, cone, ring, burst |
| The Thunder Sovereign | F | Thunder That Ended the Titans | 17 | darken, field, lightning, flash, hero(crown), pillar, lift, ring, shake |
| The Thunder Sovereign | ThunderLanding | ThunderLanding | 4 | ring, lightning, cracks, shake |
| The Thunder Sovereign | SkyGlance | SkyGlance | 2 | burst, lightning |
| The Thunder Sovereign | Throne | Throne | 1 | lightning |
| The Thunder Sovereign | LastThunder | LastThunder | 14 | charge, ring, rays, flash, pillar, lightning, cracks, debris, shake, burst |
| The Thunder Sovereign | Unthroned | Unthroned | 5 | burst, flash, ring, debris, lightning |
| The Thunder Sovereign | M1 | M1 string | 11 | burst, lightning, ring, slash, charge, cracks, shake |
| The Thunder Sovereign | Awaken | Victor of the Titans | 18 | darken, burst, pillar, lightning, flash, aura, rays, lift, hero(crown), ring, shake, hero(eagle) |
| The One-Eyed Wanderer | Z | Thrown Over the Host | 10 | charge, burst, projectile, shake, beam, ring |
| The One-Eyed Wanderer | X | Eight Hooves Over the Gate | 17 | hero(horse), burst, trail, ring, shake, slash |
| The One-Eyed Wanderer | C | Nine Nights on the Windy Tree | 12 | zone, cracks, hero(ash), pillar, burst, shake, cyclone, ring, aura |
| The One-Eyed Wanderer | V | Choosers of the Slain | 15 | ring, rays, hero(riders), meteor, shake, pillar, burst, flash |
| The One-Eyed Wanderer | F | Song of the Eighteen Charms | 17 | darken, hero(world), field, ring, rays, slash, meteor |
| The One-Eyed Wanderer | RavenSend | RavenSend | 3 | burst, ring |
| The One-Eyed Wanderer | Chant | Chant | 2 | ring, meteor |
| The One-Eyed Wanderer | Eighteenth | Eighteenth | 11 | zone, rays, charge, flash, pillar, ring, burst, cracks, shake |
| The One-Eyed Wanderer | M1 | M1 string | 12 | burst, ring, slash, beam, charge, shake |
| The One-Eyed Wanderer | Awaken | The Allfather on the High Seat | 14 | darken, zone, burst, flash, hero(raven), ring, pillar, shake, aura, rays |
| The Weigher of Hearts | Z | Feather of Truth | 9 | burst, charge, projectile, ring, hero(scale), pillar |
| The Weigher of Hearts | X | Between the Gates of the Dead | 13 | hero(pylon), pillar, burst, charge, trail, beam, shake |
| The Weigher of Hearts | C | The Forty-Two Judges | 10 | ring, summon, hero(judges), zone, pillar, flash, shake, burst |
| The Weigher of Hearts | V | Jaws of the Devourer | 12 | cracks, zone, hero(lion), burst, ring, debris, flash, shake |
| The Weigher of Hearts | F | Hall of Two Truths | 21 | darken, rays, field, zone, hero(avatar), flash, ring, shake, slash, hero(scale), pillar, cracks, burst, aura |
| The Weigher of Hearts | Judgement | Judgement | 1 | burst |
| The Weigher of Hearts | BindLinen | BindLinen | 2 | tether, burst |
| The Weigher of Hearts | GateStep | GateStep | 4 | beam, burst, pillar, shake |
| The Weigher of Hearts | ClawSweep | ClawSweep | 3 | slash, shake |
| The Weigher of Hearts | Weigh | Weigh | 3 | ring, pillar, burst |
| The Weigher of Hearts | M1 | M1 string | 10 | slash, burst, pillar, ring, shake |
| The Weigher of Hearts | Awaken | Guardian of the Scales | 16 | darken, charge, burst, flash, hero(scale), pillar, ring, shake, aura |
| The World Serpent | Z | The Ninth Step | 11 | charge, projectile, burst, ring |
| The World Serpent | X | Cast into the Deep | 12 | zone, beam, charge, trail, hero(serpent), burst, ring, pillar, shake |
| The World Serpent | C | The Giant-King's Grey Cat | 11 | hero(cat), burst, shield, ring, slash, zone, shake |
| The World Serpent | V | Hooked on the Ox-Head | 15 | tether, burst, cracks, zone, shake, hero(serpent), ring, debris, flash |
| The World Serpent | F | Girdle of the World | 26 | darken, ring, burst, field, rays, charge, hero(serpent), flash, shake, pillar, slash, meteor, aura |
| The World Serpent | LoopClosed | LoopClosed | 2 | ring, burst |
| The World Serpent | NinthStep | NinthStep | 1 | burst |
| The World Serpent | Strike | Strike | 5 | ring, zone, pillar, burst, shake |
| The World Serpent | Tighten | Tighten | 1 | ring |
| The World Serpent | M1 | M1 string | 12 | slash, burst, ring, shake, charge, trail |
| The World Serpent | Awaken | Risen at the World's End | 16 | darken, zone, burst, charge, flash, hero(serpent), pillar, ring, shake, aura, cone, meteor |
| The Broken Moon | Z | Light on the Lost Road | 12 | charge, burst, zone, ring, pillar |
| The Broken Moon | X | The Pieces Fell Upward | 13 | ring, charge, trail, burst, cracks, flash, shake |
| The Broken Moon | C | Turn Your Face | 12 | ring, burst, cracks, flash, shake |
| The Broken Moon | V | Belt of Broken Light | 13 | lift, ring, zone, hero(halo), debris, burst, flash, shake |
| The Broken Moon | F | The Night She Broke | 29 | darken, charge, field, shield, rays, flash, beam, ring, shake, zone, hero(moon), burst, meteor, cracks, debris, aura |
| The Broken Moon | AlignCrescent | AlignCrescent | 1 | burst |
| The Broken Moon | AlignHalf | AlignHalf | 1 | burst |
| The Broken Moon | AlignFull | AlignFull | 1 | burst |
| The Broken Moon | Hover | Hover | 1 | burst |
| The Broken Moon | M1 | M1 string | 10 | slash, burst, pillar, ring, cone, cracks, shake |
| The Broken Moon | Awaken | Whole for One Night | 15 | darken, zone, ring, charge, flash, hero(moon), pillar, burst, shake, aura |
| The Fire-Thief | Z | The Ember in the Fennel | 7 | charge, burst, trail, tether |
| The Fire-Thief | X | Down from the Hearth of Heaven | 16 | burst, charge, trail, pillar, shake, ring, tether, debris |
| The Fire-Thief | C | Fire for the Clay-Born | 8 | charge, burst, projectile, ring |
| The Fire-Thief | V | Chained on the Caucasus | 15 | cracks, hero(peak), ring, shake, tether, hero(chains), burst, hero(eagle), debris, flash |
| The Fire-Thief | F | Torch Lit at the Sun's Wheel | 20 | darken, hero(gear), rays, field, pillar, slash, shake, cracks, charge, ring, burst, flash, aura |
| The Fire-Thief | Kindle | Kindle | 3 | burst, charge, aura |
| The Fire-Thief | KindledIdle | KindledIdle | 0 |  |
| The Fire-Thief | Regrow | Regrow | 2 | aura, burst |
| The Fire-Thief | M1 | M1 string | 11 | slash, burst, trail, tether, shake |
| The Fire-Thief | Awaken | Unchained by the Hero's Arrow | 15 | darken, hero(chains), burst, hero(eagle), flash, pillar, ring, shake, aura |
| The Lord Below | Z | Six Seeds Eaten Below | 15 | charge, burst, cone, projectile, ring |
| The Lord Below | X | Helm of the Unseen | 15 | charge, burst, flash, zone, ring, trail, pillar, debris, shake, slash |
| The Lord Below | C | The Narcissus Meadow | 14 | ring, burst, cracks, tether, shake, darken, zone |
| The Lord Below | V | The Earth Gaped Open | 17 | charge, ring, cracks, shake, spikes, debris, burst, hero(horse), zone |
| The Lord Below | F | Where the Five Rivers Meet | 37 | darken, cracks, field, charge, lift, burst, ring, shake, zone, hero(hand), rays, flash, pillar, debris |
| The Lord Below | ShadowPass | ShadowPass | 2 | burst, trail |
| The Lord Below | Garnet | Garnet | 1 | burst |
| The Lord Below | ForcedSurface | ForcedSurface | 3 | burst, debris, ring |
| The Lord Below | M1 | M1 string | 11 | cone, burst, slash, ring, cracks, shake |
| The Lord Below | Awaken | King in the Halls of the Earth | 22 | darken, aura, burst, ring, hero(crown), lift, rays, flash, pillar, shake, charge, zone, cracks |
| The Grey-Eyed Strategist | Z | She Guided the Spear Home | 10 | charge, burst, projectile, tether, ring |
| The Grey-Eyed Strategist | X | The Sky Trembled at Her Birth | 15 | shield, zone, charge, flash, burst, ring, lightning, shake, trail, debris, darken |
| The Grey-Eyed Strategist | C | The Polished Shield | 7 | shield, burst, slash, cone, shake |
| The Grey-Eyed Strategist | V | The Horse Left at the Gates | 14 | ring, hero(horse), burst, debris, cracks, shake, summon, hero(army), flash |
| The Grey-Eyed Strategist | F | Victory in Her Right Hand | 22 | field, ring, rays, charge, hero(eagle), burst, flash, pillar, slash, zone, shake |
| The Grey-Eyed Strategist | Study | Study | 4 | trail, burst, flash, ring |
| The Grey-Eyed Strategist | Studied | Studied | 4 | burst, flash, ring |
| The Grey-Eyed Strategist | TurnedBack | TurnedBack | 4 | burst, flash, projectile |
| The Grey-Eyed Strategist | OwlWatch | OwlWatch | 1 | burst |
| The Grey-Eyed Strategist | Rearmed | Rearmed | 2 | burst, ring |
| The Grey-Eyed Strategist | M1 | M1 string | 15 | slash, cone, burst, ring, shake, trail |
| The Grey-Eyed Strategist | Awaken | Guardian of the City | 15 | darken, burst, hero(olive), lift, rays, cyclone, flash, pillar, ring, shake, aura |
| The Smith of the Burning Mountain | Z | Struck on the Anvil | 15 | burst, ring, charge, cone, slash, flash, shake |
| The Smith of the Burning Mountain | X | A Whole Day Falling | 18 | charge, ring, flash, pillar, trail, burst, zone, cracks, debris, shake |
| The Smith of the Burning Mountain | C | The Shield with the World on It | 13 | charge, burst, ring, hero(sigil), flash, projectile, shield |
| The Smith of the Burning Mountain | V | A Throne for the Queen of Heaven | 9 | summon, hero(crown), burst, hero(chains), tether, ring, shake |
| The Smith of the Burning Mountain | F | The Bronze Giant of Crete | 24 | darken, cracks, ring, burst, hero(colossus), flash, shake, lift, rays, debris, projectile, charge, aura, pillar, zone |
| The Smith of the Burning Mountain | Masterwork | Masterwork | 3 | charge, burst, ring |
| The Smith of the Burning Mountain | ToolPass | ToolPass | 2 | burst |
| The Smith of the Burning Mountain | CaughtByNymphs | CaughtByNymphs | 3 | ring, burst |
| The Smith of the Burning Mountain | LamedWalk | LamedWalk | 0 |  |
| The Smith of the Burning Mountain | M1 | M1 string | 11 | slash, burst, tether, ring, cone, shake |
| The Smith of the Burning Mountain | Awaken | Brought Back to Heaven | 17 | darken, aura, rays, burst, ring, lift, charge, hero(gear), flash, pillar, cracks, shake, summon |
| The Feathered Serpent | Z | Sweeping the Road for the Rain | 14 | cone, burst, charge, projectile, hero(serpent), shake, tether |
| The Feathered Serpent | X | Raft of Serpents | 11 | burst, cyclone, summon, trail, ring, flash, shake |
| The Feathered Serpent | C | Bones from the Dead Land | 12 | charge, ring, burst, spikes, debris, cracks, shake, zone |
| The Feathered Serpent | V | The Pyre by the Eastern Sea | 17 | pillar, aura, burst, flash, trail, ring, cracks, shake |
| The Feathered Serpent | F | The Promised Return | 21 | field, rays, ring, flash, cyclone, burst, hero(serpent), trail, pillar, cracks, shake, cone, aura |
| The Feathered Serpent | Departed | Departed | 0 |  |
| The Feathered Serpent | FullReturn | FullReturn | 2 | burst, ring |
| The Feathered Serpent | Glide | Glide | 1 | trail |
| The Feathered Serpent | RaiseAlly | RaiseAlly | 3 | burst, pillar, lift |
| The Feathered Serpent | M1 | M1 string | 10 | slash, burst, cyclone, cone, ring |
| The Feathered Serpent | Awaken | Dawn of the Fifth Sun | 17 | darken, burst, charge, hero(sun), lift, rays, flash, pillar, ring, shake, aura |
| The Shapeshifting Trickster | Z | Too Young to Swear | 9 | burst, charge, projectile, flash, tether |
| The Shapeshifting Trickster | X | Skin After Skin | 17 | charge, trail, burst, flash, ring, cracks, shake, aura |
| The Shapeshifting Trickster | C | Insults at the Sea-Giant's Feast | 11 | burst, charge, cone, ring, shake, beam |
| The Shapeshifting Trickster | V | The Net He Wove | 11 | ring, charge, projectile, zone, burst, tether |
| The Shapeshifting Trickster | F | Bound Beneath the Serpent | 27 | flash, hero(serpent), darken, tether, field, shake, ring, cracks, burst, charge, zone, aura, pillar |
| The Shapeshifting Trickster | X_Seal | Skin After Skin (Seal) | 7 | charge, flash, burst, cracks, pillar, shake |
| The Shapeshifting Trickster | FlyEntry | FlyEntry | 4 | flash, burst, trail |
| The Shapeshifting Trickster | MareEntry | MareEntry | 4 | flash, burst, trail |
| The Shapeshifting Trickster | TurnBack | TurnBack | 4 | charge, flash, ring, burst |
| The Shapeshifting Trickster | ShapeBroken | ShapeBroken | 3 | flash, burst |
| The Shapeshifting Trickster | NotMyNeck | NotMyNeck | 2 | flash, ring |
| The Shapeshifting Trickster | Giantess | Giantess | 0 |  |
| The Shapeshifting Trickster | M1 | M1 string | 11 | slash, burst, trail, charge, cone, ring |
| The Shapeshifting Trickster | Awaken | Unbound at the World's End | 17 | darken, tether, burst, aura, charge, hero(chains), flash, pillar, ring, shake, trail |
| The Sun Who Sails | Z | Spear at the Prow | 11 | burst, charge, projectile, tether, cone, shake |
| The Sun Who Sails | X | Barque of Morning, Barque of Night | 14 | summon, burst, trail, ring, flash, shake |
| The Sun Who Sails | C | The Eye Sent Forth | 17 | charge, hero(lion), burst, flash, slash, ring, cracks, shake |
| The Sun Who Sails | V | Knives in the Seventh Hour | 16 | spikes, debris, ring, shake, zone, burst, meteor, pillar, cracks, flash |
| The Sun Who Sails | F | Through the Twelve Gates | 27 | darken, field, ring, summon, trail, spikes, debris, beam, burst, shake, flash, pillar, hero(sun), rays, meteor, charge, aura |
| The Sun Who Sails | Z_Day | Spear at the Prow (Day) | 10 | burst, pillar, charge, projectile, beam, shake, cracks |
| The Sun Who Sails | C_Night | The Eye Sent Forth (Night) | 5 | charge, ring, hero(serpent), shield, cone |
| The Sun Who Sails | V_Day | Knives in the Seventh Hour (Day) | 9 | zone, burst, meteor, ring, flash, shake |
| The Sun Who Sails | Sunrise | Sunrise | 4 | charge, flash, ring, rays |
| The Sun Who Sails | Sunset | Sunset | 1 | aura |
| The Sun Who Sails | HeatShimmer | HeatShimmer | 1 | aura |
| The Sun Who Sails | Evening | Evening | 0 |  |
| The Sun Who Sails | M1 | M1 string | 13 | burst, ring, slash, charge, shake |
| The Sun Who Sails | Awaken | Boat of a Million Years | 14 | darken, aura, burst, shield, charge, rays, lift, hero(crown), flash, pillar, ring, shake |
| ??? | Z | Emperor's Night | 8 | darken, burst, charge, zone, ring, shake |
| ??? | X | The Door Behind the Stars | 10 | burst, ring, zone, slash |
| ??? | C | Tithe of Light | 12 | tether, burst, charge, pillar, ring, cracks, shake, aura |
| ??? | V | Every Lamp Goes Out | 11 | darken, charge, burst, slash, cone, shake, ring, pillar |
| ??? | F | The Eye Behind the Sky | 22 | darken, field, ring, hero(eye), flash, pillar, shake, charge, cracks, burst, aura |
| ??? | DominionGained | DominionGained | 2 | ring, burst |
| ??? | DominionBroken | DominionBroken | 1 | ring |
| ??? | DominionIdle | DominionIdle | 0 |  |
| ??? | SeesYou | SeesYou | 2 | burst, ring |
| ??? | Outlined | Outlined | 1 | aura |
| ??? | M1 | M1 string | 11 | slash, burst, beam, trail, ring |
| ??? | Awaken | The Night Unmasked | 12 | darken, burst, hero(crown), flash, pillar, ring, shake, aura |
