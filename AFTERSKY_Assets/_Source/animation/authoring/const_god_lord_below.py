"""The Lord Below (God Tier) - underworld control. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Lord_Below"
G = "God_Tier/" + C


def clasp(p):
    p.reach("R", (0.2, -0.35, -0.85), pole=(1, -0.6, 0.6)).reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    return p


def ready():
    return clasp(stand(depth=0.05, width=0.05).torso(0, 0, 0).head(0))


def build():
    constellation(C, "The Lord Below", "God Tier", "Keeper of the Dead",
                  "The quiet king. Upright, square, almost motionless, hands clasped at the belt. He commands with "
                  "the smallest gestures, a lowered palm, a turned wrist, a flick, and the ground does the work. "
                  "His holds are dead still; his releases are a sudden closing or dropping of the hand, never a "
                  "big swing. Dim white-gold light with violet-black shadow and gem glints.", G,
                  "Bare hands (`none`): he never needs a weapon.")
    R = ready()

    A = Anim(C + "_Style_Stance", 4.2, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = clasp(Pose().torso(0, 0, 0).head(0))
    b = clasp(Pose().torso(1.5, 0, 0).head(-2, -7))
    c = clasp(Pose().torso(0.5, 0, 0).head(0, 6))
    stance_loop(A, [a, b, c])
    A.spec("Upper-body overlay: hands clasped at the belt, almost no breath; only the head turns, slowly, to look.",
           vfx="Violet-black haze pooling at his feet; gem glints in it.",
           timing="4.2 s loop at Action2; fade out under Action-priority powers. Helm of Darkness (passive) is a "
                  "pure visibility effect and has no animation.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = stand(depth=0.05, width=0.05).torso(-2, 0, 0).head(-14)
    coil.arm("R", S("R", f=0.6, u=-0.55, o=0.2), S("R", f=1, u=0.25, o=-0.05))
    coil.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    strike = stand(depth=0.15, width=0.05).torso(-4, 0, 0).head(-10)
    strike.arm("R", S("R", f=0.4, u=-0.9, o=0.25), S("R", f=0.7, u=-0.7, o=0.1))
    strike.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    T = beat(A, 0.95, R, coil, strike, build=0.65, hitstop=0.16)
    A.mark(T, "VFX_GroundShudder").mark(T, "SFX_DeepKnell")
    A.spec("Flourish and Realign-in. Lifts one palm slowly as if raising the dead, studies it, then closes it and "
           "drops it: the ground shudders.", vfx="Shade-wisps rise from the palm, then sink.", sfx="Low bell.")
    A.write()

    A = Anim(C + "_Three_Headed_Hound", 1.2, "none", group=G, const=C)
    coil = stand(depth=0.05, width=0.05).torso(-2, 0, 0).head(-10, stab=0.4)
    coil.arm("R", D(f=1, u=-0.4, r=0.1), D(f=1, u=-0.45), world=True)
    coil.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    strike = stand(depth=0.25, width=0.1).torso(-6, 0, 0).head(-14)
    strike.arm("R", D(f=0.7, u=-0.7, r=0.1), D(f=0.6, u=-0.8), world=True)
    strike.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(T, "Release").mark(T, "VFX_HoundRises").mark(T, "SFX_TripleGrowl")
    A.spec("Extends a palm toward the guard spot and holds it there, then drops the palm: the three-headed hound "
           "climbs out of the ground at that spot.",
           tell="His palm points at the guarded spot for 0.5 s before the hound appears. Each head attacks on its "
                "own, but the hound guards only that spot: fight somewhere else.",
           vfx="Ground tears open in a violet-black ring; hound of smoke and bone with white-gold eyes.",
           sfx="Three overlapping growls (3D).")
    A.write()

    A = Anim(C + "_River_Of_Forgetting", 1.2, "none", group=G, const=C)
    coil = stand(depth=0.15, width=0.1, turn=10).torso(-4, 18, 0).head(-8, -10)
    coil.arm("R", S("R", f=0.6, u=-0.6, o=-0.6), S("R", f=0.6, u=-0.65, o=-0.65))
    coil.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    strike = stand(depth=0.25, width=0.1, turn=-10).torso(-6, -22, 0).head(-8, 16)
    strike.arm("R", S("R", f=0.55, u=-0.5, o=0.85), S("R", f=0.5, u=-0.5, o=0.9))
    strike.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_RiverFlows").mark(T, "SFX_RiverHush")
    A.spec("Holds his hand low across his body, then sweeps it out level: the grey river flows along that line, "
           "from narrow at his left to wide at his right.",
           tell="0.5 s: the sweep starts at the river's NARROW end (his left hand side) and finishes at the wide "
                "end. Cross at the narrow end; crossing slows you and puts your last ability back on cooldown.",
           vfx="Grey mist-water stream with drifting pale faces, narrow-to-wide.", sfx="Hushing water, whispers.")
    A.write()

    A = Anim(C + "_Pomegranate_Seeds", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.05, width=0.05).torso(-2, 8, 0).head(-12, -4)
    coil.reach("R", (0.35, 0.25, -0.95), pole=(1, -0.6, 0.6))
    coil.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    strike = stand(depth=0.15, width=0.05, stride=0.25).torso(-4, -10, 0).head(0, 8)
    strike.arm("R", D(f=1, u=0.05, r=0.08), D(f=1, u=0.1), world=True)
    strike.reach("L", (-0.15, -0.45, -0.85), pole=(-1, -0.6, 0.6))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_SeedsFly").mark(T, "SFX_SeedFlick")
    A.spec("Looks down at the seeds cupped in his palm, then flicks them at the target with a turn of the wrist.",
           tell="Six seed pips appear on the victim and bloom one by one; when the sixth blooms the ground drags "
                "them half under for 1.5 s. Count the blooms and be away from his team when it fills.",
           vfx="Six garnet seeds with gold rims; bloom = small red-gold flower; drag = violet ground swirl.",
           sfx="Tiny flick, six soft 'pops', a deep earth gulp.")
    A.write()

    A = Anim(C + "_Riches_Below", 1.1, "none", group=G, const=C)
    coil = stand(depth=0.3, width=0.15).torso(-4, 0, 0).head(-10)
    coil.arm("R", S("R", u=-1, o=0.35, f=0.3), S("R", u=-0.9, o=0.3, f=0.45))
    coil.arm("L", S("L", u=-1, o=0.35, f=0.3), S("L", u=-0.9, o=0.3, f=0.45))
    strike = stand(depth=0.05, width=0.15).torso(4, 0, 0).head(6)
    strike.arm("R", S("R", f=0.6, u=-0.4, o=0.55), S("R", f=0.8, u=0.55, o=0.25))
    strike.arm("L", S("L", f=0.6, u=-0.4, o=0.55), S("L", f=0.8, u=0.55, o=0.25))
    T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_GemRing").mark(T, "SFX_CrystalBurst")
    A.spec("Palms down by his thighs, a slight sink, then both palms turn up and lift: a ring of gems bursts out "
           "of the ground around him.",
           tell="0.45 s; the ring rises around him, not at you. It is a wall: go around or over, don't melee into it.",
           vfx="Ring of dark crystals with white-gold veins.", sfx="Stone crack, crystal chime.")
    A.write()

    A = Anim(C + "_Ult_The_Underworld_Rises", 1.4, "none", group=G, kind="Ultimate",
             ability="The Underworld Rises", const=C)
    coil = kneel("R", lean=10).torso(-10, 0, 0).head(-16)
    coil.arm("R", S("R", f=0.5, u=-0.8, o=0.3), S("R", f=0.45, u=-0.85, o=0.2))
    coil.reach("L", (-0.95, -0.85, -1.0), pole=(-1, -0.2, 0.5))
    coil2 = kneel("R", lean=14).torso(-14, 0, 0).head(-20)
    coil2.arm("R", S("R", f=0.5, u=-0.85, o=0.28), S("R", f=0.4, u=-0.9, o=0.2))
    coil2.reach("L", (-0.95, -0.9, -1.0), pole=(-1, -0.2, 0.5))
    strike = kneel("R", depth=1.25, lean=22).torso(-18, 0, 0).head(-6)
    strike.arm("R", S("R", f=0.55, u=-0.8, o=0.2), S("R", f=0.3, u=-1, o=0.1))
    strike.reach("L", (-0.95, -0.9, -1.0), pole=(-1, -0.2, 0.5))
    settle = stand(depth=0.3, width=0.15).torso(-2, 0, 0).head(2)
    settle.arm("R", S("R", u=-0.85, o=0.55, f=0.1), S("R", u=-0.6, o=0.6, f=0.4))
    settle.arm("L", S("L", u=-0.85, o=0.55, f=0.1), S("L", u=-0.6, o=0.6, f=0.4))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, settle=settle, build=0.5, hitstop=0.16, t_settle=1.18)
    A.mark(0.0, "VFX_GroundDarkens").mark(T, "Release").mark(T, "VFX_UnderworldRises").mark(T, "SFX_GateOpens")
    A.spec("Ultimate. Sinks to one knee and lowers his palm toward the ground with agonising slowness, holds a "
           "finger's width above it, then presses it flat: the area becomes the underworld for 8 s.",
           tell="0.9 s: the ground goes dark from 0.0 s out to the area's edge while his palm descends. Inside, "
                "enemies can't heal and his fallen allies return at 30%: leave the area or kill fast enough that "
                "the revives don't matter, and finish fights after it ends.",
           vfx="Violet-black ground with a white-gold rim; shades drift upward; gem glints in the dark.",
           sfx="Silence through the hold, then a great gate grinding open, distant choir.",
           cam="Caster: low angle push-in on the hand; release = slow tilt up.")
    A.write()
