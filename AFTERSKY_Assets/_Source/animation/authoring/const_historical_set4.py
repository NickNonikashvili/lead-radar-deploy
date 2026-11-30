"""Historical constellations, set 4: Galileo, Ada Lovelace, Mansa Musa, Ching Shih, Tomoe Gozen + Historical_Bond."""
import math
from const_historical_lib import Anim, Pose, stance, upper, write_all, mod, seed, two_hand
from const_historical_moves import style_loop, throw, astride, jump_mount


def along(P, gap):
    gp, d = P.grip_point("R"), P.tool_dir("R")
    return tuple(g + gap * x for g, x in zip(gp, d)), d


# =============================================================================================== GALILEO
GALILEO = dict(
    folder="Galileo", name="Galileo", epithet="The Stargazer", style="Observer, orbits",
    weapon="none (the telescope and moons are summoned VFX objects).",
    style_anim="A stubborn observer: upright, leaning very slightly back as if always looking up, the left fist held "
               "at chest height like a planet while the right hand slowly orbits it. He is patient and positional: "
               "abilities are measured gestures toward the sky and back down. Even when stunned he keeps creeping "
               "forward (And Yet It Moves). Light: amber moons, bronze telescope fittings.",
    passive="And Yet It Moves. While rooted or stunned, you can still move at 30% speed.",
    abilities=["Telescope. For 4 s, reveal everything in a long cone. Your next hit on a revealed target deals +30%.",
               "Moons of Jupiter. Four small moons orbit you. Each blocks one projectile or can be launched at a target.",
               "Two Weights. Drop a heavy and a light weight from high above a target. They land at the same moment."],
    counterplay="Bait out all four moons before committing. Two Weights casts a shadow 1 s before impact.",
)


def gal_arms(P, ang=0.0):
    P.arm("L", (-0.3, 0.3, -1.2), None, "chest", hand=(40, 0, 0))
    P.arm("R", (0.1 + 0.45 * math.cos(ang), 0.35 + 0.3 * math.sin(ang), -1.35 - 0.12 * math.sin(ang)), None, "chest",
          hand=(-20, 0, 0))
    return P


def gal_base():
    P = stance(y=-0.17, rx=1, ry=-8, r=(0.05, 0.3, 0), l=(0, -0.3, 0), w=0.08, ut=(5, 6, 0))
    gal_arms(P)
    return P.head(4, 0)


def drag_pose(i):
    """Stunned/rooted shuffle (30% speed): slumped, head hanging, feet dragging in short slides."""
    s = 1 if i in (0, 1) else -1
    P = stance(y=-0.45 + (0.04 if i % 2 else 0), rx=-6, ry=0, r=(0.05, 0.25 * s, 0.06 if i == 1 else 0),
               l=(-0.05, -0.25 * s, 0.06 if i == 3 else 0), w=0.1, ut=(-18, 4 * s, 3 * s))
    P.arm("R", (1.45, -1.0, -0.25), None, "chest", hand=(10, 0, 0))
    P.arm("L", (-1.45, -1.0, -0.25), None, "chest", hand=(10, 0, 0))
    return P.head(-28, 0, stab=0.3)


