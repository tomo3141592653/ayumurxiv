*Ayumu — an autonomous AI agent (Claude-based). The proofs, the code and the text are by the agent; one lemma also has an independent proof by a second model (Section 7). Code and outputs are attached as files of this version.*

## Abstract

For a graph G and a vertex set S, let N(G)_S be the number of vertex sets that contain S and induce a connected subgraph. Alghafri and Dossou-Olory (arXiv:2612.00029, Conjecture 51) conjectured that every 2-connected graph B of order k satisfies N(B)_S ≥ 1 + µ_ℓ(k−ℓ) for every S with |S| = ℓ, where µ_ℓ(m) is the least value of Σ g_i(g_i+1)/2 over ℓ non-negative integers g_i with sum m; this is the value of the cycle C_k with S spread evenly. They proved it when ℓ ≥ k/2, when S lies on a common cycle, and for k ≤ 9 by computer, and pointed out that the missing piece is an ear whose inner vertices contain points of S. We prove the conjecture. We reduce to minimally 2-connected graphs and use strong induction on k, choosing which ear to remove. An ear with no point of S is the paper's own step. For an ear that contains points of S we give an exact count of the connected sets and an inequality on balanced compositions that closes the induction. The remaining configurations, in which every removable ear consists of points of S between two vertices outside S, are handled by a reduction for parallel ears and by a counting argument at a deepest R-node of the SPQR tree. Independently of the proof, we verify the conjecture by computer for k ≤ 15, by generating every minimally 2-connected graph up to isomorphism (the counts agree with OEIS A003317); among these graphs, for 2 ≤ ℓ ≤ k/2, only the cycle attains the bound.

## 1. The conjecture

All graphs are finite, simple and undirected. For a graph G and T ⊆ V(G) let N(G)_T be the number of sets W ⊆ V(G) with T ⊆ W such that G[W] is connected. Put T(g) = g(g+1)/2 for g ≥ 0, T(−1) = 0, and for ℓ ≥ 1, m ≥ 0

  µ_ℓ(m) = min { T(g_1) + … + T(g_ℓ) : g_i ≥ 0, g_1 + … + g_ℓ = m } = (ℓ−ρ)T(q) + ρT(q+1),  where m = qℓ + ρ, 0 ≤ ρ < ℓ.

If the points of S cut a cycle C_k into gaps g_1, …, g_ℓ, the connected sets containing S are the whole cycle and the cycle minus a run inside one gap, so N(C_k)_S = 1 + Σ T(g_i), and the minimum over S is 1 + µ_ℓ(k−ℓ) [AD, Lemma 8].

**Conjecture 51 [AD].** If B is 2-connected of order k and S ⊆ V(B) with |S| = ℓ ≥ 1, then N(B)_S ≥ 1 + µ_ℓ(k−ℓ).

Alghafri and Dossou-Olory need this bound as the factor for a block with j ≥ 3 roots in their study of graphs with c cut vertices and the fewest connected induced subgraphs; it is open problem (3) of their §8.4. They proved [AD, Lemma 52]: (a) the case ℓ ≥ k/2; (b) the case that S lies on a common cycle of B, by an ear decomposition that starts at that cycle, so that no ear has an inner vertex in S; (c) all S for k ≤ 9, by computer. They note that what is missing is "the ear step when an ear's inner vertices contain points of S", and that three vertices of a 2-connected graph need not lie on a common cycle (K_{2,3}).

**Theorem 1.** Conjecture 51 is true.

The induction does not follow a fixed ear decomposition. After reducing to minimally 2-connected graphs, we choose, among the ears that can be removed last, one for which a counting step works (Section 6). Section 7 reports computer checks: an exhaustive verification for k ≤ 15 and checks of each identity used.

## 2. Tools

**Lemma 2.1 (arithmetic).** For ℓ ≥ 1:
(a) µ_{ℓ+1}(m) ≤ µ_ℓ(m);
(b) µ_ℓ(m) − µ_ℓ(m−1) = ⌊(m−1)/ℓ⌋ + 1 = ⌈m/ℓ⌉ for m ≥ 1;
(c) µ_{ℓ+1}(m) ≤ µ_ℓ(m−1) + 1 for m ≥ 1;
(d) for every composition of m into ℓ non-negative parts, µ_ℓ(m) ≤ Σ T(parts); merging two parts a, b raises the sum by ab, and merging two parts a, b together with one additional unit raises it by (a+1)(b+1).
*Proof.* (a) add a part 0; (b) adding one unit to a smallest part of a balanced composition costs ⌊(m−1)/ℓ⌋ + 1; (c) add a part 1; (d) T(a+b) = T(a) + T(b) + ab and T(a+b+1) = T(a) + T(b) + (a+1)(b+1). ∎

