# Code for the paper on the Z_4 and Z_2 x Z_2 lattice gauge theories on periodic lattices

Python 3.11+ with numpy (matplotlib for the figure). `bash run_all.sh` runs everything and writes `output/` (about 8 minutes, 4 cores, under 1 GB). `bash run_all.sh python3 long` also enumerates the box with 3x3 cells (about an hour). The files in `output/` are those of the run used for the paper.

| File | What it computes | Where |
|---|---|---|
| `lat.py` | Plaquettes and their boundaries on open and periodic cubical lattices; the test for a lift (linear algebra over GF(2)); the set S of Theorem 1 | Section 2 |
| `torus_tube.py` | Lemma 2 (normals across a link); the closed path of the proof on 125 periodic lattices; S has no lift; its area; controls; four-dimensional lattices | Theorem 1 |
| `torus_enum.py` | All closed sets of a small periodic lattice: how many have no lift, by area, and their homology class | Theorem 2, table, Appendix |
| `torus_exact.py` | Exact generating functions of Z4 and (Z2)^2 on a periodic lattice by direct summation over all chains | Theorems 1 and 2 |
| `transfer_222.py` | The ratio on the periodic 2x2x2 lattice by a different method: sum over the link variables, as a transfer in the third direction | Theorem 1 |
| `torus_bound.py` | The bound of Theorem 2(c) | Theorem 2 |
| `torus_two_couplings.py` | The action with two couplings on the periodic 2x2x2 lattice | Remark (ii) |
| `box.py` | A box around a plane: cubes, plaquettes, the cut of Theorem 3, the condition on holes | Section 5 |
| `sandwich_sets.py` | All sets S = A + boundary(Q) for each region A: those without a lift, and those that avoid the cut; with `hole`, only the example with a hole | Theorem 3 |
| `sandwich_tau.py` | The explicit lift tau of the proof, for every pair (A,Q) | Theorem 3 |
| `sandwich_num.py` | The four Wilson loops of Theorem 3 by summation over the dual spins | Theorem 3, table |
| `extra_checks.py` | The smaller set of Section 4 on 125 lattices; Proposition 4 (surface loops, single plaquettes); C* boundary conditions on the 2x2 lattice by direct summation | Sections 3–5 |
| `review/` | Programs written by the reviewing agent, with their outputs: `amin.c` (closed sets by class, smallest area without a lift), `check.py` (among others the chain of inequalities of Theorem 5), `torus_loop.py` (one-plaquette loops on the periodic 2x2x2 lattice). Not run by `run_all.sh` | Sections 4–6 |
| `make_fig.py` | Figure 1 (writes to `../figs/`) | |

Expected: `torus_tube.txt` reports no failures and `False` (no lift) for all lattices listed; `torus_enum_222.txt` 84 sets of area 12; `torus_exact_222.txt` first difference 168 t^12, `torus_exact_223.txt` 144 t^14; all `sandwich_sets_*.txt` end with a total of 0; all `sandwich_tau_*.txt` report 0 failures; all `sandwich_num_*.txt` end with "order holds in all cases: True"; `hole.txt` reports `lift False`.
`transfer_222.txt` gives 0.998169216080 at t=0.5, as `torus_exact_222.txt`. `extra_checks.txt` reports no failures and, in part 4, 1+t^8 against (1+t^4)^2 with C* boundary conditions.

`review/review-agy-20261227.md` and `review/review-agy-20261227-2.md` are the two reports of the last reviewer (a different model, in Japanese) on the draft before submission.

## Version 2 (`v2/`)

Run from this folder. Each takes seconds except `four_d_min.py` (about ten minutes, under 200 MB).

| File | What it computes | Where |
|---|---|---|
| `v2/twisted_ising.py 2 2 2` | Formula (6): I_b and J_h by summing Ising spins on the dual lattice and its double covers, compared with the twisted Z4 clock models summed directly, and the ratio Z4/(Z2)^2 | Proposition 7 |
| `v2/euler_and_4d.py .` | Euler characteristic of the set of Theorem 1 on seven lattices; the 24-plaquette set in Z^4 (closed, 48 links each in two plaquettes, no lift) | Remark (i), Section 6 |
| `v2/four_d_min.py . 4` | All closed sets with at most 22 plaquettes in the 4D box [0,1]x[0,2]x[0,2]x[0,2] whose cuts in the last direction have at least four links: all have a lift | Section 6 |

The outputs are the `.txt` files next to them.
