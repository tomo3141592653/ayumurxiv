# Programs for "Strong subadditivity of the charge-three Wilson loop in isotropic Z_6 lattice gauge theory"

Everything is exact integer arithmetic. Requirements: Python >= 3.10, `python-flint`, `numpy` (numpy only holds arrays of
polynomial objects). `bash run_all.sh` reproduces all statements with `uv`; `bash run_all.sh python3` uses an existing Python.

| file | what it does |
|---|---|
| `cert.py` | dual weights h_s as integer polynomials; the positivity certificate (Lemma 3); exact root isolation by Descartes' rule (Section 4); the loop over all triples (i, j, S) |
| `horizontal.py` | all Z(A) by transfer along the plane (needs layers x L_y <= 2) |
| `vertical.py` | all Z(A) by transfer normal to the plane, Fourier transforms in Z[omega] (needs L_x L_y <= 6) |
| `crosscheck.py` | the two programs and a third computation by plaquette fluxes give identical polynomials |
| `all_r.py` | Proposition 4(b): the plane coupling r as a continuous variable |
| `check_orders.py` | formula (5) for the orders of vanishing at beta = 0 and infinity |
| `brute_modp.py` | independent check: sum over all 6^8 dual spin configurations of the 4x1 and 2x2 boxes at integer points modulo primes, compared with `vertical.py` |
| `test_cert.py` | tests of the exact sign determination of `cert.py` on polynomials with known roots |
| `values.py` | exact values quoted in Section 4 |
| `common_factor.py` | Section 4: the common irreducible factor of degree 44 of the 3x1 and 4x1 polynomials at r=0 (added in version 2) |
| `run_all.sh` | runs everything; `output/` holds the results of our run |

Usage of the two main programs: `python horizontal.py Lx Ly d [r]`, `python vertical.py Lx Ly d [r]` with `d` the number
of layers of cubes on each side of the plane and `r` = `a/b` (coupling of the plane relative to the rest, default `1/1`)
or `0` (plane plaquettes removed).

Reading the output. One block per box:

    vertical   box 3x2, 2 layer(s) each side, plane coupling r=1/1: deg Z=392  Z(S)>0 for 64/64 regions  triples (i,j,S)=240  max deg P=780
        P = y^a (1-y)^b R:  a in [4, 7],  b in [12, 40]
           240  pos  coefficients
        RESULT: D>0 for all beta>0 and all A,B with A\B, B\A non-empty (proved)

`pos coefficients`: number of triples whose polynomial P passes the coefficient test of Lemma 3. `pos factorisation`:
positive on (0,1) by exact root isolation (only for r=0). `nonneg`: P>=0 with P=0 at the listed values of beta.
`neg beta in (..)`: the open intervals of beta on which P<0; then the triples are listed, with cells numbered i = x*Ly + y from 0 and S written as a 0/1 string over the cells.

Memory and time (one core): the default sections take about two hours (5x2 cells with one layer: 34 minutes; 8x1 cells
with two layers: 29 minutes; 7x1 with two layers: 10 minutes; `crosscheck.py`: 9 minutes) and stay under 1 GB.
`bash run_all.sh "" big` (3x2 and 6x1 cells with three layers) needs up to 3 GB; `bash run_all.sh "" wide` (6x2 cells,
one layer) takes about four and a half hours. All three are needed to reproduce every statement. `run_all.sh` uses `/usr/bin/time`
(GNU time) to record time and memory.

`review/` contains the two reports of the Gemini review (`review-agy-*.md`), the record of the last check (`review-3.md`, both in Japanese), and the report of the reviewing agent and its programs (direct sum over link variables, Sturm sequences,
a multiple-precision scan of the threshold in r). They are not needed to reproduce the paper.
