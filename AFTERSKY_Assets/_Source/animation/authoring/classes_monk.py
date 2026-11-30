"""Monk class skills (GDD 7, Monk). Weapons: gauntlets, fists, staff. All skills use the fist (gauntlet) prop."""
from classes_common import *

C = ClassDef(
    "Monk", "fist (gauntlets/fists) for every skill; the staff uses the core staff moveset",
    style_text="Rooted and springy at once. The monk stands in a short forward stance with the lead hand open and "
    "extended, the rear fist at the chin, weight centred and the knees soft. Strikes are straight lines from the "
    "centre of the body, driven by a hip snap and a stamp; the shoulders stay low. Counters absorb first (a sink "
    "into the legs) and then return the force. Holds are perfectly still.",
    rhythm="Breath - burst - breath. Even, quick beats for Hundred Fists; a held inhale before every big palm; "
    "stillness for the stances.",
    silhouettes="Wide horse stance with crossed arms (Iron Stance); twin palms pushed forward (Palm Wave); rising "
    "palm with the body stretched up (Skyward Palm); prayer hands (Diamond Body / Empty Mind); one palm raised to "
    "the sky (Thousand-Palm Sky).",
    palette="Warm amber chi light and pale ash rings; Thousand-Palm Sky adds a white-gold sky palm.")

GUARD_R = arm("D+.55F+.15L", "U+.2L", 115)
GUARD_L = arm("F+.45D+.1R", "U", 70, "U")
STANCE = P(root=(-0.4, -4, 15, 0), chest=(-4, 5, 0), R=GUARD_R, L=GUARD_L, feet="lfwd")
PALM = "U"                       # palm strikes: hand bent back so the fingers point up


def punch(side, up=0.05, palm=False):
    s = "L" if side == "R" else "R"
    return arm(f"F+{up}U+.07{s}", "U", 8, PALM if palm else None)


def idle():
    idle_loop(C, "Monk_Stance_Idle", "fist", P(chest=(-4, 10, 0), R=GUARD_R, L=GUARD_L),
              dict(chest=(-1, 9, 0), L=arm("F+.4D+.1R", "U", 74, "U")), length=2.0,
              desc="Class style idle (upper body): lead (left) hand open and extended at chest height, rear fist "
              "at the chin, shoulders low. Slow belly breathing; the lead hand floats with each breath.",
              sfx="slow nasal breathing")


def iron_stance():
    a = C.add(Anim("Monk", "Monk_Iron_Stance", 2.3, "fist", "defense", feet="lfwd",
                   desc="Iron Stance (Iron Body skill): the monk drops into a wide horse stance and crosses the "
                   "forearms in front of the chest, then opens them into a rooted guard. 2 s: no knockback, and the "
                   "next hit is reflected at 50% (Monk_Iron_Stance_Reflect plays on a caught hit).",
                   vfx="amber chi outline locks around the body; floor dust rings under the feet",
                   sfx="stamp + deep exhale", cam="none", skill="Iron Stance"))
    a.key(0.0, STANCE, "out")
    cross = P(root=(-0.9, 0, 0, 0), chest=(-4, 0, 0), feet="wide", R=arm("D+.4F+.2L", "U+L", 120),
              L=arm("D+.4F+.2R", "U+R", 120))
    a.key(0.12, cross, "out").parry(0.1, 2.1).release(0.1).vfx_(0.1, "ChiLock")
    guard = P(cross, R=arm("F+.3D+.3R", "U", 80, PALM), L=arm("F+.3D+.3L", "U", 80, PALM))
    a.key(0.45, guard, "io").key(1.3, P(guard, root=(-0.95, 0, 0, 0)), "io").key(2.1, guard, "io")
    a.key(2.3, P(STANCE, feet="wide"), "io")


