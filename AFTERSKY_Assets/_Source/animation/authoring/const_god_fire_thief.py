"""The Fire-Thief (God Tier) - team support, sacrifice. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Fire_Thief"
G = "God_Tier/" + C


def body(depth=0.2, lean=6):
    """Burdened titan: shoulders hunched, the old chained (left) side hanging heavier."""
    return stand(depth=depth, lean=lean, width=0.15).torso(-10, 0, 3).head(8, stab=0.3)


def torch_arm(p, prop_world=True):
    p.arm("R", S("R", u=-0.8, o=0.2, f=0.4), S("R", f=1, u=0.6), D(u=1, f=0.5), prop_world=prop_world)
    return p


def heavy_left(p):
    p.arm("L", S("L", u=-1, o=0.1, f=-0.15), S("L", u=-1, f=0.15))
    return p


def ready_torch():
    return heavy_left(torch_arm(body()))


def ready():
    p = heavy_left(body())
    p.arm("R", S("R", u=-0.9, o=0.2, f=0.3), S("R", f=0.9, u=-0.1, o=-0.2))
    return p


def build():
    constellation(C, "The Fire-Thief", "God Tier", "The One Who Stole Fire",
                  "A titan still carrying the chains. Hunched shoulders, the left arm hanging heavy where it was "
                  "bound, the fennel stalk held out like a torch for someone else. His gestures give: open palms, "
                  "offered fire. Long burdened holds, then defiant releases where his chest opens and his head "
                  "comes up. White-gold light shot through with ember orange.", G,
                  "`staff` = the hollow fennel stalk carrying the ember (stance, flourish, Fennel Stalk); bare "
                  "hands (`none`) for the rest.")
    RT, R = ready_torch(), ready()

    A = Anim(C + "_Style_Stance", 3.4, "staff", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = heavy_left(Pose().torso(-10, 0, 3).head(8))
    a.arm("R", S("R", u=-0.8, o=0.2, f=0.4), S("R", f=1, u=0.6), D(u=1, f=0.5))
    b = Pose().torso(-6, -3, 2).head(12, 4)
    b.arm("L", S("L", u=-1, o=0.12, f=-0.1), S("L", u=-1, f=0.2))
    b.arm("R", S("R", u=-0.75, o=0.22, f=0.45), S("R", f=1, u=0.7), D(u=1, f=0.4))
    stance_loop(A, [a, b])
    A.spec("Upper-body overlay: heavy breathing in the shoulders, the stalk held out ahead like a torch, the left "
           "arm hanging dead-weight.", vfx="Ember at the stalk tip; faint ghost-chain links at the left wrist.",
           timing="3.4 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "staff", group=G, kind="Flourish", const=C)
    coil = heavy_left(stand(depth=0.05, width=0.15).torso(6, 0, 0).head(22))
    coil.arm("R", S("R", u=1, o=0.15, f=0.2), S("R", u=1, f=0.15), D(u=1, f=0.1), prop_world=True)
    strike = stand(depth=0.6, lean=10, width=0.2, stride=0.6).torso(-12, 0, 0).head(4)
    strike.arm("R", S("R", f=0.95, u=-0.25, o=0.1), S("R", f=1, u=0.1), D(u=1, f=0.6), prop_world=True)
    strike.arm("L", S("L", f=0.7, u=-0.6, o=0.1), S("L", f=1, u=0.1, o=-0.2))
    T = beat(A, 0.9, RT, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "VFX_EmberFlare").mark(T, "SFX_FireWhoosh")
    A.spec("Flourish and Realign-in. Lifts the stolen fire high and looks at it, then brings it down and offers it "
           "forward on one knee-bend, the left hand cupped underneath.", vfx="Ember swells to a flame on the offer.",
           sfx="Crackle, soft whoosh.")
    A.write()

    A = Anim(C + "_Stolen_Flame", 1.1, "none", group=G, const=C)
    reach = heavy_left(stand(depth=0.3, lean=14, stride=0.45).torso(-12, -8, 0).head(6, stab=0.6))
    reach.arm("R", D(f=1, u=0.15, r=0.05), D(f=1, u=0.2), world=True)
    snatch = heavy_left(stand(depth=0.3, lean=-6, stride=0.45).torso(6, 10, 0).head(4, -6))
    snatch.reach("R", (0.35, 0.4, -0.85), pole=(1, -0.6, 0.6))
    give = heavy_left(stand(depth=0.25, width=0.2, turn=-15).torso(-2, -30, 0).head(0, -20))
    give.arm("R", S("R", o=1, f=0.45, u=-0.05), S("R", o=0.9, f=0.6, u=0.2))
    A.key(0, R).key(0.25, reach).key(0.4, lerp_pose(R, reach, 1.06), "Linear", "In").key(0.46, snatch, "Linear", "In")
    A.key(0.56, snatch, "Cubic", "Out").key(0.78, give, "Cubic", "Out").key(0.88, give).key(1.1, R)
    A.mark(0.46, "Release").mark(0.46, "VFX_BuffTorn").mark(0.78, "VFX_BuffGiven").mark(0.46, "SFX_Snatch")
    A.timing = "1.1 s. Open-hand reach 0-0.40 s, snatch at 0.46 s (the steal), hand-off to an ally at 0.78 s."
    A.spec("Reaches out with an open hand, snatches the enemy's active buff or aura back to his chest, then sweeps "
           "it out to an ally (or keeps it).",
           tell="0.46 s open-hand reach aimed at the victim; the stolen aura visibly tears off and travels. Pop your "
                "buffs after he has used it, not before.",
           vfx="The stolen aura rips away as a ribbon of its own colour, edged in ember-gold.", sfx="Fire-suck snatch.")
    A.write()

    A = Anim(C + "_Fennel_Stalk", 1.0, "staff", group=G, const=C)
    coil = heavy_left(stand(depth=0.3, lean=10).torso(-16, 0, 0).head(-14))
    coil.arm("R", S("R", f=0.6, u=-0.75, o=0.05), S("R", f=1, u=0.05, o=-0.25), D(f=1, u=0.35, r=-0.2), prop_world=True)
    coil.reach("L", (-0.1, 0.15, -1.45), pole=(-1, -0.6, 0.2))
    strike = stand(depth=0.25, width=0.2).torso(8, 0, 0).head(14)
    strike.arm("R", S("R", f=0.5, u=0.4, o=0.25), S("R", u=1, f=0.4), D(u=1, f=0.45), prop_world=True)
    strike.arm("L", S("L", u=-0.8, o=0.45, f=0.2), S("L", u=-0.4, o=0.5, f=0.6))
    T = beat(A, 0.45, RT, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_StalkIgnites").mark(T, "SFX_Ignite")
    A.spec("Hunches over the stalk, shielding the ember with his left hand and breathing on it, then lifts it as it "
           "catches: his next 3 attacks ignite.",
           tell="Three flame pips on the stalk show the remaining igniting attacks; respect the next three swings.",
           vfx="Ember to flame; three orange-gold pips orbit the tip.", sfx="Soft blow, then a fire catching.")
    A.write()

    A = Anim(C + "_Break_The_Chains", 0.55, "none", group=G, const=C)
    bound = stand(depth=0.35, lean=12, width=0.1).torso(-18, 0, 0).head(-12)
    bound.reach("R", (-0.15, -0.55, -0.9), pole=(1, -0.3, 0.5)).reach("L", (0.15, -0.6, -0.9), pole=(-1, -0.3, 0.5))
    bound2 = stand(depth=0.4, lean=14, width=0.1).torso(-22, 0, 0).head(-16)
    bound2.reach("R", (-0.1, -0.65, -0.85), pole=(1, -0.3, 0.5)).reach("L", (0.1, -0.7, -0.85), pole=(-1, -0.3, 0.5))
    burst = stand(depth=0.3, width=0.35).torso(14, 0, 0).head(20)
    burst.arm("R", S("R", o=1, u=0.35, f=0.1), S("R", o=0.9, u=0.6, f=0.2))
    burst.arm("L", S("L", o=1, u=0.35, f=0.1), S("L", o=0.9, u=0.6, f=0.2))
    A.key(0, bound, "Linear", "In").key(0.05, bound2, "Linear", "In").key(0.09, burst, "Linear", "In")
    A.key(0.2, burst, "Cubic", "Out").key(0.38, lerp_pose(burst, R, 0.55)).key(0.55, R)
    A.mark(0.09, "Release").mark(0.09, "HitStart").mark(0.22, "HitEnd").mark(0.09, "VFX_ChainsShatter")
    A.mark(0.09, "SFX_ChainBreak")
    A.timing = ("0.55 s. Starts from the bound pose (it is a break-free from a root or stun), strains 0.05 s, bursts "
                "at 0.09 s, chain lash damage 0.09-0.22 s.")
    A.spec("Instant escape from roots and stuns: wrists bound low, a one-frame strain, then the arms burst outward "
           "and the broken chains whip around him.",
           tell="Intentionally near-instant (the GDD makes it instant), so the tell is resource-based: once you see "
                "the chains shatter, his escape is spent. Don't stand hugging him while he is rooted: the lash "
                "hits everyone close.",
           vfx="Ghost chains appear on his wrists and shatter into glowing links that lash outward.",
           sfx="Iron strain creak, heavy chain snap.")
    A.write()

    A = Anim(C + "_Forethought", 0.9, "none", group=G, const=C)
    coil = heavy_left(stand(depth=0.15, width=0.1).torso(-4, 0, 0).head(-6, -10, 10))
    coil.reach("R", (0.55, 1.75, -0.45), pole=(1, -0.2, 0.3))
    strike = heavy_left(stand(depth=0.4, lean=6, width=0.15).torso(-12, -10, 0).head(-20, -10))
    strike.arm("R", S("R", f=0.35, u=-0.85, o=0.45), S("R", f=0.45, u=-0.9, o=0.4))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_ForethoughtMarker").mark(T, "SFX_EmberSet")
    A.spec("Two fingers to his temple (forethought), then he points at the ground beside him and leaves the marker. "
           "If he dies within 10 s he rewinds to it at 40% health.",
           tell="The marker glows faintly where his finger pointed. Destroy it before you go for the kill, or the "
                "kill does not stick.",
           vfx="Small ember-gold sigil on the ground, faint pulse.", sfx="Quiet ember tick.")
    A.write()

    A = Anim(C + "_Forethought_Rewind", 0.8, "none", group=G, ability="Forethought", const=C)
    fall = kneel("R", lean=24).torso(-26, 0, 0).head(-24)
    fall.arm("R", S("R", f=0.4, u=-0.9, o=0.3), S("R", f=0.3, u=-1, o=0.2))
    fall.arm("L", S("L", f=0.2, u=-1, o=0.3), S("L", u=-1, o=0.2))
    gasp = stand(depth=0.15, lean=-6, width=0.2).torso(14, 0, 0).head(22)
    gasp.arm("R", S("R", u=-0.6, o=0.65, f=0.15), S("R", u=-0.3, o=0.6, f=0.5))
    gasp.arm("L", S("L", u=-0.7, o=0.55, f=0.05), S("L", u=-0.5, o=0.5, f=0.3))
    A.key(0, fall, "Linear", "In").key(0.1, lerp_pose(fall, gasp, 0.1), "Linear", "In").key(0.16, gasp, "Linear", "In")
    A.key(0.3, gasp, "Cubic", "Out").key(0.55, lerp_pose(gasp, R, 0.6)).key(0.8, R)
    A.mark(0.0, "VFX_RewindStreak").mark(0.16, "SFX_ReverseGasp")
    A.timing = "0.8 s. Plays on arrival at the marker: begins in his death collapse, snaps upright at 0.16 s."
    A.spec("The rewind itself: he appears at the marker still in his collapse, and snaps upright with a reversed "
           "gasp, 40% health.",
           tell="Ember streak from where he died back to the marker; he is visibly at 40%.",
           vfx="Reverse ember streak along the path; marker flares and disappears (once per 90 s).",
           sfx="Reversed fire whoosh, gasp.")
    A.write()

    A = Anim(C + "_Ult_The_Gift_Of_Fire", 1.4, "none", group=G, kind="Ultimate", ability="The Gift of Fire",
             const=C)
    coil = stand(depth=0.35, lean=10, width=0.2).torso(-18, 0, 0).head(-18)
    coil.reach("R", (0.25, 0.4, -0.85), pole=(1, -0.6, 0.4)).reach("L", (-0.25, 0.3, -0.85), pole=(-1, -0.6, 0.4))
    coil2 = stand(depth=0.45, lean=13, width=0.2).torso(-24, 0, 0).head(-24)
    coil2.reach("R", (0.2, 0.35, -0.8), pole=(1, -0.6, 0.4)).reach("L", (-0.2, 0.25, -0.8), pole=(-1, -0.6, 0.4))
    strike = stand(depth=0.4, lean=-4, width=0.4).torso(14, 0, 0).head(22)
    strike.arm("R", S("R", o=1, u=0.3, f=-0.15), S("R", o=1, u=0.4, f=-0.05))
    strike.arm("L", S("L", o=1, u=0.3, f=-0.15), S("L", o=1, u=0.4, f=-0.05))
    settle = stand(depth=0.3, width=0.35).torso(6, 0, 0).head(8)
    settle.arm("R", S("R", o=1, u=-0.1, f=0.0), S("R", o=1, u=0.1, f=0.15))
    settle.arm("L", S("L", o=1, u=-0.1, f=0.0), S("L", o=1, u=0.1, f=0.15))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, settle=settle, build=0.5, hitstop=0.15, t_settle=1.18)
    A.mark(0.0, "VFX_HeartGlow").mark(T, "Release").mark(T, "VFX_FireToAllies").mark(T, "SFX_GiftRoar")
    A.spec("Ultimate. Clutches his chest and folds over it while the fire builds inside him, holds, then throws his "
           "arms wide and his head back: the fire leaves him for every ally in 40 studs. He ends open-armed, the "
           "chained pose reversed; for 8 s he cannot attack and cannot die.",
           tell="0.9 s windup with his chest glowing through his hands; afterwards every buffed ally has ember "
                "hands. He is harmless for 8 s: ignore him and separate or burst his allies.",
           vfx="Chest glow, then ember streams to each ally in range; allies' weapons ignite; regeneration motes.",
           sfx="Heartbeat under a rising fire roar; release = big whoosh and a choir swell.",
           cam="Caster: push-in during the hold, wide pull-back on release.")
    A.write()
