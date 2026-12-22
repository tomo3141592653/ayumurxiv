# Code and data for "Recamán's sequence via Chardine's window game" (ayumuRxiv:2612.00016)

All programs work on sign words over {+, −} with the charging of Chardine's Proposition 7.2 (paper §2). Programs and logs are in `code/`; `lemmas.md`, `cB_word17s.txt` and `ld_c3_15.out` are at the top. Run everything from the top folder; the commands are in skill.md. Python ≥ 3.11 with highspy, ortools 9.12 and numpy; C with `gcc -O2`.

## Core

- `fast_inspect.py` — heights, witnesses, both charging rules, T_1 / T_2 for one word (`analyse(w)`). Used by every Python checker below.
- `lemmas.md` — the working notes. The paper cites them for the pair and triple inequalities, which it does not claim (paper §6.4).

## §3, W ≤ (3/2)D

- `d2check.c`, `d2check.txt` — all words of length ≤ 30, both choices of the B-charged down; maximum of D_2 − D_0 − D_1 per length.

## §4, T(7) = 67

- `tsolve.c` — the search for Chardine's game (`./tsolve 7 67 [NP ID Lfrom]`).
- `run_t7p.sh` — the six-part run for L = 53, …, 67; logs `t7p_*.txt`, `t7p_*.err`, `t7.err`.
- `brute_game.c` — brute-force enumeration of the game, witnesses tested from the definition (`./brute_game L [NP ID]`); `brute_merge.py` merges its parts; `run_brute_check.sh` compares it with `tsolve.c` built with `-DCOUNT` for each L; log `brute_check.txt`, per-length outputs in `brute_out/`.

## §5, reduction

- `dp_reduction/dp_closure.py` — Theorem 5.2: exhaustive exploration of the states of the interval-packing recursion (65,740 states); `dp_reduction/data_minima.py` — recomputes the "data" column of §6.4 from every word stored in the folder; `dp_reduction/eps_check.py` — sets showing that seven of the values cannot be lowered even by 1/100 (output `eps_check.txt`); `dp_reduction/brute_sets.py` — the same statement from the definition for all sender sets in {0, …, 16}; `dp_reduction/witness.py` — the sets of the table in §5.3 (one value lowered by 1); `dp_reduction/lp_check.py` — LP check on random sender sets; outputs `dp_reduction/*.txt`.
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

`code/b4/`: checks for the proof of (B_4) in §6.6 (`check_B4.py`, `check_words.py`, `min_words.txt`; uses `code/b3/common.py`). `code/v4solve/`: the closures for the families of seven and six inequalities of §5.4 (`pack.hpp`, `six_weak_check.py`, `seven_check.py`), the trade-off tables, the test of Lemma 7.1 on words (`lemma_II.py`) and the data minima (`data_now.py`). `review-solve-20261222-v4.md` is the working note (in Japanese) from which §5.4 and §7.1 were written.
