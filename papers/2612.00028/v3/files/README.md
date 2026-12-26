# Code for the paper on strong subadditivity of Z_N Wilson loops by charge

Python 3.11+ with numpy, scipy, mpmath (matplotlib for the figure). Some comments are in Japanese. `bash run_all.sh` runs everything and writes `output/` (about 6 minutes). The outputs in `output/` are those of the run used for the paper. `search_small.py` stops after a fixed time, so its 2x3 value (some violation, about -0.05) changes from run to run. In `output/z6_iso_long.txt` the values agree between runs, but the d and the end shapes printed for the minimum can differ where several configurations tie to rounding.

| File | What it computes | Where |
|---|---|---|
| `walk_example.py` | The 2x3 example: limit and finite couplings for all (N,q); with `exact`, rational arithmetic for Z_4, and the action with a cos(2F) term | Theorem 2, Section 4.4, Proposition 4 |
| `moebius.py` | Charge 1 in Z_4 against Z_2 at beta/2 in the 2x2x2 box; sets S without a lift | Section 3 |
| `closed_4d.py` | A closed set of 24 plaquettes in four dimensions without a lift; direct sums over link variables | Section 3 |
| `lift_check.py` | Which closed sets have a lift, in boxes and tori of dimension 3 and 4 (exhaustive or 4000 random samples) | Section 3 |
| `torus_count.py` | Exact generating functions and one-plaquette loops on the periodic 2x2x2 lattice (charge 2; charge 1 is quoted in the companion paper on periodic lattices) | Section 3 |
| `iso_z4.py`, `iso_z6.py` | Isotropic Z_4 and Z_6 on a strip, integer arithmetic | Section 5 |
| `exact.py` | Strips with free boundary in integer arithmetic: isotropic Z_4 on 44x2 cells, Z_6 charge 3 with a weakened plane on 46x2 cells (`output/narrow_exact.txt`; the regions are drawn in the output) | Section 5 |
| `asym.py`, `long.py`, `asym2.py` | Transfer matrix of a strip: increments of rho_1, all separations d with several eigenvectors, and seams between two patterns (`output/z6_iso_long.txt`, `output/z6_iso_seam.txt`). The d printed by `long.py` is the number of middle columns minus one | Section 5 |
| `certify_long.py` | Integer check of the sign of the smallest values reported by `long.py`: width two (`output/z6_certify_ly2.txt`), width three (`output_wide/certify_ly3_*.txt`, three parts of a few minutes each) | Section 5 |
| `strong_coupling.py` | Leading strong-coupling coefficient for every charge against the formula of Proposition 7 (`output/strong_coupling.txt`) | Appendix B |
| `weak_coupling.py` | Leading weak-coupling coefficient for fixed regions against the formula of Proposition 8 (`output/weak_coupling.txt`); with `plane`, the plaquettes in the plane have coupling r*beta, r=1/3 and 2 (`output/weak_coupling_plane.txt`) | Appendix B |
| `negative_ratio.py` | Charge 2 in Z_4 with gamma/beta<0 on 3x2 cells at strong coupling (`output/negative_ratio.txt`) | Proposition 9 |
| `closed_min_3d.py` | Smallest spanning sets without a lift on the infinite lattice Z^3 for the loops around one, two and three plaquettes (`output/closed_min_3d.txt`) | Section 3 |
| `closed_min_4d.cpp` | C++17. All closed sets of area at most 24 with all cuts at least six in a four-dimensional box, those without a lift, and the plaquettes p of the second kind (`output/closed_min_4d.txt`) | Section 3 |
| `charge2_4d.py` | Numerators and denominators for charge two with couplings only on S and p, exact polynomials in t (`output/charge2_4d.txt`) | Section 3 |
| `rstar2.py` | Threshold r* for the weakened plane, by bisection (`output/z6_rstar.txt`) | Section 5 |
| `col.py` | All regions on small planes, Z_6 charge 3 (`output/z6_iso_all.txt`) | Section 5 |
| `fkg_check.py` | Lattice condition for the folded weight (`output/fkg.txt`) | Section 5 |
| `potts_z4.py` | Isotropic Z_4 with a cos(2F) term, up to the four-state Potts action (rho = w(2)/w(1); rho=99/100 is the example with gamma/beta=0.4938), same strip | Section 5 |
| `strip.py`, `iso_strip.py` | Isotropic 1xL strips, q=N/2, all regions (floating point) | Section 5 |
| `three.py` | Three cells in a row | Appendix A |
| `search_small.py` | Search for violations in Z_4 on small planes | Section 4.4 |
| `brute.py`, `charge_ssa.py` | Cross-check of the dual sums against direct sums, also over link variables | |
| `make_figs.py` | Figure 1 (writes to `../figs/`) | |

`output_wide/` holds the outputs of a longer run that `run_all.sh` does not repeat (width four, and width two with two layers of cubes; 6^8 states, under 1 GB each, run one at a time):

```
for m in 15 7 3 6 5 9; do python long.py 6 3 4 $m 1 1 16 1.4,2,2.6,3.2,4; done          # iso_ly4.txt
for m in 3 1 0; do DEP=2 python long.py 6 3 2 $m 2 1 16 1.4,2,2.6,3.2,4; done            # iso_ly2d2.txt
python rstar2.py 6 3 4 -1 1 2.2,2.6,3,3.5,4,4.5,5.2                                      # rstar_ly4.txt
DEP=2 python rstar2.py 6 3 2 -1 2 2.2,2.6,3,3.5                                          # rstar_ly2d2.txt
for p in 0 1 2; do python certify_long.py 3 $p 3 > output_wide/certify_ly3_$p.txt; done   # reads output/z6_iso_long.txt; about 130 MB
```
