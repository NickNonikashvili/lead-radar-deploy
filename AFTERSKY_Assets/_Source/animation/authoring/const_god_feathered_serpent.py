"""The Feathered Serpent (God Tier) - wind, time and the dawn. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Feathered_Serpent"
G = "God_Tier/" + C


def wings(p, r_up=0.0, l_up=0.0, back=0.0):
    """Arms low and out like resting wings; r_up / l_up raise each shoulder, the forearm lags behind (wave)."""
    p.arm("R", S("R", u=-0.85 + r_up, o=0.5, f=0.1 - back), S("R", u=-0.5 - r_up * 0.6, o=0.6, f=0.55 - back))
    p.arm("L", S("L", u=-0.85 + l_up, o=0.5, f=0.1 - back), S("L", u=-0.5 - l_up * 0.6, o=0.6, f=0.55 - back))
    return p


def ready():
    return wings(stand(depth=0.15, width=0.15).torso(2, 0, 0).head(2))


def build():
    constellation(C, "The Feathered Serpent", "God Tier", "Wind and Morning Star",
                  "Wind made into a body. The arms are wings with a wave always travelling through them (shoulder "
                  "leads, elbow follows, wrist last), the spine undulates, the head rides level. Before each power "
                  "the wind stills: a held, perfectly calm pose, then the gust. Dawn white-gold light, turquoise and "
                  "jade feathers.", G, "Bare hands (`none`).")
    R = ready()

    A = Anim(C + "_Style_Stance", 3.6, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    seq = [(0.0, 0.0, 0), (0.3, 0.0, 4), (0.15, 0.25, 0), (0.0, 0.3, -4)]
    ps = [wings(Pose().torso(2, ry * 0.8, ry * 0.5).head(2, -ry * 0.6), r_up=ru, l_up=lu) for ru, lu, ry in seq]
    stance_loop(A, ps)
    A.spec("Upper-body overlay: a slow wave runs out through one wing-arm and then the other; the spine sways with "
           "it and the head stays level.", vfx="Small feather wisps peel off the forearms; warm wind ribbons.",
           timing="3.6 s loop at Action2; fade out under Action-priority powers. Morning Star (passive) has no "
                  "animation; at dawn and dusk a sunrise-gold rim light on him signals it (VFX).")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = Pose().root(y=0.1).legs(rlift=0.12, llift=0.12, rtoe=24, ltoe=24).torso(8, 0, 0).head(16)
    coil.arm("R", S("R", u=1, o=0.6, f=0.1), S("R", u=0.6, o=0.85, f=0.1))
    coil.arm("L", S("L", u=1, o=0.6, f=0.1), S("L", u=0.6, o=0.85, f=0.1))
    strike = stand(depth=0.55, lean=16, width=0.3).torso(-14, 0, 0).head(16)
    strike.arm("R", S("R", u=-0.45, o=0.65, f=-0.6), S("R", u=-0.25, o=0.6, f=-0.75))
    strike.arm("L", S("L", u=-0.45, o=0.65, f=-0.6), S("L", u=-0.25, o=0.6, f=-0.75))
    T = beat(A, 0.9, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "VFX_Gust").mark(T, "SFX_WindBurst")
    A.spec("Flourish and Realign-in. Wings rise to a high V on tiptoe and the wind goes still, then one great "
           "downbeat into a crouch.", vfx="Feather burst and dust ring on the downbeat.", sfx="Held breath, gust.")
    A.write()

    A = Anim(C + "_Wind_Serpent", 1.2, "none", group=G, const=C)
    wa = stand(depth=0.25, width=0.2, stride=0.3).torso(-2, 12, 0).head(0, -10)
    wa.reach("R", (0.5, 1.0, -1.1), pole=(1, -0.5, 0.2)).reach("L", (-0.3, -0.2, -1.1), pole=(-1, -0.5, 0.2))
    wb = stand(depth=0.3, width=0.2, stride=0.3).torso(-2, -12, 0).head(0, 10)
    wb.reach("R", (0.3, -0.2, -1.1), pole=(1, -0.5, 0.2)).reach("L", (-0.5, 1.0, -1.1), pole=(-1, -0.5, 0.2))
    strike = stand(depth=0.4, lean=12, width=0.2, stride=0.55).torso(-12, 15, 0).head(6, -14)
    strike.arm("R", D(f=1, u=0.15, r=0.1), D(f=1, u=0.2), world=True)
    strike.arm("L", D(f=1, u=-0.05, r=-0.1), D(f=1, u=0.0), world=True)
    A.key(0, R).key(0.18, wa).key(0.32, wb).key(0.44, wa, "Linear", "In").key(0.5, strike, "Linear", "In")
    A.key(0.6, strike, "Cubic", "Out").key(0.85, lerp_pose(strike, R, 0.5)).key(1.2, R)
    A.mark(0.18, "VFX_WindCoils").mark(0.5, "Release").mark(0.5, "SFX_TornadoLaunch")
    A.timing = "1.2 s. Hands circle each other 0.18-0.44 s winding the tornado, corkscrew thrust at 0.50 s."
    A.spec("Winds the air between circling hands, then thrusts both arms forward in a corkscrew: a serpent-shaped "
           "tornado travels forward lifting enemies.",
           tell="0.5 s of circling hands with a visible spinning coil between them; the tornado travels straight "
                "ahead along his thrust. Step sideways; it is slow enough to outwalk at an angle.",
           vfx="Turquoise-and-white tornado with a feathered serpent head; debris and dust lifted.",
           sfx="Rising wind spiral, roar as it launches.")
    A.write()

    A = Anim(C + "_Feathered_Flight", 1.0, "none", group=G, const=C)
    coil = stand(depth=0.55, lean=18, width=0.2).torso(-14, 0, 0).head(16)
    coil.arm("R", S("R", f=-0.7, u=-0.6, o=0.4), S("R", f=-0.75, u=-0.4, o=0.5))
    coil.arm("L", S("L", f=-0.7, u=-0.6, o=0.4), S("L", f=-0.75, u=-0.4, o=0.5))
    strike = Pose().root(y=0.6, rx=-12).legs(rlift=0.7, llift=0.6, rtoe=40, ltoe=40, r=(0.5, 0.3), l=(-0.5, 0.2))
    strike.torso(-6, 0, 0).head(14)
    strike.arm("R", S("R", u=0.7, o=1, f=0.0), S("R", u=0.5, o=1, f=0.1))
    strike.arm("L", S("L", u=0.7, o=1, f=0.0), S("L", u=0.5, o=1, f=0.1))
    T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_BecomeSerpent").mark(T, "SFX_Wingbeat")
    A.spec("Crouches with wings swept back, then leaps with a huge upbeat; at the top of the leap he becomes the "
           "feathered serpent for 4 s (model swap at Release; this track recovers to idle for the return).",
           tell="0.45 s crouch; the serpent's flight path winds, so lead it with projectiles at the turns.",
           vfx="Feather burst into the serpent form; winding trail.", sfx="Big wingbeat, wind whistle.")
    A.write()

    A = Anim(C + "_The_Calendar", 1.0, "none", group=G, const=C)
    coil = wings(stand(depth=0.15, width=0.15).torso(4, 0, 0).head(8), l_up=0.0)
    coil.arm("R", S("R", f=0.8, u=0.45, o=0.45), S("R", f=0.7, u=0.7, o=0.3))
    coil.reach("L", (-0.2, 0.25, -0.85), pole=(-1, -0.6, 0.5))
    strike = stand(depth=0.3, width=0.15).torso(-6, 0, 0).head(-6)
    strike.reach("R", (0.12, 0.35, -0.85), pole=(1, -0.6, 0.5)).reach("L", (-0.05, 0.4, -1.0), pole=(-1, -0.6, 0.5))
    T = beat(A, 0.42, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_CalendarWheel").mark(T, "SFX_StoneClick")
    A.spec("Raises an open hand to the sun, then closes it and presses it to his chest under his other palm: this "
           "moment is marked. 5 s later all his cooldowns snap back to how they were.",
           tell="A stone calendar wheel turns above his head for the 5 s; when it completes, expect his big "
                "abilities again. Pressure him inside the 5 s.",
           vfx="Gold-and-jade calendar wheel rotating overhead; snap-back flash at 5 s.",
           sfx="Stone click on mark, grinding tick for 5 s, heavy clunk on snap-back.")
    A.write()

    A = Anim(C + "_Obsidian_Rain", 1.2, "none", group=G, const=C)
    coil = stand(depth=0.5, lean=14, width=0.2).torso(-14, 0, 0).head(-4)
    coil.arm("R", S("R", f=0.6, u=-0.8, o=-0.05), S("R", f=0.5, u=-0.8, o=-0.15))
    coil.arm("L", S("L", f=0.6, u=-0.8, o=-0.05), S("L", f=0.5, u=-0.8, o=-0.15))
    strike = Pose().root(y=0.08).legs(rlift=0.1, llift=0.1, rtoe=22, ltoe=22).torso(10, 0, 0).head(22)
    strike.arm("R", S("R", u=1, f=0.3, o=0.35), S("R", u=1, f=0.35, o=0.4))
    strike.arm("L", S("L", u=1, f=0.3, o=0.35), S("L", u=1, f=0.35, o=0.4))
    T = beat(A, 0.5, R, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_ShardsUp").mark(T + 0.1, "VFX_ShardShadows").mark(T, "SFX_GlassFling")
    A.spec("Scoops low with both hands and flings them to the sky: black-glass shards go up and come down on the "
           "chosen area.",
           tell="Shard shadows appear on the target area 0.1 s after the fling and grow for ~0.6 s before the "
                "shards land. Leave the shadowed area.",
           vfx="Glittering obsidian shards with dawn-gold glints; shadow speckle on the ground.",
           sfx="Glass chime going up, a hail of tinkling impacts.")
    A.write()

    A = Anim(C + "_Ult_The_Return", 1.4, "none", group=G, kind="Ultimate", ability="The Return", const=C)
    coil = kneel("R", lean=12).torso(-16, 0, 0).head(-22)
    coil.reach("R", L_SHOULDER, pole=(1, -0.8, 0.3)).reach("L", R_SHOULDER, pole=(-1, -0.8, 0.3))
    coil2 = kneel("R", lean=16).torso(-22, 0, 0).head(-28)
    coil2.reach("R", (-1.0, 0.65, -0.6), pole=(1, -0.8, 0.3)).reach("L", (1.0, 0.65, -0.6), pole=(-1, -0.8, 0.3))
    strike = Pose().root(y=0.0).legs(r=(0.65, 0.0), l=(-0.65, 0.0), rtoe=10, ltoe=10).torso(12, 0, 0).head(20)
    strike.arm("R", S("R", u=0.6, o=1, f=0.1), S("R", u=0.75, o=0.9, f=0.15))
    strike.arm("L", S("L", u=0.6, o=1, f=0.1), S("L", u=0.75, o=0.9, f=0.15))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.15, t_settle=1.17)
    A.mark(0.0, "VFX_DawnGlow").mark(T, "Release").mark(T, "VFX_MorningStar").mark(T, "SFX_DawnChord")
    A.spec("Ultimate. Kneels with his arms folded across his chest and head bowed while the light behind him "
           "grows like a dawn, holds, then rises in one snap with his wings flung wide: the return. For 8 s he "
           "can't be knocked back and every ability fires twice.",
           tell="0.9 s kneel with a sunrise glow behind him; afterwards a morning star burns over his head for 8 s. "
                "Every ability is doubled: back off and bait casts rather than trading into them.",
           vfx="Sunrise glow, then a bright morning star above him; doubled casts leave a ghost-echo of each.",
           sfx="Low hum rising to a bright major chord on release.",
           cam="Caster: slow push-in from below during the kneel, flare on release.")
    A.write()
