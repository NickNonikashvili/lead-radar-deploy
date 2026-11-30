"""Berserker class skills (GDD 7, Berserker). Weapons: greataxe (axe prop), greatsword, hammer."""
from classes_common import *

C = ClassDef(
    "Berserker", "axe (greataxe) for most skills, hammer for Earthquake; greatsword shares the axe timing",
    style_text="Heavy, hunched and loose. The berserker carries the greataxe on the right shoulder, chest pitched "
    "forward, free hand hanging and clenching. Every attack is a full-body commitment: hips wind far past the "
    "shoulders, the weapon is dragged behind and then thrown through the target, and the body is pulled after it. "
    "Recoveries are long and breathing (the Rage cost of missing). Roars use the whole spine.",
    rhythm="Lurch - HEAVE - stagger. Long readable windups (heavy band), violent releases, overshooting "
    "follow-through that the body has to catch.",
    silhouettes="Axe on the shoulder; airborne tuck with the axe over the head (Leap Smash); arms-wide roar with "
    "the chest thrown up (War Cry, Titan's Wrath); the spinning axe disc of Whirlwind.",
    palette="Amber embers and rust-red ash clouds (not blood); Rampage adds a dull red rim glow; Titan's Wrath "
    "white-gold quake rings.")

SHOULDER_AXE = reach((0.95, -0.1, -0.8), hint="D+R", t="U+B+.25R", u="B+.4D")
FREE = arm("D+.15L+.15F", "F+.2R", 30)
STAND = P(root=(-0.35, -8, 10, 0), chest=(-8, 6, 0), R=SHOULDER_AXE, L=FREE, feet="fwd")


def two(pt, t, u, hint="R+D", off=-0.5):
    return dict(R=reach(pt, hint=hint, t=t, u=u), L=grip2(off, hint="L+D"))


def idle():
    idle_loop(C, "Berserker_Stance_Idle", "axe", P(chest=(-10, 8, 0), R=SHOULDER_AXE, L=FREE),
              dict(chest=(-4, 6, 2), L=arm("D+.25L+.1F", "F+.2R", 45)), length=1.6,
              desc="Class style idle (upper body): greataxe resting on the right shoulder, chest pitched forward, "
              "the free left hand hanging and flexing. Heavy, fast breathing (1.6 s loop) that lifts the whole "
              "upper body.", sfx="heavy breathing, a growl on every third loop")


def leap_smash():
    a = C.add(Anim("Berserker", "Berserker_Leap_Smash", 1.35, "axe", "heavy", feet="fwd",
                   desc="Leap Smash (Fury skill): a deep crouch with the axe hauled overhead (the tell), an airborne "
                   "tuck (gameplay carries the arc), then a two-handed slam that buries the axe head and leaves a "
                   "crater.", vfx="dust/ash crater + amber ember ring on Release, cracks in the floor",
                   sfx="grunt on take-off, whoosh, stone-shattering impact", cam="6-frame shake + 2-frame hit-stop",
                   skill="Leap Smash"))
    a.key(0.0, STAND, "out")
    crouch = P(root=(-1.0, -18, 0, 0), chest=(-10, 0, 0), feet="square", **two((0.5, 1.0, -0.2), "U+.4B", "U+F"))
    a.key(0.3, crouch, "in")
    air = P(root=(1.5, 6, 0, 0), chest=(10, 0, 0), feet=((0.5, -0.5, 0, 2.3), (-0.5, 0.3, 0, 1.9)),
            **two((0.4, 1.9, 0.1), "B+.7U", "U+F"))
    a.key(0.42, air, "out")
    slam = P(root=(-1.1, -24, 0, 0), chest=(-18, 0, 0), feet="fwd", **two((0.3, -0.5, -1.3), ground("axe", "F", -1.95),
                                                                         "D+.3B"))
    a.key(0.56, slam, "out", lag=0.02).hit(0.5, 0.6).release(0.56).vfx_(0.56, "Crater").sfx_(0.56, "Impact")
    a.hold(0.8, "io")
    a.key(1.35, P(STAND, root=(-0.4, -10, 8, 0)), "io")
    a.embed = 0.35


