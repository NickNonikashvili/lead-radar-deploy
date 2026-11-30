"""AFTERSKY melee weapon movesets -> Animations/Data/Weapons/<Type>/*.json

Sword, Katana, Greatsword (+ greataxe / hammer heavy variants), Dagger (dual), Spear, Scythe, Fist/Gauntlet,
Staff, Sword+Shield. Each: stance idle (upper), Light_1-4 chain, Heavy (feintable), Heavy_Charged, Air_Attack,
Plunge, Draw, Sheathe, and a weapon special.
"""
from core_weapons_lib import *


def R(dir, ext=0.9, aim=None, seed=None, wrist=True):
    d = dict(dir=dir, ext=ext, seed=seed)
    if aim is not None:
        d["aim"] = aim
    if not wrist:
        d["wrist"] = False
    return d


def H(hl, al, seed=None):
    """two-handed grip: hands centre + weapon axis in the chest frame"""
    return dict(hl=hl, al=al, seed=seed)


# =============================================================================================== SWORD
def sword():
    w = WeaponSet("Sword", "Sword", "sword", "medium",
                  stance=dict(lt=(-4, 14, 0), lt_p=(0, -0.32, 0), ut=(-4, -8, 0),
                              feet={"R": (0.6, -0.45), "L": (-0.55, 0.45, 0, -10)}, front="R"),
                  guard_R=R((-0.3, -0.45, -0.85), 0.78, (-0.1, 0.7, -1), (40, 0, 10, 50, (0, 0, 0))),
                  la=(30, 0, -18, 60), lunge=0.35)
    w.stance_idle("Longsword/arming-sword stance overlay: blade up and forward at the centre line, off-hand "
                  "loose at the hip. Breathing sway.").save()
    w.strike("Light_1", "diag_down", notes="Opening cut: high right to low left, small step. Fast and honest - "
             "0.14 s telegraph.").save()
    w.strike("Light_2", "diag_up_back", notes="Backhand rising cut that flows out of Light_1's follow-through.").save()
    w.strike("Light_3", "horiz_fore", notes="Flat forehand cut at chest height; widest arc of the chain.").save()
    w.strike("Light_4", "thrust", combo=False, step=0.6, timing=(0.16, 0.26, 0.38, 0.62),
             notes="Chain finisher: committed lunging thrust. No ComboWindow (chain ends; Swordmaster Fluid Chain "
                   "loops back to Light_3 for hits 5-6).").save()
    w.strike("Heavy", "overhead", "heavy", notes="Overhead cleave. Readable windup with the blade cocked behind "
             "the head; feint allowed until FeintWindowEnd (60% of the windup). Big posture damage.").save()
    w.charged("Heavy_Charged", "diag_down").save()
    w.air(notes="Air slash: downward diagonal while tucked.").save()
    w.plunge(R((0.05, 1, 0.1), 0.85, (0, 1, 0.15)), R((-0.2, -0.6, -0.8), 0.95, (0, -1, -0.15)),
             R((-0.2, -0.85, -0.5), 0.95, (0, -1, 0.1))).save()
    sheath = R((-0.75, -0.75, -0.2), 0.85, (-0.3, -0.5, 0.8))
    w.draw(sheath, "Cross-draw from the left hip, blade sweeps up into guard.").save()
    w.sheathe(sheath, "Flick, then slide the blade back into the left-hip scabbard.").save()
    a = w.strike("Special_Lunge", "thrust", "light", combo=False, step=0.9, timing=(0.2, 0.32, 0.46, 0.75),
                 notes="Weapon special - Fleche: a long, low lunging thrust that closes 8 studs (physics dash at "
                       "Release-equivalent HitStart). Telegraph 0.2 s (medium power).", yaw=1.3)
    a.save()
    return w


# =============================================================================================== KATANA
def katana():
    w = WeaponSet("Katana", "Katana", "katana", "medium",
                  stance=dict(lt=(-2, 8, 0), lt_p=(0, -0.3, 0), ut=(-4, -4, 0),
                              feet={"R": (0.45, -0.55), "L": (-0.45, 0.4, 0, -25)}, front="R"),
                  guard_R=H((0.0, -0.45, -0.75), (-0.05, 0.5, -1)), two_hand=0.55, lunge=0.4)
    w.stance_idle("Chudan-no-kamae: two-handed middle guard, tip at the opponent's throat. Very still - only "
                  "breath moves it.", sway=(1.2, 0, 0)).save()
    w.strike("Light_1", "rising", notes="Kiri-age: rising cut from low right. Two-handed.").save()
    w.strike("Light_2", "diag_down", notes="Kesa-giri: diagonal down cut through the collarbone line.").save()
    w.strike("Light_3", "horiz_back", notes="Do: flat cut across the torso, left to right.").save()
    w.strike("Light_4", "overhead", combo=False, step=0.55, timing=(0.16, 0.26, 0.38, 0.62),
             notes="Men: vertical finishing cut with a sliding step (fumikomi).").save()
    w.strike("Heavy", "overhead", "heavy", notes="Jodan heavy: blade raised straight overhead, long breath, "
             "then the cut. Feintable before FeintWindowEnd.").save()
    w.charged("Heavy_Charged", "horiz_fore", notes="Charged sweeping cut: low crouch, blade drawn back flat, "
              "released as a wide horizontal arc. Hold at ChargeHold.").save()
    w.air(cut="overhead").save()
    w.plunge(H((0.1, 1.1, 0.05), (0, 1, 0.2)), H((0.0, -0.5, -0.75), (0, -1, -0.2)),
             H((0.0, -0.75, -0.6), (0, -1, 0.05))).save()
    sheath = R((-0.8, -0.65, -0.35), 0.8, (-0.2, -0.3, -1))
    w.draw(sheath, "Draw from the left-hip saya, edge up, into chudan.").save()
    w.sheathe(sheath, "Chiburi (blood flick) then noto: resheathe at the left hip.").save()
    # weapon special: iaido draw-slash (Quickdraw)
    a = w.anim("Special_Draw_Slash", 1.1, damaging=True, notes="Weapon special - Iai draw-slash (Swordmaster "
               "Quickdraw uses this as its base): sheathed crouch with the hand on the hilt, an instant "
               "left-to-right draw cut along a 12-stud line, chiburi, and a slow resheathe. The draw is the "
               "fastest motion in the game (0.06 s) but the crouch telegraphs it for 0.3 s.")
    hilt = dict(R=R((-0.85, -0.6, -0.45), 0.75, (-0.15, -0.2, -1)), two_hand=False,
                L=R((-0.25, -0.9, -0.4), 0.7), la=None)
    a.k(0, w.P(**hilt), "Cubic", "Out")
    a.k(0.3, w.P(lt=(-6, 30, 0), lt_p=(0, -0.65, 0), ut=(-14, 15, 0), **hilt), "Linear")
    a.k(0.36, w.P(lt=(-8, -10, 0), lt_p=(0, -0.7, 0), ut=(-10, -30, 0), step=0.5, two_hand=False,
                  R=R((0.9, 0.0, -0.4), 1.0, (1, 0.05, 0.2)), L=R((-0.6, -0.7, 0.3), 0.8)), "Cubic", "Out")
    a.k(0.6, w.P(lt=(-6, -14, 0), lt_p=(0, -0.62, 0), ut=(-8, -32, 0), step=0.5, two_hand=False,
                 R=R((0.95, 0.05, -0.25), 0.98, (1, 0.1, 0.35)), L=R((-0.6, -0.7, 0.3), 0.8)), "Cubic", "InOut")
    a.k(0.75, w.P(lt=(-4, -4, 0), lt_p=(0, -0.55, 0), ut=(-6, -16, 0), step=0.5, two_hand=False,
                  R=R((0.5, -0.6, -0.6), 0.95, (0.4, -0.7, -0.6)), L=R((-0.6, -0.7, 0.3), 0.8)), "Cubic", "InOut")
    a.k(1.1, w.P(**hilt))
    a.m(0, "PropDetach").m(0.3, "SFX_Draw").m(0.31, "HitStart").m(0.31, "PropAttach").m(0.42, "HitEnd").m(0.31, "VFX_IaiFlash")
    a.m(0.75, "SFX_Chiburi").m(1.05, "PropDetach").m(0.9, "CancelWindow")
    a.save()
    return w