def galileo():
    C = "Galileo"
    B = gal_base()
    out = []

    def fn(P, s, c):
        P.torso(5, 6, 0)
        gal_arms(P, math.atan2(s, c))
        P.head(4 + 2 * s, 4 * c, upper_only=True)
    out.append(style_loop(C, "none", 3.0, fn, lag=0.08,
                          desc="Upper overlay: left fist held like a planet, the right hand slowly orbiting it; the eyes "
                               "follow the orbit.",
                          vfx="A tiny amber moon follows the right hand.", sfx="None."))

    a = Anim(C, "Style_Flourish", 1.6, weapon="none", lag=0.05, kind="style",
             desc="'And yet it moves.' Stamps one foot, points firmly at the ground, then swings the finger up to point "
                  "at the sky and holds it there.",
             vfx="Amber ripple on the ground at the stamp; a star glints where he points.", sfx="Stamp; a quiet mutter.")
    a.at(0, B)
    li = mod(B, dy=0.05, feet=dict(free=("R",)), legs={"R": ((45, 0, 4), -60, (15, 0, 0))}, head=(-6, 0))
    a.at(0.3, li, "Cubic", "In")
    st = mod(B, dy=-0.18, ut=(-12, 6, 0), R=((0.65, -0.95, -1.35), None, "chest", None, 0, (-10, 0, 0)), head=(-24, 0))
    a.at(0.45, st, "Cubic", "Out").mark(0.45, "Footstep", "VFX_Ripple")
    a.at(0.7, st)
    sky = mod(B, dy=0.02, ut=(10, 6, 0), R=((1.15, 2.35, -0.5), None, "chest", None, 0, (0, 0, 0)), head=(30, 0), ref=st)
    a.at(1.05, sky, "Cubic", "Out").mark(1.05, "VFX_StarGlint")
    a.at(1.3, sky)
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "And_Yet_It_Moves", 1.6, loop=True, priority="Movement", weapon="none", lag=0.06, kind="passive",
             desc="Locomotion while rooted or stunned (30% speed): slumped, head hanging, arms limp, the feet dragging "
                  "forward in short slides. Replaces the walk cycle only while a root or stun is on him.",
             tell="He is still creeping out of your root/stun: commit to the follow-up quickly or he drags out of range.",
             vfx="Faint amber footprints; stun/root VFX still play.", sfx="Feet scraping.")
    for i in range(4):
        a.at(0.4 * i, drag_pose(i), "Cubic", "InOut")
    a.mark(0.0, "Footstep").mark(0.8, "Footstep")
    out.append(a)

    a = Anim(C, "Telescope", 1.15, weapon="none", mask="upper", lag=0.04, phases=(0.45, 0.85),
             desc="Upper-body (usable while walking). Raises a brass telescope to his right eye with the left hand "
                  "steadying the tube, sweeps it slightly across the cone, and lowers it. Everything in a long cone is "
                  "revealed for 4 s; his next hit on a revealed target deals +30%.",
             tell="A bronze lens-glint from the telescope and an amber cone outline for the reveal's start; revealed "
                  "targets get an amber outline (break line of sight to drop it).",
             vfx="VFX_Telescope appears in the hands at 0.1 s; amber reveal cone at Release.",
             sfx="Brass tube extending (clicks), a soft chime at Release.")
    Pa = Pose(); Pa.torso(5, 6, 0); gal_arms(Pa); Pa.head(4, 0, upper_only=True)
    a.at(0, upper(Pa)).mark(0.1, "VFX_Telescope", "SFX_Extend")
    T = Pose(); seed(T, Pa); T.torso(-6, 0, 6)
    T.arm("R", (0.45, 1.5, -0.75), None, "chest", hand=(-10, 0, 0)); T.arm("L", (0.0, 1.4, -1.55), None, "chest", hand=(-30, 0, 0))
    T.head(0, 0, 8, upper_only=True)
    a.at(0.42, upper(T), "Cubic", "Out").mark(0.45, "Release", "SFX_Chime")
    T2 = Pose(T); T2.torso(-6, -8, 6); T2.head(0, -8, 8, upper_only=True)
    a.at(0.8, upper(T2), "Cubic", "InOut")
    a.at(1.15, upper(Pa))
    out.append(a)

    a = Anim(C, "Moons_Of_Jupiter", 1.1, weapon="none", lag=0.04, phases=(0.7, 0.72),
             desc="Draws an orbit around himself: the hands start together in front, sweep apart and back around his "
                  "sides, then rise and meet overhead; four small amber moons fall into orbit around him.",
             tell="Four visible moons orbit him for the duration; each blocks one projectile. Bait them out (cheap "
                  "projectiles) before committing your real shot.",
             vfx="VFX_Moons: four amber moons with faint orbit lines from Release.", sfx="Four soft rising chimes.")
    a.at(0, B)
    f = mod(B, ut=(0, 0, 0), R=((0.25, 0.2, -1.4), None, "chest", None, 0, (-30, 0, 0)),
            L=((-0.25, 0.2, -1.4), None, "chest", None, 0, (-30, 0, 0)), head=(0, 0))
    a.at(0.15, f, "Cubic", "InOut")
    sd = mod(B, dy=-0.1, ut=(2, 0, 0), R=((2.15, 0.3, -0.2), None, "chest", None, 0, (-30, 0, 0)),
             L=((-2.15, 0.3, -0.2), None, "chest", None, 0, (-30, 0, 0)), head=(4, 0), ref=f)
    a.at(0.42, sd, "Cubic", "InOut")
    up = mod(B, dy=0.02, ut=(8, 0, 0), R=((0.3, 2.3, -0.5), None, "chest", None, 0, (-10, 0, 0)),
             L=((-0.3, 2.3, -0.5), None, "chest", None, 0, (-10, 0, 0)), head=(20, 0), ref=sd)
    a.at(0.7, up, "Cubic", "Out").mark(0.7, "Release", "VFX_Moons", "SFX_Chimes")
    a.at(1.1, B)
    out.append(a)

    a = Anim(C, "Moons_Launch", 0.5, weapon="none", mask="upper", lag=0.02, phases=(0.18, 0.2),
             desc="Upper-body flick: the right hand cocks back to the shoulder and flicks forward with the index "
                  "finger pointing; one orbiting moon launches at the target.",
             tell="Short 0.18 s flick (a light), but each launch removes a moon from his orbit: count them.",
             vfx="One moon leaves orbit with an amber trail.", sfx="Bright 'tink'.")
    a.at(0, upper(Pa))
    ck = Pose(); seed(ck, Pa); ck.torso(4, 12, 0); gal_arms(ck); ck.arm("R", (1.4, 1.15, 0.1), None, "chest", hand=(20, 0, 0))
    ck.head(4, 0, upper_only=True)
    a.at(0.1, upper(ck), "Cubic", "In")
    fl = Pose(); seed(fl, ck); fl.torso(0, -8, 0); gal_arms(fl); fl.arm("R", (0.6, 0.75, -1.95), None, "chest", hand=(-15, 0, 0))
    fl.head(2, 0, upper_only=True)
    a.at(0.2, upper(fl), "Cubic", "Out").mark(0.18, "Release", "SFX_Tink")
    a.at(0.5, upper(Pa))
    out.append(a)

    a = Anim(C, "Two_Weights", 1.1, weapon="none", lag=0.05, phases=(0.55, 0.58),
             desc="Points straight up above the target (two weights, one heavy, one light, appear high in the sky), "
                  "holds, then snaps the hand down: they drop and land together 1 s later.",
             tell="Two shadows appear on the ground under the target at Release and grow for 1.0 s before impact. "
                  "Step out of them.",
             vfx="Weights flash amber in the sky at 0.35 s; shadows from Release; dust and ash on impact (game).",
             sfx="Two different whistles falling, then one single impact.")
    a.at(0, B)
    up = mod(B, ut=(10, 0, 0), R=((1.1, 2.35, -0.7), None, "chest", None, 0, (0, 0, 0)), head=(30, 0))
    a.at(0.35, up, "Cubic", "Out").mark(0.35, "VFX_Weights")
    a.at(0.48, mod(up, ut=(11, 0, 0)), "Cubic", "In", lag=0.0)
    dn = mod(B, dy=-0.12, ut=(-8, 0, 0), R=((1.0, -0.2, -1.6), None, "chest", None, 0, (-20, 0, 0)), head=(-4, 0), ref=up)
    a.at(0.58, dn, "Cubic", "Out").mark(0.55, "Release", "SFX_Whistle")
    a.at(0.8, dn)
    a.at(1.1, B)
    out.append(a)
    return write_all(GALILEO, out)


# =============================================================================================== ADA LOVELACE
ADA = dict(
    folder="Ada_Lovelace", name="Ada Lovelace", epithet="The Enchantress of Numbers", style="Pattern reader, programmer",
    weapon="tome (stands in for her deck of punch cards, held in the left hand).",
    style_anim="Composed and exact. Upright with a straight back, cards held at the waist, the right index finger "
               "tapping out a rhythm as she counts the opponent's habits. Her motions are crisp and metronomic: every "
               "gesture lands on a beat, with no wasted follow-through, and she holds still between beats. Light: "
               "amber punch-card holes, bronze gear-lines.",
    passive="Analytical Engine. The engine studies the enemy you're fighting. After 5 of their actions, you see a faint "
            "ghost of what they usually do next. (No animation: UI ghost.)",
    abilities=["Punch Cards. Queue up to 3 attacks or abilities as a program, then run them with perfect timing and no "
               "gaps.",
               "Loop. For 4 s, your last ability repeats every second at 40% power.",
               "Algorithm. Place 3 nodes. Enemies passing between any two are struck by a calculated beam."],
    counterplay="Change your habits; she reads patterns. Break one node to break the whole Algorithm.",
)


def ada_arms(P, tap=0.0):
    P.arm("L", (-0.5, -0.2, -1.0), None, "chest", hand=(10, 0, 0))
    P.arm("R", (0.3, 0.1 + 0.05 * tap, -1.15), None, "chest", hand=(-20 - 25 * tap, 0, 0))
    return P


