# Programs for "The quenched free energy of the Narain ensemble"

| file | what it does | run time |
|---|---|---|
| `check_uniform.py` | sums over the integer solutions of (6), compared with Proposition 5 (first table of Section 6) | < 1 s |
| `check_pairs.py` | counts rank-two Lagrangians from basis matrices and from (6); lattice sums for `V(1)` | 2 s |
| `check_lemma4.py` | random indecomposable rank-four Lagrangians, tests the lower bounds in Proposition 7 | 40 s |
| `check_explicit.py` | Lemma 9 (compared with a direct count) and the constants of Proposition 8; needs mpmath | 1 s |
| `sample.cpp` | samples Narain lattices and measures `Delta_c(y)` (second table of Section 6) | seconds to minutes |

    python3 check_uniform.py
    python3 check_pairs.py
    python3 check_lemma4.py          # needs numpy
    g++ -O3 -march=native -o sample sample.cpp
    ./sample 7 20000 7 4.2 0 0.142857 0.285714 0.571429

Arguments of `sample`: c, number of samples, seed, cutoff on |p|^2, then values of u = log y.
Runs in the table: `4 20000 1 4.5`, `5 20000 1 4.5`, `7 20000 7 4.2`, `9 6000 7 3.8`, `11 1500 7 3.6`.
For c = 3: `P=1009 ./sample 3 100000 21 R2 0` with P in {1009, 10007, 100003} and R2 in {3, 5, 7} (the prime p is read from the environment variable `P`, default 10007); further runs `3 100000 {1,2,3} 5.0 0` and `P=100003 ./sample 3 100000 11 5.0 0`.
The column `2^c*Delta` averages X/m - 1 - log(X/m) with the exact mean m; the last column averages log(m/X) directly and is the one used for c = 3.
Comments in the programs are in Japanese.