# =========================================================================================== GREATSWORD
def greatsword():
    w = WeaponSet("Greatsword", "Greatsword", "greatsword", "slow",
                  stance=dict(lt=(-4, -24, 0), lt_p=(0, -0.4, 0), ut=(-4, -6, 0),
                              feet={"R": (0.6, 0.45, 0, -15), "L": (-0.55, -0.5)}, front="L"),
                  guard_R=H((0.05, -0.4, -0.7), (-0.2, 0.8, -0.6)), two_hand=0.45, lunge=0.35)
    w.stance_idle("Greatsword (also greataxe and hammer) overlay: weapon held diagonally across the body, "
                  "weight sunk, shoulders heavy.").save()
    w.strike("Light_1", "diag_down", yaw=1.15, notes="Heavy-weapon light: diagonal hew. 0.2 s telegraph (heavy weapons are slower "
             "but every light still under the heavy telegraph).").save()
    w.strike("Light_2", "horiz_back", notes="Backhand horizontal sweep that uses the momentum of Light_1.").save()
    w.strike("Light_3", "rising", notes="Rising cut from low right.").save()
    a = w.anim("Light_4", 0.95, damaging=True, notes="Chain finisher: full 360 spin cleave (keys every 90 "
               "degrees). Wide hitbox, long recovery.")
    g = w.guard()
    a.k(0, g, "Cubic", "Out")
    for t, yaw, d, aim in ((0.18, -40, (0.9, 0.1, 0.4), (0.7, 0.05, 0.7)), (0.3, 50, (0.6, 0.0, -0.8), (0.3, 0, -1)),
                           (0.42, 140, (0.6, 0.0, -0.8), (0.3, 0, -1)), (0.54, 230, (0.6, 0.0, -0.8), (0.3, 0, -1)),
                           (0.64, 300, (0.4, -0.2, -0.9), (0.1, -0.2, -1))):
        a.k(t, w.P(lt=(-6, yaw, 0), lt_p=(0, -0.55, 0), ut=(-6, -10 if t < 0.2 else 15, 0),
                   R=H((0.35, 0.0, -0.75) if t > 0.2 else (0.45, 0.1, -0.4), (0.8, 0.0, -0.6) if t > 0.2 else aim),
                   feet=spin_feet(yaw)), "Linear" if t > 0.2 else "Cubic", "In")
    a.k(0.95, w.P(lt=(-4, 336, 0), feet=spin_feet(336, (0.6, 0.45), (-0.55, -0.5))))
    a.m(0.28, "HitStart").m(0.6, "HitEnd").m(0.26, "SFX_HeavySwing").m(0.28, "VFX_Trail").m(0.85, "CancelWindow")
    a.save()
    w.strike("Heavy", "overhead", "heavy", notes="Overhead hew with the whole body; 0.55 s telegraph, posture "
             "breaker. Feintable before FeintWindowEnd.").save()
    w.charged("Heavy_Charged", "overhead", notes="Charged overhead: weapon drawn far back over the shoulder, "
              "rear knee loaded. Berserker Juggernaut can't be staggered during it (SuperArmor handled in code).").save()
    w.air().save()
    w.plunge(H((0.1, 1.1, 0.05), (0, 0.6, 0.8)), H((0.0, -0.5, -0.75), (0, -1, -0.25)),
             H((0.0, -0.75, -0.6), (0, -1, 0.05))).save()
    back = R((0.25, 0.95, 0.3), 0.75, (-0.6, -0.6, 0.6))
    w.draw(back, "Draw from the back over the right shoulder, swing down into guard.", length=0.65, show=0.22).save()
    w.sheathe(back, "Swing up and seat the blade on the back.", length=0.7, hide=0.48).save()
    # heavy variants
    a = w.strike("Heavy_Axe", "overhead", "heavy", notes="Greataxe heavy variant: vertical chop that bites and "
                 "sticks for a beat (fol_hold) before the wrench free. Same timing law as the greatsword heavy.",
                 fol_hold=0.12)
    a.weapon = "axe"
    a.save()
    a = w.strike("Heavy_Hammer", "overhead", "heavy", notes="Hammer heavy variant: overhead ground-slam. Impact "
                 "at contact spawns the shockwave (VFX_Shockwave) and camera shake; toppling knockback.",
                 timing=(0.6, 0.74, 0.92, 1.35))
    a.weapon = "hammer"
    a.m(0.74, "Impact").m(0.74, "VFX_Shockwave")
    a.save()
    a = w.charged("Heavy_Charged_Hammer", "overhead", notes="Hammer charged slam: hammer hoisted high behind, "
                  "release into a crater slam (Earthquake-lite). Hold at ChargeHold.")
    a.weapon = "hammer"
    a.m(1.02, "Impact").m(1.02, "VFX_Shockwave")
    a.save()
    # special: shoulder barge
    a = w.anim("Special_Shoulder_Barge", 0.8, damaging=True, notes="Weapon special - Shoulder Barge: drop the "
               "shoulder and charge 6 studs (physics), knocking light builds flying (mass-scaled). Breaks guards: "
               "counts as a grab-tier posture hit against blockers.")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.22, w.P(lt=(-10, -50, 0), lt_p=(0, -0.6, 0), ut=(-10, -20, 0),
                  R=H((0.15, -0.5, -0.45), (-0.3, 0.85, 0.4)), feet={"R": (0.6, 0.6, 0, -20), "L": (-0.55, -0.4)}),
        "Cubic", "In")
    a.k(0.34, w.P(lt=(-20, -70, 0), lt_p=(0, -0.65, 0), ut=(-20, -25, 0),
                  R=H((0.15, -0.55, -0.45), (-0.3, 0.85, 0.4)), feet={"R": (0.6, 0.7, 0.1, -35), "L": (-0.55, -0.9)}),
        "Cubic", "Out")
    a.k(0.5, w.P(lt=(-15, -60, 0), lt_p=(0, -0.6, 0), ut=(-12, -20, 0),
                 R=H((0.15, -0.5, -0.45), (-0.3, 0.85, 0.4)), feet={"R": (0.6, 0.4), "L": (-0.55, -0.85)}),
        "Cubic", "InOut")
    a.k(0.8, w.guard())
    a.m(0.22, "SFX_Charge").m(0.26, "HitStart").m(0.42, "HitEnd").m(0.34, "Impact").m(0.65, "CancelWindow")
    a.save()
    return w