def cleaving_throw():
    a = C.add(Anim("Berserker", "Berserker_Cleaving_Throw", 1.5, "axe", "medium", feet="fwd",
                   desc="Cleaving Throw (Carnage skill): the axe is wound back behind the right shoulder and hurled "
                   "forward overhand (Release: the axe prop detaches and boomerangs); the berserker waits with the "
                   "hand open and catches it on VFX_Catch. Hide the held axe between Release and VFX_Catch.",
                   vfx="spinning axe trailing amber embers and ash; catch spark", sfx="heave grunt, whirring axe, "
                   "meaty catch slap", cam="none", skill="Cleaving Throw"))
    a.key(0.0, STAND, "out")
    wind = P(root=(-0.5, 2, 35, 0), chest=(4, 25, 0), feet="fwd", R=reach((1.2, 1.4, 0.5), hint="R+D", t="B+.4U",
             u="U"), L=arm("F+.3L", "U", 20))
    a.key(0.3, wind, "in")
    throw = P(root=(-0.75, -18, -30, 0), chest=(-12, -20, 0), feet="lunge", R=arm("F+.2D", "U", 10, "F+.5U", "U"),
              L=arm("D+.4L+.2B", "F", 20))
    a.key(0.42, throw, "out", lag=0.02).release(0.34).hit(0.34, 0.95).vfx_(0.34, "AxeThrown")
    wait = P(root=(-0.5, -6, -10, 0), chest=(-4, -6, 0), feet="lunge", R=arm("F+.3R+.1U", "U", 25, "U"), L=FREE)
    a.key(0.85, wait, "io")
    a.key(1.1, P(wait, R=arm("F+.4R+.2U", "U", 45, "U+.5F")), "out").vfx_(1.1, "Catch").sfx_(1.1, "Catch")
    a.key(1.5, P(STAND, feet="lunge"), "io")


def war_cry():
    a = C.add(Anim("Berserker", "Berserker_War_Cry", 1.3, "axe", "medium", feet="fwd",
                   desc="War Cry (Undying skill): fold in over the axe, then explode upward: chest thrown up, arms "
                   "wide, head back, roaring (Release: heal + fear pulse that scares nearby monsters).",
                   vfx="shock ring of amber dust from the feet, embers sucked upward", sfx="huge roar with a "
                   "bass layer", cam="small push-out (FOV +4) and shake", skill="War Cry"))
    a.key(0.0, STAND, "out")
    fold = P(root=(-0.8, -20, 0, 0), chest=(-16, 0, 0), look=(0, -20), R=reach((0.8, -0.3, -0.9), hint="R+D",
             t="U+.6F+.1R", u="F"), L=arm("D+.2F", "R", 70))
    a.key(0.24, fold, "in")
    roar = P(root=(-0.3, 10, 0, 0), chest=(16, 0, 0), look=(0, 25), R=arm("R+.6U+.1B", "U", 25, "U+.3B", "B"),
             L=arm("L+.6U+.1B", "U", 25))
    a.key(0.34, roar, "out", lag=0.03).release(0.3).vfx_(0.3, "RoarRing").sfx_(0.3, "Roar")
    a.key(0.9, P(roar, chest=(14, 0, 0)), "io")
    a.key(1.3, STAND, "io")


def whirl_pose():
    return P(root=(-0.6, -6, 0, 0), chest=(-4, 0, 0), feet="square", R=arm("R+.15D+.2F", "F", 15, "R+.25F", "B"),
             L=arm("L+.3D", "F", 30))


def whirlwind():
    a = C.add(Anim("Berserker", "Berserker_Whirlwind", 0.7, "axe", "medium", feet="fwd",
                   desc="Whirlwind (Fury skill) entry: the axe is dragged low behind the left hip, then the first "
                   "turn starts. Chain into Berserker_Whirlwind_Loop for the 3 s cleave (gameplay moves the "
                   "berserker while spinning).", vfx="ash and ember vortex begins", sfx="scrape + first whoosh",
                   cam="none", skill="Whirlwind"))
    a.key(0.0, STAND, "out")
    wind = P(root=(-0.6, -6, 60, 0), chest=(-4, 30, 0), feet="square", R=reach((-0.2, -0.4, -0.4), hint="R+D",
             t="L+.6B+.2D", u="B"), L=arm("L+.3D", "F", 30))
    a.key(0.24, wind, "in")
    spin(a, 0.3, 0.7, whirl_pose(), start_yaw=0, turns=-0.5, step=90, ease="lin")
    a.hit(0.27, 0.7).vfx_(0.27, "AshVortex")


def whirlwind_loop():
    a = C.add(Anim("Berserker", "Berserker_Whirlwind_Loop", 0.6, "axe", "idle", loop=True,
                   desc="Whirlwind loop: one full clockwise turn per 0.6 s with the axe extended at hip height; "
                   "one hit window per revolution. Game loops it for the 3 s duration.",
                   vfx="ash vortex ring around the berserker", sfx="looping whoosh", cam="none", skill="Whirlwind"))
    spin(a, 0.0, 0.6, whirl_pose(), start_yaw=-180, turns=-1, step=90, ease="lin")
    a.hit(0.02, 0.5)


