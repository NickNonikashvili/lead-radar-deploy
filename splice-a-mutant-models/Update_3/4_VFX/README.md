# 4_VFX: Update 3 effects library

Start with **`VFX.md`**. It explains how to build every effect, and it has the rules, the telegraphs, the meshes and
the icons. **`vfx_data.json`** has the same numbers in a form code can read.

| Path | What |
|---|---|
| `VFX.md` | Every effect id with its layers, numbers, sound idea, camera shake and Reduced Motion version |
| `vfx_data.json` | The same data, machine-readable (55 effects) |
| `textures/` | 32 particle, flipbook, beam and decal PNGs |
| `telegraphs/` | 20 boss telegraph decals (5 shapes x outline/fill x red/colour-blind) |
| `hazards/` | 7 hazard pools and tileable floors |
| `fbx/VFX_Projectiles/`, `fbx/VFX_Boss/`, `fbx/VFX_Orbs/` | 15 small meshes |
| `icons/` | 20 ability, 4 essence, 4 mastery and 12 attack-type icons (512 px PNG) |
| `previews/` | Labelled sheets, mesh renders (`meshes/`) and `VFX_Montage.mp4` (all 20 abilities, 2D mock-ups) |
| `tools/` | The scripts that make all of the above |

Effect ids: `Atk_<Sword|Tongue|Web|ClawBite|Strike|Pincer|Dive|Ram|Electric|Slam|Spikes|Default>`,
`Hit_Flash`, `Knockback_Puff`, `Death_Dissolve`, `DamageNumber_Pop`, `Poison_Tick`, `Slow_Debuff`,
`<Fire|Lightning|Water|Acid>_<1-5>`, `Telegraph_<Circle|Line|Cone|Ring>`, `Hazard_<Fire|Ice|Acid>`,
`Boss_IntroRoar`, `Boss_Enrage`, `Boss_PhaseBurst`, `Boss_WeakPoint`, `Boss_Summon`,
`Event_<LowGravity|LavaFloor|DoubleDamage|Fog>`, `Arena_EnemySpawn`.

All art here is original and made for this game. Weapon slash and muzzle textures are in the weapons folder, not here.
