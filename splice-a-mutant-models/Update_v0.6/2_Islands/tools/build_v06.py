"""Build the v0.6 island kits with blender/build.py, but with Cycles held to 2 threads (shares the CPU).

    nice -n 5 <blender-python> Update_v0.6/2_Islands/tools/build_v06.py --modules v06_frost --render --res 512 \
        --samples 24 --manifest <out>/manifest_raw.json --out Update_v0.6/2_Islands
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLENDER = os.path.normpath(os.path.join(HERE, "..", "..", "..", "blender"))
sys.path.insert(0, BLENDER)
sys.argv = [os.path.join(BLENDER, "build.py")] + sys.argv[1:]

import bpy  # noqa: E402
from sam import core  # noqa: E402

_orig = core.setup_render


def _setup_render(*a, **kw):
    _orig(*a, **kw)
    sc = bpy.context.scene
    sc.render.threads_mode = "FIXED"
    sc.render.threads = int(os.environ.get("V06_THREADS", "2"))


core.setup_render = _setup_render
import importlib  # noqa: E402

build = importlib.import_module("build")
_load = build.load_modules


def _load_modules(names):
    c = _load(names)
    c.setup_render = _setup_render      # load_modules reloads core; re-patch
    return c


build.load_modules = _load_modules
build.main()
