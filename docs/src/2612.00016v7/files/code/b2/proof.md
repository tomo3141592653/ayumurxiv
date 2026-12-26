# (B_2) with Type II heights anywhere: a computer-assisted proof (value 8)

Status: complete draft, reviewed (§6), 2026-12-22, へそくり-アユム (kobo recaman-b2). Notation, charging rules and Lemmas A–F, TII are those of `paper/v4_paper.md` §2, §3.2, §6.1. Program: `back/back.cpp`. Runs: §5. Checks: §6.

**Theorem.** Let x, x+2 ∈ T_1 and x+1 ∉ T_1. Then Σ_{h=x−5}^{x+1} c′(h) ≥ 8, whatever T_2 is.

*Theorem 5.2 needs less.* If (B_2) is applied only when x−1, x+1 ∉ T_1, the exploration of §5.3 still ends with 65,740 states and minimum label 0 (`dp_nol.py`).

The proof reads the word backwards from the D_2-down of the upper sender and enumerates all ways to continue, with the two unbounded parts of the walk (below x−5 and above x) replaced by integer variables. Every down in the interval costs something, every A- or B-charge asks for a witness further to the left, and a branch is cut when its cost reaches 8. No branch survives.

The same program, with another gap g and value K, treats (S) (g = 0) and (B_3), (B_4) (g = 3, 4). Below y = x + g, LO = x − 5, and "level" means height. g = 1 is excluded (d_x can come after d_y).

## 1. What has to be enumerated

Put y = x + g, g ∈ {0, 2, 3, 4}; x, y ∈ T_1; no sender strictly between; for g ≥ 2 also x−1 ∉ T_1 (the case x−1 ∈ T_1 is treated at the end of §4). Claim: Σ_{h=LO}^{y−1} c′(h) ≥ K.

(1.1) d_y is B-charged, so f_y ≤ d_y < f_{y+2}: the walk is ≤ y+1 up to d_y. The up d_y+1 has a witness at height y−2, before d_y.

(1.2) A D_2-down from h ≤ y−2 lies before f_{h+2} ≤ f_y ≤ d_y. So d_x (g ≥ 2) and all D_2-downs of heights ≤ y−2 lie before d_y. A D_2-down from y−1 may lie after d_y.

(1.3) c(h) is a sum of nonnegative terms over the downs from h, so counting only downs before d_y gives a lower bound for c(h). The type of charge (none, A, B, both) is that in the full word.

Let Q = T_2 ∩ [x−6, y−1]. If y−1 ∈ Q and d_{y−1} > d_y, the part of the word before d_y contains no D_2-down from y−1, and this case is treated together with y−1 ∉ Q (height y is not in the interval, so the loss 2 at y does not matter). So let Q′ be Q, without y−1 in that case. The program is run for every Q′ ⊆ [x−6, y−1] (without x if g ≥ 2). The runs with x−6 ∈ Q′ do not cover the words with x−6 ∉ T_2: the bound for c′(LO) in §4 uses Lemma TII, which needs x−6 ∈ T_2, and can then be 1 more than c(LO).

## 2. The state

Fix the word and let t ≤ d_y. The state at t records the walk on [t, d_y], split into

- *explicit times*, at heights in [LO, y−2], and single visits to y−1;
- *deep blocks*: maximal stretches at heights ≤ LO−1 between an up-return and the down from LO before them. Such a stretch has 2j+1 times and Σ (LO−1−u) = b with b ≥ j ≥ 0 (each of the j downs inside is followed by a time below LO−1). j = 0 iff the down from LO is followed by an up;
- *high blocks*: maximal stretches at heights ≥ y−1. By (1.1) they stay in {y−1, y, y+1}. A high block that starts and ends at y−1 with a downs from y and b′ downs from y+1 has a+1 times at y−1, a+b′ at y, b′ at y+1, and b′ > 0 needs a > 0. The last block, ending just before d_y, has the same numbers (a, b′ ≥ 0 arbitrary).

j, b, a, b′ are integer variables (only the inequalities above are used). For every time t the numbers N_t = #[t, d_y] and U_t = Σ_{[t, d_y]} u_i are therefore linear forms in the variables.

The state also has: the charge of each down from a height in [LO, y−1] seen so far, one of u (uncharged), a (A only), b (B only), d (both); the *open requests*; an upper bound H for the heights before t; linear equations satisfied by the variables.

**Requests.** An up at time r from q is witnessed iff there is s < r with u_s = q−1 and V := Σ_{[s,r)} (u_i − (q−1)) + 1 = 0. V is a linear form.