# ============================================================================================== DAGGER
def dagger():
    gL = R((0.25, -0.35, -0.9), 0.65, (0.05, 0.4, -1), (45, 0, 10, 70, (0, 0, 0)))
    w = WeaponSet("Dagger", "Dagger", "dual_dagger", "fast",
                  stance=dict(lt=(-8, 10, 0), lt_p=(0, -0.48, 0), ut=(-8, -6, 0),
                              feet={"R": (0.65, -0.35), "L": (-0.6, 0.45, 0, -30)}, front="R"),
                  guard_R=R((-0.2, -0.5, -0.85), 0.7, (0, 0.35, -1), (40, 0, 10, 70, (0, 0, 0))),
                  guard_L=gL, lunge=0.3)
    w.stance_idle("Twin-dagger crouch: low, both blades forward, weight on the balls of the feet. Small "
                  "bouncing sway.", length=1.2, sway=(3, 4, 0)).save()
    gR = w.guard_R
    w.strike("Light_1", "horiz_fore", other=gL, notes="Quick right slash. 0.1 s telegraph (fastest melee).").save()
    w.strike("Light_2", "horiz_fore", side="L", other=gR, notes="Left-hand slash, mirror of Light_1.").save()
    w.strike("Light_3", "thrust", other=gL, notes="Right stab to the gut.").save()
    a = w.anim("Light_4", 0.5, damaging=True, notes="Finisher: both blades cross-slash in an X.")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.12, w.P(lt=(-8, 10, 0), lt_p=(0, -0.55, 0), ut=(-2, -6, 0), R=R((0.5, 0.9, 0.0), 0.8, (0.6, 0.6, 0.5)),
                  L=R((-0.5, 0.9, 0.0), 0.8, (-0.6, 0.6, 0.5))), "Cubic", "In")
    a.k(0.2, w.P(lt=(-14, 10, 0), lt_p=(0, -0.7, 0), ut=(-14, -6, 0), step=0.35,
                 R=R((-0.5, -0.5, -0.8), 0.95, (-0.7, -0.5, -0.5)), L=R((0.5, -0.5, -0.8), 0.95, (0.7, -0.5, -0.5))),
        "Cubic", "Out")
    a.k(0.3, w.P(lt=(-14, 10, 0), lt_p=(0, -0.66, 0), ut=(-16, -6, 0), step=0.35,
                 R=R((-0.6, -0.8, -0.4), 0.85, (-0.6, -0.8, -0.1)), L=R((0.6, -0.8, -0.4), 0.85, (0.6, -0.8, -0.1))),
        "Cubic", "InOut")
    a.k(0.5, w.guard())
    a.m(0.12, "SFX_Swing").m(0.14, "HitStart").m(0.24, "HitEnd").m(0.14, "VFX_Trail").m(0.4, "CancelWindow")
    a.save()
    a = w.anim("Heavy", 0.9, damaging=True, notes="Heavy: both daggers raised high, then driven down together "
               "(double plunge stab). 0.36 s telegraph, feintable.")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.2, w.P(lt=(0, 10, 0), lt_p=(0, -0.45, 0), ut=(6, -6, 0), R=R((0.2, 1, 0.2), 0.8, (0, -1, 0.1)),
                 L=R((-0.2, 1, 0.2), 0.8, (0, -1, 0.1))), "Cubic", "InOut")
    a.k(0.36, w.P(lt=(2, 10, 0), lt_p=(0, -0.42, 0), ut=(10, -6, 0), R=R((0.2, 1, 0.35), 0.85, (0, -1, 0.2)),
                  L=R((-0.2, 1, 0.35), 0.85, (0, -1, 0.2))), "Cubic", "In")
    a.k(0.47, w.P(lt=(-18, 10, 0), lt_p=(0, -0.8, 0), ut=(-22, -6, 0), step=0.45,
                  R=R((-0.25, -0.3, -1), 0.95, (0, -1, -0.2)), L=R((0.25, -0.3, -1), 0.95, (0, -1, -0.2))), "Cubic", "Out")
    a.k(0.62, w.P(lt=(-18, 10, 0), lt_p=(0, -0.78, 0), ut=(-24, -6, 0), step=0.45,
                  R=R((-0.25, -0.6, -0.8), 0.9, (0, -1, 0)), L=R((0.25, -0.6, -0.8), 0.9, (0, -1, 0))), "Cubic", "InOut")
    a.k(0.9, w.guard())
    a.m(0.216, "FeintWindowEnd").m(0.38, "SFX_HeavySwing").m(0.4, "HitStart").m(0.53, "HitEnd").m(0.75, "CancelWindow")
    a.save()
    w.charged("Heavy_Charged", "thrust", notes="Charged: coiled low with the right blade drawn back; releases as "
              "a lunging gut-stab (Viper-Fang-like). Hold at ChargeHold.").save()
    w.air(cut="horiz_fore", notes="Air: spinning slash with the right blade while tucked.").save()
    w.plunge(R((0.1, 1, 0.1), 0.85, (0, -1, 0.1)), R((-0.2, -0.6, -0.8), 0.95, (0, -1, -0.15)),
             R((-0.2, -0.85, -0.5), 0.95, (0, -1, 0.1))).save()
    sheathR = R((0.6, -0.9, 0.2), 0.75, (0, -1, 0.2))
    sheathL = R((-0.6, -0.9, 0.2), 0.75, (0, -1, 0.2))
    w.draw(sheathR, "Draw both daggers from the hip sheaths (reverse grip flip into forward grip).",
           length=0.4, show=0.12, other={"L": sheathL}).save()
    w.sheathe(sheathR, "Spin and sheathe both daggers at the hips.", length=0.5, hide=0.32, other={"L": sheathL}).save()
    a = w.anim("Special_Throw", 0.5, projectile=True, damaging=True, notes="Weapon special - throwing knife: "
               "a flick from the right hand (Thousand Needles uses this at a faster speed). Projectile spawns at "
               "Release; the dagger re-appears in hand at PropAttach.")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.12, w.P(lt=(-4, -10, 0), ut=(2, -20, 0), R=R((0.5, 0.75, 0.45), 0.8, (0.2, 0.5, 0.8))), "Cubic", "In")
    a.k(0.18, w.P(lt=(-10, 14, 0), ut=(-10, 20, 0), step=0.2, R=R((-0.1, 0.0, -1), 1.0, (0, 0.1, -1))), "Cubic", "Out")
    a.k(0.3, w.P(lt=(-12, 16, 0), ut=(-12, 22, 0), step=0.2, R=R((-0.3, -0.5, -0.8), 0.95, (0, -0.4, -1))), "Cubic", "InOut")
    a.k(0.5, w.guard())
    a.m(0.12, "SFX_Swing").m(0.17, "PropDetach").m(0.17, "HitStart").m(0.2, "HitEnd").m(0.45, "PropAttach")
    a.save()
    return w


