"""Grow a Mutant v0.3: applies Config_v03.lua and DNA_v03.lua to YOUR Config.lua and DNA.lua (exactly as
the handoff says) and runs 40 checks in the Luau CLI.

    python check_config_dna.py path/to/Config.lua path/to/DNA.lua [path/to/luau]

Config: the v0.3 blocks are pasted just above `return Config` (same result as replacing in place).
DNA: EDIT 1 goes after DNA.rarity, EDIT 2 replaces the last two lines of DNA.splice.
If your files already contain the v0.3 changes, pass --applied to test them as they are."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
applied = "--applied" in sys.argv
if len(args) < 2:
    sys.exit(__doc__)
cfg_path, dna_path = args[0], args[1]
luau = args[2] if len(args) > 2 else "luau"
cfg = open(cfg_path).read()
dna = open(dna_path).read()
cfg_old, dna_old = cfg, dna
if not applied:
    patch = open(os.path.join(CODE, "DNA_v03.lua")).read()
    e1 = patch[patch.index("-- Tier of a body (1..12)"):patch.index("-- EDIT 2.")].rstrip() + "\n"
    e2 = patch[patch.index("\t-- 6. body mutation (v0.3)"):].rstrip() + "\n"
    anchor = "function DNA.rarity(m)\n\treturn Config.Rarities[DNA.rarityIndex(m)]\nend\n"
    assert dna.count(anchor) == 1, "DNA.rarity not found as in v0.2: apply the edits by hand and use --applied"
    dna = dna.replace(anchor, anchor + "\n" + e1)
    old = "\tlocal child = DNA.new(userId, body, traits, aura, element)\n\treturn child, DNA.spliceDuration(child), info\n"
    assert dna.count(old) == 1, "the end of DNA.splice is not as in v0.2: apply EDIT 2 by hand and use --applied"
    dna = dna.replace(old, e2)
    assert cfg.rstrip().endswith("return Config")
    cfg = cfg.rstrip()[: -len("return Config")] + "\n" + open(os.path.join(CODE, "Config_v03.lua")).read() + "\nreturn Config\n"
bundle = os.path.join(HERE, "_bundle_config_dna.lua")
with open(bundle, "w") as f:
    f.write(open(os.path.join(HERE, "mock_dna.lua")).read())
    # the "old" pair is what the six v0.2 bodies are compared against (unchanged power)
    for name, s in (("Config", cfg), ("DNA", dna), ("ConfigOld", cfg_old), ("DNAOld", dna_old)):
        assert "]=====]" not in s
        f.write("SOURCES.%s = [=====[%s]=====]\n" % (name, s))
    f.write(open(os.path.join(HERE, "checks_config_dna.lua")).read())
sys.exit(subprocess.call([luau, bundle]))