def iron_reflect():
    a = C.add(Anim("Monk", "Monk_Iron_Stance_Reflect", 0.7, "fist", "reaction", feet="wide",
                   desc="Iron Stance reflect (also Mountain Does Not Move, Iron Body capstone: 100% reflect + stun): "
                   "the caught hit sinks the monk an inch into the stance, then both palms snap forward and return "
                   "the force.", vfx="ripple of amber chi across the body, then a palm-shaped shock; capstone adds a "
                   "stun star burst", sfx="gong, palm crack", cam="2-frame hit-stop", skill="Iron Stance / Mountain "
                   "Does Not Move"))
    guard = P(root=(-0.9, 0, 0, 0), chest=(-4, 0, 0), feet="wide", R=arm("F+.3D+.3R", "U", 80, PALM),
              L=arm("F+.3D+.3L", "U", 80, PALM))
    a.key(0.0, guard, "out").release(0.06).vfx_(0.06, "ChiRipple")
    sink = P(guard, root=(-1.05, 4, 0, 0), chest=(4, 0, 0), R=arm("D+.5F+.2R", "U", 120, PALM),
             L=arm("D+.5F+.2L", "U", 120, PALM))
    a.key(0.08, sink, "in")
    push = P(guard, root=(-0.9, -8, 0, 0), chest=(-8, 0, 0), R=punch("R", 0.1, True), L=punch("L", 0.1, True))
    a.key(0.16, push, "out", lag=0.02).hit(0.12, 0.22).vfx_(0.16, "PalmShock")
    a.key(0.7, guard, "io")


def hundred_fists():
    a = C.add(Anim("Monk", "Monk_Hundred_Fists", 1.45, "fist", "light", feet="lfwd",
                   desc="Hundred Fists (Hundred Fists skill): a blinding flurry of straight punches alternating "
                   "hands at 12 per second, the torso snapping with each and the stance sinking; ends with a "
                   "heavier right straight.", vfx="smeared afterimage fists, pale ash puffs on every hit",
                   sfx="rapid thuds rising into a drumroll, a final crack", cam="slight shake on the last hit",
                   skill="Hundred Fists"))
    a.key(0.0, STANCE, "out")
    r = P(root=(-0.6, -6, -15, 0), chest=(-6, -10, 0), feet="lfwd", R=punch("R"), L=GUARD_R and arm("D+.6F+.1R", "U", 110))
    l = P(root=(-0.6, -6, 15, 0), chest=(-6, 10, 0), feet="lfwd", R=GUARD_R, L=punch("L", 0.1))
    seq = [P(STANCE, root=(-0.6, -2, 25, 0))] + [r if i % 2 == 0 else l for i in range(11)]
    t = flurry(a, 0.12, 0.085, seq, hit_frac=(0.3, 0.8), ease=("out",))
    fin = P(r, root=(-0.75, -10, -25, 0), chest=(-8, -15, 0), feet="lunge", R=punch("R", 0.0))
    a.key(t + 0.14, fin, "out", lag=0.02).hit(t + 0.06, t + 0.16).vfx_(0.12, "FistSmear")
    a.key(1.45, P(STANCE, feet="lunge"), "io")


def palm_wave():
    a = C.add(Anim("Monk", "Monk_Palm_Wave", 1.0, "fist", "medium", feet="lfwd",
                   desc="Palm Wave (Inner Star skill): both palms cup together at the right hip while chi gathers, "
                   "then the monk steps and drives both palms forward, firing a ranged chi blast that pushes enemies "
                   "back.", vfx="amber chi ball forms between the palms; a rolling wave of light and ash fires on "
                   "Release", sfx="rising hum, deep whump", cam="small push-in on the gather", skill="Palm Wave"))
    a.key(0.0, STANCE, "out")
    cup = P(root=(-0.7, -2, 40, 0), chest=(-2, 25, 0), feet="lfwd", R=reach((1.1, -0.5, 0.1), hint="R+B"),
            L=reach((0.6, -0.4, -0.25), hint="L+D"))
    a.key(0.26, cup, "in")
    push = P(root=(-0.75, -10, -10, 0), chest=(-6, -6, 0), feet="llunge", R=punch("R", 0.0, True),
             L=punch("L", 0.0, True))
    a.key(0.34, push, "out", lag=0.02).release(0.3).hit(0.3, 0.4).vfx_(0.3, "ChiWave").vfx_(0.08, "ChiGather")
    a.hold(0.55, "io")
    a.key(1.0, P(STANCE, feet="llunge"), "io")


