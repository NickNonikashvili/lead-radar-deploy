# Grow a Mutant (Mutant Simulator + Feral Wild) — Update 3 Specification

> **მფლობელისთვის (KA):** მიეცი კოდის დამწერ AI-ს: „წაიკითხე მთლიანად, Phase 0-დან დაიწყე, ბოლოს მომწერე მოკლედ რა გააკეთე პუნქტების მიხედვით“. შენი ორიგინალი ტექსტი ბოლოშია (Appendix A).

---

## 0. Rules for the implementing AI

1. Read everything, then **Phase 0 discovery**, then code. Never break saves (versioned idempotent migration). Server-authoritative for damage, drops, rolls, currencies, cooldowns, mastery.
2. All numbers in config ModuleScripts; one feature flag per item. Item numbers = owner’s numbers (1–14).
3. **Main focus of this update: design and animation quality (item 11).** Every visual task must be checked in Studio with screenshots/clips before it is called done. No placeholder grey boxes, no T-poses, no sliding without legs moving.
4. **Performance budget from Update 2 still applies** (client-side rendering of mutants, LOD, pooling, batched remotes). New animations/VFX must respect LOD: full animation + VFX only at LOD0.
5. **Original assets only.** Items 7/10 are *inspired by* Blox Fruits fruit abilities and Avatar-style waterbending. Copy the **feel and control scheme**, never their names, models, textures, sounds or exact designs.
6. At the end write `UPDATE3_REPORT.md`: per item → done / files / how to test (short).

### Phase 0 — Discovery (`DISCOVERY3.md`)
Mutant model/rig structure and how mutants are spawned in gardens and Feral Wild; existing animation system (Animator/AnimationController, any animations); pet/follow system; Feral Wild combat loop (mutant vs mutant), enemy + boss AI; player attack (“attack” button); portal code; Mutant Arena and Monster Arena code; currencies (cash/Biomass, DNA Shards) and stats UI; Upgrader + Splicer code and their rarity/odds data; egg-stand purchase flow (to reuse for swords/guns).

---

## 1. Item 1 — Garden mutants: spread out, look better

- Mutants must **not cluster in the middle** of the base. Implement a **wander system**: each mutant picks random points inside the garden area (poisson-disc spread, min distance ~6 studs from other mutants, avoid paths/structures), walks there, idles 2–6 s (idle anim, look around, small actions), picks a new point. Spawn positions spread over the whole garden from the start.
- Avoid overlap: simple local separation (steer away if closer than 4 studs). Pure client-side movement (data-only server) as in Update 2.
- **Better-looking mutants:** improve every mutant model: smoother proportions, real eyes/teeth/claws, consistent stylized-realistic look (similar quality to the shop renders), 1–2 materials per mutant, subtle color variation, shadows on LOD0 only. Keep ≤ ~8–12 parts or use MeshParts.

## 2. Item 2 — Equipped mutant as pet: polished walk animation

- When a mutant is equipped as a pet (follows the player), it uses: **Idle, Walk, Run** (speed-blended), **Jump/land**, and a short **happy/turn** animation. Feet/legs must move with ground speed (no sliding: playback speed scales with velocity).
- Follow behavior: smooth follow 4–6 studs behind/side, slight offset per pet if several, turns smoothly, waits when player stops, teleports if > 60 studs away. Small bob/breath idle.
- Body-type animation sets (see §3): quadruped, biped, spider/insect (multi-leg), snake (slither), flyer (bat/bird: flap & hover), swimmer (shark/jellyfish: float/swim).

## 3. Items 3 + 11 — Walk animations for ALL mutants; combat in Feral Wild must look good

- Create an **animation set per body type** and assign every mutant a body type in config:
  | Body type | Examples | Animations |
  |---|---|---|
  | Quadruped | lion, mammoth, porcupine, raptor (if 4-leg), frog (hop variant) | idle, walk, run, attack(s), hit, death |
  | Biped | robot, gold shark (standing), owl (walk) | idle, walk, run, attack(s), hit, death |
  | Multi-leg | spider, crab, mantis | idle, scuttle walk/run, attack(s), hit, death |
  | Snake | cobra | idle (sway), slither, strike, hit, death |
  | Flyer | bat, owl (flying), dragon-type | hover, fly, dive attack, hit, death |
  | Floater/Swimmer | jellyfish, shark, whale | float, swim, attack, hit, death |
