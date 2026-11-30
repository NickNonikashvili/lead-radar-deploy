"""The World Serpent (God Tier) - grappler, attrition. Run via const_god_build_all.py."""
from const_god_lib import *

C = "World_Serpent"
G = "God_Tier/" + C


def jaws(p, open_=1.0, reach=0.0):
    """Arms forward like an open mouth: right = upper jaw, left = lower jaw."""
    p.arm("R", S("R", f=0.7 + reach, u=-0.2 + 0.1 * open_, o=0.35), S("R", f=1, u=0.2 * open_, o=-0.1))
    p.arm("L", S("L", f=0.6 + reach, u=-0.6 - 0.1 * open_, o=0.35), S("L", f=1, u=-0.2 * open_, o=-0.1))
    return p


def ready(depth=0.45):
    return jaws(stand(depth=depth, lean=12, width=0.35, stride=0.3).torso(-10, 0, 0).head(16))


def build():
    constellation(C, "The World Serpent", "God Tier", "The One Who Circles",
                  "Low, wide and sinuous. Knees bent, chest forward, the spine rolling side to side while the head "
                  "stays dead level like a snake's. The arms are jaws. Long coiling holds, then a strike that "
                  "covers the distance in two frames and clamps. White-gold light on sea-green scales; brine, "
                  "venom-green accents only on Venom.", G, "Bare hands (`none`): a grappler.")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.2, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    ps = []
    for ry, rz in ((10, 5), (0, -6), (-10, 5), (0, -6)):
        q = jaws(Pose().torso(-10, ry, rz), open_=0.8)
        q.head(16, -ry * 0.9, -rz * 0.9)
        ps.append(q)
    stance_loop(A, ps)
    A.spec("Upper-body overlay: the spine rolls in a slow figure-eight while the head stays locked on target and "
           "the jaw-arms hang open.", vfx="Scale shimmer along the forearms.",
           timing="3.2 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = stand(depth=0.55, lean=0, width=0.35, stride=0.3).torso(6, -30, 0).head(8, 30)
    coil.reach("R", (1.2, 1.3, 0.1), pole=(1, -0.5, 0.5)).reach("L", (-1.0, 1.0, -0.2), pole=(-1, -0.6, 0.4))
    strike = stand(depth=0.6, lean=22, width=0.35, stride=0.6).torso(-18, 10, 0).head(30, -10)
    strike.arm("R", D(f=1, u=0.2, r=-0.05), D(f=1, u=0.05), world=True)
    strike.arm("L", D(f=1, u=-0.25, r=0.05), D(f=1, u=-0.05), world=True)
    T = beat(A, 0.9, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "VFX_JawSnap").mark(T, "SFX_Hiss")
    A.spec("Flourish and Realign-in. Coils back with the hands raised like a cobra hood, holds, then strikes: both "
           "jaw-arms clamp shut at full reach.", vfx="Serpent silhouette behind him on the strike.",
           sfx="Long rattle-hiss, sharp clack on the snap.")
    A.write()

    A = Anim(C + "_Passive_Coil", 2.0, "none", loop=True, group=G, kind="Passive", ability="Coil", const=C)
    hold = stand(depth=0.55, lean=14, width=0.4, stride=0.25).torso(-10, 0, 0).head(10)
    hold.arm("R", S("R", f=0.95, u=-0.15, o=0.3), S("R", f=0.25, o=-1, u=0.05))
    hold.arm("L", S("L", f=0.95, u=-0.35, o=0.3), S("L", f=0.25, o=-1, u=-0.05))
    sq = stand(depth=0.62, lean=17, width=0.4, stride=0.25).torso(-16, 0, 0).head(14)
    sq.arm("R", S("R", f=0.95, u=-0.15, o=0.12), S("R", f=0.05, o=-1, u=0.05))
    sq.arm("L", S("L", f=0.95, u=-0.35, o=0.12), S("L", f=0.05, o=-1, u=-0.05))
    stance_loop(A, [hold, sq, hold, sq])
    for t in (0.5, 1.5):
        A.mark(t - 0.05, "HitStart").mark(t + 0.05, "HitEnd").mark(t, "VFX_Squeeze").mark(t, "SFX_Creak")
    A.timing = "2.0 s loop while a grab is held. Squeeze (damage + stamina drain tick) at 0.5 s and 1.5 s."
    A.spec("Passive: his grabs become constrictions. Played by the grab system while the hold lasts: both arms "
           "wrapped around the victim's torso, squeezing twice per loop.",
           tell="It starts from a normal grab, so it loses to attacks: never stand still next to him. Each squeeze "
                "is visible (shoulders crush in) and audible; Break Free still applies.",
           vfx="Translucent serpent coils around the victim tightening on each squeeze.", sfx="Leather creak per squeeze.")
    A.write()

    A = Anim(C + "_Venom", 0.9, "none", group=G, const=C)
    coil = stand(depth=0.35, lean=-8, width=0.35).torso(14, 0, 0).head(14)
    coil.reach("R", (0.6, 0.6, -0.8), pole=(1, -0.8, 0.3)).reach("L", (-0.6, 0.5, -0.8), pole=(-1, -0.8, 0.3))
    strike = stand(depth=0.5, lean=18, width=0.35, stride=0.4).torso(-18, 0, 0).head(10)
    strike.arm("R", S("R", f=0.8, u=-0.5, o=0.45), S("R", f=1, u=-0.2, o=0.2))
    strike.arm("L", S("L", f=0.8, u=-0.55, o=0.45), S("L", f=1, u=-0.25, o=0.2))
    T = beat(A, 0.4, R, coil, strike, build=0.6, hitstop=0.08)
    A.mark(T, "Release").mark(T, "VFX_VenomSpit").mark(0.05, "SFX_HissDraw")
    A.spec("Rears back with the chest swelling and claws drawn in, then the head and spine snap forward and he "
           "spits.", tell="0.4 s rear-back with a rising hiss; the spit flies straight along his head line, so "
           "sidestep across it. It halves healing: do not drink into it, cleanse or wait it out.",
           vfx="Venom-green glob with a white-gold rim; puddle that hisses.", sfx="Hiss intake, wet spit.")
    A.write()

    A = Anim(C + "_Tidal_Thrash", 1.3, "none", group=G, const=C)
    coil = Pose().root(y=0.1, rx=4).legs(r=(0.6, 0.1), l=(-0.6, 0.1), rlift=0.15, llift=0.15, rtoe=25, ltoe=25)
    coil.torso(12, 0, 0).head(8)
    coil.arm("R", S("R", u=1, f=-0.25, o=0.05), S("R", u=1, f=-0.2, o=-0.15))
    coil.arm("L", S("L", u=1, f=-0.25, o=0.05), S("L", u=1, f=-0.2, o=-0.15))
    strike = stand(depth=0.95, lean=26, width=0.45, stride=0.3).torso(-24, 0, 0).head(24)
    strike.arm("R", S("R", f=0.75, u=-0.6, o=0.0), S("R", f=0.5, u=-0.85, o=-0.1))
    strike.arm("L", S("L", f=0.75, u=-0.6, o=0.0), S("L", f=0.5, u=-0.85, o=-0.1))
    T = beat(A, 0.55, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(0.05, "VFX_WaterRises").mark(T, "Release").mark(T, "HitStart").mark(T + 0.15, "HitEnd")
    A.mark(T, "SFX_WaveSlam")
    A.spec("Tail slam: rears up tall on his toes with both arms (the tail) high behind his head, holds, then "
           "slams them into the ground; a real physics wave rolls out forward.",
           tell="0.55 s rear-up with a wall of water rising behind him. The wave travels forward from his hands: "
                "jump it or get to the side; loose objects ride it too.",
           vfx="Water column behind him, then a forward wave with white-gold foam crest.", sfx="Water rush, slam.",
           cam="Medium shake for anyone the wave hits.")
    A.write()

    A = Anim(C + "_Shed_Skin", 0.7, "none", group=G, const=C)
    coil = stand(depth=0.5, lean=10, width=0.2).torso(-20, 0, 0).head(-6)
    coil.reach("R", (-0.9, 0.5, -0.6), pole=(1, -0.6, 0.2)).reach("L", (0.9, 0.4, -0.65), pole=(-1, -0.6, 0.2))
    strike = stand(depth=0.65, lean=8, width=0.45, turn=25).torso(-6, 20, 0).head(10, -30)
    strike.arm("R", S("R", u=-0.3, o=1, f=0.1), S("R", u=-0.1, o=1, f=0.4))
    strike.arm("L", S("L", u=-0.5, o=0.9, f=0.3), S("L", u=-0.3, o=0.8, f=0.6))
    T = beat(A, 0.18, R, coil, strike, build=0.6, hitstop=0.08, snap=0.05)
    A.mark(T, "Release").mark(T, "VFX_SkinDecoy").mark(T, "SFX_Tear")
    A.spec("Contracts into a hunch, then tears out of his skin sideways. The skin stays standing in the hunched "
           "pose as a decoy; all debuffs are cleansed.",
           tell="The decoy is frozen in the hunched pose from 0.18 s and does not breathe or roll its spine; the "
                "real serpent is the one still swaying.",
           vfx="Pale translucent husk left at the start position, white-gold seams.", sfx="Dry papery tear.")
    A.write()

    A = Anim(C + "_Burrow", 1.6, "none", group=G, const=C)
    dive = Pose().root(y=0.0, rx=-10).legs(rtoe=20, ltoe=20, rlift=0.1, llift=0.1).torso(-10, 0, 0).head(4)
    dive.arm("R", S("R", u=1, f=0.3, o=-0.1), S("R", u=1, f=0.35, o=-0.2))
    dive.arm("L", S("L", u=1, f=0.3, o=-0.1), S("L", u=1, f=0.35, o=-0.2))
    under = stand(depth=1.5, lean=40, width=0.4).torso(-30, 0, 0).head(30)
    under.arm("R", S("R", f=0.6, u=-0.8, o=-0.05), S("R", f=0.2, u=-1, o=-0.1))
    under.arm("L", S("L", f=0.6, u=-0.8, o=-0.05), S("L", f=0.2, u=-1, o=-0.1))
    rise = Pose().root(y=0.6, rx=6).legs(rlift=0.6, llift=0.6, rtoe=40, ltoe=40).torso(10, 0, 0).head(10)
    rise.arm("R", S("R", u=1, f=0.4, o=0.25), S("R", u=1, f=0.5, o=0.15))
    rise.arm("L", S("L", u=0.6, f=0.8, o=0.3), S("L", u=0.3, f=1, o=0.2))
    A.key(0, R).key(0.14, dive, "Linear", "In").key(0.3, under, "Cubic", "InOut")
    A.key(0.85, lerp_pose(under, R, -0.04), "Cubic", "InOut").key(1.19, under, "Linear", "In")
    A.key(1.25, rise, "Linear", "In").key(1.36, rise, "Cubic", "Out").key(1.6, R)
    A.mark(0.3, "IFrameStart").mark(0.3, "VFX_Submerge").mark(0.85, "VFX_GroundBulge").mark(0.85, "SFX_Rumble")
    A.mark(1.25, "IFrameEnd").mark(1.25, "HitStart").mark(1.36, "HitEnd").mark(1.25, "SFX_Erupt")
    A.timing = ("1.6 s. Dive 0-0.30 s (hidden + untargetable from 0.30 s), underground hold 0.30-0.85 s (gameplay "
                "may pause the track here with AdjustSpeed(0) while he travels), ground bulge under the target at "
                "0.85 s, eruption at 1.25 s (0.40 s after the bulge), recover to 1.6 s.")
    A.spec("Dives into the ground or water and erupts under the target with both arms thrown up like jaws.",
           tell="Honest 0.40 s: the ground (or water) bulges and rumbles under the target 0.40 s before he erupts. "
                "Move off the bulge.",
           vfx="Sand/water splash ring on submerge; travelling ripple; bulge with white-gold cracks; eruption plume.",
           sfx="Submerge splash, rumble on the bulge (3D at the target), eruption crack.")
    A.write()

    A = Anim(C + "_Ult_Ouroboros", 1.4, "none", group=G, kind="Ultimate", ability="Ouroboros", const=C)
    coil = stand(depth=0.6, lean=10, width=0.45).torso(-6, -32, 0).head(14, 30)
    coil.arm("R", S("R", o=1, u=0.1, f=-0.35), S("R", o=0.7, u=0.1, f=0.7))
    coil.arm("L", S("L", o=1, u=0.0, f=0.25), S("L", o=0.6, u=0.0, f=0.8))
    coil2 = stand(depth=0.7, lean=12, width=0.45).torso(-8, -42, 0).head(16, 40)
    coil2.arm("R", S("R", o=1, u=0.12, f=-0.45), S("R", o=0.75, u=0.1, f=0.65))
    coil2.arm("L", S("L", o=1, u=0.0, f=0.15), S("L", o=0.65, u=0.0, f=0.75))
    strike = stand(depth=0.75, lean=16, width=0.45).torso(-14, 14, 0).head(16, -12)
    strike.reach("R", (0.12, 0.4, -1.7), pole=(1, -0.2, 0.3)).reach("L", (-0.12, 0.35, -1.7), pole=(-1, -0.2, 0.3))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.14, t_settle=1.17)
    A.mark(0.0, "VFX_RingTrace").mark(T, "Release").mark(T, "VFX_RingCloses").mark(T, "SFX_SerpentRoar")
    A.spec("Ultimate. Winds his whole torso around with the arms spread as wide as they go, tracing the ring, holds, "
           "then swings round and clamps both hands together in front: the serpent bites its tail and he becomes "
           "the ring (model swap at Release).",
           tell="0.9 s: a glowing line traces the ring on the ground from 0.0 s. After the clamp, the ring keeps a "
                "visible gap for its first second (marked by the two unclosed jaw-heads): that gap is the exit.",
           vfx="Ring trace in white-gold sea-foam; serpent body erupts along it; the gap is lit between the jaws.",
           sfx="Long scaled slither through the hold, then a deep roar and a jaw clack when the ring closes.",
           cam="Caster: pull up and out to frame the ring.")
    A.write()
