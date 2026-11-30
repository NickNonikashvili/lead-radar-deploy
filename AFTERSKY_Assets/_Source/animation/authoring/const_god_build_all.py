"""Build every God Tier and Grade ??? constellation animation + the spec doc.

    python3 _Source/animation/authoring/const_god_build_all.py
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import const_god_lib as L

MODULES = ["const_god_thunder_sovereign", "const_god_one_eyed_wanderer", "const_god_weigher_of_hearts",
           "const_god_world_serpent", "const_god_broken_moon", "const_god_fire_thief", "const_god_lord_below",
           "const_god_grey_eyed_strategist", "const_god_smith_of_the_burning_mountain", "const_god_feathered_serpent",
           "const_god_shapeshifting_trickster", "const_god_sun_who_sails", "const_god_last_witness", "const_god_bonds"]

if __name__ == "__main__":
    only = sys.argv[1:]
    for m in MODULES:
        if only and not any(o in m for o in only):
            continue
        importlib.import_module(m).build()
    print(f"wrote {len(L.REGISTRY)} animations")
    if not only and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "const_god_spec.py")):
        importlib.import_module("const_god_spec").write(L)
