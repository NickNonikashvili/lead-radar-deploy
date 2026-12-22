"""Mansa Musa (Historical, the royal gold staff in the right hand): The Gold of Mali.

  M1   four: a left straight punch in a burst of gold dust, a pommel punch with the staff's butt, a dropping left
       hammerfist from a hop, and a one-handed backhand diagonal from over the left shoulder that scatters coins.
  Z    The Atlas Nugget: the Catalan Atlas pose (nugget held up to the world), a bowler's wind-up, an underhand
       bowl that lobs it 45 studs, the staff thumped as it bounces and bursts; arms opened magnanimously. Hold
       (Pay 20): the nugget swells into a boulder shoved rolling 50 studs.
  X    Staffs of Gold Before Him: staff raised in proclamation, the heralds go ahead; he surfs the river of gold
       dust side-on, hops up at the end and drives the staff butt into the ground among the heralds' staffs.
       Hold (Pay 30): a slam where he stands, a beckon to his allies, the stream carries them, a second slam.
  C    The Cairo Market: arms out as a pair of scales, tipping left and right; the scale crashes, he presses the
       market down, then jerks both arms up as the geysers erupt. Recast on hit (Second Wave): the staff whirled
       for a second wave. Hold (Borrow): a purse dropped into his palm, the debt signed in the air.
  V    The Caravan Circles the King: the staff planted and a hand circling overhead, then a procession turn in
       four quarter-steps (each tap shoves the ring). Recast (Drive Out): both arms flung wide to drive the ring
       out. Hold (Pay 40): the ring swept outward with an open palm, the camels kneel and burst their bags.
  F    Twelve Years of Cheap Gold: rises on a throne of gold dust, flings five handfuls from the throne, stands on
       it with the staff lifted, hauls the bullion down out of the sky, sits enthroned again, descends.
  Awaken  The King on the Catalan Atlas: a deep bow with a hand on his heart, the crown lifted high and lowered
       onto his head, then up into the air turning slowly with the nugget held up to the world.
"""
from powers_v4_lib import *  # noqa: F401,F403

HIP_L = (-0.35, -0.85, 0.2, 0.55)
HEART_L = (0.35, -0.2, -0.45, 0.4)                       # left hand flat on his chest
STAFF_UP = dict(R=(0.4, -0.45, -0.3, 0.72), aim=(0, 1, 0.03), one_hand=True)   # staff planted at his right side

# =========================================================================================== M1: royal staff
M1 = [
    # 1. a left straight punch from the hip, the staff upright in his right hand
    Clip([
        K(0.13, S(lt=(2, -24, 0), lt_p=(0, -0.45, 0), ut=(2, -14, 0), L=(-0.3, -0.35, -0.3, 0.5),
                  feet=lunge("L", 0.9), **STAFF_UP)),
        K(0.08, S(lt=(-12, 26, 0), lt_p=(0, -0.6, 0), ut=(-6, 22, 0), L=(0.05, 0.1, -1, 1),
                  feet=lunge("L", 1.4), **STAFF_UP), snap=0.2, hitstop=0.06, hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.4, color="main", motif="dust"),
              FX("ring", anchor="hand_l", radius=3, width=0.5, dur=0.3, air=True, color="second")]),
        K(0.16, S(lt=(-8, 20, 0), lt_p=(0, -0.55, 0), ut=(-2, 16, 0), L=(0.0, 0.0, -0.9, 0.88),
                  feet=lunge("L", 1.35), **STAFF_UP), hold=0.08),
    ], notes="A left straight punch in a puff of gold dust."),
    # 2. the pommel punch: the staff run back over the shoulder and its butt driven forward
    Clip([
        K(0.12, S(lt=(6, 20, 0), lt_p=(0, -0.4, 0), ut=(4, 14, 0), R=(0.55, -0.1, 0.4, 0.55), aim=(0, -0.6, -0.8),
                  one_hand=True, L=(-0.2, 0.1, -0.8, 0.7), feet=lunge("R", 0.8))),
        K(0.08, S(lt=(-14, -24, 0), lt_p=(0, -0.62, 0), ut=(-6, -20, 0), R=(0.1, 0.05, -1, 1), aim=(0, 0.45, 0.9),
                  one_hand=True, L=(-0.5, -0.3, 0.3, 0.75), feet=lunge("R", 1.4)), snap=0.2, hitstop=0.06,
          hit=True, mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="hand_r", size=1.4, count=12, dur=0.4, color="main", motif="dust"),
              FX("ring", anchor="hand_r", radius=3.5, width=0.5, dur=0.3, air=True, color="second")]),
        K(0.16, S(lt=(-8, -20, 0), lt_p=(0, -0.55, 0), ut=(-2, -14, 0), R=(0.15, 0.0, -0.9, 0.9), aim=(0, 0.5, 0.85),
                  one_hand=True, L=(-0.5, -0.4, 0.25, 0.75), feet=lunge("R", 1.35)), hold=0.08),
    ], notes="The pommel punch: the staff's butt driven forward, its head over his shoulder."),
    # 3. a hop, the left fist raised high, dropped down like a hammer as he lands low
    Clip([
        K(0.13, S(lt=(10, 0, 0), lt_p=(0, 0.9, 0), ut=(10, 0, 0), L=(-0.15, 1, 0.1, 0.9), feet=air(0.5, 0.4),
                  air=True, **STAFF_UP)),
        K(0.1, S(lt=(-24, 4, 0), lt_p=(0, -0.85, 0), ut=(-12, 6, 0), head=(12, 0, 0), L=(0.05, -0.65, -0.75, 1),
                 feet=wide(1.0, 0.2), **STAFF_UP), ease="in", snap=0.15, hitstop=0.06, hit=True,
          mark="ComboWindow@+0.1",
          fx=[FX("burst", anchor="front", dist=3, size=1.6, count=14, dur=0.45, color="main", motif="dust"),
              FX("ring", anchor="front", dist=3, radius=4, width=0.6, dur=0.4, color="second")]),
        K(0.15, S(lt=(-16, 4, 0), lt_p=(0, -0.7, 0), ut=(-6, 4, 0), L=(0.0, -0.75, -0.6, 0.9), feet=wide(0.95, 0.2),
                  **STAFF_UP), hold=0.06),
    ], notes="A hop and a dropping left hammerfist."),
    # 4. a one-handed backhand: the staff raised high over his left shoulder, ripped down across to the right
    #    on a long step, a fan of coins flung off its head
    Clip([
        K(0.18, S(lt=(8, 34, 0), lt_p=(0, -0.3, 0), ut=(8, 22, 0), head=(0, -24, 0), R=(-0.45, 0.8, -0.25, 0.9),
                  aim=(-0.55, 0.7, 0.35), one_hand=True, L=(0.2, -0.3, -0.7, 0.7), feet=lunge("R", 0.9)),
          hold=0.06, tremble=1.0),
        K(0.06, S(lt=(-6, 0, 0), lt_p=(0, -0.55, 0), ut=(-2, 0, 0), R=(0.1, 0.35, -0.95, 1), aim=(0.1, 0.4, -0.9),
                  one_hand=True, L=(-0.3, -0.4, -0.3, 0.7), feet=lunge("R", 1.2)), ease="linear"),
        K(0.08, S(lt=(-20, -40, 0), lt_p=(0, -0.95, 0), ut=(-8, -26, 0), head=(10, 24, 0), R=(0.8, -0.5, -0.35, 1),
                  aim=(0.8, -0.5, -0.3), one_hand=True, L=(-0.7, 0.1, 0.4, 0.9), feet=lunge("R", 1.6)),
          snap=0.2, hitstop=0.1, hit=True,
          fx=[FX("slash", anchor="root", radius=11, arc=180, tilt=-50, spin=-1, width=1.6, dur=0.3, color="main",
                 particles=True),
              FX("burst", anchor="front", dist=6, size=2.4, count=26, dur=0.8, color="main", motif="coin"),
              FX("burst", anchor="front", dist=4, size=1.6, count=14, dur=1.0, color="second", motif="dust"),
              FX("shake", intensity=0.35, dur=0.25)]),
        K(0.22, S(lt=(-14, -34, 0), lt_p=(0, -0.85, 0), ut=(-4, -20, 0), head=(6, 20, 0), R=(0.75, -0.6, -0.2, 0.95),
                  aim=(0.7, -0.6, -0.2), one_hand=True, L=(-0.7, 0.0, 0.35, 0.9), feet=lunge("R", 1.55)), hold=0.22),
    ], notes="A one-handed backhand diagonal from over the left shoulder; coins scatter (slows)."),
]

