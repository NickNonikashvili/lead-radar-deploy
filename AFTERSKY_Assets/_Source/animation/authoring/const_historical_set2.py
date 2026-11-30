"""Historical constellations, set 2: Boudica, Sun Tzu, Hannibal, Spartacus, Nzinga."""
from const_historical_lib import Anim, Pose, stance, two_hand, upper, write_all, mod, seed
from const_historical_moves import style_loop, throw, astride, jump_mount


def along(P, gap):
    """Point `gap` studs along the right hand's tool from its grip (root space) and the tool direction."""
    gp, d = P.grip_point("R"), P.tool_dir("R")
    return tuple(g + gap * x for g, x in zip(gp, d)), d


# =============================================================================================== BOUDICA
BOUDICA = dict(
    folder="Boudica", name="Boudica", epithet="Queen of the Iceni", style="Aggressive charger",
    weapon="spear (Iceni war spear; Torch Spear throws a burning copy).",
    style_anim="Always leaning into the fight: weight forward on the front foot, shoulders rolled forward, head "
               "down, spear low at the hip ready to drive, free fist clenched. She moves in short surges rather than "
               "steps, and her rhythm is faster than other Historicals (a 1.2 s breathing bounce instead of 3 s). "
               "Every ability starts with a big body commitment that the opponent can see. Light: amber embers.",
    passive="Vengeance. Each time an ally near you is knocked down, gain Fury: +5% damage, stacking 5 times, for 20 s.",
    abilities=["War Chariot. Ride a chariot for 8 s. Trample enemies; the wheels have blades. Real physics: it can crash "
               "and flip.",
               "War Cry. Enemies in front of you have their next action delayed by 0.3 s.",
               "Torch Spear. Throw a burning spear that ignites a line on the ground. Fire spreads across dry grass and "
               "wood."],
    counterplay="Chariots can't turn sharply; stand near walls and let it crash. Fight her on stone or in rain.",
)


def bou_arms(P, k=0.0):
    P.arm("R", (1.0, -0.5 + 0.04 * k, -0.75), (-0.08, 0.15 + 0.05 * k, -1), "chest", wspace="root")
    P.arm("L", (-0.6, 0.15 + 0.04 * k, -1.35), None, "chest", hand=(10, 0, 0))
    return P


def bou_base():
    P = stance(y=-0.38, rx=-4, ry=-14, r=(0.1, 0.55, 0), l=(-0.05, -0.55, 0), w=0.15, ut=(-8, 2, 0))
    bou_arms(P)
    return P.head(-2, 0)


def bou_ride_pose(k=0.0, sway=0.0):
    P = stance(y=-0.6 + 0.07 * k, rz=2 * sway, ry=-10, r=(0.2, 0.45, 0), l=(-0.2, -0.55, 0), w=0.22, ut=(-6, 0, -2 * sway))
    P.arm("L", (-0.35, 0.15, -1.6), None, "chest", hand=(25, 0, 0))
    P.arm("R", (1.35, 1.5, 0.15), (0, -0.2, -1), "chest", (1, -0.2, 0.6), wspace="root")
    return P.head(0, 0)


def boudica():
    C = "Boudica"
    B = bou_base()
    out = []

    def fn(P, s, c):
        P.torso(-8 - 3 * abs(s), 2, 0)
        bou_arms(P, k=c)
        P.head(-2, 0, upper_only=True)
    out.append(style_loop(C, "spear", 1.2, fn, lag=0.06,
                          desc="Upper overlay: shoulders forward, spear low at the hip, left fist up; a quick, "
                               "impatient breathing bounce through the shoulders (1.2 s cycle).",
                          vfx="Amber embers drifting off the spearhead.", sfx="Heavy breathing."))

    a = Anim(C, "Style_Flourish", 1.5, weapon="spear", lag=0.04, kind="style",
             desc="Thrusts the spear straight up and roars, then levels it at the enemy and beckons twice with the "
                  "free hand: 'come on'.",
             vfx="Ember burst off the spearhead at the top.", sfx="Short roar; spear rattle.")
    a.at(0, B)
    up = mod(B, dy=0.05, drx=4, ut=(6, 0, 0), R=((1.3, 2.25, -0.35), (0, 1, 0.1), "chest", (1, -0.3, 0.4)),
             L=((-1.3, 0.6, -1.0), None, "chest", None, 0, (0, 0, 0)), head=(14, 0))
    a.at(0.35, up, "Cubic", "Out").mark(0.35, "SFX_Roar", "VFX_Embers")
    a.at(0.6, up)
    for t, h in ((0.9, (75, 0, 0)), (1.05, (0, 0, 0)), (1.2, (75, 0, 0))):
        a.at(t, mod(B, L=((-0.55, 0.55, -1.75), None, "chest", None, 0, h), head=(-2, 0)), "Cubic", "InOut")
    a.at(1.5, B)
    out.append(a)

    a = Anim(C, "Vengeance", 0.7, priority="Action2", mask="upper", weapon="spear", lag=0.03, kind="passive",
             phases=(0.12, 0.12),
             desc="Fury stack gained (an ally near her was knocked down). Upper-body overlay that plays over anything: "
                  "the shoulders surge forward, the free fist clenches and pulls in, the head snaps toward the fallen "
                  "ally's attacker.",
             tell="Readable buff: each Fury stack adds an amber ember ring on her spear arm (up to 5). Count the rings.",
             vfx="VFX_FuryStack: ember ring on the right forearm; brief amber flash in the eyes.",
             sfx="A short, angry exhale and an ember crackle.")
    Pa = Pose(); Pa.torso(-8, 2, 0); bou_arms(Pa); Pa.head(-2, 0, upper_only=True)
    a.at(0, upper(Pa))
    F = Pose(); F.torso(-16, -4, 0); bou_arms(F); F.arm("L", (-0.45, 0.35, -0.75), None, "chest", hand=(40, 0, 0))
    F.head(6, 0, upper_only=True)
    a.at(0.12, upper(F), "Cubic", "Out").mark(0.12, "VFX_FuryStack", "SFX_Exhale")
    a.at(0.35, upper(F))
    a.at(0.7, upper(Pa))
    out.append(a)

    seat = bou_ride_pose()
    out.append(jump_mount(C, "War_Chariot", B, seat, length=1.0, take=0.3, land=0.62, weapon="spear", apex_y=1.0,
                          desc="Summons the war chariot (it rolls in under her) and leaps up onto its platform, landing "
                               "wide and low with the reins in her left hand and the spear raised overhand. Chains into "
                               "War_Chariot_Ride for 8 s. The chariot is a physics vehicle.",
                          tell="The chariot materialises behind her 0.3 s before she boards; once riding it cannot turn "
                               "sharply: stand by walls and let it crash.",
                          vfx="Chariot assembles from amber sparks and ash (VFX at 0.0); bladed wheels glow bronze.",
                          sfx="Horse whinny and wheel rumble at 0.0; wooden thud on landing.",
                          cam="Camera pulls back to vehicle distance on SFX_Land.",
                          ).mark(0.0, "Release", "VFX_ChariotSummon"))

    a = Anim(C, "War_Chariot_Ride", 0.8, loop=True, weapon="spear", lag=0.05, kind="loop",
             desc="Riding loop on the chariot platform: wide knees absorbing the bumps (two bounces per cycle), reins "
                  "forward in the left hand, spear held overhand ready to stab down at trampled enemies.",
             vfx="Ash spray from the wheels (vehicle-side).", sfx="Wheel rumble and hoofbeats (vehicle-side).")
    for i, (k, sw) in enumerate(((0, 0), (1, 1), (0, 0), (1, -1))):
        a.at(0.2 * i, bou_ride_pose(k, sw), "Cubic", "InOut")
    out.append(a)

    a = Anim(C, "War_Cry", 1.2, weapon="spear", lag=0.04, phases=(0.38, 0.85),
             desc="Draws a huge breath leaning back with the chest lifted, then throws her weight forward and roars, "
                  "arms flung back, head driving at the enemies in front. Enemies inside the front cone have their next "
                  "action delayed by 0.3 s.",
             tell="0.38 s lean-back inhale with the spear lifted, then a visible cone of ash and amber in front of "
                  "her. Stepping out of the front cone (or acting before Release) avoids it.",
             vfx="VFX_RoarCone: amber shock cone 60 degrees wide from Release to 0.85 s; ash blown off the ground.",
             sfx="Deep inhale, then a long war cry.",
             cam="Shake on Release for players inside the cone.")
    a.at(0, B)
    inh = mod(B, dy=0.05, drx=5, ut=(12, 0, 0), R=((1.4, 0.6, -0.4), (0, 0.6, -1), "chest", None, 0, None, "root"),
              L=((-1.4, 0.1, -0.7), None, "chest"), head=(12, 0))
    a.at(0.3, inh, "Cubic", "In").mark(0.05, "SFX_Inhale")
    roar = mod(B, dy=-0.5, drx=-4, ut=(-16, 0, 0), R=((1.9, -0.5, 0.55), (0, 0.9, 0.4), "chest", None, 0, None, "root"),
               L=((-1.95, -0.45, 0.5), None, "chest", None, 0, (-30, 0, 0)), head=(10, 0))
    a.at(0.42, roar, "Cubic", "Out").mark(0.38, "Release", "VFX_RoarCone", "SFX_WarCry")
    a.at(0.85, mod(roar, dy=-0.03, ut=(-14, 0, 0), head=(8, 0)), "Cubic", "InOut")
    a.at(1.2, B)
    out.append(a)

    out.append(throw(C, "Torch_Spear", B, length=1.05, wind=0.42, rel=0.48, weapon="spear", style="over",
                     extra_wind=0.18,
                     desc="Javelin throw of a burning spear: weight back on the rear foot, spear cocked over the "
                          "shoulder, free hand sighting, then hips, chest and arm whip through. The spear ignites a line "
                          "on the ground where it lands; fire spreads on dry grass and wood.",
                     tell="0.42 s cock-back with a burning spear held high (bright amber flame). On stone or in rain the "
                          "fire line does not spread.",
                     vfx="Spear ignites at 0.15 s (VFX_Ignite); flaming trail in flight; burning line on impact.",
                     sfx="Whoosh of ignition, grunt on release, fire roar on impact.").mark(0.15, "VFX_Ignite"))
    return write_all(BOUDICA, out)


