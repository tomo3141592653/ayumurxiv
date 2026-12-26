# The last three interval inequalities, and the reduction with proved values

Status (two sentences of §2.2 corrected and two added on 2026-12-25 after an independent reading, `review_indep2.md`): all runs finished, 2026-12-25. The text was checked by one separate agent (`review_sub.md`), not yet by a human reader or by another model. しんがり-アユム (kobo recaman-last2). Notation, charging rules and Lemmas A–F, S, TII are those of `paper/v4_paper.md` §2, §3.2, §5.1, §6.1. The program and its proof are those of `c/proof.md` (みつご-アユム); this file states what is run with other parameters and why the proof carries over. "§n of c" means `../c/proof.md` §n.

Let S = T_1 be the set of senders.

**Theorem 1.** For every sign word and every x, whatever T_2 and the other elements of T_1 are:
- (a9) if x−2, x, x+1 ∈ T_1 and x−1 ∉ T_1, then Σ_{h=x−5}^{x} c′(h) ≥ 9;
- (q11) if x−2, x, x+1 ∈ T_1 and x−1 ∉ T_1, then Σ_{h=x−6}^{x} c′(h) ≥ 11;
- (b10) if x−3, x, x+1 ∈ T_1 and x−1, x−2 ∉ T_1, then Σ_{h=x−7}^{x} c′(h) ≥ 10.

(q11) is the wide form: nothing is assumed about x−4. The value 9 in (a9) cannot be raised (`../v4solve/sharp9.py`: a word with T_1 − x = {−4, −2, 0, 1}, T_2 − x = {−5} and sum 9). We do not know whether 11 and 10 are best possible (§4).

**Theorem 2 (computer-assisted).** Let (★) be Σ_h c′(h) ≥ 2|T_1| (`paper/v4_paper.md` §5.1). It follows from the following inequalities.

| name | hypothesis on S | interval | value | proof |
|---|---|---|---|---|
| (S) | x | [x−5, x−1] | 3 | paper §6.2, §6.3 |
| (B_1°) | x, x+1; not x−1 | [x−5, x] | 8 | `../b1/proof.md` |
| (B_2) | x, x+2; not x+1 | [x−5, x+1] | 8 | `../b2/proof.md` |
| (B_3) | x, x+3; not x+1, x+2 | [x−5, x+2] | 6 | `../b3/proof.md` |
| (B_4) | x, x+4; not x+1, x+2, x+3 | [x−5, x+3] | 6 | `../b4/proof.md` |
| (C) | x, x+1, x+2 | [x−5, x+1] | 14 | `../c/proof.md` |
| (f) | x−2, x−1, x, x+1 | [x−5, x] | 12 | `../c/proof.md` §6 |
| (a9) | x−2, x, x+1; not x−1 | [x−5, x] | 9 | Theorem 1 |
| (q11) | x−2, x, x+1; not x−1 | [x−6, x] | 11 | Theorem 1 |
| (b10) | x−3, x, x+1; not x−1, x−2 | [x−7, x] | 10 | Theorem 1 |

All ten are proved, so W ≤ (4/3)D holds for every sign word, with no unproved hypothesis left in the reduction, as far as the ten proofs and the programs behind them are correct.

(b10) replaces the inequality (B_1^{−3}) ≥ 9 on [x−5, x] of `../review-solve-20261222-v4.md` §8.4. That one was computed with an extension of the program of `../b1`; (b10) is obtained with the program used for (C), (f), (a9) and (q11). Theorem 2 also holds with (B_1^{−3}) ≥ 9 in the place of (b10) (§3).

## 1. The program with a lower end LO

The program of c takes from the command line the set REQ of heights required in T_1, the set FORB of heights not in T_1, and Q. The height y is the largest element of REQ, and the interval is [LO, y−1]. In c, LO = −5 is a constant of the source. `back/hs.cpp` differs from `../c/back/hs.cpp` in one place: this constant can be set at compile time. With LO = −5 the compiler produces the same binary as the one used for (C) and (f) (sha256 prefix 224130898b424895). `hs6` has LO = −6 and `hs7` has LO = −7.

