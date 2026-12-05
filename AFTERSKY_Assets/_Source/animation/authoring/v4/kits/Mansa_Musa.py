"""Mansa Musa (Historical, the royal gold staff in the right hand): The Gold of Mali.

  M1   four: a left straight punch in a burst of gold dust, a pommel punch with the staff's butt, a dropping left
       hammerfist from a hop, and a one-handed backhand diagonal from over the left shoulder that scatters coins.
  Z    The Atlas Nugget: the Catalan Atlas pose (nugget held up to the world), a bowler's wind-up, an underhand
       bowl that lobs it 45 studs, the staff thumped as it bounces and bursts, arms opened magnanimously.
  X    Staffs of Gold Before Him: staff raised in proclamation, the heralds go ahead; he surfs the river of gold
       dust side-on, hops up at the end and drives the staff butt into the ground among the heralds' staffs.
  C    The Cairo Market: arms out as a pair of scales, tipping left and right; the scale crashes, he presses the
       market down, then jerks both arms up as the geysers erupt and whirls the staff for a second wave.
  V    The Caravan Circles the King: the staff planted and a hand circling overhead, then a stately procession turn
       in four quarter-steps (each tap shoves the ring), and both arms flung wide to drive the ring out.
  F    Twelve Years of Cheap Gold: rises on a throne of gold dust, flings three handfuls from the throne, stands on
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
Z = Move(
    tap=Clip([
        # the Catalan Atlas pose: the nugget held up to the world, the staff planted, chin high
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.1, 0), ut=(8, 0, 0), head=(10, 0, 0), L=(-0.2, 1, -0.2, 0.95),
                  feet=stand(0.6), **STAFF_UP), ease="inout", hold=0.35,
          fx=[FX("charge", anchor="hand_l", size=2.2, dur=0.7, color="main"),
              FX("burst", anchor="hand_l", size=1.4, count=12, dur=0.8, color="core", motif="coin")]),
        # the bowler's wind-up: the left arm swung back low, the staff held out for balance
        K(0.25, S(lt=(-16, 24, 0), lt_p=(0, -0.7, 0), ut=(-4, 14, 0), head=(6, -20, 0), L=(-0.3, -0.65, 0.7, 0.95),
                  R=(0.75, -0.1, -0.4, 0.9), aim=(0.4, 0.85, 0.1), one_hand=True, feet=lunge("R", 1.2)),
          label="gather", hold=0.3, tremble=1.3,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="main")]),
        # the underhand bowl: the nugget lobbed 45 studs
        K(0.12, S(lt=(-24, -10, 0), lt_p=(0, -0.85, 0), ut=(-8, -6, 0), head=(14, 6, 0), L=(0.0, 0.3, -0.95, 1),
                  R=(0.7, -0.3, 0.3, 0.9), aim=(0.3, 0.9, 0.2), one_hand=True, feet=lunge("R", 1.55)),
          mark="Release", label="release",
          fx=[FX("projectile", anchor="hand_l", size=3.0, range=45, speed=70, lob=True, trail=True, color="main"),
              FX("burst", anchor="hand_l", size=1.6, count=14, dur=0.5, color="main", motif="dust")]),
        K(0.2, S(lt=(-18, -8, 0), lt_p=(0, -0.95, 0), ut=(-4, -4, 0), head=(4, 0, 0), L=(0.0, 0.7, -0.7, 1),
                 R=(0.7, -0.3, 0.3, 0.9), aim=(0.3, 0.9, 0.2), one_hand=True, feet=lunge("R", 1.6)), hold=0.25),
        # it bounces once and bursts: he thumps the staff down with it
        K(0.22, S(lt=(-4, 0, 0), lt_p=(0, -0.55, 0), ut=(2, 0, 0), R=(0.3, -0.2, -0.55, 0.65), aim=(0, -1, -0.1),
                  L=(-0.35, 0.35, -0.7, 0.85), feet=lunge("R", 1.25)), ease="in", hitstop=0.12, hit=True,
          fx=[FX("burst", anchor="front", dist=45, size=4.0, count=36, dur=1.0, color="main", motif="coin"),
              FX("ring", anchor="front", dist=45, radius=8, width=1.4, dur=0.6, color="second"),
              FX("zone", anchor="front", dist=45, radius=8, dur=2.6, color="main"),
              FX("ring", anchor="feet", radius=5, width=0.8, dur=0.4, color="main"),
              FX("shake", intensity=0.3, dur=0.2)]),
        # arms opened wide: take it, there is plenty
        K(0.35, S(lt=(6, 0, 0), lt_p=(0, -0.2, 0), ut=(8, 0, 0), head=(6, 0, 0), L=(-0.85, 0.2, -0.4, 0.95),
                  lw=(0, 0, 60), R=(0.85, 0.15, -0.35, 0.95), aim=(0.3, 1, 0), one_hand=True, feet=stand(0.7)),
          ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=3.0, count=24, dur=1.6, color="main", motif="coin")]),
    ], notes="The Atlas pose, a bowler's wind-up, an underhand lob, the staff thumped at the bounce, arms open wide."),
    strike=strike("circle", knock="back", power=7, radius=8, centre=45),
    hold_fx=[FX("charge", anchor="hand_l", size=2.6, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="hand_l", size=1.2, count=6, dur=0.4, loop=True, color="second", motif="coin")],
)

# =========================================================================================== X: Staffs of Gold
_SURF = dict(lt_p=(0, 0.75, 0), ut=(0, -20, 0), head=(0, -50, 0), R=(0.5, 0.25, 0.65, 0.9), aim=(0.3, 0.6, 0.7),
             one_hand=True, L=(-0.25, 0.1, -0.95, 0.92), feet=wide(0.95), air=True)
X = Move(
    tap=Clip([
        # proclamation: the staff raised high, the free hand sweeping the heralds ahead
        K(0.3, S(lt=(8, 0, 0), lt_p=(0, -0.15, 0), ut=(8, 0, 0), head=(6, 0, 0), R=(0.15, 1, 0, 0.95), aim=(0, 1, 0.05),
                 one_hand=True, L=(-0.2, -0.1, -1, 1), feet=lunge("L", 1.0)), ease="inout", hold=0.2,
          fx=[FX("summon", anchor="front", dist=6, count=5, size=4, dur=2.0, color="second"),
              FX("burst", anchor="tip", size=1.6, count=14, dur=0.7, color="second", motif="star")]),
        # he gathers low and dissolves
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -0.95, 0), ut=(-10, 0, 0), R=(0.2, -0.2, -0.6, 0.6), aim=(-1, 0.05, 0),
                 feet=squat(0.9)), label="gather", hold=0.2, tremble=1.6,
          fx=[FX("charge", anchor="root", size=2.6, dur=0.5, color="second")]),
        # he surfs forward side-on on a river of gold dust
        K(0.14, S(lt=(-8, 70, -6), **_SURF), mark=["VFX_Dash", "IFrameStart"], label="release",
          fx=[FX("trail", anchor="root", dur=0.9, width=4.0, afterimages=6, color="second"),
              FX("burst", anchor="feet", size=2.0, count=20, dur=0.8, color="second", motif="dust")]),
        K(0.3, S(lt=(-4, 76, -12), **dict(_SURF, lt_p=(0, 0.95, 0))), ease="inout", mark="IFrameEnd", hold=0.1,
          fx=[FX("burst", anchor="feet", size=2.2, count=20, dur=0.8, color="main", motif="dust")]),
        # up off the river at the end, the staff lifted upright in both hands
        K(0.18, S(lt=(8, 0, 0), lt_p=(0, 1.9, 0), ut=(8, 0, 0), head=(-8, 0, 0), R=(0.05, 0.9, -0.3, 0.95),
                  aim=(0, 1, 0.05), feet=air(0.5, 0.5), air=True), mark="VFX_Arrive"),
        # the slam: the butt driven into the ground, the heralds' staffs strike in a ring
        K(0.12, S(lt=(-12, 0, 0), lt_p=(0, -1.0, 0), ut=(-8, 0, 0), head=(10, 0, 0), R=(0.05, -0.15, -0.55, 0.62),
                  aim=(0, -1, -0.1), feet=squat(1.0)), ease="in", hitstop=0.18, hit=True,
          fx=[FX("spikes", anchor="feet", pattern="ring", length=12, count=10, height=10, dur=1.1, color="second"),
              FX("ring", anchor="feet", radius=12, width=2.0, count=2, dur=0.6, color="main"),
              FX("burst", anchor="feet", size=3.0, count=30, dur=0.8, color="second", motif="star"),
              FX("zone", anchor="feet", radius=8, dur=2.4, color="second"),
              FX("shake", intensity=0.6, dur=0.3)]),
        # he rises with the staff planted, a hand on his heart
        K(0.35, S(lt=(-6, 0, 0), lt_p=(0, -0.2, 0), ut=(-4, 0, 0), head=(-10, 0, 0), L=HEART_L, feet=stand(0.65),
                  **STAFF_UP), ease="inout", hold=0.5),
    ], notes="Proclamation, a side-on surf on the river of gold, a hop and the staff driven into the ground."),
    strike=strike("circle", knock="up", power=10, radius=12),
    motion=dash("VFX_Dash", "VFX_Arrive", 35),
    hold_fx=[FX("trail", anchor="root", dur=0.4, width=3.0, afterimages=2, loop=True, color="second"),
             FX("charge", anchor="root", size=2.0, dur=0.4, loop=True, color="main")],
)

# =========================================================================================== C: The Cairo Market
_SCALE = dict(lt_p=(0, -0.2, 0), ut=(4, 0, 0), aim=(0, 1, 0.03), one_hand=True, lw=(0, 0, 70), feet=stand(0.7))
C = Move(
    tap=Clip([
        # arms out as the scales of the market
        K(0.3, S(lt=(2, 0, 0), R=(0.92, 0.0, -0.25, 0.95), L=(-0.92, 0.0, -0.25, 0.95), **_SCALE), ease="inout"),
        K(0.3, S(lt=(0, 0, 10), R=(0.85, 0.4, -0.25, 0.95), L=(-0.85, -0.4, -0.25, 0.95), **_SCALE), ease="inout",
          fx=[FX("burst", anchor="hand_l", size=1.2, count=10, dur=0.5, color="second", motif="coin")]),
        K(0.3, S(lt=(0, 0, -10), R=(0.85, -0.4, -0.25, 0.95), L=(-0.85, 0.4, -0.25, 0.95), **_SCALE), ease="inout",
          fx=[FX("burst", anchor="hand_r", size=1.2, count=10, dur=0.5, color="second", motif="coin")]),
        # the scale crashes: both palms pressed down on the market, deep, the patches shudder
        K(0.2, S(lt=(-26, 0, 0), lt_p=(0, -1.0, 0), ut=(-10, 0, 0), head=(12, 0, 0), R=(0.25, -0.6, -0.7, 0.88),
                 aim=(0, -0.6, -0.8), one_hand=True, L=(-0.25, -0.6, -0.7, 0.88), lw=(-40, 0, 0), feet=squat(1.0)),
          ease="in", label="gather", hold=0.35, tremble=2.0,
          fx=[FX("zone", anchor="feet", radius=50, dur=1.0, color="second"),
              FX("ring", anchor="feet", radius=50, width=1.2, dur=0.8, color="main"),
              FX("shake", intensity=0.3, dur=0.4)]),
        # he jerks both arms up: the geysers of coins erupt
        K(0.1, S(lt=(10, 0, 0), lt_p=(0, 0.7, 0), ut=(10, 0, 0), head=(-10, 0, 0), R=(0.3, 1, -0.1, 1), aim=(0.1, 1, 0),
                 one_hand=True, L=(-0.3, 1, -0.1, 1), feet=air(0.5, 0.2), air=True), snap=0.15, hitstop=0.16,
          hit=True, label="release",
          fx=[FX("pillar", anchor="front", dist=14, radius=5, height=40, dur=0.8, color="second"),
              FX("pillar", anchor="front", dist=30, radius=5, height=40, dur=0.8, color="second", delay=0.12),
              FX("pillar", anchor="front", dist=-12, radius=5, height=40, dur=0.8, color="second", delay=0.24),
              FX("burst", anchor="front", dist=14, size=4.0, count=40, dur=1.2, color="second", motif="coin"),
              FX("flash", intensity=0.3, dur=0.12, color="core"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # a whirl with the staff out flat: the second wave of geysers round him
        K(0.36, S(lt=(-8, 0, 0), lt_p=(0, -0.8, 0), R=(1, 0.05, -0.2, 1), aim=(1, 0.05, -0.2), one_hand=True,
                  L=(-0.85, 0.3, -0.2, 0.9), feet=wide(1.05)), ease="in", spin=-360, hit=(-0.25, 0.0),
          fx=[FX("pillar", anchor="front", dist=22, radius=5, height=40, dur=0.8, color="main", delay=-0.2),
              FX("pillar", anchor="front", dist=40, radius=5, height=40, dur=0.8, color="main"),
              FX("slash", anchor="root", radius=12, arc=360, tilt=6, spin=-1, width=1.6, dur=0.4, color="second",
                 particles=True, delay=-0.3),
              FX("burst", anchor="root", size=3.0, count=30, dur=1.0, color="second", motif="coin")]),
        # he cups a hand and catches the coins as they rain back down, looking up
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.3, 0), ut=(6, 0, 0), head=(16, 0, 0), L=(0.1, -0.3, -0.75, 0.62),
                  lw=(0, 0, 70), feet=stand(0.7), **STAFF_UP), ease="inout", hold=0.5,
          fx=[FX("burst", anchor="root", size=4.0, count=34, dur=1.8, color="second", motif="coin")]),
    ], notes="Arms as tipping scales, the crash pressed down, arms jerked up as geysers erupt, a whirl, coins caught."),
    strike=strike("circle", knock="up", power=10, radius=50),
    hold_fx=[FX("aura", anchor="root", size=1.4, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="head", size=1.0, count=6, dur=0.4, loop=True, color="main", motif="glyph")],
)

# =========================================================================================== V: The Caravan
_WALK = dict(R=(0.45, -0.4, -0.3, 0.72), aim=(0, 1, 0.03), one_hand=True, L=(-0.75, 0.5, -0.3, 0.92))


def _quarter(i):
    return K(0.34, S(lt=(-2, 0, 0), lt_p=(0, -0.3 - 0.12 * (i % 2), 0), ut=(2, 0, 0), head=(4, 0, 0),
                     feet=stand(0.6) if i % 2 else wide(0.85), **_WALK), ease="inout", spin=-90, hitstop=0.08,
             hit=True,
             fx=[FX("ring", anchor="feet", radius=4, width=0.8, dur=0.4, color="second"),
                 FX("burst", anchor="front", dist=18, size=2.4, count=18, dur=0.8, color="main", motif="dust"),
                 FX("ring", anchor="feet", radius=18, width=1.0, dur=0.6, color="main")])


V = Move(
    tap=Clip([
        # the staff planted before him in both hands: the caravan bells ring and the camels gather
        K(0.35, S(lt=(4, 0, 0), lt_p=(0, -0.35, 0), ut=(6, 0, 0), head=(8, 0, 0), R=(0.15, -0.2, -0.6, 0.6),
                  aim=(0, 1, 0.05), feet=wide(0.85)), ease="inout",
          fx=[FX("hero", shape="beast", species="horse", anchor="feet", dist=18, size=10, strike=0.4, dur=3.6,
                 color="main", color2="second"),
              FX("ring", anchor="feet", radius=18, width=1.6, dur=3.2, color="main"),
              FX("burst", anchor="feet", size=2.0, count=16, dur=0.8, color="main", motif="dust")]),
        # a hand circling high over his head: the ring starts to turn
        K(0.25, S(lt=(6, 0, 0), lt_p=(0, -0.3, 0), ut=(8, 0, 0), head=(10, 0, 0), L=(-0.1, 1, 0, 0.92),
                  feet=wide(0.85), **STAFF_UP), label="gather", hold=0.3, tremble=1.0,
          fx=[FX("charge", anchor="hand_l", size=2.0, dur=0.5, color="second")]),
        # the procession: a stately turn in four quarter-steps, each tap of the staff shoving the ring outward
        _quarter(0).copy(label="release"), _quarter(1), _quarter(2), _quarter(3),
        # both arms flung wide: the ring is driven out
        K(0.15, S(lt=(6, 0, 0), lt_p=(0, -0.85, 0), ut=(10, 0, 0), head=(-6, 0, 0), R=(1, 0.1, -0.15, 1),
                  aim=(0.7, 0.7, 0), one_hand=True, L=(-1, 0.1, -0.15, 1), feet=wide(1.1)), snap=0.2, hitstop=0.16,
          hit=True,
          fx=[FX("ring", anchor="feet", radius=18, width=3.0, count=2, dur=0.7, color="main"),
              FX("burst", anchor="feet", size=4.0, count=36, dur=1.2, color="main", motif="coin"),
              FX("shake", intensity=0.5, dur=0.3)]),
        # the king at the centre of his caravan: staff planted, hand on his heart
        K(0.35, S(lt=(-4, 0, 0), lt_p=(0, -0.25, 0), ut=(-2, 0, 0), head=(-6, 0, 0), L=HEART_L, feet=stand(0.65),
                  **STAFF_UP), ease="inout", hold=0.6,
          fx=[FX("zone", anchor="feet", radius=18, dur=2.2, color="second")]),
    ], notes="Staff planted as the camels gather, a hand circling, a four-step procession turn, arms flung wide."),
    strike=strike("circle", knock="back", power=10, radius=18),
    hold_fx=[FX("ring", anchor="feet", radius=14, width=1.0, dur=0.4, loop=True, color="main"),
             FX("burst", anchor="feet", size=1.6, count=8, dur=0.4, loop=True, color="main", motif="dust")],
)

# =========================================================================================== F: Cheap Gold
_THRONE = dict(lt_p=(0, 2.2, 0), legs=SEATED, air=True)


def _fling(dt, twist, L, dist):
    return K(dt, S(lt=(-4, twist, 0), ut=(-2, twist * 0.6, 0), head=(4, -twist * 0.4, 0), L=L, **STAFF_UP,
                   **_THRONE), snap=0.2, hitstop=0.08, hit=True,
             fx=[FX("burst", anchor="front", dist=dist, size=4.5, count=34, dur=1.2, color="main", motif="coin"),
                 FX("ring", anchor="front", dist=dist, radius=10, width=1.2, dur=0.6, color="second")])


F = Move(
    tap=Clip([
        # the staff raised high: gold dust swirls up around him
        K(0.5, S(lt=(8, 0, 0), lt_p=(0, -0.3, 0), ut=(10, 0, 0), head=(10, 0, 0), R=(0.2, 1, 0, 0.95),
                 aim=(0, 1, 0.05), one_hand=True, L=(-0.85, 0.2, -0.3, 0.95), feet=wide(0.85)), ease="inout",
          fx=[FX("field", anchor="feet", radius=70, dur=7.0, color="main"),
              FX("lift", anchor="feet", radius=30, count=34, dur=1.8, color="main"),
              FX("rays", anchor="feet", radius=40, count=9, height=160, dur=2.2, color="second")]),
        # the throne of gold dust rises under him: he sits, enthroned in the air
        K(0.6, S(lt=(-2, 0, 0), ut=(2, 0, 0), head=(6, 0, 0), L=(-0.2, -0.7, -0.5, 0.7), **STAFF_UP, **_THRONE),
          ease="inout", hold=0.6, label="gather",
          fx=[FX("hero", shape="rain", species="coins", anchor="feet", dist=10, size=70, strike=1.9, dur=5.0,
                 color="main", color2="second"),
              FX("burst", anchor="feet", size=3.0, count=24, dur=1.2, color="main", motif="dust"),
              FX("aura", anchor="root", size=1.8, dur=4.0, color="main")]),
        # three handfuls flung from the throne: left, ahead, across to the right
        _fling(0.14, 22, (-0.85, 0.3, -0.45, 1), 28),
        _fling(0.14, 0, (-0.1, 0.45, -0.9, 1), 40),
        _fling(0.14, -24, (0.6, 0.35, -0.7, 1), 30),
        # he stands up on the throne, the staff lifted overhead in both hands
        K(0.4, S(lt=(14, 0, 0), lt_p=(0, 3.0, 0), ut=(12, 0, 0), head=(14, 0, 0), R=(0.25, 1, 0, 0.95),
                 aim=(-1, 0.05, 0), feet=stand(0.6), air=True), ease="inout", hold=0.4, tremble=1.6,
          fx=[FX("flash", intensity=0.3, dur=0.2, color="core"),
              FX("rays", anchor="feet", radius=50, count=9, height=160, dur=1.6, color="main")]),
        # he hauls the staff down to his chest: the bullion falls out of the sky
        K(0.16, S(lt=(-18, 0, 0), lt_p=(0, 1.6, 0), ut=(-10, 0, 0), head=(10, 0, 0), R=(0.3, -0.1, -0.55, 0.6),
                  aim=(-1, 0, -0.05), feet=wide(0.8), air=True), ease="in", hitstop=0.32, hit=True,
          mark=["Impact", "VFX_Ultimate"],
          fx=[FX("meteor", anchor="front", dist=30, radius=45, count=15, size=6, dur=1.2, color="main"),
              FX("flash", intensity=0.85, dur=0.3, color="core"),
              FX("ring", anchor="feet", radius=70, width=5.0, count=3, dur=1.1, color="main"),
              FX("burst", anchor="front", dist=30, size=9.0, count=55, dur=1.4, color="main", motif="coin"),
              FX("debris", anchor="front", dist=30, count=26, size=2.4, dur=1.8),
              FX("shake", intensity=1.2, dur=0.9)]),
        # enthroned again, gold staff raised, while the gold keeps pouring
        K(0.5, S(lt=(-2, 0, 0), ut=(4, 0, 0), head=(8, 0, 0), R=(0.5, 0.85, -0.15, 0.95), aim=(0.1, 1, 0),
                 one_hand=True, L=(-0.2, -0.7, -0.5, 0.7), **_THRONE), ease="inout", hold=0.8,
          fx=[FX("burst", anchor="root", size=5.0, count=40, dur=2.2, color="second", motif="coin"),
              FX("zone", anchor="feet", radius=70, dur=2.6, color="main")]),
        # the throne sinks; he steps off it onto the gilded ground
        K(0.6, S(lt=(-4, 0, 0), lt_p=(0, -0.3, 0), ut=(-2, 0, 0), head=(-4, 0, 0), L=HIP_L, feet=stand(0.65),
                 **STAFF_UP), ease="inout", mark="Land", hold=0.3),
    ], notes="Rises on a throne of gold dust, flings three handfuls, stands, hauls the bullion down, sits enthroned."),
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
      tremble=1.0,
      fx=[FX("hero", shape="emblem", species="crown", anchor="head", size=5, strike=0.9, dur=6.4, color="main",
             color2="second"),
          FX("charge", anchor="hands", size=3.0, dur=0.9, color="main")]),
    # ...and lowered onto his head: the change
    K(0.3, S(lt=(-4, 0, 0), lt_p=(0, -0.45, 0), ut=(-2, 0, 0), head=(-6, 0, 0), R=(-0.1, 0.75, -0.2, 0.5),
             aim=(0, 1, 0.2), one_hand=True, L=(0.1, 0.75, -0.2, 0.5), feet=wide(0.8)), ease="in",
      mark=["ModelSwap", "VFX_Awaken"],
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

KIT = Kit("Mansa Musa", M1=M1, Z=Z, X=X, C=C, V=V, F=F, Awaken=AWAKEN)