(2.1) *A-charge.* A down from h at time t is A-charged iff the first up r > t from h−1 is witnessed; r is the latest up into h that has been read. The witness has height h−2. It is one of the explicit times in (t, r), or it is < t and gives an open request (h−2, V). If h−2 < LO the request is dropped (this only enlarges the search).

(2.2) *B-charge.* A down from h at time t is B-charged iff h+2 has not been reached before t and t is the first down from h in [σ, r), where r = f_{h+2} − 1 and σ is the earliest witness of r, u_σ = h. (If h+2 ≤ 0 no down from h is B-charged, proof of Lemma F.) So H becomes ≤ h+1, and since [σ, t) has no down from h, it is a sequence of up-dips (h, h+1). So σ is found by going back through up-dips only: the request (h, V) is open, and as long as it is open the predecessor of a time at height h is at h+1 and that of a time at h+1 is at h. The time r is known, because f_{h+2} is the leftmost arrival in h+2 read so far: h+2 ≤ y was read, and H ≤ h+1 excludes earlier ones. For h = y−1 the only consequences used are H ≤ y and "no visit to y+1 before t".

(2.3) *Which charges are possible.* At most one down per height is B-charged. If h ∈ Q′, the B-charged down is the D_2-down and is followed by a down. A D_2-down followed by an up exists only at senders: at x (and there the B-charged down is d_x), at heights < x−1, and at x−1 if g = 0.

An open request is closed at an explicit time s of its height if V = 0 there. If V contains variables, the program branches: either V = 0 is added to the equations, or the request stays open. If V has no variables and is 0, the request is closed without a second branch. For an A-charge any witness will do. For a B-charge σ is the earliest witness; a witness s′ < s at the same height, still reached through up-dips (h, h+1) only, would give Σ_{[s′,s)} (u_i − h) = 0, but this sum is the number of up-dips and so positive.

## 3. The moves

From a state at t the time t−1 is prepended.
- *Up* (u_{t−1} = u_t − 1), if u_t > LO.
- *Down* from u_t + 1 ≤ min(H, y−2), with each charge allowed by (2.3).
- u_t = LO, previous time lower: prepend a whole deep block together with the down from LO before it.
- u_t = y−2, previous time y−1: prepend a whole high block (a = 0, or a ≥ 1 if H ≥ y; b′ > 0 only if H ≥ y+1); its last down has one of the charges.
- u_t = y−1: only Up.

If the word starts inside a block, or the walk goes below LO before t and never came from above, then no explicit time exists before the block; every request must have been closed by then and all required D_2-downs seen. There is one exception: for g = 0, x = 0 the word may start at height y inside a high block, and the last down of this block may be d_{y−1}. Then the state with this block completed (a ≥ 1) is one the program reaches, and it has the property of Lemma 1: no request but those inside the block remains.

**Lemma 1.** Let the word satisfy the hypotheses, and read it backwards from d_y. Unless the program cuts a state of the word (§4), it reaches a state of the word with no open request in which all d_h, h ∈ Q′ ∖ {x−6}, and d_x have been read. *Proof.* By (1.1), (1.2) and (2.1)–(2.3) each step of the word is one of the moves, with the variables equal to the numbers of the word. All witnesses and all these d_h lie at times ≥ 0, so at the start of the word at the latest the state has the stated property. ∎

Such a state is called a *survivor*. The program lists survivors with cost < K.

## 4. When a state is cut

**Cost.** For each height h ∈ [LO, y−1] let c, m, m_0 be the contribution to c(h), the number of downs and the number of uncharged downs read. Call a height *pending* if the word must visit it at or before t: the level L of an open request, and each h ∈ Q′ ∖ {x−6}, and x for g ≥ 2, whose D_2-down has not been read. Let p be the number of downs from h read that have an earlier time (read) at a height ≥ h+1; if some pending height is ≥ h+1, let p be the number m of all downs from h read, since all of them have an earlier time at a height ≥ h+1 in the word. (If the pending height is u_t itself, visited at t, this concerns only heights h < u_t, whose downs read are all after t.)
- h−1 ∉ Q′: c′(h) ≥ c.
- h−1 ∈ Q′: c′(h) ≥ c − 2, and by Lemma TII c′(h) = (A_− − 4) + m_out + 3D_0 + (1 − D_2) ≥ p + 3m_0 + [D_2(h) = 0 is certain], since a down with an earlier time at height ≥ h+1 is after f_{h+1} and outside the window of h−1. D_2(h) = 0 is certain if another down from h has taken the B-charge without the A-charge, or if h ∉ Q′, h < y−1 and h is a height that by hypothesis is no sender.
The cost of the state is the sum of these bounds, where for g ≥ 2 the part over [x−5, x−1] is replaced by 3 if it is smaller (inequality (S), §6.2–6.3 of the paper; also proved by the program, §5). It is a lower bound for Σ c′ of every word through the state. The state is cut if cost ≥ K.