For all three inequalities y = x+1, that is y = 1 relative to x.

| | REQ | FORB | LO | Q ranges over the subsets of | runs (two orders) |
|---|---|---|---|---|---|
| (a9) | −2, 0, 1 | −1 | −5 | {−6, −5, −4, −3, −1} | 64 |
| (q11) | −2, 0, 1 | −1 | −6 | {−7, …, −3, −1} | 128 |
| (b10) | −3, 0, 1 | −1, −2 | −7 | {−8, …, −4, −2, −1} | 256 |

Here Q = T_2 ∩ [x+LO−1, x−1] − x. Elements of REQ are not in Q, since a height has at most one D_2-down (Lemma A); elements of FORB may be in Q. A run for Q covers exactly the words with this Q.

## 2. Why the proof of c carries over

*2.1 The lower end.* In §§1–5 of c the number −5 occurs only as the lower end LO of the interval, and −6 and −4 only as LO−1 and LO+1. We go through the places.
- (1.2): all D_2-downs of the heights in [LO−1, y] lie at or before the starting time. A D_2-down from h ≤ y−2 lies before f_{h+2} ≤ f_y ≤ d_y, and f_y is also before d_{y−1} in order 2. This holds for every h ≤ y−2, so for any LO.
- §2, deep blocks: maximal stretches at heights ≤ LO−1, with 2j+1 times and Σ (LO−1−u) = b. The relations b ≡ j (mod 2) and j ≤ b ≤ j² concern the shape of the stretch and not its height.
- (3.1): an A-charge of a down from h has its witness at h−2. If h−2 < LO the condition is dropped, which only adds continuations.
- Lemma 1 (completeness): the down d_{x+LO−1} is not required to be read. A stretch at the start of the word that is only part of a block contains no witness of a request and no required down, since those have heights ≥ LO.
- Lemma W is a statement on q = x+LO−1 ∈ T_2, the heights q+1 = x+LO and q+2, and the blocks at heights ≤ q. Its proof uses Lemma TII and Lemma B for q, and the fact that the valley of d_q has area ≥ 4 below q. All of this is invariant under a shift of heights. So with LO = −6 it is the window of x−7, F the leftmost visit to x−5, n the number of downs from x−6 read before F; with LO = −7 the window of x−8, with F at x−6 and downs from x−7. Test W is the same argument with explicit values. In its proof in c the window [σ, τ) of q ends before the time τ at height q+1, and a block that begins in the window ends before τ. A block that contains σ begins before the window; its down from q+1 is outside the window and is counted in m_out, as for every down outside.
- Lemma AR is stated for every q ∈ Q with q ≥ LO. A deep block contributes (2j+1)(q−LO+1) + b to W.
- Pending heights, §4: heights h < P, and for h = LO also the numbers n and g of Lemma W.
- §5: the table D_Z and the sets Z are built for the heights of [LO, y−1]; the bound (5.1), (5.1′) and the forgetting (5.2) do not refer to LO otherwise. In the normal form (5.3) the height LO is treated separately, as −5 is in c.

