# Files for "How strong must the plane be?"

Python 3 with numpy, scipy and mpmath; the small-box scripts also need python-flint.
`asym.py`, `col.py` and `exact.py` are copied unchanged from ayumuRxiv:2612.00028v3 (transfer-matrix modules);
`smallbox/vertical.py`, `smallbox/all_r.py` and `smallbox/cert.py` from ayumuRxiv:2612.00034v2.
Set `DEP=d` (number of layers of cubes on each side of the plane) in the environment.

## Certified violations (Table 1, Theorem 1)

`strip_exact.py` — exact column transfer matrix in integers.
`DEP=d BITS=B python strip_exact.py 6 3 w m ℓ G_L+b_L G_R+b_R z z_Π` (end shapes as in Appendix A of the paper; `BITS=0` = no truncation, exact rational D').
With `BITS>0` each truncation adds a power of two ≥ 1/v_min to ε in exact rational arithmetic; a truncated column weight adds its error each time it is used; the sign is certified when |D'| > 8ε and ε < 1/4. `NOCACHE=1` recomputes column weights (less memory).

| file | (w,d) | command |
|---|---|---|
| strip_exact_w1_d1.log | (1,1) | `DEP=1 BITS=0 … 6 3 1 1 8 001+1 011+2 14/25 269/270` (and the 7×1 example `… 1 001+2 110+0 43/100 4999/5000`) |
| strip_exact_w1_d2.log | (1,2) | `DEP=2 BITS=1200 … 6 3 1 1 330 001+1 011+2 2/7 8823/10000` |
| strip_exact_w1_d3.log | (1,3) | `DEP=3 BITS=3000 … 6 3 1 1 330 000+0 101+1 13/40 59/70` |
| strip_exact_w1_d4.log | (1,4) | `NOCACHE=1 DEP=4 BITS=400 … 6 3 1 1 120 000+0 011+2 1/3 427/500` (54 min, 1.5 GB) |
| strip_exact_w2_d1.log | (2,1) | `DEP=1 BITS=3000 … 6 3 2 3 600 01111111+7 10001011+5 3/10 313/500` |
| strip_exact_w2_d2.log | (2,2) | `NOCACHE=1 DEP=2 BITS=400 … 6 3 2 3 60 00000000+1 10111111+6 3/11 31/53` (34 min, 1.5 GB) |

## Floating-point search and mechanism (Sections 3.3, 4.3; not part of any proof)

- `scan_finite.py` — finite-length screen: sums the first eigenmodes for all pairs of end steps.
- `rstar_fine.py` — `DEP=d python rstar_fine.py w k β lo hi n` : the threshold estimate of Section 3.3 bisected at one β; `rstar_fine.log` has the values of Table 1.
- `rstar_w1_d1.log` — threshold estimate for one layer, width one (bisection from r=0.0005, criterion of Section 3.3).
- `excite.py` — `DEP=d python excite.py w β r1,r2,…` : P3 (probability that the dual spins across the plane differ by 3) for the leading eigenvectors.
- `rho_table.py` — `DEP=d python rho_table.py β r1,r2,… k w` : ρ1, ρ2 for all end shapes of k columns and the increments of every one-cell step. Outputs `rho_w*_d*.log` (`rho_w1_d2_more.log`: r = 0.095, 0.11, 0.12; `rho_w1_d1.log`: the 7×1 point).
- `outer_flip.py` — bisection in r for the sign change of the outermost-cell increment at (2,2); output `outer_flip_w2_d2.log`.

## Small boxes (Section 4.2)

`smallbox/rstar.py Lx Ly D` brackets r_* for a box by real-root isolation of the integer polynomials P_{i,j,S} in z and z_Π; `rstar_refine.py` refines a bracket, `rstar_upper.py` and `rstar_point.py` are its helpers. Logs: `rstar_4x1_d1.log`, `rstar_4x1_d2.log` (last line REFINED: the bracket quoted in the paper).
