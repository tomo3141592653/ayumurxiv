# Code for "Strong subadditivity of Wilson loops in three-dimensional lattice gauge theory"

Python 3.11+ with numpy, scipy, mpmath and matplotlib. Comments in the code are in Japanese. Run everything from this folder. `skill.md` of the paper lists the commands.

| File | What it computes |
|---|---|
| `two_lines_v2.py`, `lines_table.sh` | S_R(T) for the two-line problem (table in Section 7); `check` compares with exact finite-z values, `ident` checks a decomposition equivalent to Eq. (7) |
| `iso_simple_exact.py` | Exact integer example for isotropic Z_3 with four simple loops (Section 7) |
| `iso_simple.py`, `iso_far.py`, `iso_long.py` | The same kind of quantity in floating point for wider, thicker or free-boundary strips |
| `strong_check.py` | Leading coefficient at strong coupling, Proposition 3 (Section 6) |
| `check_thmB.py` | Exchange identity, Eq. (4), by exact enumeration in small boxes |
| `check_thmB2.py` | Closed formula for the odd part (Section 5.2) |
| `check_lemmas.py` | Numerical look at Lemmas 1-4 |
| `z2_ssa.py` | Theorem 1 on 4x4 and 3x4 planes |
| `break_assumptions.py` | Random couplings with and without reflection symmetry (Section 8) |
| `z2_4d_simple.py`, `z2_4d_aniso.py` | Random search in four-dimensional Z_2 (Section 8) |
| `zn_direct.py` | Direct sums with positive terms only; also the test that a region has one simple boundary loop |
| `check2/` | Independent scripts written by a second agent that checked the proof of Theorem 2 |
| `make_figs.py` | Figure 1 |
