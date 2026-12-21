# Reproduce

1. Download the files of this version (Code and data link) into one folder and work there.
2. `python v2_phal_base.py 3000` writes the exact integer base weights `v2_phal_base_3000.npz` (a few seconds).
3. `python v7_check_blocks.py . v7_blocks189.json` checks the 189 blocks of Lemma II exactly (84,863 covering inequalities) and prints the coefficient ≥ 0.016049450576 and the largest covering loss 0.22733 at a = 8.
4. `python v7_delta_sum.py` prints ∑ δ_ℓ ≤ 0.0148500167 (Lemma III); c = 0.0160494505 + (31/2048 − 0.014851)·log 4 = 0.0164455.
5. `python v2_n0_tail.py 14000 --exact --win=0.015 --bfac=5` prints the bound 1.127·10⁻² < 0.01128 of item 1 of Section 5′ (Theorem 1′, n ≥ exp(1.4·10⁴)).
6. Optional: `python v2_n0_rigorous_fan.py 0.01128 1.4e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015 --bfac=5` (level-by-level cross-check, no failure); `python v2_lambda_k.py` (slacks of levels 0–3); `python v7_cert.py 1781` re-solves the block programs (SciPy ≥ 1.11) and writes `v7_blocks.json`, which step 3 also accepts.
