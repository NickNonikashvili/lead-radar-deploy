"""AFTERSKY core combat: melee-triangle actions, posture, hit reactions, knockdown -> Animations/Data/Combat"""
from core_lib import *

G = "Combat"
REST_R, REST_L = (0, 0, 5, 10), (0, 0, -5, 10)
ST = {"R": (0.62, -0.35), "L": (-0.58, 0.4)}          # neutral fighting stance (right foot slightly forward)


def guard(**kw):
    """Generic one-handed mid guard used by the weapon-agnostic combat anims (prop: sword)."""
    base = dict(lt=(-4, 12, 0), lt_p=(0, -0.3, 0), ut=(-4, -8, 0), feet=ST,
                R=dict(grip=V(0.85, -0.45, -1.15), aim=V(-0.15, 0.75, -1), seed=(40, 0, 10, 50, (0, 0, 0))),
                la=(35, 0, -18, 70))
    base.update(kw)
    return pose(**base)


def lie_back(arms=((-10, 0, 35, 15), (-10, 0, -35, 15)), legs=((6, 0, 4), (-12, 0, 0), (-50, 0, 0),
                                                                   (2, 0, -4), (-6, 0, 0), (-55, 0, 0)),
             twist=0, ut=(0, 0, 0), head=(12, 0, 0)):
    P = pose(lt=(88, twist, 0), ut=ut, head=head, ra=arms[0], la=arms[1],
             legs={"RightUpperLeg": legs[0], "RightLowerLeg": legs[1], "RightFoot": legs[2],
                   "LeftUpperLeg": legs[3], "LeftLowerLeg": legs[4], "LeftFoot": legs[5]})
    return ground_pose(P, 0.0, centre_z=True)


