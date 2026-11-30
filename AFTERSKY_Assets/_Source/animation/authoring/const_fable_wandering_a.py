"""Fable constellations, Wandering Fables I: King Arthur, Anansi, Scheherazade, Medusa, Jack and the Beanstalk,
Hansel and Gretel.  Run through const_fable_build.py."""
from const_fable_lib import *

STANCE = dict(mask="upper", priority="Action2", loop=True, kind="Stance")


# ================================================================================================ KING ARTHUR
def king_arthur():
    c = Constellation(
        "King Arthur", "The Once and Future King", "Sword king, rallier",
        "Noble and open: chest proud, chin level, the sword held upright before him like a vow. Big ceremonial "
        "arcs (raise to the sky, sweep the circle) with a knight's clean stops. Light gathers on the blade before "
        "anything big happens.",
        [("Passive", "Sword in the Stone: the planted sword can only be pulled by you; within 10 studs of it you take "
                     "10% less damage. (Covered by Plant_The_Blade and its rip-out.)"),
         ("Ability 1", "Plant the Blade: drive the sword into the ground (10-stud slow zone); fight barehanded until "
                       "you rip it out in a rising slash."),
         ("Ability 2", "Excalibur: a blinding beam of light along a line."),
         ("Ability 3", "The Scabbard: for 4 s, damage over time can't hurt you and you heal 3% per second."),
         ("Ability 4", "Round Table: link up to 4 allies in a circle; their buffs are shared.")],
        "Fight him away from his planted sword. Excalibur gathers light for 0.5 s before firing.",
        weapon="sword", weapon_note="`sword` (Excalibur). Plant/rip use a reversed grip (wrist turned 180 degrees about the forearm).",
        model_notes="At VFX_SwordPlanted the sword model detaches from the hand and stays in the ground (the preview "
                    "still draws it in the hand). While it's planted he uses the core barehanded set.",
        counter_notes="Excalibur's Release is exactly 0.5 s after the start (the GDD's 0.5 s gather), with the blade "
                      "raised and blazing the whole time. Plant_The_Blade_Rip needs him at the sword: a 0.3 s crouch "
                      "to grab the hilt first.")
    AB = P(T(3, 0, 0), H(2, 0, 0), rA(35, 8, 55), hiphand("L"), stand(y=-0.05, w=0.15))
    AU = upper(AB)

    a = c.new("Style", "Style_Stance", 3.2, **STANCE,
              desc="Regal overlay: sword held upright before the chest like a vigil, free fist on the hip, slow proud breathing.",
              vfx="A faint silver-blue glint travels up the blade each loop.", sfx="Soft armour creak.")
    seq(a, (0, AU), (1.6, P(T(5, 0, 0), H(3, 0, 0), rA(37, 8, 53), hiphand("L"))))

    a = c.new("Style", "Style_Flourish", 1.9, phases=(0.5, 1.3),
              desc="Knight's salute: hilt to the lips with the blade vertical, then sweeps it down and out to the side "
                   "with a bow of the head.", vfx="Blade flashes on the sweep.", sfx="Ringing steel.")
    seq(a, (0, AB), (0.5, P(T(5, 0, 0), H(0, 0, 0), rD(-0.4, -0.3, 0.6, 115, 40, (-10, 0, 0)), hiphand("L"), stand(y=-0.05, w=0.15)), "In"),
        (0.9, P(T(-8, 0, 0), H(-20, 0, 0), rD(0.8, -0.7, 0.3, 5, 0, (-60, 0, 0)), hiphand("L"), stand(y=-0.15, w=0.15, lf=-0.3)), "Out"),
        (1.3, P(T(-12, 0, 0), H(-25, 0, 0), rD(0.8, -0.75, 0.3, 5, 0, (-60, 0, 0)), hiphand("L"), stand(y=-0.18, w=0.15, lf=-0.3))),
        (1.9, AB))
    a.m(0.9, "SFX_Ring")

    a = c.new("Ability 1", "Plant_The_Blade", 1.3, phases=(0.4, 0.55),
              desc="Raises the sword high in a reversed two-hand grip, then drives it point-first into the ground "
                   "with a deep bend, lets go and stands up barehanded.",
              tell="The planted sword glows and marks the 10-stud slow zone: fight him away from it.",
              vfx="Blade sinks into a ring of stone runes that spread into the 10-stud zone (silver-blue).", sfx="Steel into stone.")
    seq(a, (0, AB), (0.4, P(T(10, 0, 0), H(15, 0, 0), rA(150, 10, 20, hand=(0, 180, 0)), lA(145, 10, 25), stand(y=0.05, w=0.2)), "In"),
        (0.55, P(T(-35, 0, 0), H(-15, 0, 0), rA(60, 5, 10, hand=(0, 180, 0)), lA(55, 5, 15), legs(y=-0.7, w=0.25, rf=0.4, lf=-0.4)), "Out"),
        (0.85, P(T(-30, 0, 0), H(-10, 0, 0), rA(50, 10, 10, hand=(0, 180, 0)), lA(30, 15, 20), legs(y=-0.65, w=0.25, rf=0.4, lf=-0.4))),
        (1.3, P(T(2, 0, 0), H(2, 0, 0), bA(10, 15, 40, hand=(0, 0, 0)), stand(y=-0.1, w=0.2))))
    a.m(0.55, "Release", "VFX_SwordPlanted", "SFX_StoneStrike")

    a = c.new("Ability 1", "Plant_The_Blade_Rip", 1.0, phases=(0.3, 0.5),
              desc="At the sword: crouches and grabs the hilt (reversed grip), then rips it out in a rising slash "
                   "that turns the grip over as it climbs.",
              tell="He must be standing on his sword; the 0.3 s crouch-and-grip telegraphs the rising slash.",
              vfx="Stone chips and a vertical silver crescent.", sfx="Grinding pull; ring.")
    seq(a, (0, P(AB, rA(30, 10, 20, hand=(0, 180, 0)))),
        (0.3, P(T(-30, 0, 0), H(0, 0, 0), rA(40, 5, 10, hand=(0, 180, 0)), lA(40, 5, 15), legs(y=-0.8, w=0.25, rf=0.4, lf=-0.4)), "In"),
        (0.42, P(T(5, 15, 0), H(10, -10, 0), rA(150, 15, 20, hand=(0, 90, 0)), lA(20, 30, 30), legs(y=-0.2, w=0.2, rf=0.4, lf=-0.4)), "Out"),
        (0.55, P(T(10, 20, 0), H(10, -10, 0), rA(175, 15, 10, hand=(0, 0, 0)), lA(10, 35, 30), legs(y=0.0, w=0.2, rf=0.3, lf=-0.3))),
        (1.0, AB))
    a.m(0.35, "HitStart", "Release").m(0.5, "HitEnd")

    a = c.new("Ability 2", "Excalibur", 1.3, phases=(0.5, 0.75),
              desc="Raises Excalibur straight to the sky with both hands and holds it while light gathers (exactly "
                   "0.5 s), then brings it down to point along the line as the beam fires; braced follow-through.",
              tell="Blade raised and blazing for 0.5 s before the beam. Step off the line.",
              vfx="Light pours into the raised blade, then a blinding silver-white beam with a storybook-gold core "
                  "along the line.", sfx="Choir swell; beam roar.", cam="Owner: shake at Release. Targets: white flash.")
    seq(a, (0, AB), (0.15, P(T(8, 0, 0), H(20, 0, 0), rA(165, 5, 0, hand=(-70, 0, 0)), lA(160, 5, 10), stand(y=0.1, w=0.2)), "Out"),
        (0.45, P(T(10, 0, 0), H(22, 0, 0), rA(168, 5, 0, hand=(-70, 0, 0)), lA(163, 5, 10), stand(y=0.15, w=0.2)), "In"),
        (0.52, P(T(-12, 0, 0), H(0, 0, 0), rA(95, 5, 0, hand=(-90, 0, 0)), lA(90, 0, 10), legs(y=-0.4, w=0.25, rf=0.5, lf=-0.4)), "Out"),
        (0.75, P(T(-15, 0, 0), H(0, 0, 0), rA(92, 5, 0, hand=(-90, 0, 0)), lA(88, 0, 10), legs(y=-0.45, w=0.25, rf=0.5, lf=-0.4))),
        (1.3, AB))
    a.m(0.0, "VFX_GatherLight").m(0.5, "Release", "HitStart", "VFX_Beam", "SFX_Beam").m(0.75, "HitEnd")

    a = c.new("Ability 3", "The_Scabbard", 1.0, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: the free hand draws the scabbard up from the hip and presses it flat to his heart.",
              vfx="The scabbard glows; silver-blue healing motes rise for 4 s and DoT icons over him fade out.",
              sfx="Soft bell; heartbeat.")
    seq(a, (0, AU), (0.35, P(T(4, 0, 0), H(-5, 0, 0), rA(35, 8, 55), lD(0.4, -0.7, 0.3, 50)), "In"),
        (0.45, P(T(6, 0, 0), H(-10, 0, 0), rA(35, 8, 55), chest("L")), "Out"), (0.75, P(T(6, 0, 0), H(-6, 0, 0), rA(35, 8, 55), chest("L"))),
        (1.0, AU))
    a.m(0.45, "Release", "VFX_ScabbardGlow")

    a = c.new("Ability 4", "Round_Table", 1.5, phases=(0.6, 0.75),
              desc="Raises the sword high, then sweeps it level in a wide circle around him (torso turning through "
                   "the arc) to draw the table; finishes with the blade upright.",
              vfx="A silver-blue ring of light draws itself on the ground; tethers of light run to linked allies.",
              sfx="Horn call; ringing sweep.")
    sweep = lambda ty, tw: P(T(-5, ty, 0), H(0, -ty * 0.5, 0), rA(0, 88, 0, tw=tw), hiphand("L"), stand(y=-0.15, w=0.2))
    seq(a, (0, AB), (0.4, P(T(8, 0, 0), H(15, 0, 0), rA(170, 10, 10, hand=(-60, 0, 0)), hiphand("L"), stand(y=0.05, w=0.2)), "In"),
        (0.55, sweep(-40, -40)), (0.75, sweep(0, 40)), (0.95, sweep(40, 110)), (1.5, AB))
    a.m(0.75, "Release", "VFX_RoundTable")
    return c