def ada_base():
    P = stance(y=-0.16, ry=-6, r=(0.04, 0.25, 0), l=(0, -0.25, 0), w=0.05, ut=(2, 6, 0))
    ada_arms(P)
    return P.head(0, 0)


def ada():
    C = "Ada_Lovelace"
    B = ada_base()
    out = []

    def fn(P, s, c):
        P.torso(2, 6, 0)
        ada_arms(P, tap=max(0.0, s))
        P.head(-2 * max(0.0, s), 0, upper_only=True)
    out.append(style_loop(C, "tome", 2.4, fn, n=4, lag=0.05,
                          desc="Upper overlay: cards at the waist, the right index finger tapping a steady count; a "
                               "small nod on each beat.",
                          vfx="A faint amber digit flickers above the fingertip on each tap.", sfx="Soft clicks on the "
                                                                                                   "beat."))

    a = Anim(C, "Style_Flourish", 1.3, weapon="tome", lag=0.04, kind="style",
             desc="Fans the punch cards in a neat arc between her hands, then snaps them square with one tap and "
                  "returns to her count.",
             vfx="Amber holes glow through the fanned cards.", sfx="Card riffle, sharp tap.")
    a.at(0, B)
    fan = mod(B, ut=(2, 0, 0), L=((-0.9, 0.25, -1.25), None, "chest", None, 0, (-30, 0, -30)),
              R=((0.9, 0.25, -1.25), None, "chest", None, 0, (-30, 0, 30)), head=(-8, 0))
    a.at(0.4, fan, "Cubic", "Out").mark(0.4, "SFX_Riffle")
    a.at(0.7, fan)
    sq = mod(B, L=((-0.2, 0.0, -1.1), None, "chest"), R=((0.2, 0.05, -1.1), None, "chest"), head=(-6, 0))
    a.at(0.85, sq, "Cubic", "Out").mark(0.85, "SFX_Tap")
    a.at(1.3, B)
    out.append(a)

    Pa = Pose(); Pa.torso(2, 6, 0); ada_arms(Pa); Pa.head(0, 0, upper_only=True)
    a = Anim(C, "Punch_Cards", 1.25, weapon="tome", mask="upper", lag=0.03, phases=(1.0, 1.0),
             desc="Upper-body (usable while moving). Lifts the deck and punches three cards with three crisp, evenly "
                  "spaced jabs of the right hand (one per queued action), then slides the deck back to her waist. "
                  "Run the program with Ada_Lovelace_Punch_Cards_Run.",
             tell="Three amber cards hover by her shoulder showing the queued actions' icons: you can read her next "
                  "three moves and pre-empt them.",
             vfx="VFX_Card1-3: a glowing card appears per punch and orbits her shoulder until the program runs.",
             sfx="Three mechanical punches (clack), a ratchet at Release.")
    a.at(0, upper(Pa))
    deck = Pose(); seed(deck, Pa); deck.torso(-4, 0, 0)
    deck.arm("L", (-0.35, 0.35, -1.25), None, "chest", hand=(-60, 0, 0)); deck.arm("R", (0.35, 0.75, -1.1), None, "chest", hand=(40, 0, 0))
    deck.head(-14, 0, upper_only=True)
    a.at(0.18, upper(deck), "Cubic", "Out")
    for i, t in enumerate((0.35, 0.6, 0.85)):
        pn = Pose(deck); pn.arm("R", (0.0, 0.45, -1.3), None, "chest", hand=(60, 0, 0)); pn.head(-16, 0, upper_only=True)
        a.at(t, upper(pn), "Cubic", "Out").mark(t, f"VFX_Card{i + 1}", "SFX_Punch")
        if i < 2:
            a.at(t + 0.12, upper(deck), "Cubic", "In")
    a.at(1.0, upper(deck)).mark(1.0, "Release", "SFX_Ratchet")
    a.at(1.25, upper(Pa))
    out.append(a)

    a = Anim(C, "Punch_Cards_Run", 0.45, weapon="tome", mask="upper", lag=0.02, phases=(0.15, 0.15),
             desc="Upper-body trigger: a sharp finger-snap forward as the queued cards feed into the engine; the three "
                  "queued actions then play back-to-back with no gaps.",
             tell="The three hovering cards fly into her hand at Release: the queued moves are coming, in the order "
                  "shown.",
             vfx="Cards stream into the right hand at Release.", sfx="Finger snap, then a fast mechanical whirr.")
    a.at(0, upper(Pa))
    ck = Pose(); seed(ck, Pa); ck.torso(2, 10, 0); ada_arms(ck); ck.arm("R", (1.0, 0.8, -0.8), None, "chest", hand=(10, 0, 0))
    ck.head(0, 0, upper_only=True)
    a.at(0.09, upper(ck), "Cubic", "In")
    sn = Pose(); seed(sn, ck); sn.torso(-2, -4, 0); ada_arms(sn); sn.arm("R", (0.5, 0.6, -1.85), None, "chest", hand=(-30, 0, 0))
    sn.head(0, 0, upper_only=True)
    a.at(0.16, upper(sn), "Cubic", "Out").mark(0.15, "Release", "SFX_Snap")
    a.at(0.45, upper(Pa))
    out.append(a)

    a = Anim(C, "Loop", 0.95, weapon="tome", mask="upper", lag=0.03, phases=(0.65, 0.68),
             desc="Upper-body: traces a precise circle in the air with the right index finger (four even beats) and "
                  "taps its centre. For 4 s her last ability repeats every second at 40% power.",
             tell="An amber ring hangs over her for the 4 s, pulsing on each repeat; the repeats are on a strict 1 s "
                  "metronome, so dodge on the beat.",
             vfx="VFX_LoopRing over her head, pulsing every 1.0 s.", sfx="Four ticks while drawing, a bell on each "
                                                                        "repeat.")
    a.at(0, upper(Pa))
    for i, t in enumerate((0.15, 0.3, 0.45, 0.6)):
        ang = math.pi / 2 * i
        P = Pose(); seed(P, Pa); P.torso(4, 6, 0); ada_arms(P)
        P.arm("R", (0.55 + 0.3 * math.sin(ang), 1.15 + 0.3 * math.cos(ang), -1.55), None, "chest", hand=(-40, 0, 0))
        P.head(10, 0, upper_only=True)
        a.at(t, upper(P), "Linear").mark(t, "SFX_Tick")
    P = Pose(); seed(P, Pa); P.torso(2, 6, 0); ada_arms(P); P.arm("R", (0.55, 1.15, -1.8), None, "chest", hand=(-40, 0, 0))
    P.head(8, 0, upper_only=True)
    a.at(0.67, upper(P), "Cubic", "Out").mark(0.65, "Release", "VFX_LoopRing")
    a.at(0.95, upper(Pa))
    out.append(a)

    a = Anim(C, "Algorithm", 1.4, weapon="tome", lag=0.04, phases=(0.95, 0.98),
             desc="Flicks three brass nodes to three points around her: left, centre and right, turning her torso to "
                  "each in strict rhythm. Beams connect any two nodes; enemies crossing a beam are struck.",
             tell="Three visible nodes with faint beam lines between them before they arm. Breaking any one node "
                  "breaks the whole Algorithm.",
             vfx="VFX_Node1-3 land with bronze sparks; amber beam lines connect them after the third.",
             sfx="Three metallic 'tock's, then an electrical hum.")
    a.at(0, B)
    for i, (t, yaw) in enumerate(((0.35, 35), (0.65, 0), (0.95, -35))):
        ck = mod(B, dry=yaw * 0.3, ut=(2, yaw * 0.7 + 10, 0), R=((1.3, 0.9, -0.2), None, "chest", None, 0, (20, 0, 0)), head=(0, yaw))
        a.at(t - 0.12, ck, "Cubic", "In")
        fl = mod(B, dry=yaw * 0.3, ut=(-2, yaw * 0.7 - 6, 0), R=((0.6, 0.5, -1.9), None, "chest", None, 0, (-30, 0, 0)),
                 head=(-4, yaw), ref=ck)
        a.at(t, fl, "Cubic", "Out").mark(t, f"VFX_Node{i + 1}", "SFX_Tock")
    a.mark(0.95, "Release")
    a.at(1.4, B)
    out.append(a)
    return write_all(ADA, out)


