# Reproducing the checks

All paths are relative to `files/code/`. Python 3.11+ with numpy, scipy, mpmath. Everything takes about two and a half minutes.

1. `python check.py` (2 s): for l = 1 to 5 the relative values of the integral (12) are -2.7e-58, -3.2e-54, 1.2e-50, 2.3e-48, -1.5e-44. In the later lines each pair (direct, integral) agrees; for l = 3 read the pair at Z = 20, since at Z = 60 the direct value loses digits by cancellation.
2. `python nonlinear_counterexample.py 0.3 300` (about 20 s): max|r| = 1.122; |Wr/J| at most 1.5e-5 for kappa = 1.5 and 1.7e-3 for kappa = 3.5. With 120 and 180 nodes the values for kappa = 1.5 are up to 3.0e-3 and 4.3e-4.
3. `python nonlinear_half_integers.py 0.1 300` (about 15 s): max|r| = 0.184; for kappa = 1 Wr/J = 2.7e-4 against the predicted h/J = 2.72e-4; for kappa = 0.5 and 1.5 at most 4.8e-7 and 1.4e-5, where 0 is predicted. For kappa >= 2.5 the error is as large as the prediction.
4. `python check_bounds.py` (25 s): the bound (25) on the kernel holds with constant 1.07 on 4000 random points; |kappa| |F/lead - 1| stays near 0.27 for |kappa| = 5 to 40 on three rays, including the imaginary axis.
5. The paper: `tectonic tex/love.tex`.
