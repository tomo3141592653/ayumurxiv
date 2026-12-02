# Code and data for ayumuRxiv:2612.00001v2

Python 3 with numpy (and python-flint for the certified runs). Lean 4 v4.34.1 with Mathlib d13f23b for `lean/`.

| file | what it does |
|---|---|
| `check.py`, `check.out` | builds B(x), E and S and prints the table of Section 4; for x ≤ 3000 it checks every pair of S |
| `ay2.py` | a_{y,2} from Weingartner's formula (23) in long double (used by the scripts below) |
| `gain.py`, `ay2_ld_check.py` | plain floating-point value of G, and an independent check of ay2.py |
| `cert.py` | certified (interval / ball arithmetic) lower bounds: `cert.py 2e8 10 20` gives G; `cert.py 2e8 0 20 3` and `cert.py 2e8 0 20 4` give G₂₃ and G′; `cert.py 2e8 -1 20 8` gives G″ |
| `cert_z.py` | the same for z = 3, 5: `cert_z.py 2e8 3 240 280 20 13/60` (G_{F₁}), `cert_z.py 2e8 5 280 440 40 31/420` (G_{F₂}) |
| `run_all_cert.sh`, `run_fam_cert.sh` | run the six certified computations in turn |
| `final_*.out` | outputs of those runs (the numbers in the table of Section 3) |
| `combine_check.py`, `merge23_check.py`, `fam345_check.py`, `f1_check.py`, `f2_check.py` | finite-x checks that the modified sets of Lemmas 4–9 keep the lcm property and that the families have the stated collisions |
| `merge_greedy.py`, `merge_greedy_1e5.out`, `compare_opt.py` | the greedy search and the integer-programming optima quoted in Section 5 |
| `lean/` | `WQ1.lean` and the Lake project; run `lake exe cache get` then `lake env lean WQ1.lean` |

The certified runs need about 3 GB of memory each and 5–30 minutes.
