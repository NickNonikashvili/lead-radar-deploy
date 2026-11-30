"""The Shapeshifting Trickster (God Tier) - shapeshifter and liar. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Shapeshifting_Trickster"
G = "God_Tier/" + C


def hip_hand(p):
    p.reach("L", (-1.1, -0.6, -0.15), pole=(-1, 0.1, 0.6))
    return p


def ready():
    p = Pose().root(y=-0.1, ry=8, rz=5).legs(r=(0.6, 0.05), l=(-0.45, -0.1), ryaw=-10, lyaw=4)
    p.torso(0, -10, -9).head(0, 10, 12)
    hip_hand(p)
    p.arm("R", S("R", u=-1, o=0.2, f=0.3), S("R", f=1, u=0.3))
    return p


def build():
    constellation(C, "The Shapeshifting Trickster", "God Tier", "Father of Lies",
                  "Loose, cocky, off-beat. Hip cocked, one hand on it, head tilted with a grin, the free hand "
                  "always fidgeting. His body lies (fake holds, misdirected looks) but his HANDS never do: every "
                  "real cast has a distinct right-hand snap or flick, which is the counterplay the GDD asks for. "
                  "God Tier holds are played as smug pauses; releases are quick and cheeky. White-gold light with "
                  "a green-gold flicker.", G, "Bare hands (`none`).")
    R = ready()

    A = Anim(C + "_Style_Stance", 2.8, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = hip_hand(Pose().torso(0, -10, -9).head(0, 10, 12))
    a.arm("R", S("R", u=-1, o=0.2, f=0.3), S("R", f=1, u=0.3))
    b = hip_hand(Pose().torso(2, -6, -6).head(4, 16, -6))
    b.arm("R", S("R", u=-0.95, o=0.3, f=0.25), S("R", f=0.6, u=0.4, o=0.65))
    c = hip_hand(Pose().torso(-1, -12, -10).head(-2, 6, 14))
    c.arm("R", S("R", u=-0.9, o=0.15, f=0.4), S("R", f=0.7, u=0.7, o=-0.2))
    stance_loop(A, [a, b, c])
    A.spec("Upper-body overlay: hand on hip, head tilt flipping side to side, the free hand twirling an invisible "
           "coin.", vfx="Occasional green-gold spark rolling across the knuckles.",
           timing="2.8 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = stand(depth=0.25, lean=10, stride=0.4).torso(-30, 0, 0).head(-10)
    coil.arm("R", S("R", f=0.6, u=-0.6, o=-0.5), S("R", f=0.4, u=-0.3, o=-0.8))
    coil.arm("L", S("L", o=0.8, u=0.15, f=-0.5), S("L", o=0.8, u=0.3, f=-0.3))
    strike = stand(depth=0.1, width=0.2).torso(6, 8, 6).head(6, -10, -14)
    strike.arm("R", S("R", o=1, u=0.4, f=0.3), S("R", o=0.9, u=0.65, f=0.3))
    strike.arm("L", S("L", o=1, u=0.4, f=0.3), S("L", o=0.9, u=0.65, f=0.3))
    T = beat(A, 0.95, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "VFX_Sparkle").mark(T, "SFX_Laugh")
    A.spec("Flourish and Realign-in: a deep, mocking courtly bow, a smug hold, then he pops up with arms spread "
           "('ta-da').", vfx="Green-gold sparkle burst.", sfx="Short laugh.")
    A.write()

    A = Anim(C + "_Passive_Shapeshifter", 0.45, "none", group=G, kind="Passive", ability="Shapeshifter", const=C)
    curl = stand(depth=0.55, lean=16, width=0.1).torso(-24, 0, 0).head(-18)
    curl.reach("R", (0.3, 0.2, -0.75), pole=(1, -0.7, 0.3)).reach("L", (-0.3, 0.2, -0.75), pole=(-1, -0.7, 0.3))
    A.key(0, R, "Linear", "In").key(0.08, curl, "Linear", "In").key(0.12, curl, "Linear", "In")
    A.key(0.2, curl, "Cubic", "Out").key(0.45, R)
    A.mark(0.12, "Release").mark(0.12, "VFX_FlyPuff").mark(0.12, "SFX_Pop")
    A.timing = ("0.45 s. Only after a sidestep: curls up in 0.08 s and becomes a fly at 0.12 s (model swap, 1.5 s). "
                "When the fly ends, play this track from 0.12 s so he uncurls back to idle.")
    A.spec("Passive: after any sidestep he curls in on himself and pops into a fly for 1.5 s.",
           tell="A green-gold puff where he was; the fly is real and can be swatted (it is him).",
           vfx="Puff of green-gold smoke; buzzing fly with a tiny gold glint.", sfx="Comic pop, buzz.")
    A.write()

    A = Anim(C + "_Salmon_Leap", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.6, lean=18, width=0.15).torso(-16, 0, 0).head(14)
    coil.arm("R", S("R", u=-1, o=0.12, f=-0.35), S("R", u=-0.9, o=0.3, f=-0.3))
    coil.arm("L", S("L", u=-1, o=0.12, f=-0.35), S("L", u=-0.9, o=0.3, f=-0.3))
    leap = Pose().root(y=0.8, rx=-24).legs(rlift=0.85, llift=0.85, rtoe=60, ltoe=60, r=(0.4, 0.6), l=(-0.4, 0.6))
    leap.torso(-8, 0, 0).head(10)
    leap.arm("R", S("R", f=0.55, u=0.85, o=-0.12), S("R", f=0.6, u=0.8, o=-0.15))
    leap.arm("L", S("L", f=0.55, u=0.85, o=-0.12), S("L", f=0.6, u=0.8, o=-0.15))
    flop = stand(depth=1.0, lean=30, width=0.4, stride=0.3).torso(-24, 0, 0).head(26)
    flop.arm("R", S("R", f=0.8, u=-0.55, o=0.3), S("R", f=0.5, u=-0.85, o=0.2))
    flop.arm("L", S("L", f=0.8, u=-0.55, o=0.3), S("L", f=0.5, u=-0.85, o=0.2))
    A.key(0, R).key(0.2, coil).key(0.26, lerp_pose(R, coil, 1.08), "Linear", "In").key(0.32, leap, "Cubic", "Out")
    A.key(0.5, leap, "Cubic", "In").key(0.62, flop, "Linear", "In").key(0.74, flop, "Cubic", "Out").key(1.0, R)
    A.mark(0.32, "Release").mark(0.32, "VFX_SalmonForm").mark(0.62, "HitStart").mark(0.74, "HitEnd")
    A.mark(0.62, "SFX_Flop")
    A.timing = "1.0 s. Crouch 0-0.26 s, leap at 0.32 s, belly-flop impact (knockback) 0.62-0.74 s, recover."
    A.spec("Crouches with arms tucked like fins and dives into a salmon leap; on land it ends in a huge flopping "
           "slam that knocks enemies back.",
           tell="0.3 s crouch with the arms pinned like fins; the flop lands where the arc ends, about 0.3 s after "
                "takeoff. Stay off the landing spot.",
           vfx="Silver-scaled salmon silhouette over his body during the leap; water splash ring on the flop.",
           sfx="Wet slap and a cartoon boing.")
    A.write()

    A = Anim(C + "_Mistletoe_Dart", 0.8, "none", group=G, const=C)
    coil = stand(depth=0.15, width=0.15, stride=0.4, fwd_foot="L", turn=-20).torso(2, -20, 0).head(0, 36)
    coil.reach("R", (1.05, 1.55, 0.05), pole=(1, -0.6, 0.6))
    coil.arm("L", D(f=1, u=0.1, r=-0.1), D(f=1, u=0.15), world=True)
    strike = stand(depth=0.25, width=0.15, stride=0.4, fwd_foot="L", turn=8).torso(-6, 18, 0).head(2, -22)
    strike.arm("R", D(f=1, u=0.1, r=-0.05), D(f=1, u=0.05), world=True)
    strike.arm("L", S("L", u=-0.7, o=0.4, f=-0.4), S("L", f=0.4, u=-0.4))
    T = beat(A, 0.3, R, coil, strike, build=0.55, hitstop=0.08, snap=0.05)
    A.mark(0.12, "VFX_PinchGlint").mark(T, "Release").mark(T, "VFX_DartGlint").mark(T, "SFX_DartTing")
    A.spec("Pinches the tiny dart up by his ear, sights for a breath, then flicks it. It ignores every 'can't be "
           "hurt' effect: shields, invulnerability, rebirth.",
           tell="Honest glint: a white-gold glint at his raised pinched fingers from 0.12 s, and the dart glints when "
                "it is thrown at 0.30 s. If you are relying on a shield or invulnerability, the glint is your cue "
                "to dodge it physically.",
           vfx="Pin-point glint at the fingers; the dart is a tiny green sprig with a bright star-glint trail.",
           sfx="Bright 'ting' on the throw (audible to the target).")
    A.write()

    A = Anim(C + "_The_Mare", 1.1, "none", group=G, const=C)
    coil = stand(depth=0.15, width=0.15).torso(4, 10, 0).head(8, -6)
    coil.reach("L", (-0.05, 1.3, -0.95), pole=(-1, -0.6, 0.2))
    coil.arm("R", S("R", u=-0.5, o=0.6, f=-0.5), S("R", u=-0.3, o=0.6, f=-0.2))
    strike = stand(depth=0.3, lean=8, width=0.2).torso(-14, -14, 0).head(0, 18)
    strike.arm("R", S("R", o=1, f=0.5, u=0.1), S("R", o=0.9, f=0.6, u=0.35))
    strike.arm("L", S("L", u=-0.6, o=0.5, f=-0.4), S("L", f=0.4, u=-0.3, o=0.2))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(0.08, "SFX_Whistle").mark(T, "Release").mark(T, "VFX_MareAppears")
    A.spec("Two-finger whistle, then a showman's sweep of the right arm presenting the beautiful mare. It lures "
           "monsters away and drags players' cameras toward it.",
           tell="The whistle is the tell; when your camera starts drifting, the mare is the cause: look away from it "
                "and keep your eyes on his hands.",
           vfx="Shimmering silver mare with a gold mane, a faint lure-swirl around it.", sfx="Whistle, gentle neigh.")
    A.write()

    A = Anim(C + "_Liars_Tongue", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.1, width=0.15).torso(0, 8, 0).head(4, 28, 8)
    coil.reach("R", (1.0, 1.45, -0.55), pole=(1, -0.6, 0.4))
    coil.arm("L", D(f=1, u=-0.45, r=-0.45), D(f=1, u=-0.5, r=-0.4), world=True)
    strike = stand(depth=0.2, width=0.15).torso(-2, 4, 0).head(0, 24, -6)
    strike.arm("R", S("R", f=0.55, u=-0.05, o=0.6), S("R", f=0.6, u=0.6, o=0.5))
    strike.arm("L", D(f=1, u=-0.5, r=-0.5), D(f=1, u=-0.55, r=-0.45), world=True)
    T = beat(A, 0.4, R, coil, strike, build=0.6, hitstop=0.1, snap=0.04)
    A.mark(T, "Release").mark(T, "VFX_FakeWarning").mark(T, "SFX_FingerSnap")
    A.spec("Looks away and gestures at a spot with his left hand while his right hand snaps its fingers beside his "
           "face: a fake ability warning (even a fake ultimate) appears where he pointed.",
           tell="THE RIGHT-HAND SNAP beside his face is the honest tell for every fake warning. Real ultimates use the "
                "Unbound chain-break pose; real abilities use their own hand motions. Watch his hands, not the ground.",
           vfx="A perfect copy of the chosen warning; on close inspection it has a faint green flicker at its edge.",
           sfx="Crisp finger snap (always audible within 30 studs).")
    A.write()

    A = Anim(C + "_Ult_Unbound", 1.4, "none", group=G, kind="Ultimate", ability="Unbound", const=C)
    coil = stand(depth=0.35, lean=12, width=0.2).torso(-14, 0, 0).head(-16)
    coil.arm("R", S("R", u=-0.7, f=-0.65, o=-0.05), S("R", u=-0.6, f=-0.5, o=-0.6))
    coil.arm("L", S("L", u=-0.7, f=-0.65, o=-0.05), S("L", u=-0.6, f=-0.5, o=-0.6))
    coil2 = stand(depth=0.45, lean=15, width=0.2).torso(-18, 0, 0).head(-22)
    coil2.arm("R", S("R", u=-0.6, f=-0.75, o=-0.02), S("R", u=-0.5, f=-0.6, o=-0.62))
    coil2.arm("L", S("L", u=-0.6, f=-0.75, o=-0.02), S("L", u=-0.5, f=-0.6, o=-0.62))
    strike = stand(depth=0.3, lean=-6, width=0.35).torso(14, 0, 0).head(24, 0, 8)
    strike.arm("R", S("R", o=1, u=0.45, f=0.1), S("R", o=0.85, u=0.7, f=0.2))
    strike.arm("L", S("L", o=1, u=0.45, f=0.1), S("L", o=0.85, u=0.7, f=0.2))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.14, t_settle=1.17)
    A.mark(0.0, "VFX_ChainsAppear").mark(T, "Release").mark(T, "VFX_ChainsShatter").mark(T, "SFX_LaughCrack")
    A.spec("Ultimate. Ghost chains bind his wrists behind his back; he strains against them, holds, then bursts "
           "them apart and throws his head back laughing. For 10 s damage he takes is also dealt to the attacker "
           "and he cycles freely through fly, salmon, mare and wolf.",
           tell="0.9 s, and this chain-break is the ONLY way his real ultimate starts (Liar's Tongue can fake the "
                "warning, not this pose). For 10 s every hit you land also hurts you: stop attacking, kite, and "
                "watch for the form changes.",
           vfx="Black-iron chains with green-gold cracks shatter; a flickering animal silhouette overlays him.",
           sfx="Chain strain, crack, big echoing laugh.", cam="Caster: push-in during the strain.")
    A.write()
