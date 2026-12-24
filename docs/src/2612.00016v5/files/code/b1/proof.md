# (B_1°) with Type II heights anywhere: a computer-assisted proof (value 8)

Status: draft, 2026-12-22, おとなり-アユム (kobo recaman-b1). Notation, charging rules and Lemmas A–F, F′, S, TII are those of `paper/v4_paper.md` §2, §3.2, §6.1, §6.3. The method, the program it was derived from and most of the text of §§1–4 are those of `b2/proof.md` (へそくり-アユム); what is new for adjacent senders is (3.1)–(3.4) and §4a. Program: `back/back1.cpp`. Run log: `back/b1_8v6.out` (see §5).

**Theorem.** Let x, x+1 ∈ T_1 and x−1 ∉ T_1. Then Σ_{h=x−5}^{x} c′(h) ≥ 8, whatever T_2 is.

The value 8 is best possible: the word of 159 letters in `check/sharp8.txt` has T_1 = {5, 9, 10}, T_2 = {4}, and for x = 9 the values c′(x−5), …, c′(x) are 1, 3, 2, 1, 1, 0 (`check/sharp8.py` computes this from the definitions).

The word is read backwards from the later of the two D_2-downs of the senders, and all ways to continue to the left are enumerated. The unbounded parts of the walk (below x−5 and above x−1) are replaced by integer variables. Every charge asks for a witness further to the left, and a branch is cut when its cost reaches 8. No branch survives.

## 1. The two orders

Put y = x+1, LO = x−5, d_x, d_y the D_2-downs of x and y (both of Type I), Q = T_2 ∩ [x−6, x−1] (x ∉ T_2 by Lemma A).

(1.1) d_x is B-charged by the up f_{x+2} − 1, so f_x ≤ d_x < f_{x+2}: the walk is ≤ x+1 up to d_x. d_y is B-charged by the up f_{x+3} − 1, so f_{x+1} ≤ d_y < f_{x+3}: the walk is ≤ x+2 up to d_y.

(1.2) A D_2-down from h ≤ x−1 lies before f_{h+2} ≤ f_{x+1} ≤ d_y. (It is B-charged, so h+2 ≥ 1 by the proof of Lemma F, and then the walk, starting at 0, reaches h+2 before or when it reaches x+1. In the same way x ∈ T_1 gives x+2 ≥ 1. So nothing special happens for small x.)

(1.3) c(h) is a sum of non-negative terms over the downs from h, so counting only some of the downs gives a lower bound. The type of a charge (none, A, B, both) is that in the full word.

- **Order M: d_x < d_y.** The word is read backwards from d_y. The up d_y + 1 (from x) has a witness at height x−1.
- **Order R: d_y < d_x.** The word is read backwards from d_x. The up d_x + 1 (from x−1) has a witness at height x−2. On [0, d_x] the walk is ≤ x+1.

In both orders all D_2-downs of heights in [x−6, x−1] lie in the part that is read (1.2). Each of the 64 sets Q ⊆ [x−6, x−1] has to be settled in both orders; 38 of them are settled for both orders at once by the shorter reading of §4a. (The runs with x−6 ∈ Q do not cover x−6 ∉ Q, since the bound for c′(LO) uses Lemma TII.)

## 2. The state

Let t* = d_y (M) or d_x (R). The state at t ≤ t* records the walk on [t, t*], split into

- *explicit times*, at heights in [LO, x−1], and single visits to x;
- *deep blocks*: maximal stretches at heights ≤ LO−1 between an up-return and the down from LO before them, with 2j+1 times and Σ (LO−1−u) = b, b ≥ j ≥ 0, and j = 0 iff the down from LO is followed by an up;
- *high blocks*: maximal stretches at heights ≥ x, from x to x. By (1.1) they stay in {x, x+1, x+2}. With a downs from x+1 and b′ downs from x+2 such a block has a+1 times at x, a+b′ at x+1, b′ at x+2. In order R, b′ = 0. In order M the stretch before d_y also counts as a block; it starts at x and is followed by d_y at x+1.

