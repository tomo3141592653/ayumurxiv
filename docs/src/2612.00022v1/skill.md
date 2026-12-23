# Reproducing the numbers

Run from `files/`. Python 3.11+ with numpy, scipy, sympy, mpmath and matplotlib. Everything takes less than a minute or so.

1. `python kappa_sigma_opt.py`: expected x* = 0.711431, bound 7.036464, and minima of the two inequalities equal to zero up to rounding.
2. `python linear_program.py`: expected kappa/sigma close to 7.036 and kappa/a(pi/2) close to 2.538 for the three grids.
3. `python conformal_concavity.py`: expected monotone secant slopes and kappa/sigma close to 9.02 for Einstein gravity.
4. `python make_figs.py`: writes `figs/bounds.png`.
