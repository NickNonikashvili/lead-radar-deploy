# Brief: AFTERSKY constellation abilities, rework 2 (stronger, story-driven, unique)

You're rewriting the **abilities** of AFTERSKY's constellations (a Roblox open-world action RPG that plays like a hit
Roblox fruit game: flashy, readable, fast PvP). A constellation is a fallen star that remembers one story (a
historical legend, a fable or a god's myth). Bonding it gives a full moveset. The designer read the current kits and
said three things. Every kit you write must answer all three:

1. **Stronger.** The moves feel too small. Bigger hits, bigger areas, more spectacle, real payoffs. Each move
   should make a player say "I want that one".
2. **From the story.** Every ability must come from a specific moment, object or character of that
   constellation's legend, and a player who knows the story should recognize it. Write the link down (`story_link`).
3. **Unique.** No two constellations may share an ability. A plain "dash 18 studs", "fireball", "slow zone",
   "summon allies" or "parry stance" is banned unless the story turns it into something only this star could do.
   Each kit is built around its own **signature mechanic** (assigned below; nobody else has it).

## Inputs
- `Redesign_v3/data/constellations/<your file>.json`: the current kits (and missions, which you do NOT touch).
  These are the moves being replaced. **Write new abilities:** keep at most ONE move name per kit from the current
  kit, and even then give it a new, stronger effect. Keep the constellation's `type` (Valor, Element or Form)
  exactly as it is.
- `Reference/constellations.json`: each star's epithet, home region and one-line legend.
- The v2 GDD text (`AFTERSKY_GDD.txt` in the scratchpad: `/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/AFTERSKY_GDD.txt`), sections 15-17, for each star's
  page. The world's own lore: the stars fell after a war of **Myth Engines** (city-sized war machines) broke the sky;
  the dead wake as **Strays** in the ash around Kindle; being remembered is a kind of survival. God Tier stars
  are named by epithet, never by the god's name (write "the Thunder Sovereign", not "Zeus"). Same for every text you write.
- The real legends themselves: use what you know. Be accurate and specific (Archimedes' lever and claw, the Snow
  Queen's troll mirror, the Pied Piper's unpaid fee, the nine nights on the World Tree...).

## Controls and rules (unchanged)
- With the constellation held: **M1** (basic combo) and moves on **Z X C V F**. Every move has a **tap** version and
  a **hold** version (the hold is a charged or alternate form, not just "more damage"). F's hold is optional.
- Mastery unlocks: Z at 1, X 25, C 75, V 150, F 300, **Awakening** at 500.
- Types: `Valor` (weapons, martial arts), `Element` (become or command an element; basic M1s from players without
  Iron Will pass through them), `Form` (transform into a beast or mythic shape; F is usually the full form).
- Rim color by grade (Historical amber, Fable silver-blue, God Tier white-gold) plus each kit's signature color.
  The world is colorful now: make the VFX gorgeous and readable. No gore: hits spark light, ash, ink or petals.

## Power (this rework raises it)
Damage = `BaseHit(level) x tier multiplier x grade multiplier (Historical 1.0, Fable 1.3, God Tier 1.7)`.
Tier multipliers: **1 x1.0, 2 x1.8, 3 x2.8, 4 x4.0, 5 x5.5, 6 x7.5** (tier 6 is new: God Tier F only).

| Slot | Damage tier | Cooldown | Role |
|---|---|---|---|
| Z | 2-3 | 4-8 s | The kit's identity move, usable from Mastery 1. Never a plain dash |
| X | 3-4 | 7-12 s | Combo starter or main tool |
| C | 3-4 | 9-16 s | The signature mechanic's main payoff, or the kit's trick |
| V | 4-5 | 13-22 s | The big story moment: a showpiece move |
| F | Historical 5, Fable 5, God Tier **6** | 55-100 s | The ultimate: the legend's climax. God Tier F fills the screen |

Holds may go one tier above the tap (never above the slot's max, never above 6), or do something different.
Ranges are bigger than before: ultimates 40-90 studs, God Tier ultimates up to 120.

**PvP rules every move must still respect** (stronger does not mean unfair): hard stun at most 1.2 s (an F may do
1.5 s); root at most 2 s; every big move has a telegraph that matches its power (a windup, glow or ground marker);
each kit has at least one mobility option and one combo starter; an F deals at most **55% (Historical), 60%
(Fable) or 65% (God Tier)** of a same-level player's max health in one cast; nothing one-shots a same-level player
at full health; every move has a real counter.

## Your output: one JSON file (the path is in your task)
A JSON array, one object per constellation, in your list's order. Abilities only (the missions are merged back
from the old file by the lead):

```json
{
  "name": "Musashi",
  "type": "Valor",
  "signature_color": "steel white and ink black, amber rim",
  "legend": "2-3 sentences: the story this star remembers, the real legend, told vividly.",
  "fantasy": "One sentence: what playing it feels like.",
  "signature": {"name": "The assigned mechanic's name (you may polish it)", "effect": "The rule, precisely, with numbers. 2-4 sentences.", "story_link": "Where it comes from in the legend."},
  "passive": {"name": "...", "effect": "With numbers.", "story_link": "..."},
  "m1": "The basic combo while the constellation is held (one line, its own flavor).",
  "moves": [
    {"key": "Z", "name": "...", "kind": "projectile | dash | aoe | grab | buff | summon | counter | transform | zone | construct | trap | swap | stance",
     "story_link": "The exact moment or object of the legend this is (one sentence).",
     "effect": "TAP: what happens, with numbers (studs, seconds, hits). 1-3 sentences. Show how it uses the signature mechanic where it does.",
     "hold": "HOLD: the charged or alternate version, with numbers. 1-2 sentences.",
     "damage_tier": 3, "cooldown_s": 6, "range_studs": 30,
     "cc": "e.g. 0.8 s stun, launch 10 studs, root 1.5 s, knockback 20 studs, or none",
     "vfx": "Colors, shapes, sound. One or two sentences.",
     "counter": "How to beat it."},
    "... X, C, V, F in that order ..."
  ],
  "awakening": {"name": "The awakened form's name, from the story's climax", "story_link": "...",
                "effect": "How the character looks now, the signature mechanic's upgrade, and an upgrade to at least 3 moves (name them). 3-5 sentences."},
  "combo": "A sample combo, e.g. M1 x3 > X (launch) > Z > hold C > V."
}
```

## Quality bar
- **Specific beats generic.** "Plant the hare-omen at a target" beats "mark an enemy". Every move needs a hook
  that only exists because of this story.
- **Use the signature mechanic everywhere.** At least 3 of the 5 moves read, build or spend it.
- **No repeats inside your file, or against the other files.** The full list of signature mechanics is below so
  you can see everyone's ground. Don't build a move around another star's mechanic (for example, nobody but
  Houdini swaps places; nobody but Medusa uses facing direction; nobody but the Shapeshifting Trickster swaps
  between animal forms; nobody but the Pied Piper has a rhythm timing; nobody but Anansi copies enemy moves).
