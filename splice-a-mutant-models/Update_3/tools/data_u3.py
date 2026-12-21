#!/usr/bin/env python3
"""Grow a Mutant Update 3: every number of the owner's spec (0_Spec/GrowAMutant_Update3_Spec.md), fitted onto the
v0.6 numbers (Update_v0.6/tools/data_v06.py).

Single source of numbers for Update 3. tools/write_config_u3.py turns this into the Luau config modules,
8_Balance/balance_u3.py checks it against the spec's balance targets (item 9).

Units. Every damage number in the game is tied to one curve, the level curve g(L) that v0.5 and v0.6 already use for
monster HP:  g(L) = 1.148^min(L,90) * 1.016^max(0,L-90).
  monster HP (v0.6)            = 50 * g(L) * islandHp
  level-fit pet team DPS       = 5 * g(L)              (v0.6: a level-fit team calms a monster in about 10 s)
  player weapon hit            = Power * levelBonus(weapon level) * WeaponScale(type, player level) * comboMult
  WeaponScale(type, L)         = Share(type) * 5 * g(L) / (ExpectedPower(type, L) * HitsPerSecond(type))
ExpectedPower(type, L) is the Uncommon of the newest stand a level-L player has reached (smooth in between), so an
on-level weapon always adds Share x the pets' damage, and an old weapon slowly falls behind: that is why new stands
matter (spec item 9: x2.6-2.8 per stand), while monster HP keeps the v0.6 curve.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                                    # Update_3
REPO = os.path.dirname(ROOT)                                    # splice-a-mutant-models
sys.path.insert(0, os.path.join(REPO, "Big_Update_v0.5", "tools"))
sys.path.insert(0, os.path.join(REPO, "Update_v0.6", "tools"))
import update_data as U                                          # noqa: E402
import data_v06 as V6                                            # noqa: E402

nice, short = U.nice, U.short
D5 = V6.D5
INCOME = json.load(open(os.path.join(REPO, "Update_v0.6", "6_Simulator", "results", "income_first_reach.json")))

# ====================================================================== feature flags (spec rule 2: one per item)
FEATURES = {
    "U3_GardenWander": True,          # item 1
    "U3_MutantModelsLOD0": True,      # item 1 (polished LOD0 kits)
    "U3_PetAnimations": True,         # item 2
    "U3_MutantAnimations": True,      # items 3 + 11
    "U3_MutantAttackTypes": True,     # item 4
    "U3_BossFights": True,            # item 5
    "U3_Weapons": True,               # item 6
    "U3_Essences": True,              # items 7 + 10
    "U3_EssenceMastery": True,        # items 7 + 9
    "U3_MonsterArenaWaves": True,     # item 8
    "U3_Balance": True,               # item 9 (WildHpMult, boss HP, reward pace)
    "U3_UpgraderSpin": True,          # item 12
    "U3_FreeQuickSkips": True,        # item 13
    "U3_SplicerSpin": True,           # item 14
}

# ====================================================================== level curve (unchanged from v0.6)
HP_SPLIT, HP_LATE_G = V6.HP_SPLIT, V6.HP_LATE_G
ISLAND_HP = {k: v["hp"] for k, v in V6.ISLAND_FACTORS.items()}


def g(L):
    return 1.148 ** min(L, HP_SPLIT) * HP_LATE_G ** max(0, L - HP_SPLIT)


def monster_hp(L, island="FeralWild"):
    return 50 * g(L) * ISLAND_HP[island]


TEAM_DPS_K = 5.0          # level-fit pet team DPS = 5 * g(L): calms a level-L Feral monster in 10 s alone (v0.6)


def team_dps(L):
    return TEAM_DPS_K * g(L)


# ====================================================================== item 6: weapons
RARITIES = ["Common", "Uncommon", "Rare", "Epic", "Legendary"]
RARITY_COLOUR = {"Common": "#9EA3B8", "Uncommon": "#5CC23A", "Rare": "#4FA8FF", "Epic": "#A27BFF",
                 "Legendary": "#FFB020"}
ODDS = [0.60, 0.28, 0.09, 0.027, 0.003]                   # spec: 60 / 28 / 9 / 2.7 / 0.3
ROLL_MINUTES = 20                                          # spec: price per roll ~ 20 min of income at that island

# (stand id, island index in the spec, main island, level, names, powers)
SWORD_STANDS = [
    ("SwordStand1", 1, "Crystal Field", 1,
     ["Rusty Blade", "Bone Knife", "Slime Saber", "Toxic Katana", "Mutant Cleaver"], [10, 13, 17, 22, 30]),
    ("SwordStand2", 4, "Frozen Mine", 13,
     ["Iron Sword", "Spore Blade", "Crystal Edge", "Venom Fang", "Gene Splitter"], [30, 38, 48, 62, 85]),
    ("SwordStand3", 7, "Thunder Peak", 30,
     ["Magma Brand", "Obsidian Edge", "Frost Rapier", "Plasma Saber", "DNA Helix Blade"], [85, 105, 130, 165, 220]),
    ("SwordStand4", 10, "Coral Kingdom", 60,
     ["Storm Blade", "Void Cutter", "Neon Katana", "Dragonbone", "Celestial Sword"], [220, 270, 330, 410, 550]),
    ("SwordStand5", 13, "Black Hole", 95,
     ["Cosmic Edge", "Nebula Saber", "Star Splitter", "Black Hole Blade", "Omega Mutant Blade"],
     [550, 680, 840, 1050, 1400]),
]
PISTOL_STANDS = [
    ("PistolStand1", "FeralWild", "Shore", 5,
     ["Slime Pistol", "Spore Shooter", "Acid Blaster", "Toxin Revolver", "Gene Gun"], [40, 50, 64, 82, 110]),
    ("PistolStand2", "FrozenWild", "Frost Shore", 55,
     ["Frost Pistol", "Icicle Launcher", "Blizzard Blaster", "Cryo Revolver", "Absolute Zero"],
     [110, 138, 175, 225, 300]),
    ("PistolStand3", "AbyssWild", "Kelp Forest", 110,
     ["Bubble Gun", "Coral Shooter", "Tide Blaster", "Abyss Revolver", "Leviathan Cannon"],
     [300, 375, 470, 600, 800]),
]
WEAPON_LEVEL = {"Max": 5, "BonusPerLevel": 0.08}          # spec: duplicates +1 level, max 5, +8% each
DUPLICATE_AT_MAX_SHARDS = [2, 5, 15, 50, 200]              # DNA Shards x stand number, for a duplicate at Lv 5
FREE_STARTER = "Rusty Blade"

SWORD = {  # 3-hit combo, last hit a wide arc; heavy on hold (spec item 6)
    "Combo": [{"Mult": 1.0, "Time": 0.42, "Arc": 100, "Range": 7},
              {"Mult": 1.0, "Time": 0.42, "Arc": 100, "Range": 7},
              {"Mult": 1.5, "Time": 0.50, "Arc": 200, "Range": 8.5}],
    "ComboResetSeconds": 0.8,          # no click for this long: back to hit 1
    "Heavy": {"HoldSeconds": 0.6, "ReleaseTime": 0.45, "Mult": 2.5, "Radius": 9, "MaxTargets": 6},
    "MaxTargetsPerSwing": 3,
    "Share": 1.15,                     # an on-level sword adds 1.15 x the level-fit pets' DPS
}
SWORD_HPS = sum(h["Mult"] for h in SWORD["Combo"]) / sum(h["Time"] for h in SWORD["Combo"])
PISTOL = {"FireRate": 3, "Magazine": 12, "ReloadSeconds": 1.2, "Range": 70, "ProjectileSpeed": 260,
          "AimAssistDegrees": {"Mouse": 4, "Touch": 14, "Gamepad": 10}, "LockOnRange": 60, "Share": 0.8}
PISTOL_HPS = PISTOL["Magazine"] / (PISTOL["Magazine"] / PISTOL["FireRate"] + PISTOL["ReloadSeconds"])


def _interp_log(points, L):
    """Geometric interpolation through (level, value) points, flat outside."""
    if L <= points[0][0]:
        return points[0][1]
    for (a, va), (b, vb) in zip(points, points[1:]):
        if L <= b:
            return va * (vb / va) ** ((L - a) / (b - a))
    return points[-1][1]


EXPECTED_SWORD = [(s[3], s[5][1]) for s in SWORD_STANDS]    # the stand's Uncommon at the stand's level
EXPECTED_PISTOL = [(s[3], s[5][1]) for s in PISTOL_STANDS]


def weapon_scale(kind, L):
    if kind == "Sword":
        return SWORD["Share"] * team_dps(L) / (_interp_log(EXPECTED_SWORD, L) * SWORD_HPS)
    return PISTOL["Share"] * team_dps(L) / (_interp_log(EXPECTED_PISTOL, L) * PISTOL_HPS)


def weapon_dps(kind, power, wlevel, L):
    bonus = 1 + WEAPON_LEVEL["BonusPerLevel"] * (wlevel - 1)
    hps = SWORD_HPS if kind == "Sword" else PISTOL_HPS
    return power * bonus * weapon_scale(kind, L) * hps


def income_at(L):
    pts = sorted((int(k), v) for k, v in INCOME.items())
    if L <= pts[0][0]:
        return pts[0][1] * (L / pts[0][0]) ** 2.2          # below the first sample: smashing only (~3/s at L1)
    return _interp_log(pts, L)


def roll_price(L):
    return nice(income_at(L) * 60 * ROLL_MINUTES, 2)


def weapons():
    out = []
    for sid, idx, isl, lvl, names, powers in SWORD_STANDS:
        out.append({"Id": sid, "Kind": "Sword", "Island": isl, "IslandIndex": idx, "Level": lvl,
                    "Price": 3000 if idx == 1 else roll_price(lvl), "Currency": "Biomass",
                    "FreeFirst": FREE_STARTER if idx == 1 else None,
                    "Weapons": [{"Id": "Sword_" + n.replace(" ", ""), "Name": n, "Rarity": r, "Power": p,
                                 "Chance": c} for n, r, p, c in zip(names, RARITIES, powers, ODDS)]})
    for sid, isl, area, lvl, names, powers in PISTOL_STANDS:
        out.append({"Id": sid, "Kind": "Pistol", "Island": isl, "Area": area, "Level": lvl,
                    "Price": roll_price(lvl), "Currency": "Biomass", "FreeFirst": None,
                    "Weapons": [{"Id": "Pistol_" + n.replace(" ", ""), "Name": n, "Rarity": r, "Power": p,
                                 "Chance": c} for n, r, p, c in zip(names, RARITIES, powers, ODDS)]})
    return out


# ====================================================================== items 7, 9, 10: essences
ESSENCE_ODDS = {"Fire": 0.25, "Lightning": 0.25, "Water": 0.25, "Acid": 0.25}
ESSENCE_SPIN = {"BiomassShare": 0.25, "ShardShare": 0.25, "MinBiomass": 10000, "MinShards": 50,
                "Slots": 1, "ConfirmReplace": True, "SameTypeGivesMastery": 5,
                "KeepMasteryPerType": True}  # extra save field profile.essence.masteryByType (see the MD)
MASTERY = {"Unlocks": [0, 15, 30, 45, 60], "Cap": 100, "DamagePerPoint": 0.005,
           "PointsPerFullHp": 100, "CalmBonus": 10,
           "LevelFactor": [{"Below": 10, "Mult": 1.0}, {"Below": 25, "Mult": 0.5}, {"Below": 999, "Mult": 0.1}]}
# R(m) = (sword + essence) DPS / sword DPS for an on-level sword, casting every unlocked ability when ready
ESSENCE_TARGET_R = [1.2, 1.3, 1.4, 1.5, 1.6]               # spec item 9: essence = 1.2-1.6 x sword DPS

# key, cooldown, cast seconds (the time it stops sword swings), name, effect, hits, extra
ABILITIES = {
    "Fire": [
        ("Z", 4, 0.45, "Blaze Shot", "Fast fireball; small splash.", "Projectile", dict(Speed=120, Range=70, Radius=4)),
        ("X", 8, 0.50, "Flame Dash", "Dash 18 studs; burns what you pass; fire trail 3 s.", "DashDot",
         dict(Distance=18, TrailSeconds=3)),
        ("C", 12, 0.70, "Fire Pillar", "Eruption under the target after 0.6 s; knock-up.", "GroundAoE",
         dict(Radius=7, Delay=0.6, KnockUp=12)),
        ("V", 16, 2.50, "Blaze Barrage", "Hold: up to 10 fireballs in 2.5 s.", "HoldProjectiles",
         dict(MaxShots=10, HoldSeconds=2.5, Speed=130)),
        ("F", 25, 1.20, "Inferno Meteor", "A huge meteor falls on the target area after 1 s.", "BigAoE",
         dict(Radius=14, Delay=1.0, CameraShake=0.6)),
    ],
    "Lightning": [
        ("Z", 4, 0.35, "Spark Bolt", "Instant bolt at the target.", "HitScan", dict(Range=60)),
        ("X", 7, 0.30, "Thunder Step", "Flash-dash 20 studs; shock where you land.", "DashBurst",
         dict(Distance=20, Radius=6)),
        ("C", 11, 0.55, "Chain Lightning", "Jumps to 4 targets (80% each jump).", "Chain",
         dict(Jumps=4, JumpRange=18, JumpMult=0.8)),
        ("V", 16, 0.90, "Storm Strike", "6 bolts rain on the area over 1.5 s.", "RainAoE",
         dict(Radius=12, Bolts=6, Seconds=1.5)),
        ("F", 25, 0.80, "Storm Form", "6 s form: +20% damage, every hit chains to 2 more.", "Form",
         dict(Seconds=6, DamageBonus=0.2, ChainTargets=2, ChainMult=0.5, BurstRadius=10)),
    ],
    "Water": [
        ("Z", 4, 0.50, "Water Whip", "2-hit lash, 14 studs reach.", "Melee2", dict(Range=14)),
        ("X", 8, 0.55, "Tidal Push", "Wave in a cone; knockback 10 studs.", "Cone",
         dict(Range=16, Angle=70, Knockback=10)),
        ("C", 12, 0.60, "Ice Spikes", "Line of spikes 24 studs; slow 40% for 2.5 s.", "Line",
         dict(Length=24, Width=5, Slow=0.4, SlowSeconds=2.5)),
        ("V", 16, 0.90, "Water Orbs", "4 orbs circle you; release to fire them.", "Orbs",
         dict(Orbs=4, HoldSeconds=4, Speed=110)),
        ("F", 25, 1.20, "Tsunami", "A giant wave rolls 40 studs forward.", "Wave",
         dict(Length=40, Width=16, Knockback=14, CameraShake=0.5)),
    ],
    "Acid": [
        ("Z", 4, 0.45, "Acid Spit", "Spit that leaves a burning puddle (3 s).", "ProjectileDot",
         dict(Speed=100, Range=60, PuddleRadius=5, PuddleSeconds=3)),
        ("X", 9, 0.50, "Corrosion Cloud", "Cloud 5 s; targets take +15% damage.", "CloudDot",
         dict(Radius=8, Seconds=5, Shred=0.15)),
        ("C", 12, 0.60, "Toxic Geyser", "Geyser knocks up and poisons.", "GroundAoE",
         dict(Radius=6, Delay=0.4, KnockUp=14, DotSeconds=3)),
        ("V", 16, 3.00, "Melt Beam", "Channel up to 3 s; damage ramps x1 to x2.5.", "Beam",
         dict(Range=40, ChannelSeconds=3, RampTo=2.5)),
        ("F", 25, 1.00, "Acid Apocalypse", "Acid rain on a big area for 4 s.", "RainAoE",
         dict(Radius=16, Seconds=4, CameraShake=0.4)),
    ],
}
ABILITY_AOE = {"Projectile": False, "DashDot": True, "GroundAoE": True, "HoldProjectiles": False, "BigAoE": True,
               "HitScan": False, "DashBurst": True, "Chain": True, "RainAoE": True, "Form": True, "Melee2": False,
               "Cone": True, "Line": True, "Orbs": False, "Wave": True, "ProjectileDot": True, "CloudDot": True,
               "Beam": False}


def mastery_bonus(m):
    return 1 + MASTERY["DamagePerPoint"] * min(m, MASTERY["Cap"])


def solve_ability_coefs():
    """coef = single-target damage of one cast, in seconds of an on-level sword's DPS (before mastery bonus).
    Chosen so R(m) hits ESSENCE_TARGET_R exactly at each unlock (spec item 9)."""
    out = {}
    for ess, kit in ABILITIES.items():
        coefs = []
        for k, (key, cd, cast, *_rest) in enumerate(kit):
            m = MASTERY["Unlocks"][k]
            b = mastery_bonus(m)
            have = sum((coefs[i] * b - kit[i][2]) / kit[i][1] for i in range(k))
            need = ESSENCE_TARGET_R[k] - 1 - have
            coefs.append((need * cd + cast) / b)
        out[ess] = coefs
    return out


COEFS = solve_ability_coefs()


def essence_R(ess, m):
    kit, co = ABILITIES[ess], COEFS[ess]
    n = sum(1 for u in MASTERY["Unlocks"] if m >= u)
    b = mastery_bonus(m)
    return 1 + sum((co[i] * b - kit[i][2]) / kit[i][1] for i in range(n))


def essence_parts(ess, m, sword_r=1.0):
    """(sword DPS share, essence DPS share) in units of the on-level sword DPS, casting on cooldown."""
    kit, co = ABILITIES[ess], COEFS[ess]
    n = sum(1 for u in MASTERY["Unlocks"] if m >= u)
    b = mastery_bonus(m)
    cast_frac = sum(kit[i][2] / kit[i][1] for i in range(n))
    return sword_r * (1 - cast_frac), sum(co[i] * b / kit[i][1] for i in range(n))


MASTERY_COST_A = None          # set by calibrate_mastery(): points to go from m to m+1 = A * (1 + m / 25)
MASTERY_COST_SLOPE = 25


def mastery_cost(m):
    return round(MASTERY_COST_A * (1 + m / MASTERY_COST_SLOPE))


# ====================================================================== item 4: mutant attack types
# cycle: list of (anim, mult per target, seconds); DPS single-target = sum(mult) / sum(seconds)
ATTACK_TYPES = {
    "Default":  dict(Cycle=[("Attack1", 1.0, 1.0), ("Attack1", 1.0, 1.0), ("Attack2", 1.0, 1.0)], Range=4.5,
                     Desc="Headbutt, then a body slam."),
    "ClawBite": dict(Cycle=[("Attack1", 0.7, 0.8), ("Attack1", 0.7, 0.8), ("Attack2", 1.4, 1.2)], Range=5,
                     Lunge=6, Desc="Two claw swipes, then a bite lunge."),
    "Sword":    dict(Cycle=[("Attack1", 0.7, 0.7), ("Attack2", 0.7, 0.7), ("Attack3", 1.0, 1.0)], Range=6,
                     WideArcOnLast=dict(Angle=200, MaxTargets=3), Desc="3-hit blade combo, the last a wide arc."),
    "Tongue":   dict(Cycle=[("Attack1", 1.0, 1.1), ("Attack2", 0.8, 1.0)], Range=14,
                     Pull=dict(Studs=6, OnlyIfTargetHpBelowOwnX=3, NotBosses=True),
                     Desc="Tongue whip with long reach; pulls small enemies in."),
    "Web":      dict(Cycle=[("Attack1", 0.5, 1.0), ("Attack2", 1.0, 1.0), ("Attack2", 1.0, 1.0),
                            ("Attack2", 1.0, 1.0)], Range=4.5, ProjectileRange=26,
                     Slow=dict(Amount=0.3, Seconds=2), Desc="Web shot (slows 30% for 2 s), then bites."),
    "Strike":   dict(Cycle=[("Attack1", 0.7, 0.8), ("Attack2", 0.9, 1.0)], Range=6,
                     Poison=dict(TotalMult=0.4, Seconds=4, Refresh=True), Desc="Fast strike plus poison."),
    "Pincer":   dict(Cycle=[("Attack1", 0.6, 0.6), ("Attack1", 0.6, 0.6), ("Attack2", 1.0, 1.0)], Range=4.5,
                     Desc="Fast pincer snaps, then a crush."),
    "Dive":     dict(Cycle=[("Attack1", 2.0, 2.0)], Range=4, DiveHeight=8, Desc="Dives from the air."),
    "Ram":      dict(Cycle=[("Attack1", 1.6, 1.6), ("Attack2", 0.9, 0.9)], Range=4.5, ChargeStuds=10,
                     Desc="Backs off, charges, then bites."),
    "Electric": dict(Cycle=[("Attack1", 0.7, 1.2)], Range=5, Radius=8, MaxTargets=5,
                     Desc="Electric sting around itself (AoE)."),
    "Slam":     dict(Cycle=[("Attack1", 1.4, 2.0)], Range=5, Radius=10, MaxTargets=6,
                     Desc="Ground slam with a shockwave (AoE)."),
    "Spikes":   dict(Cycle=[("Attack1", 1.35, 1.6)], Range=16, Volley=dict(Spikes=5, Cone=40, Speed=90),
                     Desc="Fires a volley of 5 spikes (mult is for all 5 hitting one target)."),
}


def attack_dps(t):
    c = ATTACK_TYPES[t]["Cycle"]
    extra = ATTACK_TYPES[t].get("Poison", {}).get("TotalMult", 0) / sum(x[2] for x in c) * 1.0
    return sum(x[1] for x in c) / sum(x[2] for x in c) + extra


COMBAT_FEEL = {
    "BlendSeconds": 0.15, "HitStopSeconds": 0.05, "HitStopWhen": "hit >= 10% of target max HP, heavy or ultimate",
    "Knockback": {"Studs": 3, "BossImmune": True, "HeavyStuds": 6},
    "HitFlash": {"Seconds": 0.12, "Colour": "#FFFFFF", "Highlight": True},
    "Dodge": {"ChanceAfterHit": 0.15, "Cooldown": 4, "StepBack": 4, "InvulnerableSeconds": 0.25},
    "DamageNumbers": {"PoolSize": 24, "Life": 0.9, "BigHitScale": 1.5, "MaxPerSecondPerTarget": 6,
                      "Format": "short (1.2K, 3.4M)"},
    "MoveToRange": {"RangeSlack": 0.5, "Strafe": True, "FaceTurnSpeed": 540},
    "DeathDissolveSeconds": 1.2,
}

# ====================================================================== items 1 + 2: garden wander, pet follow
WANDER = {
    "MinSpacing": 6, "SeparationRadius": 4, "SeparationStrength": 6, "PoissonAttempts": 30,
    "IdleSeconds": [2, 6], "NextPointDistance": [6, 18], "EdgeMargin": 2,
    "AvoidTags": ["Path", "Structure", "Pedestal", "Wall"], "SpeedOfWalk": 0.6,
    "IdleActions": {"Fidget": 0.35, "Happy": 0.08, "LookAtPlayerWithin": 14},
    "SpawnSpread": "poisson-disc over the whole garden", "ClientOnly": True, "UpdateHz": 15,
}
PET_FOLLOW = {
    "Distance": [4, 6], "Slots": {"1": [180], "2": [140, 220], "3": [180, 125, 235], "4": [150, 210, 105, 255]},
    "TeleportDistance": 60, "MaxTurnSpeed": 540, "SpringHz": 4, "CatchUpSpeedMult": 1.25,
    "RunAboveSpeedRatio": 1.35, "WaitFaceForwardAfter": 1.5, "JumpWhenPlayerJumpsWithin": 8, "JumpDelay": 0.15,
    "HappyChance": {"OnEquip": 1.0, "OnLevelUp": 1.0, "IdleEvery6s": 0.2},
    "Playback": {"MinRate": 0.6, "MaxRate": 1.6}, "BobAmplitude": 0.08,
}

# ====================================================================== item 5: bosses
BOSS_HP_X = {"FeralWild": 20, "FrozenWild": 16, "AbyssWild": 14}       # v0.6 had 30 (spec item 9: 60-120 s solo)
SERVER_BOSS_HP_X = {"FeralWild": 45, "FrozenWild": 36, "AbyssWild": 30}  # v0.6 had 60
HAZARD = {"FeralWild": "Fire", "FrozenWild": "Ice", "AbyssWild": "Acid"}
HAZARD_FX = {"Fire": dict(DamagePctPerSecond=6, Extra=None),
             "Ice": dict(DamagePctPerSecond=4, Extra=dict(Slow=0.4)),
             "Acid": dict(DamagePctPerSecond=5, Extra=dict(DamageTakenBonus=0.15))}
BOSSES = [  # name, island, body, level, server?, signature (shape, name)
    ("Big Goo", "FeralWild", "Giant Blob", 10, False, ("Leap", "Goo Bounce")),
    ("Feral Colossus", "FeralWild", "its current model", 30, True, ("Ring", "Quake Ring")),
    ("The Abomination", "FeralWild", "its current model", 40, False, ("Charge", "Rampage")),
    ("The Storm Tyrant", "FeralWild", "its current model", 65, False, ("Barrage", "Thunder Rain")),
    ("Snowball Goo", "FrozenWild", "Giant Blob", 60, False, ("Leap", "Snow Bounce")),
    ("Frost Colossus", "FrozenWild", "Giant Mammoth", 80, True, ("Ring", "Glacier Quake")),
    ("The Frostbite Hydra", "FrozenWild", "Giant Hydra", 85, False, ("Cone", "Triple Frost Breath")),
    ("The Blizzard Wyrm", "FrozenWild", "Giant Wyvern", 105, False, ("Line", "Blizzard Dive")),
    ("Old Clamjaw", "AbyssWild", "Giant Crab", 120, False, ("Charge", "Shell Rush")),
    ("The Gloom Angler", "AbyssWild", "Giant Piranha", 185, False, ("Barrage", "Lure Bombs")),
    ("Deep Leviathan", "AbyssWild", "Giant Leviathan", 200, True, ("Line", "Abyss Surge")),
    ("The Abyss Sovereign", "AbyssWild", "Giant Kraken", 290, False, ("Ring", "Tentacle Storm")),
]
BOSS_ATTACKS = {  # shape, telegraph seconds, % of a player's max HP, pets x v0.6 boss damage, cooldown, size
    "Slam":    dict(Shape="Circle", Telegraph=1.0, PlayerDamagePct=30, PetDamageMult=2.0, Cooldown=6, Radius=11),
    "Charge":  dict(Shape="Line", Telegraph=1.0, PlayerDamagePct=25, PetDamageMult=1.8, Cooldown=8, Length=45,
                    Width=9),
    "Barrage": dict(Shape="Circles", Telegraph=1.1, PlayerDamagePct=15, PetDamageMult=1.0, Cooldown=10,
                    Count=[5, 7, 9], Radius=5),
    "Summon":  dict(Shape="None", Telegraph=1.2, Count=[3, 4, 5], MinionHpMult=0.4, Cooldown=22, MaxAlive=6),
    "Pools":   dict(Shape="Circles", Telegraph=1.0, Count=3, Radius=8, Seconds=8, Cooldown=14),
    "Leap":    dict(Shape="Circle", Telegraph=1.2, PlayerDamagePct=28, PetDamageMult=2.0, Cooldown=9, Radius=12),
    "Ring":    dict(Shape="Ring", Telegraph=1.1, PlayerDamagePct=22, PetDamageMult=1.5, Cooldown=10, Inner=8,
                    Outer=22),
    "Cone":    dict(Shape="Cone", Telegraph=1.0, PlayerDamagePct=26, PetDamageMult=1.8, Cooldown=8, Range=30,
                    Angle=60),
    "Line":    dict(Shape="Line", Telegraph=1.0, PlayerDamagePct=25, PetDamageMult=1.8, Cooldown=8, Length=60,
                    Width=10),
}
BOSS_PHASES = [  # spec item 5: 100-60, 60-25, 25-0
    dict(Phase=1, From=1.00, To=0.60, Attacks=["Slam", "Charge", "Signature"], CooldownMult=1.0, SpeedMult=1.0,
         TelegraphMult=1.0, Enrage=False),
    dict(Phase=2, From=0.60, To=0.25, Attacks=["Slam", "Charge", "Signature", "Barrage", "Summon"],
         CooldownMult=0.85, SpeedMult=1.15, TelegraphMult=1.0, Enrage=False),
    dict(Phase=3, From=0.25, To=0.00, Attacks=["Slam", "Charge", "Signature", "Barrage", "Summon", "Pools", "Leap"],
         CooldownMult=0.7, SpeedMult=1.3, TelegraphMult=0.8, Enrage=True),
]
BOSS_AI = {"IntroSeconds": 2.5, "IntroInvulnerable": True, "PhaseChangeSeconds": 1.5, "PhaseChangeInvulnerable": True,
           "ThreatWindow": 8, "SwitchTargetAtThreatX": 1.3, "DashWhenTargetFarther": 25, "DashCooldown": 5,
           "DashSpeed": 70, "IdleBetweenAttacks": [0.6, 1.0], "NeverWander": True, "LeapMinPhase": 3,
           "WeakPoints": dict(Count=[2, 3], DamageMult=1.5, GlowWhenHit=True),
           "Credit": dict(MinDamageShare=V6.MIN_DAMAGE_SHARE, RewardsScaleWithShare=True, ShareCap=0.5)}

# ====================================================================== item 8: Monster Arena
MONSTER_ARENA = {
    "EnemyLevel": "party average level (min the lowest member + 5)",
    "Waves": dict(BaseCount=4, CountPerWave=1.2, MaxAlive=14, MaxCount=24, HpGrowth=1.07, DamageGrowth=1.05,
                  SpawnGates=4, SpawnInterval=0.6, BreakSeconds=10, HealOnBreakPct=35),
    "Roles": {
        "Melee":  dict(Hp=1.0, Damage=1.0, Speed=16, FromWave=1, Weight=[5, 4, 3], PlayerDamagePct=8),
        "Ranged": dict(Hp=0.7, Damage=0.8, Speed=14, FromWave=2, Weight=[2, 3, 3], KeepDistance=25,
                       PlayerDamagePct=6),
        "Fast":   dict(Hp=0.5, Damage=0.6, Speed=26, FromWave=3, Weight=[0, 2, 3], PlayerDamagePct=5),
        "Tank":   dict(Hp=3.0, Damage=1.5, Speed=10, FromWave=4, Weight=[0, 1, 2], PlayerDamagePct=12),
    },
    "WeightBands": [1, 6, 12],          # Weight[i] applies from wave WeightBands[i]
    "MiniBoss": dict(EveryWaves=5, HpMult=12, Attacks=["Slam", "Charge", "Barrage"], TelegraphMult=1.0),
    "Coop": dict(HpExponent=0.8, MaxPlayers=6),
    "Events": dict(FromWave=3, Chance=0.4, NoRepeat=True, NotOnMiniBossWaves=True,
                   List={"LowGravity": dict(Gravity=70), "LavaFloor": dict(RiseSeconds=20, SafeRadiusEnd=0.45,
                                                                             DamagePctPerSecond=10),
                         "DoubleDamage": dict(Mult=2, Everyone=True), "Fog": dict(Visibility=45, OutlineWithin=25)}),
    "BreakShop": dict(CardsShown=3, Currency="Arena Coins", CoinsPerCalm=1, CoinsPerMiniBoss=10,
                      Cards={"Heal": dict(Cost=6, HealPct=50), "Sharpen": dict(Cost=10, DamagePct=10),
                             "Swift": dict(Cost=8, SpeedPct=15), "Tough": dict(Cost=10, MaxHpPct=20),
                             "SecondWind": dict(Cost=18, Revives=1), "PetFrenzy": dict(Cost=12, PetDamagePct=20)}),
    "Rewards": dict(BiomassPerWaveCalmsMult=0.5, BiomassWaveGrowth=0.04, ShardsPerMiniBoss=4, XpMult=0.5),
    "Leaderboard": dict(Stat="bestWave", Board="Best wave (all time)", Top=50),
    "Downed": dict(OutUntilRunEnds=True, ReviveByCard=True),
}

# ====================================================================== items 12-14: spins and free skips
SPINS = {
    "Reel": {"Tiles": 48, "ResultIndex": 42, "TileWidth": 96, "SpinSeconds": 3.4, "ReducedMotionSeconds": 0.8,
             "Easing": "Quint Out", "Overshoot": 0.12, "TickEveryTile": True, "TickPitchRise": 0.25,
             "FinalFlash": "rarity colour, 0.35 s, behind the tile only", "FillRule": "tiles drawn with the same odds "
             "as the server roll, the result tile placed at ResultIndex"},
    "Upgrader": {"Outcomes": "read from the live Upgrader odds (Phase 0)", "Example": {
        "Common": 0.60, "Uncommon": 0.28, "Epic": 0.10, "Legendary": 0.02}, "ServerDecidesFirst": True},
    "Splicer": {"Outcomes": "exactly the rows of the Splicer side panel (Phase 0)", "ServerUsesSameTable": True},
    "FreeSkips": {"PerDay": 3, "WindowSeconds": 86400, "Mode": "rolling from first use", "UsedBeforeRobux": True,
                  "RobuxProduct": "UpgraderCooldownSkip (19 R$)"},
}

# ====================================================================== mutant bodies (DESIGN_DECISIONS.md)
BODY_TABLE = """Blob hop Quadruped Default|Ant insect6 MultiLeg Pincer|Beetle insect6 MultiLeg Default|
Gecko sprawl Quadruped Tongue|Rat biped Biped ClawBite|Slug glide Snake Default|Mole biped Biped ClawBite|
Scorpion arach8 MultiLeg Pincer|Hornet float Flyer Dive|Crab arach8 MultiLeg Pincer|Piranha swim Swimmer Ram|
Spider arach8 MultiLeg Web|Porcupine quad Quadruped Spikes|Frog hop Quadruped Tongue|Owl bird Flyer Dive|
Mantis insect4 MultiLeg Pincer|Cobra rear Snake Strike|Shark biped Biped Ram|Raptor biped Biped ClawBite|
Bat flapwalk Flyer Dive|Jellyfish float Swimmer Electric|Wolf quad Quadruped ClawBite|Panther quad Quadruped ClawBite|
Angel float Flyer Dive|Demon biped Biped ClawBite|Worm rear Snake Ram|Mammoth quad Quadruped Slam|
Axolotl sprawl Quadruped Tongue|Yeti ape Biped Slam|Basilisk sprawl Quadruped Strike|Kraken tentacle Swimmer Slam|
Minotaur biped Biped Ram|Griffin quad Quadruped ClawBite|Hydra quad Quadruped Strike|Kitsune quad Quadruped ClawBite|
Manticore quad Quadruped Spikes|Dragon quad Quadruped ClawBite|Unicorn quad Quadruped Default|
Phoenix bird Flyer Dive|Cerberus quad Quadruped ClawBite|Thunderbird bird Flyer Dive|Wyvern flapwalk Flyer Dive|
Reaper float Swimmer Sword|Prismstag quad Quadruped Default|Shardback march Quadruped Spikes|Golem ape Biped Slam|
Glasswing insect4 Flyer Dive|Qilin quad Quadruped Default|Haloray swim Swimmer Electric|
Sunscarab insect6 MultiLeg Pincer|Orbweaver arach8 MultiLeg Web|Moonmoth insect4 Flyer Dive|
Skyserpent swim Snake Ram|Starwhale swim Swimmer Ram|Moonbear ape Biped Slam|Leviathan rear Snake Ram|
Singularity float Swimmer Electric|Sentinel march Biped Sword|Quasar quad Quadruped Electric|
Ouroboros roll Snake Ram|Chronowyrm quad Quadruped ClawBite|Worldroot march Biped Slam|Null float Swimmer Electric|
Glitch quad Quadruped ClawBite"""
BODIES = []
for row in BODY_TABLE.replace("\n", "").split("|"):
    n, fam, bt, at = row.split()
    BODIES.append({"Body": n, "Family": fam, "BodyType": bt, "Attack": at})
assert len(BODIES) == 64, len(BODIES)
BODY_TYPE_ANIMS = {
    "Quadruped": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge"],
    "Biped": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge"],
    "MultiLeg": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge"],
    "Snake": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge"],
    "Flyer": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge", "Hover",
              "Fly"],
    "Swimmer": ["Idle", "Fidget", "Walk", "Run", "Jump", "Fall", "Land", "Happy", "Hit", "Death", "Dodge", "Hover",
                "Fly"],
}

# ====================================================================== economy pace in the Wilds (item 9 side effect)
WILD_PACE = {"TravelSeconds": 3.0, "V06CalmSeconds": V6.KILL_SECONDS,
             "RewardPerCalmMult": None}          # set by balance: keeps Biomass/XP per minute near v0.6
