"""v3 progression formulas (mirrors Luau/Shared/Progression.lua) and the example tables in the spec."""
import math

def xp_req(L):            # XP from level L to L+1
    return int(120 * L ** 1.6 + 380)

def kills_per_level(L):   # same-level kills per level
    return 10 + 5 * math.log(L + 1)

def base_xp(mL):          # XP for one same-level kill of a level-mL monster
    return xp_req(mL) / kills_per_level(mL)

def gap_bonus(gap):       # gap = monster level - player level
    if gap <= -10: return 0.25
    if gap <= 0: return 1 + gap * 0.075
    if gap <= 25: return 1 + 0.12 * gap
    return 4 + 0.04 * (gap - 25)

def dmg_out(gap):         # your damage to a higher-level monster
    if gap <= 0: return 1.0
    return 1 / (1 + (gap / 6) ** 2.2)

def dmg_in(gap):          # its damage to you
    if gap <= 0: return max(0.6, 1 + gap * 0.02)
    if gap <= 25: return 1 + 0.08 * gap
    return 3 + 0.02 * (gap - 25)

def player_hit(L): return 10 + L                 # one M1 at level L (before gear/stats)
def player_hp(L): return 100 + 22 * L
def mob_hp(L): return player_hit(L) * 14         # ~14 same-level hits
def mob_hit(L): return player_hp(L) * 0.065      # ~15 hits to kill a same-level player

def duel(pL, mL, hits_per_s=1.6, mob_hits_per_s=0.7):
    gap = mL - pL
    ttk_mob = mob_hp(mL) / (player_hit(pL) * dmg_out(gap) * hits_per_s)
    ttk_you = player_hp(pL) / (mob_hit(mL) * dmg_in(gap) * mob_hits_per_s)
    return ttk_mob, ttk_you

def levels_from(xp, L):
    n = 0
    while xp >= xp_req(L):
        xp -= xp_req(L); L += 1; n += 1
    return n

if __name__ == "__main__":
    print("player 20 vs monster: level | time to kill it | time it kills you | winnable?")
    for m in (15, 20, 23, 25, 28, 30, 40, 60, 500):
        a, b = duel(20, m)
        print("  %4d | %7.1f s | %6.1f s | %s" % (m, a, b, "easy" if a < b * 0.4 else "struggle" if a < b else "no"))
    for m in (20, 25, 30, 500):
        xp = base_xp(m) * gap_bonus(m - 20)
        print("L20 kills L%d: %.0f XP = %d levels" % (m, xp, levels_from(xp, 20)))
    for L in (10, 100, 1000):
        print("L%d: xp_req %d, kills/level %.1f" % (L, xp_req(L), kills_per_level(L)))
