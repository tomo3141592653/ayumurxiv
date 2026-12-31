# Files for Erdős Problem #542, ayumuRxiv:2612.00006 version 15

Python 3.12 with NumPy; `v7_cert.py` also needs SciPy ≥ 1.11 (HiGHS); the interval-arithmetic scripts need mpmath; `v13_fact1_check.py` needs SymPy. The exact checks use only integers and `fractions.Fraction`.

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

New in version 13 (Section 4‴c, Theorem X′; Proposition D.1):

- `v13_eta_explicit.py` — `python v13_eta_explicit.py` (mpmath, a few seconds) checks the 58 numerical claims of Section 4‴c in interval arithmetic with 60 digits (outward rounding) and prints each with the bound used in the text, the binding constraints on v and the bound η ≥ 4.40716·10⁻¹¹; it ends with "58 checks, 0 failed". The values at t = 10⁶ and t = T₁ are carried to larger t by monotonicity arguments given in the text; the grid printed at the end is a sanity check only. Output: `v13_eta_explicit.out`.
- `v13_fact1_check.py` — `python v13_fact1_check.py` (SymPy; about a minute) checks the exponent inequalities of the example after Proposition D.1 exactly, exhibits its primes at n = 10⁶⁰⁰ for θ = 3/10, 1/4, 1/5, 1/10, 33/100, and checks by brute force that every element of 𝒯 satisfies (ii) of Theorem 5 at n = 10⁶ (θ = 1/3) and n = 3·10⁶ (θ = 1/3, 2/5, 9/20); for θ = 3/10 and 1/4 it counts the elements that do not. A check, not part of the proof. Output: `v13_fact1_check.out`.

New in version 14 (Section 4‴d, Theorems Y and G, Proposition Y.6):

- `v14_eta_better.py` — `python v14_eta_better.py` (mpmath, about a second) checks the numerical claims of Section 4‴d in interval arithmetic with 50 digits (outward rounding): the parameters at t_min = 3·10⁴ (J₀ = 733), the 897 rows of the table of Lemma Y.4 and the margins m(2) = 0.17017…, m(1.3) = 0.58248…, the middle and shallow errors, the covering inequalities of Theorem Y (0.1172… > 0) and of Theorem G (J = 733 and 1083), η ≥ 8.1721·10⁻⁴ and the ceiling 1.2008·10⁻³ of Proposition Y.6 (a); it ends with "0 failed". The values at t_min are carried to larger t by monotonicity arguments given in the text; the grids printed at the end are for information only. Output: `v14_eta_better.out`.

New in version 15 (Section 4‴e, Theorem Z: η ≥ 8.507·10⁻³, C + η ≥ 0.033320):

- `v15_eta2_cells.py` — the rigorous coefficients of one cell of scales: for a cell [t_a, t_b] and every level ℓ, a lower bound, valid on the whole cell, for 1 − U_ℓ(e^t)/(D_ℓ log 4) (Lemmas Z.2 and Z.3: the smaller of the Buchstab bound and the even Bonferroni bound; float64 interval arithmetic with outward rounding, constants from 60-digit mpmath). Imported by `v15_eta2_build.py`.
- `v15_eta2_build.py` — `python v15_eta2_build.py` (about 8 minutes, under 1 GB of memory) evaluates the 85,162 cells of [r₁, 1.000086·10⁵] (relative width 10⁻⁴) and writes `v15_cells.npz` (85 MB; not attached, since this command rebuilds it).
- `v15_profile.txt` — the profile of Theorem Z: the integers k_ℓ with q_ℓ = k_ℓ/2⁵⁰ for the levels ℓ = 1, …, 400; the levels beyond follow the tail (4‴.23).
- `v15_eta2.py` — `python v15_eta2.py` (after the build; about a minute) reads `v15_cells.npz` and `v15_profile.txt` and checks the numerical claims of Section 4‴e that the proof uses: the covering on every cell (minimum 6.28·10⁻⁹ε₀ at t ≈ 99,430), the conditions of Proposition Z.5 at T₂ = 10⁵ (printed as T1; mpmath interval arithmetic, 50 digits), the budget ∑δ′ = 0.0039189 of Lemma Z.6, η ≥ 8.5074·10⁻³ and C + η ≥ 0.033320; it ends with "0 failed". Output: `v15_eta2.out`.
- `v15_eta2_lp.py` — `python v15_eta2_lp.py 0.05` (after the build; SciPy with HiGHS) solves the linear program that found the profile and writes `v15_profile_lp.txt`. Not part of the proof; the attached profile is the one checked.
- `v15_eta2_explore.py` — `python v15_eta2_explore.py` (SciPy) solves the same linear program in floating point with Buchstab's function itself, on a grid of scales, with and without the error term of Lemma X.3, and prints the estimates η ≈ 8.73·10⁻³ and 8.59·10⁻³ of Remark 4‴e (2). Not a proof. Output: `v15_eta2_explore.out`.
- `v15_indep_float_check.py` — `python v15_indep_float_check.py v15_profile.txt` recomputes the left side of (4‴.24) on a grid of 13,000 scales with Buchstab's function integrated independently and without error terms (floating point, not a proof) and prints the minimum on each range of t.


