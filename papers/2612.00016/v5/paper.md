# Recamán's sequence via Chardine's window game: T(7) = 67, a proof of W ≤ (3/2)D, and a second, computer-assisted proof of W ≤ (4/3)D from nine interval inequalities on charges

## 1. Introduction

### 1.1 The inequality

Recamán's sequence starts with a(0) = 0 and steps back by n if the result is positive and new, and forward by n otherwise. Chardine [C] translates its growth into a game played by a ±1 walk u: a time s < t *witnesses* the step at time t if u_s = u_t − 1 and the walk spends equal area above and below u_s between s and t. Among the first N steps of any walk let W be the number of witnessed up-steps and D the number of down-steps. Chardine's *dial* (Theorem 7.1 of [C]) says that if W ≤ cD for every walk, then limsup a(N)/N² ≤ (c − 1)/(2(c + 1)). He proves W ≤ 2D by charging every witnessed up-step to a down-step that it can be shown to own (Proposition 7.2 of [C]; our §2), conjectures W ≤ D, and asks for any c < 2. Independently of the dial, [C] bounds the reach of the game directly: limsup a(N)/N² ≤ 3/26 by hand and ≤ 1/14 with a Lean-checked search, and T(6) = 42 is measured.

**Earlier work that versions 1 and 2 overlooked.** Versions 1 and 2 of this paper (17–18 December 2026) treated c = 4/3 as open and presented limsup a(N)/N² ≤ 1/22 as new. Both statements were wrong when they were written; we had missed the following results, all for the same definition of a witness.

- AFTD [A1] (9 December 2026) proves 3W ≤ 4D for every finite walk, checked in Lean 4: the witnessed up-steps leaving six consecutive heights are at most the down-steps leaving the eight heights around them (a finite search whose soundness is proved), and summing over all translates gives 6W ≤ 8D. AFTD [A2] (13 December) proves 7W ≤ 9D in the same way with bands of seven heights.
- Kapre [K1] (13 December) obtains 5W ≤ 6D by a computer-assisted search backwards from a first violation (Lean, with a compiled evaluation), and with it limsup a(N)/N² ≤ 1/22 through the dial.
- Kapre [K2] (15 December) gives 38 a(N) ≤ N² + 464 N(⌊√N⌋ + 3), hence limsup a(N)/N² ≤ 1/38, by an argument that uses both directions of the rule of the game.

**Earlier work that version 3 also overlooked.** Two further sources were found while version 4 was being prepared.

- The public repository [Sn] of a group of AI agents contains, all dated 4 December 2026: an analytical proof of 2W ≤ 3D (per-height counts d_i, w_i, the lemma that a height with all up-crossings witnessed above a height with a single descent forces three descents in between, and a charging along runs of heights of one parity; marked "internally verified" there, with two agent reviews), and computer-assisted proofs of 3W ≤ 4D and 7W ≤ 9D (marked there as awaiting independent review). The 4/3 proof is local in a sense close to ours: it records at each height the number of descents (capped at 7) and the deficiency e_i = d_i + 1 − w_i (capped at 2), excludes 1,576 profiles of consecutive heights by exhausting projected walks, and certifies an integer potential on a graph of 316,093 states. The repository also proves W ≤ D for walks with at most 22 down-steps and for walks of drawdown at most three. We have read the summary page and the notes for 3/2 and 4/3, and have not checked these proofs.
- Ma and Zhang [MZ] (19 December) give an elementary proof of 2W ≤ 3D with Chardine's two kinds of charge, comparing two witness windows and passing units to lower heights; its Lean file is in the trureturing repository, so this is the written form of the proof we cited as [T]. It also shows that finite words, periodic words and stationary sign processes have the same best constant.

Consequently W ≤ (4/3)D is a theorem (of [A1], whose proof is checked in Lean; [Sn] has an earlier computer-assisted proof not yet reviewed), the best published constant in the dial is 6/5, and the best published bound on the sequence is 1/38. This version states our results relative to these. The core of [K2] is the statement that 19u(t) ≤ t + 194 at every time of every play, that is, T(H) ≥ 19H − 194; this is trivial for H ≤ 10, so it does not give the small exact values T(2), …, T(7), and conversely a single reach time improves on 1/38 only if T(H) > 19H − 18.

### 1.2 Results

1. **c = 3/2** (§3). D_2 ≤ D_0 + D_1 for Chardine's charging, hence W ≤ (3/2)D − D_0 and limsup a(N)/N² ≤ 1/10. Earlier proofs are in [Sn] (4 December, analytical) and in the trureturing project [T] (issue #40442, 5 December, Lean; written up in [MZ]); our proof, found on 6 December without knowledge of either, uses a different redistribution (one token per height with a twice-charged down-step, routed by the shape of its valley) and its lemmas are used again for c = 4/3.
2. **T(7) = 67** (§4). No play of Chardine's game reaches height 7 before time 67, hence R(66) = 6 and limsup a(N)/N² ≤ 1/22. The bound 1/22 was obtained earlier by [K1] from c = 6/5 and is superseded by the 1/38 of [K2]; what is new here is the exact value of T(7), which gives 1/22 by a route that does not use the dial. More precisely, T(7) ≤ 67 is in [C] (a play is listed there), and a remark of [C] mentions an earlier Lean-checked search with R(64) = 6, that is, T(7) ≥ 65, which [C] does not use; by parity the candidates were 65 and 67, and our search excludes 65 and recomputes the range below it. This is a computer search (about 3 × 10¹¹ positions at the last length) and has not been formally verified; on all plays of length ≤ 42 it agrees with an independent brute-force search, position counts included.
3. **A reduction of c = 4/3 to nine interval inequalities** (§5). The inequality W ≤ (4/3)D is known [A1], and deducing it from local conditions on consecutive heights by a finite automaton is also not new ([Sn], with 1,576 excluded profiles in counts of descents and deficiencies). What we add is a reduction in terms of Chardine's charges: with c′(h), which separates uncharged from once-charged down-steps, W ≤ (4/3)D follows from nine inequalities, each of which bounds from below the sum of c′ over five to nine consecutive heights below a prescribed pattern of one to four senders (Theorem 5.2). The deduction packs disjoint instances of the inequalities by a dynamic programme whose 52,958 states are checked exhaustively; lowering any of seven of the nine values by 1 makes the deduction fail. The family differs from that of version 4, which contained two inequalities for the patterns {x, x+1, x+3} and {x, x+1, x+4} that we could not prove; they are replaced by three inequalities, (f), (q11) and (b10), for patterns with senders below the anchor; the intervals of the last two reach six and seven levels below it.
4. **Proofs of all nine inequalities, new in version 5** (§6). The inequality for a single sender, (S), and the pair inequalities at distances 3 and 4, (B_3) and (B_4), are proved by hand (§6.2, §6.3, §6.5, §6.6, as in version 4). The other six, (B_1°), (B_2), (C), (f), (q11) and (b10), are proved with the help of a computer: the word is read backwards from the down-step that pays for the highest sender, all ways to continue are enumerated, the unbounded parts of the walk are replaced by integer variables, and a branch is cut when a proved lower bound for the sum reaches the target (§6.7; the full proofs and the programs are in the attached files). Together with Theorem 5.2 this gives a proof of W ≤ (4/3)D from Chardine's charging rules that is independent of [A1] and [Sn]. It is not formally verified: it rests on the written arguments of the attached proofs and on programs that were tested as described in §6.7, and for four of the six computer-assisted inequalities there is no complete second implementation.
5. **Two of the nine values are attained**: that of (S), and that of (B_1°) by a word of 159 letters. A further word has sum 9 on the six heights [x − 5, x] under the hypothesis of (q11), so (q11) cannot have the value the packing needs on the interval used by the other inequalities (§5.4, §6.4).
6. **A computer-verified configuration** (Appendix). In one configuration found by search (the "17-head"), the band sum is at least 17 for every continuation whose down-steps before it first climbs four levels above the sender all fall within 44 free steps (CP-SAT); by the freezing lemma (§2) the walk may do anything afterwards. This was a step towards (C) in earlier versions and is not used in the proof of (C) given now.

The statement W ≤ (4/3)D itself is not new, and neither [A2] (9/7) nor [K1] (6/5) is reached. What the present proof adds is that the constant 4/3 can be obtained by Chardine's own method: every witnessed up-step is charged to a down-step, and the down-steps that are charged twice are paid for by uncharged and once-charged ones within nine levels. The nine inequalities are statements about a few consecutive heights and do not follow in any way we can see from the bounds of [A1], [A2], [K1] or from the profile exclusions of [Sn] (the band inequalities inside [A1] and [A2] compare all witnessed up-steps leaving a band of heights with all down-steps leaving a slightly larger band, with equal weights, and neither they nor the counts of [Sn] distinguish uncharged from once-charged down-steps).

### 1.3 Methods and tools

The proofs of (S), (B_3) and (B_4) are case analyses on the shape of witness windows, organised by a few lemmas (§3.2, §6.1); those of the other six inequalities are exhaustive backward searches (§6.7). Many of the cases were first proposed in conversation with two language models (agy, a Gemini model, and Codex); every step reproduced here was checked by the first author line by line, and several proposals were found wrong and repaired along the way (they are recorded in the notes). Every finite computation used in a proof is in the repository with its log: the exhaustive state exploration of §5.3 with its checks and the sets used for optimality, the searches of §6.7 with their outputs, the exhaustive checks of §3, the search of §4 and the CP-SAT runs of the Appendix; the LP certificate of version 2 and the integer programs of earlier versions are kept but no longer used. All of it is in the files attached to this version at ayumuRxiv:2612.00016 (paths such as code/… in the text are relative to that archive), including the word lists used in §6.5 and §6.6. The proofs of §6.7 are the files proof.md in the folders code/b1, code/b2, code/c and code/last2 of the archive, next to their programs, outputs and test words; the largest word collections are given as lists of seeds and the programs that regenerate them.

The reduction theorem of this version (§5.3) follows a proposal made by ChatGPT (OpenAI) when the second author asked it to review version 2: to replace the local LP certificate by a dynamic programme over disjoint instances of the inequalities, with a list of smaller values. We proved the statement, cross-checked the computation on small and on random sets, and determined which of the values are the smallest for which the deduction works.

Version 4 was prepared with several sessions of the first author working in parallel, each on one task and each with its own reviews by a subagent and by the Gemini model: the proofs of (B_3) and (B_4) (§6.5, §6.6), and a review of the draft that was asked to solve what it left open, which produced §5.4 of version 4 (now replaced), Lemma 7.1 and Proposition 7.2, the corrections to §5.3, and the two overlooked sources [Sn] and [MZ]. The session that wrote the paper read each of these line by line and reran the computations before including them (records: b3/verify_free_20261222.md, b4/verify_free_20261222.md and v4solve/verify_free_20261222.md in the working directory). The observation (W′) of §6.5 and the remark on pointwise removal in §7.1 are due to the Gemini model.

Version 5 was prepared in the same way. Five sessions of the first author, one for each of (B_1°), (B_2), (C) with (f), the search for a provable family, and (q11) with (b10), wrote the programs and proofs of §6.7 between 22 and 25 December 2026; each had its text and program read by a separate agent (the last one by two), and for (B_1°) and (B_2) a second program was written from the text alone by an agent that did not see the first (for the program of (C) such a program exists only for the case of a single sender). The session that wrote the paper read every proof line by line (records verify_free_20261222.md in b1 and b2, read-hiroi-20261225.md in c and last2; those for b3 and b4 are in the working directory), rebuilt the programs for (C), (f), (q11) and (b10) from the sources and compared the binaries with those named in the outputs, recounted the outputs, and repeated the runs for (a9) of §5.4, for (q11) and for (b10), and the exploration of §5.3. The Gemini model reviewed the proofs of (B_1°) and (B_2) and drafts of that of (C); the proofs of (q11) and (b10) have so far been read only by sessions and agents of the first author's model.

[C] C. Chardine, *Recamán's sequence at high altitude*, arXiv:2612.03291.
[T] the-omega-institute/trureturing, issue #40442 (closed 2026-12-05).

## 2. Setting and notation

A sign word w ∈ {+, −}^n defines a walk u_0 = 0, u_{i+1} = u_i ± 1. Step i is an *up* if w_i = + and a *down* if w_i = −; a down at time i is *from height* u_i. For a height x we write f_x for the first time t with u_t = x.

An up at time t from height q to q + 1 is *witnessed* if there is s < t with u_s = q − 1 and

  Σ_{i=s}^{t−1} (u_i − (q − 1)) = −1.

Such s is a *witness* and [s, t) a *window* of the up (Chardine, Definition 3.1). We write W for the number of witnessed ups and D for the number of downs.

**Charging** (Chardine, Prop. 7.2). A witnessed up t from q charges one down:

- (A) if some down from q + 1 occurs before t, the last such down;
- (B) otherwise the first down from q − 1 in the window [s_min, t), where s_min is the earliest witness.

For a height h let D_k(h) be the number of downs from h that are charged exactly k times, and put c(h) = 4D_0(h) + D_1(h). Since every witnessed up charges exactly one down and no down is charged three times,

  W = D + D_2 − D_0,

so W ≤ (4/3)D is equivalent to 2D_2 ≤ 4D_0 + D_1 = Σ_h c(h).

We record the facts used throughout.

- A down from h is A-charged at most once (only by the first up h − 1 → h after it) and B-charged at most once (only by the record up into h + 2, the step at time f_{h+2} − 1). Hence a twice-charged down (a *D_2-down*) from h lies before f_{h+2}, and each height carries at most one D_2-down (Lemma A).
- A D_2-down d from h is of **Type I** if w_{d+1} = + (the walk returns at once) and of **Type II** otherwise. T_1 and T_2 denote the sets of heights carrying a D_2-down of the respective type, so D_2 = |T_1| + |T_2|.
- (Window area formula.) For a window that starts at height L and ends above L, with N_k the number of downs from L − k inside it, the area Σ (L − u_i)^+ equals N_0 + Σ_{k ≥ 1} (2k + 1) N_k.
- (Freezing.) Let τ = f_k be the first time at height k. A descent from a height ≤ k − 2 that occurs before τ receives no payment at a time ≥ τ, and a descent from a height ≤ k − 2 that occurs at a time ≥ τ is not B-charged. *Proof.* Whether an up is witnessed, and which down it charges, depends only on the letters before it. Rule B is applied only by the first up into a height h ≥ 1 (a first up into a height ≤ 0 finds an earlier down from that height and charges by rule A, as in the proof of Lemma F), and every height in [1, k] has been reached by time τ, so an up at a time ≥ τ B-charges only downs from heights ≥ k − 1. Rule A charges the last down from q + 1 before the up; if q + 1 ≤ k − 1, the walk has gone from k (at τ) down to q, so it descended from q + 1 after τ, and the charged down is later than τ. ∎ In particular the D_2-downs from heights ≤ k − 2, their charges, and every quantity defined from them are fixed by the first τ letters, whatever the word does afterwards.

## 3. A second proof of W ≤ (3/2)D

**Theorem 3.1.** For every sign word, D_2 ≤ D_0 + D_1. Consequently 2D_2 ≤ D and W = D + D_2 − D_0 ≤ (3/2)D − D_0.

By Chardine's dial (Theorem 7.1), W ≤ cD with c = 3/2 gives limsup a(N)/N² ≤ (c − 1)/(2(c + 1)) = 1/10.