- Move names are unique across the whole game, evocative and drawn from the story (a quote, an object, a place).
- Tight writing: no filler, plain characters (no emoji), numbers everywhere a builder needs them.
- When done, run the validator and fix every error:
  `python3 /workspace/lead-radar-deploy/AFTERSKY_Assets/Redesign_v3/_work/validate_abilities.py <your_output.json>`

## The 56 signature mechanics (assigned; one per star, never shared)

**Historical**
| Star | Signature | The rule (develop it; keep the idea) |
|---|---|---|
| Musashi | The Five Rings | Each move advances a ring cycle Earth > Water > Fire > Wind > Void; the current ring adds its effect to the next move (Earth guard-break, Water free follow-up, Fire extra burning hit, Wind range and speed, Void unblockable). Arriving late (waiting) is a weapon too. |
| Leonidas | The Three Hundred | A visible count of 300 spectral Spartans: blocked and frontal hits spend Spartans instead of health; moves can commit Spartans for bigger effects; below 100 he fights harder (the last stand). Refills out of combat. |
| Joan of Arc | Heed the Voices | Every few seconds a saint's voice names one of her moves above the hotbar; casting that move within 5 s gives its empowered "Heard" version and Faith. At full Faith the banner ignites. |
| Tesla | Alternating Current | Hits carry + or - polarity. Hitting a target with the opposite charge completes a circuit (chain lightning, bonus damage); the same charge repels them. He chooses polarity per move. |
| Archimedes | Circles in the Sand | He draws geometry: moves leave chalk points; 3 points make a triangle (a buffed area), a circle drawn around you is "do not disturb" ground. Levers and mirrors use the shapes. |
| Boudica | The Hare of Andraste | She releases a spirit hare that runs the battlefield; enemies it passes are Foretold. Moves on Foretold enemies erupt and build Rebellion. Following the hare's path empowers her. |
| Sun Tzu | All Warfare Is Deception | Release a move early to feint: a perfect fake telegraph. Enemies who react (block, dodge, use a move) become Deceived (exposed) and he gains Advantage to spend. |
| Hannibal | Double Envelopment (Cannae) | Hits from two sides of a target within 2 s (him and his war elephant, torch-oxen or a thrown force) Encircle it: bonus damage and it can't escape the pocket. Plus "find a way or make one": he breaks through obstacles. |
| Spartacus | Unbroken | Every stun, root or grab on him becomes Defiance; at full Defiance his next move breaks the chains as a weapon. Breakaway costs him no Will. |
| Nzinga | The Throne She Made | Offered no chair, she made her own throne: she raises a throne anywhere; near it her moves are Decreed (bigger, commanding), and she can retreat to it once (guerrilla). |
| Alexander | No More Worlds to Conquer | Every new target hit this fight is a Conquest (stacking power). When no one new remains, he weeps for a moment, then his next move is world-sized. |
| Cleopatra | Devotion | Hits build Devotion; at 3 an enemy is Enthralled: their next attack on her is redirected to the nearest other enemy (or misses in a duel). The pearl dissolved in vinegar is a wager move. |
| Rasputin | The Three Deaths | Poisoned, shot, drowned: the first fatal damage-over-time, projectile and melee hit each leave him alive once per life (one save per 60 s), and each save gives him a Grudge on the killer. |
| Houdini | Metamorphosis (the trunk swap) | He tags up to 2 "trunks" (objects, enemies, allies) and swaps places with one instantly; whatever was aimed at him hits what's now there. Passive: sees through illusions and clones. |
| Leonardo | From Sketch to Machine | First cast of a move draws a glowing blueprint; casting again beside the blueprint builds the real invention (a persistent machine). Mirror writing flips things. |
| Galileo | The Four Moons | Io, Europa, Ganymede and Callisto orbit him as ammo, each with its own effect (Io burns, Europa freezes, Ganymede shields, Callisto scouts); moves launch specific moons, and they return. |
| Ada Lovelace | Write the Program | Record mode stores up to 3 moves on punch cards; Run executes the stored program from where she stands, in order, while she does something else. |
| Mansa Musa | The Treasury | He earns Gold on hits and over time and can Pay any move for an upgraded version; gold scattered on the ground causes Inflation: enemies standing in it deal less. |
| Ching Shih | The Red Flag Flagship | A phantom red-sailed junk sails the horizon behind her (over land as a ghost); her moves command it: broadsides, grappling lines, a boarding party. |
| Tomoe Gozen | Worth a Thousand | Her power scales with how many enemies (players, monsters, summons, clones) surround her; alone with one foe she issues a champion's challenge instead. |

