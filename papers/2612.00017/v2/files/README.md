# Files for "Digit-sum quotient trees in bases 7 and 17 are finite, and founder counts for 3 ≤ b ≤ 18"

## code/
- `ptree.c` — builds T_b(a_0) level by level; digits one byte each, digit sum updated from the number of carries. `gcc -O2 -fopenmp -o ptree ptree.c`; `[A0=root] [KEEP=level] ./ptree b maxlevel outprefix [resume]`. Writes `outprefix.log` (one line per level: level, number of vertices, cumulative count, smallest and largest digit length, seconds, counts per residue class mod b−1), `outprefix.kids` (histogram of the number of children per level) and `outprefix.ckpt` (saved state every 25 levels; with KEEP also `outprefix.L<level>.ckpt`).
- `ptree2.c`, `build_ptree2.sh` — the same with 64-bit words in base b^K and a digit-sum table; `sh build_ptree2.sh` builds `ptree2_<b>` with constants for b = 7, 10, 11, 13, 15, 16, 17. `FROM_CKPT=file.ckpt` starts from a state saved by ptree.
- `verify_tail.py` — independent re-computation from a saved state with gmpy2 (`uv run --no-project --with gmpy2 python verify_tail.py state.ckpt[2] c_side.log 4`).
- `ptree_tag.c` — ptree with each vertex tagged by the level at which its lineage entered class 0 (founders, §3.2).
- `tree.c` — the first single-threaded version (used to check ptree against Table 1 of Peet et al.).
- `mc.c`, `run_mc_sweep.sh` — Monte Carlo of the number of children (§4.1). `./mc b c d T seed [logu]`.
- `run_roots.sh` — the base-10 trees with roots in [10^6, 10^6+3000) (§5.2).

## out/
- (`p7.log` and `p17.log` contain some levels twice, from restarts that were stopped; the last occurrence of a level is from the completed run.)
- `r7.log`, `q7.log`, `p7.log`, `verify7.txt` — base 7: ptree2 levels 1–625, ptree2 626–2047, ptree 626–2047 (ptree's own levels 1–625 are in `p7_upto.log`), verify_tail.py 1901–2047. Same naming for base 17 (`r17`, `q17`, `q17b`, `p17`, `p17_upto`, `verify17.txt`).
- `p<b>.log`, `p<b>.kids` for the settled bases of Table 1 (3, 4, 5, 6, 8, 9, 10, 12, 14, 18).
- `tag<b>.log`, `tag<b>.tag` — founder tagging for Table 2 (`.tag`: level, number of vertices outside class 0, then `entry_level:count`).
- `q11.log` — base 11, still running when the paper was submitted.
- `mc_sweep.txt` — Table 4 (columns: b, class, d, samples, mean, variance, standard error, fraction childless | mean by leading digit).
- `roots_b10_founders.txt` — §5.2: root, height, number of vertices, capped flag, founder depths.
- `big_root_a1000381.log` — the large base-10 tree of §5.3.
