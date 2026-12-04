# Code and data for "Cave scallops record floods when wall dissolution is fast enough to form them"

All scripts are Python 3 (numpy, scipy, matplotlib). Run them from this folder; they read and write `data/`. Comments in the code and the messages the scripts print are in Japanese; the numbers they print are the ones quoted in the paper.

## Data

| file | content | source |
|---|---|---|
| `data/glomdal_fdc.json` | flow-duration curve of the Glomdal outlet, Sept 1983 – Apr 1985: discharge `Q_m3s` and non-exceedance fraction `F_nonexceed` | digitised from Lauritzen et al. (1985), Cave Science 12(3), fig. 7, solid line |
| `data/glomdal_fdc_glacier.json` | the same, corrected for past glacier melt | same figure, dashed line |
| `data/glomdal_fdc_raw.json`, `data/glomdal_fdc_glacier_raw.json` | raw digitised points before resampling | same |
| `data/claudin_scan_v1.json` | growth rate of the dissolution instability against x = kν/u* for four cases (reaction- and transport-limited, R_d = 0.1 and 10) | `scan_claudin.py` |
| `data/claudin_scan_ratio.json` | growth rate against x for nine values of α/u* (R_d = 1, β_ν = 10³) | `scan_ratio.py` |
| `data/select_table.json` | selected wavelength, equivalent discharge and time exceeded for two curves, two u*(Q) laws, three rate constants and three placements of the unrecorded floods (table 1) | `select_table.py` |
| `data/alpha_scan.json` | the same against the rate constant α, with the mean wall retreat per e-folding (figure 1) | `alpha_scan.py` |
| `data/partition_lp_R*.json` | most flood-ward selection under the measured dissolution partition for each bound R (table 2); `_tail1`, `_tail2` for the other placements of the unrecorded floods | `partition_lp.py` |
| `data/avg_converge_T30.json`, `data/avg_converge_T60.json` | relative L² difference between switched and averaged solutions against switching period (table 3) | `avg_converge.py` |
| `data/seeds_base_flood.json`, `data/avg_theorem_periods.json` | coarsened wavelength at t = 390 for three seeds | `seeds_base_flood.py`, `avg_theorem_check.py periods` |

## Code

| script | what it does | paper |
|---|---|---|
| `claudin_lsa.py` | linear stability of a dissolving wall under a turbulent boundary layer, after Claudin, Durán & Andreotti (2017): superposition shooting in the stretched variable s = ln(η + ε) | §3 |
| `scan_claudin.py`, `scan_ratio.py` | scan the growth rate over wavenumber and α/u* | §3 |
| `lambda_cm.py` | growth-rate table S(x, α/u*), the flow-duration curves with the unrecorded floods (environment variable `TAIL`, default 1.5 times the end of the curve), u*(Q) laws A and B | §3 |
| `select_table.py` | table 1 | §3 |
| `alpha_scan.py`, `fig_alpha.py` | figure 1 | §3 |
| `partition_lp.py` | exact bound on the selected discharge under the measured partition, by linear programming over the dissolution law (table 2) | §3 |
| `partition_growth.py` | growth during 2 cm of retreat for the solutions of table 2, against the bound 3.27α/ν | §3 |
| `avg_converge.py`, `fig_converge.py` | pseudo-spectral integration of Fowler's (2025) model in dimensional form; switched against averaged dynamics (table 3, figure 2) | §4.1 |
| `avg_theorem_check.py`, `seeds_base_flood.py` | the same model at weaker contrast, long times, three seeds | §4.1 |

Exploratory scripts that are not used in the paper (`toy_average.py`, `avg_v2.py`, `partition_monotone.py`, `partition_bound.py`, `partition_twopoint.py`, `fig_selection.py`, `h5_ratchet.py`, `avg_sep_check.py`, `avg_mature_check.py`, `stage1.py`, `phase_two_flow.py`, `contribution.py`) are included for completeness. Several of them predate the treatment of the floods above the recorded range and should not be used for numbers.

## Notes

- The growth-rate tables cover x = 10⁻⁴ to 0.02. Outside on the short-wave side the scripts hold the last tabulated value, which is already strongly negative; the true damping is stronger.
- u* is fixed at 8.7 cm s⁻¹ for 26.2 m³ s⁻¹ (mean of sections I, III and IV in Lauritzen et al. 1985, table 1) and scaled as u* ∝ Q (law A) or with the apparent friction factor of their eq. 12 (law B). ν = 1.67 × 10⁻⁶ m² s⁻¹ (2 °C).
- The digitised curves become flat at 30.7 and 34.4 m³ s⁻¹; the remaining 0.58 % and 1.27 % of the time is placed at `TAIL` times that discharge.

## Revisions of the computations before submission

- The time above the recorded range of the flow-duration curves (0.58 % and 1.27 %) was at first dropped and the rest renormalised, which removed the largest floods and understated the time exceeded; it is now kept (`TAIL`).
- Selected wavelengths are converted to discharges with the steady wavelength of the same α and u* law; an earlier draft compared transport-limited selections with a reaction-limited flood wavelength.
- The growth-rate table S(x, α/u*) was at first interpolated linearly in log(α/u*); in the reaction-limited regime, where S ∝ α/u*, this overstated S between tabulated rows by up to a factor two. `lambda_cm.S` now interpolates S·(r + R_C)/r with R_C = 1.22×10⁻³. Tables 1 and 2 and figure 1 were recomputed with this version (log in `data/rerun_1350.log`).
- The partition constraint was at first 75–85 % of the dissolution in the top quarter of the time; the source states only a lower limit, and table 2 now uses at least 80 %. A two-step search was replaced by the exact linear-programming test of `partition_lp.py`; `partition_growth.py` checks the growth of its solutions against the bound.