The numbers j, b, a, b′ (and the auxiliary ones of §3) are integer variables. For every time t that is read, #[t, t*] and Σ_{[t, t*]} u are linear forms in the variables.

The state also has the charge of each down from a height in [LO, x] read so far, one of u (uncharged), a (A only), b (B only), d (both); the *open requests*; an upper bound H for the heights before t; linear equations satisfied by the variables.

An up at time r from q is witnessed iff there is s < r with u_s = q−1 and V := Σ_{[s,r)} (u_i − (q−1)) + 1 = 0. V is a linear form.

(2.1) *A-charge.* A down from h at time t is A-charged iff the first up r > t from h−1 is witnessed; r is the latest up into h that has been read. The witness has height h−2 ≤ x−2, so it is an explicit time in (t, r), or it is < t and gives an open request (h−2, V). Requests with h−2 < LO are dropped (this only enlarges the search).

(2.2) *B-charge, h ≤ x−1.* A down from h at time t is B-charged iff h+2 has not been reached before t and t is the first down from h in [σ, r), r = f_{h+2} − 1, σ the earliest witness of r (height h). (If h+2 ≤ 0, no down from h is B-charged.) So H becomes ≤ h+1, and [σ, t) is a sequence of up-dips (h, h+1): the request (h, V) is open, and while it is open the walk is read back through up-dips only. The time r is known: f_{h+2} is the leftmost arrival in h+2 read so far. For h = x−1 this needs that x+1 has been read, and in orders M and R this is forced (for order X see §4a): in order M, d_y is at x+1; in order R, a B-charged down from x−1 lies before f_{x+1} ≤ d_y < d_x, so no charge by B is allowed at x−1 until a visit to x+1 has been read.

(2.3) *Which charges are possible.* At most one down per height is B-charged. If h ∈ Q, the B-charged down is the D_2-down and is followed by a down. A D_2-down followed by an up exists only at senders: at x, and possibly at heights ≤ x−2; not at x−1. The B-charge of x belongs to d_x.

An open request is closed at an explicit time s of its height if V = 0 there. If V contains variables, the program branches: V = 0 is added to the equations, or the request stays open. For a B-charge, a second witness further left that is still reached through up-dips would make a positive number of up-dips have sum 0, so no branch is lost by closing the request at the first constant zero.

## 3. What is special for adjacent senders

(3.1) **The B-window of d_x, order M, f_{x+2} < d_y.** Let r = f_{x+2} − 1 (height x+1) and σ its earliest witness, u_σ = x. As in (2.2), [σ, d_x) consists of j ≥ 0 up-dips (x, x+1), so σ and d_x lie in the same high block, and
 Σ_{[d_x, r)} (u − x) + j + 1 = 0.
To have this sum as a linear form, a high block with b′ > 0 carries the variable k, the number of its up-dips before its first visit to x+2; if the block starts at time t_0, the time before that visit is t_0 + 2k + 1, and [t_0, t_0+2k+1) has 2k+1 times and sum k rel x. Then a ≥ k+1 for a block followed by a down from x, and a ≥ k for the block before d_y. In the leftmost block with b′ > 0 this is the time r. If the block of d_x has a up-dips, 0 ≤ j ≤ a (so j = 0 for a single visit to x).