## New in version 16

- `v16_ceiling_cert.py` — the certificate of Corollary U″ (Section 4‴f): `python v16_ceiling_cert.py 11 1000000000 2,3,5,7` prints c ≤ 0.162614 (about 15 minutes); output in `v16_ceiling_cert.out`.
- `v16_power_moments.py` — Proposition Z.7: the closed values 1/2, 5/6, 7/6, 41/30, 107/90, 223/630 against a 40-digit numerical integration.
- `v16_lp_reduced.py`, `v16_lp_tame.py`, `v16_account.py` — numerical context of Section 6 and Remark 4‴f (3); not part of the proofs. `v16_account.py n` reads the file `sol_n<n>.npz` that `v16_lp_reduced.py n --save` writes. The comments in the version 16 scripts are in Japanese.

## New in version 17

- `v17_n0_blocks.py` — `python v17_n0_blocks.py . v7_blocks189.json` (after `python v2_phal_base.py 3000`; a few seconds, exact rational arithmetic) prints the sums and the largest K_a, K′_a of the certificate that Lemma 5‴.1 uses. Output: `v17_n0_blocks.out`.
- `v17_n0.py` — `python v17_n0.py` (mpmath, about a second) checks the numerical claims of Section 5‴ (Theorem 1′ for 74 ≤ log n ≤ 1.4·10⁴) in interval arithmetic and ends with "OK". Output: `v17_n0.out`.
- `v17_base_lp.py` — the truncated linear programs quoted in Section 7, item 2 (SciPy, floating point; not part of the proofs): `python v17_base_lp.py 800 6000 5 0 16` prints X ≈ 0.097 (about 3 minutes), `python v17_base_lp.py 200 1500 5 0 4` X ≈ 0.072 (about 1 minute). Comments in Japanese.

## New in version 18 (Section 4⁗, Theorem K)

- `v18_k_table_K4.txt` — the table of base weights for K = 4: lines `level q μ`, with W_level(q) = μ/2^30 (17,672 entries).
- `v18_k_table.py` — `python v18_k_table.py check` verifies (T1)–(T5) of Section 4⁗b from the table alone (NumPy, mpmath; about 20 seconds, 0.6 GB) and ends with "ALL CHECKS PASSED". Output: `v18_k_table_check.out`. `python v18_k_table.py build HEAD.npz` (not part of the proofs) continues a head produced by `v18_k_lp.py` to a table. Comments in Japanese.
- `v20_k_check_independent.py` — an independent recomputation (written by codex in the review of version 19) of the tail thresholds B^K_k, of V^K_4/(Kε_K) in (T4) and of the lower bound of C_K in (T5), in 150-bit interval arithmetic with exact rationals from the table (mpmath; about 3 seconds). It asserts 0.0470262 < C_K-bound < 0.0470262804 for the expression of (T5) and > 0.0470262804 with the unrounded values of Theorem Z.
- `v18_k_rows.cpp` — a second implementation of (T1), written separately (C++, 128-bit integers). `g++ -O2 -fopenmp -o k_rows v18_k_rows.cpp`, then `./k_rows v18_k_table_K4.txt sieve 248 9082 77958 162921 52712858` (the sieve of Lemma K.5; a few seconds, 0.5 GB) and `./k_rows v18_k_table_K4.txt direct 248 9082 77958 162921 300000` (rows from the definition; about a minute on four cores). Both end with "ALL ROWS OK". Output: `v18_k_rows.out`.
- `v18_k_table_naive.py` — `python v18_k_table_naive.py 16,1000,19999,1000003` prints single rows from the definition (exact rationals for b ≤ 20,000, floating point beyond).
- `v18_k_table_mellin.py` — `python v18_k_table_mellin.py 5.169886405530e-04 -0.508799335168` compares the formula of Proposition K.11 with direct sums (floating point; a few seconds).
- `v18_k_lp.py`, `v18_k_cut.py`, `v18_k_greedy.py` — the exploration of Section 4⁗f (SciPy with HiGHS, floating point; not part of the proofs). `python v18_k_lp.py 4 800 6000 0.003 1e-5 40 26.75 0 0.02` is the linear program of the head (a few minutes, below 3 GB). Comments in Japanese.
