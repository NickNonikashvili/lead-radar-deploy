"""Fable constellations, Chronicle Pages I-VI: The Tortoise, Icarus, The Big Bad Wolf, The Monkey King,
The Boy Who Cried Wolf, Baba Yaga.  Run through const_fable_build.py."""
from const_fable_lib import *

STANCE = dict(mask="upper", priority="Action2", loop=True, kind="Stance")


# ================================================================================================ THE TORTOISE
def tortoise():
    c = Constellation(
        "The Tortoise", "The One Who Won Slowly", "Unstoppable tank",
        "Low, broad and unhurried. Shoulders hunched up around a drawn-in head like a shell rim, forearms held "
        "across the chest as a guard, weight sunk into wide planted feet. Every move is slow to start and impossible "
        "to stop: long, smooth ease-in/ease-out curves, no snaps. Storybook touch: a smug, patient finger-wag.",
        [("Passive", "Slow and Steady: can't sprint; slows never affect you; walking never costs stamina. "
                     "(No action: locomotion only. Use the Stance overlay on the walk.)"),
         ("Ability 1", "Shell: withdraw for 3 s, immune to frontal damage; heavy hits spin you away like a puck."),
         ("Ability 2", "Finish Line: mark a spot within 60 studs; after 5 s you are there. Everyone sees the mark."),
         ("Ability 3", "Patience: each second you don't attack (up to 10) adds 8% to your next hit."),
         ("Ability 4", "Overconfidence: curse a sprinting enemy; the faster they move, the harder they stumble.")],
        "Ignore him. He can't chase you. Camp his Finish Line mark.",
        weapon_note="`none` (powers are gestures; the class weapon stays holstered or in the off hand).",
        counter_notes="Finish_Line_Arrive has no i-frames and a 0.95 s recovery, so a player camping the mark gets "
                      "a free punish. Shell only guards the front: the pose tucks his head and arms forward, so the "
                      "exposed back clearly reads as the open side.")
    TB = P(T(-8, 0, 0), H(6, 0, 0), bA(15, 18, 25), stand(y=-0.2, w=0.25))
    guard = lambda up=-0.3, el=95: bD(0.25, up, 0.9, el, 40)

    a = c.new("Style", "Style_Stance", 3.2, **STANCE,
              desc="Hunched shell-guard idle overlay: shoulders up around a drawn-in head, forearms across the chest, "
                   "slow heavy breathing (one breath per loop).",
              vfx="Faint silver-blue hex pattern glints across the back on the inhale.", sfx="Slow, deep breath.")
    seq(a, (0, P(T(-14, 0, 0), H(10, 0, 0), guard()), "InOut"),
        (1.6, P(T(-10, 0, 2), H(7, 0, -2), guard(-0.2, 88)), "InOut"))

    a = c.new("Style", "Style_Flourish", 2.2, phases=(0.45, 1.7),
              desc="Smug taunt: raises one finger and wags it slowly three times ('slow and steady'), then thumps his "
                   "chest and gives one slow, heavy nod.",
              vfx="Paper hare silhouette flickers past and fades.", sfx="Wooden tock on each wag; chest thump.")
    wag = lambda tw, hz: P(T(-4, 10, 0), H(5, -10, hz), rD(0.25, 0.1, 0.7, 110, tw), lA(10, 15, 30),
                           stand(y=-0.15, w=0.25))
    seq(a, (0, TB), (0.45, wag(5, 0), "InOut"), (0.75, wag(-25, 8)), (1.05, wag(30, -8)), (1.35, wag(-20, 6)),
        (1.7, P(T(4, 0, 0), H(-14, 0, 0), chest("L"), rA(10, 15, 20), stand(y=-0.25, w=0.25)), "Out"),
        (2.2, TB))
    a.m(0.75, "SFX_Tock").m(1.05, "SFX_Tock").m(1.35, "SFX_Tock").m(1.7, "SFX_ChestThump")

    SHELL = P(T(-38, 0, 0), H(-25, 0, 0), bD(0.2, 0.2, 1, 140, 35), legs(y=-1.0, w=0.35, rx=-10))
    a = c.new("Ability 1", "Shell", 3.4, phases=(0.2, 3.1),
              desc="Snaps down into a shell crouch: torso folded forward, head ducked, forearms locked over the face, "
                   "knees deep. Holds 3 s with a slow breath; opens back up at 3.1 s.",
              tell="Front-only guard. The back is turned up and visibly unshelled; flank him or walk away. "
                   "The shell glow on the front fades 0.15 s before he opens.",
              vfx="Silver-blue paper shell plates fold over the front arc at VFX_ShellClose and unfold at VFX_ShellOpen. "
                  "Heavy hits: ink-scratch sparks, then the physics puck-spin (code-driven; keep this pose during the spin).",
              sfx="Hollow wooden clack on close; dull 'tunk' when hits land on the shell.",
              cam="Owner: slight pull-back (+2 studs) while shelled.")
    seq(a, (0, TB, "Out"), (0.2, SHELL), (1.7, add(SHELL, P(T(3, 0, 0), legs(y=-0.95, w=0.35, rx=-10))), "InOut"),
        (3.1, SHELL, "InOut"), (3.4, TB))
    a.m(0.2, "Release", "VFX_ShellClose", "SFX_ShellClack").m(2.95, "VFX_ShellFade").m(3.1, "VFX_ShellOpen")

    a = c.new("Ability 2", "Finish_Line_Mark", 1.2, phases=(0.35, 0.5),
              desc="Points at the destination, then chalks a line across the ground with a slow downward sweep of the arm.",
              tell="Everyone sees the painted finish line and its 5 s chalk countdown. Camp it.",
              vfx="Silver-blue chalk stripe with a fluttering paper ribbon at the target spot; 5 s countdown ticks drawn "
                  "as storybook page corners.", sfx="Chalk scrape; a starter's whistle at Release.")
    seq(a, (0, TB),
        (0.35, P(T(-5, 15, 0), H(-10, 5, 0), point("R", 0.1, 0.2), lA(5, 20, 30), legs(y=-0.25, w=0.25, rf=0.3)), "In"),
        (0.5, P(T(-14, -5, 0), H(-14, 0, 0), rD(-0.2, -0.5, 0.8, 10), lA(5, 20, 30), legs(y=-0.35, w=0.25, rf=0.3)), "Out"),
        (0.8, P(T(-8, 0, 0), H(-4, 0, 0), rA(25, 15, 25), lA(10, 18, 28), legs(y=-0.25, w=0.25, rf=0.15))),
        (1.2, TB))
    a.m(0.5, "Release", "VFX_FinishMark", "SFX_Whistle")

    TAPE = P(T(14, 0, 0), H(12, 0, 0), bA(-55, 30, 10), legs(y=-0.1, rf=0.5, lf=-0.4))
    a = c.new("Ability 2", "Finish_Line_Arrive", 1.1, phases=(0.0, 0.15),
              desc="Plays the instant he appears on the mark: chest out breasting the tape, arms flung back, "
                   "then a slow, proud settle.",
              tell="No i-frames on arrival; 0.95 s of recovery after the tape breaks is the punish window for campers.",
              vfx="Paper confetti burst and a snapping silver ribbon at VFX_Arrive; the chalk line erases itself.",
              sfx="Ribbon snap; muted crowd 'ooh' from a storybook audience.")
    seq(a, (0, add(TAPE, P(T(-6, 0, 0))), "Out"), (0.15, TAPE, "InOut"),
        (0.55, P(T(4, 0, 0), H(-6, 0, 0), bA(-10, 20, 20), stand(y=-0.25, w=0.25)), "InOut"), (1.1, TB))
    a.m(0.0, "Release", "VFX_Arrive", "SFX_RibbonSnap")

    a = c.new("Ability 3", "Patience", 1.3, phases=(0.4, 0.5),
              desc="A long inhale with palms rising, then a slow exhale: hands fold over the belly, head bows, eyes close.",
              tell="Silver rings stack on his back, one per second (max 10). A full stack is visible from range: "
                   "respect his next hit or bait it out.",
              vfx="Ring counter on the shell; at 10 rings a soft silver-blue halo.", sfx="Deep exhale; a page-turn per ring.")
    seq(a, (0, TB), (0.4, P(T(6, 0, 0), H(8, 0, 0), bD(0.4, -0.6, 0.6, 60), stand(y=-0.1, w=0.25)), "InOut"),
        (0.9, P(T(-6, 0, 0), H(-16, 0, 0), bD(-0.1, -0.8, 0.6, 70, 40), stand(y=-0.3, w=0.25)), "InOut"),
        (1.3, P(T(-8, 0, 0), H(0, 0, 0), bA(15, 18, 25), stand(y=-0.2, w=0.25))))
    a.m(0.5, "Release", "VFX_PatienceRing")

    a = c.new("Ability 4", "Overconfidence", 1.0, mask="upper", phases=(0.3, 0.42),
              desc="Upper-body cast (he keeps walking): fist on hip, points at the sprinter, then flicks the wrist down "
                   "as if yanking a tripwire, and leans back in a slow chuckle.",
              tell="The pointing arm and a visible silver thread to the target 0.3 s before it lands. Stop sprinting "
                   "and it does almost nothing.",
              vfx="Thin silver-blue thread from fingertip to the target's ankles; snaps taut at Release.",
              sfx="Plucked string; tortoise chuckle.")
    OB = upper(TB)
    seq(a, (0, OB), (0.3, P(T(-4, 10, 0), H(0, 10, 0), point("R", 0.15, 0.1, (-15, 0, 0)), hiphand("L")), "In"),
        (0.42, P(T(4, 5, 0), H(8, 10, 6), rD(0.15, -0.2, 0.9, 60, 0, (40, 0, 0)), hiphand("L")), "Out"),
        (0.7, P(T(6, 5, 0), H(4, 8, -5), rD(0.2, -0.4, 0.6, 50), hiphand("L"))), (1.0, OB))
    a.m(0.3, "VFX_CurseThread").m(0.42, "Release", "SFX_Pluck")
    return c