# =============================================================================================== SUN TZU
SUNTZU = dict(
    folder="Sun_Tzu", name="Sun Tzu", epithet="The Strategist", style="Traps, deception, control",
    weapon="sword (a straight jian, one-handed; the left hand rests behind the back).",
    style_anim="The calmest body in the game. Upright, feet close, left hand behind the back, jian low and loose with "
               "the tip toward the opponent's knees. He almost never commits his weight: abilities are small, precise "
               "gestures (a stamp, a flick of the wrist, a pointed blade) and he returns to stillness immediately. "
               "The deception is in how little he shows. Light: amber ink-wash strokes.",
    passive="Know Your Enemy. After 10 s of fighting someone, you can see their stamina and posture bars. (No animation: "
            "UI only.)",
    abilities=["Feigned Retreat. Drop a decoy of yourself running away while you turn invisible for 1.5 s. Attacking "
               "breaks it.",
               "Terrain. Create one of three: a pit trap, a caltrop field, or a smoke screen.",
               "Win Without Fighting. Mark a target for 4 s. If they attack you, they are staggered. If they don't, your "
               "cooldowns drop by 3 s."],
    counterplay="Don't chase a fleeing Sun Tzu; it's probably a decoy. When marked, back off and wait 4 s.",
)


def sun_arms(P, k=0.0, c=0.0):
    P.arm("R", (1.05, -0.4, -1.0), (-0.1 + 0.04 * c, -0.25 + 0.04 * k, -1), "chest", wspace="root")
    P.arm("L", (-0.35, -0.6, 0.75), None, "chest", pole=(-1, -0.2, 0.6), hand=(25, 0, 0))
    return P


def sun_base():
    P = stance(y=-0.17, ry=-12, r=(0.05, 0.25, 0), l=(0, -0.3, 0), w=0.06, ut=(2, 6, 0))
    sun_arms(P)
    return P.head(0, 0)


def run_pose(phase, lean=-12):
    """Sprint keys for the decoy: phase 0 = right foot contact, 1 = passing, 2 = left contact, 3 = passing."""
    P = Pose()
    s = 1 if phase in (0, 1) else -1
    contact = phase in (0, 2)
    P.root(-0.02 if contact else 0.18, lean, 0, 0)
    fr, bk = ((40, 0, 0), -25, (-15, 0, 0)), ((-30, 0, 0), -70, (25, 0, 0))
    sw, st = ((15, 0, 0), -105, (20, 0, 0)), ((-5, 0, 0), -20, (10, 0, 0))
    a, b = (fr, bk) if contact else (st, sw)
    P.leg("R" if s > 0 else "L", *a)
    P.leg("L" if s > 0 else "R", *b)
    P.torso(-6, 0, 0)
    sw_ = 40 if contact else 5
    P.arm_fk("R", (-s * sw_, 0, 8), 85, (0, 0, 0))
    P.arm_fk("L", (s * sw_, 0, -8), 85, (0, 0, 0))
    P.set("Head", r=(4, 0, 0))
    return P