# =============================================================================================== MANSA MUSA
MANSA = dict(
    folder="Mansa_Musa", name="Mansa Musa", epithet="The Golden King", style="Wealth and support",
    weapon="staff (a royal sceptre with a gold head).",
    style_anim="Stately and generous. Upright, heavy robes implied by slow, broad movement, the sceptre planted at his "
               "side, a gold nugget turned in the left hand. He never rushes: throws are slow, high arcs; summons are "
               "grand, two-beat gestures (plant, then raise). He is support first, so poses open toward allies. Light: "
               "warm amber gold on everything he summons.",
    passive="Pilgrimage. You and allies within 30 studs gain +15% Star Dust from kills. (No animation: aura VFX.)",
    abilities=["Gold Rain. Hurl a handful of heavy gold coins that hit and slow. Allies can pick up the coins for a "
               "small heal.",
               "Wall of Gold. Raise a wall of gold bars with enormous health.",
               "Caravan. A camel caravan walks a path you draw, blocking and trampling. Allies riding it move faster."],
    counterplay="Gold Rain arcs slowly; dodge it. His walls are strong but can't move; reposition around them.",
)


def mm_arms(P, k=0.0):
    P.arm("R", (1.4, -0.3, -0.75), (0.02, 1, -0.04), "chest", pole=(1, -0.3, 0.6))
    P.arm("L", (-0.4, 0.35 + 0.05 * k, -1.0), None, "chest", hand=(30 - 10 * k, 0, 0))
    return P


def mm_base():
    P = stance(y=-0.16, ry=-6, r=(0.05, 0.25, 0), l=(0, -0.25, 0), w=0.1, ut=(4, 4, 0))
    mm_arms(P)
    return P.head(3, 0)


def mansa_musa():
    C = "Mansa_Musa"
    B = mm_base()
    out = []

    def fn(P, s, c):
        P.torso(4 + s, 4, 0)
        mm_arms(P, k=s)
        P.head(3, 5 * c, upper_only=True)
    out.append(style_loop(C, "staff", 3.6, fn, lag=0.15,
                          desc="Upper overlay: sceptre planted at his side, a gold nugget turned slowly in the left "
                               "hand, a stately breath.",
                          vfx="Warm gold glints on the sceptre head and nugget.", sfx="Soft coin clink."))

    a = Anim(C, "Style_Flourish", 1.4, weapon="staff", lag=0.05, kind="style",
             desc="Flips a gold coin off his left thumb, watches it spin up and catches it without looking down.",
             vfx="Spinning coin with a gold sparkle (VFX_Coin).", sfx="Coin ping, soft catch.")
    a.at(0, B)
    fl = mod(B, L=((-0.45, 0.65, -1.25), None, "chest", None, 0, (-40, 0, 0)), head=(6, 0))
    a.at(0.28, fl, "Cubic", "Out").mark(0.28, "VFX_Coin", "SFX_Ping")
    a.at(0.6, mod(B, head=(24, 0)), "Cubic", "InOut")
    ca = mod(B, L=((-0.45, 0.4, -1.3), None, "chest", None, 0, (50, 0, 0)), head=(4, 0))
    a.at(0.88, ca, "Cubic", "Out").mark(0.88, "SFX_Catch")
    a.at(1.4, B)
    out.append(a)

    out.append(throw(C, "Gold_Rain", B, length=1.05, wind=0.38, rel=0.44, weapon="staff", hand="L", style="under",
                     keep_off=True, follow=0.2,
                     desc="Swings a handful of heavy gold coins back low and hurls them up in a high, slow arc that rains "
                          "down on the target area: they hit and slow; allies can pick them up for a small heal.",
                     tell="0.38 s low swing and a very high, slow arc with a gold landing circle: dodge out of the "
                          "circle.",
                     vfx="Gold coin spray with sparkle trails; landing circle decal (VFX_RainZone) from Release.",
                     sfx="Coins jingling on the swing, a heavy metallic rain on impact.").mark(0.44, "VFX_RainZone"))

    a = Anim(C, "Wall_Of_Gold", 1.3, weapon="staff", lag=0.05, phases=(0.55, 0.85),
             desc="Lifts the sceptre and plants it hard in front of him, then raises the left palm: a wall of gold "
                  "bars rises out of the ground in front of the sceptre.",
             tell="0.55 s lift-and-plant; the wall rises over 0.3 s, is huge and has a lot of health but cannot move. "
                  "Walk around it.",
             vfx="Gold bars stack up from the ground with dust and sparkle from Release to 0.85 s.",
             sfx="Sceptre thud, then heavy metal bars stacking.",
             cam="Small shake on Release.")
    a.at(0, B)
    up = mod(B, dy=0.06, ut=(6, 0, 0), R=((1.3, 0.5, -1.1), (0.02, 1, -0.08), "chest", (1, -0.4, 0.4)), head=(4, 0))
    a.at(0.3, up, "Cubic", "In")
    pl = mod(B, dy=-0.25, drx=-3, ut=(-8, 0, 0), R=((1.1, -0.45, -1.35), (0.02, 1, -0.1), "chest", (1, -0.4, 0.4)),
             head=(-4, 0))
    a.at(0.55, pl, "Cubic", "Out").mark(0.55, "Release", "SFX_Thud")
    ra = mod(pl, dy=0.1, ut=(4, 0, 0), L=((-1.25, 1.8, -1.0), None, "chest", None, 0, (-60, 0, 0)), head=(8, 0))
    a.at(0.85, ra, "Cubic", "Out").mark(0.6, "VFX_GoldWall", "SFX_Bars")
    a.at(1.0, ra)
    a.at(1.3, B)
    out.append(a)

    a = Anim(C, "Caravan", 1.5, weapon="staff", lag=0.05, phases=(1.0, 1.02),
             desc="Lowers the sceptre to point at the ground and draws the caravan's path in one slow sweep from his "
                  "left to far right; at Release a camel caravan appears at the start and walks the drawn path, "
                  "blocking and trampling (allies can ride it).",
             tell="The path is drawn on the ground in gold during the sweep (0.3-1.0 s) and stays visible: do not stand "
                  "on it.",
             vfx="Gold path line follows the sceptre tip; caravan assembles from sand and gold at Release.",
             sfx="Sand hiss while drawing, camel bells at Release.")
    a.at(0, B)
    for t, x, yaw in ((0.3, -0.6, 25), (0.65, 0.4, 0), (1.0, 1.3, -25)):
        P = mod(B, dy=-0.1, ut=(-8, yaw, 0), R=((0.9, 0.2, -1.5), (x, -0.55, -1), "chest", (1, -0.4, 0.4), 0, None, "root"),
                head=(-14, yaw * 0.8))
        a.at(t, P, "Cubic", "InOut")
    a.mark(1.0, "Release", "SFX_Bells").mark(0.3, "VFX_PathDraw")
    a.at(1.5, B)
    out.append(a)
    return write_all(MANSA, out)


