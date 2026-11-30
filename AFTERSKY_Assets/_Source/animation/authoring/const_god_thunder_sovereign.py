"""The Thunder Sovereign (God Tier) - storm caller, mobility. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Thunder_Sovereign"
G = "God_Tier/" + C


def ready(depth=0.1):
    """Regal ready: chest lifted, chin up, the bolt held upright at the right side, left palm open and low."""
    p = stand(depth=depth, width=0.15).torso(4, 0, 0).head(4, stab=0.5)
    p.arm("R", S("R", u=-1, o=0.25, f=0.1), S("R", f=1, u=0.35, o=0.1), D(u=1, f=0.15), prop_world=True)
    p.arm("L", S("L", u=-1, o=0.35), S("L", u=-1, o=0.3, f=0.45))
    return p


def build():
    constellation(C, "The Thunder Sovereign", "God Tier", "King of the High Mountain",
                  "Regal and vertical. Chest lifted, chin up, weight settled on the heels, the lightning javelin "
                  "carried upright like a sceptre. He barely moves, then moves faster than anyone: every power is a "
                  "long, still, crackling hold and a one-frame snap with a thunder-crack hit-stop. White-gold "
                  "lightning, lens flare on every release.", G,
                  "`spear` = the conjured lightning javelin (Bolt, Ultimate, stance). Bare hands elsewhere.")
    R = ready()

    # ---------------------------------------------------------------- stance (upper overlay, loop)
    A = Anim(C + "_Style_Stance", 3.2, "spear", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    a = Pose().torso(4, 0, 0).head(5)
    a.arm("R", S("R", u=-1, o=0.25, f=0.1), S("R", f=1, u=0.35, o=0.1), D(u=1, f=0.15))
    a.arm("L", S("L", u=-1, o=0.35), S("L", u=-1, o=0.3, f=0.45))
    b = Pose().torso(6, 3, 0).head(7, -4)
    b.arm("R", S("R", u=-1, o=0.28, f=0.12), S("R", f=1, u=0.45, o=0.1), D(u=1, f=0.1))
    b.arm("L", S("L", u=-1, o=0.42), S("L", u=-1, o=0.38, f=0.5))
    stance_loop(A, [a, b])
    A.spec("Upper-body idle overlay while the Sovereign is channeled. The bolt is carried upright like a sceptre; the "
           "free left palm hangs open with sparks jumping between the fingers. A slow regal breath, chin rising.",
           vfx="Faint white-gold arcs crawl along the javelin every ~1 s; static sparks between left fingertips.",
           sfx="Low distant thunder bed, very quiet.",
           timing="3.2 s loop. Plays at Action2 over locomotion; the controller fades it out (0.1 s) whenever an "
                  "Action-priority power or attack plays.")
    A.write()

    # ---------------------------------------------------------------- flourish
    A = Anim(C + "_Style_Flourish", 1.5, "spear", group=G, kind="Flourish", const=C)
    coil = stand(depth=0.0, lean=-6).torso(10, 10, 0).head(18)
    coil.legs(rtoe=12, ltoe=12, rlift=0.08, llift=0.08)
    coil.arm("R", S("R", u=1, o=0.15), S("R", u=1, o=0.05, f=0.1), D(u=1), prop_world=True)
    coil.arm("L", S("L", u=-0.2, o=1, f=0.3), S("L", u=0.2, o=1, f=0.4))
    strike = stand(depth=0.55, lean=14, width=0.3, stride=0.5).torso(-14, -10, 0).head(-6, stab=0.4)
    strike.arm("R", S("R", f=0.7, u=-0.7, o=0.15), S("R", f=0.5, u=-0.85), D(u=-1, f=0.3), prop_world=True)
    strike.arm("L", S("L", u=-0.4, o=1, f=-0.2), S("L", u=-0.2, o=1, f=0.2))
    T = beat(A, 0.85, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(0.0, "VFX_GatherBolt").mark(T, "VFX_GroundStrike").mark(T, "SFX_ThunderCrack")
    A.spec("Style flourish and Realign-in (fits the 1.5 s Realign channel). Raises the bolt straight up on tiptoe, "
           "holds while lightning gathers, then drives it point-down into the ground at his feet.",
           vfx="Bolt brightens to white-gold during the hold; on the strike a ground flash and a ring of sparks.",
           sfx="Rising static hum, then a dry thunder crack on the snap.", cam="Light 0.15 s shake on the strike.")
    A.write()

    # ---------------------------------------------------------------- passive: redirect a natural strike
    A = Anim(C + "_Passive_Sovereign", 1.0, "none", group=G, kind="Passive", ability="Sovereign", const=C)
    coil = stand(depth=0.15, lean=-4, turn=10).torso(8, 15, 0).head(20, 10)
    coil.arm("L", S("L", u=1, o=0.3, f=0.1), S("L", u=1, o=0.2))
    coil.arm("R", S("R", u=-0.8, o=0.5), S("R", u=-0.3, f=0.6, o=0.5))
    strike = stand(depth=0.35, lean=10, turn=-10, stride=0.5).torso(-8, -20, 0).head(-4, stab=0.6)
    strike.arm("R", D(f=1, u=0.05, r=0.05), D(f=1, u=0.05), world=True)
    strike.arm("L", S("L", u=-0.3, o=0.6, f=-0.5), S("L", f=0.4, u=-0.3, o=0.3))
    T = beat(A, 0.45, R, coil, strike, hitstop=0.1)
    A.mark(0.0, "VFX_CatchStrike").mark(T, "Release").mark(T, "SFX_Redirect")
    A.spec("Passive, during storms only. The natural bolt is caught in the raised left hand, held crackling, then "
           "flung down the pointing right arm at an enemy.",
           tell="The caught bolt sits in his raised hand for 0.45 s before it is redirected, and the right arm points "
                "straight at the victim at the moment of release. Natural lightning never strikes him, so a strike "
                "that lands on him is always a redirect coming.",
           vfx="Caught bolt as a white-gold ball in the left hand; release arc follows the right arm.",
           sfx="Thunder clap caught and 'held' (reverse swell), then crack.")
    A.write()

    # ---------------------------------------------------------------- Bolt
    A = Anim(C + "_Bolt", 1.0, "spear", group=G, const=C)
    coil = stand(depth=0.3, lean=-4, width=0.2, stride=0.75, fwd_foot="L", turn=-30).torso(8, -28, 0).head(0, 52)
    coil.arm("R", S("R", u=0.25, o=0.8, f=-0.45), S("R", u=1, f=0.15, o=0.1), D(f=1, u=0.12), prop_world=True)
    coil.arm("L", D(f=1, u=0.3, r=-0.15), D(f=1, u=0.25), world=True)
    strike = stand(depth=0.4, lean=12, width=0.2, stride=0.75, fwd_foot="L", turn=12).torso(-14, 30, 0).head(6, -38)
    strike.arm("R", D(f=1, u=0.0, r=-0.1), D(f=1, u=-0.15, r=-0.2), D(f=1, u=-0.1), world=True)
    strike.arm("L", S("L", u=-0.6, o=0.4, f=-0.6), S("L", f=0.5, u=-0.3, o=0.2))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(0.05, "VFX_BoltForms").mark(T, "Release").mark(T, "SFX_BoltThrow")
    A.spec("Lightning javelin throw. Turns side-on, cocks the bolt back over the shoulder and sights down the "
           "straight left arm, holds, then whips the whole body through.",
           tell="0.42 s telegraph: the javelin forms and crackles over his shoulder and the extended left hand points "
                "exactly along the throw line. The bolt is near-instant once thrown, so the tell is the windup: step "
                "off the line of the left arm during the hold. Chains through water: stay out of puddles.",
           vfx="White-gold javelin with a lens flare on release; a straight bolt line that forks along water.",
           sfx="Rising crackle through the hold; release = sharp thunder crack.",
           cam="Caster: small FOV punch on release.")
    A.write()

    # ---------------------------------------------------------------- Aegis
    A = Anim(C + "_Aegis", 1.1, "none", group=G, const=C)
    coil = stand(depth=0.25, width=0.25).torso(4, 20, 0).head(0, -10)
    coil.arm("L", S("L", u=-0.5, o=0.2, f=-0.3), S("L", f=0.6, u=0.2, o=-0.3))
    coil.arm("R", S("R", u=-0.5, o=0.5, f=-0.2), S("R", f=0.7, u=-0.1, o=0.2))
    strike = stand(depth=0.45, width=0.3, stride=0.4, fwd_foot="L").torso(-6, -12, 0).head(-2, 8)
    strike.arm("L", S("L", f=0.9, u=-0.1, o=0.35), S("L", u=1, f=0.2, o=-0.1))
    strike.arm("R", S("R", u=-0.7, o=0.4, f=-0.2), S("R", f=0.8, u=-0.2, o=0.1))
    settle = lerp_pose(strike, R, 0.25)
    T = beat(A, 0.3, R, coil, strike, settle=settle, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_CloudShield").mark(T, "SFX_StormRumble")
    A.spec("Storm-cloud shield. A quick wind of the torso, then the left forearm snaps up in front like a round "
           "shield; the cloud wheels around that arm.",
           tell="The cloud disc is on his raised left arm. It reflects projectiles only, so do not shoot into it: "
                "rush him with melee, which the shield does nothing against.",
           vfx="Swirling grey storm cloud disc with white-gold lightning veins; reflected shots flash gold.",
           sfx="Rolling thunder swell, metallic 'tang' when a projectile is reflected.")
    A.write()

    # ---------------------------------------------------------------- Ride the Storm (teleport)
    A = Anim(C + "_Ride_The_Storm", 0.8, "none", group=G, const=C)
    gather = stand(depth=0.6, lean=20, width=0.25).torso(-15, 0, 0).head(10)
    gather.arm("R", S("R", u=-0.6, o=0.4, f=-0.7), S("R", u=-0.6, o=0.3, f=-0.7))
    gather.arm("L", S("L", u=-0.6, o=0.4, f=-0.7), S("L", u=-0.6, o=0.3, f=-0.7))
    gone = stand(depth=-0.4, lean=-4).torso(6, 0, 0).head(12)
    gone.legs(rtoe=50, ltoe=50, rlift=0.35, llift=0.35)
    gone.arm("R", S("R", u=1, o=0.1), S("R", u=1)).arm("L", S("L", u=1, o=0.1), S("L", u=1))
    land = stand(depth=1.0, lean=25, width=0.45, stride=0.4).torso(-18, 0, 0).head(14)
    land.arm("R", S("R", f=0.5, u=-0.8, o=0.35), S("R", f=0.2, u=-1, o=0.1))
    land.arm("L", S("L", u=-0.3, o=1, f=-0.3), S("L", u=-0.2, o=1, f=0.1))
    A.key(0.0, R, "Cubic", "Out").key(0.14, gather, "Linear", "In").key(0.2, gone, "Constant", "In")
    A.key(0.3, land, "Linear", "In").key(0.42, land, "Cubic", "Out")
    A.key(0.62, lerp_pose(land, R, 0.6), "Cubic", "InOut").key(0.8, R, "Cubic", "InOut")
    A.mark(0.0, "VFX_LandingCrackle").mark(0.18, "IFrameStart").mark(0.2, "VFX_BecomeLightning")
    A.mark(0.3, "Release").mark(0.3, "IFrameEnd").mark(0.3, "SFX_ThunderArrive")
    A.spec("Teleport up to 60 studs in sight. A sharp crouch, he stretches up into a bolt and is gone; one anim "
           "covers both ends: from 0.30 s he is already at the destination in a three-point landing.",
           timing="0.8 s. Crouch 0-0.14 s, body becomes lightning 0.2 s (hide character 0.2-0.3 s), arrival at 0.30 s, "
                  "hit-stop to 0.42 s, stand by 0.8 s. Untargetable 0.18-0.30 s while he is lightning.",
           tell="Honest 0.3 s: a crackle appears at the landing point at 0.00 s, exactly 0.30 s before he arrives. "
                "Stand on the crackle with a heavy ready, or swing at it as it peaks.",
           vfx="Landing crackle (ground sparks, white-gold) from 0.00 s; vertical bolt from the origin at 0.2 s and "
               "into the destination at 0.3 s; heat-shimmer ring on landing.",
           sfx="Crackle builds at the destination (3D, audible to enemies), thunder on arrival.")
    A.write()

    # ---------------------------------------------------------------- Storm Eagle
    A = Anim(C + "_Storm_Eagle", 1.2, "none", group=G, const=C)
    coil = stand(depth=0.1, lean=-6, turn=10).torso(10, 18, 0).head(24, 6)
    coil.legs(rtoe=10, ltoe=10, rlift=0.06, llift=0.06)
    coil.arm("R", S("R", u=1, o=0.35, f=0.1), S("R", u=1, o=0.2, f=0.3))
    coil.arm("L", S("L", u=-0.6, o=0.6, f=0.2), S("L", u=-0.2, o=0.5, f=0.6))
    strike = stand(depth=0.4, lean=14, stride=0.6, turn=-8).torso(-12, -10, 0).head(-6, stab=0.6)
    strike.arm("R", D(f=1, u=-0.3, r=0.05), D(f=1, u=-0.35), world=True)
    strike.arm("L", S("L", u=-0.5, o=0.5, f=-0.5), S("L", f=0.4, u=-0.4, o=0.3))
    T = beat(A, 0.55, R, coil, strike, build=0.55, hitstop=0.1)
    A.mark(0.05, "SFX_EagleCry").mark(T, "Release").mark(T, "VFX_MarkTarget")
    A.spec("Calls the storm eagle with a raised arm, holds as it circles, then stabs the arm down at the target: the "
           "eagle dives onto the marked player.",
           tell="Raised arm + eagle cry for 0.55 s, then the arm points straight at the marked target. The marked "
                "player gets a white-gold ring under their feet; the eagle's dive shadow grows on them before impact. "
                "Break line of sight or dodge as the shadow closes.",
           vfx="Storm eagle of cloud and lightning circling overhead; target ring on the marked player.",
           sfx="Distant eagle cry (3D) at cast, screech on dive.")
    A.write()

    # ---------------------------------------------------------------- Ultimate: Fall of the Titans
    A = Anim(C + "_Ult_Fall_Of_The_Titans", 1.4, "spear", group=G, kind="Ultimate",
             ability="Fall of the Titans", const=C)
    coil = stand(depth=-0.2, lean=-10).torso(14, 0, 0).head(30)
    coil.legs(rtoe=30, ltoe=30, rlift=0.2, llift=0.2)
    coil.arm("R", S("R", u=1, o=0.05, f=-0.05), S("R", u=1, f=0.05), D(u=1), prop_world=True)
    coil.arm("L", S("L", u=1, o=0.05, f=-0.05), S("L", u=1, o=-0.25, f=0.05))
    coil2 = stand(depth=-0.28, lean=-13).torso(17, 0, 0).head(34)
    coil2.legs(rtoe=36, ltoe=36, rlift=0.26, llift=0.26)
    coil2.arm("R", S("R", u=1, o=0.02, f=-0.1), S("R", u=1, f=0.0), D(u=1), prop_world=True)
    coil2.arm("L", S("L", u=1, o=0.02, f=-0.1), S("L", u=1, o=-0.25))
    strike = stand(depth=0.85, lean=14, width=0.45, stride=0.5).torso(-16, 0, 0).head(8)
    strike.arm("R", S("R", f=0.75, u=-0.65, o=0.0), S("R", f=0.25, u=-1), D(u=-1, f=0.25), prop_world=True)
    strike.arm("L", S("L", f=0.75, u=-0.65, o=-0.05), S("L", f=0.25, u=-1, o=-0.3))
    settle = stand(depth=0.45, lean=6, width=0.3, stride=0.3).torso(-4, 0, 0).head(4)
    settle.arm("R", S("R", f=0.3, u=-0.9, o=0.2), S("R", f=1, u=0.2, o=0.1), D(u=1, f=0.3), prop_world=True)
    settle.arm("L", S("L", u=-1, o=0.4), S("L", u=-0.8, o=0.35, f=0.4))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, settle=settle, build=0.55, hitstop=0.14, t_settle=1.2)
    A.mark(0.0, "VFX_StormGathers").mark(0.0, "SFX_SkyDarkens").mark(T, "Release")
    A.mark(T, "VFX_FirstStrike").mark(T, "SFX_TitanThunder")
    A.spec("Ultimate set piece. He rises on his toes and lifts the bolt over his head in both hands while the "
           "storm forms over the 40-stud area, holds it there straining, then drives it down into the ground and "
           "the storm breaks.",
           tell="0.9 s windup: the sky over the area darkens and the 40-stud storm edge draws on the ground from "
                "0.0 s; the raised bolt is unmistakable. After release, every random strike shows a 0.5 s ground glow "
                "before it hits: keep moving and read the glows; leave the electrified ground if you can.",
           vfx="Thunderhead disc over the area, white-gold lens flare from the raised bolt; on release a column of "
               "light, then strikes with 0.5 s ground glows for 8 s; heat shimmer over the electrified ground.",
           sfx="Pressure drop and rising wind through the hold; on release a deep rolling titan-thunder.",
           cam="Caster: slow push-out during the hold, hard shake + 2-frame white flash on release. Players in the "
               "area: light shake on each strike.")
    A.write()
