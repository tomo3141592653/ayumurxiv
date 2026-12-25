# Reproducing "The goldfish's nine seconds and three seconds"

Files are attached to this version as ancillary files. Python 3.11+ (standard library; Matplotlib for the figure).

| Item | File | Notes |
|---|---|---|
| Full-text search of the Internet Archive (14 query forms) | `ia_search.py` → `ia-hits.jsonl.gz` | about 4,700 hits as of 1–2 December 2026; the archive's index changes, so a rerun may differ |
| 142 fragments with a number of seconds | `seconds_candidates.csv` | extracted from the hits by pattern (goldfish + memory/attention word + a number of seconds nearby; digits and English number words only); the extraction was done once, interactively, and is not saved as a script; this file is its output |
| Second model's coding of wording | `code_stance.py` (`run`) → `stance_codex.jsonl` | needs the `codex` CLI; the model sees only the fragment text |
| Blind re-coding of 30 fragments | `kappa_sample.txt` (item numbers, seed 7), `mine_kappa.csv` (author's labels) | agreement 26/30; κ = 0.81 (computed from the two label sets) |
| Hand-read claims (18 rows) | `claims.csv` | author's readings of longer texts; used for Table 1 and §3.2 |
| Figure 1 | `make_figure.py` | writes `fig1_stance.png` from the two files above |
| Laboratory notebook | `lit.md` | in Japanese; every finding with the date it was made; primary-text URLs (Wayback copies of the BBC article, the Statistic Brain table and the Microsoft report) are here |

The BBC article, the Wall Street Journal article and the Microsoft report are copyrighted and not attached; use the Wayback URLs in `lit.md`. Item years are the archive's metadata years; see §2 and §5 of the paper for the cases found wrong.