# =========================================================================================== Z: The Atlas Nugget
_ATLAS = S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), L=(-0.2, 1, -0.2, 0.95), feet=stand(0.6),
           **STAFF_UP)
_BOWL_BACK = S(lt=(-16, 24, 0), lt_p=(0, -0.7, 0), ut=(-4, 14, 0), head=(6, -20, 0), L=(-0.3, -0.65, 0.7, 0.95),
               R=(0.75, -0.1, -0.4, 0.9), aim=(0.4, 0.85, 0.1), one_hand=True, feet=lunge("R", 1.2))
_BOWL = S(lt=(-24, -10, 0), lt_p=(0, -0.85, 0), ut=(-8, -6, 0), head=(14, 6, 0), L=(0.0, 0.3, -0.95, 1),
          R=(0.7, -0.3, 0.3, 0.9), aim=(0.3, 0.9, 0.2), one_hand=True, feet=lunge("R", 1.55))
_OPEN = S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), L=(-0.85, 0.2, -0.4, 0.95), lw=(0, 0, 60),
          R=(0.85, 0.15, -0.35, 0.95), aim=(0.3, 1, 0), one_hand=True, feet=stand(0.7))
Z = Move(
    tap=Clip([
        # the Catalan Atlas pose: the nugget held up to the world, the staff planted, chin high
        K(0.18, _ATLAS, ease="inout", hold=0.08, sfx=["mansa_musa/nugget_glint"],
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.4, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.6, color="core", motif="coin")]),
        # the bowler's wind-up: the left arm swung back low, the staff held out for balance
        K(0.16, _BOWL_BACK, label="gather", hold=0.12, tremble=1.3,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.3, color="main")]),
        # the underhand bowl: the nugget lobbed 45 studs
        K(0.1, _BOWL, snap=0.15, mark="Release", label="release", sfx=["mansa_musa/nugget_lob"],
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=45, speed=110, lob=True, trail=True, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="dust")]),
        K(0.14, S(lt=(-18, -8, 0), lt_p=(0, -0.95, 0), ut=(-4, -4, 0), head=(4, 0, 0), L=(0.0, 0.7, -0.7, 1),
                  R=(0.7, -0.3, 0.3, 0.9), aim=(0.3, 0.9, 0.2), one_hand=True, feet=lunge("R", 1.6)), ease="out"),
        # it bounces once and bursts into a gold patch: he thumps the staff down with it
        K(0.14, S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(2, 0, 0), R=(0.3, -0.2, -0.55, 0.65), aim=(0, -1, -0.1),
                  L=(-0.35, 0.35, -0.7, 0.85), feet=lunge("R", 1.25)), ease="in", hit=True, tier="Light", hold=0.1,
          sfx=["mansa_musa/nugget_burst", "mansa_musa/inflation"],
          fx=[FX("burst", anchor="front", dist=45, size=4.0, count=36, dur=1.0, color="main", motif="coin"),
              FX("ring", anchor="front", dist=45, radius=8, width=1.4, dur=0.6, color="second"),
              FX("zone", anchor="front", dist=45, radius=8, dur=6.0, color="main"),
              FX("ring", anchor="feet", radius=5, width=0.8, dur=0.4, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        Tail("Arms opened wide: take it, there is plenty."),
        K(0.35, _OPEN, ease="inout", hold=0.45,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="coin")]),
    ], notes="The Atlas pose, a bowler's wind-up, an underhand lob, the staff thumped as it bounces and bursts "
             "(stage 1, 1.1 s); arms open wide."),
    release=Clip([
        K(0, _BOWL_BACK),
        # (Pay 20 Gold) the nugget swells into a boulder: he gets both hands under it, low...
        K(0.2, S(lt=(-24, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.3, -0.6, -0.6, 0.8),
                 L=(-0.3, -0.6, -0.6, 0.8), aim=(0.3, 1, 0.2), one_hand=True, feet=lunge("L", 1.3)), ease="out",
          fx=[FX("charge", anchor="hands", size=4.0, dur=0.4, color="main"),
              FX("burst", anchor="hands", size=2.6, count=22, dur=0.6, color="main", motif="coin")]),
        # ...and shoves it rolling away: 50 studs, flattening everyone, a gold trail behind it
        K(0.12, S(lt=(-20, 0, 0), lt_p=(0, -0.72, 0), ut=(-8, 0, 0), head=(8, 0, 0), R=(0.25, 0.0, -1, 1),
                  L=(-0.25, 0.0, -1, 1), aim=(0.3, 1, 0.2), one_hand=True, feet=lunge("L", 1.75)), snap=0.2,
          hit=(0.25, 0.35), tier="Medium", mark="Release", sfx=["mansa_musa/boulder_roll"],
          fx=[FX("projectile", anchor="front", dist=3, size=8.0, range=50, speed=45, trail=True, color="main"),
              FX("trail", anchor="front", dist=3, dur=1.4, width=6.0, color="second"),
              FX("burst", anchor="front", dist=3, size=3.0, count=26, dur=0.8, color="main", motif="dust"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.2, S(lt=(-16, 0, 0), lt_p=(0, -0.7, 0), ut=(-6, 0, 0), head=(6, 0, 0), R=(0.25, -0.05, -0.95, 0.95),
                 L=(-0.25, -0.05, -0.95, 0.95), aim=(0.3, 1, 0.2), one_hand=True, feet=lunge("L", 1.7)), ease="out",
          hold=0.25),
        K(0.35, _OPEN, ease="inout", hold=0.3),
    ], notes="Hold (Pay 20 Gold): the nugget swells into a boulder, shoved rolling 50 studs - knockdown and a gold "
             "trail of Inflation."),
    strike=strike("circle", knock="back", power=7, radius=8, centre=45),
    release_strike=strike("line", knock="down", power=6, at="Release", reach=50, width=8),
    hold_fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="coin")],
)

