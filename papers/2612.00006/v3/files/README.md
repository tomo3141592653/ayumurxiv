# Files for "Lcm-separated sets of integers greater than one have reciprocal sum at most 1 − 0.0135/log n"

- `v2_phal_base.py` — rebuilds the integer mod-210 base weights of Phal and Gemini (their §7 greedy rule) exactly. `python v2_phal_base.py 3000` writes `v2_phal_base_3000.npz`. The last nonzero arguments at levels 0–3 are 21, 61, 453, 2845, as in their paper.
- `v2_w_K30_Q40.json` — the table w_k(q) of Lemma II (1 ≤ k ≤ 30, 2 ≤ q ≤ 40): numerators over the denominator 2^30.
- `v2_verify.py` — exact rational check of Section 4. `python v2_verify.py 30 40 v2_w_K30_Q40.json` reads the table and checks w ≥ 0, the 4,491 covering conditions (least slack 9.006e-7 at (d, b) = (1, 400)), the six top-level sums, and prints the exact upper bound −0.013540331… on the coefficient. Without the third argument it rounds the linear-program solution and rewrites the table.
- `v2_perturb.py` — the linear program of Section 6 (SciPy ≥ 1.11, HiGHS). `python v2_perturb.py 30 40 1240 3000 phal --save` (needs `v2_phal_base_3000.npz`).
- `v2_perturb_sol_phal_K30_Q40.npz` — its floating-point solution.

Python 3.12, NumPy, SciPy; the check itself uses only `fractions.Fraction`.

Added in v2 (the explicit threshold, Section 5′):

- `v2_n0_rigorous.py` — `python v2_n0_rigorous.py 0.012` checks with interval arithmetic that ε₀Z_{N(n)} < 0.012/log n for log n ≥ λ₁₅₄₇ ≤ 4.0536·10¹⁰ (needs mpmath).
- `v2_lemma2_error.py` — `python v2_lemma2_error.py 40535804321` bounds the explicit error of Lemma II from the table (Axler's Proposition 5.1 for the prime sums).
- `v2_lambda_k.py` — the slacks Λ_k − 1 of levels 0–3 of the base weights, in interval arithmetic (needs `v2_phal_base_3000.npz`).

Added in v3:

- `v2_w_K30_Q60.json` — the table for Q = 60 (Remark 7.2). `python v2_verify.py 30 60 v2_w_K30_Q60.json` checks it: 6,711 conditions, least slack 9.047e-7, saving ≥ 0.014175103.
