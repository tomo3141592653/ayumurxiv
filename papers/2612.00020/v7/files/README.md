# Files

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 15, the moments behind Theorem 17, the first-order metric of Section 10 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (8) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 3 for a large deformation, the asymptotic formula (11), and the monotonicity in Theorem 17.
- `code/check_second_order.py l`: Theorem 4 against direct integration of the wave equation, for l = 1 or 2.
- `code/check_sharp_decay.py`: the construction of Proposition 9 for one profile.
- `code/check_stability.py`: the identities used in the proof of Theorem 19.
- `code/check_nonlinear_stability.py`: formula (16) at κ = 1/2 against (18) for two profiles of different temperature.
- `code/check_bound_state.py g2 [g1]`: formula (23) at κ = 1/2 when F has zeros in (0, 1/2).
- `code/check_linear_inversion.py`: the inversion formulas (36), (37), and a growth bound for C(κ) that versions 3-5 used.
- `code/check_optimal_exponent.py N`: the construction of Proposition 25.
- `code/extremal_linear.py N ...`: the linear programme quoted after Proposition 25.
- `code/check_moment_form.py`: formulas (42), (46), (47), the Laplace transform of T_x, the first formula in (45), and the approximation rate behind Theorem 24.
- `code/check_moment_bounds.py`: the bounds (49), the approximation with the corrected polynomial, and the second formula in (45).
- `code/check_nonlinear_rate.py`: formula (54) and its two parts, and the total variation of the kernels B_1, B_2 in Theorem 26, for two profiles that are not RN (needs `check_nonlinear_stability.py`).
- `code/check_tails.py l`: Theorem 5 against direct integration of the wave equation.

The scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
