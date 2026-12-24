# Code for "Optimal bounds on corner entanglement from conformal concavity and strong subadditivity"

Python 3.11+ with numpy, scipy, sympy, mpmath and matplotlib. Comments and output are partly in Japanese.

| File | What it computes |
|---|---|
| `kappa_sigma_opt.py` | The maximum in Eq. (4), and the assumptions for the extremal function |
| `linear_program.py` | Independent check of Theorems 2 and 3: a linear program with only the two inequalities (written by the reviewing agent) |
| `conformal_concavity.py` | F(u) for Einstein gravity at 53 angles |
| `emi_check.py` | The same convexity for the function 1+(π−θ)cot θ of the extensive mutual information model |
| `make_figs.py` | Figure 1 |
| `sum_rule.py` | Section 4 (version 2): the two terms of the sum rule for Einstein gravity and the extensive mutual information function, by quadrature and from Eq. (16); the bound of Corollary 2 at ten angles; two independent checks for gravity |
| `free_fields.py` | Table 1 (version 3): the two terms for the free scalar and the free Dirac fermion from the smooth-limit coefficients of arXiv:1606.03096, with the tail of the series summed from its large-order form; sign checks of the two inequalities |
