"""The Smith of the Burning Mountain (God Tier) - craftsman and constructs. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Smith_Of_The_Burning_Mountain"
G = "God_Tier/" + C


def lame(depth=0.2, lean=4, turn=0.0, stride=0.0):
    """Weight carried on the right leg; the lamed left leg turned out and stiff, hip dropped to the right."""
    p = Pose().root(y=-depth, rx=-lean, ry=turn, rz=-5)
    p.legs(r=(0.6, 0.1 - stride * 0.5), l=(-0.8, -0.25 - stride), ryaw=-6, lyaw=28)
    return p


def shoulder_hammer(p, world=False):
    p.arm("R", S("R", f=0.55, u=-0.6, o=0.4), S("R", u=1, f=0.1, o=-0.1), D(u=0.35, f=-1, r=-0.1))
    return p


def left_fist(p):
    p.arm("L", S("L", u=-1, o=0.25), S("L", u=-0.8, f=0.5))
    return p


def ready():
    return left_fist(shoulder_hammer(lame().torso(-4, 0, 6).head(0, 0, -4)))


def overhead(p, both=True):
    p.arm("R", S("R", u=1, f=-0.1, o=0.08), S("R", u=0.55, f=-0.85, o=0.0), D(u=0.3, f=-1), prop_world=True)
    if both:
        p.arm("L", S("L", u=1, f=-0.1, o=-0.3), S("L", u=0.55, f=-0.85, o=-0.5))
    return p


def slammed(p, both=True):
    p.arm("R", S("R", f=0.8, u=-0.55, o=-0.1), S("R", f=0.65, u=-0.75, o=-0.1), D(f=1, u=-0.55), prop_world=True)
    if both:
        p.arm("L", S("L", f=0.8, u=-0.55, o=-0.35), S("L", f=0.65, u=-0.75, o=-0.45))
    return p


def build():
    constellation(C, "The Smith of the Burning Mountain", "God Tier", "The Forge-God",
                  "Lamed and immovable. The weight always sits on the right leg with the left turned out and stiff, "
                  "the hip dropped; the hammer rests on the shoulder. Broad, heavy, patient: every power is a raise, "
                  "a long held breath at the top and an anvil strike that rings (hit-stop on every impact). White-"
                  "hot gold light, molten orange, heat shimmer.", G, "`hammer` for everything.")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.0, "hammer", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = left_fist(shoulder_hammer(Pose().torso(-4, 0, 6).head(0, 0, -4)))
    b = Pose().torso(-2, 3, 8).head(2, -3, -6)
    b.arm("R", S("R", f=0.5, u=-0.55, o=0.45), S("R", u=1, f=0.12, o=-0.1), D(u=0.4, f=-1, r=-0.1))
    b.arm("L", S("L", u=-1, o=0.3, f=0.05), S("L", u=-0.75, f=0.55))
    stance_loop(A, [a, b])
    A.spec("Upper-body overlay: hammer on the right shoulder, a slow heavy shrug in time with a forge rhythm; the "
           "torso stays tilted over the good leg.", vfx="Embers drift off the hammer head; heat shimmer above it.",
           timing="3.0 s loop at Action2; fade out under Action-priority powers. Master Smith (passive) is a stat "
                  "effect and has no animation.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "hammer", group=G, kind="Flourish", const=C)
    up1 = left_fist(lame(depth=0.25).torso(0, 0, 6).head(-6))
    up1.arm("R", S("R", f=0.7, u=0.3, o=0.3), S("R", u=1, f=-0.2), D(f=-0.2, u=1), prop_world=True)
    tap = left_fist(lame(depth=0.3, lean=8).torso(-10, 0, 6).head(-14))
    tap.arm("R", S("R", f=0.8, u=-0.45, o=0.15), S("R", f=0.8, u=-0.5), D(f=1, u=-0.6), prop_world=True)
    up2 = overhead(left_fist(lame(depth=0.15).torso(6, 0, 6).head(4)), both=False)
    clang = slammed(left_fist(lame(depth=0.5, lean=14).torso(-14, 0, 6).head(-16)), both=False)
    A.key(0, R).key(0.3, up1).key(0.45, up1, "Linear", "In").key(0.5, tap, "Linear", "In").key(0.56, tap)
    A.key(0.82, up2).key(0.95, lerp_pose(tap, up2, 1.05), "Linear", "In").key(1.0, clang, "Linear", "In")
    A.key(1.14, clang, "Cubic", "Out").key(1.5, R)
    A.mark(0.5, "SFX_AnvilTap").mark(1.0, "SFX_AnvilClang").mark(1.0, "VFX_ForgeSparks")
    A.timing = "1.5 s. Tap on an invisible anvil at 0.50 s, a full overhead strike at 1.00 s with a ringing hit-stop."
    A.spec("Flourish and Realign-in: two strikes on an invisible anvil, a tap and a full ringing blow, then the "
           "hammer goes back on his shoulder.", vfx="Spark fountain on the second strike.",
           sfx="Tap, then a long anvil ring.")
    A.write()

    A = Anim(C + "_Golden_Handmaidens", 1.2, "hammer", group=G, const=C)
    coil = overhead(lame(depth=0.15).torso(4, 10, 6).head(6, -10), both=False)
    coil.arm("L", S("L", f=0.8, u=0.15, o=0.4), S("L", u=1, f=0.35, o=0.1))
    strike = lame(depth=0.5, lean=12).torso(-12, -10, 6).head(-10, 8)
    strike.arm("R", S("R", f=0.45, u=-0.8, o=0.4), S("R", f=0.55, u=-0.8, o=0.3), D(f=0.45, u=-1), prop_world=True)
    strike.arm("L", S("L", f=0.6, u=-0.2, o=0.6), S("L", f=0.8, u=0.3, o=0.4))
    T = beat(A, 0.55, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_HandmaidensRise").mark(T, "SFX_ForgeBell")
    A.spec("Beckons with two fingers and raises the hammer, holds, then strikes the ground at his side: two golden "
           "automata rise from the molten crack.",
           tell="0.55 s raise; the handmaidens are big gold targets: destroy them first (they repair his constructs).",
           vfx="Molten crack, two gold automata assembling plate by plate.", sfx="Bell-like strike, clockwork whirr.")
    A.write()

    A = Anim(C + "_Bronze_Net", 1.1, "hammer", group=G, const=C)
    coil = shoulder_hammer(lame(depth=0.2, turn=20).torso(4, 24, 6).head(0, -34))
    coil.arm("L", S("L", u=0.45, o=0.75, f=-0.45), S("L", u=1, f=0.15))
    strike = shoulder_hammer(lame(depth=0.35, lean=10, turn=-10).torso(-10, -22, 6).head(4, 22))
    strike.arm("L", D(f=1, u=0.35, r=0.1), D(f=1, u=0.4, r=0.05), world=True)
    T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_NetShimmer").mark(T, "SFX_NetCast")
    A.spec("Winds up an overhand cast with the left arm (hammer stays on the shoulder) and flings the net; it drops "
           "invisibly over the area and hoists everyone inside for 1.5 s.",
           tell="The net is invisible, so the tell is his cast: 0.45 s left-arm windup, and the throwing arm points at "
                "the area. A faint bronze heat-shimmer outlines the area for 0.3 s before it hoists.",
           vfx="0.3 s bronze shimmer outline on the ground, then the net glints as it lifts.",
           sfx="Rope whip on cast, chain rattle on hoist.")
    A.write()

    A = Anim(C + "_Forge_Strike", 1.3, "hammer", group=G, const=C)
    coil = overhead(lame(depth=0.1, lean=-4).torso(10, 0, 4).head(8))
    strike = slammed(lame(depth=0.75, lean=20, stride=0.3).torso(-20, 0, 4).head(-6))
    T = beat(A, 0.55, R, coil, strike, build=0.55, hitstop=0.14)
    A.mark(T, "Release").mark(T, "HitStart").mark(T + 0.15, "HitEnd").mark(T, "VFX_MoltenSplash")
    A.mark(T, "SFX_HammerSlam")
    A.spec("Two-handed overhead slam. Molten metal splashes forward along the ground and hardens into walls.",
           tell="0.55 s raise with the hammer behind his head; the splash runs straight ahead of the hammer. Step "
                "to the side, not back. The walls that harden can trap you against him.",
           vfx="Molten splash fan forward, cools from white-gold to dark bronze walls; heat shimmer.",
           sfx="Huge anvil impact, sizzle as it cools.", cam="Medium shake in 15 studs.")
    A.write()

    A = Anim(C + "_The_Trap_Throne", 1.2, "hammer", group=G, const=C)
    coil = lame(depth=0.45, lean=12).torso(-14, 10, 6).head(-10, -8)
    coil.arm("R", S("R", u=-0.6, o=0.4, f=-0.6), S("R", f=0.6, u=-0.2, o=0.2), D(f=-0.5, u=1), prop_world=True)
    coil.arm("L", S("L", f=0.5, u=-0.8, o=-0.3), S("L", f=0.6, u=-0.7, o=-0.4))
    strike = lame(depth=0.45, lean=18).torso(-26, -6, 6).head(-6, 6)
    strike.arm("R", S("R", u=-0.6, o=0.4, f=-0.6), S("R", f=0.6, u=-0.2, o=0.2), D(f=-0.5, u=1), prop_world=True)
    strike.arm("L", S("L", o=1, f=0.55, u=-0.2), S("L", o=0.9, f=0.7, u=0.1))
    T = beat(A, 0.55, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_ThroneAppears").mark(T, "SFX_GoldChime")
    A.spec("A mock courtier's bow: he sweeps his free hand low and opens it in presentation as the beautiful throne "
           "appears.",
           tell="The bow-and-present is the tell; the throne is always the only chair on the field. Never walk near "
                "it: the first enemy who comes close is seized for 2 s.",
           vfx="Ornate gold throne with a faint heat shimmer, grab range ring visible to enemies within 15 studs.",
           sfx="Sweet chime (deceptively pleasant).")
    A.write()

    A = Anim(C + "_Ult_Volcano_Forge", 1.5, "hammer", group=G, kind="Ultimate", ability="Volcano Forge", const=C)
    coil = overhead(Pose().root(y=0.05, rx=4, rz=-5).legs(r=(0.6, 0.1), l=(-0.8, -0.25), lyaw=28, rtoe=20,
                                                          rlift=0.1).torso(12, 0, 4).head(12))
    coil2 = overhead(Pose().root(y=0.08, rx=5, rz=-5).legs(r=(0.6, 0.1), l=(-0.8, -0.25), lyaw=28, rtoe=26,
                                                           rlift=0.14).torso(14, 0, 4).head(14))
    strike = slammed(lame(depth=0.95, lean=22, stride=0.3).torso(-22, 0, 4).head(-4))
    settle = lame(depth=0.35, lean=4).torso(0, 0, 6).head(4)
    settle.arm("R", S("R", o=0.7, u=-0.3, f=0.45), S("R", f=0.6, u=0.7), D(u=1, f=0.4), prop_world=True)
    settle.arm("L", S("L", u=-1, o=0.3), S("L", u=-0.8, f=0.5))
    T = beat(A, 0.95, R, coil, strike, coil2=coil2, settle=settle, build=0.5, hitstop=0.15, t_settle=1.25)
    A.mark(0.0, "VFX_GroundGlow").mark(T, "Release").mark(T, "HitStart").mark(T + 0.15, "HitEnd")
    A.mark(T, "VFX_LavaRing").mark(T, "SFX_Eruption")
    A.spec("Ultimate. Rises on his good leg with the hammer high behind his head, holds while the ground around "
           "him glows, then smashes it down: lava erupts in a ring and he lifts the white-hot hammer (10 s).",
           tell="0.95 s: a glowing ring line on the ground around him from 0.0 s shows exactly where the lava erupts. "
                "Get outside or inside the line before the slam, then respect the white-hot hammer (+50% damage, "
                "melts armour) for 10 s: kite him, he is lamed.",
           vfx="Ring of cracked ground glowing, then a lava curtain; hammer white-hot with heavy heat shimmer and "
               "lens flare on swings.",
           sfx="Rising volcanic rumble, eruption roar, hammer hiss loop for the duration.",
           cam="Caster: low angle during the hold; heavy shake on eruption for everyone within 30 studs.")
    A.write()