**Fable**
| Star | Signature | The rule |
|---|---|---|
| The Tortoise | Slow and Steady | Slower base speed, but every second without dashing or being stopped stacks Steady (damage reduction and damage). Dashing resets it. The hare is a rival who naps. |
| Icarus | Wax and Sun | He flies; altitude builds Heat. Hot moves are stronger, but at max Heat the wax melts: he falls (a huge crash) and loses his wings for a few seconds. |
| The Big Bad Wolf | Huff, Puff, Blow It Down | Huff charges: 1 blows away shields (straw), 2 breaks guard (sticks), 3 knocks down constructs, walls and cover (bricks). The anti-defense star. |
| The Monkey King | The Ruyi Staff | Every move can be cast at Needle, Staff or Pillar size: tap small and fast, hold to grow it huge (longer, slower, bigger). |
| The Boy Who Cried Wolf | Wolf! Wolf! | Each cry summons a wolf that is either Fake (harmless, taunts) or Real (full damage). The cycle is two fakes then a real one, and he can lie to break the pattern. |
| Baba Yaga | Do My Chores | Her moves hang an impossible chore over the target (don't dash, don't use a move, stand still...). Breaking it brings her curse; keeping it is rewarded with a small gift. |
| The Snow Queen | The Troll Mirror's Splinters | Eye splinters make the target see false mirror images of her; heart splinters freeze their warmth (slow, she drains). She can shatter or pull the splinters. |
| The Headless Horseman | The Detached Head | His burning pumpkin head is a separate object he throws and places; he sees and can strike from where it lies, and recalls it. He can't cross running water (his weakness). |
| The Pied Piper | The Tune | A visible beat (metronome) pulses; moves cast on the beat are In Tune (stronger and they lure); the tune strings moves into melodies. The unpaid fee is his passive. |
| Rip Van Winkle | Twenty Years Pass | His moves age what they hit: buffs, shields, summons and constructs expire faster, enemies gain Years (slower attacks). He can doze for a moment while the world ages around him. |
| The Kitsune | Nine Tails | She grows tails by landing hits (1 to 9); each tail adds power and a stored foxfire. Hit by a big move, she loses tails. At 9 tails the full form opens. |
| The Little Match Girl | The Last Matches | A box of matches is her ammo; each move strikes some. The fewer matches left, the brighter (stronger) each burns. The last match calls her grandmother. |

