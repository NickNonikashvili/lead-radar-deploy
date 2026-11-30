"""AFTERSKY core locomotion, parkour, traversal and emotes -> Animations/Data/Locomotion/*.json"""
from core_lib import *

G = "Locomotion"
REST_R, REST_L = (0, 0, 5, 10), (0, 0, -5, 10)


def gait(a, half, phases, arms, lead_arm_ease=("Cubic", "InOut")):
    """phases: list of (fraction_of_half, pose_kwargs) for the right-foot-forward half; mirrored for the other.
    arms: (pose_kwargs at 0 for upper body, keyed at 0, half, 2*half with Cubic easing)."""
    first = None
    for frac, kw in phases:
        P = pose(**kw)
        legs = {j: v for j, v in P.items() if j in LOWER_JOINTS}
        if first is None:
            first = legs
        a.k(frac * half, legs, "Linear")
        a.k(half + frac * half, mirror_pose(legs), "Linear")
    a.k(2 * half, first, "Linear")
    up = only(pose(**arms), UPPER_JOINTS)
    a.k(0, up, *lead_arm_ease)
    a.k(half, mirror_pose(up), *lead_arm_ease)
    a.k(2 * half, up, *lead_arm_ease)


def cycle_markers(a, half):
    a.m(0, "Footstep")
    a.m(half, "Footstep")


