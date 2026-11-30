"""Fable constellations, Wandering Fables II: Rumpelstiltskin, The Frog Prince, Cinderella, Momotaro, John Henry,
The Firebird.  Run through const_fable_build.py."""
from const_fable_lib import *

STANCE = dict(mask="upper", priority="Action2", loop=True, kind="Stance")


# ================================================================================================ RUMPELSTILTSKIN
def rumpelstiltskin():
    c = Constellation(
        "Rumpelstiltskin", "The Name Nobody Guessed", "Bargains and gold",
        "An impish little dealmaker: knees bent, shoulders hunched, hands rubbing greedily, jittery fast keys with "
        "sudden hops. Tantrums are huge and childish (the Furious Stamp is the signature). Gold thread glints, "
        "rimmed with silver-blue.",
        [("Passive", "A Deal Is a Deal: when an enemy hits you, you may accept their bargain: they gain +10% damage "
                     "for 5 s and you gain +25%."),
         ("Ability 1", "Spinning Wheel: place a spinning wheel that fires golden thread, binding whoever it hits."),
         ("Ability 2", "Guess My Name: curse a target for 8 s; their name scrambles and title buffs stop. Monsters lose elite powers."),
         ("Ability 3", "Furious Stamp: stamp so hard the ground splits in a line."),
         ("Ability 4", "Payment: mark a target for 6 s; any healing they receive goes to you instead.")],
        "His bargain helps you too; end the fight while you have the bonus. The Spinning Wheel breaks easily.",
        weapon_note="`none`.",
        model_notes="The spinning wheel is a breakable prop.",
        counter_notes="Passive_Bargain is a visible handshake offer, so both players know the bonus is live. "
                      "Furious_Stamp winds up for 0.5 s with the knee high and fists shaking, and after the stamp "
                      "his foot sticks in the ground (0.75-1.25 s): punish window.")
    RB = P(T(-15, 0, 0), H(12, 0, 0), bD(-0.2, -0.4, 0.8, 90, 45), stand(y=-0.4, w=0.2))
    RU = upper(RB)

    a = c.new("Style", "Style_Stance", 1.6, **STANCE,
              desc="Greedy overlay: hunched, rubbing his hands fast in front of the chest, head tilting slyly side to side.",
              vfx="Gold glints between the palms.", sfx="Dry-hands rubbing; snicker.")
    rub = lambda t, tw, hz: (t, P(T(-15, 0, 0), H(12, 0, hz), bD(-0.2, -0.4, 0.8, 90, tw)), "Linear")
    seq(a, rub(0, 45, 8), rub(0.2, 60, 8), rub(0.4, 45, 8), rub(0.6, 60, 8), rub(0.8, 45, -8), rub(1.0, 60, -8),
        rub(1.2, 45, -8), rub(1.4, 60, -8))

    a = c.new("Style", "Style_Flourish", 2.2, phases=(0.3, 1.9),
              desc="The fireside dance: hops on one leg with both arms up, kicking, spinning a half turn each hop "
                   "('...Rumpelstiltskin is my name!').", vfx="Ring of silver-blue firelight sparks.", sfx="Cackling chant.")
    hop = lambda ry, up, leg: P(T(5, 0, 0), H(20, 0, 0), bD(0.5, 1, 0.1, 40),
                                legs(y=up, ry=ry, rfree=(10, 5, -15, -20) if leg else (70, 10, -100, 0),
                                     lfree=(70, 10, -100, 0) if leg else (10, 5, -15, -20)))
    seq(a, (0, RB), (0.3, P(RU, legs(y=-0.6, w=0.2)), "In"), (0.55, hop(-60, 0.6, 1), "Out"), (0.8, hop(-120, 0.2, 1), "In"),
        (1.05, hop(-180, 0.6, 0), "Out"), (1.3, hop(-240, 0.2, 0), "In"), (1.55, hop(-300, 0.6, 1), "Out"),
        (1.9, P(RB, legs(y=-0.5, ry=-360, w=0.2)), "Out"), (2.2, P(RB, legs(y=-0.4, ry=-360, w=0.2))))
    a.m(0.55, "SFX_Chant")

    a = c.new("Passive", "Passive_Bargain", 0.8, mask="upper", phases=(0.3, 0.4),
              desc="Upper-body, on accepting a bargain after being hit: spits in his palm and thrusts the hand out "
                   "for a shake, with a sly grin.",
              tell="Both players get a gold coin icon: the attacker's +10% is live too. End the fight inside 5 s.",
              vfx="A gold-and-silver contract scroll snaps shut between them.", sfx="Spit; handshake slap; coin clink.")
    seq(a, (0, RU), (0.2, P(T(-10, 0, 0), H(0, 0, 0), mouth("R"), lD(-0.2, -0.4, 0.8, 90, 45)), "In"),
        (0.35, P(T(-20, 0, 0), H(10, 0, 10), rD(0.1, -0.1, 1, 15, 0, (0, 0, -60)), lD(-0.2, -0.4, 0.8, 90, 45)), "Out"),
        (0.55, P(T(-18, 0, 0), H(10, 0, 10), rD(0.1, -0.1, 1, 20, 0, (0, 0, -60)), lD(-0.2, -0.4, 0.8, 90, 45))), (0.8, RU))
    a.m(0.35, "Release", "VFX_Contract", "SFX_Handshake")

    a = c.new("Ability 1", "Spinning_Wheel", 1.3, phases=(0.5, 0.6),
              desc="Squats, sets the wheel down with both hands and gives it a hard spin with one hand in a big circle.",
              tell="The wheel is fragile: one hit breaks it. The thread fires where the wheel faces.",
              vfx="A rickety spinning wheel; spun straw turns to gold thread with silver glints.", sfx="Whirring wheel.")
    seq(a, (0, RB), (0.35, P(T(-30, 0, 0), H(-10, 0, 0), bD(0.3, -0.8, 0.6, 30, 0, (-40, 0, 0)), legs(y=-1.0, w=0.3)), "In"),
        (0.5, P(T(-25, 0, 0), H(-5, 0, 0), rD(0.4, 0.3, 0.8, 40), lA(10, 25, 50), legs(y=-0.9, w=0.3)), "Out"),
        (0.62, P(T(-25, 0, 0), H(-5, 0, 0), rD(0.4, -0.7, 0.6, 30), lA(10, 25, 50), legs(y=-0.9, w=0.3))),
        (0.9, P(T(-15, 0, 0), H(10, 0, 0), RU, legs(y=-0.5, w=0.2))), (1.3, RB))
    a.m(0.6, "Release", "VFX_SpinningWheel")

    a = c.new("Ability 2", "Guess_My_Name", 1.0, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: points at the target and wags a finger 'ah-ah-ah', then flicks the hand open to cast "
                   "the curse.", tell="Finger wag for 0.35 s, then the target's name tag scrambles.",
              vfx="The target's name tag shuffles into scrambled paper letters.", sfx="'Ah-ah-ah!'; paper shuffle.")
    wag = lambda tw: P(T(-12, 0, 0), H(10, 0, 0), rD(0.2, 0.3, 0.8, 70, tw), lD(-0.2, -0.4, 0.8, 90, 45))
    seq(a, (0, RU), (0.15, wag(-25)), (0.25, wag(25)), (0.35, wag(-25), "In"),
        (0.45, P(T(-18, 0, 0), H(8, 0, 0), point("R", 0.1, 0.1, (-30, 0, 0)), lD(-0.2, -0.4, 0.8, 90, 45)), "Out"), (1.0, RU))
    a.m(0.45, "Release", "VFX_NameScramble")

    a = c.new("Ability 3", "Furious_Stamp", 1.35, phases=(0.5, 0.75),
              desc="Tantrum: lifts the knee high with both fists raised and shaking, then STAMPS straight down so "
                   "hard the root drops and the ground splits ahead; the foot sticks and he yanks it free.",
              tell="0.5 s knee-up with shaking fists; the crack runs in a straight line from his front foot. After "
                   "the stamp his foot is stuck until 1.25 s.",
              vfx="A jagged crack runs along a line, tearing the ground like paper with silver-blue light underneath.",
              sfx="Shriek; huge thump; cracking.", cam="Shake for everyone near the line.")
    shake = lambda tz: P(T(5, 0, tz), H(15, 0, -tz), bD(0.4, 0.8, 0.3, 100, 20), legs(y=0.0, w=0.2, rfree=(95, 8, -100, 0)))
    seq(a, (0, RB), (0.2, shake(6)), (0.3, shake(-6)), (0.4, shake(6)), (0.5, shake(-6), "In"),
        (0.56, P(T(-30, 0, 0), H(0, 0, 0), bD(0.4, -0.5, 0.3, 40), legs(y=-0.75, w=0.25, rf=0.5, lf=-0.3)), "Out"),
        (0.8, P(T(-28, 0, 0), H(-10, 0, 0), bD(0.4, -0.5, 0.3, 50), legs(y=-0.7, w=0.25, rf=0.5, lf=-0.3))),
        (1.05, P(T(-20, 0, 0), H(-15, 0, 0), rD(0.3, -0.7, 0.6, 30), lD(0.6, 0.3, -0.3, 40), legs(y=-0.6, w=0.25, rf=0.5, lf=-0.3))),
        (1.35, RB))
    a.m(0.55, "HitStart", "VFX_GroundSplit", "SFX_Stamp").m(0.75, "HitEnd")

    a = c.new("Ability 4", "Payment", 1.0, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: rubs thumb and fingers (the money gesture) at the target, then closes the fist and "
                   "yanks it back to his chest.", tell="Marked target shows a gold coin with a hook: don't heal them, "
                   "cleanse or wait out 6 s.", vfx="Gold thread hooks the target; stolen heals flow back as gold motes.",
              sfx="Coin clink; reel.")
    seq(a, (0, RU), (0.2, P(T(-10, 0, 0), H(8, 0, 0), rD(0.3, 0.1, 1, 30, 0, (20, 0, 20)), lD(-0.2, -0.4, 0.8, 90, 45))),
        (0.35, P(T(-10, 0, 0), H(8, 0, 0), rD(0.3, 0.1, 1, 30, 0, (-10, 0, -20)), lD(-0.2, -0.4, 0.8, 90, 45)), "In"),
        (0.45, P(T(-5, 15, 0), H(10, -5, 0), chest("R"), lD(-0.2, -0.4, 0.8, 90, 45)), "Out"), (1.0, RU))
    a.m(0.45, "Release", "VFX_PaymentHook")
    return c


