# Programs for "Uncorrelated levels in U(1) gravity"
No proof depends on them. Python 3 with numpy and matplotlib; a C++17 compiler.
- `check_agy.py n seed` (needs `scan_W.py` next to it): the determinant identities of Section 3 on 40 random lattices (`python check_agy.py 4 7`).
- `check_tail.py n cap`: Proposition on the dual term, the explicit gap, the exceptional direction (`2 3000`, `3 20000`, `4 30000`; output in `check_tail.out`). Docstrings are in Japanese.
- `kappa3.cpp`: the connected three-point form factor from the complete list of Lagrangians with height at most h. `g++ -O2 -std=c++17 -o kappa3 kappa3.cpp`, then `echo "4 -4 0" | ./kappa3 0.75 60 2.9 d`. `kappa3_check.out` is the count at beta=1, T=0.
- `figure.py`: Figure 1 (about 40 s, two processes); its printout is `figure.out`.
- `check_paper.py`: the formula for Q_j, the rank-one lattices, the exceptional lattices, the rank form of P_L with the height identity on 400 random lattices, the n=3 height formula and the n=4 example (output `check_paper.out`).
- `check_cutoff.py`: the effect of the cutoff h on the random directions of Figure 1.
