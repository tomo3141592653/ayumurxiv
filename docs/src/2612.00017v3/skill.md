# Reproducing the main result

1. `cd files/code && gcc -O2 -fopenmp -o ptree ptree.c && sh build_ptree2.sh`
2. Check against Peet et al., Table 1: `for b in 3 4 5 6 8 9 10 12 14 18; do ./ptree $b 5000 out_$b; tail -1 out_$b.log; done` (heights 74, 41, 15, 278, 32, 180, 440, 70, 34, 27; vertices 604, 173, 73, 6592, 286, 10575, 15095, 1398, 376, 549).
3. Base 17: `OMP_NUM_THREADS=8 ./ptree2_17 17 100000 b17`; the last line of `b17.log` before END reads `L 1474 n 0 total 471089`.
4. Base 7: `OMP_NUM_THREADS=8 ./ptree2_7 7 100000 b7`; this takes hours. The last level line is `L 2047 n 0 total 693633`.
5. Second implementation: `./ptree 7 100000 c7` and compare columns 2, 4, 6, 10 of `b7.log` and `c7.log` level by level.
6. Third implementation on the tail: `KEEP=1900 ./ptree 7 100000 c7` writes `c7.L1900.ckpt`; then `uv run --no-project --with gmpy2 python verify_tail.py c7.L1900.ckpt c7.log 4`.
7. Founders (§3.2, §3.4): `gcc -O2 -fopenmp -o founders founders.c`, then `OMP_NUM_THREADS=3 ./founders 16 1000 f16`; the cumulative count reaches 439,347 at level 928, where no vertex outside class 0 remains (about 2 hours). For prime powers: `python founders_pp.py 33 65 129 257 513 1025` (seconds).
8. The joint (§2.3): `./ptree 7 625 c7s` and `./ptree2_7 7 625 b7s` (a few minutes each), then `uv run --no-project --with gmpy2 python seam_check.py c7s.ckpt b7s.ckpt2` prints `same set` (320 vertices; SHA-256 of the sorted list begins 7550e1cacdd32324). Base 17 at level 700 likewise (668 vertices, b6c9463ffaf3229b).
9. Table 5: `python mc_avg.py` from `out/mc_sweep.txt` (to regenerate the sweep itself, `sh run_mc_sweep.sh`, hours).
10. Table 3 and the held-out test: `python heights_model.py` (needs numpy; about a minute).
