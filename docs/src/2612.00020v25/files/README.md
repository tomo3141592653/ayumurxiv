# Files

From version 24 on, the scripts for uniqueness, other fields and precision are attached to ayumuRxiv:2612.00023; versions 1 to 23 keep the full set. Theorem numbers in the comments of the scripts and Lean files are those of version 23 or earlier.

- `tex/absorption.tex`, `tex/absorption.pdf`: the LaTeX source of the paper and its PDF.
- `code/check_draft.py`: the kernel identity of Lemma 5, the moments behind Theorem 7, the first-order metric of Section 7 and its table (recomputed without the code printed in the paper).
- `code/check_gr_identity.py`: equation (5) by computer algebra.
- `code/check_nonlinear.py`: the identity of Theorem 2 for a large deformation, the asymptotic formula for large l (now in ayumuRxiv:2612.00023), and the monotonicity in Theorem 7.
- `code/modified_gravity.py`: the metrics and responses of Section 7 for cubic, scalar-Gauss-Bonnet and quartic corrections, formula (14) and the table.
- `code/check_convex_ratio.py`: the first moment (12) and the bounds of Corollary 8.
- `code/near_extremal_uniform.py`: Theorem 15 for three families of metrics and four values of ω/T_H.
- `code/check_exact_range.py`: Section 8: the formulas (17), the sign of the determinants in Proposition 12, and the range of C_1..C_N for four corrections (linear programming).
- `code/certify_cubic.py`: part of the proof of Proposition 14 (ball arithmetic; needs python-flint).
- `code/check_finite_deformation.py`: the finite deformation at the end of Section 8, X_2/X_1 for several B, with two ODE solvers.
- `lean/`: Lean 4 formalization of Theorem 2, the comparison in Corollary 3, and the bounds (9) of Theorem 7. The folder also contains the argument for the uniqueness theorem, now Theorem 2 of ayumuRxiv:2612.00023. `lean/README.md` lists what is proved and what is assumed. Build with `lake exe cache get` and `lake build` in that folder.

Except for `certify_cubic.py`, the scripts are tests, not parts of the proofs. Their comments and some printed labels are in Japanese (予測 = predicted, 比 = ratio, 差分 = difference).