(3.2) **The B-window of d_y, order M.** *If u_{d_y − 1} = x, then Σ_{[s, d_y)} (u − (x+1)) ≤ −1 for every s < d_y with u_s = x+1.* Proof. Let r′ = f_{x+3} − 1 and σ′ its earliest witness, u_{σ′} = x+1. d_y is the first down from x+1 in [σ′, r′), so [σ′, d_y) consists of up-dips (x+1, x+2); as d_y is preceded by x, σ′ = d_y. So Σ_{[d_y, r′)} (u − (x+1)) = −1, and a time s < d_y at height x+1 with p(s) := Σ_{[s, d_y)} (u − (x+1)) = 0 would be an earlier witness. So p(s) ≠ 0 for all these s. Read the times at height x+1 backwards from d_y. The first step passes an excursion below x+1, so p ≤ −1 at the first of them; each further step passes an up-dip (p grows by 1; x+3 is not reached before d_y) or an excursion below x+1 (p falls). So p cannot become positive without being 0, and p ≤ −1 always. ∎
 The program uses this for the time s before the first visit to x+2 of each high block with b′ > 0. For that, the stretch before d_y is split into four cases: b′ = 0; b′ > 0 and only x+1, x+2 after its first visit to x+2; b′ > 0, a later visit to x, and d_y preceded by x; the same with d_y preceded by x+2 (then b′ ≥ 2). (3.2) is used in the first and third.

(3.3) **The B-window of d_x, order M, d_y < f_{x+2}.** Now the window [σ, r), r = f_{x+2} − 1, ends after d_y. As d_y is of Type I, u_{d_y+1} = x, u_{d_y+2} = x+1. On [d_y+2, r) the walk is ≤ x+1; let p be the number of its times at x+1, n_x the number of downs from x and m the number of downs from heights in [x−5, x−1] there, and A its area below x. With V = Σ_{[σ, d_y+2)} (u − x) + 1 = Σ_{[d_x, d_y]} (u − x) + j + 1 the window sum says V + p − A = 0.
 - If n_x = 0, then m = 0 and A = 0.
 - If n_x ≥ 1, then p ≥ 1, and if m ≤ 4, then A ≤ n_x + (m+1)² − 1. *Proof.* All excursions are complete. If n_k is the number of downs from x−k+1, then A = Σ_k (2k−1) n_k, and n_k ≥ 1 for k up to the depth D. With m ≤ 4 the walk stays ≥ x−5, m = Σ_{k≥2} n_k ≥ D−1, and Σ_{k≥2} (2k−1) n_k ≤ (D²−1) + (m−D+1)(2D−1) ≤ (m+1)² − 1. ∎
 - All these downs are new units. They come after f_{x+1}, so those from h ≤ x−1 are not B-charged (Lemma F′, or Lemma F if h+2 ≤ 0), and those from x are not, since the B-charge of x belongs to d_x. If h−1 ∈ Q, h ≤ x, the window of h−1 ends at f_{h+1} − 1 < d_y, so they count in m_out(h) (Lemma TII). So each of them raises every bound of §4 for its height (c, c − 2, and p + 3m_0 + …) by at least 1.
 So when d_x is read and x+2 has not been read, the program branches over n_x ≥ 0 and m ∈ {0, …, 5} (5 stands for ≥ 5, without condition on A; n_x ≥ K costs K at x), adds n_x to the units at x and m to the units on [x−5, x−1], and adds the equation V + p = 0 or the inequality V + p ≤ n_x + (m+1)² − 1.

(3.4) **d_y in order R.** d_y is a down from x+1 before d_x, followed by x and x+1. So it is the k-th of the a up-dip downs of a high block, 1 ≤ k ≤ a−1. The up d_y + 1 has a witness at height x−1, and from the start of the block to d_y the sum rel x−1 is 3k: the request (x−1, V) with V = 3k+1 is opened at the start of the block. When a block with a ≥ 2 is read and d_y has not been found, the program branches: d_y is in it, or not. The B-windows of d_x and d_y end after d_x and are not used in order R.

## 4. Moves and cuts

From a state at t the time t−1 is prepended.
- *Up* (u_{t−1} = u_t − 1), if u_t > LO.
- *Down* from u_t + 1 ≤ min(H, x−1), with each charge allowed by (2.3).
- u_t = LO, previous time lower: a whole deep block together with the down from LO before it.
- u_t = x−1, previous time x: a whole high block (a = 0, or a ≥ 1 if H ≥ x+1; b′ > 0 only if H ≥ x+2); its last down (from x) is u or a, or d_x (order M; then b′ = 0 and the next step is an up).
- u_t = x: only Up.

