#!/bin/bash
cd "$(dirname "$0")"; T=${1:-60}
./run.sh b9 -3,0,1 -1,-2 9 $T 2 0.5; ./run.sh a10 -2,0,1 -1 10 $T 2 0.5
