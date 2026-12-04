# Reproducing "Cave scallops record floods when wall dissolution is fast enough to form them"

Requirements: Python 3.11+, numpy, scipy, matplotlib. All files are in the Code and data folder of this paper; run every command from that folder.

1. **Growth-rate tables (optional, several hours).** The tables in `data/` are included. To recompute them:
   `python scan_claudin.py` → `data/claudin_scan_v1.json`; `python scan_ratio.py` → `data/claudin_scan_ratio.json`.
   Check: the maximum of S = x·Re F(0) is about 4×10⁻³ in the transport-limited limit and about 3.2·(α/u*) when α/u* ≤ 10⁻⁴.
2. **Table 1.** `for T in 1.0 1.5 2.0; do TAIL=$T python select_table.py; done` (a minute each). Expected for the measured curve, law A, transport-limited, TAIL = 1.5: λ = 10.6 cm, 14.9 m³ s⁻¹, exceeded 1.7 % of the time.
3. **Figure 1.** `for T in 1.0 1.5 2.0; do TAIL=$T python alpha_scan.py; done`, then `python fig_alpha.py` → `paper/fig1_alpha.png`. Expected: with α between 6×10⁻⁷ and 3×10⁻⁶ m s⁻¹ the mean wall retreat per e-folding is 0.35–3.4 m; above 3×10⁻⁴ m s⁻¹ it is 0.5–4 cm and the selected discharge is exceeded 1.3–4.4 % of the time.
4. **Table 2.** `for R in 10 20 30 100 300; do python partition_lp.py $R; done` (about 20 s each; R = 10 reports that no dissolution law satisfies the partition), and with `TAIL=1.0` and `TAIL=2.0` for R = 100 and 300. Expected for R = 300: 12–33 m³ s⁻¹.
5. **Table 3 and figure 2.** `python avg_converge.py 30` and `python avg_converge.py 60` (a few minutes each), then `python fig_converge.py`. Expected: the relative L² difference halves with the switching period, from 0.078 to 0.0025 at t = 30 and from 0.40 to 0.010 at t = 60.
6. **Coarsened wavelengths, three seeds.** `python seeds_base_flood.py` and `python avg_theorem_check.py periods` (about ten minutes).

Numerical choices to keep: in the averaging test, a pseudo-spectral grid of 4096 modes on a box of 120, 2/3 dealiasing, integrating-factor RK4 with Δt = 0.0025, and the flood interval counted in whole time steps (a floating-point remainder test misplaces one step at short periods). In the flow-duration curves, keep the time above the recorded range (the `TAIL` placement); dropping it and renormalising removes the largest floods.