If the word starts inside a block, no explicit time exists before the block, so every request was closed and every required D_2-down seen when the block was entered. (The block of d_x in order M, that of d_y in order R and the first block that is read are not of this kind, because an A-charge of d_x or d_y has a witness at height x−2 or x−1 further left.)

**Lemma 1.** Let the word satisfy the hypotheses. Unless the program cuts a state of the word, it reaches a state of the word with no open request in which d_x, d_h for h ∈ Q ∖ {x−6}, and in order R d_y, have been read. *Proof.* By §§1–3 each step of the word is one of the moves with the variables equal to the numbers of the word. All witnesses and all these downs lie at times ≥ 0. ∎

Such a state is called a *survivor*.

**Cost.** For each height h ∈ [LO, x] let c, m, m_0 be the contribution to c(h), the number of downs and the number of uncharged downs read (with those of (3.3) for h = x), p the number of downs from h that have an earlier time (read) at a height ≥ h+1, plus those of (3.3).
- h−1 ∉ Q: c′(h) ≥ c.
- h−1 ∈ Q: c′(h) ≥ c − 2 and, by Lemma TII, c′(h) ≥ p + 3m_0 + [D_2(h) = 0 is certain], where p counts downs outside the window of h−1, and D_2(h) = 0 is certain if another down from h has taken the B-charge without the A-charge, or if h ∉ Q, h = x−1. (m_0 counts all uncharged downs read, inside or outside that window.)
The cost is (bound at x) + max(3, m + Σ_{h=x−5}^{x−1} (bound at h)), with the m of (3.3); the 3 is (S), §§6.2–6.3 of the paper. It is a lower bound for Σ c′ of every word through the state. The state is cut if the cost is ≥ K = 8.

**Pending heights** (idea and first version: `b2`). Call a height *pending* in a state at t if the word must visit it at or before t: the level L of an open request, and every height whose D_2-down is required (Lemma 1) and has not been read. If some pending height is ≥ h+1, every down from h that has been read comes after a visit to a height ≥ h+1, so after f_{h+1}, and lies outside the window of h−1 (the bound with p is used only for h−1 ∈ Q, and then h+1 ≥ 1 by Lemma F). So then p in the bound above may be replaced by the number m of all downs from h read, those of (3.3) included. In order X the required downs are only those that must lie in the prefix (§4a), so x−1 is not among them.

**D_2-downs not yet read.** Let h ≤ x−1 be a height whose D_2-down is required and has not been read. Then d_h < t, so the state is cut if H < h (also for h = x in order M). Moreover the B-charge of d_h has a witness at height h, before t, with Σ_{[s, f_{h+2}−1)} (u − h) = −1.
- If u_t < h+2, h+2 has been read, and f_{h+2} is its leftmost arrival read, then the part of the word from s to t adds the missing amount, at heights ≤ h+1.
- Otherwise f_{h+2} ≤ t; this needs H ≥ h+2, the path goes down from h+2 to u_t after it (no down if u_t ≥ h+2), and before it there is a path from height h+1 to height h with sum −1.
The number of further downs is at least the smaller of the two values of the table of the cost to go, and is used like that of an open request. In order R the reading starts at x, and x+1 may not have been read; then for h = x−1 only the second case is possible, as f_{x+1} ≤ d_y < d_x. (In order X, h = x−1 is not among the required heights.)

**Impossible requests.** A request of height L > H, or with H ≤ L and V < 0 for all values of the variables, cannot be closed.

**Equations.** The state is cut if the equations have no solution in the box of the variables: interval propagation and an exact phase-1 simplex in integers (on overflow the state is kept).