# ================================================================================================ ICARUS
def icarus():
    c = Constellation(
        "Icarus", "The One Who Flew Too High", "Aerial striker",
        "Light, upward and proud. Weight on the balls of the feet, chest lifted, chin up toward the sun, arms "
        "carried a little behind like folded wings. Big rising arcs that hang at the top (storybook float), then "
        "committed straight-line drops. The arms ARE the wings: wax-feather wing meshes ride the forearms.",
        [("Passive", "Wings of Wax: glide; height above the target adds damage (1% per 10 studs, max 30%); in daylight "
                     "above a ceiling height the wings melt and you fall."),
         ("Ability 1", "Ascend: launch straight up 80 studs."),
         ("Ability 2", "Sun Dive: dive-bomb from the air; damage scales with real fall speed."),
         ("Ability 3", "Feather Storm: shed a cone of burning feathers that drift with the wind."),
         ("Ability 4", "Daedalus' Warning: for 5 s, see an enemy's predicted path.")],
        "Fight him under roofs. Sun Dive commits him to a straight line; sidestep at the last moment and punish the landing.",
        weapon_note="`none`: wax-feather wing meshes attach along both forearms (accessory, not a weapon prop).",
        model_notes="Wings are an accessory on the player rig. No creature model.",
        counter_notes="Sun_Dive locks the line at Release (0.4 s fold-and-look-down tell). Sun_Dive_Land holds him "
                      "on one knee for 0.8 s with no i-frames: the honest punish window.")
    IB = P(T(-5, 0, 0), H(4, 0, 0), bA(-20, 30, 20), stand(y=0.0, w=0.12))
    HOVER = P(T(0, 0, 0), H(5, 0, 0), bD(0.9, 0.3, 0.1, 20), air(y=1.2, r=(20, 8, -40, -20), l=(10, 8, -30, -20)))

    a = c.new("Style", "Style_Stance", 2.4, **STANCE,
              desc="Proud upright overlay: chest lifted, chin up, arms held low behind like folded wings that give a "
                   "small restless flutter every loop.", vfx="Wax drips glint on the wing tips.", sfx="Soft feather rustle.")
    seq(a, (0, P(T(-6, 0, 0), H(6, 0, 0), bA(-30, 35, 25, hand=(10, 0, 0)))),
        (0.6, P(T(-5, 0, 0), H(7, 0, 0), bA(-28, 42, 22, hand=(15, 0, 0)))),
        (1.2, P(T(-3, 0, 0), H(9, 0, 0), bA(-25, 38, 25, hand=(5, 0, 0)))))

    a = c.new("Style", "Style_Flourish", 1.8, phases=(0.35, 1.35),
              desc="Springs into a hop with wings swept up into a V toward the sun, hangs at the top, and lands with "
                   "the wings swept back.", vfx="Wings flare silver-blue at the apex; a few feathers drift down.",
              sfx="Big wing beat; light landing.")
    seq(a, (0, IB), (0.35, P(T(-25, 0, 0), H(5, 0, 0), bA(-50, 25, 10), legs(y=-0.7, w=0.15)), "In"),
        (0.65, P(T(8, 0, 0), H(30, 0, 0), bD(0.5, 1, 0.1, 10), air(y=1.2, r=(10, 5, -20, -30), l=(5, 5, -15, -30))), "Out"),
        (1.0, P(T(10, 0, 0), H(28, 0, 0), bD(0.9, 0.6, 0.1, 15), air(y=1.4, r=(15, 5, -30, -30), l=(10, 5, -25, -30))), "In"),
        (1.35, P(T(-15, 0, 0), H(0, 0, 0), bA(-40, 50, 15), legs(y=-0.5, w=0.15)), "Out"), (1.8, IB))
    a.m(0.65, "VFX_WingFlare").m(1.35, "Footstep")

    G0 = P(legs(y=0, rx=-65, rfree=(-5, 4, -10, -30), lfree=(-5, 4, -15, -30)), T(10, 0, 0), H(45, 0, 0),
           bA(0, 85, 10, tw=-10))
    a = c.new("Passive", "Passive_Glide", 1.6, loop=True,
              desc="Glide loop: body laid out horizontal (root pitched forward), wings spread wide with a slow lift-and-"
                   "settle, legs trailing, head up to see the target.",
              tell="Readable silhouette from below; in daylight a wax-drip warning starts 1 s before the melt height.",
              vfx="Silver-blue feather trail; wax-drip particles when near the ceiling height.", sfx="Wind rush loop.",
              cam="Owner: FOV +6 while gliding.")
    seq(a, (0, G0), (0.8, P(legs(y=0.15, rx=-62, rfree=(-8, 4, -18, -30), lfree=(-3, 4, -8, -30)), T(8, 0, 0),
                            H(44, 0, 0), bA(5, 95, 8, tw=-12))))
    a.m(0.0, "VFX_GlideTrail")

    a = c.new("Passive", "Passive_Wax_Melt", 1.4, phases=(0.0, 0.2),
              desc="Wings fail mid-glide: a jerk as the body tips upright, a look at the melting wings, then two big "
                   "windmilling flails into a falling pose. Hand off to the core fall / landing roll.",
              tell="Daylight wax-drip warning (code, 1 s) before this plays.",
              vfx="Wings slump and drip into silver wax ribbons that tear away like wet paper.",
              sfx="Hiss, then a falling whistle.", cam="Owner: small shake at 0.2 s.")
    seq(a, (0, G0, "Out"), (0.2, P(legs(y=0.2, rx=-30, rfree=(10, 5, -30, -20), lfree=(0, 5, -20, -20)), T(5, 0, 0),
                                   H(20, 40, 0), bD(0.8, 0.8, -0.1, 30)), "InOut"),
        (0.6, P(air(y=0.3, rx=-5, r=(50, 10, -80, -10), l=(-10, 10, -30, -10)), T(8, 0, 0), H(15, -10, 0),
                rA(170, 40, 30), lA(60, 60, 20))),
        (1.0, P(air(y=0.3, rx=0, r=(-10, 10, -30, -10), l=(50, 10, -80, -10)), T(6, 0, 0), H(10, 10, 0),
                rA(60, 60, 20), lA(170, 40, 30))),
        (1.4, P(air(y=0.2, r=(25, 10, -40, -10), l=(15, 10, -30, -10)), T(10, 0, 0), H(10, 0, 0), bD(0.7, 0.8, 0, 25))))
    a.m(0.0, "SFX_WaxHiss").m(0.15, "VFX_WaxMelt")

    a = c.new("Ability 1", "Ascend", 1.0, phases=(0.25, 0.4),
              desc="Deep crouch with wings swept down and back, then a straight-up launch: arms drive overhead, legs "
                   "together and pointed. Wings flare open at the top into a hover.",
              tell="0.25 s crouch with wings pulled low; a silver updraft column appears at his feet.",
              vfx="Updraft column of paper feathers; light streak below him.", sfx="Wing crack at Release; rising whoosh.",
              cam="Owner: camera lags upward 0.15 s then catches up.")
    seq(a, (0, IB), (0.25, P(T(-20, 0, 0), H(10, 0, 0), bA(-45, 20, 10), legs(y=-0.8, w=0.2)), "In"),
        (0.4, P(T(10, 0, 0), H(25, 0, 0), bD(0.15, 1, 0, 5), air(y=1.5, r=(0, 2, 0, -40), l=(0, 2, 0, -40))), "Out"),
        (0.7, P(T(5, 0, 0), H(15, 0, 0), bD(0.9, 0.5, 0.1, 15), air(y=1.4, r=(10, 5, -20, -30), l=(5, 5, -15, -30)))),
        (1.0, HOVER))
    a.m(0.28, "VFX_Updraft").m(0.3, "Release", "SFX_WingBeat")

    DIVE = P(legs(y=0.5, rx=-120, rfree=(-5, 3, -5, -40), lfree=(-5, 3, -5, -40)), T(-5, 0, 0), H(35, 0, 0),
             bD(0.15, 1, 0.1, 5))
    a = c.new("Ability 2", "Sun_Dive", 0.9, phases=(0.4, 0.45),
              desc="Airborne start. Folds the wings up and back, tucks the knees and looks down at the target "
                   "(0.4 s), then snaps into a head-first dive with arms spearing ahead. The final pose holds until "
                   "ground contact, then Sun_Dive_Land plays.",
              tell="The fold-and-look-down is the commit. From Release the line is locked: sidestep late.",
              vfx="Sun-flare trail of silver-blue light along the locked line; a ground ring at the projected impact.",
              sfx="Inhale on the fold; rising scream of wind from Release.", cam="Owner: FOV +10 during the dive.")
    seq(a, (0, HOVER), (0.4, P(air(y=1.3, rx=20, r=(50, 5, -100, -20), l=(50, 5, -100, -20)), T(0, 0, 0),
                               H(-30, 0, 0), bA(150, 20, 40)), "In"),
        (0.55, DIVE, "Out"), (0.9, add(DIVE, P(H(5, 0, 0), legs(y=0.5, rx=-125, rfree=(-5, 2, 0, -45), lfree=(-5, 2, 0, -45))))))
    a.m(0.4, "Release", "VFX_SunTrail", "VFX_ImpactRing").m(0.45, "SFX_DiveWind")

    KNEEL = P(legs(y=-1.0, rf=0.7, lf=-0.9, ll=0.1), T(-35, 0, 0), H(-20, 0, 0), bD(0.3, -1, 0.4, 10))
    a = c.new("Ability 2", "Sun_Dive_Land", 1.2, phases=(0.0, 0.12),
              desc="Impact: lands on one knee with both fists driven into the ground, compresses, and stays down "
                   "before pushing off the knee to stand.",
              tell="Honest landing recovery: 0.12-0.9 s on one knee, no i-frames, no cancel. Punish it.",
              vfx="Burst of silver-blue light and torn paper feathers in a ring; ink-scorch crater decal (no blood).",
              sfx="Heavy thud with a bright bell overtone.", cam="Owner and nearby: shake scaled by fall speed.")
    seq(a, (0, KNEEL, "Out"), (0.12, add(KNEEL, P(T(-5, 0, 0), legs(y=-1.1, rf=0.7, lf=-0.9, ll=0.1)))),
        (0.75, P(legs(y=-0.95, rf=0.7, lf=-0.9, ll=0.1), T(-28, 0, 0), H(0, 0, 0), rD(0.2, -0.6, 0.6, 50),
                 lD(0.3, -0.8, 0.3, 30)), "InOut"),
        (1.2, IB))
    a.m(0.0, "HitStart", "VFX_SunImpact", "SFX_Impact").m(0.12, "HitEnd")

    IU = upper(IB)
    a = c.new("Ability 3", "Feather_Storm", 0.9, mask="upper", phases=(0.3, 0.5),
              desc="Upper-body (works gliding or grounded): wings drawn back and up with the chest out, then one huge "
                   "forward beat that crosses in front, shedding the cone.",
              tell="Wings drawn back for 0.3 s; the cone fans out from where his chest faces.",
              vfx="Cone of burning silver-edged paper feathers that drift with the wind.", sfx="Whump of a wing beat; "
              "crackle of burning paper.")
    seq(a, (0, IU), (0.3, P(T(8, 0, 0), H(5, 0, 0), bD(0.8, 0.5, -0.6, 20)), "In"),
        (0.38, P(T(-15, 0, 0), H(0, 0, 0), bD(0.5, 0.1, 1, 15)), "Out"),
        (0.5, P(T(-18, 0, 0), H(-3, 0, 0), bD(-0.3, -0.1, 1, 20))), (0.9, IU))
    a.m(0.38, "Release", "VFX_FeatherCone", "SFX_WingBeat")

    a = c.new("Ability 4", "Daedalus_Warning", 1.0, mask="upper", phases=(0.35, 0.45),
              desc="Shades his eyes and scans the field, then draws two fingers from his eyes to the target "
                   "('I see you').", tell="Hand-to-brow scan; the target gets a faint silver path line they can see too.",
              vfx="Dotted silver-blue predicted-path line, like a map route in a storybook.",
              sfx="Father's whisper; parchment unrolling.")
    seq(a, (0, IU), (0.35, P(T(-3, 0, 0), H(5, 12, 0), brow("L"), rA(10, 20, 30)), "InOut"),
        (0.45, P(T(-5, 0, 0), H(0, 0, 0), brow("L"), point("R", 0.2, 0.1)), "Out"),
        (0.7, P(T(-5, 0, 0), H(0, 0, 0), lA(10, 20, 30), point("R", 0.15, 0.1))), (1.0, IU))
    a.m(0.45, "Release", "VFX_PredictedPath")
    return c


