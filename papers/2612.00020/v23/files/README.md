# Files

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 8, the moments behind Theorem 10, the first-order metric of Section 7 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (8) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 3 for a large deformation, the asymptotic formula (30), and the monotonicity in Theorem 10.
- `code/check_second_order.py l`: Theorem 4 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 21 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 34.
- `code/check_nonlinear_stability.py`: formula (55) at κ = 1/2 against (57) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (59) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (111), (112), and a growth bound for C(κ) that versions 3-5 used.
- `code/check_optimal_exponent.py N`: the construction of Proposition 42.
- `code/extremal_linear.py N ...`: a linear programme for the largest q under bounds on q and q' (quoted in versions 6-13).
- `code/check_moment_form.py`: formulas (117), (121), (122), the Laplace transform of T_x, the first formula in (120), and the approximation rate used for Theorem 41 in versions 6-13 (now replaced by Lemma 40).
- `code/check_photon.py`: a test Maxwell field: the threshold formula of Theorem 22, the family (37), the ratio (38) for f = g, and the comparison of the string dilaton hole with RN.
- `code/check_photon_stability.py`: formula (100) for two metrics with f != g, and relation (102) for f = g (Theorem 32).
- `code/check_axial.py`: axial gravitational waves: amplitudes of Schwarzschild and of family (A) of Theorem 24, and the threshold formula.
- `code/check_axial_families.py`: families (A), (B), (C) of Theorem 24, monotonicity of the areal radius, shadow radii, and a control metric outside the families.
- `code/check_axial_scalar.py`: identity (46); family (D) (scalar field): signs of N, e+p_r and U for all a > 0 in exact arithmetic, amplitudes, shadow radii; zeros of F for the examples after Proposition 25.
- `code/check_endpoint_zero.py x ...`: ingredients of the endpoint estimate for k = 0 (Theorem 30): three integral formulas, and the total variation and approximation error of the dual function on the RN background (default x = 0.05 0.3 1 3 6; about 1 minute for two values).
- `code/check_photon_partner.py`: equation (104), photon data as scalar data, for two metrics with f != g, and the weight integral of the polynomial U_m in the proof of Theorem 33 (about 2 s).
- `code/check_zero_at_origin.py`: the case of a zero of F at or near 0 in the proof of Theorem 30: the exact formula, formula (81) and the total variation of the dual function (82) for four pairs of potentials (about 15 s).
- `code/check_endpoint.py`: the linear model of the endpoint estimate, Theorem 30 (linear programming).
- `code/flow_theta.py k lam i|ii N ...`: the flow (91) with S from (88), in the two cases of Theorem 31; `ni`, `nii`: S times (1+kappa/N)^(-N), noisy data, formula (97).
- `code/check_pairing.py n x1,x2 r1,r2`: the largest value of the integral in Lemma 40, divided by u (grid 2^n, u = r l_0).
- `code/check_nolog.py NMAX K`: the linear programme for Theorem 41 quoted in Section 15.
- `code/check_moment_bounds.py`: the bounds (124), the approximation with the corrected polynomial, and the second formula in (120).
- `code/check_ratio_contour.py`: formulas (66) and (67) in the proof of Theorem 26, for three pairs of profiles whose F have zeros in (0, 1/2) or near 0.
- `code/check_optimal_flow.py k lam N ...`: the flow (91) for the version of the construction without the logarithm (Theorem 31; S as in versions 9-14); lam = 1 is λ = 5^7 in the paper.
- `code/check_tails.py l`: Theorem 5 against direct integration of the wave equation.

Except for `certify_cubic.py`, the scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
- `code/modified_gravity.py`: the metrics and responses of Section 7 for cubic, scalar-Gauss-Bonnet and quartic corrections, formula (17) and the table.
- `code/check_convex_ratio.py`: the first moment (15) and the bounds of Corollary 11.
- `code/near_extremal_uniform.py`: Theorem 18 for three families of metrics and four values of ω/T_H.
- `code/check_coupling.py`: Proposition 19 for a dilaton black hole and three couplings, and equation (27) by computer algebra.
- `code/check_exact_range.py`: Section 8: the formulas (20), the sign of the determinants in Proposition 15, and the range of C_1..C_N for four corrections (linear programming).
- `code/certify_cubic.py`: part of the proof of Proposition 17 (ball arithmetic; needs python-flint).
- `lean/`: Lean 4 formalization of Theorem 3, the comparison in Corollary 6, the bounds (12) of Theorem 10, and the uniqueness argument of Section 11. `lean/README.md` lists what is proved and what is assumed. Build with `lake exe cache get` and `lake build` in that folder.
