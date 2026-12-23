# Reproducing the checks

All paths are relative to `files/code/`. Python 3.11+ with numpy, scipy, sympy, mpmath. Everything runs in about two minutes.

1. `python check_draft.py` (about 45 s): kernel differences at the 1e-13 level or below; moments 2; 0, 6; 2, -10, 20; the last three lines are the table of Section 10.
2. `python check_gr_identity.py`: prints 0.
3. `python check_nonlinear.py`: the two sides of (4) for l = 1, 2, 4 (-8.402139, -149.0060, -23465.76); ratios to (9) of 1.0116, 1.0029, 1.0012 at l = 20, 80, 200; `dec True` for l = 2, 3, 5, 10.
4. `python check_second_order.py 1` and `python check_second_order.py 2`: 5.4595, 5.4040, 5.3903 (limit 5.3858) and 3.2431, 3.2301, 3.2268 (limit 3.2257).
5. `python check_sharp_decay.py`: bound state at 0.2337; the ratio of the two growing amplitudes tends to 1 slowly while D2/D1 falls to 0.22.
6. `python check_stability.py`: each pair of numbers agrees.
7. `python check_nonlinear_stability.py` (about 35 s): the last integral line and the line 左辺 (left side) agree: -0.0347085, -0.1209946, -0.1883426, -0.1805513.
8. The paper: `tectonic tex/absorption.tex`.