# ================================================================================================ ANANSI
def anansi():
    c = Constellation(
        "Anansi", "The Spider Who Owns All Stories", "Trickster, webs, theft",
        "A grinning trickster with spider manners: low wide stance, elbows out and bent like extra legs, fingers "
        "drumming, head cocked curiously. Quick, darting gestures with a showman's rub of the hands. Webs are "
        "silver-blue silk; stolen stories are glowing threads.",
        [("Passive", "Every Story Is Mine: when an enemy hits you with a constellation power, you remember it. "
                     "(No action: a thread is reeled into his chest as VFX.)"),
         ("Ability 1", "Web Line: swing on a web line, or shoot it at a target's feet to pin them."),
         ("Ability 2", "Web Field: a web that traps people and catches projectiles mid-air."),
         ("Ability 3", "Story Thief: cast the last constellation power that hit you, at Fable strength."),
         ("Ability 4", "Gum Doll: plant a sticky decoy; anyone who hits it is stuck to it for 1.5 s.")],
        "Don't open with your best power; feed him something weak first. The Gum Doll looks like him but its feet never move.",
        weapon_note="`none` (webs shoot from the wrists).",
        model_notes="Web Line's swing uses the core Grapple swing animation with web VFX (no separate anim). The Gum "
                    "Doll is a prop copy of his rig frozen in Style_Stance from the waist up, feet locked.",
        counter_notes="Story_Thief plays its own pull-a-thread cast (0.45 s) before the stolen power's effect, so "
                      "the copy is always later than the original. The Gum Doll's feet never move.")
    NB = P(T(-15, 0, 0), H(10, 0, 8), bD(1, -0.1, 0.4, 90, 0, (20, 0, 0)), stand(y=-0.45, w=0.4))
    NU = upper(NB)

    a = c.new("Style", "Style_Stance", 2.4, **STANCE,
              desc="Spider overlay: elbows out and bent like extra legs, fingers drumming (wrists alternate), head "
                   "cocking side to side with a grin.", vfx="A silver thread glints between his fingers.", sfx="Soft chuckles.")
    dr = lambda hr, hl, hz: P(T(-15, 0, 0), H(10, 0, hz), rD(1, -0.1, 0.4, 90, 0, (hr, 0, 0)), lD(1, -0.1, 0.4, 90, 0, (hl, 0, 0)))
    seq(a, (0, dr(20, -10, 8)), (0.3, dr(-10, 20, 8)), (0.6, dr(20, -10, 8)), (0.9, dr(-10, 20, 8)),
        (1.2, dr(20, -10, -8)), (1.5, dr(-10, 20, -8)), (1.8, dr(20, -10, -8)), (2.1, dr(-10, 20, -8)))

    a = c.new("Style", "Style_Flourish", 1.9, phases=(0.6, 1.3),
              desc="Rubs his hands together greedily, throws them wide with fingers wiggling, and takes a sweeping "
                   "storyteller's bow.", vfx="Story-threads spark from his fingertips.", sfx="'Ah-ha!'")
    rub = lambda tw: P(T(-8, 0, 0), H(5, 0, 0), bD(-0.2, -0.3, 0.9, 85, tw), stand(y=-0.35, w=0.35))
    seq(a, (0, NB), (0.2, rub(35)), (0.32, rub(55)), (0.44, rub(35)), (0.6, rub(55), "In"),
        (0.8, P(T(5, 0, 0), H(15, 0, 0), bD(1, 0.4, 0.2, 20, 0, (30, 0, 0)), stand(y=-0.15, w=0.35)), "Out"),
        (1.3, P(T(-40, 0, 0), H(-10, 0, 0), rD(1, -0.3, 0.2, 10), chest("L"), legs(y=-0.5, w=0.35, lf=-0.6))), (1.9, NB))
    a.m(0.8, "VFX_Threads")

    a = c.new("Ability 1", "Web_Line", 0.75, mask="upper", phases=(0.18, 0.3),
              desc="Upper-body: thrusts the arm out and flicks the wrist back to shoot a web line (to a surface to "
                   "swing, or at a target's feet to pin).",
              tell="0.18 s flick; the line is a visible silver thread with travel time.",
              vfx="Silver-blue silk line; a web splat pins feet.", sfx="Thwip.")
    seq(a, (0, NU), (0.18, P(T(-10, 0, 0), H(5, 0, 0), rD(0.4, 0.1, 0.6, 90, 0, (30, 0, 0)), lD(1, -0.1, 0.4, 90, 0, (20, 0, 0))), "In"),
        (0.22, P(T(-14, 0, 0), H(3, 0, 0), rD(0.1, 0.0, 1, 5, 0, (-60, 0, 0)), lD(1, -0.1, 0.4, 90, 0, (20, 0, 0))), "Out"),
        (0.4, P(T(-14, 0, 0), H(3, 0, 0), rD(0.1, 0.0, 1, 10, 0, (-50, 0, 0)), lD(1, -0.1, 0.4, 90, 0, (20, 0, 0)))), (0.75, NU))
    a.m(0.22, "Release", "VFX_WebLine", "SFX_Thwip")

    a = c.new("Ability 2", "Web_Field", 1.15, phases=(0.45, 0.55),
              desc="Crosses both arms in front, then flings them wide and up as if spreading a huge web, rising "
                   "on the toes.", tell="The cross-then-spread; the web is visible and catches projectiles.",
              vfx="A wide silver-blue web sheet with dew-drop glints; caught projectiles hang in it.", sfx="Silk stretch.")
    seq(a, (0, NB), (0.45, P(T(-15, 0, 0), H(0, 0, 0), bD(-0.6, 0.1, 0.8, 60, 30), stand(y=-0.5, w=0.4)), "In"),
        (0.55, P(T(5, 0, 0), H(15, 0, 0), bD(1, 0.6, 0.3, 10, 0, (-30, 0, 0)), stand(y=-0.1, w=0.4)), "Out"),
        (0.8, P(T(3, 0, 0), H(12, 0, 0), bD(1, 0.55, 0.3, 15, 0, (-30, 0, 0)), stand(y=-0.15, w=0.4))), (1.15, NB))
    a.m(0.55, "Release", "VFX_WebField")

    a = c.new("Ability 3", "Story_Thief", 1.25, phases=(0.45, 0.6),
              desc="Reaches into his own chest and draws out a glowing thread hand over hand, then flings it at the "
                   "target; the stolen power's own effect spawns at Release.",
              tell="Pull-the-thread for 0.45 s: you can see which colour of power he stole (the thread takes the "
                   "stolen power's grade light).",
              vfx="A glowing thread in the stolen power's grade colour, rimmed silver-blue; it unravels into that "
                  "power's VFX.", sfx="Page tear; whispering voices.")
    seq(a, (0, NB), (0.2, P(T(-10, 0, 0), H(-10, 0, 0), chest("R"), lD(1, -0.1, 0.4, 90), stand(y=-0.4, w=0.35))),
        (0.32, P(T(-6, 0, 0), H(-5, 0, 0), rD(0.5, 0.0, 0.7, 40), chest("L"), stand(y=-0.4, w=0.35))),
        (0.45, P(T(5, 15, 0), H(5, -10, 0), rD(0.8, 0.3, -0.3, 30), lD(0.5, 0.0, 0.7, 40), stand(y=-0.35, w=0.35)), "In"),
        (0.6, P(T(-15, -15, 0), H(5, 10, 0), rD(0.1, 0.1, 1, 10), lA(20, 30, 40), legs(y=-0.5, w=0.35, rf=0.4)), "Out"),
        (1.25, NB))
    a.m(0.6, "Release", "VFX_StolenStory")

    a = c.new("Ability 4", "Gum_Doll", 1.0, phases=(0.45, 0.55),
              desc="Squats, sets the doll down with both hands, pats its head and hops back.",
              tell="The doll looks like him but its feet never move.",
              vfx="A gum-sap doll in his likeness with a silver sheen; stuck attackers get web-strand tethers.",
              sfx="Squelch; giggle.")
    seq(a, (0, NB), (0.45, P(T(-35, 0, 0), H(-15, 0, 0), bD(0.2, -0.8, 0.6, 30, 0, (-40, 0, 0)), legs(y=-1.1, w=0.4)), "In"),
        (0.55, P(T(-30, 0, 0), H(-10, 0, 0), rD(0.2, -0.6, 0.7, 60, 0, (-40, 0, 0)), lA(10, 30, 50), legs(y=-1.0, w=0.4)), "Out"),
        (0.8, P(T(-10, 0, 0), H(10, 0, 8), bA(10, 40, 60), air(y=0.4, r=(40, 10, -60, -20), l=(30, 10, -50, -20)))), (1.0, NB))
    a.m(0.55, "Release", "VFX_GumDoll", "SFX_Squelch")
    return c


