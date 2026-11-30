"""The Broken Moon (God Tier) - gravity control. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Broken_Moon"
G = "God_Tier/" + C


def open_arms(p, lift=0.0, asym=0.15):
    """Low open arms, palms up, the left a touch higher: holding something weightless."""
    p.arm("R", S("R", u=-0.9 + lift, o=0.4, f=0.15), S("R", f=0.7, o=0.5, u=0.2 + lift))
    p.arm("L", S("L", u=-0.9 + lift + asym, o=0.4, f=0.15), S("L", f=0.7, o=0.5, u=0.2 + lift + asym))
    return p


def ready(depth=0.05):
    return open_arms(stand(depth=depth, width=0.1).torso(5, 0, 0).head(12, 0, 6))


def build():
    constellation(C, "The Broken Moon", "God Tier", "The One Who Turned Away",
                  "Weight that lags. She moves as if gravity reaches her late: slow floating arcs, rising onto her "
                  "toes, face tilted up toward the three moon pieces, palms up. Her releases are gravity coming back "
                  "all at once: a heavy downward snap and a dead hit-stop. Silver-white light with a white-gold rim; "
                  "three moon fragments orbit her.", G, "Bare hands (`none`).")
    R = ready()

    A = Anim(C + "_Style_Stance", 4.0, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = open_arms(Pose().torso(5, 0, 0).head(12, 0, 6))
    b = open_arms(Pose().torso(7, 6, 2).head(16, -6, 10), lift=0.2, asym=-0.1)
    c = open_arms(Pose().torso(6, -4, -1).head(14, 4, 2), lift=0.1, asym=0.3)
    stance_loop(A, [a, b, c])
    A.spec("Upper-body overlay: arms drift as if underwater, palms up, face tilted to the sky.",
           vfx="Three small moon shards orbit at shoulder height; dust motes falling upward.",
           timing="4.0 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = Pose().root(y=0.12).legs(rlift=0.15, llift=0.15, rtoe=26, ltoe=26).torso(10, 0, 0).head(26)
    coil.arm("R", S("R", u=1, o=0.4, f=0.1), S("R", u=1, o=0.5, f=0.25))
    coil.arm("L", S("L", u=1, o=0.4, f=0.1), S("L", u=1, o=0.5, f=0.25))
    strike = stand(depth=0.65, lean=6, width=0.35).torso(-10, 0, 0).head(-6)
    strike.arm("R", S("R", u=-0.95, o=0.3, f=0.2), S("R", f=0.6, u=-0.5, o=-0.2))
    strike.arm("L", S("L", u=-0.95, o=0.3, f=0.2), S("L", f=0.6, u=-0.5, o=-0.2))
    T = beat(A, 0.95, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(T, "VFX_GravityDrop").mark(T, "SFX_LowBoom")
    A.spec("Flourish and Realign-in. Floats up onto her toes lifting the moon pieces overhead, then gravity returns: "
           "fists pulled to the hips, a heavy drop.", vfx="Shards rise with her hands, then slam into orbit.",
           sfx="Airy rising tone, sub-bass thump.")
    A.write()

    A = Anim(C + "_Moonbeam", 1.1, "none", group=G, const=C)
    coil = Pose().root(y=0.06).legs(rlift=0.08, llift=0.08, rtoe=14, ltoe=14).torso(8, 8, 0).head(24, -4)
    coil.arm("R", S("R", u=1, o=0.15, f=0.05), S("R", u=1, o=0.1, f=0.1))
    coil.arm("L", S("L", u=-0.7, o=0.55, f=0.2), S("L", u=-0.2, o=0.5, f=0.6))
    strike = stand(depth=0.35, lean=8, stride=0.4).torso(-8, -6, 0).head(-10, stab=0.5)
    strike.arm("R", D(f=1, u=-0.45, r=0.05), D(f=1, u=-0.5), world=True)
    strike.arm("L", S("L", u=-0.8, o=0.5, f=-0.1), S("L", u=-0.4, o=0.5, f=0.4))
    T = beat(A, 0.5, R, coil, strike, build=0.55, hitstop=0.12)
    A.mark(0.1, "VFX_BeamCircle").mark(T, "Release").mark(T, "SFX_BeamFall")
    A.spec("Lifts her right arm straight to the moon, holds, then stabs it down at the target spot: a column of "
           "moonlight falls and pins.",
           tell="A pale circle marks the spot from 0.1 s while her arm is raised; the column falls at 0.5 s. Step out "
                "of the circle, or fight her indoors: the beam needs open sky.",
           vfx="Silver-white column with white-gold core; pinned targets get a halo ring.",
           sfx="Glassy rising tone, then a soft heavy 'whumm'.")
    A.write()

    for name, pull in (("Tide_Pull", True), ("Tide_Push", False)):
        A = Anim(C + "_" + name, 1.1, "none", group=G, ability="Tide", const=C)
        if pull:
            coil = stand(depth=0.3, lean=14, width=0.25, stride=0.35).torso(-10, 0, 0).head(10)
            coil.arm("R", D(f=1, u=0.1, r=0.45), D(f=1, u=0.1, r=0.4), world=True)
            coil.arm("L", D(f=1, u=0.1, r=-0.45), D(f=1, u=0.1, r=-0.4), world=True)
            strike = stand(depth=0.4, lean=-8, width=0.25, stride=0.35).torso(8, 0, 0).head(4)
            strike.reach("R", (1.15, -0.2, 0.15), pole=(1, -0.3, 0.8)).reach("L", (-1.15, -0.2, 0.15), pole=(-1, -0.3, 0.8))
            txt = ("Pull. Both hands reach far out in front, fingers spread, then clench and yank back to her hips.",
                   "Arms reaching OUT during the windup = a pull is coming: brace or move away from her.")
        else:
            coil = stand(depth=0.3, lean=-6, width=0.25, stride=0.35).torso(8, 0, 0).head(6)
            coil.reach("R", (0.55, 0.45, -0.7), pole=(1, -0.5, 0.6)).reach("L", (-0.55, 0.45, -0.7), pole=(-1, -0.5, 0.6))
            strike = stand(depth=0.4, lean=14, width=0.25, stride=0.45).torso(-12, 0, 0).head(10)
            strike.arm("R", D(f=1, u=0.15, r=0.2), D(f=1, u=0.3, r=0.1), world=True)
            strike.arm("L", D(f=1, u=0.15, r=-0.2), D(f=1, u=0.3, r=-0.1), world=True)
            txt = ("Push. Hands drawn in to the chest, palms out, then a two-handed shove.",
                   "Arms drawn IN during the windup = a push is coming: get your back away from walls and ledges.")
        T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.12)
        A.mark(0.05, "VFX_TideRing").mark(T, "Release").mark(T, "SFX_Tide")
        A.spec(txt[0] + " Moves every player and loose object in the area.",
               tell="0.45 s, and the two versions have opposite windups so you can tell them apart: " + txt[1],
               vfx="Area ring of rippling silver; objects lift slightly before moving.",
               sfx="Ocean-tide swell, reversed for pull.")
        A.write()

    A = Anim(C + "_Low_Gravity", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.45, lean=8, width=0.25).torso(-6, 0, 0).head(-2)
    coil.arm("R", S("R", u=-1, o=0.3, f=0.35), S("R", f=0.8, u=-0.6, o=0.2))
    coil.arm("L", S("L", u=-1, o=0.3, f=0.35), S("L", f=0.8, u=-0.6, o=0.2))
    strike = Pose().root(y=0.1).legs(rlift=0.14, llift=0.14, rtoe=26, ltoe=26).torso(8, 0, 0).head(18)
    strike.arm("R", S("R", o=0.9, u=0.35, f=0.3), S("R", o=0.8, u=0.6, f=0.4))
    strike.arm("L", S("L", o=0.9, u=0.35, f=0.3), S("L", o=0.8, u=0.6, f=0.4))
    T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_LowGravZone").mark(T, "SFX_Weightless")
    A.spec("Scoops low with both palms up, then lifts them high and wide as she rises onto her toes: the 30% "
           "gravity zone blooms around her.",
           tell="0.45 s scoop-and-lift; the zone edge is a visible ring of floating dust. Heavy attacks lose their "
                "impact inside it, so fight it with lights or leave the ring.",
           vfx="Dome edge of drifting moon-dust; loose debris floats inside.", sfx="Air pressure drop, soft chime.")
    A.write()

    A = Anim(C + "_Eclipse", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.15, width=0.15).torso(4, 0, 0).head(16)
    coil.reach("R", (0.95, 1.6, -0.8), pole=(1, -0.6, 0.3)).reach("L", (-0.95, 1.6, -0.8), pole=(-1, -0.6, 0.3))
    strike = stand(depth=0.3, width=0.15).torso(-6, 0, 0).head(-14)
    strike.reach("R", (0.1, 1.5, -1.0), pole=(1, -0.7, 0.2)).reach("L", (-0.05, 1.55, -1.15), pole=(-1, -0.7, 0.2))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_Eclipse").mark(T, "SFX_SoundCut")
    A.spec("Raises both hands either side of her face, then slides the left palm over the right fist in front of "
           "her eyes: the eclipse. Everyone but her is blinded for 2 s.",
           tell="0.42 s: two raised hands closing in front of her face. Expect 2 s of darkness: back off or hold "
                "block rather than swinging blind.",
           vfx="Screen blackout with a thin silver corona for victims; a black disc flashes over her hands.",
           sfx="All sound ducks for 2 s (victims), one low heartbeat.")
    A.write()

    A = Anim(C + "_Ult_Moonfall", 1.5, "none", group=G, kind="Ultimate", ability="Moonfall", const=C)
    coil = Pose().root(y=0.14, rx=4).legs(rlift=0.18, llift=0.18, rtoe=30, ltoe=30).torso(12, 0, 0).head(30)
    coil.arm("R", S("R", u=1, o=0.3, f=0.15), S("R", u=1, o=0.25, f=0.45))
    coil.arm("L", S("L", u=1, o=0.3, f=0.15), S("L", u=1, o=0.25, f=0.45))
    coil2 = Pose().root(y=0.2, rx=6).legs(rlift=0.24, llift=0.24, rtoe=36, ltoe=36).torso(14, 0, 0).head(34)
    coil2.arm("R", S("R", u=1, o=0.25, f=0.05), S("R", u=1, o=0.2, f=0.5))
    coil2.arm("L", S("L", u=1, o=0.25, f=0.05), S("L", u=1, o=0.2, f=0.5))
    strike = stand(depth=0.85, lean=16, width=0.4).torso(-16, 0, 0).head(-4)
    strike.arm("R", S("R", f=0.6, u=-0.8, o=0.2), S("R", f=0.4, u=-0.9, o=0.1))
    strike.arm("L", S("L", f=0.6, u=-0.8, o=0.2), S("L", f=0.4, u=-0.9, o=0.1))
    T = beat(A, 0.95, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.15, t_settle=1.22)
    A.mark(0.0, "VFX_SkyCrack").mark(T, "Release").mark(T, "VFX_ShadowStarts").mark(T, "SFX_MoonGroan")
    A.spec("Ultimate. Floats up on her toes with both hands clawed at the sky, holds as if gripping the fragment, "
           "then drags it down with her whole body. The fragment begins its fall (5 s countdown, then impact).",
           tell="0.95 s cast, then a 5 s countdown with a huge shadow on the ground that grows exactly where it "
                "lands. Read the shadow and leave it; the crater wrecks the terrain (rebuilds after 60 s).",
           vfx="Crack of light in the sky; moon fragment with white-gold rim; ground shadow and countdown ring; "
               "impact = white flash, dust dome, crater.",
           sfx="Deep stone groan through the hold; rising whistle over 5 s; impact boom.",
           cam="Caster: tilt up to the sky during the hold. All nearby: big shake on impact.")
    A.write()