# =========================================================================================== X: Staffs of Gold
_SURF = dict(lt_p=(0, 0.75, 0), ut=(0, -20, 0), head=(0, -50, 0), R=(0.5, 0.25, 0.65, 0.9), aim=(0.3, 0.6, 0.7),
             one_hand=True, L=(-0.25, 0.1, -0.95, 0.92), feet=wide(0.95), air=True)
_LOW = S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), R=(0.2, -0.2, -0.6, 0.6), aim=(-1, 0.05, 0),
         feet=squat(0.9))
_SLAM = S(lt=(-12, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.05, -0.15, -0.55, 0.62),
          aim=(0, 1, 0.1), feet=squat(1.0))      # the butt driven into the ground, the head of the staff up
_HEART = S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-10, 0, 0), L=HEART_L, feet=stand(0.65), **STAFF_UP)


def _slam_fx(dist=0):
    return [FX("spikes", anchor="feet", pattern="ring", length=12, count=10, height=10, dur=1.1, color="second"),
            FX("ring", anchor="feet", radius=12, width=2.0, count=2, dur=0.6, color="main"),
            FX("burst", anchor="feet", size=3.0, count=30, dur=0.8, color="second", motif="star"),
            FX("zone", anchor="feet", radius=8, dur=6.0, color="second"),
            FX("shake", intensity=0.6, dur=0.3)]


X = Move(
    tap=Clip([
        # proclamation: the staff raised high, the free hand sweeping the heralds ahead
        K(0.16, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.15, 1, 0, 0.95),
                  aim=(0, 1, 0.05), one_hand=True, L=(-0.2, -0.1, -1, 1), feet=lunge("L", 1.0)), ease="inout",
          hold=0.06, sfx=["mansa_musa/herald_horns"],
          fx=[FX("summon", anchor="front", dist=6, count=5, size=4, dur=1.6, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.7, color="second", motif="star")]),
        # he gathers low and dissolves
        K(0.12, _LOW, label="gather", hold=0.1, tremble=1.6,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.3, color="second")]),
        # he surfs forward side-on on a river of gold dust (untargetable for the first 0.4 s)
        K(0.12, S(lt=(-8, 70, -6), **_SURF), mark=["VFX_Dash", "IFrameStart"], label="release",
          sfx=["mansa_musa/dust_surf"],
          fx=[FX("trail", anchor="root", dur=0.7, width=4.0, afterimages=6, color="second"),
              FX("burst", anchor="feet", size=2.0, count=20, dur=0.8, color="second", motif="dust")]),
        K(0.28, S(lt=(-4, 76, -12), **dict(_SURF, lt_p=(0, 0.95, 0))), ease="inout", mark="IFrameEnd",
          fx=[FX("burst", anchor="feet", size=2.2, count=20, dur=0.8, color="main", motif="dust")]),
        # up off the river at the end, the staff lifted upright in both hands
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 1.9, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.05, 0.9, -0.3, 0.95),
                  aim=(0, 1, 0.05), feet=air(0.5, 0.5), air=True), mark="VFX_Arrive"),
        # the slam: the butt driven into the ground, the heralds' staffs strike in a ring (launch 8 studs)
        K(0.1, _SLAM, ease="in", hit=True, tier="Heavy", hold=0.12,
          sfx=["mansa_musa/staff_slam", "mansa_musa/inflation"], fx=_slam_fx()),
        Tail("He rises with the staff planted, a hand on his heart."),
        K(0.35, _HEART, ease="inout", hold=0.5),
    ], notes="Proclamation, a side-on surf on the river of gold, a hop and the staff driven into the ground among the "
             "heralds' staffs (stage 1, 1.2 s)."),
    release=Clip([
        K(0, _LOW),
        # (Pay 30 Gold) a first slam where he stands: the procession forms, and he beckons his allies aboard...
        K(0.1, _SLAM, ease="in", hit=True, tier="Medium", hold=0.06, sfx=["mansa_musa/staff_slam"], fx=_slam_fx()),
        K(0.2, S(lt=(4, -30, 0), lt_p=(0, -0.3, 0), ut=(6, -24, 0), head=(0, 40, 0), L=(-0.6, 0.55, 0.5, 0.9),
                 R=(0.3, -0.15, -0.55, 0.62), aim=(-1, 0.1, 0), one_hand=True, feet=lunge("L", 1.0)), ease="out",
          fx=[FX("summon", anchor="root", dist=-4, count=3, size=4, dur=1.2, color="main")]),
        # ...the stream carries them all 35 studs...
        K(0.12, S(lt=(-8, 70, -6), **_SURF), mark="VFX_Dash", sfx=["mansa_musa/dust_surf"],
          fx=[FX("trail", anchor="root", dur=0.7, width=5.0, afterimages=6, color="second")]),
        K(0.28, S(lt=(-4, 76, -12), **dict(_SURF, lt_p=(0, 0.95, 0))), ease="inout"),
        K(0.14, S(lt=(8, 0, 0), lt_p=(0, 1.9, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.05, 0.9, -0.3, 0.95),
                  aim=(0, 1, 0.05), feet=air(0.5, 0.5), air=True), mark="VFX_Arrive"),
        # ...and the staffs slam at the far end too
        K(0.1, _SLAM, ease="in", hit=True, tier="Heavy", hold=0.12,
          sfx=["mansa_musa/staff_slam", "mansa_musa/inflation"], fx=_slam_fx()),
        K(0.35, _HEART, ease="inout", hold=0.35),
    ], notes="Hold (Pay 30 Gold): a slam where he stands, a beckon to up to 3 allies, the stream carries them 35 "
             "studs and the staffs slam again at the far end."),
    strike=strike("circle", knock="up", power=10, radius=12),
    motion=dash("VFX_Dash", "VFX_Arrive", 35),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="second"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Cairo Market