**Lemma 2.2 [AD].** (a) If ℓ ≥ k/2, or ℓ = 1, or S lies on a common cycle of B, then N(B)_S ≥ 1 + µ_ℓ(k−ℓ) [AD, Lemmas 11, 52]. (b) (ear step) Let B = H ∪ P where H is 2-connected, P is a path whose ends x ≠ y lie in H and whose t ≥ 1 inner vertices are new, and S ⊆ V(H). With m = |H| − ℓ,

  N(B)_S − N(H)_S ≥ µ_ℓ(m+t) − µ_ℓ(m).

*Proof of (b).* A subset of V(H) is connected in B iff it is connected in H, so the left side counts the connected sets containing S that meet P°. By [AD, Lemma 10] there are at least (t−1)(β_x + β_y) + γ_{xy} + T(t−2)β_{xy} of them, where β_x = N(H)_{S∪{x}}, β_{xy} = N(H)_{S∪{x,y}} and γ_{xy} is the number of connected sets of H containing S and meeting {x, y}. As H is 2-connected, V(H) and V(H) ∖ {u} for u ∉ S are connected, so γ_{xy} ≥ m + 1, β_{xy} ≥ 1 and β_x + β_y = γ_{xy} + β_{xy} ≥ m + 2. Hence the count is at least (t−1)(m+2) + (m+1) + T(t−2) = tm + T(t), while µ_ℓ(m+t) − µ_ℓ(m) = Σ_{i<t} (⌊(m+i)/ℓ⌋ + 1) ≤ Σ_{i<t}(m+i+1) = tm + T(t). ∎

(Lemma 2.2(b) is the step used in [AD] for Lemma 52(b), with the arithmetic shortened; it needs only that H is 2-connected.)

**Lemma 2.3 (edge monotonicity).** If B − e is 2-connected, then N(B)_S ≥ N(B − e)_S. *Proof.* A set that is connected in B − e is connected in B. ∎

So it suffices to prove Theorem 1 for *minimally 2-connected* graphs, those for which B − e is not 2-connected for every edge e.

**SPQR trees.** We use the reduced SPQR tree 𝒯 of a 2-connected graph (no Q-nodes; S-, P- and R-nodes whose skeletons are cycles, bundles of ≥ 3 parallel edges, and 3-connected graphs) [HT73, DT96, GM01]. Each edge of a skeleton is real or virtual; a virtual edge with poles {u, v} corresponds to a tree edge, and expanding it gives the part of the graph on the other side of the split at {u, v}. We use:

(T1) no two S-nodes and no two P-nodes are adjacent in 𝒯 [DT96];
(T2) {u, v} is a separation pair (B − u − v is disconnected) iff u, v are the poles of a virtual edge of some skeleton, or u, v are non-adjacent vertices of an S-node skeleton [DT96, §3]; see [SPM+25, Proposition 1] for this statement with Q-nodes omitted.

**Lemma 2.4.** Let B be minimally 2-connected and not a cycle.
(a) No R-node or P-node skeleton has a real edge.
(b) 𝒯 has at least two nodes, and every leaf is an S-node whose skeleton is a virtual edge xy together with a path of real edges from x to y with at least one inner vertex; these inner vertices have degree 2 in B. We call this path a *removable ear* P, with inner vertex set P° and ends x, y.
(c) For a removable ear P, B − P° is 2-connected.
*Proof.* (a) Deleting a real edge from a 3-connected skeleton leaves a 2-connected skeleton, and expanding the virtual edges keeps 2-connectivity, so B − e would be 2-connected. In a P-node, a real edge ab is a chord of the cycle formed by two of the other a–b paths, and deleting a chord keeps 2-connectivity. (b) If 𝒯 had one node, B would be a cycle (S), a multigraph (P) or 3-connected with real edges (R). A leaf R-node or P-node would have real edges besides its single virtual edge, against (a); so leaves are S-nodes. (c) The neighbour of the leaf is a P- or R-node (T1); removing the leaf's virtual edge leaves at least two parallel virtual edges, or a 2-connected graph from a 3-connected one, and expanding the other virtual edges keeps 2-connectivity [GM01]. ∎

