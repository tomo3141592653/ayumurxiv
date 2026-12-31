# Reproduce

1. Download the files of this version (Code and data link) into one folder and work there.
2. `python v2_phal_base.py 3000` writes the exact integer base weights `v2_phal_base_3000.npz` (a few seconds).
3. `python v7_check_blocks.py . v7_blocks189.json` checks the 189 blocks of Lemma II exactly (84,863 covering inequalities) and prints the coefficient ≥ 0.016049450576 and the largest covering loss 0.22733 at a = 8.
4. `python v7_delta_sum.py` prints ∑ δ_ℓ ≤ 0.0148500167 (Lemma III).
5. `python v2_n0_tail.py 14000 --exact --win=0.015 --bfac=5` prints the bound 1.127·10⁻² < 0.01128 of item 1 of Section 5′ (Theorem 1′, n ≥ exp(1.4·10⁴)).
6. Optional: `python v2_n0_rigorous_fan.py 0.01128 1.4e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015 --bfac=5` (level-by-level cross-check, no failure); `python v2_lambda_k.py` (slacks of levels 0–3); `python v7_cert.py 1781` re-solves the block programs (SciPy ≥ 1.11) and writes `v7_blocks.json`, which step 3 also accepts.
7. Theorem 2 (only n = 5 and 11): `python v8_small_scan.py 2000000` (the ten n with total bound ≥ 1, maximum 0.999803798826 after 113); `python v8_exact_small.py 2 3 4 5 9 11 19 29 32 113` (exact R_∗(n); only n = 5, 11 reach 1); `python v8_mid_const.py` (bound 0.999885 for 2·10⁶ ≤ n ≤ 5·10⁸); `python v8_middle_table.py` (the table for 100 ≤ log n ≤ 1.4·10⁴).
8. The constant c = 0.017212 of Sections 5 and 5′: `python v8_lp_small.py` (Proposition 4.2 for the eight small k, SciPy); `python v8_base_int64.py 2000000` then `python v8_block_sum.py v8_base_int64_2000000.npz 1781 100000 1000000 2000000` (sum (4.4) ≥ 0.01681660208; with Lemma III 0.0172127).
9. Theorem 1 (C = 0.0248135…): after step 8, `python v9_mellin.py v8_base_int64_2000000.npz` (partial sums A(0) − 1 = 0.000108893450058169…, A′(0) = −0.533417515365087…; several minutes, mpmath) and `python v9_C.py` (prints C ∈ [0.0248135315339, 0.0248135486641]).
10. Section 4″ (version 10): after `python v8_base_int64.py 100000` and step 8, `python v10_fuel_exact.py v8_base_int64_2000000.npz` prints c_S, C₁, c_P and c_S + C₁ + c_P − γ = 0 (Remark 4″.5, mpmath, 40 digits); `python v10_block_bound.py 10000 1000000 100000000` and `python v10_lp_families.py 10000 one one+two` (SciPy) print the diagnostics of the paragraph "Blocks of two primes at finite n" of Section 6. Theorems 5–8 themselves are proved on paper.
11. Section 4″ (version 11): `python v11_check_theorem_a.py 10000 100000 1000000` builds the coefficients λ_a of Theorem A with X = 1, 10, 100 and the uniform weight, and checks Lemma A.4, (A.5), (A.7) and the moments of (A.8) for every m ∈ D_n (largest L(1 − Ψ)/(2ΓV) 0.749); `python v11_check_theorem_a.py --mu 100000000` prints sup ϖ([0, u])/u = 0.928 and sup (ϖ([v, v + ϑ]) − ϑ) = 0.366 on the primes up to 10⁸ (a few seconds for both); `python v11_check_x0.py` prints the thresholds log log x ≥ 15.368… and log x ≥ 64 of Lemma A.2. Theorems A–D and Proposition E themselves are proved on paper; these are checks of the construction.
12. Section 4‴ (version 12): `python v12_exceed_table.py` (mpmath; a few seconds) prints the table of Lemma X.4 (0.78108, 0.18818, 0.01013, 0.00525 and the factorial tail 0.06757) and K = 0.7962524071… < e^{−0.013} = 0.9870841350… of (4‴.10).
13. Section 4‴c (version 13): `python v13_eta_explicit.py` (mpmath; a few seconds) checks the 58 numerical claims of Theorem X′ (η ≥ 4.40716·10⁻¹¹, J = 1083) and ends with "58 checks, 0 failed"; `python v13_fact1_check.py` (SymPy; about a minute) checks the example after Proposition D.1.
14. Section 4‴d (version 14): `python v14_eta_better.py` (mpmath; about a second) checks Theorem Y (η ≥ 8.1721·10⁻⁴, so C + η ≥ 0.025630), Theorem G and Proposition Y.6, and ends with "0 failed".
15. Section 4‴e (version 15): `python v15_eta2_build.py` (about 8 minutes; writes `v15_cells.npz`, 85 MB, which is not attached and is rebuilt by this step), then `python v15_eta2.py` checks Theorem Z (the covering on all 85,162 cells, Proposition Z.5, η ≥ 8.5074·10⁻³, so C + η ≥ 0.033320) and ends with "0 failed". Optional, not part of the proof: `python v15_eta2_lp.py 0.05` (SciPy; re-solves the linear program, writes `v15_profile_lp.txt`), `python v15_eta2_explore.py` (Remark 4‴e (2)) and `python v15_indep_float_check.py v15_profile.txt`.

## Version 16

To check Theorem U: read Section 4‴f (the point x_a = (Λ_P(a) + T(a))/log n and its two verifications), then run `python v16_ceiling_cert.py 3 1000 2` (c ≤ 0.236192, one second) and `python v16_ceiling_cert.py 11 1000000000 2,3,5,7` (c ≤ 0.162614, about 15 minutes). The script checks each rounded point in integer arithmetic; the floating-point solver only proposes it. Proposition Z.7: `python v16_power_moments.py`.

## Version 17

To check Theorem 1′ for 74 ≤ log n ≤ 1.4·10⁴: read Section 5‴ (Lemma 5‴.1 and the short proof after it, which uses items 1–4 of the last range of Section 5″). After step 2 run `python v17_n0_blocks.py . v7_blocks189.json` and `python v17_n0.py` (a few seconds; the second ends with "OK"). The range log n ≥ 1.4·10⁴ is step 5.

## Version 18

To check Theorem K (the constant 0.0470262): read Section 4⁗. The finite part is (T1)–(T5): run `python v18_k_table.py check` (20 seconds; ends with "ALL CHECKS PASSED") and, for the second implementation of (T1), compile `v18_k_rows.cpp` and run the two commands of Section 8 (both end with "ALL ROWS OK"). The rest is by hand: Lemma K.4 (tail of the rows), Lemma K.7 (covering of the extended chain, three cases), Lemmas K.8–K.10 and Proposition K.11, which follow Sections 3 and 4′ with 2 replaced by 4. From earlier sections Theorem K uses the facts (Q1)–(Q3) about the profile of Theorem Z (Section 4‴e; step for `v15_eta2.py`) and b(k) = 1 for k ∉ {5, 11} (Proposition 4.2 and Theorem 2).