def diamond_body():
    a = C.add(Anim("Monk", "Monk_Diamond_Body", 1.75, "fist", "defense", feet="lfwd",
                   desc="Diamond Body (Iron Body skill): feet snap together, palms press together before the chest, "
                   "head bows; 1.5 s of total immunity but no movement. Releases into the stance.",
                   vfx="the body crystallises into faceted amber light; hits spark off it as ash",
                   sfx="glass chime, then silence", cam="none", skill="Diamond Body"))
    a.key(0.0, STANCE, "out")
    pray = P(root=(-0.25, 0, 0, 0), chest=(-2, 0, 0), look=(0, -15), feet="narrow",
             R=reach((0.12, 0.55, -0.85), hint="R+D", t="U"), L=reach((-0.12, 0.55, -0.85), hint="L+D", t="U"))
    a.key(0.08, pray, "out").iframe(0.06, 1.56).release(0.06).vfx_(0.06, "DiamondSkin")
    a.key(0.8, P(pray, root=(-0.28, 0, 0, 0)), "io").key(1.55, pray, "io")
    a.key(1.75, P(STANCE, feet="narrow"), "io")


def skyward_palm():
    a = C.add(Anim("Monk", "Monk_Skyward_Palm", 0.95, "fist", "medium", feet="lfwd",
                   desc="Skyward Palm (Hundred Fists skill): sink low with the right palm cocked at the hip, then "
                   "explode upward into a rising palm that launches the target; the monk rises onto the toes.",
                   vfx="vertical streak of amber chi and an ash puff under the target", sfx="whoosh + crack",
                   cam="tilt up 5 deg with the launch", skill="Skyward Palm"))
    a.key(0.0, STANCE, "out")
    sink = P(root=(-1.1, -12, 20, 0), chest=(-10, 10, 0), feet="lfwd", R=reach((1.0, -0.7, 0.0), hint="R+B", t="U"),
             L=arm("F+.3D+.3R", "U", 90, PALM))
    a.key(0.22, sink, "in")
    rise = P(root=(0.2, 6, -10, 0), chest=(8, -8, 0), look=(0, 25), feet=((0.6, 0.65, -25, 0.15), (-0.6, -0.75, 10, 0.25)),
             R=arm("U+.25F+.1L", "B", 15, "U"), L=arm("D+.3L+.2F", "F", 40))
    a.key(0.32, rise, "out", lag=0.02).hit(0.24, 0.34).release(0.28).vfx_(0.28, "SkyStreak")
    a.hold(0.5, "io")
    a.key(0.95, STANCE, "io")


def open_the_gates():
    a = C.add(Anim("Monk", "Monk_Open_The_Gates", 1.3, "fist", "medium", feet="lfwd",
                   desc="Open the Gates (Inner Star skill): arms sweep up in a wide circle on the inhale, fists pull "
                   "down to the hips, then a stamp and a shout spends all chi for 6 s of heightened power.",
                   vfx="eight small amber gates of light open around the monk in a ring and shatter into embers",
                   sfx="inhale, stamp, shout, eight chimes", cam="FOV +4 pulse", skill="Open the Gates"))
    a.key(0.0, STANCE, "out")
    up = P(root=(-0.3, 4, 0, 0), chest=(6, 0, 0), look=(0, 15), feet="square", R=arm("U+.5R", "B", 20, PALM),
           L=arm("U+.5L", "B", 20, PALM))
    a.key(0.2, up, "in")
    stamp = P(root=(-0.95, -6, 0, 0), chest=(-4, 0, 0), look=(0, 0), feet="wide", R=arm("D+.2R+.1F", "F", 90),
              L=arm("D+.2L+.1F", "F", 90))
    a.key(0.32, stamp, "out").release(0.3).vfx_(0.3, "GatesOpen").sfx_(0.3, "Stamp")
    a.hold(0.8, "io")
    a.key(1.3, P(STANCE, feet="wide"), "io")