def earthquake():
    a = C.add(Anim("Berserker", "Berserker_Earthquake", 2.7, "hammer", "heavy", feet="fwd",
                   desc="Earthquake (Carnage skill): three hammer slams, each bigger than the last. Slam 1: short "
                   "overhead. Slam 2: higher, with a step. Slam 3: a hop and a full two-hand overhead smash. Each "
                   "slam releases a growing quake ring. The rising windups are the counterplay.",
                   vfx="three quake rings of ash and amber cracks, each 50% wider; rubble chips fly",
                   sfx="three stone booms rising in weight", cam="shake grows each slam; hit-stop 1/2/4 frames",
                   skill="Earthquake"))
    rest = P(root=(-0.35, -6, 0, 0), chest=(-6, 0, 0), feet="fwd", **two((0.5, -0.3, -1.0), "F+.8U", "U"))
    a.key(0.0, rest, "out")
    hi1 = P(root=(-0.3, 2, 0, 0), chest=(4, 0, 0), feet="fwd", **two((0.5, 1.3, -0.4), "U+.3B", "F+U"))
    lo = lambda r: P(root=r, chest=(-16, 0, 0), feet="lunge", **two((0.4, -0.5, -1.3), ground("hammer", "F", -3.0),
                                                                    "D"))
    a.key(0.36, hi1, "in")
    a.key(0.46, lo((-0.9, -18, 0, 0)), "out", lag=0.02).hit(0.4, 0.5).release(0.46).vfx_(0.46, "Quake1")
    hi2 = P(root=(-0.15, 6, 10, 0), chest=(8, 6, 0), feet="lunge", **two((0.4, 1.8, 0.0), "B+.8U", "F+U"))
    a.key(0.95, hi2, "in")
    a.key(1.07, lo((-1.0, -22, 0, 0)), "out", lag=0.02).hit(1.0, 1.1).release(1.07).vfx_(1.07, "Quake2")
    hi3 = P(root=(1.2, 10, 0, 0), chest=(12, 0, 0), feet=((0.6, -0.8, -5, 1.9), (-0.6, 0.6, 25, 1.6)),
            **two((0.4, 1.9, 0.2), "B+.6U", "F+U"))
    a.key(1.7, hi3, "out")
    a.key(1.86, lo((-1.15, -26, 0, 0)), "out", lag=0.02).hit(1.8, 1.9).release(1.86).vfx_(1.86, "Quake3")
    a.hold(2.15, "io")
    a.key(2.7, P(rest, feet="lunge"), "io")
    a.embed = 0.3


def grit_teeth():
    a = C.add(Anim("Berserker", "Berserker_Grit_Teeth", 0.8, "axe", "defense", feet="fwd",
                   desc="Grit Teeth (Undying skill): instant brace. The berserker hunches over the axe held across "
                   "the body, shoulders up, head down, every muscle locked (Release: 3 s of -30% damage). Upper "
                   "body returns while the effect runs.", vfx="rust-red ash crust forms over the skin, cracks "
                   "glowing amber", sfx="teeth grind, low grunt", cam="none", skill="Grit Teeth"))
    a.key(0.0, STAND, "out")
    brace = P(root=(-0.75, -14, 0, 0), chest=(-14, 0, 0), look=(0, -18), feet="square",
              R=reach((0.9, -0.2, -1.0), hint="R+D", t="L+.45U+.1F", u="U"), L=grip2(2.2, hint="L+D"))
    a.key(0.1, brace, "out").release(0.1).vfx_(0.1, "AshCrust")
    a.key(0.45, P(brace, root=(-0.8, -15, 0, 0)), "io")
    a.key(0.8, P(STAND, feet="square"), "io")


