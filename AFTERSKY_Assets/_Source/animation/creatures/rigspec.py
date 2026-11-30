"""Per-rig animation spec: class (from bone names + proportions), role, and per-rig motion choices.

Roles and their action sets
  monster        Idle, Move, Attack1, Hit, Death
  boss           Idle, Move, Attack1, Attack2, Special, Roar, Hit, Death     (region bosses, Depth Lords, Wardens,
  world_boss     same as boss                                                 mission final-trial bosses)
  npc            Idle, Talk, Walk, Work (where a work loop fits)
  mission_enemy  Idle, Move, Attack1, Hit, Death     (hostile mission figures that are not the final boss)
  companion      Idle, Move, Attack1, Hit, Death     (allies that fight beside the player)
  figure         Idle, Move (if it moves), Act       (non-hostile mission figures, mounts, props)
"""
import importlib

R15_LEGS = {"LeftUpperLeg", "LeftLowerLeg", "RightUpperLeg", "RightLowerLeg"}
R15_UP = {"LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "RightUpperArm", "RightLowerArm"}


def classify(bones, name=""):
    b = set(bones)
    if any(x.startswith("Horse_") for x in b):
        return "horseman"
    if any(x.startswith("Rat1_") for x in b):
        return "swarm"
    if "LegL1_Upper" in b and "ClawL_Arm" in b:
        return "crab"
    if R15_UP <= b and R15_LEGS <= b:
        return "biped"
    if R15_UP <= b:
        return "floating"
    if "LegFL_Upper" in b and ("Spine" in b):
        return "quadruped"
    if "Spine1" in b and "Head" in b:
        return "serpent"
    return "special"


# ------------------------------------------------------------------------------------------------ table
# keys: cls (override), role, gait, idle, atk1, atk2, special=(type, title, note), roar, death, weight, twohand,
#       work (npc loop), act (figure act), tmul (time scale), tele_mul, summary (GDD intent for the spec)
B = "boss"
T = {
    # ---------------- NPCs
    "Lamplighter_Female": dict(role="npc", work="lamp", summary="Lamplighter; keeps Kindle's lamps lit."),
    "Lamplighter_Male": dict(role="npc", work="lamp", summary="Lamplighter; keeps Kindle's lamps lit."),
    "Noodle_Stall_Cook": dict(role="npc", work="stir", summary="Kindle noodle stall cook: stirring the pot."),
    "The_Collector": dict(role="npc", work="appraise", summary="Star Shop keeper: turns trinkets over."),
    "Two_Hands_Ozzie": dict(role="npc", work="hammer", summary="Kindle Forge: hammering at the anvil."),
    "Wren": dict(role="npc", work="write", idle="calm", summary="The Last Witness: writes in the ledger."),
    # ---------------- world bosses
    "Myth_Engine_Atlas": dict(role="world_boss", gait="heavy", idle="heavy", weight="colossal", atk1="stomp", atk2="slam",
                              special=("globe", "Globe Crash", "Heaves the globe off its shoulders and brings it crashing down in front."),
                              death="crumble", summary="Dormant war automaton carrying a globe; wakes as a world boss."),
    "Myth_Engine_Colossus_of_Babel": dict(role="world_boss", gait="heavy", idle="heavy", weight="colossal", atk1="slash_l", atk2="rifle",
                                          special=("barrage", "Rifle Barrage", "Plants its feet and fires the Myth Rifle three times."),
                                          death="crumble", summary="Tiered tower automaton: Myth Rifle (R) and crane hook (L)."),
    "Myth_Engine_Iron_Shepherd": dict(role="world_boss", gait="heavy", idle="heavy", weight="colossal", atk1="slash", atk2="overhead",
                                      special=("toll", "Herd Bell", "Rings the herd bell with its whole body three times, calling the flock."),
                                      death="crumble", summary="Shepherd automaton with crook, lantern and herd bell."),
    "Starfall_Behemoth": dict(role="world_boss", weight="colossal", atk1="gore", atk2="tailsweep",
                              special=("rearstomp", "Meteor Call", "Rears up on its hind legs and slams down, calling meteors."),
                              summary="Meteor-shower world boss, molten-cracked quadruped."),
    "The_Cantor": dict(role="world_boss", idle="float", atk1="cast1", atk2="summon",
                       special=("channel", "Dimming Hymn", "Sings: rises with arms flung wide; stars dim; releases a pulse."),
                       summary="Leader of the Rust Choir on Choir Nights."),
    # ---------------- region bosses
    "The_Tow_King": dict(role=B, cls="towking", weight="colossal", summary="Graveyard boss: tow truck rebuilt into a crawling scrap giant."),
    "The_Spire_Warden": dict(role=B, gait="heavy", idle="heavy", weight="colossal", atk1="slash", atk2="combo",
                             special=("slam", "Topple Slam", "Two-handed blade plunge that shakes the falling tower."),
                             death="crumble", summary="Old Babel boss: skyscraper guardian fought down a falling tower."),
    "The_Antlered_Unwritten": dict(role=B, weight="colossal", atk1="gore", atk2="rearstomp",
                                   special=("charge", "Antler Charge", "Lowers the branch-antlers, paws the ground and charges."),
                                   summary="Rootwild boss: blank-faced stag with branch antlers."),
    "The_Deep_Crab_Queen": dict(role=B, weight="colossal", summary="Drowned Coast boss: burrows under the flooded streets."),
    "The_Last_Train_Locomotive": dict(role=B, cls="loco", weight="colossal", summary="Underway boss (front): the ghost locomotive."),
    "The_Last_Train_Carriage": dict(role=B, cls="carriage", weight="colossal", summary="Underway boss (rear): the carriage players fight inside and on."),
    "The_Mirror_Sphinx": dict(role=B, weight="colossal", atk1="swipe", atk2="wingbuffet",
                              special=("riddle", "The Riddle", "Sits back, wings spread, tilts its mirror face to ask; a wrong answer is punished with a beam."),
                              summary="Glasslands boss: asks riddles mid-fight."),
    "Captain_Hoarfrost": dict(role=B, gait="heavy", idle="proud", weight="colossal", atk1="slash", atk2="thrust",
                              special=("spin", "Hoarfrost Gale", "Spins with the sabre out, a ring of freezing gale."),
                              summary="Frostbound boss: captain of the crashed sky-ship, still at the wheel."),
    "The_Crater_Heart": dict(role=B, cls="heart", weight="colossal", summary="Wound boss: the still-beating core of the first fallen star."),
    "The_Star_Eater": dict(role=B, cls="whale", weight="colossal", summary="Skyfall boss: a sky-whale that swallows falling stars."),
    # ---------------- Depth Lords / Warden
    "The_Hollow_Choir": dict(role=B, cls="choir", weight="colossal", summary="Depth Lord: a choir of mouths."),
    "The_Ink_Leviathan": dict(role=B, weight="colossal", summary="Depth Lord: 60-stud ink serpent swimming through air."),
    "The_Clockless": dict(role=B, idle="float", weight="colossal", atk1="slash", atk2="combo",
                          special=("stutter", "Stopped Hour", "Bends time: stutter-frame poses, an impossible hold, two cuts at once."),
                          summary="Depth Lord that bends time; clock hands as blades."),
    "The_Mirror_Legion": dict(role=B, gait="heavy", idle="menace", weight="colossal", atk1="slash", atk2="combo",
                              special=("spin2", "Legion Split", "The mirrored copies tear loose in a double whirl of Severance."),
                              summary="Depth Lord made of mirrored copies of you."),
    "The_Nameless": dict(role=B, idle="float", weight="colossal", atk1="claw", atk2="grab",
                         special=("channel", "Erase", "Opens wide and draws the light in, then erases a ring around it."),
                         summary="Depth Lord: pure black with a thin white edge."),
    "Descent_Warden": dict(role=B, gait="heavy", idle="proud", weight="heavy", atk1="overhead", atk2="thrust",
                           special=("summon", "Seal the Floor", "Plants the lantern staff; the sigil flares and seals the floor."),
                           summary="Warden every 10 floors of the Endless Descent."),
    # ---------------- region monsters
    "Paper_Shade": dict(gait="stalk", idle="twitchy", atk1="claw", death="dissolve", weight="light"),
    "Hollowed_Scavenger": dict(gait="shamble", idle="twitchy", atk1="overhead"),
    "Faceless_Clerk": dict(gait="walk", idle="hunched", atk1="thrust"),
    "Drowned_Commuter": dict(gait="shamble", idle="twitchy", atk1="overhead"),
    "Paper_Dryad": dict(gait="walk", idle="calm", atk1="cast", weight="light", death="dissolve"),
    "Root_Hollowed": dict(gait="shamble", idle="twitchy", atk1="claw"),
    "Diver_Hollowed": dict(polearm=70, gait="heavy", idle="twitchy", atk1="thrust", weight="heavy"),
    "Kelp_Horror": dict(gait="heavy", idle="heavy", atk1="claw", weight="heavy"),
    "Tide_Wraith": dict(idle="float", atk1="claw", weight="light"),
    "Lighthouse_Echo": dict(gait="walk", idle="calm", atk1="cast1"),
    "Signal_Wraith": dict(idle="float", atk1="cast"),
    "Train_Ghoul": dict(gait="knuckle", idle="menace", atk1="bite"),
    "Stationmaster": dict(gait="march", idle="proud", atk1="slash", weight="medium"),
    "Mirage_Stalker": dict(gait="stalk", idle="menace", atk1="claw"),
    "Shard_Golem": dict(gait="heavy", idle="heavy", atk1="punch", weight="heavy", death="crumble"),
    "Sunscorched_Hollowed": dict(gait="shamble", idle="twitchy", atk1="claw"),
    "Ice_Wraith": dict(idle="float", atk1="cast", weight="light"),
    "Frozen_Legionary": dict(gait="march", idle="proud", atk1="thrust"),
    "Avalanche_Golem": dict(gait="heavy", idle="heavy", atk1="slam", weight="heavy", death="crumble"),
    "Starburnt_Hollowed": dict(gait="shamble", idle="twitchy", atk1="slash"),
    "Unwritten_Knight": dict(gait="march", idle="proud", atk1="overhead", twohand=True),
    "Ink_Behemoth": dict(gait="knuckle", idle="heavy", atk1="slam", weight="heavy"),
    "Storm_Harpy": dict(gait="fly", idle="menace", atk1="claw", weight="light"),
    "Skyfall_Sentinel": dict(polearm=70, gait="heavy", idle="proud", atk1="thrust", weight="heavy"),
    "Driftstone_Colossus": dict(gait="heavy", idle="heavy", atk1="punch", weight="heavy", death="crumble"),
    "Hollowed_Husk_A": dict(gait="shamble", idle="twitchy", atk1="overhead"),
    "Hollowed_Husk_B": dict(gait="shamble", idle="twitchy", atk1="overhead"),
    "Rust_Choir_Acolyte": dict(gait="walk", idle="hunched", atk1="cast"),
    "Rust_Choir_Singer": dict(polearm=60, gait="walk", idle="proud", atk1="thrust"),
    "Rust_Rat": dict(atk1="bite", weight="light"),
    "Barkback_Boar": dict(atk1="gore"),
    "Thorn_Wolf": dict(atk1="pounce"),
    "Glass_backed_Wolf": dict(atk1="pounce"),
    "Rimehorn_Ram": dict(atk1="gore"),
    "Aurora_Fox": dict(atk1="pounce", weight="light"),
    "Crater_Wyrm": dict(atk1="bite"),
    # ---------------- missions: Fable
    "Anansi_Echo": dict(role=B, gait="stalk", idle="menace", atk1="claw", atk2="combo",
                        special=("summon", "Web of Stories", "Throws a hand to the sky and drives it down: web strands snare the arena."),
                        summary="Fable final trial: the trickster spider's echo."),
    "Baba_Yaga": dict(role=B, gait="limp", idle="hunched", atk1="overhead", atk2="slam",
                      special=("channel", "Bone Curse", "Crouches over the pestle, then flings a curse ring outward."),
                      summary="Fable final trial: the witch with her pestle."),
    "Hut_on_Chicken_Legs": dict(role="figure", cls="hut", summary="Wandering hut; turns and kneels when addressed."),
    "Stepmother_Echo": dict(role=B, gait="walk", idle="proud", atk1="claw", atk2="cast",
                            special=("summon", "Ash Chores", "Points to the floor: ash brooms and buckets rise to attack."),
                            summary="Cinderella final trial (one of three bosses)."),
    "Stepsister_Echo": dict(role=B, gait="walk", idle="proud", atk1="claw", atk2="kick",
                            special=("spin", "Ballroom Twirl", "A furious twirl in the ash-stained gown; spinning ring hitbox."),
                            summary="Cinderella final trial (two instances)."),
    "Sibling_Echo": dict(role="companion", gait="run", idle="calm", atk1="punch", weight="light", summary="Hansel/Gretel AI sibling companion."),
    "Witch_Echo": dict(role=B, gait="limp", idle="hunched", atk1="smash2", atk2="thrust",
                       special=("channel", "Oven Heat", "Gathers the oven's heat and breathes it out in a wave."),
                       summary="Hansel and Gretel final trial: near-sighted witch with her bread peel."),
    "Bull_Headed_Forgotten": dict(role=B, gait="heavy", idle="menace", weight="heavy", atk1="overhead", atk2="combo",
                                  special=("charge", "Labyrinth Charge", "Paws the ground twice, head down, then rushes horns-first."),
                                  summary="Icarus final trial: bull-headed Forgotten with a labrys."),
    "Golden_Goose": dict(role="figure", act="layegg", summary="Stealable treasure; lays golden eggs."),
    "The_Giant": dict(role=B, gait="heavy", idle="heavy", weight="colossal", atk1="overhead", atk2="stomp",
                      special=("slam", "Telegraph-Pole Smash", "Both hands on the club, raised to the clouds, then a shockwave smash."),
                      roar="sniff", summary="Jack final boss: the cloud-castle giant who hunts by smell."),
    "Drill_Myth_Engine": dict(role=B, gait="heavy", idle="heavy", weight="heavy", atk1="punch", atk2="slam",
                              special=("thrust", "Drill Rush", "Long wind-up, then drives the drill arm forward with its whole weight."),
                              death="crumble", summary="John Henry final trial: the steam drill rebuilt as a Myth Engine."),
    "Traitor_Knight": dict(role=B, gait="march", idle="menace", atk1="slash", atk2="combo",
                           special=("leap", "Dark Twin Plunge", "Leaps and drives the dark twin blade into the ground."),
                           summary="King Arthur final trial: wields your sword's dark twin."),
    "Medusa_Echo": dict(role=B, gait="walk", idle="menace", atk1="claw", atk2="cast1",
                        special=("gaze", "Petrifying Gaze", "Bows, then snaps upright and stares; look away or be stone."),
                        summary="Medusa final trial: fought through the shield's reflection."),
    "Momotaro_Dog": dict(role="companion", atk1="bite", weight="light", summary="Companion: tracks and bites."),
    "Momotaro_Monkey": dict(role="companion", gait="hop", idle="calm", atk1="claw", weight="light", summary="Companion: climbs, steals buffs."),
    "Momotaro_Pheasant": dict(role="companion", atk1="dive", weight="light", summary="Companion: dive-pecks from above."),
    "Ogre_King": dict(role=B, gait="heavy", idle="menace", weight="heavy", atk1="smash2", atk2="slash",
                      special=("slam", "Lamp-Post Quake", "Two-handed lamp-post club slam with a shockwave."),
                      summary="Momotaro final trial: the Ogre King in scrap armour."),
    "Ninepin_Crew_Ghost": dict(role="mission_enemy", gait="walk", idle="calm", atk1="bowl", death="dissolve",
                               summary="Rip Van Winkle: the ghostly ninepin crew bowls at the player."),
    "Rumpelstiltskin": dict(role=B, gait="hop", idle="twitchy", weight="light", atk1="kick", atk2="claw",
                            special=("stomp", "Name Stamp", "Stamps so hard he splits the floor (the tale's ending)."),
                            summary="Rumpelstiltskin final trial: a small Forgotten man mid-dance."),
    "Kings_Executioner": dict(role=B, gait="march", idle="proud", weight="heavy", atk1="smash2", atk2="slash", tele_mul=1.3,
                              special=("overhead", "The Pause", "Raises the great scimitar and the story pauses: the longest hold in the game, then the killing blow."),
                              summary="Scheherazade final trial: the story pauses before each killing blow."),
    "Sleeping_Forgotten_King": dict(role="figure", cls="biped", act="wake", idle="sleep", move=False,
                                    summary="Seated sleeping king; wakes each night to demand a story."),
    "The_Big_Bad_Wolf": dict(role=B, weight="heavy", atk1="bite", atk2="pounce",
                             special=("blow", "Huff and Puff", "Huge inhale, then a gale of breath that blows players back."),
                             summary="Big Bad Wolf final boss; invisible hunt phase."),
    "Ashborn_Alpha": dict(role=B, weight="heavy", atk1="bite", atk2="pounce",
                          special=("howl", "Pack Howl", "Throws its head back and howls; the pack answers."),
                          summary="Boy Who Cried Wolf final trial: truck-sized alpha."),
    "Ghost_Sheep": dict(role="figure", act="graze", fighter=True, summary="Ghostly flock member (defend-the-flock)."),
    "Great_Grey_Wolf": dict(role="figure", act="crouch", summary="Mount: carries the player across the Reach."),
    "Kashchei_the_Deathless": dict(role=B, gait="march", idle="proud", atk1="slash", atk2="cast",
                                   special=("summon", "Deathless Rise", "Raises a hand: fallen Forgotten rise again to fight."),
                                   summary="Firebird final trial: can't die while the needle is whole."),
    "The_Firebird": dict(role="figure", act="flare", summary="Lands in the orchard on the third night."),
    "Frog_Prince_Echo": dict(role="companion", gait="walk", idle="calm", atk1="slash", summary="Ally echo: fights beside the player."),
    "The_Frog": dict(role="figure", cls="frog", act="struggle", summary="Carried frog; thrown at the wall to break the curse."),
    "Well_Witch": dict(role=B, gait="limp", idle="hunched", atk1="cast", atk2="overhead",
                       special=("summon", "Drowning Call", "Raises the driftwood staff; well-water hands rise around the player."),
                       summary="Frog Prince final trial: the drowned witch."),
    "The_Headless_Horseman": dict(role=B, weight="heavy", summary="Headless Horseman: mounted boss (horse + rider rig)."),
    "The_Unwritten_Rider": dict(role=B, gait="march", idle="menace", atk1="slash", atk2="thrust",
                                special=("channel", "Unwriting", "Draws ink from the void where its head should be and bursts it outward."),
                                summary="Headless Horseman final trial: the first Unwritten players meet."),
    "Fox_Lantern_Bearer": dict(role="figure", gait="march", idle="calm", act="lookback", tmul=1.2, summary="Fox lantern wedding procession."),
    "The_Kitsune": dict(role=B, weight="medium", atk1="pounce", atk2="taillash",
                        special=("foxfire", "Nine-Tail Foxfire", "Fans all nine tails and releases foxfire."),
                        summary="Kitsune true form (the shadow with tails)."),
    "Grandmother_of_Light": dict(role="figure", idle="float", act="reach", move=False, summary="Vision reaching out a hand of light."),
    "The_Cold": dict(role=B, gait="heavy", idle="menace", weight="heavy", atk1="claw", atk2="cast",
                     special=("spin2", "Blizzard", "Becomes the storm: a double whirl that pulls the snow into a ring."),
                     summary="Little Match Girl final trial: a blizzard in the shape of a person."),
    "The_Monkey_King": dict(role=B, gait="hop", idle="menace", atk1="thrust", atk2="slash",
                            special=("spin2", "Ruyi Sweep", "Extends the staff (40 studs) and sweeps twice around."),
                            summary="Monkey King final trial."),
    "Piper_Echo": dict(role="figure", gait="walk", idle="calm", act="pipe", summary="Guide: walks ahead playing; never speaks."),
    "The_Debt": dict(role=B, gait="heavy", idle="heavy", weight="heavy", atk1="claw", atk2="slam",
                     special=("summon", "Collection", "Drives a hand into the ground: the rats and coins swarm out."),
                     summary="Pied Piper final trial: a Forgotten made of coins and rats."),
    "The_Taken": dict(role="figure", gait="walk", idle="calm", act="reach", tmul=1.25, summary="Echoes of the taken children, waiting."),
    "The_Snow_Queen": dict(role=B, gait="walk", idle="proud", atk1="cast", atk2="slash",
                           special=("channel", "Mirror Storm", "Raises the mirror shard; a storm of ice splinters bursts out."),
                           summary="Snow Queen final trial on a zero-friction lake."),
    "The_Hare": dict(role=B, weight="light", atk1="kick", atk2="pounce",
                     special=("dash", "Blur", "Coils low, then sprints at impossible speed (the fastest boss)."),
                     roar="rise", summary="Tortoise final trial: paper-white Forgotten hare."),
    # ---------------- missions: God Tier
    "Moon_Echo": dict(role=B, gait="walk", idle="float", atk1="cast", atk2="slash",
                      special=("channel", "Gravity Shift", "Lifts the cracked halo and flips the arena's gravity."),
                      summary="Broken Moon final trial avatar."),
    "Black_Jaguar_God": dict(role=B, gait="stalk", idle="menace", atk1="claw", atk2="kick",
                             special=("leap", "Shadow Pounce", "Sinks low, then pounces from shadow and pins."),
                             summary="Feathered Serpent final trial: steals your shadow."),
    "Fire_Thief_Echo": dict(role=B, gait="walk", idle="proud", atk1="slash", atk2="thrust",
                            special=("channel", "Stolen Fire", "Raises the fennel stalk; the fire bursts outward."),
                            summary="Fire-Thief final trial avatar."),
    "Forgotten_Eagle": dict(role="mission_enemy", atk1="dive", summary="Lands on the titan at noon; swarms after the chains melt."),
    "Riddle_Owl": dict(role="figure", act="riddle", summary="Sits in the olive tree and asks riddles."),
    "Strategist_Echo": dict(role=B, gait="march", idle="proud", atk1="thrust", atk2="punch_l", polearm=70,
                            special=("combo", "Foreseen", "Reads the move: a sweep flowing straight into a rising chop."),
                            summary="Grey-Eyed Strategist final trial avatar: shield and spear."),
    "Lord_Below": dict(role=B, gait="walk", idle="proud", atk1="thrust", atk2="slash", polearm=75,
                       special=("summon", "Shades", "Drives the bident down: shades of defeated players rise."),
                       summary="Lord Below final trial avatar with the bident."),
    "The_Ferryman": dict(role="figure", act="pole", move=False, summary="Pay the ferryman a coin."),
    "Three_Headed_Hound": dict(role="mission_enemy", weight="heavy", atk1="bite", summary="Guardian hound; each head acts alone."),
    "Sun_Swallowing_Wolf": dict(role=B, weight="colossal", atk1="bite", atk2="pounce",
                                special=("swallow", "Swallow the Sun", "Gapes its jaws impossibly wide and inhales the light."),
                                summary="One-Eyed Wanderer: the wolf at the World Tree's crown."),
    "Wanderer_Echo": dict(role=B, gait="walk", idle="proud", atk1="thrust", atk2="combo", polearm=75,
                          special=("summon", "Ravens", "Raises the spear; the two ravens dive."),
                          summary="One-Eyed Wanderer final trial avatar: beat him with feints."),
    "Giants_Stallion": dict(role="figure", act="rearkick", summary="The giant's horse that wrecks the wall overnight."),
    "Trickster_Echo": dict(role=B, gait="stalk", idle="menace", atk1="throw", atk2="slash",
                           special=("stutter", "Shapeshift", "Flickers between forms in stutter frames, then strikes twice at once."),
                           summary="Shapeshifting Trickster final trial avatar."),
    "Bronze_Giant": dict(role=B, gait="heavy", idle="heavy", weight="colossal", atk1="punch", atk2="stomp",
                         special=("slam", "Forge Quake", "Raises both fists and slams; lava cracks run out."),
                         death="crumble", summary="Smith final trial: the bronze guardian of the forge."),
    "Serpent_of_Chaos": dict(role=B, weight="colossal", summary="Sun Who Sails final trial: the serpent of chaos."),
    "Chained_Titan": dict(role=B, gait="climb", idle="climb", weight="colossal", atk1="overhead", atk2="slam",
                          special=("channel", "Shackle Surge", "Strains against the shackles until the mountain shakes."),
                          death="fwd", summary="Thunder Sovereign: a colossal Titan climbing the mountain."),
    "Thunder_Sovereign_Echo": dict(role=B, gait="march", idle="proud", atk1="throw", atk2="thrust",
                                   special=("summon", "Thunderbolt", "Raises the javelin to the storm and calls the bolt down."),
                                   summary="Thunder Sovereign final trial avatar."),
    "Great_Scales": dict(role="figure", cls="scales", summary="The balance that tips with the player's weight."),
    "The_Devourer": dict(role="mission_enemy", weight="heavy", atk1="bite", act="gape", summary="Guards the scales; jaws gape under the trial."),
    "World_Serpent_Echo": dict(role=B, weight="colossal", summary="World Serpent final trial avatar."),
    "The_Unwritten": dict(role=B, gait="heavy", idle="menace", weight="heavy", atk1="claw", atk2="combo",
                          special=("channel", "Erasure", "Opens like a book and pulls everything in; parts fade during this phase."),
                          death="dissolve", summary="Final boss of the Last Night."),
    # ---------------- missions: Historical
    "Brass_Automaton": dict(role=B, gait="march", idle="proud", atk1="punch", atk2="kick",
                            special=("counter", "Learned Counter", "Raises a perfect guard, then ripostes the instant you commit."),
                            summary="Ada Lovelace final trial: learns and counters your most-used move."),
    "Forgotten_Emperor": dict(role=B, gait="march", idle="proud", atk1="slash", atk2="thrust",
                              special=("summon", "Imperial Command", "Commands the chariots in with a raised sword."),
                              summary="Alexander final trial."),
    "Glass_Ring_Puzzle": dict(role="figure", cls="rings", summary="Rotate the rings until their shadows form a circle."),
    "Harbor_Claw": dict(role="figure", cls="harborclaw", summary="The Claw of Archimedes in the harbour wall."),
    "Forgotten_Legionary": dict(role="mission_enemy", gait="march", idle="proud", atk1="thrust", summary="Shield-wall legionary."),
    "Forgotten_Pirate_Captain": dict(role="mission_enemy", gait="walk", idle="proud", atk1="slash", summary="Forgotten pirate captain."),
    "Giant_Asp": dict(role=B, weight="colossal", summary="Cleopatra final trial: the giant asp."),
    "Queens_Echo": dict(role="figure", gait="walk", idle="proud", act="talk", summary="The queen's echo: asks you to win with wits."),
    "Clockwork_Orrery": dict(role="figure", cls="orrery", summary="Final-trial arena centrepiece: orbiting worlds."),
    "Forgotten_Judge": dict(role="mission_enemy", gait="walk", idle="proud", atk1="overhead", summary="Grey-robed judges who attack when you refuse."),
    "War_Elephant_Echo": dict(role="figure", act="kneel", atk1="rearstomp", summary="Elephant echo that kneels to be mounted."),
    "Forgotten_Spirit_Medium": dict(role=B, gait="walk", idle="hunched", atk1="cast", atk2="grab",
                                    special=("channel", "Seance", "Arms raised, trembling: spirits pour out in a burst."),
                                    summary="Houdini final trial: the Forgotten spirit medium."),
    "Forgotten_Siege_Engine": dict(role="figure", cls="trebuchet", fighter=True, summary="Destructible trebuchet bombarding the plaza."),
    "Mechanical_Lion": dict(role=B, weight="colossal", atk1="swipe", atk2="pounce",
                            special=("chestopen", "Lily Core", "Stunned: rears back and the chest doors swing open on the lily core."),
                            summary="Leonardo final trial: ten-times-life-size mechanical lion."),
    "Forgotten_King": dict(role=B, gait="march", idle="proud", atk1="overhead", atk2="slash",
                           special=("summon", "Hold the Line", "Calls the whip guards forward with a raised hand."),
                           summary="Leonidas final trial."),
    "Forgotten_Whip_Guard": dict(role="mission_enemy", gait="march", idle="menace", atk1="whip", summary="The king's whip guards."),
    "Forgotten_Beggar": dict(role="figure", gait="shamble", idle="hunched", act="reach", summary="Beggar at the golden gate."),
    "The_Price": dict(role=B, gait="heavy", idle="heavy", weight="heavy", atk1="punch", atk2="slam",
                      special=("grab", "Collect", "Lunges and clutches: steals carried Star Dust."),
                      summary="Mansa Musa final trial: a creature of coins."),
    "Forgotten_Swordsman": dict(role=B, gait="stalk", idle="menace", atk1="slash", atk2="thrust",
                                special=("combo", "Long Reach", "Sweep and rising chop at twice your reach."), roar="taunt",
                                summary="Musashi: the long-blade swordsman pacing the island."),
    "Faceless_Governor": dict(role="figure", gait="walk", idle="proud", act="talk", summary="Negotiation figure in the head chair."),
    "Forgotten_Mystic": dict(role=B, gait="walk", idle="hunched", atk1="cast", atk2="claw",
                             special=("channel", "Hypnosis", "Swaying channel; on release your controls flip."),
                             summary="Rasputin final trial."),
    "Forgotten_Champion": dict(role="mission_enemy", gait="march", idle="menace", atk1="slash", summary="Arena champion (Spartacus)."),
    "Forgotten_General": dict(role=B, gait="march", idle="proud", atk1="slash", atk2="thrust",
                              special=("summon", "Order of Battle", "Raises the command; the army surges."),
                              summary="Sun Tzu thirteenth-chamber boss."),
    "Cable_Forgotten": dict(role=B, gait="shamble", idle="twitchy", atk1="whip", atk2="grab",
                            special=("channel", "Live Wire", "Arms flung out, sparking, then a lightning discharge."),
                            summary="Tesla final trial: a Forgotten of tangled live cable."),
    "White_Pigeon": dict(role="figure", act="takeoff", summary="The pigeon you must follow across the rooftops."),
    "Forgotten_Demon_General": dict(role=B, gait="march", idle="menace", atk1="smash2", atk2="combo",
                                    special=("summon", "Thousand Soldiers", "Sweeps the arm: the crowd surges in."),
                                    summary="Tomoe Gozen final trial."),
    "Forgotten_Giant_Champion": dict(role=B, gait="heavy", idle="menace", weight="heavy", atk1="smash2", atk2="stomp",
                                     special=("leap", "Champion's Leap", "Leaps and crashes down."),
                                     summary="Tomoe Gozen: duel a champion twice your size."),
}

SPECIAL_CLS = {"Tunnel_Rat_Swarm": "swarm", "Lantern_Moth": "moth", "Sky_Ray": "ray", "Gravity_Wisp": "wisp",
               "Myth_Engine_Drone": "drone", "Glass_Crow": "bat", "Echo_Bat": "bat", "Spire_Gargoyle": "gargoyle",
               "Crane_Stalker": "wader", "Golden_Goose": "bird", "Momotaro_Pheasant": "bird", "The_Firebird": "bird",
               "Forgotten_Eagle": "bird", "Riddle_Owl": "bird", "White_Pigeon": "bird", "Sand_Leviathan_Hatchling": "serpent",
               "The_Ink_Leviathan": "serpent", "The_Frog": "frog"}


def role_from_folder(folder):
    if folder.startswith("NPCs"):
        return "npc"
    if "World_Bosses" in folder:
        return "world_boss"
    if folder.startswith("Monsters"):
        return "monster"
    return "mission_enemy"


def spec_for(rec):
    name = rec["name"]
    bones = list(rec["bones"].keys()) if isinstance(rec.get("bones"), dict) else rec.get("bones", [])
    sp = dict(T.get(name, {}))
    cls = sp.get("cls") or SPECIAL_CLS.get(name) or classify(bones, name)
    if cls == "special":
        cls = {"The_Tow_King": "towking"}.get(name, cls)
    sp["cls"] = cls
    sp.setdefault("role", role_from_folder(rec["folder"]))
    sp["name"] = name
    return sp


def view_yaw(cls):
    return {"biped": 35.0, "floating": 35.0, "quadruped": 62.0, "serpent": 55.0, "bird": 55.0, "bat": 30.0, "crab": 40.0,
            "horseman": 62.0, "swarm": 40.0, "whale": 60.0, "ray": 35.0, "loco": 70.0, "carriage": 70.0, "towking": 50.0,
            "harborclaw": 80.0, "trebuchet": 80.0, "scales": 10.0, "wader": 60.0, "gargoyle": 40.0, "hut": 40.0}.get(cls, 35.0)


GEN = {"biped": "gen_humanoid_build", "floating": "gen_humanoid_build"}


def generator(cls):
    mod = {"biped": "build_humanoid", "floating": "build_humanoid", "quadruped": "build_quadruped", "horseman": "build_misc",
           "swarm": "build_misc", "crab": "build_misc", "serpent": "build_serpent", "bird": "build_flyer", "bat": "build_flyer",
           "gargoyle": "build_flyer", "wader": "build_flyer", "moth": "build_flyer", "ray": "build_flyer", "whale": "build_flyer",
           "wisp": "build_misc", "drone": "build_misc", "towking": "build_misc", "heart": "build_misc", "choir": "build_misc",
           "loco": "build_misc", "carriage": "build_misc", "hut": "build_misc", "frog": "build_misc", "rings": "build_misc",
           "harborclaw": "build_misc", "trebuchet": "build_misc", "scales": "build_misc", "orrery": "build_misc"}[cls]
    m = importlib.import_module(mod)
    return m.build