# =============================================================================================== SPEAR
def spear():
    w = WeaponSet("Spear", "Spear", "spear", "medium",
                  stance=dict(lt=(-6, -38, 0), lt_p=(0, -0.42, 0), ut=(-4, -10, 0),
                              feet={"R": (0.7, 0.5, 0, -20), "L": (-0.45, -0.55)}, front="L"),
                  guard_R=H((0.2, -0.45, -0.3), (0.05, 0.15, -1)), two_hand=-1.1, lunge=0.4)
    w.stance_idle("Spear guard: body bladed, rear hand at the hip, point at chest height. Longest reach "
                  "(GDD: thrusts that ragdoll with Lance Charge).").save()
    thrust, high, sweep = "thrust", "thrust_high", "horiz_fore"
    w.strike("Light_1", thrust, notes="Straight thrust from the hip.").save()
    w.strike("Light_2", high, notes="High thrust at the face.").save()
    w.strike("Light_3", sweep, notes="Shaft sweep right-to-left at waist height (keeps people out).").save()
    w.strike("Light_4", thrust, combo=False, step=0.75, timing=(0.16, 0.27, 0.4, 0.66),
             notes="Finisher: long lunge thrust with full extension.").save()
    w.strike("Heavy", thrust, "heavy", step=0.85, notes="Heavy: deep coil, then a driving lunge (Lance Charge "
             "base). Feintable before FeintWindowEnd.").save()
    w.charged("Heavy_Charged", thrust, notes="Charged impaling thrust: rear hand drawn far back. Hold at "
              "ChargeHold.").save()
    w.air(cut=dict(wind=dict(hl=(0.3, 0.3, 0.0), al=(0, -0.4, -1)),
                   hit=dict(hl=(0.05, -0.4, -0.8), al=(0, -0.7, -0.7), lt=(-6, 10, 0)),
                   fol=dict(hl=(0.05, -0.5, -0.8), al=(0, -0.8, -0.6), lt=(-8, 12, 0))),
          notes="Air: downward thrust while tucked.").save()
    w.plunge(H((0.2, 0.9, 0.0), (0, 0.3, -1)), H((0.05, -0.4, -0.8), (0, -1, -0.15)),
             H((0.05, -0.6, -0.7), (0, -1, 0.05)),
             notes="Dragoon dive: spear held point-down, ChargeHold until landing, shockwave on impact.").save()
    back = R((0.35, 0.9, 0.35), 0.75, (-0.7, -0.4, 0.6))
    w.draw(back, "Pull the spear off the back and spin it into guard.", length=0.6, show=0.2).save()
    w.sheathe(back, "Spin and seat the spear on the back.", length=0.65, hide=0.45).save()
    a = w.anim("Special_Throw", 0.8, projectile=True, damaging=True, notes="Weapon special - javelin throw "
               "(Ranger thrown spears): spear raised over the shoulder, step and hurl. Projectile spawns at "
               "PropDetach; the spear returns/is re-equipped at PropAttach.")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.32, w.P(lt=(0, -45, 0), lt_p=(0, -0.4, 0), ut=(6, -30, 0), two_hand=False,
                  R=R((0.4, 0.7, 0.6), 0.85, (0, 0.2, -1)), la=(90, 0, -10, 10)), "Cubic", "In")
    a.k(0.42, w.P(lt=(-10, 20, 0), lt_p=(0, -0.5, 0), ut=(-12, 25, 0), two_hand=False, step=0.5,
                  R=R((-0.2, 0.2, -1), 1.0, (0, 0.1, -1)), la=(-20, 0, -30, 20)), "Cubic", "Out")
    a.k(0.6, w.P(lt=(-12, 24, 0), lt_p=(0, -0.5, 0), ut=(-14, 28, 0), two_hand=False, step=0.5,
                 R=R((-0.4, -0.6, -0.7), 0.95, (0, -0.5, -1)), la=(-20, 0, -30, 20)), "Cubic", "InOut")
    a.k(0.8, w.guard())
    a.m(0.192, "FeintWindowEnd").m(0.38, "SFX_Throw").m(0.4, "PropDetach").m(0.4, "HitStart")
    a.m(0.44, "HitEnd").m(0.75, "PropAttach")
    a.save()
    return w


