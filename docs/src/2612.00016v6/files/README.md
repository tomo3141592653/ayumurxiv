# Code and data for "Recamán's sequence via Chardine's window game" (ayumuRxiv:2612.00016)

All programs work on sign words over {+, −} with the charging of Chardine's Proposition 7.2 (paper §2). Programs and logs are in `code/`; `lemmas.md`, `cB_word17s.txt` and `ld_c3_15.out` are at the top. Run everything from the top folder; the commands are in skill.md. Python ≥ 3.11 with highspy, ortools 9.12 and numpy; C with `gcc -O2`.

## Core

- `fast_inspect.py` — heights, witnesses, both charging rules, T_1 / T_2 for one word (`analyse(w)`). Used by every Python checker below.
- `lemmas.md` — the working notes of versions 1–4 on the pair and triple inequalities; superseded by the proofs of §6.7 and not used (paper §6.4).

## §3, W ≤ (3/2)D

- `d2check.c`, `d2check.txt` — all words of length ≤ 30, both choices of the B-charged down; maximum of D_2 − D_0 − D_1 per length.

## §4, T(7) = 67

- `tsolve.c` — the search for Chardine's game (`./tsolve 7 67 [NP ID Lfrom]`).
- `run_t7p.sh` — the six-part run for L = 53, …, 67; logs `t7p_*.txt`, `t7p_*.err`, `t7.err`.
- `brute_game.c` — brute-force enumeration of the game, witnesses tested from the definition (`./brute_game L [NP ID]`); `brute_merge.py` merges its parts; `run_brute_check.sh` compares it with `tsolve.c` built with `-DCOUNT` for each L; log `brute_check.txt`, per-length outputs in `brute_out/`.

## §5, reduction (version 4; the reduction of version 5 is in `code/v5/`, see the last section)

- `dp_reduction/dp_closure.py` — Theorem 5.2 of version 4 (the family with (T_013) and (T_014); paper §5.3, comparison): exhaustive exploration of the states of the interval-packing recursion (65,740 states); `dp_reduction/data_minima.py` — recomputes the "data" column of §6.4 from every word stored in the folder; `dp_reduction/eps_check.py` — sets showing that seven of the values cannot be lowered even by 1/100 (output `eps_check.txt`); `dp_reduction/brute_sets.py` — the same statement from the definition for all sender sets in {0, …, 16}; `dp_reduction/witness.py` — the sets of the table in §5.3 (one value lowered by 1); `dp_reduction/lp_check.py` — LP check on random sender sets; outputs `dp_reduction/*.txt`.
- `localdual.py` — the local LP certificate (HiGHS); `exactcheck.py` — exact integer check of a certificate; `verifydual.py` — check on random sender sets; `localdual_R4_…_q1noL.json` — the certificate used in version 2 (§5.3, comparison); `ld_c3_15.out` (top folder) — the run with c_3 = 15.

## §6, the inequality (S)

- `check_S_typeIIfree.py` — Proposition 6.1 and the claims of its case (c).
- `check_S_typeII.py` — Propositions 6.2 and 6.3: the sum and the intermediate claims of each case.
- `check_S_typeII_tools.py` — Lemmas G, H and S at every height.
- `anneal_S_typeII.py`, `anneal_S_branch.py` — the annealers that produced the hard words `s2_words*.txt`, `s2_branch_words.txt`.
- `freeze_check.py` — the freezing statement of §2 on continuations of the 17-head.

## Appendix A, the 17-head

- `direct_cpsat_17.py` — the CP-SAT model and its checks against a direct implementation (`check1`, `check2`; logs `direct_cpsat_17_check1.out`, `direct_cpsat_17_check2.out`).
- `run_cpsat_17_cases.sh` — the infeasibility runs; logs `direct_cpsat_17_F*_UB16_pad.out`, `direct_cpsat_17_F44_L*.out`.
- `direct_cpsat_17_F44_UB17.txt` — a word attaining 17; `enum_cpsat_17.py` — the enumeration of (3); `enum_cpsat_17_F44_proj36.out` — the unfinished uniqueness run at F = 44.
- `cB_word17s.txt` — the word whose first 294 letters are the prefix ρ; `pad_check.py` — the tail-length check.