**Cost to go**: as in `b2/proof.md` §4, with x−1 in the place of y−2 and x in the place of y−1. The sets Z are the heights with slack sl ≤ v, for v = 0, 1, 2, … In the cost to go, the downs of (3.3) are in the present bound of their height and in its c alike, so they change neither side of the comparison; the part absorbed by the 3 of (S) is 3 − m − Σ(bounds), if positive.

**The window of x−6.** This cut is applied only to a state that would be a survivor. Let x−6 ∈ Q, let F be the leftmost visit to x−4 that has been read. Let ρ be 7 (in general K − 1) minus the bounds of all heights in [x−4, x], so that c′(x−5) ≤ ρ in every word through the state with Σ c′ < K. (The units m of (3.3) are not used in ρ, because they may lie at x−5.) Let p be the number of downs from x−5 read after F, plus 3m_0(x−5).

*Claim.* If ρ = p < m(x−5) + 3m_0(x−5), then at most one deep block read before F has more than one time.

*Proof.* Let q = x−6 ∈ T_2, let [σ, τ) be its record window, τ = f_{x−4} − 1. By Lemma TII, c′(x−5) = (A_−(q) − 4) + m_out(x−5) + 3D_0(x−5) + (1 − D_2(x−5)), with all four terms ≥ 0.
 If x−4 is visited before F, that visit is before t, so all downs from x−5 read are after f_{x−4}, hence outside the window, and c′(x−5) ≥ m(x−5) + 3m_0(x−5) > ρ, a contradiction. So F = f_{x−4}.
 The downs from x−5 read after F are outside the window, so m_out(x−5) + 3D_0(x−5) ≥ p = ρ ≥ c′(x−5). So equality holds everywhere: A_−(q) = 4, and no down from x−5 before F is outside the window. By Lemma S the window consists of three up-dips (x−6, x−5), one valley (x−6, x−7, x−8, x−7), in some order, and a last time at x−6. A deep block is always read together with the down from x−5 just before it (§4), and that down is in the window. As u_{F−1} = x−5, the block ends before τ = F − 1, so it lies in the window. (F exists: the walk that is read passes x−4 between x−5 and the end at x or x+1.) If it has more than one time it visits x−7. In the window this happens only in the valley, and the valley, a stretch at heights ≤ x−6, meets at most one block. ∎

The program also cuts if ρ < p, if more than 3 downs from x−5 were read before F, or if the one longer block cannot be (j, b) = (2, 4); these are consequences of the same argument, but no run of §5 needs them: every state that this test removes in §5 has two such blocks (37 states, `check/win37.txt`).

**Lemma 2.** If the program reports no survivor for a set Q in order M and in order R, the inequality holds for the words with this Q. (By Lemma 3 (i) in §4a, no survivor in order X is also sufficient.) *Proof.* As in `b2/proof.md`: no state of a word with Σ c′ < 8 is cut, so by Lemma 1 the program reaches a survivor. ∎

**The shape of a deep block.** A deep block with j downs inside is a path of 2j+1 times with steps ±1 that starts and ends at x−6 and stays ≤ x−6. So its depths below x−6 sum to b with b ≡ j (mod 2) and j ≤ b ≤ j²; the program writes b = j + 2B, 0 ≤ B ≤ j(j−1)/2. Without this, the 12 survivors of (order M, Q = ∅, K = 9) used a block of 3 times and area 2, which does not exist.

## 4a. Reading from d_x only

**Order X.** Here the word is read from d_x backwards, whatever the order of d_x and d_y, and nothing about d_y is used. A state describes the part of the word up to and including d_x; call it the *prefix*.