# ================================================================================================ THE BIG BAD WOLF
def big_bad_wolf():
    c = Constellation(
        "The Big Bad Wolf", "What Big Teeth", "Predator, disguise, execution",
        "A stalking predator: torso pitched forward, head up and level like a wolf's, arms hanging forward with "
        "curled claw hands, knees bent and springy. Slow sniffing head moves, then explosive full-body lunges. "
        "Theatrical villain beats: the howl, the belly pat.",
        [("Passive", "Grandmother's Clothes: after 8 s out of combat, enemies see a random neutral Stray with no name "
                     "tag. Attacking reveals you."),
         ("Ability 1", "Huff and Puff: a breath blast that breaks weak walls, shatters shields and knocks back."),
         ("Ability 2", "Pounce: leap onto a target and pin them for 1 s."),
         ("Ability 3", "What Big Eyes: for 3 s, see every wounded player within 100 studs through walls."),
         ("Ability 4", "Swallow Whole: a grab that instantly finishes a target below 15% health.")],
        "Stay healthy and stay near stone. Swallow Whole is a grab: attack into it.",
        weapon_note="`none` (claws are hand poses).",
        model_notes="Grandmother's Clothes swaps the model enemies see to a random neutral Stray (client-side). "
                    "Passive_Reveal is the transformation back. No creature model: wolf ears, muzzle and tail are "
                    "silver-blue VFX shapes on the player rig during Swallow Whole.",
        counter_notes="Swallow_Whole opens its 'jaws' (one arm high, one low) for 0.35 s before the grab window "
                      "(HitStart 0.4): any attack in that time beats it. Huff_And_Puff inhales for 0.55 s.")
    WB = P(T(-18, 0, 0), H(14, 0, 0), bA(25, 15, 35, hand=(30, 0, 0)), stand(y=-0.3, w=0.25))

    a = c.new("Style", "Style_Stance", 2.8, **STANCE,
              desc="Hunched predator overlay: forward-pitched chest, wolf-level head, clawed hands hanging forward; "
                   "sniffs left, then right.", sfx="Low sniffs and a breathy growl.")
    seq(a, (0, P(T(-20, 0, 0), H(16, 0, 0), bA(28, 18, 40, hand=(35, 0, 0)))),
        (0.9, P(T(-19, 5, 0), H(22, 15, 0), bA(26, 18, 42, hand=(40, 0, 0)))),
        (1.9, P(T(-18, -5, 0), H(18, -15, 0), bA(30, 18, 38, hand=(30, 0, 0)))))

    a = c.new("Style", "Style_Flourish", 2.2, phases=(0.5, 1.75),
              desc="'What big teeth': clawed hands frame a grin with a head tilt, arms spread wide and low, then a "
                   "full back-arched howl.", vfx="Silver moon disc flares behind him during the howl.", sfx="Howl.")
    seq(a, (0, WB), (0.5, P(T(-10, 0, 0), H(5, 0, 10), bD(0.7, 0.2, 0.5, 120, 30, (40, 0, 0)), stand(y=-0.25, w=0.25))),
        (0.9, P(T(-25, 0, 0), H(10, 0, 0), bD(1, 0.1, 0.4, 30, 0, (40, 0, 0)), stand(y=-0.4, w=0.3)), "In"),
        (1.3, P(T(18, 0, 0), H(45, 0, 0), bA(-30, 20, 20, hand=(20, 0, 0)), stand(y=-0.1, w=0.25)), "Out"),
        (1.75, P(T(15, 0, 0), H(42, 0, 0), bA(-25, 22, 20, hand=(20, 0, 0)), stand(y=-0.12, w=0.25))), (2.2, WB))
    a.m(1.3, "SFX_Howl", "VFX_Moon")

    a = c.new("Passive", "Passive_Reveal", 0.8, phases=(0.25, 0.3),
              desc="Transformation back from the disguise: hunched with arms clutching a shawl over the shoulders, "
                   "then flings the arms wide and up as the disguise tears away, and drops into the hunting pose. "
                   "Plays when the disguise is dropped; when an attack breaks it, code fires VFX_Transform instantly "
                   "and plays this after the attack.",
              tell="The tear is loud and bright: nobody is ambushed twice by the same 'Stray'.",
              vfx="Grandmother's shawl and bonnet tear into paper scraps; the Stray look peels off like a page.",
              sfx="Cloth rip and a snarl.")
    seq(a, (0, P(T(-25, 0, 0), H(-10, 0, 0), bD(-0.6, 0.2, 0.7, 120, 40), stand(y=-0.35, w=0.2)), "In"),
        (0.25, P(T(10, 0, 0), H(15, 0, 0), bD(1, 0.5, 0.2, 15, 0, (40, 0, 0)), stand(y=-0.1, w=0.35)), "Out"),
        (0.5, add(WB, P(T(-4, 0, 0)))), (0.8, WB))
    a.m(0.25, "VFX_Transform", "SFX_Snarl")

    a = c.new("Ability 1", "Huff_And_Puff", 1.4, phases=(0.55, 0.95),
              desc="Huge inhale: chest swells, leans back and rises on the toes with arms spread. Then blows: body "
                   "pitches forward into a wide braced stance with arms thrown back while the breath cone is live.",
              tell="0.55 s inhale with swelling chest and visible cold-air intake. Get behind stone.",
              vfx="Silver-blue breath cone with paper straw and sticks whirling in it; breakable walls splinter into "
                  "paper.", sfx="Long inhale; roaring gust.", cam="Targets hit: short shake.")
    seq(a, (0, WB), (0.55, P(T(22, 0, 0), H(20, 0, 0), bD(1, 0.3, -0.4, 20), stand(y=0.1, w=0.35)), "In"),
        (0.62, P(T(-30, 0, 0), H(12, 0, 0), bA(-60, 30, 10), legs(y=-0.45, w=0.4, rf=0.4, lf=-0.4)), "Out"),
        (0.95, P(T(-34, 0, 0), H(14, 0, 0), bA(-62, 32, 12), legs(y=-0.5, w=0.4, rf=0.4, lf=-0.4))), (1.4, WB))
    a.m(0.05, "SFX_Inhale").m(0.6, "HitStart", "Release", "VFX_Breath").m(0.95, "HitEnd")

    a = c.new("Ability 2", "Pounce", 1.8, phases=(0.32, 0.72),
              desc="Coils low, leaps with claws spread, lands kneeling over the target pressing them down for the "
                   "1 s pin, then hops back off.",
              tell="0.32 s coil with the root dipped and head locked on. The wolf is committed for the whole pin.",
              vfx="Silver-blue paper seal stamps under the pinned target at VFX_PinSeal.", sfx="Snarl; heavy landing.",
              cam="Target: short shake on land.")
    seq(a, (0, WB), (0.32, P(T(-25, 0, 0), H(20, 0, 0), bA(-40, 25, 30, hand=(20, 0, 0)), legs(y=-1.0, w=0.3, rx=-15)), "In"),
        (0.5, P(T(-10, 0, 0), H(25, 0, 0), bD(0.4, 0.2, 1, 20, 0, (40, 0, 0)),
                air(y=1.6, rx=-30, r=(-10, 5, -20, -30), l=(-20, 5, -30, -30))), "Out"),
        (0.65, P(T(-40, 0, 0), H(15, 0, 0), bD(0.3, -0.7, 0.7, 15, 0, (-40, 0, 0)),
                 legs(y=-1.0, w=0.45, rf=0.5, lf=-0.6, ll=0.1)), "Out"),
        (1.1, P(T(-36, 0, 0), H(16, 0, 0), bD(0.3, -0.75, 0.65, 20, 0, (-35, 0, 0)),
                legs(y=-1.05, w=0.45, rf=0.5, lf=-0.6, ll=0.1))),
        (1.55, P(T(-20, 0, 0), H(12, 0, 0), bA(10, 20, 30), air(y=0.4, r=(30, 8, -60, -20), l=(20, 8, -50, -20)))),
        (1.8, WB))
    a.m(0.32, "Release").m(0.62, "HitStart", "VFX_PinSeal", "SFX_Land").m(0.72, "HitEnd")

    WU = upper(WB)
    a = c.new("Ability 3", "What_Big_Eyes", 0.8, mask="upper", phases=(0.25, 0.3),
              desc="Upper-body: clawed hands frame the eyes, then the head sweeps right and left.",
              vfx="Eyes flare silver-blue; wounded players get a through-wall ink outline.", sfx="Low sniff, heartbeat.")
    seq(a, (0, WU), (0.25, P(T(-8, 0, 0), H(5, 0, 0), bD(-0.6, 0.3, 1, 70, 20, (20, 0, 0)))),
        (0.45, P(T(-8, -10, 0), H(5, -25, 0), bD(-0.6, 0.3, 1, 70, 20, (20, 0, 0)))),
        (0.6, P(T(-8, 10, 0), H(5, 25, 0), bD(-0.6, 0.3, 1, 70, 20, (20, 0, 0)))), (0.8, WU))
    a.m(0.3, "Release", "VFX_EyesGlow")

    SNAP = P(T(-25, 0, 0), H(10, 0, 0), rD(0, 0.1, 1, 20, 0, (60, 0, 0)), lD(0, -0.05, 1, 20, 0, (-30, 0, 0)),
             legs(y=-0.5, w=0.3, rf=0.6, lf=-0.5))
    a = c.new("Ability 4", "Swallow_Whole", 1.3, phases=(0.35, 0.55),
              desc="Grab. Rears back with the arms opened like huge jaws (one high, one low), snaps them shut forward "
                   "in a lunge, and on a whiff stumbles forward and slowly regathers.",
              tell="Jaws-open pose for 0.35 s: it's a grab, so attack into it. A whiff costs him 0.75 s.",
              vfx="Silver-blue wolf-muzzle shape traces the arms; jaws snap shut at HitStart.",
              sfx="Growl rising into a snap.")
    seq(a, (0, WB), (0.35, P(T(10, 0, 0), H(15, 0, 0), rD(0.2, 1, 0.5, 30, 0, (40, 0, 0)), lD(0.2, -0.6, 0.8, 20, 0, (-30, 0, 0)),
                             stand(y=-0.35, w=0.3)), "In"),
        (0.45, SNAP, "Out"), (0.75, P(T(-35, 0, 0), H(0, 0, 0), bD(0.1, -0.3, 1, 30), legs(y=-0.55, w=0.3, rf=0.6, lf=-0.5))),
        (1.3, WB))
    a.m(0.4, "HitStart").m(0.55, "HitEnd")

    a = c.new("Ability 4", "Swallow_Whole_Execute", 1.8, phases=(0.0, 1.2),
              desc="On a successful grab below 15%: lifts the target overhead, tips the head back, gulps, and pats "
                   "the belly with a contented head tilt.",
              vfx="No gore: the target folds into a paper silhouette and slides into the wolf's shadow; an ink "
                  "'The End' flourish curls off his hand.", sfx="Gulp; satisfied sigh.",
              cam="Execution cam for the wolf: slow orbit 20 degrees, 1.2 s.")
    seq(a, (0, SNAP), (0.5, P(T(15, 0, 0), H(30, 0, 0), bD(0.3, 1, 0.3, 30), stand(y=-0.3, w=0.35))),
        (0.9, P(T(-15, 0, 0), H(-10, 0, 0), bD(0.1, 0.1, 1, 110, 30), stand(y=-0.4, w=0.35)), "Out"),
        (1.2, P(T(5, 0, 0), H(5, 0, 10), chest("L"), rA(10, 20, 25), stand(y=-0.3, w=0.3))), (1.8, WB))
    a.m(0.9, "HitStart", "VFX_PaperFold", "SFX_Gulp").m(0.95, "HitEnd")
    return c