_SCALE = dict(lt_p=(0, -0.2, 0), ut=(4, 0, 0), aim=(0, 1, 0.03), one_hand=True, lw=(0, 0, 70), feet=stand(0.7))
_PALM = S(lt=(2, 10, 0), lt_p=(0, -0.25, 0), ut=(4, 8, 0), head=(8, -10, 0), L=(-0.25, -0.15, -0.7, 0.62),
          lw=(0, 0, 70), feet=stand(0.7), **STAFF_UP)
C = Move(
    tap=Clip([
        # arms out as the scales of the market, tipping left and right
        K(0.16, S(lt=(2, 0, 0), R=(0.92, 0.0, -0.25, 0.95), L=(-0.92, 0.0, -0.25, 0.95), **_SCALE), ease="inout",
          sfx=["mansa_musa/scale_tip"]),
        K(0.14, S(lt=(0, 0, 10), R=(0.85, 0.4, -0.25, 0.95), L=(-0.85, -0.4, -0.25, 0.95), **_SCALE), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.5, color="second", motif="coin")]),
        K(0.14, S(lt=(0, 0, -10), R=(0.85, -0.4, -0.25, 0.95), L=(-0.85, 0.4, -0.25, 0.95), **_SCALE), ease="inout",
          sfx=["mansa_musa/scale_tip"],
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.5, color="second", motif="coin")]),
        # the scale crashes: both palms pressed down on the market, deep - every patch glows brighter (0.4 s)
        K(0.14, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.25, -0.6, -0.7, 0.88),
                  aim=(0, -0.6, -0.8), one_hand=True, L=(-0.25, -0.6, -0.7, 0.88), lw=(-40, 0, 0), feet=squat(1.0)),
          ease="in", label="gather", hold=0.22, tremble=2.0,
          fx=[FX("zone", anchor="feet", radius=50, dur=0.5, color="second"),
              FX("ring", anchor="feet", radius=50, width=1.2, dur=0.5, color="main"),
              FX("shake", intensity=0.3, dur=0.3)]),
        # he jerks both arms up: the geysers of coins erupt from every patch
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, 0.7, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.3, 1, -0.1, 1),
                 aim=(0.1, 1, 0), one_hand=True, L=(-0.3, 1, -0.1, 1), feet=air(0.5, 0.2), air=True), snap=0.15,
          hit=True, tier="Medium", label="release", sfx=["mansa_musa/coin_geyser"],
          fx=[FX("pillar", anchor="front", dist=14, radius=5, height=40, dur=0.8, color="second"),
              FX("pillar", anchor="front", dist=30, radius=5, height=40, dur=0.8, color="second", delay=0.12),
              FX("pillar", anchor="front", dist=-12, radius=5, height=40, dur=0.8, color="second", delay=0.24),
              FX("burst", anchor="front", dist=14, size=4.0, count=40, dur=1.2, color="second", motif="coin"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.16, S(lt=(4, 0, 0), lt_p=(0, -0.45, 0), ut=(6, 0, 0), head=(-12, 0, 0), R=(0.4, 0.85, -0.1, 0.95),
                  aim=(0.1, 1, 0), one_hand=True, L=(-0.4, 0.85, -0.1, 0.95), feet=wide(0.9)), ease="in", mark="Land",
          hold=0.08),
        Cut("Second Wave", window=1.0, on_hit=True,
            strike=strike("circle", knock="up", power=8, radius=50),
            notes="Hit-confirm, while they are still in the air: a whirl of the staff and every crashed spot erupts "
                  "once more under whoever is above it (a juggle, Payoff) - but those spots refund no Gold. Juggle "
                  "them now, or keep the 5 Gold per patch for a Payment."),
        # a whirl with the staff out flat: the second wave of geysers round him
        K(0.32, S(lt=(-8, 0, 0), lt_p=(0, -0.8, 0), R=(1, 0.05, -0.2, 1), aim=(1, 0.05, -0.2), one_hand=True,
                  L=(-0.85, 0.3, -0.2, 0.9), feet=wide(1.05)), ease="in", spin=-360, hit=(-0.22, -0.12),
          tier="Medium", payoff=True, sfx=["mansa_musa/staff_whirl", "mansa_musa/coin_geyser"],
          fx=[FX("pillar", anchor="front", dist=22, radius=5, height=40, dur=0.8, color="main", delay=-0.2),
              FX("pillar", anchor="front", dist=40, radius=5, height=40, dur=0.8, color="main"),
              FX("slash", anchor="root", radius=12, arc=360, tilt=6, spin=-1, width=1.6, dur=0.4, color="second",
                 particles=True, delay=-0.3),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="second", motif="coin")]),
        K(0.14, S(lt=(-6, 0, 0), lt_p=(0, -0.75, 0), R=(0.95, 0.15, -0.25, 1), aim=(1, 0.15, -0.2), one_hand=True,
                  L=(-0.8, 0.3, -0.25, 0.9), feet=wide(1.05)), ease="out", hold=0.1),
        Tail("He cups a hand and catches the coins as they rain back down, looking up."),
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(16, 0, 0), L=(0.1, -0.3, -0.75, 0.62),
                  lw=(0, 0, 70), feet=stand(0.7), **STAFF_UP), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=1.8, color="second", motif="coin")]),
    ], notes="Arms as tipping scales, the crash pressed down, arms jerked up as the geysers erupt (stage 1, 1.2 s); "
             "recast on hit: Second Wave - a whirl, the geysers again."),
    charge=Clip([
        K(0, _PALM, mark="VFX_ChargeLoop"),
        # Borrow: the open palm held out to the moneylenders, fingers beckoning for more
        K(0.4, tweak(_PALM, L=(-0.25, -0.1, -0.75, 0.66), head=(10, -14, 0)), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.0, count=6, dur=0.4, color="main", motif="coin")]),
        K(0.4, _PALM, ease="inout"),
    ], loop=True, notes="Hold loop (Borrow): an open palm held out to the moneylenders, beckoning."),
    release=Clip([
        K(0, _PALM),
        # a heavy purse drops into his palm and his arm dips with the weight: +50 Gold...
        # (a contact the clip needs, made harmless by the release_strike's damage=False: spilled coins at his feet)
        K(0.12, tweak(_PALM, lt_p=(0, -0.4, 0), L=(-0.25, -0.4, -0.65, 0.6), head=(16, -12, 0)), ease="in",
          hit=True, tier="Light", sfx=["mansa_musa/debt_signed"],
          fx=[FX("burst", anchor="hand_l", size=2.4, count=24, dur=0.8, color="main", motif="coin"),
              FX("ring", anchor="feet", radius=6, width=0.8, dur=0.5, color="second")]),
        # ...and he signs the debt in the air with the staff tip with a flourish: owes 75
        K(0.2, S(lt=(2, -10, 0), lt_p=(0, -0.3, 0), ut=(4, -8, 0), head=(4, -6, 0), R=(0.55, 0.4, -0.65, 0.9),
                 aim=(0.2, 0.6, -0.8), one_hand=True, L=(-0.2, -0.35, -0.5, 0.55), feet=stand(0.7)), ease="out",
          fx=[FX("trail", anchor="tip", dur=0.6, width=1.0, color="second")]),
        K(0.14, S(lt=(2, -18, 0), lt_p=(0, -0.3, 0), ut=(4, -14, 0), head=(4, -10, 0), R=(0.75, 0.25, -0.55, 0.92),
                  aim=(0.5, 0.4, -0.75), one_hand=True, L=(-0.2, -0.35, -0.5, 0.55), feet=stand(0.7)),
          ease="inout"),
        K(0.12, S(lt=(2, -6, 0), lt_p=(0, -0.3, 0), ut=(4, -4, 0), head=(4, -4, 0), R=(0.45, 0.5, -0.7, 0.9),
                  aim=(0.0, 0.7, -0.7), one_hand=True, L=(-0.2, -0.35, -0.5, 0.55), feet=stand(0.7)), ease="in",
          fx=[FX("burst", anchor="tip", size=1.4, count=10, dur=0.6, color="second", motif="glyph")]),
        # the purse tucked into his robe, a hand patting it
        K(0.3, S(lt=(-2, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(-6, 0, 0), L=HEART_L, feet=stand(0.65),
                 **STAFF_UP), ease="inout", hold=0.35),
    ], notes="Hold (Borrow): a heavy purse drops into his palm (+50 Gold) and he signs the debt in the air with the "
             "staff tip (owes 75 within 10 s)."),
    strike=strike("circle", knock="up", power=10, radius=50),
    release_strike=strike("circle", knock="none", power=0, radius=2, damage=False),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="head", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="glyph")],
)

