# Reproducing the numbers

Run from `files/`. Python 3.11+ with numpy, scipy, mpmath and matplotlib. Each step needs less than 3 GB of memory.

1. Table of Section 7: `bash lines_table.sh` (about 4 minutes; replace `uv run python` by `python` if you do not use uv). Expected for N=3 on 33x32: T=15 gives -0.0743 and T=20 gives -0.1222.
2. Check of the two-line problem against exact finite-z values: `python two_lines_v2.py check`. The extrapolated exact value should agree with the column "あり" (with exchange) for Z_3, about 22.5 against 22.6 on the smallest cross-section.
3. Exact finite example of Section 7: `python iso_simple_exact.py 3 "(7,4,4)" 4 17,18,20 3`. The weights 7:4:4 are the dual weights for z=1/5. Expected: D = 2.4e-21, -8.1e-22, -3.2e-23, all four regions simple.
4. Proposition 3: `python strong_check.py`. The ratios should approach 2, 2, 6, 2, 4.
5. Exchange identity, Eq. (4): `python check_thmB.py`.
6. Theorem 1: `python z2_ssa.py`. The minimum should be zero up to rounding or positive.
7. Broken reflection symmetry: `python break_assumptions.py`. Expected for Z_2: 0 of 300 violations with symmetric couplings, 185 of 300 without.
8. Four dimensions: `python z2_4d_simple.py 0 all` and `python z2_4d_simple.py 0 simple` (random search, about 40 seconds each; the values depend on the speed of the machine).