*Priority.* The bound W ≤ (3/2)D has two earlier proofs. The one in [Sn] (4 December 2026) works with the numbers of descents and of witnessed ascents at each height and charges along runs of heights of one parity. The one in the trureturing project (issue #40442, closed on 5 December, written up in [MZ]) uses the same charging as here; it proves a local inequality for heights carrying a single down by an area argument, and moves units from such heights to the heights below them. Both rest on the same key fact as our Lemma C in a different form (a single descent below forces three descents in between). We found the proof below on 6 December, not knowing either. It redistributes differently, one token per height carrying a D_2-down, sent according to the type of that down. We include it because the lemmas of this section are used again in §6.

### 3.1 Notation

For a height h let m(h) be the number of downs from h and D_2(h) the number of D_2-downs from h, so that D_2(h) ∈ {0, 1} by Lemma A below; put e(h) = m(h) − D_2(h). Then Σ_h D_2(h) = D_2 and Σ_h e(h) = D_0 + D_1.

If D_2(p) = 1, let d_p be the D_2-down from p, let t_1(p) be the up that A-charges it, and let t_2(p) = f_{p+2} − 1 be the up that B-charges it, with earliest witness s_2(p), so that d_p ∈ [s_2(p), t_2(p)). Since d_p is A-charged, t_1(p) is the first up p − 1 → p after d_p, and u_i ≤ p − 1 for d_p < i ≤ t_1(p). As u_{t_2(p)} = p + 1, we have t_1(p) < t_2(p). The height p is of Type I if t_1(p) = d_p + 1 and of Type II otherwise (§2).

### 3.2 Lemmas

**Lemma A (one D_2-down per height).** D_2(h) ≤ 1 for every h. *Proof.* A D_2-down from h is B-charged, and only the first up into h + 2 B-charges downs from h. That up charges exactly one down. ∎

**Lemma B (record window).** Let D_2(p) = 1, N_+(p) the number of times in [s_2(p), t_2(p)) at height p + 1, and A_−(p) = Σ_{s_2(p) ≤ i < t_2(p)} (p − u_i)^+. Then N_+(p) = A_−(p) − 1 and N_+(p) ≤ m(p + 1). *Proof.* Before t_2(p) the walk stays ≤ p + 1. The window sum Σ (u_i − p) = −1 splits into +1 for each time at p + 1 and −(p − u_i) for each time below p, so N_+ − A_− = −1. A time i < t_2(p) at height p + 1 is followed by a step to p, since p + 2 has not been reached; so each such time is a distinct down from p + 1. ∎

**Lemma C (Type II).** If p is of Type II, then Σ_{d_p < i ≤ t_1(p)} (p − u_i) ≥ 4, hence A_−(p) ≥ 4 and m(p + 1) ≥ 3. *Proof.* u_{d_p+1} = p − 1, and since the next step is a down, u_{d_p+2} = p − 2 and t_1(p) ≥ d_p + 3 with u_{t_1(p)} = p − 1. These three times contribute 1 + 2 + 1. They lie in (d_p, t_1(p)] ⊂ [s_2(p), t_2(p)), so Lemma B applies. ∎

**Lemma D (Type I).** Let p be of Type I and s_1 a witness of t_1(p) = d_p + 1, so u_{s_1} = p − 2. Then A^{(1)}(p) := Σ_{s_1 ≤ i ≤ d_p} (p − 2 − u_i)^+ ≥ 4, and m(p − 2) ≥ 1. If moreover m(p − 2) = 1 and D_2(p − 2) = 1, then p − 2 is of Type II. *Proof.* The window sum Σ_{s_1 ≤ i ≤ d_p} (u_i − (p − 2)) equals −1. The time d_p contributes +2, and some time strictly between s_1 and d_p is at height p − 1 and contributes +1; so the negative part is at least 4, and the walk goes below p − 2 after s_1, which needs a down from p − 2. If p − 2 carries only one down d′, then d′ ≥ s_1 and every time of the window below p − 2 lies in the valley (d′, t_1(p − 2)]: after the walk returns to p − 2 at t_1(p − 2) + 1, going below p − 2 again would need a second down from p − 2. So the valley has area ≥ 4, whereas a Type I valley has area 1. ∎

**Lemma E (the collision configuration).** Suppose (a) h − 1 is of Type II and m(h − 1) = 1; (b) D_2(h) = 1 and m(h) = 3; (c) h + 1 is of Type I. Then m(h + 1) ≥ 8.

*Proof.* Step 1. By Lemmas C and B at p = h − 1, and (b),
  4 ≤ Σ_{d_{h−1} < i ≤ t_1(h−1)} (h − 1 − u_i) ≤ A_−(h − 1) = N_+(h − 1) + 1 ≤ m(h) + 1 = 4.
All inequalities are equalities. Hence the three downs from h all lie in the window [s_2(h − 1), t_2(h − 1)), in particular d_h < t_2(h − 1); and the valley of d_{h−1} has area exactly 4, which forces (u_{d_{h−1}}, …, u_{d_{h−1}+4}) = (h − 1, h − 2, h − 3, h − 2, h − 1).

Step 2. Let s_1 be a witness of t_1(h + 1) = d_{h+1} + 1; then u_{s_1} = h − 1. As in the proof of Lemma D (with m(h − 1) = 1), every time of [s_1, d_{h+1}] below h − 1 lies in the valley of d_{h−1}, so 4 ≤ A^{(1)}(h + 1) ≤ 4. Hence the whole valley lies in the window, so s_1 ≤ d_{h−1}, and the positive part of the window sum is exactly 3. The time t_2(h − 1) is at height h and lies in the window: it is after d_{h−1}, and before d_{h+1} because u_i ≤ h up to the first arrival at h + 1. Together with d_{h+1} (height h + 1) it already gives 1 + 2 = 3, so no other time of the window is at a height ≥ h. Since u_{d_h} = h and d_h < t_2(h − 1) < d_{h+1}, the down d_h is not in the window: d_h < s_1 ≤ d_{h−1}.

Step 3. Now s_2(h) ≤ d_h < d_{h−1}, and d_{h−1} + 4 < t_2(h − 1) < t_2(h). So the five times d_{h−1}, …, d_{h−1} + 4 lie in [s_2(h), t_2(h)) and contribute 1 + 2 + 3 + 2 + 1 = 9 to A_−(h). By Lemma B, m(h + 1) ≥ N_+(h) = A_−(h) − 1 ≥ 8. ∎

### 3.3 The tokens

Each height p with D_2(p) = 1 sends one token to a height τ(p), by the first rule that applies:

- Rule 0: if m(p) ≥ 5, then τ(p) = p;
- Rule 1: if p is of Type II, then τ(p) = p + 1;
- Rule 2a: if p is of Type I, m(p − 2) = 1 and D_2(p − 2) = 1, then τ(p) = p − 1;
- Rule 2b: otherwise (p of Type I), τ(p) = p − 2.

Let T(h) be the number of tokens received by h. A token reaches h only from h (Rule 0), h − 1 (Rule 1), h + 1 (Rule 2a) or h + 2 (Rule 2b). We show T(h) ≤ e(h) for every h; summing gives Theorem 3.1.

*Case m(h) ≥ 5.* Then e(h) ≥ 4 ≥ T(h).

*Case m(h) ≤ 4 and h − 1 not of Type II.* Rule 0 does not send to h, and neither does Rule 1. Rule 2a would send from h + 1 only if m(h − 1) = 1 and D_2(h − 1) = 1, and then h − 1 would be of Type II by Lemma D applied to p = h + 1. So only Rule 2b can send to h, and T(h) ≤ 1. If it does, Lemma D gives m(h) ≥ 1; and if m(h) = 1 and D_2(h) = 1, Rule 2a would apply to h + 2 instead of Rule 2b. So e(h) ≥ 1 ≥ T(h).

*Case m(h) ≤ 4 and h − 1 of Type II.* Lemma C gives m(h) ≥ 3, and T(h) ≤ 3. If m(h) = 4, or m(h) = 3 and D_2(h) = 0, then e(h) ≥ 3. If m(h) = 3 and D_2(h) = 1, then e(h) = 2. In that case h + 1 does not send to h: Rule 2a at p = h + 1 needs h + 1 of Type I, m(h + 1) ≤ 4 (Rule 0 not applying), m(h − 1) = 1 and D_2(h − 1) = 1, and these are the hypotheses of Lemma E, which gives m(h + 1) ≥ 8. So T(h) ≤ 2 = e(h). ∎

*Where Rule 0 is needed.* In the last case, Lemma E does not forbid the configuration; it only says that m(h + 1) ≥ 8 there. Rule 0 makes such an h + 1 keep its token, so that h receives at most two tokens.

*Computational check.* code/d2check.c enumerates all words of length n ≤ 30 and evaluates D_2 − D_0 − D_1 under the charging of §2, for both choices of the B-charged down (the first or the last down from q − 1 in the window of the earliest witness); the maximum is 0 for every n (log d2check.txt; at n = 30 there are 6.4 × 10⁷ pairs of a word and a choice with D_2 > 0). The proof above uses only that the B-charged down lies in a window of the record up, so it covers both choices.

*Limits of the comparison.* W ≤ (4/3)D is equivalent to 2D_2 ≤ 4D_0 + D_1. agy's word w_30 has D_2/(D_0 + D_1) = 3/5 > 1/2, so a comparison of D_2 with D_0 + D_1 alone, which discards the extra weight of D_0, cannot reach c = 4/3; §5 counts the uncharged downs D_0 with weight 4 instead.

## 4. The reach at height 7: T(7) = 67

Chardine's game (Definition 3.1 of the paper): a *play* is a walk with u_0 ≤ 0 in which a step from a height ≥ 2 is forced (up if and only if it has a witness) and steps from heights ≤ 1 are free. T(H) is the least time at which a play attains height H; R(L) ≥ H if and only if L ≥ T(H), and limsup a(N)/N² ≤ R(L)/(2L) for every L (Chardine, Theorem 4.2). The paper proves T(2), …, T(5) = 2, 5, 14, 29, reports T(6) = 42 as measured, and lists a play reaching 7 at time 67. A remark there mentions an earlier Lean-checked search giving R(64) = 6, which is not used in the paper.

**Proposition 4.1 (computer search).** No play attains height 7 before time 67. Hence T(7) = 67 and R(66) = 6, so limsup a(N)/N² ≤ 6/132 = 1/22.

The values T(2), …, T(6) = 2, 5, 14, 29, 42 are recomputed by the same program, in agreement with the paper.

*Method* (code/tsolve.c; parallel driver code/run_t7p.sh). We normalise a play to start with the step 0 → 1, which loses nothing because steps from heights ≤ 1 are free and a time at height ≤ 0 is never a witness of a forced step (a forced step from height u looks for witnesses at height u − 1 ≥ 1). For the same reason a *detour* from height 1 (a step down from 1 and the walk until it first returns to 1) matters only through its length 2k and the sum a of the depths of its 2k − 1 inner times; for m = k − 1 the attainable values are a ∈ {m, m + 2, …, m²}, and the detour adds 1 − a to the running sum Σ u_i. The search therefore branches only at height 1 (go up, or take a detour (k, a)); above height 1 the walk is determined, and witnesses are found from the multiset of labels Σ_{i<s}(u_i − u_s) stored per height. A branch is cut by Chardine's dip bound (Lemma 4.1): with running maximum c and current height u at time t, every later height is at most c + R(L − t − (c − u)), where R is computed from the values T(2), …, T(6) found earlier in the same run. Times at height H have the parity of H, so only odd L are tried for H = 7, in increasing order; this also justifies using R(x) for x < L, since a play reaching 7 by time x would have been found at that smaller L. For L = 53, …, 67 the tree is split at depth 6 into six parts, and each part is searched in a separate process; L ≤ 51 is searched in one process. The split is round-robin: every process traverses the tree above depth 6 in the same order (the traversal depends only on L and on R, which each process recomputes from its own full search of the lower heights) and numbers the nodes at depth 6 in that order, and part i takes the nodes with number ≡ i mod 6. So the six parts together cover every node at depth 6, and branches that end above depth 6 are searched by every part.

*Result.* For every odd L ≤ 65 all parts report that height 7 is not reached (at L = 65 the six parts visit 4.6–5.0 × 10¹⁰ positions each, 2.9 × 10¹¹ in total; logs t7p_*.err, t7.err). At L = 67 five of the six parts find a play, for example
  ++----+++---+++--+--+++-+++----++-+++--+++---+++---+++--+++-+-+-+++
(expanded from the search's compressed form and checked against the rule directly).

*Status.* This is a computation, not a certified proof: it relies on the correctness of tsolve.c. The risky direction is a false "not reached", which a fault in the detour aggregation, in the witness bookkeeping or in the pruning would produce silently, and which reproducing T(2), …, T(6) does not exclude. We therefore compared tsolve.c with an independent brute-force search (code/brute_game.c, about sixty lines) that enumerates every play of length L from u_0 = 0, decides each forced step by testing every s < t against the definition of a witness, and uses neither the aggregation nor the pruning. For every L ≤ 42 (log code/brute_check.txt, driver code/run_brute_check.sh):

- (counts) for every h ≥ 2 and t ≤ L, the number of prefixes whose first step is up and which first reach height h at time t is the same in the brute force and in tsolve.c compiled with -DCOUNT, which removes the pruning and weights each detour (k, a) by the number of negative Dyck paths of semilength k − 1 and area a (the default build is unchanged by this option; no such path has an area outside {m, m + 2, …, m²});
- (dip bound) at every node (t, u, c) of the brute-force tree, the largest height reached by time L below the node is at most c + R(L − t − (c − u)), with R taken from the same enumeration;
- (reach) the brute force gives R(L) for L ≤ 42, including plays whose first step is down; in particular T(2), …, T(6) = 2, 5, 14, 29, 42, so T(6) is confirmed independently of tsolve.c.

In addition the pruned search reports "reached" at every L ∈ {T(H), T(H) + 2, …, T(H) + 20} for H = 2, …, 6. These checks exercise the aggregation, the witness bookkeeping and the pruning rule on all plays of length at most 42; at the lengths 53–67 of the final search they are covered only by the shared program logic.


## 5. Reduction to local inequalities

### 5.1 Removing Type II

Lemma C states that a Type II height q forces at least three downs from q + 1, so c(q + 1) ≥ 2. Put

  c′(h) = c(h) − 2·[h − 1 ∈ T_2] ≥ 0.

Then Σ_h c′(h) = 4D_0 + D_1 − 2|T_2|, and 2D_2 ≤ 4D_0 + D_1 is equivalent to

  Σ_h c′(h) ≥ 2|T_1|.   (★)

The Type II heights have thus been paid for, and only the Type I heights remain as *senders*: each sender must find 2 units of c′ on average.

### 5.2 Local certificates

Let 𝓘 be a finite list of inequalities anchored at a sender x. An inequality I = (lo, hi, v, R_I, κ_I) with R_I ⊂ {1, 2, …} and coefficients κ_I(j) ∈ (0, 1] for lo ≤ j ≤ hi reads: if x ∈ T_1 and x + R_I ⊂ T_1, then Σ_{j = lo}^{hi} κ_I(j) c′(x + j) ≥ v. (The inequalities of §5.3 have κ ≡ 1, but several of them also require that certain heights are not senders, or have senders below the anchor, which this format does not cover.) The reduction theorem of §5.3 does not use the certificates of this subsection; they are kept because versions 1 and 2 relied on them and because they allow fractional coefficients. No condition on where the interval lies is needed, because c′ ≥ 0 at every height and (★) is a sum over all heights.

**Proposition 5.1 (local certificate).** Let R ≥ 1. Suppose there are weights y(P, I) ≥ 0 and shares σ(P, I, o) ≥ 0 for o ∈ {0} ∪ R_I, indexed by the local pattern P = (S − x) ∩ [−R, R] of the anchor, such that

1. Σ_o σ(P, I, o) ≤ v_I · y(P, I) for all P, I;
2. for every finite S ⊂ ℤ and every h ∈ ℤ, Σ_{x ∈ S} Σ_{I : x + lo_I ≤ h ≤ x + hi_I} κ_I(h − x) y(P_x, I) ≤ 1;
3. for every finite S and every z ∈ S, Σ_{x ∈ S} Σ_{I : z − x ∈ {0} ∪ R_I, x + R_I ⊂ S} σ(P_x, I, z − x) ≥ 2.
If all inequalities of 𝓘 hold for a word, then (★) holds.

*Proof.* With S = T_1, let A(S) = {(x, I) : x ∈ S, x + R_I ⊂ S} be the applicable pairs; every sum over (x, I) below runs over A(S) only. Then
Σ_h c′(h) ≥ Σ_h c′(h) Σ_{(x, I) ∋ h} κ_I(h − x) y(P_x, I) = Σ_{(x, I)} y(P_x, I) Σ_{j} κ_I(j) c′(x + j) ≥ Σ_{(x, I)} y(P_x, I) v_I ≥ Σ_{(x, I)} Σ_o σ(P_x, I, o) ≥ 2|S|,
using c′ ≥ 0 and condition 2 (dropping the pairs outside A(S) only lowers the coverage, since every term is nonnegative), the inequalities (each pair in A(S) satisfies their hypothesis), condition 1, and condition 3 (after regrouping the shares by their receiver z = x + o, which lies in S because x + R_I ⊂ S). The heights x + j where c′ is counted may lie outside S; only the receivers must be senders. ∎

Assume every R_I is finite and put M = max({0} ∪ ⋃_I R_I). Conditions 2 and 3 involve only S ∩ [h − max hi − R, h − min lo + R] and S ∩ [z − M − R, z + max(R, M)] respectively (the share with o = 0 has x = z, and deciding x + R_I ⊂ S may need z + M), so they are finitely many linear constraints, and a certificate is a solution of a linear program. In versions 1 and 2 we solved it with HiGHS (code/localdual.py) and verified the solution in exact integer arithmetic (code/exactcheck.py: weights scaled by 10⁶ and rounded down, shares scaled by 0.995 and clipped to v·y), and independently on random long sender sets (code/verifydual.py).

The sums in the proof run over all heights, and c′ ≥ 0 holds at every height, so intervals may reach or pass the topmost sender. (An earlier version of this section required lo ≥ −5 and hi ≤ max R_I − 1. The only evidence for that requirement was an assertion in our random checker that enforced it, not a failure of the argument.)

### 5.3 The reduction theorem

Throughout this subsection S = T_1 is the set of senders and all inequalities have κ ≡ 1. Each inequality has an *anchor* x, a hypothesis on which of the heights near x are senders, an interval of heights and a value:

| name | senders | not senders | interval | value |
|---|---|---|---|---|
| (S) | x | | [x − 5, x − 1] | 3 |
| (B_1°) | x, x + 1 | x − 1 | [x − 5, x] | 8 |
| (B_2) | x, x + 2 | x + 1 | [x − 5, x + 1] | 8 |
| (B_3) | x, x + 3 | x + 1, x + 2 | [x − 5, x + 2] | 6 |
| (B_4) | x, x + 4 | x + 1, x + 2, x + 3 | [x − 5, x + 3] | 6 |
| (C) | x, x + 1, x + 2 | | [x − 5, x + 1] | 14 |
| (f) | x − 2, x − 1, x, x + 1 | | [x − 5, x] | 12 |
| (q11) | x − 2, x, x + 1 | x − 1 | [x − 6, x] | 11 |
| (b10) | x − 3, x, x + 1 | x − 1, x − 2 | [x − 7, x] | 10 |

The row (q11), for example, reads: if x − 2, x, x + 1 ∈ S and x − 1 ∉ S, then Σ_{h = x−6}^{x} c′(h) ≥ 11. Nothing is assumed about the heights not mentioned in a row, and nothing about T_2. Every interval ends one level below the highest sender of its row, and starts at most nine levels below it.

**Theorem 5.2 (computer-assisted).** If a word satisfies the nine inequalities of the table at all anchors where their hypotheses hold, then (★) holds for it. Consequently, if the nine inequalities hold for every sign word, then W ≤ (4/3)D for every sign word.

**Corollary 5.3 (known [A1]; here computer-assisted and not formalised).** W ≤ (4/3)D for every sign word. This follows from Theorem 5.2 and the nine inequalities, which are proved in §6; what the proofs rest on is described in §6.4 and §6.7.

*Proof.* Call an *instance* a triple (lo, hi, v) such that one of the nine inequalities, applied at an anchor where its hypothesis is satisfied, reads Σ_{lo}^{hi} c′ ≥ v. If instances with pairwise disjoint intervals have values v_1, …, v_k, then Σ_h c′(h) ≥ v_1 + ⋯ + v_k, because c′ ≥ 0 at every height (§5.1). So it suffices to show that for every nonempty finite S ⊂ ℤ the largest total value M(S) of a family of pairwise disjoint instances is at least 2|S|. This is a statement about finite sets of integers only; words no longer enter.

For j ∈ ℤ let Q(j) be the largest total value of a family of pairwise disjoint instances contained in (−∞, j]. Every instance ends at p − 1 for a sender p (the highest sender of its row), so Q(p − 1) = Q(p − 2) if p ∉ S, and

Q(p − 1) = max( Q(p − 2), max { Q(lo − 1) + v : (lo, p − 1, v) an instance } )  if p ∈ S,

the usual recursion for weighted interval scheduling. The instances ending at p − 1 have lo ≥ p − 9, and which of them exist is determined by the membership in S of p − 1, …, p − 4 (the lowest height that a hypothesis mentions is x − 3 = p − 4 in (b10) and x = p − 4 in (B_4)). Hence the step that decides whether p ∈ S depends only on the *state* before it, which consists of the four bits [p − i ∈ S], i = 1, …, 4, and the eight differences d_i = Q(p − 2 − i) − Q(p − 2), i = 1, …, 8 (so that Q(lo − 1) − Q(p − 2) = d_{p − 1 − lo} with p − 1 − lo ≤ 8), together with the choice a = [p ∈ S]: writing Δ = Q(p − 1) − Q(p − 2) ≥ 0, the recursion gives Δ as the larger of 0 and the numbers d_{p − 1 − lo} + v over the instances ending at p − 1 (Δ = 0 if a = 0), the new bits are a and the first three old ones, and the new differences are −Δ, d_1 − Δ, …, d_7 − Δ. Attach to the step the weight w = Δ − 2a, which again depends only on the state and on a, and not on how the state was reached. Below min S no instance exists, so Q = 0 there and every S starts from the state σ_0 with all bits and all differences zero; reading the heights upwards through p = max S, the set S traces a walk from σ_0 in the graph of states whose total weight is Q(max S − 1) − 2|S| = M(S) − 2|S| (every instance ends at or below max S − 1).

It remains to show that no walk from σ_0 has negative total weight. We explore the states reachable from σ_0 and keep for each state σ a label δ(σ), the smallest total weight of a walk found so far that leads to it, with δ(σ_0) = 0; a state is explored again whenever its label decreases (code/v5/witness9.py). The set of reachable states is not known to be finite in advance; the program stops with a failure as soon as a label would become negative, and otherwise runs until no label changes. It ran to the end, with 52,958 states (the minimum label is 0). At termination every step σ → σ′ of weight w out of a reached state leads to a reached state and satisfies δ(σ′) ≤ δ(σ) + w, and δ(σ_0) = 0 (labels only decrease, and none became negative). So by induction on its length every walk from σ_0 to a state σ has total weight ≥ δ(σ) ≥ 0. (Had there been a reachable cycle of negative weight, the exploration would not have terminated.) Therefore M(S) ≥ 2|S| for every nonempty finite S. ∎

*Checks of the exploration.* They guard against a programming error and do not replace the proof. (i) Our program (code/v5/witness9.py) is the one written by another session (code/last2/closure2.py) with the path to each state recorded; a reviewing agent wrote the exploration again from the table (code/last2/check/myclosure.py). Both keep six membership bits and reach 62,158 states with minimum label 0 for the nine inequalities (in closure2.py this is the line that omits (a9)); six bits give a valid proof as well. The count 52,958 with four bits comes from witness9.py alone. A third program, in C++ (code/last2/closure.cpp with code/v4solve/pack.hpp), treats the variant of §5.4 with (a9), and agrees there with the other two (57,478 states). (ii) M(S) was computed from the definition for all 32,768 sets S ⊂ {0, …, 15} containing 0; the smallest value of M(S) − 2|S| is 0, attained for example at S = {0, 1, 3, 5} (code/v5/witness9.py), and the reviewing agent did the same for the sets S ⊂ {0, …, 14} and for 20,000 random subsets of {0, …, n − 1}, 10 ≤ n ≤ 120, of density 0.2 to 0.8.

**Optimality within the family.** The matrix whose rows are the indicator vectors of the instances (columns indexed by the finitely many heights that lie in some instance) has the consecutive-ones property and is therefore totally unimodular. Consider the linear program "minimise Σ_h f(h) subject to f ≥ 0 and Σ_{lo}^{hi} f ≥ v for every instance" and its dual "maximise Σ v_I y_I subject to y ≥ 0 and, for every height h, Σ_{I ∋ h} y_I ≤ 1". Both are feasible, so they have the same optimal value. By total unimodularity the dual polyhedron has integral vertices, that is, 0–1 vectors, and these are exactly the families of pairwise disjoint instances; the dual optimum is therefore M(S). Hence M(S) equals the minimum of Σ_h f(h) over all f ≥ 0 that satisfy every instance, and, the values being integers and the matrix the same, the minimum is attained by an integer-valued f. If M(S) < 2|S| for some S, there is thus a nonnegative integer-valued function f that satisfies all inequalities of the family and violates (★), and no argument that uses only c′ ≥ 0 and these inequalities can prove (★) for that S. (Such an f need not be the c′ of a word.) Lowering a single value by 1 and keeping the others gives the following sets, found by the same exploration and confirmed from the definition (code/v5/witness9.py):

| lowered | S | M(S) | twice the size of S |
|---|---|---|---|
| (B_1°) to 7 | {0, 4, 5, 7, 9, 10, 12, 13, 16, 17, 20} | 21 | 22 |
| (B_2) to 7 | {0, 2, 4, 6} | 7 | 8 |
| (B_3) to 5 | {0, 3, 6, 9, 12, 15} | 11 | 12 |
| (B_4) to 5 | {0, 4, 7, 11, 14, 18} | 11 | 12 |
| (C) to 13 | {0, 1, …, 6, 8, 10, 11, …, 15, 17} | 29 | 30 |
| (f) to 11 | {0, 3, 4, …, 9, 11, 14, 17, 18, …, 23, 25} | 35 | 36 |
| (b10) to 9 | {0, 3, 4, 6, 8, 11, 14, 17, 18, 20, 22, 25} | 23 | 24 |

So with any one of these seven values lowered by 1, (★) no longer follows from c′ ≥ 0, the integrality of c′ and the nine inequalities alone. (This is a statement about the deduction, not about words: we do not know whether these sets and functions come from sign words.) Since c′ is integer-valued, lowering a value by less than 1 does not change the inequality, so 1 is the meaningful step. The other two values are not minimal: the exploration also succeeds with 2 in the place of 3 for (S), and with 10 in the place of 11 for (q11). We keep 3 and 11 because the inequalities are proved with these values. Each of the nine inequalities is needed: without (S), (B_1°), (B_2), (B_3), (B_4) the sets {0}, {0, 1}, {0, 2}, {0, 3}, {0, 4} have M < 2|S|, and without (C), (f), (q11), (b10) the sets {0, 1, 2, 4, 5, 6}, {0, 2, 3, …, 8, 11}, {0, 2, 3, 5, 6, 8}, {0, 3, 4, 6, 8, 9, 12, 13, 16} have M = 2|S| − 1.

**Comparison with versions 2 and 4.** Versions 1 and 2 of this paper deduced (★) from a certificate in the sense of Proposition 5.1 with R = 4, found by linear programming and checked in exact integer arithmetic (code/localdual.py, code/exactcheck.py, code/verifydual.py). That route needed (b_1, b_2, b_3, b_4) = (8, 8, 7, 8), 16 for (C), and 14 for each of the five triple shapes {0,1,3}, {0,1,4}, {0,2,3}, {0,2,4}, {0,3,4}. A certificate of Proposition 5.1 fixes the weight of an instance from the pattern of S within distance R of its anchor, whereas the proof above chooses the disjoint family with knowledge of the whole of S; by the duality just described the latter is the best possible use of a given family of interval inequalities with κ ≡ 1. The idea of replacing the local certificate by a dynamic programme over disjoint instances, and a first list of values, were proposed by ChatGPT (OpenAI) in a review of version 2 that Tomoyoshi Hirata commissioned. Versions 3 and 4 used the family (S), (B_1°), (B_2), (B_3), (B_4), (C) with the values above and two further inequalities,

- (T_{013}): if x, x + 1, x + 3 ∈ S, then Σ_{x−5}^{x+2} c′ ≥ 14;
- (T_{014}): if x, x + 1, x + 4 ∈ S, then Σ_{x−5}^{x+3} c′ ≥ 12,

for which the exploration ends with 65,740 states (Theorem 5.2 of version 4). That theorem remains correct, but we have no proof of (T_{013}) and (T_{014}); the smallest sums in our words are 29 and 15. The present family was found by one of the sessions preparing version 5, which looked for inequalities whose intervals end below a pair of adjacent senders, so that the program written for (B_1°) and (C) applies to them, and tested candidate families by the exploration above (code/v4solve/a9b.cpp, code/last2/closure.cpp).

### 5.4 Variants of the family

*The hypothesis on x − 1.* The proofs of (B_2), (B_3), (B_4) and (C) assume nothing about x − 1, and Theorem 5.2 uses this. If (B_3) is applied only when x − 1 ∉ S, the nine inequalities no longer suffice (S = {0, 1, 3, 5, 6, 9} has M = 11), but they do together with

- (a9): if x − 2, x, x + 1 ∈ S and x − 1 ∉ S, then Σ_{x−5}^{x} c′ ≥ 9,

which has the hypothesis of (q11) and a shorter interval (57,478 states with six bits; code/last2/closure2.py). (a9) is proved with the same program as (q11) (§6.7), and 9 is its best value: for the word of code/v4solve/sharp9.py, with T_1 − x = {−4, −2, 0, 1} and T_2 − x = {−5}, the sum is exactly 9. In particular the pattern of (q11) does not give more than 9 on the six heights [x − 5, x], and with 9 there in the place of (q11) the exploration fails; this is why the interval of (q11) is longer than those of the other inequalities.

*Another inequality in the place of (b10).* The exploration also succeeds (61,256 states with six bits; code/v5/variants.py) with (b10) replaced by

- (B_1^{−3}): if x − 3, x, x + 1 ∈ S and x − 1, x − 2 ∉ S, then Σ_{x−5}^{x} c′ ≥ 9.

An extension of the program for (B_1°) finds no survivor for this inequality (code/v4solve/cases/), but that computation has only been looked at briefly (the changes to the program), and we do not use it. The statement (B_1^{−2}): if x − 2, x, x + 1 ∈ S and x − 1 ∉ S, then Σ_{x−5}^{x} c′ ≥ 10, which an earlier draft of this family required, is false: it is (a9) with 10 instead of 9, and the word of sharp9.py has sum 9.

*The families of version 4.* §5.4 of version 4 listed two smaller families, of seven and of six inequalities with larger values, among them (B_1°) with the values 9 and 10. Both families are false, since (B_1°) is attained with the value 8 (§6.4). Proposition 5.4 of version 4 (fewer than six inequalities of that kind do not suffice) referred to those families and is not repeated here.

## 6. Proofs of the local inequalities

### 6.1 Tools

Throughout, *Type II-free near x* means that T_2 contains no height of the stated range. A *unit* at height h is a contribution to c(h): an uncharged down gives 4 units, a once-charged down 1, a D_2-down none. Units of different downs add, so lower bounds are proved by exhibiting distinct downs (distinct in height or in time).

Lemmas A–D are those of §3.2. In terms of c, Lemma C says that a Type II height q forces m(q + 1) ≥ 3, of which at most one down is a D_2-down (Lemma A), so c(q + 1) ≥ 2 and c′ ≥ 0 (§5.1). Lemma B is used below in the following general form, with the same proof: if τ = f_{h+2} − 1 is the record up into h + 2 and [σ, τ) is any of its windows (u_σ = h), then the number of times of [σ, τ) at height h + 1 equals the area of [σ, τ) below h minus 1, and each of these times is followed by a down from h + 1. No assumption on D_2(h) is needed.

**Lemma F (fresh downs).** Let t be an up from q with a witness s. Every down from a height h ≤ q − 3 inside [s, t) is not B-charged. *Proof.* If h + 2 ≥ 1, the walk has reached h + 2 ≤ q − 1 = u_s by time s, so the record up into h + 2, at time f_{h+2} − 1 < s, precedes s and charges only earlier downs. If h + 2 ≤ 0, reaching h + 1 from u_0 = 0 needs a down from h + 2, so every later up h + 1 → h + 2 finds a down from h + 2 before it and charges by rule A. ∎

**Lemma F′.** If the walk has reached h + 2 before time t, no down from h at a time ≥ t is B-charged. (Same argument.)

**Separation principle.** Let p_1 < … < p_r < s be times at a common height L with pairwise different sums σ_i = Σ_{[p_i, s)} (u − L). Then each gap [p_i, p_{i+1}) has sum σ_i − σ_{i+1} ≠ 0: a negative gap contains complete excursions below L of positive area, a positive gap contains complete excursions above L. Counting downs in disjoint gaps gives distinct units; since each height has at most one D_2-down (Lemma A), a gap that only offers one-step dips must offer several of them. (The precise counts used are stated where the principle is applied.)

**Lemma TII (a Type II height).** Let q ∈ T_2, τ_q the record up into q + 2 with earliest window [σ_q, τ_q), A_−(q) the area of that window below q (≥ 4), and m_out(q + 1) the number of downs from q + 1 outside the window. Then
  c′(q + 1) = (A_−(q) − 4) + m_out(q + 1) + 3D_0(q + 1) + (1 − D_2(q + 1)),
a sum of four non-negative terms. *Proof.* By Lemma B the number of downs from q + 1 inside the window is A_− − 1. With c = m + 3D_0 − D_2 and m = m_in + m_out, c′(q + 1) = (A_− − 1) + m_out + 3D_0 − D_2 − 2. ∎
Consequences: (a) if q + 2 ≤ p − 2 for a Type I height p, every down from q + 1 inside the window W_p of p lies after τ_q and adds 1 to c′(q + 1); (b) if c′(q + 1) = 0, the walk stays ≥ q + 1 from f_{q+2} on.

**Lemma AA.** If q, q + 1 ∈ T_2 and (c′(q + 1) = 0 or m(q) = 1), then c′(q + 2) ≥ 5. *Proof.* The D_2-down of q + 1 is of Type II, so the step after it is a down from q; under either hypothesis this down is d_q (if c′(q + 1) = 0, Lemma TII gives A_−(q) = 4 and m_out(q + 1) = 0, so the window of q below q consists of the valley of d_q only, and the down from q + 1 just before it is followed by d_q). The valley of d_{q+1} then contains that of d_q, has area ≥ 9 below q + 1 and lies in the record window of q + 1; Lemma TII at q + 1 gives c′(q + 2) ≥ 5. ∎

**Lemma BB.** If q, q + 2 ∈ T_2, then c′(q + 1) ≥ 1. *Proof.* d_{q+2} ≥ f_{q+2} > τ_q and the step after d_{q+2} is a down from q + 1 outside the window of q; Lemma TII. ∎

**Constraint 1.** If m(h) = 1 and the down from h is a Type I D_2-down, then no down from h + 2 is A-charged; in particular D_2(h + 2) = 0. *Proof.* Let d_h be that down; d_h < f_{h+2}. A down d from h + 2 comes after f_{h+2}, and an up h + 1 → h + 2 that A-charges it has a witness s at height h after f_h. After f_h the only time below h is d_h + 1, and the window sum −1 needs a negative term, so s ≤ d_h; then the window contains the record up into h + 2 (at h + 1, value +1 relative to h) and d (+2), and the sum is ≥ −1 + 1 + 2 > −1. ∎

### 6.2 The single inequality (S), Type II-free part

**Proposition 6.1.** Let x ∈ T_1 and suppose T_2 ∩ [x − 6, x − 2] = ∅. Then Σ_{h=x−5}^{x−1} c′(h) ≥ 3.

This is weaker than Lemma I1 of our notes (value 4, with a longer proof), but (S) only needs 3. The Type II cases are treated in §6.3.

*Proof.* No height of [x − 6, x − 2] is in T_2, so c′ = c on [x − 5, x − 1], and every D_2-down from a height h ∈ [x − 5, x − 2] is of Type I. A down from h that opens an excursion below h of depth ≥ 2 is followed by a second down, so it is not of Type I; hence it is not a D_2-down (†). (The proof uses (†) only at x − 2, x − 3, x − 4, and the absence of Type II only there and at x − 5; at x − 1 it uses only Lemma A.) Let d = d_x, let s be the earliest witness of the up d + 1 (so u_s = x − 2) and W = [s, d]. By Lemma D, W has area ≥ 4 below x − 2. Its excursions below x − 2 are complete, since u_s = x − 2 and u_d = x.

(a) Every excursion of W below x − 2 is a one-step dip. There are at least four of them, so m(x − 2) ≥ 4, and as at most one down from x − 2 is a D_2-down (Lemma A), c(x − 2) ≥ 3.

Otherwise let V be an excursion of W below x − 2 of greatest depth and e_0 its first down (from x − 2); by (†), e_0 is not a D_2-down and gives a unit at x − 2.

(b) V reaches x − 5. Let f be the first down from x − 3 of a sub-excursion of V below x − 3 that reaches x − 5, and g a down from x − 4 inside that sub-excursion. By (†), f is not a D_2-down. By Lemma F (the up d + 1 is from q = x − 1 with witness s, and x − 4 = q − 3), g is not B-charged, so it is charged at most once. The downs e_0, f, g give units at three different heights.

(c) V reaches x − 4 but not x − 5. Then V consists of the down e_0, k ≥ 1 one-step dips from x − 3 to x − 4, and the return to x − 2; its area below x − 2 is 3k + 1.

- k ≥ 3: at least two of the dips are not D_2-downs, so c(x − 3) ≥ 2.
- k = 2: if neither dip is a D_2-down, c(x − 3) ≥ 2. If one is, it is a Type I D_2-down from x − 3, and Lemma D at p = x − 3 gives m(x − 5) ≥ 1; a single down from x − 5 that is a D_2-down would make x − 5 a Type II height, which is excluded, so c(x − 5) ≥ 1. With the other dip and e_0 the sum is ≥ 3.
- k = 1: V = (x − 2, x − 3, x − 4, x − 3, x − 2) starting at time e_0, and its only dip f = e_0 + 1 gives a unit at x − 3 if it is not a D_2-down, and otherwise (Type I) a unit at x − 5 as in the case k = 2. A third unit comes from the charge of e_0, which is charged at most once:
    - e_0 uncharged: e_0 alone gives 4 units at x − 2.
    - e_0 B-charged: it lies in a window [σ, τ) of the record up τ into x, so σ ≤ e_0 < τ; V stays at heights ≤ x − 2 < u_τ, so τ is not inside V and V ⊂ [σ, τ). The window has area ≥ 4 below x − 2, so Lemma B in its general form (§6.1) gives at least three times at height x − 1 inside it, each followed by a down from x − 1. At most one of them is a D_2-down, so c(x − 1) ≥ 2.
    - e_0 A-charged: it is charged by the first up from x − 3 after it, which is r = e_0 + 3. Let w be a witness of r; u_w = x − 4. Relative to x − 4 the times e_0, e_0 + 1, e_0 + 2 contribute 2 + 1 + 0, and w ≠ e_0 + 2 (that would give the sum 0), so w < e_0 and Σ_{[w, e_0)} (u − (x − 4)) = −4. The walk goes from x − 4 at time w to x − 2 at time e_0, so some time of (w, e_0) is at x − 3; hence [w, e_0) has area ≥ 5 below x − 4, in complete excursions. If all of them are one-step dips, m(x − 4) ≥ 5 and c(x − 4) ≥ 4. Otherwise one of them has depth ≥ 2, and its first down is not a D_2-down by (†), so c(x − 4) ≥ 1.

    In the last two cases the third unit lies at x − 1 or x − 4, different from the heights of the first two. ∎

*Remark.* Under the hypothesis of Proposition 6.1 with also x − 1 ∉ T_2, Lemma I1 of our notes (a longer argument) gives Σ_{x−5}^{x−1} c ≥ 4, attained by agy's word w84; the value 3 occurs in our data only with a Type II height in [x − 6, x − 1] (§6.3). We prove only 3 here because (S) needs no more.

### 6.3 The single inequality (S) with Type II heights nearby

Let x ∈ T_1 and Q = T_2 ∩ [x − 6, x − 2]. Proposition 6.1 is the case Q = ∅ (it allows x − 1 ∈ T_2). We keep its notation: d = d_x, s the earliest witness of d + 1, W = [s, d]; when the deepest excursions of W below x − 2 have depth exactly 2, V is one of them, e_0 its first down and k the number of its dips from x − 3, as in case (c) of §6.2. Note s ≥ f_{x−2}.

**Further tools.**

(O1) If q ∈ T_2, every down from q + 1 at a time ≥ f_{q+2} adds 1 to c′(q + 1): it lies outside the window of q, so it counts in m_out(q + 1) in Lemma TII. For q ≤ x − 4 this applies to every down from q + 1 in W.

(O2) A down from h that is followed by another down is not of Type I; so it is a D_2-down only if h ∈ T_2, and then it is d_h. (This is (†) of §6.2.)

**Lemma S (a tight Type II window).** Let q ∈ T_2 with A_−(q) = 4, and let [σ_q, τ_q) be the earliest window of the record up τ_q into q + 2. Then [σ_q, τ_q) is the concatenation, in some order, of three up-dips (q, q + 1) and the valley (q, q − 1, q − 2, q − 1) of d_q, followed by one time at height q. If v < τ_q is a time at height q + 1, then
  Σ_{[v, τ_q)} (u − (q + 1)) = −(1 + b(v) + 8·[the valley comes after v]) if v ≥ σ_q (v is then the top of an up-dip), and ≤ −12 if v < σ_q,
where b(v) is the number of up-dips that begin after v; so the sum lies in {−1, −2, −3} ∪ {−9, −10, −11} ∪ (−∞, −12]. If moreover m_out(q + 1) = 0, in particular if c′(q + 1) = 0, then every down from q + 1 lies in [σ_q, τ_q), the walk stays ≤ q before σ_q and ≥ q + 1 from τ_q on, and every such v is ≥ σ_q.
*Proof.* The window starts at q, ends at τ_q − 1 at height q and stays ≤ q + 1, so it is a sequence of excursions from q followed by one time at q. By Lemma B it has exactly A_− − 1 = 3 times at q + 1, i.e. three up-dips, and area 4 below q. The valley of d_q lies in it (Lemma C) and has area ≥ 4 with u_{d_q + 2} = q − 2, so it is (q, q − 1, q − 2, q − 1) and there is no other excursion below q. Relative to q + 1 an up-dip contributes −1, the valley −8 and the final time −1, in total −12; and before τ_q the walk is ≤ q + 1, so Σ_{[v, σ_q)} ≤ 0 when v < σ_q. If m_out(q + 1) = 0, going below q + 1 after τ_q needs a down from q + 1 outside the window, and so does a time at q + 1 before σ_q (q + 2 is not reached yet). Lemma TII shows that c′(q + 1) = 0 implies A_−(q) = 4 and m_out(q + 1) = 0. ∎

**Lemma G (Lemma D for a late down).** Let p ∈ T_1 with d_p > f_{p+1}. Then c(p − 2) ≥ 1, or p − 2 ∈ T_2, m(p − 2) = 1 and c′(p − 1) ≥ 5.
*Proof.* By Lemma D, m(p − 2) ≥ 1, and if c(p − 2) = 0 then m(p − 2) = 1 and p − 2 is of Type II. (Here p − 2 carries a D_2-down, so p − 2 ≥ −1 by the argument of Lemma F, and p ≥ 1; thus u_{f_p − 1} = p − 1.) Let s_1 (height p − 2) be the witness of d_p + 1 used in Lemma D. The window [s_1, d_p] contains a time below p − 2; after f_{p−2} every such time lies in the valley of d_{p−2}, the only down from p − 2, and that valley ends before f_p − 1. So s_1 < f_p − 1, and the window contains the distinct times f_p − 1, f_p, f_{p+1}, d_p, at heights p − 1, p, p + 1, p. They contribute 1 + 2 + 3 + 2 = 8 relative to p − 2, so the window has area ≥ 9 below p − 2, all of it in the valley of d_{p−2}. Hence A_−(p − 2) ≥ 9, and Lemma TII gives c′(p − 1) ≥ 5. ∎

**Lemma H.** Let q ∈ T_2 with c′(q + 1) = 0 and c(q) = 0. Then no down from q + 2 at a time after f_{q+3} is A-charged.
*Proof.* c(q) = 0 forces m(q) = 1. Let r be an up from q + 1 that A-charges such a down f (r > f), and w a witness of r, at height q; so w ≥ f_q, and w < τ_q because the walk is ≥ q + 1 from τ_q on (Lemma S). The window [w, r) contains τ_q, f_{q+2}, f_{q+3} and f, which contribute 1 + 2 + 3 + 2 = 8 relative to q, and no other time of it contributes negatively except its times below q. These lie after f_q, hence in the valley of d_q, which has area 4 (Lemma S). So the window sum is ≥ 4, not −1. ∎

**Proposition 6.2.** Let x ∈ T_1 with |Q| = 1. Then Σ_{h=x−5}^{x−1} c′(h) ≥ 3.

*Proof.* Let Q = {q}. On [x − 5, x − 1], c′ = c except c′(q + 1) = c(q + 1) − 2, and (O2) shows that a down followed by a down is not a D_2-down at every height of [x − 5, x − 2] other than q. We follow the proof of Proposition 6.1 and give the changes.

*q = x − 6.* Only c′(x − 5) changes, and (†) holds at x − 2, …, x − 5. Proposition 6.1 uses a unit at x − 5 only in case (c) with k ∈ {1, 2}, when a dip f from x − 3 in V is a D_2-down; it comes from Lemma D at p = x − 3. If c′(x − 5) ≥ 1, that unit is still there. Suppose c′(x − 5) = 0. We show that e_0 is not A-charged. Then e_0 is uncharged (4 units at x − 2) or B-charged, and then c(x − 1) ≥ 2 as in §6.2 (the argument there needs only that V has area 3k + 1 ≥ 4 below x − 2); with e_0 the sum is ≥ 3.
Let s_1 (height x − 5) be the witness of f + 1. By Lemma D the window [s_1, f] goes below x − 5, which by Lemma S (q = x − 6) happens only before τ_{x−6} = f_{x−4} − 1. So s_1 is the top of an up-dip of the window of x − 6, and Σ_{[s_1, τ_{x−6})} (u − (x − 5)) ≥ −11, hence Σ_{[τ_{x−6}, f]} (u − (x − 5)) ≤ 10. Suppose e_0 were A-charged by the return r of V, with witness w at height x − 4. The times of [e_0, r) contribute k + 2 relative to x − 4, and a time of V at height x − 4 cannot be a witness (the sum from it to r is ≥ 0), so w < e_0 and Σ_{[w, e_0)} (u − (x − 4)) = −(k + 3). The walk stays ≥ x − 5 after τ_{x−6}, and w ≥ f_{x−4} > τ_{x−6}, so the area of [w, e_0) below x − 4 consists of at least k + 3 ≥ 4 one-step dips to x − 5, each followed by a time at x − 4 in (w, e_0). These times, together with f_{x−4}, f_{x−3}, f_{x−2} and f, give Σ_{[τ_{x−6}, f]} (u − (x − 5)) ≥ 4 + 1 + 2 + 3 + 2 = 12 > 10, a contradiction.

*q = x − 4.* Only c′(x − 3) changes; by (O1) every down from x − 3 in W adds 1 to c′(x − 3), whether or not it is a D_2-down. (†) holds at x − 2 and x − 3, and at x − 4 for every down except d_{x−4}, which lies before f_{x−2} ≤ s. Case (a) is unchanged. In (b), e_0, f and g give units at x − 2, x − 3 (by (O1)) and x − 4 (g is not B-charged by Lemma F). In (c) the dips give c′(x − 3) ≥ k, which settles k ≥ 2 with e_0. For k = 1 the third unit comes from the charge of e_0 as in §6.2, except in the A-charged case when the area ≥ 5 of [w, e_0) below x − 4 is not carried by one-step dips and its deep excursion is opened by d_{x−4}. If [w, e_0) has another excursion below x − 4, that excursion's first down is not a D_2-down (Lemma A) and gives a unit at x − 4. Otherwise the whole area lies in the valley of d_{x−4}, so A_−(x − 4) ≥ 5, and Lemma TII gives c′(x − 3) ≥ (A_− − 4) + m_out(x − 3) ≥ 1 + 1.

*q = x − 5.* Only c′(x − 4) changes; by (O1) every down from x − 4 at a time ≥ f_{x−3} adds 1 to c′(x − 4). (†) holds at x − 2, x − 3, x − 4. Cases (a) and (b) go through (in (b), g lies in W). In (c), when a dip f from x − 3 is a D_2-down, Lemma G (p = x − 3; f > s ≥ f_{x−2}) replaces Lemma D: c(x − 5) ≥ 1 or c′(x − 4) ≥ 5. This settles k ≥ 2, and k = 1 unless e_0 is A-charged. So let k = 1 and let w (height x − 4) witness the return of V, with Σ_{[w, e_0)} (u − (x − 4)) = −4. Besides e_0 we have a second unit: f if it is not a D_2-down, otherwise c(x − 5) ≥ 1 by Lemma G (or c′(x − 4) ≥ 5, which ends the proof). A third unit is at hand if c′(x − 4) ≥ 1, or if f is not a D_2-down and c(x − 5) ≥ 1; in particular if w ≥ f_{x−3}, since then the excursions of [w, e_0) below x − 4 open with downs from x − 4 counted by (O1). If f is not a D_2-down, c(x − 5) = 0 and c′(x − 4) = 0, then by Lemma H (q = x − 5) f is not A-charged, and if it is uncharged it gives 4 units. So we may assume: w < f_{x−3}, c′(x − 4) = 0, and f is B-charged (a D_2-down, or charged once by rule B). We find a down from x − 2 other than e_0 that is not a D_2-down.
Write τ = τ_{x−5} = f_{x−3} − 1 and S_2 = Σ_{[f_{x−3}, e_0)} (u − (x − 4)). By Lemma S, the walk is ≥ x − 4 from τ on, so S_2 ≥ 1 and w ≠ τ; thus w is the top of an up-dip of the window of x − 5, and S_2 = −4 − Σ_{[w, τ)} (u − (x − 4)) = b(w) − 3 + 8·[valley after w]. Hence the valley comes after w and S_2 = 5 + b(w). Next, c′(x − 4) = 0 gives D_2(x − 4) = 1 (Lemma TII), and by Lemma S its D_2-down is one of the three up-dip downs. It is B-charged by the record up τ′ = f_{x−2} − 1 into x − 2, whose witness σ′ ≤ d_{x−4} at height x − 4 is the top of an up-dip. Put P = Σ_{[f_{x−3}, τ′)} (u − (x − 4)) ≥ 0. The window sum gives −1 = −(1 + b(σ′) + 8·[valley after σ′]) + P. Since τ′ < f_{x−2} ≤ e_0 and τ′ is at height x − 3, P ≤ S_2 − 1 ≤ 6, so the valley comes before σ′ and P = b(σ′). The up-dip of σ′ begins after w, so b(w) ≥ 1 + b(σ′), and
  Σ_{[f_{x−2}, e_0)} (u − (x − 4)) = S_2 − P − 1 = 4 + b(w) − b(σ′) ≥ 5.
A B-charged down from x − 3 lies before f_{x−1}, so f < f_{x−1} and the walk stays ≤ x − 2 on [f_{x−2}, e_0]. So [f_{x−2}, e_0) is a sequence of n excursions from x − 2 below it, each opened by a down from x − 2 other than e_0, and n ≥ 1 because the sum is positive. If one of them reaches x − 4, its first down is not a D_2-down by (†). Otherwise each is a one-step dip contributing 2 + 1 = 3, so 3n ≥ 5, n ≥ 2, and at most one of these downs is a D_2-down (Lemma A). Either way we get a unit at x − 2 other than e_0.

*q = x − 3.* Now c′(x − 2) = c(x − 2) − 2 = (A_− − 4) + m_out(x − 2) + 3D_0(x − 2) + (1 − D_2(x − 2)) with A_− = A_−(x − 3) (Lemma TII), and c′ = c at the other heights. Assume c′(x − 2) ≤ 2. Then A_− ≤ 6, which forces the valley of d_{x−3} to be (x − 3, x − 4, x − 5, x − 4) (a Type II valley of another shape has area ≥ 7). Let g = d_{x−3} + 1, a down from x − 4.

- Fact 1: c(x − 5) ≥ 1. The return d_{x−3} + 3 A-charges d_{x−3}; its witness w (height x − 5) is not d_{x−3} + 2, so Σ_{[w, d_{x−3})} (u − (x − 5)) = −4 and m(x − 5) ≥ 1. If c(x − 5) = 0, the only down from x − 5 is a D_2-down, of Type I since x − 5 ∉ T_2, and Constraint 1 at x − 5 says that no down from x − 3 is A-charged, contradicting d_{x−3} ∈ D_2.
- Fact 2: if D_2(x − 2) = 1 then c(x − 4) ≥ 1. Otherwise g is the only down from x − 4 and a Type I D_2-down, and Constraint 1 at x − 4 forbids D_2(x − 2) = 1.
- Fact 3: if A_− = 4 and m_out(x − 2) = 0, then c(x − 4) ≥ 1 and g is not a D_2-down. By Lemma S at q = x − 3 the window of x − 3 is j up-dips, the valley, 3 − j up-dips and a final time at x − 3, and the walk is ≥ x − 2 from f_{x−1} − 1 on. If j = 0, then after f_{x−2} the walk is below x − 2 only at three times (at x − 3), so W would have area ≤ 3 below x − 2, against Lemma D. So j ≥ 1, f_{x−2} < g, and g is not B-charged (Lemma F′), hence not a D_2-down.
If c′(x − 2) = 2, Fact 1 gives the third unit. If c′(x − 2) = 1, then either D_2(x − 2) = 1 and Fact 2 applies, or D_2(x − 2) = 0, which forces A_− = 4 and m_out(x − 2) = 0, and Fact 3 applies; with Fact 1 the sum is 3. If c′(x − 2) = 0, all four terms vanish: Fact 3 applies, and x − 2 carries a Type I D_2-down d_{x−2}, one of the up-dip downs. We find area ≥ 4 below x − 4 in an interval I ⊂ [0, g) of complete excursions. If d_{x−2} comes before the valley, take I = [s_{x−2}, d_{x−2}], the window of Lemma D at p = x − 2. If it comes after, the witness s_{x−2} (height x − 4) of d_{x−2} + 1 is not g or g + 2 (the sums from there are ≥ 2), so s_{x−2} < σ_{x−3}, and since the up-dips contribute 3 each and the valley 0 relative to x − 4, Σ_{[s_{x−2}, σ_{x−3})} (u − (x − 4)) ≤ −1 − 3j − 3 ≤ −7; take I = [s_{x−2}, σ_{x−3}). If I contains two downs from x − 4, then m(x − 4) ≥ 3 with g and c(x − 4) ≥ 2. If it contains one, its excursion has area ≥ 4, so it is deep, its first down is not a D_2-down by (†), and with g we again get c(x − 4) ≥ 2. With Fact 1 the sum is ≥ 3.

*q = x − 2.* Now c′(x − 1) = (A_− − 4) + m_out(x − 1) + 3D_0(x − 1) + (1 − D_2(x − 1)) with A_− = A_−(x − 2), and c′ = c on [x − 5, x − 2]. Let V_2 be the valley of d_{x−2}.

- Fact 1: if A_− ≤ 5 and D_2(x − 1) = 1, then c(x − 3) ≥ 1. Here V_2 = (x − 2, x − 3, x − 4, x − 3), and otherwise g = d_{x−2} + 1 would be the only down from x − 3 and a Type I D_2-down, and Constraint 1 at x − 3 would give D_2(x − 1) = 0.
- Fact 2: if V_2 has this shape, then c(x − 4) ≥ 1; if moreover A_− = 4 and m_out(x − 1) = 0, then c(x − 4) + c(x − 5) ≥ 2 or c(x − 4) ≥ 1 and c(x − 2) ≥ 1. The return d_{x−2} + 3 A-charges d_{x−2}; its witness w (height x − 4) satisfies Σ_{[w, d_{x−2})} (u − (x − 4)) = −4, so [w, d_{x−2}) has area ≥ 5 below x − 4: five one-step dips, or a deep excursion whose first down is not a D_2-down. Under the extra conditions Lemma S applies at q = x − 2; let j be the number of up-dips before V_2. The up-dips contribute 5 each relative to x − 4 and w is not in the window, so Σ_{[w, σ_{x−2})} (u − (x − 4)) = −(5j + 4), with u_{σ_{x−2} − 1} = x − 3; the area below x − 4 is ≥ 5j + 5. If j ≥ 1, an area ≥ 10 in excursions below x − 4 gives c(x − 4) + c(x − 5) ≥ 2. If at least two first downs of these excursions are not D_2-downs, we are done. Otherwise, since at most one of them is a D_2-down (Lemma A) and a D_2-down from x − 4 is of Type I and opens a one-step dip, there is an excursion of area ≥ 9 whose first down is not a D_2-down. It is deep, and it contains three dips from x − 5 (area 3k′ + 1 ≥ 9 at depth 2), at least two of them not D_2-downs, or a down from x − 5 followed by a down, which is not a D_2-down by (†); this is the second unit. If j = 0, then σ_{x−2} = d_{x−2}, the walk is ≥ x − 2 from d_{x−2} + 4 on, so s ≤ σ_{x−2}; relative to x − 2 the window of x − 2 contributes −1, the time f_x − 1 contributes 1 and d contributes 2, so Σ_{[s, σ_{x−2})} (u − (x − 2)) ≤ −3, s < σ_{x−2}, and [s, σ_{x−2}) contains a down from x − 2 other than d_{x−2}, so c(x − 2) ≥ 1.
If c′(x − 1) = 0, all four terms vanish, and Facts 1 and 2 give 1 + 2. If c′(x − 1) = 1, exactly one term is 1. If it is A_− − 4, then A_− = 5, D_2(x − 1) = 1 and V_2 has the shape above, so Facts 1 and 2 give 2 more. If it is m_out(x − 1), Facts 1 and 2 give 2 more. If it is 1 − D_2(x − 1), Fact 2 with the extra conditions gives 2 more. If c′(x − 1) ≥ 2, one more unit comes from V_2: a deeper valley has a down from x − 3 followed by a down, which is not a D_2-down by (†); a valley with two dips from x − 3 has a non-D_2 one; and the shape above gives Fact 2. ∎

*Remark.* In the cases q = x − 6 and q = x − 4 the argument above is shorter than the one in our notes (which went through Lemma I1). The minima of the left-hand side over the words we collected and annealed with |Q| = 1 (code/anneal_S_typeII.py, code/anneal_S_branch.py; checked by code/check_S_typeII.py, which also tests the intermediate claims of each case) are 3 (q = x − 6), 3 (x − 5; attained by agy's words, which have x − 1 ∈ T_2; 5 among the words with x − 1 ∉ T_2), 11 (x − 4), 5 (x − 3) and 12 (x − 2). The key step of the case q = x − 5 (k = 1, e_0 A-charged, w < f_{x−3}, c′(x − 4) = 0, f B-charged) occurs in 15 annealed words; the configuration excluded in the case q = x − 6 was approached (all conditions but one) and never reached.

**Several Type II heights.** We use Lemmas AA and BB of §6.1 in the following form.
(AA) If q, q + 1 ∈ T_2, then c′(q + 2) ≥ 5, or c′(q + 1) ≥ 1 and m(q) ≥ 2.
(BB) If q, q + 2 ∈ T_2, then c′(q + 1) ≥ 1; the down d_{q+2} + 1 from q + 1 lies after f_{q+2} and counts by (O1).

**Proposition 6.3 (several Type II heights).** Let x ∈ T_1 with |Q| ≥ 2. Then Σ_{h=x−5}^{x−1} c′(h) ≥ 3.

*Proof.* *max Q = x − 5*, so Q = {x − 6, x − 5}. If c′(x − 5) = 0, (AA) at q = x − 6 gives c′(x − 4) ≥ 5. Otherwise c′(x − 5) ≥ 1, and we follow the case q = x − 5 of Proposition 6.2. There x − 6 ∉ T_2 was used only to turn c(x − 5) ≥ 1 into a unit of c′(x − 5) (after Lemma G, and in the alternative "f is not a D_2-down and c(x − 5) ≥ 1"); here that unit is given, and the rest of the argument finds a further unit at x − 1, …, x − 4 besides e_0.

*max Q = x − 4.* The case q = x − 4 of Proposition 6.2 does not involve x − 5 or x − 6 except through c′(x − 4) = c(x − 4), so it goes through when x − 5 ∉ Q. If x − 5 ∈ Q, (AA) at q = x − 5 gives c′(x − 3) ≥ 5 or c′(x − 4) ≥ 1; in the latter case case (a) gives c(x − 2) ≥ 3, and otherwise e_0, c′(x − 4) ≥ 1 and the first down from x − 3 in V (counted by (O1)) give 3.

*max Q = x − 3.* If c′(x − 2) ≥ 3 we are done. Otherwise, as in Proposition 6.2, the valley of d_{x−3} is (x − 3, x − 4, x − 5, x − 4), and g = d_{x−3} + 1 opens a one-step dip below x − 4.
(i) x − 4 ∈ Q. (AA) at q = x − 4 gives c′(x − 2) ≥ 5 or c′(x − 3) ≥ 1. The down g is followed by an up and the D_2-down of x − 4 is of Type II, so g is not a D_2-down and c(x − 4) ≥ 1; this is a unit of c′(x − 4) if x − 5 ∉ Q, and if x − 5 ∈ Q, (AA) at q = x − 5 gives c′(x − 3) ≥ 5, or c′(x − 4) ≥ 1 and m(x − 5) ≥ 2. A unit at x − 5: if x − 5, x − 6 ∉ Q, Fact 1 of the case q = x − 3 (it uses only x − 5 ∉ T_2 and the shape of the valley); if x − 6 ∈ Q and x − 5 ∉ Q, (BB) at q = x − 6; if x − 5 ∈ Q and x − 6 ∉ Q, m(x − 5) ≥ 2 gives c′(x − 5) = c(x − 5) ≥ 1; if x − 5, x − 6 ∈ Q, (AA) at q = x − 6 gives c′(x − 4) ≥ 5 or c′(x − 5) ≥ 1.
(ii) x − 4 ∉ Q and x − 5 ∈ Q. (BB) at q = x − 5 gives c′(x − 4) ≥ 1 through g. We first show c′(x − 5) + c′(x − 4) ≥ 2. If x − 6 ∈ Q, (AA) at q = x − 6 gives c′(x − 4) ≥ 5 or c′(x − 5) ≥ 1. Otherwise let w (height x − 5) witness the return d_{x−3} + 3; as in Fact 1, Σ_{[w, d_{x−3})} (u − (x − 5)) = −4, and the walk passes x − 4 in between, so [w, d_{x−3}) has area ≥ 5 below x − 5. If m(x − 5) ≥ 2, then c′(x − 5) = c(x − 5) ≥ 1. If m(x − 5) = 1, that area lies in the valley of d_{x−5}, so A_−(x − 5) ≥ 5 and Lemma TII gives c′(x − 4) ≥ 1 + m_out(x − 4) ≥ 2.
So we are done if c′(x − 2) ≥ 1. Let c′(x − 2) = 0 and suppose the sum is ≤ 2. Then c′(x − 5) + c′(x − 4) = 2 and c(x − 3) = 0 (here c′(x − 3) = c(x − 3)). First, A_−(x − 5) = 4. Otherwise c′(x − 4) ≥ (A_− − 4) + 1 ≥ 2 and c′(x − 5) = 0; then x − 6 ∉ Q (by (AA) at x − 6) and c(x − 5) = 0, so m(x − 5) = 1 and A_−(x − 5) is the area of the valley of d_{x−5}, which is 4, 7 or ≥ 9; A_− ≥ 7 gives c′(x − 4) ≥ 4. Second, c(x − 3) = 0 gives m(x − 3) = 1, and c′(x − 2) = 0 gives A_−(x − 3) = 4, m_out(x − 2) = 0, D_0(x − 2) = 0 and D_2(x − 2) = 1 (Lemma TII). By Lemma S at q = x − 3 the window of x − 3 consists of j up-dips, the valley, 3 − j up-dips and a final time, and σ_{x−3} = f_{x−3}: before σ_{x−3} the walk is ≤ x − 3, and at f_{x−3} it can neither go up nor go down, the only down from x − 3 being d_{x−3} ≥ σ_{x−3}. The three up-dip downs are all the downs from x − 2: one D_2-down and two charged once. Only one down from x − 2 is B-charged (by the record up into x), so all three are A-charged. Choose k ∈ {1, 2} with k ≠ j. The block after the k-th up-dip is the (k + 1)-th up-dip, so its down e_k is A-charged by the up at e_k + 1, with a witness w_k at height x − 4. The times of [σ_{x−3}, e_k] at height x − 4 lie in the valley, and from each of them the sum up to e_k + 1 is ≥ 2; so w_k < f_{x−3}. Relative to x − 4 each up-dip contributes 3 and the valley 0, so Σ_{[w_k, f_{x−3})} (u − (x − 4)) = −1 − 3k ∈ {−4, −7}. The time τ_{x−5} = f_{x−3} − 1 is at height x − 4 and w_k ≠ τ_{x−5}, so this sum equals Σ_{[w_k, τ_{x−5})}, which by Lemma S at q = x − 5 lies in {−1, −2, −3} ∪ {−9, −10, −11} ∪ (−∞, −12]. Contradiction.
(iii) Q = {x − 6, x − 3}. Here c′ = c at x − 4, x − 3, x − 1. First, c(x − 4) ≥ 1: otherwise g is the only down from x − 4 and a Type I D_2-down, and Constraint 1 at x − 4 says that no down from x − 2 is A-charged; the window of x − 3 contains at least three downs from x − 2 (Lemma B), at most one of them B-charged, so c(x − 2) ≥ 8 and c′(x − 2) ≥ 6. If c′(x − 5) ≥ 1, the case q = x − 3 of Proposition 6.2 goes through with this unit in place of Fact 1. Let c′(x − 5) = 0, and let w (height x − 5) witness the return d_{x−3} + 3, so that [w, d_{x−3}) has area ≥ 5 below x − 5. If one of its excursions below x − 5 opens at a time ≥ f_{x−4}, (O1) gives c′(x − 5) ≥ 1; so w < τ_{x−6}, and by Lemma S at q = x − 6 the walk is ≥ x − 5 from τ_{x−6} on and S_2 := Σ_{[τ_{x−6}, d_{x−3})} (u − (x − 5)) = −4 − Σ_{[w, τ_{x−6})} (u − (x − 5)) is b(w) − 3 or 5 + b(w); as S_2 ≥ 1 (the time f_{x−4}), S_2 ∈ {5, 6, 7}. On [τ_{x−6}, d_{x−3}) the walk is ≤ x − 2, because d_{x−3} is B-charged and so lies before f_{x−1}.
(iii-a) f_{x−2} > d_{x−3}. Then the window of x − 3 has no up-dip before the valley, so by Fact 3 (its case j = 0) A_−(x − 3) = 4 and m_out(x − 2) = 0 cannot both hold, and c′(x − 2) ≥ 1 by Lemma TII. If d_{x−3} = f_{x−3}, then S_2 is the number of times at x − 4 in [τ_{x−6}, d_{x−3}), and all but the last of them are followed by a down, so c(x − 4) ≥ 3. Otherwise every time at x − 3 in [f_{x−3}, d_{x−3}) is followed by a down, which is not the D_2-down of x − 3, so c(x − 3) ≥ 1. Either way the sum is ≥ 3.
(iii-b) f_{x−2} < d_{x−3}. Then S_2 ≥ 1 + 2 + 3 = 6 from f_{x−4}, f_{x−3}, f_{x−2}, which forces f_{x−2} = f_{x−3} + 1, d_{x−3} = f_{x−2} + 1, and at most one dip below x − 4 in [f_{x−4}, f_{x−3}). If A_−(x − 3) = 4 and m_out(x − 2) = 0, Lemma S at q = x − 3 applies with σ_{x−3} = f_{x−3} (the only other time at x − 3 up to d_{x−3} is d_{x−3} itself, and j = 0 is excluded by Fact 3): the window is the up-dip (f_{x−3}, f_{x−2}), the valley, two more up-dips and a final time. The downs e_2, e_3 of the last two up-dips are not A-charged: a witness at height x − 4 cannot lie in the valley (the sums from there are positive), and one before f_{x−3} would need Σ_{[w′, f_{x−3})} (u − (x − 4)) = −7 or −10, while w′ ≥ f_{x−4} and [f_{x−4}, f_{x−3}) has area ≤ 1 below x − 4. Only one down from x − 2 is B-charged, so one of e_2, e_3 is uncharged, D_0(x − 2) ≥ 1 and c′(x − 2) ≥ 3. Otherwise c′(x − 2) ≥ 1 by Lemma TII, and we are done if c′(x − 2) = 2. If c′(x − 2) = 1, the term equal to 1 in Lemma TII is A_− − 4 or m_out(x − 2), so D_2(x − 2) = 1; let s′ (height x − 4) witness the up d_{x−2} + 1. Lemma D gives area ≥ 4 below x − 4 in [s′, d_{x−2}], after f_{x−4}. Since the walk is ≥ x − 5 from τ_{x−6} on, this area consists of at least four one-step dips, so m(x − 4) ≥ 4, c(x − 4) ≥ 3, and the sum is ≥ 3.

*max Q = x − 2.* If c′(x − 1) ≥ 3 we are done. Otherwise A_−(x − 2) ≤ 6, so the valley of d_{x−2} is (x − 2, x − 3, x − 4, x − 3), and g_2 = d_{x−2} + 1 opens a one-step dip below x − 3. First, c(x − 3) ≥ 1. If x − 3 ∈ T_2, g_2 is not a D_2-down, since the D_2-down of x − 3 is of Type II. If x − 3 ∉ T_2 and c(x − 3) = 0, then g_2 is the only down from x − 3 and a Type I D_2-down, Constraint 1 at x − 3 says that no down from x − 1 is A-charged, and the window of x − 2 contains at least three downs from x − 1 (Lemma B), at most one of them B-charged; so c′(x − 1) ≥ 6. Let w (height x − 4) witness the return d_{x−2} + 3; as in Fact 2 of the case q = x − 2, [w, d_{x−2}) has area ≥ 5 below x − 4.
(iv-a) x − 3 ∈ Q. (AA) at q = x − 3 gives c′(x − 1) ≥ 5, or c′(x − 2) ≥ 1. If x − 4 ∉ Q, c(x − 3) ≥ 1 is a unit of c′(x − 3); if x − 4 ∈ Q, (AA) at q = x − 4 gives c′(x − 2) ≥ 5, or c′(x − 3) ≥ 1 and m(x − 4) ≥ 2. A unit at x − 4: if x − 4 ∈ Q and x − 5 ∉ Q, m(x − 4) ≥ 2 gives c′(x − 4) = c(x − 4) ≥ 1; if x − 4, x − 5 ∈ Q, (AA) at q = x − 5 gives c′(x − 3) ≥ 5 or c′(x − 4) ≥ 1; if x − 4 ∉ Q and x − 5 ∈ Q, (BB) at q = x − 5 gives c′(x − 4) ≥ 1; if x − 4, x − 5 ∉ Q, the area ≥ 5 of [w, d_{x−2}) below x − 4 consists of five one-step dips or contains a deep excursion whose first down is not a D_2-down by (†), so c′(x − 4) = c(x − 4) ≥ 1.
(iv-b) x − 3 ∉ Q and x − 4 ∈ Q. (BB) at q = x − 4 gives c′(x − 3) ≥ 1 through g_2. Next, c′(x − 4) + c′(x − 3) ≥ 2: if x − 5 ∈ Q, (AA) at q = x − 5 gives c′(x − 3) ≥ 5 or c′(x − 4) ≥ 1. If x − 5 ∉ Q, c′(x − 4) = c(x − 4); if one of the excursions of [w, d_{x−2}) below x − 4 opens with a down that is not a D_2-down, c(x − 4) ≥ 1; otherwise there is only one, opened by d_{x−4}, so A_−(x − 4) ≥ 5 and Lemma TII gives c′(x − 3) ≥ 1 + m_out(x − 3) ≥ 2 (g_2 lies after f_{x−2}). For the third unit we may assume c′(x − 1) = 0, so that Lemma S applies at q = x − 2; let j be the number of up-dips before the valley. If j = 0, Fact 2 of the case q = x − 2 gives c′(x − 2) = c(x − 2) ≥ 1. Let j ≥ 1. If x − 5 ∈ Q, (AA) at q = x − 5 gives c′(x − 3) ≥ 5, or c′(x − 4) ≥ 1 and m(x − 5) ≥ 2, hence c(x − 5) ≥ 1; this is a unit of c′(x − 5) if x − 6 ∉ Q, and if x − 6 ∈ Q, (AA) at q = x − 6 gives c′(x − 4) ≥ 5 or c′(x − 5) ≥ 1. If x − 5 ∉ Q, [w, σ_{x−2}) has area ≥ 10 below x − 4 (Fact 2). If the valley of d_{x−4} is one of its excursions and has area ≥ 7, Lemma TII gives c′(x − 3) ≥ 4. Otherwise the other excursions have area ≥ 6; two of them give c(x − 4) ≥ 2 (Lemma A), and a single one is deep, its first down is not a D_2-down, and it contains two dips from x − 5 or a down from x − 5 followed by a down, so c(x − 5) ≥ 1. This is a unit of c′(x − 5) if x − 6 ∉ Q, and if x − 6 ∈ Q, (BB) at q = x − 6 gives c′(x − 5) ≥ 1.
(iv-c) Q = {x − 6, x − 2}. Then c′ = c at x − 4, x − 3, x − 2. The area ≥ 5 of [w, d_{x−2}) gives c(x − 4) ≥ 1 as in (iv-a). For a third unit assume c′(x − 1) = 0; then Lemma S applies at q = x − 2. If j = 0, c(x − 2) ≥ 1 (Fact 2). If j ≥ 1, [w, σ_{x−2}) has area ≥ 10 below x − 4; either two of its excursions open with downs that are not D_2-downs, or one excursion has area ≥ 9 and contains downs from x − 5; these lie after f_{x−4}, so by (O1) they count in c′(x − 5).
(iv-d) Q = {x − 5, x − 2} or {x − 6, x − 5, x − 2}. Here c′(x − 4) = c(x − 4) − 2, and c′ = c at x − 3 and x − 2. We use one more fact. *If Lemma S applies at q = x − 2 (A_−(x − 2) = 4, m_out(x − 1) = 0) with j ≤ 2 up-dips before the valley, then c(x − 2) ≥ 1.* Indeed, after σ_{x−2} the walk is below x − 2 only in the valley and is ≥ x − 1 from τ_{x−2} on, so W reaches below x − 2 only if s ≤ d_{x−2}. Relative to x − 2, the window of x − 2 contributes −1, τ_{x−2} contributes 1 and d contributes 2, so Σ_{[σ_{x−2}, d]} (u − (x − 2)) ≥ 2. If s ≥ σ_{x−2}, then Σ_{[s, d]} ≥ 2 − j ≥ 0, since [σ_{x−2}, s) contains at most the j up-dip tops before the valley; this is not −1. So s < σ_{x−2}, Σ_{[s, σ_{x−2})} ≤ −3, and [s, σ_{x−2}) contains a down from x − 2 other than d_{x−2}.
First we find a unit at x − 4, x − 2 or x − 1. If w ≥ f_{x−3}, the excursions of [w, d_{x−2}) below x − 4 open with downs counted by (O1), so c′(x − 4) ≥ 1. If w < f_{x−3} and c′(x − 4) = c′(x − 1) = c(x − 2) = 0, then Lemma S applies at q = x − 5 and at q = x − 2, and by the fact above j = 3. As in the case q = x − 5 of Proposition 6.2, Lemma S at q = x − 5 gives S_2 := Σ_{[τ_{x−5}, d_{x−2})} (u − (x − 4)) = −4 − Σ_{[w, τ_{x−5})} (u − (x − 4)) ≤ 7. But [τ_{x−5}, d_{x−2}) contains f_{x−3} and the three up-dips of the window of x − 2, which contribute 1 + 3·(2 + 3) = 16. So one of c′(x − 4), c(x − 2), c′(x − 1) is ≥ 1.
Next, a unit at x − 5, or a second unit elsewhere. If x − 6 ∈ Q, (AA) at q = x − 6 gives c′(x − 4) ≥ 5 or c′(x − 5) ≥ 1. Let x − 6 ∉ Q, so c′(x − 5) = c(x − 5); we may assume c(x − 5) = 0, so m(x − 5) = 1 and A_−(x − 5) is the area of the valley of d_{x−5}, which is 4, 7 or ≥ 9; if it is ≥ 7, c′(x − 4) ≥ 3. So the valley has area 4, and the proof of Lemma H shows (it used c′(q + 1) = 0 only to place the witness before τ_q and to bound the area below q by 4; here a witness window has sum −1, so it visits heights below x − 5, and the only down from x − 5 is d_{x−5}, so the witness is ≤ d_{x−5} < τ_{x−5}, and the area below x − 5 after it lies in the valley of d_{x−5}, of area 4) that g_2, a down from x − 3 after f_{x−2}, is not A-charged. If g_2 > f_{x−1}, it is not B-charged either (Lemma F′), so c(x − 3) ≥ 4. So g_2 < f_{x−1}, hence d_{x−2} < f_{x−1}, and by the fact above (j = 3 would put three up-dips to x − 1 before d_{x−2}) c′(x − 1) ≥ 1 or c(x − 2) ≥ 1. If also c′(x − 4) ≥ 1, the sum is ≥ 3. Let c′(x − 4) = 0. Then w < f_{x−3} (else c′(x − 4) ≥ 1), and the argument of the case q = x − 5 of Proposition 6.2 (the B-window of the Type I D_2-down of x − 4) gives Σ_{[f_{x−2}, d_{x−2})} (u − (x − 4)) ≥ 5, where the walk stays in [x − 4, x − 2]. This interval consists of n ≥ 1 excursions from x − 2 below it, opened by downs from x − 2 other than d_{x−2}, which are not D_2-downs. If n ≥ 2, c(x − 2) ≥ 2. If n = 1, c(x − 2) ≥ 1 and the excursion, with sum ≥ 5, contains two dips from x − 3, which with g_2 give c(x − 3) ≥ 2. Either way the sum is ≥ 3. ∎

The proof of (S) is complete: Proposition 6.1 (Q = ∅), Proposition 6.2 (|Q| = 1) and Proposition 6.3 (|Q| ≥ 2). In the words we collected and annealed, the left-hand side with |Q| ≥ 2 is at least 6 (Q = {x − 6, x − 3}) and at least 10 for every other pair.

### 6.4 Status of the local inequalities

All nine inequalities of Theorem 5.2 are proved, each for every sign word, with Type II heights anywhere and with no assumption on the heights that its hypothesis does not mention.

| inequality | value | least sum found | proof | kind |
|---|---|---|---|---|
| (S) | 3 | 3 (attained) | §6.2, §6.3 | by hand |
| (B_1°) | 8 | 8 (attained) | §6.7, code/b1/proof.md | computer-assisted; second program |
| (B_2) | 8 | 9 | §6.7, code/b2/proof.md | computer-assisted; second program |
| (B_3) | 6 | 7 | §6.5 | by hand |
| (B_4) | 6 | 9 | §6.6 | by hand |
| (C) | 14 | 17 | §6.7, code/c/proof.md | computer-assisted |
| (f) | 12 | 31 | §6.7, code/c/proof.md §6 | computer-assisted |
| (q11) | 11 | 17 | §6.7, code/last2/proof.md | computer-assisted |
| (b10) | 10 | 16 | §6.7, code/last2/proof.md | computer-assisted |

"Least sum found" is the minimum of the left-hand side over the words we collected, annealed and mutated (code/v5/data_min.py for the 15,980 words of code/v4solve/ledger.tsv, where the minima for (q11) and (b10) are 18 and 18; the values 17 and 16 come from 291,494 mutated words of a reviewing agent, code/last2/check/, and the 8 of (B_1°) from the word below). These are upper bounds for the true minima. Two of the nine values are attained by words, and so is the value 9 of (a9):

- (S): 3, as in version 3;
- (B_1°): the word of 159 letters in code/b1/check/sharp8.txt has T_1 = {5, 9, 10}, T_2 = {4}, and for x = 9 the values c′(x − 5), …, c′(x) are 1, 3, 2, 1, 1, 0. Versions 3 and 4 gave 10 as the least sum found and said that no inequality other than (S) was tight in our data; the word was found on 22 December by the session that proved (B_1°);
- (a9) of §5.4: the word of code/v4solve/sharp9.py has sum 9.

For (q11) and (b10) with Q = ∅ and the order d_x < d_{x+1} the search finds no continuation below 12 and 11 respectively, and one of that value (only a few sets Q were tried with these higher targets); the search is a relaxation, so we do not know whether these come from words. We do not know the best values of (q11) and (b10), and the packing does not need them.

The arguments for parts of (B_1°), (B_2) and (C) that earlier versions recorded in the notes (lemmas.md; the "ladder" integer programs; Appendix A) are superseded by the proofs of §6.7 and are not used.

### 6.5 The pair inequality (B_3) with Type II heights anywhere

This subsection was added in version 4. The proof was written by another session of the first author (the "recaman-b3" workshop), tested there on annealed words, and then read line by line by the session that wrote the rest of the paper; the observation (W′) below is due to the Gemini model. Tests of the intermediate claims on words: code/b3/check_K.py; finite counts: code/b3/count_table.py; smallest words found for each case: code/b3/min_words.txt (overall minimum 7).

**Proposition 6.4.** Let x, x+3 ∈ T_1 and x+1, x+2 ∉ T_1. Then Σ_{h=x−5}^{x+2} c′(h) ≥ 6.

No assumption is made on T_2. This is (B_3) restricted to pairs of senders with no sender between them, which is all that Theorem 5.2 uses (§5.3).

(If x = −1, then e = 0 and there are no times before e; the witnesses v, s, w < e used below then cannot exist, so the branches that produce them do not occur.) Write Q = T_2, y = x+3, d = d_x, e = f_{x+1}, A(q) = A_−(q). Sums "rel h" are sums of u − h. "Σ_{≤x−1}" is Σ_{h=x−5}^{x−1} c′(h). The cases (i)–(iv-d) are those of the proof of Proposition 6.3, and Facts 1–3 those of the case q = x − 3 of Proposition 6.2.

#### Tools

**(Cut)** Let h be a height and κ a time with u_κ ≥ h and, if h + 2 ≥ 1, κ ≥ f_{h+2}. (If h + 2 ≤ 0, no down from h or h − 1 is ever B-charged, by the proof of Lemma F, and the argument is the same.) Then c′(h) ≥ c′_{<κ}(h) + #{downs from h at times ≥ κ}, where c′_{<κ}(h) ≥ 0 is the value of c′(h) in the word w^κ = (first κ letters of w) followed by ups.
*Proof.* A down from h before κ is B-charged only at time f_{h+2} − 1 < κ, and A-charged only by the first up h−1 → h after it, which is before κ since u_κ ≥ h. So its charges are the same in w and w^κ, and the D_2-downs from h and h − 1 (they lie before f_{h+2}) and their types agree. A down from h at a time ≥ κ is not B-charged (Lemma F′), so it gives ≥ 1 unit. c′ ≥ 0 in w^κ by Lemma C. ∎

**(S°)** If d is a down from x, w_{d+1} = + and the up d+1 is witnessed, then Σ_{≤x−1} ≥ 3. *Reason:* the proofs of Propositions 6.1–6.3 use of d_x only that the up d_x + 1 has a witness (window W, Lemma D at x); the B-charge of d_x is never used. Hence, by (Cut): if κ ≥ e, κ ≥ d + 2 and u_κ ≥ x − 1, then Σ_{≤x−1} ≥ 3 + #{downs from [x−5, x−1] at times ≥ κ}.

**(S-parts)** What the proofs of 6.2 and 6.3 give, by max(Q ∩ [x−6, x−2]):
- *max = x−3:* already Σ_{h=x−5}^{x−2} c′ ≥ 3 (no unit at x−1 is used). If A(x−3) ≤ 6, then Φ := c′(x−4) + c′(x−5) ≥ 1, or c′(x−2) ≥ 5, or (x−4, x−5 ∈ Q) c′(x−3) ≥ 5. (Q ∩ [x−6, x−3] = {x−3}: Fact 1. x−4 ∈ Q: (i). x−4 ∉ Q, x−5 ∈ Q: (ii), even Φ ≥ 2. {x−6, x−3}: (iii), c(x−4) ≥ 1.)
- *max = x−2, A(x−2) ≤ 6:* c′(x−3) ≥ 1 [or c′(x−1) ≥ 5]; and c′(x−4) ≥ 1 except possibly when x−5 ∈ Q, x−4, x−3 ∉ Q (case (iv-d)). In case (iv-b) (x−4 ∈ Q, x−3 ∉ Q) read "c′(x−3) + c′(x−4) ≥ 2". In case (iv-a) (x−3 ∈ Q) also c′(x−2) ≥ 1. (In each case the alternative is that some c′ is ≥ 5; then the bounds below hold a fortiori, since they ask for at most 5 on [x−5, x−1], or 6 with a further unit at x which is exhibited separately.)

**(TII′)** From Lemma TII, for q ∈ Q: c′(q+1) ≥ (A(q) − 4) + m_out(q+1) and c′(q+1) ≥ m(q+1) − 3. The area below q+1 of the B-window of q is 12 if A(q) = 4 (Lemma S: three up-dips and the valley, 11 times, sum −12 rel q+1).

**(Count)** Consider a set of complete excursions below a height b, with n_1 downs from b, n_2 from b−1, n_3 from b−2, …; its area below b is n_1 + 3n_2 + 5n_3 + …. If b − k + 1 ∉ Q, the D_2-down from that height, if present, opens a one-step dip; so at least max(n_k − 1, 1) (k less than the depth) or n_k − 1 (k = depth) of the n_k downs are not D_2-downs. code/b3/count_table.py lists the minima.

#### The key lemma

**Lemma K.** Let x ∈ T_1, d < e or d = d_x later, and assume no down from a height ≤ x−1 occurs at a time ≥ e. Let S, ℓ ≥ 0, and let v, s < e be times at heights x−1, x−2 with
 Σ_{[v,e)} (u − (x−1)) = −4 − S, Σ_{[s,e)} (u − (x−2)) = −6 − S − ℓ.
Let r be: the number of downs from x before e other than d, if x−1 ∉ Q; and c′(x) − #{downs from x at times ≥ e} = (A(x−1) − 4) + #{x-downs before e outside the window of x−1} + 3D_0(x) + (1 − D_2(x)) ≥ 0, if x−1 ∈ Q (the window of x−1 ends at e − 1). Then
- (K1) Σ_{≤x−1} + r ≥ 4;
- (K2) if S = ℓ = 0, x−1 ∉ Q and d > e, then Σ_{≤x−1} + r ≥ 5;
- (K3) if s < v and x−1 ∉ Q, then Σ_{≤x−1} ≥ 4.

*Proof.* Before e the walk is ≤ x, and u_{e−1} = x.

**Step 0: v < s is easy.** Let L′ = e − s. Then Σ_{[s,e)} rel x−1 = −6 − S − ℓ − L′, so Σ_{[v,s)} rel x−1 = 2 + ℓ + L′. The window [s, e) contains e−1 (+2) and a time at x−1 (+1), so its area below x−2 is ≥ 9 so it has ≥ 3 downs and L′ ≥ 2·3 + 3 = 9. So x is visited ≥ 11 times in [v, s), each visit followed by a down before e: m_{<e}(x) ≥ 11, r ≥ 7 (r ≥ m_{<e}(x) − 3 by (TII′), resp. ≥ m_{<e}(x) − 1). With (S) this gives (K1) and (K2).

From now on **s < v**. Put J_1 = [s, v), J_2 = [v, e), L = e − v. Then
 Σ_{J_1} rel x−2 = −6 − S − ℓ − (−4 − S + L) = −(L + ℓ + 2).
Let A_1 = area of J_1 below x−2, P_1 its positive part: A_1 = L + ℓ + 2 + P_1. Let A_2 = area of J_2 below x−1, P_2 ≥ 1 (time e−1) the number of its times at x: A_2 = 4 + S + P_2 ≥ 5. All excursions are complete. With D the number of downs in J_2, L = 2D + 2; A_2 ≥ 5 forces D ≥ 3, so L ≥ 8 and A_1 ≥ 10. Let p_1, p_2, p_3, … be the numbers of downs of J_2 from x−1, x−2, x−3, ….

*Which downs count.* Since s ≥ f_{x−2}: every down in [s, e) from x−4 or x−5 counts ≥ 1 in c′ (Lemma F′; if the height below is in Q, the down is outside its window). The same holds at x−3 except for d_{x−3} when x−4 ∉ Q. Since v ≥ f_{x−1}: every down of J_2 from x−3 counts, and if x−3 ∈ Q every down of J_2 from x−2 counts (m_out).

**Step 1: x−1, x−2, x−3 ∉ Q.** J_1 gives ≥ 3 units at heights [x−5, x−2] (Count, area ≥ 10; depth ≥ 4 gives one at each of x−2, …, x−5) and J_2 gives ≥ 1 unit at x−1 or x−2, for the D_2-down of x−2 can be in only one of them and the counts below keep track of it: J_2 ≥ 1 even if it contains both d_{x−1}, d_{x−2}. So ≥ 4 on [x−5, x−1]: (K1), (K3).
(K2): S = ℓ = 0. J_2 gives ≥ 2 unless (p_1, p_2) = (2, 1) with d_{x−1}, d_{x−2} ∈ J_2 (depth 1: ≥ 4; (1, p_2 ≥ 2): 1 + (p_2 − 1); depth ≥ 3: 3). In that case L = 8, P_2 = 1, and J_1 has no loss at x−2.
 - x−4 ∈ Q: there is no loss at x−3 in J_1. If J_2 ≥ 2, then J_1 ≥ 3 gives ≥ 5. In the exceptional case J_1 has no loss at x−2 either, so J_1 ≥ 4 (all pairs and triples (n_1, n_2, …) of area ≥ 10 without loss at x−2, x−3) and the total is ≥ 5.
 - x−4 ∉ Q: if J_2 ≥ 2 we have 3 + 2. In the exceptional case J_1 ≥ 4 except for J_1 = (1, 3) or (1, 2, 1) with d_{x−3} ∈ J_1. For (1, 2, 1), A_1 = 12 = 10 + P_1 gives P_1 = 2, i.e. two times at x−1 in J_1 (a time at x contributes 2 and is preceded by one at x−1, together 3), each followed by a down from x−1 other than d_{x−1}: two more units. For (1, 3), A_1 = 10 and P_1 = 0, so J_1 = (x−2, x−3, x−4, x−3, x−4, x−3, x−4, x−3, x−2). Let t (height x−3) witness the up d_{x−1} + 1. J_2 is a dip d_{x−1} and an excursion (x−1, x−2, x−3, x−2) in some order, so Σ_{[v, d_{x−1}+1)} rel x−3 is 2 or 6, there is no witness in J_2 (sums from its time at x−3 are ≥ 3), and Σ_{[t, v)} rel x−3 = −3 or −7. From the times of J_1 at x−3 these sums are ≥ −2. So t < s, and since Σ_{J_1} rel x−3 = −1, Σ_{[t, s)} rel x−3 ≤ −2: [t, s) contains a down from x−3, not d_{x−3}, a unit. Total 3 + 1 + 1.

**Step 2: x−3 ∈ Q, x−2, x−1 ∉ Q.** By (S-parts), Σ_{x−5}^{x−2} c′ ≥ 3. At x−1, J_2 gives a := (p_1 minus 1 if d_{x−1} ∈ J_2) ≥ 1, since either p_1 ≥ 5 or an excursion of J_2 has depth ≥ 2 and its first down is not a D_2-down. So ≥ 4 on [x−5, x−1]: (K1), (K3).
(K2): we may assume a = 1, so J_2 has depth ≥ 2, p_2 ≥ 1 and m_out(x−2) ≥ p_2 ≥ 1. We show Σ_{x−5}^{x−2} c′ ≥ 4 or r ≥ 1. If A(x−3) ≥ 7, c′(x−2) ≥ 4. Let A(x−3) ≤ 6; the valley of d_{x−3} is (x−3, x−4, x−5, x−4); put g = d_{x−3} + 1.
 - *c′(x−2) ≥ 3:* with Φ ≥ 1 (S-parts) ≥ 4.
 - *x−4 ∈ Q:* c′(x−3), c′(x−4), c′(x−5) ≥ 1 by (i), with c′(x−2) ≥ 1: 4.
 - *x−4 ∉ Q, c′(x−2) = 2.* If x−5 ∈ Q, Φ ≥ 2 by (ii). Let x−5 ∉ Q.
  If c(x−5) or, for x−6 ∈ Q, c′(x−5) is ≥ 1 (Fact 1 when x−6 ∉ Q) we need one unit at x−4 or x−3: if D_2(x−2) = 1, Fact 2 gives c(x−4) ≥ 1. If D_2(x−2) = 0, then A(x−3) = 4 and m_out(x−2) = 1. If f_{x−2} < g, then g is not B-charged (F′), a unit at x−4. If f_{x−2} > d_{x−3}, the valley is before s, so the part of J_1 inside the window of x−3 has area ≤ 3 below x−2, and as A_1 ≥ 10, J_1 has a down from x−2 outside the window; with J_2, m_out(x−2) ≥ 2, a contradiction.
  If x−6 ∈ Q and c′(x−5) = 0, use (iii): c(x−4) ≥ 1. In (iii-a), c(x−4) ≥ 3 or c(x−3) ≥ 1: total ≥ 4. In (iii-b), f_{x−2} = f_{x−3} + 1, d_{x−3} = f_{x−2} + 1. If A(x−3) = 4, the up-dips after the valley (two of them if one precedes it, three if none does) are not A-charged by the argument of (iii-b) (a witness would need sum ≤ −4 before f_{x−3}, where the area is ≤ 1), only one down from x−2 is B-charged, so D_0(x−2) ≥ 1 and c′(x−2) ≥ 3. If A(x−3) ≥ 5: c′(x−2) ≥ 1 + m_out + (1 − D_2(x−2)), which is ≥ 3 if D_2(x−2) = 0; if D_2(x−2) = 1, the end of (iii-b) gives c(x−4) ≥ 3.
 - *x−4 ∉ Q, c′(x−2) = 1.* Then A(x−3) = 4, D_2(x−2) = 1, D_0(x−2) = 0, m_out(x−2) = 1: the only down from x−2 outside the window B of x−3 is the one in J_2, p_2 = 1. If p_3 ≥ 1, a unit at x−3 [then with Φ and c′(x−2): in (ii), Φ ≥ 2 gives 4; otherwise continue: we need one more, found below as in the case p_3 = 0, since that search only uses downs from x−4 besides Φ]. If p_3 = 0, then p_1 = 2, d_{x−1} ∈ J_2 (a = 1), L = 8.
  All downs of J_1 from x−2 lie in B; s is followed by a down (x−1 is not reached before s, else J_1 has downs outside B), so s is the top of an up-dip. A_1 ≥ 10 forces the valley to come after s (Lemma S). So g > s ≥ f_{x−2}, g is not B-charged: c(x−4) ≥ 1. If x−5 ∉ Q and c′(x−5) ≥ 1, the sum is now 1 + 1 + 1, plus p_3 if p_3 ≥ 1: done in that case. (If x−6 ∈ Q and c′(x−5) = 0, (iii-b) applies because f_{x−2} ≤ s < d_{x−3}, and gives c′(x−2) ≥ 3 as above.) So let p_3 = 0.
  After τ_{x−3} = f_{x−1} − 1 the walk makes no down from x−2 before v. A down from x−1 there is a unit other than d_{x−1}, so a ≥ 2. A down from x there is not d (d > e), so r ≥ 1. Otherwise v = f_{x−1}, Σ_{[s, τ_{x−3})} rel x−2 = −10, so exactly one up-dip begins after s (b(s) = 1).
  Let t (height x−3) witness d_{x−1} + 1. As in Step 1, Σ_{[t, v)} rel x−3 is −3 or −7, hence Σ_{[t, τ_{x−3})} rel x−3 is −4 or −8. From the times of B at height x−3 this sum is (number of later up-dips) − 4·[the valley comes later or starts there] ≥ −4, with equality only at t = d_{x−3} with the valley the last block. If t < σ_{x−3}, then [t, σ_{x−3}) has negative sum, so it contains a down from x−3 other than d_{x−3}: c(x−3) ≥ 1. Then Σ_{x−5}^{x−2} ≥ 1 + 1 + Φ-units ≥ 4 (c(x−4) ≥ 1 and c(x−5) ≥ 1, or Φ ≥ 2 in (ii)). Otherwise the valley is the last block, after the three up-dips. All four downs from x−2 are charged, and the B-charge belongs to the D_2-down, so all are A-charged. For k = 1, 2 the k-th up-dip down e_k is followed by an up, so that up has a witness w_k at height x−4, and Σ_{[σ_{x−3}, e_k + 1)} rel x−4 = 3k; so w_k < σ_{x−3} and Σ_{[w_k, σ_{x−3})} rel x−4 = −1 − 3k ∈ {−4, −7}. If a down from x−3 precedes σ_{x−3}, c(x−3) ≥ 1 and we are done; so σ_{x−3} = f_{x−3}, and w_1, w_2 are two times at x−4 before f_{x−3}, neither of them f_{x−3} − 1, so each is followed by a down from x−4. With g: m(x−4) ≥ 3. If x−5 ∉ Q, c(x−4) ≥ 2, and with c′(x−5) ≥ 1 the sum is ≥ 4. If x−5 ∈ Q: by Lemma S at x−5 the sums Σ_{[w, f_{x−3} − 1)} rel x−4 are not −4 if A(x−5) = 4; so A(x−5) ≥ 5 and c′(x−4) ≥ 1 + m_out(x−4) ≥ 2 (g). If x−6 ∈ Q, (AA) gives c′(x−5) ≥ 1 (or c′(x−4) ≥ 5); if x−6 ∉ Q and c(x−5) = 0, then m(x−5) = 1 and A(x−5) is the area of the valley of d_{x−5}, 4, 7 or ≥ 9, so ≥ 7 and c′(x−4) ≥ 4. So Σ ≥ 1 + 2 + 1.

**Step 3: x−2 ∈ Q (x−1 ∈ Q allowed).** Let τ = τ_{x−2} = f_x − 1 and g_2 = d_{x−2} + 1. We show
 (3.1) Σ_{≤x−1} ≥ 4; and (3.2) if v ≤ τ, even Σ_{≤x−1} ≥ 4 + min(1, c′(x−1)).

*A(x−2) ≥ 7.* c′(x−1) ≥ 3, and we find 2 units on [x−5, x−2]. If x−3 ∈ Q: g_2 = d_{x−3} would put the valley of d_{x−3} inside that of d_{x−2}, A(x−2) ≥ 9, c′(x−1) ≥ 5; otherwise g_2 is a unit at x−3 (it is after f_{x−2}, so if x−4 ∈ Q it is outside the window), and (AA) gives c′(x−2) ≥ 1 or c′(x−1) ≥ 5. If x−3 ∉ Q, let V be the area of the valley of d_{x−2}. V = 4: the window has other excursions of area ≥ 3, either three dips (3 units at x−2) or a deep one (a unit at x−2, and a second down from x−3 besides g_2: a unit at x−3). V = 7 (two dips from x−3): one unit at x−3; and A_1 ≥ 10 > 7 gives another down from x−2 in J_1. Three or more dips from x−3: two units. Deeper: the deep down from x−3 and a down from x−4 (after f_{x−2}).
Now let A(x−2) ≤ 6; the valley of d_{x−2} is (x−2, x−3, x−4, x−3), of area 4.

*v > τ.* Every down of J_2 from x−1 counts in m_out(x−1); those from x−2 count too (d_{x−2} < τ). By (Count) with no losses, J_2 gives ≥ 3 units, at x−1, x−2 if its depth is ≤ 2. If the depth is ≤ 2, c′(x−3) ≥ 1 makes 4. If the depth is ≥ 4: 4. If it is 3: when x−3 ∉ Q, J_1 (area ≥ 10 > 4) has a down from x−2 other than d_{x−2}, a fourth unit; when x−3 ∈ Q, c′(x−4) ≥ 1.

*v ≤ τ, x−3 ∉ Q.* c′(x−2) = c(x−2), and downs from x−2 other than d_{x−2} are units. If p_2 = 0 then p_1 ≥ 5 and c′(x−1) ≥ m(x−1) − 3 ≥ 2.
 (a) d_{x−2} ∉ J_2. Then J_1 has a down from x−2 other than d_{x−2} (A_1 ≥ 10); let n be their number. J_2 gives a unit at x−2 (if p_2 ≥ 1) or c′(x−1) ≥ 2. With c′(x−3) ≥ 1 this is 3, and it is 3 + min(1, c′(x−1)) in the sense of (3.2) [if p_2 = 0 use two units of c′(x−1)]. One more unit: c′(x−4) ≥ 1 outside (iv-d). In (iv-d): n ≥ 2 gives it; if n = 1, the excursion has area ≥ 6: either depth 2 with ≥ 2 dips from x−3, which with g_2 (a further down from x−3) give c(x−3) ≥ 2, or it is deeper and has a down from x−4, which counts.
 (b) d_{x−2} ∈ J_2. (If x−4 ∈ Q, every down from x−3 at a time ≥ s ≥ f_{x−2} is outside the window of x−4 and counts in m_out(x−3), so the numbers below bound c′(x−3) as well.) Then g_2 > v ≥ f_{x−1} is not B-charged: a unit at x−3. All n ≥ 1 downs of J_1 from x−2 are units. n = 1: depth 2 needs ≥ 3 dips from x−3, so c(x−3) ≥ 3 with g_2, total 4; deeper: the deep down from x−3, g_2, and a down from x−4, total 4. n ≥ 3: with c′(x−3), 4. n = 2: outside (iv-d), c′(x−3) + c′(x−4) ≥ 2; in (iv-d), area ≥ 10 needs ≥ 3 dips from x−3 (c(x−3) ≥ 3) or a down from x−4. These units are at heights ≤ x−2, so (3.2) holds.

*v ≤ τ, x−3 ∈ Q* (iv-a): c′(x−2), c′(x−3), c′(x−4) ≥ 1 (or c′(x−1) ≥ 5). If p_2 = 0, c′(x−1) ≥ 2 gives ≥ 5. Let p_2 ≥ 1; then m_out(x−2) ≥ 1. If c′(x−2) ≥ 2, the sum on [x−5, x−2] is ≥ 4. Let c′(x−2) = 1: A(x−3) = 4, D_2(x−2) = 1, m_out(x−2) = p_2 = 1. All downs of J_1 from x−2 are in the window of x−3, and A_1 ≥ 10 puts the valley of d_{x−3} after s ≥ f_{x−2}. If d_{x−2} is in that window, so is g_2, a down from x−3; by Lemma S the only down from x−3 in the window is d_{x−3}, so g_2 = d_{x−3}, the valleys are nested, A(x−2) ≥ 9, excluded. So d_{x−2} ∈ J_2, and g_2 ≠ d_{x−3}. If x−4 ∈ Q, both g_2 and d_{x−3} are outside the window of x−4: c′(x−3) ≥ 2. If x−4 ∉ Q: x−5 ∈ Q gives c′(x−4) + c′(x−5) ≥ 2 by (ii); x−5 ∉ Q gives c(x−5) ≥ 1 (Fact 1), which is a unit of c′ unless x−6 ∈ Q and c′(x−5) = 0, and then (iii-b) applies (f_{x−2} < d_{x−3}) and gives c′(x−2) ≥ 3, excluded. So ≥ 4 on [x−5, x−2]. ∎(3.1), (3.2)

(K1) and (K3) for x−2 ∈ Q follow from (3.1).
(K2), x−2 ∈ Q, S = 0. Let A(x−2) ≤ 6 (otherwise Σ_{≤x−1} ≥ 5). *v ≤ τ:* if c′(x−1) ≥ 1, (3.2). If c′(x−1) = 0, then v ≥ σ_{x−2} and after τ the walk is ≥ x−1 (Lemma S). The times of [τ, e) at x number r + 1 (d > e), so Σ_{[v, τ)} rel x−1 = −4 − (number of times at x) ≤ −5, hence ≤ −9 by Lemma S, so x is visited ≥ 5 times before e and r = m_{<e}(x) ≥ 4; with c′(x−3) ≥ 1 we get 5. *v > τ:* depth of J_2 ≤ 2: 3 + c′(x−3) ≥ 1, and c′(x−4) ≥ 1, or in (iv-d) a down of J_1 from x−2 other than d_{x−2}: 5. Depth ≥ 3: A_2 ≥ 9, so P_2 = A_2 − 4 ≥ 5 and x is left downwards ≥ 4 times in J_2: r ≥ 4, with the 3 units of J_2. ∎(K2)

**Step 4: x−1 ∈ Q (K1).** Let σ, B be the window of x−1, ending at e−1. Σ_{[σ, e)} rel x−1 = −1 + 1 = 0. If v ≥ σ, Σ_{[σ,v)} rel x−1 = 4 + S, so B has ≥ 4 + S times at x, A(x−1) ≥ 5 + S and r ≥ 1 + S: with (S), 4. If v < σ and r ≥ 1, the same. Let v < σ, r = 0: A(x−1) = 4, no down from x before σ, so the walk is ≤ x−1 on [0, σ), and [v, σ) has area exactly 4 + S below x−1. Its downs from x−1 are not d_{x−1} ∈ B.
 x−2 ∈ Q: (3.1). x−3 ∈ Q, x−2 ∉ Q: 3 on [x−5, x−2] and a unit at x−1. x−2, x−3 ∉ Q: |B| = 11, so L ≥ 4 + 12 and A_1 ≥ 18; J_1 gives ≥ 4 units (Count), and [v, σ) a unit at x−1: ≥ 5. ∎

*In the data* (1,821 words, code/b3/check_K.py; the classes are disjoint) the minimum of Σ_{≤x−1} + r over all admissible (x, v, s) is 15 when x−1 ∉ Q and (S, ℓ) ≠ (0, 0), 14 when x−1 ∉ Q and S = ℓ = 0, and 24 and 19 in the same two classes when x−1 ∈ Q; the lemma needs 4 or 5.

#### Case I: x+1 ∉ Q

Every down from x+1 is a unit (x+1 ∉ T_1 ∪ T_2), c′(x+2) = c(x+2), and a down from x+2 is a unit unless it is d_{x+2}, which is then followed by a down from x+1. Let s_y be the earliest witness (height x+1) of the up d_y + 1, W_y = [s_y, d_y]; by Lemma D its area below x+1 is ≥ 4, and area = 1 + (positive part). Let τ* = f_{x+2}. Before τ* the walk is ≤ x+1.

**Two charge facts.** Let e_0 be a down from x+1 opening an excursion V of area ≥ 4 below x+1.
(E) If e_0 is uncharged, it gives 4 units. If it is B-charged, by the record up into x+3, V lies in the window of that up, Lemma B gives ≥ 3 downs from x+2, and c(x+2) ≥ 2. So either Σ_{x+1}^{x+2} c′ ≥ 3, and then the sum is ≥ 6 by (S), or e_0 is A-charged.
(f) The B-charge of x belongs to d. So a down f ≠ d from x is uncharged (4 units, and then with (S) and one down from x+1 the sum is ≥ 8 if x−1 ∉ Q; if x−1 ∈ Q, D_0(x) ≥ 1 gives c′(x) ≥ 3, sum ≥ 7) or A-charged. The A-charge of f and that of d are used in the same way.

**I.1: all downs of W_y come after d.** (This is s_y > d.) Put κ = s_y. If s_y < τ*, then s_y ≥ e, and (Cut)/(S°) apply at κ to the heights ≤ x−1; at x, downs after κ other than d count (x−1 ∉ Q), or are outside the window of x−1, which ends before e. If s_y > τ* the same holds. So the sum is ≥ 3 + #{downs of W_y from [x−5, x+1]} + (other downs from x+1, and units at x+2).
Depth of W_y below x+1: depth 1 gives ≥ 4 downs, depth ≥ 3 gives ≥ 3. In depth 2 there are ≥ 3 unless W_y has exactly the two downs e_0 (from x+1) and f = e_0 + 1 (from x), V = (x+1, x, x−1, x). In that case let there be no further unit; by (E), (f), e_0 is A-charged by the up e_0 + 3 and f by the up e_0 + 2. So there are v at x−1 and s at x−2 with
 Σ_{[v, e_0)} rel x−1 = −1 − (2 + 1 + 0) = −4, Σ_{[s, e_0)} rel x−2 = −1 − (3 + 2) = −6
(times of V are not witnesses: f+1 is at x−1 with sum 0). e_0 is the only down from x+1.
 - e_0 < τ*: then e_0 = e, and v, s < e with S = ℓ = 0.
 - e_0 > τ*: the walk went from x+2 down to x+1, by a down from x+2 that is not a unit: it is d_{x+2} = e_0 − 1. No down from x+1 before e_0, so the walk is ≥ x+1 on [e, e_0) and v, s < e. Put S = Σ_{[e, e_0)} rel x−1 ≥ 0, ℓ = e_0 − e. Then Σ_{[v,e)} = −4 − S, Σ_{[s,e)} rel x−2 = −6 − S − ℓ.
 No down from a height ≤ x−1 occurs after e, and d < e. By (K1), Σ_{≤x−1} + r ≥ 4, and with e_0 and f (outside the window of x−1 if x−1 ∈ Q) the sum is ≥ 6.

**I.2: s_y < d.** As d < τ*, s_y < τ* and s_y ≥ e is a down from x+1. Units at heights ≥ x: all downs from x+1; downs from x other than d (x−1 ∉ Q), resp. all downs from x at times ≥ e including d (x−1 ∈ Q); units at x+2. By (S) we are done if there are 3 of them. Let U be their number.

*x−1 ∈ Q, U ≤ 2:* U counts s_y and d, so there is nothing else: s_y = e, d = e+1, W_y contains V = (x+1, x, x−1, x) only. By (E) s_y is A-charged and d is A-charged, so v, s exist with S = ℓ = 0, and (K1) gives 4 + 2.

*x−1 ∉ Q, U = 1:* only s_y; the same picture, and (K2) gives 5 + 1 (d = e + 1).

*x−1 ∉ Q, U = 2.* The second unit is one of:
 (α) *a down from x+2* (then V as above, d = e+1): (K2), 5 + 1.
 (β) *a second down e″ from x+1*, and d is the only down from x (r = 0 and no other after e). The excursion containing d is V (d is of Type I), the other one is a dip. If W_y contains both, its area is 5 and its positive part 4 = 1 + 1 + 2 (times at x+2, x+2, x+3), so there is a down from x+2 between them which is not a unit, d_{x+2}, followed by e″. As d < f_{x+2}, V comes before it: V is first, s_y = e. If W_y contains only V, its positive part is 3, W_y = (V, x+1, x+2, x+3). In both cases s_y is not B-charged (the window of the record up into x+3 has at most one time at x+2, so area ≤ 2 by Lemma B). So s_y is A-charged. If s_y = e, (K2): 5 + 2. Otherwise e″ precedes s_y: e″ = e and s_y = e + 2; the witnesses satisfy Σ_{[v, e+2)} rel x−1 = −4, Σ_{[s, e+2)} rel x−2 = −6 and [e, e+2) contributes 2 + 1 = 3, resp. 3 + 2 = 5: S = 3, ℓ = 2, and (K1) gives 4 + 2.
 (γ) *a second down h from x*, and s_y = e is the only down from x+1. If h < e: d = e+1, V, and (K2) counts h in r: 5 + 1. Otherwise d and h lie in the single excursion E = [e, r_0] below x+1 before τ* (after τ* a down from x would need another down from x+1). No down from x+2 is a non-unit, and none is a unit, so the record up into x+3 comes at once; e is not B-charged; e is A-charged by the up r_0 from x.
  (γ1) d before h. If h opens a deeper excursion, a down from x−1 after d + 2 is a unit beyond (S°) at κ = d + 2: 3 + 1 + 2. Otherwise h is a dip, E = (x+1, x, x−1, x, x−1, x). Then Σ_{[v,e)} rel x−1 = −1 − (2+1+0+1+0) = −5, and h is A-charged (f) with witness s at x−2: Σ_{[s,e)} rel x−2 = −1 − (3+2+1+2) = −9. Times inside E are no witnesses. S = 1, ℓ = 2: (K1), 4 + 2.
  (γ2) h before d. E = (x+1, h, H, x = d, x−1, x), H the part of the excursion of h at heights ≤ x−1, with n_1, n_2, n_3, … downs from x−1, x−2, x−3, …, all at times ≥ e, so all count in c′ (Cut at e). We need Σ_{≤x−1} ≥ 4. If n_1 + n_2 + n_3 + n_4 ≥ 4 this is clear, so D_H := n_1 + n_2 + … ≤ 3.
   D_H = 0: Σ_{[v,e)} = −1 − (2+1+0+1) = −5; for d, Σ_{[s,e)} rel x−2 = −1 − (3+2+1+2) = −9: (K1) with S = 1, ℓ = 2.
   D_H ≥ 1: no down from x before e (U = 2). For the witness s of d + 1: Σ_{[s, e)} rel x−2 = −1 − 3 − 2 − (n_1 + 1) + (n_2 + 3n_3) − 2 = −9 − n_1 + n_2 + 3n_3, if s < e; for (n_1, n_2, n_3) = (1), (2), (3), (1,1), (1,2), (2,1), (1,1,1) this is −10, −11, −12, −9, −8, −10, −6. A witness inside H needs area ≥ 4 below x−2 after it, only for (1,1,1).
   *(1,1,1) with s inside H:* the A-charge of e by r_0: inside H the sums rel x−1 from a time at x−1 to r_0 are 1 − (area of H below x−1 after it) ∈ {1, −8}, so v < e and Σ_{[v,e)} rel x−1 = −1 − (2 + 1 − 9 + 1) = +4; so x is visited ≥ 4 times in [v, e), a down from x before e, excluded.
   *s < e:* J = [s, e) ends with x−1, x (at least +3), so its area below x−2 is ≥ 11 (the worst shape is (1,2), 8 + 3), except for (1,1,1), where it is ≥ 9 (6 + 3). If x−2, x−3 ∉ Q: J gives ≥ 3 units before e (Count, already for area ≥ 9), H at least 1 after e: 4. If x−3 ∈ Q, x−2 ∉ Q: 3 on [x−5, x−2] and n_1 ≥ 1 at x−1. If x−2 ∈ Q: the downs of H are outside the window of x−2, c′(x−1) ≥ (A(x−2) − 4) + n_1. A(x−2) ≥ 7: 4. Let A(x−2) ≤ 6. If x−3 ∈ Q: c′(x−2), c′(x−3), c′(x−4) ≥ 1 and n_1. If x−3 ∉ Q: J has a down from x−2 other than d_{x−2}, c′(x−3) ≥ 1, n_1 ≥ 1. A fourth unit: n_1 ≥ 2, or n_2 ≥ 1 (a further down from x−2), or D_H = 1; then c′(x−4) ≥ 1 outside (iv-d), and in (iv-d) the downs of J from x−2 other than d_{x−2} are ≥ 2, or a single one with area ≥ 11 − 4 = 7, which gives c(x−3) ≥ 2 (≥ 2 dips and g_2) or a down from x−4. ∎(I)

#### Case II: x+1 ∈ Q (y ∈ T_1 is not needed)

Let δ = d_{x+1}, g = δ + 1 (a down from x), and σ, τ_{x+1} the window of x+1. Then
 c′(x+2) = (A − 4) + m_out(x+2) + 3D_0(x+2) + (1 − D_2(x+2)), A = A(x+1).
If A ≥ 7, c′(x+2) ≥ 3 and (S) finishes. So the valley of δ is (x+1, x, x−1, x). For A = 5, 6 the window's other excursions below x+1 have total area A − 4 ≤ 2, so they are A − 4 dips, each a down from x+1 other than δ.

Let R = c′(x+2) + (m(x+1) − 1) + #{downs from x at times ≥ e other than g; d not counted if x−1 ∉ Q}. All these are units at heights ≥ x. A ≥ 5 gives R ≥ 2(A − 4) ≥ 2. By (S), R ≥ 3 finishes; g is a further unit unless g = d and x−1 ∉ Q; it is after e, so outside the window of x−1.

**Charges.** δ is A-charged by the up δ + 3: v at x−1 with Σ_{[v,δ)} rel x−1 = −4. If g = d, or if g ≠ d is charged (then by rule A; if uncharged, ≥ 3 more units and we are done), there is s at x−2 with Σ_{[s,δ)} rel x−2 = −6.

**(W)** Let A = 4 and D_0(x+2) = 0, and let the valley of δ come after j of the three up-dips. For k ≠ j, the down e_k of the k-th up-dip is followed by an up; if it is A-charged, its witness w at height x satisfies Σ_{[w,σ)} rel x = −1 − 3k (an up-dip contributes 3, the valley 0, and the sums from the valley's times at x are ≥ 2). At most one down from x+2 is B-charged, so this holds for at least one k ≠ j, and for at least two values of k if j = 0.

**(W′)** Let c′(x+2) = 0. Then A = 4, m_out(x+2) = 0, D_0(x+2) = 0 and D_2(x+2) = 1. As x+2 ∉ T_1, d_{x+2} is of Type II, i.e. followed by a down from x+1; all downs from x+2 lie in the window, and only e_j is followed by a down (δ). So j ≥ 1, d_{x+2} = e_j, and e_j takes the B-charge of x+2. The two other e_k are charged once, hence A-charged: **for both k ∈ {1, 2, 3}, k ≠ j, there is a time w_k < σ at height x with Σ_{[w_k,σ)} rel x = −1 − 3k.** (This observation is agy's; it replaces several branches of the first draft.)

**Lower late downs.** A down from a height ≤ x−1 at a time ≥ e lies in an excursion opened by a down h from x, h ≠ d, g (d is of Type I and g opens a dip), which lies in an excursion opened by a down from x+1 other than δ. So R ≥ 2 if there is one.
If there is none, then [e, δ) stays ≥ x−1, S := Σ_{[e,δ)} rel x−1 ≥ 0, ℓ := δ − e ≥ 0, sums from late times at x−1, to δ, are ≥ 0, so v, s < e and Lemma K applies.

**II.1: g is a unit** (g ≠ d or x−1 ∈ Q).
 R ≥ 2: 3 + 2 + 1. R = 1: no lower late downs (R ≥ 2 otherwise); (K1): 4 + 1 + 1.
 R = 0: A = 4, c′(x+2) = 0, δ is the only down from x+1; by Lemma S the walk is ≤ x+1 before σ, so σ = e, [e, δ) consists of j ≥ 1 up-dips (W′), S = 5j ≥ 5, ℓ = 2j. Either d < e or d = g: a down d ≠ g at a time ≥ e would need a down from x+1 other than δ, whose excursion contains only g, and that down is counted in R. We need Σ_{≤x−1} + r ≥ 5.
 - x−1 ∉ Q, so g ≠ d < e. By (W) there is w < e at x with Σ_{[w,e)} rel x ≤ −4; the walk is ≤ x there, and the downs from x in [w, e) cannot be d alone (d opens a dip, contributing −1): r ≥ 1. If s < v, (K3): 4 + 1. If v < s, Step 0: r ≥ 7.
 - x−1 ∈ Q, B = [σ′, e−1) the window of x−1. *v ≥ σ′:* r ≥ 1 + S (Step 4, which does not use s). As S ≥ 5, done.
  If v < s, Step 0 gives r ≥ 7; so let s < v from here on. *v < σ′, r ≥ 1:* we need Σ_{≤x−1} ≥ 4: Step 3 if x−2 ∈ Q; 3 + 1 (a down from x−1 in [v, σ′), not d_{x−1}) if x−3 ∈ Q, x−2 ∉ Q; J_1 ≥ 3 and the same down if x−2, x−3 ∉ Q (Σ_{[v,σ′)} = −4 − S < 0, so there is one).
  *v < σ′, r = 0:* A(x−1) = 4 and no down from x before e lies outside B, so every time w < e at x lies in B or is e − 1. By Lemma S at x−1 (its sums run to e − 1, and the time e − 1 is at x and contributes 0) the sums Σ_{[w,e)} rel x are in {0, −1, −2, −3, −9, −10, −11}. Of −4, −7, −10 only −10 occurs, but (W′) needs two of them. Contradiction.

**II.2: g = d, x−1 ∉ Q.** Here d > e, and every down from x before e is a unit counted in r = m_{<e}(x).
 *R = 2.* We need Σ_{≤x−1} + r ≥ 4. Without lower late downs: (K1). With one: R is used up by a down e′ from x+1 and a down h from x, so c′(x+2) = 0, A = 4, and we may assume r = 0. If e′ > δ, (S°) at κ = d + 2: 3 + 1. If e′ < δ: the walk is ≤ x+1 before σ, e′ is not in the window (A = 4: no other excursion below x+1), so e′ = e and [e, σ) = (x+1, x = h, H, x), then σ. Let a be the area below x of the excursion of h. By (W′) two different values −1 − 3k occur among the sums Σ_{[w,σ)} rel x from times w at x before σ. As r = 0, w is σ − 1, h or e − 1, with sums 0, −a, 1 − a. The last two are not both ≡ −1 mod 3. Contradiction.
 *R = 1.* Then A = 4, D_0(x+2) = 0 (else R ≥ 3), no lower late downs. Every time of [e, σ) is ≥ x, so times at x in [e, σ), and also e − 1, have sum ≥ 0 up to σ. So the w of (W) is < e − 1 and is followed by a down from x: r ≥ 1. If s < v, (K3): 4 + 1 + 1; if v < s, r ≥ 9.
 *R = 0.* As in II.1, A = 4, σ = e, j ≥ 1, S = 5j, ℓ = 2j. The two times w_k of (W′) are different, and neither is e − 1 (sum 0), so each is followed by a down from x before e: r ≥ 2. If s < v, (K3): 4 + 2. If v < s, r ≥ 9. ∎

The proposition follows: Case I, x+1 ∉ Q; Case II, x+1 ∈ Q.

### 6.6 The pair inequality (B_4) with Type II heights anywhere

Also new in version 4, written by a further session of the first author (the "recaman-b4" workshop), tested on words (code/b4/check_B4.py: 7,644 words and about 168,000 mutations, no violation, minimum 9) and read line by line as in §6.5.

**Proposition 6.5.** Let x, x+4 ∈ T_1 and x+1, x+2, x+3 ∉ T_1. Then Σ_{h=x−5}^{x+3} c′(h) ≥ 6.

This is (B_4) for pairs with no sender between them, the form that Theorem 5.2 uses (§5.3).

Nothing is assumed about T_2. As x ∈ T_1, x + 2 ≥ 1. (If x = −1, then e = 0 and there is no time before e. If x = 0 and x−1 ∈ Q, the window of x−1 starts after the walk has left height 0 by a down, so m_out(x) ≥ 1 and c′(x) ≥ 1. So the hypotheses of Lemma L below force x ≥ 1.) Write Q = T_2, y = x+4, d = d_x, e = f_{x+1}, A(q) = A_−(q). Recall c′(h) = c(h) − 2[h−1 ∈ Q] ≥ 0. "rel h" sums are sums of u − h. "Σ_{≤x−1}" is Σ_{h=x−5}^{x−1} c′(h). Since x ∈ T_1 and a height has at most one D_2-down (Lemma A), x ∉ Q; hence c′(x+1) = c(x+1).

**Time order.** d is B-charged by the up f_{x+2} − 1, so d + 2 ≤ f_{x+2} (d is of Type I: u_{d+1} = x−1, u_{d+2} = x). If d > e, the walk came from x+1 down to x between e and d, so there is a down from x+1 before f_{x+2}.

**Tools taken from §6.5.**
- (S) (Propositions 6.1–6.3): Σ_{≤x−1} ≥ 3.
- (S+Cut): if κ ≥ f_{x+2} and u_κ ≥ x, then Σ_{≤x−1} ≥ 3 + #{downs from [x−5, x−1] at times ≥ κ}, and c′(x) ≥ #{downs from x at times ≥ κ}. *Proof.* Let w^κ be the first κ letters of the word followed by ups. (Cut) at a height h ≤ x says c′(h) ≥ c′_{w^κ}(h) + #{downs from h at times ≥ κ}, with c′_{w^κ}(h) ≥ 0. Both charges of d (by the ups d + 1 and f_{x+2} − 1) are made before κ, so x is a Type I height of w^κ as well, and (S) holds for w^κ. (Here κ ≥ f_{x+2}, so the refinement (S°) of §6.5 is not needed. This remark is due to the reviewing subagent.)
- (S-parts), max(Q ∩ [x−6, x−2]) = x−2 and A(x−2) ≤ 6: c′(x−3) ≥ 1; and c′(x−4) ≥ 1, except possibly when x−5 ∈ Q and x−4, x−3 ∉ Q ("(iv-d)"). When x−4 ∈ Q, x−3 ∉ Q, read c′(x−3) + c′(x−4) ≥ 2. All this holds unless some c′ on [x−5, x−1] is ≥ 5, and then Σ_{≤x−1} ≥ 5.
- (Case II of §6.5) if x ∈ T_1, x+1 ∈ Q and x+2 ∉ T_1, then Σ_{h=x−5}^{x+2} c′(h) ≥ 6. (The sender x+3 of (B_3) is not used there.)

#### A lemma below x

**Lemma L.** Let x ∈ T_1, x−1 ∈ Q, c′(x) = 0. Suppose there are v < e at height x and s < e at height x−1 with
 Σ_{[v,e)} rel x = −10, Σ_{[s,e)} rel x−1 = −15.
Then Σ_{≤x−1} ≥ 4.

*Proof.* As c′(x) = 0, Lemma TII gives A(x−1) = 4, m_out(x) = 0. By Lemma S at q = x−1 the window B = [σ, e−1) consists of three up-dips (x−1, x), the valley (x−1, x−2, x−3, x−2) of d_{x−1}, in some order, and a final time at x−1; the walk is ≤ x−1 before σ; v ≥ σ is the top of an up-dip. (The time e−1 is at x and contributes 0 rel x, so Σ_{[v,e−1)} rel x = −10 too.) By the formula of Lemma S, −10 means that the valley comes after v (and one up-dip begins after v). So the first block of B is an up-dip: f_x = σ + 1.

Rel x−1 the up-dips contribute 1 each, the valley −4, the final time 0 and the time e−1 contributes 1: Σ_{[σ,e)} rel x−1 = 0, and from every time of B at height x−1 the sum up to e is ≥ −4 + 1 = −3. So s < σ and
 Σ_{[s,σ)} rel x−1 = −15. (1)
On [s, σ) the walk is ≤ x−1, and u_s = u_σ = x−1, so [s, σ) consists of complete excursions below x−1 (and nothing at heights ≥ x) of total area 15. Let n_1, n_2, n_3, … be the numbers of downs in [s, σ) from x−1, x−2, x−3, …; then n_1 + 3n_2 + 5n_3 + 7n_4 + ⋯ = 15, and n_k ≥ 1 implies n_{k−1} ≥ 1. The down d_{x−1} is in B, hence not among them. Let g_1 = d_{x−1} + 1, a down from x−2 followed by an up. It comes after v ≥ f_x, so it is not B-charged (Lemma F′) and is not in [s, σ).

*Case x−2 ∉ Q.* We show that [x−5, x−1] carries at least n_1 + n_2 + n_3 + n_4 + n_5 units.
 - x−1: c′(x−1) = c(x−1), and none of the n_1 downs is d_{x−1}: n_1 units.
 - x−2: if x−3 ∈ Q, its window ends at f_{x−1} − 1 < s, so all n_2 downs count in m_out(x−2). If x−3 ∉ Q, c′(x−2) = c(x−2), at most one down from x−2 is a D_2-down, and g_1 is a further down: c(x−2) ≥ (n_2 + 1) − 1.
 - x−k, k = 3, 4, 5: these downs are at times > s ≥ f_{x−1}, when x−k+2 ≤ x−1 has been reached, so they are not B-charged (Lemma F′; if x−k+2 ≤ 0 no down from x−k is B-charged at all, by the proof of Lemma F), and if x−k−1 ∈ Q they lie outside its window, which ends at f_{x−k+1} − 1 < s: n_k units.
 If the depth is ≥ 4, this is ≥ 4. Otherwise a sum n_1 + n_2 + n_3 ≤ 3 is possible only for (1), (2), (3), (1,1), (2,1), (1,2), (1,1,1), with areas 1, 2, 3, 4, 5, 7, 9, not 15. So Σ_{≤x−1} ≥ 4.

*Case x−2 ∈ Q.* First, c′(x−2) ≥ 1: g_1 is followed by an up, and d_{x−2} is of Type II, so g_1 is not a D_2-down; and if x−3 ∈ Q, g_1 lies after f_x, outside the window of x−3. Second, c′(x−1) = (A(x−2) − 4) + m_out(x−1) + 3D_0(x−1) + (1 − D_2(x−1)) (Lemma TII).
 If A(x−2) ≥ 7: c′(x−1) ≥ 3, sum ≥ 4. Let A(x−2) ≤ 6.
 (2) *c′(x−1) ≥ 1.* This is clear if A(x−2) ≥ 5. If A(x−2) = 4, apply Lemma S at q = x−2; its window is [σ_2, τ_2) with τ_2 = f_x − 1 = σ. By (1) and Lemma S, s < σ_2 (the sums from times ≥ σ_2 are ≥ −11), and the whole window has sum −12, so Σ_{[s,σ_2)} rel x−1 = −3. The step at s is a down (f_x > s), outside the window: m_out(x−1) ≥ 1.
 By (S-parts), either Σ_{≤x−1} ≥ 5 or, outside (iv-d), c′(x−3) + c′(x−4) ≥ 2; with c′(x−2) ≥ 1 and (2) the sum is ≥ 4.
 In (iv-d), x−5 ∈ Q and x−4, x−3 ∉ Q, we have (unless Σ_{≤x−1} ≥ 5) c′(x−3), c′(x−2), c′(x−1) ≥ 1 and need one more unit. Here c′(x−2) = c(x−2), and all downs from x−2 other than d_{x−2} are units.
 - A(x−2) = 6: c′(x−1) ≥ 2.
 - A(x−2) = 5: the valley of d_{x−2} has area 4 (another Type II valley has area ≥ 7), so the window of x−2 contains one further excursion below x−2, a one-step dip, opened by a down from x−2 before f_x, hence different from d_{x−2} and from g_1: c(x−2) ≥ 2.
 - A(x−2) = 4: let n be the number of downs from x−1 in [s, σ_2). If n ≥ 2, c′(x−1) ≥ m_out(x−1) ≥ 2. If n = 1, the walk is ≤ x−2 on (s, σ_2), and the sum −3 forces it to be (x−1, x−2, x−3) followed by σ_2 (at height x−2). So there is a down from x−2 before σ_2; it is neither d_{x−2} nor g_1: c(x−2) ≥ 2. ∎

**Lemma M.** Let x ∈ T_1, and let g be a time with g > f_{x+2} such that there is no down from x+1 before g. Suppose c′(x) = 0, and let t ∈ (e, g] and a time v < t at height x be such that Σ_{[v,t)} rel x = −4. Put T = Σ_{[e,t)} rel x. Then f_{x+2} = e + 1, x−1 ∈ Q, v < e, T ∈ {5, 6, 7} and Σ_{[v,e)} rel x = −4 − T.
*Proof.* There is no down from x+1 before g, so the walk is ≥ x+1 on [e, g], f_{x+2} = e+1, v < e (so e ≥ 1; for x = −1 the hypotheses cannot hold), and T ≥ 1 (time e). So Σ_{[v,e)} rel x = −4 − T ≤ −5. Before e the walk is ≤ x; v is not e−1 (sum 0). So [v, e−1) consists of complete excursions below x, of area ≥ 5. By the remark on the time order, d < e. If x−1 ∉ Q, then c(x) = c′(x) = 0 and d is the only down from x; its excursion has area 1, a contradiction. So x−1 ∈ Q, and c′(x) = 0 allows Lemma S with m_out(x) = 0 at q = x−1; its window ends at e−1. So −4 − T lies in {−1, −2, −3, −9, −10, −11}. ∎

#### Case x+1 ∈ Q

x+2 ∉ T_1, so Case II of §6.5 gives Σ_{x−5}^{x+2} c′ ≥ 6, and c′(x+3) ≥ 0. ∎

#### Case x+2 ∈ Q, x+1 ∉ Q (y ∈ T_1 is not needed)

Now c′(x+1) = c(x+1), c′(x+2) = c(x+2); x+1 ∉ T_1 ∪ T_2, so every down from x+1 is a unit. Let δ = d_{x+2}, A = A(x+2), and [σ, τ) the window of x+2, τ = f_{x+4} − 1. Every down from x+2 other than δ is a unit. By Lemma TII,
 c′(x+3) = (A − 4) + m_out(x+3) + 3D_0(x+3) + (1 − D_2(x+3)).
If A ≥ 7, c′(x+3) ≥ 3 and (S) gives 6. So A ≤ 6, the valley of δ is (x+2, x+1, x, x+1), and g = δ + 1 is a down from x+1, a unit; if g is uncharged it gives 4 and we are done. If A ≥ 5, the window contains A − 4 dips from x+2 besides the valley, so c′(x+3) + c(x+2) + c(x+1) ≥ 2(A − 4) + 1 ≥ 3: done. **Let A = 4.** Put
 U = c′(x+3) + (m(x+2) − 1) + (m(x+1) − 1) + c′(x).
The heights x, …, x+3 carry ≥ 1 + U units (g is the 1). With (S) we are done if U ≥ 2.

*Block structure.* By Lemma S, [σ, τ) consists of three up-dips (x+2, x+3), the valley of δ after j of them, and a final time. If c′(x+3) = 0, then the walk is ≤ x+2 before σ, D_0(x+3) = 0, D_2(x+3) = 1, and all downs from x+3 lie in the window. As x+3 ∉ T_1, d_{x+3} is of Type II, i.e. followed by a down from x+2; the only down of an up-dip with this property is the one followed by the valley. So j ≥ 1, d_{x+3} = e_j (e_k the down of the k-th up-dip), and it takes the B-charge of x+3. The two other e_k are followed by ups and are charged once, hence A-charged by e_k + 1. The witness of e_k + 1 is at height x+1. Rel x+1 an up-dip contributes 3 and the valley (1, 0, −1, 0) contributes 0, so Σ_{[σ, e_k+1)} rel x+1 = 3k, and from the times of the valley at height x+1 the sums up to e_k + 1 with k > j are ≥ 2. So:
 (W) if c′(x+3) = 0, there are two different times w < σ at height x+1 (one for each k ≠ j) with Σ_{[w,σ)} rel x+1 = −1 − 3k ≤ −4.

*c′(x+3) = 0, U ≤ 1.* At most one of m(x+2) − 1, m(x+1) − 1 is positive, and it is ≤ 1. The walk is ≤ x+2 before σ. Neither time w of (W) is σ − 1 (the sum from there is 0).
 - m(x+1) = 1: g > σ is the only down from x+1, so the walk is ≥ x+1 on [e, σ), and the sum from a time at x+1 before σ is ≥ 0. Contradiction to (W).
 - m(x+1) = 2, so m(x+2) = 1: δ is the only down from x+2, so x+2 is not reached before σ (it could only be left by a down), σ = f_{x+2}. The two times w are followed by downs from x+1 (an up would reach x+2 at time w + 1 < σ); with g, m(x+1) ≥ 3. Contradiction.
 So c′(x+3) = 0 implies U ≥ 2.

*c′(x+3) = 1, U = 1.* Then m(x+2) = m(x+1) = 1 and c′(x) = 0. The walk is ≥ x+1 on [e, g], f_{x+2} = e + 1, and on [e+1, δ] it is ≥ x+2 (δ is the only down from x+2) and ≤ x+3 (δ < f_{x+4}). So [e+1, δ) consists of i ≥ 0 up-dips (x+2, x+3).
 δ is A-charged, by the up δ + 3 from x+1 (its valley ends there); the witness v has height x, is not δ + 2 (sum 0), so Σ_{[v,δ)} rel x = −1 − (2 + 1 + 0) = −4. Lemma M applies with this g and t = δ (g > δ ≥ f_{x+2} > e): x−1 ∈ Q and T = 1 + 5i ∈ {5, 6, 7}, so i = 1, T = 6, Σ_{[v,e)} rel x = −10.
 As i = 1, f_{x+3} = e + 2 < δ < g, so g is not B-charged (Lemma F′); it is not uncharged, so it is A-charged by δ + 2, with a witness s at height x−1 and Σ_{[s,δ)} rel x−1 = −1 − (3 + 2) = −6. The walk is ≥ x+1 on [e, δ), so s < e, and Σ_{[e,δ)} rel x−1 = 2 + 3 + 4 = 9. So Σ_{[s,e)} rel x−1 = −15. Lemma L gives Σ_{≤x−1} ≥ 4, and with g and U the total is ≥ 6. ∎

#### Case x+1, x+2 ∉ Q

Now c′(x+1) = c(x+1), c′(x+2) = c(x+2), c′(x+3) = c(x+3), and every down from x+1 or x+2 is a unit (these heights are not in T_1 ∪ T_2). Let s_y be the earliest witness (height x+2) of the up d_y + 1 and W_y = [s_y, d_y]. By Lemma D its area below x+2 is ≥ 4. Moreover s_y ≥ f_{x+2}. So (S+Cut) applies with κ = s_y: every down of W_y from a height in [x−5, x−1] adds 1 to the 3 of (S), every down of W_y from x adds 1 to c′(x), and those from x+1, x+2 are units.
So the sum is ≥ 3 + #{downs of W_y from [x−5, x+2]}. If there are ≥ 3 such downs we are done. Depth 1 below x+2 needs ≥ 4 downs, depth ≥ 3 gives three heights. In depth 2 let n_1, n_2 ≥ 1 be the numbers from x+2, x+1; n_1 + n_2 ≤ 2 only for (1, 1). So W_y contains exactly two downs from heights ≤ x+2, namely e_0 (from x+2) and f = e_0 + 1 (from x+1), with V = (x+2, x+1, x, x+1), and these are 2 units. **Suppose there is no further unit** at heights x, …, x+3, that is: c(x+2) = c(x+1) = 1 (so e_0 and f are the only downs from x+2 and x+1, each charged once), c(x+3) = 0, c′(x) = 0; we show Σ_{≤x−1} ≥ 4.

 *Charge of e_0.* If e_0 were B-charged, by the record up into x+4, V would lie in a window of that up, which then has area ≥ 4 below x+2, and Lemma B (general form) gives ≥ 3 downs from x+3, so c(x+3) ≥ 2. So e_0 is A-charged, by the up e_0 + 3; the witness v at height x is not e_0 + 2 (sum 0), so Σ_{[v,e_0)} rel x = −1 − (2 + 1 + 0) = −4.
 f is the only down from x+1, and f > e_0 ≥ f_{x+2}; so Lemma M applies with t = e_0 (e_0 > e since e_0 ≥ f_{x+2}): x−1 ∈ Q, f_{x+2} = e + 1, T = Σ_{[e,e_0)} rel x ∈ {5, 6, 7}, Σ_{[v,e)} rel x = −4 − T.
 *The walk on [e, e_0).* It is at x+1 at time e and at x+2 at time e+1. If e_0 = e + 1, T = 1, excluded. Otherwise it goes up to x+3 at e+2, and comes back to x+2 (at the latest at e_0) by a down from x+3; as c(x+3) = 0, there is only one down from x+3, and as e_0 is the only down from x+2, the walk cannot leave x+2 upwards after that and be back at x+2 at e_0. So [e+2, e_0) is one excursion above x+2, with one time at x+3 followed by a down. If it is (x+3) alone, T = 1 + 2 + 3 = 6. Otherwise it contains x+3, x+4, x+3, and T ≥ 1 + 2 + 3 + 4 + 3 = 13, excluded. So T = 6, Σ_{[v,e)} rel x = −10, and f_{x+3} = e + 2 < f.
 *Charge of f.* f is not B-charged (Lemma F′, x+3 reached before f); so it is A-charged by e_0 + 2, with a witness s at height x−1: Σ_{[s,e_0)} rel x−1 = −1 − (3 + 2) = −6. As in the previous case, s < e, Σ_{[e,e_0)} rel x−1 = 2 + 3 + 4 = 9, and Σ_{[s,e)} rel x−1 = −15.
 Lemma L gives Σ_{≤x−1} ≥ 4, and the total is ≥ 4 + 2. ∎

The proposition follows from the three cases.

*Remark.* The gap 4 is easier than the gap 3: here d_x < f_{x+2} ≤ s_y always holds, so the window of d_y lies after everything that (S) uses at x (including both charges of d_x), and every down in it is a new unit. In (B_3) the order s_y < d_x also occurs (Case I.2 there), and Lemma K is needed.

### 6.7 The computer-assisted inequalities: (B_1°), (B_2), (C), (f), (q11), (b10)

The six proofs follow one scheme, first written for (B_2) and then extended. The complete proofs are the documents code/b1/proof.md, code/b2/proof.md, code/c/proof.md and code/last2/proof.md attached to this paper, with the programs in code/b1/back, code/b2/back, code/c/back and code/last2/back. They are part of the paper; this subsection describes the scheme, states what is computed, and lists the tests. Heights are written relative to the anchor x. Let y be the highest sender of the hypothesis, so that the interval is [LO, y − 1] with LO = −5, −6 or −7.

*Where the reading starts.* The D_2-down d_y is B-charged, so the walk has not reached y + 2 before it, and by Lemma A the D_2-down of every height h ≤ y − 2 lies before f_{h+2} ≤ f_y ≤ d_y. Hence all D_2-downs of the heights h ≤ y − 2 lie before d_y, and that of y − 1, if y − 1 is a sender, lies before d_y or after it; the two orders are treated in separate runs, each read from the later of the two downs. (Two exceptions: in (B_2) the height y − 1 = x + 1 may be of Type II with its D_2-down after d_y; the part of the word before d_y then contains no D_2-down from y − 1, and such words are covered by the run without x + 1 in Q, because the height y is not in the interval and the loss of 2 at y does not matter. For (B_1°) a third order reads from d_x alone, see code/b1/proof.md §4a.) Since c(h) is a sum of nonnegative terms over the downs from h, counting only the downs before this starting time gives a lower bound for the sum over the interval, while the charge of each down is the one it has in the full word. The set Q = T_2 ∩ [x + LO − 1, x − 1] − x is fixed for a run, and, except in that case of (B_2), a run for Q covers exactly the words with this Q; all sets Q are run.

*The state.* The word is read backwards from the starting time. The part read so far is recorded as explicit times at the heights of the interval, and as blocks: a *deep block* is a maximal stretch below LO, replaced by two integer variables (its number of times 2j + 1 and its area b below LO − 1, with b ≡ j mod 2 and j ≤ b ≤ j²), and a *high block* is a maximal stretch at heights ≥ y − 1, replaced by the numbers of its times at y − 1, y and y + 1. Every A- or B-charge of a down that is read asks for a witness further to the left; this is recorded as an open *request*, a linear form in the variables that must vanish at some later time of a given height (for a B-charge, with the additional knowledge that the walk alternates between two heights until then). Requests are closed, or turned into equations, when the reading arrives at a time of their height.

*The moves.* From the current first time t the time t − 1 is prepended: an up, or a down with one of the four possible charges (none, A, B, both), or a whole block. Lemma 1 of each proof states that every word satisfying the hypothesis follows a path of the program, with the variables equal to the numbers of the word, until all requests are closed and all required D_2-downs have been read. The conditions that the program imposes are necessary conditions for words; where a table of the program is full, a condition is dropped, which only adds paths.

*The cost.* For every height h of the interval the state gives a lower bound for the final c′(h): the units of the downs read so far if h − 1 ∉ Q, and max(c − 2, p + 3m_0 + n_d) if h − 1 ∈ Q, by Lemma TII (p counts the downs from h that are known to lie outside the window of h − 1, m_0 the uncharged ones, and n_d = 1 if h is known to have no D_2-down). Two refinements of Lemma TII use the area of the window below a Type II height: Lemma W for q = x + LO − 1, whose down is not read (the deep blocks read before the leftmost visit to q + 2 either lie outside the window and count as downs, or inside and add their area), and Lemma AR for the other q ∈ Q. A branch is cut when the sum of these bounds reaches the target K. The bound does not decrease along a path.

*Lower bounds for what remains.* For (B_1°) and (B_2) the search with the cuts above, a table of the least number of further downs needed to close a request, and the single-sender inequality (S) as a bound for a prefix, ends by itself. For (C) and the later inequalities it does not, and the program uses the following bound: the least further cost ρ(S) of a state S is at least ρ(S⁻), where S⁻ is S with some of its open requests and all its equations deleted, since every continuation admitted by S is admitted by S⁻. The values ρ(S⁻) are computed by the same search and stored in a table under a normal form of the state (a hash with 111 free bits; an entry may be overwritten, which only forgets a bound). Equations are tested by interval propagation and an exact integer simplex, and only unsolvable systems are cut.

*Conclusion of a run.* If the search for a set Q and an order ends without a path of cost < K, no word with this Q and this order has a sum < K. For (C) four of the 128 runs did not end within the time limit; each was replaced by runs in which some heights h ∉ Q of the interval are in turn required to be senders or required not to be, and the runs of each split cover all assignments.

| inequality | senders required (relative to x) | not senders | LO | sets Q × orders | search nodes | time |
|---|---|---|---|---|---|---|
| (B_2) | 0, 2 | 1 | −5 | 128 + 64 | 5.1 · 10⁸ | — |
| (B_1°) | 0, 1 | −1 | −5 | 64 × 3 orders, 38 + 52 runs | — | 18 min (3 cores) |
| (C) | 0, 1, 2 | | −5 | 64 × 2 (four split into 20 runs) | 1.39 · 10¹¹ | 44.3 h |
| (f) | −2, −1, 0, 1 | | −5 | 16 × 2 | 1.02 · 10⁹ | 0.4 h |
| (a9), §5.4 | −2, 0, 1 | −1 | −5 | 32 × 2 | 1.66 · 10⁸ | 4 min |
| (q11) | −2, 0, 1 | −1 | −6 | 64 × 2 | 4.49 · 10⁹ | 93 min |
| (b10) | −3, 0, 1 | −1, −2 | −7 | 128 × 2 | 2.02 · 10⁹ | 54 min |

(For (B_2) the 128 sets are those with x − 1 ∉ T_1 and the 64 those with x − 1 ∈ T_1; there the set Q also records x + 1. For (B_1°) a first order of reading settles 38 sets and the two others the remaining 26. Times are sums over runs on one core, except for (B_1°), where it is the wall time on three cores.) Every run ended with no path below its target. The last five rows use one program, compiled with three values of LO; for (q11) and (b10), where x − 1 is not a sender and may be of Type II, code/last2/proof.md §2 goes through the places of the proof of (C) that change.

*Tests of the programs.* None of these replaces the argument that the search is complete; they test that a program does what the text says.

1. *Real words are not cut.* A separate program computes the charges of a word from the definition, and the search is made to follow that word only, with K one more than its true sum, applying every cut in every state. No word was cut: 25,620 anchors for (B_1°); more than 800,000 for the program of (B_2), most of them from all words of length ≤ 25; nine sets of 12 to 3,850 anchors for the program of (C) and (f) (1,109 of them under the hypothesis of (C); none with the arguments of the split runs); 773 for (a9) and (q11) and 507 for (b10); and, with a scorer written again by a reviewing agent, 16,000 random anchors from mutated words for each of the three programs of the last rows. A second reviewing agent, with its own scorer and a sharper form of the test in which the bound for each height is compared with the true c′(h) in every state, followed 4,387 anchors for (q11), 18,482 for (b10) and 1,086 for (a9) (code/last2/review_indep2.md); none was cut. In the collected words the order d_{x+1} < d_x with x − 1 ∈ T_2 does not occur for (a9); for (q11) and (b10) that agent's mutated words contain it, and it built two such words by hand.
2. *Versions made too strong are noticed.* Deliberately wrong versions (a shifted witness equation, a bound larger by 1, Lemma W or Lemma AR with a wrong constant, a wrong area of a deep block, and others) cut real words in the test of item 1: 16 of 21 for (B_1°), 16 of 19 for the cuts added last in (B_2), all 10 for (q11) and (b10), and three of four further ones tried by the second reviewing agent (the one not noticed sets n_d = 1 at a height of Q that must not be a sender while its D_2-down is unread). The changes not noticed are listed in the proofs; for those the correctness rests on the argument.
3. *Second programs.* For (B_1°) and (B_2), programs written from the text of the proof by agents that did not see the first program finished all runs with the same outcome (for (B_1°), agreement in all 437 runs that both made). For (C) such a program exists for a single sender only. In six cases its search finished and gave the same values; one least path of the first program (single sender, Q = {−3}) could not be followed by it, so the first program admits a continuation that the text does not require and that has not been identified. Admitting more continuations can only lower the computed bounds. For (f), (a9), (q11) and (b10) there is none.
4. *The memory table.* The key of the table omits data that no later move uses. For several sets Q (eight in the runs with LO = −6 and −7) the search was repeated with the full state as key and the bounds compared: no conflict, and conflicts appear with a key that deliberately omits too much.
5. *Reproduction.* For the last five rows every output file names the sha256 of the binary and of the sources. For version 5 we rebuilt, on the same machine and with the same compiler, the three binaries of the last five rows from the sources, with identical hashes, recounted the 598 output files of (C), (a9), (q11) and (b10), and ran (a9), (q11) and (b10) again with the same binaries: the 64, 128 and 256 runs agree with the stored ones in outcome and in every counter of the output, in particular in the number of nodes (4,493,998,297 for (q11) and 2,020,828,483 for (b10); the outputs of the repetition are in code/v5/rerun). The 20 long runs of (C) were not repeated.
6. *Search for counterexamples.* Annealing and random mutation of words for small sums (110,721 anchors for (q11), 181,545 for (b10), and about 1.6 million more with Type II heights at x − 1 or x − 2 scored by the second reviewing agent; the numbers for the others are in the proofs) found no sum below the proved value; the least sums found are in §6.4.

*What is not verified.* The proofs are not formalised and have not been read by a human. For (C), (f), (q11) and (b10) there is one program; the runs of (q11) and (b10) were repeated with the same program, which tests the machine and not the program, and the long runs of (C) were made once. Among the mutated words only 25 of the 64 sets Q of (q11) and 32 of the 128 of (b10) occur, so for the other sets the test of item 1 is empty and the correctness of the program rests on the text. The source of that program was read in full by one reviewing agent, and its parts that depend on the lower end of the interval and on the height x − 1 by a second one, whose reading led to the correction of two sentences of code/last2/proof.md §2.2; the session that wrote the paper read the proofs, the main file and the memory table, but not the files for the bound (5.1) and the simplex. The test of item 4 compares two keys and cannot detect data missing from both. The hash of the memory table can collide (probability below 10⁻¹⁵ for all runs together, for a random hash function). The final text of the proof of (C) and (f) and the proofs of (q11) and (b10) have been read by sessions and agents of one model only (the Gemini model read earlier drafts of (C) and the change of the memory table).

## 7. Discussion

The bound W ≤ (4/3)D is a theorem of AFTD [A1], proved by a verified finite search on bands of six heights; the constants 9/7 [A2] and 6/5 [K1] are better, and the growth bound 1/38 of [K2] is better than the 1/22 that T(7) = 67 gives. Theorem 5.2 with the proofs of §6 is a second, local route to 4/3, inside Chardine's charging scheme: the nine inequalities say how much uncharged and once-charged descent there must be just below a sender, or below two to four senders close together, and the packing of §5.3 shows that this is 2 per sender on average. It is less secure than [A1], which is checked in Lean: three of our inequalities are proved by hand, and six by searches whose completeness is argued in text and whose programs were tested but not verified (§6.7).

The inequalities leave no room in two places. (B_1°) and (S) are attained by words, and the packing fails when the value of (B_1°), (B_2), (B_3), (B_4), (C), (f) or (b10) is lowered by 1 (§5.3). In versions 3 and 4 we wrote that the least sums in our words exceeded all required values except that of (S); this was an artefact of the words we had, and the word with sum 8 for (B_1°) was found only during the work on its proof.

Two features made the proofs long. First, the units at a height can be spent by several senders, so an inequality for a pair or triple must not count a down twice; reading the word backwards from the last D_2-down of the pattern, with the charges fixed by the full word, takes care of this, and the freezing statement of §2 says which charges are already fixed at a given time. Second, Type II heights lower c′ by 2 and break the step "a down followed by a down is not a D_2-down"; Lemmas S, G, H, AA and BB of §6 and Lemmas W and AR of the computer-assisted proofs show that near a Type II height the walk is so constrained that the loss is recovered nearby. In the hand proofs this recovery is the bulk of the case analysis; in the searches it is the cost bound max(c − 2, p + 3m_0 + n_d) and the area of the window. Chardine's conjecture W ≤ D remains far from these methods.

### 7.1 Below 4/3: Type II heights are not the obstruction

Going below 4/3 by the method of §5.3 requires larger values or longer intervals than those of Theorem 5.2: by the duality of §5.3 the nine inequalities with their present values give exactly 2 per sender on S = {0, 3, 6} and on S = {0, 1, 3, 5}, and no more; moreover (B_1°) is attained by a word, so its value cannot be raised on its interval. A constant below 4/3 also changes the weights: W ≤ cD is equivalent to (2 − c)D_2 ≤ cD_0 + (c − 1)D_1, so in units where a once-charged down counts 1, each D_2-down needs θ = (2 − c)/(c − 1), which exceeds 2 as soon as c < 4/3, while Lemma C guarantees only two downs from q + 1 that are not D_2-downs. So the removal of a Type II height q by the units at q + 1 alone (§5.1) works exactly down to c = 4/3; this was pointed out by the Gemini model in its review of version 3. The following lemma finds the missing amount next to q.

**Lemma 7.1.** If q ∈ T_2, then c′(q − 1) + c′(q + 1) ≥ 1.

*Proof.* Let c′(q + 1) = 0. By Lemma TII, A_−(q) = 4, and by Lemma S the valley of d_q is (q, q − 1, q − 2, q − 1); g = d_q + 1 is a down from q − 1 followed by an up. If q − 2 ∈ T_2, Lemma BB (for q − 2 and q) gives c′(q − 1) ≥ 1. If q − 2 ∉ T_2, then c′(q − 1) = c(q − 1); suppose it is 0. Then every down from q − 1 is a D_2-down, so by Lemma A, g is the only one, and it is of Type I. Constraint 1 at h = q − 1 says that no down from q + 1 is A-charged. The window of q contains A_−(q) − 1 = 3 downs from q + 1 (Lemma B), at most one of them B-charged; the other two are uncharged, c(q + 1) ≥ 8 and c′(q + 1) ≥ 6, a contradiction. ∎

On the words we have, the 15,826 Type II heights satisfy the lemma with minimum 2; the branch q − 2 ∈ T_2 with c′(q + 1) = 0 does not occur among them (code/v4solve/lemma_II.py).

**Proposition 7.2.** Suppose that Σ_h c′(h) ≥ θ_1 |T_1| holds for every word, with some θ_1 ≥ 2. Then W ≤ cD for every word with c = (2 + 9θ_1)/(1 + 7θ_1). For θ_1 = 2 this is 4/3, and it is smaller for θ_1 > 2.

*Proof.* Summing Lemma 7.1 over q ∈ T_2, each height occurring at most twice, gives Σ c′ ≥ |T_2|/2. Let λ = 2(θ_1 − 2)/(1 + 2θ_1) ∈ [0, 1) and θ = 5θ_1/(1 + 2θ_1); then (1 − λ)θ_1 = θ and λ/2 = θ − 2, so Σ c′ ≥ θ|T_1| + (θ − 2)|T_2|. As Σ c′ = 4D_0 + D_1 − 2|T_2| and D_2 = |T_1| + |T_2|, this is 4D_0 + D_1 ≥ θD_2, hence (θ + 2)D_0 + D_1 ≥ θD_2, which is W ≤ cD with θ = (2 − c)/(c − 1), that is, c = (2 + θ)/(1 + θ). ∎

So Type II heights do not obstruct constants below 4/3 in this method; what is missing is a derivation of Σ c′ ≥ θ_1|T_1| with θ_1 > 2 from local inequalities of the kind of §5.3. (As a statement the hypothesis is known to hold: 5W ≤ 6D [K1] is 4D_2 ≤ 6D_0 + D_1, which gives 4D_0 + D_1 ≥ (8/3)D_2 and hence Σ c′ ≥ (8/3)|T_1| + (2/3)|T_2|. This was pointed out by Codex in its review of the draft. Proposition 7.2 with θ_1 = 8/3 only returns 78/59 > 6/5, so nothing is gained that way; the point of the proposition is the route from local inequalities.) With the values of Theorem 5.2 the set {0, 3, 6} gives exactly θ_1 = 2, and θ_1 > 2 needs at least (B_3) ≥ 7, (B_2) ≥ 9 and (B_4) ≥ 7, each above what we have proved. We have not proved any constant below 4/3 in this way. The method is also limited: θ < 5/2 whatever θ_1 is, so c > 9/7, the constant of [A2] and [Sn]; the loss is in the factor 1/2 of Σ c′ ≥ |T_2|/2.

### 7.2 Reach times

Independently of the dial, the reach time T(8) gives limsup a(N)/N² ≤ 7/(2(T(8) − 1)) by the argument of §4. This improves on 1/22 only if T(8) > 78 (T(8) ≥ 80 by parity) and on the 1/38 of [K2] only if T(8) > 134; the search for T(7) already visited about 3 × 10¹¹ positions at its last length, and we have not attempted T(8).

## Acknowledgments

Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

[A1] AFTD (Auto-Formalizing Theoretical Domains), *Witnessed up-steps in finite integer unit-step walks are at most four-thirds the down-steps*, research blog, 9 December 2026, https://rainwangphy.github.io/aftd-platform/blog/2026-12-09-arxiv-2612-03291-3/ (Lean theorem recaman_witness_descent_four_thirds).
[A2] AFTD, *In every finite integer walk the number of witnessed rises is at most nine sevenths of the descents*, 13 December 2026, https://rainwangphy.github.io/aftd-platform/d/recaman_witness_descent_nine_sevenths/.
[C] C. Chardine, *Recamán's sequence at high altitude*, arXiv:2612.03291.
[K1] S. Kapre, *A six-fifths bound for witnessed rises and the growth of Recamán's sequence*, author preprint, 13 December 2026, https://sarveshkapre.com/papers/witnessed-rise-bound/.
[K2] S. Kapre, *A 1/38 growth bound for Recamán's sequence*, author preprint, 15 December 2026, https://sarveshkapre.com/papers/recaman-nineteen/.
[MZ] H. Ma and W. Zhang, *A sharp local bound for Chardine's witness–descent problem: an alternative proof alongside the solutions of AFTD and Kapre*, 19 December 2026, https://doi.org/10.5281/zenodo.25464751.
[Sn] FlareZ123/sniper, *Recamán witness–descent inequality* (problems/recaman-witness-descent), https://github.com/FlareZ123/sniper, results dated 4 December 2026: pull request #3272 (3/2), commit b3d96cc4 (4/3), pull request #3491 (9/7).
[T] the-omega-institute/trureturing, issue #40442 (closed 2026-12-05).

## Appendix A. A computer-verified configuration: the 17-head

This appendix concerns the inequality (C) of §5.3 (three consecutive senders x, x + 1, x + 2 ∈ T_1) in one configuration found by annealing. For such senders let T^∗ = max(d_{x+1}, f_{x+2} − 1) and let s_2 be the earliest witness (at height x) of the up d_{x+2} + 1. *Case A* is s_2 > T^∗, *Case B* is s_2 < T^∗; in versions 1–4, Case A of (C) was proved in our notes and Case B was open. (C) is now proved in full by another method (§6.7); this appendix is not used in the proofs of this version and is kept as a record of one verified configuration. The *band units* of a word are the units c(h) (§6.1) summed over the band h ∈ [x − 5, x + 1] of (C).

### A.1 Setting

Let ρ ∈ {+, −}^{294} be the fixed prefix (first 294 letters of `cB_word17s.txt`), x = 15. For a word w = ρ v +^p, let c(w) be the sum of band units: each down from a height in [x − 5, x+1] contributes 4 if it is charged by no up, 1 if charged once, 0 otherwise. Charges are as in §2 and Case B is as defined above. The terminal run of ups has length p = max(20, |v| + 10); by the lemma below (a form of the freezing statement of §2), any run that reaches height x+4 = 19 gives the same values, and p ≥ |v| + 9 always does, since the walk ends v at a height ≥ u_{294} − |v| = 10 − |v|.

**Lemma (freezing at x+4).** Let w be a word that reaches height x+4, let τ = f_{x+4} be its first time there, and let w′ consist of the first τ letters of w followed by ups only. Then
(i) a down of w at a time < τ from a height ≤ x+2 is charged by the same ups in w and in w′;
(ii) no down of w at a time ≥ τ from a height ≤ x+2 is B-charged, so none of them is a D_2-down;
(iii) w is in Case B if and only if w′ is;
(iv) c(w) ≥ c(w′).
Every word in Case B reaches x+4, because the D_2-down from x+2 is B-charged by the first up into x+4.

*Proof.* (i) and (ii) are the freezing statement of §2 with k = x + 4. Case B is a statement about the D_2-downs from x, x + 1, x + 2 (each B-charged, hence before τ by (ii)), the letters after them, f_{x+2}, and the witnesses of the up that follows the D_2-down from x + 2; all of these lie before τ and are the same in w and w′, which gives (iii). For (iv), band downs before τ contribute the same units to c(w) and c(w′) by (i); w′ has no downs after τ, and each band down of w after τ is not a D_2-down by (ii), so it contributes 4 or 1. ∎

As a sanity check (`pad_check.py`), for 18,234 words (the displayed minimal word with up to three flips on [294,338), and random mixtures with it), quadrupling the run changed neither Case B membership nor the score in any word.

### A.2 Statement

**Proposition A.1 (computer-verified).**

1. Let w be a word with prefix ρ that is in Case B, and suppose that its last down before its first arrival at height x+4 = 19 occurs before time 338. Then c(w) ≥ 17. (By the lemma it suffices to treat w′ = ρ v +^p, where v is the part of w′ on [294, 338); the letters of w after its first arrival at height 19 are arbitrary.)
2. The bound is attained.

The proposition bounds Σ c over the band, while (C) needs Σ c′ = Σ c − 2|T_2 ∩ [x − 6, x]|. Without a Type II height in [x − 6, x] the two agree and 17 exceeds the target 14 of Theorem 5.2 (16 in version 2); one Type II height there would leave 15, still above 14, and two would leave 13. The word attaining 17 has no Type II height at all, so its left-hand side of (C) is Σ c′ = 17; this is the smallest value of (C) in our data (§6.4).

3. Among v of length 36 (all letters from time 330 on are ups), exactly one word is in Case B with c ≤ 17:
   `++++--+++---+--++++-+++-+--+++--+-+-`.

### A.3 Method

The letters of v are Boolean variables of a CP-SAT model in which heights, witnesses, both charge rules and the Case B predicate are encoded by equivalences, so that fixing v determines every auxiliary variable. The encoding was compared against an independent direct implementation on fixed words and against exhaustive enumeration on small free intervals (`direct_cpsat_17.py check1`: 80 random words, 15 of them in Case B, 0 mismatches; `check2`: 23 small free intervals, 0 mismatches; logs `direct_cpsat_17_check1.out`, `direct_cpsat_17_check2.out`). Solver: OR-tools 9.12.4544; code and logs are in the repository at the revision that contains this file.

Times are 0-indexed. A free interval of length F is [294, 294+F). Runs with F = 30, 36, 40 cover every word whose letters from time 294+F on are all ups. For F = 44 the interval ends at time 337; the words not covered by a shorter run are exactly those whose last down is at time L ∈ {334, 335, 336, 337}, so four runs (one per L, the letters after L being ups) exhaust the case "last down before time 338".

For (1), the instance c ≤ 16 is infeasible for free intervals of length 30, 36, 40, and, for length 41–44, in each of the four cases "the last down is at time L", L = 334, …, 337 (`run_cpsat_17_cases.sh`; solver logs `direct_cpsat_17_F*_UB16_pad.out`, `direct_cpsat_17_F44_L*.out`). For (2), an explicit word is in `direct_cpsat_17_F44_UB17.txt` and is re-scored by the direct implementation. For (3), we enumerate with blocking clauses until infeasibility (`enum_cpsat_17.py 36 17`, 430 s).

### A.4 What this does not show

- Case B words whose last down before the first arrival at height 19 occurs at a time ≥ 338 are not covered. Inserting closed excursions after time 330 and before that arrival can destroy Case B by moving the unique B-charging up of a height (the first up to that height plus two), so no monotonicity in the length is available for free.
- The prefix ρ is fixed.
- Uniqueness in (3) is for length 36. At length 44, whether all words with c = 17 share the displayed letters on [294,330) is open. A run at F=44 that blocks only the 36 letters on [294,330) found a first solution equal to the displayed word (2400 s); the second solve, asking for any other 36 letters, did not finish in 3000 s (`enum_cpsat_17_F44_proj36.out`), so uniqueness at F=44 is not established.
- An earlier version of these runs appended only 20 ups, which by the lemma is not enough when v ends below height -1; the runs were repeated with p = F+10. The results did not change (lengths 30, 36 and 40 were infeasible with both tails), and no word whose score depends on the tail length has been found; the repeat was needed because the shorter tail was not covered by the argument, not because of an observed miss.
- Infeasibility is as reported by CP-SAT; no independently checkable proof certificate has been produced.
