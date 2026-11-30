"""AFTERSKY catalysts, shields and jewelry - batch runner.

Builds every asset from the five category modules:
  catalysts_shields_jewelry_catalysts.py  -> Weapons/Catalysts   (11)
  catalysts_shields_jewelry_shields.py    -> Weapons/Shields     (8)
  catalysts_shields_jewelry_rings.py      -> Accessories/Rings   (12)
  catalysts_shields_jewelry_amulets.py    -> Accessories/Amulets (10)
  catalysts_shields_jewelry_relics.py     -> Accessories/Relics  (10)
Run (from AFTERSKY_Assets):
  xvfb-run -a blender -b --factory-startup --python _Source/generators/catalysts_shields_jewelry.py
Env: AK_ONLY="Name1,Name2" (asset names), AK_TEX=128 for draft bakes, CSJ_GROUP=rings,amulets to limit modules.
"""
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalysts_shields_jewelry_common import K

MODULES = ["catalysts", "shields", "rings", "amulets", "relics"]
groups = os.environ.get("CSJ_GROUP")
if groups:
    MODULES = [m for m in MODULES if m in [g.strip() for g in groups.split(",")]]

builders = []
for m in MODULES:
    path = os.path.join(HERE, f"catalysts_shields_jewelry_{m}.py")
    if not os.path.exists(path):
        continue
    mod = importlib.import_module(f"catalysts_shields_jewelry_{m}")
    builders += mod.BUILDERS

K.run_batch(builders)