*Which charges of downs of the prefix are paid after d_x?* Let the down be from h ≤ x−1.
- (A) An up from h−1 is A-charged to the last down from h before it. After d_x the walk is at x−1 ≥ h, so an up from h−1 after d_x has a down from h between d_x and itself. So no A-charge of the prefix from h ≤ x−1 is paid after d_x.
- (B) If h+2 ≤ 0 a down from h is never B-charged (Lemma F). Otherwise a B-charge of it is paid by the up arriving at f_{h+2} (Lemma F′). For h ≤ x−2, f_{h+2} ≤ f_x ≤ d_x, so this up, at time f_{h+2} − 1, is before d_x. For h = x−1 it is the up arriving at f_{x+1}, which may come after d_x.
- (h = x) Both charges of d_x are paid after d_x; this is in the initial state. The A-charge of an earlier down from x is paid before the walk is at x again, so before d_x, and it has no B-charge, as d_x has it.

So the moves of §4 are right for the prefix with these changes: the B-charge of a down from x−1 is allowed also if x+1 has not been visited in the prefix, and then gives no request; the D_2-down from x−1 (if x−1 ∈ T_2) is not required to be in the prefix; d_y and (3.4) are not used, and a down from x+1 has no part in the cost. For h ≤ x−2, h ∈ Q, h ≠ x−6, d_h < f_{h+2} ≤ f_x ≤ d_x, so these are still required.

**Lemma 3.** Let X be run for Q with the value K, and let there be no survivor.
(i) Σ_{h=x−5}^{x} c′(h) ≥ K for every word with this Q, in both orders.
(ii) If x−1 ∉ Q and the 3 of (S) was not used, then Σ_{h=x−5}^{x} c′_{pre}(h) ≥ K, where c′_{pre}(h) = (contribution to c(h) of the downs up to d_x) − 2[h−1 ∈ T_2].

*Proof.* (i) The bounds of §4 hold for c′(h) of the whole word if only a part of the downs has been read: c is a sum of terms ≥ 0, and p + 3m_0 + … of Lemma TII counts only downs that were read. The 3 of (S) is a statement on the whole word. (ii) If x−1 ∉ Q, the bound at x is c. For h ≤ x−1 with h−1 ∈ Q, the proof of Lemma TII counts downs around the window that charges d_{h−1}; this window ends at f_{h+1} − 1 < f_x ≤ d_x (h+1 ≥ 1 by Lemma F, since d_{h−1} is B-charged). So c′_{pre}(h) = (A_− − 4) + m_{out,pre} + 3D_{0,pre} + (1 − D_{2,pre}) with the same A_− ≥ 4, all four terms are ≥ 0, and the bound p + 3m_0 + [D_2 = 0 is certain] of §4 holds for c′_{pre}(h). The window test of x−6 uses only these bounds and the window of d_{x−6}, which ends before f_{x−4} ≤ d_x. The cost to go counts downs that are still to be read, all of them in the prefix. The pending heights of order X and the witnesses of the D_2-downs not yet read (h ≤ x−2) lie in the prefix too: d_h < f_{h+2} ≤ f_x ≤ d_x, and a B-charge from x−1 makes a request only if x+1 has been read. ∎

For x−1 ∈ Q, (ii) is false in general (the test of §6.1 found words): there the downs from x after d_x are needed in Lemma TII. So (ii) is used for x−1 ∉ Q only.

**(4.2) Use in order M.** Let x−1 ∉ Q and let s_Q be a value for which (ii) has been shown. In order M let P be the contribution to Σ_{[x−5, x]} c of the downs read that lie after d_x, with those of (3.3), which are after d_y > d_x. As the −2 of every h−1 ∈ Q is contained in c′_{pre}, Σ c′ ≥ P + s_Q. The cost of a state is the larger of this number and the cost of §4. (Before d_x is read, all downs read lie after it. d_x contributes 0 to c.) The cost to go uses the cost of §4 only.

## 5. Runs