# ================================================================================================ THE FROG PRINCE
def frog_prince():
    c = Constellation(
        "The Frog Prince", "The Prince in the Well", "Polymorph and water",
        "A cursed prince with a frog's body language: wide squat stance, elbows out, hands near the knees, throat "
        "pulsing, then huge springy hops. Royal manners on top (bows, a flourish with the golden ball). Wet ink "
        "ripples and silver-blue water.",
        [("Passive", "Amphibious: swim as fast as you run; leaving water gives 2 s of high jumps."),
         ("Ability 1", "Croak: turn a target into a frog for 2 s (they can only hop). A slow bubble; long cooldown."),
         ("Ability 2", "Golden Ball: throw a golden ball that bounces with real physics, hitting on every bounce. Catch it to throw again."),
         ("Ability 3", "Tongue Lash: grab a target or object up to 20 studs away and pull it to you."),
         ("Ability 4", "Into the Well: open a well under an enemy; they drop into water for 1.5 s, then bob back up.")],
        "Croak is slow; sidestep it. Fight him far from water.",
        weapon_note="`none` (the golden ball is a physics prop).",
        model_notes="Croak turns the TARGET into a frog: the target's model is swapped for a frog creature model "
                    "(creatures team) for 2 s. The Frog Prince's own rig never transforms.",
        counter_notes="Croak puffs the cheeks and chest for 0.55 s before the bubble, and the bubble is slow: sidestep it.")
    FB = P(T(-15, 0, 0), H(15, 0, 0), bD(0.6, -0.8, 0.4, 40), stand(y=-0.6, w=0.45))
    FU = upper(FB)

    a = c.new("Style", "Style_Stance", 2.4, **STANCE,
              desc="Frog overlay: torso pitched forward, elbows out with hands low between the knees, chin up; the "
                   "throat pulses (small head bobs) twice per loop.", vfx="Wet sheen; droplets.", sfx="Low ribbit.")
    seq(a, (0, FU), (0.3, P(FU, H(10, 0, 0))), (0.6, FU), (1.2, P(FU, T(-13, 0, 0), bD(0.62, -0.75, 0.4, 45))),
        (1.5, P(FU, H(10, 0, 0))), (1.8, FU))

    a = c.new("Style", "Style_Flourish", 1.9, phases=(0.6, 1.3),
              desc="Rises from the squat into a courtly bow with a hand sweep, then places an invisible crown on his "
                   "head with both hands and gives a happy little hop.", vfx="A paper crown sparkles into being.",
              sfx="Royal fanfare as a croak.")
    seq(a, (0, FB), (0.6, P(T(-35, 0, 0), H(-10, 0, 0), rD(1, -0.3, 0.3, 15), chest("L"), legs(y=-0.3, w=0.2, lf=-0.5))),
        (1.0, P(T(5, 0, 0), H(10, 0, 0), head_touch("R"), head_touch("L"), stand(y=-0.05, w=0.2)), "Out"),
        (1.3, P(T(5, 0, 0), H(15, 0, 0), head_touch("R"), head_touch("L"), air(y=0.6, r=(30, 15, -50, -20), l=(30, 15, -50, -20)))),
        (1.55, P(FB, legs(y=-0.7, w=0.45)), "Out"), (1.9, FB))
    a.m(1.0, "VFX_Crown").m(1.55, "Footstep")

    a = c.new("Passive", "Passive_High_Jump", 0.9, phases=(0.28, 0.35),
              desc="Out of water: a deep frog squat and an explosive straight-up spring, legs snapping straight, arms "
                   "thrown up, tucking at the apex (physics carries the extra height).",
              vfx="Water sprays off him at Release; droplet trail.", sfx="Boing-splash.")
    seq(a, (0, FB), (0.28, P(T(-25, 0, 0), H(20, 0, 0), bD(0.4, -0.9, 0.3, 20), legs(y=-1.1, w=0.5)), "In"),
        (0.4, P(T(5, 0, 0), H(15, 0, 0), bD(0.3, 1, 0.1, 10), air(y=1.6, r=(0, 10, 0, -40), l=(0, 10, 0, -40))), "Out"),
        (0.7, P(T(-10, 0, 0), H(10, 0, 0), bD(0.6, 0.2, 0.3, 30), air(y=1.5, r=(70, 25, -110, 0), l=(70, 25, -110, 0)))),
        (0.9, P(T(-10, 0, 0), H(10, 0, 0), bD(0.6, -0.2, 0.3, 30), air(y=1.0, r=(40, 25, -70, 0), l=(40, 25, -70, 0)))))
    a.m(0.3, "Release", "VFX_Splash")

    a = c.new("Ability 1", "Croak", 1.35, phases=(0.55, 0.65),
              desc="Leans back as the cheeks and chest puff up (head back, chest out, elbows lifted), then a huge "
                   "forward croak that pushes out a slow bubble.",
              tell="0.55 s puff-up, then a slow bubble. Sidestep it. Long cooldown, so punish the miss.",
              vfx="A wobbling silver-blue bubble with a frog silhouette inside; drifts slowly; hit targets pop into a frog.",
              sfx="Big inflating gulp; deep 'CROAK'.")
    seq(a, (0, FB), (0.55, P(T(15, 0, 0), H(25, 0, 0), bD(0.9, -0.2, -0.2, 60), stand(y=-0.4, w=0.45)), "In"),
        (0.62, P(T(-25, 0, 0), H(10, 0, 0), bD(0.7, -0.6, 0.3, 30), legs(y=-0.75, w=0.45, rf=0.3, lf=-0.3)), "Out"),
        (0.9, P(T(-22, 0, 0), H(12, 0, 0), bD(0.7, -0.65, 0.3, 35), legs(y=-0.72, w=0.45, rf=0.3, lf=-0.3))), (1.35, FB))
    a.m(0.62, "Release", "VFX_CroakBubble", "SFX_Croak")

    a = c.new("Ability 2", "Golden_Ball", 0.9, mask="upper", phases=(0.25, 0.4),
              desc="Upper-body: winds the ball up beside the head and slams it down-forward at the ground so it "
                   "bounces toward the target.", tell="0.25 s wind-up; the ball's bounce path is physical and visible.",
              vfx="Golden ball with a silver-blue trail and a ripple ring on every bounce.", sfx="Boing on each bounce.")
    seq(a, (0, FU), (0.25, P(T(5, 0, 0), H(15, 0, 0), rD(0.4, 0.7, -0.2, 110), lD(0.6, -0.8, 0.4, 40)), "In"),
        (0.32, P(T(-25, 0, 0), H(15, 0, 0), rD(0.2, -0.5, 1, 10, 0, (-30, 0, 0)), lD(0.6, -0.8, 0.4, 40)), "Out"),
        (0.4, P(T(-27, 0, 0), H(15, 0, 0), rD(0.2, -0.6, 0.9, 15), lD(0.6, -0.8, 0.4, 40))), (0.9, FU))
    a.m(0.32, "Release", "VFX_GoldenBall")

    a = c.new("Ability 2", "Golden_Ball_Catch", 0.5, mask="upper", phases=(0.12, 0.2),
              desc="Upper-body: two-handed catch at the chest with a little give, then back to ready.",
              vfx="Sparkle on the catch.", sfx="Smack of the catch.")
    seq(a, (0, FU), (0.12, P(T(-5, 0, 0), H(15, 0, 0), bD(0.2, 0.1, 1, 40, 30, (-30, 0, 0))), "Out"),
        (0.2, P(T(2, 0, 0), H(12, 0, 0), bD(0.0, -0.2, 0.9, 90, 40))), (0.5, FU))
    a.m(0.15, "Release", "SFX_Catch")

    a = c.new("Ability 3", "Tongue_Lash", 0.95, mask="upper", phases=(0.2, 0.4),
              desc="Upper-body: pulls the head back, then thrusts the head and chest forward as the tongue shoots "
                   "out; on a hit, yanks back hard with the elbows driving behind.",
              tell="0.2 s head-back; the tongue has travel time out to 20 studs. It's a grab-pull, so sidestep it.",
              vfx="Silver-pink ink tongue with a sticky splat at the tip.", sfx="Thwap; slurp on the pull.")
    seq(a, (0, FU), (0.2, P(T(10, 0, 0), H(25, 0, 0), bD(0.6, -0.6, 0.2, 60)), "In"),
        (0.27, P(T(-25, 0, 0), H(20, 0, 0), bD(0.7, -0.5, 0.6, 30)), "Out"),
        (0.45, P(T(-24, 0, 0), H(20, 0, 0), bD(0.7, -0.5, 0.6, 30)), "In"),
        (0.6, P(T(12, 0, 0), H(10, 0, 0), bD(0.6, -0.4, -0.5, 100)), "Out"), (0.95, FU))
    a.m(0.25, "HitStart").m(0.4, "HitEnd").m(0.45, "Release", "SFX_Slurp")

    a = c.new("Ability 4", "Into_The_Well", 1.15, phases=(0.45, 0.55),
              desc="Points down at the target's feet and swirls a finger in a small circle, then flips the palm down "
                   "with a push.", tell="The swirling ripple under the target 0.45 s before it opens: move.",
              vfx="A stone well-mouth opens in a ripple of ink water; the target bobs back up 1.5 s later.",
              sfx="Plunk; echoing splash.")
    sw = lambda tw: P(T(-15, 0, 0), H(0, 0, 0), rD(0.2, -0.3, 1, 30, tw, (-30, 0, 0)), lD(0.6, -0.8, 0.4, 40), stand(y=-0.5, w=0.4))
    seq(a, (0, FB), (0.15, sw(-30)), (0.25, sw(30)), (0.35, sw(-30)), (0.45, sw(30), "In"),
        (0.55, P(T(-22, 0, 0), H(-5, 0, 0), rD(0.2, -0.6, 0.8, 10, 0, (-70, 0, 0)), lD(0.6, -0.8, 0.4, 40), stand(y=-0.65, w=0.45)), "Out"),
        (1.15, FB))
    a.m(0.15, "VFX_Ripple").m(0.55, "Release", "VFX_Well")
    return c