- Every animation: proper easing, anticipation + follow-through, 0.15 s blend between states, no T-pose, no snapping. Hit reaction (flash + knockback few studs) and death (fall/dissolve VFX) for all.
- Feral Wild fights: mutants **move to range**, face target, attack with their own attack type (§4), dodge/step back sometimes, show damage numbers (pooled), and hit-stop (0.05 s) on big hits.

## 4. Item 4 — Attack style per mutant type

Config `MutantAttackType` per mutant; each type has its own animation + VFX + hitbox:
| Mutant type | Attack |
|---|---|
| Robot / mech | **sword** slash combo (3 hits, last one wide arc) |
| Chameleon / frog / lizard | **tongue** whip (long reach, pulls small enemies) |
| Spider | **web** shot (projectile, slows 30% for 2 s) + bite |
| Lion / big cats / wolves / dogs | **claw** swipes + **bite** lunge |
| Snake / cobra | fast **strike** + poison (damage over time) |
| Crab / scorpion / mantis | **pincer/blade** snaps |
| Bird / bat / flyers | **dive** attack from air |
| Shark / fish / whale | **charge/ram** + bite |
| Jellyfish | **electric** sting AoE |
| Gorilla / mammoth / heavy | **ground slam** AoE (shockwave) |
| Porcupine / spiky | **spike** volley (projectiles) |
| Default | headbutt/body slam |
Damage = mutant stat × attack-type multiplier (AoE types lower per-target damage).

## 5. Item 5 — Feral Wild bosses: better visuals and real fights

- Each boss: bigger, detailed model, glowing weak points, intro (name banner + roar + camera shake), health bar with phases.
- **3 phases** (100–60%, 60–25%, 25–0%): new attacks each phase, faster at low HP, enrage VFX.
- Attack patterns with **telegraphs** (red ground circles/lines 0.8–1.2 s before hit): slam AoE, charge in a line, projectile barrage, summon 3–5 minions, area denial (fire/ice/acid pools per island theme).
- Movement: no aimless slow walking — chases the highest-threat target, dashes, jumps.
- Rewards scale with damage share (≥ 5% to get credit).

## 6. Item 6 — Swords and pistols (replace the plain attack button)

### Where they work
- **Mutant Simulator (main islands): only swords.**
- **Feral Wild (all 3 islands): swords and pistols.**
- When the player **enters a portal**, their selected weapon(s) are equipped automatically; inside the **portal UI** the player can switch the equipped sword / pistol. Leaving returns to the previous loadout.

### How they are obtained — “Weapon stands” (same flow as egg stands)
- In Mutant Simulator, a **Sword Stand on every 3rd island** (islands 1, 4, 7, 10, 13 …). Island 1 stand: **one free starter sword** (Rusty Blade) + roll. Pistol Stands in Feral Wild I, II, III.
- Buying = **roll like an egg**: pay → spin animation → weapon by odds. Odds shown on the stand before buying (Roblox paid-random-items rule if Robux-bought currency is involved). Duplicates add +1 **weapon level** (max 5, +8% dmg each).

### Default swords (stats = base damage per hit, speed)
| Stand | Common 60% | Uncommon 28% | Rare 9% | Epic 2.7% | Legendary 0.3% |
|---|---|---|---|---|---|
| Island 1 (free 1st) | Rusty Blade 10 | Bone Knife 13 | Slime Saber 17 | Toxic Katana 22 | Mutant Cleaver 30 |
| Island 4 | Iron Sword 30 | Spore Blade 38 | Crystal Edge 48 | Venom Fang 62 | Gene Splitter 85 |
| Island 7 | Magma Brand 85 | Obsidian Edge 105 | Frost Rapier 130 | Plasma Saber 165 | DNA Helix Blade 220 |
| Island 10 | Storm Blade 220 | Void Cutter 270 | Neon Katana 330 | Dragonbone 410 | Celestial Sword 550 |
| Island 13 | Cosmic Edge 550 | Nebula Saber 680 | Star Splitter 840 | Black Hole Blade 1050 | Omega Mutant Blade 1400 |
Price per roll ≈ 20 min of income at that island (tune). Each sword: unique mesh, colors, swing trail color, slash VFX; 3-hit combo, heavy attack on hold.

