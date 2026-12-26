# Code for "Strong subadditivity of Wilson loops beyond minimal surfaces"
Python 3.11+ with numpy and scipy. `bash run_all.sh` runs everything (about 12 minutes) and writes the output to `out/`; a single script runs with `python <file>`. Each needs less than 1 GB of memory. Times are for 4 cores.
In the output `D` is the quantity called 𝒟 in the paper; it is negative when inequality (1) fails. Some printed labels are in Japanese.

| Script | Time | Checks | Expected |
|---|---|---|---|
| `oneloop.py` | 8 s | Prop. 1; slope for the cross in Section 2 | 0.0964, 0.1039, 0.1077, 0.1095 (limit 1/9) |
| `noncompact.py` | 3 s | Prop. 6; quartic ring; Lüscher term | no positive off-diagonal entry; -0.181; tends to π/72 = 0.0436 |
| `cone.py` | 75 s | Prop. 2 (MMI and the five-party cyclic inequality, 4000 samples) | minima 0.0042 and 0.050 |
| `review_checks.py` | 20 s | Prop. 3 with n = 2 and vector cells; star graphs; the matrix K of Prop. 6 | minimum 0.099; True; 1e-16 |
| `verify_paper.py` | 10 s | Prop. 3 (pinning as a stiff spring); Prop. 4; table of Cor. 1; Graf's theorem; Prop. 6; Prop. 7; the MMI counterexample of Section 2 | see Sections 2, 3 and 5; Prop. 7: -0.149, tending to log(2/3) = -0.405; 27/32 |
| `review2_u1.py` | 7 s | search for violations at uniform U(1) couplings in small boxes | nothing below -1e-14 |
| `interacting.py` | 140 s | membranes on a four-site ring with five potentials | negative only for the potentials with t^4 |
| `review_mmi.py`, `review_mmi2.py` | 6 s, 36 s | Prop. 5 and the table after it; the search in open question 2 | I = +1.87e-3, +8.0e-4, -2.93e-3, -1.53e-2, -3.58e-2; search minima zero up to rounding |
| `review_ng_exact.py`, `review_ng.py` | 2 s, 85 s | Theorem 1; table for the uniform lattice | log[b(b+2)/(b+1)^2]; the values of the table |
| `u1_three.py` | 1 s | Theorem 2 for U(1); the Villain example | -1.249e-2 for Villain (1.5, 0.05, 400, 0.03) |
| `review_nc.py` | 1 s | Cor. 2 in the limit; even charge for Villain | negative for the mixture; 0 for q = 2, 4 |
| `verify_review.py` | 47 s | independent recomputation of Cor. 2, Theorem 1 and the MMI table | -0.0124 and +0.0029; -0.2877; 8.0e-4, -2.93e-3, -3.58e-2 |
| `uniform_charge3.py` | 50 s | Section 5.5: table for the restricted model, the 2x2 ratio, submodularity of the minimal energy; `--large` adds the row with M = 11 (2 to 4 min more) | the values of the table; 1.0006400; 0 up to rounding |
| `mmi_partial.py` | 80 s | Prop. 8; the search in open question 2 | no negative margin |
| `independent_check.py` | 4 min | A second implementation, numpy only, sharing no code with the others: Theorem 3 (restricted model), Theorem 2 and Cor. 1, Props. 5 to 8, Theorem 1 | -0.4097, -0.4441, -0.4476, -0.3375, -0.4123, +0.2048 for the table of Section 5.5; the values in the paper for the rest |
| `charge_q.py` | 30 s | Theorem 4: Lemmas B1 and B2, the restricted model for charge 4; Cor. 3; the one-loop coefficient in Section 6 | margins not below zero up to rounding; D = -0.6704, -0.6759, -0.6583 for w = 3; zero for even and equal negative values for odd charge |

`cone.py` and `noncompact.py` read `interacting.py` and `oneloop.py` from the same folder.
