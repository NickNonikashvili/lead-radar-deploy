"""AFTERSKY ranged / casting movesets -> Animations/Data/Weapons/<Type>/*.json

Bow, Crossbow, Pistol (single + dual), Musket/Blunderbuss, Caster (lantern / tome).
Ranged "lights" are quick shots (projectiles have travel time and drop - GDD 14.4), "heavies" are aimed or
braced shots with a feintable windup, every shot carries a Release marker (spawn the projectile there).
Shots are upper-masked where you can fire while moving.
"""
from core_weapons_lib import *

UP = dict(mask="upper")
REST = dict(ra=(0, 0, 5, 10), la=(0, 0, -5, 10))


def H(hl, al, seed=None):
    return dict(hl=hl, al=al, seed=seed)


def RS(dir, ext=0.9, aim=None, seed=None, wrist=True, edge=None):
    d = dict(dir=dir, ext=ext, seed=seed)
    if aim is not None:
        d["aim"] = aim
    if edge is not None:
        d["edge"] = edge
    if not wrist:
        d["wrist"] = False
    return d


# ================================================================================================ BOW
def bow():
    w = WeaponSet("Bow", "Bow", "bow", "medium",
                  stance=dict(lt=(0, -8, 0), lt_p=(0, -0.22, 0), ut=(-2, -6, 0),
                              feet={"R": (0.65, 0.2), "L": (-0.55, -0.25)}, front="L"),
                  guard_R=RS((0.1, -1, 0.2), 0.85, seed=(10, 0, 10, 40, (0, 0, 0))),
                  guard_L=RS((-0.15, -1, -0.35), 0.95, edge=(0, 1, 0.1), seed=(15, 0, -8, 15, (0, 0, 0))))

    def drawn(draw, yaw=-72, pitch=0.05, lean=0.0, crouch=0.0, upper=True, airborne=False, release=0.0):
        """Archer pose: body side-on, bow arm pointed at the target, string hand `draw` (0..1) of the way from
        the bow to the anchor in front of the jaw (R15 shoulders are wide, so the anchor sits forward)."""
        ut = (-2 + lean, yaw, 0)
        L = RS((0.14, pitch, -1), 1.0, edge=(0, 1, 0.05), seed=(90, 0, -10, 5, (-70, 0, 0)))
        head = (pitch * 25 - lean, -yaw * 0.85, 0)
        base = dict(lt=(0, 0, 0), lt_p=(0, -0.22 - crouch, 0), ut=ut, L=L, ra=(30, 0, 10, 80), head=head)
        if not upper:
            base["lt"], base["ut"] = (0, yaw * 0.5, 0), (-2 + lean, yaw * 0.5, 0)
        if airborne:
            base["feet"] = {"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}
            base["lt_p"] = (0, 0.1, 0)
        P0 = w.P(upper=upper, **base)
        W0 = fk(P0)
        g, a, _ = weapon_frame(W0, "L")
        Ru, tu = W0["UpperTorso"]
        anchor = Ru @ np.array((0.25, 1.2, -0.65)) + tu
        start = g + (anchor - g) * 0.55
        tgt = start + (anchor - start) * min(draw, 1.0) + (anchor - g) * 0.05 * max(0.0, draw - 1.0) * 4
        tgt = tgt + Ru @ np.array((0.25, 0.2, 0.35)) * release
        base["R"] = dict(grip=tgt, seed=(70, -30, -20, 120, (0, 0, 0)))
        base.pop("ra")
        return w.P(upper=upper, **base)

    a = w.anim("Stance_Idle", 2.0, loop=True, priority="Action", mask="upper", notes="Bow at rest: held low in the "
               "left hand, string hand loose by the quiver. Breathing sway.")
    i0 = w.P(upper=True)
    a.k(0, i0).k(1.0, add(i0, "UpperTorso", r=(2, 0, 0))).close_loop().save()

    def shot(name, t_draw, t_rel, length, draw=0.75, notes="", combo=True, **kw):
        a = w.anim(name, length, priority="Action", mask="upper", projectile=True, damaging=True, notes=notes)
        a.k(0, w.P(upper=True), "Cubic", "Out")
        a.k(t_draw * 0.6, drawn(0.25, **kw), "Cubic", "InOut")
        a.k(t_draw, drawn(draw, **kw), "Cubic", "In")
        a.k(t_rel, drawn(draw + 0.05, **kw), "Linear")
        a.k(t_rel + 0.06, drawn(draw + 0.2, release=1.0, **kw), "Cubic", "Out")
        a.k(length, w.P(upper=True))
        a.m(t_rel, "Release").m(t_rel, "SFX_BowRelease").m(t_draw * 0.6, "SFX_BowDraw")
        a.m(t_rel, "HitStart").m(t_rel + 0.02, "HitEnd")
        if combo:
            a.m(t_rel + 0.12, "ComboWindow")
        a.m(round(t_rel + (length - t_rel) * 0.6, 3), "CancelWindow")
        return a

    shot("Light_1", 0.16, 0.2, 0.55, notes="Snap shot: half draw, release at 0.2 s. Light arrow, short range.").save()
    shot("Light_2", 0.16, 0.2, 0.55, lean=-4, yaw=-55, notes="Second snap shot, body turned further.").save()
    shot("Light_3", 0.16, 0.2, 0.56, crouch=0.15, pitch=0.12, notes="Third shot, slightly lofted for drop.").save()
    shot("Light_4", 0.16, 0.2, 0.62, draw=0.95, combo=False, notes="Chain finisher: fuller, harder draw.").save()
    a = shot("Heavy", 0.48, 0.55, 1.0, draw=1.0, combo=False, notes="Aimed full-draw shot. Telegraph 0.48 s; "
             "feint = lower the bow before FeintWindowEnd (60% of the draw). Steady Aim / One Shot apply.")
    a.m(0.288, "FeintWindowEnd")
    a.save()
    a = w.anim("Heavy_Charged", 1.6, mask="upper", projectile=True, damaging=True, notes="Charged power shot: "
               "draw to full by 0.45 s, ChargeHold (code freezes until release), ChargeFull at 1.0 s; the string "
               "trembles. Piercing arrow at Release.")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    a.k(0.45, drawn(1.0), "Cubic", "InOut")
    a.k(0.7, drawn(1.02, lean=-1), "Cubic", "InOut")
    a.k(1.0, drawn(1.05, lean=1), "Linear")
    a.k(1.06, drawn(1.2, release=1.0), "Cubic", "Out")
    a.k(1.6, w.P(upper=True))
    a.m(0.45, "ChargeHold").m(0.6, "FeintWindowEnd").m(1.0, "ChargeFull").m(1.0, "VFX_ChargeFlash")
    a.m(1.02, "Release").m(1.02, "HitStart").m(1.04, "HitEnd").m(1.02, "SFX_BowRelease").m(1.35, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.55, projectile=True, damaging=True, airborne=True, notes="Air shot: tucked, "
               "firing downward. Showboat/Ranger airborne bonuses.")
    a.k(0, drawn(0.2, upper=False, airborne=True, pitch=-0.5), "Cubic", "Out")
    a.k(0.16, drawn(0.8, upper=False, airborne=True, pitch=-0.6), "Cubic", "In")
    a.k(0.2, drawn(0.85, upper=False, airborne=True, pitch=-0.6), "Linear")
    a.k(0.26, drawn(1.0, upper=False, airborne=True, pitch=-0.6, release=1.0), "Cubic", "Out")
    a.k(0.55, drawn(0.3, upper=False, airborne=True, pitch=-0.3))
    a.m(0.2, "Release").m(0.2, "HitStart").m(0.22, "HitEnd").m(0.2, "SFX_BowRelease")
    a.save()
    a = w.anim("Plunge", 0.9, projectile=True, damaging=True, airborne=True, notes="Plunging volley (Hawk Dive "
               "base): dive aiming straight down, loose at Release, hold the dive (ChargeHold) until landing, "
               "then a crouched landing with the landing stomp hitbox.")
    a.k(0, drawn(0.3, upper=False, airborne=True, pitch=-0.6), "Cubic", "Out")
    a.k(0.18, drawn(0.95, upper=False, airborne=True, pitch=-1.6, lean=-10), "Linear")
    a.k(0.24, drawn(1.05, upper=False, airborne=True, pitch=-1.6, lean=-10, release=1.0), "Linear")
    a.k(0.4, drawn(0.4, upper=False, airborne=True, pitch=-1.0, lean=-8), "Cubic", "InOut")
    a.k(0.48, w.P(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-15, 0, 0), feet={"R": (0.7, -0.3), "L": (-0.6, 0.5, 0, -35)}),
        "Cubic", "InOut")
    a.k(0.9, w.P())
    a.m(0.2, "Release").m(0.25, "ChargeHold").m(0.46, "Land").m(0.46, "HitStart").m(0.55, "HitEnd").m(0.46, "Impact")
    a.save()
    back = RS((-0.3, 0.9, 0.4), 0.8, seed=(150, 0, -10, 70, (0, 0, 0)))
    a = w.anim("Draw", 0.5, mask="upper", notes="Bow from the back (left hand over the left shoulder).")
    a.k(0, pose(upper=True, **REST), "Cubic", "Out")
    a.k(0.18, w.P(upper=True, L=back, R=None, ra=(10, 0, 10, 30)), "Cubic", "InOut")
    a.k(0.5, w.P(upper=True))
    a.m(0, "PropDetach").m(0.18, "PropAttach").m(0.18, "SFX_Draw")
    a.save()
    a = w.anim("Sheathe", 0.55, mask="upper", notes="Bow onto the back.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    a.k(0.38, w.P(upper=True, L=back, R=None, ra=(10, 0, 10, 30)), "Cubic", "InOut")
    a.k(0.55, pose(upper=True, **REST))
    a.m(0.38, "PropDetach")
    a.save()
    a = w.anim("Special_FullDraw_Hold", 1.0, loop=True, mask="upper", notes="Weapon special (part 1): hold at "
               "full draw indefinitely (stamina drain). Tiny tremble. Play Special_FullDraw_Release on button-up.")
    a.k(0, drawn(1.0)).k(0.5, drawn(1.03, lean=0.6)).close_loop().save()
    a = w.anim("Special_FullDraw_Release", 0.5, mask="upper", projectile=True, damaging=True, notes="Weapon "
               "special (part 2): release from the full-draw hold. Release at 0.02 s - instant on button-up.")
    a.k(0, drawn(1.0), "Linear")
    a.k(0.06, drawn(1.2, release=1.0), "Cubic", "Out")
    a.k(0.5, w.P(upper=True))
    a.m(0.02, "Release").m(0.02, "HitStart").m(0.04, "HitEnd").m(0.02, "SFX_BowRelease").m(0.3, "CancelWindow")
    a.save()
    return w


# ===================================================================================== LONG GUNS (shared)
def long_gun(folder, prefix, prop, two_hand, notes):
    w = WeaponSet(folder, prefix, prop, "medium",
                  stance=dict(lt=(-2, -10, 0), lt_p=(0, -0.3, 0), ut=(-4, -12, 0),
                              feet={"R": (0.62, 0.35, 0, -10), "L": (-0.55, -0.4)}, front="L"),
                  guard_R=H((0.1, -0.35, -0.45), (-0.25, -0.35, -1.0)), two_hand=two_hand)
    return w


def gun_shots(w, aim_hl, hip_hl, recoil=12, kind="crossbow"):
    """Common long-gun shot builder."""
    def aimed(pitch=0.0, recoil_amt=0.0, crouch=0.0, yaw=-20, upper=True, airborne=False):
        kw = dict(ut=(-4 + recoil_amt, yaw, 0), head=(-6 + recoil_amt * 0.5, 14, 0),
                  R=H(aim_hl, (0.0, pitch + recoil_amt * 0.03, -1.0)), lt_p=(0, -0.3 - crouch, 0), lt=(0, -6, 0))
        if airborne:
            kw["feet"] = {"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}
            kw["lt_p"] = (0, 0.1, 0)
            upper = False
        return w.P(upper=upper, **kw)

    def shot(name, t_up, t_rel, length, hip=False, notes="", combo=True, crouch=0.0, rec=recoil, mask="upper"):
        a = w.anim(name, length, mask=mask, projectile=True, damaging=True, notes=notes)
        up = mask == "upper"
        a.k(0, w.P(upper=up), "Cubic", "Out")
        if hip:
            P1 = w.P(upper=up, ut=(-4, -8, 0), R=H(hip_hl, (0.0, 0.05, -1)))
            P2 = w.P(upper=up, ut=(-4 + rec, -8, 0), R=H(hip_hl, (0.0, 0.45, -1)))
        else:
            P1 = aimed(crouch=crouch, upper=up)
            P2 = aimed(recoil_amt=rec, crouch=crouch, upper=up)
        a.k(t_up, P1, "Linear")
        a.k(t_rel, P1, "Linear", hold=True)
        a.k(t_rel + 0.05, P2, "Cubic", "Out")
        a.k(length, w.P(upper=up))
        a.m(t_rel, "Release").m(t_rel, "HitStart").m(t_rel + 0.02, "HitEnd").m(t_rel, "VFX_MuzzleFlash")
        a.m(t_rel, f"SFX_{'Crossbow' if kind == 'crossbow' else 'Gun'}Shot")
        if combo:
            a.m(t_rel + 0.1, "ComboWindow")
        a.m(round(t_rel + (length - t_rel) * 0.6, 3), "CancelWindow")
        return a

    return aimed, shot


# =========================================================================================== CROSSBOW
def crossbow():
    w = long_gun("Crossbow", "Crossbow", "crossbow", -1.3, "")
    aim_hl, hip_hl = (0.3, 0.45, -0.45), (0.35, -0.35, -0.6)
    aimed, shot = gun_shots(w, aim_hl, hip_hl, recoil=8, kind="crossbow")
    a = w.anim("Stance_Idle", 2.0, loop=True, mask="upper", notes="Crossbow at low ready, stock under the right arm.")
    i0 = w.P(upper=True)
    a.k(0, i0).k(1.0, add(i0, "UpperTorso", r=(2, 0, 0))).close_loop().save()
    shot("Light_1", 0.1, 0.13, 0.5, hip=True, notes="Hip shot from low ready - fast, inaccurate.").save()
    shot("Light_2", 0.14, 0.18, 0.55, notes="Snap to the shoulder and loose.").save()
    a = w.anim("Light_3", 0.55, damaging=True, notes="Stock bash (melee) to make space.")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.12, w.P(lt=(0, -25, 0), ut=(0, -20, 0), R=H((0.4, 0.1, -0.3), (0.2, 0.9, 0.4))), "Cubic", "In")
    a.k(0.22, w.P(lt=(-8, 10, 0), ut=(-10, 10, 0), step=0.35, R=H((0.0, 0.35, -0.9), (0.1, 1.0, 0.3))), "Cubic", "Out")
    a.k(0.32, w.P(lt=(-8, 12, 0), ut=(-10, 12, 0), step=0.35, R=H((-0.05, 0.3, -0.85), (0.1, 1.0, 0.25))),
        "Cubic", "InOut")
    a.k(0.55, w.P())
    a.m(0.14, "HitStart").m(0.27, "HitEnd").m(0.13, "SFX_Swing").m(0.32, "ComboWindow").m(0.45, "CancelWindow")
    a.save()
    shot("Light_4", 0.16, 0.2, 0.6, combo=False, crouch=0.1, notes="Point-blank aimed bolt with a small dip.").save()
    a = w.anim("Heavy", 1.0, mask="full", projectile=True, damaging=True, notes="Braced heavy bolt: drop to a "
               "knee-bent brace and sight for 0.45 s (feintable until FeintWindowEnd), heavy recoil.")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.3, aimed(crouch=0.35, upper=False), "Cubic", "InOut")
    a.k(0.45, aimed(crouch=0.38, upper=False), "Linear", hold=True)
    a.k(0.52, aimed(recoil_amt=14, crouch=0.35, upper=False), "Cubic", "Out")
    a.k(1.0, w.P())
    a.m(0.27, "FeintWindowEnd").m(0.45, "Release").m(0.45, "HitStart").m(0.47, "HitEnd").m(0.45, "SFX_CrossbowShot")
    a.m(0.8, "CancelWindow")
    a.save()
    a = w.anim("Heavy_Charged", 1.5, mask="upper", projectile=True, damaging=True, notes="Charged piercing bolt: "
               "aim and hold (ChargeHold) while the string creaks; ChargeFull at 0.9; Release on button-up.")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    a.k(0.3, aimed(), "Cubic", "InOut")
    a.k(0.9, aimed(pitch=0.01), "Linear")
    a.k(0.96, aimed(recoil_amt=12), "Cubic", "Out")
    a.k(1.5, w.P(upper=True))
    a.m(0.3, "ChargeHold").m(0.55, "FeintWindowEnd").m(0.9, "ChargeFull").m(0.92, "Release").m(0.92, "HitStart")
    a.m(0.94, "HitEnd").m(0.92, "SFX_CrossbowShot").m(1.25, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.5, projectile=True, damaging=True, airborne=True, notes="Air shot angled down.")
    a.k(0, w.P(feet={"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}, lt_p=(0, 0.1, 0)), "Cubic", "Out")
    a.k(0.14, aimed(pitch=-0.6, airborne=True), "Linear")
    a.k(0.18, aimed(pitch=-0.6, airborne=True), "Linear", hold=True)
    a.k(0.24, aimed(pitch=-0.3, airborne=True, recoil_amt=8), "Cubic", "Out")
    a.k(0.5, w.P(feet={"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}, lt_p=(0, 0.1, 0)))
    a.m(0.18, "Release").m(0.18, "HitStart").m(0.2, "HitEnd").m(0.18, "SFX_CrossbowShot")
    a.save()
    w.plunge(H((0.1, 1.0, 0.0), (0, 1, 0.3)), H((0.05, -0.3, -0.8), (0, -0.2, 1)), H((0.05, -0.55, -0.7), (0, -0.4, 1)),
             notes="Plunge: crossbow raised, dive and drive the stock into the ground (melee shockwave).").save()
    back = RS((0.3, 0.95, 0.35), 0.75, (-0.7, -0.4, 0.6))
    w.draw(back, "Unsling from the back to low ready.", show=0.18).save()
    w.sheathe(back, "Sling onto the back.").save()
    a = w.anim("Special_Reload", 1.4, mask="upper", notes="Weapon special - reload: tip the bow down, crank the "
               "windlass three turns, seat a bolt. AmmoLoaded at 1.2 s; Iron Nerve/Fast Hands scale playback speed.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    tip = dict(R=H((0.2, -0.3, -0.5), (0.0, -1.0, -0.3)))
    a.k(0.2, w.P(upper=True, ut=(-12, -10, 0), **tip), "Cubic", "InOut")
    t = 0.2
    for i in range(6):
        t += 0.14
        ang = math.radians(i * 120)
        a.k(round(t, 3), w.P(upper=True, ut=(-12, -10, 0), R=tip["R"], two_hand=False,
                             L=RS((0.7 + 0.12 * math.cos(ang), -0.6 + 0.12 * math.sin(ang), -0.6), 0.75, wrist=False)),
            "Linear")
    a.k(1.2, w.P(upper=True, ut=(-8, -10, 0), **tip), "Cubic", "InOut")
    a.k(1.4, w.P(upper=True))
    a.m(0.35, "SFX_Crank").m(0.75, "SFX_Crank").m(1.2, "AmmoLoaded").m(1.2, "SFX_BoltSeat")
    a.save()
    return w


# ============================================================================================= MUSKET
def musket():
    w = long_gun("Musket", "Musket", "musket", -1.4, "")
    aim_hl, hip_hl = (0.35, 0.5, -0.4), (0.35, -0.4, -0.55)
    aimed, shot = gun_shots(w, aim_hl, hip_hl, recoil=16, kind="gun")
    a = w.anim("Stance_Idle", 2.0, loop=True, mask="upper", notes="Scrap musket / blunderbuss at port arms.")
    i0 = w.P(upper=True)
    a.k(0, i0).k(1.0, add(i0, "UpperTorso", r=(2, 0, 0))).close_loop().save()
    shot("Light_1", 0.1, 0.14, 0.55, hip=True, rec=20, notes="Blunderbuss hip blast: wide cone, short range, "
         "big kick.").save()
    a = w.anim("Light_2", 0.55, damaging=True, notes="Bayonet thrust (melee).")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.14, w.P(lt=(0, -20, 0), ut=(0, -14, 0), R=H((0.3, -0.5, 0.0), (0.0, 0.1, -1))), "Cubic", "In")
    a.k(0.24, w.P(lt=(-8, 16, 0), ut=(-6, 12, 0), step=0.4, R=H((0.05, -0.15, -1.0), (0.0, 0.05, -1))), "Cubic", "Out")
    a.k(0.34, w.P(lt=(-9, 18, 0), ut=(-7, 14, 0), step=0.4, R=H((0.05, -0.2, -1.05), (0.0, 0.0, -1))), "Cubic", "InOut")
    a.k(0.55, w.P())
    a.m(0.17, "HitStart").m(0.29, "HitEnd").m(0.16, "SFX_Swing").m(0.34, "ComboWindow").m(0.45, "CancelWindow")
    a.save()
    a = w.anim("Light_3", 0.6, damaging=True, notes="Butt-stroke: swing the stock up into the chin (melee).")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.14, w.P(lt=(0, -30, 0), ut=(0, -24, 0), R=H((0.45, -0.3, -0.2), (0.3, -0.9, -0.3))), "Cubic", "In")
    a.k(0.24, w.P(lt=(-6, 14, 0), ut=(-6, 16, 0), step=0.3, R=H((0.0, 0.2, -0.85), (-0.2, -0.6, -0.9))), "Cubic", "Out")
    a.k(0.36, w.P(lt=(-6, 18, 0), ut=(-6, 20, 0), step=0.3, R=H((-0.1, 0.5, -0.7), (-0.2, -0.95, -0.3))), "Cubic", "InOut")
    a.k(0.6, w.P())
    a.m(0.17, "HitStart").m(0.3, "HitEnd").m(0.16, "SFX_Swing").m(0.36, "ComboWindow").m(0.48, "CancelWindow")
    a.save()
    shot("Light_4", 0.16, 0.2, 0.7, combo=False, notes="Shouldered aimed shot to end the chain.").save()
    a = w.anim("Heavy", 1.1, projectile=True, damaging=True, notes="Blunderbuss braced blast: plant the feet, "
               "level the bell for 0.45 s (feintable), a cone blast that shoves the shooter back a step.")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.3, w.P(lt_p=(0, -0.5, 0), ut=(-8, -8, 0), R=H(hip_hl, (0, 0.05, -1))), "Cubic", "InOut")
    a.k(0.45, w.P(lt_p=(0, -0.52, 0), ut=(-9, -8, 0), R=H(hip_hl, (0, 0.05, -1))), "Linear", hold=True)
    a.k(0.52, w.P(lt=(10, 0, 0), lt_p=(0, -0.45, 0), ut=(14, -8, 0), R=H(hip_hl, (0, 0.6, -1)),
                  feet={"R": (0.62, 0.55, 0, -10), "L": (-0.55, -0.15)}), "Cubic", "Out")
    a.k(1.1, w.P())
    a.m(0.27, "FeintWindowEnd").m(0.45, "Release").m(0.45, "HitStart").m(0.47, "HitEnd").m(0.45, "VFX_MuzzleFlash")
    a.m(0.45, "SFX_GunShot").m(0.9, "CancelWindow")
    a.save()
    a = w.anim("Heavy_Charged", 1.6, mask="upper", projectile=True, damaging=True, notes="Charged long shot: "
               "sight down the barrel and hold (ChargeHold); ChargeFull at 0.9 (crit-ready glint).")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    a.k(0.3, aimed(), "Cubic", "InOut")
    a.k(0.9, aimed(pitch=0.01), "Linear")
    a.k(0.96, aimed(recoil_amt=16), "Cubic", "Out")
    a.k(1.6, w.P(upper=True))
    a.m(0.3, "ChargeHold").m(0.55, "FeintWindowEnd").m(0.9, "ChargeFull").m(0.92, "Release").m(0.92, "HitStart")
    a.m(0.94, "HitEnd").m(0.92, "SFX_GunShot").m(0.92, "VFX_MuzzleFlash").m(1.3, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.55, projectile=True, damaging=True, airborne=True, notes="Air shot down at a "
               "target below.")
    air = dict(feet={"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}, lt_p=(0, 0.1, 0))
    a.k(0, w.P(**air), "Cubic", "Out")
    a.k(0.15, aimed(pitch=-0.6, airborne=True), "Linear")
    a.k(0.19, aimed(pitch=-0.6, airborne=True), "Linear", hold=True)
    a.k(0.25, aimed(pitch=-0.2, airborne=True, recoil_amt=16), "Cubic", "Out")
    a.k(0.55, w.P(**air))
    a.m(0.19, "Release").m(0.19, "HitStart").m(0.21, "HitEnd").m(0.19, "SFX_GunShot").m(0.19, "VFX_MuzzleFlash")
    a.save()
    w.plunge(H((0.1, 1.0, 0.0), (0, 1, 0.3)), H((0.05, -0.3, -0.8), (0, -0.2, 1)), H((0.05, -0.55, -0.7), (0, -0.4, 1)),
             notes="Plunge: butt-first slam from the air.").save()
    back = RS((0.3, 0.95, 0.35), 0.75, (-0.7, -0.4, 0.6))
    w.draw(back, "Unsling the musket to port arms.", show=0.2).save()
    w.sheathe(back, "Sling the musket.").save()
    a = w.anim("Special_Reload", 2.0, mask="upper", notes="Weapon special - muzzle-loader reload: musket upright "
               "in front, tear the cartridge, pour, three ramrod strokes, return to port arms. AmmoLoaded at 1.75.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    up = H((0.1, -0.35, -0.6), (0.05, 1.0, -0.15))
    a.k(0.25, w.P(upper=True, R=up, la=(60, 0, 10, 100)), "Cubic", "InOut")
    a.k(0.55, w.P(upper=True, R=up, two_hand=False, L=RS((0.5, 0.4, -0.75), 0.8, wrist=False)), "Cubic", "InOut")
    for i, t in enumerate((0.85, 1.05, 1.25, 1.45)):
        hi = i % 2 == 0
        a.k(t, w.P(upper=True, R=up, two_hand=False,
                   L=RS((0.45, 0.85 if hi else 0.35, -0.6), 0.85 if hi else 0.8, wrist=False)), "Cubic", "InOut")
    a.k(1.75, w.P(upper=True, R=up, la=(50, 0, 10, 90)), "Cubic", "InOut")
    a.k(2.0, w.P(upper=True))
    a.m(0.55, "SFX_Pour").m(0.95, "SFX_Ramrod").m(1.35, "SFX_Ramrod").m(1.75, "AmmoLoaded")
    a.save()
    return w


# ============================================================================================= PISTOL
def pistol():
    low = RS((0.05, -1, -0.3), 0.92, (0.0, -0.6, -1), (10, 0, 5, 20, (0, 0, 0)))
    w = WeaponSet("Pistol", "Pistol", "pistol", "fast",
                  stance=dict(lt=(0, -6, 0), lt_p=(0, -0.24, 0), ut=(-2, -4, 0),
                              feet={"R": (0.62, 0.2), "L": (-0.55, -0.25)}, front="L"),
                  guard_R=low, la=(10, 0, -8, 25))

    def aimP(side="R", pitch=0.0, rec=0.0, two=False, yaw=8, upper=True, dirx=-0.25, airborne=False, other=None):
        spec = RS(((dirx if side == "R" else -dirx), pitch * 0.6 + 0.05 + rec * 0.01, -1), 0.98,
                  (0.0, pitch + rec * 0.035, -1.0), (95, 0, -10, 10, (-80, 0, 0)))
        kw = dict(ut=(-2 + rec * 0.4, yaw if side == "R" else -yaw, 0), lt=(0, 0, 0))
        if side == "R":
            kw["R"] = spec
            if two:
                kw["L"] = RS((0.55, 0.0, -1), 0.9, wrist=False)
            elif other is not None:
                kw["L"] = other
        else:
            kw["L"] = spec
            kw["R"] = other if other is not None else w.guard_R
        if airborne:
            kw["feet"] = {"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}
            kw["lt_p"] = (0, 0.1, 0)
            upper = False
        return w.P(upper=upper, **kw)

    def shot(a, t_up, t_rel, length, side="R", two=False, pitch=0.0, rec=18, combo=True, other=None, extra=0):
        a.k(t_up, aimP(side, pitch, 0, two, other=other), "Linear")
        a.k(t_rel, aimP(side, pitch, 0, two, other=other), "Linear", hold=True)
        a.k(t_rel + 0.05, aimP(side, pitch, rec, two, other=other), "Cubic", "Out")
        a.m(t_rel, "Release").m(t_rel, "HitStart").m(t_rel + 0.02, "HitEnd").m(t_rel, "VFX_MuzzleFlash")
        a.m(t_rel, "SFX_GunShot")
        return a

    a = w.anim("Stance_Idle", 1.6, loop=True, mask="upper", notes="Revolver at low ready by the right thigh.")
    i0 = w.P(upper=True)
    a.k(0, i0).k(0.8, add(i0, "UpperTorso", r=(2, 0, 0))).close_loop().save()
    specs = [("Light_1", 0.1, 0.12, 0.42, dict(), "Hip snap shot - the fastest shot in the game (0.12 s)."),
             ("Light_2", 0.1, 0.12, 0.42, dict(pitch=0.03), "Arm-extended aimed shot."),
             ("Light_4", 0.14, 0.17, 0.55, dict(two=True), "Two-handed steadied shot to end the chain.")]
    for name, tu, tr, L, kw, note in specs:
        a = w.anim(name, L, mask="upper", projectile=True, damaging=True, notes=note)
        a.k(0, w.P(upper=True), "Cubic", "Out")
        shot(a, tu, tr, L, **kw)
        a.k(L, w.P(upper=True))
        if name != "Light_4":
            a.m(tr + 0.1, "ComboWindow")
        a.m(round(tr + (L - tr) * 0.6, 3), "CancelWindow")
        a.save()
    a = w.anim("Light_3", 0.45, damaging=True, notes="Pistol-whip: backhand strike with the gun butt (melee).")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.1, w.P(lt=(0, 20, 0), ut=(0, 25, 0), R=RS((-0.8, 0.3, -0.5), 0.7, (-0.5, -0.4, 0.7))), "Cubic", "In")
    a.k(0.17, w.P(lt=(-6, -14, 0), ut=(-6, -20, 0), step=0.25, R=RS((0.3, 0.1, -1), 0.98, (0.6, -0.6, -0.3))), "Cubic", "Out")
    a.k(0.26, w.P(lt=(-6, -18, 0), ut=(-6, -26, 0), step=0.25, R=RS((0.7, -0.1, -0.7), 0.95, (0.7, -0.6, 0.1))),
        "Cubic", "InOut")
    a.k(0.45, w.guard())
    a.m(0.12, "HitStart").m(0.21, "HitEnd").m(0.11, "SFX_Swing").m(0.26, "ComboWindow").m(0.36, "CancelWindow")
    a.save()
    a = w.anim("Heavy", 0.9, mask="upper", projectile=True, damaging=True, notes="Heavy: cock the hammer with the "
               "off thumb, steady two-handed aim (0.36 s, feintable), heavy round.")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    a.k(0.2, aimP("R", 0.06, 0, True), "Cubic", "InOut")
    shot(a, 0.36, 0.4, 0.9, two=True, rec=26)
    a.k(0.9, w.P(upper=True))
    a.m(0.216, "FeintWindowEnd").m(0.7, "CancelWindow")
    a.save()
    a = w.anim("Heavy_Charged", 1.4, mask="upper", projectile=True, damaging=True, notes="Charged dead-eye shot: "
               "aim and hold (ChargeHold); ChargeFull at 0.9 (Cold Eye / Last Bullet crit glint).")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    a.k(0.3, aimP("R", 0.0, 0, True), "Cubic", "InOut")
    shot(a, 0.88, 0.92, 1.4, two=True, rec=26)
    a.k(1.4, w.P(upper=True))
    a.m(0.3, "ChargeHold").m(0.55, "FeintWindowEnd").m(0.9, "ChargeFull").m(1.2, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.45, projectile=True, damaging=True, airborne=True, notes="Air shot down "
               "(Showboat bonus).")
    a.k(0, aimP("R", -0.3, 0, airborne=True), "Cubic", "Out")
    a.k(0.1, aimP("R", -0.7, 0, airborne=True), "Linear")
    a.k(0.13, aimP("R", -0.7, 0, airborne=True), "Linear", hold=True)
    a.k(0.18, aimP("R", -0.7, 20, airborne=True), "Cubic", "Out")
    a.k(0.45, aimP("R", -0.4, 0, airborne=True))
    a.m(0.13, "Release").m(0.13, "HitStart").m(0.15, "HitEnd").m(0.13, "SFX_GunShot").m(0.13, "VFX_MuzzleFlash")
    a.save()
    a = w.anim("Plunge", 0.9, projectile=True, damaging=True, airborne=True, notes="Plunge: dive firing straight "
               "down, hold the dive (ChargeHold) and land in a crouch.")
    a.k(0, aimP("R", -0.6, 0, airborne=True), "Cubic", "Out")
    a.k(0.16, aimP("R", -2.5, 0, airborne=True), "Linear")
    a.k(0.21, aimP("R", -2.5, 25, airborne=True), "Cubic", "Out")
    a.k(0.4, aimP("R", -1.5, 0, airborne=True), "Cubic", "InOut")
    a.k(0.48, w.P(lt=(-20, 0, 0), lt_p=(0, -1.0, 0), ut=(-15, 0, 0), feet={"R": (0.7, -0.3), "L": (-0.6, 0.5, 0, -35)}),
        "Cubic", "InOut")
    a.k(0.9, w.guard())
    a.m(0.16, "Release").m(0.16, "HitStart").m(0.18, "HitEnd").m(0.16, "SFX_GunShot").m(0.25, "ChargeHold")
    a.m(0.46, "Land").m(0.46, "Impact")
    a.save()
    holster = RS((0.25, -1, 0.15), 0.85, (0, -1, 0.2), (0, 0, 10, 20, (0, 0, 0)))
    a = w.anim("Draw", 0.35, mask="upper", projectile=False, notes="Quick-draw from the right-hip holster "
               "straight to aim (Iron Nerve: shots within 0.3 s of drawing deal +20%).")
    a.k(0, pose(upper=True, **REST), "Cubic", "Out")
    a.k(0.1, w.P(upper=True, R=holster), "Cubic", "In")
    a.k(0.22, aimP("R"), "Cubic", "Out")
    a.k(0.35, w.P(upper=True))
    a.m(0, "PropDetach").m(0.1, "PropAttach").m(0.1, "SFX_Draw")
    a.save()
    a = w.anim("Sheathe", 0.6, mask="upper", notes="Trigger-guard spin, then holster.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    a.k(0.25, w.P(upper=True, R=RS((0.3, -0.4, -1), 0.8, (0, 0.6, -1))), "Linear")
    a.k(0.32, w.P(upper=True, R=RS((0.3, -0.45, -1), 0.8, (0, -0.6, 1))), "Cubic", "InOut")
    a.k(0.45, w.P(upper=True, R=holster), "Cubic", "InOut")
    a.k(0.6, pose(upper=True, **REST))
    a.m(0.45, "PropDetach").m(0.25, "SFX_Spin")
    a.save()
    a = w.anim("Special_Reload", 1.1, mask="upper", notes="Weapon special - revolver reload: flip the cylinder, "
               "eject, thumb in six rounds, snap shut. AmmoLoaded at 0.95. Speed scales with Fast Hands.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    tipR = RS((-0.3, -0.35, -1), 0.6, (0, 0.8, -0.4), (60, 0, -20, 100, (0, 0, 0)))
    a.k(0.18, w.P(upper=True, ut=(-10, 0, 0), R=tipR, L=RS((0.5, -0.4, -0.8), 0.62, wrist=False)), "Cubic", "InOut")
    a.k(0.3, w.P(upper=True, ut=(-10, 0, 0), R=RS((-0.3, -0.35, -1), 0.6, (0, 1, 0.3), (60, 0, -20, 100, (0, 0, 0))),
                 L=RS((0.5, -0.4, -0.8), 0.62, wrist=False)), "Cubic", "InOut")
    for i, t in enumerate((0.45, 0.6, 0.75)):
        a.k(t, w.P(upper=True, ut=(-10, 0, 0), R=tipR,
                   L=RS((0.2 if i % 2 else 0.5, -0.9 if i % 2 else -0.35, -0.5 if i % 2 else -0.85), 0.62 if i % 2 else 0.6,
                        wrist=False)), "Cubic", "InOut")
    a.k(0.95, w.P(upper=True, ut=(-8, 0, 0), R=RS((-0.2, -0.3, -1), 0.7, (0, 0.2, -1))), "Cubic", "InOut")
    a.k(1.1, w.P(upper=True))
    a.m(0.3, "SFX_Eject").m(0.6, "SFX_Load").m(0.95, "AmmoLoaded").m(0.95, "SFX_CylinderSnap")
    a.save()

    # ---------------------------------------------------------------- dual pistols
    lowL = RS((-0.05, -1, -0.3), 0.92, (0.0, -0.6, -1), (10, 0, -5, 20, (0, 0, 0)))
    dw = WeaponSet("Pistol", "Pistol_Dual", "dual_pistol", "fast",
                   stance=dict(lt=(0, 0, 0), lt_p=(0, -0.26, 0), ut=(-2, 0, 0),
                               feet={"R": (0.62, 0.1), "L": (-0.6, -0.1)}, front="L"),
                   guard_R=low, guard_L=lowL)
    a = dw.anim("Stance_Idle", 1.6, loop=True, mask="upper", notes="Dual revolvers at low ready.")
    i0 = dw.P(upper=True)
    a.k(0, i0).k(0.8, add(i0, "UpperTorso", r=(2, 0, 0))).close_loop().save()

    def dual_aim(side, rec=0.0, both=False, cross=False):
        def spec(sd, r):
            m = 1 if sd == "R" else -1
            dx = (0.2 if cross else -0.15) * m
            return RS((dx, 0.05 + r * 0.01, -1), 0.98, (0.0, r * 0.035, -1.0), (95, 0, -10 * m, 10, (-80, 0, 0)))
        kw = dict(ut=(-2 + rec * 0.3, 0, 0))
        kw["R"] = spec("R", rec if side in ("R", "B") else 0) if (side in ("R", "B") or both) else low
        kw["L"] = spec("L", rec if side in ("L", "B") else 0) if (side in ("L", "B") or both) else lowL
        return dw.P(upper=True, **kw)

    for name, side, cross, note in (("Light_1", "R", False, "Right gun shot."), ("Light_2", "L", False, "Left gun shot."),
                                    ("Light_3", "B", False, "Both guns together."),
                                    ("Light_4", "B", True, "Crossed-arms double shot to end the chain.")):
        L = 0.42 if side != "B" else 0.5
        a = dw.anim(name, L, mask="upper", projectile=True, damaging=True, notes=note)
        a.k(0, dw.P(upper=True), "Cubic", "Out")
        a.k(0.09, dual_aim(side, 0, both=True, cross=cross), "Linear")
        a.k(0.12, dual_aim(side, 0, both=True, cross=cross), "Linear", hold=True)
        a.k(0.17, dual_aim(side, 20, both=True, cross=cross), "Cubic", "Out")
        a.k(L, dw.P(upper=True))
        a.m(0.12, "Release").m(0.12, "HitStart").m(0.14, "HitEnd").m(0.12, "VFX_MuzzleFlash").m(0.12, "SFX_GunShot")
        if name != "Light_4":
            a.m(0.22, "ComboWindow")
        a.m(round(0.12 + (L - 0.12) * 0.6, 3), "CancelWindow")
        a.save()
    a = dw.anim("Reload", 1.3, mask="upper", notes="Dual reload: tuck the left gun under the arm, reload right, "
                "swap, reload left. AmmoLoaded at 1.15.")
    a.k(0, dw.P(upper=True), "Cubic", "InOut")
    a.k(0.25, dw.P(upper=True, ut=(-10, 0, 0), R=tipR, L=RS((0.4, -0.5, -0.8), 0.6, (0.5, 0.5, -0.5))), "Cubic", "InOut")
    a.k(0.6, dw.P(upper=True, ut=(-10, 0, 0), R=RS((-0.3, -0.3, -1), 0.62, (0, 1, 0.3)),
                  L=RS((0.4, -0.5, -0.8), 0.6, (0.5, 0.5, -0.5))), "Cubic", "InOut")
    a.k(0.9, dw.P(upper=True, ut=(-10, 0, 0), L=RS((0.3, -0.35, -1), 0.6, (0, 0.8, -0.4)),
                  R=RS((-0.4, -0.5, -0.8), 0.6, (-0.5, 0.5, -0.5))), "Cubic", "InOut")
    a.k(1.15, dw.P(upper=True, ut=(-6, 0, 0)), "Cubic", "InOut")
    a.k(1.3, dw.P(upper=True))
    a.m(0.4, "SFX_Load").m(0.8, "SFX_Load").m(1.15, "AmmoLoaded")
    a.save()
    return w


# ============================================================================================= CASTER
def caster():
    lantern = RS((0.15, -0.85, -0.6), 0.85, None, (35, 0, -10, 40, (0, 0, 0)), wrist=False)
    w = WeaponSet("Caster", "Caster", "lantern", "medium", style="Weapon",
                  stance=dict(lt=(0, 6, 0), lt_p=(0, -0.24, 0), ut=(-2, 4, 0),
                              feet={"R": (0.62, -0.25), "L": (-0.55, 0.3)}, front="R"),
                  guard_R=RS((-0.25, -0.75, -0.6), 0.7, None, (40, 0, 10, 70, (0, 0, 0)), wrist=False),
                  guard_L=lantern)
    a = w.anim("Stance_Idle", 2.4, loop=True, mask="upper", notes="Star lantern / tome caster (Starcaller, Chronicler): "
               "lantern held forward-low in the left hand, right hand open over it, a slow floaty sway (Fable).")
    i0 = w.P(upper=True)
    a.k(0, i0).k(1.2, add(add(i0, "UpperTorso", r=(3, 3, 0)), "RightUpperArm", r=(6, 0, 4))).close_loop().save()

    def cast(name, length, t_w, t_r, wind, rel, fol, notes, combo=True, upper=True, lt_w=(0, -15, 0), lt_r=(0, 12, 0)):
        a = w.anim(name, length, mask="upper" if upper else "full", projectile=True, damaging=True, notes=notes)
        a.k(0, w.P(upper=upper), "Cubic", "Out")
        a.k(t_w, w.P(upper=upper, lt=lt_w, ut=(4, lt_w[1], 0), **wind), "Cubic", "In")
        a.k(t_r, w.P(upper=upper, lt=lt_r, ut=(-6, lt_r[1], 0), **rel), "Cubic", "Out")
        a.k(t_r + 0.14, w.P(upper=upper, lt=lt_r, ut=(-8, lt_r[1] * 1.2, 0), **fol), "Cubic", "InOut")
        a.k(length, w.P(upper=upper))
        a.m(t_r, "Release").m(t_r, "HitStart").m(t_r + 0.02, "HitEnd").m(t_w, "VFX_CastGather").m(t_r, "SFX_Cast")
        if combo:
            a.m(t_r + 0.14, "ComboWindow")
        a.m(round(t_r + (length - t_r) * 0.6, 3), "CancelWindow")
        return a

    def r(d, e=0.95):
        return dict(R=RS(d, e, wrist=False))

    cast("Light_1", 0.55, 0.14, 0.2, r((0.6, 0.3, 0.6), 0.6), r((-0.2, 0.1, -1), 1.0), r((-0.25, 0.05, -1), 0.95),
         "Palm thrust: a star-mote flies from the right palm. 0.14 s gather.", lt_w=(0, -20, 0)).save()
    cast("Light_2", 0.55, 0.14, 0.2, r((-0.8, 0.4, -0.3), 0.7), r((0.3, 0.15, -1), 1.0), r((0.8, 0.1, -0.5), 0.95),
         "Backhand sweep: an arc of light left to right.", lt_w=(0, 20, 0), lt_r=(0, -12, 0)).save()
    a = cast("Light_3", 0.6, 0.14, 0.2, dict(L=RS((-0.6, 0.0, 0.5), 0.8, wrist=False)),
             dict(L=RS((0.2, 0.1, -1), 1.0, wrist=False)), dict(L=RS((0.25, 0.0, -1), 0.95, wrist=False)),
             "Lantern swing: the lantern itself flings a lamp-light bolt.", lt_w=(0, 25, 0), lt_r=(0, -10, 0))
    a.save()
    cast("Light_4", 0.7, 0.14, 0.2, dict(R=RS((0.3, -0.1, 0.6), 0.6, wrist=False), L=RS((-0.3, -0.1, 0.6), 0.6, wrist=False)),
         dict(R=RS((-0.4, 0.05, -1), 1.0, wrist=False), L=RS((0.4, 0.05, -1), 1.0, wrist=False)),
         dict(R=RS((-0.45, 0.0, -1), 0.95, wrist=False), L=RS((0.45, 0.0, -1), 0.95, wrist=False)),
         "Chain finisher: two-handed push, a wider burst.", combo=False, lt_w=(0, 0, 0), lt_r=(0, 0, 0)).save()
    a = w.anim("Heavy", 1.05, projectile=True, damaging=True, notes="Heavy: raise the lantern high overhead "
               "(0.45 s, feintable), then slam the light forward. Big readable gather (Fable: floaty, theatrical).")
    a.k(0, w.P(), "Cubic", "Out")
    a.k(0.28, w.P(lt=(4, -10, 0), ut=(8, -10, 0), L=RS((-0.1, 1, 0.1), 0.95, wrist=False),
                  R=RS((0.4, 0.5, 0.3), 0.7, wrist=False)), "Cubic", "InOut")
    a.k(0.45, w.P(lt=(6, -12, 0), ut=(12, -12, 0), lt_p=(0, -0.1, 0), L=RS((-0.1, 1, 0.25), 0.95, wrist=False),
                  R=RS((0.4, 0.6, 0.4), 0.7, wrist=False)), "Cubic", "In")
    a.k(0.55, w.P(lt=(-12, 10, 0), ut=(-14, 10, 0), lt_p=(0, -0.45, 0), step=0.35,
                  L=RS((0.1, 0.0, -1), 1.0, wrist=False), R=RS((-0.3, 0.0, -1), 1.0, wrist=False)), "Cubic", "Out")
    a.k(0.75, w.P(lt=(-12, 10, 0), ut=(-14, 12, 0), lt_p=(0, -0.42, 0), step=0.35,
                  L=RS((0.1, -0.2, -1), 0.95, wrist=False), R=RS((-0.3, -0.2, -1), 0.95, wrist=False)), "Cubic", "InOut")
    a.k(1.05, w.P())
    a.m(0.27, "FeintWindowEnd").m(0.45, "VFX_CastGather").m(0.54, "Release").m(0.54, "HitStart").m(0.56, "HitEnd")
    a.m(0.54, "SFX_Cast").m(0.88, "CancelWindow")
    a.save()
    a = w.anim("Heavy_Charged", 1.6, mask="upper", projectile=True, damaging=True, notes="Charged channel: lantern "
               "raised, right hand circles it gathering stars (ChargeHold), ChargeFull at 0.9, then a beam.")
    a.k(0, w.P(upper=True), "Cubic", "Out")
    for i, t in enumerate((0.3, 0.5, 0.7, 0.9)):
        ang = math.radians(i * 90)
        a.k(t, w.P(upper=True, ut=(6, 0, 0), L=RS((-0.05, 0.6, -0.8), 0.95, wrist=False),
                   R=RS((-0.3 + 0.25 * math.cos(ang), 0.5 + 0.25 * math.sin(ang), -0.8), 0.85, wrist=False)),
            "Linear" if i else "Cubic", "InOut")
    a.k(1.0, w.P(upper=True, ut=(-8, 0, 0), L=RS((0.05, 0.1, -1), 1.0, wrist=False), R=RS((-0.3, 0.1, -1), 1.0, wrist=False)),
        "Cubic", "Out")
    a.k(1.6, w.P(upper=True))
    a.m(0.3, "ChargeHold").m(0.6, "FeintWindowEnd").m(0.9, "ChargeFull").m(1.0, "Release").m(1.0, "HitStart")
    a.m(1.05, "HitEnd").m(1.0, "SFX_Cast").m(1.35, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.55, projectile=True, damaging=True, airborne=True, notes="Air cast downward.")
    air = dict(feet={"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}, lt_p=(0, 0.1, 0))
    a.k(0, w.P(**air), "Cubic", "Out")
    a.k(0.14, w.P(ut=(6, 0, 0), R=RS((0.3, 0.8, 0.3), 0.7, wrist=False), **air), "Cubic", "In")
    a.k(0.2, w.P(lt=(-10, 0, 0), ut=(-10, 0, 0), R=RS((-0.2, -0.6, -0.8), 1.0, wrist=False), **air), "Cubic", "Out")
    a.k(0.55, w.P(**air))
    a.m(0.2, "Release").m(0.2, "HitStart").m(0.22, "HitEnd").m(0.2, "SFX_Cast")
    a.save()
    a = w.plunge(RS((0.1, 1, 0.1), 0.85, wrist=False), RS((-0.1, -0.7, -0.6), 0.95, wrist=False),
                 RS((-0.2, -0.95, -0.3), 0.95, wrist=False), notes="Falling star: dive with the right hand raised, "
                 "slam a burst of starlight into the ground on landing (Release at Impact).")
    a.m(0.46, "Release")
    a.projectile = True
    a.save()
    belt = dict(L=RS((-0.3, -1, 0.1), 0.85, wrist=False))
    a = w.anim("Draw", 0.5, mask="upper", notes="Unclip the lantern from the left hip and raise it.")
    a.k(0, pose(upper=True, **REST), "Cubic", "Out")
    a.k(0.16, w.P(upper=True, **belt), "Cubic", "InOut")
    a.k(0.5, w.P(upper=True))
    a.m(0, "PropDetach").m(0.16, "PropAttach")
    a.save()
    a = w.anim("Sheathe", 0.55, mask="upper", notes="Clip the lantern back on the hip.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    a.k(0.38, w.P(upper=True, **belt), "Cubic", "InOut")
    a.k(0.55, pose(upper=True, **REST))
    a.m(0.38, "PropDetach")
    a.save()
    a = w.anim("Special_Tome_Write", 1.8, mask="upper", projectile=True, damaging=True, notes="Weapon special - "
               "Chronicler tome: open the tome on the left forearm, write a word in the air with quick quill "
               "strokes, then underline it - Release makes the word real (Write:/Foreshadow/Redact base).")
    a.weapon = "tome"
    book = RS((0.3, -0.3, -0.9), 0.65, None, (60, 0, -10, 90, (0, 0, 0)), wrist=False)
    a.k(0, w.P(upper=True, L=book), "Cubic", "Out")
    pts = [(-0.4, 0.4), (-0.2, 0.15), (-0.05, 0.4), (0.1, 0.15), (0.25, 0.4), (0.35, 0.2)]
    t = 0.25
    for x, y in pts:
        a.k(round(t, 3), w.P(upper=True, ut=(-4, 4, 0), L=book, R=RS((x - 0.3, y, -1), 0.95, wrist=False)), "Linear")
        t += 0.13
    a.k(1.2, w.P(upper=True, ut=(-4, 4, 0), L=book, R=RS((-0.7, 0.0, -1), 0.95, wrist=False)), "Cubic", "In")
    a.k(1.32, w.P(upper=True, ut=(-6, 10, 0), L=book, R=RS((0.15, 0.0, -1), 1.0, wrist=False)), "Cubic", "Out")
    a.k(1.8, w.P(upper=True, L=book))
    a.m(0.25, "VFX_InkStroke").m(1.3, "Release").m(1.3, "HitStart").m(1.32, "HitEnd").m(1.3, "SFX_Cast")
    a.m(1.6, "CancelWindow")
    a.save()
    return w


SETS = [bow, crossbow, pistol, musket, caster]


def build(only_names=None):
    for f in SETS:
        if only_names and f.__name__ not in only_names:
            continue
        f()


if __name__ == "__main__":
    import sys as _s
    build(_s.argv[1:] or None)
    report()