### Default pistols (damage per shot; fire rate 3/s; 12-shot mag, 1.2 s reload)
| Stand | Common 60% | Uncommon 28% | Rare 9% | Epic 2.7% | Legendary 0.3% |
|---|---|---|---|---|---|
| Feral Wild I | Slime Pistol 40 | Spore Shooter 50 | Acid Blaster 64 | Toxin Revolver 82 | Gene Gun 110 |
| Feral Wild II (Frozen) | Frost Pistol 110 | Icicle Launcher 138 | Blizzard Blaster 175 | Cryo Revolver 225 | Absolute Zero 300 |
| Feral Wild III (Abyss) | Bubble Gun 300 | Coral Shooter 375 | Tide Blaster 470 | Abyss Revolver 600 | Leviathan Cannon 800 |
Each pistol: unique model, muzzle flash, tracer color, hit VFX. Aim = mouse/touch target lock-on assist on mobile.

- **Stats UI:** add **Sword** and **Pistol** rows (name, rarity, level, damage).

## 7. Items 7, 9, 10 — Essence powers (Mutant Arena)

- In **Mutant Arena** add an **Essence Shop**: one **spin** gives a random Essence. **Cost per spin = 25% of the player’s current cash (Biomass) AND 25% of current DNA Shards** (min cost floor so it’s never free, e.g. 10K Biomass / 50 DNA). Show the cost and odds before spinning.
- Essences (equal odds by default 25% each; tune): **Fire, Lightning, Water, Acid.** Owning one = equipped; spinning again replaces it (confirm dialog), unless owner wants storage (OPEN QUESTION, default: 1 slot + confirm).
- **Usage like Blox Fruits fruits (item 10):** equipped Essence becomes a tool; abilities bound to **Z, X, C, V, F** (mobile: 5 on-screen buttons); hold-to-charge on some; cooldowns shown on buttons; usable in Feral Wild, Arenas and bosses (not in safe zones).
- **Mastery:** gained by dealing damage with the Essence (1 mastery per ~X damage scaled to enemy level) and finishing kills. Unlocks: **Ability 1 at 0, 2 at 15, 3 at 30, 4 at 45, 5 at 60** (cap 100 for small bonus scaling +0.5% dmg/mastery). **Target: medium difficulty** — mastery 60 in ≈ 2–3 hours of active fighting at the player’s level.
- **Stats UI:** Essence row (type, mastery, next unlock).

### Ability kits (original designs; animations and VFX must be top quality)
| # | 🔥 Fire (flame-fruit feel) | ⚡ Lightning | 💧 Water (bending feel) | 🧪 Acid |
|---|---|---|---|---|
| 1 (0) | Fire Fist — fireball | Spark Bolt — instant bolt | Water Whip — 2-hit lash | Acid Spit — puddle that burns |
| 2 (15) | Flame Dash — dash leaving fire trail | Thunder Step — teleport-dash with flash | Tidal Push — wave knockback | Corrosion Cloud — DoT cloud, armor shred |
| 3 (30) | Fire Pillar — eruption under target | Chain Lightning — jumps to 4 targets | Ice Spikes — freeze line (slow) | Toxic Geyser — knock-up + DoT |
| 4 (45) | Blaze Barrage — hold, rapid fireballs | Storm Strike — lightning rain AoE | Water Orbs — orbiting orbs fire on release | Melt Beam — channel beam, ramps damage |
| 5 (60) | Inferno Meteor — huge falling meteor AoE | Thunder God — transform 6 s, all attacks +chain | Tsunami — giant wave across area | Acid Apocalypse — rain of acid, big AoE |
- Every ability: cast animation on the avatar (wind-up, release, recovery), particles + light + sound + small camera shake on big ones; cooldowns 4–25 s; damage scales with player level and mastery.