# ============================================================================================== SCYTHE
def scythe():
    w = WeaponSet("Scythe", "Scythe", "scythe", "slow", style="Historical",
                  stance=dict(lt=(-4, -20, 0), lt_p=(0, -0.38, 0), ut=(-6, -6, 0),
                              feet={"R": (0.65, 0.45, 0, -20), "L": (-0.5, -0.5)}, front="L"),
                  guard_R=H((0.2, -0.5, -0.35), (-0.35, 0.55, -0.8)), two_hand=-1.0, lunge=0.3)
    w.stance_idle("Reaper scythe: haft diagonal, blade hanging high over the left shoulder like a question. "
                  "Unhurried breathing - the Reaper never looks rushed.").save()
    sweep = "horiz_fore"
    w.strike("Light_1", sweep, notes="Reaping sweep right-to-left at waist height; the hooked blade trails.").save()
    w.strike("Light_2", "horiz_back", notes="Reverse sweep back across.").save()
    w.strike("Light_3", "overhead", notes="Overhead hook-chop: the blade comes down point-first.").save()
    a = w.anim("Light_4", 1.0, damaging=True, notes="Finisher: full spin reap (keys every 90 degrees).")
    g = w.guard()
    a.k(0, g, "Cubic", "Out")
    for t, yaw in ((0.2, -45), (0.33, 45), (0.46, 135), (0.58, 225), (0.68, 300)):
        a.k(t, w.P(lt=(-6, yaw, 0), lt_p=(0, -0.55, 0), ut=(-6, 10, 0), R=H((0.3, -0.3, -0.75), (0.6, 0, -0.8)),
                   feet=spin_feet(yaw)), "Linear" if t > 0.2 else "Cubic", "In")
    a.k(1.0, w.P(lt=(-4, 340, 0), feet=spin_feet(340, (0.65, 0.45), (-0.5, -0.5))))
    a.m(0.3, "HitStart").m(0.64, "HitEnd").m(0.28, "SFX_HeavySwing").m(0.3, "VFX_SoulTrail").m(0.88, "CancelWindow")
    a.save()
    w.strike("Heavy", "overhead", "heavy", notes="Heavy: the scythe lifted high behind, then a vertical "
             "execution chop. Feintable before FeintWindowEnd.").save()
    w.charged("Heavy_Charged", sweep, notes="Charged reap: wound back fully, a wide 200-degree sweep that "
              "drags hit targets inward (pull applied in code at HitStart).").save()
    w.air(cut=sweep).save()
    w.plunge(H((0.1, 1.1, 0.05), (0, 0.6, 0.8)), H((0.0, -0.4, -0.75), (0, -0.4, -1)),
             H((0.0, -0.7, -0.6), (0, -0.8, -0.6))).save()
    back = R((0.3, 0.95, 0.3), 0.75, (-0.7, -0.4, 0.6))
    w.draw(back, "Unhook the scythe from the back with a slow twirl.", length=0.7, show=0.24).save()
    w.sheathe(back, "Twirl and hang the scythe on the back.", length=0.7, hide=0.48).save()
    a = w.anim("Special_Reap", 1.2, damaging=True, notes="Weapon special - Reap (Reaper skill base): a 360-degree "
               "sweep that drags enemies inward. Telegraphed by a low crouch with the blade trailing behind.")
    a.k(0, g, "Cubic", "Out")
    a.k(0.35, w.P(lt=(-12, -70, 0), lt_p=(0, -0.75, 0), ut=(-10, -30, 0), R=H((0.45, -0.3, -0.4), (0.6, -0.1, 0.8)),
                  feet={"R": (0.7, 0.4), "L": (-0.7, -0.4)}), "Cubic", "In")
    for t, yaw in ((0.47, 20), (0.57, 110), (0.67, 200), (0.77, 290)):
        a.k(t, w.P(lt=(-10, yaw, 0), lt_p=(0, -0.7, 0), ut=(-6, 15, 0), R=H((0.3, -0.4, -0.75), (0.6, -0.1, -0.8)),
                   feet=spin_feet(yaw, (0.7, 0.35), (-0.7, -0.35))), "Linear")
    a.k(1.2, w.P(lt=(-4, 340, 0), feet=spin_feet(340, (0.65, 0.45), (-0.5, -0.5))))
    a.m(0.21, "FeintWindowEnd").m(0.43, "HitStart").m(0.8, "HitEnd").m(0.43, "VFX_SoulTrail").m(0.41, "SFX_HeavySwing")
    a.m(1.05, "CancelWindow")
    a.save()
    return w