# =========================================================================================== V: The Caravan
_WALK = dict(R=(0.45, -0.4, -0.3, 0.72), aim=(0, 1, 0.03), one_hand=True, L=(-0.75, 0.5, -0.3, 0.92))
_CIRCLE = S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), L=(-0.1, 1, 0, 0.92), feet=wide(0.85),
            **STAFF_UP)


def _quarter(i, label=None):
    return K(0.2, S(lt=(-2, 0, 0), lt_p=(0, -0.3 - 0.12 * (i % 2), 0), ut=(2, 0, 0), head=(4, 0, 0),
                    feet=stand(0.6) if i % 2 else wide(0.85), **_WALK), ease="inout", spin=-90, hit=True,
             tier="Light", label=label, sfx=["mansa_musa/camel_shove"] if i % 2 == 0 else None,
             fx=[FX("ring", anchor="feet", radius=4, width=0.8, dur=0.4, color="second"),
                 FX("burst", anchor="front", dist=18, size=2.4, count=18, dur=0.8, color="main", motif="dust"),
                 FX("ring", anchor="feet", radius=18, width=1.0, dur=0.6, color="main")])


V = Move(
    tap=Clip([
        # the staff planted before him in both hands: the caravan bells ring and the camels gather
        K(0.22, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.15, -0.2, -0.6, 0.6),
                  aim=(0, 1, 0.05), feet=wide(0.85)), ease="inout", sfx=["mansa_musa/caravan_bells"],
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=18, size=10, strike=0.3, dur=6.4,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=18, width=1.6, dur=6.0, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.8, color="main", motif="dust")]),
        # a hand circling high over his head: the ring starts to turn
        K(0.16, _CIRCLE, label="gather", hold=0.1, tremble=1.0,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.3, color="second")]),
        # the procession: a stately turn in four quarter-steps, each tap of the staff shoving the ring outward
        _quarter(0, label="release"), _quarter(1), _quarter(2), _quarter(3),
        K(0.1, S(lt=(-2, 0, 0), lt_p=(0, -0.3, 0), ut=(2, 0, 0), head=(4, 0, 0), feet=wide(0.85), **_WALK),
          ease="out"),
        Cut("Drive Out", window=1.5,
            strike=strike("circle", knock="back", power=12, radius=26),
            notes="Within 1.5 s: both arms flung wide and the ring lurches out to 26 studs, shoving everyone it "
                  "crosses 12 studs (Payoff) - a bigger shelter for the rest of its time, but with wider gaps. Left "
                  "alone it keeps its tight 18-stud ring."),
        # both arms flung wide: the ring is driven out
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.85, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(1, 0.1, -0.15, 1),
                  aim=(0.7, 0.7, 0), one_hand=True, L=(-1, 0.1, -0.15, 1), feet=wide(1.1)), snap=0.2, hit=True,
          tier="Medium", payoff=True, sfx=["mansa_musa/camel_shove", "mansa_musa/caravan_bells"],
          fx=[FX("ring", anchor="feet", radius=26, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=4.0, count=36, dur=1.2, color="main", motif="coin"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.12, S(lt=(4, 0, 0), lt_p=(0, -0.8, 0), ut=(8, 0, 0), head=(-4, 0, 0), R=(0.95, 0.15, -0.15, 1),
                  aim=(0.7, 0.7, 0), one_hand=True, L=(-0.95, 0.15, -0.15, 1), feet=wide(1.1)), hold=0.12),
        Tail("The king at the centre of his caravan: staff planted, a hand on his heart."),
        K(0.35, _HEART, ease="inout", hold=0.6,
          fx=[FX("zone", anchor="feet", radius=18, dur=2.2, color="second")]),
    ], notes="Staff planted as the camels gather, a hand circling, a four-step procession turn (stage 1, 1.4 s); "
             "recast: Drive Out - arms flung wide, the ring lurches out."),
    release=Clip([
        K(0, _CIRCLE),
        # (Pay 40 Gold) the caravan marches outward: he sweeps the ring out with an open palm, turning...
        K(0.3, S(lt=(0, 20, 0), lt_p=(0, -0.4, 0), ut=(2, 14, 0), head=(0, -20, 0), L=(-0.95, 0.15, -0.1, 1),
                 lw=(0, 0, 70), feet=wide(0.95), **STAFF_UP), ease="out", hit=True, tier="Light",
          sfx=["mansa_musa/caravan_bells"],
          fx=[FX("ring", anchor="feet", radius=10, width=1.6, dur=0.7, color="main")]),
        K(0.5, S(lt=(0, 20, 0), lt_p=(0, -0.45, 0), ut=(2, 14, 0), head=(0, -20, 0), L=(-0.95, 0.2, -0.1, 1),
                 lw=(0, 0, 70), feet=wide(0.95), **STAFF_UP), ease="linear", spin=-180, hit=True, tier="Light",
          fx=[FX("ring", anchor="feet", radius=25, width=2.0, dur=0.7, color="main")]),
        K(0.5, S(lt=(0, 20, 0), lt_p=(0, -0.45, 0), ut=(2, 14, 0), head=(0, -20, 0), L=(-0.95, 0.2, -0.1, 1),
                 lw=(0, 0, 70), feet=wide(0.95), **STAFF_UP), ease="linear", spin=-180, hit=True, tier="Light",
          fx=[FX("ring", anchor="feet", radius=40, width=2.4, dur=0.7, color="main")]),
        # ...then raps the staff down: the camels kneel and burst their saddlebags, 12 patches in a ring
        K(0.12, S(lt=(-14, 0, 0), lt_p=(0, -0.8, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.1, -0.15, -0.55, 0.62),
                  aim=(0, -1, -0.1), L=(-0.4, -0.3, -0.4, 0.7), feet=wide(1.0)), snap=0.15, hit=True,
          tier="Medium", sfx=["mansa_musa/camel_shove", "mansa_musa/inflation"],
          fx=[FX("ring", anchor="feet", radius=40, width=3.0, count=2, dur=0.8, color="main"),
              FX("burst", anchor="feet", size=5.0, count=44, dur=1.4, color="main", motif="coin"),
              FX("shake", intensity=0.5, dur=0.3)]),
        K(0.35, _HEART, ease="inout", hold=0.35),
    ], notes="Hold (Pay 40 Gold): he sweeps the caravan outward with an open palm, turning a full circle as the ring "
             "grows 10 to 40 studs, then raps the staff: the camels kneel and burst 12 gold patches."),
    strike=strike("circle", knock="back", power=12, radius=18),
    release_strike=strike("circle", knock="back", power=15, radius=40),
    hold_fx=[FX("ring", anchor="feet", radius=14, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="main", motif="dust")],
)

