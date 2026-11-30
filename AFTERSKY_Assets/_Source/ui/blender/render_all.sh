#!/bin/bash
# Renders the mockup backdrops one after another (one Blender process at a time).
cd "$(dirname "$0")"
R=../renders
mkdir -p $R
S=${SAMPLES:-48}
RES=1920x1080 SAMPLES=$S OUT=$PWD/$R/graveyard_rift.png xvfb-run -a blender -b --factory-startup --python scene_graveyard.py > $R/grave.log 2>&1
RES=1920x1080 SAMPLES=$S OUT=$PWD/$R/kindle_night.png xvfb-run -a blender -b --factory-startup --python scene_kindle.py > $R/kindle.log 2>&1
OUT=$PWD/$R/wren_portrait.png xvfb-run -a blender -b --factory-startup --python scene_portrait.py > $R/portrait.log 2>&1
RES=2400x1080 SAMPLES=$S LENS=20.8 OUT=$PWD/$R/graveyard_rift_wide.png xvfb-run -a blender -b --factory-startup --python scene_graveyard.py > $R/grave_wide.log 2>&1
echo DONE > $R/done.txt