def sun_tzu():
    C = "Sun_Tzu"
    B = sun_base()
    out = []

    def fn(P, s, c):
        P.torso(2 + 0.8 * s, 6, 0)
        sun_arms(P, s, c)
        P.head(0, 7 * s, upper_only=True)
    out.append(style_loop(C, "sword", 4.0, fn, lag=0.15,
                          desc="Upper overlay: left hand behind the back, jian low and loose; only a slow breath and a "
                               "slow, measuring turn of the head.",
                          vfx="None (stillness is the tell).", sfx="None."))

    a = Anim(C, "Style_Flourish", 1.6, weapon="sword", lag=0.06, kind="style",
             desc="A short, formal bow with the blade lowered to his side, then he rises and lifts the jian to point "
                  "exactly at the opponent's eyes, holds it, and lowers it again.",
             vfx="Amber ink-stroke along the blade as it rises.", sfx="Soft steel whisper.")
    a.at(0, B)
    bow = mod(B, dy=-0.05, drx=-4, ut=(-22, 6, 0), R=((1.45, -0.65, -0.35), (0.2, -0.6, -1), "chest", None, 0, None, "root"),
              head=(-30, 0), stab=0.3)
    a.at(0.4, bow, "Cubic", "InOut")
    pt = mod(B, dy=0.02, ut=(2, -6, 0), R=((0.75, 0.75, -1.75), (-0.05, 0.03, -1), "chest", None, 0, None, "root"),
             head=(0, 0))
    a.at(0.85, pt, "Cubic", "Out").mark(0.85, "VFX_InkStroke")
    a.at(1.2, pt)
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "Feigned_Retreat", 0.75, weapon="sword", lag=0.03, phases=(0.15, 0.4),
             desc="A sudden half-turn as if to flee: at Release a decoy of him sprints away (using "
                  "Sun_Tzu_Feigned_Retreat_Decoy) while he sinks into a low, quiet crouch and fades out (invisible "
                  "for 1.5 s; attacking breaks it). Ends back in his calm stance.",
             tell="The half-turn and a puff of ink at Release; the decoy is the obvious runner. The real Sun Tzu is "
                  "usually still near where the decoy started.",
             vfx="VFX_InkPuff at Release; he fades (dither) from 0.18 to 0.4 s; faint amber shimmer while invisible.",
             sfx="Quick cloth swish; footsteps of the decoy only.")
    a.at(0, B)
    tn = mod(B, dy=-0.15, dry=30, ut=(-6, 20, 0), head=(0, 0), stab=0.3)
    a.at(0.15, tn, "Cubic", "Out").mark(0.15, "Release", "VFX_InkPuff", "SFX_Swish").mark(0.18, "VFX_FadeOut")
    cr = mod(B, dy=-0.6, drx=-6, ut=(-14, 6, 0), head=(-4, 0))
    a.at(0.4, cr, "Cubic", "InOut")
    a.at(0.75, B)
    out.append(a)

    a = Anim(C, "Feigned_Retreat_Decoy", 0.66, loop=True, priority="Movement", weapon="sword", lag=0.0, kind="loop",
             desc="Sprint loop played by the decoy (not by Sun Tzu). Deliberate tell for skilled players: the decoy's "
                  "arms swing in perfect mirror symmetry and its head never glances back, which a real fleeing player "
                  "almost always does.",
             tell="Perfectly symmetrical arm swing and a locked, forward-staring head.",
             vfx="Decoy has a faint ink-wash edge; it bursts into ink on any hit.", sfx="Footsteps.")
    for i in range(4):
        a.at(0.165 * i, run_pose(i), "Linear")
    a.mark(0.0, "Footstep").mark(0.33, "Footstep")
    out.append(a)

    a = Anim(C, "Terrain_Pit", 0.95, weapon="sword", lag=0.04, phases=(0.42, 0.46),
             desc="Lifts the right knee and stamps the heel down; the left hand leaves his back and sweeps down at "
                  "the target spot. A camouflaged pit trap opens there.",
             tell="0.42 s knee-lift and stamp, and the ground at the spot ripples with amber ink for 0.3 s before it "
                  "settles into a faint outline (traps are readable if you look).",
             vfx="VFX_TrapOutline at Release: ink circle, fading to a faint amber outline.",
             sfx="Heel stamp, earth shifting.")
    a.at(0, B)
    lift = mod(B, dy=0.08, ut=(4, 6, 0), feet=dict(free=("R",)), legs={"R": ((55, 0, 4), -75, (20, 0, 0))},
               L=((-1.2, 0.2, -0.9), None, "chest"), head=(-6, 0))
    a.at(0.3, lift, "Cubic", "In")
    st = mod(B, dy=-0.35, drx=-4, ut=(-12, 6, 0), L=((-0.7, -1.35, -1.7), None, "root", None, 0, (-30, 0, 0)), head=(-16, 0))
    a.at(0.42, st, "Cubic", "Out").mark(0.42, "Release", "Footstep", "VFX_TrapOutline", "SFX_Stamp")
    a.at(0.62, st)
    a.at(0.95, B)
    out.append(a)

    out.append(throw(C, "Terrain_Caltrops", B, length=0.85, wind=0.3, rel=0.36, weapon="sword", hand="L", style="side",
                     keep_off=True, follow=0.14,
                     desc="Brings the left hand out from behind his back and scatters a fan of caltrops with a flat "
                          "sidearm sweep across the ground in front of him.",
                     tell="0.3 s sweep; the caltrops are visible bronze glints on the ground (walk around, or dash "
                          "over; they slow and chip).",
                     vfx="Bronze glints scatter in a 6-stud fan at Release.", sfx="Metallic patter."))

    a = Anim(C, "Terrain_Smoke", 0.75, weapon="sword", lag=0.03, phases=(0.3, 0.34),
             desc="Lifts a smoke ball from behind his back and dashes it down at his own feet, crouching into the "
                  "cloud as it billows up.",
             tell="0.3 s, very small motion: the read is the cloud itself (it blocks vision; it does not hide sound).",
             vfx="VFX_Smoke: grey-amber smoke dome, 10 studs, from Release.",
             sfx="Clay pop and a hiss.")
    a.at(0, B)
    a.at(0.18, mod(B, dy=0.03, ut=(4, 4, 0), L=((-1.15, 0.85, -0.7), None, "chest"), head=(-4, 0)), "Cubic", "In")
    sm = mod(B, dy=-0.5, drx=-6, ut=(-16, 6, 0), L=((-0.7, -1.6, -1.0), None, "root", None, 0, (-40, 0, 0)), head=(-10, 0))
    a.at(0.3, sm, "Cubic", "Out").mark(0.3, "Release", "VFX_Smoke", "SFX_Pop")
    a.at(0.5, sm)
    a.at(0.75, B)
    out.append(a)

    a = Anim(C, "Win_Without_Fighting", 1.2, weapon="sword", lag=0.05, phases=(0.4, 0.42),
             desc="Raises the jian to point at the target's eyes (the mark lands at Release), then deliberately lowers "
                  "the blade point-down and puts the left hand back behind him: an open invitation to attack.",
             tell="An amber mark above the target for 4 s and Sun Tzu visibly lowering his weapon. Back off and wait "
                  "4 s; attacking him staggers you.",
             vfx="VFX_Mark: amber ink-brush circle above the target's head with a 4 s countdown stroke.",
             sfx="Brush stroke; a single low drum beat.")
    a.at(0, B)
    pt = mod(B, dy=0.02, ut=(2, -6, 0), R=((0.75, 0.75, -1.75), (-0.05, 0.03, -1), "chest", None, 0, None, "root"),
             head=(0, 0))
    a.at(0.36, pt, "Cubic", "Out").mark(0.4, "Release", "VFX_Mark", "SFX_Drum")
    a.at(0.55, pt)
    low = mod(B, dy=0.02, ut=(4, 6, 0), R=((1.3, -0.5, -0.5), (0.1, -1, -0.2), "chest", None, 0, None, "root"), head=(2, 0))
    a.at(0.95, low, "Cubic", "InOut")
    a.at(1.2, low)
    out.append(a)
    return write_all(SUNTZU, out)