# ================================================================================================ SCHEHERAZADE
def scheherazade():
    c = Constellation(
        "Scheherazade", "The Teller of a Thousand and One Nights", "Storyteller with a changing arsenal",
        "A queen telling a story: upright, poised, hands always shaping the tale in the air, palms up and open. "
        "Every power is a named gesture held for about half a second, then released with a dancer's flick. The "
        "seven tales of A Thousand and One each have their own distinct gesture so players can learn them (the GDD "
        "counterplay). Paper lanterns and ink calligraphy in silver-blue.",
        [("Passive", "Cliffhanger: if stunned or interrupted mid-cast, the power isn't lost; it fires automatically on recovery."),
         ("Ability 1", "Tale of the Roc: a giant bird swoops along a line, carries a target 10 studs up and drops them."),
         ("Ability 2", "Forty Thieves: forty shadow thieves dash through an area, each stealing a little stamina."),
         ("Ability 3", "Open Sesame: place two stone doors on any surfaces; walk into one, out of the other."),
         ("Ability 4", "A Thousand and One: draw a random tale from seven (whirlpool, djinn's fist, flying carpet, brass "
                       "wall, magic horse, sleeping spell, fisherman's jar); you see which before you cast.")],
        "Each tale has its own hand gesture before it's cast. Learn them.",
        weapon_note="`none` (both hands are needed for the gestures).",
        model_notes="The roc, djinn, carpet, horse and thieves are VFX/creature models (creatures team). "
                    "A_Thousand_And_One_<Tale> plays the gesture for whichever tale was drawn.",
        counter_notes="Gesture key: Roc = arms spread as wings then swoop; Thieves = finger to lips, low sweep; "
                      "Sesame = palms push then part. Tales: Whirlpool = stirring circle, palm down; Djinn's Fist = "
                      "rub the lamp then punch; Flying Carpet = palms smooth outward and lift; Brass Wall = forearms "
                      "slam together upright; Magic Horse = fists on reins pulled back; Sleeping Spell = palms to cheek, "
                      "then blow; Fisherman's Jar = cupped jar, then uncork upward. Each holds 0.45-0.5 s before Release.")
    SB = P(T(3, 0, 0), H(5, 0, -5), rD(0.4, -0.3, 0.8, 70, 0, (-20, 0, -20)), lD(0.5, -0.6, 0.4, 50), stand(y=-0.05, w=0.08))
    SU = upper(SB)

    a = c.new("Style", "Style_Stance", 3.0, **STANCE,
              desc="Storyteller overlay: one hand palm-up circling slowly in front as if shaping a tale, the other "
                   "lifting gently, head tilting as she narrates.", vfx="Ink calligraphy curls drift from her fingertips.",
              sfx="Murmured story, far away.")
    seq(a, (0, SU), (0.75, P(T(3, 6, 0), H(5, -6, 5), rD(0.6, -0.1, 0.8, 75, 0, (-20, 0, -20)), lD(0.5, -0.5, 0.5, 55))),
        (1.5, P(T(4, 0, 0), H(7, 0, 5), rD(0.3, 0.1, 0.9, 80, 0, (-20, 0, -20)), lD(0.4, -0.4, 0.6, 60))),
        (2.25, P(T(3, -6, 0), H(5, 6, -5), rD(0.2, -0.2, 0.9, 75, 0, (-20, 0, -20)), lD(0.5, -0.55, 0.45, 55))))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.5, 1.4),
              desc="'And then...': a finger to her lips (hush), a theatrical reveal with both arms opening wide, and "
                   "a deep curtsy.", vfx="A paper curtain parts behind her.", sfx="Hushed 'and then...'; soft drum.")
    seq(a, (0, SB), (0.5, P(T(5, 0, 0), H(0, 0, -6), mouth("R"), lD(0.5, -0.6, 0.4, 50), stand(y=0.0, w=0.08))),
        (0.85, P(T(10, 0, 0), H(15, 0, 0), bD(1, 0.5, 0.3, 15, 0, (-30, 0, 0)), stand(y=0.15, w=0.08)), "Out"),
        (1.4, P(T(-25, 0, 0), H(-15, 0, 0), bD(1, -0.4, 0.3, 20), legs(y=-0.55, w=0.1, lf=-0.6))), (2.0, SB))
    a.m(0.85, "VFX_Curtain")

    a = c.new("Passive", "Passive_Cliffhanger", 0.6, mask="upper", phases=(0.2, 0.25),
              desc="Upper-body, played on recovering from a stun mid-cast: a sharp finger-snap with a knowing look; "
                   "the stored power fires on the snap.",
              tell="The snap means a stored power is coming out right now; expect the interrupted cast.",
              vfx="A bookmark ribbon pops out of her sleeve and the paused tale resumes.", sfx="Snap; a page flips.")
    seq(a, (0, SU), (0.2, P(T(2, 0, 0), H(5, 0, 6), rD(0.4, 0.4, 0.7, 90, 0, (-20, 0, 0)), lD(0.5, -0.6, 0.4, 50)), "In"),
        (0.25, P(T(-4, 0, 0), H(0, 0, 0), rD(0.4, 0.2, 0.8, 70, 0, (20, 0, 0)), lD(0.5, -0.6, 0.4, 50)), "Out"), (0.6, SU))
    a.m(0.25, "Release", "SFX_Snap")

    def tale(src, suffix, desc, tell, vfx, sfx, hold, rel, follow, rel_t=0.5, length=1.05, mask="full"):
        a = c.new(src, suffix, length, mask=mask, phases=(rel_t - 0.05, rel_t + 0.1), desc=desc, tell=tell, vfx=vfx, sfx=sfx)
        base = SU if mask == "upper" else SB
        seq(a, (0, base), (0.4 * rel_t / 0.5, hold, "InOut"), (rel_t - 0.05, add(hold, P(T(1, 0, 0))), "In"),
            (rel_t, rel, "Out"), (rel_t + 0.25, follow), (length, base))
        a.m(rel_t, "Release")
        return a

    st = lambda y=-0.05, **kw: stand(y=y, w=0.1, **kw)
    tale("Ability 1", "Tale_Of_The_Roc",
         "Arms spread wide and raised like great wings with a rise onto the toes, then both sweep forward and down "
         "along the line as the roc swoops.", "Wing-spread arms = the Roc. It flies the line she sweeps; sidestep it.",
         "A giant paper-and-ink roc with silver-blue wingtips swoops the line.", "Screech; wingbeat.",
         P(T(8, 0, 0), H(15, 0, 0), bD(1, 0.5, -0.2, 20), st(0.15)),
         P(T(-15, 0, 0), H(5, 0, 0), bD(0.3, -0.2, 1, 10), st(-0.3, rf=0.4)),
         P(T(-12, 0, 0), H(5, 0, 0), bD(0.35, -0.3, 0.9, 15), st(-0.25, rf=0.4)))
    tale("Ability 2", "Forty_Thieves",
         "Crouches with a finger to her lips (hush), then sweeps the other hand low and wide across the ground, "
         "sending the thieves.", "Finger-to-lips crouch = Forty Thieves. Keep stamina for a dodge.",
         "Forty shadow-puppet thieves dash through the area; each steal pops a tiny silver coin.", "Whispered "
         "'shhh'; patter of feet.",
         P(T(-15, 0, 0), H(-5, 0, 0), mouth("L"), rD(0.5, -0.5, 0.5, 30), st(-0.5)),
         P(T(-20, -20, 0), H(0, 15, 0), mouth("L"), rD(1, -0.6, 0.6, 10, 0, (-20, 0, 0)), st(-0.55)),
         P(T(-18, -25, 0), H(0, 15, 0), lA(10, 20, 40), rD(1, -0.55, 0.5, 15), st(-0.5)), rel_t=0.45)
    tale("Ability 3", "Open_Sesame",
         "Both palms push forward as if against a great door, then part outward as it swings open.",
         "Palms push then part = Open Sesame (doors only, no damage).",
         "Carved stone doors with silver-blue keyhole light open on the chosen surfaces.", "'Open, Sesame!'; stone grinding.",
         P(T(-5, 0, 0), H(0, 0, 0), bD(0.1, 0.1, 1, 60, 20, (-60, 0, 0)), st(-0.15, rf=0.3)),
         P(T(-10, 0, 0), H(5, 0, 0), bD(0.15, 0.1, 1, 10, 0, (-70, 0, 0)), st(-0.25, rf=0.3)),
         P(T(0, 0, 0), H(8, 0, 0), bD(1, 0.2, 0.4, 15, 0, (-40, 0, 0)), st(-0.1, rf=0.3)), rel_t=0.45)

    TALE_TELL = "Learn the gesture: you get about 0.5 s to read which tale is coming."
    whirl = lambda tw: P(T(-10, 0, 0), H(-10, 0, 0), rD(0.3, -0.3, 0.9, 30, tw, (-70, 0, 0)), lD(0.5, -0.6, 0.4, 50), st(-0.2))
    a = c.new("Ability 4", "A_Thousand_And_One_Whirlpool", 1.1, phases=(0.5, 0.65),
              desc="Tale 1, Whirlpool: palm down, the hand stirs a wide circle in front of her (twice), then pushes "
                   "down into the ground.", tell="Stirring circle, palm down = Whirlpool. " + TALE_TELL,
              vfx="Ink-water whirlpool opens with silver foam.", sfx="Rushing water.")
    seq(a, (0, SB), (0.15, P(whirl(-30), rD(0.6, -0.3, 0.7, 30, 0, (-70, 0, 0)))), (0.27, P(whirl(0), rD(0.2, -0.3, 1, 30, 0, (-70, 0, 0)))),
        (0.39, P(whirl(0), rD(-0.2, -0.3, 0.8, 50, 30, (-70, 0, 0)))), (0.5, P(whirl(0), rD(0.3, -0.25, 0.9, 30, 0, (-70, 0, 0)))),
        (0.58, P(T(-20, 0, 0), H(-15, 0, 0), rD(0.2, -0.9, 0.5, 10, 0, (-70, 0, 0)), lD(0.5, -0.6, 0.4, 50), st(-0.45)), "Out"), (1.1, SB))
    a.m(0.55, "Release", "VFX_Whirlpool")

    a = c.new("Ability 4", "A_Thousand_And_One_Djinns_Fist", 1.1, phases=(0.5, 0.65),
              desc="Tale 2, Djinn's Fist: rubs an invisible lamp held flat on one palm (three quick rubs), then "
                   "punches straight forward.", tell="Rubbing the lamp = Djinn's Fist (a straight-line punch). " + TALE_TELL,
              vfx="A smoky silver-blue djinn arm erupts along the punch.", sfx="Rub-rub-rub; thunderclap.")
    rub = lambda el: P(T(-6, 0, 0), H(-15, 0, 0), lD(-0.1, -0.3, 1, 80, 30, (0, 0, -30)), rD(-0.3, -0.25, 0.9, el, 45), st(-0.1))
    seq(a, (0, SB), (0.2, rub(80)), (0.3, rub(100)), (0.4, rub(80)), (0.5, rub(100), "In"),
        (0.58, P(T(-14, -20, 0), H(0, 15, 0), point("R", 0.0, 0.0, (0, 0, 0)), lD(0.2, -0.5, 0.2, 90, 40), st(-0.3, rf=0.4)), "Out"),
        (1.1, SB))
    a.m(0.55, "Release", "VFX_DjinnFist")

    tale("Ability 4", "A_Thousand_And_One_Flying_Carpet",
         "Tale 3, Flying Carpet: both palms smooth outward horizontally at waist height as if unrolling a carpet, "
         "then lift together as she rises on the toes.", "Palms smoothing outward, then lifting = Flying Carpet "
         "(mobility, no damage). " + TALE_TELL, "A patterned carpet unrolls from a scroll and lifts her.", "Cloth flutter; wind.",
         P(T(-12, 0, 0), H(-10, 0, 0), bD(0.9, -0.4, 0.6, 20, 0, (-80, 0, 0)), st(-0.25)),
         P(T(6, 0, 0), H(15, 0, 0), bD(0.6, 0.3, 0.6, 15, 0, (-30, 0, 0)), st(0.2)),
         P(T(4, 0, 0), H(10, 0, 0), bD(0.6, 0.2, 0.6, 20, 0, (-30, 0, 0)), st(0.1)))
    tale("Ability 4", "A_Thousand_And_One_Brass_Wall",
         "Tale 4, Brass Wall: slams both forearms together upright in front of her face, then shoves both palms "
         "forward with a stamp.", "Forearms slammed together upright = Brass Wall (a barrier ahead). " + TALE_TELL,
         "A riveted brass wall stamped with silver-blue script rises ahead.", "Gong.",
         P(T(-5, 0, 0), H(-5, 0, 0), bD(-0.35, 0.0, 1, 110, 30), st(-0.2)),
         P(T(-12, 0, 0), H(0, 0, 0), bD(0.15, 0.15, 1, 10, 0, (-70, 0, 0)), st(-0.4, rf=0.4)),
         P(T(-10, 0, 0), H(0, 0, 0), bD(0.15, 0.1, 1, 15, 0, (-70, 0, 0)), st(-0.35, rf=0.4)))
    tale("Ability 4", "A_Thousand_And_One_Magic_Horse",
         "Tale 5, Magic Horse: both fists held forward as on reins, then pulled sharply back to the chest as she "
         "leans back (turning the ebony horse's peg).", "Fists on reins pulled back = Magic Horse (a charging "
         "summon). " + TALE_TELL, "An ebony clockwork horse gallops out of a silver-blue page.", "Whinny; clockwork ticking.",
         P(T(-8, 0, 0), H(0, 0, 0), bD(0.15, -0.1, 1, 30, 0, (0, 0, 0)), st(-0.2, rf=0.3)),
         P(T(12, 0, 0), H(10, 0, 0), bD(0.25, -0.4, 0.5, 110, 30), st(-0.25, rf=0.3)),
         P(T(10, 0, 0), H(8, 0, 0), bD(0.25, -0.45, 0.5, 105, 30), st(-0.2, rf=0.3)))
    a = tale("Ability 4", "A_Thousand_And_One_Sleeping_Spell",
             "Tale 6, Sleeping Spell: presses both palms together beside her tilted cheek (the sleep gesture), then "
             "opens them in front of her lips and blows across them.", "Palms to the cheek = Sleeping Spell. Look "
             "away from the drifting dust or get out of it. " + TALE_TELL,
             "Silver-blue sleeping dust and tiny paper moons drift outward.", "Lullaby hum; soft blow.",
             P(T(0, 0, -6), H(0, 0, -25), mouth("R"), mouth("L"), st(-0.05)),
             P(T(-8, 0, 0), H(-5, 0, 0), bD(-0.2, -0.1, 1, 60, 30, (-30, 0, 0)), st(-0.15)),
             P(T(-6, 0, 0), H(0, 0, 0), bD(0.0, -0.1, 1, 40, 0, (-30, 0, 0)), st(-0.1)))
    tale("Ability 4", "A_Thousand_And_One_Fishermans_Jar",
         "Tale 7, Fisherman's Jar: hands cup a round jar shape at the waist, then one hand twists and yanks the "
         "stopper straight up while she leans back.", "Cupped jar, then uncorking upward = Fisherman's Jar (a "
         "trapping smoke genie). " + TALE_TELL, "A brass jar; silver smoke pours up into a vast genie silhouette.",
         "Pop of a cork; a vast sigh.",
         P(T(-12, 0, 0), H(-15, 0, 0), bD(0.3, -0.6, 0.7, 70, 40), st(-0.2)),
         P(T(8, 0, 0), H(20, 0, 0), rD(0.3, 1, 0.3, 30), lD(0.3, -0.6, 0.7, 70, 40), st(-0.05)),
         P(T(6, 0, 0), H(18, 0, 0), rD(0.4, 0.9, 0.3, 35), lD(0.3, -0.55, 0.7, 70, 40), st(-0.05)))
    return c


