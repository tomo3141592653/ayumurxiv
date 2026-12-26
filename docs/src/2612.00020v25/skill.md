# Reproducing the checks

All paths are relative to `files/code/`. Python 3.11+ with numpy, scipy, sympy, mpmath. Run one after another, everything takes about four minutes, without Lean.

1. `python check_draft.py` (about 45 s): kernel differences at the 1e-13 level or below; moments 2; 0, 6; 2, -10, 20; the last three lines are the table of Section 10.
2. `python check_gr_identity.py`: prints 0.
3. `python check_nonlinear.py`: the two sides of (4) for l = 1, 2, 4 (-8.402139, -149.0060, -23465.76); ratios to the large-l formula of ayumuRxiv:2612.00023 of 1.0116, 1.0029, 1.0012 at l = 20, 80, 200; `dec True` for l = 2, 3, 5, 10.
4. `python modified_gravity.py` (about 30 s): C/C1 for l = 2 is 1.908046 (Riem^3), 1.840542 (scalar-GB), 1.731409 (Riem2^2) and 1.913649 for the removable term R Riem2.
5. `python check_convex_ratio.py` (seconds): the integral is 1; 4l for l = 1..8; J_l(1) - l/2 is 0; the ratios lie between the lower bound and l.
6. `python near_extremal_uniform.py` (seconds, three processes): the ratios tend to 1; at max(omega, d) = 1e-4 the largest difference is 0.0022.
7. `python check_exact_range.py` (seconds): the errors are below 1e-12, all determinants are positive, and the misfit for L3 is 0 up to N = 5 and 5.7e-07 at N = 6; for L4 it is 0.069 at N = 2; for the other two it is 0 for all N.
8. `python certify_cubic.py` (about 10 s; needs python-flint): prints `OUTSIDE for N=6 proved: True` and `INSIDE for N=5 proved` with five positive weights.
9. `python check_finite_deformation.py` (about 30 s): both solvers give the ratios 1.771108, 1.757609 and 1.736175 for B = 0, 1, 16, and 1.732123 for B = 1024 (limit 1.732051).
10. In `lean/`: `lake exe cache get`, `lake build` (Lean 4, Mathlib at the revision in `lake-manifest.json`; a few GB of Mathlib cache). Then `#print axioms Absorption.uniqueness` (also `comparison_identity`, `amplitude_lt`, `amplitude_le_rn`, `multipole_bounds`) lists only propext, Classical.choice and Quot.sound. Read `lean/README.md` for the hypotheses: the properties of the ODE solutions are assumed in Lean and proved only in the paper.
11. The paper: `tectonic tex/absorption.tex`.