# =============================================================================================== HANNIBAL
HANNIBAL = dict(
    folder="Hannibal", name="Hannibal", epithet="The Mountain Crosser", style="Heavy mounted bruiser",
    weapon="spear (an elephant-tusk glaive, used two-handed; Pincer throws two spectral spears).",
    style_anim="Mass. Wide, low, square stance with the hunched shoulders of a big man in armour; the glaive held "
               "across the body two-handed. He never hurries: windups are long but every motion lands with the whole "
               "body, and recoveries settle heavily (hip drop and a slow return). Mounted, he sways with the animal "
               "instead of fighting it. Light: bronze on the glaive, amber frost-breath.",
    passive="Over the Mountains. Snow, ice and steep terrain never slow you. Climbing costs half stamina. (No animation: "
            "locomotion speed rules.)",
    abilities=["War Elephant. Ride an armored elephant for 10 s. Enormous mass: it tramples through everything.",
               "Pincer. Throw two spears that curve inward and converge on a single point.",
               "Fire and Vinegar. Shatter rock or ice in front of you, destroying cover and creating rubble."],
    counterplay="The elephant is huge and slow to turn; fight in tight streets and doorways. Pincer's meeting point is "
                "telegraphed; step forward or back, not sideways.",
)


def han_arms(P, k=0.0):
    P.arm("R", (0.7, -0.5 + 0.03 * k, -0.75), (-1, 0.5 + 0.03 * k, -0.6), "chest", wspace="root")
    p, d = along(P, 0.95)
    P.arm("L", p, d, "root", pole=(-0.8, -0.8, 0.5))
    return P


def han_base():
    P = stance(y=-0.42, ry=-10, r=(0.15, 0.6, 0), l=(-0.1, -0.5, 0), w=0.22, ut=(-6, 0, 0))
    han_arms(P)
    return P.head(-2, 0)


def han_seat(k=0.0, sway=0.0):
    P = astride(y=-0.35 + 0.06 * k, spread=40, hip=55, knee=-60, rz=5 * sway, ry=3 * sway, ut=(-2, 0, -4 * sway))
    han_arms(P, k)
    return P.head(-2, 0)


def hannibal():
    C = "Hannibal"
    B = han_base()
    out = []

    def fn(P, s, c):
        P.torso(-6 + 2 * s, 0, 0)
        han_arms(P, k=s)
        P.head(-2, 0, upper_only=True)
    out.append(style_loop(C, "spear", 3.6, fn, lag=0.15,
                          desc="Upper overlay: glaive across the body two-handed, shoulders hunched; a slow, heavy breath "
                               "that rolls the shoulders up and down.",
                          vfx="Amber frost-breath puffs every exhale (cold regions).", sfx="Heavy breathing."))

    a = Anim(C, "Style_Flourish", 1.5, weapon="spear", lag=0.05, kind="style",
             desc="Stands the glaive upright and drives its butt into the ground, then beats his chest twice with the "
                  "left fist, slow and heavy.",
             vfx="Ground-crack decal at the butt; frost puff on each chest beat.", sfx="Butt thud; two dull armour thumps.")
    a.at(0, B)
    pl = mod(B, dy=-0.2, ut=(-4, -6, 0), R=((1.3, 0.15, -1.0), (0.05, 1, -0.05), "chest", (1, -0.6, 0.3)),
             L=((-0.9, 0.2, -1.1), None, "chest"), head=(-4, 0))
    a.at(0.35, pl, "Cubic", "Out").mark(0.35, "SFX_Thud")
    for t in (0.75, 1.05):
        a.at(t - 0.13, mod(pl, L=((-1.2, 0.5, -1.2), None, "chest", None, 0, (20, 0, 0)), head=(-2, 0)), "Cubic", "In")
        a.at(t, mod(pl, ut=(-6, -2, 0), L=((-0.35, 0.45, -0.6), None, "chest", None, 0, (20, 0, 0)), head=(-2, 0)),
             "Cubic", "Out").mark(t, "SFX_ChestBeat")
    a.at(1.5, B)
    out.append(a)

    seat = han_seat()
    out.append(jump_mount(C, "War_Elephant", B, seat, length=1.3, take=0.38, land=0.8, weapon="spear", apex_y=1.7,
                          desc="The armoured elephant rises out of ash beside him and kneels; he vaults up onto its "
                               "neck and settles astride with the glaive held across the saddle. Chains into War_Elephant_Ride for 10 s.",
                          tell="The elephant's arrival is huge and loud; once mounted it turns slowly: use tight streets "
                               "and doorways.",
                          vfx="Elephant assembles from bronze-lit ash at 0.0; frost breath from the trunk.",
                          sfx="Trumpet call at 0.0; heavy thud as he lands.",
                          cam="Camera pulls back to vehicle distance on SFX_Land.",
                          ).mark(0.0, "Release", "VFX_ElephantSummon", "SFX_Trumpet"))

    a = Anim(C, "War_Elephant_Ride", 1.6, loop=True, weapon="spear", lag=0.08, kind="loop",
             desc="Riding loop astride the elephant's neck: a slow side-to-side sway that follows the animal's heavy "
                  "gait, glaive held two-handed across the saddle, ready to sweep at anyone the elephant passes.",
             vfx="Elephant-side.", sfx="Elephant-side (heavy footfalls).")
    for i, (k, sw) in enumerate(((0, 1), (1, 0), (0, -1), (1, 0))):
        a.at(0.4 * i, han_seat(k, sw), "Cubic", "InOut")
    out.append(a)

    a = Anim(C, "Pincer", 1.4, weapon="spear", lag=0.04, phases=(0.42, 0.74),
             desc="Throws two spectral spears in quick succession, right arm then left, each angled outward so they "
                  "curve back in and converge on one point. The meeting point is marked on the ground from the start.",
             tell="An amber X marks the meeting point from frame 0, 0.42 s before the first spear is even thrown, and "
                  "stays until they converge. The spears close from both sides: step forward or back, not sideways.",
             vfx="VFX_PincerMark at 0.0; two bronze spear trails curving inward; ash burst at the meeting point.",
             sfx="Two heavy throws, a whistling pair, a crack on convergence.")
    a.at(0, B).mark(0.0, "VFX_PincerMark")
    c1 = mod(B, dy=-0.05, drx=3, dry=-18, ut=(4, -26, 4), R=((1.6, 1.55, 0.7), (0.25, 0.3, -1), "chest", (0.9, -0.6, 0.6), 0, None, "root"),
             L=((-0.5, 1.0, -2.0), None, "root"), head=(-2, 0))
    a.at(0.32, c1, "Cubic", "In")
    r1 = mod(B, dy=-0.25, drx=-4, dry=8, ut=(-10, 18, 0), R=((0.55, 1.0, -2.0), (0.3, 0.05, -1), "root"),
             L=((-1.6, 1.5, 0.6), (-0.25, 0.3, -1), "chest", None, 0, None, "root"), head=(-2, 0), ref=c1)
    a.at(0.42, r1, "Cubic", "Out").mark(0.42, "Release")
    c2 = mod(B, dy=-0.1, drx=2, dry=16, ut=(2, 26, -4), R=((0.6, 0.3, -1.6), (0, -0.2, -1), "root"),
             L=((-1.6, 1.55, 0.7), (-0.25, 0.3, -1), "chest", None, 0, None, "root"), head=(-2, 0), ref=r1)
    a.at(0.62, c2, "Cubic", "In")
    r2 = mod(B, dy=-0.28, drx=-4, dry=-8, ut=(-10, -20, 0), L=((-0.55, 1.0, -2.0), (-0.3, 0.05, -1), "root"),
             R=((1.2, -0.2, -0.6), (0, 0.4, -1), "chest", None, 0, None, "root"), head=(-2, 0), ref=c2)
    a.at(0.74, r2, "Cubic", "Out").mark(0.74, "Release")
    a.at(0.95, mod(r2, ut=(-12, -14, 0), head=(-4, 0)), "Cubic", "InOut")
    a.at(1.4, B)
    out.append(a)

    a = Anim(C, "Fire_And_Vinegar", 1.35, weapon="spear", lag=0.05, phases=(0.58, 0.7),
             desc="Raises the glaive two-handed high overhead (the shaft head glowing with fire), then brings the butt "
                  "end down in a full-body smash on the rock or ice in front of him: it splits with a hiss of vinegar "
                  "steam and collapses into physics rubble.",
             tell="Slow 0.55 s raise with a fire-lit glaive held high; the target cover glows amber along its cracks "
                  "for that time. Don't stand behind (or on) that cover.",
             vfx="Fire along the shaft from 0.1 s; cracks glow on the target; steam + ash burst and rubble at HitStart.",
             sfx="Fire roar, then a huge stone crack and a vinegar hiss.",
             cam="Strong shake at HitStart; 3-frame hit-stop.")
    a.at(0, B).mark(0.1, "VFX_FireShaft")
    up = mod(B, dy=0.05, drx=4, ut=(10, 0, 0), TH=((0.0, 1.4, -0.85), (0.1, 0.8, 0.9), "chest", 0.5), head=(-8, 0))
    a.at(0.5, up, "Cubic", "Out")
    a.at(0.56, mod(up, dy=0.02, ut=(12, 0, 0), head=(-10, 0)), "Cubic", "In", lag=0.0)
    sm = mod(B, dy=-0.75, drx=-6, ut=(-28, 0, 0), TH=((0.1, -0.55, -1.95), (0, -0.9, -0.6), "root", 0.5), head=(-10, 0), ref=up)
    a.at(0.66, sm, "Cubic", "Out").mark(0.58, "HitStart", "Release").mark(0.7, "HitEnd").mark(0.64, "SFX_Crack", "VFX_Shatter")
    a.at(0.9, mod(sm, dy=0.05, head=(-8, 0)))
    a.at(1.35, B)
    out.append(a)
    return write_all(HANNIBAL, out)


