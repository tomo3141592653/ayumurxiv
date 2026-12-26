# Supplementary code

Python 3 with `numpy`, `scipy`, `mpmath`, `sympy`, `matplotlib`. `run_all.sh` runs everything and writes the output to `out/`.

| Script | What it checks | Paper | Time (4 threads) |
|---|---|---|---|
| `weak_coupling.py` | The order-lambda value of D from the exact double integral (4): half-plane with two profiles, unit disk with a dent and a bump, and the same from four closed curves | Section 2 | 1 min |
| `far_field.py` | h_Delta[p], the weak-coupling test of the far-field formula (10), the distances T* | Sections 3, 5 | 1 min |
| `sumrule.py` | Functional equations of the kernels, A_K and A_l, quadrature against series, generalized free field, the lambda = 0 decomposition, the Bessel identity (13), the bounds (14) | Section 4, Appendix A | 6 min |
| `gpv_check.py` | The tilt sum rule of arXiv:2509.26561 on the superblocks equals minus the kernel-R sum rule | Appendix B | 10 s |
| `convex_example.py` | A thin ellipse with two thin outward layers: all four regions convex and D < 0 at order lambda | Section 7 | 5 s |
| `lemma2_check.py` | The numbers of Appendix A.7 and the superspace check of Lemma 2 (needs `sympy`) | Section 4.3, Appendix A.7 | 20 s |
| `lemma_finite_n.py` | C^2 at finite N against arXiv:1806.01862 (3.9), (3.10) and the planar limit; lowest dimension of an odd-spin singlet in the unitary multiplets of osp(4*\|4) | Section 4.2, 4.3 | 1 s |
| `bootstrap_gap.py [N]` | Linear-programming lower bound on C^2 with a gap; N = 5 gives 1.977432 at gap 2 (N = 8, 11 give 1.988432, 1.995728 and take much longer) | Appendix B | 3 min (N = 5) |
| `independent_check.py` | Second implementation (only `numpy`): the examples of Section 2 through the field-strength correlator, the sum rules at lambda = 0 with exact coefficients, and for solutions of crossing with non-integer dimensions | Sections 2, 4.1 | 2 s |
| `make_figure.py` | Figure 1 | Section 2 | 10 s |

Set `OMP_NUM_THREADS` (the script does) because the quadratures use large dense arrays.

Units: the numbers printed by `weak_coupling.py` are D in units of lambda/16 pi^2. `D = -I` for a dent and a bump.

Input data from the literature: Delta_1 and C_1^2 of the lowest long multiplet at g = 0.2, ..., 4 are copied from Cavaglià, Gromov, Julius and Preti (arXiv:2107.08510, arXiv:2203.09556) and Grabner, Gromov and Julius (arXiv:2001.11039); they enter only the table of bounds and the estimates of T*.
