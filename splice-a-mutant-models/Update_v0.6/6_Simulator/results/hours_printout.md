# Hours printout (Change 1)

XP per level: v0.5 curve up to level 130, then `X(L) = X(130) x 1.03^(L - 130)`. A player's level resets at each rebirth, so the XP column is XP from level 1 in one go; the hours are real play time including all rebirths before it.

| Level | XP for this level | Total XP from level 1 | Rebirths needed | typical | payer | casual |
|---|---|---|---|---|---|---|
| 10 | 2.5K | 8.89K | 0 | 31 min | 28 min | 48 min |
| 30 | 39K | 342K | 0 | 5.7 h | 5.5 h | 9.3 h |
| 50 | 200K | 2.46M | 2 | 19.9 h | 19.3 h | 32.8 h |
| 100 | 3.7M | 68.2M | 7 | 83.9 h | 81.0 h | 139 h |
| 150 | 31M | 810M | 12 | 251 h | 249 h | 424 h |
| 200 | 130M | 4.38B | 15 | 516 h | 513 h | 874 h |
| 250 | 590M | 20B | 18 | 958 h | 956 h | not in 1,600 h |
| 300 | 2.6B | 88.7B | 20 | 1404 h | 1401 h | not in 1,600 h |

Medians of 5 simulated players per profile. To tune: change `XP_G` in tools/data_v06.py, run it, then the simulator and this script.