# =============================================================================================== SPARTACUS
SPARTACUS = dict(
    folder="Spartacus", name="Spartacus", epithet="The Unchained", style="Gladiator, comeback fighter",
    weapon="sword (gladius, right hand). A length of broken chain is wrapped round the left forearm (Net and Chain "
           "Whip use it); no chain prop exists in the preview set.",
    style_anim="Arena fighter: low, wide, crouched, constantly shifting weight shoulder to shoulder like he is reading "
               "a crowd as well as an opponent. Gladius short and close at the hip, chain-wrapped left forearm up as a "
               "guard. He plays to an audience (big open-chest taunts) and gets visibly more aggressive when hurt. "
               "Light: amber sparks off the chain.",
    passive="Unbroken. Below 25% health, you deal 20% more posture damage and stuns on you last half as long.",
    abilities=["Net. Throw a weighted net (cloth physics) that slows and tangles. The target must cut free or mash out.",
               "Rise Up. Nearby downed allies get up instantly with 25% health. Once per 60 s.",
               "Chain Whip. Swing a broken chain to yank an enemy toward you, or yank yourself toward a wall or ledge."],
    counterplay="Finish him fast or not at all; he gets stronger when low. The net is slow in the air; sidestep early.",
)


def spa_arms(P, k=0.0):
    P.arm("R", (1.05, -0.35, -0.95), (0, 0.1 + 0.04 * k, -1), "chest", wspace="root")
    P.arm("L", (-0.35, 0.9 + 0.04 * k, -1.1), None, "chest", pole=(-1, -0.6, 0.3), hand=(20, 0, 0))
    return P


def spa_base():
    P = stance(y=-0.5, rx=-3, ry=-18, r=(0.12, 0.55, 0), l=(-0.1, -0.55, 0), w=0.18, ut=(-8, 4, 0))
    spa_arms(P)
    return P.head(-4, 0)