# ================================================================================================ MEDUSA
def medusa():
    c = Constellation(
        "Medusa", "The Gorgon", "Gaze and petrification",
        "Serpentine: the torso sways in slow S-curves while the head stays perfectly level and locked on target "
        "(the gaze never wavers). Hands curl like snake heads. Strikes are sudden head-and-chest darts; stone "
        "moments use Constant easing for a dead-still, statue hold.",
        [("Passive", "Stone Gaze: enemies who face her for 2 s within 20 studs start turning to stone (30% slow); "
                     "at 4 s they're stone for 1 s. Looking away resets it. (No action: the stance's locked gaze sells it.)"),
         ("Ability 1", "Serpent Lash: the snakes in her hair strike in a cone, poisoning."),
         ("Ability 2", "Stone Skin: become stone for 2 s (immune, rooted); cracking free knocks nearby enemies away."),
         ("Ability 3", "Petrifying Glare: a beam that turns the target to stone for 1.5 s unless they look away within 0.3 s."),
         ("Ability 4", "Statue Garden: turn a defeated monster into a statue that keeps gazing; anyone facing it is slowed.")],
        "Fight her looking sideways, or carry a mirror: the Mirror Shield reflects her glare.",
        weapon_note="`none` (snake-hair is a VFX/creature accessory).",
        model_notes="Hair snakes are an animated accessory (creatures team) that strike on Serpent_Lash's HitStart.",
        counter_notes="Petrifying_Glare covers her eyes with a hand for 0.45 s; the hand dropping IS the beam. The "
                      "0.3 s look-away grace starts when the beam lands (code). Stone_Skin is a dead-still hold "
                      "(Constant easing) until the crack at 2.25 s: back off before then.")
    DB = P(T(-5, 0, 0), H(5, 0, 0), rA(30, 15, 80, tw=20, hand=(40, 0, 0)), lA(10, 20, 30, hand=(30, 0, 0)), stand(y=-0.1, w=0.1))
    DU = upper(DB)

    a = c.new("Style", "Style_Stance", 3.2, **STANCE,
              desc="Serpent overlay: the torso sways side to side in a slow S while the head counter-rotates to stay "
                   "dead level, one hand raised like a hooded snake.", vfx="Eyes glint silver-green-blue.",
              sfx="Faint hissing.")
    sway = lambda tz, ty: P(T(-5, ty, tz), H(5, -ty, -tz), rA(30, 15, 80, tw=20, hand=(40, 0, tz)), lA(10, 20, 30, hand=(30, 0, 0)))
    seq(a, (0, sway(6, 5)), (0.8, sway(0, 0)), (1.6, sway(-6, -5)), (2.4, sway(0, 0)))

    a = c.new("Style", "Style_Flourish", 1.9, phases=(0.5, 1.4),
              desc="Both hands rise behind her head as the hair snakes rear, a slow head tilt, then a sudden still "
                   "stare straight ahead.", vfx="Snakes fan out; eyes flare on the stare.", sfx="Rising hiss, silence.")
    seq(a, (0, DB), (0.5, P(T(5, 0, 0), H(10, 0, 15), bD(0.6, 0.8, -0.2, 120, 0, (40, 0, 0)), stand(y=0.05, w=0.1))),
        (1.0, P(T(3, 0, 0), H(5, 0, -12), bD(0.65, 0.8, -0.2, 115, 0, (40, 0, 0)), stand(y=0.05, w=0.1))),
        (1.1, P(T(-10, 0, 0), H(0, 0, 0), bD(0.4, -0.3, 0.6, 70, 0, (40, 0, 0)), stand(y=-0.15, w=0.1)), "Constant"),
        (1.4, P(T(-10, 0, 0), H(0, 0, 0), bD(0.4, -0.3, 0.6, 70, 0, (40, 0, 0)), stand(y=-0.15, w=0.1))), (1.9, DB))
    a.m(1.1, "VFX_EyeFlare")

    a = c.new("Ability 1", "Serpent_Lash", 0.85, mask="upper", phases=(0.25, 0.42),
              desc="Upper-body: draws the head and chest back with both hands raised like snake heads, then darts "
                   "forward as the hair snakes strike the cone.", tell="0.25 s rear-back with snake hands; cone in front.",
              vfx="Silver-blue snake strikes with ink-green venom splashes (no blood).", sfx="Hiss-snap.")
    seq(a, (0, DU), (0.25, P(T(12, 0, 0), H(10, 0, 0), bD(0.4, 0.4, 0.6, 100, 10, (50, 0, 0))), "In"),
        (0.3, P(T(-25, 0, 0), H(15, 0, 0), bD(0.3, 0.1, 1, 30, 0, (60, 0, 0))), "Out"),
        (0.42, P(T(-28, 0, 0), H(15, 0, 0), bD(0.3, 0.05, 1, 35, 0, (60, 0, 0)))), (0.85, DU))
    a.m(0.3, "HitStart", "VFX_SnakeStrike", "SFX_Hiss").m(0.42, "HitEnd")

    STONE = P(T(-15, 0, 0), H(-20, 0, 0), bD(-0.4, 0.5, 0.8, 110, 40), legs(y=-0.5, w=0.25))
    a = c.new("Ability 2", "Stone_Skin", 2.6, phases=(0.25, 2.25),
              desc="Curls into a guarded crouch with the arms crossed over her face, turns to stone and holds dead "
                   "still (Constant), then cracks free with the arms bursting outward.",
              tell="Immune and rooted for exactly 2 s; the stone cracks visibly 0.3 s before she bursts out. Step "
                   "back before 2.25 s.",
              vfx="Grey-stone shader with silver-blue veins; cracks spread from 1.95 s; burst of stone chips and dust.",
              sfx="Grinding stone; crack; burst.", cam="Nearby: shake at the burst.")
    seq(a, (0, DB, "Out"), (0.25, STONE, "Constant"), (2.25, STONE, "Out"),
        (2.32, P(T(10, 0, 0), H(10, 0, 0), bD(1, 0.3, 0.3, 10, 0, (-30, 0, 0)), stand(y=-0.1, w=0.3))), (2.6, DB))
    a.m(0.25, "IFrameStart", "VFX_StoneSkin").m(1.95, "VFX_StoneCracks").m(2.25, "IFrameEnd").m(2.3, "HitStart", "VFX_StoneBurst").m(2.45, "HitEnd")

    a = c.new("Ability 3", "Petrifying_Glare", 1.2, phases=(0.45, 0.6),
              desc="Covers her eyes with one hand and leans in, then drops the hand to reveal blazing eyes, head "
                   "locked on, as the beam fires.",
              tell="Hand over the eyes for 0.45 s; when it drops, the beam is out. Look away within 0.3 s of the hit, "
                   "or hold up a Mirror Shield.",
              vfx="Eyes blaze; a thin silver-green-blue beam; targets grey out from the feet up.", sfx="Hiss rising to a ringing tone.")
    seq(a, (0, DB), (0.45, P(T(-8, 0, 0), H(-5, 0, 0), brow("R"), lA(10, 20, 30, hand=(30, 0, 0)), stand(y=-0.15, w=0.1)), "In"),
        (0.5, P(T(-15, 0, 0), H(8, 0, 0), rD(0.8, -0.3, 0.4, 30, 0, (40, 0, 0)), lD(0.8, -0.3, 0.4, 30, 0, (40, 0, 0)), stand(y=-0.25, w=0.12)), "Out"),
        (0.75, P(T(-16, 0, 0), H(8, 0, 0), rD(0.85, -0.3, 0.4, 30, 0, (40, 0, 0)), lD(0.85, -0.3, 0.4, 30, 0, (40, 0, 0)), stand(y=-0.25, w=0.12))),
        (1.2, DB))
    a.m(0.5, "Release", "HitStart", "VFX_GlareBeam").m(0.6, "HitEnd")

    a = c.new("Ability 4", "Statue_Garden", 1.2, phases=(0.55, 0.65),
              desc="Kneels beside the fallen monster and lays a palm on it, looking into its face; rises as it stiffens to stone.",
              tell="The statue keeps gazing: don't face it.", vfx="Stone creeps over the body from her palm; its eyes "
              "keep a faint silver-blue glow.", sfx="Stone creak.")
    kneel = P(legs(y=-1.0, rf=0.9, lf=-1.0, ll=0.1), T(-25, 0, 0), H(-10, 0, 0), rD(0.2, -0.8, 0.6, 10, 0, (-60, 0, 0)), lA(10, 20, 30))
    seq(a, (0, DB), (0.55, kneel, "Out"), (0.85, add(kneel, P(H(5, 0, 0)))), (1.2, DB))
    a.m(0.6, "Release", "VFX_Statue")
    return c


