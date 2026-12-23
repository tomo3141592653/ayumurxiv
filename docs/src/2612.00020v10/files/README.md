# Files

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 8, the moments behind Theorem 10, the first-order metric of Section 7 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (8) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 3 for a large deformation, the asymptotic formula (19), and the monotonicity in Theorem 10.
- `code/check_second_order.py l`: Theorem 4 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 14 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 20.
- `code/check_nonlinear_stability.py`: formula (27) at κ = 1/2 against (29) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (31) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (50), (51), and a growth bound for C(κ) that versions 3-5 used.
- `code/check_optimal_exponent.py N`: the construction of Proposition 26.
- `code/extremal_linear.py N ...`: the linear programme quoted after Proposition 26.
- `code/check_moment_form.py`: formulas (56), (60), (61), the Laplace transform of T_x, the first formula in (59), and the approximation rate behind Theorem 25.
- `code/check_moment_bounds.py`: the bounds (63), the approximation with the corrected polynomial, and the second formula in (59).
- `code/check_ratio_contour.py`: formulas (38) and (39) in the proof of Theorem 15, for three pairs of profiles whose F have zeros in (0, 1/2) or near 0.
- `code/check_optimal_flow.py k lam N ...`: the flow (43) behind Theorem 19; lam = 1 is λ = 5^7 in the paper.
- `code/check_tails.py l`: Theorem 5 against direct integration of the wave equation.

The scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
- `code/modified_gravity.py`: the metrics and responses of Section 7 for cubic, scalar-Gauss-Bonnet and quartic corrections, formula (15) and the table.
