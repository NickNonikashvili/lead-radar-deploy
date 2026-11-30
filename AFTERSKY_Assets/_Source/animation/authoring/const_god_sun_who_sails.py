"""The Sun Who Sails (God Tier) - sun and the hours. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Sun_Who_Sails"
G = "God_Tier/" + C


def radiate(p, lift=0.0):
    """Arms held in a low open arc, palms forward: radiating."""
    p.arm("R", S("R", u=-0.8 + lift, o=0.55, f=0.2), S("R", u=-0.4 + lift, o=0.6, f=0.7))
    p.arm("L", S("L", u=-0.8 + lift, o=0.55, f=0.2), S("L", u=-0.4 + lift, o=0.6, f=0.7))
    return p


def ready():
    return radiate(stand(depth=0.05, width=0.15).torso(4, 0, 0).head(6))


def build():
    constellation(C, "The Sun Who Sails", "God Tier", "The Boat of a Million Years",
                  "Radiant and serene. Open chest, chin high, arms carried in a low arc as if light pours off "
                  "them. She moves along big arcs (the sun's path, east to west) and rows the sky with long oar-like "
                  "strokes. Holds glow brighter and brighter; releases are flares. Pure white-gold light, lens "
                  "flares, heat shimmer.", G, "Bare hands (`none`): the disc, the boat and the lioness are conjured.")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.6, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = radiate(Pose().torso(4, 0, 0).head(6))
    b = radiate(Pose().torso(6, 0, 0).head(9), lift=0.15)
    stance_loop(A, [a, b])
    A.spec("Upper-body overlay: arms in an open arc that slowly swells with each breath; chin high.",
           vfx="Sun disc halo behind her head; light motes rising from the palms.",
           timing="3.6 s loop at Action2; fade out under Action-priority powers. Solar Barque (passive) has no "
                  "animation.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = Pose().root(y=0.1).legs(rlift=0.12, llift=0.12, rtoe=24, ltoe=24).torso(8, 0, 0).head(18)
    coil.reach("R", (0.25, 3.0, -0.6), pole=(1, 0.2, 0.3)).reach("L", (-0.25, 3.0, -0.6), pole=(-1, 0.2, 0.3))
    strike = stand(depth=0.3, width=0.3).torso(10, 0, 0).head(14)
    strike.arm("R", S("R", o=1, u=0.1, f=0.05), S("R", o=1, u=0.2, f=0.1))
    strike.arm("L", S("L", o=1, u=0.1, f=0.05), S("L", o=1, u=0.2, f=0.1))
    T = beat(A, 0.95, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(T, "VFX_SolarFlare").mark(T, "SFX_SunChord")
    A.spec("Flourish and Realign-in. Frames the sun disc overhead with both hands on tiptoe, holds as it brightens, "
           "then flares: arms flung out to the horizon.", vfx="Lens flare and a ring of light on the flare.",
           sfx="Warm swell into a bright chord.")
    A.write()

    A = Anim(C + "_Sun_Disc", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.35, width=0.25, turn=25).torso(-4, 32, 0).head(0, -45)
    coil.arm("R", S("R", f=0.5, u=-0.35, o=-0.8), S("R", f=0.25, u=0.05, o=-1))
    coil.arm("L", S("L", u=-0.7, o=0.5, f=-0.3), S("L", u=-0.4, o=0.5, f=0.4))
    strike = stand(depth=0.35, width=0.25, turn=-15).torso(-4, -28, 0).head(0, 30)
    strike.arm("R", S("R", o=1, f=0.55, u=0.05), S("R", o=1, f=0.5, u=0.1))
    strike.arm("L", S("L", u=-0.7, o=0.4, f=0.3), S("L", f=0.7, u=-0.1, o=-0.3))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_SunDisc").mark(T, "SFX_DiscWhirr")
    A.spec("Backhand throw: coils the disc at her left hip with the torso turned, then sweeps it out level to the "
           "right. The disc burns and comes back.",
           tell="0.42 s coil at the hip; the disc flies level along her sweep and returns along the same line, so "
                "don't stand on the line after it passes.",
           vfx="Blazing white-gold disc with heat shimmer trail and lens flare.", sfx="Rising whirr, doppler both ways.")
    A.write()

    A = Anim(C + "_Change_The_Hour", 1.2, "none", group=G, const=C)
    coil = Pose().root(y=0.06).legs(rlift=0.08, llift=0.08, rtoe=16, ltoe=16).torso(8, 0, 0).head(16)
    coil.arm("R", S("R", u=1, o=0.3, f=0.1), S("R", u=1, o=-0.1, f=0.1))
    coil.arm("L", S("L", u=1, o=0.3, f=0.1), S("L", u=1, o=-0.1, f=0.1))
    strike = stand(depth=0.5, width=0.3).torso(-8, 0, 0).head(-6)
    strike.arm("R", S("R", u=-0.55, o=0.8, f=0.2), S("R", u=-0.6, o=0.75, f=0.3))
    strike.arm("L", S("L", u=-0.55, o=0.8, f=0.2), S("L", u=-0.6, o=0.75, f=0.3))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(0.05, "VFX_HourDome").mark(T, "Release").mark(T, "SFX_TimeFlip")
    A.spec("Raises both arms to the zenith, holds, then sweeps them down in a great arc to the horizon: inside 40 "
           "studs day becomes night (or night day) for 10 s.",
           tell="0.5 s raise; a sky-dome forms over 40 studs. It flips every time-based power inside it, including "
                "enemies' night powers: if you have one, step in and use it.",
           vfx="Dome with the opposite sky inside; sun or moon crosses the dome in 0.5 s.", sfx="Deep whoomp, birdsong or crickets.")
    A.write()

    A = Anim(C + "_Eye_Of_The_Sun", 1.1, "none", group=G, const=C)
    coil = stand(depth=0.2, width=0.15).torso(-4, 6, 0).head(-4, -6)
    coil.reach("L", (0.3, 1.65, -1.1), pole=(-1, -0.6, 0.2))
    coil.arm("R", S("R", u=-0.8, o=0.5, f=-0.2), S("R", u=-0.5, o=0.5, f=0.3))
    strike = stand(depth=0.35, lean=10, width=0.2, stride=0.5, fwd_foot="L").torso(-10, -10, 0).head(2, 8)
    strike.arm("L", D(f=1, u=0.15, r=0.05), D(f=1, u=0.15), world=True)
    strike.arm("R", S("R", u=-0.7, o=0.4, f=-0.5), S("R", f=0.4, u=-0.4, o=0.3))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(0.1, "VFX_EyeKindles").mark(T, "Release").mark(T, "VFX_LionessLeaps").mark(T, "SFX_Roar")
    A.spec("Frames her right eye with her left hand, the eye kindling, then flings the hand forward: a lioness of "
           "fire leaps out of the eye and rampages.",
           tell="0.5 s: her eye visibly kindles inside the framing hand; the lioness launches along the flung arm.",
           vfx="Lioness of white-gold fire; burning paw-prints.", sfx="Building purr, roar on release.")
    A.write()

    A = Anim(C + "_Golden_Barque", 1.3, "none", group=G, const=C)
    coil = stand(depth=0.35, lean=16, width=0.25, turn=20).torso(-12, 28, 0).head(4, -26)
    coil.arm("R", S("R", f=1, u=-0.15, o=-0.55), S("R", f=1, u=-0.25, o=-0.5))
    coil.arm("L", S("L", f=1, u=-0.55, o=0.25), S("L", f=1, u=-0.6, o=0.2))
    strike = stand(depth=0.45, lean=-4, width=0.25, turn=-15).torso(6, -20, 0).head(4, 20)
    strike.arm("R", S("R", f=0.15, u=-0.55, o=-0.55), S("R", f=0.5, u=-0.3, o=-0.75))
    strike.arm("L", S("L", f=-0.5, u=-0.7, o=0.3), S("L", f=0.2, u=-0.6, o=-0.2))
    T = beat(A, 0.55, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_BarqueForms").mark(T, "SFX_OarStroke")
    A.spec("One long oar stroke on her left side: reach forward low, hold, then pull back through. The golden boat "
           "forms and sails along its path carrying her and her allies.",
           tell="The boat's path draws as a gold line in the air; it is a slow, visible target route. Intercept its "
                "landing end or shoot the passengers.",
           vfx="Golden barque of light with a sun-disc prow; path line.", sfx="Oar dip, creak of wood, wind in sail.")
    A.write()

    A = Anim(C + "_Ult_Night_Voyage", 1.4, "none", group=G, kind="Ultimate", ability="Night Voyage", const=C)
    coil = stand(depth=0.75, lean=18, width=0.15).torso(-22, 0, 0).head(-22)
    coil.reach("R", L_SHOULDER, pole=(1, -0.8, 0.3)).reach("L", R_SHOULDER, pole=(-1, -0.8, 0.3))
    coil2 = stand(depth=0.85, lean=22, width=0.15).torso(-26, 0, 0).head(-26)
    coil2.reach("R", (-1.0, 0.6, -0.6), pole=(1, -0.8, 0.3)).reach("L", (1.0, 0.6, -0.6), pole=(-1, -0.8, 0.3))
    strike = Pose().root(y=0.1).legs(rlift=0.12, llift=0.12, rtoe=26, ltoe=26).torso(12, 0, 0).head(24)
    strike.arm("R", S("R", u=1, o=0.7, f=0.05), S("R", u=1, o=0.75, f=0.1))
    strike.arm("L", S("L", u=1, o=0.7, f=0.05), S("L", u=1, o=0.75, f=0.1))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.15, t_settle=1.17)
    A.mark(0.0, "VFX_Dusk").mark(T, "Release").mark(T, "VFX_BecomeSun").mark(T, "SFX_Sunrise")
    A.spec("Ultimate. Curls small and dark, arms wrapped around herself (the sun in the underworld), holds, then "
           "bursts upright on her toes with arms flung up in a V: she becomes the sun for 8 s.",
           tell="0.9 s: the light around her drains to dusk first. Then for 8 s, enemies who FACE her burn: turn "
                "your camera/character away, fight her indoors, and don't bother blinding or slowing her.",
           vfx="Dusk drain, then a blinding white-gold sun corona around her, heavy lens flare and heat shimmer; "
               "facing enemies get a burn edge on screen.",
           sfx="Hush, then a vast rising chord.", cam="Everyone facing her: bloom/exposure spike for 0.3 s.")
    A.write()