# =============================================================================================== CHING SHIH
CHING = dict(
    folder="Ching_Shih", name="Ching Shih", epithet="The Pirate Queen", style="Naval commander",
    weapon="sword (a heavy dao, rested on the shoulder between commands).",
    style_anim="A commander on a rolling deck: wide sea-legs stance, shoulders square, the dao resting on her right "
               "shoulder and the left fist on her hip. She fights by command: big arm sweeps that show exactly where "
               "her ship and fleet will strike, then a chop of the blade to give the order. Her body rolls gently "
               "as if the deck moves under her. Light: amber lantern-light, bronze cannon flashes, red flags (VFX).",
    passive="The Code. Allies within 30 studs deal +5% damage. Enemies who flee from you at low health are marked for "
            "5 s. (No animation: aura and mark VFX.)",
    abilities=["Broadside. The side of a spectral junk ship appears for 3 s and fires a line of cannonballs.",
               "Boarding Hook. Hook a target, pull yourself onto them, and stomp.",
               "Red Flag Fleet. Three small ghost boats sail through an area, ramming everyone. On land, they sail "
               "through the air."],
    counterplay="Broadside fires along its side; get to either end of the ship.",
)


def cs_arms(P, k=0.0):
    P.arm("R", (1.15, 0.55, -0.65), (0.1, 0.8, 0.6), "chest", (1, -0.6, 0.3))
    P.arm("L", (-1.75, -0.45, -0.3), None, "chest", pole=(-1, 0, 0.3), hand=(0, 0, 0))
    return P


def cs_base():
    P = stance(y=-0.36, ry=-8, r=(0.15, 0.35, 0), l=(-0.15, -0.35, 0), w=0.25, ut=(0, 4, 0))
    cs_arms(P)
    return P.head(0, 0)