## 8. Item 8 — Monster Arena: more interesting fights

Replace the current fight type with **wave survival + mini-boss** (default):
- Waves of mixed monsters (melee, ranged, fast, tank) spawning from gates; every 5th wave a mini-boss with telegraphed attacks; between waves 10 s shop/heal break.
- **Arena events**: random modifiers per wave (low gravity, lava floor rising, double damage, fog).
- Rewards per wave cleared + leaderboard (best wave). Players can join together (co-op scaling: enemy HP × player count^0.8).
- Uses swords/pistols/essences/mutants.

## 9. Item 9 — Balance targets (owner: “medium difficulty”)
- Time to kill a normal enemy at recommended level: 3–6 s; boss: 60–120 s solo, 30–60 s with 3 players.
- Weapon upgrades between stands ≈ ×2.6–2.8 damage; enemy HP per island ≈ ×2.5.
- Essence damage ≈ 1.2–1.6× sword DPS at same level (abilities on cooldown balance it).
- Provide a `Balance.lua` with all numbers and a Studio command that prints DPS tables.

## 10. Items 12, 13, 14 — Upgrader & Splicer spins

- **Item 12 — Upgrader spin:** the upgrade result rarity (Common / Uncommon / Epic / Legendary — current Upgrader odds) is decided by a **spin animation**: a horizontal reel (like the Mutant Wheel strip) scrolls through rarity tiles and slows down onto the result (server decides the result first; client only animates toward it). Sound ticks, final flash in rarity color.
- **Item 13 — Free quick skips:** every **24 h** the player gets **3 free “Quick Skip”** charges for the Upgrader cooldown. UI shows `Free skips: 2/3` and **the time when they refresh** (`Refills in 14:22:05`). Server: `upgrader.freeSkips`, `upgrader.freeSkipsResetAt` (rolling 24 h from first use or fixed daily — default rolling from first use). Free skips are used before showing the 19 R$ option.
- **Item 14 — Splicer spin:** same reel spin animation on the Splicer; the reel contains exactly the outcomes and **the odds listed on the Splicer’s side panel**, and the result is rolled server-side with those same odds.

## 11. Data changes (migration, version +1)
```lua
profile.weapons = profile.weapons or { swords = {}, pistols = {}, equippedSword = nil, equippedPistol = nil, freeStarterClaimed = false }
profile.essence = profile.essence or { type = nil, mastery = 0 }
profile.upgrader.freeSkips = profile.upgrader.freeSkips or 3
profile.upgrader.freeSkipsResetAt = profile.upgrader.freeSkipsResetAt or 0
profile.monsterArena = profile.monsterArena or { bestWave = 0 }
-- mutant instance: bodyType/attackType come from config, not saved
```

## 12. Order of work
Phase 0 → animation framework + body-type sets (2, 3) → garden wander + model polish (1) → attack styles (4) → bosses (5) → weapons (6) → essences + mastery (7, 9, 10) → Monster Arena (8) → spins + free skips (12–14) → perf re-check → `UPDATE3_REPORT.md`.

---