# =========================================================================================== F: Cheap Gold
_THRONE = dict(lt_p=(0, 2.2, 0), legs=SEATED, air=True)


def _fling(dt, twist, L, dist):
    return K(dt, S(lt=(-4, twist, 0), ut=(-2, twist * 0.6, 0), head=(4, -twist * 0.4, 0), L=L, **STAFF_UP,
                   **_THRONE), snap=0.2, hit=True, tier="Light", hold=0.12, sfx=["mansa_musa/inflation"],
             fx=[FX("burst", anchor="front", dist=dist, size=4.5, count=34, dur=1.2, color="main", motif="coin"),
                 FX("ring", anchor="front", dist=dist, radius=10, width=1.2, dur=0.6, color="second")])


F = Move(
    tap=Clip([
        # the staff raised high: gold dust swirls up around him
        K(0.4, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0, 0.95),
                 aim=(0, 1, 0.05), one_hand=True, L=(-0.85, 0.2, -0.3, 0.95), feet=wide(0.85)), ease="inout",
          sfx=["mansa_musa/throne_rise"],
          fx=[FX("field", anchor="feet", radius=70, dur=7.0, color="main"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.6, color="main"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.0, color="second")]),
        # the throne of gold dust rises under him: he sits, enthroned in the air (1.2 s windup)
        K(0.5, S(lt=(-2, 0, 0), ut=(2, 0, 0), head=(6, 0, 0), L=(-0.2, -0.7, -0.5, 0.7), **STAFF_UP, **_THRONE),
          ease="inout", hold=0.3, label="gather",
          fx=[FX("hero", shape="rain", species="coins", anchor="feet", dist=10, size=70, strike=1.4, dur=5.0,
                 color="main", color2="second"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.2, color="main", motif="dust"),
              FX("aura", anchor="root", size=1.8, dur=4.0, color="main")]),
        # five handfuls flung from the throne through the 4 s of rain: left, ahead, across to the right, high, near
        _fling(0.14, 22, (-0.85, 0.3, -0.45, 1), 28),
        _fling(0.14, 0, (-0.1, 0.45, -0.9, 1), 40),
        _fling(0.14, -24, (0.6, 0.35, -0.7, 1), 30),
        _fling(0.14, 10, (-0.3, 0.9, -0.3, 1), 55),
        _fling(0.14, -8, (0.25, 0.2, -0.9, 1), 18),
        # he stands up on the throne, the staff lifted overhead in both hands
        K(0.4, S(lt=(14, 0, 0), lt_p=(0, 3.0, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.25, 1, 0, 0.95),
                 aim=(-1, 0.05, 0), feet=stand(0.6), air=True), ease="inout", hold=0.8, tremble=1.6,
          fx=[FX("flash", intensity=0.3, dur=0.2, color="core"),
              FX("rays", anchor="feet", radius=50, count=9, height=160, dur=1.6, color="main")]),
        # he hauls the staff down to his chest: the bullion falls out of the sky
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.1, -0.55, 0.6),
                  aim=(-1, 0, -0.05), feet=wide(0.8), air=True), ease="in", hit=True, tier="Ultimate", payoff=True,
          hold=0.2, mark=["Impact", "VFX_Ultimate"], sfx=["mansa_musa/bullion_drop"],
          fx=[FX("meteor", anchor="front", dist=30, radius=45, count=15, size=6, dur=1.2, color="main"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="main"),
              FX("burst", anchor="front", dist=30, size=9.0, count=55, dur=1.4, color="main", motif="coin"),
              FX("debris", anchor="front", dist=30, count=26, size=2.4, dur=1.8),
              FX("shake", intensity=1.2, dur=0.9)]),
        Tail("Enthroned again, gold staff raised while the gold keeps pouring; the throne sinks and he steps off."),
        K(0.5, S(lt=(-2, 0, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(0.5, 0.85, -0.15, 0.95), aim=(0.1, 1, 0),
                 one_hand=True, L=(-0.2, -0.7, -0.5, 0.7), **_THRONE), ease="inout", hold=0.6,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.2, color="second", motif="coin"),
              FX("zone", anchor="feet", radius=70, dur=8.0, color="main")]),
        K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(-4, 0, 0), L=HIP_L, feet=stand(0.65),
                 **STAFF_UP), ease="inout", mark="Land", hold=0.3),
    ], notes="Rises on a throne of gold dust (1.2 s), flings five handfuls, stands, hauls the bullion down; "
             "enthroned again, steps off."),
    strike=strike("circle", knock="down", power=6, at="VFX_Ultimate", radius=70, centre=0),
    hold_fx=None,
)