def spartacus():
    C = "Spartacus"
    B = spa_base()
    out = []

    def fn(P, s, c):
        P.torso(-8, 4 + 5 * s, 3 * s)
        spa_arms(P, k=c)
        P.head(-4, 0, upper_only=True)
    out.append(style_loop(C, "sword", 2.0, fn, lag=0.1,
                          desc="Upper overlay: low guard, gladius at the hip, chain arm up; the shoulders shift side to "
                               "side, reading the opponent (and the crowd).",
                          vfx="Occasional amber spark off the chain links.", sfx="Chain clink on each shift."))

    a = Anim(C, "Style_Flourish", 1.6, weapon="sword", lag=0.05, kind="style",
             desc="Crowd taunt: throws both arms wide with the chest open and the head back, then beats his chest twice "
                  "with the chain-wrapped fist.",
             vfx="Amber spark burst off the chain on each chest beat.", sfx="Roar; two chain-heavy thumps.")
    a.at(0, B)
    op = mod(B, dy=0.12, drx=4, ut=(10, 0, 0), R=((2.35, 1.0, -0.4), (0.4, 1, -0.2), "chest", None, 0, None, "root"),
             L=((-2.35, 1.0, -0.4), None, "chest", None, 0, (0, 0, 0)), head=(18, 0))
    a.at(0.38, op, "Cubic", "Out").mark(0.38, "SFX_Roar")
    a.at(0.7, op)
    for t in (0.95, 1.2):
        a.at(t - 0.12, mod(B, L=((-1.3, 0.8, -1.0), None, "chest", None, 0, (30, 0, 0)), head=(-2, 0)), "Cubic", "In")
        a.at(t, mod(B, ut=(-10, 0, 0), L=((-0.35, 0.4, -0.6), None, "chest", None, 0, (30, 0, 0)), head=(-2, 0)),
             "Cubic", "Out").mark(t, "SFX_ChainThump")
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "Unbroken", 0.95, priority="Action2", mask="upper", weapon="sword", lag=0.03, kind="passive",
             phases=(0.3, 0.3),
             desc="Plays once when he drops below 25% health. Upper-body overlay: the wrists come together in front of "
                  "him as if still chained, then he wrenches them apart, the chest arches and he roars. From here he "
                  "deals more posture damage and shrugs stuns off twice as fast.",
             tell="Unmissable: broken chain links fly off at Release and an amber glow stays on his arms while below "
                  "25%. Finish him fast or disengage.",
             vfx="VFX_ChainSnap: chain links burst outward; persistent amber arm-glow (Unbroken state).",
             sfx="Iron snap, then a roar.")
    Pa = Pose(); Pa.torso(-8, 4, 0); spa_arms(Pa); Pa.head(-4, 0, upper_only=True)
    a.at(0, upper(Pa))
    wr = Pose(); wr.torso(-14, 0, 0)
    wr.arm("R", (0.15, 0.15, -1.2), (0, 0.6, -1)); wr.arm("L", (-0.15, 0.15, -1.2), None, hand=(30, 0, 0))
    wr.head(-12, 0, upper_only=True)
    a.at(0.22, upper(wr), "Cubic", "In")
    br = Pose(); br.torso(10, 0, 0); seed(br, wr)
    br.arm("R", (2.3, 0.6, -0.4), (0.4, 0.8, -0.4)); br.arm("L", (-2.3, 0.6, -0.4), None, hand=(0, 0, 0))
    br.head(16, 0, upper_only=True)
    a.at(0.32, upper(br), "Cubic", "Out").mark(0.3, "Release", "VFX_ChainSnap", "SFX_Snap")
    a.at(0.6, upper(br))
    a.at(0.95, upper(Pa))
    out.append(a)

    out.append(throw(C, "Net", B, length=1.1, wind=0.42, rel=0.48, weapon="sword", hand="L", style="side",
                     keep_off=True, extra_wind=0.2, follow=0.18,
                     desc="Swings the weighted net back low on his left side, then flings it in a flat, spinning "
                          "sidearm arc. The net (cloth physics) slows and tangles; the target must cut free or mash out.",
                     tell="0.42 s visible wind-back with the net bunched in the left hand; the net is slow in the air: "
                          "sidestep early, not late.",
                     vfx="Net unfurls into a weighted disc with amber-lit weights.",
                     sfx="Rope whirr, then a heavy cloth whump on hit."))

    a = Anim(C, "Rise_Up", 1.3, weapon="sword", lag=0.05, phases=(0.45, 0.5),
             desc="Drops to one knee and slams the chain-wrapped fist into the ground (downed allies nearby get up "
                  "with 25% health), then surges up raising the gladius high.",
             tell="0.45 s kneel-and-slam with an amber shockwave; mostly an ally effect, so kill downed allies "
                  "before he reaches them. Once per 60 s.",
             vfx="VFX_RallyShock: amber ring from the fist; revived allies rise in a column of ash-sparks.",
             sfx="Fist impact, chain rattle, a rallying shout.")
    a.at(0, B)
    kn = stance(y=-1.05, rx=-6, ry=-18, r=(0.12, 0.85, 0.35), l=(-0.1, -0.5, 0), w=0.18, ut=(-26, 4, 0), rpitch=-40)
    seed(kn, B)
    kn.arm("R", (1.25, -0.1, -0.6), (0, 0.3, -1), "chest", wspace="root"); kn.arm("L", (-0.55, -1.75, -1.35), None, "root", hand=(10, 0, 0))
    kn.head(-20, 0)
    a.at(0.45, kn, "Cubic", "Out").mark(0.45, "Release", "VFX_RallyShock", "SFX_Impact")
    a.at(0.62, kn)
    up = mod(B, dy=0.15, drx=4, ut=(8, 0, 0), R=((1.3, 2.25, -0.3), (0, 1, 0.1), "chest", (1, -0.3, 0.4)),
             L=((-1.2, 0.4, -0.9), None, "chest", None, 0, (30, 0, 0)), head=(14, 0))
    a.at(0.95, up, "Cubic", "Out").mark(0.95, "SFX_Shout")
    a.at(1.3, B)
    out.append(a)

    def chain_whip(short, self_pull, length):
        a = Anim(C, short, length, weapon="sword", lag=0.04, phases=(0.42, 0.52),
                 desc=("Whirls the broken chain overhead with the left arm and lashes it at a wall or ledge, then is "
                       "yanked toward it: the body pitches forward and the legs tuck as physics pulls him (the core "
                       "fall/ledge animations take over on arrival)." if self_pull else
                       "Whirls the broken chain overhead with the left arm, lashes it forward to wrap the target, then "
                       "plants and hauls back with his whole body to yank them in."),
                 tell="A full overhead whirl (0.42 s) before the lash: the chain's reach is short and it travels in a "
                      "straight line, so sidestep the lash or stay out of range.",
                 vfx="Amber spark trail on the chain; links glow where they wrap.",
                 sfx="Chain whirr, crack on the lash, " + ("a heavy yank." if not self_pull else "a jolt and rushing air."))
        a.at(0, B)
        w1 = mod(B, dy=0.02, ut=(4, 10, 0), L=((-1.6, 1.85, 0.45), None, "chest", None, 0, (20, 0, 0)), head=(-2, 0))
        a.at(0.18, w1, "Cubic", "InOut").mark(0.05, "SFX_Whirr")
        w2 = mod(B, dy=0.0, ut=(6, 16, 0), L=((-0.5, 2.25, -0.4), None, "chest", None, 0, (20, 0, 0)), head=(-2, 0), ref=w1)
        a.at(0.32, w2, "Cubic", "In")
        la = mod(B, dy=-0.25, drx=-4, dry=10, ut=(-10, -14, 0), L=((-0.55, 0.7, -2.15), None, "root", None, 0, (-10, 0, 0)),
                 head=(-2, 0), ref=w2)
        a.at(0.44, la, "Cubic", "Out").mark(0.42, "Release", "HitStart", "SFX_Crack").mark(0.52, "HitEnd")
        if self_pull:
            fl = mod(la, dy=0.55, drx=-14, ut=(-12, -10, 0), feet=dict(free=("R", "L")),
                     legs={"R": ((70, 0, 6), -110, (20, 0, 0)), "L": ((80, 0, -6), -100, (20, 0, 0))},
                     L=((-0.5, 0.9, -2.1), None, "root", None, 0, (-10, 0, 0)), head=(4, 0))
            a.at(0.66, fl, "Cubic", "Out").mark(0.62, "VFX_Yank")
            a.at(0.85, mod(fl, dy=0.1, head=(6, 0)))
            a.at(length, B)
        else:
            yk = mod(B, dy=-0.4, drx=7, dry=-6, ut=(8, 22, 0), L=((-1.6, 0.3, -0.8), None, "chest", None, 0, (40, 0, 0)),
                     head=(-4, 0), ref=la)
            a.at(0.68, yk, "Cubic", "Out").mark(0.65, "VFX_Yank", "SFX_Yank")
            a.at(0.85, yk)
            a.at(length, B)
        return a
    out.append(chain_whip("Chain_Whip", False, 1.25))
    out.append(chain_whip("Chain_Whip_Self", True, 1.05))
    return write_all(SPARTACUS, out)