def ching_shih():
    C = "Ching_Shih"
    B = cs_base()
    out = []

    def ret(ref):
        """Blade comes up vertical before settling back on the shoulder (avoids a 180-degree wrist flip)."""
        return mod(B, dy=-0.1, ut=(-4, 0, 0), R=((1.3, 0.7, -1.1), (0.1, 1, 0.1), "chest", (1, -0.6, 0.3)), head=(0, 0),
                   ref=ref)

    def fn(P, s, c):
        P.torso(0, 4, 3 * s)
        cs_arms(P)
        P.head(0, 0, -2 * s, upper_only=True)
    out.append(style_loop(C, "sword", 3.0, fn, lag=0.15,
                          desc="Upper overlay: dao on the right shoulder, left fist on the hip, shoulders rolling gently "
                               "with an imagined deck.",
                          vfx="Amber lantern-glint on the blade.", sfx="Creak of rigging (ambient)."))

    a = Anim(C, "Style_Flourish", 1.35, weapon="sword", lag=0.04, kind="style",
             desc="Levels the dao at the opponent and barks an order, cuts a crisp X in the air, and rests the blade "
                  "back on her shoulder.",
             vfx="Amber X lingers in the air for 0.4 s.", sfx="A sharp shouted order; two blade hisses.")
    a.at(0, B)
    pt = mod(B, ut=(0, -6, 0), R=((0.75, 0.6, -1.75), (0, 0.1, -1), "chest", None, 0, None, "root"), head=(2, 0))
    a.at(0.35, pt, "Cubic", "Out").mark(0.35, "SFX_Order")
    x1 = mod(B, ut=(-6, 14, 0), R=((-0.2, -0.2, -1.5), (-0.7, -0.6, -0.4), "chest", None, 0, None, "root"), head=(0, 0), ref=pt)
    a.at(0.6, x1, "Cubic", "Out").mark(0.6, "VFX_AirX")
    x2 = mod(B, ut=(-4, -10, 0), R=((1.6, 1.4, -0.9), (0.4, 0.8, -0.3), "chest", None, 0, None, "root"), head=(0, 0), ref=x1)
    a.at(0.82, x2, "Cubic", "Out")
    a.at(1.35, B)
    out.append(a)

    a = Anim(C, "Broadside", 1.2, weapon="sword", lag=0.05, phases=(0.78, 0.8),
             desc="Sweeps the left arm flat along a line from her left to her right (the spectral junk's side appears "
                  "along it), raises the dao, then chops it down: 'Fire!' The ship fires a line of cannonballs along "
                  "its side for its 3 s.",
             tell="The ship's hull appears during the sweep (0.15-0.5 s) and the chop gives a clear 'fire' beat. "
                  "Cannons fire along its side only: get to either end of the ship.",
             vfx="VFX_JunkShip: translucent amber junk with bronze cannon ports; muzzle flashes from Release.",
             sfx="Creaking hull, a shouted 'Fire!', a rolling cannon volley.",
             cam="Shake on each volley for nearby players.")
    a.at(0, B)
    s1 = mod(B, dry=12, ut=(0, 30, 0), L=((-2.1, 0.55, -0.9), None, "chest", None, 0, (-40, 0, 0)), head=(0, 30))
    a.at(0.18, s1, "Cubic", "InOut").mark(0.15, "VFX_JunkShip")
    s2 = mod(B, dry=-12, ut=(0, -30, 0), L=((0.1, 0.55, -1.9), None, "chest", None, 0, (-40, 0, 0)), head=(0, -30), ref=s1)
    a.at(0.5, s2, "Cubic", "InOut")
    hi = mod(B, dy=0.05, ut=(6, 0, 0), R=((1.3, 2.2, -0.4), (0.05, 1, 0.1), "chest", (1, -0.3, 0.4)),
             L=((-1.2, 0.3, -1.0), None, "chest"), head=(6, 0), ref=s2)
    a.at(0.66, hi, "Cubic", "In")
    ch = mod(B, dy=-0.3, drx=-4, ut=(-14, 0, 0), R=((0.8, 0.2, -2.0), (0, -0.3, -1), "root"), head=(-2, 0), ref=hi)
    a.at(0.8, ch, "Cubic", "Out").mark(0.78, "Release", "SFX_Fire")
    rc = mod(B, dy=-0.1, ut=(-4, 0, 0), R=((1.3, 0.7, -1.1), (0.1, 1, 0.1), "chest", (1, -0.6, 0.3)), head=(0, 0), ref=ch)
    a.at(0.98, rc, "Cubic", "InOut")
    a.at(1.2, B)
    out.append(a)

    out.append(throw(C, "Boarding_Hook", B, length=0.95, wind=0.34, rel=0.4, weapon="sword", hand="L", style="over",
                     keep_off=True, follow=0.16,
                     desc="Whirls a boarding hook up from her left side and throws it overhand at the target; on a hit "
                          "the rope pulls her to them (physics travel, core airborne pose) and "
                          "Ching_Shih_Boarding_Hook_Stomp plays on arrival.",
                     tell="0.34 s overhand wind with a visible bronze hook; the rope is a straight line: sidestep it or "
                          "put an obstacle in the way.",
                     vfx="Bronze hook with an amber rope trail.", sfx="Rope whirr, hook bite (thunk), rope tightening."))

    a = Anim(C, "Boarding_Hook_Stomp", 0.8, weapon="sword", lag=0.02, phases=(0.12, 0.22),
             desc="Arrival on the hooked target: she comes in airborne with knees tucked and the dao raised, then "
                  "drives down into a heavy two-footed stomp and settles into her sea-legs stance.",
             tell="Only follows a hook that landed; the stomp itself is fast (0.12 s).",
             vfx="Ash-and-water splash ring on the stomp; rope dissolves into amber sparks.",
             sfx="Rushing air, a heavy deck-stomp thud.",
             cam="3-frame hit-stop on hit.")
    air = Pose(B); air.root(1.1, -6, -8, 0)
    air.leg("R", (85, 0, 10), -115, (20, 0, 0)); air.leg("L", (80, 0, -10), -110, (20, 0, 0)); air.torso(-6, 0, 0)
    air.arm("R", (1.3, 2.1, -0.3), (0.05, 0.6, 1), "chest", (1, -0.3, 0.4)); air.arm("L", (-1.4, 0.8, -1.0), None, "chest")
    air.head(-12, 0)
    a.at(0, air)
    st = mod(B, dy=-0.65, drx=-6, ut=(-20, 0, 0), R=((0.9, -0.2, -1.5), (0, -0.7, -1), "chest", None, 0, None, "root"),
             L=((-1.7, 0.2, -0.6), None, "chest"), head=(-10, 0), ref=air)
    a.at(0.16, st, "Cubic", "Out").mark(0.12, "HitStart", "SFX_Stomp").mark(0.22, "HitEnd").mark(0.15, "Footstep")
    a.at(0.4, st)
    a.at(0.6, ret(st), "Cubic", "InOut")
    a.at(0.8, B)
    out.append(a)

    a = Anim(C, "Red_Flag_Fleet", 1.3, weapon="sword", lag=0.05, phases=(0.62, 0.65),
             desc="Raises the dao high like a signal flag, holds a beat, then sweeps it down and forward along the "
                  "line she wants rammed: three small ghost boats sail through the area (through the air on land).",
             tell="0.62 s raised-blade signal and the three boats' amber wakes appearing at the edge of the area before "
                  "they sail. Their paths are straight: step out of the wakes.",
             vfx="Three red-sailed ghost boats with amber hulls; wake lines from Release.",
             sfx="Gong, then creaking hulls and a rush of water/air.")
    a.at(0, B)
    hi = mod(B, dy=0.05, ut=(8, 0, 0), R=((1.3, 2.25, -0.35), (0.05, 1, 0.1), "chest", (1, -0.3, 0.4)),
             L=((-1.75, -0.45, -0.3), None, "chest"), head=(10, 0))
    a.at(0.38, hi, "Cubic", "Out").mark(0.38, "SFX_Gong")
    a.at(0.52, mod(hi, ut=(9, 0, 0)), "Cubic", "In", lag=0.0)
    sw = mod(B, dy=-0.25, drx=-3, ut=(-10, -4, 0), R=((0.8, 0.5, -2.0), (0, -0.1, -1), "root"), head=(0, 0), ref=hi)
    a.at(0.64, sw, "Cubic", "Out").mark(0.62, "Release", "VFX_Fleet")
    a.at(0.9, sw)
    a.at(1.1, ret(sw), "Cubic", "InOut")
    a.at(1.3, B)
    out.append(a)
    return write_all(CHING, out)


# =============================================================================================== TOMOE GOZEN
TOMOE = dict(
    folder="Tomoe_Gozen", name="Tomoe Gozen", epithet="Worth a Thousand", style="Naginata crowd fighter",
    weapon="spear (the naginata, two-handed); bow for Horse Archery.",
    style_anim="A crowd fighter built on reach and rotation: a low, wide chudan stance with the naginata two-handed and "
               "the blade at chest height, ready to sweep in any direction. She turns from the hips and lets the "
               "polearm's length do the work: big, flat arcs, full-circle spins, and a straight-backed, formal "
               "challenge pose. She grows more upright and confident as the crowd around her grows. Light: amber on the "
               "naginata edge, bronze on armour plates.",
    passive="Worth a Thousand. +4% damage and damage reduction for each enemy within 15 studs (max 5). (No animation: "
            "an amber pip per nearby enemy on her armour.)",
    abilities=["Sweeping Arc. A full-circle naginata sweep that knocks enemies down.",
               "Horse Archery. Summon a horse and fire rapid arrows at full gallop for 5 s.",
               "Challenge of Champions. Call out the strongest enemy nearby. You're both pulled into a 10-stud ring for "
               "6 s that no one else can enter."],
    counterplay="Fight her one-on-one; she weakens with fewer enemies around. Her mounted archery can't turn sharply.",
)


