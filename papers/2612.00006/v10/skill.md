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