# ================================================================================================ THE MONKEY KING
def monkey_king():
    c = Constellation(
        "The Monkey King", "Great Sage Equal to Heaven", "Acrobatic staff fighter",
        "Never still. Springy crouch, weight on the balls of the feet, staff planted or twirling, one hand shading "
        "the eyes in the classic scouting pose. Big acrobatic arcs (flips, vaults, leaps) with a cheeky laugh on "
        "the landing. The staff is the Ruyi Jingu Bang: it grows through VFX, so the prop stays standard length.",
        [("Passive", "Seventy-Two Transformations: after a perfect sidestep, become a small animal for 2 s (tiny hitbox, very fast)."),
         ("Ability 1", "Ruyi Staff: the staff extends to 40 studs for a sweeping strike, or plants to pole-vault across gaps."),
         ("Ability 2", "Hair Clones: pluck hairs into 3 clones that copy your last attack. They die in one hit."),
         ("Ability 3", "Somersault Cloud: ride a cloud for 6 s of fast flight."),
         ("Ability 4", "Havoc in Heaven: 5 s of frenzy, faster attacks chaining into a ground slam.")],
        "Clones copy, they don't think: the one that's late is real. Havoc in Heaven ends in a slam; be somewhere else when it lands.",
        weapon_note="`staff`. Staff extension is a VFX scale on the prop.",
        model_notes="Passive_Transform hands over to a small-animal creature model (sparrow or cricket, creatures team) "
                    "at VFX_Transform; Passive_Revert plays as the player rig returns. Hair Clones are copies of the "
                    "player rig replaying the last attack animation with a 0.15 s delay on the real one "
                    "(see counterplay). The cloud is a VFX prop.",
        counter_notes="Clones start the copied attack 0.15 s EARLIER than the real Monkey King (the GDD's 'the one "
                      "that's late is real'). Havoc_In_Heaven_Slam shows its landing ring from 0.0 s and the slam lands "
                      "at 0.7 s after a high, readable leap.")
    MB = P(T(-8, 0, 0), H(6, 0, 0), rA(20, 15, 40), lA(40, 15, 70), legs(y=-0.35, w=0.3, rf=0.25, lf=-0.25))
    MU = upper(MB)

    a = c.new("Style", "Style_Stance", 2.0, weapon="staff", **STANCE,
              desc="Scouting overlay: staff planted upright at his side, the free hand shading the eyes, head darting "
                   "left and right with a little bounce in the shoulders.", sfx="Chattering chuckle now and then.")
    base = lambda hy, tx: P(T(tx, 0, 0), H(5, hy, 0), rA(25, 18, 65), brow("L"))
    seq(a, (0, base(15, -4)), (0.5, base(15, -7)), (1.0, base(-15, -4)), (1.5, base(-15, -7)))

    CRANE = P(T(0, 0, 0), H(5, 0, 0), rD(0.3, 0.1, 1, 10, 0, (-80, 0, 0)), brow("L"),
              legs(y=-0.1, w=0.15, lfree=(85, 8, -95, 20)))
    a = c.new("Style", "Style_Flourish", 1.8, weapon="staff", phases=(0.3, 1.2),
              desc="Twirls the staff overhead (wrist spins in 120-degree keys so Roblox slerp spins the right way), "
                   "then lands in the crane pose: knee up, staff levelled forward, free hand shading the eyes.",
              vfx="Silver-blue ring trail from the staff ends.", sfx="Staff whirr; cheeky laugh.")
    spin = lambda hy: P(T(-5, 0, 0), H(15, 0, 0), rD(0.2, 1, 0.2, 10, 0, (0, hy, 0)), lA(30, 40, 60),
                        legs(y=-0.2, w=0.3))
    seq(a, (0, MB), (0.3, spin(0), "Linear"), (0.45, spin(120), "Linear"), (0.6, spin(240), "Linear"),
        (0.75, spin(360), "Out"), (1.2, P(CRANE, {"RightHand": {"r": [-80, 360, 0]}}), "InOut"),
        (1.8, P(MB, {"RightHand": {"r": [0, 360, 0]}})))
    a.m(0.3, "VFX_StaffTwirl").m(1.2, "SFX_Laugh")

    TUCK = P(legs(y=-1.2, w=0.2), T(-45, 0, 0), bD(0.1, -0.6, 0.8, 90, 30), H(-20, 0, 0))
    a = c.new("Passive", "Passive_Transform", 0.5, weapon="staff", phases=(0.0, 0.3),
              desc="Transformation pose sequence after a perfect sidestep: tucks into a tiny ball, and at "
                   "VFX_Transform the small-animal creature model takes over for 2 s.",
              tell="The puff and the much smaller silhouette are visible; it only triggers from a perfect sidestep.",
              vfx="Puff of silver-blue paper smoke; hair-strand curl.", sfx="Pop and a chirp.")
    seq(a, (0, MB, "Out"), (0.3, TUCK), (0.5, add(TUCK, P(T(-5, 0, 0)))))
    a.m(0.3, "VFX_Transform", "SFX_Pop")

    a = c.new("Passive", "Passive_Revert", 0.6, weapon="staff", phases=(0.0, 0.15),
              desc="Return from animal form: springs up out of the tuck with arms flung wide, lands in the fighting crouch.",
              vfx="Same paper-smoke puff in reverse.", sfx="Pop.")
    seq(a, (0, TUCK, "Out"), (0.25, P(T(5, 0, 0), H(10, 0, 0), bD(1, 0.3, 0.2, 20), air(y=0.6, r=(30, 10, -50, -20),
                                                                                       l=(20, 10, -40, -20)))),
        (0.6, MB))
    a.m(0.0, "VFX_Transform").m(0.45, "Footstep")

    a = c.new("Ability 1", "Ruyi_Staff_Sweep", 1.4, weapon="staff", phases=(0.45, 0.7),
              desc="Coils with the torso wound right and the staff held out to the right, then unwinds into a huge "
                   "flat sweep right-to-left as the staff grows to 40 studs, carrying through past the left shoulder.",
              tell="0.45 s wind-up with the staff glowing and growing at the tip. Jump or duck the flat arc.",
              vfx="Staff scale-up to 40 studs (VFX); gold-edged silver-blue arc trail.", sfx="Rising metallic ring; whoosh.",
              cam="Owner: slight zoom-out during the active window.")
    seq(a, (0, MB), (0.45, P(T(-10, -55, 0), H(0, 30, 0), rA(0, 85, 0, tw=-60), lA(30, 60, 30), legs(y=-0.6, w=0.45)), "In"),
        (0.55, P(T(-10, 20, 0), H(0, -10, 0), rA(0, 88, 0, tw=40), lA(20, 50, 30), legs(y=-0.6, w=0.45)), "Out"),
        (0.7, P(T(-8, 60, 0), H(0, -30, 0), rA(0, 85, 0, tw=110), lA(10, 50, 40), legs(y=-0.5, w=0.45))),
        (1.0, P(T(-8, 30, 0), H(0, -15, 0), rA(10, 50, 20, tw=60), lA(30, 30, 60), legs(y=-0.45, w=0.35))),
        (1.4, MB))
    a.m(0.45, "VFX_StaffExtend").m(0.5, "HitStart", "Release").m(0.7, "HitEnd")

    a = c.new("Ability 1", "Ruyi_Staff_Vault", 1.4, weapon="staff", phases=(0.25, 0.35),
              desc="Plants the staff ahead with a reversed two-hand grip, jackknifes up over it with the legs swung "
                   "high, lets go at the top with arms flung out, and lands in a crouch (physics carries him across).",
              vfx="Staff grows downward into the ground at Release; silver trail off the feet.", sfx="Staff thunk; whoosh.")
    seq(a, (0, MB), (0.25, P(T(-15, 0, 0), H(0, 0, 0), rA(110, 10, 10, hand=(0, 180, 0)), lA(100, 5, 20),
                             legs(y=-0.5, w=0.25, rf=0.5, lf=-0.4)), "Out"),
        (0.6, P(T(-20, 0, 0), H(-10, 0, 0), rA(170, 10, 10, hand=(0, 180, 0)), lA(165, 5, 15),
                air(y=1.8, rx=-20, r=(80, 10, -20, -20), l=(70, 10, -30, -20)))),
        (0.95, P(T(5, 0, 0), H(10, 0, 0), bD(1, 0.4, 0.2, 20, 0, (0, 0, 0)), air(y=1.5, r=(30, 10, -60, -20), l=(40, 10, -70, -20)),
                 {"RightHand": {"r": [0, 180, 0]}}), "In"),
        (1.2, P(T(-15, 0, 0), H(0, 0, 0), rA(20, 15, 40, hand=(0, 180, 0)), lA(40, 15, 70), legs(y=-0.7, w=0.3)), "Out"),
        (1.4, P(MB, {"RightHand": {"r": [0, 180, 0]}})))
    a.m(0.25, "Release", "SFX_StaffPlant").m(1.2, "Footstep")

    a = c.new("Ability 2", "Hair_Clones", 1.0, weapon="staff", mask="upper", phases=(0.4, 0.55),
              desc="Upper-body: plucks a tuft from beside his head, yanks it away, brings it to his lips and blows.",
              tell="The pluck-and-blow is the cast. Afterwards, watch timing: clones swing 0.15 s before he does.",
              vfx="Three hairs spin into silver-blue paper clones that pop into ink smoke when hit.", sfx="Pluck, puff.")
    seq(a, (0, MU), (0.3, P(T(-2, 0, 0), H(-5, 10, 0), head_touch("L"), rA(20, 15, 40)), "In"),
        (0.4, P(T(0, 0, 0), H(0, 0, 0), lD(0.8, 0.5, 0.3, 40), rA(20, 15, 40)), "Out"),
        (0.55, P(T(-12, 0, 0), H(-5, 0, 0), mouth("L"), rA(20, 15, 40)), "Out"),
        (0.65, P(T(-14, 0, 0), H(-2, 0, 0), lD(-0.1, 0.0, 1, 40), rA(20, 15, 40))), (1.0, MU))
    a.m(0.55, "Release", "VFX_HairClones", "SFX_Puff")

    CLOUD = P(legs(y=-0.5, w=0.15, rf=0.6, lf=-0.6), T(-10, 25, 0), rA(-30, 40, 30), lD(1, 0.1, 0.2, 20), H(5, -25, 0))
    a = c.new("Ability 3", "Somersault_Cloud", 1.0, weapon="staff", phases=(0.2, 0.75),
              desc="Crouch, then a tucked forward somersault (root pitch keyed every 120 degrees) landing in a surfer "
                   "stance on the summoned cloud.", vfx="Swirl of silver-blue cloud that catches him at Release.",
              sfx="Whoosh; soft cloud 'pff'.")
    flip = lambda t, rx, y: (t, P(T(-20, 0, 0), H(-10, 0, 0), bD(0.1, -0.4, 0.8, 100, 20),
                                 air(y=y, rx=rx, r=(100, 5, -130, 0), l=(100, 5, -130, 0))), "Linear")
    seq(a, (0, MB), (0.2, P(T(-15, 0, 0), legs(y=-0.7, w=0.3), bA(-30, 20, 30), H(5, 0, 0)), "In"),
        flip(0.33, -120, 1.2), flip(0.47, -240, 1.3), (0.6, P(T(-15, 0, 0), H(0, 0, 0), bD(0.6, 0, 0.5, 40),
                                                           air(y=1.0, rx=-360, r=(60, 5, -90, 0), l=(60, 5, -90, 0))), "Out"),
        (0.75, CLOUD), (1.0, add(CLOUD, P(legs(y=-0.4, w=0.15, rf=0.6, lf=-0.6)))))
    a.m(0.6, "VFX_Cloud").m(0.75, "Release")

    a = c.new("Ability 3", "Somersault_Cloud_Ride", 2.0, weapon="staff", loop=True,
              desc="Flight loop: surfer stance on the cloud, staff trailing behind, free arm out for balance with a "
                   "gentle bob.", vfx="Cloud trail streaming behind.", sfx="Wind loop.", cam="Owner: FOV +8.")
    seq(a, (0, CLOUD), (1.0, P(legs(y=-0.35, w=0.15, rf=0.6, lf=-0.6), T(-6, 20, 0), rA(-25, 45, 25), lD(1, 0.3, 0.2, 25),
                              H(8, -20, 0))))

    a = c.new("Ability 4", "Havoc_In_Heaven", 1.1, weapon="staff", phases=(0.3, 0.45),
              desc="Gathers low with the staff across the knees, then throws both arms up with a head-back laugh "
                   "as the frenzy starts (his normal attacks play 25% faster for 5 s).",
              tell="The laugh and gold-silver aura say 'frenzy': back off and wait for the slam.",
              vfx="Silver-blue aura with peach-blossom paper petals.", sfx="Wild laugh; drum roll under the frenzy.")
    seq(a, (0, MB), (0.3, P(T(-25, 0, 0), H(20, 0, 0), rA(30, 30, 30), lA(30, 30, 30), legs(y=-0.6, w=0.4)), "In"),
        (0.45, P(T(15, 0, 0), H(30, 0, 0), bD(0.4, 1, 0.1, 15), stand(y=0.0, w=0.4)), "Out"),
        (0.75, P(T(10, 0, 5), H(25, 0, -8), bD(0.45, 0.95, 0.1, 25), stand(y=-0.1, w=0.4))), (1.1, MB))
    a.m(0.45, "Release", "VFX_HavocAura", "SFX_Laugh")

    a = c.new("Ability 4", "Havoc_In_Heaven_Slam", 1.7, weapon="staff", phases=(0.6, 0.85),
              desc="End of the frenzy: crouches, leaps high with the staff raised behind his head, then drives it into "
                   "the ground in a deep crouch and stays down while the shockwave rolls out.",
              tell="Landing ring visible from 0.0 s; 0.6 s high leap with the staff overhead; impact at 0.7 s. Leave the ring.",
              vfx="Silver-blue ring on the ground from the start; at impact, a page-tear shockwave and paper rubble.",
              sfx="Rising whistle; huge staff crash.", cam="Shake for everyone in 25 studs.")
    seq(a, (0, MB), (0.25, P(T(-20, 0, 0), H(10, 0, 0), rA(20, 15, 30), lA(30, 20, 50), legs(y=-0.8, w=0.35)), "In"),
        (0.6, P(T(15, 0, 0), H(-20, 0, 0), rA(170, 10, 20), lA(150, 15, 30), air(y=1.8, r=(60, 10, -90, -20), l=(50, 10, -80, -20))), "In"),
        (0.7, P(T(-45, 0, 0), H(10, 0, 0), rA(70, 10, 0, hand=(-60, 0, 0)), lA(60, 10, 10), legs(y=-0.9, w=0.45, rf=0.4, lf=-0.4)), "Out"),
        (1.2, P(T(-38, 0, 0), H(5, 0, 0), rA(60, 10, 10, hand=(-50, 0, 0)), lA(50, 15, 20), legs(y=-0.85, w=0.45, rf=0.4, lf=-0.4))),
        (1.7, MB))
    a.m(0.0, "VFX_SlamWarning").m(0.7, "HitStart", "VFX_Shockwave", "SFX_Slam").m(0.85, "HitEnd")
    return c