def refuse_to_fall():
    a = C.add(Anim("Berserker", "Berserker_Refuse_To_Fall", 1.6, "axe", "reaction", feet="fwd",
                   desc="Refuse to Fall (Undying capstone) proc: the lethal hit knocks the berserker to one knee, the "
                   "axe is slammed down as a crutch, a held beat, then the berserker hauls up and roars into "
                   "Rampage. Release at once (the save), VFX_RampageIgnite on the roar.",
                   vfx="ash blows off the body on the hit; on the roar red-amber Rampage glow ignites",
                   sfx="heartbeat, then a roar", cam="2-frame hit-stop + desaturate pulse on the save",
                   skill="Refuse to Fall"))
    a.key(0.0, STAND, "out").release(0.04).vfx_(0.04, "DeathDenied")
    knee = P(root=(-1.4, -12, 15, 0), chest=(-20, 10, 0), look=(0, -25), feet="kneel",
             R=reach((0.6, -0.3, -1.0), hint="R+D", t=ground("axe", "F+.2R", -3.0), u="F"), L=arm("D+.3F", "R", 60))
    a.key(0.32, knee, "out").hold(0.75, "in")
    roar = P(root=(-0.3, 10, 0, 0), chest=(16, 0, 0), look=(0, 25), feet="fwd",
             R=arm("R+.6U+.1B", "U", 25, "U+.3B", "B"), L=arm("L+.6U+.1B", "U", 25))
    a.key(1.0, roar, "out", lag=0.03).vfx_(0.95, "RampageIgnite").sfx_(0.95, "Roar")
    a.key(1.6, STAND, "io")
    a.embed = 0.3


def rampage_enter():
    a = C.add(Anim("Berserker", "Berserker_Rampage_Enter", 0.9, "axe", "reaction", mask="upper", priority="Action2",
                   desc="Rampage trigger (class passive at 100 Rage), upper-body overlay so it plays while running: "
                   "a jolt, chest thrown open, a short roar with the free fist pumped.",
                   vfx="red-amber rim light flares and embers stream off the shoulders", sfx="roar + heartbeat",
                   cam="FOV +3 pulse", skill="Rage (class passive)"))
    a.key(0.0, P(chest=(-10, 8, 0), R=SHOULDER_AXE, L=FREE), "out")
    a.key(0.1, P(chest=(14, 0, 0), look=(0, 20), R=SHOULDER_AXE, L=arm("L+.8U", "U", 80)), "out", lag=0.02)
    a.release(0.08).vfx_(0.08, "RampageFlare")
    a.key(0.5, P(chest=(10, 0, 0), look=(0, 12), R=SHOULDER_AXE, L=arm("L+.7U", "U", 95)), "io")
    a.key(0.9, P(chest=(-10, 8, 0), R=SHOULDER_AXE, L=FREE), "io")


def warhorn():
    a = C.add(Anim("Berserker", "Berserker_Warhorn", 1.4, "axe", "medium", mask="upper",
                   desc="Warhorn (Warlord evolution skill): the left hand brings a war horn (spawned VFX prop) to the "
                   "mouth, the chest fills, the head tips back and the blast fills allies' stamina on Release.",
                   vfx="scrap horn appears in the left hand; amber sound-wave rings expand outward",
                   sfx="deep warhorn blast", cam="none", skill="Warhorn"))
    a.key(0.0, P(chest=(-10, 8, 0), R=SHOULDER_AXE, L=FREE), "out")
    inhale = P(chest=(-6, -10, 0), look=(10, 0), R=SHOULDER_AXE, L=reach((-0.1, 1.45, -0.9), hint="L+D"))
    a.key(0.22, inhale, "in")
    blow = P(chest=(14, -14, 0), look=(10, 25), R=SHOULDER_AXE, L=reach((-0.05, 1.7, -0.8), hint="L+D"))
    a.key(0.3, blow, "out").release(0.3).vfx_(0.3, "HornRings").sfx_(0.3, "Horn")
    a.hold(1.0, "io")
    a.key(1.4, P(chest=(-10, 8, 0), R=SHOULDER_AXE, L=FREE), "io")


def ruin():
    a = C.add(Anim("Berserker", "Berserker_Ruin", 1.9, "axe", "heavy", feet="fwd",
                   desc="Ruin (Ravager evolution skill): head down, shoulder lowered and the axe dragged back (the "
                   "tell), then a rampaging charge (runs in place, gameplay drives it) that bowls through everything "
                   "and ends in a rising cleave.", vfx="ember trail and ash wake behind the charge; debris bursts "
                   "on everything hit", sfx="pounding steps, continuous roar, crash", cam="FOV +8 during the charge",
                   skill="Ruin"))
    a.key(0.0, STAND, "out")
    lower = P(root=(-0.8, -24, -15, 0), chest=(-12, -10, 0), look=(0, 15), feet="lunge",
              R=reach((1.2, -0.3, 0.3), hint="R+D", t="B+.25D+.3R", u="D"), L=arm("F+.4D+.2R", "U", 50))
    a.key(0.4, lower, "in")
    r1 = P(lower, root=(-0.6, -28, -15, 0), feet=((0.55, -0.8, -5, 0), (-0.55, 0.7, 10, 0)))
    r2 = P(lower, root=(-0.5, -28, -10, 0), feet=((0.55, 0.7, -5, 0), (-0.55, -0.8, 10, 0)))
    a.key(0.55, r1, "io").key(0.72, r2, "io").key(0.89, r1, "io").key(1.06, r2, "io").key(1.2, r1, "in")
    a.hit(0.42, 1.3).vfx_(0.42, "EmberWake")
    cleave = P(root=(-0.4, 6, 30, 0), chest=(8, 25, 0), feet="lunge", R=arm("U+.5F+.3L", "B", 20, "U+.5L+.2B", "U"),
               L=arm("D+.4L", "F", 30))
    a.key(1.32, cleave, "out", lag=0.02).hit(1.26, 1.36)
    a.hold(1.5, "io")
    a.key(1.9, P(STAND, feet="lunge"), "io")