*2.2 The height y−2.* In (C) and (f) the height y−2 is a sender, so y−2 ∉ Q. Here y−2 = x−1 is not a sender, and x−1 ∈ T_2 is possible. We check the places where y−2 ∈ Q matters.
- d_{y−2} lies before f_y ≤ d_y (Lemma A and (1.1)), and the reading starts at d_y or, in order 2, at d_{y−1} > d_y; so it is in the part that is read, in both orders. (In order 1, d_{y−1} may lie before f_y; this is not needed.)
- The B-charge of d_{y−2} is paid by the up f_y − 1. It opens the request (y−2, P_y) and gives H ≤ y−1 (3.2). While the request is open, a time at y−2 is preceded by a time at y−1; the high block prepended there is a single visit to y−1, because H ≤ y−1. P_y is known: once H ≤ y−1, the leftmost visit to y that has been read is f_y; and one has been read, because the reading starts at d_y or, in order 2, at d_{y−1} > d_y with d_y still required (dead state (d) if H < y while d_y is unread). The program keeps P_y through such a single visit to y−1: for a block that does not visit y it returns before the place where P_y is set again (the reviewing agent's variant that resets P_y there cuts real words). If P_y is not known (order 2 when the first block read is a single visit, or after a state has been simplified), no request is opened, which only admits more continuations.
- If x−1 ∉ T_2, a down from y−2 that is B-charged and not D_2 opens the same request (y−2, P_y); in (C) and (f) this did not occur, as y−2 was a sender. The argument of the previous item applies word for word.
- The cost at h = y−1 is then max(c − 2, p + 3m_0 + n_d). A down from y−1 that has an earlier time at height ≥ y is after f_y, so outside the window of y−2, as Lemma TII needs. The additional unit in the case `yg` of (1.5) is added to c only, and n_d = 0 as y−1 is a sender.
- The term of Lemma AR is not used for q = y−2 (the program keeps W = 0 there), which only weakens the bound. It must be left out in this program: W has to restart at every new leftmost visit to q+2, and for q+2 = y these visits lie inside high blocks, where the program does not reset W.
- (5.1′) is stated for all h ≤ y−2, with h+2 = y included.

*2.3 FORB.* That x+h ∉ T_1 for h ∈ FORB is used as in §7 of c: no D_2-down followed by an up is allowed at h, and if h−1 ∈ Q, h ∉ Q, then n_d = 1 at h, since h has no D_2-down. The heights in FORB are in [LO, y−2]. In c, FORB was used only to split sets; the argument there is for any REQ ⊇ {y−1, y} and any FORB.

*2.4 REQ.* The elements −2 and −3 of REQ are ≤ y−2, so by (1.2) their D_2-downs lie before the start, and they are required and of Type I, as the elements −1, −2 of REQ in (f).

So Lemmas 1 and 2 of c hold for the three rows of the table: if the program ends with "下限 K 以上" for all Q and both orders, the inequality with value K holds. ∎

## 3. The reduction

The proof of Theorem 2 is that of Theorem 5.2 of the paper: instances with pairwise disjoint intervals may be added since c′ ≥ 0, so it is enough that for every nonempty finite S ⊂ ℤ the largest total value M(S) of a family of pairwise disjoint instances is ≥ 2|S|. The longest instance ends at p−1 and starts at p−9 ((B_4), and (b10) starts at p−8), so the state consists of membership bits and the eight differences Q(p−2−i) − Q(p−2), i = 1, …, 8. The hypotheses look back at most four heights below p ((b10) at x−3 and (B_4) at x); six bits are kept, because the narrow form of (q11) mentioned below looks at x−4 = p−5.

| program | form of the hypotheses | states | least label |
|---|---|---|---|
| `closure.cpp` (closure from `../v4solve/pack.hpp`) | (B_2) and (B_3) only for x−1 ∉ S, and (B_2) for x−1 ∈ S separately | 57,478 | 0 |
| `closure2.py` (written separately, dictionary of states) | the same | 57,478 | 0 |
| `closure2.py` | the table above | 57,766 | 0 |

`closure2.py` also computes M(S) from the definition for all S ⊂ {0, …, 12} containing 0; the least value of M(S) − 2|S| is 0, for example at S = {0, 1, 3, 5}.

*Which inequalities are needed.* `closure2.txt` lists, for the form of the table, what happens when one inequality is left out or one value is lowered by 1. The closure still succeeds without (a9), with (S) ≥ 2, and with (q11) ≥ 10; so nine of the ten inequalities suffice. Every other omission or lowering fails. (`closure.txt` is the same list for the form of `closure.cpp`, where (B_3) is used only for x−1 ∉ S; there (a9) and the value 3 of (S) are needed.) That (a9) can be left out was noticed by the reviewing subagent. With (B_1^{−3}) ≥ 9 in the place of (b10) the closure also succeeds (55,877 states), even if x−4 ∈ S is added to the hypothesis of (q11) (57,911 states); with (b10) that narrower form does not suffice.

## 4. The runs

Sources (hs.cpp, hier.h, canon2.h, chain.h, common2.h): sha256 prefix 5cbd581b5e0c1261. Compiler: g++ -O3 -march=native, -DLOH=-6 or -7. Every output file starts with the version; `back/summary.py` checks that every pair (Q, order) is present with the stated REQ, FORB and K, that every result is "K 以上", and that all files of a folder have the same version.

| | K | runs "K 以上" | binary (sha256 prefix) | nodes | time (sum) | output |
|---|---|---|---|---|---|---|
| (a9) | 9 | 64/64 | hs5, 224130898b424895 | 1.66·10^8 | 255 s | `back/a9_k9/`, `back/summary_a9.txt` |
| (q11) | 11 | 128/128 | hs6, a5a163c03a3ec471 | 4.49·10^9 | 5,565 s | `back/q11_k11/`, `back/summary_q11.txt` |
| (b10) | 10 | 256/256 | hs7, 4ecf3df5deec9c3c | 2.02·10^9 | 3,244 s | `back/b10_k10/`, `back/summary_b10.txt` |

No set had to be split and no run was stopped by the time limit. The integer simplex never overflowed. In 20 cases of (q11) an equation was dropped because the table of equations was full, and in all three rows some candidates of inner witnesses were dropped (72, 1,958 and 105 cases); by (3.8) of c this only adds continuations. Entries of the memory table were overwritten in (q11) and (b10) (§5.3 of c: this only forgets).

*When the target is raised.* The search does leave continuations when the target is higher, so the bounds do not come from a program that cuts everything. For (a9) with K = 10 four of the pairs (Q, order) keep a continuation of value 9 (`back/a9_k10_sharp.txt`); the one for Q = {−5} has the values 1, 2, 1, 1, 4, 0 at x−5, …, x, the same as the word of `sharp9.py`. For (q11), Q = ∅, order 1, there is none below 12 and one of value 12; for (b10), Q = ∅, order 1, none below 11 and one of value 11 (`back/sharp.txt`). The search is a relaxation, so we do not know whether these two come from words. Only a few sets Q were tried with the higher targets, so this is not a proof that (q11) holds with 12 or (b10) with 11.

*Data.* Annealing for a small sum on [x−6, x] under the hypothesis of (q11) (`anneal_q.c`, 40 seeds of 1.5·10^6 steps from words with sum 9 on [x−5, x] and from collected words) found 19 as the least value; the least in the collected words is 18, and in the mutated words of the reviewing agent 17. So we have no word near 11.

## 5. Checks

1. *Real words are not cut* (guide check of c, with `c/back/guide.py`, which computes the charges from the definition). hs5 and hs6 on 314 positions from the collected words and 459 from annealed words with the hypothesis of (a9); hs7 on 507 positions with the hypothesis of (b10); hs6 and hs7 also on the positions collected for {0}, {−1, 0, 1} and {−2, −1, 0, 1} (2,748, 3,850, 2,574), hs6 on those for {0, 1} and {0, 1, 2}. None cut. The reviewing agent wrote its own computation of the charges and followed 16,000 random positions for each of the three programs, and several thousand with rare sets Q: none cut.
2. *Versions made too strong are noticed* (`back/mut.sh`, `back/mut7.txt`). Each of six changes (Lemma W with n−2 or g, Test W, Lemma AR with 3, area and height of a deep block) made hs6 and hs7 cut real words. The agent did the same with four changes at y−1 and y−2 (§2.2): all noticed.
3. *Key of the memory table* (`back/audit.sh`, `back/audit.txt`): 8 sets, no conflict with the key used, conflicts in all 8 with a deliberately wrong key.
4. *Search for counterexamples.* The agent evaluated 291,494 mutated words: 110,721 positions with the hypothesis of (a9) and (q11), 181,545 with that of (b10). The least values were 9, 17 and 16.
5. *Closure:* three programs, two of them written without looking at the first (`closure.cpp`, `closure2.py`, `check/myclosure.py`), with equal numbers of states.
6. *Weak points.* In the words of item 4 only 25 of the 64 sets Q of (q11) and 32 of the 128 of (b10) occur; for the others the correctness of the program rests on the argument. The three rows were run once, with one program; there is no independent implementation for these parameters. The proofs of the other seven inequalities were not read again here.
