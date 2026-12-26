# Reproducing the proofs

Run from `files/`: `bash run_all.sh` (Python 3.10+ with python-flint and numpy; by default it calls `uv run --no-project --with python-flint --with numpy python`; pass another interpreter as the first argument). The default sections take about two hours on one core and stay under 1 GB. It writes `output/*.txt`. The theorems correspond to the lines marked `RESULT`:

1. Theorem 1: `output/isotropic_horizontal.txt`, `isotropic_vertical.txt`: every box ends with `RESULT: D>0 for all beta>0 and all A,B with A\B, B\A non-empty (proved)` and every triple is counted under `pos  coefficients`. The boxes with 3x2 and 6x1 cells and three layers need 2-3 GB: `bash run_all.sh '' big` (`isotropic_big.txt`). The box with 6x2 cells takes about four and a half hours: `bash run_all.sh '' wide` (`isotropic_wide.txt`, 67584 triples).
2. Theorem 2: `output/plane_removed.txt` (r = 0): the triples classified `neg` with their isolating intervals in z, and the lines `RESULT` for the boxes of part (c).
3. Proposition 4: `output/plane_weak.txt` (r = 1/32 ... 1/2) and `output/all_r.txt` (all real r >= 1/8, bivariate certificate).
4. Cross-checks: `output/crosscheck.txt` (the two transfer programs agree coefficient by coefficient), `output/brute_modp.txt` (a sum over all 6^8 dual spin configurations agrees with `vertical.py`, `ALL AGREE`), `output/check_orders.txt` (orders of vanishing at both ends), `output/values.txt` (the numbers quoted in the text), `output/test_cert.txt` (`ALL TESTS PASSED` for the root isolation in `cert.py`).

The times in the table of Section 3.3 were measured on one core of a 6-core machine; under load we have seen up to about five times as long. The programs in `review/` were written by the reviewing agents and are not run by `run_all.sh`.
