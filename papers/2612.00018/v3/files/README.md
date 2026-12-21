# Files

- `lean/TriwayMesh.lean`: definitions of a network, T and E; T(W_n) = 2n; E(W_2) = 3(1+√13)/4; T/E for W_2; the star is not extremal. In this file `mesh k` is W_{k+1}.
- `lean/Sandwich.lean`: L ≤ E ≤ T, E ≤ (2/√3)L, T ≤ (4/3)L, E = L ⇔ T = L.
- `code/certify_lower.py`: placements of W_n with rounded coordinates, length bounded from above in integers (`--check` reads a saved placement).
- `code/certify_limit.py`: both bounds for the limit of T/E(W_n) from one placement of W_n (§7): a dual certificate for E(W_n) from below and the interpolation bound for e* from above, in rational arithmetic.
- `code/k_terminals.py`: §9. E(Y_k) for k = 3, 4 with sympy and k = 5, 6 in floating point; T(W_3^(4)) = 18 by exhaustive search and a rational upper bound for its E.
- `code/tilt.py`: linear program for the random partitions. `code/verify_tilt.py`: exact check of its output in integers. `code/tilt_mc.py`: sampling test.
- `code/upper.py`, `code/verify_upper.py`: the same with legs perpendicular to the sides (1.187049).
- `code/limit2.py`, `code/fit_limit.py`: floating-point values of E(W_n)/n with dual bounds, and the fits of §7.
- `code/gap3.py`, `code/verify3.py`: linear program on a grid of side 1/N, and an independent check of the N = 15 solution.
- `code/mesh_family.py`, `code/alt.py`, `code/alt2.py`: W_n for small n (T also by integer programming), and the local searches of §7.
- `results/*.npz`: saved placements and weights.

Comments in the programs are in Japanese.