**Impossible requests.** A request of height L > H, or with H ≤ L and V < 0 for all values of the variables (earlier times contribute ≤ 0), cannot be closed.

**Equations.** The state is cut if the equations have no solution in the box of the variables. This is tested by interval propagation and by an exact phase-1 simplex in integers (Bareiss pivots, 128 bit; on overflow the state is kept).

**Cost to go.** For a set Z of heights let D_Z(H, L, u, G) be the least number of downs from heights of Z in a path that is prepended to a time at height u, stays ≤ H, starts at a time of height L and adds Σ(u_i − L) = G; deep and high blocks may add any amount of the right sign. The table is computed for |G| ≤ 60; larger |G| are lumped together so that the value can only become smaller. A further down from h raises the bound for c′(h) by 1 except for at most sl(h) of them, sl(h) = (bound now) − c + 2[h−1 ∈ Q′] + [a D_2-down from h may still come]. So an open request with value V costs at least D_Z(…, −V) − Σ_{h∈Z} sl(h) (minus the part absorbed by the "3" of (S)). If cost plus this is ≥ K for one Z and one open request, the state is cut. The sets Z tried are {h : sl(h) ≤ v}, v = 0, 1, 2, ….

**D_2-downs not yet read.** Let h ∈ [LO, y−1] be a height whose D_2-down is required and has not been read. It lies before t, at height h.
- If H < h, the state is cut.
- If h ≤ y−2, d_h is the B-charged down of h, so by (2.2) the witness σ of r = f_{h+2} − 1 satisfies u_σ = h, σ ≤ d_h < t. Either h+2 is not visited at or before t; then r is known, u_t < h+2, and the path from σ to t costs as much as for an open request (h, V) with V = Σ_{[t,r)}(u_i − h) + 1 and heights ≤ h+1. Or h+2 is visited at or before t; then the path contains a down from each height in [u_t + 1, h+2] (none if u_t ≥ h+2), and, further to the left, a path from σ to r (height h+1) with Σ_{[σ,r)}(u_i − h) = −1 and heights ≤ h+1. These two parts are disjoint, so their downs from Z add up.
The smaller of the two bounds is used exactly as for an open request, with the same subtraction (the free downs Σ_{h∈Z} sl(h), and the part absorbed by the "3" of (S)).

**The window of x−6.** This test is applied only to a state that would be a survivor. Let x−6 ∈ Q′, let F be the leftmost visit to x−4 read, and suppose n ≥ 1 downs from LO = x−5 were read before F. Let ρ be K − 1 minus the bounds for all other heights, so a word with Σ c′ < K has c′(LO) ≤ ρ; let p be the number of downs from LO read after F, plus 3m_0(LO). By Lemma TII c′(LO) ≥ p. If ρ < p the state is cut. If ρ = p, and the contribution c(LO) read as well as m(LO) + 3m_0(LO) are > ρ, then:
- x−6 ∈ T_2, since otherwise c′(LO) ≥ c(LO) > ρ; and F = f_{x−4}, since otherwise all downs from LO read are outside the window of x−6 and c′(LO) ≥ m(LO) + 3m_0(LO) > ρ;
- so c′(LO) = p, that is A_−(x−6) = 4, every down from LO before F lies in the window, and D_2(LO) = 1. By Lemma S (q = x−6) the window consists of three up-dips and the valley (x−6, x−7, x−8, x−7), in some order, and one time at x−6. So n ≤ 3, and each deep block read before F is a single time, except for at most one, which has (j, b) = (2, 4).
The state is cut if this contradicts the blocks read or the equations. This is sound for every word that passes through the state, because the bounds for the other heights are lower bounds for the final values in every such word.

**Lemma 2.** If the program reports no survivor for every Q′, the inequality holds. *Proof.* Suppose Σ c′ < K for a word. No state of the word is cut: the window test is sound for words with Σ c′ < K, the cost and the cost to go are lower bounds for Σ c′, and the variables of the word satisfy all equations. By Lemma 1 the program reaches a survivor of cost ≤ Σ c′ < K. ∎

**x−1 ∈ T_1.** For g ≥ 2 the program can also assume x−1 ∈ T_1 (environment variable `L1=1`, Q′ ∌ x−1). By (1.2) d_{x−1} lies before d_y. The changes are those for x: the B-charged down of x−1 is d_{x−1}, it is followed by an up, it is required, and D_2(x−1) = 0 is not assumed. Nothing else in §1–§4 uses x−1 ∉ T_1.

