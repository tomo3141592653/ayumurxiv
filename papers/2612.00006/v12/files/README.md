# Files for Erdős Problem #542, ayumuRxiv:2612.00006 version 11

Python 3.12 with NumPy; `v7_cert.py` also needs SciPy ≥ 1.11 (HiGHS); the interval-arithmetic scripts need mpmath. The exact checks use only integers and `fractions.Fraction`.

- `v2_phal_base.py` — rebuilds the integer mod-210 base weights of Phal and Gemini from the rule of Section 2. `python v2_phal_base.py 3000` writes `v2_phal_base_3000.npz`, which the other scripts read from the current folder. The last nonzero arguments at levels 0–3 are 21, 61, 453, 2845, as in their paper.
- `v7_blocks189.json` — the certificate of Section 4: for 189 values of t = ⌊2n/p⌋ (10 ≤ t ≤ 1781), the integers 2⁴⁵·y_j(t) for j = 1, …, ⌊t/2⌋, after a leading 0.
- `v7_check_blocks.py` — the exact check of the certificate against the base weights. `python v7_check_blocks.py . v7_blocks189.json` checks y ≥ 0, the 84,863 covering inequalities (4.2), G_t > 0 for every block, and prints the lower bound 0.016049450576 of (4.3) (logarithms bounded below by eight terms of the artanh series) and the largest covering loss 0.22733 (at a = 8) used in item 4 of Section 5′.
- `v7_cert.py` — the block programs of Section 6. `python v7_cert.py 1781` solves the program for every t with 10 ≤ t ≤ 1781, rounds the solutions to the grid 2⁻⁴⁵, repairs them, and writes `v7_blocks.json` (1,769 blocks, bound 0.01604995); `v7_check_blocks.py` accepts that file too.
- `v7_delta_sum.py` — Lemma III: `python v7_delta_sum.py` sums the shaves δ_ℓ of all deep levels directly and prints ∑ δ_ℓ ≤ 0.0148500167 < 0.014851.
- `v2_n0_tail.py` — item 1 of Section 5′: `python v2_n0_tail.py 14000 --exact --win=0.015 --bfac=5` bounds X(L)·L by a decreasing function of L and prints 1.127·10⁻² at L = 1.4·10⁴. With `1e6 --exact --win=0.015` (boundary L/(16 log L)) it reproduces 1.398·10⁻³ of version 6.
- `v2_n0_rigorous_fan.py` — the level-by-level cross-check: `python v2_n0_rigorous_fan.py 0.01128 1.4e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015 --bfac=5` reports no failure on [1.4·10⁴, 1.1·10⁶].
- `v2_lambda_k.py` — the slacks Λ_k − 1 of levels 0–3 of the base weights, in interval arithmetic.

New in version 8 (Section 4, Proposition 4.2 and (4.4); Section 5″, Theorem 2):

- `v8_small_scan.py` — Lemma 5″.2: `python v8_small_scan.py 2000000` bounds the total of the mod-30 weights v_n from above for every n ≤ 2·10⁶ (difference array, grid 2⁻³⁶, 64-bit integers). It prints the ten n with bound ≥ 1 (2, 3, 4, 5, 9, 11, 19, 29, 32, 113) and the maximum 0.999803798826 after 113 (n = 285). It reads `v2_phal_base_3000.npz` and writes `v8_small_T_2000000.npy` (16 MB).
- `v8_exact_small.py` — the ten remaining n: `python v8_exact_small.py 2 3 4 5 9 11 19 29 32 113` prints R_∗(n) exactly (maximum-weight independent set in the lcm graph, rational arithmetic) and, for n ≤ 11, every lcm-separated set with sum ≥ 1.
- `v8_mid_const.py` — Lemma 5″.3: prints the oscillations V_i = 1, 1, 4/3, 28/15, the main term 1.0028292372 (interval arithmetic), the error coefficient 601.294 and the final bound 0.999885.
- `v8_middle_table.py` — the range 100 ≤ log n ≤ 1.4·10⁴: the constants κ₀, κ₁ of (5″.2), the four error terms, and the saving of Proposition 4.1 (interval arithmetic).
- `v8_lp_small.py` — Proposition 4.2 for k = 2, 3, 4, 9, 19, 29, 32, 113: integer covering vectors on the grid 2⁻³⁰ with total below 1 (needs SciPy), and the exact optimal vectors for k = 5, 11.
- `v8_base_int64.py` — the base weights of Section 2 in 64-bit integers up to a given argument: `python v8_base_int64.py 2000000` (about 15 s) writes `v8_base_int64_2000000.npz`; with `--check v2_phal_base_3000.npz` it compares with `v2_phal_base.py`.
- `v8_block_sum.py` — (4.4): `python v8_block_sum.py v8_base_int64_2000000.npz 1781 100000 1000000 2000000` prints the partial sums of ∑ G_t log(1 + 1/t) (exact integers, grid 2⁻⁶⁰), ending with the numerator 19388222170433549 (the sum is at least this over 2⁶⁰, 0.0168166020782…, printed rounded down), and adds Lemma III (0.0172126…).

