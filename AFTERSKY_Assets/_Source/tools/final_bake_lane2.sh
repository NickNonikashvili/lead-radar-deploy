#!/bin/bash
# Re-run generator entry files at full texture quality (no AK_TEX). Usage: final_bake.sh file1.py file2.py ...
cd /workspace/lead-radar-deploy/AFTERSKY_Assets
exec 9>/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/final_bake_lane2.lock
flock 9   # serialise bakes: concurrent invocations queue up here
LOG=/tmp/claude-0/-workspace-lead-radar-deploy/743d8214-0ace-5ce3-acf2-ace3b645621c/scratchpad/final_bake.log
for f in "$@"; do
  echo "=== $(date -u +%H:%M:%S) $f" >> $LOG
  env -u AK_TEX -u AK_ONLY xvfb-run -a blender -b --factory-startup --python "_Source/generators/$f" 2>&1 | grep -E "\[AK\] (batch|FAILED|WARNING)|Traceback" >> $LOG
done
echo "=== DONE $* $(date -u +%H:%M:%S)" >> $LOG