# ================================================================================================ JACK AND THE BEANSTALK
def jack():
    c = Constellation(
        "Jack and the Beanstalk", "The Boy Who Climbed", "Vertical play, giant-slayer",
        "A cocky farm boy: axe slung over the shoulder, thumb hooked in the belt, glancing up at the sky (where the "
        "giants are). Bouncy, springy, a little reckless. Everything points UP: tosses, beans, calls to the sky.",
        [("Passive", "Fee-Fi-Fo-Fum: sense large enemies through walls; +15% damage against anything bigger than you. (No action.)"),
         ("Ability 1", "Magic Bean: a beanstalk erupts 60 studs upward, launching whoever stands there and leaving a climbable tower."),
         ("Ability 2", "Golden Goose: for 6 s, a goose lays golden eggs; throw them as bombs or leave them as Star Dust."),
         ("Ability 3", "Giant's Stomp: a giant's foot comes down from the sky onto a target area."),
         ("Ability 4", "The Harp: a golden harp sings; enemies within 15 studs fall asleep for 1.5 s. Damage wakes them.")],
        "Green shoots appear before a beanstalk erupts; step off. Allies can wake you from the Harp with any hit.",
        weapon="axe", weapon_note="`axe` (the woodsman's axe). The Harp scene puts the axe away (`none`).",
        model_notes="The goose, the giant's foot and the harp are props/creature models.",
        counter_notes="Magic_Bean's Release starts the green-shoots VFX at the target; the stalk erupts 0.6 s later "
                      "(code), never instantly. Giant_Stomp points at the sky for 0.45 s and the foot's shadow grows "
                      "for 0.8 s before impact.")
    JB = P(T(0, 0, 0), H(8, 0, 0), rA(20, 15, 120), hiphand("L"), stand(y=-0.05, w=0.15))
    JU = upper(JB)

    a = c.new("Style", "Style_Stance", 2.8, **STANCE,
              desc="Cocky overlay: axe resting on the shoulder, thumb hooked in the belt, glancing up at the sky now and then.",
              vfx="A bean glints in his pocket.", sfx="Whistled tune.")
    seq(a, (0, JU), (1.0, P(T(2, 0, 0), H(25, 10, 0), rA(22, 15, 118), hiphand("L"))),
        (1.8, P(T(0, 0, 0), H(5, -8, 0), rA(20, 15, 120), hiphand("L"))))

    a = c.new("Style", "Style_Flourish", 1.7, phases=(0.4, 1.2),
              desc="Flips a magic bean up with the free hand, watches it rise and catches it, then a wink and a "
                   "head toss.", vfx="The bean leaves a little green-silver sparkle trail.", sfx="Flick; catch.")
    seq(a, (0, JB), (0.3, P(T(-3, 0, 0), H(0, 0, 0), rA(20, 15, 120), lD(0.3, -0.4, 0.8, 70), stand(y=-0.1, w=0.15)), "In"),
        (0.4, P(T(2, 0, 0), H(20, 0, 0), rA(20, 15, 120), lD(0.3, 0.3, 0.8, 30, 0, (-30, 0, 0)), stand(y=0.0, w=0.15)), "Out"),
        (0.8, P(T(4, 0, 0), H(35, 0, 0), rA(20, 15, 120), lD(0.3, 0.2, 0.9, 40), stand(y=0.05, w=0.15))),
        (1.0, P(T(-2, 0, 0), H(5, 0, 0), rA(20, 15, 120), lD(0.2, -0.3, 0.9, 80), stand(y=-0.1, w=0.15)), "Out"),
        (1.2, P(T(0, 0, 0), H(8, 15, 12), rA(20, 15, 120), lD(0.2, -0.3, 0.9, 80), stand(y=-0.05, w=0.15))), (1.7, JB))
    a.m(0.4, "SFX_Flick").m(1.0, "SFX_Catch")

    a = c.new("Ability 1", "Magic_Bean", 1.1, phases=(0.4, 0.5),
              desc="An overhand throw of the bean straight down at the target spot with the free hand, then a little hop back.",
              tell="Green shoots sprout at the spot 0.6 s before the stalk erupts: step off.",
              vfx="Green-and-silver shoots poke up through paper ground, then a 60-stud beanstalk unrolls skyward.",
              sfx="Pop; creaking, rushing growth.")
    seq(a, (0, JB), (0.4, P(T(8, 0, 0), H(0, 0, 0), rA(20, 15, 120), lD(0.3, 1, -0.2, 60), stand(y=0.0, w=0.15)), "In"),
        (0.48, P(T(-25, 0, 0), H(-15, 0, 0), rA(20, 15, 120), lD(0.2, -0.6, 0.8, 10), legs(y=-0.35, w=0.2, lf=0.4)), "Out"),
        (0.75, P(T(-5, 0, 0), H(0, 0, 0), rA(20, 15, 120), lA(20, 30, 40), air(y=0.4, r=(40, 10, -60, -20), l=(30, 10, -50, -20)))),
        (1.1, JB))
    a.m(0.48, "Release", "VFX_GreenShoots")

    a = c.new("Ability 2", "Golden_Goose", 1.0, phases=(0.4, 0.5),
              desc="Pulls the goose out from under his arm and holds it up high with a proud grin; it starts laying.",
              vfx="A golden goose with silver-blue wing edges; eggs drop with a shine.", sfx="Honk; clink of gold.")
    seq(a, (0, JB), (0.3, P(T(-5, 0, 0), H(-5, 0, 0), rA(20, 15, 120), lD(0.6, -0.7, -0.2, 90, 40), stand(y=-0.1, w=0.15)), "In"),
        (0.45, P(T(8, 0, 0), H(20, 0, 0), rA(20, 15, 120), lD(0.3, 1, 0.3, 40), stand(y=0.1, w=0.15)), "Out"),
        (0.75, P(T(6, 0, 0), H(18, 0, 0), rA(20, 15, 120), lD(0.3, 0.95, 0.3, 45), stand(y=0.08, w=0.15))), (1.0, JB))
    a.m(0.45, "Release", "VFX_Goose", "SFX_Honk")

    a = c.new("Ability 2", "Golden_Goose_Throw", 0.7, mask="upper", phases=(0.2, 0.32),
              desc="Upper-body: grabs an egg and lobs it overhand with the free hand (the goose waddles beside him).",
              tell="0.2 s overhand wind; the egg arcs and bursts where it lands.",
              vfx="Golden egg arc; bursts into gold-leaf and silver sparks.", sfx="Whoosh; crack-boom.")
    seq(a, (0, JU), (0.2, P(T(10, -15, 0), H(0, 10, 0), rA(20, 15, 120), lD(0.4, 0.8, -0.5, 80)), "In"),
        (0.28, P(T(-12, 15, 0), H(0, -5, 0), rA(20, 15, 120), lD(0.1, 0.4, 1, 10)), "Out"), (0.7, JU))
    a.m(0.28, "Release", "VFX_GoldenEgg")

    a = c.new("Ability 3", "Giants_Stomp", 1.2, phases=(0.45, 0.55),
              desc="Thrusts the axe up at the sky to call the giant, then chops it down to point at the target area.",
              tell="Axe pointed at the sky for 0.45 s; a giant shadow then grows on the area for 0.8 s before the foot lands.",
              vfx="Clouds part like torn paper; a giant's boot comes down with a silver-blue shockwave ring.",
              sfx="'FEE-FI-FO-FUM'; boom.")
    seq(a, (0, JB), (0.45, P(T(10, 0, 0), H(30, 0, 0), rA(170, 10, 0, hand=(-60, 0, 0)), hiphand("L"), stand(y=0.1, w=0.2)), "In"),
        (0.55, P(T(-15, 0, 0), H(0, 0, 0), rA(80, 10, 0, hand=(-80, 0, 0)), hiphand("L"), legs(y=-0.35, w=0.2, rf=0.4)), "Out"),
        (0.85, P(T(-12, 0, 0), H(0, 0, 0), rA(75, 10, 5, hand=(-80, 0, 0)), hiphand("L"), legs(y=-0.3, w=0.2, rf=0.4))), (1.2, JB))
    a.m(0.55, "Release", "VFX_GiantShadow")

    harp_base = P(T(0, 0, 0), H(-5, 0, 0), lD(0.2, -0.3, 0.9, 90, 30), rD(-0.2, -0.3, 0.8, 70, 30), stand(y=-0.05, w=0.15))
    strum = lambda tw, hx: P(T(0, 0, 0), H(hx, 0, 0), lD(0.2, -0.3, 0.9, 90, 30), rD(-0.2, -0.3, 0.8, 70, tw, (20, 0, 0)))
    a = c.new("Ability 4", "The_Harp", 1.6, weapon="none", mask="upper", phases=(0.55, 1.3),
              desc="Upper-body (axe slung on the back): cradles the golden harp in one arm and strums it with the "
                   "other, head swaying with the song.",
              tell="The strumming pose and the harp's glow; get out of 15 studs or have an ally hit you awake.",
              vfx="A golden harp with silver-blue strings; sleepy musical notes ring outward.", sfx="Harp glissando, lullaby.")
    seq(a, (0, JU), (0.4, upper(harp_base)), (0.55, strum(40, -5), "In"), (0.75, strum(0, 0)), (0.95, strum(40, 5)),
        (1.15, strum(0, 0)), (1.3, strum(40, -5)), (1.6, JU))
    a.m(0.55, "Release", "VFX_HarpSong")
    return c