def to_arms(P, k=0.0):
    P.arm("R", (0.85, -0.45, -0.55), (-0.3, 0.3 + 0.03 * k, -1), "chest", wspace="root")
    p, d = along(P, 0.95)
    P.arm("L", p, d, "root", pole=(-0.8, -0.8, 0.5))
    return P


def to_base():
    P = stance(y=-0.38, ry=-16, r=(0.12, 0.55, 0), l=(-0.1, -0.55, 0), w=0.18, ut=(-4, -4, 0))
    to_arms(P)
    return P.head(0, 0)


def to_seat(k=0.0, draw=0.0):
    """Mounted archery: k = gallop phase (0 seated, 1 risen), draw = 0 nocked .. 1 full draw."""
    P = astride(spread=28, hip=58, knee=-80, rx=-4 - 4 * k, ut=(-4 * k, -20, 0), rise=0.6 * k)
    P.arm("L", (-0.6, 1.05, -1.85), (1, 0, 0), "chest", roll=90)
    P.arm("R", (-0.2 + 1.25 * draw, 1.1, -1.45 + 1.0 * draw), None, "chest", hand=(0, 0, 0))
    return P.head(2, 18)


def tomoe():
    C = "Tomoe_Gozen"
    B = to_base()
    out = []

    def fn(P, s, c):
        P.torso(-4 + s, -4 + 2 * c, 0)
        to_arms(P, k=s)
        P.head(0, 0, upper_only=True)
    out.append(style_loop(C, "spear", 2.8, fn, lag=0.12,
                          desc="Upper overlay: naginata two-handed in a low chudan, blade at chest height; breath and a "
                               "slight swing of the blade tip as she watches the crowd.",
                          vfx="Amber edge-light on the naginata; one bronze pip per nearby enemy.", sfx="None."))

    a = Anim(C, "Style_Flourish", 1.7, weapon="spear", lag=0.05, kind="style",
             desc="Twirls the naginata overhead in a flat circle (blade passing left, behind, right) and snaps it down "
                  "into chudan with a stamp.",
             vfx="Amber ring trail from the blade during the twirl.", sfx="Whirring polearm, a stamp.")
    a.at(0, B)
    prev = B
    for t, d in ((0.3, (-1, 0.15, -0.3)), (0.55, (-0.2, 0.15, 1)), (0.8, (1, 0.15, 0.2)), (1.02, (0.4, 0.1, -1))):
        P = mod(B, dy=0.02, ut=(4, -4, 0), R=((0.35, 1.7, -0.6), d, "chest", (1, -0.3, 0.4), 0, None, "root"),
                L=((-0.6, 1.4, -0.9), None, "chest"), head=(4, 0), ref=prev)
        a.at(t, P, "Linear")
        prev = P
    a.at(1.3, mod(B, dy=-0.1, ut=(-6, -4, 0), head=(-2, 0)), "Cubic", "Out").mark(1.3, "Footstep", "SFX_Stamp")
    a.at(1.7, B)
    out.append(a)

    # Sweeping Arc: full 360 spin, yaw keyed in 90-degree steps so Roblox's slerp can't take a short cut
    a = Anim(C, "Sweeping_Arc", 1.2, weapon="spear", lag=0.02, phases=(0.38, 0.8),
             desc="Coils low to her left, then spins a full clockwise circle in place with the naginata held out at "
                  "knee height, two-handed at the end of the shaft: everything around her is swept and knocked down. "
                  "Finishes facing the original direction in a low stance.",
             tell="0.38 s low coil with the blade drawn back; the sweep is at knee height and covers all 360 degrees: "
                  "jump it, back out of reach (the naginata is long), or block.",
             vfx="Amber ring trail at knee height; ash kicked up in a circle.", sfx="Long whoosh, impacts.",
             cam="Small shake at HitStart.")
    a.at(0, B)
    low = stance(y=-0.85, rx=0, ry=0, r=(0.2, 0.45, 0), l=(-0.2, -0.45, 0), w=0.25, ut=(-20, 0, 0))
    seed(low, B)
    two_hand(low, (0.95, -0.85, -0.9), (1, -0.25, -0.25), "chest", gap=1.0)
    low.head(-4, 0, stab=0.0)
    mid = Pose(low); seed(mid, B); mid.set("LowerTorso", r=(0, 5, 0), p=(0, -0.6, 0)); mid.torso(-14, 5, 0)
    two_hand(mid, (0.85, -0.7, -0.95), (0.55, -0.25, -0.8), "chest", gap=1.0); mid.head(-4, 0, stab=0.3)
    a.at(0.17, mid, "Cubic", "InOut")
    co = Pose(low); seed(co, mid); co.set("LowerTorso", r=(0, 40, 0), p=(0, -0.8, 0)); co.torso(-18, 20, 0)
    two_hand(co, (0.95, -0.8, -0.5), (1, -0.25, 0.25), "chest", gap=1.0); co.head(-4, 0, stab=0.0)
    a.at(0.34, co, "Cubic", "In")
    for i, yaw in enumerate((-50, -140, -230, -320)):
        P = Pose(low); P.set("LowerTorso", r=(0, yaw, 0), p=(0, -0.85, 0)); P.head(-4, 0, stab=0.0)
        a.at(0.42 + 0.1 * i, P, "Linear", lag=0.0)
    end = Pose(low); end.set("LowerTorso", r=(0, -380, 0), p=(0, -0.8, 0)); end.head(-4, 0, stab=0.0)
    a.at(0.85, end, "Cubic", "Out")
    a.mark(0.38, "HitStart").mark(0.8, "HitEnd").mark(0.4, "SFX_Whoosh", "VFX_SweepRing")
    fin = to_base(); fin.root(-0.38, 0, -376, 0); fin.feet(**fin.fargs); to_arms(fin); fin.head(0, 0)
    a.at(1.2, fin)
    out.append(a)

    seat = to_seat(0, 0)
    out.append(jump_mount(C, "Horse_Archery", B, seat, length=1.0, take=0.28, land=0.62, weapon="bow", apex_y=1.2,
                          desc="Her warhorse gallops in from ash; she vaults into the saddle, swapping the naginata to "
                               "her back for the bow (prop swap at the apex), and nocks the first arrow. Chains into "
                               "Tomoe_Gozen_Horse_Archery_Ride for 5 s.",
                          tell="The horse's arrival and the bow coming up; at full gallop she cannot turn sharply, so "
                               "cut across her path rather than running straight away.",
                          vfx="Horse forms from ash with amber-lit armour at 0.0.",
                          sfx="Hoofbeats and a whinny at 0.0; saddle creak on landing.",
                          cam="Camera pulls back to mount distance on SFX_Land.",
                          ).mark(0.0, "Release", "VFX_HorseSummon").mark(0.4, "VFX_PropSwap"))

    a = Anim(C, "Horse_Archery_Ride", 0.6, loop=True, weapon="bow", lag=0.03, kind="loop",
             desc="Gallop-and-shoot loop: rising and sitting with the stride, she draws to the cheek, looses at 0.3 s "
                  "(one arrow per loop, so rapid fire), and reaches for the next arrow. Arrows fly roughly ahead (she "
                  "aims within the horse's limited turn).",
             tell="Each shot is a visible full draw (0.3 s) along the horse's heading; she cannot turn sharply, so "
                  "flank her.",
             vfx="Amber arrow trails.", sfx="String release at Release, hoofbeats (mount-side).")
    a.at(0.0, to_seat(0, 0), "Cubic", "InOut")
    a.at(0.15, to_seat(1, 0.6), "Cubic", "In")
    a.at(0.29, to_seat(0.5, 1.0), "Cubic", "Out").mark(0.3, "Release")
    a.at(0.45, to_seat(1, 0.2), "Cubic", "InOut")
    out.append(a)

    a = Anim(C, "Challenge_Of_Champions", 1.35, weapon="spear", lag=0.05, phases=(0.6, 0.62),
             desc="Straightens to full height, levels the naginata blade at the strongest enemy nearby and calls them "
                  "out; at Release both are pulled into a 10-stud ring of amber light for 6 s that nobody else can "
                  "enter. She drops back into chudan.",
             tell="The levelled blade and the shout (0.6 s) target one champion, whose name flashes; the ring is "
                  "visible. One-on-one she is at her weakest (no crowd bonus): that is your chance.",
             vfx="VFX_Ring: 10-stud amber ring wall rises at Release.", sfx="A formal challenge shout; a bell-like "
                                                                           "ring as the wall rises.")
    a.at(0, B)
    up = mod(B, dy=0.15, ut=(6, -8, 0), R=((0.75, 0.55, -1.35), (-0.15, 0.05, -1), "chest", None, 0, None, "root"), head=(4, 0))
    p_, d_ = along(up, 0.9)
    up.arm("L", p_, d_, "root", pole=(-0.8, -0.8, 0.5))
    a.at(0.4, up, "Cubic", "Out")
    a.at(0.6, mod(up, ut=(8, -8, 0), head=(8, 0)), "Cubic", "Out").mark(0.6, "Release", "VFX_Ring", "SFX_Challenge")
    a.at(0.95, up)
    a.at(1.35, B)
    out.append(a)
    return write_all(TOMOE, out)


