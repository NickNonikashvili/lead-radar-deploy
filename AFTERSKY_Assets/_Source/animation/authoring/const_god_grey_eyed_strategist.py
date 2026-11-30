"""The Grey-Eyed Strategist (God Tier) - tactician and team leader. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Grey_Eyed_Strategist"
G = "God_Tier/" + C


def spear_up(p, world=True):
    p.arm("R", S("R", u=-1, o=0.2, f=0.1), S("R", f=1, u=0.5, o=0.05), D(u=1), prop_world=world)
    return p


def shield_carry(p):
    p.arm("L", S("L", u=-0.8, o=0.2, f=0.4), S("L", f=0.5, o=-0.85, u=0.1))
    return p


def ready():
    return shield_carry(spear_up(stand(depth=0.15, width=0.2, stride=0.3, fwd_foot="L").torso(0, 5, 0).head(0)))


def throw(A, T, R, coil_t=0.55):
    coil = stand(depth=0.3, width=0.2, stride=0.75, fwd_foot="L", turn=-30).torso(4, -26, 0).head(0, 50)
    coil.arm("R", S("R", u=0.3, o=0.8, f=-0.45), S("R", u=1, f=0.12, o=0.1), D(f=1, u=0.08), prop_world=True)
    coil.arm("L", D(f=1, u=0.2, r=-0.12), D(f=1, u=0.2), world=True)
    strike = stand(depth=0.4, lean=12, width=0.2, stride=0.75, fwd_foot="L", turn=12).torso(-12, 28, 0).head(4, -36)
    strike.arm("R", D(f=1, r=-0.1), D(f=1, u=-0.15, r=-0.2), D(f=1, u=-0.05), world=True)
    strike.arm("L", S("L", u=-0.6, o=0.4, f=-0.6), S("L", f=0.5, u=-0.3, o=0.2))
    return beat(A, T, R, coil, strike, build=coil_t, hitstop=0.1)


def build():
    constellation(C, "The Grey-Eyed Strategist", "God Tier", "Lady of Wisdom and War",
                  "A general who never wastes a motion. Upright hoplite carriage, spear vertical at her side, "
                  "shield-forearm across the body, head level and always tracking. Her holds are calculation; her "
                  "releases are decisive, chess-move snaps that stop dead. White-gold light with a cool grey-silver "
                  "edge; owl feathers.", G,
                  "`spear` (stance, flourish, Owl Scout, Gambit, Pinning Spear, Ultimate); `sword_shield` for Aegis, "
                  "the conjured shield (the preview shows a sword in the right hand: read it as her spear held short).")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.0, "spear", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = shield_carry(spear_up(Pose().torso(0, 5, 0).head(0), world=False))
    b = shield_carry(spear_up(Pose().torso(1.5, 2, 0).head(0, 5), world=False))
    stance_loop(A, [a, b])
    A.spec("Upper-body overlay: spear upright at her side, shield-forearm across the body; only the eyes and head "
           "track.", vfx="Small grey owl-feather drift; a faint grid-line shimmer where she looks.",
           timing="3.0 s loop at Action2; fade out under Action-priority powers. Owl's Insight (passive) is a "
                  "HUD effect and has no animation.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "spear", group=G, kind="Flourish", const=C)
    coil = shield_carry(stand(depth=0.1, width=0.2, stride=0.3, fwd_foot="L").torso(6, 0, 0).head(8))
    coil.arm("R", S("R", u=0.75, o=0.6, f=0.0), S("R", u=1, o=0.3, f=0.3), D(f=1, u=0.4), prop_world=True)
    strike = stand(depth=0.45, lean=8, width=0.2, stride=0.75, fwd_foot="L").torso(-6, 15, 0).head(0, -12)
    strike.arm("R", D(f=1, u=0.0, r=0.0), D(f=1, u=0.0), D(f=1, u=0.0), world=True)
    strike.arm("L", S("L", f=0.5, u=-0.5, o=0.5), S("L", f=0.8, u=0.2, o=0.2))
    T = beat(A, 0.9, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(T, "VFX_CommandLine").mark(T, "SFX_OwlCry")
    A.spec("Flourish and Realign-in. Raises the spear high, then levels it at the enemy in a lunge: the command.",
           vfx="A thin grey-gold line extends from the spear tip.", sfx="Owl cry, spear ring.")
    A.write()

    A = Anim(C + "_Aegis", 2.4, "sword_shield", group=G, const=C)
    R2 = shield_carry(stand(depth=0.15, width=0.2, stride=0.3, fwd_foot="L").torso(0, 5, 0).head(0))
    R2.arm("R", S("R", u=-1, o=0.2, f=0.1), S("R", f=1, u=0.3, o=0.05), D(f=1, u=0.6), prop_world=True)
    coil = stand(depth=0.3, width=0.25, stride=0.4, fwd_foot="L").torso(4, 20, 0).head(0, -10)
    coil.arm("L", S("L", u=-0.6, o=0.3, f=0.2), S("L", f=0.7, o=-0.5, u=0.2))
    coil.arm("R", S("R", u=-0.7, o=0.3, f=-0.3), S("R", f=0.8, u=0.1), D(f=1, u=0.5), prop_world=True)
    guard = stand(depth=0.55, width=0.35, stride=0.45, fwd_foot="L").torso(-8, -4, 0).head(-4, 4)
    guard.arm("L", S("L", f=0.95, u=-0.1, o=0.25), S("L", u=1, f=0.15, o=-0.15))
    guard.arm("R", S("R", u=-0.6, o=0.35, f=-0.35), S("R", f=0.9, u=0.2), D(f=1, u=0.45), prop_world=True)
    gl = stand(depth=0.58, width=0.35, stride=0.45, fwd_foot="L", turn=12).torso(-8, 10, 0).head(-4, -8)
    gl.arm("L", S("L", f=0.95, u=-0.1, o=0.25), S("L", u=1, f=0.15, o=-0.15))
    gl.arm("R", S("R", u=-0.6, o=0.35, f=-0.35), S("R", f=0.9, u=0.2), D(f=1, u=0.45), prop_world=True)
    gr = stand(depth=0.58, width=0.35, stride=0.45, fwd_foot="L", turn=-12).torso(-8, -16, 0).head(-4, 14)
    gr.arm("L", S("L", f=0.95, u=-0.1, o=0.25), S("L", u=1, f=0.15, o=-0.15))
    gr.arm("R", S("R", u=-0.6, o=0.35, f=-0.35), S("R", f=0.9, u=0.2), D(f=1, u=0.45), prop_world=True)
    A.key(0, R2).key(0.12, coil, "Linear", "In").key(0.2, guard, "Linear", "In").key(0.3, guard)
    A.key(0.8, gl).key(1.3, guard).key(1.8, gr).key(2.2, guard, "Cubic", "Out").key(2.4, R2)
    A.mark(0.2, "Release").mark(0.2, "VFX_AegisDome").mark(0.2, "SFX_ShieldClang").mark(2.2, "VFX_AegisEnd")
    A.timing = ("2.4 s. Guard snaps up at 0.20 s; the all-round block lasts exactly 2.0 s (0.20-2.20 s) while she "
                "sweeps the guard left and right; drops at 2.20 s.")
    A.spec("Shield snapped up in a low hoplite crouch, the guard turning slowly left and right: she blocks from "
           "every direction for 2 s and reflects posture damage.",
           tell="Unmistakable turtle pose with a grey-gold dome. It is a block: blocks lose to grabs, so grab her; "
                "do not feed it heavy attacks (posture comes back to you). It ends exactly when the dome fades.",
           vfx="Hemispherical grey-gold dome of overlapping owl-feather plates; hits spark on it.",
           sfx="Shield clang on raise, low hum while held, ring-out at the end.")
    A.write()

    A = Anim(C + "_Owl_Scout", 1.0, "spear", group=G, const=C)
    coil = spear_up(stand(depth=0.15, width=0.2, stride=0.3, fwd_foot="L").torso(2, 14, 0).head(4, 30))
    coil.arm("L", S("L", o=1, u=0.1, f=0.1), S("L", f=1, u=0.1, o=0.15))
    strike = spear_up(stand(depth=0.3, width=0.2, stride=0.45, fwd_foot="L").torso(-6, -8, 0).head(6, 6))
    strike.arm("L", D(f=1, u=0.5, r=-0.1), D(f=1, u=0.55), world=True)
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_OwlLaunch").mark(T, "SFX_OwlWings")
    A.spec("The owl perches on her left forearm held out to the side; she casts it forward along the path she drew "
           "and it marks everything it passes.",
           tell="The owl is visible and slow; everything it passes is marked. Stay out of its path or shoot it.",
           vfx="Grey-gold owl leaving a faint flight-path line; marked targets get a small eye icon.",
           sfx="Soft wingbeats, one hoot when it marks.")
    A.write()

    A = Anim(C + "_Gambit", 1.3, "spear", group=G, const=C)
    def point(turn, lr, depth):
        p = shield_carry(stand(depth=depth, width=0.2, stride=0.45, fwd_foot="L", turn=turn * 0.4)
                         .torso(-6, turn * 0.6, 0).head(-6, turn * 0.2))
        p.arm("R", D(f=1, u=-0.2, r=lr), D(f=1, u=-0.35, r=lr), D(f=1, u=-0.55, r=lr * 1.2), world=True)
        return p
    pl, pc, pr = point(30, -0.6, 0.3), point(0, 0.0, 0.32), point(-30, 0.6, 0.3)
    A.key(0, R).key(0.24, lerp_pose(R, pl, 0.85), "Linear", "In").key(0.3, pl, "Linear", "In")
    A.key(0.38, pl).key(0.49, lerp_pose(pl, pc, 0.85), "Linear", "In").key(0.55, pc, "Linear", "In")
    A.key(0.63, pc).key(0.74, lerp_pose(pc, pr, 0.85), "Linear", "In").key(0.8, pr, "Linear", "In")
    A.key(0.9, pr).key(1.3, R)
    for t in (0.3, 0.55, 0.8):
        A.mark(t, "Release").mark(t, "SFX_MarkerSet")
    A.mark(0.3, "VFX_GambitDamage").mark(0.55, "VFX_GambitGuard").mark(0.8, "VFX_GambitSpeed")
    A.timing = "1.3 s. Three decisive spear-points: left marker at 0.30 s, centre 0.55 s, right 0.80 s."
    A.spec("Three precise jabs of the spear tip at three spots: left, centre, right. Each places a marker (+20% "
           "damage, +20% damage reduction, +20% speed for allies standing on it).",
           tell="Markers are colour-coded (red-gold damage, grey-gold guard, pale-gold speed). Knock her allies off "
                "them or fight away from them.",
           vfx="Gold-rimmed tiles with an owl sigil.", sfx="Three crisp taps, like pieces set on a board.")
    A.write()

    A = Anim(C + "_Pinning_Spear", 1.3, "spear", group=G, const=C)
    T = throw(A, 0.62, R, coil_t=0.55)
    A.mark(0.05, "VFX_SpearGlint").mark(T, "Release").mark(T, "SFX_SpearThrow")
    A.spec("Deliberate spear throw: turns side-on, cocks the spear and sights along her left arm, a long hold, then "
           "throws. It pins the target to the nearest wall.",
           tell="Slow throw by design: 0.62 s windup with the spear cocked and the left arm pointing at you. Sidestep "
                "on the snap, and stay away from walls behind you.",
           vfx="Grey-gold spear trail; pin = spear standing in the wall with a white-gold flash.",
           sfx="Rising whistle in the hold; heavy thunk on pin.")
    A.write()

    A = Anim(C + "_Ult_Winged_Victory", 1.4, "spear", group=G, kind="Ultimate", ability="Winged Victory", const=C)
    coil = Pose().root(y=0.1).legs(r=(0.6, 0.1), l=(-0.6, -0.1), rlift=0.14, llift=0.14, rtoe=26, ltoe=26)
    coil.torso(8, 0, 0).head(16)
    coil.arm("R", S("R", u=1, o=0.15), S("R", u=1, o=0.1, f=0.1), D(u=1), prop_world=True)
    coil.arm("L", S("L", u=0.55, o=1, f=0.05), S("L", u=0.7, o=0.9, f=0.1))
    coil2 = Pose().root(y=0.16).legs(r=(0.6, 0.1), l=(-0.6, -0.1), rlift=0.2, llift=0.2, rtoe=32, ltoe=32)
    coil2.torso(10, 0, 0).head(20)
    coil2.arm("R", S("R", u=1, o=0.12), S("R", u=1, o=0.05, f=0.05), D(u=1), prop_world=True)
    coil2.arm("L", S("L", u=0.65, o=1, f=0.0), S("L", u=0.8, o=0.85, f=0.05))
    strike = stand(depth=0.45, width=0.35, stride=0.3, fwd_foot="L").torso(-6, 0, 0).head(4)
    strike.arm("R", S("R", f=0.4, u=-0.6, o=0.45), S("R", f=1, u=0.55), D(u=1), prop_world=True)
    strike.arm("L", S("L", u=-0.35, o=1, f=-0.15), S("L", u=-0.25, o=1, f=0.0))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.14, t_settle=1.17)
    A.mark(0.0, "VFX_WingsUnfold").mark(T, "Release").mark(T, "VFX_VictoryRing").mark(T, "SFX_Fanfare")
    A.spec("Ultimate. Rises on her toes with the spear straight up and her left arm spread like a wing, holds, then "
           "drives the spear-butt down and sweeps the wing: every ally in 40 studs shares her Insight and +25% "
           "damage for 10 s.",
           tell="0.9 s, huge spectral wings behind her; afterwards her allies carry grey-gold wing marks. She is the "
                "multiplier: separate her from the team or wait the 10 s out.",
           vfx="Spectral grey-gold wings, ring pulse to 40 studs, wing marks on buffed allies.",
           sfx="Wing unfurl, short brass-like swell.", cam="Caster: crane up during the hold.")
    A.write()