def build():
    # ------------------------------------------------------------------ block
    blk = guard(ut=(-6, -14, 0), lt_p=(0, -0.38, 0),
                R=dict(grip=V(0.65, 0.05, -1.25), aim=V(-1, 0.45, -0.2), seed=(80, 0, 20, 80, (0, 0, 0))),
                la=(70, 0, -10, 110), lh=(0, 0, 0))
    blk_u = only(blk, UPPER_JOINTS)
    a = Anim(G, "Block_Idle", 1.6, loop=True, priority="Action", mask="upper", weapon="sword", notes="Hold block "
             "(one-handed weapons; shields use SwordShield_Block). Blade across the face, off-hand braced. Covers the "
             "front 120 degrees. Upper mask so the player can shuffle while blocking (walk speed x0.5).")
    a.k(0, blk_u)
    a.k(0.8, add(add(blk_u, "UpperTorso", r=(1.5, 0, 0)), "RightUpperArm", r=(2, 0, 0)))
    a.close_loop().save()

    a = Anim(G, "Block_Impact", 0.35, priority="Action2", mask="upper", weapon="sword", notes="A hit lands on the "
             "block: the guard is driven back toward the face, shoulders absorb, then re-set. Fills posture. Plays "
             "over Block_Idle.")
    a.k(0, blk_u, "Cubic", "Out")
    a.k(0.06, only(guard(ut=(8, -20, 0), lt_p=(0, -0.38, 0), head=(-12, 10, 0),
                         R=dict(grip=V(0.75, 0.2, -0.85), aim=V(-1, 0.6, 0.1), seed=(80, 0, 20, 100, (0, 0, 0))),
                         la=(70, 0, -10, 125)), UPPER_JOINTS), "Cubic", "InOut")
    a.k(0.35, blk_u)
    a.m(0, "Impact").m(0, "SFX_BlockClang").m(0, "VFX_BlockSparks")
    a.save()

    blk2 = pose(lt=(-4, -20, 0), lt_p=(0, -0.42, 0), ut=(-6, -15, 0), feet={"R": (0.6, 0.35), "L": (-0.55, -0.45)},
                R=dict(grip=V(0.55, -0.05, -1.05), aim=V(-1, 0.75, -0.15), seed=(80, 0, 10, 80, (0, 0, 0))),
                weapon="greatsword", two_hand=0.45)
    blk2_u = only(blk2, UPPER_JOINTS)
    a = Anim(G, "Block_Idle_TwoHand", 1.6, loop=True, priority="Action", mask="upper", weapon="greatsword",
             notes="Two-handed block (greatsword, greataxe, hammer, spear, staff, scythe): weapon held flat "
             "and high across the body like a bar, both hands on the haft.")
    a.k(0, blk2_u)
    a.k(0.8, add(blk2_u, "UpperTorso", r=(1.5, 0, 0)))
    a.close_loop().save()

    a = Anim(G, "Block_Impact_TwoHand", 0.4, priority="Action2", mask="upper", weapon="greatsword",
             notes="Two-handed block takes a hit: the bar is pushed back toward the chest.")
    a.k(0, blk2_u, "Cubic", "Out")
    a.k(0.07, only(pose(lt=(-4, -20, 0), lt_p=(0, -0.42, 0), ut=(8, -20, 0), head=(-10, 15, 0),
                        R=dict(grip=V(0.6, 0.1, -0.75), aim=V(-1, 0.8, 0.1), seed=(80, 0, 10, 100, (0, 0, 0))),
                        weapon="greatsword", two_hand=0.45), UPPER_JOINTS), "Cubic", "InOut")
    a.k(0.4, blk2_u)
    a.m(0, "Impact").m(0, "SFX_BlockClang").m(0, "VFX_BlockSparks")
    a.save()

    # ------------------------------------------------------------------ parry
    g0 = guard()
    beat = guard(lt=(-4, 22, 0), ut=(-8, 10, 0), lt_p=(0, -0.42, 0),
                 R=dict(grip=V(0.3, 0.1, -1.5), aim=V(-0.85, 0.9, -0.5), seed=(90, 0, 0, 60, (0, 0, 0))),
                 la=(25, 0, -35, 40))
    a = Anim(G, "Parry", 0.3, priority="Action", weapon="sword", notes="Parry attempt. The 0.18 s window opens at "
             "ParryStart (0.03) and closes at ParryEnd (0.21). Swordmaster Perfect Form (+0.04 s) and Sword Saint "
             "(+0.06 s) extend the window in code from ParryStart; the animation does not change. If struck inside "
             "the window -> Parry_Success, otherwise chain into Parry_Whiff at 0.21.")
    a.k(0, g0, "Cubic", "Out")
    a.k(0.07, beat, "Linear")
    a.k(0.21, add(beat, "RightUpperArm", r=(4, 0, -4)), "Cubic", "InOut")
    a.k(0.3, add(beat, "UpperTorso", r=(2, 4, 0)))
    a.m(0.03, "ParryStart").m(0.21, "ParryEnd").m(0.03, "SFX_ParryWhoosh")
    a.save()

    a = Anim(G, "Parry_Success", 0.45, priority="Action", weapon="sword", notes="Played the instant a parry "
             "lands: the attacker's weapon is knocked aside, the defender snaps into a riposte-ready line. The "
             "attacker takes posture damage and plays Clash_Bounce. Riposte allowed from CancelWindow (0.12).")
    a.k(0, beat, "Cubic", "Out")
    a.k(0.08, guard(lt=(-6, 30, 0), ut=(-10, 18, 0), lt_p=(0, -0.45, 0),
                    R=dict(grip=V(-0.1, 0.35, -1.4), aim=V(-1, 0.7, 0.3), seed=(110, 0, -20, 50, (0, 0, 0))),
                    la=(15, 0, -45, 30)), "Cubic", "InOut")
    a.k(0.45, g0)
    a.m(0, "VFX_ParryFlash").m(0, "SFX_ParryRing").m(0.12, "CancelWindow")
    a.save()

    a = Anim(G, "Parry_Whiff", 0.55, priority="Action", weapon="sword", notes="Missed parry: the beat swings "
             "through empty air, the body over-rotates and the guard is open until CancelWindow (0.45). This is the "
             "punish window that makes parry lose to feints and grabs.")
    a.k(0, beat, "Cubic", "Out")
    a.k(0.12, guard(lt=(-10, 35, 0), ut=(-14, 25, 0), lt_p=(0, -0.5, 0), head=(-5, -40, 0),
                    R=dict(grip=V(-0.5, -0.1, -1.2), aim=V(-1, 0.2, 0.5), seed=(100, 0, -40, 40, (0, 0, 0))),
                    la=(-10, 0, -50, 20), feet={"R": (0.62, -0.35), "L": (-0.58, 0.4, 0.1, -20)}), "Cubic", "InOut")
    a.k(0.32, guard(lt=(-8, 25, 0), ut=(-10, 15, 0), lt_p=(0, -0.45, 0),
                    R=dict(grip=V(-0.2, -0.3, -1.2), aim=V(-1, 0.4, 0.2), seed=(90, 0, -20, 40, (0, 0, 0))),
                    la=(0, 0, -40, 25)), "Cubic", "InOut")
    a.k(0.55, g0)
    a.m(0.45, "CancelWindow")
    a.save()

    # ------------------------------------------------------------------ grab / throw / grabbed
    a = Anim(G, "Grab", 0.65, priority="Action", notes="Grab attempt (beats block, loses to attacks). Short "
             "lunge with both hands. Grab box active GrabStart-GrabEnd (0.18-0.30). On whiff, long recovery.")
    a.k(0, pose(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ra=(35, 0, 18, 70), la=(35, 0, -18, 70), feet=ST), "Cubic", "In")
    a.k(0.12, pose(lt=(-6, -6, 0), lt_p=(0, -0.42, 0), ut=(2, -8, 0), ra=(20, 0, 35, 90), la=(20, 0, -35, 90),
                   feet={"R": (0.62, -0.4), "L": (-0.58, 0.45, 0, -10)}), "Cubic", "Out")
    a.k(0.24, pose(lt=(-18, 4, 0), lt_p=(0, -0.55, 0), ut=(-14, 4, 0), ra=(92, 0, -8, 12), la=(92, 0, 8, 12),
                   rh=(0, 0, -20), lh=(0, 0, 20), feet={"R": (0.62, -0.85), "L": (-0.58, 0.65, 0, -30)}),
        "Cubic", "InOut")
    a.k(0.42, pose(lt=(-16, 2, 0), lt_p=(0, -0.52, 0), ut=(-10, 2, 0), ra=(70, 0, 4, 40), la=(70, 0, -4, 40),
                   feet={"R": (0.62, -0.85), "L": (-0.58, 0.65, 0, -30)}), "Cubic", "InOut")
    a.k(0.65, pose(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ra=(35, 0, 18, 70), la=(35, 0, -18, 70), feet=ST))
    a.m(0.18, "GrabStart").m(0.3, "GrabEnd").m(0.18, "SFX_GrabWhoosh")
    a.save()

    a = Anim(G, "Throw", 1.0, priority="Action", damaging=True, notes="Successful grab: hoist the victim (weld "
             "their root to the right hand until Release), pivot 70 degrees and hurl them to the right. Throw "
             "damage + knockback (mass-scaled) applied at Release; the victim plays Grabbed in sync, then "
             "Knockdown.")
    hold = pose(lt=(-10, 0, 0), lt_p=(0, -0.45, 0), ut=(-6, 0, 0), ra=(80, 0, -12, 60), la=(80, 0, 12, 60),
                feet={"R": (0.62, -0.6), "L": (-0.58, 0.55, 0, -20)})
    a.k(0, hold, "Cubic", "InOut")
    a.k(0.3, pose(lt=(-4, 25, 0), lt_p=(0, -0.65, 0), ut=(4, 30, 0), ra=(130, 0, -20, 50), la=(120, 0, 30, 60),
                  feet={"R": (0.7, -0.4), "L": (-0.7, 0.5, 0, -10)}), "Cubic", "In")
    a.k(0.52, pose(lt=(-14, -45, 0), lt_p=(0, -0.55, 0), ut=(-16, -35, 0), ra=(85, 0, 70, 20), la=(95, 0, 20, 40),
                   feet={"R": (0.7, -0.4, 0, 0, -20), "L": (-0.7, 0.5, 0, -30, -10)}), "Cubic", "Out")
    a.k(0.72, pose(lt=(-10, -50, 0), lt_p=(0, -0.5, 0), ut=(-10, -40, 0), ra=(40, 0, 60, 20), la=(60, 0, 0, 40),
                   feet={"R": (0.7, -0.4, 0, 0, -20), "L": (-0.7, 0.5, 0, -30, -10)}), "Cubic", "InOut")
    a.k(1.0, pose(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ra=(35, 0, 18, 70), la=(35, 0, -18, 70), feet=ST))
    a.m(0.3, "SFX_Heave").m(0.5, "HitStart").m(0.55, "Release").m(0.6, "HitEnd")
    a.save()

    a = Anim(G, "Grabbed", 1.0, priority="Action3", airborne=True, notes="Victim of a grab (sync with Throw). "
             "Yanked off balance, struggles, then hurled sideways at Release (0.55); hand off to Knockdown/ragdoll "
             "at the end. Break Free is not allowed while grabbed.")
    a.k(0, pose(lt=(-15, 0, 0), lt_p=(0, -0.1, 0), ut=(-10, 0, 0), head=(10, 0, 0), ra=(60, 0, 30, 70),
                la=(60, 0, -30, 70), feet={"R": (0.5, 0.2, 0, -20), "L": (-0.5, 0.4, 0.15, -30)}), "Cubic", "Out")
    a.k(0.3, pose(lt=(-5, 10, 0), lt_p=(0, 0.4, 0), ut=(6, 0, 0), head=(18, 0, 0), ra=(120, 0, 30, 90),
                  la=(110, 0, -40, 30), feet={"R": (0.5, 0.1, 0.5, -40), "L": (-0.5, 0.3, 0.2, -40)}), "Cubic", "In")
    a.k(0.55, pose(lt=(0, 20, 45), lt_p=(0, 0.6, 0), ut=(10, 0, 15), head=(10, 0, 20), ra=(150, 0, 80, 20),
                   la=(120, 0, -90, 20), legs={"RightUpperLeg": (30, 0, 20), "RightLowerLeg": (-40, 0, 0),
                                               "LeftUpperLeg": (-10, 0, 30), "LeftLowerLeg": (-70, 0, 0)}),
        "Cubic", "Out")
    a.k(1.0, pose(lt=(10, 30, 80), lt_p=(0, 0.3, 0), ut=(10, 0, 20), head=(15, 0, 20), ra=(160, 0, 100, 30),
                  la=(140, 0, -100, 30), legs={"RightUpperLeg": (40, 0, 30), "RightLowerLeg": (-60, 0, 0),
                                               "LeftUpperLeg": (0, 0, 40), "LeftLowerLeg": (-50, 0, 0)}))
    a.m(0.0, "Impact").m(0.55, "Release")
    a.save()

    # ------------------------------------------------------------------ clash / posture / feint
    a = Anim(G, "Clash_Bounce", 0.5, priority="Action3", weapon="sword", notes="Two heavies met within 0.1 s: "
             "both fighters are knocked back (physics impulse) with the weapon arm thrown high. Whoever acts first "
             "after CancelWindow (0.22) wins the exchange, so the recovery is deliberately short.")
    a.k(0, guard(lt=(-12, 20, 0), ut=(-12, 25, 0),
                 R=dict(grip=V(0.0, 0.2, -1.6), aim=V(-0.4, 0.6, -1), seed=(100, 0, 0, 30, (0, 0, 0)))), "Cubic", "Out")
    a.k(0.1, guard(lt=(14, 10, 0), lt_p=(0, -0.45, 0), ut=(10, 0, 0), head=(-15, 0, 0),
                   R=dict(grip=V(1.3, 1.6, -0.2), aim=V(0.3, 0.4, 1), seed=(170, 0, 30, 40, (0, 0, 0))),
                   la=(60, 0, -60, 30), feet={"R": (0.65, -0.1, 0.12, 20), "L": (-0.6, 0.6)}), "Cubic", "InOut")
    a.k(0.22, guard(lt=(4, 12, 0), lt_p=(0, -0.4, 0), ut=(2, -4, 0),
                    R=dict(grip=V(1.1, 0.4, -0.8), aim=V(0, 1, -0.3), seed=(110, 0, 20, 60, (0, 0, 0))),
                    la=(40, 0, -30, 50)), "Cubic", "InOut")
    a.k(0.5, guard())
    a.m(0, "Impact").m(0, "VFX_ClashSparks").m(0, "SFX_Clash").m(0.22, "CancelWindow")
    a.save()

    a = Anim(G, "Posture_Break", 1.2, priority="Action3", weapon="sword", notes="Posture bar full: Exposed for "
             "exactly 1.2 s (markers Exposed/ExposedEnd). Guard blown open, knees buckle, gasping; the next hit is "
             "a critical. Must read clearly from across the arena: big open silhouette, weapon low.")
    a.k(0, guard(), "Cubic", "Out")
    a.k(0.12, pose(lt=(12, 0, 0), lt_p=(0, -0.35, 0), ut=(12, 0, 0), head=(-20, 0, 0), ra=(120, 0, 70, 20),
                   la=(110, 0, -70, 20), rh=(30, 0, 0), feet={"R": (0.65, -0.1, 0.1, 15), "L": (-0.6, 0.5)}),
        "Cubic", "InOut")
    sag = pose(lt=(-14, 6, 0), lt_p=(0, -0.75, 0), ut=(-28, -4, 6), head=(-5, 0, 0), ra=(10, 0, 18, 15),
               la=(15, 0, -18, 20), rh=(-20, 0, 0), feet={"R": (0.66, -0.2), "L": (-0.62, 0.45, 0, -20)})
    a.k(0.45, sag, "Cubic", "InOut")
    a.k(0.85, add(add(sag, "UpperTorso", r=(-3, 0, -6)), "LowerTorso", p=(0, -0.05, 0)), "Cubic", "InOut")
    a.k(1.2, guard(), "Cubic", "InOut")
    a.m(0, "Exposed").m(0, "VFX_PostureShatter").m(0, "SFX_PostureBreak").m(1.2, "ExposedEnd")
    a.save()

    wind = guard(lt=(-2, -18, 0), lt_p=(0, -0.38, 0), ut=(6, -30, 0),
                 R=dict(grip=V(1.4, 1.2, 0.4), aim=V(0.2, -0.3, 1), seed=(160, 0, 30, 70, (0, 0, 0))),
                 la=(40, 0, -30, 60))
    a = Anim(G, "Feint_Cancel", 0.3, priority="Action", weapon="sword", notes="Cancel a heavy during the first "
             "60% of its windup (before FeintWindowEnd). Snaps from the raised windup back to guard; costs stamina. "
             "Generic version; weapon sets can reuse it (cross-fade 0.06).")
    a.k(0, wind, "Cubic", "Out")
    a.k(0.12, guard(ut=(-6, -4, 0)), "Cubic", "InOut")
    a.k(0.3, guard())
    a.m(0.0, "SFX_Feint").m(0.12, "CancelWindow")
    a.save()

    # ------------------------------------------------------------------ staggers
    base = pose(lt_p=(0, -0.25, 0), ra=(25, 0, 14, 45), la=(25, 0, -14, 45), feet=ST)

    def stagger(name, peak, settle, note, feet_peak, feet_settle):
        a = Anim(G, name, 0.5, priority="Action3", notes=note + " Stagger = no ragdoll; inputs locked until "
                 "CancelWindow (0.4).")
        a.k(0, base, "Cubic", "Out")
        a.k(0.08, pose(feet=feet_peak, **peak), "Cubic", "InOut")
        a.k(0.25, pose(feet=feet_settle, **settle), "Cubic", "InOut")
        a.k(0.5, base)
        a.m(0, "Impact").m(0.25, "Footstep").m(0.4, "CancelWindow")
        return a

    stagger("Stagger_Front", dict(lt=(10, 0, 0), lt_p=(0, -0.3, 0), ut=(14, 0, 0), head=(-22, 0, 0),
                                  ra=(60, 0, 45, 30), la=(55, 0, -45, 35)),
            dict(lt=(4, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), ra=(30, 0, 25, 50), la=(30, 0, -25, 50)),
            "Hit from the front: head snaps back, chest caves, a step back.",
            {"R": (0.62, -0.15, 0.15, 10), "L": (-0.58, 0.45)}, {"R": (0.62, 0.15), "L": (-0.58, 0.55)}).save()
    stagger("Stagger_Back", dict(lt=(-14, 0, 0), lt_p=(0, -0.3, 0), ut=(-16, 0, 0), head=(25, 0, 0),
                                 ra=(-30, 0, 30, 20), la=(-30, 0, -30, 20)),
            dict(lt=(-6, 0, 0), lt_p=(0, -0.4, 0), ut=(-4, 0, 0), ra=(20, 0, 20, 40), la=(20, 0, -20, 40)),
            "Hit from behind (unblockable): spine whips forward, arms fly back, a stumble step forward.",
            {"R": (0.62, -0.35), "L": (-0.58, 0.4, 0.12, -30)}, {"R": (0.62, -0.5), "L": (-0.58, 0.05)}).save()
    sl = stagger("Stagger_Left", dict(lt=(0, -12, -10), lt_p=(0, -0.3, 0), ut=(-4, -15, -16), head=(0, -10, -20),
                                      ra=(30, 0, 50, 30), la=(40, 0, -10, 70)),
                 dict(lt=(0, -4, -4), lt_p=(0, -0.42, 0), ut=(0, -4, -4), ra=(25, 0, 30, 40), la=(30, 0, -14, 50)),
                 "Hit on the LEFT side: torso folds to the right, head snaps right, step out with the right foot.",
                 {"R": (0.75, -0.3, 0.15), "L": (-0.58, 0.4)}, {"R": (0.95, -0.25), "L": (-0.45, 0.4)})
    sl.save()
    sr = Anim(G, "Stagger_Right", 0.5, priority="Action3", notes="Mirror of Stagger_Left (hit on the RIGHT side).")
    for t, P, e, d, ok in sl.phases:
        sr.phases.append((t, mirror_pose(P), e, d, ok))
    sr.m(0, "Impact").m(0.25, "Footstep").m(0.4, "CancelWindow")
    sr.save()

    a = Anim(G, "Stunned", 1.0, loop=True, priority="Action3", notes="Generic stun loop (Shield Bash 0.6 s, "
             "wall-splat 0.5 s, electrified water 1 s, Pressure Points). Dazed sway, arms heavy.")
    s0 = pose(lt=(-6, 0, 4), lt_p=(0, -0.45, 0), ut=(-12, 5, 6), head=(-10, 10, 12), ra=(8, 0, 12, 20),
              la=(12, 0, -12, 25), feet={"R": (0.65, -0.2), "L": (-0.6, 0.35)})
    s1 = pose(lt=(-6, 0, -4), lt_p=(0, -0.5, 0), ut=(-14, -5, -6), head=(-12, -10, -10), ra=(12, 0, 12, 25),
              la=(8, 0, -12, 20), feet={"R": (0.65, -0.2), "L": (-0.6, 0.35)})
    a.k(0, s0).k(0.5, s1).close_loop()
    a.m(0, "VFX_StunStars")
    a.save()

    a = Anim(G, "Wall_Splat", 0.5, priority="Action3", notes="Hit a wall faster than 40 studs/s: bonus damage and "
             "a 0.5 s stun. Back slams flat against the wall, arms splay, head knocks back, slides down a little.")
    a.k(0, pose(lt=(-10, 0, 0), lt_p=(0, 0.1, 0), ut=(-10, 0, 0), ra=(60, 0, 40, 30), la=(60, 0, -40, 30),
                feet={"R": (0.6, -0.4, 0.3), "L": (-0.6, -0.2, 0.2)}), "Cubic", "Out")
    a.k(0.06, pose(lt=(6, 0, 0), lt_p=(0, 0.05, 0), ut=(6, 0, 0), head=(18, 0, 0), ra=(-15, 0, 70, 30),
                   la=(-15, 0, -70, 30), feet={"R": (0.65, -0.3, 0.1), "L": (-0.65, -0.25, 0.15)}), "Cubic", "InOut")
    a.k(0.5, pose(lt=(2, 0, 0), lt_p=(0, -0.6, 0), ut=(-8, 0, 0), head=(-15, 0, 0), ra=(-10, 0, 45, 20),
                  la=(-10, 0, -45, 20), feet={"R": (0.65, -0.35), "L": (-0.65, -0.3)}))
    a.m(0, "Impact").m(0, "VFX_WallCrack").m(0, "SFX_WallSplat")
    a.save()

    # ------------------------------------------------------------------ knockdown family
    down = lie_back()
    a = Anim(G, "Knockdown", 0.6, priority="Action4", overlap=False, notes="Knockdown: 0.6 s, normally handed to "
             "the physics ragdoll (Motor6D -> BallSocket) at Impact; this keyed version is the fallback/low-end "
             "path and the pose the ragdoll blends back from. Ends lying on the back; at RecoverWindow the player "
             "chooses Roll_L, Roll_R, Rising_Attack or Stay_Down.")
    a.k(0, pose(lt=(-12, 0, 0), lt_p=(0, -0.3, 0), ut=(-18, 0, 0), head=(-10, 0, 0), ra=(40, 0, 30, 60),
                la=(40, 0, -30, 60), feet=ST), "Cubic", "Out")
    a.k(0.15, ground_pose(pose(lt=(40, 0, 0), ut=(10, 0, 0), head=(-25, 0, 0), ra=(110, 0, 60, 30),
                               la=(100, 0, -60, 30), legs={"RightUpperLeg": (30, 0, 6), "RightLowerLeg": (-30, 0, 0),
                                                           "RightFoot": (-20, 0, 0), "LeftUpperLeg": (45, 0, -6),
                                                           "LeftLowerLeg": (-55, 0, 0), "LeftFoot": (-20, 0, 0)}),
                          0.6, centre_z=True), "Cubic", "In")
    a.k(0.35, lie_back(arms=((10, 0, 60, 25), (10, 0, -60, 25)), legs=((35, 0, 6), (-40, 0, 0), (-30, 0, 0),
                                                                      (25, 0, -6), (-30, 0, 0), (-30, 0, 0)),
                       head=(25, 0, 0)), "Bounce", "Out")
    a.k(0.6, down)
    a.m(0, "Impact").m(0.35, "Land").m(0.35, "SFX_BodyFall").m(0.6, "RecoverWindow")
    a.save()

    a = Anim(G, "Knockdown_Lie", 2.0, loop=True, priority="Action4", overlap=False, notes="Lying on the back "
             "(between Knockdown and the recovery choice, or under Stay_Down). Shallow breathing.")
    a.k(0, down).k(1.0, add(down, "UpperTorso", r=(-2, 0, 0))).close_loop()
    a.save()

    def roll(name, side):
        sgn = 1 if side == "R" else -1
        a = Anim(G, name, 0.6, priority="Action4", dodge=True, overlap=False, notes=f"Knockdown recovery: roll to "
                 f"the {'right' if side == 'R' else 'left'} over the shoulder into a crouch. I-frames 0.0-0.3 so "
                 f"wake-up attacks can't be stacked (tunable).")
        a.k(0, down, "Cubic", "In")
        a.k(0.15, lie_back(twist=-50 * sgn, arms=((40, 0, 20 * sgn if sgn > 0 else 40, 60),
                                                  (40, 0, -40 if sgn > 0 else -20, 60)),
                           legs=((60, 0, 0), (-90, 0, 0), (0, 0, 0), (50, 0, 0), (-80, 0, 0), (0, 0, 0)),
                           ut=(-15, 0, 0), head=(-10, -20 * sgn, 0)), "Linear")
        side_ly = ground_pose(pose(lt=(80, -95 * sgn, 0), ut=(-20, 0, 0), head=(-20, 0, 0),
                                   ra=(60, 0, 10, 80), la=(60, 0, -10, 80),
                                   legs={"RightUpperLeg": (80, 0, 0), "RightLowerLeg": (-110, 0, 0),
                                         "RightFoot": (0, 0, 0), "LeftUpperLeg": (70, 0, 0),
                                         "LeftLowerLeg": (-120, 0, 0), "LeftFoot": (0, 0, 0)}), centre_z=True)
        a.k(0.28, side_ly, "Cubic", "InOut")
        crouch = pose(lt=(-20, 0, 15 * -sgn), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), ra=(40, 0, 30, 50), la=(40, 0, -30, 50),
                      feet={"R": (0.65 + 0.3 * sgn, -0.3), "L": (-0.65 + 0.3 * sgn, 0.6, 0, -40)})
        a.k(0.37, ground_pose(blend(side_ly, crouch, 0.5)), "Cubic", "InOut")
        a.k(0.45, pose(lt=(-20, 0, 15 * -sgn), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), ra=(40, 0, 30, 50),
                       la=(40, 0, -30, 50),
                       feet={"R": (0.65 + 0.3 * sgn, -0.3), "L": (-0.65 + 0.3 * sgn, 0.6, 0, -40)}), "Cubic", "InOut")
        a.k(0.6, pose(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ra=(25, 0, 14, 45), la=(25, 0, -14, 45), feet=ST))
        a.m(0.0, "IFrameStart").m(0.3, "IFrameEnd").m(0.15, "SFX_Roll").m(0.45, "Footstep")
        return a

    roll("Knockdown_Roll_R", "R").save()
    roll("Knockdown_Roll_L", "L").save()

    a = Anim(G, "Knockdown_Rising_Attack", 0.8, priority="Action4", damaging=True, overlap=False, notes="Wake-up "
             "attack from the back: hands plant, a sweeping kick, spring up to guard. Low damage, high knockback; "
             "invulnerable until IFrameEnd so it beats meaty attacks, but is punishable if blocked.")
    a.k(0, down, "Cubic", "In")
    a.k(0.15, ground_pose(pose(lt=(55, 0, 0), ut=(-25, 0, 0), head=(-10, 0, 0), ra=(-40, 0, 20, 10),
                               la=(-40, 0, -20, 10),
                               legs={"RightUpperLeg": (90, 0, 0), "RightLowerLeg": (-120, 0, 0), "RightFoot": (0, 0, 0),
                                     "LeftUpperLeg": (60, 0, 0), "LeftLowerLeg": (-110, 0, 0), "LeftFoot": (0, 0, 0)}),
                          centre_z=True), "Cubic", "In")
    a.k(0.32, ground_pose(pose(lt=(35, 40, 0), ut=(-20, -10, 0), head=(-10, -30, 0), ra=(-50, 0, 25, 10),
                               la=(-30, 0, -30, 10),
                               legs={"RightUpperLeg": (85, 0, 30), "RightLowerLeg": (-5, 0, 0), "RightFoot": (-30, 0, 0),
                                     "LeftUpperLeg": (40, 0, 0), "LeftLowerLeg": (-120, 0, 0), "LeftFoot": (0, 0, 0)}),
                          centre_z=True), "Cubic", "Out")
    a.k(0.55, pose(lt=(-15, 10, 0), lt_p=(0, -0.9, 0), ut=(-10, 0, 0), ra=(30, 0, 30, 50), la=(30, 0, -30, 50),
                   feet={"R": (0.7, -0.4), "L": (-0.6, 0.6, 0, -40)}), "Cubic", "InOut")
    a.k(0.8, pose(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ra=(25, 0, 14, 45), la=(25, 0, -14, 45), feet=ST))
    a.m(0.0, "IFrameStart").m(0.24, "IFrameEnd").m(0.26, "HitStart").m(0.4, "HitEnd").m(0.26, "SFX_Sweep")
    a.save()

    a = Anim(G, "Knockdown_Stay_Down", 2.4, priority="Action4", overlap=False, notes="Choose to stay down: lie "
             "still for 1.2 s (no i-frames - it is a gamble that the attacker overcommits), then a slow, safe "
             "get-up via a kneel. RecoverWindow at the end.")
    a.k(0, down, "Cubic", "InOut")
    a.k(0.6, add(down, "UpperTorso", r=(-2, 0, 0)), "Cubic", "InOut")
    a.k(1.2, down, "Cubic", "InOut")
    a.k(1.55, ground_pose(pose(lt=(60, -30, 0), ut=(-20, -10, 0), head=(-15, 0, 0), ra=(-20, 0, 30, 30),
                               la=(40, 0, -10, 70),
                               legs={"RightUpperLeg": (70, 0, 10), "RightLowerLeg": (-110, 0, 0), "RightFoot": (0, 0, 0),
                                     "LeftUpperLeg": (40, 0, 0), "LeftLowerLeg": (-60, 0, 0), "LeftFoot": (0, 0, 0)}),
                          centre_z=True), "Cubic", "InOut")
    kn2 = pose(lt=(-10, 5, 0), lt_p=(0, -1.05, 0), ut=(-15, 0, 0), ra=(45, 0, 10, 60), la=(20, 0, -20, 40),
               feet={"R": (0.6, -0.5), "L": (-0.55, 0.65, 0, -45)})
    a.k(1.76, ground_pose(blend(a.phases[-1][1], kn2, 0.5)), "Cubic", "InOut")
    a.k(1.95, pose(lt=(-10, 5, 0), lt_p=(0, -1.05, 0), ut=(-15, 0, 0), ra=(45, 0, 10, 60), la=(20, 0, -20, 40),
                   feet={"R": (0.6, -0.5), "L": (-0.55, 0.65, 0, -45)}), "Cubic", "InOut")
    a.k(2.4, pose(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ra=(25, 0, 14, 45), la=(25, 0, -14, 45), feet=ST))
    a.m(2.4, "RecoverWindow")
    a.save()

    # ------------------------------------------------------------------ launch / break free / death
    a = Anim(G, "Launch", 0.8, priority="Action3", airborne=True, notes="Launched airborne (heavy on Exposed, "
             "Skyward Palm, low-gravity knockback x3). Arched back, limbs trailing. The victim may recover with a "
             "sidestep from RecoverWindow (0.4 s) -> Launch_Recover. Hold the last frame while airborne.")
    a.k(0, pose(lt=(-12, 0, 0), lt_p=(0, -0.2, 0), ut=(-14, 0, 0), head=(-10, 0, 0), ra=(30, 0, 30, 60),
                la=(30, 0, -30, 60), feet=ST), "Cubic", "Out")
    a.k(0.15, pose(lt=(28, 0, 0), lt_p=(0, 0.3, 0), ut=(18, 0, 0), head=(20, 0, 0), ra=(150, 0, 50, 20),
                   la=(150, 0, -50, 20), legs={"RightUpperLeg": (-15, 0, 5), "RightLowerLeg": (-50, 0, 0),
                                               "LeftUpperLeg": (-5, 0, -5), "LeftLowerLeg": (-30, 0, 0)}),
        "Cubic", "InOut")
    a.k(0.8, pose(lt=(38, 0, 8), lt_p=(0, 0.3, 0), ut=(12, 0, 4), head=(10, 0, 0), ra=(130, 0, 70, 30),
                  la=(150, 0, -60, 25), legs={"RightUpperLeg": (-10, 0, 8), "RightLowerLeg": (-60, 0, 0),
                                              "LeftUpperLeg": (10, 0, -8), "LeftLowerLeg": (-40, 0, 0)}))
    a.m(0, "Impact").m(0.4, "RecoverWindow")
    a.save()

    a = Anim(G, "Launch_Recover", 0.35, priority="Action4", airborne=True, dodge=True, notes="Air recovery from a "
             "launch (sidestep input after 0.4 s): tuck flip back to upright. 0.12 s i-frames like a sidestep.")
    a.k(0, pose(lt=(38, 0, 8), lt_p=(0, 0.3, 0), ut=(12, 0, 4), head=(10, 0, 0), ra=(130, 0, 70, 30),
                la=(150, 0, -60, 25), legs={"RightUpperLeg": (-10, 0, 8), "RightLowerLeg": (-60, 0, 0),
                                            "LeftUpperLeg": (10, 0, -8), "LeftLowerLeg": (-40, 0, 0)}), "Cubic", "Out")
    a.k(0.12, pose(lt=(-40, 0, 0), lt_p=(0, 0.2, 0), ut=(-30, 0, 0), head=(-20, 0, 0), ra=(70, 0, 0, 110),
                   la=(70, 0, 0, 110), legs={"RightUpperLeg": (110, 0, 5), "RightLowerLeg": (-130, 0, 0),
                                             "LeftUpperLeg": (110, 0, -5), "LeftLowerLeg": (-130, 0, 0)}),
        "Cubic", "InOut")
    a.k(0.35, air_ready := pose(lt=(-6, 0, 0), lt_p=(0, 0.1, 0), ra=(60, 0, 40, 40), la=(60, 0, -40, 40),
                                feet={"R": (0.55, -0.3, 0.6, -10), "L": (-0.55, 0.3, 0.4, -20)}))
    a.m(0.02, "IFrameStart").m(0.14, "IFrameEnd").m(0.02, "SFX_Whoosh")
    a.save()

    a = Anim(G, "Break_Free", 0.6, priority="Action4", dodge=True, notes="Break Free (took 4 hits in 2 s, spend "
             "50 stamina): curl in, then burst outward. Release fires the radial knockback; i-frames cover the "
             "burst so combos cannot continue through it.")
    a.k(0, pose(lt=(-14, 0, 0), lt_p=(0, -0.4, 0), ut=(-16, 0, 0), head=(-10, 0, 0), ra=(40, 0, 20, 90),
                la=(40, 0, -20, 90), feet=ST), "Cubic", "In")
    a.k(0.1, pose(lt=(-20, 0, 0), lt_p=(0, -0.75, 0), ut=(-30, 0, 0), head=(-15, 0, 0), ra=(60, 0, -25, 130),
                  la=(60, 0, 25, 130), feet={"R": (0.6, -0.3), "L": (-0.6, 0.35)}), "Cubic", "Out")
    a.k(0.2, pose(lt=(12, 0, 0), lt_p=(0, -0.2, 0), ut=(14, 0, 0), head=(8, 0, 0), ra=(70, 0, 95, 10),
                  la=(70, 0, -95, 10), rh=(0, 0, 30), lh=(0, 0, -30),
                  feet={"R": (0.8, -0.3, 0, 0), "L": (-0.8, 0.35)}), "Cubic", "InOut")
    a.k(0.6, pose(lt=(-4, 0, 0), lt_p=(0, -0.35, 0), ra=(25, 0, 14, 45), la=(25, 0, -14, 45), feet=ST))
    a.m(0.0, "IFrameStart").m(0.18, "Release").m(0.18, "VFX_BreakFreeBurst").m(0.18, "SFX_BreakFree")
    a.m(0.4, "IFrameEnd")
    a.save()

    a = Anim(G, "Death", 1.6, priority="Action4", overlap=False, notes="Death/collapse: the last hit lands, legs "
             "go, kneel, pitch forward face-down. Swap to ragdoll at 1.1 s if ragdolls are enabled. Your name is "
             "written in your killer's Remembered list - keep the fall quiet and heavy, no flourish.")
    a.k(0, pose(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(-20, 0, 0), ra=(40, 0, 30, 40),
                la=(40, 0, -30, 40), feet=ST), "Cubic", "Out")
    a.k(0.3, pose(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(-10, 5, 0), head=(-25, 0, 0), ra=(10, 0, 15, 20),
                  la=(10, 0, -15, 20), feet={"R": (0.62, -0.35), "L": (-0.58, 0.55, 0, -20)}), "Cubic", "In")
    kneel = ground_pose(pose(lt=(-5, 10, 0), ut=(-25, 5, 5), head=(-30, 0, 10), ra=(5, 0, 10, 10),
                             la=(5, 0, -10, 10),
                             legs={"RightUpperLeg": (0, 0, 4), "RightLowerLeg": (-90, 0, 0), "RightFoot": (-40, 0, 0),
                                   "LeftUpperLeg": (-5, 0, -4), "LeftLowerLeg": (-95, 0, 0), "LeftFoot": (-40, 0, 0)}))
    stand = pose(lt=(4, 10, 0), lt_p=(0, -0.45, 0), ut=(-10, 5, 0), head=(-25, 0, 0), ra=(10, 0, 15, 20),
                 la=(10, 0, -15, 20), feet={"R": (0.62, -0.35), "L": (-0.58, 0.55, 0, -20)})
    a.k(0.5, ground_pose(blend(stand, kneel, 0.5)), "Linear")
    a.k(0.7, kneel, "Cubic", "In")
    face = ground_pose(pose(lt=(-88, 12, 0), ut=(-4, 0, 0), head=(15, 60, 0), ra=(-5, 0, 25, 15),
                            la=(-10, 0, -20, 15),
                            legs={"RightUpperLeg": (-5, 0, 6), "RightLowerLeg": (-25, 0, 0), "RightFoot": (-60, 0, 0),
                                  "LeftUpperLeg": (5, 0, -4), "LeftLowerLeg": (-10, 0, 0), "LeftFoot": (-60, 0, 0)}),
                       centre_z=True)
    a.k(1.1, face, "Bounce", "Out")
    a.k(1.6, add(face, "Head", r=(0, 5, 0)))
    a.m(0, "Impact").m(1.1, "SFX_BodyFall").m(1.1, "Land")
    a.save()


if __name__ == "__main__":
    build()
    report()
