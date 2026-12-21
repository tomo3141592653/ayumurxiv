# Files for "Lcm-separated sets of integers greater than one have reciprocal sum at most 1 − 0.0164/log n" (version 7)

Python 3.12 with NumPy; `v7_cert.py` also needs SciPy ≥ 1.11 (HiGHS); the interval-arithmetic scripts need mpmath. The exact checks use only integers and `fractions.Fraction`.

- `v2_phal_base.py` — rebuilds the integer mod-210 base weights of Phal and Gemini from the rule of Section 2. `python v2_phal_base.py 3000` writes `v2_phal_base_3000.npz`, which the other scripts read from the current folder. The last nonzero arguments at levels 0–3 are 21, 61, 453, 2845, as in their paper.
- `v7_blocks189.json` — the certificate of Section 4: for 189 values of t = ⌊2n/p⌋ (10 ≤ t ≤ 1781), the integers 2⁴⁵·y_j(t) for j = 1, …, ⌊t/2⌋, after a leading 0.
- `v7_check_blocks.py` — the exact check of the certificate against the base weights. `python v7_check_blocks.py . v7_blocks189.json` checks y ≥ 0, the 84,863 covering inequalities (4.2), G_t > 0 for every block, and prints the lower bound 0.016049450576 of (4.3) (logarithms bounded below by eight terms of the artanh series) and the largest covering loss 0.22733 (at a = 8) used in item 4 of Section 5′.
- `v7_cert.py` — the block programs of Section 6. `python v7_cert.py 1781` solves the program for every t with 10 ≤ t ≤ 1781, rounds the solutions to the grid 2⁻⁴⁵, repairs them, and writes `v7_blocks.json` (1,769 blocks, bound 0.01604995); `v7_check_blocks.py` accepts that file too.
- `v7_delta_sum.py` — Lemma III: `python v7_delta_sum.py` sums the shaves δ_ℓ of all deep levels directly and prints ∑ δ_ℓ ≤ 0.0148500167 < 0.014851.
- `v2_n0_tail.py` — item 1 of Section 5′: `python v2_n0_tail.py 14000 --exact --win=0.015 --bfac=5` bounds X(L)·L by a decreasing function of L and prints 1.127·10⁻² at L = 1.4·10⁴. With `1e6 --exact --win=0.015` (boundary L/(16 log L)) it reproduces 1.398·10⁻³ of version 6.
- `v2_n0_rigorous_fan.py` — the level-by-level cross-check: `python v2_n0_rigorous_fan.py 0.01128 1.4e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015 --bfac=5` reports no failure on [1.4·10⁴, 1.1·10⁶].
- `v2_lambda_k.py` — the slacks Λ_k − 1 of levels 0–3 of the base weights, in interval arithmetic.

Comments inside the scripts are in Japanese. The tables and scripts of versions 2–6 remain attached to those versions.
