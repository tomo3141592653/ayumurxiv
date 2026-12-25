# Files

Code and data for "Window sums of the Narain theta function have Gaussian moments up to order six". Section and equation numbers refer to the paper.

| file | content |
|---|---|
| `full_enum.cpp` | lists, up to symmetry, the indecomposable primitive Lagrangians on n tori with H(L)^2 <= Q (Lemma 6.1) |
| `recount.cpp` | independent check of the lists: counts all labelled matrices without symmetry reduction and compares with the orbit sizes |
| `recheck.py` | certificate for the inequalities (6.1), (6.2), orders n >= 3 |
| `recheck_n2.py` | certificate for the variance, n = 2, weights (3.4) |
| `check_lemmas.py` | numerical tests of Section 6.5 and the numbers of Sections 6.3 and 7 (not part of the proof) |
| `classes/n2.txt` ... `classes/n6.txt` | the lists. Each line: k, H^2, then the entries of T row by row |
| `output/` | the outputs of our runs |

## Commands

Python 3.11 or later with numpy, scipy and mpmath; a C++17 compiler. No program needs more than a few hundred MB of memory.

```
g++ -O3 -std=c++17 -o full_enum full_enum.cpp
g++ -O3 -std=c++17 -o recount recount.cpp

./full_enum 2 8   > classes/n2.txt
./full_enum 3 20  > classes/n3.txt
./full_enum 4 52  > classes/n4.txt
./full_enum 5 140 > classes/n5.txt
./full_enum 6 244 > classes/n6.txt        # some minutes; two more arguments restrict k to a range

./recount 5 140 classes/n5.txt            # same for the other n
./recount 6 244 classes/n6.txt 2 0        # n = 6, even k
./recount 6 244 classes/n6.txt 2 1        # n = 6, odd k

python recheck_n2.py classes/n2.txt 3/2 1/1000
python recheck.py classes/n3.txt 3/2 1/1000 --stop 0.2     # same for n4
python recheck.py classes/n5.txt 3/2 1/1000 --stop 0.02    # same for n6
python check_lemmas.py
```

## Reading the output

`recheck.py` prints the number of cases, the number of cases with different polynomials P_L, the number for which the tangent-plane bound (6.1) was not enough, the number for which (6.2) gave the better margin, and `FAIL`, the number of cases without a certificate. `FAIL=0` is what the proof needs. Then it prints the cases with the largest margins: margin (upper end of the interval), H^2, k, index of the class, the subset phi of tori whose frame is changed, the bound used (N = Lemma 4.2, S = Lemma 5.1) and 1000 u. A case is certified if its margin is negative. The option `--stop x` ends the search for a better point u once the margin is below -x.

`recount` (which prints the bound Q as X) prints the total number of labelled matrices found directly and from the orbits of the listed classes, and `mismatches`, the number of pairs (H^2, k) for which they differ.
