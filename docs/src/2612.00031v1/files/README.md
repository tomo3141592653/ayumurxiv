# Code and data for "Window sums of the Narain theta function have Gaussian moments up to order eight"

All commands are run in this folder. Python 3 with numpy, scipy and mpmath; a C++17 compiler. None of the steps needs more than a few hundred MB of memory. `run_all.sh` runs everything in order.

## Programs

| file | what it does | section |
|---|---|---|
| `full_enum2.cpp` | list of the classes (k, T) of indecomposable primitive Lagrangians with H(L)^2 <= cap, up to symmetry | 6.1 |
| `lcount.cpp` | independent count of labelled matrices (connected order with option `c`), per (H^2, k) | 6.1 |
| `orbits.py` | the same count computed from a class list (orbit sizes; `--conn` for the connected order) | 6.1 |
| `recheck.py`, `recheck_n2.py` | certificate programs of the order-six paper (ayumuRxiv:2612.00026); `recheck_n2.py` is the variance (n = 2) | 6.2, 6.4 |
| `recheck7.py` | first pass: certificates of type N (tangent plane) and C (Lemma 5.1) at fixed points | 6.2 |
| `pass2.py`, `rigid.py` | second pass: type R (Lemma 5.2; `rigid.py` computes P^rig with integers) and searches for types N, C, S | 6.2 |
| `verify_certs.py` | final check: visits every case, requires a certificate for each distinct P_L, re-evaluates it without search | 6.2 |
| `gtable.py`, `gtable_s399_100.json` | a table of radii by tangent-plane exponent; used only as starting points of the search, not in the proof | – |
| `check_rect.py` | numerical tests of Theorem 3.1, Corollary 3.2 and the rectangle (not part of the proof) | 3, 4 |

## Data

- `classes/n{k}_cap{Q}.txt`: one class per line, `k H^2 T_11 ... T_nn`. n = 3..6 are the lists of 2612.00026 restricted to H^2 <= 2^n; n = 7 is `full_enum2 7 543` restricted to H^2 <= 128; n = 8 is `full_enum2 8 256`; n = 2 is `full_enum2 2 11`. The class index used in the certificates is the line number from 0.
- `output/cert_n{n}.tsv`: certificates, columns: margin (upper end of the interval), H^2, k, class index, frame set phi (bit mask), type, 1000·u, and a flag not used here. Later rows for the same (class, phi) override earlier ones.
- `output/verify_n{n}_s399_100.txt`: output of `verify_certs.py`.
- `output/lcount_n{n}_cap{Q}_conn.txt`, `output/orbits_n{n}_cap{Q}_conn.txt`: the two counts; the files are identical line by line.
- `output/n2_s399_100.txt`: the variance. `output/check_rect.txt`: the numerical tests.
- `check_prop81.py`: the check of Proposition 8.1 (Δ_n, and the Gaussian formula for the sum-zero term against the contour integral for n=3, c=6). Output `output/check_prop81.txt`.