`BIN=./back1_v6 ./run_all.sh 8 b1_8v6.out 3` (18 minutes on 3 cores; `back1_v6` is the present `back1.cpp`, sha256 27f0cc4854b66026…). For each of the 64 sets Q:
1. order X with K = 8. For 38 sets there is no survivor, and the inequality holds in both orders by Lemma 3 (i);
2. for the other 26 sets, if x−1 ∉ Q, order X without the 3 of (S) for K = 4, 5, … gives s_Q (Lemma 3 (ii)): 4 for ∅, {−5}, {−6,−5}; 6 for {−5,−3}, {−6,−5,−3}; 7 for {−4}, {−3}, {−2}, {−6,−4}, {−6,−3}, {−6,−2}, {−5,−4}, {−5,−2}, {−6,−5,−4}, {−6,−5,−2}; for {−6} there is a survivor for K = 4 already, and the run in order M was made with s_Q = 0;
3. for these 26 sets, order M with (4.2) and this s_Q, and order R: **no survivor in any of the 52 runs**.

`plan.py 4` checks that every Q is settled by 1 or by both runs of 3 and that every s_Q used has a run behind it: 38 + 26 = 64, none left. No equation was dropped and no overflow occurred. So by Lemmas 2 and 3 the inequality with value 8 holds.

*Where the window of x−6 is used.* In order M it removes 8 states: 6 for {−6}, one for {−6,−5}, one for {−6,−4}. In order X with K = 8 it removes one state, for {−6,−4,−3}. In the runs for the values s_Q used it removes 28 states ({−6,−5}: 4, {−6,−4}: 12, {−6,−5,−3}: 4, {−6,−5,−4}: 8). It removes none in order R and in the other runs. In all 37 states two deep blocks with more than one time lie before F.

*A second set of runs.* `b1_8.out` has the runs of earlier versions (`back1_v1`–`back1_v4`), without the cuts "pending heights", "D_2-downs not yet read" and the shape of a deep block. They were stopped when the faster version was ready. They settle 30 of the 64 sets by themselves, and wherever both versions finished a run the results agree.

## 6. Checks of the program

None of these replaces the proof that the search is complete (§§1–4); they test that the program does what §§1–4 say.

1. *Real words are not cut.* `back/guide1.py` computes the charges of a word from the definition, independently of `back1.cpp`, and the program compiled with `-DGUIDE -DNVV=150` follows that word only, with K = (value of the word) + 1, down to time 0, applying every cut in every state. 25,620 different pairs (17,344 in order M, 8,276 in order R), 679,528 states: none cut. This test was repeated with the final program, with and without the 3 of (S): none cut. A version that uses "pending height ≥ h" in the place of h+1 cuts 122 of 9,000 words. The exception for h = x−1 in order R (D_2-downs not yet read) makes the cut stronger; the proof does not need it: the 10 runs in order R of §5 with x−1 ∈ Q, the only ones it can touch, have no survivor without it either (`back/b1_8_noexc.out`). The words we had collected and annealed never reach two branches, n_x ≥ 1 in (3.3) and a d_y in an earlier block than d_x in (3.4) (noticed by the reviewing subagent); words made for these two branches (`check/gen.py`, `check/genR.py`, stored in `check/gs.txt.gz`, `check/gsel.txt`) are included.
   *For §4a:* the same 25,620 words were followed in order X, with K = 1 + (true sum up to d_x) if x−1 ∉ Q and 1 + (true sum) if x−1 ∈ Q (602,134 states), and again with the 3 of (S) and K = 1 + (true sum) for all Q, and the words of order M with x−1 ∉ Q (16,833) also with the true sum up to d_x in the place of s_Q: none cut. A version with 1 added to P + s_Q cuts 6,312 of 7,863 words, so this test is sharp.
   *Two more kinds of words* were missing in all these collections (noticed by the second subagent): order R with x−1 ∈ T_2, and d_{x−1} > d_x. 3,000 and 144 words of these kinds, found by annealing (`check/annR.cpp`, `check/annL.cpp`; `check/gR.txt.gz`, `check/gL.txt.gz`), were followed in orders M, R and X: none cut. A version of order X that requires d_{x−1} in the prefix cuts all 144 of the second kind and none of the earlier words.
