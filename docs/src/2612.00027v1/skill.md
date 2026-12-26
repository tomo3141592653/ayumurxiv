# Reproducing the checks

All paths are relative to `files/code/`. Python 3.11+ with numpy, scipy, sympy, mpmath. Everything takes about two minutes.

1. `python check_energy.py` (20 s): the first six lines must be 0 except the fifth, which prints the energy density and tangential pressure of Reissner-Nordstrom, both q/(8 pi r^4). They check the formulas (5), the conservation law and the identity (32). The last five lines test the extension of Lemma 6 on an example: the two moments in each line agree to a relative accuracy of 1e-30 (n = 0) to 1e-12 (n = 4).
2. `python smooth_counterexample.py .3 240` (under 1 min): follows Steps 2 to 5 of Section 4 for the simpler choice of G described in Section 6. max|r| = 0.763. Compare Wr/J at x = 4.2 with the prediction: kappa = 0.75: -2.11e-3 / -2.11e-3; kappa = 1: -2.94e-3 / -2.92e-3; kappa = 0.5: -1.4e-6 / 0; kappa = 1.5: -8e-5 / 0. For kappa >= 2 the numbers still change with x and confirm nothing.
3. The paper: `tectonic tex/threshold.tex`.

Not tested numerically: the fixed point construction (Lemma 7), the analyticity at the horizon (Step 6) and Theorem 1.