# =============================================================================================== FIST
def fist():
    gR = R((-0.5, 0.0, -0.9), 0.48, None, (60, 0, -20, 120, (0, 0, 0)), wrist=False)
    gL = R((0.4, -0.05, -0.95), 0.58, None, (70, 0, 20, 110, (0, 0, 0)), wrist=False)
    w = WeaponSet("Fist", "Fist", "fist", "fast",
                  stance=dict(lt=(-4, -22, 0), lt_p=(0, -0.36, 0), ut=(-6, 4, 0),
                              feet={"R": (0.6, 0.4, 0, -25), "L": (-0.5, -0.45)}, front="L"),
                  guard_R=gR, guard_L=gL, wrist=False, lunge=0.25)
    w.stance_idle("Fist/gauntlet guard (Monk): orthodox stance, hands at chin height, slight bounce.",
                  length=1.0, sway=(2, -3, 0)).save()

    def punch(name, side, wind, hit, fol, lt_w, lt_h, ut_w, ut_h, tim, notes, combo=True, step=0.25):
        tw, th, tf, te = tim
        a = w.anim(name, te, damaging=True, notes=notes)
        g = w.guard()
        other = gR if side == "L" else gL
        s = w.stance

        def P(dirx, ext, lt, ut, crouch, st):
            spec = R(dirx, ext, None, None, wrist=False)
            kw = dict(R=spec, L=other) if side == "R" else dict(L=spec, R=other)
            return w.P(lt=(s["lt"][0] + lt[0], s["lt"][1] + lt[1], 0), ut=(s["ut"][0] + ut[0], s["ut"][1] + ut[1], 0),
                       lt_p=(0, s["lt_p"][1] - crouch, 0), step=st, **kw)
        a.k(0, g, "Cubic", "Out")
        a.k(tw, P(wind[0], wind[1], lt_w, ut_w, 0.05, 0), "Cubic", "In")
        a.k(th, P(hit[0], hit[1], lt_h, ut_h, 0.12, step), "Cubic", "Out")
        a.k(tf, P(fol[0], fol[1], lt_h, ut_h, 0.1, step), "Cubic", "InOut")
        a.k(te, g)
        hs, he = tw + 0.3 * (th - tw), th + 0.5 * (tf - th)
        a.m(hs, "HitStart").m(he, "HitEnd").m(hs - 0.01, "SFX_Punch")
        if combo:
            a.m(tf, "ComboWindow")
        a.m(round(tf + (te - tf) * 0.5, 3), "CancelWindow")
        return a

    T = TIMING["fast"]["light"]
    punch("Light_1", "L", ((0.35, 0.0, -0.9), 0.45), ((0.15, 0.05, -1), 1.0), ((0.2, 0.0, -1), 0.8),
          (0, 0, 0), (-2, -6, 0), (0, 4, 0), (-2, -10, 0), T, "Jab: lead-hand straight, snaps back. 0.08 s.").save()
    punch("Light_2", "R", ((-0.35, -0.05, -0.9), 0.4), ((-0.4, 0.05, -1), 1.0), ((-0.4, 0.0, -1), 0.85),
          (0, -6, 0), (-6, 30, 0), (0, -4, 0), (-6, 20, 0), T, "Cross: rear hand, full hip rotation.").save()
    punch("Light_3", "L", ((0.9, 0.0, -0.3), 0.6), ((0.0, 0.05, -1), 0.72), ((-0.5, 0.0, -0.85), 0.68),
          (0, 8, 0), (-4, -20, 0), (0, 12, 0), (-4, -30, 0), T, "Lead hook: elbow up, the torso throws it.").save()
    punch("Light_4", "R", ((-0.1, -0.9, -0.4), 0.5), ((-0.35, 0.6, -0.75), 0.9), ((-0.3, 0.85, -0.5), 0.85),
          (-4, -8, 0), (4, 22, 0), (-10, -6, 0), (8, 16, 0), (0.12, 0.2, 0.3, 0.5),
          "Finisher: rising uppercut with knee drive (launches with Skyward Palm/Air Juggle).", combo=False,
          step=0.35).save()
    punch("Heavy", "R", ((0.6, 0.7, 0.4), 0.7), ((-0.35, 0.1, -1), 1.0), ((-0.6, -0.4, -0.7), 0.9),
          (2, -30, 0), (-10, 40, 0), (6, -25, 0), (-12, 30, 0), (0.38, 0.48, 0.62, 0.9),
          "Heavy: overhand haymaker, rear hand cocked high. Feintable before FeintWindowEnd.", combo=False,
          step=0.45).m(0.228, "FeintWindowEnd").save()
    a = w.anim("Heavy_Charged", 1.4, damaging=True, notes="Charged chi palm: sink, gather chi with both hands at "
               "the hip, release a double palm strike (Star Palm base). Hold at ChargeHold; Release spawns the "
               "chi burst.")
    g = w.guard()
    a.k(0, g, "Cubic", "Out")
    gather = w.P(lt=(-6, -40, 0), lt_p=(0, -0.75, 0), ut=(-4, -20, 0), R=R((0.3, -0.9, 0.3), 0.6, wrist=False),
                 L=R((0.6, -0.8, 0.0), 0.6, wrist=False))
    a.k(0.3, gather, "Cubic", "InOut")
    a.k(0.85, add(gather, "LowerTorso", p=(0, -0.05, 0)), "Cubic", "In")
    a.k(0.95, w.P(lt=(-10, 10, 0), lt_p=(0, -0.7, 0), ut=(-8, 10, 0), step=0.55, R=R((-0.45, 0.0, -1), 1.0, wrist=False),
                  L=R((0.45, -0.1, -1), 1.0, wrist=False), rh=(-60, 0, 0), lh=(-60, 0, 0)), "Cubic", "Out")
    a.k(1.1, w.P(lt=(-10, 10, 0), lt_p=(0, -0.66, 0), ut=(-8, 10, 0), step=0.55,
                 R=R((-0.45, -0.05, -1), 0.95, wrist=False), L=R((0.45, -0.15, -1), 0.95, wrist=False)), "Cubic", "InOut")
    a.k(1.4, g)
    a.m(0.3, "ChargeHold").m(0.57, "FeintWindowEnd").m(0.85, "ChargeFull").m(0.9, "HitStart").m(0.92, "Release")
    a.m(0.92, "VFX_ChiBurst").m(1.02, "HitEnd").m(1.25, "CancelWindow")
    a.save()
    a = w.anim("Air_Attack", 0.45, damaging=True, airborne=True, notes="Air: diving straight punch.")
    air_feet = {"R": (0.5, -0.35, 0.8, -10), "L": (-0.5, 0.3, 0.5, -25)}
    a.k(0, w.P(lt_p=(0, 0.1, 0), feet=air_feet), "Cubic", "Out")
    a.k(0.1, w.P(lt_p=(0, 0.1, 0), lt=(0, -40, 0), feet=air_feet, R=R((0.2, 0.3, 0.9), 0.5, wrist=False)), "Cubic", "In")
    a.k(0.17, w.P(lt_p=(0, 0.1, 0), lt=(-15, 10, 0), ut=(-10, 10, 0), feet=air_feet,
                  R=R((-0.3, -0.4, -1), 1.0, wrist=False)), "Cubic", "Out")
    a.k(0.45, w.P(lt_p=(0, 0.1, 0), feet=air_feet))
    a.m(0.12, "HitStart").m(0.22, "HitEnd").m(0.11, "SFX_Punch")
    a.save()
    a = w.plunge(R((0.3, 1, 0.1), 0.85, wrist=False), R((-0.1, -0.7, -0.6), 0.95, wrist=False),
                 R((-0.2, -0.95, -0.3), 0.95, wrist=False),
                 notes="Ground pound: both fists overhead, dive, double-fist slam. ChargeHold until landing.")
    a.save()
    a = w.anim("Draw", 0.5, mask="upper", notes="Ready the fists: knuckle crack and gauntlet clench, into guard.")
    a.k(0, pose(upper=True, ra=(0, 0, 5, 10), la=(0, 0, -5, 10)), "Cubic", "Out")
    a.k(0.22, w.P(upper=True, R=R((-0.6, -0.3, -0.75), 0.4, wrist=False), L=R((0.6, -0.3, -0.75), 0.4, wrist=False)),
        "Cubic", "InOut")
    a.k(0.5, w.P(upper=True))
    a.m(0.22, "SFX_KnuckleCrack")
    a.save()
    a = w.anim("Sheathe", 0.6, mask="upper", notes="Drop the guard: fist-in-palm salute, hands down.")
    a.k(0, w.P(upper=True), "Cubic", "InOut")
    a.k(0.35, w.P(upper=True, ut=(-10, 0, 0), R=R((-0.5, -0.2, -0.85), 0.45, wrist=False),
                  L=R((0.5, -0.2, -0.85), 0.45, wrist=False)), "Cubic", "InOut")
    a.k(0.6, pose(upper=True, ra=(0, 0, 5, 10), la=(0, 0, -5, 10)))
    a.m(0.42, "SFX_Salute")
    a.save()
    a = w.anim("Special_Counter", 0.9, damaging=True, notes="Weapon special - counter palm (Monk; Grandmaster's "
               "Turning the Tide extends it): a 0.18 s catch window (ParryStart-ParryEnd). If struck, code jumps "
               "to 0.32 (the palm strike) - otherwise the stance relaxes. HitStart/HitEnd are the counter palm.")
    a.k(0, g, "Cubic", "Out")
    catch = w.P(lt=(-4, -30, 0), lt_p=(0, -0.55, 0), ut=(-2, -10, 0), L=R((0.3, 0.3, -0.95), 0.85, wrist=False),
                R=R((-0.3, -0.5, -0.6), 0.5, wrist=False), lh=(-50, 0, 0))
    a.k(0.06, catch, "Linear")
    a.k(0.26, add(catch, "UpperTorso", r=(0, -4, 0)), "Cubic", "In")
    a.k(0.36, w.P(lt=(-10, 15, 0), lt_p=(0, -0.6, 0), ut=(-8, 15, 0), step=0.4, R=R((-0.4, 0.05, -1), 1.0, wrist=False),
                  L=R((0.6, -0.4, -0.3), 0.5, wrist=False), rh=(-60, 0, 0)), "Cubic", "Out")
    a.k(0.55, w.P(lt=(-10, 15, 0), lt_p=(0, -0.58, 0), ut=(-8, 15, 0), step=0.4, R=R((-0.4, 0.0, -1), 0.95, wrist=False),
                  L=R((0.6, -0.4, -0.3), 0.5, wrist=False), rh=(-55, 0, 0)), "Cubic", "InOut")
    a.k(0.9, g)
    a.m(0.04, "ParryStart").m(0.22, "ParryEnd").m(0.32, "HitStart").m(0.42, "HitEnd").m(0.34, "VFX_ChiBurst")
    a.m(0.75, "CancelWindow")
    a.save()
    return w