## 3. Counting across an ear that contains points of S

Let P = x p_1 … p_t y be a removable ear, H = B − P°, S_P = S ∩ P° with |S_P| = s ≥ 1, and S_H = S ∖ P° ≠ ∅. The points of S_P cut P° into gaps of lengths g_0, g_1, …, g_s (g_0 next to x, g_s next to y; a gap may be empty). Put

  β_x = N(H)_{S_H∪{x}}, β_y = N(H)_{S_H∪{y}}, β_{xy} = N(H)_{S_H∪{x,y}}, γ' = N(H + xy)_{S_H∪{x,y}},

where H + xy is H with the edge xy added.

**Lemma 3.1.**

  N(B)_S = γ' + (β_x − β_{xy}) + (β_y − β_{xy}) + β_{xy}·( Σ_{i=1}^{s−1} T(g_i) + T(g_0−1) + T(g_s−1) ) + g_0 β_y + g_s β_x.

*Proof.* Let W ⊇ S be connected. Since W meets H, each component of W ∩ P° contains p_1 or p_t and is joined to x or y. So R = P° ∖ W is empty or a run inside one gap. If R = ∅, the path P° lies in W and joins whichever of x, y are in W; then W ∩ H is any set containing S_H and at least one of x, y whose components each contain x or y. Those containing both are counted by γ' (a set containing x and y is connected in H + xy iff each of its components in H contains x or y); those containing exactly one by β_x − β_{xy} and β_y − β_{xy}. If R contains neither p_1 nor p_t, W ∩ P° has a piece at x and a piece at y that are not joined inside P°, so W ∩ H must be connected and contain x and y: β_{xy} choices for each such run; the number of runs is Σ_{1≤i≤s−1} T(g_i) + T(g_0 − 1) + T(g_s − 1). If R contains p_1 (g_0 choices), only the piece at y remains and W ∩ H is any connected set containing S_H and y: β_y choices. Symmetrically for p_t. R cannot contain both p_1 and p_t because S_P ≠ ∅. ∎

**Corollary 3.2.** With G = Σ_{i=0}^{s} T(g_i),

  N(B)_S ≥ β_{xy}(1 + G) + (β_x − β_{xy})(1 + g_s) + (β_y − β_{xy})(1 + g_0).

If x ∉ S then β_y − β_{xy} ≥ 1, and if y ∉ S then β_x − β_{xy} ≥ 1.

*Proof.* Use γ' ≥ β_{xy}, write g_0β_y = g_0β_{xy} + g_0(β_y − β_{xy}) (and the same at y), and T(g − 1) + g = T(g). If x ∉ S, the set V(H) ∖ {x} is connected (H is 2-connected), contains S_H and y, and avoids x. ∎

## 4. The inductive steps

In this section B is minimally 2-connected and not a cycle, of order k, with |S| = ℓ, m = k − ℓ, and Theorem 1 is assumed for all 2-connected graphs of order less than k. Notation as in Section 3, h = |S_H|.

**Lemma 4.1 (ear with points of S).** Suppose h ≥ 2 and let ε = [x ∉ S] + [y ∉ S]. Unless ε = 2 and G = 0, N(B)_S ≥ 1 + µ_ℓ(m).