def build():
    # ------------------------------------------------------------------ idles
    a = Anim(G, "Idle_1", 3.2, loop=True, priority="Idle", notes="Relaxed breathing idle. Weight even, soft knees, "
             "chest rises on the inhale (1.4 s). Plays under weapon stance overlays.")
    st = dict(feet={"R": (0.6, -0.1), "L": (-0.58, 0.14)})
    a.k(0, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L, **st))
    a.k(1.4, pose(lt_p=(0, -0.02, 0), ut=(2.5, 0, 0), ra=(-2, 0, 8, 8), la=(-2, 0, -8, 8), head_add=(1.5, 0, 0), **st))
    a.k(2.3, pose(lt_p=(0, -0.07, 0), ut=(-1, 0, 0), ra=(1, 0, 5, 12), la=(1, 0, -5, 12), **st))
    a.close_loop().save()

    a = Anim(G, "Idle_2", 6.0, loop=True, priority="Idle", notes="Restless idle: shifts weight onto the left leg, "
             "looks left then right, rolls the shoulders, settles back. Use as the random idle variant (1 in 3).")
    a.k(0, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L, **st))
    a.k(1.0, pose(lt=(0, 4, -5), lt_p=(0, -0.1, 0), ut=(0, -2, 7), ra=(3, 0, 6, 12), la=(-3, 0, -4, 8),
                  feet={"R": (0.6, -0.1, 0.06, -12), "L": (-0.58, 0.14)}))
    a.k(2.2, pose(lt=(0, 4, -5), lt_p=(0, -0.1, 0), ut=(0, 3, 7), head_add=(4, 30, 0), ra=(3, 0, 6, 12),
                  la=(-3, 0, -4, 8), feet={"R": (0.6, -0.1, 0.06, -12), "L": (-0.58, 0.14)}))
    a.k(3.0, pose(lt=(0, 2, -3), lt_p=(0, -0.08, 0), ut=(5, 0, 4), ra=(-12, 0, 10, 15), la=(-12, 0, -10, 15),
                  head_add=(2, 5, 0), **st))
    a.k(3.8, pose(lt=(0, -2, 2), lt_p=(0, -0.07, 0), ut=(0, -6, -2), head_add=(-3, -28, 0), ra=REST_R, la=REST_L,
                  **st))
    a.k(4.9, pose(lt_p=(0, -0.05, 0), ut=(1, 0, 0), ra=REST_R, la=REST_L, **st))
    a.close_loop().save()

    a = Anim(G, "Idle_LowHealth", 2.4, loop=True, priority="Idle", notes="Below 25% health. Hunched, knees soft, "
             "left hand clutching the right ribs, heavy breaths twice per loop, slight sway. Head down but eyes "
             "forward. SFX: ragged breathing on each 0.6 s inhale.")
    wide = {"R": (0.66, -0.3), "L": (-0.62, 0.36)}
    for t, ux, py, z in ((0, -20, -0.32, 2), (0.6, -27, -0.4, 0), (1.2, -21, -0.33, -2), (1.8, -27, -0.41, 0)):
        a.k(t, pose(lt=(-8, 0, z), lt_p=(0, py, 0), ut=(ux, -4, 4), head_add=(12, 0, 0), ra=(6, 0, 10, 8),
                    la=(48, 0, 38, 105), lh=(0, 0, 20), feet=wide))
    a.m(0.0, "SFX_BreathIn").m(1.2, "SFX_BreathIn")
    a.close_loop().save()

    # ------------------------------------------------------------------ walk / run / sprint / crouch
    a = Anim(G, "Walk", 1.0, loop=True, priority="Movement", notes="In-place walk, 1 cycle/s at Humanoid "
             "WalkSpeed 10 (scale playback speed with velocity/10). Heel strike at 0 and 0.5.")
    gait(a, 0.5, [
        (0.0, dict(lt=(0, 5, 0), lt_p=(0, -0.14, 0), feet={"R": (0.5, -0.62, 0, 14), "L": (-0.5, 0.6, 0.05, -22)})),
        (0.25, dict(lt=(0, 3, 0), lt_p=(0, -0.2, 0), feet={"R": (0.5, -0.32, 0, 0), "L": (-0.5, 0.72, 0.18, -38)})),
        (0.5, dict(lt=(0, 0, 0), lt_p=(0, -0.05, 0), feet={"R": (0.5, 0.0, 0, 0), "L": (-0.5, 0.05, 0.36, 5)})),
        (0.75, dict(lt=(0, -3, 0), lt_p=(0, -0.06, 0), feet={"R": (0.5, 0.33, 0.03, -12), "L": (-0.5, -0.45, 0.16, 12)})),
    ], dict(ut=(-2, -7, 0), ra=(-16, 0, 6, 12), la=(20, 0, -6, 22), rh=(-5, 0, 0)))
    cycle_markers(a, 0.5)
    a.save()

    a = Anim(G, "Run", 0.7, loop=True, priority="Movement", grounded=False, notes="In-place run at WalkSpeed 16-20. "
             "Flight phase each step, heel to the hip on the recovery leg, arms pump at 85 degrees.")
    gait(a, 0.35, [
        (0.0, dict(lt=(-8, 6, 0), lt_p=(0, -0.12, 0), feet={"R": (0.5, -0.55, 0, 10), "L": (-0.5, 0.9, 0.6, -40)})),
        (0.26, dict(lt=(-9, 4, 0), lt_p=(0, -0.34, 0), feet={"R": (0.5, -0.15, 0, 0), "L": (-0.5, 0.7, 1.0, -30)})),
        (0.52, dict(lt=(-9, 0, 0), lt_p=(0, -0.14, 0), feet={"R": (0.5, 0.35, 0.0, -25), "L": (-0.5, -0.1, 0.9, 0)})),
        (0.77, dict(lt=(-8, -4, 0), lt_p=(0, 0.04, 0), feet={"R": (0.5, 0.72, 0.35, -40), "L": (-0.5, -0.7, 0.4, 12)})),
    ], dict(ut=(-6, -12, 0), ra=(-35, 0, 8, 80), la=(45, 0, -8, 95)))
    cycle_markers(a, 0.35)
    a.save()

    a = Anim(G, "Sprint", 0.56, loop=True, priority="Movement", grounded=False, notes="Sprint (26 studs/s base). "
             "Strong forward lean, knees drive high, blade hands pump hard. Stamina drain; pair with camera FOV +6.")
    gait(a, 0.28, [
        (0.0, dict(lt=(-16, 7, 0), lt_p=(0, -0.14, 0), feet={"R": (0.5, -0.6, 0, 8), "L": (-0.5, 1.0, 0.8, -45)})),
        (0.26, dict(lt=(-17, 4, 0), lt_p=(0, -0.36, 0), feet={"R": (0.5, -0.15, 0, 0), "L": (-0.5, 0.55, 1.25, -30)})),
        (0.52, dict(lt=(-17, 0, 0), lt_p=(0, -0.14, 0), feet={"R": (0.5, 0.4, 0.0, -30), "L": (-0.5, -0.35, 1.15, 0)})),
        (0.77, dict(lt=(-16, -4, 0), lt_p=(0, 0.06, 0), feet={"R": (0.5, 0.85, 0.45, -45), "L": (-0.5, -0.85, 0.55, 14)})),
    ], dict(ut=(-8, -15, 0), ra=(-55, 0, 6, 70), la=(72, 0, -6, 100), rh=(0, 0, 0)))
    cycle_markers(a, 0.28)
    a.save()

    a = Anim(G, "Crouch_Walk", 1.2, loop=True, priority="Movement", notes="Sneak. Low hips, short careful steps "
             "that land toe-first, hands loose in front. Footsteps are quiet (Assassin Light Step).")
    gait(a, 0.6, [
        (0.0, dict(lt=(-14, 5, 0), lt_p=(0, -0.8, 0), feet={"R": (0.55, -0.55, 0, 0), "L": (-0.55, 0.5, 0.0, -35)})),
        (0.3, dict(lt=(-14, 3, 0), lt_p=(0, -0.85, 0), feet={"R": (0.55, -0.25, 0, 0), "L": (-0.55, 0.45, 0.15, -35)})),
        (0.55, dict(lt=(-14, 0, 0), lt_p=(0, -0.78, 0), feet={"R": (0.55, 0.05, 0, -5), "L": (-0.55, 0.0, 0.32, 0)})),
        (0.8, dict(lt=(-14, -3, 0), lt_p=(0, -0.8, 0), feet={"R": (0.55, 0.3, 0, -25), "L": (-0.55, -0.4, 0.15, -8)})),
    ], dict(ut=(-14, -5, 0), head_add=(10, 0, 0), ra=(22, 0, 12, 55), la=(32, 0, -12, 60)))
    cycle_markers(a, 0.6)
    a.save()

    a = Anim(G, "Crouch_Idle", 2.4, loop=True, priority="Idle", notes="Crouched stillness, slow breathing.")
    cst = dict(feet={"R": (0.6, -0.35), "L": (-0.6, 0.4, 0, -35)})
    a.k(0, pose(lt=(-12, 4, 0), lt_p=(0, -0.82, 0), ut=(-14, -4, 0), head_add=(8, 0, 0), ra=(22, 0, 12, 55),
                la=(30, 0, -12, 60), **cst))
    a.k(1.2, pose(lt=(-11, 4, 0), lt_p=(0, -0.79, 0), ut=(-11, -4, 0), head_add=(8, 0, 0), ra=(20, 0, 14, 52),
                  la=(28, 0, -14, 58), **cst))
    a.close_loop().save()

    # ------------------------------------------------------------------ jump / fall / land
    a = Anim(G, "Jump_Start", 0.25, priority="Action2", airborne=True, notes="Takeoff: quick dip then full "
             "extension onto the toes, arms swing up. The Humanoid jump impulse should fire at 0.08 s (marker "
             "Release) or immediately with this anim playing from 0.06 s for snappier input.")
    a.k(0, pose(lt_p=(0, -0.05, 0), ra=REST_R, la=REST_L), "Cubic", "Out")
    a.k(0.08, pose(lt=(-12, 0, 0), lt_p=(0, -0.5, 0), ut=(-14, 0, 0), ra=(-40, 0, 12, 25), la=(-40, 0, -12, 25)),
        "Cubic", "In")
    a.k(0.13, only(pose(ut=(-4, 0, 0), ra=(60, 0, 14, 25), la=(60, 0, -14, 25)), UPPER_JOINTS), "Linear")
    a.k(0.18, pose(lt=(4, 0, 0), lt_p=(0, 0.12, 0), ut=(4, 0, 0), ra=(150, 0, 18, 20), la=(150, 0, -18, 20),
                   feet={"R": (0.5, 0.05, 0.12, -45), "L": (-0.5, 0.1, 0.1, -45)}), "Cubic", "Out")
    a.k(0.25, pose(lt=(2, 0, 0), lt_p=(0, 0.1, 0), ra=(125, 0, 35, 30), la=(118, 0, -35, 30),
                   feet={"R": (0.5, -0.35, 0.75, -10), "L": (-0.5, 0.3, 0.4, -30)}))
    a.m(0.08, "Release").m(0.08, "SFX_JumpPush")
    a.save()

    air = [pose(lt=(2, 0, 0), lt_p=(0, 0.1, 0), ra=(125, 0, 35, 30), la=(118, 0, -35, 30),
                feet={"R": (0.5, -0.35, 0.75, -10), "L": (-0.5, 0.3, 0.4, -30)}),
           pose(lt=(0, 0, 0), lt_p=(0, 0.1, 0), ra=(132, 0, 42, 24), la=(124, 0, -40, 34),
                feet={"R": (0.5, -0.28, 0.68, -12), "L": (-0.5, 0.24, 0.5, -28)})]
    a = Anim(G, "Jump_Air", 0.8, loop=True, priority="Movement", airborne=True, notes="Rising part of a jump: "
             "asymmetric tuck, arms up and out for balance. Switch to Fall when vertical velocity < 0.")
    a.k(0, air[0]).k(0.4, air[1]).close_loop().save()

    a = Anim(G, "Fall", 0.6, loop=True, priority="Movement", airborne=True, notes="Falling: arms windmill up and "
             "out, legs reach for the ground, head looks down at the landing. Over 60 studs/s add a cloth flap VFX.")
    a.k(0, pose(lt=(8, 0, 0), ut=(5, 0, 0), head_add=(-18, 0, 0), ra=(150, 0, 58, 30), la=(138, 0, -55, 40),
                feet={"R": (0.5, -0.3, 0.45, 0), "L": (-0.5, 0.4, 0.25, -30)}))
    a.k(0.3, pose(lt=(6, 0, 0), ut=(3, 0, 0), head_add=(-16, 0, 0), ra=(122, 0, 76, 50), la=(160, 0, -68, 24),
                  feet={"R": (0.5, -0.15, 0.3, -10), "L": (-0.5, 0.25, 0.45, -20)}))
    a.close_loop().save()

    a = Anim(G, "Land_Soft", 0.35, priority="Action2", notes="Normal landing under 60 studs/s. Knees absorb, arms "
             "settle. Cross-fade 0.05 s from Fall.")
    a.k(0, pose(lt_p=(0, -0.05, 0), ra=(45, 0, 30, 20), la=(45, 0, -30, 20)), "Cubic", "Out")
    a.k(0.07, pose(lt=(-12, 0, 0), lt_p=(0, -0.55, 0), ut=(-10, 0, 0), ra=(28, 0, 25, 40), la=(30, 0, -25, 40),
                   feet={"R": (0.55, -0.15), "L": (-0.55, 0.15)}), "Cubic", "InOut")
    a.k(0.35, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L, feet={"R": (0.55, -0.15), "L": (-0.55, 0.15)}))
    a.m(0, "Land").m(0, "Footstep")
    a.save()

    a = Anim(G, "Land_Hard", 0.85, priority="Action2", notes="Landing over 60 studs/s (fall damage). Deep three-"
             "point landing, right hand slaps the ground, slow rise. Movement locked until 0.55 s (CancelWindow).")
    a.k(0, pose(lt_p=(0, 0, 0), ra=(100, 0, 40, 20), la=(100, 0, -40, 20)), "Cubic", "Out")
    hard = pose(lt=(-22, 6, 0), lt_p=(0, -1.12, 0), ut=(-28, 0, 0), head_add=(20, 0, 0),
                R=dict(grip=V(1.2, -2.85, -1.2), seed=(40, 0, 10, 10, (0, 0, 0))), la=(-25, 0, -55, 25),
                feet={"R": (0.75, -0.3), "L": (-0.7, 0.55, 0, -40)})
    a.k(0.07, hard, "Linear")
    a.k(0.35, add(hard, "LowerTorso", p=(0, 0.08, 0)), "Cubic", "InOut")
    a.k(0.6, pose(lt=(-8, 2, 0), lt_p=(0, -0.45, 0), ut=(-8, 0, 0), ra=(15, 0, 15, 25), la=(10, 0, -20, 20),
                  feet={"R": (0.65, -0.25), "L": (-0.6, 0.35)}))
    a.k(0.85, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L, feet={"R": (0.6, -0.15), "L": (-0.58, 0.15)}))
    a.m(0, "Land").m(0.06, "Impact").m(0.06, "VFX_DustRing").m(0.06, "SFX_HeavyLand").m(0.55, "CancelWindow")
    a.save()

    a = Anim(G, "Landing_Roll", 0.7, priority="Action2", overlap=False, notes="Dodge pressed on landing: forward shoulder roll "
             "that halves fall damage (server checks the roll began within 0.15 s of touchdown). Full 360 tumble "
             "in 90 degree keys so Roblox slerp never takes the short way round.")
    tuck = {"RightUpperLeg": {"r": [115, 0, 6]}, "RightLowerLeg": {"r": [-135, 0, 0]},
            "RightFoot": {"r": [20, 0, 0]}, "LeftUpperLeg": {"r": [118, 0, -6]},
            "LeftLowerLeg": {"r": [-138, 0, 0]}, "LeftFoot": {"r": [20, 0, 0]}}
    arms_t = dict(ra=(80, 0, -10, 110), la=(85, 0, 10, 110))

    def ball(theta, cy=-1.85, h=0.85):
        """Root offset that keeps the tucked body's centre (h above the hips) at height cy while rolling."""
        R = rx(math.radians(theta))
        c = R @ np.array((0, h, 0))
        return (0.0, round(cy + 0.8 - c[1], 2), round(-c[2], 2))

    a.k(0, pose(lt=(-15, 0, 0), lt_p=(0, -0.45, 0), ut=(-10, 0, 0), ra=(70, 0, 20, 30), la=(70, 0, -20, 30),
                feet={"R": (0.55, -0.2), "L": (-0.55, 0.2)}), "Linear")
    for t, th in ((0.07, -55), (0.12, -100), (0.17, -145), (0.22, -190), (0.27, -235), (0.32, -280), (0.37, -320)):
        up = pose(lt=(th, 0, 0), ut=(-55, 0, 0), head=(-40, 0, 0), upper=True, **arms_t)
        a.k(t, ground_pose(dict(up, LowerTorso={"r": [th, 0, 0], "p": [0, 0, 0]}, **tuck), centre_z=True),
            "Linear" if th > -300 else "Cubic", "Out")
    a.k(0.5, pose(lt=(-360 - 25, 0, 0), lt_p=(0, -0.95, 0), ut=(-15, 0, 0), ra=(60, 0, 20, 40), la=(60, 0, -20, 40),
                  feet={"R": (0.55, -0.1), "L": (-0.55, 0.3, 0, -30)}), "Cubic", "InOut")
    a.k(0.7, pose(lt=(-360, 0, 0), lt_p=(0, -0.1, 0), ra=REST_R, la=REST_L, feet={"R": (0.58, -0.12), "L": (-0.56, 0.14)}))
    a.m(0.0, "Land").m(0.11, "SFX_Roll").m(0.5, "Footstep").m(0.5, "CancelWindow")
    a.save()

    # ------------------------------------------------------------------ swim
    a = Anim(G, "Swim_Idle", 2.0, loop=True, priority="Idle", airborne=True, notes="Treading water: hands scull "
             "in flat figure-eights, slow egg-beater legs. Stamina drains slowly.")
    a.k(0, pose(lt=(-5, 0, 0), ra=(28, 25, 62, 40), la=(32, -20, -72, 28),
                legs={"RightUpperLeg": (28, 0, 8), "RightLowerLeg": (-65, 0, 0), "RightFoot": (-20, 0, 0),
                      "LeftUpperLeg": (-4, 0, -6), "LeftLowerLeg": (-35, 0, 0), "LeftFoot": (-25, 0, 0)}))
    a.k(1.0, pose(lt=(-3, 0, 0), ra=(32, -20, 72, 28), la=(28, 25, -62, 40),
                  legs={"RightUpperLeg": (-4, 0, 6), "RightLowerLeg": (-35, 0, 0), "RightFoot": (-25, 0, 0),
                        "LeftUpperLeg": (28, 0, -8), "LeftLowerLeg": (-65, 0, 0), "LeftFoot": (-20, 0, 0)}))
    a.close_loop().save()

    a = Anim(G, "Swim_Stroke", 1.2, loop=True, priority="Movement", airborne=True, notes="Front crawl, body "
             "pitched flat (-75). High-elbow recovery (no Euler wrap), breath to the right every cycle. VFX: "
             "splash on each hand entry (0.0 / 0.6).")
    R_arm = [(0.0, (170, 0, 10, 10)), (0.3, (95, 0, 0, 40)), (0.55, (10, 0, 12, 30)), (0.75, (55, 0, 80, 105)),
             (0.95, (135, 0, 40, 45)), (1.2, (170, 0, 10, 10))]

    def arm_at(t):
        t %= 1.2
        for (t0, v0), (t1, v1) in zip(R_arm, R_arm[1:]):
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                return tuple(x + (y - x) * f for x, y in zip(v0, v1))
        return R_arm[0][1]

    for i, t in enumerate((0.0, 0.3, 0.6, 0.9)):
        r = arm_at(t)
        l = arm_at(t + 0.6)
        kick = (14, -22) if i % 2 == 0 else (-10, -6)
        breathe = (40, -45, 0) if t in (0.6,) else (45, 0, 0)
        a.k(t, pose(lt=(-75, 0, 0), lt_p=(0, -0.3, 0), ut=(0, 6 if i % 2 else -6, 0), head=breathe,
                    ra=r, la=(l[0], -l[1], -l[2], l[3]),
                    legs={"RightUpperLeg": (kick[0], 0, 0), "RightLowerLeg": (kick[1], 0, 0),
                          "RightFoot": (-35, 0, 0), "LeftUpperLeg": (-kick[0] * 0.8, 0, 0),
                          "LeftLowerLeg": (-14 - kick[1] * -0.2, 0, 0), "LeftFoot": (-35, 0, 0)}), "Linear")
    a.close_loop("Linear")
    a.m(0.0, "VFX_Splash").m(0.6, "VFX_Splash")
    a.save()

    # ------------------------------------------------------------------ climb / ledge
    a = Anim(G, "Climb", 1.0, loop=True, priority="Movement", airborne=True, notes="Free climb facing the wall "
             "(-Z). Opposite hand and foot reach together. Stamina-based; at 0 stamina switch to Fall.")
    climbA = pose(lt=(-6, 0, 0), lt_p=(0, -0.15, 0), ut=(-4, 0, 0), head_add=(18, 0, 0), ra=(172, 0, 14, 30),
                  la=(118, 0, -16, 85), legs={"RightUpperLeg": (22, 0, 4), "RightLowerLeg": (-45, 0, 0),
                                              "RightFoot": (15, 0, 0), "LeftUpperLeg": (65, 0, -4),
                                              "LeftLowerLeg": (-95, 0, 0), "LeftFoot": (25, 0, 0)})
    a.k(0, climbA)
    a.k(0.25, add(add(blend(climbA, mirror_pose(climbA), 0.5), "LowerTorso", p=(0, 0.12, 0)), "Head", r=(8, 0, 0)))
    a.k(0.5, mirror_pose(climbA))
    a.k(0.75, add(add(blend(climbA, mirror_pose(climbA), 0.5), "LowerTorso", p=(0, 0.12, 0)), "Head", r=(8, 0, 0)))
    a.close_loop()
    a.m(0.0, "SFX_Grip").m(0.5, "SFX_Grip")
    a.save()

    hang = pose(head_add=(12, 0, 0), ra=(172, 0, 16, 18), la=(172, 0, -16, 18),
                legs={"RightUpperLeg": (10, 0, 2), "RightLowerLeg": (-18, 0, 0), "RightFoot": (-20, 0, 0),
                      "LeftUpperLeg": (-4, 0, -2), "LeftLowerLeg": (-28, 0, 0), "LeftFoot": (-25, 0, 0)})
    a = Anim(G, "Ledge_Hang", 2.0, loop=True, priority="Idle", airborne=True, notes="Hanging from a ledge by both "
             "hands, legs dangling with a slow pendulum. Can be kicked off (play Fall).")
    a.k(0, hang)
    a.k(1.0, add(add(hang, "LowerTorso", r=(5, 0, 0)), "RightUpperLeg", r=(-8, 0, 0)))
    a.close_loop().save()

    a = Anim(G, "Shimmy_R", 0.8, loop=True, priority="Movement", airborne=True, notes="Shimmy right along a ledge: "
             "right hand leads, body swings, left hand follows. 0.8 s per 2 studs.")
    a.k(0, hang)
    a.k(0.2, pose(lt=(0, 0, -6), ut=(0, 0, -4), head_add=(12, -10, 0), ra=(166, 0, 42, 22), la=(170, 0, -8, 30),
                  legs={"RightUpperLeg": (6, 0, -8), "RightLowerLeg": (-20, 0, 0), "RightFoot": (-20, 0, 0),
                        "LeftUpperLeg": (-2, 0, -12), "LeftLowerLeg": (-30, 0, 0), "LeftFoot": (-25, 0, 0)}))
    a.k(0.45, pose(lt=(0, 0, 4), ut=(0, 0, 3), head_add=(12, -6, 0), ra=(170, 0, 30, 18), la=(150, 0, 2, 45),
                   legs={"RightUpperLeg": (10, 0, 8), "RightLowerLeg": (-16, 0, 0), "RightFoot": (-20, 0, 0),
                         "LeftUpperLeg": (-4, 0, 6), "LeftLowerLeg": (-26, 0, 0), "LeftFoot": (-25, 0, 0)}))
    a.k(0.62, pose(lt=(0, 0, 2), head_add=(12, 0, 0), ra=(172, 0, 20, 18), la=(170, 0, -14, 20),
                   legs={"RightUpperLeg": (10, 0, 3), "RightLowerLeg": (-18, 0, 0), "RightFoot": (-20, 0, 0),
                         "LeftUpperLeg": (-4, 0, 0), "LeftLowerLeg": (-28, 0, 0), "LeftFoot": (-25, 0, 0)}))
    a.close_loop()
    a.m(0.2, "SFX_Grip").m(0.6, "SFX_Grip")
    a.save()
    b = Anim(G, "Shimmy_L", 0.8, loop=True, priority="Movement", airborne=True, notes="Mirror of Shimmy_R.")
    for t, P, e, d, ok in a.phases:
        b.phases.append((t, mirror_pose(P), e, d, ok))
    b.m(0.2, "SFX_Grip").m(0.6, "SFX_Grip")
    b.save()

    a = Anim(G, "Mantle", 0.75, priority="Action2", airborne=True, notes="Climb up from a ledge hang or a high "
             "ledge: pull, knee onto the edge, press and stand. Game code lifts the HumanoidRootPart 4-5 studs over "
             "0.15-0.55 s.")
    a.k(0, add(hang, "LowerTorso", p=(0, -1.0, 0)), "Cubic", "In")
    a.k(0.22, pose(lt=(-25, 0, 0), lt_p=(0, -0.65, 0), ut=(-15, 0, 0), ra=(55, 0, 30, 115), la=(55, 0, -30, 115),
                   legs={"RightUpperLeg": (95, 0, 4), "RightLowerLeg": (-115, 0, 0), "RightFoot": (10, 0, 0),
                         "LeftUpperLeg": (15, 0, -2), "LeftLowerLeg": (-60, 0, 0), "LeftFoot": (-20, 0, 0)}),
        "Cubic", "InOut")
    a.k(0.45, pose(lt=(-20, 0, 0), lt_p=(0, -0.55, 0), ut=(-12, 0, 0), ra=(-8, 0, 22, 10), la=(-8, 0, -22, 10),
                   feet={"R": (0.55, -0.45), "L": (-0.55, 0.55, 0.55, -30)}), "Cubic", "InOut")
    a.k(0.75, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L, feet={"R": (0.58, -0.12), "L": (-0.56, 0.14)}))
    a.m(0.22, "SFX_Grip").m(0.45, "Footstep").m(0.7, "Footstep")
    a.save()

    a = Anim(G, "Vault", 0.6, priority="Action2", airborne=True, notes="Speed vault over low cover while moving "
             "forward: left hand plants, legs swing through to the right, land running. Keeps momentum.")
    run0 = pose(lt=(-8, 6, 0), lt_p=(0, -0.12, 0), ut=(-6, -12, 0), ra=(-35, 0, 8, 80), la=(45, 0, -8, 95),
                feet={"R": (0.5, -0.55, 0, 10), "L": (-0.5, 0.9, 0.6, -40)})
    a.k(0, run0, "Cubic", "Out")
    a.k(0.14, pose(lt=(-10, -10, -22), lt_p=(0, 0.35, 0), ut=(-12, 5, -8),
                   L=dict(grip=V(-0.9, -0.55, -0.9), seed=(40, 0, -10, 10, (0, 0, 0))), ra=(70, 0, 60, 40),
                   legs={"RightUpperLeg": (62, 0, 55), "RightLowerLeg": (-80, 0, 0), "RightFoot": (0, 0, 0),
                         "LeftUpperLeg": (58, 0, 62), "LeftLowerLeg": (-100, 0, 0), "LeftFoot": (0, 0, 0)}))
    a.k(0.3, pose(lt=(-4, -15, -32), lt_p=(0, 0.55, 0), ut=(-8, 8, -10),
                  L=dict(grip=V(-0.7, -0.6, -0.35), seed=(10, 0, -10, 5, (0, 0, 0))), ra=(80, 0, 75, 30),
                  legs={"RightUpperLeg": (50, 0, 60), "RightLowerLeg": (-30, 0, 0), "RightFoot": (0, 0, 0),
                        "LeftUpperLeg": (45, 0, 66), "LeftLowerLeg": (-45, 0, 0), "LeftFoot": (0, 0, 0)}))
    a.k(0.45, pose(lt=(-10, 4, 0), lt_p=(0, -0.4, 0), ut=(-8, -4, 0), ra=(30, 0, 30, 40), la=(-10, 0, -40, 20),
                   feet={"R": (0.55, -0.3), "L": (-0.55, 0.6, 0.3, -30)}))
    a.k(0.6, run0)
    a.m(0.14, "SFX_HandPlant").m(0.45, "Footstep")
    a.save()

    # ------------------------------------------------------------------ slide / wall-run / grapple / glide
    slide = pose(lt=(36, 6, 0), lt_p=(0, -1.35, 0), ut=(-14, -6, 0), head=(-10, 0, 0), ra=(55, 0, 35, 45),
                 la=(-30, 0, -40, 10), lh=(-30, 0, 0),
                 legs={"RightUpperLeg": (52, 0, 4), "RightLowerLeg": (-8, 0, 0), "RightFoot": (10, 0, 0),
                       "LeftUpperLeg": (42, 0, -14), "LeftLowerLeg": (-150, 0, 0), "LeftFoot": (-10, 0, 0)})
    a = Anim(G, "Slide", 0.6, loop=True, priority="Movement", notes="Momentum slide: lead leg out, trailing leg "
             "tucked, left hand skims the ground. Jump-cancellable at any time. VFX: dust/sparks from the heel.")
    slide = ground_pose(slide, 0.02)
    a.k(0, slide)
    a.k(0.3, add(add(slide, "LowerTorso", p=(0, 0.04, 0)), "UpperTorso", r=(2, 2, 0)))
    a.close_loop()
    a.m(0.0, "VFX_SlideDust")
    a.save()

    a = Anim(G, "Wall_Run_R", 0.5, loop=True, priority="Movement", airborne=True, notes="Wall on the RIGHT. Body "
             "tilts away from the wall, feet run along it, right hand skims the surface. Max 1.5 s, twice per jump.")
    WR = [(0.0, (-8, 6, 0), -0.12, {"R": (0.5, -0.55, 0, 10), "L": (-0.5, 0.9, 0.6, -40)}),
          (0.13, (-9, 4, 0), -0.3, {"R": (0.5, -0.15, 0, 0), "L": (-0.5, 0.7, 1.0, -30)}),
          (0.25, (-8, -6, 0), -0.12, {"R": (0.5, 0.9, 0.6, -40), "L": (-0.5, -0.55, 0, 10)}),
          (0.38, (-9, -4, 0), -0.3, {"R": (0.5, 0.7, 1.0, -30), "L": (-0.5, -0.15, 0, 0)})]
    for t, lt, py, ft in WR:
        ft2 = {s: (v[0] + 0.55, v[1], v[2] + 0.3, v[3], 0) for s, v in ft.items()}
        a.k(t, pose(lt=(lt[0], lt[1], 24), lt_p=(0, py, 0), ut=(-4, -lt[1], -8), head_add=(0, 0, 4),
                    ra=(25, 0, 75, 20), la=(30 if t < 0.2 else -20, 0, -35, 70), feet=ft2), "Linear")
    a.close_loop("Linear")
    a.m(0.0, "Footstep").m(0.25, "Footstep")
    a.save()
    b = Anim(G, "Wall_Run_L", 0.5, loop=True, priority="Movement", airborne=True, notes="Mirror of Wall_Run_R (wall "
             "on the LEFT).")
    for t, P, e, d, ok in a.phases:
        b.phases.append((t, mirror_pose(P), e, d, ok))
    b.m(0.0, "Footstep").m(0.25, "Footstep")
    b.save()

    a = Anim(G, "Wall_Jump", 0.45, priority="Action2", airborne=True, notes="Kick off a wall (from wall-run or "
             "a wall in front): coil, explosive leg drive, quarter turn away, arms swing up. Impulse at Release.")
    a.k(0, pose(lt=(-10, 0, 0), lt_p=(0, -0.3, 0), ut=(-8, 0, 0), ra=(60, 0, 30, 60), la=(60, 0, -30, 60),
                feet={"R": (0.55, -0.6, 0.6, 30), "L": (-0.55, 0.2, 0.3)}), "Cubic", "In")
    a.k(0.1, pose(lt=(12, 25, 0), lt_p=(0, 0.1, 0), ut=(6, 8, 0), ra=(160, 0, 32, 20), la=(150, 0, -32, 25),
                  feet={"R": (0.55, 0.4, 0.1, -40), "L": (-0.55, 0.7, 0.4, -40)}), "Cubic", "Out")
    a.k(0.3, pose(lt=(0, 35, 0), lt_p=(0, 0.1, 0), ut=(0, 5, 0), ra=(120, 0, 55, 30), la=(110, 0, -55, 35),
                  feet={"R": (0.5, -0.3, 0.8, -10), "L": (-0.5, 0.2, 0.55, -25)}))
    a.k(0.45, air[0])
    a.m(0.1, "Release").m(0.1, "SFX_WallKick")
    a.save()

    a = Anim(G, "Grapple_Fire", 0.4, priority="Action", mask="upper", projectile=True, notes="Fire the grapple "
             "(40 studs). Upper body only so it layers over run/jump. The hook projectile spawns at Release from the "
             "right hand.")
    a.k(0, pose(upper=True, ra=REST_R, la=REST_L), "Cubic", "Out")
    a.k(0.1, pose(upper=True, ut=(4, 10, 0), ra=(132, 0, 12, 0), rh=(-10, 0, 0), la=(40, 0, -25, 70)), "Linear")
    a.k(0.16, pose(upper=True, ut=(6, 12, 0), ra=(142, 0, 14, 25), rh=(10, 0, 0), la=(42, 0, -25, 72)), "Cubic", "InOut")
    a.k(0.4, pose(upper=True, ut=(2, 4, 0), ra=(150, 0, 10, 20), la=(60, 0, -20, 60)))
    a.m(0.1, "Release").m(0.1, "SFX_GrappleFire")
    a.save()

    a = Anim(G, "Grapple_Swing", 1.6, loop=True, priority="Movement", airborne=True, notes="Real pendulum swing on "
             "the grapple line, both hands on the rope. Sync playback so 0.0 is the bottom of the forward swing; "
             "swing momentum carries into attacks.")
    hands = dict(ra=(176, 0, -6, 12), la=(166, 0, 10, 32), rh=(0, 0, 0))
    a.k(0, pose(lt=(10, 0, 0), ut=(4, 0, 0), head_add=(8, 0, 0), **hands,
                legs={"RightUpperLeg": (48, 0, 3), "RightLowerLeg": (-14, 0, 0), "RightFoot": (-15, 0, 0),
                      "LeftUpperLeg": (36, 0, -3), "LeftLowerLeg": (-32, 0, 0), "LeftFoot": (-20, 0, 0)}))
    a.k(0.8, pose(lt=(-12, 0, 0), ut=(-4, 0, 0), head_add=(0, 0, 0), **hands,
                  legs={"RightUpperLeg": (-16, 0, 3), "RightLowerLeg": (-55, 0, 0), "RightFoot": (-25, 0, 0),
                        "LeftUpperLeg": (-6, 0, -3), "LeftLowerLeg": (-72, 0, 0), "LeftFoot": (-25, 0, 0)}))
    a.close_loop().save()

    a = Anim(G, "Glide", 1.2, loop=True, priority="Movement", airborne=True, style="Fable", notes="Glide (Wax-"
             "Feather Cloak / Icarus / Moth-Wing Cape). Body flat, arms spread as wings, legs trail; slow banking "
             "wobble. Wind pushes gliders: add LowerTorso Z bank from code if needed.")
    g0 = pose(lt=(-68, 0, 0), ut=(14, 0, 0), head=(48, 0, 0), ra=(-6, -8, 88, 6), la=(-6, 8, -88, 6),
              legs={"RightUpperLeg": (-6, 0, 4), "RightLowerLeg": (-12, 0, 0), "RightFoot": (-40, 0, 0),
                    "LeftUpperLeg": (-10, 0, -4), "LeftLowerLeg": (-22, 0, 0), "LeftFoot": (-40, 0, 0)})
    a.k(0, g0)
    a.k(0.6, add(add(add(g0, "LowerTorso", r=(3, 0, 6)), "RightUpperArm", r=(0, 0, 8)), "LeftUpperArm", r=(0, 0, 4)))
    a.close_loop().save()

    # ------------------------------------------------------------------ sidesteps (0.25 s, 0.12 s i-frames)
    a = Anim(G, "Sidestep_R", 0.25, priority="Action2", dodge=True, airborne=True, notes="Sidestep right: 0.25 s, "
             "15 stamina, i-frames 0.03-0.15 (exactly 0.12 s). A short hop, not a roll. Physics moves the root.")
    a.k(0, pose(lt_p=(0, -0.08, 0), ra=(20, 0, 10, 30), la=(20, 0, -10, 30), feet={"R": (0.58, -0.1), "L": (-0.58, 0.1)}),
        "Cubic", "Out")
    a.k(0.04, pose(lt=(0, 0, -6), lt_p=(0, -0.32, 0), ut=(-6, 0, -4), ra=(20, 0, 30, 35), la=(30, 0, -5, 50),
                   feet={"R": (0.8, -0.1, 0.12), "L": (-0.58, 0.1)}), "Cubic", "Out")
    a.k(0.12, pose(lt=(0, 0, -12), lt_p=(0, -0.25, 0), ut=(-6, 0, -6), ra=(25, 0, 48, 30), la=(35, 0, 15, 55),
                   feet={"R": (1.15, -0.05, 0.25, 0), "L": (-0.95, 0.08, 0.14, -20)}), "Cubic", "In")
    a.k(0.19, pose(lt=(0, 0, -5), lt_p=(0, -0.38, 0), ut=(-6, 0, -2), ra=(22, 0, 30, 35), la=(28, 0, -2, 45),
                   feet={"R": (0.85, -0.05), "L": (-0.45, 0.08, 0.22)}), "Cubic", "InOut")
    a.k(0.25, pose(lt_p=(0, -0.12, 0), ra=(20, 0, 12, 30), la=(20, 0, -10, 30), feet={"R": (0.6, -0.08), "L": (-0.56, 0.1)}))
    a.m(0.03, "IFrameStart").m(0.15, "IFrameEnd").m(0.04, "SFX_Whoosh").m(0.19, "Footstep")
    a.save()
    b = Anim(G, "Sidestep_L", 0.25, priority="Action2", dodge=True, airborne=True, notes="Mirror of Sidestep_R.")
    for t, P, e, d, ok in a.phases:
        b.phases.append((t, mirror_pose(P), e, d, ok))
    for mk in a.markers:
        b.m(mk["t"], mk["name"])
    b.save()

    a = Anim(G, "Sidestep_Back", 0.25, priority="Action2", dodge=True, airborne=True, notes="Back-step: chest "
             "stays over the toes, hands stay up, ready to punish. Same 0.12 s i-frames.")
    a.k(0, pose(lt_p=(0, -0.08, 0), ra=(20, 0, 10, 30), la=(20, 0, -10, 30), feet={"R": (0.58, -0.1), "L": (-0.58, 0.1)}),
        "Cubic", "Out")
    a.k(0.04, pose(lt=(-6, 0, 0), lt_p=(0, -0.32, 0), ut=(-6, 0, 0), ra=(35, 0, 15, 50), la=(35, 0, -15, 50),
                   feet={"R": (0.58, -0.3, 0.1), "L": (-0.58, 0.1)}), "Cubic", "Out")
    a.k(0.12, pose(lt=(-12, 0, 0), lt_p=(0, -0.22, 0), ut=(-8, 0, 0), ra=(45, 0, 20, 55), la=(45, 0, -20, 55),
                   feet={"R": (0.58, -0.75, 0.15, 10), "L": (-0.58, 0.85, 0.2, -25)}), "Cubic", "In")
    a.k(0.19, pose(lt=(-8, 0, 0), lt_p=(0, -0.4, 0), ut=(-6, 0, 0), ra=(35, 0, 15, 50), la=(35, 0, -15, 50),
                   feet={"R": (0.58, -0.35, 0.18), "L": (-0.58, 0.6)}), "Cubic", "InOut")
    a.k(0.25, pose(lt_p=(0, -0.12, 0), ra=(20, 0, 12, 30), la=(20, 0, -10, 30), feet={"R": (0.6, -0.08), "L": (-0.56, 0.12)}))
    a.m(0.03, "IFrameStart").m(0.15, "IFrameEnd").m(0.04, "SFX_Whoosh").m(0.19, "Footstep")
    a.save()

    # ------------------------------------------------------------------ interact / sit / emotes
    a = Anim(G, "Interact_Hold", 5.0, priority="Action", notes="The generic hold-interact (5 s, no prompt). Kneel "
             "and work at something with both hands. Deliberately ordinary: it must look identical whether or not "
             "the object is a secret trigger. Server validates hold time; InteractComplete is cosmetic.")
    kn = dict(lt=(-10, 8, 0), lt_p=(0, -0.85, 0), ut=(-26, -6, 0), head=(-22, 0, 0),
              feet={"R": (0.62, -0.45), "L": (-0.58, 0.55, 0, -40)})
    work = [((55, 0, -12, 45), (52, 0, 12, 48)), ((66, 0, -18, 30), (50, 0, 10, 52)), ((52, 0, -8, 55), (58, 0, 16, 40))]
    a.k(0, pose(lt_p=(0, -0.06, 0), ra=REST_R, la=REST_L), "Cubic", "InOut")
    t = 0.45
    i = 0
    while t < 4.6:
        r, l = work[i % 3]
        a.k(t, pose(ra=r, la=l, rh=(0, 0, -10 if i % 2 else 10), **kn))
        t += 0.55 + 0.08 * (i % 2)
        i += 1
    a.k(5.0, pose(ra=work[0][0], la=work[0][1], **kn))
    a.m(5.0, "InteractComplete").m(0.9, "SFX_Fiddle").m(2.2, "SFX_Fiddle").m(3.5, "SFX_Fiddle")
    a.save()

    a = Anim(G, "Sit", 2.0, loop=True, priority="Idle", grounded=False, notes="Seated on a chair/Seat. Hands on "
             "knees, gentle breathing. Seat.SeatWeld positions the root.")
    sitp = dict(legs={"RightUpperLeg": (90, 0, 4), "RightLowerLeg": (-88, 0, 0), "RightFoot": (-2, 0, 0),
                      "LeftUpperLeg": (90, 0, -4), "LeftLowerLeg": (-88, 0, 0), "LeftFoot": (-2, 0, 0)})
    a.k(0, pose(ut=(-4, 0, 0), ra=(42, 0, -2, 30), la=(42, 0, 2, 30), **sitp))
    a.k(1.0, pose(ut=(-1, 0, 0), ra=(40, 0, -1, 32), la=(40, 0, 1, 32), head_add=(2, 0, 0), **sitp))
    a.close_loop().save()

    a = Anim(G, "Emote_Wave", 2.2, priority="Action", notes="Friendly wave, three beats, slight head tilt.")
    a.k(0, pose(ra=REST_R, la=REST_L), "Cubic", "Out")
    for i, t in enumerate((0.3, 0.6, 0.9, 1.2, 1.5)):
        a.k(t, pose(ut=(0, 6, 3), head_add=(3, 0, -6), ra=(88, 0, 82, 70 if i % 2 else 108), rh=(0, 0, 0), la=REST_L))
    a.k(2.2, pose(ra=REST_R, la=REST_L))
    a.save()

    a = Anim(G, "Emote_Point", 1.6, priority="Action", notes="Point ahead (also the 'over there' gesture). "
             "Right shoulder turns in, arm locks out, hold, release.")
    a.k(0, pose(ra=REST_R, la=REST_L), "Cubic", "Out")
    a.k(0.25, pose(lt=(0, 6, 0), lt_p=(0, -0.05, 0), ut=(-2, 10, 0), head=(0, -12, 0), ra=(92, 0, 4, 2), rh=(10, 0, 0),
                   la=(-5, 0, -6, 12)), "Linear")
    a.k(1.1, pose(lt=(0, 6, 0), lt_p=(0, -0.05, 0), ut=(-2, 10, 0), head=(0, -14, 0), ra=(90, 0, 5, 4), rh=(8, 0, 0),
                  la=(-5, 0, -6, 12)), "Cubic", "InOut")
    a.k(1.6, pose(ra=REST_R, la=REST_L))
    a.save()

    a = Anim(G, "Emote_Bow", 2.2, priority="Action", notes="Formal bow from the waist, right hand to the heart. "
             "Used in Kindle duels before the countdown.")
    a.k(0, pose(ra=REST_R, la=REST_L), "Cubic", "InOut")
    bow = pose(lt=(-8, 0, 0), lt_p=(0, -0.05, 0), ut=(-48, 0, 0), head=(-15, 0, 0), ra=(42, 0, -48, 115),
               la=(4, 0, -4, 6))
    a.k(0.6, bow, "Linear")
    a.k(1.4, add(bow, "UpperTorso", r=(2, 0, 0)), "Cubic", "InOut")
    a.k(2.2, pose(ra=REST_R, la=REST_L))
    a.save()

    a = Anim(G, "Emote_Sit_Ground", 3.0, loop=True, priority="Idle", notes="Sit on the ground (campfires, Kindle): "
             "left leg out, right knee up with the forearm resting on it, leaning back on the left hand.")
    sg = dict(lt=(4, 6, 0), lt_p=(0, -1.42, 0), feet={"R": (0.6, -1.15, 0, 0, 10)},
              legs={"LeftUpperLeg": (84, 0, -6), "LeftLowerLeg": (-6, 0, 0), "LeftFoot": (10, 0, 0)},
              L=dict(grip=V(-1.6, -2.85, 0.9), seed=(-30, 0, -20, 10, (0, 0, 0))))
    a.k(0, pose(ut=(-6, -4, 0), ra=(55, 0, -5, 55), **sg))
    a.k(1.5, pose(ut=(-3, -4, 0), ra=(53, 0, -5, 57), head_add=(3, 0, 0), **sg))
    a.close_loop().save()


if __name__ == "__main__":
    build()
    report()
