#!/bin/bash
# SpliceFx scenarios (31 checks) on a mock Roblox engine, with the real SpliceToss and GlitchName.
# Usage: bash build.sh [path/to/luau]
set -e
cd "$(dirname "$0")"
CODE=../..
LUAU=${1:-luau}
{
	cat mock_types.lua
	cat mock_world.lua
	cat prelude.lua
	echo 'Mock.sources = {}'
	printf 'Mock.sources.SpliceToss = [=====['; cat "$CODE/SpliceToss.lua"; echo ']=====]'
	printf 'Mock.sources.GlitchName = [=====['; cat "$CODE/GlitchName.lua"; echo ']=====]'
	printf 'Mock.sources.SpliceFx = [=====['; cat "$CODE/SpliceFx.lua"; echo ']=====]'
	cat harness.lua
} > _bundle.lua
"$LUAU" _bundle.lua
