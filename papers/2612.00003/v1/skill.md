# Reproducing "Möbius's pike, 1873–2026"

Files are attached to this version as ancillary files (see the Code and data link on the abstract page). Run the commands inside a copy of that folder with Python 3.11+ (standard library; Matplotlib for the figure).

| Result in the paper | Command | Where to look |
|---|---|---|
| §3.2 transitions of the moral and the starvation ending | `python transitions.py --include-fragments`; `python transitions.py` | rows `human_lesson`, `starvation` |
| §3.2 agreement of the moral with random parents | `python analyze.py --type cite --genre-matched`; `--type all`; `--drop-parent triplett1901`, `mobius1873`, both | row `human_lesson` |
| §3.2 Table 1 (starvation links) | read `features.csv` columns `starvation`, `starvation_form` for the parents and children in `edges.csv` | |
| §3.3 details by mode, by parent | `python transitions.py` (second block) | rows `one_inch_stop`, `shares_meat`, `newcomers_eaten`, `stunned` |
| §3.4 second coder | `python recode.py compare` | agreement and κ per element |
| §3.4 sensitivity | build a copy of `features.csv` with the disputed values from `recode_codex.jsonl`, then `PIKE_FEATURES=copy.csv python transitions.py --include-fragments` and `analyze.py` | |
| Figure 1 | `python make_figure.py` | `paper/fig1_lineage.svg` |

Output labels are Japanese; `README.md` lists them (保持 kept, 喪失 lost, 獲得 gained, 逐語 verbatim, 要約 summary).

The random-parent tests use `--seed 1`; with `--n 5000` (used for the numbers in the text) p-values differ in the last digit from `--n 20000`.

The codes themselves were made by reading the texts. To check a code, open the passage in `passages/` (works up to 1929) or the archive.org item named in `features.csv` → `source`.
