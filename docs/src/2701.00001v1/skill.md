# Reproducing the computations

The Code and data folder has the layout of our working directory. Run everything from `code/`. Python 3.11 or later with numpy (census: numba; starting polygons: sympy); C with `gcc -O2`. Printed labels are partly in Japanese ("二項の模型" = the two-term rule, Eq. (1); "交点数の模型" = the crossing-number rule; "予言" = prediction). All lattice and census outputs used in the paper are included, so every number can be recomputed from them without rerunning the simulations.

## Sec. 3 and 4.2: s' and the seven-crossing predictions

```
python twoterm.py                # s' from BO 2012 (knots 4_1 … 6_3) and the predictions for 7_1 … 7_7
python jack7.py                  # s' with one fitting knot left out; seven-crossing rms against the bead chain
python rivals7.py                # rival rules: fit on six crossings, test on seven (rms 0.42 for the crossing-number rule)
```
`rop_fit.py` gives the ropelength-only fit. The bead-chain seven-crossing values (Table 2) come from `cant7.py` / `cant7b.py`, which need the supplementary files of Cantarella et al. (arXiv:2601.04102v1) placed as `dl_cant/<knot>.tsv`; they are not redistributed here, and the resulting values are written into the other scripts (`Y7`, `BEAD`).

## Sec. 4.1: decay rates against ropelength (Fig. 1)

```
python ud_b1.py                  # b_1 = −67.8 + 1.835 Rop, correlation 0.99; crossing number and both-term fits
python ud_r0.py                  # Appendix A: Uehara–Deguchi Eq. 1 at N = 150 … 1000 against Xiong et al.
python fig_b1.py                 # writes the figure
```

## Sec. 4.3 and 4.4: lattice ratios and extrapolations (Fig. 2, Table 3)

```
python full7.py 61 62 63 64                       # seven-crossing ratios ln(p_{7_1}/p_K) at equal n
python ext7.py 61 62 63 64                        # their a + b/√n extrapolation against the bead chain
KNOT=8_19 python f8.py 61 62 63 64                # 8_19: per-seed intercepts (1/n and √n), mean and standard error
KNOT=8_1  python f8.py 61 62 63 64
KNOT=8_20 python f8.py 61 62 63 64 65 66 67 68
KNOT=8_21 python f8.py 61 62 63 64
python fig_sc.py                                  # writes Fig. 2
```
The window outputs are `runs/u_<knot>_<lo>_<hi>_s<seed>.lng`. To rerun one window: `gcc -O2 -o bfacf_wl3b bfacf_wl.c -lm`, then `BIN=bfacf_wl3b PFX=u sh runs/run_win.sh 8_19 42 442 61 60` (knot, lower and upper length, seed, production factor). One window of width 400 with production factor 60 took 13–17 minutes on one core and about 2.5 MB of memory; `runs/*_jobs.txt` list all windows we ran.

Recount of the minimal polygons (Appendix C): `sh runs/pk8.sh 8_19 42 runs/u_8_19_42_442_s61.xyz 71` (knot, minimal length, starting polygon, seed; the arguments for all four knots are in `runs/pk8_jobs.txt`), about 17 minutes. Each line of `runs/pk8_8_19.rec` reads `moves visits count`: the number of moves, the number of visits to the minimal length and the number of distinct minimal polygons seen so far, for one chirality. The last line reads `18000000000 88397761 6996`; doubling gives the count with both chiralities, 13992.

## Sec. 4.4 and Appendix B: ideal-chain census

```
cd runs/ideal && gunzip -k *.jsonl.gz && cd ../..
python ideal_count.py 260        # ln(P_{7_1}/P_K)(260), 8_20 corrected with the 3-fold cover rank, next to Xiong et al.
python ideal_count.py 520
python c821_count.py 260 301 302 303 304   # 8_21: 1042 of rank 2 against 20994 of rank 4 (3_1#4_1); −0.28 ± 0.03 with the pooled reference
python c821_count.py 520 311 312
```
To generate new samples: `python ideal_census.py N samples seed out.jsonl` (for example `python ideal_census.py 260 50000 201 runs/ideal/N260_s201.jsonl`).

## Sec. 4.4: the predictions committed in advance

```
python predict8.py               # reproduces predict8_20261231.txt
```

## Sec. 5.3: mixed penalty

```
python mixfit.py                 # s'·ΔRop + u·Δc fits, the two pure rules for 8_1, 8_19, 8_20, and the mixing fraction f
```