# ================================================================================================ THE BOY WHO CRIED WOLF
def boy_who_cried_wolf():
    c = Constellation(
        "The Boy Who Cried Wolf", "The Warning", "Scout, deception, support",
        "A restless young shepherd: loose shoulders, light weight shifts, always scanning with a hand over the "
        "eyes, sling cord swinging idly. Shouts are big full-chest gestures; his lies and his truths use exactly "
        "the same animation, by design.",
        [("Passive", "Cry Wolf: shout a marker onto any spot, visible to every nearby player. Nobody can tell if it's real."),
         ("Ability 1", "Shepherd's Sling: long-range sling stone with a real arc. Headshots daze."),
         ("Ability 2", "Flock: release a flock of sheep (physics bodies) that block paths and scatter when struck."),
         ("Ability 3", "The Real Wolf: once per life, the next time you are truly attacked after crying wolf, a spectral wolf defends you."),
         ("Ability 4", "Last Broadcast: a radio burst that reveals every enemy within 80 studs for 3 s. It reveals you too.")],
        "Never trust his markers. Sheep are physics objects; one sweep scatters them.",
        weapon_note="`none`: the sling is a cord accessory in the right hand; the radio for Last Broadcast is a "
                    "left-hand accessory (no matching standard prop).",
        model_notes="Sheep and the spectral wolf are creature models (creatures team).",
        counter_notes="Passive_Cry_Wolf is deliberately identical for real and fake markers. The sling spins for "
                      "0.45 s overhead before release, and the stone flies on a visible arc.")
    BB = P(T(-2, 0, 0), H(0, 0, 0), bA(5, 10, 25), stand(y=-0.05, w=0.12))
    BU = upper(BB)

    a = c.new("Style", "Style_Stance", 2.4, **STANCE,
              desc="Lookout overlay: hand shading the eyes and scanning, sling cord flicking idly from the other hand.",
              sfx="Faint sheep bell in the distance.")
    st = lambda hy, hx: P(T(-2, 0, 0), H(5, hy, 0), brow("L"), rA(15, 15, 40, hand=(hx, 0, 0)))
    seq(a, (0, st(15, 20)), (0.6, st(15, -20)), (1.2, st(-15, 20)), (1.8, st(-15, -20)))

    a = c.new("Style", "Style_Flourish", 1.8, phases=(0.4, 1.2),
              desc="Rises onto his toes, cups both hands and bellows 'WOLF!', then shrugs with palms up and a "
                   "cheeky head tilt.", vfx="A paper speech-bubble 'WOLF!' pops and crumples.", sfx="Shout; giggle.")
    seq(a, (0, BB), (0.4, P(T(10, 0, 0), H(15, 0, 0), mouth("R"), mouth("L"), stand(y=0.12, w=0.12)), "In"),
        (0.8, P(T(-10, 0, 0), H(0, 0, 0), mouth("R"), mouth("L"), stand(y=-0.1, w=0.15)), "Out"),
        (1.2, P(T(0, 0, 0), H(0, 0, 12), bD(0.8, -0.3, 0.5, 70, 0, (0, 0, -30)), stand(y=-0.05, w=0.12))), (1.8, BB))
    a.m(0.45, "SFX_Shout")

    a = c.new("Passive", "Passive_Cry_Wolf", 0.9, mask="upper", phases=(0.3, 0.35),
              desc="Upper-body (castable on the run): cups one hand at the mouth and points the other at the spot, "
                   "with a forward shout.",
              tell="None on purpose: real and fake markers share this exact animation and VFX.",
              vfx="Silver-blue wolf-head marker on the spot, identical for real and fake.", sfx="'Wolf!' shout.")
    seq(a, (0, BU), (0.3, P(T(6, 0, 0), H(10, 0, 0), mouth("L"), point("R", 0.2, 0.15)), "In"),
        (0.35, P(T(-6, 0, 0), H(0, 0, 0), mouth("L"), point("R", 0.15, 0.15)), "Out"),
        (0.6, P(T(-4, 0, 0), H(0, 0, 0), lA(10, 15, 40), point("R", 0.1, 0.15))), (0.9, BU))
    a.m(0.35, "Release", "SFX_CryWolf")

    sl = lambda hy: P(T(5, -20, 0), H(0, 20, 0), rD(0.3, 1, 0, 30, 0, (0, hy, 0)), lD(0.1, 0.2, 1, 10))
    a = c.new("Ability 1", "Shepherds_Sling", 1.0, mask="upper", phases=(0.45, 0.55),
              desc="Upper-body: raises the sling overhead and whirls it (wrist keyed every 120 degrees) while the "
                   "free hand sights the target, then whips the arm forward and down to release.",
              tell="0.45 s of overhead whirling with a whirr; the stone flies on a visible high arc and drops.",
              vfx="Silver streak on the stone; dazed headshots get spinning paper stars.", sfx="Whirr; snap; stone whistle.")
    seq(a, (0, BU), (0.1, sl(0), "Linear"), (0.22, sl(120), "Linear"), (0.34, sl(240), "Linear"), (0.45, sl(360), "In"),
        (0.5, P(T(-12, 25, 0), H(0, -5, 0), rD(0.1, 0.1, 1, 10, 0, (0, 360, 0)), lD(0.4, -0.2, 0.6, 20)), "Out"),
        (0.65, P(T(-15, 30, 0), H(0, -10, 0), rD(-0.3, -0.4, 0.8, 15, 0, (0, 360, 0)), lA(-10, 20, 25))),
        (1.0, P(BU, {"RightHand": {"r": [0, 360, 0]}})))
    a.m(0.5, "Release", "VFX_SlingStone", "SFX_SlingSnap")

    a = c.new("Ability 2", "Flock", 1.1, phases=(0.35, 0.5),
              desc="Two-finger whistle on his toes, then a big herding sweep of the arm out ahead with a step.",
              vfx="Woolly paper sheep tumble out of a silver-blue gate shape.", sfx="Whistle; bleats.")
    seq(a, (0, BB), (0.35, P(T(8, 0, 0), H(10, 0, 0), mouth("R"), lA(10, 25, 30), stand(y=0.05, w=0.12)), "In"),
        (0.5, P(T(-8, 15, 0), H(0, -5, 0), rD(0.6, 0.1, 0.8, 10), lA(-15, 25, 25), legs(y=-0.25, w=0.25, rf=0.4)), "Out"),
        (0.75, P(T(-6, 12, 0), H(0, -5, 0), rD(0.65, 0.05, 0.75, 15), lA(-10, 22, 25), legs(y=-0.22, w=0.25, rf=0.4))),
        (1.1, BB))
    a.m(0.35, "SFX_Whistle").m(0.5, "Release", "VFX_Flock")

    a = c.new("Ability 3", "The_Real_Wolf", 1.0, phases=(0.0, 0.12),
              desc="The trigger moment: the first true hit after crying wolf. He cowers with his arms over his head as "
                   "the spectral wolf leaps from his shadow, peeks up, then points at his attacker.",
              tell="The wolf only appears once per life; after it, he is just a boy again.",
              vfx="Spectral silver-blue wolf (creature model) bursts out of his shadow at Release.", sfx="Howl; yelp.")
    seq(a, (0, BB, "Out"), (0.12, P(T(-20, 0, 0), H(-20, 0, 0), bD(0.3, 1, 0.6, 120, 40), legs(y=-0.6, w=0.2))),
        (0.45, P(T(-15, 0, 0), H(0, 0, 0), bD(0.3, 0.8, 0.6, 110, 40), legs(y=-0.55, w=0.2))),
        (0.6, P(T(-5, 0, 0), H(5, 0, 0), point("R"), lA(10, 20, 40), legs(y=-0.3, w=0.2)), "Out"), (1.0, BB))
    a.m(0.12, "Release", "VFX_SpectralWolf", "SFX_Howl")

    a = c.new("Ability 4", "Last_Broadcast", 1.3, phases=(0.55, 0.6),
              desc="Holds an old radio up high, cranks it twice and clicks it on; flinches from the burst.",
              tell="The raised radio and a crackle 0.55 s before the pulse. The pulse reveals him to enemies too.",
              vfx="Silver-blue radio ring expanding 80 studs; revealed players get ink outlines (him included).",
              sfx="Crank, static, a burst of old-broadcast voice.")
    radio = lambda rh: P(T(5, 0, 0), H(25, 0, 0), lD(0.3, 1, 0.3, 20), rD(-0.2, 0.8, 0.5, 60, 30, (rh, 0, 0)),
                         stand(y=0.1, w=0.15))
    seq(a, (0, BB), (0.3, radio(0)), (0.42, radio(40)), (0.55, radio(-10), "In"),
        (0.6, P(T(8, 0, 0), H(30, 10, 0), lD(0.3, 1, 0.35, 25), rA(30, 30, 50), stand(y=0.05, w=0.15)), "Out"),
        (0.9, P(T(4, 0, 0), H(20, 0, 0), lD(0.3, 0.9, 0.35, 30), rA(10, 20, 30), stand(y=0.0, w=0.15))), (1.3, BB))
    a.m(0.3, "SFX_Static").m(0.6, "Release", "VFX_RadioPulse")
    return c