# ================================================================================================ HANSEL AND GRETEL
def hansel_and_gretel():
    c = Constellation(
        "Hansel and Gretel", "The Two Who Found the Way Home", "Duo with an AI sibling",
        "Two children who trust only each other: watchful, close to the ground, a hand always reaching toward the "
        "sibling. Quick, small, scurrying motions; the big moves (Candy House, The Oven) are done as a pair, so "
        "their animations are authored to be mirrored onto the sibling.",
        [("Passive", "Never Alone: your sibling fights beside you; when one is hit hard, the other deals +20% damage "
                     "for 4 s. (No action: the sibling companion uses the player rig and plays mirrored copies.)"),
         ("Ability 1", "Breadcrumbs: drop a crumb; within 10 s, dash back along your trail to it. Enemies who step on crumbs eat them."),
         ("Ability 2", "Candy House: a sweet-smelling house lures monsters in, then slams its door, rooting whoever is inside."),
         ("Ability 3", "Swap: swap places with your sibling."),
         ("Ability 4", "The Oven: you and your sibling shove a target into a burning oven together. Needs your sibling nearby.")],
        "Separate them: kite or defeat the sibling and The Oven can't be cast.",
        weapon_note="`none`.",
        model_notes="The AI sibling is a child-scale player rig: it plays the mirrored version of each animation "
                    "(json2luau or the runtime should mirror Left/Right and negate Y/Z rotations). The candy house is a prop.",
        counter_notes="The_Oven needs both children: 0.45 s two-handed wind-up, then the shove (HitStart 0.5). "
                      "Breadcrumbs_Return is a dash with no i-frames.")
    GB = P(T(-8, 0, 0), H(5, 0, 0), rA(10, 10, 30), lA(25, 35, 15), stand(y=-0.15, w=0.12))
    GU = upper(GB)

    a = c.new("Style", "Style_Stance", 2.6, **STANCE,
              desc="Watchful overlay: one hand reaching out low to the side (holding the sibling's hand), the other "
                   "clutching a crumb pouch, glancing around.", sfx="Whispers between the two.")
    seq(a, (0, P(GU, H(5, 15, 0))), (1.3, P(GU, H(5, -15, 0), lA(28, 38, 15))))

    a = c.new("Style", "Style_Flourish", 1.5, phases=(0.4, 0.8),
              desc="A high-five with the sibling (arm up and out to the side), then a little shared hop.",
              vfx="Gingerbread crumbs sparkle silver-blue on the clap.", sfx="Clap; giggles.")
    seq(a, (0, GB), (0.4, P(T(0, 0, 8), H(10, 0, 0), lD(1, 0.7, 0.0, 20, 0, (-30, 0, 0)), rA(10, 15, 30), stand(y=0.05, w=0.12)), "In"),
        (0.5, P(T(0, 0, 10), H(10, 0, 0), lD(1, 0.75, 0.0, 15, 0, (-40, 0, 0)), rA(10, 15, 30), stand(y=0.0, w=0.12)), "Out"),
        (0.8, P(T(5, 0, 0), H(15, 0, 0), bA(10, 40, 60), air(y=0.5, r=(40, 10, -60, -20), l=(40, 10, -60, -20)))), (1.05, P(GB, legs(y=-0.4, w=0.12))),
        (1.5, GB))
    a.m(0.5, "SFX_Clap").m(1.05, "Footstep")

    a = c.new("Ability 1", "Breadcrumbs", 0.6, mask="upper", phases=(0.2, 0.25),
              desc="Upper-body: flicks a crumb down beside the hip without breaking stride.",
              vfx="A glowing silver-blue crumb; a faint trail of crumbs marks the path back.", sfx="Tiny crunch.")
    seq(a, (0, GU), (0.2, P(T(-10, 0, 0), H(-15, 0, 0), rD(0.4, -0.7, 0.2, 40, 0, (30, 0, 0)), lA(25, 35, 15)), "In"),
        (0.25, P(T(-12, 0, 0), H(-15, 0, 0), rD(0.45, -0.9, 0.1, 10, 0, (-30, 0, 0)), lA(25, 35, 15)), "Out"), (0.6, GU))
    a.m(0.25, "Release", "VFX_Crumb")

    a = c.new("Ability 1", "Breadcrumbs_Return", 0.7, phases=(0.05, 0.6),
              desc="The dash back along the trail: a low, scurrying lean with the arms swept back (physics moves him).",
              tell="A visible crumb trail shows where he'll end up; no i-frames.",
              vfx="Crumbs along the trail are eaten up by a silver streak.", sfx="Quick patter.")
    dash = P(T(-35, 0, 0), H(25, 0, 0), bA(-50, 20, 20), legs(y=-0.5, w=0.15, rf=0.4, lf=-0.5, rx=-10))
    seq(a, (0, GB, "Out"), (0.1, dash), (0.6, add(dash, P(T(3, 0, 0)))), (0.7, GB))
    a.m(0.05, "Release", "VFX_CrumbStreak")

    a = c.new("Ability 2", "Candy_House", 1.2, phases=(0.45, 0.55),
              desc="Presents the spot with both hands like a magician, then claps once as the house pops up.",
              tell="The house is obvious and smells (VFX scent lines): don't walk in.",
              vfx="A gingerbread house pops up like a pop-up book page, silver icing glinting; the door slams with "
                  "a candy-cane bar.", sfx="Sweet chime; door slam later (code).")
    seq(a, (0, GB), (0.45, P(T(-5, 0, 0), H(5, 0, 0), bD(0.6, 0.0, 0.8, 30, 0, (-50, 0, 0)), legs(y=-0.2, w=0.12, rf=0.3)), "In"),
        (0.55, P(T(0, 0, 0), H(10, 0, 0), bD(-0.25, 0.1, 1, 80, 30), legs(y=-0.1, w=0.12, rf=0.3)), "Out"),
        (0.85, P(T(0, 0, 0), H(10, 0, 0), bD(-0.25, 0.05, 1, 75, 30), legs(y=-0.1, w=0.12, rf=0.3))), (1.2, GB))
    a.m(0.55, "Release", "VFX_CandyHouse", "SFX_Clap")

    a = c.new("Ability 3", "Swap", 0.75, phases=(0.25, 0.35),
              desc="A quick hop-spin (root keyed every 120 degrees) with a wink; the swap happens mid-spin.",
              vfx="Both children blur into a ribbon of paper silhouettes and trade places.", sfx="Whoosh; giggle.")
    sp = lambda ry: P(T(0, 0, 0), H(10, 0, 0), bA(10, 40, 40), legs(y=0.3, ry=ry, rfree=(20, 5, -40, -20), lfree=(20, 5, -40, -20)))
    seq(a, (0, GB), (0.1, P(GB, legs(y=-0.4, w=0.12)), "In"), (0.2, sp(-120), "Linear"), (0.3, sp(-240), "Linear"),
        (0.4, P(sp(-360), legs(y=-0.3, ry=-360, w=0.12)), "Out"), (0.75, P(GB, legs(y=-0.15, ry=-360, w=0.12))))
    a.m(0.3, "Release", "VFX_Swap")

    a = c.new("Ability 4", "The_Oven", 1.45, phases=(0.45, 0.65),
              desc="Two-handed shove done together with the sibling (who plays this mirrored): leans back with both "
                   "hands at the chest, then drives forward into a deep pushing lunge.",
              tell="Both children wind up side by side for 0.45 s; it needs the sibling close, so separate them.",
              vfx="An iron oven door swings open in a paper frame; warm firelight and a silver-blue slam. The "
                  "target is pushed in and spat out singed with ash (no burns shown).", sfx="'Now!'; door clang; roar of fire.",
              cam="Target: short shake on the slam.")
    seq(a, (0, GB), (0.45, P(T(10, 0, 0), H(5, 0, 0), bD(0.1, -0.3, 0.8, 120, 30, (-40, 0, 0)), legs(y=-0.3, w=0.15, rf=-0.3, lf=0.4)), "In"),
        (0.55, P(T(-30, 0, 0), H(15, 0, 0), bD(0.15, 0.0, 1, 10, 0, (-70, 0, 0)), legs(y=-0.6, w=0.15, rf=-0.6, lf=0.9)), "Out"),
        (0.85, P(T(-32, 0, 0), H(15, 0, 0), bD(0.15, -0.05, 1, 15, 0, (-70, 0, 0)), legs(y=-0.62, w=0.15, rf=-0.6, lf=0.9))),
        (1.45, GB))
    a.m(0.5, "HitStart").m(0.65, "HitEnd", "VFX_OvenSlam")
    return c


def build():
    return [king_arthur(), anansi(), scheherazade(), medusa(), jack(), hansel_and_gretel()]