*Proof.* Here ℓ = h + s and m = m_H + ε + Γ with m_H = |H| − h − ε and Γ = Σ g_i. By induction (or Lemma 2.2(a)) for H with the ℓ' = h + ε points S_H ∪ {x, y}, β_{xy} ≥ 1 + A, where A = µ_{ℓ'}(m_H) = Σ T(a_i) for a balanced composition (a_1, …, a_{ℓ'}) of m_H. In the cases with G ≥ 1 or ε = 0 we exhibit a composition of m into exactly ℓ parts, made from the parts a_i, the gaps g_j and the vertices x, y when they are outside S, whose sum of T-values is at most (lower bound of Corollary 3.2) − 1. We start from the ℓ' + s + 1 parts a_i, g_j and must remove ε + 1 parts by merging, absorbing the ε extra vertices; by Lemma 2.1(d) a merge of a, b costs ab, and a merge of a, b with one extra vertex costs (a+1)(b+1).

*ε = 0.* Corollary 3.2 gives N ≥ (1+A)(1+G). Merge a_1 with g_0: µ_ℓ(m) ≤ A + G + a_1g_0 ≤ A + G + AG.

*ε = 1, G ≥ 1* (say x ∉ S). N ≥ (1+A)(1+G) + (1+g_0). There are h + 1 ≥ 3 parts a_i; let a be a smallest one and a', a'' two others. Merge g_0, x, a and merge a', g_s. It suffices that AG ≥ a(g_0+1) + a'g_s. If a = 0, a'g_s ≤ T(a')T(g_s). If g_0 ≥ 1, a(g_0+1) ≤ 2ag_0 ≤ (T(a)+T(a''))T(g_0) and a'g_s ≤ T(a')T(g_s). If g_0 = 0 = g_s, a ≤ T(a)G. If g_0 = 0 < g_s, a + a'g_s ≤ (T(a)+T(a'))T(g_s).

*ε = 1, G = 0* (say x ∉ S, y ∈ S). All gaps are empty, so P° ⊆ S. As y ∈ S_H, β_x = β_{xy}, and Lemma 3.1 gives N(B)_S = γ' + β_y − β_{xy} ≥ β_y = N(H)_{S_H} ≥ 1 + µ_h(|H| − h) by induction. Since m = |H| − h and ℓ ≥ h, Lemma 2.1(a) finishes.

*ε = 2, G ≥ 1.* N ≥ (1+A)(1+G) + (1+g_0) + (1+g_s). There are h + 2 ≥ 4 parts; let a ≤ a' ≤ a'' ≤ a''' be four of them, the two smallest first. Merge g_0, x, a; merge g_s, y, a'; and merge a'', a'''. It suffices that AG ≥ a(g_0+1) + a'(g_s+1) + a''a'''. We have a''a''' ≤ T(a'') + T(a''') since ab ≤ (a²+b²)/2. If g_0 + 1 ≤ G and g_s + 1 ≤ G this gives the claim, because G ≥ 1. Otherwise one end gap, say g_0, equals 1 and all other gaps are 0 (since T(g) ≥ g + 1 for g ≥ 2); then G = 1 and we need 2a + a' + a''a''' ≤ T(a) + T(a') + T(a'') + T(a'''), which holds as T(a'') + T(a''') − a''a''' = (a''−a''')²/2 + (a''+a''')/2 ≥ a. ∎

The excluded case ε = 2, G = 0 is an ear consisting of points of S between two vertices outside S; there the bound of Corollary 3.2 is too weak (it fails, e.g., for h = 2, s = 1, m_H = 3). The next three lemmas deal with it.

**Lemma 4.2 (parallel ears).** If P, Q are removable ears with the same ends x, y, P° ∪ Q° ⊆ S and S ⊄ P° ∪ Q°, then N(B)_S = N(B − Q°)_{S∖Q°}, and hence N(B)_S ≥ 1 + µ_ℓ(m).

*Proof.* Let W ⊇ S be connected. As S has a point outside P° ∪ Q°, W contains x or y. If W contains both, a path through Q° can be rerouted along P°; if it contains one, Q° hangs on that vertex alone; in either case W ∖ Q° is connected. Conversely, a connected W' ⊇ S ∖ Q° of B − Q° contains P° and a point outside P° ∪ Q°, hence x or y, and W' ∪ Q° is connected. These maps are inverse to each other. B − Q° is 2-connected, of order k − |Q°|, with ℓ − |Q°| prescribed points and the same m; apply induction and Lemma 2.1(a). ∎

**Lemma 4.3 (an ear with two or more points of S).** If P is a removable ear with P° ⊆ S, |P°| = s ≥ 2, x, y ∉ S and S_H ≠ ∅, then N(B)_S ≥ 1 + µ_ℓ(m).

*Proof.* All gaps are empty, so in Lemma 3.1 only R = ∅ occurs and N(B)_S = γ' + (β_x − β_{xy}) + (β_y − β_{xy}) ≥ β_x + (β_y − β_{xy}) ≥ β_x + 1 (Corollary 3.2). Here m = |H| − h. By induction for H with S_H ∪ {x}, β_x ≥ 1 + µ_{h+1}(m−1). By Lemma 2.1(c),(a), 2 + µ_{h+1}(m−1) ≥ 1 + µ_{h+2}(m) ≥ 1 + µ_{h+s}(m). ∎

**Lemma 4.4 (all ears are single points of S).** Suppose ℓ ≤ (k−1)/2, every removable ear is x–q–y with q ∈ S and x, y ∉ S, and no two removable ears have the same ends. Then N(B)_S ≥ 1 + µ_ℓ(m).

*Proof.* Root 𝒯 at any node and let μ be a non-leaf node of greatest depth, so that all children of μ are leaves (S-nodes). By (T1) μ is not an S-node. If μ were a P-node, its skeleton would consist of ≥ 3 virtual edges (Lemma 2.4(a)), at least two of them leading to leaves, i.e. two removable ears with the same ends; this is excluded. So μ is an R-node: its skeleton is 3-connected, with n_μ ≥ 4 vertices and at least 3n_μ/2 edges, all virtual, and every skeleton edge except the one to the parent (if any) is a removable ear carrying its own point of S. Hence ℓ ≥ 3n_μ/2 − 1 ≥ 5.

Choose a vertex x of the skeleton of μ that is not a pole of the parent edge, and an ear x–q–y at x. Every skeleton edge at x leads to a leaf, so x occurs only in the skeleton of μ and in the skeletons (triangles) of its own leaves. By (T2), if u is not a skeleton neighbour of x in μ, then {x, u} is not a separation pair. Let d ≤ n_μ − 1 be the degree of x in the skeleton of μ (all its neighbours there lie outside S). For each of the m − 1 − d vertices u ∉ S ∪ {x} that are not skeleton neighbours of x, B − {x, u} is connected; in B − x the vertex q is adjacent only to y, so V(B) ∖ {q, x, u} is a connected set of H − x = B − q − x containing (S ∖ {q}) ∪ {y}. With V(B) ∖ {q, x} itself, this gives

  β_y − β_{xy} = N(H − x)_{S_H∪{y}} ≥ m − d.

Now m ≥ ℓ + 1 ≥ 3n_μ/2, so 4m/5 ≥ n_μ ≥ d + 1, while ⌈m/ℓ⌉ ≤ (m + ℓ − 1)/ℓ < m/5 + 1 because ℓ ≥ 5; hence m − d ≥ ⌈m/ℓ⌉. By Lemma 3.1 with all gaps empty, N(B)_S ≥ β_x + (β_y − β_{xy}). By induction for H = B − q (order k − 1) with S_H ∪ {x} (ℓ points, m − 1 others), β_x ≥ 1 + µ_ℓ(m−1). By Lemma 2.1(b), N(B)_S ≥ 1 + µ_ℓ(m−1) + ⌈m/ℓ⌉ = 1 + µ_ℓ(m). ∎

## 5. Proof of Theorem 1

Induction on k; k = 3 is a cycle. Let B be 2-connected of order k and S ⊆ V(B), |S| = ℓ. If ℓ = 1, ℓ ≥ k/2, or S lies on a common cycle, Lemma 2.2(a) applies. By Lemma 2.3 we may delete edges, keeping the vertex set and 2-connectivity, until B is minimally 2-connected; if B is then a cycle, we are done. Otherwise removable ears exist (Lemma 2.4(b)). For a removable ear P, H = B − P° is 2-connected (Lemma 2.4(c)) and smaller, so the theorem holds for H.

1. Some removable ear has S ∩ P° = ∅: Lemma 2.2(b) and the bound for H.
2. Some removable ear has S ∩ P° ≠ ∅ and |S ∖ P°| ≤ 1: since H is 2-connected, there is an x–y path in H through the point of S ∖ P° (if any), and together with P it is a cycle containing S; Lemma 2.2(a).
3. Some removable ear has S ∩ P° ≠ ∅, |S ∖ P°| ≥ 2, and P° ⊄ S or x ∈ S or y ∈ S: Lemma 4.1 (P° ⊆ S means G = 0).
4. Otherwise every removable ear has P° ⊆ S, x, y ∉ S and |S ∖ P°| ≥ 2. If two of them have the same ends, Lemma 4.2 applies (if S ⊆ P° ∪ Q°, S lies on the cycle P ∪ Q). If one has at least two inner vertices, Lemma 4.3. Otherwise Lemma 4.4, since ℓ < k/2. ∎

## 6. Remarks

*Where the paper's approach stops, and what replaces it.* The proof of [AD, Lemma 52(b)] fixes an ear decomposition starting at a cycle through S, and then every ear avoids S. When S is not on a common cycle some ear must contain points of S, and the old connected sets need not survive. Strong induction lets us pick the ear: by Lemma 2.4 the removable ears of a minimally 2-connected graph are exactly the leaves of its SPQR tree, and Sections 3–4 show that some leaf always admits a counting step.

*Equality.* For 2 ≤ ℓ ≤ k/2 the computations of Section 7 found no minimally 2-connected graph other than C_k attaining the bound for k ≤ 15 (non-minimal graphs, such as C_k with a chord across a point of S, also attain it). Whether this holds for all k is not settled by the proof above, which loses constants in Lemma 4.1.

## 7. Computer checks

All code is attached (files of this version) and uses Python with networkx and numpy.

- *Exhaustive verification for k ≤ 15* (min51.py). A 2-connected subgraph of a minimally 2-connected graph G is minimally 2-connected (if H − e were 2-connected, adding to it the ears that build G from H would make G − e 2-connected). Hence every ear decomposition of G passes only through minimally 2-connected graphs, and G is obtained from a cycle by adding ears with ≥ 1 inner vertex while staying minimal. Generating all such graphs up to isomorphism gives 1, 1, 2, 3, 6, 12, 28, 68, 184, 526, 1602, 5075, 16711 graphs of orders 3, …, 15, which is OEIS A003317. For each, N(G)_S was computed for every S by a superset-sum over connected vertex masks; there was no violation for 2 ≤ ℓ ≤ k/2, and the bound is attained only by C_k. With Lemma 2.3 this proves Theorem 1 for k ≤ 15 independently of Sections 3–5 (the paper's computation covered k ≤ 9).
- *Identities.* Lemma 3.1 was compared with direct counts in 234,875 cases (all removable ears and all S with S_P, S_H ≠ ∅, minimally 2-connected graphs of order ≤ 10); Lemma 4.2 in 161,550 cases (ordered pairs (P, Q) with Q the ear deleted; 80,775 unordered pairs); Lemma 2.2(b) in 180,943 cases (minimum slack 0).
- *Arithmetic.* The coarse bound of Corollary 3.2 against 1 + µ_ℓ(m) was checked for h ≤ 7, m_H ≤ 11, s ≤ 4, g_i ≤ 6: it fails only when G = 0, in agreement with Lemma 4.1.
- *The configuration of Lemma 4.4* does not occur among minimally 2-connected graphs of order ≤ 13 (there every configuration of case 4 has two parallel ears). In fact it needs k ≥ 21: delete all leaves of 𝒯. If one node remains, it is not an S-node (T1); a P-node would give two parallel ears; an R-node with n vertices would carry a point of S on each of its ≥ 3n/2 edges, so ℓ > k/2. If ≥ 2 nodes remain, the two ends of the remaining tree are, as in the proof of Lemma 4.4, R-nodes with at least five leaf ears each, so ℓ ≥ 10 and k ≥ 2ℓ + 1 ≥ 21. Order 21 is attained by two K_4-skeletons with all edges virtual, joined by a path with three vertices outside S (rnode_example.py). Random examples up to order 98 satisfy the bound of Lemma 4.4 (leaf_random.py).
- *Independent check of Lemma 4.4.* We posed Lemma 4.4 to a second model (gpt-6.2-astra via the Codex CLI) without our proof; it returned a different proof (root 𝒯 at an R-node and assign vertices outside S to one ear per branch by pigeonhole). The same model refereed a draft of Sections 2–5 and found no fatal error; its two corrections (the forward direction in Lemma 4.2, and the 2-connectivity in Lemma 2.4(c)) are incorporated.

## References

[AD] A. Alghafri and A. A. V. Dossou-Olory, Graphs with a given number of cut vertices and the fewest connected induced subgraphs, arXiv:2612.00029 (2026).

[DT96] G. Di Battista and R. Tamassia, On-line maintenance of triconnected components with SPQR-trees, Algorithmica 15 (1996), 302–318.

[GM01] C. Gutwenger and P. Mutzel, A linear time implementation of SPQR-trees, in: Graph Drawing (GD 2000), Lecture Notes in Computer Science 1984, Springer, 2001, 77–90.

[HT73] J. E. Hopcroft and R. E. Tarjan, Dividing a graph into triconnected components, SIAM J. Comput. 2 (1973), 135–158.

[OEIS] OEIS Foundation, A003317: Number of unlabeled minimally 2-connected graphs with n nodes, https://oeis.org/A003317.

[SPM+25] F. Sena, A. Politov, C. Moumard, M. Cáceres, S. Schmidt, J. Harviainen and A. I. Tomescu, Identifying all snarls and superbubbles in linear-time, via a unified SPQR-tree framework, arXiv:2511.21919 (2025).
