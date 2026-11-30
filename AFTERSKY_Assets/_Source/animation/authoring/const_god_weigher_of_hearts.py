"""The Weigher of Hearts (God Tier) - judgment, anti-griefer. Run via const_god_build_all.py."""
from const_god_lib import *

C = "Weigher_Of_Hearts"
G = "God_Tier/" + C


def scales(p, tip=0.0, spread=0.45, lift=0.1):
    """Both forearms forward and out, palms up, like the pans of a balance. tip > 0 = left pan down."""
    p.arm("R", S("R", u=-0.85 + tip * 0.4, o=spread, f=0.1), S("R", f=0.8, o=spread, u=lift + tip))
    p.arm("L", S("L", u=-0.85 - tip * 0.4, o=spread, f=0.1), S("L", f=0.8, o=spread, u=lift - tip))
    return p


def ready(depth=0.1):
    return scales(stand(depth=depth, width=0.15).torso(2, 0, 0).head(0))


def build():
    constellation(C, "The Weigher of Hearts", "God Tier", "Judge of the Dead",
                  "Ritual symmetry. Feet square, spine straight, both forearms held forward like the pans of a "
                  "balance, and every motion mirrored or deliberately unbalanced. Slow, measured, ceremonial; his "
                  "releases are verdicts: a level snap of both arms and a dead stop. White-gold light with black-"
                  "glass highlights; scales and feathers.", G,
                  "Bare hands (`none`); `staff` only for Jackal Guard (the jackal-headed sceptre he conjures to "
                  "strike the ground).")
    R = ready()

    A = Anim(C + "_Style_Stance", 4.0, "none", "upper", "Action2", loop=True, group=G, kind="Stance", const=C)
    lv = scales(Pose().torso(2, 0, 0).head(0))
    lt = scales(Pose().torso(2, 0, 3).head(0, 0, 5), tip=0.22)
    rt = scales(Pose().torso(2, 0, -3).head(0, 0, -5), tip=-0.22)
    stance_loop(A, [lv, lt, lv, rt])
    A.spec("Upper-body overlay: the arms are a balance that slowly tips left, levels, tips right, levels; the head "
           "tilts toward the lower pan.", vfx="Faint gold feather drifting above the right palm, a dark heart "
           "shape over the left.", timing="4.0 s loop at Action2; fade out under Action-priority powers.")
    A.write()

    A = Anim(C + "_Style_Flourish", 1.5, "none", group=G, kind="Flourish", const=C)
    coil = scales(stand(depth=0.15, width=0.15).torso(2, 0, 8).head(-6, 0, 14), tip=0.45, spread=0.55)
    strike = scales(stand(depth=0.3, width=0.25).torso(4, 0, 0).head(2), tip=0.0, spread=1.0, lift=0.25)
    T = beat(A, 0.9, R, coil, strike, build=0.6, hitstop=0.14)
    A.mark(T, "VFX_ScalesLevel").mark(T, "SFX_Gong")
    A.spec("Flourish and Realign-in. The balance tips heavily to the left while he studies the low pan, then "
           "snaps perfectly level and wide: the verdict.", vfx="Ghost scales between the hands.",
           sfx="Creak of the beam, then a low gong.")
    A.write()

    A = Anim(C + "_The_Scales", 1.1, "none", group=G, const=C)
    coil = stand(depth=0.2, width=0.15, stride=0.3).torso(4, 10, 0).head(0, -10)
    coil.reach("R", (0.4, 0.4, -0.7), pole=(1, -0.6, 0.4)).reach("L", (-0.5, 0.2, -1.2), pole=(-1, -0.5, 0.3))
    strike = stand(depth=0.3, width=0.15, stride=0.45).torso(-4, -12, 0).head(0, 12)
    strike.arm("R", D(f=1, u=0.12, r=0.08), D(f=1, u=0.12), world=True)
    strike.reach("L", (-0.2, 0.35, -0.85), pole=(-1, -0.4, 0.2))
    T = beat(A, 0.45, R, coil, strike, build=0.6, hitstop=0.1)
    A.mark(T, "Release").mark(T, "VFX_LinkChain").mark(T, "SFX_ScaleChime")
    A.spec("Link. The right palm is thrust at the target while the left hand presses flat to his own chest: the "
           "two hearts are chained for 5 s and all damage is split.",
           tell="0.45 s: right arm pulled in, then the open palm aims at you. While linked, a gold chain joins your "
                "chest to his. If you are healthier than him, keep attacking him: the link burns him with his own "
                "share.",
           vfx="Gold chain between the two chests; each hit sends a pulse along it.", sfx="Bright chime, then a heartbeat pair.")
    A.write()

    A = Anim(C + "_Feather", 0.5, "none", group=G, const=C)
    coil = stand(depth=0.3, lean=6, width=0.1).torso(-6, 0, 0).head(4)
    coil.arm("R", S("R", u=-0.8, o=0.35, f=-0.4), S("R", u=-0.6, o=0.5, f=-0.5))
    coil.arm("L", S("L", u=-0.8, o=0.35, f=-0.4), S("L", u=-0.6, o=0.5, f=-0.5))
    strike = Pose().root(y=0.25, rx=-18).legs(rlift=0.3, llift=0.45, rtoe=40, ltoe=45, r=(0.5, 0.2), l=(-0.5, 0.45))
    strike.torso(-8, 0, 0).head(16)
    strike.arm("R", S("R", u=-0.2, o=0.8, f=-0.6), S("R", u=0.0, o=0.85, f=-0.5))
    strike.arm("L", S("L", u=-0.2, o=0.8, f=-0.6), S("L", u=0.0, o=0.85, f=-0.5))
    T = beat(A, 0.12, R, coil, strike, build=0.6, hitstop=0.06, snap=0.04)
    A.mark(T, "Release").mark(T, "VFX_FeatherBurst").mark(T, "SFX_FeatherWhoosh")
    A.spec("Featherlight dash (3 charges; gameplay applies the impulse at Release). Light on the toes, arms swept "
           "back like folded wings. Cancels fall damage.",
           timing="0.5 s; impulse at 0.12 s. No i-frames: it is mobility, not a dodge.",
           tell="A puff of gold feathers marks each dash; count them: after three, he has no dash left.",
           vfx="Feather burst at start, a feather trail along the dash.", sfx="Soft whoosh, no footstep on landing.")
    A.write()

    A = Anim(C + "_Embalm", 1.1, "none", group=G, const=C)
    wa = stand(depth=0.2, width=0.15).torso(0, 6, 0).head(0)
    wa.reach("R", (0.4, 0.8, -1.1), pole=(1, -0.5, 0.2)).reach("L", (-0.3, -0.1, -1.1), pole=(-1, -0.5, 0.2))
    wb = stand(depth=0.25, width=0.15).torso(0, -6, 0).head(0)
    wb.reach("R", (0.3, -0.1, -1.1), pole=(1, -0.5, 0.2)).reach("L", (-0.4, 0.8, -1.1), pole=(-1, -0.5, 0.2))
    strike = stand(depth=0.35, width=0.15, stride=0.45).torso(-10, 0, 0).head(4)
    strike.arm("R", D(f=1, u=0.05, r=0.05), D(f=1, u=0.05), world=True)
    strike.arm("L", D(f=1, u=0.05, r=-0.05), D(f=1, u=0.05), world=True)
    A.key(0, R).key(0.15, wa).key(0.3, wb).key(0.44, wa, "Linear", "In").key(0.5, strike, "Linear", "In")
    A.key(0.6, strike, "Cubic", "Out").key(0.82, lerp_pose(strike, R, 0.5)).key(1.1, R)
    A.mark(0.15, "VFX_BandageWind").mark(0.5, "Release").mark(0.5, "SFX_ClothSnap")
    A.timing = "1.1 s. Hands wind around each other 0.15-0.44 s, both palms thrust at 0.50 s, recover to 1.1 s."
    A.spec("Winds the bandages between his circling hands, then throws them with both palms. The target is slowed, "
           "then rooted.",
           tell="0.5 s of circling hands spinning bandage strips; the thrust aims both palms at the target. The wrap "
                "slows before it roots, so use the slow phase to break line or cleanse.",
           vfx="Linen strips with gold hieroglyph edges; root = a mummy wrap around the legs.",
           sfx="Cloth rustle loop, then a hard cloth snap.")
    A.write()

    A = Anim(C + "_Jackal_Guard", 1.2, "staff", group=G, const=C)
    R2 = ready()
    R2.arm("R", S("R", u=-0.95, o=0.25, f=0.25), S("R", f=1, u=0.45, o=0.05), D(u=1), prop_world=True)
    coil = stand(depth=0.05, width=0.15).torso(6, 0, 0).head(10)
    coil.legs(rtoe=10, ltoe=10, rlift=0.06, llift=0.06)
    coil.arm("R", S("R", u=0.85, o=0.25, f=0.3), S("R", u=1, o=0.1, f=0.2), D(u=1), prop_world=True)
    coil.arm("L", S("L", u=0.6, o=0.75, f=0.2), S("L", u=0.75, o=0.6, f=0.3))
    strike = stand(depth=0.45, lean=12, width=0.2, stride=0.35).torso(-10, 0, 0).head(-4)
    strike.arm("R", S("R", f=0.75, u=-0.55, o=0.05), S("R", f=1, u=0.15), D(u=1, f=0.1), prop_world=True)
    strike.arm("L", S("L", u=-0.6, o=0.75, f=0.1), S("L", u=-0.3, o=0.8, f=0.4))
    T = beat(A, 0.5, R2, coil, strike, build=0.6, hitstop=0.12)
    A.mark(T, "Release").mark(T, "VFX_JackalsRise").mark(T, "SFX_SceptreStrike")
    A.spec("Raises the jackal-headed sceptre overhead and drives its butt into the ground; two jackals rise from the "
           "sand at that point and guard it.",
           tell="Sceptre held high for 0.5 s; the guarded point is where the sceptre lands. The jackals only guard "
                "that point: fight somewhere else.",
           vfx="Black-glass jackals with gold eyes rising from a sand swirl; guard radius ring on the ground.",
           sfx="Sceptre thud, two growls.")
    A.write()

    A = Anim(C + "_Ult_The_Weighing", 1.4, "none", group=G, kind="Ultimate", ability="The Weighing", const=C)
    coil = scales(Pose().root(y=0.15).legs(rlift=0.18, llift=0.18, rtoe=28, ltoe=28).torso(6, 0, 0).head(10),
                  spread=1.0, lift=0.3)
    coil2 = scales(Pose().root(y=0.22).legs(rlift=0.24, llift=0.24, rtoe=34, ltoe=34).torso(8, 0, 0).head(12),
                   spread=1.0, lift=0.4)
    strike = stand(depth=0.75, lean=10, width=0.4).torso(-12, 0, 0).head(-14)
    strike.arm("R", S("R", u=-0.9, o=0.55, f=0.2), S("R", u=-0.95, o=0.5, f=0.25))
    strike.arm("L", S("L", u=-0.9, o=0.55, f=0.2), S("L", u=-0.95, o=0.5, f=0.25))
    T = beat(A, 0.9, R, coil, strike, coil2=coil2, build=0.5, hitstop=0.16, t_settle=1.18)
    A.mark(0.0, "VFX_AreaDarkens").mark(T, "Release").mark(T, "HitStart").mark(T + 0.16, "HitEnd")
    A.mark(T, "SFX_Verdict")
    A.spec("Ultimate. He rises onto his toes with the balance spread wide and level as the 30-stud area darkens, "
           "holds, then slams both palms down: the verdict lands on every enemy inside.",
           tell="0.9 s: darkness spreads to the 30-stud edge from 0.0 s and every enemy's heart-weight appears over "
                "their head. Play fair and it barely touches you (light hearts are only knocked down); heavy hearts "
                "should leave the ring before the palms come down.",
           vfx="Area dims to near-black with a white-gold ring edge; scales over each enemy, heavy ones tip and a "
               "pillar of gold light strikes them; light ones get a feather-puff knockdown. No blood.",
           sfx="Silence-drop through the hold, then a deep gong and a rush of wind.",
           cam="Caster: slow crane-up during the hold; everyone in the area: 0.2 s desaturate on the verdict.")
    A.write()
