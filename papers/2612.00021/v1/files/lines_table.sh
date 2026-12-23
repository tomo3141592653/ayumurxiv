cd "$(dirname "$0")"; export OMP_NUM_THREADS=2
for s in 33x32 41x36;do for N in 3 4;do uv run python two_lines_v2.py run $N rect $s 12;done;done;echo 終わり
