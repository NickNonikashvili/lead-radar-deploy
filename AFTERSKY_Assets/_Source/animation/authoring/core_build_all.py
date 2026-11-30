"""Regenerate every core player animation (Locomotion, Combat, Weapons) in one go.

    cd _Source/animation/authoring && python3 core_build_all.py

Then preview (one Blender at a time):
    xvfb-run -a blender -b --factory-startup --python _Source/animation/preview_anim.py -- \
        Animations/Data/Locomotion Animations/Data/Combat Animations/Data/Weapons
and package everything (all animators' JSON):
    python3 _Source/animation/json2luau.py && python3 _Source/animation/make_index.py
"""
import core_combat
import core_locomotion
import core_weapons_melee
import core_weapons_ranged
from core_lib import report

if __name__ == "__main__":
    core_locomotion.build()
    core_combat.build()
    core_weapons_melee.build()
    core_weapons_ranged.build()
    bad = report()
