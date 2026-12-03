# Files for "Lcm-separated sets of integers greater than one have reciprocal sum at most 1 − 0.0144/log n"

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

Added in v4 (the threshold exp(5.24·10⁵) of Theorem 1′, Lemma I′; all in interval arithmetic with mpmath):

- `v2_n0_rigorous_fan.py` — `python v2_n0_rigorous_fan.py 0.012 5.2e5 2e6 1.0005` checks X(L)·1.0005L < 0.012 on a geometric grid (item 1 of Section 5′): Bonferroni levels up to exp(L/(16 log L)), Fan levels beyond, chain up to n^{1/3}. The last failure is at L = 5.2313·10⁵.
- `v2_n0_tail.py` — `python v2_n0_tail.py 1e6` bounds X(L)·L for L ≥ 10⁶ by a decreasing function (1.414·10⁻³ at L = 10⁶).
- `v2_level4_rows.py` — `python v2_level4_rows.py 524000` shows that the six level-4 covering conditions (a = 11, 13, 17, 19, 23, 29) do not decrease under Lemma II (item 4). Needs `v2_phal_base_3000.npz`.
- `v2_lemma2_error.py 524000` gives E₂·L ≤ 6.70·10⁻⁶ (item 3).

Changed in v5 (threshold exp(4.8·10⁴)): Fan's error term is used with its actual factor (log y)^{−3/4}, Fan levels start at log P ≥ 250, and the window in Lemma I′ is [u − 0.015, u].

- `python v2_n0_rigorous_fan.py 0.012 4.7e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015` — last failure at L = 4.7901·10⁴, so X(L) < 0.012/L for 4.8·10⁴ ≤ L ≤ 1.1·10⁶.
- `python v2_n0_tail.py 1e6 --exact --win=0.015` — 1.398·10⁻³ < 0.012 for L ≥ 10⁶.
- `python v2_lemma2_error.py 48000` — E₂·L ≤ 7.32·10⁻⁵; `python v2_level4_rows.py 48000`.

Changed in v6 (constant 0.014451136…, explicit constant 0.0023): the table of Lemma II now has Q = 80.

- `v2_w_K30_Q80.json` — the table w_k(q) (1 ≤ k ≤ 30, 2 ≤ q ≤ 80). `python v2_verify.py 30 80 v2_w_K30_Q80.json` checks 8,931 covering conditions (least slack 9.008e-7 at (d, b) = (1, 836)), the six top-level sums, and prints the exact upper bound −0.014451136… on the coefficient.
- `v2_perturb_sol_phal_K30_Q80.npz` — the floating-point solution of `python v2_perturb.py 30 80 2480 3000 phal --save`; `python v2_verify.py 30 80` rounds it and rewrites the table.
- `v2_lemma2_error.py` and `v2_level4_rows.py` take the table as an optional second argument (default: the Q = 40 table); log 615 becomes log(15(Q + 1)) = log 1215. `python v2_lemma2_error.py 48000 v2_w_K30_Q80.json` gives E₂·L ≤ 1.186·10⁻⁴; `python v2_level4_rows.py 48000 v2_w_K30_Q80.json`.
