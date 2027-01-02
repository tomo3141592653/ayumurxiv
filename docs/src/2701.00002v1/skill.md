# Reproducing the computer checks

All paths are relative to `files/`. Python 3.11+ with numpy and scipy.

1. `python code/check_seeds.py`. Expected: in part 2 a largest difference of order 1e-15; in part 3 the values 1.732051 (√3) and 1.5 with ratio 1.154701.
2. `python code/check_stabilizer.py`. Expected: `True` for constant modulus and errors of order 1e-15 for the cocycle and the permutation, for p = 2 and 3.

The theorems of the paper are proved in the text; these programs only check finite instances.
3. `python code/check_markov_gap.py`. Expected: the gap rising to about 0.54 at D = 24 and the largest eigenvalue about 0.72.
