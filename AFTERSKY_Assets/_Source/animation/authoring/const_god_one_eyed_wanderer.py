"""The One-Eyed Wanderer (God Tier) - foresight, precision. Run via const_god_build_all.py."""
from const_god_lib import *

C = "One_Eyed_Wanderer"
G = "God_Tier/" + C


def ready(depth=0.15):
    """Old wanderer leaning on his spear like a staff; head turned a little right so the left (seeing) eye leads."""
    p = stand(depth=depth, lean=3, width=0.1).torso(-8, 0, 0).head(6, -12, stab=0.4)
    p.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1), prop_world=True)
    p.arm("L", S("L", u=-1, o=0.15, f=0.15), S("L", u=-0.8, f=0.5))
    return p


def eye_cover(p, bow=-14):
    """Left hand over the missing right eye, head bowed into it."""
    p.reach("L", (0.25, 1.55, -0.9), pole=(-0.5, -1, -0.2)).head(bow, -8, 8)
    return p


def build():
    constellation(C, "The One-Eyed Wanderer", "God Tier", "The Allfather",
                  "An old king on the road. Slight stoop, the spear planted like a walking staff, the head always "
                  "turned a few degrees right so the one seeing eye leads. Patient, economical, almost lazy until "
                  "he acts, then exact: long sighting holds and a single clean snap. White-gold light leaks from "
                  "the empty eye on every release.", G,
                  "`spear` for everything: the never-missing spear is his weapon and walking staff.")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.6, "spear", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = Pose().torso(-8, 0, 0).head(2, -12)
    a.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1))
    a.arm("L", S("L", u=-1, o=0.15, f=0.15), S("L", u=-0.8, f=0.5))
    b = Pose().torso(-6, -4, 0).head(4, -22, 4)
    b.arm("R", S("R", u=-0.9, o=0.27, f=0.38), S("R", f=0.6, u=0.8, o=0.05), D(u=1))
    b.arm("L", S("L", u=-1, o=0.18, f=0.2), S("L", u=-0.8, f=0.55))
    c = Pose().torso(-7, 3, 0).head(0, -6, -3)
    c.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1))
    c.arm("L", S("L", u=-1, o=0.15, f=0.15), S("L", u=-0.8, f=0.5))
    stance_loop(A, [a, b, c])
    A.spec("Upper-body overlay: leaning on the spear like a staff, the head slowly scanning with the one eye.",
           vfx="Faint white-gold glint in the empty eye socket each time the head settles.",
           timing="3.6 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "spear", group=G, kind="Flourish", const=C)
    coil = eye_cover(stand(depth=0.3, lean=6).torso(-14, 0, 0))
    coil.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1), prop_world=True)
    strike = stand(depth=0.25, width=0.25).torso(8, 0, 0).head(14, -12)
    strike.arm("L", S("L", o=1, u=0.35, f=0.3), S("L", o=1, u=0.4, f=0.5))
    strike.arm("R", S("R", u=-0.6, o=0.3, f=0.6), S("R", f=0.4, u=0.95), D(u=1), prop_world=True)
    T = beat(A, 0.9, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(0.2, "VFX_EyeLeak").mark(T, "VFX_EyeFlare").mark(T, "SFX_RavenCall")
    A.spec("Flourish and Realign-in. Covers the empty eye with his left hand and bows his head into it, then flings "
           "the hand away and looks up: the socket flares.", vfx="Light leaking between the fingers, then a flare.",
           sfx="Wind through branches, two raven calls.")
    A.write()

    A = Anim(C + "_Spear_That_Never_Misses", 1.3, "spear", group=G, const=C)
    coil = stand(depth=0.3, lean=-3, width=0.2, stride=0.7, fwd_foot="L", turn=-30).torso(6, -26, 0).head(-2, 50)
    coil.arm("R", S("R", u=0.3, o=0.8, f=-0.45), S("R", u=1, f=0.12, o=0.1), D(f=1, u=0.1), prop_world=True)
    coil.arm("L", D(f=1, u=0.22, r=-0.12), D(f=1, u=0.2), world=True)
    strike = stand(depth=0.4, lean=12, width=0.2, stride=0.7, fwd_foot="L", turn=12).torso(-12, 28, 0).head(4, -36)
    strike.arm("R", D(f=1, r=-0.1), D(f=1, u=-0.15, r=-0.2), D(f=1, u=-0.05), world=True)
    strike.arm("L", S("L", u=-0.6, o=0.4, f=-0.6), S("L", f=0.5, u=-0.3, o=0.2))
    T = beat(A, 0.6, R, coil, strike, build=0.55, hitstop=0.1)
    A.mark(0.1, "VFX_SightLine").mark(T, "Release").mark(T, "SFX_SpearHum")
    A.spec("Homing spear throw. He turns side-on, sights along the straight left arm with the one eye for a long "
           "beat, then throws with the whole body.",
           tell="Long 0.6 s sighting hold: the spear is cocked and his one eye and left arm line up on you. The spear "
                "is slow and homing; it only loses you if you break line of sight, so move behind cover during the "
                "sighting hold, not after the throw.",
           vfx="Thin white-gold sight line from his eye to the target during the hold (enemy-visible); spear trail.",
           sfx="Low hum rising through the hold, hum doppler as it flies.")
    A.write()

    A = Anim(C + "_Two_Ravens", 1.2, "spear", group=G, const=C)
    perch = stand(depth=0.2, width=0.15, turn=10).torso(-4, 14, 0).head(6, 26)
    perch.arm("L", S("L", o=0.95, u=0.05, f=0.2), S("L", f=0.25, u=1, o=0.2))
    perch.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1), prop_world=True)
    perch2 = lerp_pose(R, perch, 1.08)
    cast1 = stand(depth=0.3, width=0.15, turn=-6).torso(-8, -10, 0).head(2, 4)
    cast1.arm("L", D(f=1, u=0.55, r=-0.15), D(f=1, u=0.6, r=-0.1), world=True)
    cast1.arm("R", S("R", u=-0.85, o=0.3, f=0.3), S("R", f=0.6, u=0.75, o=0.1), D(u=1), prop_world=True)
    point = stand(depth=0.3, width=0.15, turn=-6).torso(-8, -12, 0).head(6, 6)
    point.arm("L", S("L", u=-0.4, o=0.6, f=0.3), S("L", u=-0.1, o=0.5, f=0.7))
    point.arm("R", S("R", f=0.55, u=-0.45, o=0.3), S("R", f=1, u=0.35), D(f=1, u=0.5), prop_world=True)
    cast2 = stand(depth=0.4, width=0.15, stride=0.3, turn=-6).torso(-14, -12, 0).head(2, 6)
    cast2.arm("L", S("L", u=-0.4, o=0.6, f=0.3), S("L", u=-0.1, o=0.5, f=0.7))
    cast2.arm("R", D(f=1, u=0.0, r=0.1), D(f=1, u=0.1), D(f=1, u=0.1), world=True)
    A.key(0, R).key(0.25, perch).key(0.39, perch2, "Linear", "In").key(0.45, cast1, "Linear", "In")
    A.key(0.53, cast1, "Cubic", "Out").key(0.64, point, "Linear", "In").key(0.7, cast2, "Linear", "In")
    A.key(0.8, cast2, "Cubic", "Out").key(0.98, lerp_pose(cast2, R, 0.5)).key(1.2, R)
    A.mark(0.45, "Release").mark(0.45, "VFX_RavenScout").mark(0.7, "Release").mark(0.7, "VFX_RavenThief")
    A.mark(0.45, "SFX_RavenCaw")
    A.spec("Two releases. The scout raven lifts off the raised left forearm at 0.45 s; the thief raven goes at "
           "0.70 s along the line of the lowered spear tip toward its victim.",
           timing="1.2 s. Perch 0-0.39 s, scout release 0.45 s, spear points 0.64 s, thief release 0.70 s, recover.",
           tell="The second snap points the spear at the buff-theft victim: if the spear tip is on you, expect to "
                "lose a buff; the thief raven is a slow flier and can be shot down before it arrives.",
           vfx="Two ravens of dark smoke with white-gold eyes; the scout leaves a reveal ring where it passes.",
           sfx="Two distinct caws (scout high, thief low).")
    A.write()

    A = Anim(C + "_Runes", 1.2, "spear", group=G, const=C)
    coil = kneel("R", lean=8).torso(4, 0, 0).head(-10)
    coil.arm("R", S("R", f=0.45, u=0.85, o=0.2), S("R", f=0.35, u=1), D(u=-0.45, f=1), prop_world=True)
    coil.reach("L", (-0.9, -0.9, -1.2), pole=(-1, -0.3, 0.3))
    strike = kneel("R", lean=18).torso(-12, 0, 0).head(-18)
    strike.arm("R", S("R", f=0.9, u=-0.2, o=0.1), S("R", f=0.8, u=-0.55), D(u=-0.65, f=1), prop_world=True)
    strike.reach("L", (-0.9, -0.9, -1.2), pole=(-1, -0.3, 0.3))
    T = beat(A, 0.55, R, coil, strike, build=0.6, hitstop=0.12, t_settle=0.85)
    A.mark(T, "Release").mark(T, "VFX_RuneCarve").mark(T, "SFX_StoneScrape")
    A.spec("Drops to one knee and carves the chosen rune into the ground with the spear point.",
           tell="0.55 s kneel-and-carve: he is low and still, a good moment to punish. The rune that appears is "
                "colour-coded so enemies know which one it is: Thorns (red-gold, damage: do not stand on it), "
                "Protection (white-gold shield), Journey (pale blue-gold speed).",
           vfx="Rune glyph burns into the ground from the spear point; faint glow for its whole duration.",
           sfx="Stone scrape, then a low bell tone per rune type.")
    A.write()

    A = Anim(C + "_Eight_Legged_Steed", 1.3, "spear", group=G, const=C)
    coil = stand(depth=0.2, width=0.15).torso(4, 0, 0).head(10)
    coil.reach("L", (0.0, 1.25, -0.95), pole=(-0.6, -1, 0))
    coil.arm("R", S("R", u=0.7, o=0.6), S("R", u=1, o=0.3, f=0.2), D(u=1), prop_world=True)
    hop = Pose().root(y=0.9, rx=-6).legs(r=(0.6, 0.2), l=(-0.6, 0.2), rlift=0.9, llift=0.9, rtoe=30, ltoe=30)
    hop.torso(-6, 0, 0).head(6)
    hop.arm("L", S("L", f=0.7, u=-0.2, o=0.3), S("L", f=1, u=0.1))
    hop.arm("R", S("R", u=0.2, o=0.6, f=0.4), S("R", f=0.6, u=0.8), D(u=1, f=0.3), prop_world=True)
    seat = Pose().root(y=-0.5, rx=-12).legs(r=(1.15, 0.15), l=(-1.15, 0.15), rlift=0.45, llift=0.45, rtoe=20,
                                             ltoe=20, knee_out=25, ryaw=-20, lyaw=20)
    seat.torso(-4, 0, 0).head(14)
    seat.arm("L", S("L", f=0.9, u=-0.45, o=0.1), S("L", f=1, u=0.0, o=-0.2))
    seat.arm("R", S("R", f=0.3, u=-0.8, o=0.35), S("R", f=1, u=0.25, o=0.1), D(f=1, u=0.45), prop_world=True)
    A.key(0, R).key(0.3, coil).key(0.44, lerp_pose(R, coil, 1.08), "Linear", "In").key(0.5, hop, "Linear", "In")
    A.key(0.62, hop, "Cubic", "In").key(0.8, seat, "Cubic", "Out").key(1.0, seat, "Cubic", "InOut")
    A.key(1.3, lerp_pose(seat, R, 0.0))
    A.mark(0.05, "SFX_Whistle").mark(0.5, "Release").mark(0.5, "VFX_SteedForms").mark(0.8, "SFX_HoovesLand")
    A.spec("Whistle with the left hand at the mouth, then a hop as the eight-legged steed forms under him; he lands "
           "in the saddle. Ends in the riding seat: hold the last frame (AdjustSpeed 0) while mounted.",
           tell="The whistle and the hop are 0.5 s; once mounted he can run up walls, so look up, not just around.",
           vfx="Grey steed of mist and white-gold sparks, eight legs blurring.", sfx="Two-tone whistle, eight-beat gallop.")
    A.write()

    A = Anim(C + "_Ult_The_Missing_Eye", 1.4, "spear", group=G, kind="Ultimate", ability="The Missing Eye", const=C)
    coil = eye_cover(stand(depth=0.35, lean=8, width=0.2).torso(-16, 0, 0), bow=-20)
    coil.arm("R", S("R", u=-0.9, o=0.25, f=0.35), S("R", f=0.6, u=0.75, o=0.05), D(u=1), prop_world=True)
    coil2 = eye_cover(stand(depth=0.45, lean=11, width=0.2).torso(-20, 0, 0), bow=-26)
    coil2.arm("R", S("R", u=-0.9, o=0.25, f=0.38), S("R", f=0.6, u=0.7, o=0.05), D(u=1), prop_world=True)
    strike = stand(depth=0.3, lean=-6, width=0.35).torso(12, 0, 0).head(20, 0, -4)
    strike.arm("L", S("L", o=1, u=0.55, f=0.1), S("L", o=1, u=0.7, f=0.2))
    strike.arm("R", S("R", u=0.2, o=0.7, f=0.3), S("R", u=1, f=0.2, o=0.1), D(u=1), prop_world=True)
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.14, t_settle=1.15)
    A.mark(0.0, "VFX_EyeLeak").mark(T, "Release").mark(T, "VFX_EyeOpens").mark(T, "SFX_WorldTreeBoom")
    A.spec("Ultimate. Covers the empty eye and bows into it while light leaks through his fingers, holds, then "
           "rips the hand away and throws his head back: the missing eye opens.",
           tell="0.9 s windup: hand over the eye, light leaking, a deep creak. Once it opens (6 s) he sees through walls "
                "and your attacks 0.5 s early and his spear throws are instant: disengage and break line of sight "
                "for 6 s, or fight with feints only (his previews show real attacks, not feints).",
           vfx="White-gold eye-shaped flare and lens flare from the socket; a screen-edge vignette for him only.",
           sfx="Creaking wood through the hold; on release a deep boom and a whisper chorus.",
           cam="Caster: slow push-in on the face during the hold, flash + FOV kick on release.")
    A.write()
