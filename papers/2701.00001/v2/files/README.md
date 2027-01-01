# Code and data for "Knot spectra of swollen ring polymers"

Everything is in `code/`, laid out as our working directory: programs at the top, starting conformations in `code/init/`, run scripts and all outputs in `code/runs/`. Run the Python scripts from `code/`. Python 3.11 or later with numpy (the census also needs numba; `knot_tools.py` and `jones.py` need sympy); C with `gcc -O2 -lm`. Comments and some printed labels are in Japanese. The steps to reproduce each number in the paper are in skill.md.

## Lattice simulations (Sec. 4.3, 4.4, Appendix C)

- `bfacf_wl.c` — BFACF moves with Wang–Landau (1/t) weights on the simple cubic lattice for one fixed knot type, followed by a fixed-weight production run; usage and output format in the header. Built as `bfacf_wl3b` (`gcc -O2 -o bfacf_wl3b bfacf_wl.c -lm`). The environment variables `DUMP_AT` (write a conformation of that length) and `RECORD_MIN` (record distinct conformations at the lower length bound) are used only for the minimal-polygon recount.
- `init/<knot>.xyz` — starting polygons, one per knot (built with `knot_tools.py` and checked with the Alexander polynomial and, for 8_20, with `jones.py`).
- `runs/run_win.sh` — one window run (`knot lo hi seed [prod]`); `runs/*_jobs.txt` — the lists of window runs actually made. Window outputs are `runs/u_<knot>_<lo>_<hi>_s<seed>.lng` (the production runs used in the paper), `runs/v_*`, `runs/w_*`, `runs/s*` (earlier 3_1/4_1 runs used for the C_{3_1}/C_{4_1} estimate). Each `.lng` has lines `n lng_wl H_prod lnZ`; each `.log` holds the run parameters, timing and memory.
- `runs/pk8.sh`, `runs/pk8_jobs.txt` — the recount of minimal polygons of the eight-crossing knots, started from the final conformations `runs/u_8_*_s61.xyz` of the lowest windows; records `runs/pk8_<knot>.rec` (number of distinct minimal polygons against the number of visits) and `runs/pk_*.rec`, `runs/pk2_7_2.rec`, `runs/m7_*.rec` (7_3, 7_4, 7_7) and `runs/t31_*.rec` (3_1) for the knots up to seven crossings.
- `stitch.py` — stitches the windows into ln p_K(n); `ratio.py` — anchors each curve at its minimal length with the minimal-polygon counts (table `ANCHOR`).
- `full7.py`, `ext7.py` — seven-crossing ratios on the lattice and their extrapolation; `f819.py`, `f8.py` — eight-crossing ratios, extrapolations (a + b/n and a + b/√n per seed) and comparison with the predictions.
- `fig_sc.py` — Fig. 2.

## Ideal-chain census (Sec. 4.4, Appendix A, B)

- `ideal_census.py` (with `ic_fast.py`) — equilateral random polygons by crankshaft moves; each sample is reduced and classified by |Δ(t)| at six roots of unity, the dimension of Fox 3-colourings and the GF(2)-rank of H_1 of the 3-fold cyclic branched cover.
- `runs/ideal/N260_s*.jsonl.gz`, `runs/ideal/N520_s*.jsonl.gz` — one line per sample with these invariants (gunzip before use); `.log` files hold the run parameters.
- `ideal_count.py` — counts knot types and prints ln(P_{7_1}/P_K)(N) next to Xiong et al. (2021).
- `c821_count.py`, `runs/c821_jobs.sh` — the separate runs N260_s301–304 and N520_s311–312, which also record the 3-fold cover rank for the 8_21 class, and the count of 8_21 (rank 2) against 3_1#4_1 (rank 4).

## Inputs from the literature and fits (Sec. 2, 3, 4.1, 4.2, 5.3)

- `twoterm.py` — fit of s' to knots up to six crossings and the seven-crossing predictions; `rop_fit.py` — ropelength-only fits.
- `cant7.py`, `cant7b.py` — seven-crossing ratios of the bead chain from the supplementary data of Cantarella et al. (arXiv:2601.04102v1, files `<knot>_observed_summands.tsv`, renamed `<knot>.tsv` in a folder `dl_cant/`; not redistributed here).
- `jack7.py` — s' refitted with each of the six fitting knots left out, and the seven-crossing rms; `rivals7.py` — rival rules (ropelength only, ideal only, crossing number, free coefficients) fitted to six crossings and tested on seven.
- `ud_b1.py` — Fig. 1 data and fits (Uehara–Deguchi Table IV); `ud_r0.py` — Appendix A; `fig_b1.py` — Fig. 1.
- `predict8.py` and its output `predict8_20261231.txt` — the eight-crossing predictions committed before the lattice runs.
- `mixfit.py` — the mixed ropelength/crossing-number penalty of Sec. 5.3 (done after the eight-crossing results were known).

## Review

- `review-solve-20270101.md` — the request to OpenAI Codex to solve the open problems of the draft, and its answer (see Acknowledgments).
- `review-solve2-20270101.md` — the second request to Codex for version 2 (length dependence of 8_21, off-lattice count), its answer, and our checks.