def star_palm():
    a = C.add(Anim("Monk", "Monk_Star_Palm", 1.25, "fist", "heavy", feet="lfwd",
                   desc="Star Palm (Inner Star capstone): a long draw of the right palm back past the hip with the "
                   "body coiled away (the tell), then a step-in palm thrust that sends the target flying in a "
                   "straight line (crater + 1 s stun on a wall).", vfx="a star-shaped amber flash on the palm, a "
                   "straight streak of light and ash behind the launched target", sfx="charging hum, thunderclap "
                   "palm", cam="3-frame hit-stop, quick shake", skill="Star Palm"))
    a.key(0.0, STANCE, "out")
    draw = P(root=(-0.75, 2, 50, 0), chest=(0, 30, 0), feet="lfwd", R=reach((1.2, -0.3, 0.5), hint="R+B", t="U"),
             L=arm("F+.2D+.2R", "U", 30, PALM))
    a.key(0.42, draw, "in")
    thrust = P(root=(-0.85, -12, -30, 0), chest=(-6, -20, 0), feet="lunge", R=punch("R", 0.05, True),
               L=arm("D+.5L+.3B", "F", 60))
    a.key(0.52, thrust, "out", lag=0.02).hit(0.45, 0.56).vfx_(0.5, "StarPalmFlash")
    a.hold(0.8, "io")
    a.key(1.25, P(STANCE, feet="lunge"), "io")


def turning_the_tide():
    a = C.add(Anim("Monk", "Monk_Turning_The_Tide", 0.6, "fist", "defense", feet="lfwd",
                   desc="Turning the Tide (Grandmaster evolution skill), the catch stance: open hands rise to meet "
                   "the incoming strike; a melee attack inside ParryStart-ParryEnd plays Monk_Turning_The_Tide_Throw.",
                   vfx="flowing amber lines around the hands", sfx="soft whoosh", cam="none",
                   skill="Turning the Tide"))
    a.key(0.0, STANCE, "out")
    catch = P(root=(-0.6, 2, 10, 0), chest=(2, 6, 0), feet="lfwd", R=arm("F+.2R", "U", 60, PALM),
              L=arm("F+.15U+.1L", "U", 40, PALM))
    a.key(0.06, catch, "out").parry(0.04, 0.42).vfx_(0.04, "FlowLines")
    a.hold(0.42, "io")
    a.key(0.6, STANCE, "io")


def turning_the_tide_throw():
    a = C.add(Anim("Monk", "Monk_Turning_The_Tide_Throw", 1.15, "fist", "reaction", feet="lfwd",
                   desc="Turning the Tide success: both hands seize the attacking limb, the monk pivots under it and "
                   "throws the attacker over the hip with their own momentum (counters +20%).",
                   vfx="the attacker's motion trail bends into a circle of amber light; ash slam ring on landing",
                   sfx="grab, swirl, body slam", cam="follow the throw arc, 2-frame hit-stop on the slam",
                   skill="Turning the Tide"))
    catch = P(root=(-0.6, 2, 10, 0), chest=(2, 6, 0), feet="lfwd", R=arm("F+.2R", "U", 60, PALM),
              L=arm("F+.15U+.1L", "U", 40, PALM))
    a.key(0.0, catch, "out").release(0.03)
    grab = P(root=(-0.8, -6, 40, 0), chest=(-4, 30, 0), feet="lfwd", R=arm("F+.3L+.2U", "U", 70),
             L=arm("F+.3L+.4U", "U", 80))
    a.key(0.2, grab, "in")
    throw = P(root=(-0.95, -22, -45, 0), chest=(-16, -30, 0), feet="lfwd", R=arm("D+.6F+.3R", "U", 40),
              L=arm("F+.5D+.3L", "U", 30))
    a.key(0.42, throw, "out", lag=0.02).hit(0.38, 0.48).vfx_(0.44, "SlamRing")
    a.hold(0.7, "io")
    a.key(1.15, STANCE, "io")


def empty_mind():
    a = C.add(Anim("Monk", "Monk_Empty_Mind", 1.25, "fist", "medium", feet="lfwd",
                   desc="Empty Mind (Ascetic evolution skill): the monk settles, feet together, one palm raised "
                   "upright before the face and the other at the navel, eyes closed; for 4 s constellation powers "
                   "cannot hurt them.", vfx="powers that touch the monk dissolve into pale ash; calm ring of light "
                   "at the feet", sfx="single bell, wind dropping away", cam="none", skill="Empty Mind"))
    a.key(0.0, STANCE, "out")
    calm = P(root=(-0.25, 0, 0, 0), chest=(0, 0, 0), look=(0, -6), feet="narrow",
             R=reach((0.1, 0.6, -0.8), hint="R+D", t="U"), L=reach((-0.3, -0.5, -0.75), hint="L+D", t="R"))
    a.key(0.26, calm, "out").release(0.25).vfx_(0.25, "CalmRing")
    a.hold(0.85, "io")
    a.key(1.25, P(STANCE, feet="narrow"), "io")