# =============================================================================================== STAFF
def staff():
    w = WeaponSet("Staff", "Staff", "staff", "medium",
                  stance=dict(lt=(-4, -30, 0), lt_p=(0, -0.38, 0), ut=(-4, -6, 0),
                              feet={"R": (0.65, 0.45, 0, -20), "L": (-0.5, -0.5)}, front="L"),
                  guard_R=H((0.2, -0.45, -0.35), (0.05, 0.4, -1)), two_hand=-1.0, lunge=0.3)
    w.stance_idle("Staff guard (Monk / Starcaller): staff angled up-forward, both hands on the shaft. The "
                  "Starcaller variant reads the same; the star cap glows in code.").save()
    jab, low = "thrust", "sweep_low"
    w.strike("Light_1", jab, notes="End-jab: drive the butt of the staff forward.").save()
    w.strike("Light_2", "overhead", notes="Overhead strike bringing the cap down.").save()
    w.strike("Light_3", low, notes="Low sweep at the ankles (trips light builds).").save()
    a = w.anim("Light_4", 0.85, damaging=True, notes="Finisher: spinning staff strike (keys every 90 degrees).")
    g = w.guard()
    a.k(0, g, "Cubic", "Out")
    for t, yaw in ((0.16, -60), (0.27, 30), (0.38, 120), (0.49, 210), (0.58, 290)):
        a.k(t, w.P(lt=(-6, yaw, 0), lt_p=(0, -0.5, 0), ut=(-4, 15, 0), R=H((0.3, -0.2, -0.75), (0.7, 0.1, -0.7)),
                   feet=spin_feet(yaw)), "Linear" if t > 0.2 else "Cubic", "In")
    a.k(0.85, w.P(lt=(-4, 330, 0), feet=spin_feet(330, (0.65, 0.45), (-0.5, -0.5))))
    a.m(0.25, "HitStart").m(0.55, "HitEnd").m(0.23, "SFX_Swing").m(0.25, "VFX_Trail").m(0.75, "CancelWindow")
    a.save()
    w.strike("Heavy", "overhead", "heavy", notes="Heavy: staff raised high in both hands, crashing overhead "
             "slam. Feintable before FeintWindowEnd.").save()
    a = w.anim("Heavy_Charged", 1.6, damaging=True, projectile=True, notes="Charged: lift the staff overhead and "
               "channel (Starcaller: the cap gathers starlight), then slam the butt into the ground releasing a "
               "nova ring. Hold at ChargeHold.")
    a.k(0, g, "Cubic", "Out")
    raise_ = w.P(lt=(4, -10, 0), lt_p=(0, -0.3, 0), ut=(8, -4, 0), R=H((0.1, 1.15, -0.1), (0, 1, -0.3)), two_hand=0.9)
    a.k(0.3, raise_, "Cubic", "InOut")
    a.k(0.9, add(raise_, "UpperTorso", r=(4, 0, 0)), "Cubic", "In")
    a.k(1.02, w.P(lt=(-15, 0, 0), lt_p=(0, -0.8, 0), ut=(-15, 0, 0), R=H((0.05, -0.5, -0.75), (0, -1, -0.05)),
                  two_hand=0.9), "Cubic", "Out")
    a.k(1.6, g)
    a.m(0.3, "ChargeHold").m(0.6, "FeintWindowEnd").m(0.9, "ChargeFull").m(1.0, "HitStart").m(1.02, "Release")
    a.m(1.02, "Impact").m(1.02, "VFX_NovaRing").m(1.15, "HitEnd").m(1.4, "CancelWindow")
    a.save()
    w.air(cut="overhead").save()
    w.plunge(H((0.1, 1.1, 0.05), (0, 1, 0.1)), H((0.05, -0.4, -0.8), (0, -1, -0.1)),
             H((0.05, -0.6, -0.7), (0, -1, 0.05))).save()
    back = R((0.35, 0.9, 0.35), 0.75, (-0.7, -0.4, 0.6))
    w.draw(back, "Staff from the back, twirled into guard.", length=0.6, show=0.2).save()
    w.sheathe(back, "Twirl and seat on the back.", length=0.65, hide=0.45).save()
    a = w.anim("Special_Cast", 1.0, projectile=True, notes="Weapon special - staff cast (Starcaller Starbolt base): "
               "sweep the staff up, point the cap at the target, Release fires the power. Telegraph 0.3 s.")
    a.k(0, g, "Cubic", "Out")
    a.k(0.3, w.P(lt=(0, -40, 0), ut=(6, -20, 0), R=R((0.3, 0.9, 0.3), 0.85, (0, 0.8, 0.6)), two_hand=False,
                 la=(60, 0, -40, 40)), "Cubic", "In")
    a.k(0.4, w.P(lt=(-6, 10, 0), ut=(-6, 15, 0), step=0.3, R=R((-0.2, 0.3, -1), 1.0, (0, 0.2, -1)), two_hand=False,
                 la=(40, 0, -60, 20)), "Cubic", "Out")
    a.k(0.6, w.P(lt=(-6, 10, 0), ut=(-6, 15, 0), step=0.3, R=R((-0.2, 0.25, -1), 0.98, (0, 0.15, -1)), two_hand=False,
                 la=(40, 0, -60, 20)), "Cubic", "InOut")
    a.k(1.0, g)
    a.m(0.3, "VFX_CastGather").m(0.4, "Release").m(0.4, "SFX_Cast").m(0.8, "CancelWindow")
    a.save()
    return w


