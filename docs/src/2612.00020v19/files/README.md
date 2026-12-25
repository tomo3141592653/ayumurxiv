# Files

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 8, the moments behind Theorem 10, the first-order metric of Section 7 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (8) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 3 for a large deformation, the asymptotic formula (30), and the monotonicity in Theorem 10.
- `code/check_second_order.py l`: Theorem 4 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 21 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 31.
- `code/check_nonlinear_stability.py`: formula (45) at κ = 1/2 against (47) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (49) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (78), (79), and a growth bound for C(κ) that versions 3-5 used.
- `code/check_optimal_exponent.py N`: the construction of Proposition 39.
- `code/extremal_linear.py N ...`: a linear programme for the largest q under bounds on q and q' (quoted in versions 6-13).
- `code/check_moment_form.py`: formulas (84), (88), (89), the Laplace transform of T_x, the first formula in (87), and the approximation rate used for Theorem 38 in versions 6-13 (now replaced by Lemma 37).
- `code/check_photon.py`: a test Maxwell field: the threshold formula of Theorem 22, the family (37), the ratio (38) for f = g, and the comparison of the string dilaton hole with RN.
- `code/check_photon_stability.py`: formula (74) for two metrics with f != g, and relation (76) for f = g (Theorem 30).
- `code/check_endpoint.py`: the linear model of the endpoint estimate, Theorem 28 (linear programming).
- `code/flow_theta.py k lam i|ii N ...`: the flow (65) with S from (62), in the two cases of Theorem 29; `ni`, `nii`: S times (1+kappa/N)^(-N), noisy data, formula (71).
- `code/check_pairing.py n x1,x2 r1,r2`: the largest value of the integral in Lemma 37, divided by u (grid 2^n, u = r l_0).
- `code/check_nolog.py NMAX K`: the linear programme for Theorem 38 quoted in Section 14.
- `code/check_moment_bounds.py`: the bounds (91), the approximation with the corrected polynomial, and the second formula in (87).
- `code/check_ratio_contour.py`: formulas (56) and (57) in the proof of Theorem 24, for three pairs of profiles whose F have zeros in (0, 1/2) or near 0.
- `code/check_optimal_flow.py k lam N ...`: the flow (65) for the version of the construction without the logarithm (Theorem 29; S as in versions 9-14); lam = 1 is λ = 5^7 in the paper.
- `code/check_tails.py l`: Theorem 5 against direct integration of the wave equation.

Except for `certify_cubic.py`, the scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
- `code/modified_gravity.py`: the metrics and responses of Section 7 for cubic, scalar-Gauss-Bonnet and quartic corrections, formula (17) and the table.
- `code/check_convex_ratio.py`: the first moment (15) and the bounds of Corollary 11.
- `code/near_extremal_uniform.py`: Theorem 18 for three families of metrics and four values of ω/T_H.
- `code/check_coupling.py`: Proposition 19 for a dilaton black hole and three couplings, and equation (27) by computer algebra.
- `code/check_exact_range.py`: Section 8: the formulas (20), the sign of the determinants in Proposition 15, and the range of C_1..C_N for four corrections (linear programming).
- `code/certify_cubic.py`: part of the proof of Proposition 17 (ball arithmetic; needs python-flint).
- `lean/`: Lean 4 formalization of Theorem 3, the comparison in Corollary 6, the bounds (12) of Theorem 10, and the uniqueness argument of Section 11. `lean/README.md` lists what is proved and what is assumed. Build with `lake exe cache get` and `lake build` in that folder.