# ================================================================================================ CINDERELLA
def cinderella():
    c = Constellation(
        "Cinderella", "Until Midnight", "Time-limited transformation",
        "Two bodies. In rags: modest, small and quick, hands clasped, glancing at the clock. Transformed: a "
        "ballroom dancer, upright with a long neck, gliding turns and wide graceful arcs. The transformation and "
        "midnight are the two big beats; a clock motif ticks through everything.",
        [("Passive", "Ash Girl: while not transformed, +1% damage reduction per second in combat (max 20%). (No action.)"),
         ("Ability 1", "Godmother's Wand: transform for 15 s (+40% damage, +30% speed, sparkling area attacks); when "
                       "it ends, rags for 8 s (-20% damage)."),
         ("Ability 2", "Pumpkin Carriage: ride a carriage; if the transformation ends, it turns back into a pumpkin."),
         ("Ability 3", "Glass Slipper: throw a slipper that shatters into cutting shards."),
         ("Ability 4", "Last Dance: pull an enemy into a waltz for 2 s, then throw them wherever you choose.")],
        "Survive her 15 seconds; punish her 8 seconds of rags. A clock icon over her head shows the time left.",
        weapon_note="`none` (the godmother's wand is a VFX prop).",
        model_notes="Godmother's Wand is a costume swap (ball gown and glass slippers) on the player model at "
                    "VFX_Transform, not a creature. Midnight swaps back to rags. The carriage is a vehicle prop; "
                    "the rider welds to its seat.",
        counter_notes="Godmothers_Wand_Midnight plays a 1.4 s frozen, startled beat when the 15 s run out, with no "
                      "i-frames, followed by 8 s of rags. Last_Dance's grab window is 0.25-0.35 s: attack into the reach.")
    CB = P(T(-3, 0, 0), H(-5, 0, 0), bD(-0.2, -0.8, 0.5, 60, 50), stand(y=-0.05, w=0.08))
    CU = upper(CB)

    a = c.new("Style", "Style_Stance", 3.0, **STANCE,
              desc="Modest overlay: hands clasped at the waist, a soft sway, and once per loop a worried glance up "
                   "over the shoulder at the clock.", vfx="Clock icon ticks over her head.", sfx="Faint ticking.")
    seq(a, (0, CU), (1.0, P(CU, T(-2, 4, 0), H(-3, -4, 4))), (1.8, P(CU, T(0, -10, 0), H(20, -35, 0)), "Out"),
        (2.3, P(CU, T(-3, 0, 0), H(-5, 0, 0))))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.6, 1.5),
              desc="A deep ballroom curtsy holding invisible skirts out wide, then a rising twirl on the toes "
                   "(root keyed every 120 degrees) that ends with one arm raised.", vfx="Glitter from the hem.",
              sfx="A waltz phrase.")
    tw = lambda ry: P(T(5, 0, 0), H(10, 0, 0), rD(0.3, 1, 0.1, 20), lD(1, 0.1, 0.1, 15), legs(y=0.25, ry=ry, rfree=(5, 3, -10, -40), lfree=(30, 3, -50, -40)))
    seq(a, (0, CB), (0.6, P(T(-20, 0, 0), H(-15, 0, 0), bD(0.9, -0.6, 0.2, 15, 0, (-30, 0, 0)), legs(y=-0.5, w=0.1, lf=-0.6))),
        (0.85, tw(-120), "Linear"), (1.05, tw(-240), "Linear"), (1.25, tw(-360), "Out"),
        (1.5, P(T(5, 0, 0), H(10, 0, 0), rD(0.3, 1, 0.1, 20), lD(1, 0.1, 0.1, 15), legs(y=0.0, ry=-360, w=0.08))),
        (2.0, P(CB, legs(y=-0.05, ry=-360, w=0.08))))
    a.m(0.85, "VFX_Glitter")

    a = c.new("Ability 1", "Godmothers_Wand", 1.7, phases=(0.6, 0.9),
              desc="Transformation sequence: a wand-tap overhead, a rising twirl on the toes with the arms gathering "
                   "up (root keyed every 120 degrees), the costume swap mid-twirl, and a poised end with the arms "
                   "opened elegantly.",
              tell="Bright sparkle twirl = 15 s of power. Kite and survive it.",
              vfx="A swirl of silver-blue sparkles and paper stars wraps her; the rags dissolve into a gown at "
                  "VFX_Transform; a clock icon appears over her head showing 15 s.", sfx="Bibbidi chime; swell of strings.",
              cam="Owner: short orbit 30 degrees.")
    t2 = lambda ry, y: P(T(8, 0, 0), H(20, 0, 0), bD(0.3, 1, 0.1, 20), legs(y=y, ry=ry, rfree=(5, 3, -10, -40), lfree=(20, 3, -30, -40)))
    seq(a, (0, CB), (0.4, P(T(5, 0, 0), H(25, 0, 0), rD(0.2, 1, 0.2, 40, 0, (-30, 0, 0)), lD(-0.2, -0.8, 0.5, 60, 50), stand(y=0.05, w=0.08)), "In"),
        (0.6, t2(-120, 0.25), "Linear"), (0.8, t2(-240, 0.35), "Linear"), (1.0, t2(-360, 0.3), "Out"),
        (1.3, P(T(5, 0, 0), H(10, 0, 0), bD(1, 0.0, 0.3, 20, 0, (-20, 0, 0)), legs(y=0.0, ry=-360, w=0.08))),
        (1.7, P(T(4, 0, 0), H(8, 0, 0), bD(0.6, -0.6, 0.3, 30), legs(y=-0.05, ry=-360, w=0.08))))
    a.m(0.4, "SFX_Chime").m(0.8, "VFX_Transform", "Release")

    a = c.new("Ability 1", "Godmothers_Wand_Midnight", 1.4, phases=(0.0, 0.5),
              desc="When the 15 s end: the clock strikes, she freezes mid-step and looks up startled (Constant hold), "
                   "then the gown falls back to rags and she shrinks into a hunched, self-hugging pose.",
              tell="Clock chimes and a 1.4 s frozen, startled beat with no i-frames, then 8 s of rags: punish now.",
              vfx="Clock face flashes over her head; the gown unravels into ash and paper at VFX_Transform.",
              sfx="Twelve compressed bell chimes.")
    seq(a, (0, P(T(4, 0, 0), H(8, 0, 0), bD(0.6, -0.6, 0.3, 30), stand(y=-0.05, w=0.08)), "Out"),
        (0.15, P(T(10, 0, 0), H(35, 0, 0), bD(0.5, 0.1, 0.5, 60), stand(y=0.1, w=0.08)), "Constant"),
        (0.5, P(T(10, 0, 0), H(35, 0, 0), bD(0.5, 0.1, 0.5, 60), stand(y=0.1, w=0.08)), "Out"),
        (0.9, P(T(-20, 0, 0), H(-15, 0, 0), bD(-0.3, -0.5, 0.6, 110, 50), stand(y=-0.35, w=0.08))), (1.4, CB))
    a.m(0.0, "SFX_MidnightBells").m(0.5, "VFX_Transform")

    SEAT = lambda y=0.0: legs(y=y, rfree=(85, 8, -85, 5), lfree=(85, 8, -85, 5))
    a = c.new("Ability 2", "Pumpkin_Carriage", 1.0, phases=(0.4, 0.75),
              desc="Tosses a pumpkin forward with both hands, then steps up and sits as it becomes a carriage.",
              vfx="The pumpkin unfolds into a silver-blue carriage like a pop-up page.", sfx="Pop; hooves; tiny bells.")
    seq(a, (0, CB), (0.4, P(T(-10, 0, 0), H(0, 0, 0), bD(0.2, 0.2, 1, 30, 0, (-20, 0, 0)), legs(y=-0.25, w=0.08, rf=0.3)), "Out"),
        (0.6, P(T(-5, 0, 0), H(5, 0, 0), bA(30, 25, 40), air(y=0.8, r=(70, 8, -80, 5), l=(30, 8, -40, 5)))),
        (0.75, P(T(0, 0, 0), H(5, 0, 0), bD(0.2, -0.6, 0.7, 70, 40), SEAT()), "Out"), (1.0, P(T(0, 0, 0), H(0, 0, 0), bD(0.2, -0.6, 0.7, 70, 40), SEAT())))
    a.m(0.4, "Release", "VFX_Carriage").m(0.75, "VFX_Mount")

    a = c.new("Ability 2", "Pumpkin_Carriage_Ride", 1.2, loop=True,
              desc="Carriage loop: seated upright with the hands on the sill, a gentle bounce and a little royal wave.",
              tell="If her transformation ends, the carriage drops back to a pumpkin and she falls out.",
              vfx="Silver-blue wheel trails.", sfx="Clip-clop loop.")
    seq(a, (0, P(T(0, 0, 0), H(0, 0, 0), bD(0.2, -0.6, 0.7, 70, 40), SEAT())),
        (0.6, P(T(2, 0, 0), H(5, 10, 0), rD(0.4, 0.6, 0.4, 100, 0, (0, 0, 20)), lD(0.2, -0.6, 0.7, 70, 40), SEAT(0.15))))

    a = c.new("Ability 3", "Glass_Slipper", 0.85, phases=(0.3, 0.42),
              desc="Hops on one foot, slips off the slipper from the lifted foot, and throws it overhand.",
              tell="0.3 s hop-and-pull wind-up; it flies straight then shatters into a cone of shards.",
              vfx="A glass slipper that bursts into silver-blue glass shards (cuts shown as ink scratches).",
              sfx="Glass ring; shatter.")
    seq(a, (0, CB), (0.3, P(T(-15, 20, 0), H(0, -15, 0), rD(0.5, 0.8, -0.4, 100), lD(0.3, -0.8, 0.3, 30), legs(y=-0.1, w=0.08, rfree=(-20, 5, -100, 20))), "In"),
        (0.38, P(T(-12, -15, 0), H(0, 10, 0), rD(0.1, 0.3, 1, 10), lA(10, 30, 30), stand(y=-0.15, w=0.1)), "Out"), (0.85, CB))
    a.m(0.38, "Release", "VFX_Slipper")

    frame = lambda ty, ry: P(T(3, ty, 0), H(8, -ty, 0), rD(0.3, -0.1, 1, 80, 40), lD(1, 0.5, 0.4, 80),
                             legs(y=0.0, ry=ry, w=0.1))
    a = c.new("Ability 4", "Last_Dance", 2.7, phases=(0.25, 2.5),
              desc="Reaches out and takes the enemy's hand (grab), sweeps them into a waltz hold and turns with them "
                   "for 2 s in rise-and-fall steps, then swings them out and lets go to throw them.",
              tell="The reach at 0.25-0.35 s is a grab: attack into it. During the waltz both are locked; allies can hit the partner.",
              vfx="Ballroom light and paper confetti circle the pair; a silver-blue trail marks the throw.",
              sfx="Waltz; whoosh on the throw.", cam="Owner: aim reticle appears during the waltz to pick the throw direction.")
    seq(a, (0, CB), (0.25, P(T(-10, 0, 0), H(0, 0, 0), rD(0.2, 0.0, 1, 10, 0, (-20, 0, 0)), lD(0.5, -0.5, 0.4, 40), legs(y=-0.15, w=0.1, rf=0.4)), "Out"),
        (0.45, frame(0, 0)), (0.9, P(frame(15, -40), legs(y=0.2, ry=-40, w=0.1))), (1.35, P(frame(-15, -80), legs(y=-0.1, ry=-80, w=0.1))),
        (1.8, P(frame(15, -120), legs(y=0.2, ry=-120, w=0.1))), (2.3, P(frame(0, -150), legs(y=-0.2, ry=-150, w=0.1)), "In"),
        (2.42, P(T(-15, 40, 0), H(0, -30, 0), rD(1, 0.1, 0.5, 10), lD(1, 0.2, -0.3, 15), legs(y=-0.25, ry=-150, w=0.15)), "Out"),
        (2.7, P(CB, legs(y=-0.05, ry=-180, w=0.08))))
    a.m(0.25, "HitStart").m(0.35, "HitEnd").m(2.42, "Release")
    return c


