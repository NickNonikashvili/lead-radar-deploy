"""Grow a Mutant v0.3 spin check, plain Python (no Roblox, no Luau needed).
A port of DNA.fromTier / DNA.power / DNA.randomTrait from the v0.2 code, with the v0.3 tables from
Config_v03.lua. Every spin tier must land on its own rarity 100% of the time.
If you change Config.Spin.Tiers, Config.Bodies or the traits/auras, copy the change here and run:
    python spin_check.py"""
import random, sys
TRAITS = [("Tiny",.10,40),("Horns",.15,50),("ExtraEyes",.20,45),("Tail",.22,38),("Slime",.25,35),("Glow",.30,30),
          ("Spikes",.35,25),("Fungus",.40,20),("Wings",.45,18),("Crystal",.60,12),("Giant",.80,8),("Void",1.20,3)]
TM = {n: m for n, m, _ in TRAITS}
AURAS = [1, 1.8, 3, 5, 8, 13]
RAR = [("Common",0),("Uncommon",3),("Rare",12),("Epic",45),("Legendary",150),("Mythic",500),("Secret",1500),
       ("Divine",4500),("Celestial",12000),("Cosmic",30000),("Eternal",75000),("Glitched",200000)]
BODIES = dict(Blob=1,Beetle=1.5,Rat=2,Slug=2.5,Scorpion=4,Crab=6,Axolotl=8,Spider=10,Frog=15,Mantis=22,Shark=30,Bat=40,
              Wolf=60,Worm=100,Yeti=130,Kraken=180,Griffin=280,Hydra=420,Kitsune=600,Unicorn=850,Dragon=1200,Reaper=1800,
              Golem=2600,Demon=3600,Angel=5500,Phoenix=8000,Moonmoth=14000,Starwhale=20000,Leviathan=35000,Sentinel=50000,
              Ouroboros=90000,Glitch=250000)

def power(m):
    b = BODIES[m["body"]]
    return b * (1 + sum(TM[t] for t in m["traits"])) * AURAS[m["aura"] - 1] * (1.25 if m["el"] else 1)

def rindex(m):
    p = power(m); idx = 1
    for i, (_, mn) in enumerate(RAR, 1):
        if p >= mn: idx = i
    return idx

def rtrait(ex, r):
    pool = [(n, w) for n, _, w in TRAITS if n not in ex]
    if not pool: return None
    tot = sum(w for _, w in pool); roll = r.random() * tot; acc = 0
    for n, w in pool:
        acc += w
        if roll <= acc: return n
    return pool[-1][0]

def from_tier(tier, want, r):
    cand = None
    for _ in range(60):
        body = r.choice(tier["bodies"]); traits = []
        for _ in range(r.randint(*tier["traits"])):
            t = rtrait(traits, r)
            if t: traits.append(t)
        el = r.random() < tier["element"]
        cand = dict(body=body, traits=traits, aura=r.randint(*tier["aura"]), el=el)
        if rindex(cand) == want: return cand, "hit"
    guard = 0
    while rindex(cand) < want and guard < 20:
        guard += 1
        if len(cand["traits"]) < 4:
            t = rtrait(cand["traits"], r)
            if t: cand["traits"].append(t)
        elif cand["aura"] < 6: cand["aura"] += 1
        else: break
    while rindex(cand) > want and cand["traits"]:
        cand["traits"].pop()
    return cand, "nudged"

def run(tiers, n=4000, seed=1):
    r = random.Random(seed); bad = 0
    print(f"{'tier':10} {'exact':>7} {'above':>7} {'below':>7} {'1st-try hit':>11}  bodies seen")
    for i, t in enumerate(tiers, 1):
        ex = ab = be = hit = 0; seen = {}
        for _ in range(n):
            c, how = from_tier(t, i, r); k = rindex(c)
            ex += k == i; ab += k > i; be += k < i
            seen[c["body"]] = seen.get(c["body"], 0) + 1
        # how often a single attempt lands: rough
        for _ in range(n):
            body = r.choice(t["bodies"]); traits = []
            for _ in range(r.randint(*t["traits"])):
                tt = rtrait(traits, r)
                if tt: traits.append(tt)
            c = dict(body=body, traits=traits, aura=r.randint(*t["aura"]), el=r.random() < t["element"])
            hit += rindex(c) == i
        s = " ".join(f"{b}:{100*v/n:.0f}%" for b, v in sorted(seen.items(), key=lambda kv: -kv[1]))
        print(f"{t['name']:10} {100*ex/n:6.1f}% {100*ab/n:6.1f}% {100*be/n:6.1f}% {100*hit/n:10.1f}%  {s}")
        bad += (ab + be) > 0
    return bad

SPEC = [
 dict(name="Common",   bodies=["Blob","Beetle","Rat","Slug"],          traits=(0,1), element=0,   aura=(1,1)),
 dict(name="Uncommon", bodies=["Slug","Scorpion","Crab","Spider"],     traits=(0,2), element=.2,  aura=(1,1)),
 dict(name="Rare",     bodies=["Crab","Spider","Frog","Mantis"],       traits=(1,2), element=.4,  aura=(1,2)),
 dict(name="Epic",     bodies=["Frog","Mantis","Shark","Bat","Wolf"],  traits=(1,3), element=.6,  aura=(1,2)),
 dict(name="Legendary",bodies=["Wolf","Worm","Yeti"],                  traits=(1,3), element=.8,  aura=(2,2)),
 dict(name="Mythic",   bodies=["Yeti","Kraken","Griffin"],             traits=(1,3), element=1,   aura=(2,3)),
 dict(name="Secret",   bodies=["Kitsune","Unicorn","Dragon"],          traits=(1,2), element=1,   aura=(2,2)),
 dict(name="Divine",   bodies=["Angel","Phoenix"],                     traits=(0,1), element=.5,  aura=(1,1)),
]
if __name__ == "__main__":
    print("== v0.3 spin tiers (exact must be 100.0%)"); bad = run(SPEC); sys.exit(1 if bad else 0)
