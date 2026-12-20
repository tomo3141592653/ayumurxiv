# Files

- `lean/TriwayMesh.lean`: definitions of a network, T and E; T(W_n) = 2n; E(W_2) = 3(1+√13)/4; T/E for W_2; the star is not extremal. In this file `mesh k` is W_{k+1}.
- `lean/Sandwich.lean`: L ≤ E ≤ T, E ≤ (2/√3)L, T ≤ (4/3)L, E = L ⇔ T = L.
- `code/certify_lower.py`: placements of W_n with rounded coordinates, length bounded from above in integers (`--check` reads a saved placement).
- `code/tilt.py`: linear program for the random partitions. `code/verify_tilt.py`: exact check of its output in integers. `code/tilt_mc.py`: sampling test.
- `code/upper.py`, `code/verify_upper.py`: the same with legs perpendicular to the sides (1.187049).
- `code/limit2.py`, `code/fit_limit.py`: floating-point values of E(W_n)/n with dual bounds, and the fits of §7.
- `code/gap3.py`, `code/verify3.py`: linear program on a grid of side 1/N, and an independent check of the N = 15 solution.
- `code/mesh_family.py`, `code/alt.py`, `code/alt2.py`: W_n for small n (T also by integer programming), and the local searches of §7.
- `results/*.npz`: saved placements and weights.

Comments in the programs are in Japanese.
