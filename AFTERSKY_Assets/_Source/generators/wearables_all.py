"""Runs every AFTERSKY wearables builder in one Blender process (AK_ONLY / AK_TEX / WR_FIT still apply).
cd /workspace/lead-radar-deploy/AFTERSKY_Assets && xvfb-run -a blender -b --factory-startup \
   --python _Source/generators/wearables_all.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wearables_head as H
import wearables_chest as C
import wearables_cloaks as CL
import wearables_handsfeet as HF
from wearables_common import K

K.run_batch(H.BUILDERS + C.BUILDERS + CL.BUILDERS + HF.BUILDERS)
