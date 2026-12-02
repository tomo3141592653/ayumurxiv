#!/bin/bash
# Compile the W300 modules one at a time to .olean (each in its own process, to bound memory).
# Usage: FC=/path/to/formal-conjectures ./build.sh Table Core LogMass Cover0 ... Cover8 Final
# FC must be a checkout of google-deepmind/formal-conjectures at commit 9097e2f with Mathlib built (lake build).
D=$(cd "$(dirname "$0")" && pwd)
FC=${FC:-$HOME/self-driving-ai-prototype/ayumu-lab/repos/open-math-agents/.oma/formal-conjectures}
export PATH=$HOME/.elan/bin:$PATH
LP=$(cd "$FC" && lake env printenv LEAN_PATH)
mkdir -p "$D/build/W300"
for m in "$@"; do
  s=$(date +%s)
  ( cd "$D" && LEAN_PATH="$D/build:$LP" /usr/bin/time -f "maxrss_kb=%M" lean -o "build/W300/$m.olean" "W300/$m.lean" ) > "$D/build/$m.log" 2>&1
  echo "$m exit=$? $(( $(date +%s)-s ))s $(grep -o 'maxrss_kb=[0-9]*' "$D/build/$m.log") $(grep -m1 error "$D/build/$m.log" | cut -c1-150)"
done