def thousand_palm_sky():
    a = C.add(Anim("Monk", "Monk_Thousand_Palm_Sky", 2.1, "fist", "ultimate", style="God Tier", feet="lfwd",
                   desc="Thousand-Palm Sky (Starborn Art): the right palm rises slowly to the sky with the monk "
                   "rising onto the toes and holding (the long tell, immense and still), then the palm is brought "
                   "down hard as the monk drops into a deep stance; the giant chi palm descends on the target area on "
                   "Release.", vfx="clouds part; a colossal white-gold palm of chi forms above the target and falls; "
                   "huge ash ring", sfx="choir swell, silence, a world-sized thud", cam="tilt up to the sky palm, then "
                   "slam down with a 4-frame hit-stop and heavy shake", skill="Thousand-Palm Sky"))
    a.key(0.0, STANCE, "out")
    raise_ = P(root=(0.1, 4, 0, 0), chest=(8, 0, 0), look=(0, 35), feet=((0.45, -0.1, -5, 0.15), (-0.45, 0.1, 5, 0.15)),
               R=arm("U+.1R+.1F", "B", 10, "U"), L=reach((-0.1, 0.5, -0.8), hint="L+D", t="U"))
    a.key(0.5, raise_, "io").key(0.8, P(raise_, root=(0.15, 5, 0, 0)), "in")
    slam = P(root=(-1.2, -10, 0, 0), chest=(-10, 0, 0), look=(0, -10), feet="wide",
             R=arm("F+.6D", "U", 10, "F"), L=reach((-0.1, 0.4, -0.8), hint="L+D", t="U"))
    a.key(0.9, slam, "out", lag=0.02).release(0.86).hit(0.86, 1.02).vfx_(0.86, "SkyPalm")
    a.hold(1.5, "io")
    a.key(2.1, P(STANCE, feet="wide"), "io")


def finisher():
    a = C.add(Anim("Monk", "Monk_Finisher_Pressure_Points", 1.6, "fist", "medium", feet="lfwd",
                   desc="Monk signature finisher: three precise finger strikes to pressure points (sternum, throat, "
                   "shoulder) at an even beat, a held breath, then a one-inch palm to the chest; the target folds and "
                   "bursts into ash. No blood.", vfx="three small amber star points light up on the target, then all "
                   "flare together on the palm; ash burst", sfx="three taps, silence, a single deep thump",
                   cam="close 3/4, 3-frame hit-stop on the palm", skill="Finisher"))
    a.key(0.0, STANCE, "out")
    seq = []
    for i, (up, yaw) in enumerate(((0.0, -10), (0.25, 10), (0.12, -18))):
        seq.append(P(STANCE, root=(-0.6, -6, yaw, 0), chest=(-4, yaw * 0.6, 0),
                     R=punch("R", up, True) if i != 1 else GUARD_R, L=punch("L", up, True) if i == 1 else GUARD_L))
    a.key(0.2, P(STANCE, root=(-0.55, -2, 20, 0)), "in")
    flurry(a, 0.2, 0.14, [P(STANCE, root=(-0.55, -2, 20, 0))] + seq, hit_frac=(0.4, 0.8), ease=("out",))
    a.vfx_(0.26, "PressureStars")
    pre = P(STANCE, root=(-0.8, 0, 10, 0), chest=(0, 6, 0), R=arm("F+.3D", "U", 80, PALM))
    a.key(0.95, pre, "in")
    palm = P(STANCE, root=(-0.9, -8, -15, 0), chest=(-6, -10, 0), feet="lunge", R=punch("R", 0.0, True))
    a.key(1.02, palm, "out").hit(0.98, 1.06).vfx_(1.0, "StarsFlare")
    a.key(1.6, P(STANCE, feet="lunge"), "io")


def build():
    for f in (idle, iron_stance, iron_reflect, hundred_fists, palm_wave, diamond_body, skyward_palm, open_the_gates,
              star_palm, turning_the_tide, turning_the_tide_throw, empty_mind, thousand_palm_sky, finisher):
        f()
    C.skip("Air Juggle (Hundred Fists capstone)", "passive rule on launched targets; uses core air combos")
    return C


if __name__ == "__main__":
    write_class(build())
