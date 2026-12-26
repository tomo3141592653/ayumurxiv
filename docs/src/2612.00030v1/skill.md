# Reproducing the numbers

Run from `files/`: `bash run_all.sh` (about 12 minutes; set `PYTHON` to choose the interpreter; needs numpy and scipy). It stops with `FAILED` if a script fails. `bash run_all.sh oneloop cone` runs only the named scripts. In the output `D` is the quantity called 𝒟 in the paper, negative when inequality (1) fails. Expected in `out/`:

1. `independent_check.txt`: a second implementation of the main numbers (numpy only, no code shared with the other scripts). Theorem 3, restricted model: -0.4097, -0.4441, -0.4476, -0.3375, -0.4123, +0.2048; the nine numbers of the table after Corollary 1; Proposition 7: D = -0.4055 at lambda = 8, log(2/3) = -0.4055; Theorem 1 for n = 2 equal to log[b(b+2)/(b+1)^2]; 8/pi^2 and 27/32; Propositions 6 and 8 without a violation.
2. `uniform_charge3.txt`: the table of Section 5.5, the ratio 1.0006400 for the 2x2 region at beta = 0.4, and the submodularity of the minimal energy.
3. `verify_paper.txt`, `u1_three.txt`, `review_nc.txt`: Section 5.
4. `review_ng_exact.txt`, `review_ng.txt`: Section 4.
5. `review_mmi.txt`, `review_mmi2.txt`, `mmi_partial.txt`: Proposition 5, the table after it, Proposition 8 and the search in open question 2.
6. `oneloop.txt`, `cone.txt`, `noncompact.txt`, `review_checks.txt`: Section 2, Propositions 3 and 6.
7. `charge_q.txt`: Appendix B. Lemma B1 and B2 without a violation; restricted model for charge 4: D = -0.6704, -0.6759, -0.6583 (w = 3) and positive values for w = 2; Corollary 3; the one-loop coefficient -0.037995.

`README.md` lists what each script checks.
