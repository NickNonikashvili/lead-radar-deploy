"""Shared bond animations: God_Tier_Bond (any God Tier) and Unknown_Bond (the ???). Run via const_god_build_all.py."""
from const_god_lib import *


def neutral():
    p = stand(depth=0.0, width=0.0).torso(0, 0, 0).head(0)
    p.arm("R", S("R", u=-1, o=0.12, f=0.05), S("R", u=-1, f=0.2))
    p.arm("L", S("L", u=-1, o=0.12, f=0.05), S("L", u=-1, f=0.2))
    return p


def build():
    N = neutral()

    # ---------------------------------------------------------------- God Tier bond
    A = Anim("God_Tier_Bond", 4.0, "none", group="God_Tier", kind="Bond", const="_shared")
    look = stand(depth=0.05).torso(4, 0, 0).head(26)
    look.arm("R", S("R", u=-0.9, o=0.3, f=0.15), S("R", u=-0.7, f=0.6, o=0.2))
    look.arm("L", S("L", u=-0.9, o=0.3, f=0.15), S("L", u=-0.7, f=0.6, o=0.2))
    rise = Pose().root(y=0.12).legs(rlift=0.16, llift=0.16, rtoe=28, ltoe=28).torso(12, 0, 0).head(32)
    rise.arm("R", S("R", u=-0.3, o=1, f=0.25), S("R", u=0.0, o=0.9, f=0.45))
    rise.arm("L", S("L", u=-0.3, o=1, f=0.25), S("L", u=0.0, o=0.9, f=0.45))
    rise2 = Pose().root(y=0.18).legs(rlift=0.22, llift=0.22, rtoe=34, ltoe=34).torso(15, 0, 0).head(36)
    rise2.arm("R", S("R", u=-0.2, o=1, f=0.2), S("R", u=0.1, o=0.9, f=0.4))
    rise2.arm("L", S("L", u=-0.2, o=1, f=0.2), S("L", u=0.1, o=0.9, f=0.4))
    hit = Pose().root(y=0.05, rx=8).legs(rlift=0.05, llift=0.05, rtoe=10, ltoe=10).torso(22, 0, 0).head(36)
    hit.arm("R", S("R", o=1, u=-0.15, f=-0.5), S("R", o=0.9, u=-0.1, f=-0.4))
    hit.arm("L", S("L", o=1, u=-0.15, f=-0.5), S("L", o=0.9, u=-0.1, f=-0.4))
    bow = stand(depth=0.25, width=0.1).torso(-14, 0, 0).head(-18)
    bow.reach("R", (0.1, 0.3, -0.8), pole=(1, -0.7, 0.4))
    bow.arm("L", S("L", u=-1, o=0.2, f=0.1), S("L", u=-0.9, f=0.3))
    A.key(0, N).key(0.8, look).key(2.2, rise).key(2.89, rise2, "Linear", "In").key(2.95, hit, "Linear", "In")
    A.key(3.13, hit, "Cubic", "Out").key(3.55, bow).key(4.0, N)
    A.mark(0.0, "VFX_StarColumn").mark(2.95, "Release").mark(2.95, "VFX_StarEnters").mark(2.95, "SFX_ServerChime")
    A.timing = ("4.0 s. Looks up at the rising column 0-0.8 s, opens and rises onto the toes 0.8-2.2 s, held 2.2-2.89 "
                "s, the star strikes the chest at 2.95 s (hit-stop to 3.13 s), bows with a hand on the heart, neutral.")
    A.spec("Played when a God Tier final trial is beaten: the fallen star rises out of the ground as a column of "
           "white-gold light. The Stray looks up, opens their arms and rises onto their toes, holds, and the star "
           "slams into their chest (chest punched back, arms flung back), then they bow with a hand over the heart.",
           vfx="White-gold column from the ground, lens flare at its top; the star descends along it; on impact a "
               "ring of light and heat shimmer; constellation lines draw in the sky afterwards.",
           sfx="Rising choir through the hold; the impact carries the soft server-wide chime (every player hears it).",
           cam="Cinematic: low orbit during the rise, push-in on the impact, then cut to the night sky hold while the "
               "star finds its place (GDD section 12).")
    A.write()

    # ---------------------------------------------------------------- ??? bond
    A = Anim("Unknown_Bond", 4.5, "none", style="???", group="Grade_Unknown", kind="Bond", const="_shared")
    lift = stand(depth=0.0).torso(2, 0, 0).head(20)
    lift.arm("R", S("R", u=-1, o=0.12, f=0.05), S("R", u=-1, f=0.2))
    lift.arm("L", S("L", u=-1, o=0.12, f=0.05), S("L", u=-1, f=0.2))
    openp = stand(depth=0.0).torso(2, 0, 0).head(16)
    openp.arm("R", S("R", u=-0.85, o=0.25, f=0.4), S("R", u=-0.4, f=0.9, o=0.1))
    openp.arm("L", S("L", u=-0.85, o=0.25, f=0.4), S("L", u=-0.4, f=0.9, o=0.1))
    lean = Pose().root(y=-0.02, rx=-20).legs().torso(2, 0, 0).head(22)
    lean.arm("R", S("R", u=-0.8, o=0.25, f=0.5), S("R", u=-0.3, f=0.95, o=0.1))
    lean.arm("L", S("L", u=-0.8, o=0.25, f=0.5), S("L", u=-0.3, f=0.95, o=0.1))
    into = stand(depth=0.0).torso(14, 0, 0).head(26)
    into.arm("R", S("R", u=-0.5, o=0.7, f=0.1), S("R", u=-0.3, o=0.6, f=0.3))
    into.arm("L", S("L", u=-0.5, o=0.7, f=0.1), S("L", u=-0.3, o=0.6, f=0.3))
    A.key(0, N).key(1.2, lift).key(1.8, openp, "Linear", "In").key(1.95, lean, "Constant", "In")
    wrongify(A, step=0.09, skip=0.3, repeat=0.12, seed=81, keep=(1.2, 1.8, 1.95), until=1.95)
    A.frames([(3.0, into), (3.6, lerp_pose(into, N, 0.5)), (3.72, N), (3.9, into), (3.94, N), (4.5, N)])
    A.mark(0.0, "SFX_WhaleCall").mark(1.2, "VFX_WrenComesApart").mark(3.0, "Release").mark(3.0, "VFX_LightEnters")
    A.mark(3.0, "VFX_HUDForgets").mark(3.9, "VFX_NamelessStar")
    A.timing = ("4.5 s, Constant frames. Head lifts toward the light in skipped steps 0-1.2 s, hands open 1.8 s, "
                "impossible hold leaning 20 degrees toward the light 1.95-3.0 s, the light enters at 3.0 s (upright "
                "on one frame), skipped frames to neutral, and the 3.0 s pose comes back for one frame at 3.9 s.")
    A.spec("Final mission bond. The figure in the chair comes apart into light; the light crosses the hall and "
           "enters the Stray. The Stray never breathes through it: the head lifts in missing frames, the hands "
           "open, the body leans toward the light further than anyone could stand and stays there; the light "
           "enters and they are upright with nothing in between. One frame of that moment comes back afterwards.",
           vfx="Black light with a thin white edge, like a hole cut in the screen, crossing the hall; on entry the "
               "HUD flickers to ??? then back; the UI card 'CONSTELLATION BONDED - ??? - GRADE: ???'.",
           sfx="The horn (long, low, a whale across a dead ocean) under everything; at entry total silence for one "
               "beat.",
           cam="Locked-off camera, no shake, no movement at all; cut to dawn in the truck cab after.")
    A.write()