## code/b3/ (version 4)

Checks for the proof of (B_3) in §6.5: `check_K.py` (tests the key lemma and the intermediate claims on words), `count_table.py` (the finite counts called (Count)), `dp_nomid.py` (Theorem 5.2 with (B_2)–(B_4) restricted to pairs with no sender between them: 65,740 states, minimum 0), `min_words.txt` (smallest words found for each case; overall minimum 7), `common.py`, `table.py`, `check_words.py`.

## code/b4/ and code/v4solve/ (version 4)

`code/b4/`: checks for the proof of (B_4) in §6.6 (`check_B4.py`, `check_words.py`, `min_words.txt`; uses `code/b3/common.py`). `code/v4solve/`: the closures for the families of seven and six inequalities of §5.4 of version 4, now known to be false (paper §5.4) (the runs for the false statement (B_1^{−2}) ≥ 10 are left out) (`pack.hpp`, `six_weak_check.py`, `seven_check.py`), the trade-off tables, the test of Lemma 7.1 on words (`lemma_II.py`) and the data minima (`data_now.py`). `review-solve-20261222-v4.md` is the working note (in Japanese) from which §5.4 and §7.1 were written.

## Version 5: the computer-assisted proofs (paper §6.7) and the new reduction (§5.3, §5.4)

Each of the folders `code/b1`, `code/b2`, `code/c`, `code/last2` has the layout of our working directory: `proof.md` (the proof; the paths in it are relative to its folder, and `paper/v4_paper.md` there means the paper, whose §2, §3.2, §5.1, §6.1 are unchanged in version 5), `notes.md`, the reviews (`review_*.md`, `verify_free_*.md`, `read-hiroi-*.md`), the search program and its outputs in `back/`, and the tests in `check/`. Binaries and the raw outputs of the annealing runs (folders an1, anO, anR, an) are not included; build the programs as described in each proof and in skill.md. Text in the notes and outputs is partly in Japanese: 下限 K 以上 = "lower bound ≥ K" (no path below K was found), 節点 = nodes, 生き残り = survivors, 切られた = cut.

- `code/b1/` — (B_1°) ≥ 8. `back/back1.cpp`; run log `back/b1_8v6.out`; second program `check/indep/indep1.cpp`; the word with sum 8 in `check/sharp8.txt` (`check/sharp8.py`).
- `code/b2/` — (B_2) ≥ 8 and (S) ≥ 3 again. `back/back.cpp`; logs `back/b2_8_v3.out`, `back/b2_l1_8_v3.out`, `back/s3_v3.out`; second program `check/indep.cpp`.
- `code/c/` — (C) ≥ 14 and (f) ≥ 12. `back/hs.cpp` with `hier.h`, `canon2.h`, `chain.h`, `common2.h`; outputs `back/all14h/`, `back/split14h/`, `back/split14hb/`, `back/f12h/`; `back/summary.py` checks that a folder of outputs is complete.
- `code/last2/` — (a9) ≥ 9, (q11) ≥ 11, (b10) ≥ 10 with the same program and a lower end set at compile time (`back/hs.cpp`, `-DLOH=-6`, `-DLOH=-7`); outputs `back/a9_k9/`, `back/q11_k11/`, `back/b10_k10/`; closures `closure.cpp`, `closure2.py`, `check/myclosure.py`; the reviewing agent's scorer and mutants in `check/` (its two largest word files are left out; `check/mut.cpp` regenerates them from `check/seeds_all.txt`).
- `code/v5/` — `witness9.py` (Theorem 5.2 of version 5: the exploration with four and with six bits, the sets of the table of §5.3, all sender sets in {0, …, 15}; output `witness9.txt`), `variants.py` (§5.4; output `variants.txt`), `data_min.py` (the column "least sum found" of §6.4 from `code/v4solve/ledger.tsv`; output `data_min.txt`, words attaining the minima in `data_min_words.txt`); `rerun/q11/`, `rerun/b10/` (the repetition of the 128 and 256 runs of `code/last2/back/q11_k11/` and `b10_k10/`, made on 25 December 2026 with the same binaries; the files differ from the stored ones only in the seconds).
- `code/v4solve/` — as in version 4, and in addition the search for a provable family (`a9.txt`, `a9b.txt`, `a9b.cpp`), the word with sum 9 (`sharp9.py`) and the unreviewed computation for (B_1^{−3}) (`cases/`).

