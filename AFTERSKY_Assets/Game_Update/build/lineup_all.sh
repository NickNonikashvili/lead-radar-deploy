#!/bin/bash
# OUT=<dir> ./lineup_all.sh <set> : before at its own width, then after at the same scale
SPANS="beasts:103:14 missions:107:15 people:74:14 items:118:17"
for s in $SPANS; do IFS=: read n span ht <<< "$s"; [ "$n" = "$1" ] && for m in before after; do SPAN=$span HT=$ht blender -b --python render_lineup.py -- $n $m >/dev/null 2>&1; done; done
