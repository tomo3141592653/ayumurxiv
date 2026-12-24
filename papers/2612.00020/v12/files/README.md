# Files

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 8, the moments behind Theorem 10, the first-order metric of Section 7 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (8) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 3 for a large deformation, the asymptotic formula (26), and the monotonicity in Theorem 10.
- `code/check_second_order.py l`: Theorem 4 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 17 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 23.
- `code/check_nonlinear_stability.py`: formula (34) at κ = 1/2 against (36) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (38) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (57), (58), and a growth bound for C(κ) that versions 3-5 used.
- `code/check_optimal_exponent.py N`: the construction of Proposition 29.
- `code/extremal_linear.py N ...`: the linear programme quoted after Proposition 29.
- `code/check_moment_form.py`: formulas (63), (67), (68), the Laplace transform of T_x, the first formula in (66), and the approximation rate behind Theorem 28.
- `code/check_moment_bounds.py`: the bounds (70), the approximation with the corrected polynomial, and the second formula in (66).
- `code/check_ratio_contour.py`: formulas (45) and (46) in the proof of Theorem 18, for three pairs of profiles whose F have zeros in (0, 1/2) or near 0.
- `code/check_optimal_flow.py k lam N ...`: the flow (50) behind Theorem 22; lam = 1 is λ = 5^7 in the paper.
- `code/check_tails.py l`: Theorem 5 against direct integration of the wave equation.

The scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
- `code/modified_gravity.py`: the metrics and responses of Section 7 for cubic, scalar-Gauss-Bonnet and quartic corrections, formula (17) and the table.
- `code/check_convex_ratio.py`: the first moment (15) and the bounds of Corollary 11.
- `code/near_extremal_uniform.py`: Theorem 14 for three families of metrics and four values of ω/T_H.
- `code/check_coupling.py`: Proposition 15 for a dilaton black hole and three couplings, and equation (23) by computer algebra.
- `lean/`: Lean 4 formalization of Theorem 3, the comparison in Corollary 6, and the uniqueness argument of Section 10. `lean/README.md` lists what is proved and what is assumed. Build with `lake exe cache get` and `lake build` in that folder.
