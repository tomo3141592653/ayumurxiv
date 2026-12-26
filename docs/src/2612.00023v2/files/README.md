# Files

The scripts come from ayumuRxiv:2612.00020, from which this paper was separated. Numbers refer to this paper.

- `tex/inverse.tex`, `tex/inverse.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_nonlinear.py`: the identity of Theorem 5 for a large deformation, and the asymptotic formula (11).
- `code/check_sparse.py`: the converse in Theorem 2: formula (73) for complex b on the RN profile, and the contour formula for H with L = {2, 4, 8, ...}.
- `code/check_sparse_flow.py`: the flow in the proof of the converse in Theorem 2, solved for L = {1, 4}.
- `code/check_second_order.py l`: Theorem 3 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 7 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 23.
- `code/check_nonlinear_stability.py`: formula (38) at κ = 1/2 against (40) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (42) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (98), (99), and a growth bound for C(κ) that the present proofs do not use.
- `code/check_optimal_exponent.py N`: the construction of Proposition 31.
- `code/check_moment_form.py`: formulas (104), (108), (109), the Laplace transform of T_x, the first formula in (107), and an approximation rate that an earlier proof of Theorem 30 used.
- `code/check_photon.py`: a test Maxwell field: the threshold formula of Theorem 8, the family (21), the ratio (22) for f = g, and the comparison of the string dilaton hole with RN.
- `code/check_photon_stability.py`: formula (83) for two metrics with f != g, and relation (85) for f = g (Theorem 19).
- `code/check_axial.py`: axial gravitational waves: amplitudes of Schwarzschild and of family (A) of Theorem 10, and the threshold formula.
- `code/check_axial_families.py`: families (A), (B), (C) of Theorem 10, monotonicity of the areal radius, shadow radii, and a control metric outside the families.
- `code/check_axial_scalar.py`: identity (30); family (D) (scalar field): signs of N, e+p_r and U for all a > 0 in exact arithmetic, amplitudes, shadow radii; zeros of F for the examples after Proposition 11.
- `code/check_endpoint_zero.py x ...`: ingredients of the endpoint estimate for k = 0 (Theorem 17): three integral formulas, and the total variation and approximation error of the dual function on the RN background (default x = 0.05 0.3 1 3 6; about 1 minute for two values).
- `code/check_photon_partner.py`: equation (87), photon data as scalar data, for two metrics with f != g, and the weight integral of the polynomial U_m in the proof of Theorem 20 (about 2 s).
- `code/check_zero_at_origin.py`: the case of a zero of F at or near 0 in the proof of Theorem 17: the exact formula, formula (64) and the total variation of the dual function (65) for four pairs of potentials (about 15 s).
- `code/check_endpoint.py`: the linear model of the endpoint estimate, Theorem 17 (linear programming).
- `code/flow_theta.py k lam i|ii N ...`: the flow (74) with S from (71), in the two cases of Theorem 18; `ni`, `nii`: S times (1+kappa/N)^(-N), noisy data, formula (80).
- `code/check_pairing.py n x1,x2 r1,r2`: the largest value of the integral in Lemma 29, divided by u (grid 2^n, u = r l_0).
- `code/check_nolog.py NMAX K`: the linear programme for Theorem 30 quoted in Section 11.
- `code/check_moment_bounds.py`: the bounds (111), the approximation with the corrected polynomial, and the second formula in (107).
- `code/check_ratio_contour.py`: formulas (49) and (50) in the proof of Theorem 13, for three pairs of profiles whose F have zeros in (0, 1/2) or near 0.
- `code/check_optimal_flow.py k lam N ...`: the flow (74) for the version of the construction without the logarithm (Theorem 18; S with κ−1/2 and (κ+5)^(−7)); lam = 1 is λ = 5^7 in the paper.
- `code/check_tails.py l`: Theorem 4 against direct integration of the wave equation.
- `code/check_coupling.py`: Proposition 12 for a dilaton black hole and three couplings, and equation (34) by computer algebra.
- `lean/`: Lean 4 formalization of Theorem 5 and of the uniqueness argument of Section 4. `lean/README.md` lists what is proved and what is assumed; its theorem numbers are those of ayumuRxiv:2612.00020. The folder also contains files that belong to that paper. Build with `lake exe cache get` and `lake build`.

The scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference), and theorem numbers in the comments may be those of ayumuRxiv:2612.00020.
