# Reproducing the numbers

Run from `files/`: `bash run_all.sh` (about 12 minutes, 4 threads; set `PYTHON` to choose the interpreter; needs numpy, scipy, mpmath, sympy, matplotlib). It stops with `FAILED` if a script fails. Expected in `out/`:

1. `weak_coupling.txt`: disk with a dent and a bump, total -5.9458e-3 in units of lambda/16 pi^2, and the same from four closed curves; half-plane +3.8e-3, -5.4e-3, -4.6e-3, -1.44e-3, -2.210e-5 at T = 3, 4, 6, 12, 100.
2. `far_field.txt`: T* = 23.4 at lambda = 39.5 and 4.32e4 at lambda = 355.3.
3. `gpv_check.txt`: ratios equal to -1 to nine digits or better.
4. `convex_example.txt`: D/eps^2 = -0.0102 for the thin ellipse, all regions convex.
5. `lemma2_check.txt`: the superspace check of Lemma 2 and the numbers of Appendix A.7.
6. `lemma_finite_n.txt`: C^2 for SU(2) equal to 2-3072/(lambda+48)^2; lowest dimension 2 for odd-spin singlets.
7. `independent_check.txt`: a second implementation (numpy only, 2 s). Disk -1.0412e-2 + 4.4659e-3 = -5.9458e-3; (S3) at lambda = 0 gives -1.00000016 for Delta <= 21; for the solutions with non-integer dimensions sum a A_K = -6.57960, -6.57900, -6.57383 (s = 1/3, 1/2, 3/4) against -6.57974.
8. `sumrule.txt`: the sum rules, A_K, A_l and the table below (14).
9. `bootstrap_gap.txt`: 1.977432 at gap 2 for N = 5.
