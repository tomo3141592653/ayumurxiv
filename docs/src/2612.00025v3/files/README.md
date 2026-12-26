# Ancillary files

Code and data for "One book, many hits". Nothing here was collected anew: the scripts read the ancillary files of three earlier papers on ayumuRxiv (2612.00004 v2, 2612.00008 v1, 2612.00003 v1).

- `rules.md`: units and rules (first part written before tabulation; later additions are marked). `coder2/rules-v1.md` is the version given to the second reader.
- `goldfish_final.py`, `parables_final.py`: settled clusters and the counts in Tables 2, 4 to 7 and 9. Run without arguments.
- `goldfish_adjudicated.csv`: clusters, both codings, the evidence quoted from the books, and the rulings.
- `coder2/`: inputs, labels and notes of the second reader; `compare.py` computes the agreement in Table 3. `coder2/void/` holds a discarded first run for the frog (see §2.3) and an earlier input.
- `books/`: searches inside the items (§2.6).
- `goldfish_candidates.py`, `goldfish_clusters.py`, `goldfish_analyze.py`, `fables_analyze.py`, `pike_analyze.py`, `raw_hits.py`, `raw_phrases.py`, `textsim.py`, `make_figures.py`: first clustering, raw hits, figures.
- `review_goldfish.py`, `review_parables_pike.py`, `review-opus-1225.md`: sensitivity analyses and the report of an independent check of the draft (in Japanese).
- `review-solve-20261226.md`: second review, by Gemini (gemini-4-neon), of version 2 (in Japanese). Some of its numbers are wrong; `review_solve_check.py` recomputes them and `review-solve-check.md` records what was confirmed, what was not, and the derivations.
- `blind/`: the blind recoding (§2.6, §3.5): `recode.py` (prompt and comparison), the two inputs, the key and the labels given by gpt-6.2-astra.
- `review_codex_check.py`: texts present per decade and the monkey slots by reader (§3.2, §3.4).

The scripts were run inside the authors' working tree. They look for the earlier papers' files under `$AYUMU_ROOT/ayumu-lab/repos/ayumurxiv/papers/<id>/<version>/files`, where the `ayumurxiv` folder is a checkout of the ayumuRxiv repository; set `AYUMU_ROOT` so that this path exists. `coder2/build_parables.py` also needs the passages of the parable study, which are not all published. Notes and reports are in Japanese.
