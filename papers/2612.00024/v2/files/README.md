# Files

- `tex/love.tex`, `tex/love.pdf`: the LaTeX source of the paper and its PDF.
- `code/check.py`: first-order response (12) of the explicit direction built from (13), in 60-digit arithmetic; also the linear-response integral against a direct solution of (1) for two finite deformations.
- `code/nonlinear_counterexample.py`: the construction of Section 5 (alpha = 0.4). Solves the Gel'fand-Levitan equation (17), integrates (4) with the resulting potential and prints Wr(u1,u2)/J. Arguments: amplitude, Chebyshev nodes, Gauss nodes.
- `code/nonlinear_half_integers.py`: the same with alpha = 0.25, where W is visibly nonzero between the half-integers.
- `code/check_bounds.py`: the kernel bound (25) and the asymptotic form of the Jost function in Appendix A.

The scripts test the formulas and are not parts of the proofs. They use powers m = 1 to 4, lower than the proof asks for. Comments and some printed labels are in Japanese (線形の反例 = linear counterexample, 最後の Chebyshev 係数 = last Chebyshev coefficient, 符号が変わる = sign-changing, 直接 = direct, 積分 = integral).