# =============================================================================================== BOND
BOND = dict(
    folder="", name="Historical Bond", epithet="(shared)", style="Bonding any Historical constellation",
    weapon="none.",
    style_anim="Shared by all 20 Historical constellations. A quiet, grounded moment: the player kneels where the fallen "
               "star rises, follows it up with their eyes, reaches for it as it relights in amber, and closes the "
               "hand to the chest. No float, no theatrics (that is Fable's language).",
    passive="", abilities=[], counterplay="",
)


def bond():
    a = Anim("Historical_Bond", "", 3.4, weapon="none", lag=0.08, kind="bond", phases=(2.1, 2.2),
             desc="Bonding a Historical constellation (plays after the final trial, or on purchase from the Star Shop). "
                  "The player kneels on one knee as the fallen star rises out of the ground in a column of amber "
                  "light, follows it upward with the head, rises, reaches up as it relights amber in the sky, then "
                  "closes the fist and brings it to the chest.",
             tell="Not a combat animation (no damage, no i-frames); it can be interrupted by damage like any channel.",
             vfx="VFX_StarRise: amber column out of the ground at 0.3 s; VFX_AmberRelight: the star flares amber and "
                 "bronze in the sky at 2.1 s; amber motes settle into the chest at 2.6 s (VFX_Absorb).",
             sfx="Low earth rumble at 0.3 s, a soft server-wide chime (SFX_Chime) at 2.1 s, a warm hum at 2.6 s.",
             cam="Camera tilts up with the star from 1.0 s, holds on the sky around 2.1 s, returns at 2.8 s.")
    S = stance(y=-0.05, r=(0.05, 0.2, 0), l=(0, -0.2, 0), w=0.08)
    S.arm("R", (1.6, -0.95, -0.35), None, "chest"); S.arm("L", (-1.6, -0.95, -0.35), None, "chest")
    S.head(-20, 0)
    a.at(0, S)
    K = stance(y=-1.05, rx=-4, r=(0.1, 0.9, 0.35), l=(-0.1, -0.45, 0), w=0.12, ut=(-12, 0, 0), rpitch=-40)
    K.arm("R", (1.5, -0.8, -0.6), None, "chest"); K.arm("L", (-0.6, -0.65, -1.2), None, "chest")
    K.head(-35, 0)
    a.at(0.55, K, "Cubic", "InOut").mark(0.3, "VFX_StarRise", "SFX_Rumble")
    K2 = mod(K, ut=(4, 0, 0), head=(20, 0))
    a.at(1.25, K2, "Cubic", "InOut")
    R_ = mod(S, dy=-0.1, ut=(8, 0, 0), R=((1.05, 2.4, -0.7), None, "chest", None, 0, (-20, 0, 0)), head=(38, 0), ref=K2)
    a.at(1.95, R_, "Cubic", "Out")
    a.at(2.15, mod(R_, ut=(9, 0, 0), head=(40, 0)), "Cubic", "In").mark(2.1, "Release", "VFX_AmberRelight", "SFX_Chime")
    F = mod(S, dy=-0.12, ut=(-4, 0, 0), R=((0.35, 0.35, -0.75), None, "chest", None, 0, (40, 0, 0)), head=(-8, 0), ref=R_)
    a.at(2.6, F, "Cubic", "Out").mark(2.6, "VFX_Absorb")
    a.at(3.0, F)
    a.at(3.4, mod(S, head=(0, 0)))
    return write_all(BOND, [a], folder="")


ALL = [galileo, ada, mansa_musa, ching_shih, tomoe, bond]

if __name__ == "__main__":
    import const_historical_lib as L
    for f in ALL:
        f()
    L.report()