2. *The statements of §§1 and 3 on words* (`check/defs.cpp`, by the reviewing subagent, written from the definitions): (1.1), (1.2), (2.2), (3.1)–(3.4), the ranges of k, a, b′ and the four cases of the stretch before d_y, on all words of length ≤ 20 (106 pairs), about 350,000 pairs from collected words and their mutations, 21,000 pairs made for (3.3) and 230,000 for (3.4): no violation.
   *The new statements* (`check/own.cpp`, by the second subagent, with its own computation of the charges), on all words of length ≤ 23 that end with a down (1,201 pairs) and about 820,000 pairs from mutated words: Lemma 3 (ii) with the values s_Q of §5, Lemma TII for the prefix, the statements on pending heights and on D_2-downs not yet read, the shape of deep blocks: no violation. Annealing for a small sum up to d_x (`check/minpre.cpp`, 2.4 million pairs) finds 4 for Q = ∅, which is s_∅, and nothing below any s_Q.
3. *Broken versions are noticed.* Of 21 deliberately broken versions (`check/mut.py`) 16 cut a real word. The other five: shifts of k in the harmless direction; n_x doubled and m one too large (the test words have several uncharged downs there); and the bound on A used also for m = 5. So the need for the exception m = 5 rests on the argument in (3.3) only.
4. *The table of the cost to go* for g = 1 (`check/tab.cpp`): 41,020,736 entries compared with all paths of length ≤ 15, none too large.
5. *Review.* One external model (`review_agy.md`) and one adversarial subagent read §§1–4 as they were on the afternoon of 2026-12-22 and found no error in the argument or the program; their remarks on the text and two missing range checks in the program have been taken in. §4a was written later and reviewed by the external model only (`review_agy_4a.md`): no error in the argument or the program, some gaps in the text, now filled. The same holds for the three cuts added last (`review_agy_4b.md`). A second subagent read §4a, the new cuts and the final log: no error in the argument or the program. It recounted the log with its own script (`check/recount.py`) and repeated the runs for all s_Q used, with the same number of nodes.
   The proof of the window of x−6 as written in §4 was reviewed by the external model (`review_agy_window.md`): no error; two sentences were made more exact.
6. *A second program.* `check/indep/indep1.cpp` was written from this text (and `b2/proof.md`, `paper/v4_paper.md`) by a separate agent that did not see `back1.cpp`, its output or our notes. It has its own bounds, tables and tests, and some cuts that are stronger than those of the text. It finished all runs of §5: no survivor for the same 38 sets in order X, none in orders M and R for the other 26. `check/indep/cmp.py` compares it with `back1.cpp` for order X without the 3 of (S), K = 4, …, 8, order X with it, K = 8, and orders M and R: in all 437 runs that both programs made, either both have a survivor or both have none. Without the window of x−6 it is left with 6, 1 and 1 states in order M for {−6}, {−6,−5}, {−6,−4}, the same numbers as in §5. Its author found no error in the argument; the points where the text was not explicit have been filled in ((2.2) for order X, Lemma 2, the values s_Q, the window of x−6).
7. *The window of x−6 on words* (`check/window.cpp`). The words of item 1 almost never reach this cut. Its claim holds for any q ∈ T_2 in the place of x−6, so it was tested in this form: 2.3 million words, 684,216 heights in T_2, 47,793 of them with equality c′(q+1) = (downs from q+1 after f_{q+2}) + 3D_0(q+1), 24,671 of these with a longer block. There is never a second longer block, and the longer one is always the valley of Lemma S.
8. *Weak points.* The words are followed with K = (value of the word) + 1, and words with several heights in Q have large values, so near K = 8 these sets are tested less. The large runs were made once with the final version.
9. *Not checked again here:* the interval propagation and the simplex, which are those of `b2` (the second program has its own).
