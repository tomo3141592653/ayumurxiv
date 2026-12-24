# Reproducing the numbers

Run from `files/`. Python 3.11+ with numpy, scipy, sympy, mpmath and matplotlib. Everything takes less than a minute or so.

1. `python kappa_sigma_opt.py`: expected x* = 0.711431, bound 7.036464, and minima of the two inequalities equal to zero up to rounding.
2. `python linear_program.py`: expected kappa/sigma close to 7.036 and kappa/a(pi/2) close to 2.538 for the three grids.
3. `python conformal_concavity.py`: expected monotone secant slopes and kappa/sigma close to 9.02 for Einstein gravity.
4. `python make_figs.py`: writes `figs/bounds.png`.
5. `python sum_rule.py` (about 10 seconds): expected M = 7.03646358615; for the extensive mutual information function the quadrature and end-point values of both terms agree and the sum is 9.424777961; for gravity at θ* the terms are 1.15593 and 0.82737; all ratios in the stability test lie between 0 and 1; the last lines give 0.592745995 and 0.592745998, and 9.0197639747 at h0 = 0.001.