# ========================================================================================= SWORD+SHIELD
def sword_shield():
    def SH(grip, seed=(70, -35, 50, 60, (0, 0, 0))):
        """Shield arm: forearm across the chest so the plate on its outside faces forward."""
        return dict(grip=V(*grip), aim=(0, 1, 0), edge=(-1, 0, 0), wrist=False, seed=seed)
    shield_up = SH((-0.15, 0.4, -0.8))
    w = WeaponSet("SwordShield", "SwordShield", "sword_shield", "medium",
                  stance=dict(lt=(-4, -14, 0), lt_p=(0, -0.36, 0), ut=(-4, 4, 0),
                              feet={"R": (0.6, 0.4, 0, -15), "L": (-0.55, -0.45)}, front="L"),
                  guard_R=R((0.15, -0.4, -0.9), 0.65, (0.0, 0.55, -1), (40, 0, 10, 60, (0, 0, 0))),
                  guard_L=shield_up, lunge=0.3)
    w.stance_idle("Knight sword-and-shield: shield forward covering the chest, sword cocked behind it. Heavy, "
                  "patient breathing.").save()
    o = dict(other=shield_up)
    w.strike("Light_1", "diag_down", notes="Cut from behind the shield.", **o).save()
    w.strike("Light_2", "horiz_fore", notes="Flat cut around the shield's edge.", **o).save()
    w.strike("Light_3", "thrust", notes="Thrust over the shield rim.", **o).save()
    w.strike("Light_4", "overhead", combo=False, step=0.5, timing=(0.16, 0.26, 0.38, 0.62),
             notes="Finisher: overhead chop with a step.", **o).save()
    w.strike("Heavy", "overhead", "heavy", notes="Heavy overhead; the shield swings wide for balance. Feintable "
             "before FeintWindowEnd.", **o).save()
    w.charged("Heavy_Charged", "thrust", notes="Charged: crouch behind the shield, sword drawn back, release a "
              "driving thrust. Hold at ChargeHold.").save()
    w.air(**{}).save()
    w.plunge(R((0.05, 1, 0.1), 0.85, (0, 1, 0.15)), R((-0.2, -0.6, -0.8), 0.95, (0, -1, -0.15)),
             R((-0.2, -0.85, -0.5), 0.95, (0, -1, 0.1))).save()
    sheath = R((-0.75, -0.75, -0.2), 0.85, (-0.3, -0.5, 0.8))
    w.draw(sheath, "Draw the sword while bringing the shield up.").save()
    w.sheathe(sheath, "Sheathe the sword; shield drops to the side.").save()
    block = SH((-0.1, 0.95, -0.8), (78, -22, 57, 51, (0, 0, 0)))
    a = w.anim("Block", 1.6, loop=True, mask="upper", notes="Shield block (Knight; Plate-Born drains 25% less "
               "posture). Shield raised to the face, sword tucked. Use instead of Combat/Block_Idle.")
    b0 = w.P(upper=True, L=block, ut=(-8, -10, 0), R=R((0.4, -0.5, 0.75), 0.7, (0, 0.6, -1)))
    a.k(0, b0).k(0.8, add(b0, "UpperTorso", r=(1.5, 0, 0))).close_loop()
    a.save()
    a = w.anim("Special_Shield_Bash", 0.7, damaging=True, notes="Weapon special - Shield Bash (Knight skill base): "
               "shove the shield forward with the shoulder behind it; 0.6 s stun on hit, posture damage. "
               "Beats block (counts as a guard-break).")
    a.k(0, w.guard(), "Cubic", "Out")
    a.k(0.16, w.P(lt=(-6, -35, 0), lt_p=(0, -0.5, 0), ut=(-4, -15, 0), L=SH((-0.4, 0.2, -0.35))), "Cubic", "In")
    a.k(0.26, w.P(lt=(-12, -5, 0), lt_p=(0, -0.6, 0), ut=(-10, -5, 0), step=0.55, L=SH((0.05, 0.1, -1.35))),
        "Cubic", "Out")
    a.k(0.42, w.P(lt=(-12, -8, 0), lt_p=(0, -0.58, 0), ut=(-10, -6, 0), step=0.55, L=SH((0.0, 0.1, -1.25))),
        "Cubic", "InOut")
    a.k(0.7, w.guard())
    a.m(0.15, "SFX_Swing").m(0.2, "HitStart").m(0.32, "HitEnd").m(0.26, "Impact").m(0.26, "SFX_ShieldBash")
    a.m(0.58, "CancelWindow")
    a.save()
    return w


SETS = [sword, katana, greatsword, dagger, spear, scythe, fist, staff, sword_shield]


def build(only_names=None):
    for f in SETS:
        if only_names and f.__name__ not in only_names:
            continue
        f()


if __name__ == "__main__":
    import sys as _s
    build(_s.argv[1:] or None)
    report()