# =========================================================================================== Awakening
AWAKEN = Clip([
    # a deep bow, a hand on his heart, the staff planted
    K(0.6, S(lt=(-34, 0, 0), lt_p=(0, -0.3, 0), ut=(-10, 0, 0), head=(-16, 0, 0), L=HEART_L, feet=stand(0.6),
             **STAFF_UP), ease="inout", hold=1.0,
      fx=[FX("rays", anchor="feet", radius=20, count=7, height=150, dur=2.2, color="main")]),
    # the crown lifted high in both hands
    K(0.55, S(lt=(10, 0, 0), lt_p=(0, -0.05, 0), ut=(10, 0, 0), head=(12, 0, 0), R=(-0.1, 1, -0.15, 0.8),
              aim=(0, 1, 0.25), one_hand=True, L=(0.1, 1, -0.15, 0.8), feet=tiptoe(0.55)), ease="inout", hold=0.45,
      sfx=["mansa_musa/nugget_glint"],
      tremble=1.0,
      fx=[FX("hero", shape="emblem", species="crown", anchor="head", size=5, strike=0.9, dur=6.4, color="main",
             color2="second"),
          FX("charge", anchor="hands", size=3.0, dur=0.9, color="main")]),
    # ...and lowered onto his head: the change
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(-0.1, 0.75, -0.2, 0.5),
             aim=(0, 1, 0.2), one_hand=True, L=(0.1, 0.75, -0.2, 0.5), feet=wide(0.8)), ease="in",
      mark=["ModelSwap", "VFX_Awaken"], sfx=["mansa_musa/throne_rise"],
      fx=[FX("flash", intensity=0.9, dur=0.35, color="core"),
          FX("pillar", anchor="feet", radius=8, height=144, dur=1.0, color="main"),
          FX("burst", anchor="root", size=5.4, count=54, dur=1.0, color="core", motif="star"),
          FX("ring", anchor="feet", radius=40, width=4.0, count=3, dur=0.9, color="second"),
          FX("shake", intensity=1.0, dur=0.6)]),
    K(0.1, S(lt=(-6, 0, 0), lt_p=(0, -0.5, 0), ut=(-4, 0, 0), head=(-8, 0, 0), R=(-0.1, 0.75, -0.2, 0.5),
             aim=(0, 1, 0.2), one_hand=True, L=(0.1, 0.75, -0.2, 0.5), feet=wide(0.8)), hold=0.4, tremble=1.2),
    # he floats up, turning slowly, the nugget held up to the world like a small sun
    K(1.0, S(lt=(6, 0, 0), lt_p=(0, 2.4, 0), ut=(8, 0, 0), head=(8, 0, 0), L=(-0.2, 1, -0.2, 0.95),
             R=(0.8, -0.2, -0.3, 0.9), aim=(0.2, 1, 0), one_hand=True, feet=air(0.4, 0.3), air=True),
      ease="inout", spin=360,
      fx=[FX("hero", shape="orb", species="sun", anchor="hand_l", size=3, strike=0.3, dur=4.0, color="main",
             color2="core"),
          FX("aura", anchor="root", size=2.2, dur=5.0, persist=True, color="main"),
          FX("lift", anchor="feet", radius=28, count=30, dur=1.6, color="main")]),
    K(0.2, S(lt=(10, 0, 0), lt_p=(0, 2.7, 0), ut=(10, 0, 0), head=(10, 0, 0), L=(-0.25, 1, -0.1, 1),
             R=(0.85, 0.1, -0.3, 0.95), aim=(0.3, 1, 0), one_hand=True, feet=air(0.45, 0.3), legs=STAR_AIR,
             air=True), hold=0.8, tremble=0.8,
      fx=[FX("field", anchor="feet", radius=44, dur=2.6, color="main"),
          FX("burst", anchor="root", size=3.0, count=26, dur=1.6, color="main", motif="dust")]),
    # he settles to the ground, staff planted, chin high
    K(0.7, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(8, 0, 0), L=HIP_L, feet=stand(0.7), **STAFF_UP),
      ease="inout", mark="Land", hold=0.6,
      fx=[FX("ring", anchor="feet", radius=18, width=2.0, dur=0.8, color="second")]),
], notes="A deep bow, the crown lifted and lowered onto his head, he floats up turning with the nugget held high.")



