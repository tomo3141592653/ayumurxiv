# Reproducing the main results

All paths are relative to `files/`. Python 3.11+ with numpy and scipy; no optimizer is called in steps 1 and 2.

1. Lower bound: `cd code && python certify_lower.py --check ../results/w512.npz`. Expected: `T/E ≥ 1.168341922` (integer arithmetic; uses T(W_n) = 2n).
2. Upper bound: `python verify_tilt.py ../results/t20.npz`. Expected: the integer comparison `c² ≤ (1170751/1000000)²` is `True`. The other rows of the table: `t8c.npz`, `t12.npz`, `t14c.npz`, `t18.npz`.
3. Lean: copy `lean/TriwayMesh.lean` and `lean/Sandwich.lean` into a project that depends on Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e` (Lean `v4.37.0-rc2`). Compile `TriwayMesh.lean` first (`lake env lean -o TriwayMesh.olean TriwayMesh.lean`), then `lake env lean Sandwich.lean` with the directory of the `.olean` on `LEAN_PATH`. The last lines print the axioms used: propext, Classical.choice, Quot.sound.
4. Recomputing the certificates (floating-point optimization, then step 1 or 2): `python certify_lower.py 512 w.npz` (6 min); `python tilt.py 20 1:1,1:2,1:3 1:1,4:3,3:2,2:1 t.npz 7000` (20 min, 6 GB of memory).
5. Sampling test of the random partitions: `python tilt_mc.py ../results/t12.npz <trials> <length>`.
6. Limit of the meshes (§7): `python certify_limit.py ../results/w512.npz` (30 s). Expected: `1.168452588 ≤ γ_∞ = 2/e* ≤ 1.168484996` (rational arithmetic; the program also asserts the lower end).
7. More terminals (§9): `python k_terminals.py` (needs sympy; 20 s). Expected: `E=22/3 T/E=27/22` for k = 4, and `W_3^(4): T = 18` with `T/E ≥ 1.229015752`.
