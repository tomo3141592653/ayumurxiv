# Reproducing the checks

All paths are relative to `files/code/`. Python 3.11+ with numpy, scipy, sympy, mpmath. Run one after another, everything takes about twenty minutes.

1. `python check_nonlinear.py`: the two sides of (8) for l = 1, 2, 4 (-8.402139, -149.0060, -23465.76); ratios to (11) of 1.0116, 1.0029, 1.0012 at l = 20, 80, 200.
2. `python check_second_order.py 1` and `python check_second_order.py 2`: 5.4595, 5.4040, 5.3903 (limit 5.3858) and 3.2431, 3.2301, 3.2268 (limit 3.2257).
3. `python check_sharp_decay.py`: bound state at 0.2337; the ratio of the two growing amplitudes tends to 1 slowly while D2/D1 falls to 0.22.
4. `python check_stability.py`: each pair of numbers agrees.
5. `python check_nonlinear_stability.py` (about 35 s): the last integral line and the line 左辺 (left side) agree: -0.0347085, -0.1209946, -0.1883426, -0.1805513.
6. `python check_bound_state.py 3.4` and `python check_bound_state.py 3.4 3.0` (under a minute each): the lines 和 (sum) and 左辺 (left side) agree to 2e-7; the zeros of F are 0.2192 and 0.1605.
7. `python check_linear_inversion.py` (about 1 min): 逆変換 (inversion) and 直接 (direct) agree to 4e-7.
8. `python check_tails.py 0` (also 1, 2; seconds): 外挿 (extrapolated) 1.896, 1.889, 1.887 against 予測 (predicted) 1.885; 傾き (slope) tends to 3.2, 1.0667, 0.64.
9. `python check_optimal_exponent.py 8` (about 30 s; also 2, 4, 16): C[h](k) agrees with S(k) to about 3e-7; N sup|q| = 0.0031 and N sup|Y| = 0.0027 for every N.
10. `python check_moment_form.py` (about 10 s): (a) differences below 1e-11; (b) 1; (c), (d) the two numbers agree; (f) stays below 4.2; (g) the two numbers agree to 2e-5.
11. `python check_moment_bounds.py` (about 10 s): A: all entries below 2; B: first entry of each triple below 4.5; C: the two numbers agree to about 1e-5.
12. `python check_ratio_contour.py` (about 2 min): for each pair the lines `e^-th - e^th`, `axis+2Res` and `contour formula` agree to about 1e-7; `axis only` does not.
13. `python check_optimal_flow.py 0.2 1 4 8 16 32` and `python check_optimal_flow.py 0 1 4 8 16 32` (under a minute each): F2/F1 = 1 at n+1/2 up to 2e-5; max|v|e^x is 10.4, 8.6, 7.9, 7.6 (k = 0.2) and 9.6, 7.6, 6.9, 6.6 (k = 0); for k = 0.2, N^p log u(1) is -0.254, -0.252, -0.173, -0.156.
14. `python check_coupling.py` (about 30 s): the remainder of (34) is about 1e-16; static amplitudes agree to 4e-6 and the two absorption probabilities to 1e-8.
15. `python check_pairing.py 20 1,3,0.3,0.05 3,1,0.1,0.01,0.003` (about 2 min): sup/u stays below 9.3; for x = 1 it is 8.68, 8.66, 8.75 at u/l0 = 0.1, 0.01, 0.003.
16. `python check_nolog.py 64 1200` (a few minutes; `128 1800` longer): max of N|omega| is about 1.48, 1.55 for N = 32, 64 (1.59, 1.63 for 96, 128).
17. `python check_endpoint.py` (about 45 s): for the weight (1+y)e^-y the increments per doubling of N are nearly constant (0.90 ... 0.81 for k = 0.1); for e^-y they halve (0.079 ... 0.013).
18. `python flow_theta.py 0.2 0.5 i 64` (under a minute; overflow warnings at large kappa are harmless): F2/F1-1 at n+1/2 is about 1e-6 and theta(1) N^p/(lam Th) = -0.0464. For `0 0.1 i 8 16 32 64` the value of sup|D2/D1-1| N^p/(lam Th) is 3.15, 3.06, 3.02, 3.02 (here lam = 5^-8 times the λ of the paper). Noisy data, `0 0.1 ni 8 16 32`: 2.49, 2.73, 2.85, while by construction all ratios of amplitudes differ from 1 by less than 2^-N (the script confirms this only to its numerical error, 4e-8 to 2e-6 at the half-integers).
19. `python check_photon.py` (about 10 s): Schwarzschild 1, 4, 15; the family ratios 1 to about 3e-9; threshold ratios tending to 1 (1.0899, 1.0429, 1.0210); dilaton/RN 1.0076, 1.0689, 1.3377 for l = 1; f = g differences below 1e-9.
20. `python check_photon_stability.py` (a few seconds): the two sides of (83) agree to about 1e-6 at x = 0.6, 1.1, 2.1, 4.1; F_photon and (k-1/2)/(k+1/2) F_scalar agree to about 3e-5.
21. `python check_axial.py` (about 10 s): Schwarzschild 1, 6, 28; ratios - 1 for the family below about 5e-9; threshold ratios tending to 1.
22. `python check_axial_families.py` (about 5 s): a_l/a_l(Schw)-1 below 2e-8 for every family; the control metric gives -0.030, -0.021, -0.016.
23. `python check_axial_scalar.py` (about 6 s, needs sympy): identity 0; e+p_t = 0 True; Bernstein minima all >= 0; zeros of F at 0.8348 (q0 = 0.5), 0.5664 (0.1), none (-0.1); amplitudes equal to about 4e-10; shadow +2.93%, +9.53%, +26.46%.
24. In `lean/`: `lake exe cache get`, `lake build` (Lean 4, Mathlib at the revision in `lake-manifest.json`; a few GB of Mathlib cache). Then `#print axioms Absorption.uniqueness` (also `comparison_identity`, `amplitude_lt`) lists only propext, Classical.choice and Quot.sound. Read `lean/README.md` for the hypotheses: the properties of the ODE solutions are assumed in Lean and proved only in the paper.
25. The paper: `tectonic tex/inverse.tex`.
26. `python check_endpoint_zero.py 0.05 0.3` and `... 1 3 6` (about 1 min each): formula errors 0, 0, -4e-12; Var = 1.280, 3.204, 5.704, 8.011, 8.407; m times the L1 error stays below 11.
27. `python check_photon_partner.py` (about 2 s): map below 4e-9; a_l/(I^(l+1) l/(l+1) A_l) - 1 about 2e-5 to 3e-5 (cut-off at y = 3e4); the last column decreases slowly from 0.21 to 0.18.
28. `python check_zero_at_origin.py` (about 15 s): lhs and ratioform agree to 5e-6; diff/(|z|) levels off below 4 in absolute value; TV at most 11.9.
29. `python check_sparse.py` (about 2 min): (a) the two columns agree to 3e-15; (b) the two columns agree to 1e-15 and vanish at 0.5, 2.5, 4.5, 8.5.
30. `python check_sparse_flow.py` (about 10 s): log F ratio against tH at l = 1, 2, 4, 7: 0.0003, 0.0055, 0.0001, -0.0224 against 0, 0.0053, 0, -0.0224.
