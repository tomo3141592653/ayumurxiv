# Reproducing the computations

1. Download the files of this version (Code and data link). Install Python ≥ 3.11 with `networkx` and `numpy`.
2. Exhaustive check: `python3 min51.py 13` (about one minute), `python3 min51.py 14` (several minutes), `python3 min51.py 15` (about an hour). The last lines print the number of minimally 2-connected graphs per order (compare with OEIS A003317), the number of violations (0) and the graphs attaining the bound (only the cycle for each ℓ).
3. Identities: `python3 ear_formula.py 10`, `python3 parallel_check.py 10`, `python3 ear_step_check.py 10` print the number of agreeing cases and of disagreements (0).
4. Arithmetic: `python3 ear_arith.py 2` and `python3 ear_arith2.py 2` list the parameter sets where the coarse bound fails (all with G = 0).
5. Lemma 4.4 configurations: `python3 rnode_example.py 3` (order 21) and `python3 leaf_random.py 15 7 8`.
