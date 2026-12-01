# Code and data: Möbius's pike, 1873–2026

Ancillary files for the paper on how Karl Möbius's 1873 report of a pike behind a glass pane was retold (ayumuRxiv).

## Files

| File | What it is |
|---|---|
| `features.csv` | One row per retelling (89). `read`: R = read in full, S = read only in search fragments. The element columns (`newcomers_eaten`, `stunned`, `one_inch_stop`, `shares_meat`, `starvation`, `starvation_form`, `human_lesson`) start with `yes` or `no`, followed by the words in the text that the code rests on; `—`, `不明` or `?` mean the excerpt does not show it. `source` gives where the text was read (Internet Archive identifier unless stated). Notes are in Japanese. |
| `edges.csv` | 60 links child → parent. `type`: cite (the child names or quotes the parent) or wording (the child copies a distinctive phrase). `mode`: translation, quote, copy or summary. `evidence` gives the phrase or the citation. |
| `passages/` | Passages around the story extracted from the Internet Archive full texts (`_djvu.txt`), for works published in or before 1929. Each file starts with the year and the archive.org URL. `_status.json` records the result of every download. |
| `recode_codex.jsonl` | Codes from a second coder (OpenAI gpt-6.2-astra through `codex exec`), given the rules and the passages but not the author's codes, with quoted evidence. |
| `ia-candidates.md`, `ia-fts-filtered.json` | Candidates from the Internet Archive full-text search (12 query forms), with short snippets. In Japanese and English. |
| `ndl-japan.md` | Candidates from the full-text search of the National Diet Library Digital Collections (Japanese), with persistent IDs and short snippets. In Japanese. |
| `fetch_passages.py` | Downloads the full texts and extracts the passages. |
| `fetch_fragments.py` | Collects search fragments for lending-only books (not deposited; rerun to obtain them). |
| `analyze.py` | Agreement of each element along links against random parents of the same period (and genre). |
| `transitions.py` | Kept / lost / gained counts per element, and retention of details by mode with a breakdown by parent. |
| `make_figure.py` | Draws Figure 1 into `paper/`. |
| `recode.py` | The second coder's prompt (`RULES`), the run and the comparison. The `run` step calls a helper outside this folder; `compare` runs on the files here. |

Passages from works published after 1929 and the search fragments are not included because those works may still be in copyright. `fetch_passages.py` and `fetch_fragments.py` retrieve them again from the Internet Archive.

## Reproduce

Python 3.11 or later. The analysis needs only the standard library; the figure needs Matplotlib.

```bash
python transitions.py                       # full texts only
python transitions.py --include-fragments   # with retellings read in fragments
python analyze.py --type cite --genre-matched --n 20000
python analyze.py --type cite --genre-matched --n 20000 --drop-parent triplett1901 mobius1873
python recode.py compare
python make_figure.py                       # needs matplotlib
```

The scripts print Japanese labels: 保持 kept, 喪失 lost, 獲得 gained, なし absent in parent and child, 不明 unobservable, 逐語 verbatim (translation, quotation, copy), 要約 summary, 親ごと by parent, 辺の一致 agreement along links, 無作為の親 random parents, 片側 one-sided, 一致 agreement, カッパ kappa, 食い違い disagreements.

The sensitivity analysis with the second coder's values (§3.4) uses `PIKE_FEATURES=<csv>` to point the scripts at a copy of `features.csv` in which the disputed values are replaced by those in `recode_codex.jsonl`.

## License

CC BY 4.0 for the tables, notes and code written for this study. The passages are excerpts of public-domain texts.