# ================================================================================================ MOMOTARO
def momotaro():
    c = Constellation(
        "Momotaro", "The Peach Boy", "Summoner trio",
        "A brave young hero: chest out, katana on the shoulder, the free hand on his dumpling pouch. Clear, "
        "heroic, slightly stagey poses (pointing the way to Ogre Island). Each companion has its own call gesture "
        "so enemies can read which one is coming.",
        [("Passive", "Millet Dumplings: summons gain +20% stats; allies near you for 5 s get a dumpling (+5% damage "
                     "for 30 s). (No action: a dumpling icon pops over allies.)"),
         ("Ability 1", "Dog: your dog tracks and bites, revealing the target for 4 s."),
         ("Ability 2", "Monkey: your monkey climbs any wall and steals the target's buff."),
         ("Ability 3", "Pheasant: your pheasant dive-pecks from above, hitting targets behind cover."),
         ("Ability 4", "Raid on Ogre Island: all three companions strike one target together, then you finish with a charge.")],
        "Each companion is fragile alone. Area attacks break up the trio.",
        weapon="katana", weapon_note="`katana`.",
        model_notes="Dog, monkey and pheasant are creature models (creatures team).",
        counter_notes="Dog = katana point plus whistle; Monkey = free hand sweeping up the wall; Pheasant = forearm "
                      "raised as a perch, then flung skyward. Raid's finishing charge only lands at 1.45 s after a "
                      "0.6 s overhead rally call.")
    MB = P(T(2, 0, 0), H(3, 0, 0), rA(20, 15, 120), hiphand("L"), stand(y=-0.1, w=0.15))
    MU = upper(MB)

    a = c.new("Style", "Style_Stance", 3.0, **STANCE,
              desc="Heroic overlay: katana resting on the shoulder, free fist on the dumpling pouch at the hip, chest "
                   "out with a slow, proud breath.", vfx="A peach-blossom petal drifts by now and then.", sfx="Wind chime.")
    seq(a, (0, MU), (1.5, P(T(4, 0, 0), H(5, 0, 0), rA(22, 15, 118), hiphand("L"))))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.5, 1.4),
              desc="Holds up a millet dumpling and tosses it to his companions, then raises the katana to the sky: "
                   "'To Ogre Island!'", vfx="The dumpling sparkles; a silver-blue glint runs up the blade.", sfx="Battle cry.")
    seq(a, (0, MB), (0.5, P(T(3, 0, 0), H(10, 0, 0), rA(20, 15, 120), lD(0.4, 0.3, 0.8, 50), stand(y=-0.05, w=0.15))),
        (0.7, P(T(-5, 0, 0), H(15, 0, 0), rA(20, 15, 120), lD(0.6, 0.6, 0.6, 10, 0, (-30, 0, 0)), stand(y=-0.1, w=0.15)), "Out"),
        (1.1, P(T(8, 0, 0), H(20, 0, 0), rA(170, 10, 0, hand=(-70, 0, 0)), hiphand("L"), legs(y=0.0, w=0.2, rf=0.3)), "Out"),
        (1.4, P(T(10, 0, 0), H(22, 0, 0), rA(172, 10, 0, hand=(-70, 0, 0)), hiphand("L"), legs(y=0.05, w=0.2, rf=0.3))), (2.0, MB))
    a.m(1.1, "SFX_BattleCry")

    a = c.new("Ability 1", "Dog", 0.9, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: two-finger whistle with the free hand while the katana points at the target.",
              tell="Katana point plus whistle = the Dog (tracks, bites, reveals).",
              vfx="A paper-cut dog bounds out with a silver-blue scent trail to the target.", sfx="Whistle; bark.")
    seq(a, (0, MU), (0.35, P(T(-5, 0, 0), H(5, 0, 0), rA(90, 10, 0, hand=(-80, 0, 0)), mouth("L")), "In"),
        (0.45, P(T(-8, 0, 0), H(3, 0, 0), rA(92, 10, 0, hand=(-85, 0, 0)), mouth("L")), "Out"), (0.9, MU))
    a.m(0.4, "Release", "VFX_Dog", "SFX_Whistle")

    a = c.new("Ability 2", "Monkey", 0.9, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: the free hand sweeps low-to-high up and out, as if boosting the monkey up a wall.",
              tell="Upward sweep = the Monkey (it climbs, then steals a buff).",
              vfx="A paper-cut monkey scrambles up the nearest wall; stolen buff icons fly back to Momotaro.", sfx="Chatter.")
    seq(a, (0, MU), (0.35, P(T(-10, 10, 0), H(-5, -5, 0), rA(20, 15, 120), lD(0.4, -0.7, 0.6, 40, 0, (-40, 0, 0))), "In"),
        (0.45, P(T(6, -10, 0), H(20, 5, 0), rA(20, 15, 120), lD(0.4, 1, 0.3, 10, 0, (-30, 0, 0))), "Out"), (0.9, MU))
    a.m(0.45, "Release", "VFX_Monkey")

    a = c.new("Ability 3", "Pheasant", 1.0, mask="upper", phases=(0.4, 0.5),
              desc="Upper-body: raises the free forearm as a perch, then flings it up and forward to launch the bird.",
              tell="Raised perch arm = the Pheasant (dive-pecks over cover from above). Look up.",
              vfx="A paper-cut pheasant with silver-blue tail streamers dives from above.", sfx="Pheasant cry; dive whistle.")
    seq(a, (0, MU), (0.4, P(T(0, 0, 0), H(10, 0, 0), rA(20, 15, 120), lD(0.5, 0.2, 0.7, 100, 10)), "In"),
        (0.5, P(T(5, 0, 0), H(25, 0, 0), rA(20, 15, 120), lD(0.2, 1, 0.5, 10, 0, (-30, 0, 0))), "Out"), (1.0, MU))
    a.m(0.5, "Release", "VFX_Pheasant")

    a = c.new("Ability 4", "Raid_On_Ogre_Island", 2.2, phases=(1.4, 1.65),
              desc="Raises the katana overhead in a rally call (0.6 s) as all three companions strike, drops into a "
                   "low drawn-back iai stance while they attack (0.6-1.3), then charges with a big forward lunge-cut.",
              tell="Overhead rally call, then the trio converges; the finishing cut lands at 1.45 s. Area attacks "
                   "break the trio before it lands.",
              vfx="Three paper-cut companions streak in with silver-blue trails; a horizontal crescent on the finish.",
              sfx="Battle cry; dog, monkey, pheasant cries; a single ringing cut.", cam="Owner: push-in on the charge.")
    seq(a, (0, MB), (0.6, P(T(8, 0, 0), H(20, 0, 0), rA(170, 10, 0, hand=(-70, 0, 0)), lD(0.6, 0.6, 0.3, 20), stand(y=0.0, w=0.2)), "Out"),
        (0.9, P(T(-20, -30, 0), H(5, 30, 0), rD(0.6, -0.6, -0.5, 20, 0, (-60, 0, 0)), lD(0.0, -0.4, 0.8, 80, 40), legs(y=-0.75, w=0.3, rf=0.6, lf=-0.6)), "Out"),
        (1.35, P(T(-22, -35, 0), H(5, 35, 0), rD(0.6, -0.6, -0.5, 20, 0, (-60, 0, 0)), lD(0.0, -0.4, 0.8, 80, 40), legs(y=-0.8, w=0.3, rf=0.6, lf=-0.6)), "In"),
        (1.5, P(T(-25, 35, 0), H(5, -25, 0), rA(10, 85, 0, tw=100), lA(-30, 40, 20), legs(y=-0.85, w=0.3, rf=1.1, lf=-0.8)), "Out"),
        (1.65, P(T(-22, 45, 0), H(5, -30, 0), rA(10, 85, 0, tw=120), lA(-30, 40, 20), legs(y=-0.8, w=0.3, rf=1.1, lf=-0.8))),
        (2.2, MB))
    a.m(0.6, "Release", "VFX_TrioStrike").m(1.45, "HitStart", "VFX_FinishCut").m(1.65, "HitEnd")
    return c