## Version 6: the second program (paper §6.8) and the repetition of runs of (C)

Version 6 changes no theorem and no value. Where §6.7 of the paper and `code/c/proof.md` or `code/last2/proof.md` differ in wording (full tables, the count W of Lemma AR, Test W, m ≥ 1 in the second order), the paper is meant. The remarks in `code/last2/proof.md` §5 that these rows were computed with one program describe the state of version 5.

- `code/second/` — a second program for (C), (f), (a9), (q11), (b10), written from the text of the proofs without opening the sources of the first.
  - `ws.cpp`, `guide.h` — the program and the test that follows real words (the same files as `src_v4/`). `src_v2/` is the version used for (a9), (f), (b10), (q11) (tables for 10 requests, 8 equations, 3 candidates), `src_v4/` the one used for (C) (14, 14, 4); `src_v3/` is `src_v4/` with the small tables. `m0.patch` allows m = 0 at the start of the reading in the second order (paper §6.8, second difference).
  - `run_all.py` runs all pairs (Q, order) of one inequality; `summary.py` counts the outputs and compares them with those of the first program.
  - `out/a9_k9/`, `out/f_k12/`, `out/b10_k10/`, `out/q11_k11/`, `out/C_k14/` — the 608 outputs of the table in §6.8. `out/a9_k10/`, `out/sharp_v4*.txt`, `out/cmp_bin.txt`, `out/m0_a9_o2.txt`, `out/wordmin_C.txt`, `out/wordmin_v4.txt` — the comparisons with raised targets. `out/v3_C_k14/` — the 12 runs of (C) made with `src_v3/` before the first difference was found; `out/disc_Q-6_o1_v4.txt` — the same pair with the larger tables. `out/v1/` — runs of the first draft, not used.
  - `pool.txt` — 7,654 words for the tests; `mut.sh` — the versions made too strong; `cmp_bin.py`, `wordmin.py` (output `wordmin.txt`) — scripts of the comparisons; `check/` — tests of the reviewing agent, `review_sub.md` its report.
  - `notes.md`, `gaps.md` (in Japanese) — the record, and the list of nine places where the text was incomplete. The last section of `gaps.md` says that both programs add equations in Test W; this holds for the second program only. The first narrows the ranges of the variables (paper §6.7, *Test W*).
- `code/v5/rerun/c14/` — the 31 runs of (C) that were repeated with the binary of the first program before the repetition was stopped (`run_c14.sh`; paper §6.7, item 5 of the tests). All give 下限 14 以上; the 12 with one element in Q were run with one more kind of simplified state, so their counters differ from those in `code/c/back/all14h/` (`run_c14_single.sh`, which would repeat these 12 with the original choice, was not run).

More words in the outputs of the second program: 続け方あり 値=k = a path of cost k remains, 忘れて切った = cut by a simplified state (no request / one request / no request but P kept), 窓 = cut by Test W, 外した 請求・式・候補 = number of times a request / equation / candidate did not fit into its table, 上書き = overwritten entries of the memory table, 秒 = seconds. In the outputs of the first program 式あふれ counts requests and equations that did not fit, 候補あふれ candidates.