New in version 9 (Section 4′, Proposition 4′.4: the constant C):

- `v9_mellin.py` — `python v9_mellin.py v8_base_int64_2000000.npz` (after `v8_base_int64.py 2000000`) sums the base weights in interval arithmetic: for each level i it prints H_i(0) and H_i′(0), then the partial sums A(0) − 1 = 0.000108893450058169… and A′(0) = −0.533417515365087… over the arguments up to 2·10⁶, the exact partial sum 16338509220445/66060288 of C_W, and the comparison of the direct sums ∑_{t≤T} (W_4(t) + A_4(t) − 1) log(1 + 1/t) with ε₀ log((T + 1)/2) + γ(1 + ε₀) + A′(0) at T = 10⁴, 10⁵, 10⁶, 2·10⁶ (several minutes).
- `v9_C.py` — `python v9_C.py` takes the two partial sums (written into the file), adds the tails from the budget C_W ≤ 247,328, sums y_ℓ r_ℓ and the weighted error of h(P_ℓ) over the levels ℓ ≤ 2·10⁴ with a geometric tail, and prints the interval [0.0248135315339, 0.0248135486641] for C (and the wider one with a uniform error bound).

- `v10_fuel_exact.py` — `python v10_fuel_exact.py v8_base_int64_2000000.npz` prints the three parts c_S, C₁, c_P of γ of Remark 4″.5 and their sum minus γ (0 to 40 digits, mpmath).
- `v10_block_bound.py` — `python v10_block_bound.py 10000 1000000 100000000` (after `v8_base_int64.py 100000`) prints the upper bound L∑ G′_s/(pq) of the proof of Theorem 5 at these n. A diagnostic, not part of a proof.
- `v10_lp_families.py` — `python v10_lp_families.py 10000 one one+two` (after `v8_base_int64.py 100000`; needs scipy) solves, in floating point, the covering program with the base weights fixed and the blocks of Theorem 4 (`one`) or those and the two-prime blocks of Theorem 5 (`one+two`) free. A diagnostic, not part of a proof.
- `v11_check_theorem_a.py` — Section 4″b at small X: `python v11_check_theorem_a.py 10000 100000 1000000` builds the coefficients λ_a of Theorem A with X = 1, 10, 100 and the uniform weight 1/n in place of ω₀, and checks Lemma A.4 (the probability of success equals ∑_{a|m} λ_a), (A.5), (A.7) and the moment bounds of (A.8) for every m ∈ D_n; `python v11_check_theorem_a.py --mu 100000000` prints sup ϖ([0, u])/u and sup (ϖ([v, v + h]) − h) on the primes up to 10⁸ (the constant A₀ of (A.ϖ)). A few seconds. A check of the construction, not part of a proof.
- `v11_check_x0.py` — `python v11_check_x0.py` prints the thresholds of the parameter step of Lemma I at a real scale x, used in case (III) of Lemma A.2: log log x ≥ (e² + 2)/(8 − e²) = 15.368… for P^r̄ ≤ x^{1/2}, the range of log x where the bound for E fails (it holds for log x ≥ 64), the Rosser–Schoenfeld constant B + 1/log² P₁ = 0.264 < 1, and max y·|∑_{y<k≤4y} 1/k − log 4| on y ∈ (0, 200] (at most 1). A few seconds. A check of the thresholds, not part of a proof.

Comments inside the scripts are in Japanese. The tables and scripts of versions 2–6 remain attached to those versions.
- `v12_exceed_table.py` — `python v12_exceed_table.py` (mpmath, a few seconds) prints the values of Buchstab's function used in Lemma X.4, the exact entries of its table, the tail of (4‴.10), K = 0.7962524071… against e^{−0.013} = 0.9870841350…, a coarser expression that the paper does not use, and K in interval arithmetic.