def titans_wrath():
    a = C.add(Anim("Berserker", "Berserker_Titans_Wrath", 2.1, "axe", "ultimate", style="God Tier", feet="fwd",
                   desc="Titan's Wrath (Starborn Art): the berserker plants the axe, curls inward with fists clenched "
                   "(a long held tremble), then bursts open with a skyward roar and a stomp; on Release they grow to "
                   "twice their size for 8 s. Scale-up is done by gameplay during 0.85-1.2 s.",
                   vfx="white-gold quake rings + towering ash column; the body outline glows during growth",
                   sfx="building rumble, a titanic roar and ground boom", cam="pull back (scale-aware) + strong shake",
                   skill="Titan's Wrath"))
    a.key(0.0, STAND, "out")
    curl = P(root=(-1.0, -22, 0, 0), chest=(-22, 0, 0), look=(0, -30), feet="wide",
             R=reach((0.6, -0.4, -1.0), hint="R+D", t=ground("axe", "F+.2R", -3.0), u="F"), L=arm("D+.3F+.2R", "U", 110))
    a.key(0.4, curl, "io").key(0.75, P(curl, root=(-1.05, -23, 0, 0)), "const")
    burst = P(root=(-0.5, 12, 0, 0), chest=(18, 0, 0), look=(0, 30), feet="wide",
              R=arm("R+.7U", "U", 30, "U+.2B", "B"), L=arm("L+.7U", "U", 30))
    a.key(0.8, P(curl, root=(-1.05, -23, 0, 0)), "in")
    a.key(0.92, burst, "out", lag=0.03).release(0.88).hit(0.88, 1.0).vfx_(0.88, "TitanQuake")
    a.hold(1.5, "io")
    a.key(2.1, P(STAND, feet="wide"), "io")
    a.embed = 0.3


def execution():
    a = C.add(Anim("Berserker", "Berserker_Execution", 1.8, "axe", "heavy", feet="fwd",
                   desc="Berserker signature finisher: a slow two-handed lift of the greataxe straight overhead, a "
                   "breath, and a full-body chop onto the downed target; the axe is wrenched free and thrown back "
                   "on the shoulder. No blood: the target bursts into ash and embers.",
                   vfx="ash and ember explosion on the chop, cracks in the floor", sfx="lift creak, chop boom, a "
                   "satisfied grunt", cam="low angle, 3-frame hit-stop", skill="Finisher"))
    a.key(0.0, STAND, "out")
    up = P(root=(-0.2, 8, 0, 0), chest=(10, 0, 0), look=(0, 10), feet="fwd", **two((0.4, 1.9, 0.2), "B+.7U", "U+F"))
    a.key(0.45, up, "io").hold(0.55, "in")
    chop = P(root=(-1.1, -26, 0, 0), chest=(-20, 0, 0), feet="lunge", **two((0.3, -0.5, -1.3), ground("axe", "F", -1.8),
                                                                           "D+.3B"))
    a.key(0.66, chop, "out", lag=0.02).hit(0.58, 0.7).vfx_(0.66, "AshEmberBurst")
    a.hold(1.0, "io")
    a.key(1.25, P(chop, root=(-0.6, -10, 0, 0), chest=(-4, 0, 0), **two((0.5, 0.2, -1.0), "U+.4F", "B")), "io")
    a.key(1.8, P(STAND, feet="lunge"), "io")
    a.embed = 0.3


def build():
    for f in (idle, leap_smash, cleaving_throw, war_cry, whirlwind, whirlwind_loop, earthquake, grit_teeth,
              refuse_to_fall, rampage_enter, warhorn, ruin, titans_wrath, execution):
        f()
    C.skip("Red Sky (Fury capstone)", "passive Rage refill rule")
    C.skip("Avalanche (Carnage capstone)", "passive rule on heavy attacks (launch); uses core heavy attacks")
    return C


if __name__ == "__main__":
    write_class(build())