# =============================================================================================== NZINGA
NZINGA = dict(
    folder="Nzinga", name="Nzinga", epithet="The Queen Who Would Not Kneel", style="Guerrilla ambusher",
    weapon="axe (one of her twin throwing axes; the preview set has a single axe, the second is in the left hand "
           "in-game for Twin Axes).",
    style_anim="Two bodies in one kit. In ambush she is low, coiled and silent: deep crouch, axe hidden behind the hip, "
               "free hand forward feeling the space, head scanning slowly. When she stands her ground she becomes "
               "completely upright, chin high, and refuses to lower herself even when hit (stumbles, never falls). "
               "Transitions between the two are sudden. Light: bronze on the axe edges, amber in the eyes from hiding.",
    passive="Equal Ground. You can't be knocked flat: ragdolls become stumbles. You deal 15% more damage to enemies "
            "standing above you.",
    abilities=["Guerrilla. Dash into foliage, water or shadow and stay hidden while still. Your first strike from hiding "
               "breaks posture.",
               "Will Not Kneel. A counter-stance. If a heavy attack hits you during it, its force is thrown back at the "
               "attacker.",
               "Twin Axes. Throw both axes; they curve back like boomerangs and can hit twice."],
    counterplay="Use reveal abilities or fight in open ground. Feint into the counter-stance and then grab.",
)


def nz_arms(P, k=0.0):
    P.arm("R", (1.4, -0.65, 0.15), (0.1, -0.12, 1), "chest", (1, -0.3, 0.6), wspace="root")
    P.arm("L", (-0.6, 0.0 + 0.04 * k, -1.4), None, "chest", hand=(-20, 0, 0))
    return P


def nz_base():
    P = stance(y=-0.62, rx=-6, ry=-15, r=(0.12, 0.55, 0), l=(-0.1, -0.6, 0), w=0.2, ut=(-12, 0, 0))
    nz_arms(P)
    return P.head(-2, 0)


def nz_hidden(k=0.0):
    P = stance(y=-1.25, rx=-10, ry=-15, r=(0.15, 0.45, 0), l=(-0.15, -0.5, 0), w=0.25, ut=(-24 + 1.5 * k, 0, 0))
    P.arm("R", (0.9, -0.4, -0.6), (0.1, 0.0, 1), "chest", (1, -0.3, 0.6), wspace="root")
    P.arm("L", (-0.6, -0.9, -1.0), None, "chest", hand=(-10, 0, 0))
    return P.head(-4, 0)


def nz_upright():
    P = stance(y=-0.18, ry=-8, r=(0.08, 0.4, 0), l=(-0.05, -0.4, 0), w=0.12, ut=(4, 0, 0))
    P.arm("R", (0.55, 0.65, -1.25), (-1, 0.15, -0.1), "chest", wspace="root")
    P.arm("L", (-0.85, 0.75, -1.45), None, "chest", hand=(-70, 0, 0))
    return P.head(8, 0)