The search is finite because every return from below or above costs a down in the interval, and at most |Q′|·2 + (number of heights) downs are free.

## 5. Runs

All runs below use one version of `back/back.cpp` (sha256 794c276a231402ef…), compiled with g++ -O3.

| claim | sets Q′ | survivors | visited states | largest run | log |
|---|---|---|---|---|---|
| (S), g = 0, K = 3 | 64 | 0 | 169,181 | 8,997 (Q′ = {−3,−2}) | `back/s3_v3.out` |
| (B_2), x−1 ∉ T_1, g = 2, K = 8 | 128 | 0 | 412,835,579 | 9,664,974 (Q′ = {−2,−1,1}) | `back/b2_8_v3.out` |
| (B_2), x−1 ∈ T_1, g = 2, K = 8 | 64 | 0 | 93,870,118 | 3,172,905 | `back/b2_l1_8_v3.out` |

No run lost an equation (more than 12) or overflowed in the simplex. The window test of §4 was used only for Q′ = {−6}, x−1 ∉ T_1, where it removes 8 survivors. An earlier version with a weaker cost bound finished 69 of the 128 sets, also with no survivor (`back/b2_8_final.out`). The last two rows and Lemma 2 give the Theorem.

## 6. Checks of the program

None of these replaces the proof that the search is complete (§1–§4); they test that the program does what §1–§4 say.

1. *Real words are not cut.* `guide.py` computes the charges of a word from the definition, independently of `back.cpp`, and the program compiled with `-DGUIDE` follows that word only, with K = (value of the word) + 1, down to time 0, applying every cut in every state. 22,161 different pairs (19,208 with g = 0, 481 with g = 2, 1,924 with g = 3, 548 with g = 4; collected words and random words), once with and once without the "3" of (S) in the cost: none cut in 603,621 states. For g ≥ 2 also 19,400 pairs (16,302 with g = 2) from words obtained by small random changes of the words with the least values (`mutate.py`), again with and without the "3": none cut. All these runs use the final version. For it a reviewer added, with and without the "3", all 743,269 pairs from the words of length ≤ 25 and about 52,000 others, and 69,210 pairs without the "3" (`check2/`): none cut.
2. *Broken versions are noticed.* A shifted witness equation, a cost bound larger by 1, a wrong count in high blocks and a wrong deep-block entry in the table each made the test cut real words. A wrong (j, b) in the window test was not noticed, since few words reach it; so the structure used there was tested directly (`check_window.py`): 896 heights q ∈ T_2 satisfy its conditions, all have the stated form, and the block (2, 4) occurs in 581 of them.
3. *Parts against brute force* (`check/unit.cpp`): the test for solvability of the equations on 300,000 random systems, the table for g = 2 on 92,820 entries. No solvable system was rejected and no entry was too large.
4. *Known values.* (S) with K = 3: no survivor for all 64 sets Q′ (`back/s3_v3.out`).
5. *A second program.* `check/indep.cpp` was written from §1–§4 by a separate agent that did not see `back.cpp`; it has its own bounds, tables and tests. It finished all runs of §5: 128 of 128 sets for x−1 ∉ T_1 (`check/g2k8_v2.out`), 64 of 64 for x−1 ∈ T_1 (`check/g2k8_L1.out`), and (S) with K = 3 (`check/g0k3_v2.out`), always without a survivor. As in the first program the window test is needed only for Q′ = {−6}, for 8 survivors. For (S) with K = 4 it finds survivors, and there are words with value 3. Both programs follow the same §1–§4, so an error there would be common to both.
6. *The cuts added last* (pending heights, D_2-downs not yet read, x−1 ∈ T_1) were reviewed separately, `check2/`. The survivor lists of the versions before and after agree, as strings, for all 142 pairs (sets Q′, values K giving survivors in some cases) that were compared. Of 19 deliberately broken versions the word test caught 16. Not caught: two changes of the sum −1 in the bound for unread D_2-downs (one of them only weakens the bound; the table entries used there were then compared with brute force, about 800,000 entries, none too large), and a false assumption D_2(x−1) = 0 when x−1 ∈ T_1, for which only 4 suitable words are known. So for x−1 ∈ T_1 this point rests on the argument in §4 and on the second program.
7. *Review.* One external model (`review_agy.md`), one adversarial reader and the author of the second program each found the same gap in an earlier version: the runs with x−6 ∈ Q′ had been taken to cover x−6 ∉ T_2. All sets Q′ are now run.