# =========================================================================================== v5 extras
# The Treasury: whenever a hold Pays its Gold, a coin is flipped up off his left thumb and caught while the price
# pours out of his sleeve (the meter drops). Upper body, over anything.
_PALM_UP = S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(2, 6, 0), head=(10, -10, 0), L=(-0.15, -0.2, -0.5, 0.5),
             lw=(0, 0, 60), feet=stand(0.6), **STAFF_UP)
PAYMENT = Extra("Payment", Clip([
    K(0.1, _PALM_UP, ease="out"),
    K(0.08, tweak(_PALM_UP, L=(-0.15, 0.1, -0.5, 0.55), head=(-6, -6, 0)), ease="out", sfx=["mansa_musa/gold_pay"],
      fx=[FX("burst", anchor="hand_l", size=1.2, count=8, dur=0.5, color="core", motif="coin"),
          FX("burst", anchor="root", size=2.4, count=22, dur=0.9, color="main", motif="coin")]),
    K(0.22, tweak(_PALM_UP, L=(-0.2, 0.05, -0.5, 0.55), head=(-16, -4, 0)), ease="inout"),
    K(0.12, tweak(_PALM_UP, head=(8, -8, 0)), ease="in",
      fx=[FX("burst", anchor="hand_l", size=0.8, count=6, dur=0.3, color="main", motif="spark")]),
], mask="upper", end_rest=False, notes="A Payment: a coin flipped up off his thumb and caught as the price pours out "
                                       "of his sleeve."), role="overlay")

# In debt (C hold, up to 10 s): his head bowed over a little ledger in his left hand, the thumb running down the
# figures with a small shake of the head. Upper body over walking; it ends when the debt is repaid.
_LEDGER = S(lt=(0, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 8, 0), head=(22, 10, 0), L=(0.05, -0.2, -0.45, 0.42),
            lw=(0, 0, 40), feet=stand(0.6), **STAFF_UP)
IN_DEBT = Extra("InDebt", Clip([
    K(0, _LEDGER),
    K(0.3, tweak(_LEDGER, head=(24, 2, 0), L=(0.08, -0.17, -0.45, 0.43)), ease="inout",
      fx=[FX("burst", anchor="hand_l", size=0.6, count=4, dur=0.4, color="second", motif="glyph")]),
    K(0.3, tweak(_LEDGER, head=(20, 18, 0)), ease="inout"),
    K(0.3, _LEDGER, ease="inout"),
], loop=True, mask="upper", notes="In debt: head bowed over a little ledger, a thumb running down the figures."),
    role="overlay")

# Passive, Five Hundred Heralds: an M1 from a player without Iron Will passes through him as drifting gold dust - his
# body slips aside in a puff of dust and settles back, the staff never leaving the ground.
DUST_SLIP = Extra("DustSlip", Clip([
    K(0.1, S(lt=(4, -20, 8), lt_p=(0, -0.3, 0), ut=(6, -14, 6), head=(0, 16, 0), L=(-0.6, 0.1, -0.3, 0.8),
             feet=stand(0.7), **STAFF_UP), ease="out", sfx=["mansa_musa/dust_slip"],
      fx=[FX("burst", anchor="root", size=2.4, count=24, dur=0.7, color="main", motif="dust"),
          FX("trail", anchor="root", dur=0.4, width=2.0, afterimages=3, color="main")]),
    K(0.2, S(lt=(2, -10, 4), lt_p=(0, -0.25, 0), ut=(4, -6, 2), head=(-4, 8, 0), L=(-0.45, -0.3, -0.2, 0.65),
             feet=stand(0.7), **STAFF_UP), ease="out", hold=0.08),
    K(0.25, S(lt=(2, 0, 0), lt_p=(0, -0.2, 0), ut=(4, 0, 0), head=(8, 0, 0), L=HIP_L, feet=stand(0.7), **STAFF_UP),
      ease="inout"),
], notes="Passive: an M1 passes through him as drifting gold dust; he slips aside and settles."), role="passive")


KIT = Kit("Mansa Musa", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN, extras=[PAYMENT, IN_DEBT, DUST_SLIP])
