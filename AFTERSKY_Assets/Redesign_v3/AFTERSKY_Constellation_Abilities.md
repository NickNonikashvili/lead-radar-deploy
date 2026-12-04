# AFTERSKY constellation abilities

Generated from `data/constellations_v3.json` by `_Source/redesign/make_abilities_pdf.py`. Every star has a unique signature mechanic from its story; every move lists its story link, a tap and a hold version.

## Musashi (Historical, Valor)

*Miyamoto Musashi fought more than sixty duels and never lost, wielding two swords at once in the style he called Two Heavens as One. At Ganryujima in 1612 he arrived hours late, carved a wooden sword from a spare oar on the crossing, told Sasaki Kojiro 'You have already lost' when Kojiro flung his scabbard into the sea, and ended the duel with one blow. In old age he withdrew to the Reigando cave and wrote The Book of Five Rings: Earth, Water, Fire, Wind and Void.*

A patient duelist turning a five-ring dial: every swing sets up the next one, and the longer you make them wait, the worse it gets for them.

**Signature: The Five Rings.** A five-ring dial sits under his health bar: each move takes the lit ring's bonus, then turns the dial Earth > Water > Fire > Wind > Void > Earth. Earth breaks guard (a blocked hit fills 60% posture), Water cancels recovery and adds a free 10-stud flowing cut (tier 1), Fire adds a burning hit 0.5 s later (tier 1), Wind adds 50% range and 30% faster startup, Void can't be blocked or parried. Arriving late: going 2.5 s without casting a move Ripens the lit ring, doubling its bonus for the next move. *(Story: The five scrolls of The Book of Five Rings (1645), and the lesson of Ganryujima, where his lateness broke Kojiro's composure before a blade was drawn.)*

**Passive: Jujidome: The Cross-Block.** Blocking with both swords crossed covers 180 degrees. A perfect block (0.2 s window) locks the attacker's weapon in the cross (0.5 s stagger) and turns his ring dial one step for free, so he can skip a ring he doesn't want. *(Story: Musashi caught Muso Gonnosuke's staff in the cross of his two swords and sent him away unharmed, a defeat Gonnosuke spent years training to answer.)*

**M1:** Two Heavens string: four alternating katana and wakizashi cuts (9 studs) and a crossing X-cut that staggers 0.35 s; hold M1 for a 12-stud quick-draw lunge from the sheath. M1s never turn the dial.

- **Z: Red Leaves Cut** (aoe, tier 2, 6 s, 14 studs). *Koyo no uchi, the Water Scroll's 'red leaves cut': strike the enemy's sword so hard that it falls from his hands like autumn leaves.*
  - Tap: A double knock-down cut through a 14-stud cone that strikes the weapon, not the body: enemies hit are Disarmed for 1.5 s (no M1s; their weapon flutters off as red maple leaves) and take the lit ring's bonus. On Earth it disarms even through a block.
  - Hold: Arrive Late. Stand with both swords sheathed for up to 3 s (walking at 50%) while the lit ring Ripens on the spot, then release the cut as a 32-stud ink wave that disarms for 2 s (tier 3).
  - CC: Disarm 1.5 s (2 s on hold); 0.3 s stagger. Counter: Disarm only stops M1s: answer with moves or projectiles. The waiting stance is plainly lit: rush him before it ripens or zone him from beyond 32 studs.
  - Looks like: Two white crescents cross downward and burst into a flurry of red and gold maple leaves; the hold washes the ground into grey ink with a single temple-bell note.
- **X: Spark from the Flint** (dash, tier 3, 9 s, 18 studs). *Sekka no atari, the 'fire and stones cut': strike as fast as a spark from a flint, arms and body as one, without raising the sword; the hold is the Water Scroll's 'lacquer and glue body'.*
  - Tap: Lunge 18 studs and strike once with both blades together: the target is launched 9 studs (his combo starter). On Wind the lunge reaches 27 studs; on Void the launch can't be blocked.
  - Hold: Lacquer and Glue Body. Lunge and cling to the target at 4 studs for 2 s: every sidestep or dash they make within 15 studs, he follows instantly, and his M1 strings on them gain a 6th hit. Any hit on him breaks the cling.
  - CC: launch 9 studs (recover after 0.4 s). Counter: A 0.25 s crouch, then a straight line: sidestep sideways or block (no launch on block unless Void). Break the cling with any hit, or wait out its 2 s behind a move.
  - Looks like: A flint-white spark streak with an amber edge and a sharp crack like struck stone; the cling stretches threads of ink between them.
- **C: Mountain-Sea Change** (aoe, tier 4, 13 s, 40 studs). *Yama-umi no kawari, the Fire Scroll's 'mountain-sea change': never repeat a technique a third time; shift between them like mountain and sea.*
  - Tap: Unleash the lit ring as a full technique. Earth: a 16-stud crater cut that breaks guard outright. Water: a 3-hit flowing cut along a 20-stud dash. Fire: five burning cuts in a 12-stud whirl. Wind: a 40-stud cyclone slash. Void: a soundless cut landing 0.6 s later on everything within 18 studs. Then the dial jumps two rings instead of one.
  - Hold: Turn the dial by hand (each 0.4 s held steps it one ring, shown on screen) and release to unleash the ring you stopped on. A hand-picked ring never Ripens.
  - CC: Earth guard break (Exposed 1.2 s); Wind knockback 15 studs; Void 0.6 s stagger. Counter: The glyph behind him tells you what's coming: Earth and Fire are short-range (step out), Water is a dash line (sidestep), Wind is a projectile (block or duck), Void lands 0.6 s late (leave 18 studs).
  - Looks like: The lit ring's glyph flares behind him in giant brush calligraphy: a brown dust crater, a blue ripple trail, orange petals of flame, a white gale crescent, or a silent black slash that leaves the air cracked.
- **V: The Hanging Pine of Ichijoji** (aoe, tier 4, 18 s, 35 studs). *In 1604 the Yoshioka school waited in ambush at the hanging pine of Ichijoji; Musashi came early, struck from its shade and cut his way out, driving them together 'like a string of fish' as the Water Scroll teaches against many enemies.*
  - Tap: An ink pine bursts from the ground up to 35 studs away (0.6 s root-spread telegraph); its branches sweep every enemy within 26 studs into one straight line (pulled up to 12 studs), then he blurs down the line with both swords: 4 hits on each, the last launching 10 studs. The lit ring applies to every target.
  - Hold: Arrive Early. Plant the pine silently with no sweep; for 5 s the first enemy to come within 14 studs of it triggers the full sweep while he dashes in from anywhere within 60 studs, Ripening the lit ring on the way.
  - CC: pull 12 studs into a line; launch 10 studs. Counter: The roots show the 26-stud sweep 0.6 s early: leave it, or sidestep once lined up (the dash is a straight line). A waiting pine is visible and falls to 3 hits before it triggers.
  - Looks like: A crooked black pine paints itself onto the air in quick brushstrokes, branches lashing like whips; his dash is one white stroke down the line, with ink leaves exploding at every hit.
- **F: The Oar at Ganryujima** (aoe, tier 5, 85 s, 60 studs). *13 April 1612: he rowed to Ganryujima hours late, carved an oar into a sword on the way, and dropped Kojiro with a single blow while Kojiro's swallow cut only took his headband.*
  - Tap: The ground within 60 studs becomes an ink sea with a tide line (1.2 s telegraph) as he vanishes into a phantom rowboat, carving the oar. He rises at the targeted enemy with a 16-stud oar for one overhead carrying all five rings at once: guard-breaking, a free follow-up, a burning hit, a 26-stud crater, unblockable. Player cap: 50% of a same-level player's max health per cast.
  - Hold: Row longer, up to 3 s more (untargetable; the boat's shadow shows where it will land and he can steer it anywhere within 60 studs). Each extra second widens the crater by 8 studs.
  - CC: main target 1.2 s stun; crater knockdown. Counter: The tide line and boat shadow warn for 1.2 s or more: leave the 60 studs, or spread out so only one person takes the oar. It is a single vertical blow: sidestep its long shadow in the last 0.4 s.
  - Looks like: The world turns to ink wash with an amber sunrise behind him; a black rowboat glides across the ground, then a towering oar-sword falls with a deep wooden crack and a ring of five element colours.

**Awakening: Reigando: The Way of the Void.** Musashi's robes turn to flowing ink wash and five faint rings hover behind him like a halo. The dial gains a sixth ring, Sky, after Void: a move cast on Sky takes all five bonuses at half strength, and rings Ripen after 1.5 s. Red Leaves Cut disarms for 2 s, Spark from the Flint gets 2 charges, The Hanging Pine of Ichijoji raises two pines that sweep into a cross, and The Oar at Ganryujima can be held to hurl the oar 60 studs and catch it for a second blow. *(Story: In 1643 he withdrew to the Reigando cave to write the Void Scroll: 'By knowing things that exist, you can know that which does not exist.')*

**Combo:** M1 x4 > X Spark from the Flint on Earth (launch, guard break) > Z Red Leaves Cut on Water (disarm + free cut) > C Mountain-Sea Change on Fire (dial jumps to Void) > wait 2.5 s to Ripen > V The Hanging Pine of Ichijoji, unblockable.

## Leonidas (Historical, Form)

*In 480 BC King Leonidas of Sparta marched to Thermopylae, the Hot Gates, with three hundred hand-picked Spartans, every one a father with a living son, and held the narrow pass against the army of Xerxes for three days. Told to hand over their weapons, he answered 'Molon labe': come and take them. Betrayed by a goat path over the mountain, he sent the allies home and made the last stand on a small hill, fighting with spears, then swords, then bare hands.*

A bronze wall with three hundred ghosts at your back: let them take the hits, spend your men on huge plays, and fight hardest when only a handful remain.

**Signature: The Three Hundred.** A counter of 300 spectral Spartans stands behind him, on his HUD and as a ghost phalanx. Blocked hits and hits on his front 160 degrees spend Spartans instead of health, 1 Spartan per 0.2% of his max health (300 = 60%), and moves can commit Spartans for bigger versions. Below 100 he makes the Last Stand: +20% damage, immune to knockback, and committing costs nothing. Spartans refill 30 per second after 6 s out of combat, and each wall-splat or ledge-out he causes returns 10. *(Story: Herodotus' three hundred at Thermopylae, who held the front of the pass shield to shield, and the last stand on the hill when only a few were left.)*

**Passive: Each Shield Covers Two.** Heavy: +20% max health and double mass (half knockback taken, his knockback hits harder). Allies within 10 studs behind him have hits from his front absorbed by his Spartans too, at the same rate. *(Story: A hoplite's shield covered the man beside him as much as himself, which is why a Spartan could come home without his helmet but never without his shield.)*

**M1:** Dory-and-aspis string: three spear thrusts (11-stud reach) and an aspis bash that staggers 0.4 s; hold M1 to advance behind the raised shield at 70% speed while frontal hits feed the Three Hundred.

- **Z: Othismos** (dash, tier 2, 7 s, 16 studs). *Othismos, the great shove of locked shields; on the last day at Thermopylae the Persian front was pushed back so hard that many were driven into the sea.*
  - Tap: Drive forward 16 studs behind the aspis with the ghost phalanx at his shoulders; enemies in the 10-stud-wide front are carried with him and slammed into any wall in the way (wall-splat). Frontal hits during the drive cost half the usual Spartans.
  - Hold: Commit 20 Spartans. The ghost phalanx bursts ahead as a 20-stud-wide wall of shields that shoves everything 30 studs (tier 3) while he runs behind it; anyone shoved off a ledge keeps falling.
  - CC: carried up to 16 studs (30 on hold); wall-splat 0.5 s stun. Counter: It can't turn: sidestep the lane or hit him from the side, where the Spartans don't cover him. Don't stand between him and a wall or a ledge.
  - Looks like: Crimson cloak snapping, a bronze shield-face blazing amber, ghost hoplites locking shields with a rolling thunder of bronze.
- **X: Molon Labe** (aoe, tier 3, 9 s, 22 studs). *Xerxes demanded that the Greeks hand over their weapons; Leonidas answered with two words, 'Molon labe': come and take them.*
  - Tap: He offers the dory point-first and 30 ghost spears thrust with it down a 22-by-8-stud lane: 2 hits, the second launching 8 studs (his combo starter). In the Last Stand the lane is 30 studs and hits 3 times.
  - Hold: The dare. Plant spear and shield for up to 1.5 s: the first enemy who steps within 10 studs of his front, or lands a melee hit on it, is met by 30 spears at once (tier 4, 0.8 s stun), and that hit costs no Spartans.
  - CC: launch 8 studs; dare 0.8 s stun. Counter: The tap has a 0.3 s spear drawback: sidestep the lane. The dare shows its crimson half-circle: wait out the 1.5 s, come from the side or behind, or hit him with a projectile from beyond 10 studs.
  - Looks like: A rank of translucent bronze spear-tips stabs out as one with a single 'MOLON LABE' from three hundred voices; the dare plants a crimson half-circle on the ground.
- **C: Fight in the Shade** (zone, tier 3, 15 s, 40 studs). *Warned that the Persian arrows would hide the sun, the Spartan Dienekes answered: 'Then we will fight in the shade.'*
  - Tap: He lifts his aspis and the Three Hundred lock shields overhead: a 22-stud bronze dome for 4 s. Every enemy projectile that strikes it is caught (1 Spartan each, up to 30), and allies under it have outside hits absorbed by his Spartans. When it ends, every caught projectile is hurled back as a ghost spear at enemies within 40 studs (tier 3 total).
  - Hold: Commit 40 Spartans: the dome grows to 32 studs, lasts 6 s, and allies inside take 25% less damage from every direction.
  - CC: return spears 0.3 s stagger each. Counter: Don't feed it projectiles: walk under its edge and fight in melee, or wait 4 s. The return volley only throws back what it caught.
  - Looks like: A roof of interlocking bronze shields, each with a crimson lambda, throws cool amber shade; arrows clatter into it like hail and fly back as glowing spears.
- **V: Spear, Sword, Bare Hands** (aoe, tier 5, 20 s, 36 studs). *On the last day their spears broke, so they fought on with swords, and when the swords were gone, with their hands, as Herodotus tells it.*
  - Tap: Commit 60 Spartans for three escalating strikes in an 18-stud front while the ghosts echo each one across a 36-stud cone: the dory shatters in a sweeping thrust (launch 8), the xiphos cuts four times in the air, then he catches the target bare-handed and hurls them 45 studs (wall-splat). In the Last Stand it costs nothing and the throw reaches 60 studs.
  - Hold: Skip straight to the hands: lunge 24 studs, seize the first enemy and pound them three times before the throw; commits 30 Spartans.
  - CC: launch 8 studs; throw 45 studs; wall-splat 0.5 s stun; the hold is a grab (beats block). Counter: 0.5 s windup with the spear drawn back: leave the 18-stud front, or parry the opening thrust to stop the whole chain. The hold's grab loses to any attack during its lunge.
  - Looks like: Bronze splinters, then a flurry of crimson sword arcs, then two huge ghost hands of amber light closing around the target; every strike rings like a struck bell.
- **F: Go Tell the Spartans** (transform, tier 5, 90 s, 50 studs). *Simonides' epitaph at Thermopylae: 'Go tell the Spartans, stranger passing by, that here, obedient to their laws, we lie.'*
  - Tap: Kneel for 1.5 s as the epitaph's letters circle him, then every remaining Spartan fuses into his armour and he rises as a 4x-size bronze colossus for 18 s (bonus health 0.2% of max per Spartan fused), immune to knockback, with a 50-stud shockwave as he rises. M1 becomes 26-stud spear sweeps, Othismos shoves 50 studs, Molon Labe's lane reaches 45 studs. Player cap: 50% of a same-level player's max health per cast.
  - Hold: The Last Hill. Instead of growing, raise the 30-stud hillock of Kolonos under him for 12 s: on it he and his allies can't be moved, he refills 10 Spartans per second, and enemies climbing it are slowed 30%.
  - CC: rising shockwave knockback 20 studs; colossus M1 0.4 s stagger. Counter: A grab interrupts the 1.5 s kneel. Fewer Spartans means a thinner colossus: drain them by hitting his front first, then kite the slow giant and strike his back.
  - Looks like: Bronze cracks across him in amber light, then a towering bronze king with a crimson horsehair crest rises, three hundred ghost shields welded into his armour; every step sends out a ring of frost and ash.

**Awakening: The Stone Lion of Thermopylae.** His helm grows a mane of crimson light and a stone lion's roar rolls under every step. The Three Hundred refill 4 per second in combat as long as he hasn't stepped backward for 3 s, and the Last Stand begins below 150. Othismos gets 2 charges, Fight in the Shade throws back every caught projectile twice, and Go Tell the Spartans lasts 24 s with a ghost phalanx marching beside the colossus. *(Story: Herodotus records the stone lion raised in honour of Leonidas on the hill where the three hundred made their last stand.)*

**Combo:** M1 x3 > X Molon Labe (launch) > M1 x2 > Z Othismos into a wall (splat) > V Spear, Sword, Bare Hands > C Fight in the Shade to soak the return fire.

## Joan of Arc (Historical, Valor)

*A farm girl from Domremy heard Saint Michael, Saint Catherine and Saint Margaret tell her to save France. At seventeen she rode to Orleans under a white standard, pulled an English bolt from her own shoulder at Les Tourelles and broke a siege nobody believed could be broken, then stood beside Charles VII as he was crowned at Reims. She was burned at Rouen at nineteen, and the executioner swore her heart would not burn.*

Listen for the saints, answer them in time, and turn every heeded call into a brighter, bolder move until your banner catches fire.

**Signature: Heed the Voices.** Every 6 s in combat one of her three saints (each with their own voice and halo colour) names one of her ready moves above the hotbar. Casting the named move within 5 s gives its Heard version (listed on each move) and 1 Faith (max 5). At 5 Faith her banner ignites for 8 s: every move is Heard and her M1s leave burning lilies, then Faith resets to 0. *(Story: From the age of thirteen she heard her saints in her father's garden at Domremy, and at her trial she said she had done nothing except by their command.)*

**Passive: Forty Times My Banner.** Her M1s and moves use the white standard, never the sword. Allies within 20 studs of her regain stamina 25% faster and shrug off 30% of every slow, and she takes 3% less damage per Faith point she holds. *(Story: At her trial she said she loved her banner forty times more than her sword, and carried it in battle so that she would never kill anyone.)*

**M1:** Standard-spear string: two thrusts (11 studs), a wide flag sweep that pushes 4 studs and a rising pole lift that pops the target 5 studs; hold M1 to plant the butt and spin the flag in a 10-stud guard.

- **Z: Jhesus Maria** (aoe, tier 2, 5 s, 18 studs). *Her standard bore the words 'Jhesus Maria' beside two angels on a field of lilies, and soldiers followed it rather than any sword.*
  - Tap: Unfurl the standard in a sweeping 18-stud arc: 2 hits, the second dragging enemies 6 studs toward the flag's tip, and allies the flag passes over are cleansed of one slow. Heard: the sweep becomes a full 360-degree spin that launches 6 studs.
  - Hold: Raise the standard and listen for up to 2 s: a saint speaks at once instead of waiting the 6 s, and the named move's Heard window stretches to 6 s. Once per voice.
  - CC: drag 6 studs; Heard launch 6 studs. Counter: The arc only covers her front: step behind her or block (no drag on a block). Listening leaves her standing still for up to 2 s: punish it.
  - Looks like: A huge white silk banner sweeps through the air, its gold lilies and painted angels flaring sky blue; a soft choir chord sounds on Heard.
- **X: All Is Yours, Go In!** (dash, tier 3, 9 s, 22 studs). *At Les Tourelles on 7 May 1429 she told a soldier to watch until the fringe of her standard touched the wall, then cried 'All is yours, go in!' and the fort fell.*
  - Tap: Charge 22 studs with the standard couched like a lance; the first enemy is launched 7 studs (her combo starter). If the fringe touches an enemy or a wall, it flares: she and allies within 25 studs gain 25% speed and 15% damage for 4 s. Heard: the flare also cleanses roots and slows.
  - Hold: Lean a gold scaling ladder on any wall or enemy within 25 studs, run up it in 0.5 s and dive 20 studs further, banner-first, into a 14-stud slam that knocks down.
  - CC: launch 7 studs; ladder slam knockdown. Counter: A straight line: sidestep it. The ladder takes 0.5 s to climb and shows her landing circle: move out, or hit her while she's on it.
  - Looks like: A streak of white silk and blue light with a trumpet note; the fringe flare is a burst of gold fleurs-de-lis, and the ladder is glowing gold timber.
- **C: The Bolt at Les Tourelles** (buff, tier 3, 14 s, 50 studs). *Struck between neck and shoulder by a bolt at Les Tourelles, she pulled it out herself, had the wound dressed and went back to lead the final assault.*
  - Tap: (castable while stunned or rooted) She wrenches a bolt of light from her shoulder, cleansing every stun, root, slow and damage-over-time on her and healing 10% max health (+2% per Faith), then hurls it 50 studs, piercing one enemy per Faith point (tier 3). Heard: allies within 15 studs are healed the same amount.
  - Hold: Leave it in. For up to 2 s she takes 30% less damage; release to pull the bolt and throw it at +1 tier if she was hit during the hold.
  - CC: 0.4 s stagger on each enemy pierced. Counter: It can't cleanse what hasn't landed yet: bait it out, then save your real stun for the 14 s it's down. The thrown bolt flies straight: sidestep it.
  - Looks like: A white-gold crossbow bolt drawn from her shoulder in a spray of lily petals; the throw leaves a sky-blue streak and a ringing note.
- **V: The Bells of Orleans** (zone, tier 4, 18 s, 35 studs). *When Les Tourelles fell, the bells of Orleans rang all night, and the next morning the English lifted the siege and marched away.*
  - Tap: Plant the standard (0.8 s windup as a ring of gold bells appears) to raise a 35-stud dome of tolling bells: four tolls 0.75 s apart, each a shockwave from the standard that hits every enemy inside and pushes them 8 studs outward, while allies inside heal 3% max health per toll. Heard: six tolls.
  - Hold: The Siege Lifts. Every bell rings at once after a 1.4 s windup: one great toll (tier 5) that throws every enemy inside 30 studs out of the dome.
  - CC: push 8 studs per toll; great toll knockback 30 studs. Counter: The bells hang for 0.8 s before the first toll: leave the 35 studs, or break the planted standard (25% of her max health) to silence it.
  - Looks like: Gold church bells swing in a ring overhead, each toll a visible sky-blue sound ripple across the ground, with lilies blooming where her allies stand.
- **F: Crowned at Reims** (zone, tier 5, 80 s, 60 studs). *On 17 July 1429 Charles VII was crowned in Reims Cathedral with Joan beside him holding her standard; it had borne the burden, she said, so it was right it should have the honour.*
  - Tap: Plant the standard as a 55-stud rose window of stained glass draws itself on the ground (1.2 s telegraph). It lifts into the sky and twelve coloured petal beams spiral down across it over 3 s, each striking once per target, while allies beneath it are anointed with a shield of 20% max health. The last beam ignites her banner (full Faith). Player cap: 50% of a same-level player's max health per cast.
  - Hold: Aim the rose window anywhere within 60 studs instead of centring it on herself.
  - CC: each beam 0.3 s stagger; last beam launch 8 studs. Counter: The window draws itself for 1.2 s: get out of it. The beams spiral on a path you can watch, so keep moving against the spiral, and a grab during the plant cancels the whole thing.
  - Looks like: A cathedral rose window in sapphire, ruby and gold glass blooms across the ground, rises into the sky and pours down twelve beams of coloured light to an organ chord and a crowning bell.

**Awakening: The Heart That Would Not Burn.** Her armour turns polished white gold and a living ember glows through the breastplate where her heart is, untouched by any flame. Saints speak every 4 s, Heard windows last 7 s, and the banner ignites at 4 Faith and burns for 12 s. Jhesus Maria sweeps twice, All Is Yours, Go In! flares on every hit, The Bells of Orleans tolls eight times, and while the banner burns she is immune to damage-over-time. *(Story: Witnesses at the retrial said the executioner at Rouen found her heart untouched by the fire and feared he had burned a saint.)*

**Combo:** M1 x3 > X All Is Yours, Go In! (launch) > Z Jhesus Maria, Heard (360 launch) > M1 x2 > V The Bells of Orleans > C The Bolt at Les Tourelles to cleanse and finish.

## Tesla (Historical, Element)

*Nikola Tesla saw the rotating magnetic field in a vision in a Budapest park in 1882 and built the alternating-current world that beat Edison's direct current in the War of the Currents. At Colorado Springs in 1899 he threw artificial lightning more than 40 metres long, and at Wardenclyffe he raised a tower to send power through the earth to anyone, for free. In old age he promised a 'teleforce' death ray and loved a white pigeon whose eyes, he said, shone brighter than any lamp he ever built.*

Paint the field in plus and minus, then close the circuit: lightning leaps through every opposite charge in a chain reaction.

**Signature: Alternating Current.** His hits charge targets + (cyan) or - (violet) for 6 s, and his polarity flips after every move he casts; holding M1 for 0.3 s flips it by hand. Hitting a target that carries the opposite charge completes a circuit: +30% damage, and lightning chains to every charged enemy within 20 studs (tier 1 each). Hitting the same charge repels the target 14 studs instead. *(Story: The War of the Currents: Tesla's alternating current, which reverses direction many times a second, against Edison's one-way direct current.)*

**Passive: Lamps in His Hands.** Element body: M1s from players without Iron Will pass through him as sparks (4 stamina each), and each pass-through charges the attacker with his opposite polarity. Water and metal he hits stay live for 2 s: anyone touching them takes his charge too. *(Story: At his lectures Tesla lit lamps in his bare hands, passing high-frequency current through his own body to show it was harmless.)*

**M1:** Arc jabs: three crackling palm strikes (10 studs) that charge the target with his polarity, then a forked spark (14 studs) that jumps to a second enemy within 8 studs; hold M1 for 0.3 s to flip polarity with a bright snap.

- **Z: War of the Currents** (projectile, tier 2, 5 s, 45 studs). *The 1880s battle between Tesla's AC and Edison's DC over who would light America, settled when AC lit the 1893 Chicago World's Fair.*
  - Tap: Fire a crackling bolt 45 studs in his current polarity. Against an opposite charge it completes the circuit and chains; against the same charge it repels the target 14 studs (into a wall for a wall-splat); an uncharged target simply takes his charge.
  - Hold: A slower twin-helix bolt of both charges (30 studs) that strikes as + then as -, completing a circuit on its own target (tier 3) and chaining to every charged enemy within 20 studs.
  - CC: repel 14 studs on a same charge; wall-splat 0.5 s stun. Counter: His gloves show his polarity, and the bolt is a dodgeable projectile. Spread out from charged allies so the chains have nowhere to jump.
  - Looks like: A jagged cyan or violet bolt with a sharp crack; the twin helix is a corkscrew of both colours humming like a transformer.
- **X: Earthquake Machine** (aoe, tier 3, 10 s, 30 studs). *In 1898 his small mechanical oscillator shook his Houston Street laboratory so hard that the neighbours called the police, and Tesla smashed it with a sledgehammer.*
  - Tap: Slam a brass oscillator into the ground: three resonance pulses roll through a 22-stud circle and the third launches everyone 10 studs (his combo starter). The pulses alternate polarity, so anyone hit by two of them completes a circuit.
  - Hold: Tune it. Toss the oscillator up to 30 studs; it whines for 1.5 s, finds the resonance and quakes a 28-stud circle, knocking every enemy down and doubling damage on anyone already charged.
  - CC: launch 10 studs; tuned quake knockdown. Counter: The pulses come 0.4 s apart: leave the 22 studs before the third. The tuned version whines for 1.5 s first: walk out of its circle.
  - Looks like: A brass piston drum hammers the ground; concentric cyan and violet rings ripple out with a deep rising hum and cracking floor tiles.
- **C: Rotating Magnetic Field** (zone, tier 3, 13 s, 30 studs). *Walking in a Budapest park in 1882 and reciting Goethe's Faust, Tesla suddenly saw the rotating magnetic field that would drive every induction motor.*
  - Tap: A 24-stud field spins up around a point within 30 studs for 3 s: + targets are spun clockwise and drawn to the centre, - targets are flung to the edge, and uncharged targets take his polarity. When it stops, every charged enemy inside is struck once and opposite charges arc into each other.
  - Hold: Induction Motor. Centre the field on himself and become a spinning dynamo for 3 s: +40% move speed, with sparks lashing everything within 12 studs every 0.5 s in alternating polarity.
  - CC: pull to the centre (+) or push to the edge (-); final strike 0.4 s stagger. Counter: It sorts by charge: let yours fade (6 s) before stepping in, or leave the 24-stud ring during its 3 s. The dynamo only reaches 12 studs: kite it.
  - Looks like: A ring of iron-filing light rotates like a motor; + targets glow cyan and spiral in, - targets glow violet and bounce out; the dynamo is a whirling coil of both colours.
- **V: World Wireless System** (construct, tier 4, 18 s, 35 studs). *Wardenclyffe, his 57-metre tower on Long Island, was meant to be the heart of a 'world wireless system' sending power through the earth itself.*
  - Tap: A lattice tower rises up to 35 studs away (1 s, the ground glows) and turns the ground within 35 studs into a live plate for 3 s. Every 0.5 s it charges every enemy standing on it, flipping their polarity each pulse, so every pulse completes a circuit and chains. Being in the air skips a pulse.
  - Hold: Free Power for All. The tower powers allies within 35 studs for 6 s instead: their hits carry his current polarity and complete circuits just like his own.
  - CC: 0.2 s stagger per pulse. Counter: The grid flashes before every pulse: jump, climb onto a ledge or roof, or break the tower with two heavy hits.
  - Looks like: A white-and-copper lattice tower topped with a mushroom dome; its plate is a glowing cyan-violet grid that flips colour with a heavy thrum at each pulse.
- **F: Teleforce** (projectile, tier 5, 85 s, 90 studs). *In 1934 Tesla announced 'teleforce', a particle beam he said could bring down ten thousand planes 400 kilometres away; the newspapers called it his death ray.*
  - Tap: He rises 10 studs on a column of current and charges for 1.5 s while a cyan dot paints the target and the air hums. Then a 90-stud piercing beam fires for 2 s, sweepable at 40 degrees per second; it flips polarity every 0.25 s, completing circuits on all it touches, and arcs leap to enemies within 15 studs of its path. Player cap: 50% of a same-level player's max health per cast.
  - Hold: Lock the beam on the painted target instead of sweeping: it tracks them for 1.2 s at half width, and breaking line of sight ends it.
  - CC: 0.25 s stagger per flip; final flip knockback 15 studs. Counter: The 1.5 s charge and the painted dot are the warning: get behind a wall. The sweep is slow, so cross it rather than run along it, and spread out so the arcs can't jump.
  - Looks like: A blinding beam braided from cyan and violet like a rope, a vacuum-tube glow in his chest and a rising whine; the ground beneath its path melts into glowing glass lines.

**Awakening: The White Pigeon's Light.** A white pigeon of pure light perches on his shoulder and his coat becomes a lattice of cyan and violet filaments. Circuits chain twice (to charged enemies within 30 studs) and repels add a 0.4 s stagger. War of the Currents fires three alternating bolts, Rotating Magnetic Field reaches 34 studs, and Teleforce fires a second beam from the pigeon that he aims separately for 1 s. *(Story: Tesla said that when his beloved white pigeon died, a light came from her eyes more intense than any lamp in his laboratory.)*

**Combo:** M1 x3 (charges +) > hold M1 to flip to - > Z War of the Currents completes the circuit > X Earthquake Machine (launch) > C Rotating Magnetic Field to sort them > V World Wireless System.

## Archimedes (Historical, Element)

*Archimedes of Syracuse found the law of the lever, ran from his bath shouting 'Eureka!' when he saw how to test King Hiero's golden crown, and trapped pi between polygons of 96 sides. When Rome besieged Syracuse in 214 BC his iron claw hoisted ships out of the sea and his mirrors, the legend says, set their sails on fire. When the city fell, a soldier found him drawing circles in the sand, and tradition gives him the last words 'Do not disturb my circles.'*

Draw the battlefield like a geometry problem: drop points, close triangles and circles, then solve it with levers, claws and burning light.

**Signature: Circles in the Sand.** Each of his moves leaves a glowing chalk point where it lands (max 3; the oldest fades after 20 s). Three points join into a Triangle for 8 s: enemies inside take 20% more from him and his projectiles ricochet once off its edges. Levers pivot on points, mirrors stand on them, and his C draws a circle of do-not-disturb ground around him. *(Story: Archimedes worked his geometry in sand and ash, and died bent over a diagram he refused to leave.)*

**Passive: The Law of the Lever.** Element body: M1s from players without Iron Will pass through him as refracted light (4 stamina each). His knockback ignores mass (Heavy foes fly as far as anyone), he sees the landing arc of everything he launches, and launched enemies or objects hit 25% harder on impact. *(Story: On the Equilibrium of Planes proved that a small weight far from the fulcrum balances a huge one close to it, so any mass can be moved.)*

**M1:** Compass-and-rod string: three quick strikes with a bronze compass (8 studs), then a spin that scribes a 12-stud chalk arc; the 4th hit leaves a chalk point (once per 6 s). Hold M1 to focus a 16-stud sunbeam lance that heats up over 1 s.

- **Z: Dos Moi Pou Sto** (aoe, tier 2, 6 s, 20 studs). *'Give me a place to stand' (dos moi pou sto), his boast about the lever, made, the story goes, after he hauled a loaded ship ashore alone with a compound pulley.*
  - Tap: A bronze lever slams down under the nearest enemy within 20 studs and flips them 16 studs up on a 12-stud slab (his combo starter), leaving a chalk point at the fulcrum. If the fulcrum lands on an existing point the lever is longer: a 30-stud launch in the direction he aims.
  - Hold: Put the fulcrum under himself and catapult 50 studs along a shown arc, leaving chalk points at takeoff and landing; the landing knocks enemies 10 studs back in a 10-stud ring.
  - CC: launch 16 studs (30 on a chalk point). Counter: The fulcrum glows under the target for 0.3 s: sidestep off it. Recover from the launch with a sidestep after 0.4 s, and landing-roll to halve the fall.
  - Looks like: A glowing bronze beam pivots on a chalk triangle with a deep wooden creak, and the slab flips in a spray of golden sand.
- **X: The Iron Hand** (grab, tier 3, 11 s, 40 studs). *Polybius describes his 'iron hand': a claw on a chain swung from a crane over the city walls, which gripped Roman prows, stood the ships on end and let them drop.*
  - Tap: A bronze claw drops from a crane of light onto a point within 40 studs (0.6 s shadow), grabs the first enemy, hoists them 25 studs and drops them (fall damage applies). Inside his Triangle it swings them into each vertex in turn (3 hits) before the drop.
  - Hold: Grab a boulder, car or wreck (or an enemy) and swing it as a wrecking flail through a 30-stud arc (tier 4), then fling it 50 studs along a shown arc.
  - CC: grab (beats block); lift 25 studs and drop. Counter: The shadow lands 0.6 s early: dash out of it. A landing roll halves the drop, and the flail's arc is shown, so duck behind cover.
  - Looks like: A huge bronze claw on a golden chain hangs from a crane-arm drawn in chalk lines; its shadow is a dark hand spreading on the ground.
- **C: Noli Turbare Circulos Meos** (zone, tier 3, 13 s, 20 studs). *The words tradition gives him when a Roman soldier stepped on his diagram: 'Noli turbare circulos meos', do not disturb my circles.*
  - Tap: He drags his rod and draws a 20-stud circle around himself in 0.6 s, lasting 5 s. The first time each enemy crosses its line, either way, a compass needle stabs them (tier 3) and shoves them back across it; projectiles crossing the line glance off along it. Drawn inside his Triangle, the circle also gives the Triangle's bonus to allies within it.
  - Hold: Keep drawing for up to 1.5 s (rooted), inscribing a polygon inside the circle at 32 sides per 0.5 s, as he trapped pi; at 96 sides the circle becomes a lens and its whole interior flashes for tier 4.
  - CC: crossing stab 0.5 s stagger and shove 6 studs. Counter: Each enemy is stabbed only on the first crossing: tank one needle and you're in, or wait the 5 s outside. The polygon draw roots him for 1.5 s: punish it before the lens.
  - Looks like: A perfect circle of glowing chalk scored into the ground with Greek letters around its rim; the 96-gon spins inside it like a gold gear before the lens flash.
- **V: Mirrors of Syracuse** (construct, tier 4, 18 s, 50 studs). *The legend of the burning mirrors: Archimedes had polished bronze turned on the Roman fleet until the sun set its sails alight.*
  - Tap: Bronze mirrors rise on his chalk points (missing ones rise around the target) and focus one sunbeam on a point within 50 studs; the hot spot drifts toward the nearest enemy at 8 studs/s and ramps from tier 2 to tier 4 over 3 s. If the three mirrors form a Triangle, the focus sits at its centre, twice as wide, and ramps to tier 5.
  - Hold: Set the Sails Alight. Steer the focus by hand as a 60-stud burning line he drags across the field for 2 s, leaving a fire trail for 4 s.
  - CC: 20% slow while in the hot spot. Counter: The spot drifts slowly: keep moving and it never ramps. Break a mirror with two heavy hits, or put cover between you and the mirrors to cut the beam.
  - Looks like: Three tall polished bronze mirrors throw rainbow-fringed beams that meet in a white-gold point; the ground glows molten and smokes where it lingers.
- **F: Move the Earth** (aoe, tier 5, 80 s, 60 studs). *The second half of his lever boast: give him a place to stand and a long enough lever, he said, and he would move the earth itself.*
  - Tap: A fulcrum of light splits a 60-stud disc within 40 studs into two halves (1.3 s telegraph: a chalk diagram and a giant lever). He presses down: the far half heaves up and launches everyone on it 35 studs, then both halves slam down in a quake that hits every enemy inside; enemies in his Triangle fly toward its centre. Player cap: 50% of a same-level player's max health per cast.
  - Hold: Turn the fulcrum to choose which half rises, and hold the slam for up to 1.5 s while the high side tilts further (launch up to 50 studs).
  - CC: launch 35 studs; quake knockdown. Counter: The 1.3 s diagram shows the split line: stand on the near half or leave the disc. Landing-roll to halve the fall from the launch.
  - Looks like: A colossal golden lever on a glowing triangular fulcrum; the ground cracks along the chalk line and tilts like a seesaw, sand pouring off the lifted edge, then slams down with a booming quake.

**Awakening: The Sphere and the Cylinder.** A gold sphere inside a cylinder of light turns slowly around him and his chalk lines shine rainbow. He keeps 4 chalk points, so two Triangles can stand at once, each lasting 12 s. Dos Moi Pou Sto flips a second target, The Iron Hand grabs two enemies, Mirrors of Syracuse raises a fourth mirror, and Move the Earth tilts twice, seesawing back. *(Story: He asked for a sphere inside a cylinder on his tomb, his proudest proof; Cicero found it overgrown outside Syracuse in 75 BC.)*

**Combo:** M1 x4 (point 1) > Z Dos Moi Pou Sto (point 2, launch) > X The Iron Hand where they fall (point 3: the Triangle closes, vertex slams) > C Noli Turbare Circulos Meos inside the Triangle > V Mirrors of Syracuse on the Triangle (tier 5 focus).

## Boudica (Historical, Element)

*When Rome seized the Iceni kingdom, flogged its queen and wronged her daughters, Boudica raised Britain in AD 60-61. Before the war she let a hare run from the folds of her cloak; it ran on the lucky side, she called on Andraste, goddess of victory, and then burned Camulodunum, Londinium and Verulamium so thoroughly that a red layer of ash still lies under London. Tacitus says she drove her chariot from tribe to tribe with her daughters before her, swearing to win or die.*

Loose the hare, ride its blue trail and turn every Foretold enemy into an eruption of wildfire as the rebellion grows.

**Signature: The Hare of Andraste.** Her Z looses a spirit hare that runs the field: enemies it passes are Foretold for 8 s, and it leaves a blue trail for 6 s. Her moves on Foretold enemies Erupt (an extra 10-stud fire burst, tier 1) and give 1 Rebellion (max 10, +3% damage each, fading 1 per 3 s out of combat). Standing on the hare's trail gives her +25% speed and makes her fire spread 50% wider. *(Story: Cassius Dio: before her speech Boudica let a hare escape from her garment, and when it ran on the side the Britons thought lucky, the crowd roared and she called on Andraste.)*

**Passive: The Red Layer.** Element body: M1s from players without Iron Will pass through her as embers (4 stamina each). Ground her fire burns stays Red Layer for 8 s: she moves 15% faster on it, and enemies standing on it heal 50% less. *(Story: Archaeologists still dig through a layer of burnt red clay and ash beneath London: the city she burned in AD 60-61.)*

**M1:** Spear-and-torch string: two burning spear thrusts (10 studs), a sweeping torch arc that lights the grass and a spear-butt shove (0.4 s stagger); the 4th hit Erupts on Foretold targets.

- **Z: The Hare from Her Cloak** (summon, tier 2, 6 s, 60 studs). *The hare she let run from the folds of her cloak before the rising, the omen that set the Iceni roaring.*
  - Tap: Loose a woad-blue spirit hare that sprints 60 studs along her aim, swerving to pass through up to 3 enemies within 10 studs of its path: each one is Foretold and takes a nip. It leaves its blue trail for 6 s.
  - Hold: Andraste's Side. Steer the hare with your aim for up to 2.5 s; when released it leaps and bursts into a 12-stud ring of blue fire (tier 3) that Foretells everyone inside.
  - CC: none (Foretold 8 s). Counter: The hare is fast but visible and only swerves 10 studs: sidestep its line, or pop it with one hit before it reaches you. Foretold fades in 8 s: back off and let it.
  - Looks like: A hare made of blue flame with orange-tipped ears, bounding in zig-zags and leaving glowing pawprints, released with a blare of a boar-headed carnyx.
- **X: Tribe After Tribe** (dash, tier 3, 9 s, 40 studs). *Tacitus: 'Boudica, with her daughters before her in a chariot, went up to tribe after tribe.'*
  - Tap: A scythe-wheeled war chariot of blue fire bursts into being under her and charges 40 studs, trampling: enemies are launched 8 studs (her combo starter) and the wheels leave twin fire lines. Started on the hare's trail, the chariot follows the trail's shape for 50% more distance, and Foretold enemies it hits Erupt.
  - Hold: Leap off mid-charge: the driverless chariot thunders on 40 studs and crashes in a 16-stud fire blast (tier 4) while she lands 12 studs to the side.
  - CC: launch 8 studs; crash knockback 14 studs. Counter: Off the trail it can't turn: stand by walls and let it crash, or sidestep. On the trail it follows the path the hare ran, so watch where the hare went.
  - Looks like: Two horses of woad-blue flame with orange manes, fire scythes on the wheels and her gold torc glinting; thunder of hooves and a carnyx blast.
- **C: Andraste's Grove** (zone, tier 3, 14 s, 35 studs). *Dio says the rebels held their rites to Andraste, their goddess of victory, in her sacred grove.*
  - Tap: A 26-stud grove of blue-burning trees bursts up around a point within 35 studs (0.8 s) and burns for 5 s: every enemy inside is Foretold and every hit she lands there Erupts for double Rebellion. When it ends the grove collapses in a blaze (tier 3).
  - Hold: Offer your Rebellion to Andraste: spend all of it; the closing blaze gains +10% per point spent and she heals 1.5% max health per point.
  - CC: collapse knockback 10 studs. Counter: The grove takes 0.8 s to grow: step out of the 26-stud ring and wait 5 s. The trees lean inward before the collapse: leave before they fall.
  - Looks like: Oak and ash trees of woad-blue fire with orange-hearted leaves rise in a ring, hare and boar shapes glowing on their trunks, before the grove crashes down in sparks.
- **V: Londinium Burns** (aoe, tier 4, 18 s, 50 studs). *In AD 60-61 her army burned Londinium to the ground, leaving the red layer that archaeologists still find beneath the city.*
  - Tap: Hurl the torch-spear 50 studs; where it lands a city of fire flashes up: four burning streets race 30 studs out in a cross, then the whole 30-stud block collapses in one blaze (tier 4), leaving Red Layer ground for 10 s. Foretold enemies caught in it Erupt and give 2 Rebellion each.
  - Hold: Throw the spear down the hare's trail instead: it rides the whole trail (up to 60 studs), setting a burning street along it that collapses in the same blaze.
  - CC: collapse launch 8 studs. Counter: The spear's arc and the four streets give 0.8 s of warning: step diagonally out of the cross before the block collapses.
  - Looks like: Ghostly Roman rooftops and colonnades flicker up out of the flames along the burning streets, then fold in on themselves in a roar of orange and blue fire.
- **F: Win or Perish** (transform, tier 5, 85 s, 70 studs). *Her words before the last battle, in Tacitus: she would win or die, and the men could live on as slaves if they wished.*
  - Tap: She raises her spear as a 70-stud ring of woad fire draws itself (1.2 s telegraph, a long carnyx note). Everyone inside is Foretold, nine spirit hares sweep the field, and for 10 s she is the Queen in Flame: 1.5x size, fire spreading double, every hit Erupting. At the end every enemy still Foretold Erupts at once, +5% per Rebellion spent. Player cap: 50% of a same-level player's max health per cast.
  - CC: final eruption launch 10 studs. Counter: Leave the 70-stud ring during its 1.2 s and you start un-Foretold. Then dodge the hares and let Foretold fade before the 10 s end, and spread out so her Eruptions don't splash your team.
  - Looks like: Her tawny hair streams as orange fire over woad-blue spirals, the great gold torc blazes at her throat, and nine blue hares race out across a field of red ash.

**Awakening: Andraste Answers.** Woad spirals blaze across her skin, her hair streams as orange fire and the gold torc burns white. Her Z looses two hares on mirrored paths, Foretold lasts 12 s and Rebellion caps at 15. Tribe After Tribe gets 2 charges, Londinium Burns adds a second, larger collapse 1 s later, and Win or Perish lasts 14 s. *(Story: Dio has her pray 'I thank you, Andraste, and call on you as woman to woman'; this is the answer the Iceni prayed for.)*

**Combo:** Z The Hare from Her Cloak through them (Foretold) > X Tribe After Tribe along the trail (launch, Erupt) > M1 x3 > V Londinium Burns > C Andraste's Grove where they land, hold to spend Rebellion.

## Sun Tzu (Historical, Element)

*Sun Tzu, a general of the state of Wu around 500 BC, wrote the thirteen chapters of The Art of War on strips of bamboo: 'All warfare is based on deception', 'when able to attack, seem unable', 'the supreme art of war is to subdue the enemy without fighting'. Tradition says that with Wu's small army he helped crush the mighty state of Chu at Boju in 506 BC and march into its capital, Ying.*

Every windup might be a lie: fake the telegraph, punish whoever flinches, and spend the Advantage you stole from them.

**Signature: All Warfare Is Deception.** Releasing any move early (pressing its key again during the windup) turns it into a feint: the full telegraph plays exactly, nothing fires, and 70% of the cooldown is refunded. Enemies who react during that telegraph (block, sidestep, dash or cast) are Deceived for 3 s: his next hit on them can't be blocked and deals +30%. Each Deceive gives him 1 Advantage (max 3), which his moves spend. *(Story: 'All warfare is based on deception. When able to attack, we must seem unable; when near, we must make the enemy believe we are far away' (The Art of War, chapter 1).)*

**Passive: Know the Enemy and Know Yourself.** Element body: M1s from players without Iron Will pass through him as jade smoke (4 stamina each). Once he has Deceived an enemy, he sees their stamina, posture and the cooldown of the last move they used for the rest of the fight. *(Story: 'If you know the enemy and know yourself, you need not fear the result of a hundred battles' (chapter 3).)*

**M1:** War-fan string: three fan slashes (9 studs) and a smoke burst that pushes 5 studs; hold M1 to flick a bamboo slip of The Art of War 25 studs that staggers 0.3 s.

- **Z: Feign Inability** (counter, tier 2, 6 s, 14 studs). *'When able to attack, we must seem unable... Hold out baits to entice the enemy. Feign disorder, and crush him' (chapter 1).*
  - Tap: He reels as if Exposed, with a perfect fake posture-break flash, for 0.8 s. Anyone who attacks him in that window strikes a husk of smoke, is Deceived, and he steps out 6 studs behind them with a fan strike (tier 2). Spend 1 Advantage: the strike launches 8 studs.
  - Hold: Appear Weak When Strong. Keep up the reeling act for up to 2.5 s while shuffling at 50% speed, then snap the fan open in a 14-stud smoke burst (tier 3) that Deceives anyone who attacked him during the act.
  - CC: 0.5 s stagger; launch 8 studs with Advantage. Counter: The fake has a tell: his smoke edges flicker jade, not red. Hold your attack for 0.8 s, or grab him (a grab isn't an attack and breaks the act).
  - Looks like: His posture bar seems to shatter in the usual red flash; a hit turns him into a puff of jade smoke and ink brushstrokes, and he steps out behind the attacker with his fan.
- **X: Fall Like a Thunderbolt** (dash, tier 3, 9 s, 22 studs). *'Let your plans be dark and impenetrable as night, and when you move, fall like a thunderbolt' (chapter 7).*
  - Tap: Dart 22 studs as a jade-ink thunderbolt; the first enemy hit is launched 8 studs (his combo starter). On a Deceived target the bolt strikes three times.
  - Hold: When Near, Seem Far. Dart 22 studs backward instead, leaving a coiled thunderbolt where he stood for 4 s; the first enemy to step on it is struck and launched 8 studs (tier 3).
  - CC: launch 8 studs. Counter: A 0.2 s crouch, then a straight line: sidestep it. The left-behind bolt is visible: walk around it instead of chasing him through it.
  - Looks like: A forked bolt of jade lightning painted in ink strokes with a thunderclap; the left-behind bolt crackles on the ground like a coiled brushstroke.
- **C: Half Across the River** (zone, tier 3, 12 s, 45 studs). *'When an invading force crosses a river, do not advance to meet it in mid-stream. It will be best to let half the army get across, and then deliver your attack' (chapter 9).*
  - Tap: Brush a river of jade ink 45 studs long and 10 wide across the ground ahead for 6 s: enemies wading in it are slowed 30% and can't sidestep. The first time each enemy reaches its middle, an ink wave strikes them (tier 3) and they're Deceived. Spend 1 Advantage: the river flows, carrying everyone in it 12 studs along its length.
  - Hold: Lay the river lengthwise from his feet toward his aim instead, so anyone chasing him has to wade its whole 45 studs.
  - CC: 30% slow and no sidestep in the river; mid-stream strike 0.4 s stagger. Counter: Go around its ends or wait 6 s. If you must cross, keep away from the middle line for as long as possible and hit him from range.
  - Looks like: A flowing ribbon of jade ink with drifting brush-painted reeds and ripples; the mid-stream strike is a cresting black wave.
- **V: Gongs, Drums, Banners and Flags** (construct, tier 4, 18 s, 40 studs). *'The spoken word does not carry far enough: hence gongs and drums. Nor can ordinary objects be seen clearly enough: hence banners and flags' (chapter 7).*
  - Tap: Four war banners slam down at the corners of a 36-stud square within 40 studs (0.8 s) and his drum begins: for 4 s, every 1 s, two banners snap and fire a smoke volley across the square between them (tier 4 total), each telegraphed by its flags 0.5 s before. Tapping V again during a snap feints that volley: the flags snap, nothing flies.
  - Hold: Drums by Night. Smother the square in night smoke: enemies inside can't see beyond 12 studs or lock on, and the volleys are announced only by the drum.
  - CC: each volley 0.3 s stagger; 20% slow inside the square. Counter: The square is fixed: leave it. Inside, watch which flags snap and step off that line, but don't panic-dodge, since some snaps are lies. Each banner breaks in two hits.
  - Looks like: Four tall jade banners painted with black brush characters; each snap is a crack of silk and a war-drum boom, and the volleys are streaking ink arrows.
- **F: The Thirteen Chapters** (aoe, tier 5, 80 s, 70 studs). *The thirteen chapters of The Art of War, from Laying Plans to The Use of Spies, written on bamboo strips bound with cord.*
  - Tap: He flings open a giant bamboo scroll and thirteen slips, one per chapter, slam down across a 70-stud field over 3 s, each painting its 8-by-40-stud stripe 0.5 s early; tapping F mid-cast makes the next slip a feint. Anyone who dodges or blocks a feint is Deceived, and the last slip, The Use of Spies, strikes every Deceived enemy. Player cap: 50% of a same-level player's max health per cast.
  - CC: each slip 0.4 s stagger; The Use of Spies 1.2 s stun. Counter: Every slip paints its stripe 0.5 s early: stand still in an unpainted gap and ignore stripes that aren't over you. If you never flinch at a feint, The Use of Spies never finds you.
  - Looks like: A colossal bamboo scroll unrolls across the sky; each slip falls like a wall of jade light with its chapter name blazing in ink, and the last one writes itself above every Deceived enemy.

**Awakening: The Fall of Ying.** His robe becomes living jade smoke written over with all thirteen chapters, and an ink seal of Wu glows on his fan. Feints refund their whole cooldown, Advantage caps at 5 and Deceived lasts 4 s. Feign Inability's hold no longer slows him, Half Across the River flows on its own every 2 s, and The Thirteen Chapters drops a second, crossing scroll. *(Story: Tradition says Wu's small army, guided by Sun Tzu, won five battles in a row and took Ying, capital of mighty Chu, in 506 BC.)*

**Combo:** Feint V (the banners snap; they dodge: Deceived) > X Fall Like a Thunderbolt on the Deceived target (three strikes, launch) > M1 x3 > C Half Across the River where they land > Z Feign Inability as they rush back in.

## Hannibal (Historical, Form)

*As a boy Hannibal Barca swore at his father's altar to be Rome's enemy forever, and in 218 BC he marched an army and thirty-seven war elephants over the Alps, splitting boulders with fire and vinegar. At Cannae in 216 BC he let his centre bow back until the legions poured in, then closed his wings and cavalry around them in the most famous encirclement in history. Told the Alps could not be crossed, he is said to have answered: 'I will find a way, or make one.'*

Hit them from two sides at once, you from the front and your elephant or torch-oxen from behind, and the pocket snaps shut around them.

**Signature: Double Envelopment.** When a target is hit from two sides (at least 120 degrees apart around it) within 2 s, by Hannibal, Surus, his torch-oxen or a thrown force, it is Encircled: the closing hit deals +35% and the target is Pocketed for 2 s inside a 12-stud purple ring it can't dash or move-cast out of (walking out is slowed 50%). Each target can be Encircled once per 8 s. *(Story: Cannae, 216 BC: his centre gave way on purpose while his African infantry closed on the Roman flanks and Hasdrubal's cavalry sealed the rear.)*

**Passive: Over the Alps.** Heavy: +15% max health and 1.5x mass. Snow, ice, rubble and steep slopes never slow him, climbing costs half stamina, and his charges and his beasts smash straight through destructible walls, glass, ice and enemy constructs (dealing their full hit to them) instead of stopping. *(Story: Livy tells how, crossing the Alps in 218 BC, he heated a blocking cliff with fire and split it with vinegar so the elephants could pass.)*

**M1:** Falcata string: three chopping cuts (8 studs) and a shield-rim bash that knocks back 6 studs (toward Surus if he's out); on a slope the 4th hit becomes a sliding slam.

- **Z: Surus** (summon, tier 2, 8 s, 40 studs). *Surus, 'the Syrian', the bravest of his elephants by Cato's account, had one tusk, and Hannibal is said to have ridden the last surviving elephant through the Arno marshes.*
  - Tap: Whistle and Surus, a one-tusked armoured war elephant, charges 40 studs along your aim from beside you, trampling (launch 6), then stands guard for 6 s, stomping a 12-stud circle every 1.5 s. While Surus is out, any target hit by both of you from opposite sides is Encircled.
  - Hold: Ride Surus for 4 s: 40% faster, immune to knockback, his tusk sweeping 14 studs; dismounting leaves him on guard for the remaining time.
  - CC: launch 6 studs; stomp 0.3 s stagger. Counter: Surus has 20% of Hannibal's max health and turns slowly: break him, or keep both of them in front of you so they can never hit from two sides.
  - Looks like: A towering ghost elephant in purple-and-white war barding with a single golden tusk, trumpeting; every stomp throws up frost and ash.
- **X: Torches on the Horns** (summon, tier 3, 10 s, 50 studs). *Trapped by Fabius in 217 BC, Hannibal tied burning brushwood to the horns of 2,000 oxen and drove them up a hill at night; the Romans chased the lights and left the pass open.*
  - Tap: Four oxen with blazing horns stampede from behind him through his aim point out to 40 studs, trampling (launch 7, his combo starter) and leaving burning hoofprints for 3 s. They count as a second side for Encirclement.
  - Hold: Night March. Send the herd wide: it swings in a 50-stud arc around the target and hits from the far side, so his own next hit closes the envelopment. Their torches show the arc 0.8 s early.
  - CC: launch 7 studs. Counter: The torches are bright: read the herd's arc and step off it, then turn so Hannibal and the herd are both in front of you. The herd can't change course once launched.
  - Looks like: Purple-white spectral oxen crowned with orange torch-fire on their horns stampede with a low rumble, trailing glowing hoofprints.
- **C: Find a Way or Make One** (dash, tier 3, 13 s, 35 studs). *His reply when told the Alps were impassable: 'aut viam inveniam aut faciam', I will find a way or make one.*
  - Tap: Charge 35 studs, breaking through every wall, construct and piece of cover in the path; enemies hit are launched 6 studs, and the road he leaves stays for 6 s as a purple ice lane where he and Surus move 40% faster and enemies are slowed 25%.
  - Hold: Fire and Vinegar. Douse the path first (1.2 s, hissing steam): the ground splits into a 35-stud fissure that knocks down everyone along it, then he charges down the open road.
  - CC: launch 6 studs; fissure knockdown. Counter: It only goes straight: sidestep it, and don't trust cover, since he goes through it. The fissure steams for 1.2 s first: step off its line.
  - Looks like: Glacier-white shards burst outward as walls give way, a hiss of vinegar steam, and a lane of purple-veined ice crackles behind him.
- **V: Cannae** (zone, tier 5, 20 s, 40 studs). *Cannae, 2 August 216 BC: the bowed Carthaginian crescent, the wings closing on the Roman flanks and Hasdrubal's cavalry sealing the rear.*
  - Tap: A 40-stud crescent of purple shields arcs on the ground around a point within 40 studs, its open side facing him (1 s). Its centre bows back, drawing enemies inside 10 studs deeper; then both wings slam shut from left and right and a cavalry wave seals the open side: three hits from three sides, Encircling everyone inside at once.
  - Hold: The Centre Holds. Let the centre bow for up to 1.5 s longer, drawing enemies up to 20 studs deep before it closes; if Surus or the oxen are out, they charge into the pocket for an extra hit.
  - CC: draw 10 studs (20 on hold); Pocketed 2 s. Counter: The crescent shows for 1 s: run out through its open side, toward Hannibal, before the wings and cavalry close.
  - Looks like: Rows of ghost shields in purple and white curve into a crescent, bow, then snap shut like jaws with a clash of bronze; the cavalry is a white gust of galloping horse shapes.
- **F: Hannibal at the Gates** (transform, tier 5, 90 s, 60 studs). *'Hannibal ad portas': in 211 BC he marched to the walls of Rome, and Roman parents frightened their children with his name for centuries.*
  - Tap: He rears and trumpets for 1.5 s, then becomes a 30-stud armoured war elephant with a fortress tower for 18 s: bonus health 60% of max, immune to knockback. M1 becomes 18-stud tusk sweeps, Z a 30-stud trunk toss, X a 60-stud stampede, and the tower's archers arc volleys onto his targets from behind, a second side. Player cap: 50% of a same-level player's max health per cast.
  - CC: stampede launch 10 studs; trunk toss 30 studs. Counter: A grab interrupts the 1.5 s rear-up. Once transformed he turns slowly: circle his flank where the tusks can't reach, stay off the stampede line, and break line of sight to the tower so the archers can't close the pocket.
  - Looks like: A colossal war elephant in glacier-white and purple barding with a gold-trimmed fortress tower and torches burning on its tusks; each step cracks rings in the ice and its trumpet shakes the screen.

**Awakening: The Oath at the Altar.** His purple cloak becomes a storm of snow and torch sparks, and a scar of white light marks the eye he lost in the Arno marshes. Encirclement needs only 90 degrees between sides, and Pocketed targets take 15% more from everything. Surus stays out 10 s, Torches on the Horns sends eight oxen, and Cannae closes twice, the second crescent turned 90 degrees. *(Story: At nine, Livy says, his father Hamilcar had him lay a hand on the altar and swear never to be a friend of Rome, an oath he kept all his life.)*

**Combo:** Z Surus behind them > M1 x3 from the front (Encircled, Pocketed) > X Torches on the Horns (launch) > C Find a Way or Make One through their cover > V Cannae.

## Spartacus (Historical, Valor)

*Spartacus, a Thracian sold to the gladiator school of Lentulus Batiatus at Capua, broke out in 73 BC with about seventy men armed with kitchen choppers and spits, then climbed down the cliffs of Vesuvius on ropes of wild vine to rout the Romans besieging him. His army of the enslaved grew to tens of thousands, took a praetor's lictors and fasces, and broke through Crassus' wall across the toe of Italy on a snowy night. In the last battle he refused his horse and cut his way toward Crassus himself.*

Let them stun you, root you, grab you: every chain they put on you becomes the weapon that breaks them.

**Signature: Unbroken.** Every stun, root or grab on him becomes Defiance: 40 per second it lasts (at least 15 per instance), and Break Free costs him no stamina and gives 20. At 100 Defiance his next move is Unchained: +1 damage tier, it can't be interrupted, and his broken shackle chains lash out with it (a 14-stud chain hit on every target it strikes). Defiance fades after 10 s out of combat. *(Story: The breakout from the gladiator school at Capua, where men in chains turned the tools of their prison into weapons.)*

**Passive: Every Chain Is Mine.** Allies within 25 studs suffer stuns, roots and grabs 20% shorter, and each one they suffer gives him half the usual Defiance. *(Story: On the march through Campania his army broke open the slave prisons of the great estates and freed the chained field workers, who joined him by the thousand.)*

**M1:** Sica-and-shackle string: two curved sica cuts (8 studs), a 14-stud swing of the broken manacle chain and a parmula shield-check (0.4 s stagger); Unchained, the chain swing hits twice.

- **Z: Shackles of Capua** (aoe, tier 2, 6 s, 16 studs). *The chains of Batiatus' school at Capua, which some seventy gladiators broke in 73 BC.*
  - Tap: He wrenches his wrists apart and the shackle chain snaps outward in a 16-stud ring of iron links: 2 hits, the second knocking enemies back 10 studs (into walls for a wall-splat). Unchained, the links fly on to 30 studs as shrapnel.
  - Hold: Pull the chain taut between his fists for up to 1.5 s: stuns, roots and grabs that land on him in that time last half as long and give double Defiance.
  - CC: knockback 10 studs; wall-splat 0.5 s stun. Counter: It's a short ring: stay outside 16 studs. While the chain is taut (it glows orange), don't feed him control: use damage instead, or wait 1.5 s.
  - Looks like: Rusted iron links burst outward in a ring of sunrise-orange sparks with a heavy clank and snap.
- **X: Kitchen Knives and Spits** (projectile, tier 3, 9 s, 40 studs). *Plutarch says the escaping gladiators armed themselves with choppers and spits snatched from a kitchen.*
  - Tap: Hurl an iron roasting spit 40 studs: it skewers the first enemy and carries them up to 12 studs; driven into a wall they're pinned (1.0 s stun), otherwise knocked down. Unchained, he throws a fan of three spits.
  - Hold: Cleaver Rush. Dash 20 studs with two kitchen cleavers and chop the first enemy six times, the last chop launching 8 studs (his combo starter).
  - CC: carry 12 studs; wall-pin 1.0 s stun; knockdown; cleaver launch 8 studs. Counter: The spit flies straight after a 0.3 s windup: sidestep it, and stay away from walls. The cleaver rush is a dash: block or parry the first chop and the rest miss.
  - Looks like: An iron spit trailing orange sparks hits with a ringing clang; the cleavers flash in a blur of iron and kitchen-fire glow.
- **C: Vines of Vesuvius** (dash, tier 3, 12 s, 40 studs). *Trapped on Vesuvius by Glaber's army, the rebels twisted wild vines into ropes, climbed down the cliffs where no one stood guard and fell on the Roman camp from behind.*
  - Tap: Whip a vine rope 40 studs to any surface or ledge and swing to it; if an enemy is within 12 studs of where he lands, he drops behind them with a falling sica strike (tier 3).
  - Hold: Down the Cliff. From any height, rappel down a vine curtain to a point up to 40 studs below or ahead; the curtain hangs for 5 s and roots any enemy who walks into it (root 1 s).
  - CC: landing strike 0.5 s stagger; curtain root 1 s. Counter: The vine shows its anchor: stay away from the walls and ledges he can swing to, and turn to face where he lands. The curtain is visible: walk around it.
  - Looks like: Green vines with orange-glowing knots lash out and snap taut, scattering leaves and ash as he swings.
- **V: The Fasces of Varinius** (aoe, tier 4, 18 s, 45 studs). *In 72 BC he beat the praetor Publius Varinius and seized his lictors with their fasces, the bound rods and axe that stood for Rome's power, and even his horse.*
  - Tap: He seizes a giant ghost fasces (0.6 s windup) and smashes its axe down on a 22-stud area ahead (launch 10); then the binding snaps and its twelve rods fly outward to 45 studs in a starburst, each enemy taking up to 3 rods. Unchained, the rods are chains that drag each target 8 studs back toward him.
  - Hold: Break It Over the Knee. Snap the bundle and hurl the twelve rods at up to 4 enemies within 45 studs who stunned, rooted or grabbed him in the last 8 s (3 rods each, tier 5).
  - CC: launch 10 studs; each rod 0.2 s stagger. Counter: The 0.6 s raise shows the axe's 22-stud footprint: leave it, then sidestep the rods, which fly straight out. The hold only hunts people who controlled him: beat him with damage, not CC.
  - Looks like: A towering bundle of crimson-bound iron rods around a bronze axe; the binding bursts in orange sparks and the rods spin out like a sunburst.
- **F: The Charge at the Silarus** (dash, tier 5, 80 s, 70 studs). *Before the last battle in 71 BC he refused his horse (a winner would have plenty of Roman horses, a loser would need none) and fought his way toward Crassus, cutting down two centurions.*
  - Tap: Every shackle on the field tears up and bursts in a 60-stud circle (1.2 s telegraph: chains erupt from the ground), hitting all enemies inside; then he charges 70 studs at a marked enemy, carving through everyone in a 10-stud-wide path, and ends on the target with a two-handed chain-and-sica blow. Always Unchained; each 10 Defiance he holds adds 5% damage. Player cap: 50% of a same-level player's max health per cast.
  - CC: path knockdown; final blow 1.2 s stun. Counter: The 1.2 s of rising chains marks the circle: leave it. The charge is a straight line at the marked enemy, who should sidestep at the last moment while everyone else clears the path.
  - Looks like: Hundreds of rusted shackles rip out of the ground and explode into orange sparks; the charge is a streak of iron and sunrise light that leaves broken chains in its wake.

**Awakening: The Army of the Unchained.** His broken manacles fuse into molten-orange gauntlets and loose links orbit him like sparks off an anvil. Unchained needs only 70 Defiance and lasts for two moves. Shackles of Capua's ring reaches 24 studs, Vines of Vesuvius gets 2 charges, The Fasces of Varinius throws 18 rods, and The Charge at the Silarus can be steered once mid-charge. *(Story: From some seventy runaways to an army of tens of thousands that beat Roman army after Roman army for two years.)*

**Combo:** X hold Cleaver Rush (launch) > M1 x3 > Z Shackles of Capua (push into a wall) > C Vines of Vesuvius behind them > V The Fasces of Varinius (Unchained after their stun).

## Nzinga (Historical, Valor)

*In 1622 Nzinga came to Luanda to make peace for her brother, the king of Ndongo; the Portuguese governor sat in a chair and offered her only a mat on the floor, so one of her attendants knelt to make her a seat and she negotiated eye to eye. As queen of Ndongo and Matamba she then fought Portugal for some thirty years from the river islands of the Kwanza and the war camps of her Imbangala allies, leading troops herself into her sixties. In 1656 she won a peace on equal terms.*

Raise a throne anywhere, rule the ground around it, hook them on a cord of river water, and flow back to your seat when the fight turns.

**Signature: The Throne She Made.** Her Z raises a throne (one at a time, 18 s, health 30% of her max). Within 28 studs of it her moves are Decreed: each lists its Decreed bonus, bigger and commanding enemies to kneel or come. Once per throne she can Retreat to it from up to 90 studs. If the throne is broken she is Dethroned: no Decreed moves for 6 s. *(Story: Offered no chair by the governor of Luanda in 1622, she made her own seat and refused to sit lower than the man she was negotiating with.)*

**Passive: Never Below Him.** Knockdowns and launches on her become 0.3 s stumbles: she never ends up on the floor. Her hits on enemies who are knocked down, kneeling or seated deal 20% more. *(Story: Her refusal at Luanda to sit on the floor beneath the governor, the moment that defined her.)*

**M1:** Royal battle-axe string: three sweeping axe chops (9 studs), a hook that drags 3 studs and a flung throwing knife (24 studs, 0.3 s stagger); Decreed, the knife splits into three.

- **Z: The Seat at Luanda** (construct, tier 2, 7 s, 20 studs). *The seat she made in the governor's audience hall at Luanda when he left her only a floor mat.*
  - Tap: Raise her throne of teal river-stone and gold at a point within 20 studs: it bursts from the ground in a 12-stud eruption that launches enemies 8 studs, then stands for 18 s. Casting again moves it, and the old one crumbles.
  - Hold: Retreat. Once per throne, melt into river water and flow back to it from up to 90 studs (0.8 s, a visible teal trail), arriving seated with a 15% max-health shield; enemies within 12 studs of the throne are knocked back 12 studs (tier 3).
  - CC: launch 8 studs; Retreat knockback 12 studs. Counter: The throne has 30% of her max health and no armour: break it to Dethrone her and cancel the Retreat. The Retreat's trail is visible: be waiting at the throne.
  - Looks like: A high-backed throne of teal stone banded with gold rises in a spray of river water and red earth; the Retreat is a rushing teal stream along the ground.
- **X: Two Axes, One River** (projectile, tier 3, 9 s, 30 studs). *Into her sixties Nzinga led her own raids, battle-axe in hand, striking Portuguese posts and slipping back up the Kwanza before a column could catch her.*
  - Tap: Fling both battle-axes in two arcs out to 30 studs, joined by a cord of river water; the first enemy an axe or the cord touches is hooked, and as the axes whip back to her hands the target is yanked 10 studs toward her and popped up 8 studs (her combo starter). Decreed: the cord yanks them toward the throne instead, up to 16 studs.
  - Hold: Raid and Withdraw. One quick axe cut on the nearest enemy within 8 studs (tier 3), then she springs 20 studs back toward her throne (or straight back), the water cord still tied to them; within 1.5 s, recast to snap it taut, yanking them 12 studs after her and launching 8 studs.
  - CC: yank 10 studs and launch 8 studs (Decreed yank 16 studs); Withdraw snap yank 12 studs, launch 8 studs. Counter: The arcs show for 0.3 s: step outside them or block (a blocking target isn't hooked). After the withdrawal the cord glows for 1.5 s: break line of sight or hit her to cut it before she snaps it.
  - Looks like: Two gold-edged battle-axes spin out on a glittering rope of teal river water that snaps back with a splash; the withdrawal leaves a spray of droplets hanging in the air for a beat.
- **C: A Mat for the Governor** (projectile, tier 3, 12 s, 35 studs). *The governor's insult turned around: at Luanda she was offered only a mat on the floor; now her enemies get the mat.*
  - Tap: Fling a gold-embroidered floor mat 35 studs; it unrolls under the first enemy and pulls them down to sit: 1.0 s stun, then they can't jump for 3 s. Decreed: a mat lands under every enemy within 18 studs of the first.
  - Hold: Lay the mat as a trap at her feet for 8 s; the first enemy to step on it is seated for the same 1.0 s stun.
  - CC: 1.0 s stun (seated); no jumping for 3 s. Counter: A slow, spinning projectile: sidestep it, or block (it can't seat a blocking target). The trap mat is visible: walk around it.
  - Looks like: A long woven mat of gold and teal unrolls through the air with a whip-crack and slaps flat under the target, who drops cross-legged in a puff of gold dust.
- **V: Kindonga Islands** (zone, tier 4, 18 s, 35 studs). *In 1626 she withdrew to the Kindonga islands of the Kwanza and turned them into a refuge her raids struck out from.*
  - Tap: A 34-stud circle within 35 studs floods with river water and five stone islands rise (1 s, water spreading). For 5 s each tap of V leaps her to another island (up to 4), each landing a 10-stud splash that hits and pulls enemies 6 studs toward it; enemies in the water are slowed 30%. Decreed: the islands become thrones and every splash makes enemies kneel (0.6 s stun).
  - Hold: Flood the ground around her throne instead (at any distance), so every island stands on Decreed ground.
  - CC: pull 6 studs per splash; 30% slow in the water; Decreed kneel 0.6 s stun. Counter: The flood spreads for 1 s: step out of the 34 studs. The islands show where she can land, so keep away from them, and break the throne first so the kneel never comes.
  - Looks like: Teal river water spreads in a fast ring and stone islands with gold-veined tops shoulder up out of it; each landing throws up a crown-shaped splash.
- **F: Queen of Ndongo and Matamba** (aoe, tier 5, 85 s, 70 studs). *The two kingdoms she ruled and fought for over thirty years, until in 1656 Portugal signed a peace that treated her as an equal sovereign.*
  - Tap: Royal tiers of teal stone ripple into a 70-stud court around her throne or herself (1.3 s telegraph) and she rises onto a 20-stud dais. Every enemy in it is pulled 15 studs toward the dais and made to kneel (1.2 s stun), then seven gold decree axes fall on each. For 8 s her moves are Decreed anywhere in the court. Player cap: 50% of a same-level player's max health per cast.
  - CC: pull 15 studs; kneel 1.2 s stun. Counter: The terraces spread for 1.3 s: leave the 70 studs, or put a wall between you and the dais (the summons needs line of sight). Break her throne beforehand and the court can only centre on her.
  - Looks like: Stepped teal-and-gold stone terraces ripple out like a royal court to a war-drum roll and a herald's horn, and seven huge gold axes of light fall one after another.

**Awakening: Ngola of Two Kingdoms.** She wears a crown of gold beads and a teal leopard-skin cape, and a small river-stone dais rises under her feet whenever she stands still. She can keep two thrones at once, is Decreed near either, and can Retreat once per throne. Two Axes, One River gets 2 charges, A Mat for the Governor seats for 1.2 s, and Queen of Ndongo and Matamba opens a second court around her second throne. *(Story: Ngola, the ruler's title of Ndongo that gave Angola its name; she held it over Ndongo and Matamba until her death at about eighty.)*

**Combo:** Z The Seat at Luanda (launch) > X Two Axes, One River, Decreed (yanked to the throne, launch) > M1 x3 > C A Mat for the Governor (seated) > V Kindonga Islands > hold Z to Retreat when the fight turns.

## Alexander (Historical, Valor)

*At Gordium the boy-king was shown a knot no one could untie, and he cut it with one stroke. He tamed Bucephalus by turning him away from his own shadow, broke the Persian line at Gaugamela by riding into the gap he had made, and founded cities from Egypt to the Indus, marking out Alexandria in barley meal when the chalk ran out. Told there were infinite worlds, he wept because he had not yet conquered one; dying at Babylon at thirty-two, he left his empire 'to the strongest'.*

Every new face you hit makes you bigger, and when no one new is left you weep once and swing a move the size of the world.

**Signature: No More Worlds to Conquer.** The first time each enemy (player, elite or monster) is hit by one of his moves this fight, it is Conquered and he gains 1 Conquest (max 8): +5% damage, +3% size and +5% move range each. When he holds 3+ Conquest and no un-Conquered enemy is within 60 studs, he weeps for 0.8 s (kneels, a gold tear falls, he takes 25% less damage but can't act). His next move within 6 s is World-Sized: double range and area, +1 damage tier (never above the slot's max), and the Conquered list clears so everyone is new again. Conquest fades 1 stack per 4 s after 8 s out of combat. *(Story: Plutarch: hearing the philosopher Anaxarchus speak of infinite worlds, Alexander wept, because he had not yet conquered even one.)*

**Passive: The Mallian Wall.** When he lands from a dash or charge with 3+ enemies within 15 studs, he gains a shield of 12% max health for 4 s (once per 15 s). Below 30% health, each new Conquest also heals him 5% max health. *(Story: At the Mallian town he leapt down alone inside the walls and held off the defenders with his back to a tree until his men broke through, an arrow in his chest.)*

**M1:** Xiphos and sarissa: three crimson sword cuts, then a 14-stud sarissa thrust that shoves 6 studs and counts as a move hit for Conquest (4-hit).

- **Z: Gordian Cut** (aoe, tier 2, 6 s, 50 studs). *Gordium, 333 BC: rather than untie the knot of the ox-cart, he drew his sword and cut it.*
  - Tap: A rising bronze cleave through a 120-degree, 22-stud arc that cuts every root, net, tether, chain and built shield in it, on allies and enemies. Enemies whose shield it breaks take +50% damage from the cut, and each freed ally or broken shield also grants 1 Conquest. Combo starter.
  - Hold: (0.8 s, blade coils with gold cord) A vertical chop that splits a 50-stud line, cutting through walls and up to 2 constructs and throwing enemies on either side 10 studs apart (tier 3).
  - CC: 0.4 s stagger; hold knockback 10 studs to the sides. Counter: The arc is short and frontal: back out of 22 studs or get behind him. The hold's 0.8 s coil telegraphs the line; step off it.
  - Looks like: A diagonal bronze arc trailed by severed gold cords that hang in the air and fade; the hold splits the ground in a crimson seam with a rope-snap crack.
- **X: Ox-Head's Charge** (dash, tier 3, 10 s, 45 studs). *Bucephalus ('ox-head') threw every rider until young Alexander turned him to face the sun so he could no longer see his shadow.*
  - Tap: Bucephalus bursts out of a sun-flash and charges 45 studs. While charging he can't be slowed, rooted or knocked off, and enemies in the path are flung 10 studs aside (each is Conquered). Tap X again to rear and stomp: a 12-stud ring that launches 10 studs. Mobility and combo starter.
  - Hold: Ride freely for up to 4 s at 40 studs/s, steering and leaping low cover; M1 becomes 16-stud mounted sarissa thrusts.
  - CC: knockback 10 studs; rear-up launch 10 studs. Counter: He can't turn sharply and still takes damage: sidestep the lane and hit him as he rears. Jumping over the charge dodges it.
  - Looks like: A black warhorse with a crimson mane and bronze barding; his shadow is cast forward as a fleeing smear of ink that never catches him. Hooves leave glowing amber prints.
- **C: Barley-Meal City** (zone, tier 3, 13 s, 40 studs). *Laying out Alexandria's street grid in Egypt, his builders ran out of chalk and marked it in barley meal; flocks of birds ate it, and the seers said the city would feed the world.*
  - Tap: Lay out a grid-plan city in barley meal around yourself: a square 32 studs wide (+3 per Conquest, max 56). After 0.8 s white birds pour down and devour the street lines, striking every enemy inside 6 times over 2 s and slowing them 30%. Allies inside heal 2% max health per second for 5 s.
  - Hold: Spend all Conquest to cast the barley up to 40 studs away and found the city there; each stack spent adds a bird wave (5+ spent makes it tier 4).
  - CC: 30% slow for 2 s. Counter: The barley grid shows the exact zone for 0.8 s: step out before the birds land. Allies' heals stop if you knock him out of it.
  - Looks like: Pale gold grain draws a square street grid with a tiny agora at the center, then a whirling column of white birds dives in with a roar of wings and spills grain-gold light.
- **V: The Gap at Gaugamela** (dash, tier 5, 18 s, 70 studs). *At Gaugamela Alexander drew the Persian line apart, then led his Companion cavalry in a wedge straight through the gap at Darius, who fled.*
  - Tap: A 0.6 s gold line locks onto the highest-level enemy in a 30-degree cone within 70 studs (the King). A 16-stud-wide wedge of spectral Companion cavalry charges down it with Alexander at the point: everyone else in the path is flung 15 studs aside, and the King takes the full hit and a knockdown (+20% if already Conquered).
  - Hold: (up to 1.5 s) Open the Ranks, as the phalanx did for Darius's scythed chariots. The first charge, dash or projectile aimed at him passes harmlessly through the gap, and the attacker is caught on the sarissas for a 0.8 s stun.
  - CC: knockdown 0.6 s on the King, others knocked back 15 studs; hold 0.8 s stun. Counter: The 0.6 s gold line shows who is the King: stand behind a teammate or cover, or sidestep as the wedge arrives. Don't throw a move into the hold; wait it out.
  - Looks like: A blazing gold lane opens through the crowd, then a crimson-and-bronze wedge of ghost riders thunders down it, banners snapping; the hold splits a wall of pikes like a gate.
- **F: To the Strongest** (summon, tier 5, 75 s, 70 studs). *On his deathbed at Babylon he was asked who should inherit his empire and answered 'to the strongest'; his generals spent forty years fighting over it.*
  - Tap: Raise the sarissa as the Vergina sun blazes (1.2 s windup). Gold trails race from the horizon to every enemy within 70 studs; 1 s later a spectral general gallops down each (one per enemy, +1 per 3 Conquest) for a knockdown strike. Then Alexander leaps from Bucephalus onto the enemy with the most health in a 20-stud sun-burst. Everyone hit is Conquered. Max 55% of a same-level player's health per cast.
  - CC: knockdown 0.6 s per rider (max 2 per target); final burst 1.2 s stun. Counter: Each trail shows its rider's path for 1 s: break line with cover or sidestep across it. The final leap targets the healthiest enemy: tanks can bait it. Interrupting the windup with a knockdown cancels it.
  - Looks like: The sky flares with a 16-ray bronze sun; glittering trails streak across the ground like a map of roads, crimson-cloaked riders burst along them, and the final leap lands in a ring of gold fire.

**Awakening: Lord of Asia.** Alexander wears the lion-scalp helm and a cloak of Persian purple, and his shadow is a whole army. Conquest caps at 12 and the weep takes only 0.4 s. Gordian Cut gains a second charge. Ox-Head's Charge carries one ally behind him. The Gap at Gaugamela picks two Kings. To the Strongest calls its riders from 100 studs away. *(Story: After Gaugamela the army hailed him Lord of Asia, and he rode into Babylon in a chariot under rose petals.)*

**Combo:** X charge through the crowd (Conquests) > X rear-up launch > Z Gordian Cut > M1 x3 > V the gap at Gaugamela on the King; weep > World-Sized C.

## Cleopatra (Historical, Form)

*Cleopatra reached Caesar rolled inside a bedroll carried past her brother's guards, and sailed to meet Antony at Tarsus on a gilded barge with purple sails and silver oars while the whole city ran to the river to watch. She bet Antony she could spend ten million sesterces on a single dinner, then dissolved a pearl earring in vinegar and drank it. She spoke nine languages, ruled as the last Pharaoh, and at the end chose the asp hidden in a basket of figs.*

Charm a room until your enemies are hitting each other for you, then rise as the golden cobra of your own crown.

**Signature: Devotion.** Each hit from her moves gives the target 1 Devotion (her M1 finisher also gives 1). At 3 Devotion the enemy is Enthralled for 6 s and wears a gold lotus: their next attack on her (M1 or move) is redirected into the nearest other enemy within 25 studs as if they had aimed it there; in a duel it simply misses and leaves them open for 0.4 s. Devotion decays 1 per 5 s without her hitting them. *(Story: Ancient writers said it was her conversation and charm, more than her beauty, that bent Caesar and Antony to her side and turned rivals against each other.)*

**Passive: Nine Tongues.** The first time each enemy is Enthralled, she has learned their language: for the rest of the fight their Devotion never drops below 1. Form bonus: +10% max health while the constellation is held. *(Story: Plutarch says she spoke to Ethiopians, Hebrews, Arabs, Syrians, Medes and Parthians without interpreters, and was the first of her dynasty to learn Egyptian.)*

**M1:** Crook and flail: two crook hooks that tug the target 2 studs closer, a backhand, then a 12-stud flail snap that adds 1 Devotion (4-hit).

- **Z: Rolled in the Bedroll** (dash, tier 2, 7 s, 30 studs). *To slip past her brother's army, she had Apollodorus carry her into Caesar's palace rolled up in a bedroll, and unrolled at his feet.*
  - Tap: Roll up in a lapis carpet and tumble 25 studs (projectiles glance off the roll), then unroll in a flourish: every enemy within 10 studs is dazzled, gaining 2 Devotion and a 0.3 s stagger. Mobility.
  - Hold: Fling the carpet 30 studs instead. The first enemy hit is rolled up inside it (root 1 s, can't act), then the carpet unrolls at her feet, delivering them with 1 Devotion. Combo starter.
  - CC: 0.3 s stagger; hold root 1 s and a 20-stud pull. Counter: The unroll only reaches 10 studs: back off as the roll slows. The flung carpet is slow and flat: jump over it or block.
  - Looks like: A patterned lapis-and-gold carpet rolls with a soft thump and unrolls in a burst of gold dust and lotus petals; rolled-up targets wriggle inside it.
- **X: Basket of Figs** (projectile, tier 3, 9 s, 35 studs). *The asp that ended her life was smuggled into her tomb in a basket of figs.*
  - Tap: Toss a basket of figs in an arc up to 35 studs. It bursts on landing and an emerald asp springs at the nearest enemy within 10 studs, biting 3 times over 1.5 s; each bite adds 1 Devotion and venom (2% max health per second for 3 s). If all 3 bites land, the target is Enthralled.
  - Hold: Set the basket down as a hidden trap for 12 s. The first enemy within 6 studs is struck by 3 asps at once (instant 3 Devotion, Enthralled).
  - CC: none (builds Devotion to Enthrall). Counter: The basket arcs slowly and the asp only chases within 10 studs: move away from the landing spot. Fire or a cleanse knocks the asp off. A planted basket shows a faint fig-scent shimmer.
  - Looks like: A wicker basket of purple figs tumbles open; an asp of emerald glass with lapis eyes coils out, and each bite pops a ring of green light.
- **C: Pearl in Vinegar** (buff, tier 3, 13 s, 30 studs). *Betting Antony she could spend ten million sesterces on one banquet, she dropped a pearl earring into a cup of vinegar, let it dissolve, and drank it.*
  - Tap: Drop the pearl into a cup and drink (0.5 s). The wager is on: if she Enthralls any enemy within 6 s she wins, healing 15% max health and resetting X and V cooldowns. If she loses, she takes 15% more damage for 4 s.
  - Hold: Throw the cup at an Enthralled enemy within 30 studs. She spends their Enthrall to make them drink: 1.0 s stun as they walk toward her, then a burst of dissolving pearl light (tier 4); they return to 1 Devotion.
  - CC: hold 1.0 s stun (forced walk toward her). Counter: Deny the wager: stay at range or cleanse Devotion for 6 s and she takes extra damage. The hold needs an Enthralled target, so cleanse or kill the lotus before she throws.
  - Looks like: A white pearl fizzes into a gold cup with a bright hiss; winning plays a harp glissando and a shower of pearl light. The thrown cup splashes iridescent vinegar.
- **V: Purple Sails at Tarsus** (summon, tier 4, 18 s, 60 studs). *She arrived at Tarsus on a gilded barge with purple sails and silver oars rowed to flutes, and the whole crowd left Antony alone in the marketplace to watch her.*
  - Tap: A gilded barge sails 60 studs down a 12-stud lane from behind her. Everyone within 20 studs of its path is drawn 8 studs toward its rail to watch and gains 2 Devotion; the prow then rams everyone in the lane. Enthralled enemies rammed are knocked into each other.
  - Hold: Ride the barge yourself, steering it for 4 s at 35 studs/s with up to 2 allies aboard; perfume clouds off its stern give 1 Devotion per second to enemies they touch. Mobility.
  - CC: pull 8 studs toward the barge; prow knockback 12 studs. Counter: The lane glows lapis 0.6 s before the barge arrives: walk away from the rail (the pull is short) and out of the lane. It can't turn while ramming.
  - Looks like: A golden barge with purple sails, silver oars and incense smoke glides on a ripple of light, even over sand; flutes play as it passes.
- **F: Queen of Kings** (transform, tier 5, 80 s, 45 studs). *At the Donations of Alexandria, Antony proclaimed her Queen of Kings, crowned with the rearing cobra of the Pharaohs.*
  - Tap: Rise in a column of gold sand (1.0 s windup), giving every enemy within 40 studs 2 Devotion, and become a 30-stud golden cobra-queen for 18 s: +40% max health, 25-stud fang-strike M1s (+1 Devotion each), and Enthralled enemies' redirected attacks deal +50%. Recast to end with the Asp's Kiss: a 45-stud strike line that Enthralls everyone it hits. Max 55% of a same-level player's health per cast.
  - CC: Asp's Kiss: 1.2 s stun. Counter: The rising column is a clear 1 s windup: leave 40 studs. In form she is huge and slow to turn: flank her, and cleanse Devotion before the Asp's Kiss. The Kiss line is telegraphed by her hood flaring.
  - Looks like: A hooded shadow unfurls over the ground, then a lapis-and-gold cobra wearing the double crown rises with Cleopatra's face in the hood; Enthralled foes trail gold lotus ribbons to her.

**Awakening: Descended of So Many Kings.** Cleopatra wears the vulture crown of the Two Lands, and handmaids of gold light (Iras and Charmian) walk at her shoulders. Enthrall now needs only 2 Devotion in fights with 3+ enemies, and a redirected attack also gives its victim 1 Devotion. Rolled in the Bedroll unrolls in a 16-stud ring. Pearl in Vinegar's win also resets C. Queen of Kings lasts 24 s. *(Story: Her handmaid Charmian, dying beside her, called her death 'fitting for a princess descended of so many royal kings'.)*

**Combo:** X basket (3 bites, Enthralled) > Z hold carpet a second foe > M1 x4 (flail snap) > V barge rams them together > C hold cup on the Enthralled one.

## Rasputin (Historical, Element)

*In December 1916 Prince Yusupov fed the Siberian mystic cakes and Madeira laced with cyanide in a palace cellar; nothing happened. Shot in the chest, he opened his eyes, seized the prince by the shoulder and tore off an epaulette, then staggered into the snowy courtyard where he was shot again. Bound and thrown through the ice of the Malaya Nevka from the Petrovsky Bridge, he was found with one arm raised, as if he had freed it under the water to make the sign of the cross.*

Be the man they could not kill: every way they try to finish you only leaves you angrier, colder and holding a grudge.

**Signature: The Three Deaths.** Three deaths each save him once per life: Poisoned (a fatal damage-over-time tick), Shot (a fatal projectile) and Drowned (a fatal melee hit). The save leaves him at 15% health, sealed in black river ice for 0.6 s (invulnerable), and only one save can trigger per 60 s. Each save puts a Grudge on the killer (max 3 per enemy): +15% damage from Rasputin per Grudge, and he sees them through walls. Moves spend Grudges for stronger versions. *(Story: Poisoned with cyanide cakes, shot twice by Yusupov and Purishkevich, and drowned under the river ice: the story says he survived each attempt until the last.)*

**Passive: The Little One Will Not Die.** Element: M1s from players without Iron Will pass through him as splashing river water (6 stamina each). Once per 40 s, when an ally within 40 studs drops below 25% health, his telegram reaches them: they heal 15% max health over 3 s and their damage-over-time effects end. *(Story: In 1912, with the Tsarevich bleeding at Spala, Rasputin telegraphed the Tsarina from Siberia: 'God has seen your tears. The little one will not die.' The boy recovered.)*

**M1:** Frost palm and staff: two icy palm strikes that leave glowing violet handprints, a staff sweep, then a shove of river water that chills 15% for 1.5 s (4-hit).

- **Z: Cakes and Madeira** (projectile, tier 2, 6 s, 35 studs). *In the Moika Palace cellar Yusupov served him pink cakes and Madeira wine laced with enough cyanide to kill several men.*
  - Tap: Flick three poisoned rose cakes in a fan, 35 studs. Each hit applies Cyanide (2% max health per second for 4 s, stacks to 3). Against a Grudge target the cakes curve toward them. Combo starter.
  - Hold: (0.6 s) Drink the poisoned Madeira, healing 6% max health, then spit a 20-stud violet cone that applies all 3 Cyanide stacks at once (tier 3).
  - CC: none (damage over time). Counter: The cakes are slow and spread wide: sidestep between them or block. A cleanse or any heal-over-time burns Cyanide off faster. Interrupt the 0.6 s drink.
  - Looks like: Three frosted pink petit-fours spin through the air trailing violet sugar; the Madeira spray is a glittering violet mist that bubbles on armor.
- **X: The Torn Epaulette** (grab, tier 3, 10 s, 20 studs). *Yusupov returned to check the body; Rasputin's eyes opened, he leapt up and grabbed the prince by the shoulder, tearing off an epaulette.*
  - Tap: Lurch 20 studs at the nearest enemy and seize them by the shoulder: 0.8 s stun, and he rips away one of their active buffs. On a Grudge target he spends 1 Grudge for a 1.2 s stun and +1 tier. Grab: beats block. Combo starter.
  - Hold: (up to 1.5 s) Play dead in the snow, name tag dimmed. The first enemy who hits him or steps within 10 studs makes him rise and seize them (1.2 s stun) and gains a Grudge.
  - CC: 0.8 s stun (1.2 s stun on a Grudge target or from the hold). Counter: Like any grab, an attack beats it: hit him during the 0.3 s lurch. Never walk up to his 'corpse': hit it from range or wait 1.5 s.
  - Looks like: His candle-gold eyes snap open with a hiss of frost; a violet hand of ice clamps the target's shoulder and a gold epaulette tears away in sparks.
- **C: Hole in the Ice** (dash, tier 3, 12 s, 60 studs). *From the Petrovsky Bridge the killers pushed his bound body through a hole in the ice of the Malaya Nevka.*
  - Tap: Punch a hole in the ground that fills with black river water, dive in, swim 40 studs under a skin of ice (untargetable; a crack line shows the path) and burst out of a second hole in a geyser that launches everyone within 8 studs 10 studs up. Both holes stay 5 s; enemies who step in one are dunked (root 1 s). Mobility.
  - Hold: Surface under a Grudge target within 60 studs and drag them through the ice: root 1.2 s while they drown (3 hits), spending 1 Grudge. With no Grudge, hold swims 60 studs.
  - CC: launch 10 studs; root 1 s in a hole; hold root 1.2 s. Counter: The crack line shows exactly where he will surface: stand off its end. Don't step in the holes. A Grudge target can see the ice glowing under their feet for 0.5 s; dash away.
  - Looks like: He drops into an inky hole with a splash; frost cracks race across the ground in teal and violet and the exit erupts as a pillar of black water and ice shards.
- **V: Letter to the Tsar** (aoe, tier 5, 18 s, 90 studs). *Rasputin wrote that if he were killed by the Tsar's relatives, none of the imperial family would live more than two years. Within two years they were all dead.*
  - Tap: 0.8 s windup, then violet handwriting coils around every enemy within 30 studs, and every Grudge target within 90 studs: they are Prophesied for 5 s. When it ends, each takes 60% of all the damage they dealt to Rasputin during those 5 s as river-ice damage (at least tier 4, at most tier 5; Grudge targets take +1 tier, still capped at 5).
  - Hold: Read the letter aloud instead: the prophecy lands at once as a 20-stud ring of ice script (tier 4) that knocks everyone back 15 studs.
  - CC: hold knockback 15 studs. Counter: Stop hitting him while you are Prophesied: the bigger your damage, the bigger the payback. A cleanse removes the writing. Leaving 30 studs during the windup dodges it.
  - Looks like: Glowing violet Cyrillic script spirals off a frosted letter and wraps the Prophesied, ticking down; at zero it freezes into teal icicles that burst like glass.
- **F: The Raised Hand** (zone, tier 5, 80 s, 70 studs). *When his body was pulled from the river, one arm was raised and frozen, as if he had freed it under the ice to make the sign of the cross.*
  - Tap: Stamp the staff (1.2 s windup): the ground within 45 studs becomes the frozen Malaya Nevka. For 4 s enemies are under the ice (slowed 40%, no jumping or dashing) while he swims beneath, striking each 3 times. Then his frozen hand rises and makes the sign of the cross: two crossing 70-stud lines of ice spears that always hit Grudge targets, each refreshing one used Death. Max 55% of a same-level player's health.
  - CC: 4 s 40% slow; cross launch 12 studs and 1.0 s stun. Counter: The windup cracks show the circle: leave it or jump off it before the ice closes. The cross lines glow 0.6 s before they burst: stand between the arms. Area attacks on the ice hit him while he swims.
  - Looks like: Teal cracks race outward in a 45-stud circle and the ground turns to black glass ice with Rasputin's shadow gliding underneath; a huge frozen hand bursts up and draws a blazing violet cross.

**Awakening: The Fourth Death.** Rasputin's robe drips meltwater that never stops, his beard is rimed with frost, and a fourth black candle burns over his head. He gains a fourth Death that saves him from any fatal hit once per life, and saves need only 40 s between them. Cakes and Madeira throws five cakes. The Torn Epaulette steals two buffs. Hole in the Ice can redirect once mid-swim. The Raised Hand grows to 55 studs. *(Story: Two years before the cellar, a woman stabbed him in his home village of Pokrovskoye; he was given up for dead and walked out of the hospital weeks later.)*

**Combo:** Z cakes > M1 x3 > X torn epaulette (stun) > M1 x2 > C hole in the ice behind them (launch) > V letter to the Tsar while they panic-swing.

## Houdini (Historical, Element)

*Harry Houdini's first great act was Metamorphosis: handcuffed in a sack inside a locked trunk, he swapped places with his wife Bess in three seconds behind a curtain. He picked the Daily Mirror's 'unpickable' handcuffs before a London crowd, walked through a brick wall on stage, escaped a nailed crate thrown into New York's East River, and hung upside down in a straitjacket from skyscrapers. He made Bess promise a code word for after his death: 'Rosabelle, believe.'*

Nothing can hold you, and anything aimed at you hits whoever you just traded places with.

**Signature: Metamorphosis, the Trunk Swap.** His tagging moves lock a padlock on a target, making it a Trunk (enemy, ally, object or construct; max 2, each lasts 12 s). Swapping with a Trunk is instant (0.1 s curtain flash) and uses up its tag. Whatever was flying at him or swinging at him when he swaps (projectiles, beams, melee swings, grabs) hits whatever now stands in his place. Swapping with an enemy cuffs them for 0.5 s (can't attack). *(Story: Metamorphosis, 1894: Houdini was locked in a trunk while Bess stood on top; the curtain fell, and three seconds later Houdini stood on the trunk and Bess was inside it, bound.)*

**Passive: Medium Exposed.** Element: M1s from players without Iron Will pass through him as a puff of lilac smoke (6 stamina each). He sees illusions, clones and invisible enemies within 40 studs outlined in lilac; hitting a clone or illusion pops it instantly and tags its caster as a Trunk. *(Story: In his later years Houdini toured exposing fake spirit mediums, reproducing their 'miracles' on stage as plain tricks.)*

**M1:** Chain patter: two 10-stud handcuff-chain lashes, a padlock jab, then a smoke palm that shoves 6 studs (4-hit).

- **Z: Bess on the Trunk** (swap, tier 2, 6 s, 40 studs). *In Metamorphosis Bess stood on the locked trunk and clapped three times; at the third clap Houdini stood where she had been.*
  - Tap: Throw a chained padlock 40 studs; the first thing it hits (enemy, ally, object or wall point) takes a small hit and becomes a Trunk. Recast within 12 s to swap places with your newest Trunk. Mobility and combo starter.
  - Hold: (0.9 s, three claps) Swap your two Trunks with each other instead: two enemies trade places, or an enemy trades places with the wall padlock, taking anything that was aimed at the other spot.
  - CC: swapped enemies cuffed 0.5 s (can't attack). Counter: A padlock glows on every Trunk: break it by hitting the object, or step away from your teammate's spot. Don't fire your big projectile while he has a fresh Trunk; bait the swap first.
  - Looks like: A brass padlock on a gold chain clicks shut with a stage drumroll; the swap is a red velvet curtain flicker and a puff of lilac smoke at both spots.
- **X: The Mirror Cuffs** (projectile, tier 3, 10 s, 40 studs). *In 1904 the Daily Mirror challenged him with handcuffs a Birmingham locksmith had spent five years making unpickable; he escaped them in over an hour before 4,000 people.*
  - Tap: Throw the Mirror cuffs 40 studs. The first enemy hit is cuffed for 1.5 s (they can move but can't M1 or use moves) and becomes a Trunk. Recast to yank them 10 studs toward you. Combo starter.
  - Hold: Cuff two enemies within 20 studs of each other together for 3 s: they can't move more than 10 studs apart, 30% of damage to one is shared with the other, and both become Trunks.
  - CC: 1.5 s disarm; optional 10-stud pull; hold tether 3 s. Counter: The cuffs fly in a slow, visible arc: sidestep or block. Cuffed players can still dash and run: break line of sight before the yank. Chained pairs should move together.
  - Looks like: Heavy silver cuffs etched with a mirror crest spin in a gold arc and snap shut with a crisp click; chained foes are linked by a glowing lilac chain.
- **C: Walking Through a Brick Wall** (construct, tier 3, 12 s, 30 studs). *In 1914 bricklayers built a wall on stage at Hammerstein's in New York; screens hid each side, and Houdini appeared on the far side, the wall untouched.*
  - Tap: A brick wall 14 studs wide and 10 tall rises in front of you for 6 s (25% of your max health, blocks projectiles). It is a Trunk; you can walk through it, enemies can't. Recast to topple it forward over a 14-by-10-stud area for a knockdown.
  - Hold: Walk straight through up to 30 studs of walls, terrain and enemies (untargetable for 0.5 s at the start); every enemy you pass through becomes a Trunk. Mobility.
  - CC: knockdown 0.6 s on the topple. Counter: The wall is a Trunk: break it (or stay away from it) so he can't swap there. It creaks 0.4 s before toppling; step out of its fall zone.
  - Looks like: Red bricks stack themselves with mortar puffs and a bricklayer's trowel clink; walking through leaves a Houdini-shaped ripple of lilac smoke in the masonry.
- **V: Overboard Box** (trap, tier 5, 18 s, 40 studs). *In 1912 he was manacled, nailed into a weighted packing crate and lowered into the East River; he surfaced in 57 seconds.*
  - Tap: Mark a chalk square within 40 studs; 0.7 s later a weighted packing crate slams down and nails in anyone inside (1.2 s stun), then splits apart. Recast while it holds someone to swap with them: Houdini appears inside and bursts it in a 15-stud chain blast (full tier 5), while they appear where he stood, in whatever was coming at him.
  - Hold: A crane hook drops on the mark instead: the first enemy is buckled into a straitjacket and hoisted upside down 20 studs (1.0 s stun), then let fall.
  - CC: 1.2 s stun in the crate; hold 1.0 s stun and a 20-stud drop. Counter: The chalk square and spotlight show for 0.7 s: walk out. Teammates can break the crate early with a heavy hit. A landing roll halves the straitjacket drop.
  - Looks like: A white chalk square glows under a sweeping spotlight; a pine crate stencilled with shipping marks crashes down in a splash of river water, nails popping like firecrackers.
- **F: Rosabelle, Believe** (swap, tier 5, 75 s, 50 studs). *Houdini and Bess agreed a secret code, 'Rosabelle, believe', so that if any spirit could escape death and speak, he would; she held a seance every Halloween for ten years.*
  - Tap: A red curtain drops in a 50-stud ring (1.2 s windup) and every enemy inside is padlocked as a Trunk (no cap). Houdini hangs upside down in a water torture cell at center stage (invulnerable 1.5 s), then escapes, swapping through every Trunk in turn (0.3 s each) to strike each foe from behind, and ends back in the cell as it bursts in a 20-stud wave. Max 55% of a same-level player's health.
  - CC: 1.0 s stun on each chain strike; final wave knockback 15 studs. Counter: The curtain ring shows during the 1.2 s windup: leave 50 studs and you are never tagged. Each spotlight lands 0.3 s before he arrives: sidestep or block the strike from behind.
  - Looks like: A towering red curtain falls with a theater gong; gold spotlights snap onto each padlocked foe, and Houdini blinks between them in lilac smoke while the cell glows blue at center stage.

**Awakening: The Handcuff King.** Houdini's suit turns spotlight gold, chains orbit him like a halo and every footstep leaves a ticking padlock print. He can hold 3 Trunks, and each swap leaves a decoy of him that takes the next hit. Bess on the Trunk gains a second charge. The Mirror Cuffs chain up to three foes. Overboard Box can nail in two targets. Rosabelle, Believe grows to 65 studs. *(Story: Early in his career he was billed as the Handcuff King, challenging every police station in Europe to hold him.)*

**Combo:** X cuffs (Trunk) > X yank > M1 x3 > Z padlock a wall behind you > V crate > recast V swap in and burst > Z recast swap to the wall.

## Leonardo (Historical, Form)

*Leonardo da Vinci filled some seven thousand surviving notebook pages, written backward in mirror script, with machines no one could build for centuries: a flying ornithopter, a pyramid parachute, a giant crossbow, a turtle-shelled armored car and an organ gun of thirty-three barrels. For the King of France he built a mechanical lion that walked forward a few steps, then opened its chest to show it was full of lilies.*

Sketch a machine in glowing ink, step back onto the drawing, and watch the real thing rise out of the page and start fighting for you.

**Signature: From Sketch to Machine.** The first cast of a move does its light Sketch version and leaves a glowing blueprint on the ground for 20 s. Casting the same move again within 12 studs of its blueprint Builds the real invention, a persistent machine with its own health. Holding a move casts its Mirror Writing version: the invention built backward, doing something reversed (see each hold); a Mirror build needs no blueprint but lasts half as long. *(Story: Leonardo designed his machines on paper first, page after page of drawings, most of them in mirror writing, centuries before anyone could build them.)*

**Passive: Seven Thousand Pages.** Everything he builds has +30% health, and he sees enemy traps, constructs and invisible players within 40 studs as sepia outlines through walls. Each machine he Builds takes 1.5 s off his other cooldowns. Form bonus: +10% max health while the constellation is held. *(Story: About seven thousand pages of his notebooks survive, crammed with machines, anatomy and studies of water and flight.)*

**M1:** Ink quill: three sweeping strokes of glowing sepia ink (10-stud reach), then a flick of the inkpot that splashes a sepia blot and knocks back 6 studs (4-hit).

- **Z: Thirty-Three Barrels** (construct, tier 2, 7 s, 50 studs). *Leonardo drew an organ gun of thirty-three small cannons in three ranks of eleven, so one rank could fire while the others cooled and reloaded.*
  - Tap: Sketch: a rank of 11 ink barrels fires once, 11 pellets in a 40-stud fan, and leaves the blueprint. Build: a wheeled 33-barrel organ gun (8 s) fires a rank of 11 at the nearest enemy within 45 studs every 1.2 s, rotating through its three ranks.
  - Hold: (Mirror Writing) The ranks fold together and all 33 barrels fire at once in a 50-stud fan, then the organ crumples into ink (tier 3).
  - CC: 0.2 s flinch per rank; hold knockback 8 studs. Counter: The organ fires on a visible 1.2 s rotation: step between ranks or break line of sight. It is fragile from behind; smash it.
  - Looks like: Brass barrels ink themselves into a triangle on a wooden frame; each rank fires a rolling puff of sepia smoke with a clockwork clatter.
- **X: Carro Armato** (construct, tier 3, 10 s, 20 studs). *In his letter to Ludovico Sforza, Leonardo promised 'covered chariots, safe and unattackable' that would break any body of men. He drew a turtle-shelled car ringed with cannon whose gears, as drawn, turn the wrong way.*
  - Tap: Sketch: a ring of 8 ink cannon puffs bursts around you (14 studs), popping enemies 6 studs up, and leaves the blueprint. Build: beside the blueprint, climb into the turtle-shell car for 6 s: 40% damage reduction, ram anyone you roll into, and its 8 cannons fire a ring outward every 1 s (20 studs). Combo starter.
  - Hold: (Mirror Writing) Built with the gears reversed, as in his drawing, it can't roll but spins in place for 3 s, firing every 0.5 s and flinging enemies within 8 studs outward.
  - CC: sketch launch 6 studs; ram knockback 10 studs; 0.2 s flinch per volley; spin knockback 10 studs. Counter: The cannons fire on a steady 1 s cycle: step in between volleys or stay beyond 20 studs. It is slow and can't climb, so get above it. It's a construct: focus it down, or wait out the 6 s.
  - Looks like: A conical shell of riveted brass and oak folds up out of blueprint lines around Leonardo; its cannons puff sepia smoke in a turning ring, and the reversed build whirls like a top.
- **C: Ornithopter** (dash, tier 3, 12 s, 60 studs). *Leonardo designed a man-powered ornithopter with bat-like flapping wings, and a linen pyramid parachute twelve arms wide.*
  - Tap: Sketch: snap on ink wings, leap 25 studs up and glide for 3 s. Build: next to its blueprint, assemble the full ornithopter and fly freely for 6 s at 40 studs/s with 3 climbs; M1 drops ink bombs (8-stud blasts). Mobility.
  - Hold: (Mirror Writing) Fold the wings into a pyramid parachute and drop straight down, taking no fall damage and knocking down everyone within 10 studs where you land.
  - CC: parachute landing knockdown 0.6 s. Counter: Flight is slow to turn: shoot him out of the air, since he can't block while flying. The parachute's shadow marks the landing for 0.5 s.
  - Looks like: Brass-ribbed parchment wings beat with a ratcheting whir and shed ink feathers; the parachute is a cream linen pyramid that lands in a blueprint crater.
- **V: Balestra Gigante** (construct, tier 5, 18 s, 120 studs). *Leonardo's giant crossbow was drawn with a span of some twenty-four meters, on six wheels, cranked by worm gears.*
  - Tap: Sketch: draw a 40-stud crossbow outline that fires one ink bolt 80 studs (one tier lower), piercing everything in line. Build: the real giant crossbow stands for 10 s, and you or an ally can fire it: a massive bolt every 2.5 s, 120 studs, piercing; targets within 10 studs of a wall are pinned to it.
  - Hold: (Mirror Writing) String it backward: the bolt flies out trailing a rope, hooks the first enemy and winches them 40 studs back to the bow.
  - CC: pinned 0.8 s stun near walls, otherwise knockback 10 studs; hold 40-stud pull. Counter: The bow aims slowly and shows a sepia aim line: stay off it, and stay away from walls. It's a construct: break it, or kill whoever is cranking it.
  - Looks like: A huge oak-and-brass crossbow on six wheels sketches itself in sepia and hardens into wood; each bolt leaves a streak of ink and a deep TWANG that shakes the ground.
- **F: Lion of Lilies** (transform, tier 5, 80 s, 45 studs). *For King Francis I Leonardo built a mechanical lion that walked several steps and then opened its breast to reveal it was filled with lilies.*
  - Tap: Blueprints build a 28-stud clockwork lion around you (1.2 s windup); its first roar Builds every blueprint you have on the field. For 20 s: +50% max health, 15-stud paw-swipe M1s, Z becomes a 40-stud pounce and X a 20-stud roar. Recast to open the chest: lilies burst in a 45-stud cone, healing allies 15% and striking enemies, ending the form. Max 55% of a same-level player's health.
  - CC: pounce knockdown 0.6 s; roar knockback 20 studs; lily burst 1.0 s stun. Counter: The 1.2 s assembly is a clear windup: break his blueprints before he roars. The lion is huge and turns slowly: stay behind it, and step out of the cone when the chest glows.
  - Looks like: A blueprint circle spins on the ground as brass plates, gears and a mane of copper springs assemble; the chest swings open like cathedral doors and a storm of white lilies pours out.

**Awakening: The Vitruvian Man.** Leonardo stands inside a spinning circle and square of gold ink, with four arms sketching at once. Every Build also leaves a fresh blueprint behind, so each machine can be built twice. Thirty-Three Barrels keeps two organs at once. Carro Armato carries one ally inside and lasts 9 s. Ornithopter carries one ally. Lion of Lilies lasts 25 s. *(Story: His drawing of the Vitruvian Man sets a human body inside a circle and a square, the perfect proportions of the world.)*

**Combo:** X sketch cannon ring (pop-up) > X build the car beside the blueprint and ram them > Z sketch volley as they fall > M1 x3 > V build the crossbow and pin them to a wall.

## Galileo (Historical, Element)

*In January 1610 Galileo turned his homemade telescope on Jupiter and saw four small stars that moved with it night after night: moons, circling another world. He timed a swinging cathedral lamp in Pisa against his own pulse, rolled bronze balls down inclined planes to measure falling, and projected the Sun onto paper to watch its spots drift. Tried by the Inquisition in 1633 and forced to deny that the Earth moves, he is said to have muttered 'and yet it moves'.*

Four moons circle you as living ammunition, and with a word you make the ground itself turn.

**Signature: The Four Medicean Moons.** Io, Europa, Ganymede and Callisto orbit him (four HUD pips), and moves launch specific moons. Io burns (3% max health per second for 3 s); Europa chills (40% slow for 2 s; a second Europa hit within 4 s freezes for a 0.8 s stun); Ganymede shields (in orbit it blocks the next projectile; launched, it hits hardest and knocks back 12 studs); Callisto scouts (reveals the target through walls for 6 s and marks it for +20% damage from his next hit). A launched moon returns 4 s after it lands. *(Story: Galileo discovered Jupiter's four great moons in 1610 and named them the Medicean Stars; they are now called Io, Europa, Ganymede and Callisto.)*

**Passive: They Fall Together.** Element: M1s from players without Iron Will slip around him in a gravity eddy (6 stamina each). He takes no fall damage, and his knockbacks ignore mass: heavy targets fly as far as light ones. *(Story: Galileo argued that heavy and light bodies fall at the same rate, and his student told the story of him dropping two balls from the Leaning Tower of Pisa.)*

**M1:** Astrolabe staff: three spinning jabs that each fling a pebble into a tight orbit, then a swing that sends every orbiting pebble flying 15 studs (4-hit).

- **Z: Starry Messenger** (projectile, tier 2, 5 s, 80 studs). *Sidereus Nuncius, 'The Starry Messenger', was the 1610 booklet in which Galileo announced the four moons to the world.*
  - Tap: Launch the moon at the front of the orbit at your target: it homes up to 55 studs, applies its effect and returns. Callisto or Europa makes this a combo starter.
  - Hold: Turn the orbit: each 0.3 s held rotates the next moon to the front, and releasing fires that moon charged, 80 studs and one tier higher.
  - CC: depends on the moon: Europa 40% slow (freeze 0.8 s stun on a second hit), Ganymede knockback 12 studs. Counter: Watch the pips: if Europa is gone you are safe from the freeze for 4 s. Moons home slowly; break line of sight or block.
  - Looks like: Four marbled moons (sulfur-orange Io, cracked-ice Europa, grey-brown Ganymede, dark cratered Callisto) spin on a tilted orbit ring; a launched moon streaks with an indigo trail and a chime.
- **X: Pendulum of Pisa** (aoe, tier 3, 9 s, 30 studs). *As a student in Pisa Cathedral, Galileo timed a swinging lamp against his pulse and found every swing took the same time, however wide.*
  - Tap: Hang Ganymede on a thread of gravity and swing it as a pendulum through a 22-stud arc in front of you: three swings in 2 s, every swing hitting equally hard; the third knocks down. Ganymede can't block projectiles while it swings. Combo starter.
  - Hold: Hang the pendulum from a point up to 30 studs away: it keeps swinging there for 4 s across a 20-stud arc, every pass knocking back 8 studs.
  - CC: third swing knockdown 0.6 s; hold knockback 8 studs per pass. Counter: Every swing takes exactly the same time, so each one is predictable: step in behind it as it passes, or get out of the 22-stud arc.
  - Looks like: Ganymede hangs from a glowing indigo thread and swings with a heavy tick-tock, leaving cream arcs in the air; each pass rings like a struck bronze lamp.
- **C: Inclined Plane** (dash, tier 3, 11 s, 60 studs). *Galileo rolled bronze balls down long grooved ramps and found the distance covered grows with the square of the time.*
  - Tap: Lay a 45-stud ramp of indigo light along your aim and roll down it: slow for 0.3 s, then accelerating hard. Enemies you hit take more the farther you have rolled (up to +100% at the end) and are knocked back 15 studs. Mobility.
  - Hold: Roll Callisto down the ramp instead: it scouts 60 studs, revealing everyone within 15 studs of its path and marking the first enemy it touches, then returns.
  - CC: knockback 15 studs. Counter: He is slow at the top: hit him in the first 0.3 s or stand near the start. The ramp shows his whole path; step off its end.
  - Looks like: A grooved ramp of indigo light with tick marks at 1, 4, 9 and 16 lays itself out; Galileo curls into a brass-banded sphere of starlight and rolls with a rising hum.
- **V: Projecting the Sun** (zone, tier 5, 19 s, 60 studs). *Galileo studied sunspots by projecting the Sun's image through his telescope onto a sheet of paper, watching the dark spots drift across it day by day.*
  - Tap: Aim the telescope skyward (1.0 s windup) and project the Sun as a 30-stud blazing disc on the ground within 60 studs for 3 s. Everyone inside burns, and five dark sunspots drift across it, each bursting in a 6-stud blast. If Io is in orbit it dives in and the disc flares for +25% damage.
  - Hold: Focus the image to a 10-stud lens point you drag for 2 s at walking speed: enemies under it burn and lose lock-on.
  - CC: 0.3 s flinch per sunspot burst. Counter: The disc's outline glows during the 1.0 s windup: walk out. Sunspots drift slowly, so stay away from them if you must cross it. Interrupt the telescope windup.
  - Looks like: A brass telescope swings upward with a lens glint, and a white-gold disc of sunlight blooms on the ground ringed by indigo; black sunspots wander across it and pop in solar flares.
- **F: Jupiter Descends** (aoe, tier 5, 75 s, 70 studs). *On 7 January 1610 Galileo saw small 'stars' beside Jupiter that moved with it night after night: moons circling another world, proof that not everything turns around the Earth.*
  - Tap: Raise the telescope (1.2 s windup) and Jupiter descends over a point within 70 studs: a 30-stud banded planet whose pull drags every enemy within 50 studs 12 studs inward over 3 s, while the four moons, now giant, orbit it at 20 and 35 studs and apply their effects to everyone they pass. Then Jupiter lands in a 30-stud impact. Max 55% of a same-level player's health.
  - CC: pull 12 studs over 3 s; landing impact 1.2 s stun. Counter: The planet's shadow grows during the windup: leave 50 studs or walk against the pull, watching the moons' shadows. The landing hits the shadow's center 30 studs wide; be at its edge when it falls.
  - Looks like: A cream-and-orange banded planet sinks out of an indigo sky with a deep organ hum, four giant marbled moons sweeping around it on glowing orbit rings before it lands in a burst of starlight.

**Awakening: The Sun at the Center.** Galileo's robe becomes a living star chart and a small blazing sun turns at the center of his orbit. Moons return after 2 s, and a fifth body, Saturn with its 'ears', joins the orbit and pulls enemies 6 studs toward its target. Starry Messenger fires two moons at once. Inclined Plane leaves its ramp for allies for 6 s. Projecting the Sun grows to 40 studs. Jupiter Descends pulls from 65 studs. *(Story: Galileo's Dialogue defended the Copernican system, with the Sun at the center and the Earth moving around it, the book that brought him to trial.)*

**Combo:** Z Callisto (marked) > C roll down the inclined plane > M1 x3 > X pendulum knockdown > Z Europa, Z Europa (freeze) > V project the Sun on them.

## Ada Lovelace (Historical, Valor)

*Ada Lovelace saw Charles Babbage's Difference Engine at seventeen and grasped what his Analytical Engine could become: a machine fed on punch cards borrowed from the Jacquard loom, which 'weaves algebraical patterns just as the Jacquard loom weaves flowers and leaves'. Her Note G of 1843 set out the first published program, computing the Bernoulli numbers, for a machine that was never built. As a girl she had planned a flying machine and called the study 'Flyology'.*

Fight once, record it on cards, and let a ghostly engine fight the same fight again from wherever you left it.

**Signature: Write the Program.** Tapping Z with no program opens Record for 5 s: the next 3 moves she casts (X, C, V, or an M1 combo as one card) are punched onto cards as they fire normally. Tapping Z with cards loaded Runs the program: a brass Engine appears where she stands and executes the cards in order, 0.6 s apart, at 85% power, aimed at the nearest enemy, while she does something else. A program runs once, then the cards are blank. *(Story: Ada's notes describe the Analytical Engine reading operations from punch cards, in order, the first program for a machine that could carry out instructions without its maker.)*

**Passive: Poetical Science.** Each card in her loaded program gives her +4% damage and 4% faster cooldowns. Cards the Engine runs while she is more than 25 studs away deal +15%. *(Story: Ada called her way of thinking 'poetical science', imagination joined to mathematics, and Babbage called her the Enchantress of Number.)*

**M1:** Loom shuttle: three 12-stud lashes of a brass shuttle on golden thread, then a reel that tugs the target 4 studs closer (4-hit).

- **Z: Jacquard Cards** (projectile, tier 2, 7 s, 40 studs). *Babbage borrowed punch cards from the Jacquard silk loom, whose cards told the threads which pattern to weave.*
  - Tap: With no program: fan 5 ivory punch cards in a 30-degree spread, 40 studs, and open Record. With a program loaded: Run it from where you stand (the cards still fan out). Combo starter.
  - Hold: Backing the Cards. Run the program, then the Engine turns the cards back and runs it once more 2 s later from the same spot at 60% power.
  - CC: 0.3 s stagger per card. Counter: The Engine stays where she Ran it and shows its next card glowing: leave its line of fire. Break the Engine (one heavy hit) to cancel the rest of the program.
  - Looks like: Ivory cards with glowing gold holes fan out with a crisp shuffle; the Engine is a ghost of brass columns and gear wheels that clacks as it reads each card.
- **X: Flyology** (dash, tier 3, 9 s, 40 studs). *At twelve Ada studied birds and designed wings of paper, silk and feathers in a project she named Flyology, and dreamed of a winged horse with a steam engine inside it.*
  - Tap: Snap on paper-and-silk wings and flap-leap 30 studs, ending in a diving kick that knocks down everyone within 8 studs. Run by the Engine, it releases a paper bird that dive-kicks the nearest enemy instead. Mobility and combo starter.
  - Hold: Ride the steam horse: a winged brass horse charges 40 studs in a straight line, trampling and launching everyone in its path 8 studs up.
  - CC: knockdown 0.6 s; hold launch 8 studs. Counter: The leap is a slow arc: step out of the landing circle or hit her in the air. The steam horse goes straight: sidestep it.
  - Looks like: Wings of cream paper and silk ribbon unfold with a flutter of loose diagrams; the steam horse is gleaming brass with paper wings, puffing white steam.
- **C: No Pretensions to Originate** (projectile, tier 3, 12 s, 30 studs). *Ada wrote that the Analytical Engine 'has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform.'*
  - Tap: Lash a gold thread 30 studs; the first enemy hit is Ordered for 2.5 s: they can only repeat the last move they used (every other move is locked; M1, blocking and movement still work), and that repeat fires at 70% power. Run by the Engine, it Orders the enemy nearest the Engine.
  - Hold: Snap the thread into a 15-stud ring around her: every enemy inside is Ordered for 1.5 s.
  - CC: Ordered 2.5 s (move lock, not a stun); hold 1.5 s. Counter: The thread is a thin, visible line: sidestep it. While Ordered, fight with M1s, block and movement, or cleanse it. Using your last move again on purpose before she lashes keeps you flexible.
  - Looks like: A taut golden thread punches a line of holes in the air; Ordered foes wear a spinning ivory card over their head showing their one allowed move.
- **V: Twenty-Four Thousand Cards** (aoe, tier 5, 18 s, 45 studs). *Babbage owned a portrait of Joseph Jacquard woven in silk on a Jacquard loom from 24,000 punch cards, so fine visitors took it for an engraving.*
  - Tap: A gold grid glows over a 40-by-20-stud area within 45 studs for 0.8 s, then a blizzard of punch cards weaves through it: 8 hits, and the last weave stitches everyone inside into a silk portrait (root 1.2 s). Run by the Engine, it weaves a half-size portrait at the Engine's spot.
  - Hold: Weave it upright as a hanging silk tapestry 30 studs wide for 5 s: it blocks projectiles, and enemies who walk through it are stitched (root 1 s).
  - CC: root 1.2 s; hold root 1 s. Counter: The grid shows the area for 0.8 s: leave it. The tapestry wall can be walked around, and fire burns a hole through it.
  - Looks like: Thousands of ivory cards whirl like snow and thread themselves with gold silk into a giant woven portrait on the ground, clacking like a loom.
- **F: Note G** (construct, tier 5, 75 s, 60 studs). *Note G, the last of Ada's notes on the Analytical Engine, laid out step by step how the machine would compute the Bernoulli numbers: the first published computer program.*
  - Tap: The full Analytical Engine, a 35-stud tower of gears and card chains, unfolds behind her (1.2 s windup) and computes for 4 s: 6 card volleys into a 60-stud cone, each harder than the last as the Bernoulli numbers grow. Then it runs her loaded program at full power from three points around the nearest enemy at once (with no program: a 60-stud piston beam). Max 55% of a same-level player's health.
  - CC: 0.2 s stagger per volley; beam knockback 20 studs. Counter: The 1.2 s assembly is a clear windup and the cone is wide but fixed: get behind the Engine. The three run points glow before they fire; step out of their crossing lines.
  - Looks like: Gears, card chains and columns of number wheels assemble out of gold light; equations scroll up the tower, each volley brighter, and the three ghost Engines snap into place around the target.

**Awakening: The Engine That Was Built.** Ada's gown turns to woven gold card-silk and a full brass Engine walks behind her on spider-like gear legs. Programs hold 4 cards and run at 100% power, and the Engine can run while she records a new program. Jacquard Cards fans 7 cards. Flyology gains a second charge. No Pretensions to Originate lasts 3.5 s. Note G runs the program from five points. *(Story: The Analytical Engine was never finished in Ada's lifetime; her program waited a century for a machine to run it.)*

**Combo:** Z (Record) > X leap kick (knockdown) > C Ordered > M1 x3 > V card blizzard > walk away > Z Run: the Engine kicks, Orders and weaves them again.

## Mansa Musa (Historical, Element)

*In 1324 Mansa Musa of Mali crossed the Sahara to Mecca with a caravan said to number tens of thousands, five hundred heralds carrying staffs of gold and some eighty camels laden with gold dust. In Cairo he gave away so much gold that its value fell for twelve years, and on the way home he had to borrow it back from the city's moneylenders. The Catalan Atlas of 1375 shows him enthroned, holding a nugget of gold up to the world.*

Earn gold with every blow, spend it to supercharge any move, and bury your enemies in so much treasure their strength is worth nothing.

**Signature: The Treasury.** He earns Gold (max 100): +5 per move hit, +2 per M1 hit and +2 per second in combat. Holding a move Pays its Gold cost for its upgraded version. Half of every Payment, and some moves, scatter gold dust on the ground (patches last 6 s): Inflation. Enemies standing in gold deal 20% less damage and pay 30% more stamina for dashes and sidesteps (does not stack). *(Story: Mansa Musa spent and gave away so much gold in Cairo that the metal lost its value there for years, an inflation chroniclers were still describing a decade later.)*

**Passive: Five Hundred Heralds.** Element: M1s from players without Iron Will pass through him as drifting gold dust (6 stamina each). Allies within 30 studs gain +10% Star Dust from kills, and an ally who walks through one of his gold patches picks up a coin that heals 3% max health (once per patch). *(Story: Chroniclers said five hundred heralds walked before him on the pilgrimage, each carrying a staff of gold.)*

**M1:** Royal staff: three gold-dust punches and a staff sweep that scatters coins (4-hit; the last hit slows 20% for 1.5 s).

- **Z: The Atlas Nugget** (projectile, tier 2, 6 s, 50 studs). *On the Catalan Atlas of 1375 Mansa Musa sits on a throne holding up a great golden nugget, the image Europe knew him by.*
  - Tap: Hurl a fist-sized gold nugget 45 studs; it bounces once and bursts into an 8-stud gold patch (Inflation). Combo starter.
  - Hold: (Pay 20 Gold) The nugget swells into a gold boulder that rolls 50 studs, knocking down everyone it flattens and leaving a gold trail of Inflation behind it.
  - CC: 0.4 s stagger; boulder knockdown 0.6 s. Counter: The nugget's bounce is predictable: step aside after it lands once. The boulder rolls straight; sidestep it, and don't fight inside the gold.
  - Looks like: A gleaming nugget spins with a till-bell chime and bursts into a ring of gold dust; the boulder rumbles like a vault door rolling and sheds coins.
- **X: Staffs of Gold Before Him** (dash, tier 3, 10 s, 35 studs). *His pilgrimage was led by heralds bearing staffs of gold, announcing the king of Mali before he arrived.*
  - Tap: Pour forward 35 studs as a stream of gold dust behind a line of spectral heralds (untargetable for the first 0.4 s); at the end their golden staffs slam down in a 12-stud ring that launches 8 studs and leaves a gold patch. Mobility and combo starter.
  - Hold: (Pay 30 Gold) The procession carries up to 3 allies along the stream, and the staffs slam at both ends of it.
  - CC: launch 8 studs. Counter: He is only untargetable at the start: hit him as he reforms. The heralds' line shows where the staffs will land; step out of the 12-stud ring.
  - Looks like: Indigo-robed heralds of gold light stride forward raising tall gold staffs; Mansa Musa flows behind them as a glittering river and the staffs strike with a ringing gong.
- **C: The Cairo Market** (aoe, tier 3, 12 s, 50 studs). *His gold crashed the price of gold in Cairo's markets, and on the way home he had to borrow it back from the city's moneylenders at ruinous interest.*
  - Tap: The market crashes: every gold patch within 50 studs erupts in a 10-stud geyser of coins, launching enemies standing in it 8 studs up. Each patch is used up and refunds 5 Gold. The more gold he scattered, the bigger the crash.
  - Hold: Borrow from the moneylenders: gain 50 Gold at once, but owe 75. For the next 10 s his Gold earnings go to repay the debt; if it isn't repaid in time, he is slowed 30% for 3 s.
  - CC: launch 8 studs per geyser. Counter: Get out of his gold patches before he crashes them; the patches glow brighter for 0.4 s first. Pressure him while he is in debt: denying his hits leaves him slowed.
  - Looks like: Every patch shudders, then bursts upward in a fountain of spinning coins with a cascade of chimes; borrowing shows a red ledger seal over his head with the debt counting down.
- **V: The Caravan Circles the King** (construct, tier 5, 19 s, 40 studs). *His caravan to Mecca was said to number tens of thousands, with some eighty camels laden with gold dust: a moving city that camped in rings around the king.*
  - Tap: Twelve gold-laden camels form a ring 18 studs out and circle him slowly (one turn per 4 s) for 6 s, moving with him at 70% speed. Enemies the ring touches are hit and shoved 12 studs outward (max 3 hits each). The camels block projectiles fired from outside, and each one spills a gold patch every second as it walks (Inflation). Allies can shelter inside.
  - Hold: (Pay 40 Gold) The caravan marches outward instead, its ring growing from 10 to 40 studs over 2 s and sweeping every enemy it meets to the edge. Then the camels kneel and burst their saddlebags: 12 gold patches in a ring.
  - CC: knockback 12 studs outward per shove (max 3 per target). Counter: The ring has two camel-wide gaps that turn with it: slip through one, or lob arcing shots over the camels. Inside it you can hit him freely. It lasts only 6 s, and he moves slowly while it walks.
  - Looks like: Caravan bells ring as translucent golden camels with indigo saddle-cloths plod around him in a slow wheel, dust glittering and coins trickling from their bags in a widening gold ring.
- **F: Twelve Years of Cheap Gold** (zone, tier 5, 80 s, 70 studs). *The chronicler al-Umari wrote that Mansa Musa flooded Cairo with so much gold that its value was still depressed twelve years later.*
  - Tap: Rise on a throne of gold dust (1.2 s windup) and spend ALL your Gold: for 4 s coins rain over a 70-stud radius (tier 4 with no Gold, full tier 5 at 50+ Gold). The area stays gilded for 8 s: Inflation rises to 30%, enemies' cooldowns tick 25% slower inside, and allies collect coins (3% heal each, up to 5). Max 55% of a same-level player's health.
  - CC: 0.2 s flinch per coin volley; final bullion drop knockdown 0.6 s. Counter: The throne rises for 1.2 s and the edge of the rain is marked in gold: run out of the 70-stud radius. Hit him before the fight so he has little Gold to spend.
  - Looks like: The sky turns to falling gold: coins, ingots and glittering dust pour down over a sea of treasure while Mansa Musa sits enthroned above, gold staff raised.

**Awakening: The King on the Catalan Atlas.** Mansa Musa sits on a floating throne of gold, crowned, a golden nugget orbiting his hand like a small sun. Gold caps at 150 and every Payment costs 25% less. The Atlas Nugget bounces three times, leaving a patch at each bounce. Staffs of Gold Before Him can be cast twice in a row. The Caravan Circles the King lasts 9 s and has no gaps. Twelve Years of Cheap Gold covers 85 studs. *(Story: Fifty years after his pilgrimage, mapmakers in Majorca painted him at the heart of Africa, crowned, enthroned and holding up his gold.)*

**Combo:** Z nugget (gold patch) > M1 x4 > X staffs launch > hold Z boulder as they land > V the caravan circles and shoves them into the gold > C crash the gold under them.

## Ching Shih (Historical, Valor)

*Zheng Yi Sao, the widow Ching, took command of the Red Flag Fleet when her husband died in 1807 and built it into a confederation of six colored fleets, hundreds of junks and tens of thousands of pirates under a written code: all plunder registered, a fifth to the captor, the rest to the common fund. She routed the Qing navy at the Tiger's Mouth, held a British officer for ransom, and in 1810 walked unarmed into the Governor-General's office in Canton, negotiated a pardon, kept her fortune and retired undefeated.*

A pirate queen with twin swords and a ghost flagship that answers every order: point, and the cannons speak.

**Signature: The Red Flag Flagship.** A phantom red-sailed junk, 60 studs long, sails 40 studs behind her (over land as a ghost 6 studs up), turning to follow her. Her moves command it, and every command comes from the ship: cannon fire, grappling lines and boarders launch from its position after a 0.5 s tell (gun ports glow, crew line the rail). The ship can't be damaged, but solid cover between the ship and a target blocks its fire. *(Story: Ching Shih commanded the Red Flag Fleet from her own flagship; her orders reached hundreds of junks, and her ships' cannons, grapnels and boarders did the fighting.)*

**Passive: Plunder Registered.** Enemies below 30% health who move away from her are Marked for 5 s (a red flag): she and her allies deal +15% damage to them. 15% of the damage she deals to Marked enemies is paid out as healing: a fifth to her, four fifths split among allies within 30 studs. *(Story: Her code punished deserters, and every piece of plunder had to be registered: a fifth for the captor, four fifths for the fleet's common fund.)*

**M1:** Twin dao: two cross-slashes, a spinning double cut, then a deck-kick that knocks back 8 studs (4-hit).

- **Z: Bow Chaser** (projectile, tier 2, 6 s, 60 studs). *Pirate junks carried bow guns to fire on the ships they chased down along the Guangdong coast.*
  - Tap: Point a dao and the flagship's bow gun fires over your head: a heavy ball arcs to a spot within 60 studs (red marker for 0.6 s) and bursts in a 10-stud blast that knocks back 10 studs.
  - Hold: Chain shot: two balls on a chain fly flat 50 studs from the ship, spinning; the first enemy is wrapped (root 1 s) and loses any dash, sprint or mount buff (tier 3). Combo starter.
  - CC: knockback 10 studs; hold root 1 s. Counter: Watch the red marker and step out. The ship fires from behind her: put a wall between yourself and the ship, not her.
  - Looks like: The ghost junk's bow cannon flashes red behind her and a smoking black ball whistles overhead onto a red marker; the chain shot whirls like a jade bolas.
- **X: Grapnels from the Rail** (grab, tier 3, 9 s, 45 studs). *Her pirates boarded their prey by throwing grappling irons from the rail and hauling the ships together.*
  - Tap: The flagship fires a grappling line past her at the first enemy within 45 studs and hauls them 15 studs toward the ship, dropping them staggered at her feet. Combo starter.
  - Hold: Grapple into the ship's rigging and swing 40 studs along the hull in any direction, landing with a deck-stomp that knocks down everyone within 8 studs. Mobility.
  - CC: 15-stud pull and 0.5 s stagger; hold knockdown 0.6 s. Counter: The crew lines the rail for 0.5 s before the line flies: sidestep, or stand behind cover from the ship. Block the stomp like any heavy.
  - Looks like: An iron grapnel on red silk rope shoots from the junk's rail with a crossbow snap; the haul kicks up jade sea spray, even on dry ground.
- **C: Taken for Ransom** (grab, tier 4, 14 s, 30 studs). *In 1809 her fleet captured the British officer Richard Glasspoole and held him for months until the East India Company paid his ransom.*
  - Tap: Her boarding party leaps from the flagship onto the first enemy within 30 studs and hauls them 20 studs back onto the deck (1.0 s stun) under the deck gun. Recast within 1 s to fire it point-blank (full tier 4), or let them drop to save the cooldown by 4 s. Grab: beats block.
  - Hold: The boarders storm a 12-stud area instead: 6 boarding-axe hits, and boarders cling to each enemy hit for 3 s, slowing them 8% each.
  - CC: 1.0 s stun on deck; hold up to 24% slow for 3 s. Counter: The boarders swing in on visible ropes for 0.5 s: attack them (attacks beat grabs) or dash away. Cover between you and the ship stops them.
  - Looks like: Red-sashed ghost pirates swing down on ropes with a roar and drag the target up the hull; the deck gun's mouth glows ember red before it fires.
- **V: Battle of the Tiger's Mouth** (projectile, tier 5, 19 s, 70 studs). *In 1809 near the Bocca Tigris, the Tiger's Mouth of the Pearl River, her fleet routed the Qing navy and captured dozens of its ships.*
  - Tap: The flagship sails into full view broadside to your aim (0.8 s, gun ports glow red) and fires three volleys across a 70-stud lane 20 studs wide, then rams 40 studs forward through it. The ends of the hull and the gaps between volleys are safe.
  - Hold: Concentrate fire: every gun aims at one 15-stud spot within 70 studs and fires a single massive volley after 1 s.
  - CC: knockback 8 studs per volley; ram knockdown 0.6 s. Counter: Reach either end of the ship or slip between volleys. The concentrated spot is marked for a full second: leave it.
  - Looks like: A towering red-sailed junk with painted eyes on its bow swings broadside in a rolling jade wave; cannons fire in rows of grey smoke and red sparks, scattering ash.
- **F: Six Flags of the Confederation** (zone, tier 5, 80 s, 80 studs). *Her confederation was six fleets, each under its own colored flag: Red, Black, White, Green, Blue and Yellow, with her Red Flag the greatest.*
  - Tap: Plant the red flag (1.2 s windup). Five more phantom flagships, Black, White, Green, Blue and Yellow, rise on an 80-stud ring around her Red flagship. In turn each fires a broadside onto red ground markers (each lands 0.6 s after its marker appears), then all six ram through the center. Allies inside deal +10% damage. A cast deals at most 55% of a same-level player's max health.
  - CC: knockback 8 studs per broadside; final ram 1.2 s stun. Counter: Every broadside lands on a marker 0.6 s after it shows: keep moving off the markers. The final ram goes through the center; leave it as the six ships turn inward.
  - Looks like: A giant red banner unfurls with a thunderclap; a jade tide floods the ground and six ghost junks in six colors surge out of the haze, firing in a rolling ring of smoke and sparks.

**Awakening: Retired Undefeated.** Ching Shih wears a mandarin's gold-embroidered robe over her armor, and the flagship's sails burn red-gold. A second phantom junk sails beside the first, so every command fires from both ships. Bow Chaser fires two balls. Grapnels from the Rail can hook a second target within 2 s. Taken for Ransom's deck gun fires twice. Six Flags of the Confederation grows to a 90-stud ring. *(Story: In 1810 she negotiated her own pardon in Canton, kept her fleet's fortune and lived out her life running a gambling house, one of the few pirates ever to retire on her own terms.)*

**Combo:** Z hold chain shot (root) > X grapnel haul > M1 x3 > C taken for ransom > recast deck gun > V Tiger's Mouth as they flee (Marked).

## Tomoe Gozen (Historical, Valor)

*The Tale of the Heike calls Tomoe a remarkably strong archer and a warrior worth a thousand, ready to face a demon or a god, mounted or on foot, who rode unbroken horses down the steepest slopes. At Awazu in 1184, when her lord Kiso Yoshinaka was down to his last five riders and ordered her to go, she charged into thirty horsemen led by Onda no Hachiro, dragged him against her saddle and threw him down, then rode away east into legend.*

The more enemies crowd around you, the more you are worth; alone with one, you call out your name and duel.

**Signature: Worth a Thousand.** Each enemy within 20 studs (players, monsters, summons, clones) gives her a Thousand stack (max 6): +5% damage, +4% damage reduction and +1 stud reach each, and every move uses its Crowd version. When exactly one enemy is within 40 studs, she calls out her name and that foe is Challenged: she deals them +20% and her moves use their Duel version. A second enemy entering 20 studs ends the challenge. *(Story: The Heike names her 'a warrior worth a thousand', and samurai of her age called out their name and lineage before single combat.)*

**Passive: Demon or God.** At 4+ Thousand stacks, knockdowns on her become 0.3 s staggers. In a Duel, the first hit of each of her moves ignores half of the foe's block. *(Story: The Heike says she was ready to face 'a demon or a god', on horseback or on foot.)*

**M1:** Naginata: two wide 14-stud slashes, a pole-butt jab, then a rising arc that pops the target up lightly (4-hit; at 3+ stacks the finisher sweeps a full circle).

- **Z: Kabura-ya** (projectile, tier 2, 6 s, 100 studs). *Battles of her age opened with kabura-ya, whistling turnip-headed arrows, and the Heike calls Tomoe a remarkably strong archer.*
  - Tap: Loose a screaming whistling arrow 60 studs. Crowd: on hit it splits into one arrow for each other enemy within 20 studs of the target (max 6). Duel: it pins the Challenged foe (0.4 s stagger) and her next hit on them deals +15%. Combo starter.
  - Hold: (0.7 s full draw) The arrow pierces everything in a 100-stud line, and every enemy it passes through counts toward her Thousand stacks for 5 s, however far away (tier 3).
  - CC: 0.4 s stagger. Counter: The whistle is loud and the arrow has travel time: sidestep it. Spread out from your team so the split arrows have no one to find.
  - Looks like: A red-fletched arrow with a carved bulb head shrieks like a hawk and leaves a crimson streak; splitting arrows fan out in silver petals.
- **X: Down the Steepest Slope** (dash, tier 3, 10 s, 45 studs). *The Heike says she could ride unbroken horses down the most dangerous descents.*
  - Tap: Her warhorse bursts in and she charges 45 studs, taking no fall damage and gaining +50% speed and damage when riding downhill or off ledges. Crowd: it ends in a rearing sweep of 14 studs (+2 per stack) that launches 8 studs. Duel: it ends in a straight naginata thrust that knocks down. Mobility and combo starter.
  - Hold: Stay mounted for 5 s; M1 becomes wide mounted naginata sweeps and she leaps low cover.
  - CC: launch 8 studs (Crowd) or knockdown 0.6 s (Duel). Counter: She charges straight and can't turn sharply: step aside, and fight her on flat ground where the charge is weakest.
  - Looks like: A lacquer-black horse with crimson tassels bursts out of a petal swirl, hooves striking sparks; riding downhill leaves a crimson speed trail.
- **C: Against the Saddle** (grab, tier 4, 14 s, 25 studs). *At Awazu she rode at Onda no Hachiro Moroshige, dragged him from his horse, pinned him against the pommel of her saddle and threw him down.*
  - Tap: Lunge 15 studs and seize the first enemy, crushing them against her saddle (1.0 s stun), then hurl them. Crowd: into the densest group within 25 studs, knocking down everyone they hit. Duel: slam them down at her feet for +1 tier. Grab: beats block.
  - Hold: Haul them onto her horse and ride 30 studs before throwing (mobility).
  - CC: 1.0 s stun, then knockdown 0.6 s. Counter: Like any grab, attacking her during the 15-stud lunge beats it. In a crowd, don't stand where your team is packed together.
  - Looks like: Her gauntlet flashes crimson as she drags the foe across a ghostly saddle; the throw lands in a burst of sakura petals and dust.
- **V: Ikki Tosen** (aoe, tier 5, 18 s, 40 studs). *'Ikki tosen', one rider worth a thousand, is how the Heike describes her.*
  - Tap: Plant the naginata and roar your name (0.8 s windup). Crowd: a 25-stud naginata storm strikes every enemy once for each enemy caught (max 6 hits each). Duel: a 30-stud dash-cut through the Challenged foe, then three returning cuts.
  - Hold: Nanori. Call out the strongest enemy within 40 studs: they are Challenged for 6 s even in a crowd (other enemies no longer break it), and she gains a shield of 15% max health.
  - CC: Crowd: knockdown 0.6 s on the last hit; Duel: 0.8 s stun on the last cut. Counter: The roar is a clear 0.8 s windup: back out of 25 studs, or bring friends to turn the duel into a crowd. The Challenged foe should break the shield before trading.
  - Looks like: A ring of crimson war banners flares around her and the naginata spins into a silver storm of petals; the duel cut is a single white line across the screen.
- **F: The Charge at Awazu** (summon, tier 5, 75 s, 50 studs). *Ordered away by her lord at Awazu, she made one last charge alone into Onda's thirty riders and broke through.*
  - Tap: Tie back your hair as your horse rears (1.2 s windup): thirty spectral riders of Onda's band circle a 50-stud ring for 6 s. They count as 6 enemies for Worth a Thousand, even in a duel, and wheel inward in 3 waves, sweeping enemies toward you while you ride 3 passes through the ring (16-stud lanes). Finale: seize the healthiest enemy and throw them down. Max 55% of a same-level player's health.
  - CC: riders push 8 studs per wave; finale 1.5 s stun. Counter: The ring forms during the 1.2 s windup: get out of 50 studs. Inside, the riders' waves are marked by dust: brace and sidestep her lanes. Healthy tanks can bait the finale.
  - Looks like: A storm of crimson petals and ghostly samurai horsemen thunders around the ring on a rising taiko roll; her passes leave silver arcs, and the finale crashes down in a pillar of blossoms.

**Awakening: The Pine Grove at Awazu.** Tomoe rides a white spectral horse, her long black hair streaming with crimson petals, a ghost army of the Kiso clan at her back. Thousand stacks cap at 8, and a Challenge no longer ends when a second enemy arrives. Kabura-ya splits twice. Down the Steepest Slope gains a second charge. Against the Saddle can throw a second enemy. The Charge at Awazu lasts 8 s. *(Story: In the Noh play Tomoe, her ghost still haunts the pine grove at Awazu where she left her lord.)*

**Combo:** Z whistling arrow (splits through the crowd) > X ride down the slope (launch) > M1 x3 > C hurl one into the pack > V Ikki Tosen storm.

## The Tortoise (Fable, Form)

*The swift hare laughed at the tortoise's short legs, so the tortoise challenged him to a race, with the fox as judge. The hare shot out of sight, then lay down under a shady tree for a nap, sure of victory. The tortoise plodded on without ever stopping, passed the sleeping hare, and was at the winning post when the hare woke and ran with all his might, too late.*

You never hurry and you never stop: every step makes you heavier, harder and more dangerous, until the fast ones realize they have already lost the race.

**Signature: Slow and Steady.** He can't sprint (top speed 85% of normal), but every 1 s he keeps moving or attacking without dashing, sidestepping or being stunned, rooted or knocked down adds 1 Steady (max 10): +3% damage reduction and +4% damage each. At 10 Steady he is Unhurried: immune to knockback and slows. Any dash or sidestep, or being stunned, rooted or knocked down, resets Steady to 0; plain damage never does. *(Story: The tortoise won by never stopping once, while the faster runner wasted his lead.)*

**Passive: The Hare Who Napped.** Every 20 s in combat, a spectral hare streaks 40 studs ahead along his path and lies down asleep for 6 s. Walking past it within 6 studs (no dashing) grants +3 Steady and Passed: his next move deals +25% and heals him 6% max HP. Enemies can wake it with any hit, and it bolts off with no reward. *(Story: Halfway through the race the tortoise plodded past the hare asleep under a tree.)*

**M1:** Four slow, heavy forefoot swipes that thud like drumbeats; at 5+ Steady each hit sends an 8-stud ripple of sand along the ground.

- **Z: Plod On** (aoe, tier 2, 6 s, 30 studs). *The tortoise plodding steadily down the course, one patient step after another.*
  - Tap: Take three ground-shaking steps forward over 1 s (5 studs each); every step quakes a 14-stud wedge in front of him (tier 2 total) and the third pops enemies 5 studs up. The steps count as walking: +1 Steady per step, and light hits can't interrupt them.
  - Hold: Keep plodding for up to 6 steps over 2 s; each step widens the wedge 2 studs, the move reaches tier 3, and at 10 Steady the last step cracks a 24-stud fissure that knocks down.
  - CC: pop-up 5 studs on the third step; hold: knockdown 0.6 s on the fissure. Counter: It's slow and straight: step to the side. Any stun or root stops it and resets his Steady.
  - Looks like: Jade footprints glow under each step and sand bursts up in wedges with a deep drum thud; the fissure splits open in gold light.
- **X: The Fox Drops the Flag** (grab, tier 3, 10 s, 60 studs). *The fox, chosen as judge, set the course and started the race between the two runners.*
  - Tap: The spectral fox judge appears beside a target up to 40 studs away and drops its flag (0.4 s): the target is hauled 12 studs toward the tortoise, to the starting line, takes tier 3 and is stunned 0.8 s. At 6+ Steady the haul is 20 studs and the stun 1.0 s.
  - Hold: The fox paints a 60-stud racetrack forward for 6 s. On it he walks 40% faster without it counting as a dash and gains 2 Steady per second; enemies on it are slowed 20%.
  - CC: 0.8 s stun (1.0 s stun at 6+ Steady), pull 12-20 studs; hold: 20% slow on the track. Counter: Break line of sight before the flag falls (0.4 s). The racetrack is visible: fight off it, or stun him to reset his Steady.
  - Looks like: A sly silver fox in a judge's sash flicks a chequered flag; a sand-gold running lane with white lines unrolls across the ground.
- **C: Never Once Stopped** (aoe, tier 3, 14 s, 32 studs). *The moral of the race: the tortoise never stopped once, so all his patient steps arrived at the finish together.*
  - Tap: Spend all Steady. After a 0.6 s windup (a jade ring grows with the stacks) he drops his whole weight in a shell slam: radius 12 studs + 2 per Steady spent (max 32), tier 3 (tier 4 at 8+ Steady), knockdown, and a shield of 2% max HP per Steady spent for 5 s.
  - Hold: Keep the pace instead: for 5 s his Steady can't be reset (stuns, roots, knockdowns and his own dashes no longer clear it) and he takes 20% less damage, but he can't spend it.
  - CC: knockdown 0.8 s; hold: none. Counter: Read the ring's size during the 0.6 s windup and back out; stun him before he reaches 8 Steady.
  - Looks like: Sand-gold shockwave rings ripple out from a jade shell print, one ring of laurel leaves for each spent stack, with a deep gong.
- **V: The Hare Wakes Too Late** (zone, tier 4, 18 s, 50 studs). *Sure of victory, the hare lay down under a shady tree for a nap, and woke with a start to find the race already lost.*
  - Tap: A giant spectral hare curls up asleep under a shade tree up to 50 studs away (the passive's hare if out). For 4 s its snoring fills a 25-stud drowsy zone: enemies inside are slowed 30% and gain 1 Drowsy per second (max 3, lost on leaving); the tortoise gains 2 Steady per second inside. Then it jolts awake in panic, bowling over only enemies with 2+ Drowsy (tier 4, knockdown 1 s).
  - Hold: At 6+ Steady, the hare naps against his shell: the zone centres on the tortoise and follows him at walking pace, and the panicked wake-up hits tier 5 on enemies with 3 Drowsy.
  - CC: 30% slow in the zone; knockdown 1 s on waking (2+ Drowsy only). Counter: Leave the zone within 2 s and the wake-up can't touch you; Drowsy clears the moment you step out. A hit on the hare wakes it early, before anyone is drowsy enough.
  - Looks like: A huge silver-grey hare snores under a leafy shade tree as drifting Zzz motes and a hazy jade ring pulse; it wakes with a squeal and a burst of kicked sand.
- **F: The Winning Post** (transform, tier 5, 95 s, 60 studs). *The tortoise arriving at the winning post while every animal watched, the slowest runner crowned the winner.*
  - Tap: After a 1.2 s windup (a giant finish ribbon stretches across the field), become a 30-stud Champion Tortoise for 18 s: Steady locks at 10, +40% max HP as shield, M1 becomes 18-stud stomps. Every 3 s he keeps walking, a jade milestone erupts under the nearest enemy within 60 studs (launch 8 studs). Recast to break the ribbon: a 60-stud quake. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.4 s stun at the quake's center; launch 8 studs per milestone; immune to knockback while transformed. Counter: He is still slow: kite the colossus and stay 60+ studs away. The ribbon marks the quake; be out of its middle before he recasts.
  - Looks like: A jade-and-sandglass colossus with a laurel crown; the fable's animals cheer as ghostly silhouettes at the edges, and the ribbon snaps in a gold flash.

**Awakening: The One Who Won Slowly.** His shell grows into a gleaming desert dome wreathed in a laurel crown. Steady caps at 15 (the extra 5 add only damage) and roots no longer reset it. Plod On walks 8 steps; The Fox Drops the Flag hauls two targets; Never Once Stopped keeps 3 Steady after the slam; The Winning Post lasts 24 s. *(Story: The race's ending: the tortoise remembered for ever as the one who never stopped.)*

**Combo:** V (drowsy zone, +2 Steady per second) > X tap (haul them back in, 0.8 s stun) > Z (third step pop-up) > M1 x2 > C tap at 8+ Steady.

## Icarus (Fable, Valor)

*Imprisoned on Crete by King Minos, the inventor Daedalus built wings for himself and his son from feathers tied with thread and set in wax, and warned him to fly the middle course: not so low that sea spray soaks the feathers, not so high that the sun melts the wax. Icarus, thrilled by flight, left his father's side and climbed toward the sun. The wax softened, the feathers fell away, and he dropped into the sea that still carries his name.*

You own the sky and gamble with it: every wingbeat higher makes you hotter and deadlier, right up to the moment your wings come apart and you fall like a meteor.

**Signature: Wax and Sun.** Icarus flies freely. Heat (0-100) builds 12 per second above 50 studs of altitude and 25 per second above 100; it cools 15 per second below 15 studs and holds steady in between. Each move cast above 50 studs adds 10 Heat. At 50+ Heat moves are Hot (+30% damage and their Hot effect). At 100 the wax melts: he plummets in a Meltdown crash (25-stud ring, tier 3, knockdown) and is wingless for 5 s (no flight, Heat locked at 0). *(Story: Daedalus' warning: too low and the sea soaks the feathers, too high and the sun melts the wax.)*

**Passive: The Middle Course.** Between 15 and 50 studs of altitude he takes 15% less damage from projectiles and recovers stamina 50% faster. A Meltdown that lands in water shortens the wingless time by 2 s, and the first move he casts after his wings regrow is Hot whatever his Heat. *(Story: His father's advice to fly between sea and sun, and the sea that caught him when he fell.)*

**M1:** Four wing-edge cuts on the ground; airborne, three spinning feather-blade slashes and a downward wing-slap that spikes the target 10 studs.

- **Z: Leap from the Cretan Cliff** (aoe, tier 2, 7 s, 45 studs). *Father and son strapping on the new wings and leaping from the cliffs of Crete into open air.*
  - Tap: Spring 45 studs straight up in a spiral of hot wind; enemies within 12 studs of takeoff take tier 2 and are carried 15 studs up with you (the kit's air combo starter). Cast in the air, it becomes a 35-stud wing-burst toward your aim that buffets anyone it passes (tier 2, knockback 10 studs).
  - Hold: Crouch for 0.8 s, then rocket 90 studs up: the takeoff gust hits an 18-stud ring (tier 3) and you gain 25 Heat at once.
  - CC: launch 15 studs; air version knockback 10 studs. Counter: The crouch and the ring of dust telegraph the launch: step out of 12 studs. Fight him under roofs, where he can't climb.
  - Looks like: A corkscrew of sun-gold air and drifting white feathers; wax wings flare open with a gull's cry and a rushing whoosh.
- **X: Wax Softened by His Thumb** (projectile, tier 3, 9 s, 65 studs). *While Daedalus worked on the wings, young Icarus played beside him, softening the yellow wax with his thumb.*
  - Tap: Flick a ball of molten wax 65 studs (it arcs down from altitude): tier 3, and the target is Sealed as it hardens around their feet (root 1.0 s). Hot: it splashes 12 studs and the root lasts 1.5 s.
  - Hold: Knead a big glob for up to 1 s and drop it straight below you: a 16-stud splash (tier 4 if dropped from 50+ studs, else tier 3), root 1.2 s, and Sealed targets' next dash goes 50% shorter.
  - CC: root 1.0 s (root 1.5 s when Hot); hold: root 1.2 s. Counter: The wax is a lobbed arc: sidestep late. Cleanses free you; under a roof he has no angle to drop it.
  - Looks like: A glowing honey-yellow wax drop with a thumbprint swirl; it splats into a golden crust that cracks as it sets.
- **C: Neither Sea Nor Sun** (aoe, tier 3, 12 s, 50 studs). *Daedalus' warning to keep between the waves and the sun, and the sea spray that would weigh the feathers down.*
  - Tap: Vent up to 60 Heat as a scalding ring of steam around you (20 studs): tier 3 (tier 4 if you vented 50+), knockback 15 studs, and you take 25% less damage for 3 s. Heat drops by what you vented.
  - Hold: Skim the sea: dive to 6 studs and race 50 studs low along the ground, wingtips cutting a wake of spray. Enemies you pass take tier 3, are slowed 30% for 2 s and have their burns put out, and you cool 80 Heat.
  - CC: knockback 15 studs; hold: 30% slow for 2 s. Counter: The vent is short-ranged: stay 20 studs away when he glows. He is low and in reach during the skim; hit him there.
  - Looks like: A white ring of steam bursts off his wings with a kettle shriek; the skim leaves a sea-blue spray wake full of loose feathers.
- **V: Drawn to the Open Sky** (aoe, tier 4, 18 s, 70 studs). *Thrilled by flying, Icarus abandoned his guide and soared higher and higher toward the sun.*
  - Tap: Corkscrew 70 studs up; the sun answers through you, driving a 22-stud-wide pillar of sunlight onto the ground below for 1.5 s after a 0.8 s gold ground marker: tier 4 (tier 5 when Hot), knockdown, and +35 Heat.
  - Hold: Keep climbing for up to 1 s, to 110 studs: the pillar widens to 32 studs and strikes twice (tier 5 total when Hot), but the climb adds 60 Heat, so a Meltdown is close.
  - CC: knockdown 1 s. Counter: Leave the 22-stud gold marker within 0.8 s. The climb often tips him toward 100 Heat: bait it, then punish the Meltdown.
  - Looks like: A white-gold sunbeam slams down with a choir swell after the ground ring glows amber; his wings drip glowing wax.
- **F: The Wax Gives Way** (buff, tier 5, 95 s, 60 studs). *The climax of the legend: closest to the sun, the wax melted, the feathers scattered, and Icarus fell into the sea.*
  - Tap: After a 1 s telegraph (a sun halo flares behind him), Heat locks at 100 without melting for 8 s: every move is Hot and sheds molten drips. Then the wings come apart: he falls toward an aimed point up to 60 studs away, steering as he drops, and crashes in a 45-stud meteor impact. Tier 5 total, capped at 60% of a same-level player's max HP. He is wingless for 4 s after.
  - Hold: Let go at once and skip the glory phase: he falls immediately and the crash grows to 55 studs.
  - CC: 1.3 s stun at the impact's center, knockback 25 studs at the edge. Counter: During the 8 s glory phase he is lit up through walls: hide under roofs. A red ring marks the crash 1 s before impact; then punish him while he is wingless.
  - Looks like: His wings blaze white, then feathers peel away in a spiral as he plunges as a sun-orange comet; the impact sprays sea-blue light and floating feathers.

**Awakening: The Boy Who Touched the Sun.** His wings become molten gold that never fully sets, trailing light. Heat caps at 150 and moves are Hot from 40 Heat; the Meltdown crash grows to 35 studs (tier 4) and wingless time drops to 3 s. Leap from the Cretan Cliff gains a second charge; Wax Softened by His Thumb splashes 16 studs; Drawn to the Open Sky drops two pillars; The Wax Gives Way's glory phase lasts 11 s. *(Story: The one instant in the legend when Icarus flew higher than anyone ever had.)*

**Combo:** Z (launch 15 studs) > airborne M1 x3 (spike) > X (root) > V at 50+ Heat > C tap to vent before the Meltdown.

## The Big Bad Wolf (Fable, Form)

*He is the wolf of two tales. To the three little pigs he said 'then I'll huff, and I'll puff, and I'll blow your house in,' flattening the houses of straw and sticks before failing at the brick one and trying its chimney. On the path through the woods he sent Little Red Riding Hood off to pick flowers, ran ahead to her grandmother's cottage and lay in the old woman's bed in her nightcap: 'What big teeth you have!' 'All the better to eat you with!'*

Nothing they hide behind survives your breath: blow away the shield, then the guard, then the wall, and eat whoever is left standing in the open.

**Signature: Huff, Puff, Blow It Down.** He banks up to 3 Huffs (frosty puffs at his muzzle): holding Z inhales them (1 per 0.4 s) and every 3rd M1 hit banks 1. Each Blow move spends all banked Huff for its houses: 1 Straw strips shields and damage absorbs and blows away projectiles; 2 Sticks also breaks guard (0.8 s stagger on a blocker) and cancels counters and stances; 3 Bricks also topples constructs, walls, cover and summons (400% damage to them) and knocks the target down. *(Story: The three houses he blew at, straw, sticks and bricks, each tougher than the last.)*

**Passive: Grandmother's Nightcap.** After 6 s without dealing or taking damage, he wears the grandmother's nightcap and shawl: enemies see a frail old woman with no name tag. While disguised he banks a Huff every 2 s, and his first Blow out of disguise counts as 3 Huff. *(Story: The wolf waiting in grandmother's bed, dressed in her clothes.)*

**M1:** Three raking claw swipes and a snapping lunge that carries him 6 studs; every 3rd landed hit banks a Huff.

- **Z: I'll Huff** (aoe, tier 2, 6 s, 30 studs). *'Then I'll huff': the great breath the wolf drew in at each little pig's door.*
  - Tap: (Blow) Snap out a short gust in a 30-stud cone (tier 2, knockback 12 studs) that spends banked Huff for its houses. With 0 Huff it still blows away projectiles in the cone.
  - Hold: Inhale for up to 1.2 s, banking 1 Huff per 0.4 s: enemies in a 25-stud cone are dragged 8 studs toward him and enemy projectiles in it are swallowed. Release to blow the gust at once (tier 3 at 3 Huff).
  - CC: knockback 12 studs; hold: pull 8 studs; Sticks: 0.8 s stagger on blockers. Counter: The chest swell is the tell: close in during the inhale and hit him to stop the bank. Spread out so one gust can't strip everyone.
  - Looks like: His chest swells as frosty white breath streams in; the gust whips straw and splinters across the screen with a roaring whoosh.
- **X: Down the Chimney** (dash, tier 3, 10 s, 40 studs). *Unable to blow the brick house down, the wolf climbed onto its roof and came down the chimney, straight into the pigs' boiling pot.*
  - Tap: (Blow) Bound up out of sight and drop straight down onto ONE enemy within 40 studs (a soot ring marks them for 0.6 s). He lands inside their shield, construct or cover and ignores their block: tier 3 and a 0.8 s pin, plus his banked Huff's houses. With no target in range he drops on the aimed point instead, as a 40-stud leap.
  - Hold: The third pig's trick turned around: he lands on the target with a boiling pot and kicks it over at their feet, leaving a 10-stud scalding puddle for 3 s (tier 4 total with the pin; 25% slow inside).
  - CC: 0.8 s stun (pinned); hold: 25% slow in the scald. Counter: The soot ring gives 0.6 s: hit him with any move as he drops and he lands in his own boiling pot instead (no damage to you; he is scalded and stunned 0.6 s). Or sidestep out of the ring.
  - Looks like: A storm-grey shape vanishes upward in a puff of chimney soot, then plunges in a thin column of sparks; the pot hisses in a cloud of white steam.
- **C: Little Pig, Let Me Come In** (aoe, tier 3, 14 s, 50 studs). *'Little pig, little pig, let me come in!' and, refused, the gale that flattened the straw house and then the house of sticks.*
  - Tap: (Blow) Blow a hurricane down a 50-stud lane, 18 studs wide: tier 3 (tier 4 at 3 Huff), knockback 15/25/40 studs by Huff spent. With Bricks, every construct, wall and summon on the lane is flattened and enemies behind cover are blown out of it.
  - Hold: Puff steadily for up to 3 s in a 40-stud cone, spending 1 Huff per second: enemies are pushed 10 studs per second, shields in the cone can't regenerate, and the last second blows at full force.
  - CC: knockback 15-40 studs; Bricks: knockdown 1 s. Counter: Watch his puffs: at 3 he is about to flatten your cover, so leave it. Dodge sideways out of the lane; a heavy hit stops the hold.
  - Looks like: A swirling grey-white storm shaped like a giant wolf's breath, full of straw, sticks and brick dust; roofs flap away in the wind.
- **V: All the Better to Eat You With** (grab, tier 4, 18 s, 25 studs). *Red Riding Hood at grandmother's bedside: 'What big eyes... what big ears... what big teeth!' before the wolf sprang.*
  - Tap: The nightcap flies off; a 0.6 s growl telegraph, then a 25-stud shadow-jaw lunge. A caught enemy is swallowed whole for 1.2 s (untargetable, tier 4 over the swallow), then spat out 30 studs. With Sticks banked, the lunge can't be blocked.
  - Hold: Lie in grandmother's bed: crouch disguised for up to 3 s; the first enemy who comes within 15 studs triggers the lunge at +30% damage, and they are spat out at your feet instead (knockdown 1 s).
  - CC: swallowed: 1.2 s stun, spat out 30 studs; hold: knockdown 1 s. Counter: The 0.6 s growl and the 'what big teeth' line warn you: sidestep or hit him first, since grabs lose to attacks. Don't walk up to an old woman standing alone.
  - Looks like: A rose shawl flutters away and a huge shadowy wolf's head with amber eyes snaps shut; the spit-out bursts in ash-grey sparks.
- **F: Then I'll Blow Your House In** (transform, tier 5, 90 s, 70 studs). *The full threat at the pigs' doors: huff, puff, and the houses blown away one after another.*
  - Tap: After a 1.2 s howl (enemies within 20 studs flinch), become a 26-stud Great Wolf for 16 s and blow three escalating breaths over 2 s: Straw (35-stud cone, strips every shield), Sticks (50-stud cone, guard break), Bricks (70-stud cone, flattens all cover, constructs and summons). For the rest of the form Huff stays at 3 and M1 becomes 15-stud claw sweeps. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.4 s knockdown from the Bricks breath; knockback 20-40 studs. Counter: Get out of his facing line during the 1.2 s howl, or stand behind something he already blew down. The breaths all go one way: circle behind him.
  - Looks like: A towering storm-grey wolf in a tattered rose shawl; each breath is bigger, carrying straw, then sticks, then whole bricks in a roaring white gale.

**Awakening: The Wolf Who Blew Down Brick.** His fur bristles with brick dust and his eyes burn like hearth embers. He banks up to 4 Huff; the 4th, Stone, makes any Blow unblockable and pierces invulnerable shields. I'll Huff inhales across 35 studs; Down the Chimney can chain a second drop within 2 s; All the Better to Eat You With swallows two targets at once; Then I'll Blow Your House In adds a fourth breath. *(Story: The one house the wolf never could blow down, the brick one, finally falling.)*

**Combo:** M1 x3 (bank 1) > Z hold (bank to 3) > C tap (Bricks: cover gone, knockdown) > X (drop on them) > V.

## The Monkey King (Fable, Valor)

*Born from a stone egg on the Mountain of Flowers and Fruit, Sun Wukong learned seventy-two transformations and a cloud somersault that crosses 108,000 li, and took from the Dragon King's sea palace the iron pillar that had fixed the depth of the ocean: a gold-banded staff that grows or shrinks at his word and hides behind his ear as a needle. Crowned Great Sage Equal to Heaven, he ate the peaches of immortality and scattered Heaven's armies, until he bet the Buddha he could leap out of his palm, flew to five pillars at the end of the world, wrote his name on one, and learned they were the Buddha's fingers.*

One staff, every size: flick a needle across the map, then grow it into a pillar that flattens a whole army, laughing on your cloud the whole time.

**Signature: The Ruyi Staff.** Every move has three sizes, set by how long you hold it. Tap: Needle (fastest cast, 60% size, pierces, that cast's cooldown -25%). Hold 0.4 s: Staff (normal size). Hold 1 s: Pillar (2.5x length and area, +1 tier up to the slot's max, knocks down, but 0.4 s slower and its golden shadow telegraphs the hit). The staff's bands glow brighter as it grows. *(Story: The As-You-Will Gold-Banded Staff, which shrinks to a needle or swells to a pillar at Wukong's word.)*

**Passive: The Cloud Somersault.** His double jump is a cloud somersault: a 30-stud flip in any direction, once per airtime (3 s recharge). Any move cast within 1 s of landing a somersault grows one size for free (Needle becomes Staff, Staff becomes Pillar) with no extra charge time. *(Story: The somersault cloud technique he learned from his master, one flip crossing 108,000 li.)*

**M1:** Five whirling staff strikes that lengthen with each hit (6 to 14 studs); the 5th plants the staff and he swings around it in a flying kick.

- **Z: The Needle Behind His Ear** (projectile, tier 2, 6 s, 90 studs). *Wukong keeps the shrunken staff as a sewing needle tucked behind his ear and plucks it out to fight.*
  - Tap: (Needle) Flick the needle from behind your ear: a 90-stud golden streak that pierces up to 3 enemies (tier 2) and zips back to your hand.
  - Hold: (Pillar at 1 s) Throw it and let it grow in flight: it lands as a 40-stud iron pillar that topples along your aim (0.7 s golden shadow): tier 3, knockdown.
  - CC: none on tap; hold: knockdown 0.8 s. Counter: The needle flies in a straight line: strafe it. The pillar's shadow shows where it falls 0.7 s early.
  - Looks like: A needle-thin gold glint with a bright ping; the pillar swells with crimson bands and falls with a temple-bell boom.
- **X: The Sea-Stilling Pillar** (aoe, tier 3, 9 s, 40 studs). *The staff was the iron pillar that fixed the depth of the Eastern Sea; when Wukong pulled it free, the Dragon King's whole palace shook.*
  - Tap: (Needle) Stab the staff into the ground and it shoots up under a target up to 40 studs away as a thin spike: tier 3, launch 15 studs (the kit's combo starter).
  - Hold: (Staff, then Pillar at 1 s) The pillar erupts 20 studs wide under the target in a ring of sea-spray: tier 4, launch 25 studs, and it smashes any construct it rises through.
  - CC: launch 15 studs; hold: launch 25 studs. Counter: A small gold ripple marks the spot under you: dash off it. The Pillar version takes 1 s to grow; punish the charge.
  - Looks like: Ocean-blue water bursts around a rising gold-banded iron column, with a distant dragon's roar on the Pillar version.
- **C: A Mouthful of Plucked Hairs** (summon, tier 3, 14 s, 30 studs). *In battle Wukong plucks a handful of hairs, chews them, spits them out with a cry of 'Change!', and they become an army of little monkeys.*
  - Tap: (Needle) Spit a cloud of 30 thumb-sized monkeys armed with needle staves; they pile onto the nearest enemy within 30 studs and jab for 2 s: tier 3 total, interrupting channels, and the weight of them slows the target 40%.
  - Hold: (Pillar at 1 s) Spit a hundred monkeys into a whirling 20-stud cloud around yourself for 3 s: it blocks enemy projectiles from outside and jabs every enemy inside (tier 3 total).
  - CC: 40% slow for 2 s; channels interrupted. Counter: Any area hit scatters the swarm at once. The cloud only blocks shots: walk through it and fight him point-blank.
  - Looks like: Golden hairs puff into a chattering swarm of tiny peach-faced monkeys; the hold is a spinning gold ring of them, staves flashing.
- **V: A Hundred Thousand Heavenly Soldiers** (aoe, tier 4, 18 s, 70 studs). *When Heaven sent a hundred thousand celestial soldiers to arrest him, Wukong grew his staff huge and swept them off the clouds.*
  - Tap: (Needle) Spin a needle-thin staff around you in a 30-stud whirl that hits 3 times (tier 4 total) and deflects projectiles for 0.8 s.
  - Hold: (Pillar at 1 s) Grow the staff to 70 studs and sweep a 180-degree arc in front of you over 1.2 s, shown first as a golden arc on the ground: tier 5, knockdown, knockback 30 studs, and every construct in the arc is flattened.
  - CC: knockback 15 studs on tap; hold: knockdown 1 s, knockback 30 studs. Counter: The Pillar sweep covers 180 degrees: get behind him or above it. The tap is short-ranged; fight him from 30+ studs.
  - Looks like: A blurring gold ring of staff light on tap; the Pillar sweep is a colossal crimson-banded staff dragging clouds behind it, with a thunderous laugh.
- **F: The Great Sage Was Here** (aoe, tier 5, 90 s, 80 studs). *Betting he could leap out of the Buddha's palm, Wukong somersaulted to five pillars at the end of the world and wrote 'The Great Sage Equal to Heaven was here' on one.*
  - Tap: Somersault high into the sky (1 s, untargetable) and mark up to 5 enemies within 80 studs with glowing gold calligraphy as the five pillars (1.2 s telegraph). Then the staff grows to the height of heaven and slams down on each pillar in turn, 0.4 s apart, in 25-stud impacts. Tier 5 total, capped at 60% of a same-level player's max HP.
  - Hold: Write on a single enemy: all five slams fall on them in one 35-stud column (still capped).
  - CC: 1.2 s stun per target (once each). Counter: The calligraphy gives 1.2 s: dash out of the 25-stud circle. He is in the open sky while writing; ranged fire still reaches him.
  - Looks like: Gold brushstrokes write the Great Sage's title above each target; a staff as wide as a tower crashes down from the clouds with temple-bell booms and peach petals.

**Awakening: Victorious Fighting Buddha.** He wears the phoenix-feather cap, golden chain mail and cloud-walking boots he took from the Dragon Kings, and the staff's bands blaze. Pillar size charges in 0.6 s, and a fourth size, Heaven Pillar (hold 1.6 s), reaches 4x length. The Needle Behind His Ear passes back through enemies a second time; A Mouthful of Plucked Hairs swarms two targets; The Great Sage Was Here marks 7 pillars. *(Story: The title Wukong earns at the end of the journey, his rebellion finally turned to glory.)*

**Combo:** M1 x4 > X tap (launch) > double-jump somersault > Z (free Staff size) > V hold (Pillar sweep) > C tap.

## The Boy Who Cried Wolf (Fable, Valor)

*A bored shepherd boy watching the village flock cried 'Wolf! Wolf!' for fun, and the villagers ran up the hill with sticks to find no wolf and a laughing boy. He fooled them again. Then a wolf truly came out of the forest; he cried with all his might, but no one believed him and no one came, and the wolf scattered the flock.*

Every cry is a bluff they have to call: two fakes, then a real one, unless you're lying, and by the time they know which, the wolf already has them.

**Signature: Wolf! Wolf!.** Every cry summons a wolf that is Fake or Real, in a fixed cycle of Fake, Fake, Real shown to everyone as a tally of 3 notches over his head. Fakes look identical and lunge, then burst into wool: harmless, but they taunt (enemies' lock-on and auto-aim snap to them for 1.5 s) and linger 8 s, snarling. Real wolves bite for full damage. He can Lie (tap Block while crying) to flip the next wolf's truth without the tally showing it. *(Story: The boy's false alarms, and the one real wolf that nobody believed in.)*

**Passive: No One Believes a Liar.** Each Lie adds 1 Doubt for 20 s (max 3): his Real wolves deal +12% damage per Doubt. But at 3 Doubt his next cry fails silently, no wolf comes at all, and Doubt resets. The Villagers Come Running weakens with every Doubt. *(Story: The moral of the fable: a liar is not believed, even when he tells the truth.)*

**M1:** Three sweeping crook swings and a two-handed crook hook that yanks the target 5 studs toward him, shedding tufts of fleece-light.

- **Z: Cry from the Hilltop** (summon, tier 3, 6 s, 70 studs). *The boy standing on the hillside above the village, shouting 'Wolf! Wolf!' at the top of his lungs.*
  - Tap: Cry at a point up to 70 studs away: the next wolf in the cycle bursts out of the grass and lunges at the nearest enemy within 15 studs. Real: tier 3 bite and a 0.6 s stun. Fake: no damage, a 1.5 s taunt, and it lingers 8 s.
  - Hold: Run down to the village: sprint 40 studs in 0.8 s, crying, with the cycle's wolf racing at your heels; it lunges at the first enemy within 10 studs of your path.
  - CC: Real: 0.6 s stun; Fake: taunt 1.5 s. Counter: Count his notches: the third cry is Real unless he lied. Fakes burst on any hit, so poke the wolf before it reaches you.
  - Looks like: A red howl-burst marker with a shout ring; the wolf is a crimson-edged shadow, and fakes pop into white wool with a bleat.
- **X: The Villagers Come Running** (summon, tier 4, 10 s, 50 studs). *Each time he cried, the villagers dropped their work and came running up the hill with sticks and pitchforks.*
  - Tap: Spectral villagers rush in from the rim of a 30-stud circle around a point up to 50 studs away and converge on its center over 0.6 s: tier 4 at 0 Doubt, a 0.8 s stun at the center, others pulled 10 studs inward. At 1-2 Doubt it drops to tier 3; at 3 Doubt only one old villager comes (tier 2, no stun).
  - Hold: The villagers search the hill: lanterns sweep a 40-stud circle around you for 4 s, revealing anything hidden, disguised or invisible inside, and the first enemy revealed is struck by their sticks (tier 3).
  - CC: 0.8 s stun at the center, pull 10 studs. Counter: Make him lie: at high Doubt the crowd shrinks to nothing. Trampled grass marks the circle for 0.4 s; step out of the middle.
  - Looks like: Translucent farmers with lanterns, sticks and pitchforks pour over the rise with a shout; their glow dims with every Doubt.
- **C: This Time It's Real** (trap, tier 3, 13 s, 20 studs). *The day the wolf truly came, the boy's cry was the truth at last.*
  - Tap: Every lingering Fake wolf turns Real at once and lunges at the nearest enemy within 20 studs: tier 3 per bite (max 2 bites on one target, tier 4 total), 0.4 s stun per bite. The cycle then resets to Fake, Fake, Real.
  - Hold: Only joking: every Real wolf on the field vanishes in a 12-stud wool burst (blind 1 s); he gains 30% speed for 3 s and refunds 3 s of Cry from the Hilltop's cooldown.
  - CC: 0.4 s stun per bite; hold: blind 1 s. Counter: Kill lingering fakes (one hit each) before he cashes them in. Never stand near three snarling fakes.
  - Looks like: Wool fakes flash crimson and grow fangs on a howling chord; the hold pops them into a white fleece cloud and a boy's cackle.
- **V: The Wolf Scatters the Flock** (summon, tier 4, 18 s, 60 studs). *The wolf finally leapt out of the forest into the flock, sending the sheep scattering across the hillside.*
  - Tap: Cry three times in one breath: three wolves (the next three in the cycle, lies included) charge a 30-stud zone up to 60 studs away from three sides over 1 s. The Real one deals tier 4, launches 12 studs and stuns 0.8 s; each Fake taunts and lingers. A flock of ghost sheep bursts out of the zone, shoving enemies 10 studs.
  - Hold: (needs 1+ Doubt) Spend all Doubt: every wolf in the pack is Real (tier 3 per bite, max 2 on one target, tier 5 total), and Doubt resets to 0.
  - CC: Real: 0.8 s stun and launch 12 studs; shove 10 studs; Fakes taunt 1.5 s. Counter: Read the tally: only one of the three is Real unless he lied. The zone is marked for 1 s; leave it on the side the sheep run.
  - Looks like: Three red-eyed wolves streak in on dust trails as a white flock bolts outward bleating; only the Real wolf's fangs flash, on contact.
- **F: Nobody Came** (summon, tier 5, 90 s, 60 studs). *The end of the fable: the wolf was real, the boy cried until his voice broke, and nobody came.*
  - Tap: After a 1.2 s cry that turns the sky warning-red over 60 studs, a truck-sized alpha wolf bursts from the hillside: always Real, ignoring the cycle, and every lingering Fake turns Real too. For 8 s the alpha hunts up to 4 enemies, and inside the red sky no enemy can be healed, shielded or revived by allies: nobody comes. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.4 s stun on the alpha's first bite on each target; no heals or shields from allies for enemies inside for 8 s. Counter: Leave the 60-stud red sky to be healed again. The alpha bites one target at a time and has 25% of his max HP: group up and burst it down.
  - Looks like: A crimson dusk sweeps the field; the alpha is a towering smoke-grey wolf with ember eyes, and the villager silhouettes at the edge turn their backs.

**Awakening: The Warning Heard.** The boy stands in a beacon of red firelight with a battered horn at his hip. His tally shows the truth to allies, and only every second Lie adds Doubt. Cry from the Hilltop holds 2 charges; The Villagers Come Running ignores the first 2 Doubt; This Time It's Real reaches Fakes within 40 studs; Nobody Came's alpha hunts 6 enemies for 10 s. *(Story: The fable's lesson finally learned: a true warning, believed at last.)*

**Combo:** M1 x3 (crook yank) > Z (Real on the third cry: 0.6 s stun) > X tap (0.8 s stun) > C tap (cash in lingering Fakes) > V.

## Baba Yaga (Fable, Element)

*Baba Yaga, the bony-legged witch of the Russian forest, flies in a mortar steering with a pestle, sweeps away her tracks with a broom and lives in a hut on chicken legs behind a fence of bones crowned with glowing skulls. When Vasilisa came to her for fire, the witch set her impossible chores: sweep the yard, cook the supper, sort the mildewed grain and pick the poppy seeds out of the dirt, or be eaten. Vasilisa finished them all, and Baba Yaga kept her word, sending her home with a skull lantern whose burning eyes turned her cruel stepfamily to ash.*

You set the rules of the fight: every curse is a test, and whoever breaks your chore learns why the woods are afraid of you.

**Signature: Do My Chores.** Her moves hang a chore over the target, shown as an icon with a countdown: Sweep the Yard (keep moving), Sort the Poppy Seeds (stand still), Mind the Stove (don't dash), Ask No Questions (don't use a move). Breaking it brings her curse at once: a witchfire burst (tier 2) plus the chore's own penalty, and the target is Cursed (green skull) for 8 s. Keeping it to the end earns a small gift: 4% max HP healed and 10% speed for 2 s. A new chore replaces the old one after a 0.5 s grace. *(Story: The impossible chores the witch set Vasilisa, with death for failure and a reward for success.)*

**Passive: Bony Leg.** Element body: M1s from players without Iron Will pass through her as bone dust. Her curses last 30% longer, and she sees every Cursed enemy within 80 studs through walls, as a green scent trail. *(Story: 'Fie, fie, I smell a Russian soul': the witch who sniffs out anyone who enters her woods.)*

**M1:** Three heavy pestle bonks that puff green bone dust and a broom sweep that shoves 8 studs.

- **Z: Mortar, Pestle and Broom** (dash, tier 2, 7 s, 35 studs). *Baba Yaga flying through the forest in her mortar, driving it with the pestle and sweeping away her tracks with the broom.*
  - Tap: Hop into the mortar and lurch 35 studs; the pestle bonks the first enemy you pass (tier 2) and hangs Sweep the Yard on them: keep moving for 3 s. Standing still for 0.5 s breaks it: curse plus root 1.5 s.
  - Hold: Fly the mortar for up to 4 s (1.6x sprint, up to 25 studs high); the broom sweeps a dust trail that hangs Sweep the Yard on every enemy who walks through it.
  - CC: Sweep the Yard broken: root 1.5 s. Counter: Keep moving and you earn the gift instead. The tap lurch is short and straight: sidestep the pestle.
  - Looks like: A battered wooden mortar trailing green witchfire and a birch broom whisking pale dust; creaking wood and a cackle.
- **X: Three Pairs of Hands** (aoe, tier 3, 10 s, 40 studs). *When Vasilisa finished sorting, three pairs of disembodied hands appeared at the witch's word to grind the grain and press the poppy seeds.*
  - Tap: Fling a sieve of poppy seeds and dirt in a 30-stud cone (tier 3): enemies hit get Sort the Poppy Seeds: stand still for 1.5 s. Moving breaks it: curse plus root 1.5 s. Either way, they stay put.
  - Hold: Three pairs of pale hands burst from the ground in a 16-stud circle up to 40 studs away and press down: tier 3 (tier 4 on a Cursed target) and a 0.8 s stun.
  - CC: Sort the Poppy Seeds broken: root 1.5 s; hold: 0.8 s stun. Counter: Standing still for 1.5 s earns the gift and costs only time. The hands rise for 0.5 s first: leave their circle.
  - Looks like: A grey spray of seeds and dirt; the hands are birch-white with green-glowing nails, gripping like a vice.
- **C: The Skull Lantern** (projectile, tier 3, 13 s, 50 studs). *The skull on a stick that Baba Yaga gave Vasilisa, whose burning eyes stared at her cruel stepfamily until they were ash.*
  - Tap: Raise the skull lantern: its eyes fire a burning stare at every Cursed enemy within 50 studs (tier 3 each, tier 4 if they broke 2+ chores in the last 8 s), spending their Curse. Enemies who kept their chores are untouched.
  - Hold: Plant the skull on a bone stake for 6 s: it watches a 30-stud circle, and any enemy who breaks a chore inside is struck at once (+1 tier on their curse).
  - CC: none. Counter: Keep your chores and the lantern can't touch you. The beams need clear sight: break line of sight, or smash the planted skull with one strong hit.
  - Looks like: A grinning skull on a birch staff fires twin humming green-white eye beams; the struck burn away in green motes of ash.
- **V: Little Hut, Turn Around** (summon, tier 4, 18 s, 50 studs). *'Little hut, little hut, turn your back to the forest and your front to me': the hut on chicken legs obeying the old words.*
  - Tap: The hut leaps in on chicken legs and lands on a point up to 50 studs away (0.8 s three-toed shadow): a 22-stud stomp (tier 4, knockback 20 studs). It turns its front to her and stays 5 s as cover, kicking any enemy who comes within 12 studs and hanging Mind the Stove on them: don't dash for 4 s (broken: curse plus 1.0 s stun).
  - Hold: The hut squats on the point and turns in place for 4 s: a 25-stud ring of stamping legs (tier 5 total to anyone who stays inside), and everyone in the ring gets Ask No Questions: don't use a move for 3 s (broken: curse, and that move's cooldown grows 3 s).
  - CC: knockback 20 studs; Mind the Stove broken: 1.0 s stun. Counter: Leave the three-toed shadow in 0.8 s. Walk, don't dash, past the hut; leave the squat ring instead of tanking it.
  - Looks like: A log hut with a smoking chimney and clapping shutters on huge scaly yellow chicken legs; every stamp throws out a bone-white shockwave.
- **F: My Bright Day, My Red Sun, My Dark Night** (zone, tier 5, 90 s, 70 studs). *The three riders Baba Yaga called her servants: the white horseman her bright day, the red her red sun, the black her dark night.*
  - Tap: After a 1.2 s telegraph (the bone fence rises in a 70-stud ring of skull lanterns), three trampling riders gallop through. White Day hangs Ask No Questions on everyone; 2 s later Red Sun charges in fire, detonating every Cursed enemy; 2 s later Black Night brings 4 s of darkness (enemy sight 15 studs) in which every broken chore curses twice. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: darkness 4 s (enemy sight 15 studs); chore penalties up to root 1.5 s or 1.0 s stun. Counter: Keep every chore and the riders mostly pass you by. Walk out of the fence ring before Black Night falls; light and fire push the dark back.
  - Looks like: A white rider on a white horse in dawn light, a red rider wreathed in sunfire, a black rider dragging night behind him; the fence skulls' eyes blaze green.

**Awakening: The Bone Mother.** She grows tall and gaunt in a cloak of birch bark, iron teeth gleaming, the hut always pacing behind her. A target can carry two chores at once, and gifts drop to a 2% heal. Mortar, Pestle and Broom flies for 6 s; Three Pairs of Hands also hangs Sort the Poppy Seeds; Little Hut, Turn Around stomps twice; My Bright Day, My Red Sun, My Dark Night lasts 3 s longer. *(Story: Baba Yaga in her full power as the forest's ancient mistress, the one who decides who goes home.)*

**Combo:** Z tap (Sweep the Yard: keep moving) > X tap (switched to Sort the Poppy Seeds: stop within 0.5 s or be cursed) > C tap (the skull stares down the Cursed) > V tap.

## The Snow Queen (Fable, Element)

*A wicked troll made a mirror that shrank everything good and magnified everything ugly, and it shattered into billions of splinters across the world. One splinter pierced little Kai's eye and another his heart, which turned to ice, so he scorned his friend Gerda and hitched his sled to the great white sleigh of the Snow Queen, who kissed him until he no longer felt the cold and forgot his home. In her palace of drifted snow, on a frozen lake she called the Mirror of Reason, he tried to spell the word Eternity with pieces of ice, until Gerda's warm tears melted the splinter out of his heart.*

You fight with a broken mirror: lodge splinters in their eyes and hearts until they can't trust what they see or feel, then shatter it all at once.

**Signature: The Troll Mirror's Splinters.** Her hits lodge splinters. Eye splinters (max 3): each makes that target alone see one false mirror image of her that copies her moves without effect. Heart splinters (max 3): each slows the target's movement and attacks 10% and drains 1% of their max HP per second into her frost shield. She can Shatter splinters (burst damage; 3 heart splinters freeze the target solid) or Pull them out (they fly back through enemies and reload her). Splinters fade after 10 s. *(Story: The troll mirror's splinters: the one in Kai's eye made him see the world falsely, the one in his heart turned it to ice.)*

**Passive: The Second Kiss.** Element body: M1s from players without Iron Will pass through her as drifting snow. Once every 20 s, her first M1 on an enemy carrying 3 heart splinters is a kiss on the brow: for 4 s they forget their moves (their hotbar icons and cooldown timers vanish, though the moves still work), and their heart splinters last 10 s longer. *(Story: The Snow Queen's kisses: the first took away Kai's cold, the second made him forget Gerda and his home.)*

**M1:** Four flicks of mirror-glass at 14 studs that chime like a cracked bell; the 4th lodges an eye splinter.

- **Z: A Splinter in the Eye** (projectile, tier 2, 5 s, 80 studs). *The first sliver of the troll mirror flying into Kai's eye as he looked at the picture book.*
  - Tap: Flick a single troll-mirror sliver 80 studs, fast and straight: tier 2 and an eye splinter. The target's false image appears at once and mirrors your next move from a different spot.
  - Hold: Charge a heavier shard for 0.6 s: it flies 60 studs, pierces every enemy in its path (tier 3) and lodges a heart splinter in each instead.
  - CC: heart splinter: 10% slow per splinter. Counter: Strafe the thin sliver or hide behind cover. False images make no sound: only the real Queen's moves chime.
  - Looks like: A thin silver sliver with a prismatic glint and a glass ping; a struck heart flashes pale blue with a frosted crack.
- **X: The Great White Sleigh** (dash, tier 3, 10 s, 50 studs). *Kai tied his little sled to the Snow Queen's great white sleigh in the town square, and she drove him away into the snow.*
  - Tap: Glide 50 studs on the white sleigh, steering; the first enemy you pass is hitched behind it, dragged the rest of the way and tossed: tier 3, a heart splinter and a 0.8 s stun as they tumble.
  - Hold: Throw a frost tether at an enemy within 30 studs and tow them behind your glide for up to 3 s (tier 3 over the tow, a heart splinter per second); a dash by them or a hit on you snaps it.
  - CC: 0.8 s stun; hold: towed up to 3 s (a dash breaks it). Counter: Step off the sleigh's path or dash the tether loose. A heavy hit on her during the glide breaks the sleigh.
  - Looks like: A swan-shaped sleigh of white ice on violet aurora runners, ringing with tiny bells; the tether is a braid of frost.
- **C: It Slipped and Shattered** (aoe, tier 3, 13 s, 60 studs). *The troll's pupils carried the mirror up toward heaven to mock the angels, until it slipped from their hands and burst into billions of splinters.*
  - Tap: Shatter every splinter in enemies within 60 studs. Eye splinters flash (tier 1 each, blind 0.5 s, false images vanish); heart splinters crack (tier 1 each), and 3 heart splinters freeze the target solid for 1.0 s. A target holding 5+ splinters takes tier 4.
  - Hold: Pull every splinter out of enemies within 60 studs: they stream back to her, hitting everyone between (tier 3 total), heal her 3% max HP each, and her next Z fires one sliver per splinter pulled (max 6).
  - CC: frozen: 1.0 s stun at 3 heart splinters; blind 0.5 s. Counter: Splinters fade after 10 s: back off and wait them out. Fire and heat melt heart splinters early. Never sit at 3 heart splinters.
  - Looks like: Every lodged splinter glows, then bursts into violet-silver glitter with a crash of breaking glass; on Pull, a storm of silver needles streams into her hand.
- **V: The Word Was Eternity** (aoe, tier 4, 18 s, 70 studs). *In the Snow Queen's palace Kai pushed jagged pieces of ice about the frozen lake, trying to spell the word Eternity that would set him free.*
  - Tap: The eight ice letters of E-T-E-R-N-I-T-Y erupt one after another down a 70-stud line (0.8 s frost-crack telegraph), each a jagged spike: tier 4 total, launch 10 studs, a heart splinter per letter that hits. When the last letter rises, the whole word flashes and freezes anyone carrying 3+ splinters for 1.2 s.
  - Hold: Raise the letters around yourself instead: they orbit once in a 20-stud ring over 2 s, hitting each enemy up to twice (tier 5 total on a target with 3+ splinters, else tier 4) and lodging eye splinters.
  - CC: launch 10 studs; frozen: 1.2 s stun at 3+ splinters. Counter: The frost crack shows the line 0.8 s early: step off it. Shed splinters before the word completes, or melt a letter with fire to leave a gap.
  - Looks like: Translucent blue ice glyphs with aurora light inside grind up from the ground like puzzle pieces and lock into the word with a deep chime.
- **F: A Hundred Halls of Drifted Snow** (zone, tier 5, 90 s, 70 studs). *The Snow Queen's palace of more than a hundred halls of drifted snow, lit by the northern lights and guarded by living snowflakes, and the third kiss she told Kai she would never give.*
  - Tap: After a 1.2 s aurora flare, her palace rises in a 70-stud ring of drifted-snow walls for 10 s. Inside, every enemy gains a heart splinter each second (max 3), living snowflakes shaped like bears, hedgehogs and snakes burst from the drifts, and Shatter has no cooldown. Recast or wait: she glides to the enemy with the most splinters for the Third Kiss. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: Third Kiss: 1.5 s stun (frozen); heart splinters slow up to 30%. Counter: The drifts are soft: walk out through any wall (30% slow while crossing). Fire melts drifts and splinters; stay under 3 splinters and the kiss finds someone else.
  - Looks like: Shimmering snow walls lit green and violet by the aurora; snowflake beasts glitter like cut crystal; the kiss leaves a frost rose on the brow.

**Awakening: Queen of the Mirror of Reason.** She stands taller in a gown of cracked lake-ice under a crown of frozen aurora. Eye and heart splinters stack to 5 and last 15 s. A Splinter in the Eye fires three slivers in a fan; The Great White Sleigh hitches two enemies; It Slipped and Shattered spreads each freeze to enemies within 10 studs; A Hundred Halls of Drifted Snow grants a second Third Kiss. *(Story: The Snow Queen enthroned on the frozen lake she called the Mirror of Reason, the only true mirror in the world.)*

**Combo:** M1 x4 (eye splinter) > Z hold (heart splinter) > X tap (sleigh drag, heart splinter, 0.8 s stun) > V (word completes: frozen) > C tap (Shatter).

## The Headless Horseman (Fable, Form)

*In the drowsy valley of Sleepy Hollow, folk told of the ghost of a Hessian trooper whose head was carried off by a cannonball, who rides out from the churchyard each night in search of it and must be back before daybreak. On a dark road home from a party, the schoolmaster Ichabod Crane met a huge rider on a black horse with his head carried on the pommel of his saddle. Ichabod raced for the church bridge, where the ghost was said to vanish, but the Horseman rose in his stirrups and hurled his head at him; next morning they found only Ichabod's hat and a shattered pumpkin.*

Your head is your best weapon and your best scout: hurl it, watch through its burning eyes, and come thundering out of the dark to wherever it lies.

**Signature: The Detached Head.** His burning pumpkin head is a separate object. Thrown or placed, it stays up to 12 s: he sees from it (a second view on his screen; enemies within 30 studs of it are revealed to him), and moves marked From the Head strike from where it lies. Recall pulls it home, scorching enemies between (tier 1). It has 15% of his max HP; broken, it regrows in 8 s. He can't cross running water: rivers, streams and water zones stop him and his horse (bridges only), and a head that lands in water goes out and returns. *(Story: The Horseman hurling his head at Ichabod, and the old belief that a ghost can't cross running water, which is why Ichabod ran for the bridge.)*

**Passive: The Hessian's Black Charger.** He always rides his huge black horse: 1.3x sprint, 18-stud vaults, and no head hitbox (headshots do nothing). A hit of tier 4 or more throws him from the saddle for 3 s, fighting on foot at normal speed. While his head is away, lock-on slides off him after 0.5 s. *(Story: Irving's rider of large dimensions on a black horse of powerful frame, his head nowhere on his shoulders.)*

**M1:** Four sweeping saber cuts from the saddle (14 studs) and a rearing hoof stamp that knocks back 8 studs.

- **Z: Hurled from the Stirrups** (projectile, tier 3, 7 s, 80 studs). *At the church bridge the Horseman rose in his stirrups and hurled his head at Ichabod Crane.*
  - Tap: Hurl the head in a long arc up to 80 studs: a 12-stud burst of pumpkin fire (tier 3, burn 2 s), and the head stays where it lands, burning, as your eye on the field.
  - Hold: Bowl it along the ground instead: it rolls up to 60 studs, bouncing through up to 3 enemies (tier 2 each), and stops wherever you release.
  - CC: none; burn 2 s. Counter: Watch the shadow and step out. Smash the landed head (15% of his HP) to blind him for 8 s, or stand in running water where it goes out.
  - Looks like: A grinning jack-o'-lantern with green fire in its eyes arcs on a thin ghostly trail; its shadow marks the landing the whole way.
- **X: Gallop for the Church Bridge** (dash, tier 3, 9 s, 50 studs). *Ichabod's terrified flight through the dark woods, the Horseman gaining on him at every stride, until the schoolmaster reached the church bridge over the brook.*
  - Tap: Mark one enemy within 50 studs; for up to 4 s the charger hunts them at 1.3x sprint, gaining 10% speed per 10 studs they open up or per dash they use (max +60%). The catch (within 6 studs) is a passing saber cut: tier 3 (tier 4 at max speed), knockdown 0.8 s. If they cross running water, the chase breaks at the bank. Riding over his head scoops it up.
  - Hold: Rear and vault 30 studs over walls, gaps and enemies, landing light with no impact; if his head lies within 30 studs of the landing, it flies back to him.
  - CC: knockdown 0.8 s on the catch. Counter: Cross running water to break the chase, or stand your ground: he only speeds up while you flee, so turning to fight meets him at base speed and lets you hit first.
  - Looks like: A green lantern-glow hangs over the hunted target; the black charger's hoofbeats quicken and its mane flares brighter as it gains, the saber flashing orange on the catch.
- **C: Something Huge in the Gloom** (aoe, tier 3, 12 s, 40 studs). *By the dark brook Ichabod made out something huge, black and towering, standing where moments before there had been nothing.*
  - Tap: (From the Head) The head flares into a towering shadow-rider for an instant: a 20-stud ring of green fire around the head (tier 3), and Terror: enemies hit bolt 8 studs away from the head, feared for 0.8 s.
  - Hold: (From the Head) Vanish into the dark and burst out of the head's position in a 40-stud charge toward your aim (tier 4, knockdown 0.8 s), reuniting with the head at the end.
  - CC: feared 0.8 s (bolt 8 studs away from the head); hold: knockdown 0.8 s. Counter: No head, no move: break the head or keep it in water. The pumpkin's eyes flash white 0.4 s before it erupts.
  - Looks like: A towering black rider silhouette rears out of the pumpkin's glow with a ghostly neigh as green fire spills along the ground.
- **V: The Shattered Pumpkin** (aoe, tier 4, 18 s, 40 studs). *The morning after the chase, all that was found by the brook was Ichabod's hat and a shattered pumpkin.*
  - Tap: (From the Head) The head swells and glows white-hot for 1 s, then shatters in a 30-stud blast of burning pumpkin shards: tier 4 (tier 5 if he is within 20 studs, head and body together), knockback 20 studs. A new head regrows on his shoulders at once.
  - Hold: Grab the head and gallop 40 studs, then hurl it point-blank at the end of the charge: it shatters on impact in a 25-stud blast (tier 4, 1.0 s stun on the direct hit).
  - CC: knockback 20 studs; hold: 1.0 s stun on the direct hit. Counter: The white-hot swell gives you 1 s: get 30 studs from the head, or break it first to cancel the blast.
  - Looks like: Orange light cracks through the pumpkin's skin, then it bursts into a fan of glowing rind and ember seeds with a hollow boom.
- **F: Every Night He Rides** (transform, tier 5, 95 s, 90 studs). *The heart of the legend: every night the Horseman rides out from the churchyard searching the Hollow for his head, racing to be back before daybreak.*
  - Tap: After a 1.2 s cannon boom, horse and rider fuse into a 24-stud Galloping Hessian in green fire for 16 s: +40% max HP, 18-stud saber arcs; his head regrows the moment it's thrown (Z has no cooldown; up to 3 heads burn at once). Recast for Back Before Daybreak: a 90-stud gallop through every head in turn, each exploding 25 studs wide. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.4 s stun on the first blast; knockback 20 studs per blast. Counter: Smash the heads: each one gone is one blast fewer. Stand across running water. The final gallop follows the heads in order: get off that line.
  - Looks like: A giant black horse with a burning green mane under a headless trooper in a tattered Hessian coat; pumpkin heads light the field like lanterns.

**Awakening: The Rider Without a Name.** A blazing skull flickers inside the pumpkin, and his black horse leaves green fire in its hoofprints for 3 s. He keeps 2 heads that can both lie on the field; the head's sight reaches 45 studs and regrows in 5 s. Hurled from the Stirrups bounces once before stopping; Gallop for the Church Bridge's chase survives one water crossing on a phantom bridge; The Shattered Pumpkin leaves a 6 s fire field; Every Night He Rides lasts 20 s. *(Story: The Horseman whole for one moment: the unburied trooper Sleepy Hollow never named.)*

**Combo:** Z (head lands behind them) > X tap (chase them down: knockdown, scooping the head) > Z again > C tap (Terror sends them fleeing) > V tap (shatter).

## The Pied Piper (Fable, Element)

*In 1284 the town of Hamelin was overrun with rats, and a stranger in a coat of many colours promised to rid it of them for a fee. He played his pipe, every rat poured out of the houses after him, and he led them into the River Weser, where they drowned. The town refused to pay, so on the day of Saints John and Paul he came back dressed as a huntsman, played a new tune, and the children of Hamelin followed him out of the gate into the Koppen hill, which opened and closed behind them.*

You play the fight like a song: hit your moves on the beat, string them into melodies, and everything that hears you, rats and rivals alike, follows where the music leads.

**Signature: The Tune.** A visible metronome pulses every 0.75 s (his pipe and a ring under him flash; everyone can see it). Moves cast within 0.12 s of a beat are In Tune: +30% damage, and they lure (enemies hit are drawn 5 studs toward him). Each In Tune cast adds a note to his Melody (max 4, shown on a staff over his head); an off-beat cast drops them all. Some moves spend the Melody. A hard stun or an explosion on him skips the tune for 2 beats. *(Story: The piper's tune, which no rat and no child could keep from following.)*

**Passive: The Unpaid Fee.** Element body: M1s from players without Iron Will pass through him as a scatter of notes. Every 10% of his max HP an enemy deals to him hangs a Debt coin over them (max 3). His next In Tune move on a debtor collects: +20% damage and 4% max HP healed per coin. *(Story: Hamelin's broken promise, the fee the mayor refused to pay, and the price the town paid for it later.)*

**M1:** Three quick pipe-staff jabs and a shrill whistled note fired 25 studs; on-beat M1s ring brighter but add no notes.

- **Z: Three Shrill Notes** (projectile, tier 2, 5 s, 70 studs). *Before the piper had blown three notes, the rats came tumbling out of every house in Hamelin.*
  - Tap: Fire one shrill note-dart 70 studs (tier 2). In Tune, the note calls the rats: they boil up under the target and drag them 10 studs toward you.
  - Hold: Pipe three notes on the next three beats at one target within 70 studs: each on-beat note deals tier 1 and calls rats; landing all three adds 3 notes to the Melody and drags the target 18 studs (tier 3 total).
  - CC: pull 10 studs (In Tune); hold: pull up to 18 studs. Counter: The beat is public: sidestep on the pulse. A hard stun or an explosion on him skips his tune for 2 beats.
  - Looks like: Bright golden note glyphs streak out with a piercing trill; grey ghost rats swarm up from the cracks and tug at the target's feet.
- **X: The Children Followed, Skipping** (aoe, tier 3, 10 s, 25 studs). *At the piper's second tune the children of Hamelin came running out, skipping and dancing after him.*
  - Tap: Play a jig in a 25-stud cone: tier 3 and a 0.6 s stagger (the kit's combo starter). Enemies hit are In Step for 3 s: they can only start attacks and dashes on his beat (anything else waits for the next pulse), and they drift 2 studs toward him each beat.
  - Hold: Walk backward playing for up to 3 beats: each beat drags In Step enemies within 25 studs 5 studs after you, and the last beat ends in a stamping note (tier 4 total, 1.0 s stun).
  - CC: 0.6 s stagger, In Step 3 s; hold: 1.0 s stun. Counter: Stay out of the 25-stud cone; In Step only delays you to the next beat (0.75 s at most). A hard stun on him ends the hold.
  - Looks like: A swirl of red and yellow ribbons and dancing note-lights; In Step enemies carry a faint golden metronome over their heads.
- **C: Down into the Weser** (aoe, tier 3, 12 s, 60 studs). *The piper waded into the River Weser still playing, and the rats followed him in and drowned.*
  - Tap: Spend the Melody: rats boil out of the ground 50 studs ahead and flood back to him in a 16-stud-wide tide over 1.5 s, carrying enemies caught in it up to 20 studs toward him; at his feet the tide plunges into a splash of the Weser (12-stud burst, tier 3, tier 4 with 3+ notes, knockback 15 studs).
  - Hold: Ride the rats: a carpet of rats carries him 60 studs along your aim at double speed over 2 s (his mobility), biting enemies he passes (tier 3 total); each note spent adds 15 studs.
  - CC: carried up to 20 studs toward him; knockback 15 studs. Counter: Step sideways out of the 16-stud band before it reaches you; walking out at an angle beats the tide.
  - Looks like: A grey wave of ghost rats with glowing eyes and golden notes pours back toward him and dives into a splash of blue river water.
- **V: The Door in the Koppen Hill** (trap, tier 4, 18 s, 45 studs). *The Koppen hill outside Hamelin opened like a door; the piper and the children went in, and it closed behind them for ever.*
  - Tap: A stone door opens in the ground or a wall up to 45 studs away and plays for one beat, drawing enemies within 20 studs toward it at 10 studs per second; on the next beat it grinds shut: tier 4 (tier 5 In Tune) and a 1.0 s stun to anyone within 8 studs, and everyone else in range is thrown 15 studs.
  - Hold: Keep the door open for up to 3 beats: each beat widens the pull by 6 studs, and the slam spends the Melody for +1 tier (max tier 5).
  - CC: pull 10 studs/s; 1.0 s stun. Counter: Walk straight away from the door during its beat; walking out resists half the pull. The arch shows one beat before it slams.
  - Looks like: A carved stone arch splits open glowing with warm gold light and a far-off melody, then grinds shut with a boom.
- **F: The Day of Saints John and Paul** (zone, tier 5, 95 s, 70 studs). *The piper's return to Hamelin on the day of Saints John and Paul, dressed as a huntsman, playing the tune that led the town's children away.*
  - Tap: After a 1.2 s telegraph (he changes into a huntsman's green coat and strange red hat), he plays for 8 s, walking at half speed: the beat quickens to 0.5 s, every enemy within 70 studs is In Step and drawn 4 studs closer per beat, and his on-beat moves cost no cooldown. A final 40-stud shockwave collects every Debt coin. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: In Step 8 s; drawn 4 studs per beat; final note: 1.5 s stun. Counter: Loud weapons and hard stuns skip his tune and cut the pull. Walk directly away (half resistance) to stay outside 40 studs at the final note.
  - Looks like: A huntsman in green and a red hat plays a golden pipe as rats pour from every crack; the beat ring floods the screen in red and yellow.

**Awakening: The Piper Who Was Never Paid.** His motley coat swirls with living colour and a crowd of ghost rats trails him like a cape. His Melody holds 6 notes and the In Tune window widens to 0.18 s. Three Shrill Notes calls rats on every hit, beat or not; Down into the Weser opens two rivers in a V; The Door in the Koppen Hill opens two doors at once; The Day of Saints John and Paul lasts 11 s. *(Story: The piper as Hamelin has remembered him for seven hundred years: the stranger in pied clothes who always collects.)*

**Combo:** Z on the beat (pull) > X on the beat (In Step) > M1 x2 > C tap on the beat (3 notes: tier 4) > V on the beat.

## Rip Van Winkle (Fable, Element)

*Rip Van Winkle, a good-natured idler of a Dutch village below the Catskill Mountains, wandered into the hills with his gun and his dog to escape his wife's scolding. Helping a strange little man carry a keg up a ravine, he found a silent company in old Dutch clothes playing ninepins, the balls rolling like thunder through the peaks, drank from their flagon and fell asleep. He woke with his gun rusted to pieces and a beard a foot long, and came down to a village where twenty years had passed: King George on the inn sign had become General Washington, and no one knew him.*

Time works for you: every hit puts years on them, every buff they cast withers early, and one nap of yours ages the whole fight.

**Signature: Twenty Years Pass.** His hits age what they touch. Enemies gain Years (max 20): each Year slows their attacks and casts by 1.5% (30% at 20); Years fade 2 per second after 4 s without a hit. Buffs, shields, summons and constructs his moves hit lose 50% of their remaining duration. An enemy at 20 Years is Grey-Bearded: their next dash goes half as far. He can doze (C) while the world ages around him. *(Story: Rip's sleep of twenty years, after which everything he knew had grown old, changed or gone.)*

**Passive: Thunder in the Catskills.** Element body: M1s from players without Iron Will pass through him as drifting mountain mist. Every 10 s in combat, thunder rolls and one of Hendrick Hudson's ghostly crew bowls a ninepin ball from 60 studs out at the enemy with the most Years: tier 1, a 0.4 s topple and +4 Years. *(Story: The old saying in the village that summer thunder in the Catskills is Hudson's crew at their ninepins.)*

**M1:** Three heavy bonks with a rusted fowling piece and a stock-butt shove; each hit adds 2 Years.

- **Z: Thunder Down the Hollow** (projectile, tier 2, 6 s, 70 studs). *In the mountain hollow the strange company bowled their ninepins, and every roll echoed through the Catskills like thunder.*
  - Tap: Bowl a thundering ball 70 studs along the ground: tier 2 and +4 Years on the first enemy, who topples into anyone within 10 studs (tier 1, +4 Years and a 0.5 s knockdown each).
  - Hold: Spin the ball so it hooks back toward you after 50 studs, passing twice: tier 3 total, +6 Years per pass, and any construct, summon or shield it rolls through loses 50% of its remaining duration on each pass.
  - CC: knockdown 0.5 s. Counter: It rolls along the ground: jump it. Spread out so one topple can't chain through your team.
  - Looks like: A heavy dark wooden ball crackling with gold lightning rolls out with a thunderclap; struck enemies flash grey-silver as the years settle on them.
- **X: The Stranger's Keg** (projectile, tier 3, 10 s, 50 studs). *A short, square stranger in antique Dutch clothes asked Rip to help him carry a heavy keg of liquor up the mountain ravine.*
  - Tap: Heave the keg 50 studs: it bursts in a 14-stud splash of Hollands (tier 3, +6 Years), and drenched enemies nod off for a 0.8 s stun (the kit's combo starter).
  - Hold: Shoulder the keg and scramble 40 studs up or along any slope or wall (his mobility), then slam it down where you stop: a 16-stud splash (tier 3, +6 Years, 0.8 s stun).
  - CC: 0.8 s stun. Counter: The keg lobs slowly: move off its landing shadow. He can't attack while carrying it; hit him during the scramble.
  - Looks like: An iron-hooped wooden keg tumbles end over end and bursts in amber spray with drowsy golden bubbles and a hiccup of thunder.
- **C: Asleep in the Glen** (zone, tier 3, 14 s, 50 studs). *Rip drank deep from the flagon, his eyes swam, and he fell into a sleep on the green knoll that lasted twenty years.*
  - Tap: Doze for 1.2 s (he takes 50% less damage but can't act) while the world ages in a 35-stud radius: every enemy gains 12 Years, every enemy buff, shield, summon and construct loses 10 s of duration, and his own cooldowns tick 4 s. He wakes with a stretch that bursts a 15-stud mist ring (tier 3).
  - Hold: Sleep up to 3 s: the radius grows to 50 studs and each extra second adds 4 Years and 5 s of aging. Any hit of tier 3 or more wakes him early and ends the aging.
  - CC: none (Years slow attacks up to 30%). Counter: He is asleep and open: hit him hard to wake him. Keep your summons and shields out of the radius, or recast them after.
  - Looks like: Rip slumps snoring on a mossy knoll as seasons flicker across the zone in amber and white, leaves falling and saplings sprouting around him.
- **V: Hudson's Crew at Ninepins** (aoe, tier 4, 18 s, 70 studs). *The silent company of Hendrick Hudson's Half Moon crew, grave faces and long pipes, bowling in their amphitheater among the peaks.*
  - Tap: A spectral mountain hollow forms around a 40-stud zone up to 60 studs away (1 s amber ground marker), and Hudson's crew bowls nine thundering balls across it from its rim over 2 s: tier 4 total, +2 Years and a 0.4 s topple per hit (max 4 hits on one target). Grey-Bearded enemies take +1 tier.
  - Hold: The captain bowls one giant ball down a 70-stud lane, 16 studs wide: tier 5 to Grey-Bearded enemies (tier 4 to others), knockdown 1 s and +10 Years.
  - CC: 0.4 s topple per hit; hold: knockdown 1 s. Counter: The marker gives 1 s: leave the hollow. Let your Years fade (4 s without a hit) before he casts it.
  - Looks like: Ghostly sailors in doublets and high-crowned hats line the rocky rim; huge balls roll with thunder and gold lightning, and nine giant pins crash down.
- **F: The Sign Over the Inn** (zone, tier 5, 95 s, 70 studs). *Rip came down the mountain to a village twenty years older, where the inn sign's King George had been repainted as General Washington and no one knew his name.*
  - Tap: After a 1.2 s roll of thunder, Rip lies down and twenty years pass in a 70-stud circle over 3 s (asleep, taking 60% less damage): brambles grow up, every enemy rises to 20 Years, and every enemy buff, shield, summon and construct inside expires. He wakes in a thunderclap that hits every enemy inside, then deals +25% for 8 s. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.2 s stun from the thunderclap; Years slow attacks 30%. Counter: Leave the circle during the thunder roll, or deal 20% of his max HP while he sleeps to wake him and stop the aging where it is. Recast your buffs after he wakes.
  - Looks like: The ground grows over in time-lapse, grass, brambles and saplings, while an inn signboard repaints itself; Rip snores under a long white beard, then the sky cracks with gold thunder.

**Awakening: Patriarch of the Village.** Rip appears with a waist-long silver beard, a pipe trailing amber smoke and a ghostly crowd of listeners. Years cap at 30 and fade only after 6 s; every cooldown a Grey-Bearded enemy starts runs 1 s longer. Thunder Down the Hollow bowls three balls in a spread; Asleep in the Glen reaches 45 studs on tap; Hudson's Crew at Ninepins bowls twelve balls; The Sign Over the Inn lasts 4 s longer. *(Story: Rip's ending: an old man on the bench at the inn door, telling his tale to every newcomer until it became the village's own legend.)*

**Combo:** M1 x3 > X tap (0.8 s stun, +6 Years) > Z (topple chain) > C tap (+12 Years: Grey-Bearded) > V.

## The Kitsune (Fable, Form)

*A fox spirit grows a new tail with each century of life, and at nine tails her fur turns gold and her power rivals the heavens. The greatest of them, the nine-tailed Tamamo-no-Mae, became the most beautiful and learned lady at the imperial court and shone with her own light when a wind blew out the lamps, until a court diviner unmasked her as a fox and she fled to the plain of Nasu. Warriors hunted her down there, and her spirit sank into the Killing Stone, a rock so poisonous it killed anything that touched it.*

Every hit grows another tail and another foxfire until your power is a halo of blue flames, and then the true golden fox comes out.

**Signature: Nine Tails.** Every 2 hits she lands grow a tail (max 9): each tail adds +3% damage and stores one foxfire wisp orbiting her (some moves spend wisps; spending them never removes tails). A hit of tier 4 or more, or any stun, on her costs 2 tails and their wisps. Tails fade 1 per 8 s out of combat. At 9 tails the full Nine-Tailed form (F) opens. *(Story: The fox who earns a tail with each century of life and becomes a golden nine-tailed fox at a thousand years.)*

**Passive: Kitsunetsuki.** Fox possession: her 3rd hit on the same enemy within 4 s possesses them for 3 s: their next dash goes half as far and veers 4 studs toward her, and their screen edges glow foxfire blue. Each possession also grows a tail at once. *(Story: Kitsunetsuki, the old belief that a fox spirit can slip into a person and lead them astray.)*

**M1:** Four quick paper-fan swipes trailing blue foxfire; the 4th sends a tail-whip of fire 12 studs.

- **Z: The Star Ball** (projectile, tier 2, 6 s, 55 studs). *The hoshi no tama, the glowing pearl a kitsune keeps her power in; whoever takes it from her can command her.*
  - Tap: Throw your star ball 55 studs: it hits (tier 2) and returns, hitting again on the way back, and each hit counts toward tails. If an enemy strikes the ball mid-flight, it drops for 3 s and you lose 1 tail unless you pick it up first.
  - Hold: Spin it on a foxfire thread in a 14-stud orbit around you for 2 s: up to 3 hits per enemy (tier 3 total); spend up to 2 wisps to add 1 hit each.
  - CC: none. Counter: Hit the ball out of the air to drop it and cost her a tail. It returns along the same line: don't stand on it.
  - Looks like: A glowing white pearl wrapped in blue foxfire, chiming as it spins and leaving ribbons of pearl light.
- **X: The Lamps Go Out** (aoe, tier 3, 10 s, 30 studs). *At an imperial banquet a sudden wind blew out every lamp, and Tamamo-no-Mae shone in the darkness with a light from her own body.*
  - Tap: A gust snuffs the lights around you, then you blaze: a 20-stud radiant nova (tier 3) that dazzles everyone hit for a 0.8 s stun (the kit's combo starter). Each stored wisp widens it 2 studs (max 30).
  - Hold: Darken a 30-stud area for up to 1 s first (enemies inside see only 10 studs for 2 s), then blaze for tier 4 and a 1.0 s stun.
  - CC: 0.8 s stun (dazzled); hold: 1.0 s stun. Counter: The snuffing gust is the tell (0.3 s): get out of 20 studs. It's short-ranged; keep your distance and poke.
  - Looks like: Every nearby light gutters out in a gust, then she glows pearl-white in a gold aura with a soft bell chord before flaring.
- **C: Rain from a Clear Sky** (zone, tier 3, 13 s, 60 studs). *Kitsune no yomeiri, the fox's wedding: rain falling from a sunny sky, and the lines of foxfire lanterns seen at night as the wedding procession passes.*
  - Tap: Spend all stored wisps: they line up as a wedding procession of lanterns along a 60-stud path you aim, under a sun shower, and burst one after another, each 10 studs wide: tier 3 (tier 4 with 6+ wisps), and every hit grows tails again.
  - Hold: Walk the procession: follow the lantern line at double speed for 2 s, veiled in rain (lock-on can't hold you), and the lanterns burst behind you.
  - CC: none. Counter: The lantern line is visible: step off it before they pop. Strip her tails with a big hit first and she has few lanterns to spend.
  - Looks like: Sunlit rain falls in glittering threads as a line of vermilion paper lanterns with blue fox-flames floats along the ground, each popping like a firecracker.
- **V: The Killing Stone** (zone, tier 4, 18 s, 50 studs). *Slain on the plain of Nasu, Tamamo-no-Mae became the Sessho-seki, the Killing Stone that poisons anything that touches it.*
  - Tap: Call the stone down on a point up to 50 studs away (1 s shadow): a 20-stud impact (tier 4, knockdown). It then sits for 6 s breathing poison in an 18-stud circle (tier 1 per second), and anyone who touches the stone takes tier 2 and is thrown back 12 studs.
  - Hold: Split the stone as it lands: five shards fly out across 40 studs, each a 10-stud poison vent for 4 s; spending 5+ wisps makes the impact tier 5.
  - CC: knockdown 1 s; knockback 12 studs on touching the stone. Counter: Leave the shadow within 1 s and stay out of the poison; it does nothing to anyone 18 studs away.
  - Looks like: A huge black volcanic rock bound with a frayed straw shrine rope crashes down; sulphur-yellow and violet haze curls around it.
- **F: Golden Fur, White Face** (transform, tier 5, 90 s, 60 studs). *Unmasked at court, Tamamo-no-Mae revealed her true shape, the white-faced, golden-furred nine-tailed fox, and fled across the plain of Nasu.*
  - Tap: Needs 9 tails. After a 1 s foxfire spin, become a 30-stud golden nine-tailed fox for 15 s: +40% max HP, 16-stud tail sweeps, a wisp regrows every 2 s. Each tail is a charge of Flight Across Nasu: recast to bound 25 studs into a 12-stud blast; the 9th bound erupts 45 studs wide. Each 2 tails lost cost 2 s. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.4 s stun on the 9th bound's eruption. Counter: Big hits strip tails and shorten the form: save your heaviest move for it. She crouches before each bound; dodge the 9th.
  - Looks like: A towering golden fox with a white mask-like face and nine tails of blue fire fanned like a halo; every bound bursts in vermilion and blue.

**Awakening: Tenko, the Heavenly Fox.** Her fur stays gold even outside the full form and her tails shed starlight. Above 5 tails every hit grows a tail, and a big hit costs only 1 tail. The Star Ball can't be knocked down; The Lamps Go Out blazes twice; Rain from a Clear Sky lays two lantern lines in a V; Golden Fur, White Face opens at 7 tails and lasts 20 s. *(Story: A fox who lives a thousand years becomes a tenko, a celestial fox of golden fur in the service of heaven.)*

**Combo:** M1 x3 (possession) > Z (out and back) > X tap (0.8 s stun) > V tap > C tap (spend the wisps).

## The Little Match Girl (Fable, Element)

*On the last evening of the year, a poor girl walked barefoot through the snow selling matches no one would buy. Huddled in a corner between two houses, she struck them one by one to warm her hands, and each flame showed her a vision: a great iron stove, a table where a roast goose leapt from its dish and waddled toward her, a Christmas tree whose thousands of candles rose up and became stars. When a match brought her kind grandmother, she struck the whole bundle to keep her there, and her grandmother took her up in her arms into brightness, where there was no cold and no fear.*

You are small, cold and running out of light, and every match you strike burns brighter than the last, until the final one calls someone who loves you.

**Signature: The Last Matches.** She carries a box of 20 matches. Z strikes 1, X 2, C 3, V 4, and F the whole bundle. The fewer left, the brighter each burns: Ember (20-14) normal; Flame (13-7) +20% damage and area; Blaze (6-1) +45% damage and area, burns last twice as long. Striking the last match calls Grandmother for 5 s (she absorbs 30% of incoming damage and heals the girl 3% max HP per second, once per 60 s), then the box refills to 20. Out of combat it refills 1 match per 1.5 s. *(Story: The girl striking match after match, each flame brighter, until the last ones brought her grandmother.)*

**Passive: Barefoot in the Snow.** Element body: M1s from players without Iron Will pass through her in a flicker of sparks. Snow and ice never slow her, and every match she strikes warms her: 1% max HP healed per match. *(Story: She had lost her slippers in the snow and lit the matches only to warm her frozen hands.)*

**M1:** Four quick flicks of spark from her fingertips (14 studs); the 4th sets the target smouldering for 2 s. M1s strike no matches.

- **Z: Struck Against the Wall** (projectile, tier 2, 5 s, 35 studs). *She drew a match, struck it against the wall and it blazed up; earlier, dodging two carriages racing down the street, she had lost her slippers.*
  - Tap: (1 match) Strike a match along the nearest surface: the scrape races forward as a 35-stud fuse of sparks along the ground (tier 2, burn 3 s), climbing any wall it reaches.
  - Hold: (1 match) Dart between the carriages: two spectral coaches thunder past on either side as you run 30 studs forward through the gap, trampling enemies near your path (tier 2, knockback 10 studs).
  - CC: burn 3 s; hold: knockback 10 studs. Counter: The fuse runs along the ground: jump it. Her dart runs straight between the two coaches; wait for her at the end.
  - Looks like: A scarlet match-head flare with a crisp scratch, a spark fuse racing along the ground; the coaches are ghostly black carriages with gold lamps.
- **X: The Great Iron Stove** (aoe, tier 3, 10 s, 40 studs). *The first match showed her a great iron stove with shining brass feet, so warm she stretched out her feet to it, and then it vanished.*
  - Tap: (2 matches) A vision of the iron stove appears in front of her and its door bangs open: a 25-stud cone of heat (tier 3) that launches enemies 12 studs (the kit's combo starter).
  - Hold: (3 matches) Set the stove on a point up to 40 studs away for 3 s: it heals her 3% max HP per second within 12 studs and scorches enemies beside it; then, as in the tale, it vanishes in a 20-stud implosion of heat (tier 4) that pulls enemies 8 studs inward.
  - CC: launch 12 studs; hold: pull 8 studs. Counter: The stove appears before the door opens: step out of the cone. Stand on the planted stove to deny her heal and leave before it vanishes.
  - Looks like: A black iron stove with shining brass knobs forms out of snow-light and its door opens on a gold-red roar; it vanishes in a soft white puff.
- **C: The Goose with Knife and Fork** (summon, tier 3, 12 s, 60 studs). *The second match showed a feast; the roast goose leapt from its dish and waddled across the floor toward her, knife and fork still in it.*
  - Tap: (3 matches) A glowing roast goose hops off its dish at a point up to 60 studs away and waddles straight toward her, trampling every enemy on the line (tier 3, tier 4 at Blaze, knockdown 0.6 s). When it reaches her it bursts into the feast: she heals 1% max HP per match missing from the box.
  - Hold: (3 matches) The goose waddles in a 15-stud circle around her for 3 s, and its knife and fork fly out at anyone who comes close (tier 3 total, knockdown 0.6 s each).
  - CC: knockdown 0.6 s. Counter: Its path toward her is fixed: step off the line, or break the goose (one hit) before it reaches her to deny the heal.
  - Looks like: A golden-brown goose of warm light, apples and prunes tumbling out, knife and fork bobbing in it as it waddles and honks.
- **V: Candles That Became Stars** (aoe, tier 4, 18 s, 50 studs). *The third match lit a Christmas tree of thousands of candles that rose up until they were stars, and one fell in a long streak: a soul going up to the sky, her grandmother used to say.*
  - Tap: (4 matches) A towering candlelit tree rises at a point up to 50 studs away (1 s gold marker); its candles lift into the sky as stars and fall across a 40-stud area over 2 s (tier 4, tier 5 at Blaze), and the last, brightest star falls on the lowest-health enemy inside.
  - Hold: (4 matches) Ride the falling star: streak 50 studs along your aim in a trail of fire (tier 4 to everything on the line), landing in a 15-stud burst.
  - CC: 0.8 s stun from the last star. Counter: Leave the 40-stud marker in time. The last star seeks the weakest enemy inside: heal up or step out first.
  - Looks like: A fir tree hung with thousands of tiny gold candles; the flames drift up into white stars that fall back in streaks of light with a soft bell.
- **F: The Whole Bundle at Once** (aoe, tier 5, 100 s, 70 studs). *To keep her grandmother from vanishing, the girl struck the whole bundle of matches, and her grandmother lifted her up into the brightness where there is no cold.*
  - Tap: After a 1.2 s hush as the snow stops, she strikes every match left (at least 1): a nova of light 30 studs wide + 2 per match (max 70), with her Brightness bonus. Grandmother appears and lifts her 25 studs up for 6 s: she flies, heals 4% max HP per second and rains starlight on enemies below. The box then refills. Tier 5 total, capped at 60% of a same-level player's max HP.
  - CC: 1.3 s stun at the nova's center. Counter: Leave the nova's radius during the 1.2 s hush. During the flight she is in the open: shoot her down, or take cover from the starlight.
  - Looks like: Snow hangs frozen in the air, then a sunrise-gold nova blooms from her cupped hands; a tall, gentle grandmother of white light lifts her up in a shawl of stars.

**Awakening: No Cold, No Hunger, No Fear.** She glows with a soft dawn light, snow melting where she steps, a halo of match flames over her head. Her box holds 25, Blaze starts at 8 matches left, and Grandmother stays 8 s. Struck Against the Wall fires two spark fuses; The Great Iron Stove heals allies too; Candles That Became Stars drops twice as many stars; The Whole Bundle at Once flies for 9 s. *(Story: The end of the tale: carried up by her grandmother to where there is no cold, no hunger and no fear.)*

**Combo:** M1 x3 > X tap (launch) > Z (spark fuse) > C tap (goose tramples) > V at Blaze > the last match calls Grandmother.

## King Arthur (Fable, Valor)

*A boy named Arthur drew a sword from a stone and anvil that no knight could move, and so proved he was the rightful king. The Lady of the Lake gave him Excalibur, a hand in white samite raising it from the water, and at Camelot he seated his knights at a Round Table with no head, so none sat above another, before they rode out on the Quest for the Holy Grail. When his last battle was done, the sword was thrown back to the lake, a hand caught it and brandished it three times, and Arthur was carried to Avalon to sleep until he is needed again.*

Pull the sword from the stone, fill every seat at your table with friends or ghostly knights, and call the Lady's arm out of the lake to swing Excalibur for you.

**Signature: The Round Table.** Twelve seats glow around Arthur's HUD. Every ally within 35 studs is Sworn and takes a seat: Sworn allies take 10% less damage, and each filled seat gives Arthur +2.5% damage (max +30% at 12). When no ally is Sworn, spectral knights take the empty seats instead, one every 3 s in combat (max 6: Kay, Gawain, Lancelot, Percival, Bedivere, Galahad), fading 8 s after combat. Four of his moves call on every filled seat. *(Story: Merlin's Round Table had no head and no foot so every knight sat as an equal, and each knight's name appeared on his seat in letters of gold.)*

**Passive: Worth Ten Swords.** Burns, poisons and other damage over time deal 40% less to Arthur and to Sworn allies within 15 studs. Once every 45 s, a hit that would drop him below 25% health leaves him at 25% instead, behind a scabbard ward worth 12% of his max health for 3 s. *(Story: Merlin told Arthur the scabbard was worth ten of the sword, because while he wore it no wound could harm him.)*

**M1:** Four Excalibur cuts at 10 studs trailing gold light and lake mist; the 4th is a two-handed crosscut that knocks back 6 studs and, with no ally near, seats a spectral knight at once.

- **Z: Rightwise King Born** (dash, tier 2, 7 s, 55 studs). *The sword in the stone and anvil, lettered 'Whoso pulleth out this sword of this stone and anvil is rightwise king born', which only the boy Arthur could draw.*
  - Tap: Arthur hurls Excalibur 35 studs; a stone and anvil burst up around it, knocking enemies within 8 studs back 8 studs. Press Z within 4 s to fly to the stone (his mobility) and draw the sword in a rising cut (12-stud arc, pops enemies 6 studs up). As he draws it, every Sworn ally within 35 studs gains a 6%-max-health shield for 4 s.
  - Hold: Charge up to 1 s to throw it 55 studs; the stone is larger (14-stud burst, tier 3), and while the sword stands in it (4 s) enemies within 10 studs are slowed 30%, straining at the hilt like the barons who failed.
  - CC: knockback 8 studs; launch 6 studs on the draw; 30% slow near the held stone. Counter: The stone shows where he will land for up to 4 s: stand beside it and hit him as he arrives, or step out of the 12-stud arc. The thrown sword flies straight, so sidestep it.
  - Looks like: A spinning gold blade with a mist trail, a grey stone and black anvil bursting up in a ring of gold letters, and a bright ringing note as the sword comes free.
- **X: Kneel, Rise a Knight** (aoe, tier 3, 9 s, 30 studs). *Arthur made knights by laying his sword on their shoulders, and the rebel kings who first refused him were brought to kneel and swear to him.*
  - Tap: Two flat-of-the-blade strikes, left shoulder then right, in a 12-stud arc: enemies hit are forced to Kneel for 0.6 s (they can't act), then can't jump or dash for 1.5 s, and take +15% from Arthur's next hit. A combo starter that pins foes to the ground instead of launching them. Each filled seat adds 1 stud of reach (max +12).
  - Hold: (aim at an ally within 30 studs) Knight them. For 8 s they are a Knight of the Table: they fill two seats, gain a shield worth 12% of their max health, and deal +15% to enemies he has made Kneel.
  - CC: 0.6 s stun (Kneel), then no jump or dash for 1.5 s. Counter: It is a short swing with a clear raise of the blade: stay out of the arc, or block (a block stops the Kneel). Fight him before his seats fill, while its reach is shortest.
  - Looks like: Excalibur flashes flat and silver twice with two bell-like taps; a ring of gold light presses the enemy to one knee, and a knighted ally gains a gold surcoat with a red dragon.
- **C: The Grail Comes to Camelot** (zone, tier 3, 14 s, 40 studs). *At Pentecost a thunderclap shook Camelot, a sunbeam seven times brighter than day filled the hall, and the veiled Holy Grail glided past every seat before the knights swore to seek it.*
  - Tap: A thunderclap, then a 24-stud sunbeam falls around Arthur for 4 s while the veiled Grail glides around its rim. Enemies inside take radiant hits (tier 3 total) and are dazzled: their view washes white beyond 15 studs. Sworn allies inside heal 2% max health per filled seat (max 24%) over the 4 s and are cleansed of slows and burns.
  - Hold: Swear the Quest. Each filled seat sends a knight of light to a different enemy within 40 studs (max 6): they are Sought for 6 s, revealed through walls and taking +12% damage from Arthur and Sworn allies.
  - CC: dazzle 2 s (far vision washes white); no stun. Counter: The beam doesn't move: step out of its 24 studs. The dazzle only blurs far vision, so fight him up close. Pull his allies apart and the heal shrinks with every empty seat.
  - Looks like: A thunderclap, then a column of white-gold light full of drifting motes; the Grail is a glowing shape under shining white cloth gliding past ghostly seats with golden names.
- **V: The Table with No Head** (aoe, tier 4, 18 s, 40 studs). *The Round Table was made round so no knight could sit at its head, and at the high feasts every seat filled and the whole fellowship rose together.*
  - Tap: Arthur slams Excalibur down and a 40-stud round table of gold light spins up around a point within 40 studs (1 s: the rim and 12 seat-marks draw on the ground). A knight of light stands at every filled seat and all strike inward at once: crossing sword-lights hit everyone inside (tier 4) and pull them 10 studs toward the center. With 8 or more seats filled it hits at tier 5.
  - Hold: Arthur takes the center himself: the table forms around him (30 studs) with every blade pointing outward, knocking enemies 20 studs away while Sworn allies inside gain a shield worth 10% of their max health for 5 s.
  - CC: pull 10 studs to the center; hold: knockback 20 studs. Counter: The rim and seat-marks show 1 s before the strike: leave the circle. A knight only stands where a seat is really filled, so spread out from his allies and it stays at tier 4.
  - Looks like: A huge ring of gold runes with twelve seats carved in silver-blue, knights of light rising at each one with raised swords, a hunting horn, then a great crash of steel as the blades cross.
- **F: Thrice Brandished Above the Mere** (zone, tier 5, 80 s, 70 studs). *At the end, Excalibur was thrown into the lake, and an arm clothed in white samite rose, caught it, brandished it three times and drew it under the water.*
  - Tap: Arthur hurls Excalibur skyward as lake mist floods a 70-stud circle (1.2 s, a bell tolls). An arm in white samite rises at the center with a 60-stud blade of light and brandishes it three times: left, right, overhead. Each filled seat adds an echo-blade to the third stroke (+4% each). The hand then draws the sword under, pulling everyone inside 15 studs inward. Player cap: 55% of same-level max health per cast.
  - Hold: Arthur raises the scabbard while the strokes fall: he and every Sworn ally inside take 25% less damage for the 3 s.
  - CC: knockback 8 studs per stroke; final pull 15 studs and 1.0 s stun at the center. Counter: Leave the 70-stud mist during the 1.2 s bell. The strokes always go left, right, overhead and are traced in mist first: jump the low sweeps and step out of the overhead line. Arthur has only the scabbard until it ends.
  - Looks like: The ground becomes a still, shining mere; a slender white-sleeved arm rises taller than a tower with a dawn-gold sword, each stroke leaving a crescent of light and spray, and the sword sinks with a deep bell note.

**Awakening: Rex Quondam, Rexque Futurus.** Arthur wakes from Avalon in moon-silver armor with a red-dragon cloak, apple blossom drifting from his crown. The Round Table seats allies within 45 studs, and alone he holds up to 9 spectral knights, one every 2 s. Rightwise King Born gets 2 charges, Kneel, Rise a Knight Kneels for 0.8 s, The Table with No Head spins twice, and after Thrice Brandished Above the Mere the hand throws Excalibur back to him: for 6 s his M1s fling 20-stud sword-lights. *(Story: Malory says Arthur's tomb reads 'Here lies Arthur, the once and future king': this is the king returned from Avalon.)*

**Combo:** Z Rightwise King Born (throw) > Z again (draw, pop-up) > M1 x3 > X Kneel, Rise a Knight (Kneel) > V The Table with No Head (pull) > C The Grail Comes to Camelot while they're dazzled.

## Anansi (Fable, Form)

*In the Ashanti tales every story in the world belonged to Nyame the Sky God, who kept them in a box and named a price no one had ever paid: Onini the python, Osebo the leopard, the Mmoboro hornets and Mmoatia the fairy. Anansi the spider caught all four by wit alone, tying the python to a palm branch, snaring the leopard in a pit, fooling the hornets into a calabash and sticking the fairy to a gum doll. Nyame handed him the box before the whole sky court, and ever since the tales have been called Anansesem: spider stories.*

String the fight with silk, steal the last trick every enemy used and tell it back in gold thread, then become the Story Spider and tell them all at once.

**Signature: Owner of All Stories.** Whenever one of Anansi's moves hits an enemy, he steals the Story of the last move that enemy cast in the past 15 s. The Story waits on the key that stole it for 12 s: the next press of that key tells it instead of the move, rewoven in violet silk and gold (same shape, range and telegraph; Fable strength; tier capped at 4; stolen cc capped at 1.0 s; ultimates told as a tier-4 short version). Monsters and Strays have Stories too: their signature attack. *(Story: Anansi bought every story from Nyame the Sky God, and the tales took his name because from then on they were his to tell.)*

**Passive: Up in the Rafters.** Form body: Anansi clings to any wall or ceiling with no time limit and runs 30% faster on his own silk. While clinging, his name tag hides beyond 30 studs, and his first move launched from a wall or ceiling deals +15% damage. *(Story: Whenever a trick went wrong, Anansi scuttled up into the rafters to hide, which is why, the tellers say, spiders still live in the corners of the ceiling.)*

**M1:** Four quick strikes with silk-wrapped hands and feet at 9 studs, tapped out like a talking drum; the 4th sticks a blob of gum that slows the target 20% for 1.5 s.

- **Z: Strings to Every Feast** (grab, tier 2, 6 s, 50 studs). *Wanting to eat at every village feast at once, Anansi tied a string from each feast to his legs, and when every village pulled at the same moment his legs were stretched thin forever.*
  - Tap: Three silk strings fan out 40 studs and tie to the first enemy or surface each touches. Press Z within 3 s and all three pull at once: tied enemies are yanked 12 studs toward the middle of the strings, and any two who meet bonk heads for a 0.6 s stun (tier 2), a combo starter. A string tied to a surface flings Anansi along it instead.
  - Hold: Tie all three strings to the ground around him and draw back like a slingshot (up to 1 s), then release to fling himself 50 studs in the aim direction, leaving a silk line he can run along for 6 s.
  - CC: pull 12 studs; 0.6 s stun if two tied enemies collide. Counter: The strings fly visibly and tie to the first thing they touch: keep a pillar between you, or cut a string with any melee hit before he pulls. Stand apart from your teammates so nobody bonks heads.
  - Looks like: Three gold-beaded violet strings twang taut like plucked kora strings; colliding enemies bonk with a talking-drum beat and a puff of gold glyphs.
- **X: Osebo's Covered Pit** (trap, tier 3, 10 s, 30 studs). *To catch Osebo the leopard, Anansi dug a pit on his path, hid it under branches and leaves, then bent a young tree to haul the trapped leopard out in a snare.*
  - Tap: Flick a leaf-and-silk mat up to 30 studs; it becomes a 12-stud hidden pit for 10 s. The first enemy to step on it drops waist-deep and a bent sapling snaps up, hoisting them upside down 8 studs in a silk snare for 1.0 s: they can't act and take +15% from Anansi. A combo starter that leaves the target dangling in reach.
  - Hold: Skip the pit and whip the bent sapling straight out: a 25-stud lash that snares the first enemy hit upside down for 0.8 s. Cast from a wall or ceiling, the snare hangs them from his silk 12 studs up instead.
  - CC: 1.0 s stun (hung upside down); hold: 0.8 s stun. Counter: The pit's gold weave glints when you come within 8 studs: walk around it, or set it off with a summon. The hold's lash is a straight 25-stud line with a 0.3 s windup: sidestep it.
  - Looks like: A carpet of leaves stitched with gold kente thread; the snare pings up with a wooden creak and a twang, and the hanging enemy spins slowly, sparkling.
- **C: The Gum Doll and the Yam Bowl** (construct, tier 3, 14 s, 20 studs). *To catch Mmoatia the fairy, Anansi coated a carved doll in sticky gum and put a bowl of mashed yams in its hands; when it didn't answer her thanks, she slapped it and stuck fast.*
  - Tap: Set a gum doll of Anansi holding a bowl of yams within 20 studs for 8 s. The first enemy move that touches it sticks in the gum: that exact Story is stolen whole onto C (an ultimate as a tier-4 short version), the attacker is glued in place for 1.0 s, and the doll pops for tier 3. Three M1s pop it harmlessly.
  - Hold: Coat himself in gum for 1.2 s. The next enemy move that hits him sticks: he takes only half its damage, steals that exact Story onto C, and the attacker is glued for 1.0 s.
  - CC: root 1.0 s on the attacker. Counter: The doll's feet never move and it has no name tag: check before you swing, and pop it with three M1s instead of a move. Against the hold, wait out the 1.2 s amber gleam on his body.
  - Looks like: A glossy amber doll with Anansi's grin and a steaming bowl of yams; whatever touches it sticks with a squelch as gold threads stretch like taffy.
- **V: Shelter in My Calabash** (zone, tier 4, 20 s, 40 studs). *Anansi poured water over the Mmoboro hornets' nest, cried that the rains had come, and offered his calabash as shelter; the hornets flew in and he plugged it shut.*
  - Tap: Hurl a gourd of water up to 40 studs: a 30-stud shower falls there for 5 s around a humming calabash. Golden hornets sting enemies inside (tier 4 over the 5 s). The first move each enemy casts inside the rain flies into the calabash instead: it fizzles harmlessly, goes on half its cooldown, and its Story waits on V.
  - Hold: Plug the calabash and throw it 35 studs: it bursts in an 18-stud cloud of hornets (tier 5) and tells every Story Anansi is holding at once, each at half strength.
  - CC: none; swallowed moves fizzle at half cooldown; hold: knockback 10 studs. Counter: The 30-stud rain is obvious: step out before you cast, or bait it with your cheapest move first. From outside the rain, one move or three M1s crack the calabash and end the shower.
  - Looks like: A grey-blue rain cloud spatters violet drops, a carved calabash hums at its heart and gold hornets zip in loops; swallowed moves spiral into the gourd as glowing pages with a 'thwup'.
- **F: Nyame's Box of Stories** (transform, tier 5, 90 s, 60 studs). *Anansi carried all four prices up his web to the sky, and Nyame handed him the box holding every story in the world before the whole court.*
  - Tap: A 60-stud web spins out as Anansi rises on a thread (1.2 s); he drops as the Story Spider for 14 s (eight silk limbs, 1.25x size, +40% bonus health). Every hit, M1s too, steals a Story (he holds four, told from any key). Recast or at 14 s: the box snaps shut on every enemy on the web (tier 5, +6% per Story told). Player cap: 55% of same-level max health.
  - CC: box-snap knockback 15 studs; stolen cc capped at 1.0 s. Counter: Leave the 60-stud web during the 1.2 s rise. In the form every hit steals your last move, so don't trade: kite him. His stored Stories show as gold pages on his back, so you can see how big the final snap will be.
  - Looks like: Kente-gold limbs and violet silk with glyphs running along every strand, a talking drum beating with each step, and at the end a carved wooden box the size of a house snapping shut in the sky.

**Awakening: Anansesem.** Anansi wears a kente cloak woven from silk pages, and a ring of story glyphs spins over his head. Stories wait on their key for 20 s and each key can hold two. Strings to Every Feast casts five strings, Osebo's Covered Pit lays two pits, Shelter in My Calabash rains for 8 s, and Nyame's Box of Stories lasts 18 s. *(Story: Nyame declared before the sky court that every story would forever be called Anansesem, the spider stories.)*

**Combo:** Z Strings to Every Feast (bonk) > M1 x4 (gum) > X hold lash (snare) > Z again to tell the stolen Story > V Shelter in My Calabash > C gum doll for their panic move.

## Scheherazade (Fable, Element)

*A cold-hearted king had sworn never to trust anyone again, so clever Scheherazade told him a tale every night and stopped at the best part just as dawn broke, leaving him to wait for the next night to hear the end. Out of her came Sinbad's roc, Aladdin's lamp, Ali Baba's cave and the jinni in the fisherman's jar, each tale opening into another. After a thousand and one nights the king's heart had changed, and she was his queen.*

Start every tale, stop at the best part, and finish them all at once from somewhere nobody expected.

**Signature: To Be Continued.** Every move plays its opening at once and stops at the best part: its finale is held as a Cliffhanger for up to 6 s, shown to everyone as a gold bookmark circling her lamp, and is told when she presses that key again, from wherever she is. Travelling finales start from her current spot; finales set in a place go off where the opening left them. She holds up to 3, and at 6 s an untold finale tells itself. Telling two or more finales within 1 s nests them, a tale within a tale: each one after the first deals +20%. *(Story: Every night Scheherazade broke off at dawn in the middle of the best part, and her tales nest inside one another: stories told by characters inside other stories.)*

**Passive: The King Had to Know the Ending.** Element body: M1s from players without Iron Will pass through her as lamp smoke (4 stamina each). Enemies hit by an opening are Hooked until its finale is told: she sees them through walls, and her finales deal +10% to them. A stun never drops a held finale. *(Story: Night after night the king put off his plans, because he could not bear to miss how the story ended.)*

**M1:** Four lashes of ink-black night ribbon at 12 studs; the 4th writes a gold word on the target that pops for a small extra hit the next time she tells a finale.

- **Z: The Jinni in the Fisherman's Jar** (projectile, tier 2, 7 s, 50 studs). *A poor fisherman netted a brass jar sealed with Solomon's seal, and when he opened it a towering jinni poured out in smoke.*
  - Tap: (opening) Fling the sealed brass jar 35 studs; it bonks the first enemy (tier 2, 0.3 s stagger) and clamps to their belt, rattling. FINALE: the seal pops and the jinni bursts out wherever its wearer now is, launching them 12 studs straight up in a pillar of smoke (enemies within 8 studs are thrown 4 studs). A combo starter whose launch she times herself, from any distance.
  - Hold: (opening) Lob the jar 50 studs onto the ground as a rattling trap for 6 s; the first enemy who comes within 10 studs gets it clamped on, and the finale works the same.
  - CC: 0.3 s stagger; finale: launch 12 studs. Counter: The jar flies straight: sidestep it. If it clamps on, dash: a dash roll shakes the jar loose after 0.5 s, before she can tell the finale.
  - Looks like: A dented brass jar with a glowing gold seal that rattles and puffs violet smoke; the finale is a towering smoke jinni with gold cuffs bursting up with a whoosh and a booming laugh.
- **X: The Ebony Horse** (dash, tier 3, 9 s, 50 studs). *A sage brought the king a horse of ebony that flew when a pin on its neck was turned; the prince rode it into the sky and only later found the second pin that brought it down.*
  - Tap: (opening) She mounts the ebony horse and turns the rising pin: it carries her 20 studs up and 40 studs forward over 1 s, steerable, and M1s can't touch her while she rides. FINALE: she turns the second pin: wherever she is, a spectral ebony horse rears beside her and its hooves strike a 20-stud cone ahead (tier 3, knockback 14 studs).
  - Hold: (opening) Rise straight up 30 studs and hover for up to 2 s, then glide up to 50 studs wherever she aims; the finale is the same rearing kick.
  - CC: finale: knockback 14 studs. Counter: The flight is a fixed 1 s arc that starts with a loud click: be waiting where it lands. The finale only kicks in front of her, so stay behind or beside her while the X bookmark circles her lamp.
  - Looks like: A glossy black horse inlaid with gold and ivory, a clockwork pin that clicks with each turn, and a trail of night-blue sparks; the kick lands with a double clap of hooves.
- **C: Morning Overtook Her** (counter, tier 3, 14 s, 16 studs). *Each night ends the same way: 'And morning overtook Scheherazade, and she fell silent', leaving the king hanging on the best part.*
  - Tap: (opening) She lifts a finger to her lips for 0.8 s. The next enemy move or M1 that would hit her stops at the best part: it freezes mid-air as a gold-ink sketch and deals nothing, and the attacker is frozen mid-swing for 0.8 s. FINALE: the sketch bursts into whirling pages around the attacker, wherever they are (16 studs, tier 3). If nothing touches her, 60% of the cooldown returns.
  - Hold: (0.5 s) Her sister Dunyazad asks, 'Tell us a story': every finale she holds is told at once as one nested tale, each after the first gaining +30% instead of +20%.
  - CC: 0.8 s stun (frozen mid-swing). Counter: Her lamp dims for the whole 0.8 s hush: don't swing into it, then punish the recovery. Damage over time and zones already on the ground don't set it off.
  - Looks like: A hush: the lamps dim, she raises one gold-lit finger, and the attack freezes as a sketch of gold ink as a rooster crows; the finale bursts into a whirl of book pages.
- **V: The Palace Built in a Night** (construct, tier 4, 18 s, 40 studs). *Aladdin's jinni of the lamp built a palace of gold and jewels in a single night, and later a sorcerer crying 'New lamps for old!' had the jinni carry the whole palace away to a distant land.*
  - Tap: (opening) Rub the lamp (0.6 s) and the jinni raises a golden palace with six open arches over a 26-stud area up to 40 studs away: enemies inside take tier 4 as it blooms up and are slowed 30%. FINALE: 'New lamps for old!': the jinni lifts the palace with everyone still inside and flies it 40 studs the way she aims, from wherever she is, then sets it down with a crash.
  - Hold: (opening) Raise the palace around herself: its walls block projectiles from outside for 5 s and allies inside take 15% less damage. FINALE: the jinni carries her and every ally inside 40 studs wherever she aims and sets them down gently.
  - CC: 30% slow inside; finale: carried 40 studs, then 0.8 s knockdown. Counter: Walk out through any of the six arches before she tells the finale (watch the V bookmark). The direction she picks shows as a gold arrow on the palace roof 0.5 s before it lifts.
  - Looks like: Gold domes and jeweled arches bloom out of the sand in one breath; a sky-tall jinni of violet smoke cups the palace in his hands and flies it off with a booming laugh.
- **F: Dawn After the Thousand and First Night** (zone, tier 5, 90 s, 70 studs). *On the thousand and first night the tales ended at last, and at dawn the king, his heart changed, made Scheherazade his queen as the whole city celebrated.*
  - Tap: (opening) She opens a vast book: night covers a 70-stud dome (1.2 s) for 10 s: her cooldowns recover twice as fast and she holds unlimited finales that never tell themselves, each lighting a sky lamp. FINALE (F, or at 10 s): a gold dawn wave sweeps out from her (tier 5, knock-up 8 studs), telling every held finale at once, nested. Player cap, finales included: 55% of same-level max health.
  - CC: knock-up 8 studs; told finales keep their own cc. Counter: Leave the dome during the 1.2 s nightfall. Count the lamps: each one is a finale waiting. The lamps flare 0.5 s before dawn, and the wave rolls out from her, so the far edge gets time to escape.
  - Looks like: Ink drains the sky from the edges inward and a thousand gold lamps light one by one; dawn rolls across as a gold-pink wave of doves, lanterns and fireworks over silhouetted domes.

**Awakening: Queen of a Thousand and One Nights.** She wears a starry indigo robe, lamps orbit her and her voice echoes like a crowded hall. To Be Continued holds 5 finales for up to 8 s and nesting gives +30%. The Jinni in the Fisherman's Jar throws two jars, The Ebony Horse flies 60 studs, The Palace Built in a Night is carried 60 studs, and Dawn After the Thousand and First Night lasts 14 s. *(Story: After the thousand and first night, the king made the storyteller his queen.)*

**Combo:** Z The Jinni in the Fisherman's Jar (clamped) > M1 x4 > V The Palace Built in a Night (opening) > X The Ebony Horse out > tell X, Z and V within 1 s (nested: kick, launch, palace carried off).

## Medusa (Fable, Form)

*Medusa was the one mortal sister among the three Gorgons, who lived at the far edge of the world beyond the stream of Ocean. A curse turned her hair into living serpents and gave her a gaze that turned anyone who met it to stone, until the road to her lair was lined with statues of travelers and beasts. Her story ended when the hero Perseus crept in while her serpents slept, walking backward and watching her only in the polished bronze of a mirrored shield.*

Make every enemy choose between watching you and fighting you: one look turns them to marble, and your serpents never stop watching.

**Signature: The Gaze.** Her gaze is a 70-degree cone reaching 40 studs ahead. Enemies inside it whose camera or body faces her build Stone: 1 stack per 0.4 s, max 5, each slowing 6% as marble creeps up their legs. At 5 they Petrify for 1.0 s (a statue: can't act, takes 20% less damage), then are immune to Stone for 6 s. Looking away sheds 2 stacks per second, and a Mirror Shield bounces the build-up back onto her. *(Story: Anyone who met the Gorgon's eyes turned to stone where they stood; only those who never looked straight at her were safe.)*

**Passive: While the Serpents Wake.** Form body: her serpent hair keeps watch behind her. Hits from behind deal 25% less, and anyone who strikes her back meets a serpent's eyes and gains 1 Stone. Her serpents hiss whenever an enemy within 30 studs reaches 3 Stone, whichever way she is facing. *(Story: The poets say the hero could only come near while sleep held both Medusa and her serpents; awake, her snakes watched every side.)*

**M1:** Four lashes of her serpent hair at 10 studs; each hit on an enemy who is facing her adds 1 Stone.

- **Z: Turned at a Glance** (aoe, tier 2, 6 s, 70 studs). *The statues along the road to the Gorgons' lair were travelers who had turned to stone at a single glance.*
  - Tap: Her eyes flash emerald and for 0.5 s her gaze surges to a 90-degree cone reaching 50 studs. Enemies in it who are facing her take tier 2 and gain 2 Stone at once; enemies looking away take only a hiss (tier 1). Her fastest way to stack Stone.
  - Hold: Narrow her eyes for up to 1.5 s into a 15-degree stare reaching 70 studs that builds Stone twice as fast on anyone facing her down it; release for a flash that adds 2 more Stone to them.
  - CC: +2 Stone (each stack slows 6%). Counter: Her serpents rear and hiss 0.3 s before the flash: look away or turn your back. A Mirror Shield returns the 2 Stone to her.
  - Looks like: Two emerald flashes and a ring of pale green light rippling outward; enemies caught facing her crackle with marble frost up to the knees.
- **X: Every Strand a Serpent** (grab, tier 3, 9 s, 30 studs). *Each lock of Medusa's hair was a living serpent, and the hiss of a hundred snakes made travelers turn to look.*
  - Tap: One serpent darts from her hair 30 studs; the first enemy hit (tier 3) has it coil gently under their chin and turn their head toward her: for 1.0 s they can't look away (camera and body locked on her, though they can still move and attack) and they gain 1 Stone. A combo starter that feeds her gaze 2-3 more Stone.
  - Hold: A hundred serpents hiss at once in a 25-stud ring: every enemy inside snaps around to look at her for 0.5 s (the same facing lock), then she is slowed 30% for 1 s.
  - CC: facing lock 1.0 s (can't look away); hold: facing lock 0.5 s. Counter: The serpent is a fast, straight projectile: sidestep it or block (a block stops the lock). Once locked, walk backward out of her 40-stud cone or break line of sight behind cover.
  - Looks like: A long emerald serpent with marble-white fangs and gold eyes zips out hissing; a glowing green thread links the locked enemy's eyes to hers.
- **C: Golden Wings of the Gorgons** (dash, tier 3, 12 s, 45 studs). *The old poets gave the Gorgon sisters great wings of gold on which they flew across the sea.*
  - Tap: A buffet of golden wings (16-stud ring, tier 3, knockback 12 studs) lifts her 18 studs up and 45 studs forward over 1 s: her mobility. Enemies below her flight who look up at her count as facing her and build Stone twice as fast. She lands facing the nearest enemy.
  - Hold: Hover 20 studs up for up to 3 s, drifting 12 studs per second, her gaze turned straight down as a 30-stud circle beneath her: anyone inside who looks up builds Stone twice as fast.
  - CC: knockback 12 studs on take-off. Counter: The take-off buffet only reaches 16 studs: back off when her wings flare. While she hovers, look at the ground and shoot her: she can't block in the air.
  - Looks like: Gold-feathered wings snap open in a gust of glittering feathers; her shadow below is ringed in pale green light.
- **V: The Road of Statues** (aoe, tier 4, 20 s, 50 studs). *On the way to her lair the hero passed fields and roads full of men and beasts turned to stone by the Gorgon's face.*
  - Tap: She sweeps her gaze across a 50-stud, 90-degree fan (1 s: marble veins race through it). Every enemy in the fan takes tier 4, +10% per Stone stack, as marble surges up from the ground whether they face her or not, and anyone at 3 or more Stone petrifies for 1.2 s, standing as a statue on her road.
  - Hold: (aim at one enemy within 50 studs with 3+ Stone) Make them a monument. They petrify for 1.2 s (tier 5), and for 4 s their statue holds her gaze: their own teammates who face it build Stone too.
  - CC: 1.2 s petrify (stun) at 3+ Stone; hold: 1.2 s petrify (stun). Counter: The marble veins show the fan 1 s ahead: leave the 90 degrees, or look away first to shed Stone below 3. A Mirror Shield stops the petrify (you still take the hit).
  - Looks like: Marble veins race across the ground like frost, statues of ancient heroes rise at the fan's edge, and petrified foes turn glossy white with green-gold cracks.
- **F: Seen Only in the Mirrored Shield** (transform, tier 5, 90 s, 60 studs). *Her story's last moment belongs to a mirror: the hero who never looked at her face, watching her only in the reflection of a polished bronze shield.*
  - Tap: Eight bronze shields rise in a 60-stud ring around her (1.5 s). For 10 s she is the Gorgon Unveiled (1.2x size, 80-stud gaze) and every shield carries her gaze: enemies in the ring facing her or any shield build Stone twice as fast. Recast for The Last Reflection: every shield flashes (tier 5 to all inside), petrifying anyone at 3+ Stone for 1.5 s. Player cap: 55% of same-level max health.
  - CC: 1.5 s petrify (stun) at 3+ Stone on The Last Reflection. Counter: Leave the ring during the 1.5 s rise, or keep your camera on the ground and fight by her shadow. Each shield breaks after 3 hits or one move: smash the ones in front of you to open a safe direction.
  - Looks like: Polished bronze shields burst up like a temple colonnade, each holding her green-glowing reflection; The Last Reflection is eight blinding emerald flashes and a ring of marble frost.

**Awakening: The Face on Every Shield.** Medusa shines with gold wings, bronze hands and a crown of emerald serpents veined with marble. The Gaze widens to 90 degrees, builds a stack every 0.3 s and petrifies for 1.2 s. Turned at a Glance adds 3 Stone, Every Strand a Serpent locks two enemies, The Road of Statues leaves its statues standing 6 s as walls, and Seen Only in the Mirrored Shield raises twelve shields. *(Story: Long after her tale, the Gorgon's face was painted on heroes' shields and city gates as a guardian that turned harm away.)*

**Combo:** X Every Strand a Serpent (facing lock, +1 Stone) > M1 x3 in her gaze (Stone 4) > V The Road of Statues (petrify) > Z Turned at a Glance on the next foe > C Golden Wings of the Gorgons to reposition.

## Jack and the Beanstalk (Fable, Valor)

*Jack traded the family cow, Milky-White, for five magic beans, and his mother tossed them out of the window in despair; by morning a beanstalk reached right up into the sky. In a castle above the clouds he hid from a giant who roared 'Fee-fi-fo-fum!' and carried off a bag of gold, a hen that laid golden eggs and a golden harp that cried 'Master! Master!' as he ran. He slid down shouting for an axe, chopped the beanstalk through, and the giant toppled back into the clouds.*

Steal from everyone, make the sky angrier with every hit, and be forty-five studs up a beanstalk when the giant's boot comes down on your foes.

**Signature: Fee-Fi-Fo-Fum.** Every move hit is a theft from the Giant's hoard: +15 Anger (+5 per M1 hit). The Giant booms 'Fee!', 'Fi!', 'Fo!' at 25, 50 and 75 Anger. At 100, 'Fum!': a cloud shadow swells over the enemy Jack hit most recently for 1.2 s, then a giant boot stomps a 20-stud circle there (tier 4, 0.8 s knockdown) and Anger resets. The Giant can't see Jack, so Jack is never stomped. Anger fades 5 per second after 6 s without a theft; his beanstalk (Z) is his vertical escape. *(Story: Each time Jack crept into the cloud castle and carried off a treasure, the giant grew angrier, sniffing the air and roaring 'Fee-fi-fo-fum!')*

**Passive: Small Enough to Hide.** +15% damage against anything bigger than Jack (Form transformations, large monsters, bosses). Climbing costs no stamina, and while he is 20+ studs above an enemy (on a beanstalk or a roof) he drops out of their lock-on and his name tag hides. *(Story: The giant's wife hid little Jack in the kitchen, and the giant, sniffing right beside his hiding place, never found him.)*

**M1:** Three chops with his mother's hatchet at 8 studs and a bean-shooter flick out to 20 studs; every hit knocks loose a glint of stolen gold (+5 Anger).

- **Z: Right Up to the Sky** (construct, tier 2, 8 s, 45 studs). *Jack's mother flung the magic beans out of the window, and by morning a beanstalk had grown right up into the sky.*
  - Tap: Jack spikes a bean at his feet and a beanstalk erupts, lifting him 45 studs up in 0.5 s: his vertical escape. Enemies within 8 studs of its base are knocked back 10 studs (tier 2). The stalk stands 10 s: he can stand on its leafy crown or slide down in 0.5 s, and moves cast from the top gain +25% range and +5 Anger per hit.
  - Hold: Throw the bean up to 40 studs and the stalk grows sideways as an arching vine bridge from his feet to that point: he runs along it 40% faster, and enemies under the arch where it lands take tier 2 and are knocked aside 6 studs.
  - CC: knockback 10 studs at the base; hold: knockback 6 studs. Counter: Green shoots flicker at his feet 0.3 s before the stalk erupts: hit him then and it fizzles. The stalk falls after 3 hits or one move, bringing him down with it.
  - Looks like: Green shoots crack the ground, then a twisting stalk with raft-sized leaves erupts with a rubbery 'thwump' and a burst of leaves, a little cloud puffing at its top.
- **X: Bags of the Giant's Gold** (projectile, tier 3, 10 s, 50 studs). *The giant sat counting his bags of gold until he nodded off, and Jack crept away with one over his shoulder and dropped it down the beanstalk into his mother's garden.*
  - Tap: Jack heaves a bulging bag of gold in a low arc (35 studs). The first enemy hit is flattened under it (0.6 s stun) and stays Weighed Down for 2 s: no jumping or dashing, and 25% slower. The bag bursts in a 10-stud shower of coins (tier 3). It is the Giant's own gold: +25 Anger. A combo starter that keeps the target on the ground.
  - Hold: Drop it from above. Cast from 15+ studs higher than the target (a beanstalk top or a roof), it falls straight down as a 16-stud crash at tier 4 that flattens and Weighs Down everyone inside; from lower ground it flies 50 studs instead.
  - CC: 0.6 s stun, then no jump or dash and 25% slow for 2 s. Counter: The bag is lobbed and slow: watch the arc and step aside. The dropped version paints a gold circle on the ground 0.6 s before it lands.
  - Looks like: A patched sack bulging with gold lands with a cartoon 'clonk', coins spraying like a fountain and rolling away sparkling.
- **C: Under the Copper Lid** (counter, tier 3, 14 s, 14 studs). *On his third climb Jack hid inside the giant's great copper pot, holding his breath while the giant sniffed and searched the kitchen right beside it.*
  - Tap: Jack ducks into a huge copper pot and the lid clangs shut: for up to 1.5 s he takes no damage. Each hit on the pot rings it like a bell, dazing the attacker 0.4 s (up to 1.2 s), and the Giant hears it (+15 Anger per bong). Press C to pop out with a 14-stud lid swat (tier 3, knockback 10). Untouched, 40% of the cooldown returns.
  - Hold: (enemy within 10 studs) Flip the copper over them instead and bang it twice: they're trapped underneath for 1.0 s (tier 3), and the Giant hears every bong (+30 Anger).
  - CC: 0.4 s stun per bong (max 1.2 s); hold: 1.0 s stun under the pot. Counter: Don't hit the pot: walk away for 1.5 s, then punish him as he pops out. A grab lifts the whole pot and ends it early.
  - Looks like: A dented, shining copper pot with a heavy lid; each hit is a deep BONG with rings of gold sound, and the swat flips the lid like a frisbee.
- **V: Master! Master!** (aoe, tier 4, 20 s, 35 studs). *Jack snatched the golden harp while the giant slept to its music, but the harp cried out 'Master! Master!' and woke the giant.*
  - Tap: Jack sets the golden harp down up to 35 studs away and it rings for 2 s: every enemy inside its 26-stud ring is Heard (outlined in gold, can't turn invisible or disguised, and every hit they land on Jack adds +10 Anger). Then it cries 'Master! Master!': a golden shriek bursts out (tier 4, knock-up 6 studs) and wakes the Giant: Anger jumps to Fum, so his boot comes down on the ring 1.2 s later.
  - Hold: Carry the harp on his back for 5 s as it plays: allies within 20 studs move 15% faster and each theft gives +10 extra Anger; at the end it cries 'Master!' around him (20 studs, tier 4).
  - CC: Heard (revealed) for 2 s; knock-up 6 studs; then the Fum stomp (0.8 s knockdown). Counter: The harp rings for 2 s before it cries: walk out of the 26-stud ring. The Giant's shadow swells 1.2 s before the boot lands: keep moving and stay out of the growing shadow.
  - Looks like: A small golden harp with a singing face sends gold music staves rippling outward, then a piercing shriek bursts out in gold notes as storm clouds roll in overhead.
- **F: Give Me an Axe!** (aoe, tier 5, 85 s, 60 studs). *Racing down the beanstalk with the giant climbing after him, Jack shouted 'Mother, give me an axe!', chopped the stalk through, and the giant toppled back into the clouds.*
  - Tap: The last bean bursts into a 100-stud beanstalk within 40 studs, launching enemies at its base 15 studs, and the Giant climbs down it. For 6 s his boot stomps the enemy Jack hit most recently every 1.5 s (18 studs, shadowed 1 s ahead). Recast or at 6 s: Jack chops the stalk and the Giant topples back into the clouds, which crash over 60 studs. Player cap: 55% of same-level max health.
  - CC: launch 15 studs at the base; 0.8 s knockdown per stomp; cloudbank knockback 20 studs. Counter: Green shoots warn 1 s before the stalk: step off. Every stomp casts its shadow 1 s ahead, so keep moving, and staggering Jack during the 0.6 s chop swing stops the cloudbank crash.
  - Looks like: A green column shoots into the sky, then a colossal stalk with raft-sized leaves and a pair of enormous patched boots climbing down out of storm clouds; the chop rings like a bell and the whole cloudbank tumbles down in a soft grey-white crash.

**Awakening: Lord of the Castle in the Clouds.** Jack wears a cloud-silk cape, the golden harp rides on his back and the hen on his shoulder lays a golden egg after every Fum (pick it up to heal 8%). Fum needs only 80 Anger and the boot stomps 26 studs. Right Up to the Sky gets 2 charges, Bags of the Giant's Gold splits into three bags, Master! Master! rings out over 34 studs, and Give Me an Axe! stomps every 1 s. *(Story: With the gold, the hen and the harp home again, Jack and his mother lived happily ever after, and the castle above the clouds was his to climb.)*

**Combo:** X Bags of the Giant's Gold (flattened, Weighed Down: Fee) > M1 x4 (Fi) > C hold Under the Copper Lid (bong: Fo) > Z Right Up to the Sky (Fum: the boot falls) > V Master! Master! from the top to refill Anger at once.

## Hansel and Gretel (Fable, Valor)

*Lost deep in the forest, Hansel led his sister home by dropping white pebbles that shone like silver coins in the moonlight; the next time, birds ate his breadcrumbs, and a snow-white bird led the two children to a house made of bread, with a cake roof and windows of clear sugar. The witch who lived there trapped them, but Hansel fooled her half-blind eyes with a little bone, and Gretel tricked the witch at her own oven and slammed the iron door shut on her spell. Carrying the witch's pearls and jewels, they crossed a great water on a white duck's back, one at a time, and found their way home together.*

Fight as two: swap between brother and sister, keep the moonlit pebble trail between you, and finish together at the iron oven door.

**Signature: Never Apart.** You control Hansel (pebble-sling M1s, 30 studs) while Gretel fights beside you as an AI partner with 50% of your max health (baker's-peel M1s, close and heavy); Z swaps which one you control. Together (within 25 studs, or joined by an unbroken pebble trail) both deal +15% damage and take 10% less; Apart, both deal 20% less. Hansel drops a moonlit pebble every 3 studs (each lasts 10 s), and either sibling runs 60% faster along the trail. A fallen partner returns after 10 s at the trail's end. *(Story: Hansel and Gretel beat the dark forest and the witch only by sticking together, and Hansel's white pebbles, shining in the moonlight, were the trail that led them home.)*

**Passive: A Little Bone Instead.** Once every 30 s, the first grab, stun or root that lands on either sibling closes on a little bone instead: it has no effect, and that sibling hops 8 studs toward the other. *(Story: Each day the half-blind witch reached through the bars to feel Hansel's finger, and each time he held out a little bone instead, fooling her completely.)*

**M1:** As Hansel: three pebble-sling shots (30 studs) and a fistful-of-pebbles spray; as Gretel: three baker's-peel swings (10 studs) and a broom sweep that knocks back 6 studs. When Together, the partner adds a matching hit.

- **Z: Hansel Took Her by the Hand** (aoe, tier 2, 5 s, 50 studs). *When Gretel cried in the dark woods, Hansel took his little sister by the hand and promised to find the way home; at the witch's house it was Gretel who saved them both.*
  - Tap: Swap control to the other sibling (bodies stay put; your camera hops), and the one you take over strikes at once: Hansel slings a three-pebble volley (30 studs, tier 2), Gretel swings the peel in a 12-stud arc (tier 2, knockback 8 studs). The sibling you leave keeps fighting. Swapping while Together gives both +15% speed for 3 s.
  - Hold: Call your partner: they run to you along the pebble trail (up to 50 studs) at triple speed, take your hand, and both spin into a 14-stud double strike (tier 3) that starts Together.
  - CC: knockback 8 studs (Gretel's tag-in). Counter: A gold star floats over the sibling being controlled: Hansel hits from 30 studs, Gretel only up close, so fight each at the range they're weak at. Pull them more than 25 studs apart to break Together.
  - Looks like: A puff of sugar-dust and moonlight between the two as control hops; Hansel's pebbles glow white and Gretel's peel leaves an amber crescent.
- **X: Pebbles Like Silver Coins** (aoe, tier 3, 9 s, 45 studs). *Under the full moon, Hansel's white pebbles shone like newly minted silver coins, a shining line through the dark forest that led them home.*
  - Tap: Your partner dashes up to 25 studs where you aim, spilling pebbles, and the line between the two siblings flashes as a moonlit tripwire (tier 3): every enemy crossing or standing on it is tripped flat (0.6 s knockdown) and bounced 4 studs up, a combo starter for both. The farther apart they stand, the longer the line (max 45 studs), but Apart hits weaker.
  - Hold: The siblings hold the line taut for 3 s like a skipping rope between them: any enemy who touches it is tripped once, and you steer it by moving.
  - CC: 0.6 s knockdown (stun) and bounce 4 studs. Counter: The line always runs between the two siblings: step out from between them or jump it. Knocking the partner down cancels the line.
  - Looks like: A glittering chain of moon-white pebbles snaps taut between brother and sister with a silvery chime; tripped enemies tumble in a puff of sparkles.
- **C: One at a Time on the White Duck** (dash, tier 3, 12 s, 40 studs). *Stopped by a great water on the way home, the children crossed on a white duck's back one at a time, because Gretel said both together would be too heavy for the little duck.*
  - Tap: A white duck carries the sibling you control 40 studs over ground, water or gaps in 1 s, your mobility (M1s can't touch them while riding). It flaps back for the partner, who lands beside you 1 s later with a sparkling splash (16-stud ring, tier 3, knockback 10 studs), ending Together.
  - Hold: Send the partner across first: the duck carries them 40 studs to where you aim and their splash lands there, then it comes back for you 1 s later.
  - CC: knockback 10 studs on the splash. Counter: The duck carries one sibling at a time: hit the one left behind during the 1 s gap. The splash lands beside whoever crossed first, so back away from them.
  - Looks like: A plump snow-white duck with an orange bill paddles through the air on a ribbon of shimmering water with a happy quack, landing in a splash of glittering droplets.
- **V: Nibble, Nibble, Little Mouse** (construct, tier 4, 18 s, 40 studs). *The hungry children broke off pieces of the house made of bread, cake and sugar, until a voice inside called, 'Nibble, nibble, little mouse, who is nibbling at my house?'*
  - Tap: A snow-white bird circles a 26-stud spot up to 40 studs away (0.8 s), then the house of bread, cake and clear sugar bursts up there: enemies on its floor are lifted and thrown out through the windows 16 studs (tier 4). It stands 8 s as cover (its walls block projectiles), and siblings attacking from its roof deal +25%.
  - Hold: (Together only) Both siblings nibble the house as it rises, and it crumbles inward in a sugary crash instead (tier 5, 26 studs): 1.0 s stun at the center, and sticky icing slows everyone inside 30% for 2 s.
  - CC: thrown 16 studs; hold: 1.0 s stun at the center, 30% slow for 2 s. Counter: The white bird circles the exact spot for 0.8 s: leave the 26-stud circle. Separate the siblings and the hold can't be cast.
  - Looks like: A bright white bird with a sweet song, then a cottage of gingerbread with a frosted cake roof and sugar-glass windows springing up; the crash is a shower of candy, crumbs and pink sparkles.
- **F: The Iron Door Slams Shut** (zone, tier 5, 80 s, 50 studs). *Gretel pretended she didn't know how to check the oven, tricked the witch into showing her, and slammed the iron door shut on her spell for good.*
  - Tap: (partner within 30 studs) The witch's iron oven rises within 40 studs, door glowing open for 2 s as a sugary draft pulls enemies within 35 studs toward it. Gretel slams it: candy-smoke and gold sparks burst from every seam (40-stud blast, tier 5, knockback 20 studs), crystallizing enemies within 10 studs in sugar for 1.5 s. If you play Gretel, it reaches 50 studs. Player cap: 55% of same-level max health.
  - Hold: When the door slams, the oven bursts open in a shower of the witch's pearls and jewels: allies who pick them up heal 6% max health each (up to 3).
  - CC: pull 4 studs/s for 2 s; 1.5 s stun (sugar crystal) within 10 studs; knockback 20 studs. Counter: It fails if the partner is down or beyond 30 studs: separate the siblings first. The draft is gentle: sprint against it and be more than 10 studs from the door before it slams.
  - Looks like: A black iron oven with warm amber grates and gingerbread trim; the witch's green spell-smoke is sucked inside, the door bangs shut with a huge CLANG, and pink candy-smoke, gold sparks and pearls spray from every crack.

**Awakening: Home with Pockets Full of Pearls.** The siblings wear pearl-studded cloaks with moon-white pebbles orbiting them. The partner has 70% of your health, and Together reaches 35 studs and gives +20%. Hansel Took Her by the Hand gets 2 charges, Pebbles Like Silver Coins trips for 0.8 s, One at a Time on the White Duck sends a second duck so both siblings cross at once, and The Iron Door Slams Shut draws from 45 studs and always scatters pearls. *(Story: The children came home with their pockets full of the witch's pearls and jewels, and all their troubles were over.)*

**Combo:** X Pebbles Like Silver Coins (trip) > M1 x3 as Hansel > Z swap to Gretel (peel knockback) > C One at a Time on the White Duck (splash) > V Nibble, Nibble, Little Mouse > F The Iron Door Slams Shut.

## Rumpelstiltskin (Fable, Element)

*A boastful miller told the king his daughter could spin straw into gold, so the king locked her in a tower room heaped with straw and ordered it all spun by morning. Three nights a little man slipped in and spun every strand to gold, and each night he named a price: her necklace, then her ring, and at last her promise of her dearest treasure once she was queen. When he came to collect he gave her three days to guess his name; a messenger heard him singing it around a campfire deep in the forest, and when the queen said 'Rumpelstiltskin!' he stamped so hard he vanished into the floor in a puff of gold straw.*

You are the little bargainer of the mill: every hit signs a golden contract, every price comes due, and the only thing that can stop you is someone saying your name.

**Signature: The Three Prices.** Hits from his moves and his fourth M1 sign a contract over the target's head (one per cast, max 3, 12 s each), and each new contract takes its price at once: the Necklace takes their newest buff for 8 s (or gives him +10% damage if they have none), the Ring adds 2 s to each of their running cooldowns and takes 2 s off his, and the Promise makes the next summon, construct or clone they create serve him while their next move restarts at double cooldown. If a target holding all three contracts lands a move on him, his name is guessed: their contracts void and he stamps so hard he vanishes into the floor in a puff of gold straw, popping back up stuck to the knees (1.0 s stun). *(Story: Each night in the tower he took a dearer price, the necklace, then the ring, then her promise; the moment the queen guessed his name, every bargain broke and he stamped through the floor in a fury.)*

**Passive: Nobody Knows My Name.** Element: M1s from players without Iron Will pass through his whirl of straw and gold thread (5 stamina each). His nameplate reads '???' to enemies, and every contract he holds on any enemy gives him +4% damage reduction (max 20%): greed makes him tougher, but every full set of contracts is another chance to guess his name. *(Story: Nobody in the kingdom knew the little man's name; the queen sent messengers far and wide and guessed every name she had ever heard, from Caspar to Sheepshanks, without luck.)*

**M1:** Gold-thread lashes: three 14-stud whips of spun thread, then a spindle jab that signs a contract (4-hit).

- **Z: Whirr, Whirr, Whirr** (projectile, tier 2, 6 s, 45 studs). *Alone with the straw, the little man sat down at the wheel and whirr, whirr, whirr, three turns and the bobbin was full of gold.*
  - Tap: A spinning wheel flickers beside him and whirs three times, firing three gold threads 35 studs along his aim, 0.15 s apart (he can sweep them). Each thread hits once; the first enemy hit signs a contract, and an enemy struck by all three is reeled 8 studs toward him. Combo starter.
  - Hold: (up to 1.2 s) Wind all three threads into one gleaming bobbin and lob it 45 studs; it bursts in a 10-stud tangle of gold that signs a contract on everyone inside and slows them 30% for 2 s.
  - CC: 0.4 s stagger and an 8-stud reel on a triple hit; hold 30% slow for 2 s. Counter: The threads fly straight: strafe sideways and only one can hit you. The bobbin glows while he winds it, so step out of its landing circle.
  - Looks like: An old wooden wheel of straw-yellow light spins up beside him with three bright whirrs; each thread is a humming gold filament that leaves glitter hanging in the air.
- **X: A Bigger Room Every Night** (zone, tier 3, 9 s, 40 studs). *Each night the king led the miller's daughter to a bigger room piled higher with straw (and in the oldest telling, the little man left by flying out of the window on a cooking spoon).*
  - Tap: Hurl a bale 40 studs; it bursts into a 14-stud room of straw for 4 s (25% slow inside). After 0.6 s the straw spins to gold: everyone still inside is wrapped in a sheaf of gold straw (0.8 s stun) and signed. Each cast within 15 s of the last makes a bigger room (18, then 22 studs), like the tale's three rooms. Combo starter.
  - Hold: Out the Window on a Cooking Spoon: hop onto a giant wooden spoon and fly 40 studs in any direction (over walls), dropping a small 10-stud straw room where you took off. Mobility.
  - CC: 0.8 s stun when the straw turns gold; 25% slow inside. Counter: The straw glows for 0.6 s before it turns: walk or dash out of the room. It only grows if he chains casts, so give him 15 s and it shrinks back to 14 studs.
  - Looks like: Low walls of piled straw burst up in lantern light; at 0.6 s every strand flashes to shining gold and wraps the trapped like sheaves at harvest. The spoon is a huge kitchen ladle trailing straw and sparkles.
- **C: Give Me What You Promised** (aoe, tier 3, 12 s, 40 studs). *A year after the wedding the little man walked into the queen's room and demanded the price she had promised on the third night.*
  - Tap: Unroll the ledger: every contract within 40 studs is yanked by its gold thread, pulling its holder 10 studs toward him, and cashed in: tier 3 damage at one contract, tier 4 at three. Each contract cashed heals him 3% and takes 1 s off his cooldowns, then it's gone, so no one can guess his name with it.
  - Hold: The Third Night: aim at one enemy within 40 studs and raise them to all three contracts at once, taking every price; but for the next 4 s any hit they land on him, even an M1, guesses his name.
  - CC: pull 10 studs toward him (each signed enemy). Counter: Let contracts run out (12 s) or stay beyond 40 studs. After he uses the hold, one hit on him guesses his name: swing first.
  - Looks like: A long parchment unrolls in the air, its signatures glowing; gold threads snap taut from it to every signed foe and reel them in with a 'ka-ching' of coins and flying straw.
- **V: By Morning, All Was Gold** (construct, tier 4, 18 s, 45 studs). *When the king unlocked the door each morning, every last straw in the room had been spun into shining gold.*
  - Tap: A 20-stud spinning wheel of gold rises at a point within 45 studs (0.8 s) and spins for 3 s, drawing everyone within 30 studs inward (3 studs per second) while its threads lash them 6 times. On its last turn, everyone still inside is spun into gold straw (1.0 s stun) and signed. The wheel has 20% of his max health.
  - Hold: Spin It Overnight: plant the wheel as a faint glimmer for up to 6 s, then recast to make it rise at full size with a 36-stud pull and two contracts on everyone it catches.
  - CC: pull 3 studs per second for 3 s; 1.0 s stun on the last turn. Counter: The wheel takes 0.8 s to rise and the pull is gentle: sprint straight out of the 30-stud ring. Break the wheel to end it early, and stay off the faint glimmer of a hidden one.
  - Looks like: A towering wheel of molten gold; its spokes throw sparks, threads whip out like gold ribbons, and the final turn rings like a hundred tiny bells as straw flashes to gold.
- **F: Little Does My Lady Dream** (aoe, tier 5, 80 s, 60 studs). *On the third night a messenger found him hopping round a campfire deep in the forest, singing 'Little does my lady dream Rumpelstiltskin is my name!'*
  - Tap: He kindles a gold campfire and sings (1.2 s) as his name spells itself in giant gold letters over a 60-stud circle. The 15 letters crash down over 3 s, each a 6-stud burst on the enemy with the most contracts, signing one more per hit. Then he stamps and every contract in the circle cashes in as a gold-straw blast. His name can't be guessed mid-song. Max 60% of a same-level player's health.
  - CC: 0.2 s flinch per letter; 1.2 s stun on the final stamp for anyone holding three contracts. Counter: Leave the 60-stud circle during the 1.2 s song. Each letter casts a shadow 0.5 s before it lands and chases whoever holds the most contracts, so let yours run out first. Stunning him before the stamp cancels the cash-in.
  - Looks like: A crackling gold bonfire with a little man hopping round it in silhouette, and fifteen house-sized letters of molten gold spelling R-U-M-P-E-L-S-T-I-L-T-S-K-I-N across the sky before they fall in bursts of straw and glitter.

**Awakening: The Name Nobody Guessed.** His beard grows long and spun from gold, his pointed hat sprouts a straw plume, and gold thread trails from every step. Contracts last 18 s, and the first move a three-contract target lands on him is only a wrong guess ('Is it Sheepshanks?'): it deals half damage and his name holds until a second one lands. Whirr, Whirr, Whirr fires five threads. A Bigger Room Every Night starts at 22 studs. Little Does My Lady Dream drops its letters twice as fast and leaves the campfire burning for 5 s, signing a contract on every enemy near it each second. *(Story: For two whole days the queen guessed every name in the land, Caspar, Melchior, Balthazar, Shortribs, Sheepshanks, Laceleg, and not one was his.)*

**Combo:** Z triple thread (contract 1, reel) > M1 x4 (contract 2) > X room turns to gold (contract 3, stun) > C cash in all three > V wheel (re-sign) > F.

## The Frog Prince (Fable, Form)

*In the Brothers Grimm's very first tale, a princess dropped her golden ball into a deep well under an old linden tree, and a frog fetched it back once she promised he could be her friend, eat from her little golden plate and stay by her side. She ran off, but he came plitsch, platsch up the marble stairs to claim the promise, and when she tossed him against the wall in a huff, the witch's curse broke and he stood up a prince with kind eyes. Next morning his faithful servant Henry arrived with a carriage of eight white horses, and the three iron bands Henry had worn around his heart through the sad years snapped, one by one, for joy.*

Hop, bonk and slurp as a slippery little frog until the curse breaks, then fight as a dashing prince while Faithful Henry's iron bands crack like thunder for joy.

**Signature: The Curse Breaks.** He starts every life as the Frog (smaller hitbox, +40% jump) wearing Iron Henry's three bands: each band absorbs one hit of up to 8% of his max health and snaps in a 10-stud shockwave (knockback 8), and they regrow one every 8 s while he's a Frog. The curse breaks when he is knocked into a wall (by anyone) or catches his golden ball after it hit an enemy: he becomes the Prince for 14 s (+20% damage, rapier M1s, the Prince versions of Z, X and C, and Z and X cooldowns reset), and every band left snaps for joy at once. Then the curse returns, and it can break again after 20 s. *(Story: The princess's angry toss against the wall broke the witch's spell, and Faithful Henry's iron bands, forged to keep his heart from breaking with sorrow, snapped one after another for joy.)*

**Passive: The Well Under the Linden Tree.** He swims as fast as he sprints and never runs out of breath. As the Frog, every landing from a jump or hop makes a 6-stud splash (light damage). Standing in water or rain doubles how fast Iron Henry's bands regrow (one every 4 s). *(Story: The frog lived in the cool, deep well under the old linden tree in the dark forest beside the king's castle.)*

**M1:** Frog: three webbed slaps and a 10-stud tongue flick that tugs 3 studs. Prince: four gold-hilted rapier thrusts at 11 studs, the last pushing 8 studs (into a wall: wall-splat).

- **Z: Plitsch, Platsch Up the Marble Stairs** (dash, tier 2, 6 s, 54 studs). *That evening something came plitsch, platsch, plitsch, platsch up the palace's marble staircase and knocked at the door: the frog, come to claim his promise.*
  - Tap: Hop 18 studs; recast up to twice within 2 s for three hops. Each landing splashes an 8-stud puddle hit, and landing on an enemy bounces off their head (0.4 s stagger, combo starter) for a free extra hop. PRINCE: three gliding fencing lunges of 14 studs instead, each piercing everyone in its line. Mobility.
  - Hold: Spring 30 studs to any wall and stick to it for up to 3 s (immune to knockback while stuck, so it never breaks the curse); jump off to fly 30 studs along your aim.
  - CC: 0.4 s stagger on a head-bounce. Counter: The hops follow low, fixed arcs: step out of the landing splash or swat him mid-hop. Knock him off a wall, but never into one.
  - Looks like: Each hop leaves a lily-pad ripple of green light and a wet 'plitsch!'; the Prince's lunges trail ribbons of gold.
- **X: Her Favorite Plaything** (projectile, tier 3, 10 s, 70 studs). *The golden ball was the princess's favorite plaything; it rolled into the deep well, and the frog dove down and brought it back up in his mouth.*
  - Tap: Toss the golden ball 50 studs; it banks off up to 4 walls, floors or enemies, hitting each, and the first enemy it bonks is stunned 0.5 s (combo starter). Then it rolls back toward him for 4 s: catch it after it hit an enemy and the curse breaks. PRINCE: kick it instead, a 70-stud straight volley that knocks the first enemy 18 studs back and returns to his hand.
  - Hold: Lob the ball in a high arc to a mark up to 45 studs away (0.7 s); it bounces three times in a 10-stud circle there (0.3 s stagger each). Reach it and catch it to break the curse.
  - CC: 0.5 s stun on the first bonk; Prince volley knockback 18 studs (wall-splat 0.8 s stun). Counter: Fight in the open where there's nothing to bank it off. Stand between him and the rolling ball, or swat it away with any melee hit, so he can't catch it.
  - Looks like: A gleaming golden ball tracing a sparkling arc with a bright 'tink' on every bounce; catching it bursts into a shower of gold and pond-green sparkles.
- **C: Wait! Take Me With You!** (grab, tier 3, 12 s, 25 studs). *As the princess ran off with her ball, the frog croaked after her, 'Wait, wait! Take me with you, I can't run as fast as you!'*
  - Tap: Tongue-zip 25 studs onto an enemy and sit on their head like a soggy crown for up to 3 s: 6 slurp hits, and they're 20% slower and can't sprint. A dash shakes him off, flinging him 15 studs (into a wall: the curse breaks). PRINCE: Faithful Henry steps in for 5 s and takes the next 2 hits aimed at the Prince on his iron chest, each snapping a 12-stud shockwave (knockback 10).
  - Hold: Hop onto an ally within 25 studs instead and ride on their shoulder for up to 6 s; one of Iron Henry's bands moves to them as armor, and you can still cast.
  - CC: 20% slow and no sprint while he sits on them; Prince shockwaves knockback 10 studs. Counter: Dash to shake him off, but dash away from walls. Area hits knock him loose. Against Henry, hold your big hit until both of his bands have snapped.
  - Looks like: A pink tongue with a golden glint and a cartoon 'thwip'; he plops onto their head with a tiny gold crown floating over him. Henry is a broad, iron-banded figure of grey light who grins as each band cracks.
- **V: So Deep No One Could See the Bottom** (trap, tier 4, 18 s, 45 studs). *The well was so deep that no one could see its bottom, and the golden ball sank out of sight until the frog dove for it.*
  - Tap: A ring of mossy stones marks an 18-stud circle within 45 studs (0.8 s), then the bottomless well opens: everyone inside drops into its cool water (1.0 s stun, can't act or be targeted) and a fountain shoots them 18 studs up. Throw his golden ball into the open well and it springs back up into his hand: the curse breaks.
  - Hold: The well overflows around him instead: a 35-stud ring wave rolls out, pushing every enemy 20 studs (into a wall: wall-splat) and leaving the ground wet for 8 s, so his bands regrow twice as fast.
  - CC: 1.0 s stun in the well, then launch 18 studs; hold knockback 20 studs. Counter: The stone ring warns you 0.8 s ahead: step out of it. The overflow wave is low: jump it, and keep walls away from your back.
  - Looks like: Old stones and linden leaves ring the circle; the ground drops into a glittering blue well and a fountain of water and gold sparkles shoots everyone skyward.
- **F: Henry, the Carriage Is Breaking!** (transform, tier 5, 90 s, 55 studs). *On the ride home the prince heard three loud cracks and cried, 'Henry, the carriage is breaking!', and Henry answered, 'No, master, it's the bands from around my heart,' as each one snapped for joy.*
  - Tap: A carriage of eight white horses in ostrich plumes and golden chains sweeps up beside him (1.0 s) and he steps down as the Restored Prince for 20 s: curse broken, +30% damage, 40% bonus health and the Prince versions of Z, X and C. Faithful Henry's three bands snap 1 s apart in gold shockwaves of 25, 40 and 55 studs; the third stuns. Max 60% of a same-level player's health.
  - CC: knockback 10 and 15 studs on the first two cracks; 1.2 s stun on the third. Counter: The carriage arriving is a 1 s tell and the cracks come 1 s apart: get past 55 studs before the third, or jump each low ring. When the 20 s end he's a Frog with no bands for 8 s: punish him then.
  - Looks like: Eight white horses of light with nodding ostrich plumes and gold chains; each band snaps with a thunder-loud CRACK and a ring of gold and iron-grey light, while the Prince stands tall in a pond-green coat and a small gold crown.

**Awakening: Home in the Carriage of Eight White Horses.** The Frog wears a little gold crown and the Prince's coat flares lily-pond green and gold. Iron Henry wears four bands, the Prince lasts 20 s, and the curse can break again after 14 s. Her Favorite Plaything splits into two golden balls (catch either one). Wait! Take Me With You! lasts 4 s. Henry, the Carriage Is Breaking! snaps four bands, the last one a 65-stud ring. *(Story: The prince and princess rode home together in the white-horse carriage while Faithful Henry stood behind, so happy his heart was finally free.)*

**Combo:** X ball bonk (0.5 s stun) > Z hop onto their head > M1 x3 > C sit on their head > catch the rolling ball (curse breaks, bands snap) > Prince X volley into a wall > V well > F.

## Cinderella (Fable, Form)

*Cinderella swept the hearth for her stepmother and two proud stepsisters until her fairy godmother turned a pumpkin into a golden coach, mice into horses and her rags into a gown, with one warning: the magic ends at midnight. At the ball she outshone everyone and her own stepsisters never knew her, but at the first stroke of twelve she fled down the palace stairs and left a glass slipper behind. The prince's messenger tried it on every foot in the kingdom; the stepsisters pushed and squeezed and could not get it on, but it slid onto Cinderella's foot as if made for her, and she drew its twin from her pocket.*

Sweep from the ashes until the magic strikes, then rule the battlefield in glass and starlight for exactly as long as the clock allows.

**Signature: Until Midnight.** You Shall Go to the Ball! (C) turns her from Cinder into the Belle of the Ball for 15 s: +25% damage, +25% speed and the Ball version of every move. A clock face over her head counts down, the last 3 s ring twelve chimes, and at midnight the twelfth chime bursts in a 20-stud crystal ring (knockback 12) and she is Cinder again. Where she transformed, a glass slipper stays for 30 s: step onto it to start the ball again for 10 s (once per slipper); an enemy who stands on it for 1 s shatters it. *(Story: The fairy godmother's magic was borrowed time that ended at the stroke of midnight, and the glass slipper Cinderella left on the palace stairs was the one piece of the ball that stayed.)*

**Passive: The Good Ones Go in the Pot.** As Cinder, a white dove picks one debuff off her every 4 s in combat. Each debuff picked and each hit she lands as Cinder adds 0.5 s to her next ball (max +6 s), shown as glowing lentils circling the clock. *(Story: When her stepmother tipped lentils into the ashes, Cinderella called the doves of her mother's hazel tree: 'The good ones go into the pot, the bad ones go into your crop.')*

**M1:** Cinder: four hearth-broom sweeps at 10 studs that puff ash (the fourth blinds 0.5 s). Ball: four crystal-heeled spin kicks at 12 studs, each a burst of silver sparkle.

- **Z: Lentils in the Ashes** (aoe, tier 2, 6 s, 32 studs). *Her stepmother tipped a bowl of lentils into the ashes and said she could go to the ball if she picked them all out, and the doves flew down and picked every one.*
  - Tap: Sweep a 25-stud cone of ash and lentils; two white doves dive after it, pecking each enemy hit twice more and picking off one buff each. BALL: the cone becomes a 32-stud fan of silver and gold sparkle and the doves peck three times.
  - Hold: (up to 2 s) The whole flock circles her at 12 studs, catching up to 2 projectiles aimed at her and pecking anyone inside 4 times; at the Ball they also carry her 20% faster.
  - CC: none (strips one buff per enemy hit). Counter: It's a short cone: stay outside 25 studs or behind her. Area attacks scatter the circling flock; spend its projectile catch with a weak shot first.
  - Looks like: A grey puff of ash and tumbling lentils chased by white doves with silver-blue wingtips; at the Ball the ash becomes a glittering fan of starlight.
- **X: It Would Not Fit the Sisters** (projectile, tier 3, 9 s, 45 studs). *When the prince's messenger brought the glass slipper, each stepsister pushed and squeezed with all her might, but her foot would not go in.*
  - Tap: Throw a glass slipper 40 studs; it snaps onto the first enemy's foot: 0.6 s stun, then they hobble (35% slow, no dashing) for 2 s, outwitted like the stepsisters. Combo starter. BALL: throw both slippers 0.2 s apart; a second hit on the same target adds 1 s of hobbling.
  - Hold: Toss it high to a mark up to 45 studs away (0.6 s); it shatters in a 12-stud splash of crystal that makes everyone inside hobble for 1.5 s.
  - CC: 0.6 s stun, then 35% slow and no dashing for 2 s. Counter: The slipper spins slowly enough to sidestep, and the lobbed one shows a sparkling mark for 0.6 s. Hobbled players can still block.
  - Looks like: A spinning crystal slipper trailing starlight clamps onto a foot with a bright chime; the hobbling foot glows blue and wobbles comically.
- **C: You Shall Go to the Ball!** (transform, tier 3, 16 s, 22 studs). *The fairy godmother promised Cinderella she would go to the ball, then touched a pumpkin into a golden coach and her rags into a gown of gold and silver.*
  - Tap: (Cinder) A wand-flick (0.5 s) bursts silver light in 16 studs (knockback 10) and she becomes the Belle of the Ball, leaving a glass slipper on the spot. TAP (Ball): spend 3 s of her clock to throw a second starburst, 22 studs wide (knockback 14).
  - Hold: Bring Me a Pumpkin: a pumpkin swells into a golden coach that carries her 45 studs (steerable, 1.6x sprint, immune to slows), then pops back into a pumpkin that rolls on and bursts in 8 studs. At the Ball it rides 60 studs. Mobility.
  - CC: knockback 10 studs (14 at the Ball). Counter: The 0.5 s wand-flick is the tell: step out of 16 studs. The coach can't hit you, so follow its path and catch her when it pops. Stand on her slipper for 1 s to deny her second ball.
  - Looks like: A spiral of silver and gold glitter swirls up from her feet as her ash-grey dress becomes a midnight-blue gown with a crystal train; the coach is a glowing pumpkin on silver-blue wheels drawn by horses of light.
- **V: Twelve Strokes of the Palace Clock** (zone, tier 4, 20 s, 40 studs). *Cinderella was so happy at the ball that she forgot the time until the palace clock began to strike twelve.*
  - Tap: A giant clock face rises over a 40-stud circle (0.9 s) and strikes twelve over 2.4 s, each chime a crystal ripple (12 light hits). On the twelfth, everyone inside is knocked down 0.8 s and enemy summons and constructs turn into pumpkins, mice or lizards for 4 s (harmless). BALL: it's midnight for her too, so she reverts, but each second left on her clock adds 5% damage (up to tier 5).
  - Hold: Stop the Clock at 11:59: the clock appears over her instead with its hands frozen; her own clock pauses for 5 s while the hands sweep a 20-stud circle around her twice (2 hits).
  - CC: 0.8 s knockdown on the twelfth chime; enemy summons and constructs disabled 4 s. Counter: The clock rises 0.9 s before it chimes and every chime is loud: you have over 3 s to leave the 40-stud circle before the knockdown. Pull your summon out before the twelfth stroke.
  - Looks like: A towering silver and midnight-blue clock face whose numerals glow as it strikes, each chime a ring of crystal light; on twelve, enemy summons pop into bewildered pumpkins, mice and lizards in puffs of glitter.
- **F: If the Slipper Fits** (transform, tier 5, 85 s, 50 studs). *The messenger tried the glass slipper on every foot in the kingdom; it would not fit the stepsisters, but it slid onto Cinderella's foot, and she drew the other slipper from her pocket.*
  - Tap: A herald's trumpet (1.0 s), then a glowing slipper on a velvet cushion tries each enemy within 50 studs (up to 6, 0.25 s each): it doesn't fit, and bursts on them in crystal. Then it fits her: she is Princess of the Kingdom for 20 s with no clock, +35% damage, +30% speed, 40% bonus health and every move in its Ball version, 25% bigger. Max 60% of a same-level player's health.
  - CC: 0.8 s stun per slipper burst. Counter: The trumpet is a 1 s tell: break line of sight or get beyond 50 studs and the slipper can't reach you. When the 20 s end she's Cinder with her transform on cooldown: punish her then.
  - Looks like: A bright trumpet call and a velvet cushion carrying a slipper of pure starlight that darts from foe to foe with a 'nope!' chime; when it fits, a cascade of crystal and midnight-blue light sweeps up into a tiara and a gown of stars.

**Awakening: Kind as She Was Beautiful.** Her rags become soft silver-grey velvet that glitters with ash like starlight, and her clock hands are crystal. The ball lasts 20 s, stepping onto a slipper restarts it for 15 s, and two slippers can stand at once. Lentils in the Ashes leaves its doves circling for 4 s. It Would Not Fit the Sisters bounces to a second enemy. Twelve Strokes of the Palace Clock turns summons into pumpkins for 6 s. If the Slipper Fits lasts 25 s. *(Story: Perrault's tale ends with Cinderella, as kind as she was beautiful, forgiving her stepsisters and inviting them to live with her at the palace.)*

**Combo:** X slipper (0.6 s stun, hobble) > M1 x4 > Z doves > C to the Ball (slipper left) > Ball X double slipper > M1 x4 > V strike midnight early for the big hit > step back onto the slipper for 10 s more > F.

## Momotaro (Fable, Valor)

*An old woman washing clothes in a river saw a giant peach come bobbing downstream, donburako, donburako, and when she and her husband went to cut it open, a baby boy jumped out: Momotaro, the Peach Boy. Grown strong, he set out for Onigashima, the island of ogres who had been raiding the villages, with a pouch of the best millet dumplings in Japan, and a dog, a monkey and a pheasant each asked for one and joined him. The pheasant flew over the fortress walls, the monkey climbed them and threw open the gate, the dog bounded in, and the ogre chief bowed, promised to behave, and handed back every treasure.*

Lead a tiny, fearless army of a dog, a monkey and a pheasant, win their help with millet dumplings, and finish every fight with a peach-blossom sword.

**Signature: Kibi Dango, Best in Japan.** A pouch of 3 millet dumplings hangs at his belt (one regrows every 10 s; all refill out of combat). Holding Z, X or C feeds one to that move's companion (Dog, Monkey, Pheasant): it rushes in for its own strike, then follows him for 12 s and joins every hit he lands. Aim that hold at an ally within 30 studs to toss them the dumpling instead: they become a Companion for 12 s (+15% damage and the animal's gift). Strength of a Hundred (C tap) eats one. *(Story: 'Momotaro-san, Momotaro-san, give me one of the dumplings at your belt': the dog, the monkey and the pheasant each joined his journey for a single millet dumpling.)*

**Passive: Born from the Peach.** He deals +25% damage and posture damage to anything larger than him (giant forms, bosses, oversized monsters) and takes half knockback from them. Each companion (animal or Companion ally) within 20 studs gives him +5% damage reduction (max 15%). *(Story: The boy who jumped out of the peach grew stronger than any grown man in the village, strong enough to sail off and face a whole island of ogres.)*

**M1:** Four peach-steel katana cuts at 10 studs; every hit calls his following companions onto the same target (bite, scratch, peck).

- **Z: Donburako, Donburako** (projectile, tier 3, 7 s, 40 studs). *The giant peach came bobbing down the river toward the old woman, donburako, donburako.*
  - Tap: A slash sends a giant glowing peach bobbing 40 studs along the ground in a gentle weave, bumping every enemy it passes (light hit, 0.2 s flinch). At the end, or when you recast, it bursts open in a 12-stud shower of blossom that pops everyone up 6 studs. Combo starter.
  - Hold: (feed the Dog) The Dog bounds 40 studs to the nearest enemy, bites and holds on (root 0.8 s) and reveals them through walls for 5 s. Tossed to an ally, the Dog's gift is +15% speed and hits that reveal.
  - CC: 0.2 s flinch on bumps; launch 6 studs on the burst; hold root 0.8 s. Counter: The peach is slow: step aside, or hit it once to burst it early, away from you. The Dog runs on the ground with little health: jump it or swat it.
  - Looks like: A peach as tall as a man, glowing pink-gold, bobs along a ribbon of river light to a cheerful drumbeat, then splits into a whirl of peach petals. The Dog is white light in a peach-pink scarf.
- **X: The Iron Gate of Onigashima** (aoe, tier 3, 9 s, 40 studs). *At Onigashima the ogres slammed their great iron gate shut against the Peach Boy, and it fell open when the monkey scaled the wall and he struck.*
  - Tap: A two-handed overhead cut (0.35 s raise) sends a 6-stud-wide line of peach-pink force 32 studs forward. It breaks guard, stuns everyone in the line 0.7 s, and deals double to shields, constructs and summons. Combo starter.
  - Hold: (feed the Monkey) The Monkey grabs his sleeve and they swing 40 studs to any wall top or enemy. It stays 12 s and steals one buff from each enemy it scratches; with no dumpling, it still swings him, then leaves. Tossed, its gift is wall-climbing and a stolen buff on their next hit. Mobility.
  - CC: 0.7 s stun, guard-break. Counter: The cut follows the line he faces after a 0.35 s raise: strafe. Spread out so one line can't catch two of you.
  - Looks like: His blade flashes dawn gold and a wall of pink force splits the ground in a straight line with a taiko boom; the Monkey is a chattering gold-furred blur.
- **C: Strength of a Hundred** (buff, tier 3, 12 s, 50 studs). *Folk say a single bite of the old woman's millet dumplings gave the strength of a hundred men.*
  - Tap: Eat a dumpling (0.4 s): for 6 s he's Peach-Strong, with +30% damage, 14-stud cleaving M1s and immunity to knockback and grabs, and his next hit becomes a 12-stud blossom smash (tier 4, 0.8 s knockdown). Needs a dumpling.
  - Hold: (feed the Pheasant) The Pheasant flies over walls to a 12-stud mark up to 50 studs away, cries (revealing everyone inside for 4 s) and dive-pecks three times, ignoring cover; the last peck pops targets up 5 studs. Tossed, its gift is a double jump and sight through walls.
  - CC: 0.8 s knockdown on the smash; hold launch 5 studs. Counter: Peach-Strong can't be pushed or grabbed, so kite him for 6 s instead of trading. The Pheasant's mark shows where it dives: leave it.
  - Looks like: He pops a skewered dumpling in his mouth and a peach-pink aura flares around him like opening blossoms; the Pheasant is a copper-and-green comet with a sharp cry.
- **V: The Ogre Chief Bows** (summon, tier 4, 16 s, 40 studs). *Beaten by the Peach Boy and his three friends, the ogre chief bowed low, promised never to steal again and handed over all his treasure.*
  - Tap: Point his sword at an enemy within 40 studs (0.6 s, three companion icons circle them) and his friends pin them from three sides: the Dog tugs a sleeve (pull 4 studs), the Monkey tangles their legs (root 0.6 s), the Pheasant flaps in their face (no casting 0.6 s). They kneel and bow (1.0 s stun), dropping a Treasure (heal 6% or a dumpling). Each fed companion adds 15% damage and a Treasure.
  - Hold: Round Up the Island: the three companions circle a 16-stud area within 40 studs for 1.5 s, herding every enemy inside 6 studs toward its center; those still inside at the end kneel (0.6 s stun). No Treasure.
  - CC: pull 4 studs, root 0.6 s, 0.6 s silence, then 1.0 s stun (bow); hold 0.6 s stun. Counter: The three icons circle you for 0.6 s: break line of sight or get beyond 40 studs. Swat a companion as it arrives and its pin is skipped; stop two of them and the bow fails.
  - Looks like: The Dog, Monkey and Pheasant streak in from three sides as white, gold and copper trails with a bark, a chatter and a cry; the target drops to one knee in a ring of peach petals and a tiny chest of glittering ogre treasure pops out.
- **F: Storming Onigashima** (summon, tier 5, 75 s, 50 studs). *The pheasant flew over the walls, the monkey opened the gate, the dog bounded in, and the Peach Boy stormed the ogres' fortress under his banner.*
  - Tap: He plants a banner reading 'Best in Japan' (1.0 s) and all three companions answer, fed or not. Over 3 s in a 50-stud circle, the Pheasant dives on every enemy (revealing them), the Monkey throws open a gate of light that drags them 10 studs toward him, and the Dog pins the nearest (root 1 s). He finishes with a flashing draw-cut across the whole circle. Max 60% of a same-level player's health.
  - CC: root 1 s (Dog); 1.2 s stun on the draw-cut. Counter: The banner is a 1 s tell: leave the 50-stud circle or break line of sight. Area attacks scatter the companions mid-raid, and each one you scatter drops its part.
  - Looks like: A tall white banner with a peach crest and bold brushstrokes, a rolling war drum, three companion trails of copper, gold and white converging, then one great dawn-gold slash across the screen.

**Awakening: Home with the Ogres' Treasure.** His armor turns peach-pink lacquer with a dawn-gold headband, and a tiny treasure cart rolls after him. He carries 4 dumplings and fed companions stay 20 s. Donburako, Donburako sends two peaches. The Iron Gate of Onigashima reaches 45 studs. The Ogre Chief Bows counts all three companions as fed. Storming Onigashima ends with a giant peach landing in the circle's center for a 16-stud splash. *(Story: Momotaro came home pulling a cart heaped with the ogres' treasure, his three friends at his side, and the old couple never wanted for anything again.)*

**Combo:** Z peach burst (launch) > M1 x3 > hold Z (Dog bites, root) > X line cut (0.7 s stun) > C Peach-Strong smash > V Ogre Chief Bows (pick up the Treasures) > F.

## John Henry (Fable, Valor)

*John Henry was the steel-driving man of the American railroad ballads, swinging a hammer in each hand to drive steel into the mountain at the Big Bend Tunnel. When the captain brought in a steam drill to replace the hammer men, John Henry said a man is only a man, but no machine would beat him, and raced it through the rock. He drove fifteen feet while the steam drill only made nine, then laid his hammer down a winner, and he has been a legend in every song since.*

Outwork the machine: every blow counts, the steam drill chugs at your side keeping score, and when you're ahead nothing made of iron can stand in your way.

**Signature: Race the Steam Drill.** In combat a spectral steam drill chugs at his side with a pace gauge: it starts at 6 hits per 10 s and rises by 1 for every 10 s he stays in combat (max 12). His count is the hits he landed in the last 10 s (moves count 2, M1s 1, hits on constructs and summons double). Ahead of the drill: +20% damage, +10% speed and the AHEAD version of his moves. Behind: the drill's whistle pushes him, so his moves recharge 25% faster but deal 10% less. *(Story: The captain set a steam drill against John Henry to see which would drive more steel by the end of the day, and he swore he'd beat it with the hammer in his hand.)*

**Passive: Polly Ann Drove Steel.** +50% damage to summons, constructs, vehicles, shields and Myth Engines, and they deal 20% less to him. While he's stunned, rooted or knocked down, a spectral Polly Ann keeps swinging: his race count rises by 1 every 0.5 s, so a stun never drops him behind. *(Story: In the ballad, when John Henry fell sick his wife Polly Ann picked up the hammer and 'drove steel like a man'.)*

**M1:** Twin 20-pound hammers: left, right, left, then both together in a 12-stud cone (4-hit); every blow rings and counts for the race.

- **Z: Twenty Pounds in Each Hand** (aoe, tier 2, 5 s, 14 studs). *The ballads say John Henry drove steel with a twenty-pound hammer in each hand when other men could barely swing one.*
  - Tap: Swing both hammers in a full spin: two 14-stud sweeps (2 hits) that drag enemies 4 studs inward. AHEAD: a third overhead blow follows for a 0.4 s stagger.
  - Hold: (up to 1.5 s) Plant your feet and drive steel: up to 5 rapid blows, each a 10-stud shockwave in front of you (5 hits, every one counting for the race). You're rooted while hammering but can turn.
  - CC: pull 4 studs; AHEAD 0.4 s stagger. Counter: The spin is short: stay outside 14 studs, then punish the rooted hold from the side or behind.
  - Looks like: Two hammers blur into orange and steel-blue rings with a double 'clang-clang'; held, each blow throws a fan of sparks and a crack of blue light across the ground.
- **X: Shaker, Hold That Steel** (trap, tier 3, 9 s, 35 studs). *A steel driver's shaker held and turned the long steel drill against the rock while John Henry drove it home, blow after blow.*
  - Tap: Hurl a glowing steel drill 35 studs; it drives into the ground at the first enemy's feet (root 1 s). Every hit he lands on them drives the steel deeper, and the third blow bursts it: 0.8 s stun and launch 8 studs. Combo starter. AHEAD: it bursts after two blows.
  - Hold: Drive the steel into any wall or rock within 35 studs; recast within 4 s and a 35-stud crack of blue-white force races from it straight back to you, hitting everything on the line.
  - CC: root 1 s; 0.8 s stun and launch 8 studs on the burst. Counter: The steel flies straight and slow: sidestep. Once rooted, block until the root ends and get away before he lands the third blow.
  - Looks like: A long steel bit wrapped in orange light rings like a bell as it spikes the ground; each blow sinks it with a 'ting' and a ring of sparks until it bursts in a fountain of steel-blue light.
- **C: The Steam Drill Busted** (projectile, tier 3, 12 s, 40 studs). *In the ballad the steam drill broke down and quit while John Henry kept on hammering.*
  - Tap: He hammers the spectral steam drill itself, sending it 40 studs along his aim like an iron cannonball; it bursts in a 16-stud cloud of gears and steam (knockback 15). Each hit he's Ahead by adds 7% damage (up to tier 4), and the drill rebuilds with its pace lowered by 3. BEHIND: the drill won't budge, so its steam shoves him 35 studs forward instead (mobility).
  - Hold: Brace against the drill and let its piston fire you 40 studs in any direction, even up a wall, ending in a hammer uppercut that launches 8 studs. Mobility.
  - CC: knockback 15 studs; hold launch 8 studs. Counter: Keep his count low by blocking and dodging so the drill hits soft or won't fly at all. It travels straight with a loud whistle: step aside.
  - Looks like: A ghostly steam drill of brass and blued steel shrieks as he hammers it away; it tumbles like a cannonball and bursts into spinning gears, bolts and white steam.
- **V: Through the Big Bend Mountain** (aoe, tier 4, 18 s, 70 studs). *John Henry and the steam drill raced to drive the Big Bend Tunnel through the heart of the mountain.*
  - Tap: Wind up both hammers (0.9 s, the drill whistles) and drive them into the ground: a 55-stud tunnel of force bores straight ahead, 10 studs wide, passing through walls, terrain and cover. Everyone in it is dragged along and dumped at the end (0.8 s knockdown), and constructs in the line shatter. AHEAD: 70 studs and tier 5.
  - Hold: Bore the tunnel straight down instead: the ground around him caves into a 24-stud crater (0.6 s knockdown), and he counts as Ahead for 4 s whatever his count.
  - CC: dragged along the tunnel, then 0.8 s knockdown. Counter: The 0.9 s windup and whistle mark the line he faces: strafe out of the 10-stud lane. Walls won't save you; distance from the line will.
  - Looks like: A glowing orange ring tears forward through stone like a train in a tunnel, rock dust and blue steel sparks pouring out the far end with a mountain-deep boom.
- **F: Fifteen Feet to the Drill's Nine** (aoe, tier 5, 80 s, 60 studs). *John Henry drove fifteen feet into the mountain while the steam drill only made nine, then laid his hammer down a winner.*
  - Tap: A 30-stud spectral steam drill roars up (1.0 s) and the last race begins: for 8 s he ignores knockback and each hit digs one foot on a giant gauge against the drill's nine. Then both hammers fall in a 60-stud shockwave, full power at 15 feet. He lays his hammer down: 8 s of bare-fisted M1s beside a glowing monument (allies within 20 studs +15% damage). Max 60% of a same-level player's health.
  - CC: 1.5 s stun within 15 studs of the impact; knockback 20 studs beyond. Counter: He has to land hits to win the race: kite and block for 8 s and the finale lands at half power. The whistle shrieks before the slam and only the center 15 studs stun. While his hammers rest, he fights bare-handed: punish him then.
  - Looks like: A towering ghostly steam drill pounds beside him while a glowing gauge counts his feet against its nine; the finale cracks the ground in a ring of orange and blue-steel light, the drill bursts into gears, and his hammers stand crossed in the earth, ringing like silver and shining like gold.

**Awakening: The Steel-Driving Legend.** His hammers ring like silver and shine like gold, and blue steel sparks fly from every footstep. The steam drill's pace caps at 9 (fifteen feet to its nine). Twenty Pounds in Each Hand's hold strikes 7 times. Shaker, Hold That Steel bursts after two blows (one when Ahead). Through the Big Bend Mountain leaves its tunnel open for 6 s as a lane where allies run 25% faster. Fifteen Feet to the Drill's Nine lets him keep his hammers. *(Story: Every railroad crew that came after sang John Henry's song, and they say his hammer still rings in the mountain.)*

**Combo:** X steel (root) > M1 x2 (two drives) > Z spin (third drive bursts, launch) > hold Z five blows (now Ahead) > C bust the drill > V Big Bend tunnel > F.

## The Firebird (Fable, Element)

*Each night a bird of living flame stole golden apples from the tsar's orchard, and when Prince Ivan lunged for her he caught only a single tail feather, so bright it lit the whole garden. In the ballet, Ivan catches her in the Deathless sorcerer's enchanted garden and sets her free, and she gives him one feather as a promise; when the sorcerer's court surrounds him he waves it, and she comes. Her enchanted dance whirls the whole court around until they tumble, her lullaby sends them to sleep, and Ivan breaks the egg that holds the sorcerer's magic, waking every knight turned to stone.*

You are living flame with wings: scatter burning feathers across the battlefield, call them home through your enemies, and dance a whole court off its feet before you sing it to sleep.

**Signature: Feathers of Flame.** She sheds a burning feather when she dashes or flies (one per 15 studs), when she's hit (max one per 0.5 s) and with her moves. Each feather sticks in the ground for 15 s (max 12 at once), lighting a 6-stud glow: enemies in it are revealed and burn lightly each second, and allies heal 1% per second. Every Feather Flies Home (C) recalls them all through her enemies or gives them to an ally. *(Story: A single feather from the Firebird's tail lit a whole room like a hundred candles, and the feather she gave Ivan brought her back the moment he waved it.)*

**Passive: No Guard Could Catch Her.** Element: M1s from players without Iron Will pass through her flame (5 stamina each). Hold jump in the air to fly at sprint speed for up to 4 s (refills on landing), shedding feathers as she goes. Water and ice hits end her flight. *(Story: Night after night the tsar's sons kept watch in the orchard, and still the Firebird swooped in, took a golden apple and was gone.)*

**M1:** Four flame-wing slashes at 12 studs that throw gold sparks; the fourth sheds a feather at the target's feet.

- **Z: Ivan Caught Only a Feather** (projectile, tier 2, 6 s, 45 studs). *Prince Ivan grabbed for the Firebird in his father's orchard and came away with one glowing tail feather as she flew off beyond thrice-nine lands.*
  - Tap: Flick her tail: three burning feathers fan out 35 studs. Each one hits the first enemy in its path (0.3 s flinch) and sticks in the ground where it stops, as a shed feather. An enemy hit by all three is set Aglow: revealed and burning for 4 s.
  - Hold: Beyond Thrice-Nine Lands: streak 45 studs in any direction (even straight up) as a comet of flame, shedding a feather every 10 studs along the way. Mobility.
  - CC: 0.3 s flinch per feather. Counter: The fan spreads wide: close in so only one feather hits, or slip between them. Stand on a feather for 1 s to stamp it out.
  - Looks like: Three gold-red feathers with comet tails fan out on a bright chime and plant themselves upright, glowing like candles; the comet streak leaves a ribbon of crimson-to-gold flame.
- **X: Take the Bird, Not the Cage** (trap, tier 3, 10 s, 40 studs). *The Grey Wolf warned Ivan to take the Firebird but never her golden cage; he took the cage anyway, and its bells woke the whole palace.*
  - Tap: Fling a cage of golden flame 40 studs; it snaps shut around the first enemy (root 1.2 s; they can still attack out of it) and its bells ring, revealing them for 4 s. When the root ends, or on recast, it bursts in feathers: launch 8 studs and 3 feathers shed around them. Combo starter.
  - Hold: Set the cage as a hidden trap within 20 studs (bells silent, lasts 12 s); the first enemy to step in is caged (root 1.5 s) and the bells ring.
  - CC: root 1.2 s (hold root 1.5 s), then launch 8 studs. Counter: The cage flies in a visible arc: sidestep. A caged foe can still fight, so trade hits from inside; the hidden cage shimmers within 6 studs.
  - Looks like: An ornate gilded birdcage of flame hung with tiny bells slams down around the target, jingling loudly, then bursts open into a spray of glowing feathers.
- **C: Every Feather Flies Home** (projectile, tier 3, 11 s, 60 studs). *However far the Firebird flew, the feather she had given came back to her the moment it was waved.*
  - Tap: Call every shed feather home at once: each flies straight back to her, hitting every enemy it passes through (each feather deals a sixth of the damage; full damage at 6). An enemy pierced by 4 or more feathers is stunned 0.8 s. She heals 2% for each feather she catches.
  - Hold: Wave It and I Will Come: send up to 3 nearby feathers to an ally within 40 studs; they circle the ally for 10 s (+10% damage, their hits burn). Once, the ally can wave them: she streaks to their side from up to 60 studs and the feathers burst in a 12-stud flare.
  - CC: 0.8 s stun at 4+ feathers. Counter: Watch where her feathers lie and never stand between them and her. Stamp feathers out (stand on one for 1 s) to shrink the recall.
  - Looks like: Every feather on the field lifts with a rising chime and streaks home in lines of crimson and gold light, weaving through her foes; she catches them in a fan of flame at her wings.
- **V: Dance of the Enchanted Court** (zone, tier 4, 18 s, 30 studs). *When the Deathless sorcerer's court surrounded Ivan, the Firebird swept in and enchanted them into a wild dance that whirled them round and round until they tumbled.*
  - Tap: She blazes up and starts the dance (0.8 s, a 30-stud ring of firelight): every enemy inside is swept into it for 1.2 s, whirling along the ring unable to attack or cast while flame hits them 4 times, then flung 12 studs outward, dizzy (20% slow, 2 s). She sheds a feather on every dancer.
  - Hold: Dance on the Feathers: every shed feather on the field flares into an 8-stud dance circle instead; enemies standing in one are whirled for 0.8 s (2 hits) and that feather is spent.
  - CC: 1.2 s whirl (counts as a stun), knockback 12 studs, 20% slow for 2 s. Counter: The ring of firelight shows 0.8 s ahead: get out of 30 studs. The hold only works where feathers lie, so stamp them out.
  - Looks like: A ring of crimson and gold flame lights up on a crashing orchestral chord; caught foes spin like tops with sparks trailing from their feet while she whirls at the center in a blur of feathers.
- **F: Lullaby for the Deathless Court** (zone, tier 5, 85 s, 60 studs). *After the dance the Firebird sang a lullaby that sent the whole court to sleep, and Ivan found the egg that held the sorcerer's magic and broke it, breaking every spell.*
  - Tap: She rises and sings (1.2 s), filling a 60-stud circle with drifting golden embers and showering 12 feathers into it. Enemies inside grow drowsy for 2 s (35% slow), then fall asleep for 1.5 s (an ally's hit wakes them). Then the egg breaks: every feather in the circle erupts in a pillar of sunrise light, striking enemies within 6 studs. Max 60% of a same-level player's health.
  - CC: 35% slow for 2 s, then 1.5 s sleep. Counter: Leave the 60-stud circle during the 1.2 s song or while drowsy; a teammate's hit wakes you early. Stamp out feathers near you before the egg breaks so no pillar rises under your feet.
  - Looks like: A soft, shimmering melody; golden embers fall like snow and sleepers drift down with tiny sparkling 'z's, then a glowing egg cracks above her and every feather bursts upward as a pillar of dawn light.

**Awakening: Dawn over the Thrice-Tenth Kingdom.** She becomes a blazing bird-woman with a sweeping tail of twelve white-hot feathers and a crown of sunrise light. Feathers last 25 s (max 18) and their glow heals allies 2% per second. Every Feather Flies Home stuns at 3 feathers. Take the Bird, Not the Cage can catch two enemies. Dance of the Enchanted Court grows to 40 studs. Lullaby for the Deathless Court showers 18 feathers. *(Story: With the sorcerer's egg broken, the knights of stone woke, the captive princesses were free, and the Firebird's light rose over the kingdom like morning.)*

**Combo:** Z three feathers (shed) > X cage (root) > M1 x4 > cage bursts (launch) > C recall through them (stun) > V dance > F.

## The Thunder Sovereign (God Tier, Element)

*Hidden as a baby from a father who swallowed his own children, the youngest son grew up, made the old king vomit up his brothers and sisters, and freed the one-eyed smiths and the Hundred-Handed from the pit below. The smiths forged him the thunderbolt; with it he won ten years of war against the Titans, buried the hundred-headed storm-giant under a burning mountain, and ruled from the highest summit. Whoever climbed too high, a boy driving the sun's chariot or a king faking thunder from a bronze cart, he struck out of the sky.*

You are the ceiling of the sky: anyone who jumps, flies or climbs above you gets the bolt, and the bigger they are, the harder they fall.

**Signature: King of the Sky.** Any enemy more than 5 studs above your feet within 100 studs is Overreaching (a gold crown-glint flickers over their head): your bolt moves turn to strike the nearest Overreaching enemy on their own and deal +15% to them. You deal +5% damage per 10 levels a target has above yours and +20% to anything larger than a player (Forms, giants, bosses), capped at +30% in total. *(Story: No one stood above the king of the high mountain: he struck down the boy who drove the sun's chariot too high, the king who faked thunder from a chariot, and the Titans and giants of the old order.)*

**Passive: The Cyclopes' Gift.** Element: M1 hits from players without Iron Will pass through you as sparks (3 stamina each). Natural lightning never strikes you; in storms, one natural bolt every 8 s hits an Overreaching enemy for you (tier 2, 0.6 s gold ring first). Landing from a fall onto ground lower than where you jumped sends out a 10-stud thunder-shock (tier 1) and costs you no fall damage. *(Story: When he freed the one-eyed smiths from the pit, they thanked him with thunder and lightning, and the sky has obeyed him ever since.)*

**M1:** Four-hit storm-palm string: two crackling jabs, a rising backhand that pops the target 5 studs up (Overreaching for 0.6 s), then a downward thunder-chop that slams them back to the ground.

- **Z: Bolt for the Sun-Chariot** (projectile, tier 3, 6 s, 90 studs). *The bolt he hurled at the boy who lost the reins of the sun's chariot and set the earth burning, knocking him out of the sky into the river.*
  - Tap: Snap a forked bolt in a straight line, 90 studs, near-instant (tier 2). If any enemy within 90 studs is Overreaching, the bolt ignores your aim and strikes the highest one for tier 3, slamming them to the ground: they can't jump, glide or fly for 1.5 s.
  - Hold: (up to 0.8 s) A gold ring opens under the cursor and a vertical bolt drops there 0.5 s after release (12-stud radius, tier 3). Airborne enemies caught are smashed down and bounce 3 studs, a free follow-up.
  - CC: grounded 1.5 s (no jumping or flying); hold: 0.4 s stun on airborne targets. Counter: Stay at or below his height and the tap is only a straight line you can strafe. The hold's gold ring shows 0.5 s before the bolt.
  - Looks like: A gold-white fork with storm-violet edges and a whip-crack; struck fliers fall trailing gold sparks and land in a brief river-blue splash ring.
- **X: Down from the High Summit** (dash, tier 3, 9 s, 70 studs). *He threw himself down from the summit of the high mountain as lightning to strike whoever defied him below.*
  - Tap: Rise as a reversed bolt and strike down on any point in sight within 70 studs, arriving from 40 studs up (a crackling gold ring marks it 0.3 s first). Enemies within 12 studs take tier 3 and are launched 12 studs up, which makes them Overreaching for your Z and C.
  - Hold: Perch on a storm cloud 30 studs above your start for up to 2 s, higher than everyone (Overreaching enemies take a tier 1 auto-spark every 0.5 s), then release to strike down at the cursor.
  - CC: launch 12 studs. Counter: The crackling ring shows his landing 0.3 s early: step out or swing into it. On the cloud he hangs still in the open sky, an easy target for projectiles.
  - Looks like: His body becomes a jagged gold bolt that shoots upward, then forks down into the ring with a thunder snap and a burst of violet sparks.
- **C: Three Hundred Stones** (summon, tier 4, 13 s, 70 studs). *In the war against the Titans, the Hundred-Handed he freed hurled three hundred boulders at once and buried the Titans under them.*
  - Tap: Three hundred-armed giants of grey storm-stone rise around a 30-stud circle within 70 studs and, after a 0.7 s falling shadow, hurl three volleys of boulders into it (tier 3). Overreaching and larger-than-player targets are hit by every boulder at +30% and fliers are knocked out of the air.
  - Hold: The giants reach up instead: every Overreaching enemy within 70 studs is seized by a stone hand and dragged to the ground (tier 4, root 1.2 s), the way the Titans were pinned in the pit.
  - CC: tap: knockdown 0.5 s; hold: root 1.2 s. Counter: Leave the 30-stud shadow in its 0.7 s windup. Against the hold, just don't be airborne or on a roof when he casts: grounded players are never grabbed.
  - Looks like: Grey stone giants with a hundred arms each, veined with violet lightning, loom out of the ground; boulders trail gold sparks and burst into dust and light.
- **V: Mountain on the Storm-Giant** (aoe, tier 5, 20 s, 80 studs). *He finished the hundred-headed storm-giant by throwing a whole mountain on him; the giant still breathes fire under it, the burning mountain.*
  - Tap: Tear a smoking mountain out of the earth and hurl it onto a point within 80 studs: its shadow grows for 1.2 s, then it crashes down in a 30-stud crater (tier 5) and smoulders for 4 s (tier 1 per second, 20% slow inside). Giants, Forms and bosses take +30% from the impact (within the King of the Sky cap).
  - Hold: Keep the mountain overhead for up to 1.5 s, steering its shadow, then drop it with a 50-stud shockwave that knocks every enemy 20 studs away and grounds fliers for 2 s.
  - CC: impact center (10 studs): 0.8 s stun; hold: knockback 20 studs. Counter: The growing shadow shows the exact landing 1.2 s early; get out of the center. The lift is slow: any stun during it cancels the throw.
  - Looks like: A violet-grey peak with glowing orange vents and a crown of thunderheads, a black shadow spreading below it, an earth-shaking boom and a plume of ash and gold embers.
- **F: Thunder That Ended the Titans** (zone, tier 6, 95 s, 120 studs). *The last battle of the ten-year war, when he hurled the smiths' thunderbolts without pause until the earth burned, the sea boiled and the Titans fell into the pit.*
  - Tap: After a 1.5 s windup (you rise 50 studs on a thunder throne as 120 studs of sky turn violet-black), storm the area for 9 s: anyone airborne is struck, each enemy gets a gold ring and a bolt every 1.5 s (tier 2), and you hurl three aimed bolts (tier 5). A 60-stud strike at your aim ends it (tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Skip the three bolts and pour the whole storm into one throw: after 2 s of gathering, a 90-stud strike lands at the cursor (tier 6, same cap).
  - CC: Cyclopean bolt: 1 s stun; final strike: 1.5 s stun at its center, knockback 25 studs. Counter: Stay grounded and under cover: roofs and overhangs block the ring bolts, and only the three aimed throws can reach you. He hangs still 50 studs up for the whole storm: dealing 30% of his max health in 3 s knocks him off the throne and ends it.
  - Looks like: The whole sky blacks out to storm violet, a colossal crown of gold-white lightning hangs over him, forked strikes walk the ground and rolling thunder shakes every camera in range.

**Awakening: Victor of the Titans.** He wears a crown of standing lightning and a golden eagle circles his head. King of the Sky now marks enemies only 3 studs above him and fliers take +25% instead of +15%. Bolt for the Sun-Chariot forks into two Overreaching targets. Down from the High Summit gets a second charge. Three Hundred Stones throws a fourth volley. Thunder That Ended the Titans lasts 11 s and its final strike follows his aim while he holds. *(Story: When the Titans fell, the three brothers drew lots for the world, and the youngest drew the sky.)*

**Combo:** M1 x3 (pop-up) > Z tap (auto-bolts the popped target down) > X (launch 12) > hold C (drag the fliers down) > V > M1 x4.

## The One-Eyed Wanderer (God Tier, Valor)

*The wandering king gave one of his eyes to drink from the well of wisdom under the World Tree's root, then hung for nine nights on the windswept Tree, pierced by his own spear, until he looked down, seized the runes and fell screaming. He rode an eight-legged grey steed, threw a spear forged by dwarves that never missed, and sent two ravens, Thought and Memory, over the world every morning. He knew how the end of the world would go, the wolf, the fire, the fall, and rode out to meet it anyway.*

Every move is a bargain: pay in blue rune-light to carve a rune into it, and make the spear that never misses worth the price.

**Signature: The Price of Wisdom.** Holding any move pays health instead of charging: 6% of your max health (12% for C and F) leaves you as blue rune-light and is carved into the move as its rune version. Paid health becomes a Debt bar that returns at 1.5% of max health per second after 3 s without taking damage, and paying can never take you below 10% health. Each rune carved this fight gives +3% damage (max +15%). *(Story: He paid an eye at the well for one drink of wisdom and paid himself, hung nine nights on the Tree, for the runes: everything he knows was bought.)*

**Passive: Thought and Memory.** Two ravens circle you. Every 8 s Thought flies out and reveals hidden or invisible enemies within 60 studs for 2 s (every 5 s while you carry Debt). Memory perches on the last enemy you hit with a rune move and shows you their move cooldowns for 4 s. *(Story: His two ravens flew over the whole world each morning and came home at dinner to whisper everything they had seen into his ears.)*

**M1:** Five-hit spear-and-staff string: two wanderer's-staff jabs, a spinning sweep, a long spear thrust and a rune-lit butt-strike that knocks the target 8 studs.

- **Z: Thrown Over the Host** (projectile, tier 3, 7 s, 110 studs). *In the first war between the gods he threw his spear over the enemy host to give them all to himself, the first spear cast in any battle.*
  - Tap: Hurl the spear that never misses at the enemy under your cursor: it homes at a steady speed for up to 110 studs, loses them only if they break line of sight, and flies back to your hand, hitting again on the way (tier 3 in total).
  - Hold: RUNE (pay 6%): the spear arcs high over a 25-stud area around the target and every enemy under its arc is Given: struck once (tier 3) and taking +15% damage from you and your allies for 5 s.
  - CC: none; rune: Given for 5 s (+15% damage taken). Counter: Break line of sight behind any wall or pillar to shake the tap. The rune arc is slow and high: leave its blue shadow before it falls.
  - Looks like: A grey ash-wood spear wrapped in glowing blue runes with a soft homing whine; Given enemies carry a faint blue spear-rune over their heads.
- **X: Eight Hooves Over the Gate** (dash, tier 3, 10 s, 70 studs). *His eight-legged grey steed, the best of all horses, ran over sea and sky and leapt the gate of the dead without touching it.*
  - Tap: The grey steed bursts out of mist and you ride it 60 studs at a full gallop, trampling every enemy in the path (tier 3) and knocking them 6 studs up, a combo starter. You dismount where it stops.
  - Hold: RUNE (pay 6%): the steed clears the gate: a 45-stud-high leap over walls and roofs that lands up to 70 studs away with an eight-hoof stamp (15 studs, tier 3, root 1 s).
  - CC: knock-up 6 studs; rune: root 1 s. Counter: The mist puff shows the charge lane a beat early: sidestep it. The rune leap is high and visible, so stand at the edge of its landing shadow and hit him as he lands.
  - Looks like: A pale grey horse with eight legs and a mane of blue mist, hooves striking rune-sparks; the gate leap leaves a ghostly blue arc in the air.
- **C: Nine Nights on the Windy Tree** (stance, tier 4, 14 s, 40 studs). *He hung nine nights on the windswept Tree, wounded by his own spear, given to himself, with no bread or drink, until he looked down and took up the runes.*
  - Tap: A branch of the World Tree rips up through the ground at a point within 40 studs: enemies within 10 studs are hoisted 10 studs and hang there 1 s (tier 3), helpless for your spear.
  - Hold: RUNE (pay 12%, the full price): hang yourself on the branch for 2 s, rooted but taking 50% less damage and immune to stuns. When you drop you seize the runes: your next 3 holds cost no health and the branch whips down in a 20-stud ring (tier 4).
  - CC: tap: 1 s stun (hoisted); hold: self-root 2 s. Counter: The rune circle cracks open 0.4 s before the branch rises. While he hangs, back off instead of hitting him and punish the ring slam, which glows before it lands; his Debt is high afterwards.
  - Looks like: A huge ash branch tears up through a blue rune circle; hanging, he sways in a wind that blows only around him while rune-light pours down the trunk.
- **V: Choosers of the Slain** (summon, tier 5, 18 s, 80 studs). *His shieldmaidens rode over every battlefield to choose who would fall and carry the chosen up to his hall.*
  - Tap: Nine shieldmaidens dive out of the clouds onto a 40-stud area within 80 studs (gold rings 0.8 s first), each spear-strike tier 2 to anyone below. The enemy with the lowest health inside is Chosen: all nine strike them together (tier 5).
  - Hold: RUNE (pay 6%): the shieldmaidens choose your side: they ring you and every ally within 20 studs for 3 s, and each blocks one incoming hit and strikes the attacker back (tier 2).
  - CC: Chosen: 0.8 s stun. Counter: The gold rings show 0.8 s early and the Chosen is always the lowest-health enemy inside: heal, or step out before they dive. The hold blocks only nine hits: spread damage with fast attacks.
  - Looks like: Nine armored riders of white-gold light with blue-feathered helms dive in spirals, horns sounding; the Chosen is lit by a single shaft of light before they strike.
- **F: Song of the Eighteen Charms** (zone, tier 6, 95 s, 120 studs). *After the nine nights he knew eighteen charms: to blunt enemy blades, stop arrows in flight, break fetters, quench fire, calm the wind, and a last one he told to no one.*
  - Tap: After a 1.5 s windup (the World Tree's silhouette fills the sky over 120 studs), chant for 9 s, rooted for the first 4. Enemy projectiles inside stop and fall, enemies deal 25% less, allies shake off roots and stuns, and 18 rune-stones drop on enemies (0.6 s ring each, tier 3). The Eighteenth ends it: a 40-stud rune blast at your aim (tier 6). Caps at 65% of a same-level player's health.
  - Hold: RUNE (pay 12%): the spear joins the song, flying on its own between the three nearest enemies during the chant (tier 2 per pass), and the Eighteenth grows to 60 studs.
  - CC: rune-stones: 0.3 s flinch; the Eighteenth: 1.5 s stun, knockback 20 studs. Counter: Projectiles fail inside the Tree's shadow, so close to melee while he's rooted in the first 4 s. Every rune-stone shows its ring 0.6 s early and the Eighteenth's circle glows for 1 s.
  - Looks like: A colossal blue World Tree glows against the sky, runes fall like burning hail, arrows freeze in the air, and his voice echoes in a deep chant over the whole area.

**Awakening: The Allfather on the High Seat.** His missing eye now burns as a blue star in its socket and Thought and Memory grow to the size of eagles. The Price of Wisdom costs 4% (8% for C and F) and the first hold every 15 s is free. Thrown Over the Host makes a second homing pass at a new target. Nine Nights on the Windy Tree's tap hoists in a 15-stud radius. Song of the Eighteen Charms lasts 11 s and blunts enemy damage by 35%. *(Story: From his high seat he could look out over all nine worlds at once and see everything that happened in them.)*

**Combo:** M1 x4 > X (knock-up) > Z tap > C tap (hoist) > hold Z (rune: Given) > V on the Chosen.

## The Weigher of Hearts (God Tier, Form)

*The jackal-headed god wrapped the murdered green-skinned king in linen and made the first mummy, and from then on he led every soul through the dark to the Hall of Two Truths. There he set each heart on a scale against the feather of truth while the ibis-headed scribe wrote the verdict. A heart that balanced walked on to the Field of Reeds; one heavy with wrongs was thrown to the Devourer, part crocodile, part lion, part hippo.*

Every enemy's heart hangs over the fight like a price tag: punish the cruel twice as hard, spare the gentle, and let the Devourer sort out the rest.

**Signature: Heavy Hearts.** Every enemy carries a heart weighed by the damage they dealt in the last 20 s, shown as a small gold scale over their head. If it outweighs the feather (more than 15% of their own max health), they are Judged: your hits deal +20% to them and the Devourer takes them first. If it is lighter, they are Spared: your hits on them deal 15% less, but each move that hits a Spared target heals you 4% of your max health. *(Story: In the Hall of Two Truths each heart was weighed against the feather of truth: heavy hearts went to the Devourer, light ones walked on to paradise.)*

**Passive: Linen of the First Mummy.** Each hit on a Judged enemy winds a strip of glowing linen around them; at 5 strips they are Wrapped for 2 s: slowed 30% with healing halved. Form: +15% max health and your claw M1s reach 10 studs. *(Story: He embalmed and wrapped the murdered king so carefully that the body could live again: the first mummy.)*

**M1:** Four-hit jackal-claw string with long reach: two raking swipes, a spinning backhand and a lunging bite that throws gold dust; every hit on a Judged target winds linen.

- **Z: Feather of Truth** (projectile, tier 3, 6 s, 80 studs). *The single ostrich feather of truth that sat in the other pan of the scale against every heart.*
  - Tap: Flick a golden feather 80 studs. On a Judged target it lands like a blade (tier 3) and shows their scale to everyone for 5 s; on a Spared target it is a soft touch (tier 2) that heals you 4%.
  - Hold: Stand the feather in the ground as a 15-stud weighing circle for 5 s that re-weighs everyone inside every second; Judged enemies in it are slowed 25% and take tier 1 per second.
  - CC: none (Judged: 0.3 s flinch); hold circle: 25% slow. Counter: Fight clean and the feather barely scratches you. The weighing circle is small and static: walk out of it.
  - Looks like: A tall gold feather that spins like a dart and chimes on impact; the circle is a ring of lapis hieroglyphs with a tiny scale tipping above each enemy.
- **X: Between the Gates of the Dead** (construct, tier 3, 10 s, 60 studs). *As guide of the dead he led each soul through the gates of the underworld to the hall of judgment, opening the way for those who were ready to pass.*
  - Tap: Raise two black pylon-gates, one at your feet and one up to 60 studs away, for 6 s: you and allies who walk into either gate step out of the other. Each time you pass through, a gold path flashes between them: enemies on it are weighed and thrown 8 studs up (tier 3), a combo starter; Judged ones also gain a linen strip.
  - Hold: Open a single gate on an enemy within 40 studs. A Judged target is pulled through it and thrown out at your feet (tier 3); a Spared target is pushed 15 studs away and you heal 4%.
  - CC: launch 8 studs; hold: pull to him, then 0.6 s stun. Counter: The gates are fixed: don't stand on the line between them. Break one (8% of his max health) to close the road.
  - Looks like: Two tall obsidian pylons carved with lapis jackals rise from gold sand; the passage between them is a corridor of gold light, and stepping through leaves gold dust in the air.
- **C: The Forty-Two Judges** (zone, tier 4, 14 s, 30 studs). *The forty-two judges of the hall, before whom every soul had to swear it had never done each of forty-two wrongs.*
  - Tap: A hall of 42 seated judges rises in a 30-stud ring around you for 5 s and weighs every enemy inside at once. Judged enemies take a tier 4 verdict strike; Spared enemies are pushed gently out of the ring and heal you 4% each.
  - Hold: (up to 2 s) Speak the Negative Confession: every hit you take adds double its damage to the attacker's heart, and on release everyone who struck you is weighed with a tier 4 verdict.
  - CC: verdict: 0.8 s stun on Judged targets. Counter: Stay light: stop dealing damage for a few seconds before he casts and you are just pushed out. Against the hold, don't hit him; wait 2 s and punish.
  - Looks like: Forty-two tall seated figures of black glass with gold eyes rise in a circle; a verdict is a falling bar of gold light and the boom of a gavel-drum.
- **V: Jaws of the Devourer** (grab, tier 5, 19 s, 70 studs). *The Devourer of the Dead crouched beneath the scales to eat any heart heavier than the feather; to be eaten was to die a second time, forever.*
  - Tap: The scale pit opens under a 25-stud circle within 60 studs (gold cracks 1 s first) and the Devourer bursts up: the heaviest Judged enemy inside is caught in its jaws for 1.2 s (tier 5) and everyone else inside is knocked down (tier 4). If no one is Judged it only snaps (tier 4) and you heal 8%.
  - Hold: Send the Devourer prowling: it charges 70 studs toward the heaviest heart in range, smashing through anyone in the way (tier 4, knockdown) and catching the target if it reaches them (1.2 s, tier 5).
  - CC: caught in the jaws: 1.2 s stun; others: knockdown 0.6 s. Counter: The gold cracks give 1 s to leave the circle. The prowling charge runs straight at the heaviest heart: that player should break line or dodge sideways at the last moment.
  - Looks like: A colossal beast with a crocodile's jaws, a lion's mane of gold flame and a hippo's bulk erupts from a lapis pit, jaws snapping shut with a sound like a temple door.
- **F: Hall of Two Truths** (transform, tier 6, 100 s, 120 studs). *The weighing itself: the heart on one pan, the feather on the other, the jackal at the plumb line, the scribe writing and the Devourer waiting below.*
  - Tap: After a 1.5 s windup (the sky over 120 studs turns dusk-gold), become a 40-stud jackal-headed judge for 14 s: +40% max health, 25-stud claw sweeps (tier 4). Every 3 s the temple-sized scale weighs every enemy inside: Judged ones get a falling verdict (0.7 s ring, tier 5) and the Devourer bites the heaviest; Spared ones are knocked down and heal you 5% each. Caps at 65% of a same-level player's health.
  - Hold: (optional) Set a single heart on the scale: the heaviest enemy is chained to the balance by a gold cord for the whole form and every weighing strikes them as Judged (still 65% capped).
  - CC: verdict: 1 s stun; Devourer bite: 1.5 s stun. Counter: Deal little damage before he casts and you are Spared: knocked down, never broken. Each verdict ring shows 0.7 s early. He is huge and slow to turn: stay behind his legs and burn his health.
  - Looks like: A towering obsidian jackal-judge with lapis and gold collar, a balance the size of a temple swinging overhead, hieroglyphs scrolling across the dusk-gold sky.

**Awakening: Guardian of the Scales.** His jackal head is lapis and gold, a small golden balance floats over his shoulder and the ibis-headed scribe's reed writes beside him. Heavy Hearts: the feather threshold drops to 10% and Spared targets heal him 6%. Feather of Truth throws three feathers in a fan. Between the Gates of the Dead's gates stand 10 s and reach 90 studs apart. Jaws of the Devourer catches the two heaviest hearts. Hall of Two Truths weighs every 2 s. *(Story: No heart, not even a king's, was weighed by anyone but the jackal: even the gods waited for his plumb line to settle.)*

**Combo:** Z tap (weigh) > X (gates: walk through to launch a Judged target) > M1 x4 (linen) > C tap (verdict) > V.

## The World Serpent (God Tier, Form)

*The trickster's child by a giantess was thrown into the ocean by the Allfather and grew until it circled the whole world and bit its own tail. The thunder god once hooked it on a fishing line baited with an ox head and was a heartbeat from killing it before the frightened giant in the boat cut the line; in a giant-king's hall he could lift only one paw of a grey cat that was the serpent in disguise. At the end of the world it rises, floods the land and blows venom over sea and sky; the thunder god kills it, walks nine steps and falls dead from its poison.*

Draw a circle and the fight is inside it with you: wall foes in with your own body, then let your venom count down their every step.

**Signature: The Endless Circle.** Your body leaves a glowing teal trail on the ground that lasts 6 s; when you cross your own trail and close a loop, enemies inside are Encircled for 4 s and the coil is a solid wall to them (12% of your max health in damage to one segment opens a gap). Your venom counts Nine Steps: a poisoned enemy gets 9 green marks, one ticks off for every 4 studs they move (a dash ticks 3), and the ninth bursts (tier 3, 0.5 s stagger). Standing still lets the venom fade after 6 s. *(Story: It ringed the world holding its own tail, and its venom killed even the thunder god, nine steps after his last blow.)*

**Passive: Grew in the Deep.** Form: +18% max health and you swim at full sprint speed. Each second you spend inside a loop you closed, you regenerate 1.5% of your max health and your coils grow (+5% M1 reach per stack, max 5, lost when you leave the loop). *(Story: Thrown into the sea as a hatchling, it grew in the dark water until it could hold the whole world in its coils.)*

**M1:** Four-hit coil string: a tail lash, a body slam, a sweeping tail circle that draws a short arc of trail, and a fanged lunge that starts Nine Steps.

- **Z: The Ninth Step** (projectile, tier 3, 6 s, 60 studs). *The thunder god's last nine steps, walking away from the dead serpent before its venom dropped him.*
  - Tap: Spit a venom glob 60 studs (tier 2) that starts Nine Steps on the target. Hitting a target that is already counting knocks 3 marks off at once, and their burst deals tier 3 when it comes.
  - Hold: Spray a 30-stud cone of venom mist that hangs in the air for 3 s; enemies who touch it count from 6 steps instead of 9.
  - CC: burst: 0.5 s stagger. Counter: Stand still or walk carefully and the count barely moves; the venom fades in 6 s. Dashing ticks 3 steps, so don't panic-dash.
  - Looks like: A glossy venom-green glob with a hiss; nine small green fang-marks circle the victim's feet and wink out one by one, the last with a sharp green pop.
- **X: Cast into the Deep** (dash, tier 3, 9 s, 70 studs). *The Allfather threw the young serpent into the deep sea that rings the world, where it sank and grew.*
  - Tap: Lunge 50 studs as a striking serpent, leaving trail behind you; the first enemy bitten takes tier 3, starts Nine Steps and is knocked 8 studs up, a combo starter.
  - Hold: Sink into ground or water and swim up to 70 studs for up to 2 s as a teal ripple (the buried path still counts as trail), then burst up under the cursor, launching enemies within 10 studs (tier 3).
  - CC: knock-up 8 studs; hold: launch 10 studs. Counter: The lunge is a straight line: sidestep. The ripple shows exactly where he swims: jump as it reaches you.
  - Looks like: A long teal-and-gold serpent body whips forward, scales flashing; underground, a ripple of sea-green light and sand races toward the target.
- **C: The Giant-King's Grey Cat** (counter, tier 3, 13 s, 25 studs). *In the giant-king's hall the thunder god was dared to lift a grey cat and could raise only one paw: the cat was the World Serpent in disguise, too vast to move.*
  - Tap: Curl into a huge grey cat for 1.5 s: you can't be knocked back, launched, pulled or grabbed, and anyone who tries is stunned 0.8 s and counts Nine Steps from 6. Then you uncoil in a 15-stud tail sweep (tier 3) that draws a full circle of trail, closing a loop at once.
  - Hold: Stay the cat for up to 3 s, drawing a 25-stud circle of trail that closes the moment you release: everyone inside is Encircled.
  - CC: anyone who tries to move him: 0.8 s stun. Counter: Plain damage still works on the cat: shoot it, don't grab or push it. Step out of the 25-stud circle before he releases the hold.
  - Looks like: A giant smoke-grey cat with sea-green eyes and a tail that trails teal light; it sits heavy as a mountain, one paw lifting slightly when struck.
- **V: Hooked on the Ox-Head** (aoe, tier 5, 19 s, 60 studs). *Hooked on the thunder god's ox-head bait, it reared out of the sea glaring and spitting venom until the terrified giant cut the line and it sank back.*
  - Tap: Rear up as a 40-stud serpent head (1 s windup, the ground bulges) and crash down on a 30-stud area within 60 studs (tier 5). The crash leaves a ring of trail around the crater, Encircling everyone inside, and throws a 50-stud surge of seawater outside it that knocks enemies 18 studs.
  - Hold: Stay reared for up to 2 s with the broken hook in your jaw, spewing venom over a 45-stud cone (Nine Steps from 5 on everyone hit), then crash.
  - CC: crash center: 1 s stun; surge: knockback 18 studs. Counter: The ground bulge shows the landing 1 s early. Get outside the 30-stud crater: the surge pushes you away from his loop instead of into it.
  - Looks like: A colossal teal head with a bronze hook and a frayed line in its jaw towers over the field, then slams down in a burst of sea spray and gold light.
- **F: Girdle of the World** (transform, tier 6, 100 s, 120 studs). *At the end of the world the serpent let go of its tail and heaved onto the land, flooding it with the sea and blowing venom over all the sky.*
  - Tap: After a 1.5 s windup (a 120-stud teal ring rises), become the World Serpent for 12 s, your body ringing the area and Encircling everyone inside (a gap stays open 1.5 s). The sea floods in (20% slow), venom rains (Nine Steps, bursts tier 4), and head and tail strike anywhere inside (0.8 s marker, tier 5). The ring tightens 15 studs every 3 s. Caps at 65% of a same-level player's health.
  - Hold: (optional) Bite your tail at once: the ring closes with no gap but starts at 80 studs and lasts 9 s.
  - CC: head strike: 1.2 s stun; tail sweep: knockback 15 studs. Counter: Run for the gap in the first 1.5 s, or deal 12% of his max health to one segment to open a new one. Every strike shows its marker 0.8 s early, and standing still in the flood stops the venom ticking.
  - Looks like: A serpent big enough to wall in the battlefield rises from the earth in a ring of teal and gold, sea water pours in and green venom falls from the sky like rain.

**Awakening: Risen at the World's End.** His scales turn storm-teal ringed with gold and venom drips from his fangs like green starlight. The Endless Circle: the trail lasts 9 s and Encircled enemies start counting Nine Steps from 6. The Ninth Step spits three globs in a fan. Cast into the Deep swims 100 studs. The Giant-King's Grey Cat lasts 2 s. Girdle of the World forms a double ring and the inner ring tightens twice as fast. *(Story: On the last day it rose from the sea, and the god who killed it did not survive its venom.)*

**Combo:** M1 x3 (trail arc) > X tap (bite, knock-up) > Z > C tap (closes a loop) > V crash inside the loop.

## The Broken Moon (God Tier, Element)

*Before the war she was the moon goddess who watched over night travelers, the lantern every lost walker looked up to on the road home. When a city-sized Myth Engine fired the war's final blow at the world, she turned her face toward it and took the shot herself. She broke into three pieces that still hang in the sky, Crescent, Half and Full: she chose to shatter rather than let the world below her break.*

Turn the broken moon overhead to change your own gravity, light the road for your friends, and take the blow for them when it matters.

**Signature: Three Pieces.** Three moon pieces hang over you and one is aligned (lit) at a time: Crescent (light gravity: +20% speed, longer jumps, moves reach 25% farther), Half (balanced gravity: 15% damage reduction, moves also shield allies they touch for 5% of max health) or Full (heavy gravity: +20% damage, moves slam enemies down). The alignment turns one step on its own every 12 s and whenever you cast C, and every move changes with the aligned piece. Shields you give are 25% stronger under Half. *(Story: She broke into exactly three pieces taking the Myth Engine's shot, and the pieces still turn in the sky, each one a different face of her.)*

**Passive: Lantern for Night Travelers.** Element: M1 hits from players without Iron Will pass through you as silver mist (3 stamina each). Allies within 40 studs are lit by your moonlight: you see their health, and you move 30% faster toward any of them below 30% health. You fall at 60% speed and can hover for 1.5 s. *(Story: She watched over night travelers, the light that showed lost walkers the road home.)*

**M1:** Four-hit moon-palm string: two silver crescent swipes, a rising palm and a gravity press that shoves the target 10 studs (under Full it slams them down instead).

- **Z: Light on the Lost Road** (aoe, tier 3, 7 s, 80 studs). *The moonlight she laid on the roads so night travelers could find their way home.*
  - Tap: Drop a 12-stud column of moonlight on a point within 80 studs after a 0.4 s silver circle (tier 3). Crescent: the column sweeps 25 studs along your aim. Half: allies inside gain a 10% max health shield. Full: enemies inside are slammed down and can't jump for 1.5 s.
  - Hold: Lay a 70-stud road of moonlight along your aim for 5 s: allies on it move 25% faster and enemies who cross it are pinned in its light (root 0.6 s, once each).
  - CC: Full: grounded 1.5 s; hold: root 0.6 s. Counter: It needs open sky: indoors or under a roof the column can't reach you. The silver circle shows 0.4 s before it falls.
  - Looks like: A soft silver pillar edged in rose light falls with a chime like a struck glass; the road is a ribbon of pale moonlight with drifting motes.
- **X: The Pieces Fell Upward** (dash, tier 3, 10 s, 55 studs). *When she broke, her pieces did not fall on the world they had saved: they fell upward into the sky and stayed there.*
  - Tap: Flip your own gravity and fall 55 studs in any direction, straight up included, then drift. Recast to crash down with a 20-stud shockwave that launches enemies 10 studs (tier 3), a combo starter. Crescent gives one extra flip in the air; Half lets one touched ally fall with you; Full doubles the shockwave's radius.
  - Hold: Take an enemy with you: seize one enemy within 8 studs and fall 30 studs upward together, then let go so they drop to a knockdown landing (tier 3).
  - CC: launch 10 studs; hold: knockdown 0.8 s. Counter: She drifts slowly at the top of the fall: shoot her there. The crash shockwave glows around her for 0.3 s before it hits.
  - Looks like: She tumbles upward through a ring of violet light, trailing silver dust; the crash cracks the ground in a crescent pattern.
- **C: Turn Your Face** (counter, tier 4, 12 s, 40 studs). *The moment she turned her face toward the Myth Engine to take the last blow of the war herself.*
  - Tap: Turn the pieces one step and release a 30-stud gravity pulse shaped by the new alignment (tier 3): Crescent throws enemies 20 studs away, Half lifts them weightless for 1 s, Full pulls them 15 studs inward and slams them down.
  - Hold: (up to 2 s) Take the blow for someone: a moonlight shield covers you or an ally within 40 studs and absorbs up to 30% of max health. Whatever it absorbed cracks and bursts outward when you release (up to tier 4, 20 studs).
  - CC: Crescent: knockback 20 studs; Half: 1 s weightless; Full: knockdown 0.6 s. Counter: Watch which piece lights up: it tells you what the pulse will do. Don't feed the shield: stop hitting it and its burst is weak.
  - Looks like: The three pieces overhead rotate with a deep bell tone and a ring of gravity ripples outward; the shield is a cracked silver disc that splinters into rose-white shards.
- **V: Belt of Broken Light** (aoe, tier 5, 18 s, 70 studs). *The belt of moon debris that still circles between her three pieces, the wreckage of the night she broke.*
  - Tap: A 40-stud ring of moon debris spins up around you for 3 s; enemies inside are caught in orbit, swung around you twice and flung 30 studs outward (tier 4). Crescent: a faster orbit that throws 45 studs. Half: the debris blocks projectiles aimed at you and allies inside. Full: enemies are slammed into the ground instead of flung (tier 5).
  - Hold: Throw the belt: the debris ring flies to a point within 70 studs and orbits there for 3 s, catching enemies inside the same way.
  - CC: orbit: 1.2 s stun then knockback 30 studs; Full: 1 s stun. Counter: The debris gathers for 0.6 s before the orbit catches: dash out of the 40-stud ring. Iron Will lets you break orbit early at the cost of stamina.
  - Looks like: Glittering silver rocks and rose-lit dust whirl in a wide halo, pulling caught players in a smooth spiral before flinging them out with a whoosh.
- **F: The Night She Broke** (aoe, tier 6, 100 s, 120 studs). *The war's final blow: a city-sized Myth Engine fired at the world, and she turned her face to it, took the shot and broke into three.*
  - Tap: After a 2 s windup (a city-sized Myth Engine charges on the black horizon), every ally within 120 studs gets a 40% max health shield for 6 s. The beam fires at your chosen point; you take it and shatter, and three pieces crash on enemies (1.2 s shadow each): Crescent (30 studs, tier 4), Half (40 studs, tier 4), Full (50 studs, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Steer each falling piece's shadow yourself for up to 1 s before it lands.
  - CC: Full crater: 1.5 s stun, knockback 25 studs; other pieces: knockdown 0.6 s. Counter: Each piece throws a shadow 1.2 s before it lands: leave it. Hit her during the 2 s windup while she floats still, or break her allies' shields before the pieces fall.
  - Looks like: A blinding white beam splits the black sky and breaks on a silver disc; the moon shatters into three glowing pieces that fall trailing violet fire and rose dust.

**Awakening: Whole for One Night.** Her three pieces orbit close around her head like a broken crown and her rose glow brightens to full moonlight. Three Pieces: she can align two pieces at once (both effects at 70%). Light on the Lost Road drops three columns in a crescent. Turn Your Face's shield covers two allies at once. The Night She Broke drops a fourth piece at the center, the whole moon's reflection (tier 4). *(Story: From one spot in the Wound, at 3:12 at night, the three pieces line up in the floodwater's reflection and she looks whole again.)*

**Combo:** Z under Full (grounded) > M1 x3 > X recast crash (launch) > C tap (turn to Full: slam) > V.

## The Fire-Thief (God Tier, Valor)

*The titan whose name means forethought shaped people out of clay and tricked the king of the gods into choosing bones wrapped in fat as the gods' share of every sacrifice. When fire was taken from people as punishment, he stole it back from heaven hidden in a hollow fennel stalk. For that he was chained to a peak in the Caucasus, where an eagle came every day to tear at him and every night his wounds grew back, until a passing hero shot the eagle and broke the chains.*

Rob the enemy of time itself: every hit makes their cooldowns longer and yours shorter, and you hand the stolen fire to your friends.

**Signature: Steal and Give.** Every hit you land steals Fire: the target's running cooldowns grow by 0.4 s and yours shrink by the same, and you bank 1 Fire (max 10, shown as embers in your chest). Giving Fire to an ally takes 1 s off their cooldowns per Fire and lights their next hit. Chained, his wounds regrow: while you are stunned, rooted, grabbed or slowed, you regenerate 3% of your max health per second. *(Story: He stole fire from the gods to give it to people; chained to the rock, his torn body healed every night.)*

**Passive: Fire in a Hollow Stalk.** While you carry 5 or more Fire, your M1s ignite for 2 s. Banked Fire is never lost when you are knocked down. Every Fire you give away also shields you for 2% of your max health. *(Story: He carried the stolen ember inside a hollow fennel stalk, where it smouldered unseen all the way down from heaven.)*

**M1:** Four-hit chain-and-stalk string: two blazing chain lashes, a fennel-stalk swing that leaves embers and a chain wrap that drags the target 6 studs to you; every hit steals Fire.

- **Z: The Ember in the Fennel** (grab, tier 3, 6 s, 40 studs). *He hid the stolen ember inside a hollow fennel stalk, where it smouldered unseen as he carried it out of heaven.*
  - Tap: Lunge 15 studs with an open palm that snatches the target's fire (tier 2): steal 3 Fire at once, 1.2 s added to their cooldowns, and hide it in your stalk.
  - Hold: Open the stalk and pour your banked Fire out as a 40-stud flame stream for up to 1.5 s (tier 3, 1 Fire per 0.3 s, ignites for 3 s).
  - CC: none. Counter: The lunge is short and his hand glows before it: back off 15 studs. The stream drains his Fire, so survive it and he has nothing left to give.
  - Looks like: His palm flares blue-white as it closes on a thread of orange fire pulled out of the target's chest; the stream roars out of a glowing green fennel stalk.
- **X: Down from the Hearth of Heaven** (dash, tier 3, 9 s, 60 studs). *The thief who climbed into heaven and ran back down to earth with the gods' fire hidden on him.*
  - Tap: Sprint 55 studs as a comet of stolen fire; every enemy you pass loses 1 Fire to you and is knocked aside, and the last one is kicked 10 studs up (tier 3), a combo starter.
  - Hold: Carry the fire to a friend: dash to an ally within 60 studs and hand them all your banked Fire on arrival, landing in a 12-stud flame ring that shoves enemies off them (tier 2).
  - CC: knock-up 10 studs. Counter: The sprint is a straight line with a glowing start: step aside. Peel the ally he dashes to and his landing ring hits nothing.
  - Looks like: He streaks as an orange comet with a blue-white core, chain links rattling behind; the gift ring is a bloom of gold flame shaped like an open hand.
- **C: Fire for the Clay-Born** (buff, tier 3, 12 s, 60 studs). *He gave the stolen fire to the people he had shaped from clay, and with it every craft and art.*
  - Tap: Throw all your banked Fire as a burning gift to one ally within 60 studs (or keep it yourself): each Fire takes 1 s off all their cooldowns and shields them for 3% max health, their next 3 hits ignite, and the gift bursts in a 12-stud bloom around them (tier 3 to enemies).
  - Hold: Kindle the first hearth: a 20-stud ring of firelight for 6 s; allies inside lose 1 s of cooldowns and heal 2% each second, and enemies inside lose 1 Fire to you each second.
  - CC: none. Counter: He's weak alone: separate him from his team so the gift has no one to go to. Stand outside the hearth ring or he keeps stealing.
  - Looks like: A ball of orange fire with a blue heart arcs to the ally and opens like a flower; the hearth is a ring of clay-red stones around a tall gold flame.
- **V: Chained on the Caucasus** (trap, tier 5, 18 s, 50 studs). *He was chained with unbreakable chains to a peak in the Caucasus, where the eagle came for him every day.*
  - Tap: Drive a pillar of mountain rock up at a point within 50 studs (0.8 s cracks first): adamant chains lash out and bind the three nearest enemies within 20 studs to it (root 1.5 s, tier 4), then a bronze eagle dives on the pillar, hitting everyone bound (tier 5 total).
  - Hold: Chain yourself to the rock for 3 s: rooted but unstoppable, you regrow 6% of your max health per second and steal 1 Fire from everyone who hits you; the chains shatter at the end in a 20-stud lash (tier 4).
  - CC: root 1.5 s; eagle dive: 0.6 s stun. Counter: The cracks show the pillar 0.8 s early and the chains only reach 20 studs: stay wide. Against the hold, stop hitting him: every hit feeds him Fire.
  - Looks like: A jagged grey peak bursts from the ground hung with glowing iron chains; a bronze eagle with fire in its wings screams down from above.
- **F: Torch Lit at the Sun's Wheel** (zone, tier 6, 95 s, 120 studs). *In the oldest telling he climbed to heaven, lit his torch at the wheel of the sun's chariot and carried fire down to people who had none.*
  - Tap: After a 1.5 s windup (the sun's wheel blazes over 120 studs), three walls of stolen sunfire sweep the area over 8 s (0.8 s line first, tier 4), each adding 2 s to struck enemies' cooldowns. Then you give it away: allies inside get half their cooldowns back and +20% damage for 8 s, and the Gift bursts 40 studs around you (tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Keep the torch: no gift to allies, but your own cooldowns reset fully and the Gift burst grows to 60 studs.
  - CC: flame wall: knockback 12 studs; Gift burst: 1.2 s stun. Counter: Every wall shows its orange line 0.8 s early: cross it between waves or jump it. The final burst is centered on him, so get out of 40 studs before the gift.
  - Looks like: A huge golden chariot wheel spins in the sky, raining sunfire; walls of orange flame with blue-white cores sweep the ground and allies glow like torches.

**Awakening: Unchained by the Hero's Arrow.** He wears a single iron ring set with a chip of grey rock, and his chains now glow molten gold. Steal and Give: he banks up to 15 Fire and each hit steals 0.6 s. The Ember in the Fennel steals 5 Fire. Down from the Hearth of Heaven passes through two allies and gives to both. Chained on the Caucasus binds four enemies. Torch Lit at the Sun's Wheel gives allies a full cooldown reset. *(Story: A passing hero shot the eagle and broke the chains; the titan walked free wearing a ring made from his chain with a chip of the rock set in it, so the old sentence would still be kept.)*

**Combo:** M1 x3 (steal) > Z tap (steal 3) > X (knock-up) > V tap (chains) > C to your best ally with all your Fire.

## The Lord Below (God Tier, Element)

*When three brothers drew lots for the world after the Titans fell, the eldest drew the realm below and almost never left it. Once he rode his black chariot up through a chasm in a flowering meadow and carried the grain goddess's daughter down to be his queen; she ate six pomegranate seeds below, so she must return to him for part of every year. He wore a helm of darkness forged by the one-eyed smiths, owned every jewel and seed under the earth, and let no soul go back up, except once, for a singer who looked behind him too soon.*

Rule two worlds at once: slip under the floor where no one can touch you, then pull one enemy down into your kingdom, where the duel is yours.

**Signature: Two Realms.** Your moves can step you Below, a shadow layer under the floor: untargetable, at 60% speed, for up to 3 s, seeing every enemy above as a warm silhouette while a dark ripple on the ground shows where you are. You can also drag one foe Below for a duel: no one above can hit either of you, you deal +25% and take 15% less, and it ends early if they deal 15% of your max health to you. Both of you surface where you went down. *(Story: He ruled the realm under the living world and took only one person down alive: the queen he carried off through a chasm in the earth.)*

**Passive: Wealth Under the Earth.** Element: M1 hits from players without Iron Will pass through you as shadow (3 stamina each). Every 4 s you spend Below or out of combat grows a garnet in your crown (max 3); each garnet absorbs one hit of up to 8% of your max health. *(Story: He was called the wealthy one: every jewel, metal and seed under the earth belonged to him.)*

**M1:** Four-hit bident string: two forked thrusts, a sweeping shadow arc and a downward stab that sinks the target ankle-deep (0.3 s slow), garnet sparks flying from every hit.

- **Z: Six Seeds Eaten Below** (projectile, tier 3, 6 s, 50 studs). *Below, the queen he took ate six pomegranate seeds, and whoever eats the food of the dead must come back to it.*
  - Tap: Flick six garnet seeds in a fan, 50 studs (tier 2, tier 3 if all six land); each seed stays on its target for 8 s. A target carrying six seeds is Bound Below: The Narcissus Meadow can take them from 40 studs, and when you surface near them they are pulled half under (root 1 s).
  - Hold: Crack a whole pomegranate on the ground: a 15-stud burst of red juice plants 3 seeds on everyone it touches and stains the floor for 5 s; surfacing from Below on the stain gives your next hit +20%.
  - CC: Bound Below target: root 1 s when you surface beside them. Counter: The fan is narrow: sidestep its edge so fewer seeds land. Seeds fade after 8 s, so play keep-away until they do.
  - Looks like: Six glossy garnet seeds glint in a fan and stick like tiny red stars; the burst is a splash of deep red juice that dries into garnet glitter.
- **X: Helm of the Unseen** (dash, tier 3, 10 s, 45 studs). *The helm of darkness the one-eyed smiths forged for him in the war against the Titans, which made its wearer impossible to see.*
  - Tap: Put on the helm and sink Below for up to 2.5 s (untargetable, 60% speed, the dark ripple shows where you are), then surface with a bident upthrust that launches enemies within 10 studs 10 studs up (tier 3), a combo starter.
  - Hold: Wear the helm above ground instead: invisible beyond 15 studs (a faint shimmer inside it) and 40% faster for 4 s; your first hit out of it deals +30%.
  - CC: launch 10 studs. Counter: Watch the ripple: it is slow, so stand where it is heading and swing when he rises. Area moves on the ripple don't hit him, but they make him surface somewhere else.
  - Looks like: A tall bronze helm with an emerald crest closes over his face and he melts into a pool of violet-black shadow; the upthrust bursts out in a spray of garnet light.
- **C: The Narcissus Meadow** (grab, tier 3, 15 s, 40 studs). *The earth split open in a flowering meadow while she reached for a narcissus, and he rode up out of the chasm and took her down.*
  - Tap: The ground cracks under one enemy within 12 studs (40 if Bound Below; 0.4 s crack first) and you drag them Below for a 4 s duel (tier 3 on the drag): no one above can touch either of you, you deal +25% and take 15% less, and it ends early if they deal 15% of your max health.
  - Hold: Plant a pale narcissus within 40 studs for 8 s: the first enemy who touches it is dragged Below and you sink and surface beside them for the same 4 s duel.
  - CC: drag: 0.5 s stun as they are pulled under. Counter: The 12-stud reach is short and the crack shows 0.4 s early: dash. In the duel, burst him for 15% of his max health to break out early. Never touch a lone narcissus.
  - Looks like: White narcissus flowers bloom and wilt in a ring as the ground tears open in violet light; Below, the world turns to dark glass with the living world as a glowing ceiling.
- **V: The Earth Gaped Open** (zone, tier 5, 19 s, 60 studs). *The earth gaped open across the meadow, and his four black immortal horses burst out of the chasm and circled before plunging back down with his queen.*
  - Tap: The earth gapes along a 60-stud line (0.8 s cracks first), 10 studs wide, for 4 s. Enemies within 12 studs of the edge slide toward it at 4 studs/s; whoever falls in drops Below for 1 s, unable to act, and is spat out at the far end, launched 10 studs (tier 5). Your four black horses gallop around the rim, kicking anyone they pass toward the chasm (tier 3).
  - Hold: Ride the horses around the rim for up to 3 s (the slide doubles), then slam the chasm shut: everyone within 12 studs of the edge is caught in the closing seam (tier 4, root 1 s).
  - CC: slide 4 studs/s; fallen Below: 1 s, then launch 10 studs; hold: root 1 s. Counter: The slide is slow: walk or dash away from the edge as soon as the cracks show. The horses run a fixed loop; jump over them. Against the hold, be past 12 studs when it closes.
  - Looks like: A long violet-black rift tears open with white narcissus petals tumbling in; four black horses with emerald eyes and smoking manes race around its glowing rim.
- **F: Where the Five Rivers Meet** (zone, tier 6, 100 s, 120 studs). *His kingdom was ringed by five rivers: of oaths, of woe, of wailing, of fire, and of forgetting, which wipes the memory of anyone who drinks from it.*
  - Tap: After a 1.5 s windup (violet cracks split 120 studs), the realm below rises for 10 s and five rivers cross it (0.8 s glow first): Fire burns (tier 4), Wailing slows 35%, Woe deals tier 2 per second, Oaths bars dashing 2 s, Forgetting resets the crosser's last-used move. You step Below anywhere inside. Then the earth closes over everyone (1.2 s marker, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Raise only the river of forgetting, wider and lasting the full 10 s, and the closing strike drags the lowest-health enemy into a final 4 s duel.
  - CC: Wailing: 35% slow; Oaths: no dashing for 2 s; closing: 1.5 s stun. Counter: Every river glows 0.8 s before it flows: stay on the dry ground between them. The closing marker shows 1.2 s early, and a team that stays together can break his duels by bursting him.
  - Looks like: The ground turns to black glass glittering with garnets and emeralds, five glowing rivers wind across it (red fire, grey mist, violet tears, black water, silver forgetting) and a pale black sun hangs above.

**Awakening: King in the Halls of the Earth.** He wears the helm of darkness with a burning emerald crest and a crown of garnets, and frost spreads where he steps. Two Realms: he can stay Below for 4.5 s at 80% speed. Six Seeds Eaten Below binds at five seeds. The Narcissus Meadow's duel lasts 5 s. The Earth Gaped Open runs 90 studs long. Where the Five Rivers Meet lasts 12 s. *(Story: Every year his queen goes back below to sit beside him, and while she is there the world above turns grey with winter.)*

**Combo:** Z (six seeds) > X sink and upthrust (launch) > M1 x3 > V (slide them into the chasm) > C from 40 studs (Bound Below) > in the duel, M1 x4.

## The Grey-Eyed Strategist (God Tier, Valor)

*She sprang fully armed from her father's head when the smith split it with an axe, with a war cry that shook the sky and stopped the sun's horses. She won her city from the sea god with the gift of an olive tree, lent a hero her polished shield so he could fight a gorgon by reflection, and stood in a mortal's chariot at Troy to drive his spear into the war god himself. In the end it was her plan, the wooden horse, that ended ten years of siege in one night.*

Learn your enemy as you fight: every move you beat makes you harder to hurt with it, until you can hand it straight back.

**Signature: Studied.** Every enemy move you block, parry or dodge (a sidestep that makes it miss) is Studied for that enemy for the rest of the fight: it deals 25% less to you, 40% less once studied twice, and its hitbox shows to you as a silver outline 0.3 s before it fires. Your C turns Studied moves back on their users. You see every enemy's Studied moves listed under their name. *(Story: The goddess of wisdom won by understanding her enemy: she planned the fall of Troy, and taught a hero to turn the gorgon's own power back on her with a polished shield.)*

**Passive: Sprang Forth Armed.** You start every fight wearing Armor worth 15% of your max health that absorbs damage first and rebuilds after 8 s out of combat. Your owl rides your shoulder and turns its head toward any hidden or invisible enemy within 30 studs. *(Story: She was born already in armor with a spear in her hand, and the owl, the bird of wisdom, was always with her.)*

**M1:** Five-hit spear-and-shield drill: two spear thrusts, a shield bash that staggers, a low sweep and a long spear lunge that pushes 10 studs.

- **Z: She Guided the Spear Home** (buff, tier 2, 7 s, 90 studs). *At Troy she stood unseen in a mortal hero's chariot and guided his spear past the war god's guard and into him.*
  - Tap: Flick a silver owl-glint at an enemy within 90 studs (tier 2) and mark them for 4 s (6 s if they last cast a Studied move). The next attack from you or any ally aimed within 20 studs of them curves to hit them, pierces shields and damage reduction, and deals +25%.
  - Hold: Guide a whole volley: for 3 s, every ally projectile that passes within 15 studs of the marked enemy bends into them for +15% each.
  - CC: none. Counter: The glint is a small, slow projectile: strafe it. Once marked, break line of sight or pressure her team's damage dealers; the mark spends itself on the first guided hit.
  - Looks like: A small silver owl-eye glyph blinks onto the target; guided attacks bend toward it along a thin silver thread, and a pierced shield flashes grey like cracked bronze.
- **X: The Sky Trembled at Her Birth** (aoe, tier 3, 10 s, 40 studs). *She burst fully armed from her father's head when the smith split it open, with a war cry that made heaven, earth and sea tremble and stopped the sun's horses in the sky.*
  - Tap: A golden dome closes over you and splits like a brow 0.3 s later: you burst 25 studs forward in full armor with a war cry that interrupts every cast, hold and channel within 30 studs. Interrupted moves go on cooldown and are Studied, and everyone in range is staggered (tier 3), a combo starter.
  - Hold: (up to 1.5 s) Stay inside the dome, rooted and taking 50% less damage; every enemy move that strikes the dome is Studied. Release to split it with a 40-stud cry (tier 3, same interrupt).
  - CC: 0.6 s stun (interrupt); hold: self-root up to 1.5 s. Counter: The dome shows 0.3 s before the cry: hold your big casts until it's spent. Against the hold, don't hit the dome; wait out 1.5 s and step past 40 studs.
  - Looks like: A dome of gold light etched like a forehead cracks down the middle with a thunderclap and she leaps out in bronze, the cry rippling the air in silver rings while clouds stall overhead.
- **C: The Polished Shield** (counter, tier 4, 12 s, 15 studs). *She lent a hero her polished bronze shield so he could face the gorgon only in its reflection and turn her own power against her.*
  - Tap: Raise the mirror-bright shield for 0.8 s, guarding from the front. The first enemy move that touches it is Studied at once; if it was already Studied, it is turned back: a silver echo of that move flies back along its path to its user at its own damage tier (max tier 4), without its CC.
  - Hold: (up to 2 s) Set the shield and plant your feet: block everything from the front, covering allies in a 15-stud cone behind you, then bash forward 15 studs on release (tier 3).
  - CC: hold bash: 0.6 s stun. Counter: It only guards the front for 0.8 s: hit her from the side or bait it with a move she hasn't Studied. Grabs pass through the hold.
  - Looks like: A round bronze shield polished to a mirror that shows the attacker's own reflection; a turned-back move flies home as a silver ghost of itself.
- **V: The Horse Left at the Gates** (construct, tier 5, 20 s, 60 studs). *Her plan ended the war: a hollow wooden horse left at Troy's gates and wheeled inside, and at night the warriors hidden in it opened the city.*
  - Tap: A 30-stud wooden horse rolls 60 studs along your aim, knocking enemies down (tier 4), then stands for 6 s as cover you and allies can climb. Recast, or when it is destroyed: its hatch bursts and bronze warriors pour out in a 25-stud ring, striking everyone around it (tier 5).
  - Hold: Hide inside with up to 2 allies within 10 studs; it rolls 60 studs and when it stops you all burst out together, your first hits dealing +25%.
  - CC: roll: knockdown 0.6 s; burst: knockback 15 studs. Counter: Get out of the roll lane, then never stand next to the horse: its burst is 25 studs. It has 25% of her max health, so you can break it early, but it bursts when it breaks.
  - Looks like: A towering horse of pale wood on bronze wheels, olive garlands on its neck; the hatch blows open in silver light as spectral warriors leap out shouting.
- **F: Victory in Her Right Hand** (summon, tier 6, 95 s, 120 studs). *In her great temple she stood in gold and ivory with winged Victory resting in her open right hand: victory was hers to give.*
  - Tap: After a 1.5 s windup (silver light floods 120 studs), winged Victory flies from your hand for 10 s and allies inside share Studied. She dives on any enemy who casts a Studied move (0.6 s marker, tier 4) and crowns an ally with laurel every 2 s (+20% damage). Her return dives on every enemy with a Studied move (1 s markers, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Victory rides an ally's shoulder instead for 12 s: +20% damage, and every enemy move that ally avoids is Studied for your whole team.
  - CC: dive: 1 s stun; final dive: 1.5 s stun, knockback 15 studs. Counter: Victory hunts Studied moves: switch to moves she hasn't seen and the dives stop. Each dive shows a marker first, and the final dive only hits enemies with a Studied move.
  - Looks like: A small winged woman of white-gold light lifts from her palm, grows to eagle size and streaks across the field in gold arcs, scattering laurel leaves where she strikes.

**Awakening: Guardian of the City.** She wears a high crested gold helm with an owl on the crest, and olive leaves drift around her. Studied: a single block or dodge studies a move twice (40% at once) and a third study reaches 55%. She Guided the Spear Home marks two enemies at once. The Polished Shield turns back moves up to tier 5. The Horse Left at the Gates carries four allies. Victory in Her Right Hand lasts 13 s. *(Story: When invaders burned her city, her sacred olive tree put out a new green shoot the very next day.)*

**Combo:** C tap (study their opener) > Z (mark) > X war cry (interrupt) > M1 x5 (guided, armor-piercing) > V hatch burst.

## The Smith of the Burning Mountain (God Tier, Valor)

*Born lame, the smith was thrown out of heaven and fell for a whole day before landing on an island, where he learned his craft and built forges under burning mountains. He sent the queen of heaven a golden throne that bound her fast until he was brought back to free her, caught the war god in a net of bronze too fine to see, and made golden handmaidens who could think and speak, tripods that walked by themselves and the bronze giant that guarded Crete. When a hero needed armor, he forged him a shield with the whole world on it in a single night.*

Fight with a hammer and an anvil: forge real armor onto your friends mid-fight, trap enemies in gifts too beautiful to refuse, then climb into the bronze giant you built.

**Signature: Masterwork.** Your hits heat the forge: +1 Heat per hit and +2 per move hit (max 10, a glowing anvil on your back). Moves spend Heat to forge real gear onto you or an ally you aim at, each piece lasting 12 s (up to 3 worn per player): Greaves, Shield, Helm, Throne and Net. A piece forged at 10 Heat is a Masterwork with +50% effect. *(Story: The smith made the gear of heaven: armor, nets, thrones, helmets and helpers for everyone who came to his forge.)*

**Passive: Handmaidens of Gold.** Two small golden handmaidens follow you and pass you your tools. Once every 20 s they rush to a forged piece on you or an ally within 30 studs that is about to break and restore it to full. They ring a bell when a hidden enemy comes within 20 studs. *(Story: He built golden handmaidens who could think, speak and work, to help him walk and to tend his forge.)*

**M1:** Four-hit hammer-and-tongs string: two heavy hammer swings, a tongs hook that pulls the target 5 studs and an anvil-ringing overhead that sprays forge sparks, each hit adding Heat.

- **Z: Struck on the Anvil** (aoe, tier 3, 6 s, 40 studs). *The ringing hammer blows in his forge under the burning mountain, which made the mountain smoke and rumble.*
  - Tap: Slam your hammer on a conjured anvil and throw a 30-stud arc of molten sparks forward (tier 3, burns 2 s), +2 Heat for each enemy hit.
  - Hold: FORGE (3 Heat): hammer out bronze greaves onto yourself or an ally within 40 studs: +25% speed and one free 20-stud dash for 12 s.
  - CC: none. Counter: The arc is a forward cone: stay behind or beside him. Kill the sparks' value by not standing in the burn.
  - Looks like: A white-hot anvil appears with a clang and the blow throws a fan of orange and gold sparks; greaves form around the legs in glowing bronze plates that cool to gold.
- **X: A Whole Day Falling** (dash, tier 4, 12 s, 120 studs). *Thrown out of heaven, he fell for a whole day and crashed onto Lemnos at sunset, lamed for life; in another telling sea-nymphs caught him and hid him in a sea cave, where he learned to forge.*
  - Tap: Be hurled 100 studs into the sky and fall for 2.5 s onto any point within 120 studs as a falling star (its 25-stud marker glows for everyone the whole time). The crater knocks down everyone within 25 studs (tier 4) and stays molten for 5 s (tier 1 per second). You land lamed, 20% slower for 3 s, but the impact fills your forge: +5 Heat.
  - Hold: Caught by the sea-nymphs: fall only 60 studs away and land in a splash of sea-green light instead of a crater: no lameness, you heal 8%, and enemies within 15 studs are knocked back 12 studs (tier 3).
  - CC: knockdown 0.8 s; self: 20% slow for 3 s (lamed); hold: knockback 12 studs. Counter: The marker shows the landing for 2.5 s: leave it, or wait at its edge and punish him while he limps for 3 s.
  - Looks like: He vanishes upward in a flash and falls back as a long orange meteor across the sky, landing in a glowing crater of molten bronze that cools to a sunset-colored ring.
- **C: The Shield with the World on It** (buff, tier 3, 13 s, 50 studs). *In one night he forged a hero a shield with the whole world worked on it: cities at war and at peace, harvests, dancers, the stars, and the ocean running round its rim.*
  - Tap: (5 Heat) Forge the world-shield onto yourself or an ally within 50 studs: it absorbs 20% of max health and blocks projectiles from the front, and when it breaks its rim-ocean bursts outward (tier 3, knockback 15 studs). With less Heat it forms at half strength.
  - Hold: FORGE (8 Heat): the full panoply on one ally at once: the shield, a crested helm (the next stun on them is ignored) and greaves (+25% speed).
  - CC: break burst: knockback 15 studs. Counter: The shield guards only the front: flank the ally wearing it. Expect the burst when it breaks and keep 15 studs away.
  - Looks like: A round shield of five layers of bronze, tin and gold forms in a shower of sparks, tiny moving scenes glowing across its face and a ring of blue ocean around its rim.
- **V: A Throne for the Queen of Heaven** (trap, tier 5, 18 s, 50 studs). *He sent his mother, who had thrown him out of heaven, a golden throne as a gift; when she sat, invisible bonds held her fast and no god could free her.*
  - Tap: Set a beautiful golden throne within 50 studs for 20 s (one at a time). The first enemy who comes within 10 studs is seized by invisible bonds (root 1.5 s) and burned (tier 5). An ally can sit in it for 2 s of 40% damage reduction while it repairs their forged pieces.
  - Hold: Forge the net instead: a bronze net too fine to see drops over a 25-stud area within 50 studs after a 0.8 s shimmer; enemies inside are hoisted off the ground for 1.2 s (tier 4) and revealed to everyone for 5 s, as the gods were called to laugh at the caught war god.
  - CC: throne: root 1.5 s; net: 1.2 s stun (hoisted). Counter: Never walk near the only chair on a battlefield: shoot the throne (10% of his max health) from range. The net's shimmer gives 0.8 s to step out.
  - Looks like: A gleaming gold throne with lion feet and molten rubies; its bonds flash as hair-thin bronze threads. The net is only a shimmer until it closes in a glinting mesh.
- **F: The Bronze Giant of Crete** (summon, tier 6, 100 s, 120 studs). *His greatest automaton was the bronze giant who ran around Crete three times a day hurling boulders at ships and heated himself red-hot to crush intruders in his arms; his life ran in one vein sealed by a nail at the ankle.*
  - Tap: After a 1.5 s windup (forge cracks ring your aim), a 60-stud bronze giant runs three laps of a 120-stud ring (4 s each), trampling anyone in its lane (tier 3). Every 2 s it hurls a boulder at your marked enemy (0.8 s shadow, tier 5). Then it crushes everything within 30 studs of your mark in a red-hot embrace (1.2 s glow, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Set it to guard you: it runs its laps around you at 40 studs and throws its boulders at whoever hits you. Cast at 10 Heat, it runs a fourth lap.
  - CC: lap stomp: knockdown 0.6 s; red-hot embrace: 1.5 s stun. Counter: It runs a fixed ring: stay off its lane. Like the giant of Crete it has one weak point, the glowing nail in its left ankle: deal 15% of the Smith's max health to the ankle to pull the nail and end it. Boulders cast shadows 0.8 s first and the embrace glows 1.2 s before it closes.
  - Looks like: A 60-stud bronze man glowing at the seams, one molten vein running from neck to ankle, pounding around the ring in thunderous strides; boulders trail fire and the red-hot embrace turns the air to shimmering orange.

**Awakening: Brought Back to Heaven.** Gold braces run up his legs, the forge glows through his chest and the handmaidens grow to full size. Masterwork: max Heat 15, pieces last 18 s and a Masterwork piece is +75%. Struck on the Anvil throws two arcs. The Shield with the World on It bursts for tier 4. A Throne for the Queen of Heaven can stand two thrones at once. The Bronze Giant of Crete runs a fourth lap and crushes red-hot twice. *(Story: In the end heaven needed him: he was brought back up to free the queen from his throne, and built every hall on the mountain afterward.)*

**Combo:** M1 x4 (Heat) > hold V (net) > X onto the netted enemies (knockdown, +5 Heat) > Z tap > hold Z (greaves on yourself) > M1 x4.

## The Feathered Serpent (God Tier, Form)

*The feathered serpent of wind and learning swept the roads clean for the rain, gave people maize and the calendar, and went down to the Dead Land to fetch the bones of the people of the last age. Its lord tricked him with a conch that had no holes; he dropped the bones and they broke, and he bled on the pieces to raise humankind again. Shamed when his rival, the Smoking Mirror, showed him his own aged face, he burned himself on a pyre by the eastern sea and his heart rose as the morning star; in another telling he sailed away on a raft of serpents, promising to return.*

Leave the fight as a gust of wind and come back as a storm: the longer you're gone, the harder your return lands.

**Signature: The Return.** Your moves can make you Depart as wind for up to 6 s: a jade gust at 1.8x sprint that passes through enemies, can't be locked onto by single-target moves and takes 50% from area moves, but can't attack. When you return, your next move gains Return power for each second you were gone: +10% damage and +5% area per second, up to +60% at 6 s, and a full 6 s Return makes that move unstoppable. You can also raise fallen allies from the bones of the Dead Land (Bones from the Dead Land). *(Story: He left over the eastern sea promising to come back, and the morning star he became vanishes from the sky for days before it returns blazing at dawn.)*

**Passive: The Morning Star.** At in-game dawn and dusk (2 real minutes each), Return power reaches its full +60% after only 3 s gone. Your projectiles ignore wind and fly 15% faster, and you glide on feathered wings by holding jump in the air. Form: +15% max health. *(Story: As the morning star he rises before dawn and shines again at dusk: the light that always comes back.)*

**M1:** Four-hit wind-and-feather string: two feathered tail lashes, a spinning gust that pushes 6 studs and a rising coil strike that lifts the target 5 studs.

- **Z: Sweeping the Road for the Rain** (projectile, tier 3, 7 s, 75 studs). *As the wind, he swept the roads clean ahead of the rain gods so the rain could come.*
  - Tap: Send a feathered serpent of wind slithering 75 studs forward in an S-curve (tier 3): it carries enemies 12 studs along and sweeps away enemy ground zones, traps and clouds it passes through. With Return power it is twice as wide.
  - Hold: Blow a sustained gale for up to 1.5 s in a 40-stud cone, pushing enemies back 4 studs every 0.5 s and shoving projectiles off course.
  - CC: carried 12 studs; hold: knockback 4 studs per 0.5 s. Counter: It curves in a readable S: step out of the lane where the curve swings away. The gale is frontal: circle to his side.
  - Looks like: A translucent jade serpent of wind with turquoise feathers whirls along the ground, picking up dust, leaves and the glow of swept-away zones.
- **X: Raft of Serpents** (dash, tier 3, 11 s, 70 studs). *He set out over the eastern sea on a raft of woven serpents, promising one day to return.*
  - Tap: Depart as jade wind for up to 6 s (1.8x sprint, through enemies, unable to attack). Recast to Return wherever you are with a 15-stud gust (tier 3) that launches enemies 8 studs, a combo starter, and powers your next move with Return power.
  - Hold: Carry a friend: one ally within 10 studs becomes wind with you for up to 4 s and returns at your side, their next hit also gaining your Return power.
  - CC: launch 8 studs. Counter: As wind he still takes area damage (50%): fill his path with zones. A long absence means a big Return, so watch where the feathers gather and leave that spot.
  - Looks like: He unravels into a swirl of jade and gold feathers riding on a woven raft of serpent shapes; his return is a burst of feathers and a horn-like rush of wind.
- **C: Bones from the Dead Land** (summon, tier 4, 15 s, 50 studs). *He went down to the Dead Land for the bones of the people of the last age; its lord tricked him with a conch that had no holes, he dropped the bones and they broke, and he raised humankind from the pieces.*
  - Tap: Blow a jade conch (worms bored its holes, bees made it sing): a ring of ancient bones erupts in a 25-stud circle within 50 studs (tier 4), launching enemies 8 studs. The bones that break scatter as shards that trip anyone who steps on them for 4 s.
  - Hold: (1.5 s, broken by a hit) Gather the bones: an ally who fell within the last 20 s within 40 studs rises where they fell at 30% health (once per ally every 3 minutes). With no fallen ally, the bones rise as a 20-stud wall for 5 s.
  - CC: launch 8 studs; shards: 0.4 s trip. Counter: The conch's note gives 0.5 s before the ring: leave the circle. Interrupt the hold with any hit and the fallen ally stays down.
  - Looks like: A conch of jade with tiny glowing worm-holes sounds a deep note; pale bones carved with turquoise glyphs burst from the ground and crack into glittering shards.
- **V: The Pyre by the Eastern Sea** (aoe, tier 5, 20 s, 90 studs). *In shame he burned himself on a pyre by the eastern sea; his ashes rose as birds of bright feathers and his heart climbed into the sky as the morning star.*
  - Tap: The pyre flares under you (1 s), you rise 50 studs as the morning star and Depart there for up to 4 s, then plunge onto a point within 90 studs (1 s gold marker) in a 30-stud explosion (tier 5) with your Return power. Bright-feathered birds of ash peck enemies within 15 studs of the pyre (tier 2).
  - Hold: Stand in the flames for up to 3 s first (40% less damage, enemies within 15 studs burn tier 1 per second); every second in the fire counts as 2 s gone for Return power.
  - CC: impact: 1 s stun; knockback 20 studs. Counter: The gold marker shows the landing 1 s early. While he stands on the pyre he isn't moving: hit him from range, or leave before the comet.
  - Looks like: A pyre of turquoise and gold fire roars up, birds of jewel-colored ash scatter, and a brilliant white-gold star climbs the sky before streaking down like a comet.
- **F: The Promised Return** (transform, tier 6, 100 s, 120 studs). *He promised he would come back from the east one day, as the morning star comes back after its days of absence.*
  - Tap: After a 1.5 s windup (dawn floods 120 studs of sky), Depart as the dawn wind up to 6 s, then return as a feathered serpent 60 studs long (150 at 6 s) for 12 s: +40% max health, no knockback, 40-stud wind breath (tier 4), diving strikes (0.8 s marker, tier 5). Arrival crashes in a 40-stud ring (1.2 s marker, tier 6 plus Return). Caps at 65% of a same-level player's health.
  - Hold: (optional) Return at once without departing: a 60-stud serpent, but the form lasts 15 s.
  - CC: arrival crash: 1.5 s stun; dive: 1 s stun. Counter: While he's gone the gold arrival marker grows where he'll land: leave it. He can't attack during the departure, so use that time to reposition or heal.
  - Looks like: A colossal plumed serpent of jade and turquoise feathers coils across a sunrise sky, its scales shining gold, a morning star burning on its brow.

**Awakening: Dawn of the Fifth Sun.** His feathers turn to jade and gold flame and a morning star burns on his brow. The Return: full Return power at 4 s gone, up to +80%. Sweeping the Road for the Rain sends two braided serpents. Raft of Serpents lasts 8 s. Bones from the Dead Land raises allies at 45% health. The Promised Return's serpent starts at 100 studs long. *(Story: From the broken bones he gave life to the people of the Fifth Sun, the age we live in, and the dawn has come back for them every morning since.)*

**Combo:** X Depart (3-6 s) > recast Return (launch) > Z with Return power > M1 x4 > C > V.

## The Shapeshifting Trickster (God Tier, Form)

*The trickster of the northern tales was a giant's son who became the gods' blood-brother. He cut off a goddess's hair and bet his own head that dwarves could forge better gifts, became a mare to lure away a giant builder's stallion, and fought the watchman of the gods as a seal. He tricked the blind brother into throwing the mistletoe dart that killed the shining god, then hid as a salmon in a waterfall until the gods caught him in the very net he had invented. They bound him in a cave under a serpent dripping venom, and when it falls on him the whole earth shakes.*

Be four animals in one fight, each with its own tricks, get away with every lie, and when they finally bind you, shake the earth.

**Signature: Many Shapes.** Tap X to shift into the next animal (fly, salmon, seal, mare; hold X to choose). Each shape has its own M1 and a trick on recasting X: Fly (tiny, can't be locked onto; M1 stings; trick: sting an eyelid within 30 studs, cancelling their hold or channel), Salmon (M1 tail slaps; slips grabs and roots; trick: a 50-stud leap that doubles through water or windows), Seal (30% damage reduction, swims at 2x; M1 body slams; trick: snatch a shield of up to 15% max health from the nearest enemy), Mare (1.5x speed; M1 kicks; trick: a 60-stud gallop that draws monsters and tugs nearby players' cameras toward her). A shape lasts until you change back or one hit takes 15% of your max health. *(Story: He changed shape whenever it suited him: a fly that stung a dwarf at the forge, a salmon in the waterfall, a seal fighting the gods' watchman over a stolen necklace, a mare who led a giant's stallion away.)*

**Passive: My Head, Not My Neck.** Once every 45 s, a single hit that would deal more than 25% of your max health deals only 25% instead (a green flash and a laugh). Form: +12% max health. *(Story: He bet his head with a dwarf and lost, then argued the dwarf could have the head but not one inch of the neck, so the dwarf could only sew his lips shut.)*

**M1:** Four-hit trickster string in his own shape: two quick knife slashes, a mocking spin kick and a wildfire palm that pushes 8 studs; each animal shape replaces it with its own M1.

- **Z: Too Young to Swear** (projectile, tier 3, 8 s, 100 studs). *Everything in the world swore never to harm the shining god except a sprig of mistletoe, thought too young to swear; the trickster made a dart of it and put it in the blind brother's hand.*
  - Tap: Flick a mistletoe dart 100 studs (tier 2) that ignores every 'can't be hurt' effect: it hits through invulnerability, immunity frames, revival windows and untargetable layers (shadow, wind, mist), and pops one shield layer. Thrown from an animal shape, it pops two shield layers.
  - Hold: Put the dart in another hand: an ally within 30 studs, or a blind green phantom 20 studs to your side, throws it at the target 0.5 s later from their position (tier 3).
  - CC: none. Counter: The dart glints when thrown: it's small and straight, so strafe. Watch for the green phantom at his side during the hold.
  - Looks like: A tiny green sprig with white berries, a faint glint as it leaves his fingers; when it pierces a shield, the shield cracks like thin ice with a little laugh.
- **X: Skin After Skin** (transform, tier 3, 7 s, 50 studs). *Fly, salmon, seal and mare: the four shapes he took in his most famous tricks.*
  - Tap: Burst into the next shape with its entry move: Fly blinks 15 studs; Salmon leaps 45 studs and lands in a splash that knocks enemies 12 studs (tier 3), a combo starter; Seal dives and slams up under the nearest enemy within 20 studs (tier 3, launch 6 studs); Mare gallops 50 studs. Recast while in a shape for its trick (once per shape).
  - Hold: Open the shape wheel and pick any shape. Turning back into yourself from a shape bursts 12 studs of green wildfire (tier 2).
  - CC: Salmon: knockback 12 studs; Seal: launch 6 studs. Counter: The shift flash gives away which shape is coming. Big hits (15% of his max health) knock him out of a shape: save your burst for that.
  - Looks like: Each shift is a green-orange flash and a puff of wildfire: a glittering fly, a silver salmon, a sleek grey seal, a beautiful chestnut mare with a flame-orange mane.
- **C: Insults at the Sea-Giant's Feast** (aoe, tier 3, 12 s, 40 studs). *At the sea-giant's feast he insulted every god at the table in turn, spilling each one's most shameful secret.*
  - Tap: Hurl a 40-stud cone of insults (tier 3): every enemy hit has their secret told: invisibility and disguises drop, their strongest buff loses half its time, and they are Mocked for 4 s, dealing 20% less damage to anyone but you.
  - Hold: Lie in a giantess's voice: for 3 s you look like a harmless old giantess (a wandering monster to enemy players), and enemies within 25 studs of you can't be healed or revived: she would not weep, so the dead stayed dead.
  - CC: Mocked 4 s (no hard CC). Counter: Mocked players should hit him, not someone else: that's the only way to deal full damage. Kill unknown 'monsters' near him on sight.
  - Looks like: Floating rune-words in sneering orange letters spill out of his mouth and burst on each target; the giantess is a hunched old figure in a grey shawl with green eyes.
- **V: The Net He Wove** (trap, tier 5, 18 s, 45 studs). *Hiding at a waterfall as a salmon, he invented the first fishing net and burned it when the gods came; they wove a new one from its ashes and caught him with it.*
  - Tap: Cast a net of green fire 45 studs (tier 4): it catches every enemy in a 20-stud spread and drags them 15 studs toward you, then holds them (root 1 s). Cast as the Salmon, you leap clean over your own net and land behind the caught enemies.
  - Hold: Burn the net on the ground: it leaves a 25-stud ash outline for 2 s, then the gods' net re-forms from the ashes and snaps shut on everyone inside (tier 5, root 1.5 s).
  - CC: tap: root 1 s; hold: root 1.5 s. Counter: The cast is a wide but slow throw: dash sideways out of its spread. The ash outline gives 2 s to walk out.
  - Looks like: A wide net of glowing green thread with orange knots spreads in the air; the ash outline smoulders on the ground before the net rises from it in a flash.
- **F: Bound Beneath the Serpent** (zone, tier 6, 100 s, 120 studs). *The gods bound him to three stones in a cave and hung a serpent over him; his wife holds a bowl to catch the venom, and each time she empties it the drops fall and his writhing shakes the earth.*
  - Tap: After a 1.5 s windup (green chains pin you under a huge serpent), you're bound 10 s: rooted, CC-immune, 50% damage reduction. Every 2 s venom falls and you writhe: an earthquake crosses the 120-stud area (0.6 s tremor lines, tier 4; jumping avoids it), and attackers are chained (root 1 s). Then you break free in a 50-stud wildfire blast (1.2 s warning, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Cast it from a shape: Mare quakes every 1.5 s, Seal takes 65% less damage, Salmon and Fly slip the chains and end the binding early with the blast.
  - CC: quake: knockdown 0.5 s; chained attacker: root 1 s; breaking blast: 1.5 s stun. Counter: Jump as the tremor lines reach you: airborne players are untouched. Don't melee him while he's bound; shoot him from range, and leave 50 studs when the chains start to crack.
  - Looks like: He is pinned under glowing chains on three dark stones while a vast serpent drips glowing green venom; each quake cracks the ground in green-orange fault lines that ripple outward.

**Awakening: Unbound at the World's End.** Broken chains hang from his wrists, wildfire burns in his hair and his grin is stitched with green light. Many Shapes: shape tricks recharge every 6 s instead of once per shape. Too Young to Swear ricochets to a second target. Insults at the Sea-Giant's Feast Mocks for 6 s. The Net He Wove re-forms a second time. Bound Beneath the Serpent quakes every 1.5 s. *(Story: At the end of the world his bonds break and he sails against the gods with an army of the dead.)*

**Combo:** X (Salmon leap: splash) > M1 tail slaps x3 > X (Seal: launch) > Z > V net > hold X back to his own shape (wildfire burst).

## The Sun Who Sails (God Tier, Element)

*Each morning the sun god rose as a scarab rolling the sun over the horizon and sailed the sky in the Barque of Morning; each evening he grew old, stepped into the Barque of Night and sailed through the twelve hours of the underworld, where the chaos serpent rose to swallow the boat and was speared at the prow and pinned down with knives. When people plotted against him he sent his Eye out as a raging lioness, and stopped her only by flooding the fields with beer dyed red. And every morning, the sun came back.*

Carry a whole day in your hands: burn like noon, then sail into the night and wrestle the serpent of chaos, and come back at dawn stronger.

**Signature: The Twelve Hours.** A 12-hour dial sails around your HUD: hours 1-6 are Day, 7-12 are Night. Each move you cast advances 1 hour, and 1 hour passes every 5 s on its own. Day: your moves burn (+15% damage, burns last 3 s). Night: your moves coil and pin, and you take 15% less damage. Passing hour 12 is Sunrise: a 30-stud dawn flare (tier 2) that cleanses your debuffs and heals you 8%. Every move has a Day and a Night version. *(Story: The sun sailed twelve hours of day in one boat and twelve hours of night in another, through the underworld, and was born again every dawn.)*

**Passive: Old at Evening, Young at Dawn.** Element: M1 hits from players without Iron Will pass through you as heat shimmer (3 stamina each). Every hour since your last Sunrise gives +2% damage reduction (max +22%); Sunrise resets it and makes you 20% faster for 3 s. *(Story: He was a child at dawn, a man at noon and an old man at evening, and was born young again each morning.)*

**M1:** Four-hit sun-disc string: two blazing palm strikes, a spinning disc slash and a crook-and-flail finisher (Day: it burns; Night: it pulls the target 5 studs to you).

- **Z: Spear at the Prow** (projectile, tier 3, 6 s, 90 studs). *At the prow of the night boat a defender stood with a spear to drive off the chaos serpent when it rose to swallow the sun.*
  - Tap: Day: hurl a sunbeam spear 90 studs that pierces every enemy in its line and burns (tier 3). Night: hurl a lapis harpoon 70 studs that tethers the first enemy hit for 2 s; recast to haul them 20 studs to you (tier 3).
  - Hold: Day: charge 0.8 s for a spear of noon that leaves a 90-stud burning line on the ground for 3 s. Night: haul yourself along the tether to the target instead.
  - CC: Night: tether 2 s, pull 20 studs. Counter: Both are straight throws: strafe. Break the Night tether by moving 70 studs away or by breaking line of sight before he recasts.
  - Looks like: Day: a white-gold spear of light with a heat shimmer. Night: a lapis-blue harpoon trailing a rope of stars that glows taut when it bites.
- **X: Barque of Morning, Barque of Night** (dash, tier 3, 11 s, 90 studs). *His two boats: the Barque of Morning that sailed across the sky and the Barque of Night that sailed the underworld.*
  - Tap: Day: the golden Barque of Morning sails 90 studs through the air along your aim (climbing up to 35 studs), carrying you and up to 3 allies who jump aboard; its prow rams enemies (tier 3, knockback 15 studs). Night: the Barque of Night glides 60 studs along the ground, dragging every enemy it passes in its wake for 1 s and launching them 8 studs at the end (tier 3), a combo starter.
  - Hold: (either) Anchor the barque where it stops for 5 s as a platform and cover (in the sky by Day, on the ground by Night); you can board and leap off it again once.
  - CC: Day: knockback 15 studs; Night: launch 8 studs. Counter: The barque's route is a straight line you can see coming. The Day barque is a big target in the sky: shoot it down (riders fall).
  - Looks like: Day: a gleaming gold reed boat with a sun disc at its mast, oars of light. Night: a dark lapis boat with a ram-headed prow, towed by ropes of stars.
- **C: The Eye Sent Forth** (summon, tier 4, 14 s, 60 studs). *When people plotted against him he sent his Eye out as a raging lioness, and stopped her rampage only by flooding the fields with beer dyed red, which she drank until she fell asleep.*
  - Tap: Day: the Eye leaps from your brow as a lioness of fire and pounces three times on the enemy under your cursor within 60 studs (tier 4; the last pounce knocks down). Night: the Eye becomes a burning cobra that coils around you or an ally within 40 studs for 4 s, shielding 15% of max health and spitting fire at anyone who attacks them (tier 2 each).
  - Hold: (either) Pour the red beer: a 25-stud lake of red ochre within 60 studs for 5 s; enemies in it are drowsy, slowed 35% with their moves 0.3 s slower to come out.
  - CC: Day: knockdown 0.8 s; hold: 35% slow. Counter: The lioness hunts one target: that player should keep moving or break line of sight. The beer lake is slow to fill: walk out of its edge.
  - Looks like: Day: a lioness of orange flame with a gold sun disc on her brow. Night: a rearing cobra of blue fire. The beer is a shining red lake that ripples like wine.
- **V: Knives in the Seventh Hour** (zone, tier 5, 20 s, 70 studs). *In the seventh hour of the night the chaos serpent rises across the river to stop the boat, and is pinned down with knives so the sun can pass.*
  - Tap: Night: the chaos serpent's coils burst up in a 35-stud ring within 70 studs and knives of light fall on it (0.8 s glint first), pinning every enemy inside (tier 5, root 1.5 s). Day: the knives fall as sunlight blades in a 35-stud burning ring that collapses inward, pulling enemies 12 studs to the center (tier 5).
  - Hold: Jump the dial to the next Sunset or Sunrise and fire both versions at once, pin and pull, at 80% damage each.
  - CC: Night: root 1.5 s; Day: pull 12 studs. Counter: The glint shows the ring 0.8 s early: leave it. Check his dial: Night pins, Day pulls you in, so stand outside the ring either way.
  - Looks like: Dark coils of a sand-colored serpent rise in a ring and a ring of white-gold knives drops on them; by Day the knives are blades of pure noon light.
- **F: Through the Twelve Gates** (transform, tier 6, 100 s, 120 studs). *Every night the sun passed through the twelve gates of the underworld, beat back the chaos serpent and came out at dawn as the newborn sun.*
  - Tap: After a 1.5 s windup (night falls over 120 studs), sail the twelve hours, 12 s. Night half: the chaos serpent rings the edge and strikes (0.8 s marker, tier 4) as your barque rams through. Day half: rise 40 studs as the sun, raining sunfire (0.6 s ring, tier 2). At the twelfth gate, dawn explodes 60 studs around you (1.2 s glow, tier 6). Caps at 65% of a same-level player's health.
  - Hold: (optional) Sail only the night: 8 s of serpent strikes and barque passes, ending in the dawn explosion.
  - CC: serpent strike: 1 s stun; dawn explosion: 1.5 s stun, knockback 25 studs. Counter: In the night half, watch the serpent's head markers. In the day half, get under a roof: sunfire needs open sky. The dawn glows on him for 1.2 s while he hangs in the sky, hittable.
  - Looks like: Deep lapis night with twelve glowing gates in a ring, a vast serpent coiling at the edges, then a sunrise that blooms gold and orange across the whole sky.

**Awakening: Boat of a Million Years.** His crown is a sun disc wrapped by a coiled cobra, and he glows gold by Day and lapis by Night. The Twelve Hours: Sunrise heals 15% and its flare is tier 3. Spear at the Prow's Night harpoon tethers two enemies. Barque of Morning, Barque of Night carries five allies. The Eye Sent Forth's lioness pounces four times. Through the Twelve Gates lasts 14 s. *(Story: His boat sails forever: a million years of mornings and nights, and the sun always comes back.)*

**Combo:** Day: Z spear > X Barque of Night at Sunset (launch) > M1 x4 (pulls) > V (Night: pin) > C hold (red beer) > Z harpoon.

## ???: The Emperor of the Outer Night (Outer God, Element)

*Before anyone told the first story there was no sky at all: only the Outer Night, endless and patient, and it had an emperor. He was not cruel and he was not kind. He was simply there first. People were afraid of the dark, so they told stories, and every story they loved enough became a lamp they pinned over the night: a star. Lamp on lamp, ten thousand of them, until the night was hidden behind a sky and the Emperor stayed outside it. Then the people were gone, the Last Witness began to forget, and every star that fell left a hole. Through the holes, for the first time, the Emperor looked in. He is not the Unwritten: the Unwritten hungers for lost stories, and he hungers for nothing. He is what was there before the first lamp and what will still be there after the last. No one ever gave him a name, because naming him would mean admitting he was there. So the sky lists him only as ???.*

You are the night the sky was painted on: you put the lights out, you see everything, and in the dark nobody else can.

**Signature: Dominion of the Unlit.** Darkness is his empire. In-game night, caves, tunnels and the Underway, Ash Storms, unlit interiors and the inside of his own Emperor's Night all count as Dominion (a thin white crown flickers on his HUD portrait while he stands in it). In Dominion he deals +20% damage, regenerates 1% of his max health per second, disappears from enemy minimaps and lock-on beyond 30 studs, and every move gains its Dominion effect. Light breaks it: lamps, a thrown Signal Flare, fire and sun moves carve a 12-stud circle of ordinary ground out of any Dominion while they burn, and outdoors in full daylight he has none. *(Story: The stars were lamps pinned over his empire to keep him out. Wherever their light doesn't reach, it is still his.)*

**Passive: Eyes Older Than Light.** Night Vision: he sees in total darkness as clearly as at noon. Night, caves, the Underway, Ash Storms, smoke and every blind or darkness effect in the game (his own Emperor's Night included) never dim his screen, and enemies who are invisible or hidden in darkness within 40 studs show to him as thin white outlines. Emperor's Stature: while he is equipped, the final value of all five stats (Strength, Vitality, Stellar, Agility, Will, after gear, titles and buffs) is multiplied by 1.3. The boost is applied after soft caps, so it is always a true x1.3. *(Story: He was there before the first lamp was lit. He never needed one, and he was always larger than anything standing inside the sky.)*

**M1:** Five-hit string with a black iron scepter crowned by an empty ring where a star should be: two wide sweeps, a thrust, an overhead that leaves a 1 s black afterimage of the swing, and a last tap of the empty ring on the target's chest that makes their star flicker (their next constellation move's cooldown +1 s; once per target every 6 s).

- **Z: Emperor's Night** (zone, tier 2, 90 s, 100 studs). *When the last star over a land goes out, the night that comes isn't the ordinary kind. It's his: the first night, the one that was there before anyone lit a lamp. The old astronomers called it the Emperor's Night and would not look up while it lasted.*
  - Tap: Raise the scepter: for 0.5 s every light within 100 studs gutters and a cold wind blows, then night falls on everything within 100 studs of where you stand, anchored there for 6 s. Every enemy inside loses sight: their screen goes black beyond 4 studs around them, and their nameplates, health bars, minimap, lock-on and damage numbers vanish (they still hear everything). Monsters inside lose track of every target and wander; bosses and world bosses recover after 3 s. Lamps and torches inside go out. The first breath of night chills every enemy inside (tier 2). The dome is Dominion, and you see perfectly through it. Allies keep their sight. Enemies who leave the dome see again 1 s after crossing its edge.
  - Hold: (up to 1 s) The night follows its emperor: instead of staying where you cast it, a 60-stud dome moves with you for 8 s.
  - CC: lose sight 6 s (vision 4 studs, HUD hidden) for every enemy within 100 studs; hold: 8 s within 60 studs of him. Not a stun: everyone can still move, attack and use moves.. Counter: The night is anchored where he cast it: sprint straight out and your sight returns 1 s after you cross the edge (the hold version is smaller but follows him). Sound still works: his footsteps and the tap of the scepter play at normal volume, so listen and swing. Any light cuts a 12-stud hole of sight in the dark (a Signal Flare, a fire or sun move). Landing any hit on him outlines him in white for 1 s. It comes back only once every 90 s.
  - Looks like: Every light in range gutters, then the world goes starless black in a perfect dome with a hairline white rim. From inside, enemies see only a 4-stud pool around their feet and the sound of a scepter tapping the ground. From outside, the dome is a black hemisphere that reflects nothing.
- **X: The Door Behind the Stars** (dash, tier 3, 9 s, 60 studs). *The stars were never lamps hanging in front of nothing; they are holes in a curtain, and the one who lives behind the curtain knows where every door is.*
  - Tap: Fold into your own shadow and unfold from another: blink to any point in sight within 60 studs, or into the shadow of an enemy there, arriving behind them and facing their back. Your first hit within 1 s of arriving deals tier 3 and staggers. Dominion: the range doubles to 120 studs and you don't need line of sight to an enemy's shadow.
  - Hold: Leave the door open: the shadow you stepped out of stays behind as a 3-stud black disc with a white rim for 8 s. Press X again within 8 s to step back through it from anywhere within 150 studs, shaking off slows and roots on the way.
  - CC: stagger 0.4 s on the first hit after arriving. Counter: A black pinhole opens at his exit point 0.3 s before he arrives: turn around and swing into it. Standing in light (a lamp, a Signal Flare, fire) makes your shadow too thin to use as a door, so he has to land in front of you. The open door breaks after 3 hits.
  - Looks like: He creases flat like folded paper and slides into his shadow; at the exit a pinhole of black opens, faint stars visible on the far side, and he unfolds out of it with no sound. The open door is a perfect black disc rimmed with a hairline of white.
- **C: Tithe of Light** (grab, tier 3, 14 s, 30 studs). *Every lamp pinned over the night was paid for with the dark it pushed back. In the end an emperor always collects what he is owed.*
  - Tap: A hand of night unrolls along a 30-stud line (0.35 s windup; a black thread draws toward you first). On hit, the target is lifted and held for 1 s (tier 3) while the light is drawn out of their star: for 12 s, 15% of each of their five stats moves to you (they lose it, you gain it; stolen stats are added after Emperor's Stature, not multiplied by it). You can hold tribute from up to 3 enemies at once, and each one's star dims in the server's sky while you hold it. Dominion: tributes last 20 s.
  - Hold: Collect from the whole court: every enemy in a 25-stud cone in front of you pays 8% of each stat for 8 s (tier 3, no lift).
  - CC: tap: suspended 1 s (hard stun); hold: none. Counter: It is one line after a 0.35 s windup: strafe the black thread. Every hit you land on him while you are tithed takes back 3% of your stats, so land 5 and it's all yours again. The hold has no lift, so you can fight straight through it.
  - Looks like: A long hand of starless black with a white hairline outline; threads of the target's own signature color stream out of them into his empty scepter ring, which glows faintly while he holds their light.
- **V: Every Lamp Goes Out** (aoe, tier 5, 18 s, 50 studs). *Each star that fell was a lamp he never had to put out himself. This is what it looks like when he stops waiting.*
  - Tap: Raise the scepter to the sky (0.6 s windup; the stars above the cone visibly gutter) and sweep a 50-stud, 70-degree cone of absolute black in front of you (tier 5). Every enemy hit has their star put out: their constellation moves are silenced for 2.5 s and the move they used most recently goes back on full cooldown. Their star goes dark in the server's sky until the silence ends. Dominion: silenced enemies also lose sight for 1.5 s.
  - Hold: (up to 1.5 s) Narrow it to a single 100-stud line of black that puts out one star for 4 s (tier 5).
  - CC: silence 2.5 s (hold: 4 s); not a stun. Counter: 0.6 s windup with the scepter raised and the stars above the cone guttering: dodge sideways or roll behind him, since the cone only reaches 50 studs in front. Silence stops constellation moves only: M1s, weapon arts, items and the dodge all still work. The hold is a thin line you can strafe.
  - Looks like: Above him, real stars in the skybox wink out one after another along the cone; the sweep itself is a fan of pure black with a hairline white leading edge. Each target's constellation aura snuffs out like a candle with a thin curl of white smoke.
- **F: The Eye Behind the Sky** (zone, tier 6, 100 s, 150 studs). *In every old story about the end of the world, the stars go out one by one, and then something in the dark opens its eye.*
  - Tap: After a 2 s windup (the sky over 150 studs goes starless and a vast closed eye made of night forms in it, its edge drawn on the ground in white), the eye opens for 8 s. Everything under it is Dominion. Every second its gaze falls on the enemy under open sky with the most current health (a white ring shows 0.5 s first) and crushes them with a column of night (tier 4). Enemies under the eye can't cast their own F. When it closes, every enemy still under open sky beneath it takes the whole weight of the night (tier 6). Caps at 70% of a same-level player's max health.
  - Hold: (optional) Keep the eye on yourself: an 80-stud eye follows you for 6 s and its gaze falls every 0.75 s.
  - CC: no F while under the eye; final weight: 1.5 s stun at its center. Counter: The gaze needs open sky: get under a roof, a bridge or into a cave. Light makes a blind spot: a Signal Flare or any fire or sun move keeps the gaze off a 12-stud circle while it burns. The white edge on the ground shows all 150 studs for the whole 2 s windup, and the final weight is the part that hurts, so be out before the eye closes.
  - Looks like: The real sky over the area goes black, every star in it winks out, and an eye the size of a mountain, made of a deeper black with a white hairline rim, slowly opens; inside it, faint unknown stars turn. Each gaze is a silent column of black with a white edge. The final weight drops like the whole night landing at once, followed by 1 s of total silence.

**Awakening: The Night Unmasked.** His silhouette loses its edges, a crown of seven black stars circles his head, and his name tag flickers between ??? and nothing at all. Dominion also covers 20 studs around him in daylight. Emperor's Night lasts 8 s, and enemies who walk into it after it falls lose sight too (still once every 90 s). The Door Behind the Stars holds 2 charges. Tithe of Light takes 20% of each stat and can hold 4 tributes. The Eye Behind the Sky stays open for 10 s. *(Story: When the last lamp goes out there is nothing left to hide behind, and he no longer has to look in through holes.)*

**Combo:** Z (night falls: they can't see you) > X into the strongest one's shadow > C (lift and tithe) > M1 x4 > V (put out their star) > M1 x5, with Dominion's +20% the whole way.

### How he is earned

Never sold for Robux, never in the Star Seer, never in the Codex lists or the Star Shop. Exactly one player across every server holds him at a time (The Only One). He is earned through the hidden ending, or taken from the current holder in a Throne Duel.

All five moves are usable the moment you take the throne (no mastery gates). The Awakening still needs Mastery 500.

**Hidden requirements:**
1. You are Level 2,500 or higher.
2. You have unlocked all 24 Fable Codex pages (you have held every Fable star at least once).
3. You have unlocked at least 8 of the 12 God Tier Codex pages.
4. You are sitting in the driver's seat of the exact truck you woke up in, at night.
5. The current Final Condition is true (one hidden condition at a time; it re-rolls whenever the star returns to the world).
6. You press the horn.

**Final Condition pool** (one active, never shown):
- A Starshower is happening.
- An Ash Storm is happening.
- It is exactly in-game midnight.
- You have no constellation equipped.
- You have not dealt damage for a full in-game day.
- Your Ember Flask is completely empty.
- You have not died for 3 real days.
- No other player is anywhere in the Graveyard.

**The Last Night:** If everything is true, the horn sounds like the very first sound in the game, long and low, and the player is taken to the Firmament Observatory (a separate reserved place). The Last Night plays as written in GDD section 18, including the Unwritten wearing the player's own build; one death anywhere sends them back to the truck. New ending: when the Unwritten goes quiet, the observatory dome splits open and the Outer Night looks in. A voice from no direction says: "Someone has to sit where the lamps can't reach. I'm tired of watching alone." A black crown settles on the player, and the sky gains one star with no light.

**Succession:**
- The first player to finish the final mission takes the throne.
- Anyone after who meets every requirement plays the whole final mission and wins the same fight, but the dome opens on an empty sky and a note: "The night already has an emperor. It will remember that you came. - ???" They earn the title Worthy.
- Worthy players sense the holder: when he is in their server, the lightless star pulses for them. They still have to work out which player it is.
- Throne Duel: once per real week, a Worthy player can challenge the holder with the Bow emote. Both go to a private arena under the broken moon at Even Ground levels. If the challenger wins, the ??? passes to them and the old holder becomes Rested. The holder can't decline.
- Ordinary deaths in open-world PvP never transfer him. Only the Throne Duel does.

**The burden:**
- Nameless: your name, level, constellation and stats show as ??? to everyone else. You don't appear on leaderboards and can't be inspected.
- Log in at least once every 7 real days or the star falls: every player in every server sees a single long line of black light fall from the sky, the star returns to the world and the Final Condition re-rolls.
- Whenever you are in a server, its sky holds one extra star with no light, a black pinhole with a white rim.

*Design option:* If one holder in the whole game proves too punishing, switch the global lock to one holder per server. Everything else still works.