| Star | Signature | The rule |
|---|---|---|
| King Arthur | The Round Table | Allies within range are Sworn (up to 12 seats): each Sworn ally empowers him and they gain defense. Alone, spectral knights take the empty seats. |
| Anansi | Owner of All Stories | Hitting an enemy with a move steals the story of the last move they used: he can cast it once, in his own spider-silk style. |
| Scheherazade | To Be Continued | Every move ends on a cliffhanger: its finishing part is held in suspense and fires whenever she chooses (up to 6 s later, from wherever she is). |
| Medusa | The Gaze | Enemies facing her inside her gaze cone build Stone; looking away protects them. At full Stone they petrify (capped CC). |
| Jack and the Beanstalk | Fee-Fi-Fo-Fum | Each theft (hit) angers the Giant; at full anger the Giant's foot comes down on the area around Jack's foes. The beanstalk is his vertical escape. |
| Hansel and Gretel | Never Apart | You play Hansel with Gretel fighting beside you as a partner; swap which sibling you control. Together they're stronger; apart, weaker. The pebble trail links them. |
| Rumpelstiltskin | The Three Prices | Hits sign contracts with escalating prices (the necklace, the ring, the firstborn): a buff, cooldown time, then their next move or summon becomes his. If the target lands a move on him while three contracts stand, his name is guessed: contracts void, he's stunned. |
| The Frog Prince | The Curse Breaks | He starts as the Frog; being slammed into a wall (or returning the golden ball) breaks the curse and he becomes the Prince for a while, with a different kit. Iron Henry's three bands are armor that snaps. |
| Cinderella | Until Midnight | Her transformation starts a clock; at midnight she reverts to Cinder. She leaves a glass slipper where she transformed and can return to it to start the ball again. |
| Momotaro | Millet Dumplings | Three dumplings: feed one to call the Dog, Monkey or Pheasant, toss one to an ally to make them a companion, or eat one for peach strength. |
| John Henry | Race the Drill | A steam drill sets a pace; if his hit count in the last 10 s beats it, he's Ahead (stronger), behind, he's pushed. He wins with the hammer in his hand. |
| The Firebird | Shed Feathers | She sheds burning feathers (on dashes, hits taken, moves) that light the ground; she can recall them all through enemies or give them to allies. Her enchanted dance is a move. |

**God Tier**
| Star | Signature | The rule |
|---|---|---|
| The Thunder Sovereign | King of the Sky | No one stands above him: anyone higher than him (jumping, flying, on roofs) is auto-targeted by his bolts, and his damage grows against bigger and higher-level foes (the Titans). |
| The One-Eyed Wanderer | The Price of Wisdom | Hold any move to pay health (his eye, his nine nights on the Tree) and carve a rune into it for a stronger version; the paid health returns slowly. |
| The Weigher of Hearts | Heavy Hearts | Every enemy carries a heart weighed by the damage they dealt in the last 20 s. Heavier than the feather: Judged (more damage, the Devourer may take them). Lighter: spared, and he heals. |
| The World Serpent | The Endless Circle | His body leaves a trail; closing a loop around enemies Encircles them (they can't leave). His venom counts nine steps. |
| The Broken Moon | Three Pieces | Three moon pieces hang above her: Crescent (speed), Half (balance), Full (power). The aligned piece sets her gravity and her moves; she turns the alignment. She broke shielding the world, so she can shield others. |
| The Fire-Thief | Steal and Give | Every hit steals Fire: the target's cooldowns grow, his shrink. He can give stolen Fire to allies. Chained, his wounds regrow. |
| The Lord Below | Two Realms | He steps between the living world and the realm below (a shadow layer under the floor), untargetable but slow; he can drag one foe Below for a short duel where he is stronger. |
| The Grey-Eyed Strategist | Studied | Every enemy move she blocks, parries or dodges is Studied: it deals less to her for the rest of the fight, and she can turn studied moves back on the user. Born armored. |
| The Smith of the Burning Mountain | Masterwork | He forges gear mid-fight for himself or allies (shield, helm, greaves, net, throne): each forged piece is a real buff. His automata and the trap throne come from the forge. |
| The Feathered Serpent | The Return | He departs as wind and returns with power that grows the longer he was gone (up to 6 s). He can raise fallen allies from bones of the underworld. |
| The Shapeshifting Trickster | Many Shapes | He swaps between animal forms (salmon, mare, fly, seal), each with its own mini-kit; his lies and the mistletoe are moves. The binding is his ultimate. |
| The Sun Who Sails | The Twelve Hours | A personal day-night cycle sails around his HUD: by day he burns with the sun; by night he sails the underworld and fights the chaos serpent. Each move has a day and a night version. |