def nzinga():
    C = "Nzinga"
    B = nz_base()
    out = []

    def fn(P, s, c):
        P.torso(-12 + s, 0, 0)
        nz_arms(P, k=s)
        P.head(-2, 16 * c, upper_only=True)
    out.append(style_loop(C, "axe", 3.0, fn, lag=0.12,
                          desc="Upper overlay: low and coiled, axe hidden behind the right hip, left hand forward; the "
                               "head scans slowly left and right.",
                          vfx="Faint amber eye-glint at each end of the scan.", sfx="None."))

    a = Anim(C, "Style_Flourish", 1.6, weapon="axe", lag=0.06, kind="style",
             desc="Rises out of the crouch to full height, sets the axe head down by her side, and slowly lifts her chin "
                  "to look down at the opponent: she will not kneel.",
             vfx="Bronze glint on the axe as it touches down.", sfx="Axe tap; a slow exhale.")
    a.at(0, B)
    st = stance(y=-0.12, ry=-6, r=(0.05, 0.3, 0), l=(0, -0.3, 0), w=0.1, ut=(2, 0, 0)); seed(st, B)
    st.arm("R", (1.6, -0.75, -0.5), (0.05, -1, -0.15), "chest", wspace="root"); st.arm("L", (-1.55, -0.65, -0.35), None, "chest")
    st.head(-2, 0)
    a.at(0.6, st, "Cubic", "InOut").mark(0.6, "SFX_Tap")
    a.at(1.1, mod(st, head=(12, 0)), "Cubic", "InOut")
    a.at(1.6, B)
    out.append(a)

    a = Anim(C, "Equal_Ground", 0.95, weapon="axe", lag=0.03, kind="passive", phases=(0.0, 0.5),
             desc="Replaces the knockdown/ragdoll reaction. The hit snaps her torso back and she staggers two steps, "
                  "catches herself with her left hand an inch off the ground, and rises straight back into stance.",
             tell="Opponents see a stumble, not a ragdoll: no knockdown follow-ups (no ground attacks, no wall-splat "
                  "combos off a launch). Plan around it.",
             vfx="Ash scuff marks under the feet.", sfx="Two scuffing steps, a sharp breath.")
    sn = mod(B, dy=0.05, drx=10, ut=(16, 0, 6), L=((-1.9, 0.8, -0.3), None, "chest", None, 0, (0, 0, 0)), head=(10, 0))
    a.at(0, B)
    a.at(0.1, sn, "Cubic", "Out")
    s1 = mod(B, dy=-0.25, drx=6, feet=dict(l=(-0.1, 0.15, 0)), ut=(8, 0, 0), head=(4, 0))
    a.at(0.28, s1, "Cubic", "InOut").mark(0.28, "Footstep")
    c = mod(B, dy=-0.85, drx=-6, feet=dict(r=(0.12, 0.95, 0), l=(-0.1, 0.0, 0)), ut=(-26, 0, 0),
            L=((-0.9, -1.85, -1.1), None, "root", None, 0, (-60, 0, 0)), head=(-4, 0))
    a.at(0.48, c, "Cubic", "Out").mark(0.45, "Footstep")
    a.at(0.95, B)
    out.append(a)

    a = Anim(C, "Guerrilla", 0.6, weapon="axe", lag=0.03, phases=(0.12, 0.45),
             desc="A low burst dash into foliage, water or shadow that ends folded into the hiding crouch "
                  "(Nzinga_Guerrilla_Hidden plays while she stays still). Physics carries the dash.",
             tell="The dash itself is visible; after it only reveal abilities or open ground expose her.",
             vfx="VFX_Conceal: leaves/water/shadow ripple closes over her at 0.45 s; eye-glint only.",
             sfx="Rustle or splash matching the surface.")
    a.at(0, B)
    ds = mod(B, dy=-0.85, drx=-14, ut=(-26, 0, 0), R=((1.5, -0.9, 0.6), (0.1, -0.4, 1), "chest", None, 0, None, "root"),
             L=((-1.4, -0.8, 0.5), None, "chest"), head=(6, 0))
    a.at(0.22, ds, "Cubic", "Out").mark(0.12, "Footstep")
    H = nz_hidden()
    a.at(0.45, H, "Cubic", "Out").mark(0.45, "Release", "VFX_Conceal", "SFX_Rustle")
    a.at(0.6, H)
    out.append(a)

    a = Anim(C, "Guerrilla_Hidden", 2.4, loop=True, weapon="axe", lag=0.2, kind="loop",
             desc="Hidden-and-still loop: folded deep crouch, axe tucked, only a slow breath. Moving breaks stealth.",
             vfx="Concealment shader; faint amber eye-glint every few seconds.", sfx="None.")
    for i, k in enumerate((0, 1, 0, -1)):
        a.at(0.6 * i, nz_hidden(k), "Cubic", "InOut")
    out.append(a)

    a = Anim(C, "Guerrilla_Strike", 0.8, weapon="axe", lag=0.02, phases=(0.18, 0.32),
             desc="The first strike from hiding: she uncoils from the crouch into a rising diagonal axe chop (low right "
                  "to high left) with a step, breaking posture on hit, then settles into her stance.",
             tell="Ambush: only a 0.18 s uncoil. The counter is not reaction but awareness: reveal her or fight in the "
                  "open before she hides.",
             vfx="Concealment bursts in leaves/water/ink at 0.0; bronze arc trail; posture-break flash on hit.",
             sfx="Burst of foliage, a sharp exhale, heavy chop.",
             cam="3-frame hit-stop on hit.")
    H = nz_hidden()
    a.at(0, H)
    w = mod(H, dy=0.15, ut=(-18, -20, 0), R=((1.55, -0.55, -0.1), (0.7, -0.05, 0.6), "chest", None, 0, None, "root"), head=(0, 0))
    a.at(0.14, w, "Cubic", "In").mark(0.0, "VFX_Reveal", "SFX_Burst")
    sw = mod(B, dy=-0.25, drx=-2, ut=(0, 30, 0), R=((-0.4, 1.0, -1.9), (-0.7, 0.7, -0.6), "root"), head=(-2, 0), ref=w)
    a.at(0.26, sw, "Cubic", "Out").mark(0.18, "HitStart").mark(0.32, "HitEnd").mark(0.24, "SFX_Chop", "Footstep")
    a.at(0.45, mod(sw, ut=(-4, 36, 0)))
    a.at(0.8, B)
    out.append(a)

    U = nz_upright()
    a = Anim(C, "Will_Not_Kneel", 1.1, weapon="axe", lag=0.03, phases=(0.12, 0.95),
             desc="Counter-stance: she snaps fully upright, chin high, axe held level across her body and the left palm "
                  "out. A heavy attack that lands between ParryStart and ParryEnd is absorbed and thrown back "
                  "(Nzinga_Will_Not_Kneel_Return). Grabs are NOT countered.",
             tell="The most upright pose in her kit (the opposite of her crouch), held 0.8 s with a bronze rim around "
                  "her. Feint a heavy into it, then grab.",
             vfx="VFX_CounterAura: bronze outline from ParryStart to ParryEnd.", sfx="Heel set; a low hum while active.")
    a.at(0, B)
    a.at(0.12, U, "Cubic", "Out").mark(0.12, "ParryStart", "VFX_CounterAura", "SFX_Set").mark(0.95, "ParryEnd")
    a.at(0.95, mod(U, dy=-0.02, head=(7, 0)), "Linear")
    a.at(1.1, B)
    out.append(a)

    a = Anim(C, "Will_Not_Kneel_Return", 0.8, weapon="axe", lag=0.02, phases=(0.2, 0.32),
             desc="Plays when the counter-stance absorbs a heavy: she gives a little with the blow (sinks, leans back), "
                  "then drives forward with a flat axe swing and a left-palm shove that sends the attack's force back "
                  "into the attacker.",
             tell="Only happens to heavy attackers who hit the stance; there is no second chance to avoid it.",
             vfx="Absorbed-force ripple at 0.0; bronze shockwave on the shove; ash burst on hit.",
             sfx="Impact absorbed (dull thud), then a ringing return hit.",
             cam="4-frame hit-stop on HitStart.")
    a.at(0, U)
    ab = mod(U, dy=-0.35, drx=6, ut=(10, -16, 0), R=((1.35, 0.6, -0.6), (-0.4, 0.3, -1), "chest"), head=(4, 0))
    a.at(0.1, ab, "Cubic", "Out")
    rt = mod(U, dy=-0.4, drx=-8, ut=(-12, 26, 0), R=((-0.45, 0.45, -2.0), (-1, 0.05, -0.4), "root"),
             L=((-0.4, 0.5, -2.1), None, "root", None, 0, (-70, 0, 0)), head=(-2, 0), ref=ab)
    a.at(0.24, rt, "Cubic", "Out").mark(0.2, "HitStart", "VFX_Shockwave").mark(0.32, "HitEnd").mark(0.22, "SFX_Return", "Footstep")
    a.at(0.45, rt)
    a.at(0.8, B)
    out.append(a)

    a = Anim(C, "Twin_Axes", 1.6, weapon="axe", lag=0.03, phases=(0.4, 0.58),
             desc="Coils both arms to her right, then throws the right axe with a sidearm whip and the left axe with a "
                  "backhand a beat later; both curve out and back like boomerangs (they can hit going and returning). "
                  "She catches them on the return.",
             tell="0.35 s coil to the right; the axes fly wide arcs and come back along a different line: watch for the "
                  "return pass (VFX_Return at ~1.0 s).",
             vfx="Bronze trails on both axes; VFX_Return glint when they turn; catch sparks.",
             sfx="Two throws, whirring blades, two catches.")
    a.at(0, B)
    co = mod(B, dy=-0.1, dry=-20, ut=(-4, -30, 0), R=((2.0, 0.35, 0.5), (0.3, 0.05, -1), "chest", None, 0, None, "root"),
             L=((0.0, 0.4, -0.75), None, "chest", None, 0, (0, 0, 0)), head=(-2, 0))
    a.at(0.34, co, "Cubic", "In")
    t1 = mod(B, dy=-0.25, dry=8, ut=(-10, 18, 0), R=((0.0, 0.3, -2.15), (-0.3, 0, -1), "root"),
             L=((0.1, 0.4, -1.0), None, "chest"), head=(-2, 0), ref=co)
    a.at(0.42, t1, "Cubic", "Out").mark(0.4, "Release")
    t2 = mod(B, dy=-0.28, dry=14, ut=(-12, 30, 0), R=((-0.9, 0.0, -1.4), (-1, 0, -0.3), "root"),
             L=((-1.0, 0.45, -1.95), None, "root", None, 0, (0, 0, 0)), head=(-2, 0), ref=t1)
    a.at(0.58, t2, "Cubic", "Out").mark(0.58, "Release")
    a.at(0.9, mod(B, ut=(-10, 6, 0), head=(4, 0)), "Cubic", "InOut").mark(1.0, "VFX_Return")
    ca = mod(B, dy=-0.15, ut=(-4, 0, 0), R=((1.0, 1.1, -1.4), (0, 1, 0), "chest", None, 0, None, "root"),
             L=((-1.0, 1.1, -1.4), None, "chest", None, 0, (-60, 0, 0)), head=(2, 0))
    a.at(1.28, ca, "Cubic", "Out").mark(1.28, "VFX_Catch", "SFX_Catch")
    a.at(1.6, B)
    out.append(a)
    return write_all(NZINGA, out)


ALL = [boudica, sun_tzu, hannibal, spartacus, nzinga]

if __name__ == "__main__":
    import const_historical_lib as L
    for f in ALL:
        f()
    L.report()