## Appendix A — Owner’s original list (Georgian)
1) მუტანტები ბაზაზე შუაში არიან შეგროვილები არც ლამაზად არიან დახატულები ეცადე უფრო რეალისტურად დახატო და მაინცდამაინც შუაში ნუ მოქუჩდებიან ძალიან გამაღიზიანებელია
2) ფეთად რომ დავიყენებ მუტანტს სიარულის ანიმაცია ქონდეს ოღონდ ძალიან დახვეწე თამაში უფრო კარგი უნდა იყოს ვიდრე არის შესახედაობა გააუმჯობესე
3) feral wild-ში ჩემი მუტანტები სხვა მუტანტებს რომ ურტყამენ სულელურად ჩანს არც სიარულის ანიმაცია არ აქვთ ლამაზი და არც თვითონ არიან ლამაზად დახატულები ეს უნდა გამოვასწოროთ. სიარულის ანიმაცია დაუმატე თამაშში ყველა მუტანტს.
4) ჩხუბის ანიმაციები. თუ მუტანტი არის: რობოტი იბრძოლოს ხმლით, ქამელეონი ენით, ობობა ქსელებით, ლომი ან მისი მსგავსი რამე კბილებით და თათებით... მოკლედ წესით უნდა ხვდებოდე რაც მინდა.
5) უკეთესი ვიზუალი და ბრძოლა სჭირდებათ feral wild-ის ბოსებსაც. უბრალოდ ნელები არიან და დადიან აქეთ იქით. გამოასწორე ისინი უფრო საინტერესოები უნდა იყვნენ
6) უბრალო attak-ის მაგივრად დაამატე: ხმლები, პისტოლები. პისტოლის და ხმლის აღება მხოლოდ ფერალ ვაილდში შეგეძლოს. ხოლო მუტანტ სტიმულატორში მარტო ხმლის. ეს ყველაფერი თავისით უნდა აიღოს მოთამაშემ როცა პორტალში გადავა. პორტალშივე შეეძლება მათი შეცვლა. ხმლის ყიდვა მოხდება მუტანტ სიმულატორში ყოველ 3 აილენდზე. პირველზე უფასო იქნება და სუსტი მერე და მერე გაძლიერდეს. ხმლის ყიდვა ისე შეიძლებოდეს როგორც კვერცხების ყიდვა შეიძლება. მიეცი შანსები და შენთვითონ დააბალანსე ისინი. პისტოლებზეც ანალოგიური. სხვადასხვა ხმალს თუ პისტოლს უნდა ქონდეს სხვადასხვა დიზაინი. სტატებში დაამატე ხმალიც და პისტოლიც.
7) მუტანტ არენაზე მოთამაშეს შეეძლოს ესენსის ძალის აღება.დაამატე shop რომელიც რანდომზე მისცემს მოთამაშეს ესენსს. თითო დატრიალება ღირდეს მოთამაშის თანხის მეოთხედი და დიენეი შარდების მეოთხედიც. რომლებიცაა თამაშში ერთერთის რანდომად. სტატებში ესენსიც დაამატე. ცეცხლის ესენსი ისეთი უნდა იყოს როგორც ბლოქს ფრუიტში flame fruit. დიზაინიც მსგავსი. ელვის სროლა და... მოიფიქრე რამე, წყალი როგორც ავატარში ისეთ აბილითები ქონდეს. მჟავაზე არჩევნის თავისუფლებას გაძლევ. იცოდე მათი გამოყენებისას უნდა აქაჩო მასტერი. 5 აბილითი ექნება თითოეულს. პირველი 0ზე ღიაა. მეორე გიხსნება 15ზე მესამე 30ზე, 45ზე და 60ზე. იცოდე მათი გამოყენების ანიმაცია უნდა იყოს კარგი და უნაკლო.
8) მონსტერ არენაზე არ მომწონს fight-ის ტიპი ეცადე ის უფრო საინტერესო გახადო შენით მიფიქრე რამე.
9) დიმეიჯი და მასტერის აქაჩვა და სხვა დანარჩენი შენით დააბალანსე რაზეც გითხარი რომ შენით ქნა. ისე რომ არ იყოს ძალიან რთული მისი აქაჩვა იყოს საშუალო სირთულის
10) აბილითების გამოყენება ისე დაამატე როგორც ბლოქს ფრუიტშია ვგულისხმობ ესენებზე
11) დიდი ყურადღება გაამახვილე დიზაინზე და ანიმაციებზე მთავარი ესაა დღეის აბდეითში
12) upgrader-ზე არის: ქომონი, ანქომონი, ეპიკი, ლეგენდარი, ისე ქენი რომ დატრიალდეს და მოთამაშეს ისე ამოუვარდეს თავისი რეარითი.
13) აბგრეიდერზე 3 სწრაფი სკიპი 24 საათში ერთხელ აჩუქოს სწრაფი სკიპი და დაეწორს დრო როცა გახსნიან
14) სპლაისერზეც იგივიენაირი სპინი ქენი რაც აბგრეიდერზე და რის შანსებსაც გვერძე წერს ის დატრიალდეს.