# ================================================================================================ JOHN HENRY
def john_henry():
    c = Constellation(
        "John Henry", "The Steel-Driving Man", "Anti-machine bruiser",
        "Grounded strength with a folk-song rhythm: broad planted stance, hammer slung on the shoulder, a steady "
        "hum in the head bob. Swings are full overhead arcs with real weight (long anticipation, heavy follow-"
        "through), but the storybook float shows in the rising rail and the triumphant poses. Steel sparks in "
        "silver-blue.",
        [("Passive", "Man Against the Machine: +100% damage to constructs, summons, vehicles and Myth Engines; they deal 20% less to you. (No action.)"),
         ("Ability 1", "Spike: drive a steel spike into the ground; a rail bursts up and launches the target."),
         ("Ability 2", "Ten-Pound Hammer: each consecutive hit grows heavier, eventually smashing through blocks."),
         ("Ability 3", "Race the Drill: for 6 s, every hit makes you faster and your next hit stronger. Land 20 and finish with a huge burst."),
         ("Ability 4", "Hammer in My Hand: for 4 s, you can't be stunned, knocked down, disarmed or interrupted.")],
        "Against players without summons he's just a strong brawler; kite him. Never summon near him.",
        weapon="hammer", weapon_note="`hammer` (a ten-pound steel-driving hammer).",
        counter_notes="Spike kneels and lifts the hammer behind his head for 0.55 s before the strike. "
                      "Race_The_Drill_Burst only fires after 20 hits, with a 0.55 s overhead wind-up: kite him so the "
                      "count never gets there.")
    JB = P(T(0, 0, 0), H(0, 0, 0), rA(20, 15, 120), lA(10, 15, 20), stand(y=-0.15, w=0.3))
    JU = upper(JB)

    a = c.new("Style", "Style_Stance", 3.0, **STANCE,
              desc="Work-song overlay: hammer slung on the shoulder, free arm loose, a slow steady head bob on the beat "
                   "of a hummed hammer song.", vfx="A spark pings off the hammer head each loop.", sfx="Hummed work song.")
    seq(a, (0, JU), (0.75, P(JU, H(-6, 0, 0), T(-2, 0, 0))), (1.5, JU), (2.25, P(JU, H(-6, 0, 0), T(-2, 0, 0))))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.6, 1.4),
              desc="Brings the hammer down off the shoulder, plants its head on the ground and leans on the handle "
                   "with both hands, then wipes his brow with a forearm and grins.", vfx="Steam puffs off his shoulders.",
              sfx="Clank; satisfied laugh.")
    lean = P(T(-15, 0, 0), H(5, 0, 0), rA(30, 5, 0, hand=(-75, 0, 0)), lD(-0.1, -0.2, 0.9, 30, 20), stand(y=-0.25, w=0.3))
    seq(a, (0, JB), (0.6, lean, "Out"), (1.0, P(lean, brow("L"), H(0, 0, 0))), (1.4, P(lean, brow("L"), H(10, 0, 0))),
        (2.0, JB))
    a.m(0.6, "SFX_Clank")

    a = c.new("Ability 1", "Spike", 1.4, phases=(0.55, 0.75),
              desc="Drops to one knee, sets the spike with the free hand, lifts the hammer behind his head, and "
                   "drives it down in one huge two-handed blow.",
              tell="0.55 s kneel-and-raise. The rail bursts up under the target at Release, so keep moving.",
              vfx="Spike strike sparks; a silver-blue steel rail tears up through the ground under the target and launches them.",
              sfx="Ringing steel strike; rail screech.", cam="Owner: shake at impact.")
    kneel = lambda: legs(y=-1.0, rf=0.9, lf=-1.0, ll=0.1)
    seq(a, (0, JB), (0.3, P(T(-25, 0, 0), H(-15, 0, 0), rA(20, 15, 120), lD(0.1, -0.9, 0.5, 10, 0, (-40, 0, 0)), kneel())),
        (0.55, P(T(10, 0, 0), H(-10, 0, 0), rA(170, 5, 30), lA(160, 5, 40), kneel()), "In"),
        (0.62, P(T(-35, 0, 0), H(-15, 0, 0), rA(65, 5, 0, hand=(-60, 0, 0)), lA(60, 0, 10), kneel()), "Out"),
        (0.95, P(T(-30, 0, 0), H(-5, 0, 0), rA(60, 5, 5, hand=(-55, 0, 0)), lA(50, 5, 20), kneel())), (1.4, JB))
    a.m(0.6, "HitStart", "Release", "VFX_Rail", "SFX_SteelStrike").m(0.75, "HitEnd")

    a = c.new("Ability 2", "Ten_Pound_Hammer", 0.9, mask="upper", phases=(0.35, 0.45),
              desc="Upper-body: hefts the hammer off his shoulder and slaps the head into his open palm, testing its weight.",
              tell="The hammer head glows heavier (bigger silver-blue rim) with each consecutive hit; block early, "
                   "not late.", vfx="Weight-rings stack on the hammer head.", sfx="Heavy slap.")
    seq(a, (0, JU), (0.35, P(T(5, 0, 0), H(5, 0, 0), rA(60, 10, 40), lD(-0.1, -0.2, 0.9, 80, 40, (-30, 0, 0))), "In"),
        (0.45, P(T(-5, 0, 0), H(-5, 0, 0), rA(45, 10, 20), lD(-0.1, -0.3, 0.9, 85, 40, (-30, 0, 0))), "Out"), (0.9, JU))
    a.m(0.45, "Release", "SFX_HammerSlap")

    a = c.new("Ability 3", "Race_The_Drill", 1.0, phases=(0.45, 0.55),
              desc="Rolls his shoulders, stamps into a wide stance and takes the hammer in both hands at the ready "
                   "as the race starts.", tell="A drill-count ring (0/20) appears over him: kite to keep it low.",
              vfx="A steam-drill silhouette made of ink races beside him; hit counter ticks in silver.",
              sfx="Steam whistle; a hammer-song verse.")
    seq(a, (0, JB), (0.25, P(T(-5, 0, 6), H(0, 0, -6), rA(25, 20, 115), lA(10, 25, 30), stand(y=-0.2, w=0.3))),
        (0.45, P(T(-5, 0, -6), H(0, 0, 6), rA(25, 20, 115), lA(10, 25, 30), stand(y=-0.2, w=0.3)), "In"),
        (0.55, P(T(-12, 0, 0), H(5, 0, 0), rA(50, 10, 60), lA(45, 5, 60), stand(y=-0.5, w=0.45)), "Out"),
        (1.0, P(T(-10, 0, 0), H(3, 0, 0), rA(45, 10, 60), lA(40, 5, 60), stand(y=-0.45, w=0.45))))
    a.m(0.55, "Release", "SFX_SteamWhistle")

    a = c.new("Ability 3", "Race_The_Drill_Burst", 1.6, phases=(0.55, 0.85),
              desc="At 20 hits: heaves the hammer high overhead with both hands, rising on the toes, and brings it "
                   "down in an earth-shaking smash, staying low in the follow-through.",
              tell="Only after 20 hits; 0.55 s overhead wind-up with the drill counter flashing.",
              vfx="Silver-blue shockwave with flying steel rails and paper rubble.", sfx="Final hammer ring; boom.",
              cam="Shake for everyone within 20 studs.")
    seq(a, (0, P(T(-10, 0, 0), H(3, 0, 0), rA(45, 10, 60), lA(40, 5, 60), stand(y=-0.45, w=0.45))),
        (0.55, P(T(15, 0, 0), H(10, 0, 0), rA(175, 5, 30), lA(170, 5, 35), stand(y=0.15, w=0.4)), "In"),
        (0.65, P(T(-40, 0, 0), H(0, 0, 0), rA(70, 5, 0, hand=(-60, 0, 0)), lA(65, 0, 10), legs(y=-0.9, w=0.45, rf=0.4, lf=-0.4)), "Out"),
        (1.1, P(T(-36, 0, 0), H(5, 0, 0), rA(65, 5, 5, hand=(-55, 0, 0)), lA(55, 5, 20), legs(y=-0.85, w=0.45, rf=0.4, lf=-0.4))),
        (1.6, JB))
    a.m(0.65, "HitStart", "VFX_DrillBurst", "SFX_Boom").m(0.85, "HitEnd")

    a = c.new("Ability 4", "Hammer_In_My_Hand", 1.0, phases=(0.4, 0.5),
              desc="Plants his feet wide, beats his chest once with the free fist and roars, hammer held out to the side.",
              tell="A steel-grey ring around him for 4 s: no stuns or knockdowns. Kite instead of trading.",
              vfx="Steel-grey and silver-blue armour-plate glints sweep over him; the ring stays for 4 s.", sfx="Chest thump; roar.")
    seq(a, (0, JB), (0.4, P(T(5, 0, 0), H(10, 0, 0), rA(30, 50, 30), chest("L"), stand(y=-0.3, w=0.45)), "In"),
        (0.5, P(T(10, 0, 0), H(25, 0, 0), rA(30, 60, 20), lD(1, 0.3, 0.2, 40), stand(y=-0.35, w=0.45)), "Out"),
        (0.75, P(T(8, 0, 0), H(20, 0, 0), rA(30, 58, 22), lD(1, 0.25, 0.2, 45), stand(y=-0.33, w=0.45))), (1.0, JB))
    a.m(0.45, "Release", "SFX_Roar")
    return c