# ================================================================================================ BABA YAGA
def baba_yaga():
    c = Constellation(
        "Baba Yaga", "The Bone Mother", "Witch, curses, battlefield control",
        "An ancient crone: deep hunch, craned neck, weight leaning on her pestle-staff, the free hand clawed and "
        "beckoning. Cackles shake her shoulders. Each of the three riders gets its own big readable gesture.",
        [("Passive", "Old as the Woods: curses last 50% longer; immune to blinds and fear. (No action.)"),
         ("Ability 1", "Mortar and Pestle: fly in a mortar for 6 s; the broom sweeps the trail into a blinding dust cloud."),
         ("Ability 2", "The Hut: summon the walking hut. Sit (cover) or Run (charges and kicks)."),
         ("Ability 3", "Bone Fence: ring of bone stakes topped with skull lanterns; crossing it burns."),
         ("Ability 4", "Three Riders: White Day (blinding flash), Red Sun (burning) or Black Night (4 s darkness only she sees through).")],
        "The hut is slow; outrun it and the witch has no cover. Black Night lasts 4 s; back out of it.",
        weapon_note="`staff` as her pestle (the broom is a left-hand accessory while riding).",
        model_notes="The Hut on chicken legs is a creature model (creatures team): it rises in Sit by default. "
                    "The mortar is a vehicle prop welded under the root while riding.",
        counter_notes="Each rider has its own 0.5 s gesture: palm to the sky = White Day (look away), cupped sun "
                      "thrust = Red Sun (fire), crossed arms swept down = Black Night (back out). The hut's Run is "
                      "announced by a whistle and a staff point.")
    YB = P(T(-25, 0, 0), H(18, 0, 0), rA(25, 15, 65), lA(20, 15, 60, hand=(40, 0, 0)), legs(y=-0.35, w=0.2, rx=-5))
    YU = upper(YB)

    a = c.new("Style", "Style_Stance", 3.0, weapon="staff", **STANCE,
              desc="Crone overlay: deep hunch over the planted pestle, clawed free hand beckoning slowly, a little "
                   "cackle shake in the shoulders.", sfx="Wheezy cackle every few loops.")
    seq(a, (0, YU), (1.0, P(T(-25, 3, 0), H(18, 10, 0), rA(25, 15, 65), lA(25, 15, 100, hand=(60, 0, 0)))),
        (1.5, P(T(-25, 3, 0), H(18, 10, 0), rA(25, 15, 65), lA(22, 15, 70, hand=(30, 0, 0)))),
        (2.2, P(T(-22, 0, 4), H(22, -5, -6), rA(25, 15, 65), lA(20, 15, 60, hand=(40, 0, 0)))))

    a = c.new("Style", "Style_Flourish", 2.0, weapon="staff", phases=(0.5, 1.5),
              desc="Head-back cackle with a clawed hand raised, shoulders shaking side to side, finished with a hard "
                   "pestle thump.", vfx="Skull-lantern eyes flare silver-blue on the thump.", sfx="Cackle; thump.")
    seq(a, (0, YB), (0.5, P(T(5, 0, 0), H(35, 0, 0), rA(25, 15, 65), lD(0.5, 0.8, 0.3, 40, 0, (50, 0, 0)), legs(y=-0.25, w=0.2))),
        (0.8, P(T(0, 0, 6), H(30, 0, -8), rA(25, 15, 65), lD(0.5, 0.8, 0.3, 50, 0, (60, 0, 0)), legs(y=-0.25, w=0.2))),
        (1.1, P(T(2, 0, -6), H(32, 0, 8), rA(25, 15, 65), lD(0.5, 0.8, 0.3, 40, 0, (50, 0, 0)), legs(y=-0.25, w=0.2))),
        (1.35, P(T(-20, 0, 0), H(15, 0, 0), rA(45, 15, 55), lA(20, 15, 60, hand=(40, 0, 0)), legs(y=-0.3, w=0.2)), "In"),
        (1.5, P(T(-28, 0, 0), H(18, 0, 0), rA(25, 15, 65), lA(20, 15, 60, hand=(40, 0, 0)), legs(y=-0.45, w=0.2, rx=-5)), "Out"),
        (2.0, YB))
    a.m(0.5, "SFX_Cackle").m(1.5, "SFX_StaffThump", "VFX_SkullFlare")

    MORTAR = P(legs(y=-0.6, w=0.2), T(-25, 0, 0), H(20, 0, 0), rA(30, 15, 60), lA(-40, 20, 20))
    a = c.new("Ability 1", "Mortar_And_Pestle", 0.9, weapon="staff", phases=(0.25, 0.6),
              desc="Hops up and drops into the mortar: crouched (legs hidden inside), pestle upright as a rudder, "
                   "broom swung out behind.", vfx="Mortar rises from a swirl of silver dust.", sfx="Wooden clunk.")
    seq(a, (0, YB), (0.25, P(YU, legs(y=-0.6, w=0.2)), "In"),
        (0.45, P(T(-15, 0, 0), H(15, 0, 0), rA(40, 15, 60), lA(-20, 30, 20), air(y=1.0, r=(40, 10, -70, -10), l=(40, 10, -70, -10))), "Out"),
        (0.6, MORTAR, "Out"), (0.9, add(MORTAR, P(legs(y=-0.5, w=0.2)))))
    a.m(0.55, "Release", "SFX_MortarClunk")

    a = c.new("Ability 1", "Mortar_And_Pestle_Ride", 1.6, weapon="staff", loop=True,
              desc="Riding loop: hunched in the mortar steering with the pestle, the broom in the other hand sweeping "
                   "left and right behind her.", tell="The dust cloud trails behind, never ahead: approach from the front.",
              vfx="Broom sweeps a blinding silver-grey dust cloud along the trail.", sfx="Whoosh and creak loop.")
    seq(a, (0, MORTAR), (0.4, P(MORTAR, T(-25, 8, 0), lA(-45, 10, 20, tw=20))),
        (0.8, P(MORTAR, legs(y=-0.5, w=0.2), T(-22, 0, 0))), (1.2, P(MORTAR, T(-25, -8, 0), lA(-35, 35, 20, tw=-20))))
    a.m(0.0, "VFX_DustTrail")

    a = c.new("Ability 2", "The_Hut", 1.3, weapon="staff", phases=(0.45, 0.55),
              desc="Raises the pestle and a commanding hand ('Little hut, turn to me!'), then thumps the pestle down. "
                   "The hut rises in Sit.", vfx="The hut unfolds out of the ground like a pop-up book page.",
              sfx="Command, thump, creaking chicken-leg steps.")
    seq(a, (0, YB), (0.45, P(T(-5, 0, 0), H(25, 0, 0), rA(90, 10, 40), lD(0.4, 0.6, 0.7, 20, 0, (-30, 0, 0)), legs(y=-0.25, w=0.2)), "In"),
        (0.55, P(T(-28, 0, 0), H(18, 0, 0), rA(25, 15, 65), point("L", 0.1), legs(y=-0.5, w=0.2)), "Out"),
        (0.9, P(T(-26, 0, 0), H(18, 0, 0), rA(25, 15, 65), point("L", 0.05), legs(y=-0.45, w=0.2))), (1.3, YB))
    a.m(0.55, "Release", "VFX_HutRise", "SFX_StaffThump")

    a = c.new("Ability 2", "The_Hut_Run", 0.8, weapon="staff", mask="upper", phases=(0.3, 0.35),
              desc="Upper-body command: whistles with the free hand, then stabs the pestle forward at the target.",
              tell="Whistle plus pestle point: the hut stands up (slowly) and charges where she points.",
              sfx="Sharp whistle.")
    seq(a, (0, YU), (0.3, P(T(-15, 0, 0), H(20, 0, 0), mouth("L"), rA(25, 15, 65)), "In"),
        (0.35, P(T(-30, 10, 0), H(20, -10, 0), lA(-20, 20, 30), rA(75, 10, 0, hand=(-30, 0, 0))), "Out"),
        (0.55, P(T(-28, 8, 0), H(18, -8, 0), lA(-15, 20, 30), rA(70, 10, 5, hand=(-30, 0, 0)))), (0.8, YU))
    a.m(0.3, "SFX_Whistle").m(0.35, "Release")

    circ = lambda ty, tw: P(T(-30, ty, 0), H(10, -ty * 0.6, 0), rA(20, 25, 10, tw=tw, hand=(-60, 0, 0)), lA(10, 25, 40), legs(y=-0.45, w=0.25))
    a = c.new("Ability 3", "Bone_Fence", 1.5, weapon="staff", phases=(0.95, 1.05),
              desc="Drags the pestle tip around her in a slow circle (torso winds right to left), then lifts and "
                   "slams it down as the stakes rise.",
              tell="A ghost outline of the ring is drawn on the ground during the 0.95 s circle: step out before the slam.",
              vfx="Bone stakes burst up through paper ground; skull lanterns ignite silver-blue.", sfx="Scrape; bony clatter.")
    seq(a, (0, YB), (0.3, circ(-50, -30)), (0.6, circ(0, 0)), (0.85, circ(50, 30), "In"),
        (0.95, P(T(-15, 20, 0), H(20, -10, 0), rA(60, 15, 50), lA(10, 25, 40), legs(y=-0.3, w=0.25)), "In"),
        (1.05, P(T(-35, 0, 0), H(15, 0, 0), rA(25, 15, 65), lA(10, 25, 40), legs(y=-0.55, w=0.25)), "Out"), (1.5, YB))
    a.m(0.3, "VFX_RingOutline").m(1.05, "Release", "VFX_BoneStakes", "SFX_Clatter")

    a = c.new("Ability 4", "Three_Riders_White_Day", 1.1, weapon="staff", phases=(0.5, 0.55),
              desc="Rider gesture 1: the free hand rises high with the palm open to the sky and the fingers spread, "
                   "head tipped up; at the flash she turns her face aside.",
              tell="Palm to the sky for 0.5 s = White Day. Look away before the flash.",
              vfx="White rider gallops through the sky; a blinding silver-white flash.", sfx="Hooves; bright chord.")
    seq(a, (0, YB), (0.5, P(T(10, 0, 0), H(30, 0, 0), rA(25, 15, 65), lD(0.2, 1, 0.2, 5, 0, (-40, 0, 0)), legs(y=0.05, w=0.25)), "In"),
        (0.55, P(T(5, 0, 0), H(10, 25, 0), rA(25, 15, 65), lD(0.25, 1, 0.2, 10, 0, (-40, 0, 0)), legs(y=0.0, w=0.25)), "Out"),
        (0.8, P(T(-10, 0, 0), H(15, 10, 0), rA(25, 15, 65), lD(0.4, 0.5, 0.4, 30), legs(y=-0.2, w=0.22))), (1.1, YB))
    a.m(0.1, "SFX_Hooves").m(0.55, "Release", "VFX_WhiteRider")

    a = c.new("Ability 4", "Three_Riders_Red_Sun", 1.1, weapon="staff", phases=(0.5, 0.55),
              desc="Rider gesture 2: both hands cupped at the chest around an invisible sun, then thrust forward "
                   "with a step.", tell="Cupped-sun hold for 0.5 s = Red Sun (burning). Get out of the area or bring water.",
              vfx="Red-gold rider and a sun disc that sets the area alight (fire tinted toward silver at the edges).",
              sfx="Hooves; roaring flame.")
    seq(a, (0, YB), (0.5, P(T(-10, 0, 0), H(5, 0, 0), bD(-0.2, -0.2, 1, 70, 30), legs(y=-0.3, w=0.22)), "In"),
        (0.55, P(T(-20, 0, 0), H(8, 0, 0), bD(0.0, 0.0, 1, 10), legs(y=-0.4, w=0.22, rf=0.4, lf=-0.3)), "Out"),
        (0.8, P(T(-18, 0, 0), H(8, 0, 0), bD(0.05, -0.05, 1, 15), legs(y=-0.38, w=0.22, rf=0.4, lf=-0.3))), (1.1, YB))
    a.m(0.1, "SFX_Hooves").m(0.55, "Release", "VFX_RedRider")

    a = c.new("Ability 4", "Three_Riders_Black_Night", 1.1, weapon="staff", phases=(0.5, 0.55),
              desc="Rider gesture 3: crosses both forearms over her face, then sweeps them down and out like a curtain "
                   "falling, sinking low.", tell="Crossed arms over the face = Black Night: a 4 s dark zone. Back out of it.",
              vfx="Black rider; a dome of ink-dark night with paper stars only she can see by.", sfx="Hooves; a hush.")
    seq(a, (0, YB), (0.5, P(T(-5, 0, 0), H(-10, 0, 0), bD(-0.4, 0.5, 0.8, 100, 40), legs(y=-0.25, w=0.22)), "In"),
        (0.55, P(T(-30, 0, 0), H(10, 0, 0), bD(1, -0.5, 0.3, 10, 0, (-30, 0, 0)), legs(y=-0.5, w=0.3)), "Out"),
        (0.8, P(T(-28, 0, 0), H(12, 0, 0), bD(1, -0.55, 0.3, 15, 0, (-30, 0, 0)), legs(y=-0.48, w=0.3))), (1.1, YB))
    a.m(0.1, "SFX_Hooves").m(0.55, "Release", "VFX_BlackRider")
    return c


def build():
    return [tortoise(), icarus(), big_bad_wolf(), monkey_king(), boy_who_cried_wolf(), baba_yaga()]