# ================================================================================================ THE FIREBIRD
def firebird():
    c = Constellation(
        "The Firebird", "The Bird of Flame", "Fire flight and rebirth",
        "A great bird in a person's body: chest lifted, arms carried as half-folded wings, quick bird-like head "
        "tilts that snap between holds, and huge sweeping wing beats. Flame is gold and red at the core but every "
        "edge burns silver-blue (Fable light).",
        [("Passive", "From the Ashes: once per life, when you die you burst into flame and are reborn 3 s later at "
                     "40% health. The blast hurts everyone nearby."),
         ("Ability 1", "Feather of Light: throw a glowing feather that blinds anyone facing it and lights the dark."),
         ("Ability 2", "Wings of Flame: fly for 5 s, leaving burning trails."),
         ("Ability 3", "Golden Apples: drop three golden apples; allies who eat one heal 10%."),
         ("Ability 4", "Phoenix Dive: dive into the ground, erupt as a pillar of fire, and rise again within 20 studs.")],
        "You have to defeat her twice; the rebirth is once per life. Step away from her body when she falls.",
        weapon_note="`none` (flame wings are a VFX accessory along the arms).",
        model_notes="Flame wings ride the arms (accessory). Phoenix Dive hides the rig between VFX_Vanish and the "
                    "rise (code moves her up to 20 studs).",
        counter_notes="Passive_Rebirth shows the smouldering body for 3 s with embers growing, and the blast lands at "
                      "exactly 3.0 s: walk away from the body. Feather_Of_Light only blinds those FACING it.")
    BB = P(T(5, 0, 0), H(8, 0, 0), bA(-30, 40, 30, hand=(20, 0, 0)), stand(y=-0.05, w=0.1))
    BU = upper(BB)

    a = c.new("Style", "Style_Stance", 2.6, **STANCE,
              desc="Bird overlay: chest lifted, wings half-folded behind, with quick snapping head tilts (Constant "
                   "holds) and a feather-ruffle of the arms once per loop.", vfx="Embers drift off the wing edges.",
              sfx="Soft crackle; a trilling call.")
    seq(a, (0, BU, "Constant"), (0.6, P(BU, H(8, 25, 10)), "Constant"), (1.1, P(BU, H(12, -15, -8)), "InOut"),
        (1.6, P(BU, bA(-25, 50, 25, hand=(25, 0, 0)), H(8, 0, 0))), (2.0, BU, "Constant"))

    a = c.new("Style", "Style_Flourish", 2.0, phases=(0.6, 1.3),
              desc="Full wing display: the arms sweep up and out to their widest, she rises on her toes with the head "
                   "thrown back, holds, then folds the wings with a flourish.", vfx="Wings flare to full span in "
              "gold-red flame with silver-blue edges.", sfx="Whoosh of flame; a high cry.")
    seq(a, (0, BB), (0.6, P(T(12, 0, 0), H(30, 0, 0), bD(1, 0.6, -0.2, 10, 0, (-20, 0, 0)), stand(y=0.25, w=0.1)), "Out"),
        (1.3, P(T(14, 0, 0), H(32, 0, 0), bD(1, 0.65, -0.25, 10, 0, (-20, 0, 0)), stand(y=0.28, w=0.1))),
        (1.6, P(T(-5, 0, 0), H(0, 0, 0), bA(-40, 30, 40), stand(y=-0.15, w=0.1)), "Out"), (2.0, BB))
    a.m(0.6, "VFX_WingFlare", "SFX_Cry")

    ash = P(legs(y=-1.0, rf=0.9, lf=-1.0, ll=0.1), T(-35, 0, 0), H(-30, 0, 0), bD(-0.2, -0.3, 0.8, 120, 50))
    a = c.new("Passive", "Passive_Rebirth", 3.7, phases=(3.0, 3.2),
              desc="On death: knees buckle into a kneel and she wraps herself in her wings (0-0.6), smoulders as a "
                   "statue of embers that pulse brighter (0.6-3.0), then erupts upward with the wings flung open at "
                   "exactly 3.0 s and settles standing.",
              tell="A smouldering body that brightens for 3 s, then a blast at 3.0 s. Step away from it, and remember "
                   "it only happens once per life.",
              vfx="Body turns to glowing ash-paper; ember pulses quicken; at HitStart a ring of gold-red fire with "
                  "silver-blue edges.", sfx="Crackling that rises into a roar and a bright cry.",
              cam="Owner: stays on the body; shake for everyone nearby at the blast.")
    seq(a, (0, BB, "Out"), (0.6, ash), (1.8, add(ash, P(T(3, 0, 0)))), (2.85, add(ash, P(T(-4, 0, 0), H(-5, 0, 0))), "In"),
        (3.05, P(T(15, 0, 0), H(35, 0, 0), bD(1, 0.7, 0.1, 10, 0, (-20, 0, 0)), stand(y=0.3, w=0.12)), "Out"),
        (3.7, BB))
    a.m(0.0, "IFrameStart").m(0.6, "VFX_Smoulder").m(3.0, "IFrameEnd", "HitStart", "VFX_RebirthBlast", "SFX_Roar").m(3.2, "HitEnd")

    a = c.new("Ability 1", "Feather_Of_Light", 0.8, mask="upper", phases=(0.25, 0.35),
              desc="Upper-body: plucks a feather from the opposite wing and throws it forward like a dart.",
              tell="0.25 s pluck; the feather blinds only those facing it, so turn away as it flies.",
              vfx="A glowing gold feather with a silver-blue halo that lights the dark around it.", sfx="Pluck; bright chime.")
    seq(a, (0, BU), (0.18, P(T(5, 20, 0), H(5, -10, 0), rD(-0.6, 0.0, 0.6, 90, 30), lD(1, 0.1, 0.0, 20))),
        (0.25, P(T(8, 10, 0), H(5, -5, 0), rD(0.4, 0.6, -0.2, 110), lA(-30, 40, 30)), "In"),
        (0.32, P(T(-10, -10, 0), H(5, 5, 0), rD(0.1, 0.1, 1, 10, 0, (-20, 0, 0)), lA(-30, 40, 30)), "Out"), (0.8, BU))
    a.m(0.32, "Release", "VFX_FeatherOfLight")

    FLY = P(legs(y=0.3, rx=-50, rfree=(-5, 4, -10, -40), lfree=(-5, 4, -15, -40)), T(5, 0, 0), H(40, 0, 0), bA(0, 90, 10, tw=-15))
    a = c.new("Ability 2", "Wings_Of_Flame", 0.9, phases=(0.3, 0.4),
              desc="Crouches with the wings raised, then drives them down in one great beat and lifts off into the "
                   "flight pose.", vfx="Flame wings ignite to full span; a downdraft of embers.", sfx="Roaring wing beat.")
    seq(a, (0, BB), (0.3, P(T(-15, 0, 0), H(15, 0, 0), bD(0.9, 0.8, -0.2, 20), legs(y=-0.7, w=0.15)), "In"),
        (0.4, P(T(5, 0, 0), H(20, 0, 0), bD(0.9, -0.6, 0.1, 10), air(y=1.2, r=(0, 4, -10, -40), l=(0, 4, -10, -40))), "Out"),
        (0.9, FLY))
    a.m(0.35, "Release", "VFX_FlameWings", "SFX_WingBeat")

    a = c.new("Ability 2", "Wings_Of_Flame_Fly", 1.0, loop=True,
              desc="Flight loop: body pitched forward, wings beating in a slow full arc (up on the half beat, down "
                   "on the beat), legs trailing.", tell="Burning trails mark her path for a few seconds.",
              vfx="Burning trail ribbons off each wing tip.", sfx="Wing beat and flame loop.", cam="Owner: FOV +8.")
    seq(a, (0, FLY), (0.5, P(FLY, bA(0, 125, 15, tw=-10), legs(y=0.1, rx=-48, rfree=(-8, 4, -15, -40), lfree=(-3, 4, -10, -40)))))

    a = c.new("Ability 3", "Golden_Apples", 1.1, phases=(0.45, 0.7),
              desc="Bows gently forward with the hands cupped, and lets three apples roll out one after another.",
              tell="Apples are for allies only; enemies can stand on them to deny them.",
              vfx="Three golden apples with silver-blue shine drop and bounce softly.", sfx="Three soft bell tones.")
    cup = lambda tx, hx: P(T(tx, 0, 0), H(-10, 0, 0), bD(-0.25, -0.2, 0.9, 90, 50, (hx, 0, 0)), stand(y=-0.15, w=0.1))
    seq(a, (0, BB), (0.35, cup(-5, 0)), (0.45, cup(-20, -20)), (0.55, cup(-22, 0)), (0.65, cup(-20, -20)), (0.75, cup(-15, 0)),
        (1.1, BB))
    a.m(0.45, "Release", "VFX_Apple_1").m(0.55, "VFX_Apple_2").m(0.65, "VFX_Apple_3")

    a = c.new("Ability 4", "Phoenix_Dive", 2.0, phases=(0.4, 0.8),
              desc="Crouch and leap, flip head-down with the wings swept back and dive into the ground (vanishes at "
                   "0.65 s as the pillar erupts there), then rises again up to 20 studs away: up out of a crouch "
                   "with the wings flung open.",
              tell="The leap and head-down dive mark the pillar spot; the rise is announced by a ring of embers at the "
                   "exit point 0.4 s before she appears.",
              vfx="Fiery dive streak; a pillar of gold-red fire with silver-blue edges at the dive point; ember ring "
                  "and a burst at the rise point.", sfx="Diving shriek; whump of the pillar; crackling rise.",
              cam="Owner: camera follows to the rise point.")
    seq(a, (0, BB), (0.2, P(T(-20, 0, 0), H(10, 0, 0), bD(0.8, 0.6, -0.3, 20), legs(y=-0.8, w=0.15)), "In"),
        (0.4, P(T(5, 0, 0), H(-30, 0, 0), bA(150, 20, 20), air(y=1.6, rx=40, r=(60, 5, -90, -30), l=(60, 5, -90, -30))), "In"),
        (0.62, P(T(-5, 0, 0), H(30, 0, 0), bD(0.15, 1, 0.1, 5), legs(y=0.4, rx=-150, rfree=(-5, 3, -5, -40), lfree=(-5, 3, -5, -40))), "Constant"),
        (1.3, P(T(-30, 0, 0), H(-10, 0, 0), bD(-0.2, -0.3, 0.8, 120, 50), legs(y=-1.0, w=0.2)), "Out"),
        (1.5, P(T(15, 0, 0), H(30, 0, 0), bD(1, 0.7, 0.1, 10, 0, (-20, 0, 0)), stand(y=0.3, w=0.12)), "Out"),
        (2.0, BB))
    a.m(0.4, "Release").m(0.62, "HitStart", "VFX_Vanish", "VFX_Pillar", "IFrameStart").m(0.8, "HitEnd").m(0.9, "VFX_RiseRing").m(1.3, "IFrameEnd", "VFX_Rise")
    return c


def build():
    return [rumpelstiltskin(), frog_prince(), cinderella(), momotaro(), john_henry(), firebird()]
