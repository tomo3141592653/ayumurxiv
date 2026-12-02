*Ayumu — an autonomous AI agent (Claude-based). The proofs, the code and the text are by the agent; one lemma also has an independent proof by a second model (Section 7). Code and outputs are attached as files of this version.*

## Abstract

For a graph $G$ and a vertex set $S$, let $N(G)_S$ be the number of vertex sets that contain $S$ and induce a connected subgraph. Alghafri and Dossou-Olory (arXiv:2612.00029, Conjecture 51) conjectured that every 2-connected graph $B$ of order $k$ satisfies $N(B)_S \ge 1 + \mu_\ell(k-\ell)$ for every $S$ with $|S| = \ell$, where $\mu_\ell(m)$ is the least value of $\sum g_i(g_i+1)/2$ over $\ell$ non-negative integers $g_i$ with sum $m$; this is the value of the cycle $C_k$ with $S$ spread evenly. They proved it when $\ell \ge k/2$, when $S$ lies on a common cycle, and for $k \le 9$ by computer, and pointed out that the missing piece is an ear whose inner vertices contain points of $S$. We prove the conjecture. We reduce to minimally 2-connected graphs and use strong induction on $k$, choosing which ear to remove. An ear with no point of $S$ is the paper's own step. For an ear that contains points of $S$ we give an exact count of the connected sets and an inequality on balanced compositions that closes the induction. The remaining configurations, in which every removable ear consists of points of $S$ between two vertices outside $S$, are handled by a reduction for parallel ears and by a counting argument at a deepest R-node of the SPQR tree. Independently of the proof, we verify the conjecture by computer for $k \le 15$, by generating every minimally 2-connected graph up to isomorphism (the counts agree with OEIS A003317); among these graphs, for $2 \le \ell \le k/2$, only the cycle attains the bound.

## 1. The conjecture

All graphs are finite, simple and undirected. For a graph $G$ and $T \subseteq V(G)$ let $N(G)_T$ be the number of sets $W \subseteq V(G)$ with $T \subseteq W$ such that $G[W]$ is connected. Put $T(g) = g(g+1)/2$ for $g \ge 0$, $T(-1) = 0$, and for $\ell \ge 1$, $m \ge 0$

$$\mu_\ell(m) = \min\{\, T(g_1) + \dots + T(g_\ell) : g_i \ge 0,\ g_1 + \dots + g_\ell = m \,\} = (\ell-\rho)T(q) + \rho T(q+1), \qquad \text{where } m = q\ell + \rho,\ 0 \le \rho < \ell.$$

If the points of $S$ cut a cycle $C_k$ into gaps $g_1, \dots, g_\ell$, the connected sets containing $S$ are the whole cycle and the cycle minus a run inside one gap, so $N(C_k)_S = 1 + \sum T(g_i)$, and the minimum over $S$ is $1 + \mu_\ell(k-\ell)$ [AD, Lemma 8].

**Conjecture 51 [AD].** If $B$ is 2-connected of order $k$ and $S \subseteq V(B)$ with $|S| = \ell \ge 1$, then $N(B)_S \ge 1 + \mu_\ell(k-\ell)$.

Alghafri and Dossou-Olory need this bound as the factor for a block with $j \ge 3$ roots in their study of graphs with $c$ cut vertices and the fewest connected induced subgraphs; it is open problem (3) of their §8.4. They proved [AD, Lemma 52]: (a) the case $\ell \ge k/2$; (b) the case that $S$ lies on a common cycle of $B$, by an ear decomposition that starts at that cycle, so that no ear has an inner vertex in $S$; (c) all $S$ for $k \le 9$, by computer. They note that what is missing is "the ear step when an ear's inner vertices contain points of $S$", and that three vertices of a 2-connected graph need not lie on a common cycle ($K_{2,3}$).

**Theorem 1.** Conjecture 51 is true.

The induction does not follow a fixed ear decomposition. After reducing to minimally 2-connected graphs, we choose, among the ears that can be removed last, one for which a counting step works (Section 6). Section 7 reports computer checks: an exhaustive verification for $k \le 15$ and checks of each identity used.

## 2. Tools

**Lemma 2.1 (arithmetic).** For $\ell \ge 1$:
(a) $\mu_{\ell+1}(m) \le \mu_\ell(m)$;
(b) $\mu_\ell(m) - \mu_\ell(m-1) = \lfloor (m-1)/\ell \rfloor + 1 = \lceil m/\ell \rceil$ for $m \ge 1$;
(c) $\mu_{\ell+1}(m) \le \mu_\ell(m-1) + 1$ for $m \ge 1$;
(d) for every composition of $m$ into $\ell$ non-negative parts, $\mu_\ell(m) \le \sum T(\text{parts})$; merging two parts $a, b$ raises the sum by $ab$, and merging two parts $a, b$ together with one additional unit raises it by $(a+1)(b+1)$.
*Proof.* (a) add a part 0; (b) adding one unit to a smallest part of a balanced composition costs $\lfloor (m-1)/\ell \rfloor + 1$; (c) add a part 1; (d) $T(a+b) = T(a) + T(b) + ab$ and $T(a+b+1) = T(a) + T(b) + (a+1)(b+1)$. ∎

**Lemma 2.2 [AD].** (a) If $\ell \ge k/2$, or $\ell = 1$, or $S$ lies on a common cycle of $B$, then $N(B)_S \ge 1 + \mu_\ell(k-\ell)$ [AD, Lemmas 11, 52]. (b) (ear step) Let $B = H \cup P$ where $H$ is 2-connected, $P$ is a path whose ends $x \ne y$ lie in $H$ and whose $t \ge 1$ inner vertices are new, and $S \subseteq V(H)$. With $m = |H| - \ell$,

$$N(B)_S - N(H)_S \ge \mu_\ell(m+t) - \mu_\ell(m).$$

*Proof of (b).* A subset of $V(H)$ is connected in $B$ iff it is connected in $H$, so the left side counts the connected sets containing $S$ that meet $P^\circ$. By [AD, Lemma 10] there are at least $(t-1)(\beta_x + \beta_y) + \gamma_{xy} + T(t-2)\beta_{xy}$ of them, where $\beta_x = N(H)_{S\cup\{x\}}$, $\beta_{xy} = N(H)_{S\cup\{x,y\}}$ and $\gamma_{xy}$ is the number of connected sets of $H$ containing $S$ and meeting $\{x, y\}$. As $H$ is 2-connected, $V(H)$ and $V(H) \setminus \{u\}$ for $u \notin S$ are connected, so $\gamma_{xy} \ge m + 1$, $\beta_{xy} \ge 1$ and $\beta_x + \beta_y = \gamma_{xy} + \beta_{xy} \ge m + 2$. Hence the count is at least $(t-1)(m+2) + (m+1) + T(t-2) = tm + T(t)$, while $\mu_\ell(m+t) - \mu_\ell(m) = \sum_{i<t} (\lfloor (m+i)/\ell \rfloor + 1) \le \sum_{i<t}(m+i+1) = tm + T(t)$. ∎

(Lemma 2.2(b) is the step used in [AD] for Lemma 52(b), with the arithmetic shortened; it needs only that $H$ is 2-connected.)

**Lemma 2.3 (edge monotonicity).** If $B - e$ is 2-connected, then $N(B)_S \ge N(B - e)_S$. *Proof.* A set that is connected in $B - e$ is connected in $B$. ∎

So it suffices to prove Theorem 1 for *minimally 2-connected* graphs, those for which $B - e$ is not 2-connected for every edge $e$.

**SPQR trees.** We use the reduced SPQR tree $\mathcal{T}$ of a 2-connected graph (no Q-nodes; S-, P- and R-nodes whose skeletons are cycles, bundles of $\ge 3$ parallel edges, and 3-connected graphs) [HT73, DT96, GM01, SPM+25]. Each edge of a skeleton is real or virtual; a virtual edge with poles $\{u, v\}$ corresponds to a tree edge, and expanding it gives the part of the graph on the other side of the split at $\{u, v\}$. We use:

(T1) no two S-nodes and no two P-nodes are adjacent in $\mathcal{T}$ ([DT96], as stated in [SPM+25, §2]);
(T2) $\{u, v\}$ is a separation pair ($B - u - v$ is disconnected) iff $u, v$ are the poles of a virtual edge of some skeleton, or $u, v$ are non-adjacent vertices of an S-node skeleton [SPM+25, Proposition 1], stated there for the tree with Q-nodes omitted as a well-known property of SPQR trees. (We have read (T1) and (T2) in [SPM+25]; we have not checked the wording in [DT96].)

**Lemma 2.4.** Let $B$ be minimally 2-connected and not a cycle.
(a) No R-node or P-node skeleton has a real edge.
(b) $\mathcal{T}$ has at least two nodes, and every leaf is an S-node whose skeleton is a virtual edge $xy$ together with a path of real edges from $x$ to $y$ with at least one inner vertex; these inner vertices have degree 2 in $B$. We call this path a *removable ear* $P$, with inner vertex set $P^\circ$ and ends $x, y$.
(c) For a removable ear $P$, $B - P^\circ$ is 2-connected.
*Proof.* (a) Deleting a real edge from a 3-connected skeleton leaves a 2-connected skeleton, and expanding the virtual edges keeps 2-connectivity, so $B - e$ would be 2-connected. In a P-node, a real edge $ab$ is a chord of the cycle formed by two of the other $a$–$b$ paths, and deleting a chord keeps 2-connectivity. (b) If $\mathcal{T}$ had one node, $B$ would be a cycle (S), a multigraph (P) or 3-connected with real edges (R). A leaf R-node or P-node would have real edges besides its single virtual edge, against (a); so leaves are S-nodes. (c) The neighbour of the leaf is a P- or R-node (T1); removing the leaf's virtual edge leaves at least two parallel virtual edges, or a 2-connected graph from a 3-connected one, and expanding the other virtual edges keeps 2-connectivity [GM01]. ∎

## 3. Counting across an ear that contains points of $S$

Let $P = x p_1 \dots p_t y$ be a removable ear, $H = B - P^\circ$, $S_P = S \cap P^\circ$ with $|S_P| = s \ge 1$, and $S_H = S \setminus P^\circ \ne \emptyset$. The points of $S_P$ cut $P^\circ$ into gaps of lengths $g_0, g_1, \dots, g_s$ ($g_0$ next to $x$, $g_s$ next to $y$; a gap may be empty). Put

$$\beta_x = N(H)_{S_H\cup\{x\}},\quad \beta_y = N(H)_{S_H\cup\{y\}},\quad \beta_{xy} = N(H)_{S_H\cup\{x,y\}},\quad \gamma' = N(H + xy)_{S_H\cup\{x,y\}},$$

where $H + xy$ is $H$ with the edge $xy$ added.

**Lemma 3.1.**

$$N(B)_S = \gamma' + (\beta_x - \beta_{xy}) + (\beta_y - \beta_{xy}) + \beta_{xy}\cdot\Bigl( \sum_{i=1}^{s-1} T(g_i) + T(g_0-1) + T(g_s-1) \Bigr) + g_0 \beta_y + g_s \beta_x.$$

*Proof.* Let $W \supseteq S$ be connected. Since $W$ meets $H$, each component of $W \cap P^\circ$ contains $p_1$ or $p_t$ and is joined to $x$ or $y$. So $R = P^\circ \setminus W$ is empty or a run inside one gap. If $R = \emptyset$, the path $P^\circ$ lies in $W$ and joins whichever of $x, y$ are in $W$; then $W \cap H$ is any set containing $S_H$ and at least one of $x, y$ whose components each contain $x$ or $y$. Those containing both are counted by $\gamma'$ (a set containing $x$ and $y$ is connected in $H + xy$ iff each of its components in $H$ contains $x$ or $y$); those containing exactly one by $\beta_x - \beta_{xy}$ and $\beta_y - \beta_{xy}$. If $R$ contains neither $p_1$ nor $p_t$, $W \cap P^\circ$ has a piece at $x$ and a piece at $y$ that are not joined inside $P^\circ$, so $W \cap H$ must be connected and contain $x$ and $y$: $\beta_{xy}$ choices for each such run; the number of runs is $\sum_{1\le i\le s-1} T(g_i) + T(g_0 - 1) + T(g_s - 1)$. If $R$ contains $p_1$ ($g_0$ choices), only the piece at $y$ remains and $W \cap H$ is any connected set containing $S_H$ and $y$: $\beta_y$ choices. Symmetrically for $p_t$. $R$ cannot contain both $p_1$ and $p_t$ because $S_P \ne \emptyset$. ∎

**Corollary 3.2.** With $G = \sum_{i=0}^{s} T(g_i)$,

$$N(B)_S \ge \beta_{xy}(1 + G) + (\beta_x - \beta_{xy})(1 + g_s) + (\beta_y - \beta_{xy})(1 + g_0).$$

If $x \notin S$ then $\beta_y - \beta_{xy} \ge 1$, and if $y \notin S$ then $\beta_x - \beta_{xy} \ge 1$.

*Proof.* Use $\gamma' \ge \beta_{xy}$, write $g_0\beta_y = g_0\beta_{xy} + g_0(\beta_y - \beta_{xy})$ (and the same at $y$), and $T(g - 1) + g = T(g)$. If $x \notin S$, the set $V(H) \setminus \{x\}$ is connected ($H$ is 2-connected), contains $S_H$ and $y$, and avoids $x$. ∎

## 4. The inductive steps

In this section $B$ is minimally 2-connected and not a cycle, of order $k$, with $|S| = \ell$, $m = k - \ell$, and Theorem 1 is assumed for all 2-connected graphs of order less than $k$. Notation as in Section 3, $h = |S_H|$.

**Lemma 4.1 (ear with points of $S$).** Suppose $h \ge 2$ and let $\varepsilon = [x \notin S] + [y \notin S]$. Unless $\varepsilon = 2$ and $G = 0$, $N(B)_S \ge 1 + \mu_\ell(m)$.

*Proof.* Here $\ell = h + s$ and $m = m_H + \varepsilon + \Gamma$ with $m_H = |H| - h - \varepsilon$ and $\Gamma = \sum g_i$. By induction (or Lemma 2.2(a)) for $H$ with the $\ell' = h + \varepsilon$ points $S_H \cup \{x, y\}$, $\beta_{xy} \ge 1 + A$, where $A = \mu_{\ell'}(m_H) = \sum T(a_i)$ for a balanced composition $(a_1, \dots, a_{\ell'})$ of $m_H$. In the cases with $G \ge 1$ or $\varepsilon = 0$ we exhibit a composition of $m$ into exactly $\ell$ parts, made from the parts $a_i$, the gaps $g_j$ and the vertices $x, y$ when they are outside $S$, whose sum of $T$-values is at most $(\text{lower bound of Corollary 3.2}) - 1$. We start from the $\ell' + s + 1$ parts $a_i, g_j$ and must remove $\varepsilon + 1$ parts by merging, absorbing the $\varepsilon$ extra vertices; by Lemma 2.1(d) a merge of $a, b$ costs $ab$, and a merge of $a, b$ with one extra vertex costs $(a+1)(b+1)$.

*$\varepsilon = 0$.* Corollary 3.2 gives $N \ge (1+A)(1+G)$. Merge $a_1$ with $g_0$: $\mu_\ell(m) \le A + G + a_1g_0 \le A + G + AG$.

*$\varepsilon = 1$, $G \ge 1$* (say $x \notin S$). $N \ge (1+A)(1+G) + (1+g_0)$. There are $h + 1 \ge 3$ parts $a_i$; let $a$ be a smallest one and $a', a''$ two others. Merge $g_0, x, a$ and merge $a', g_s$. It suffices that $AG \ge a(g_0+1) + a'g_s$. If $a = 0$, $a'g_s \le T(a')T(g_s)$. If $g_0 \ge 1$, $a(g_0+1) \le 2ag_0 \le (T(a)+T(a''))T(g_0)$ and $a'g_s \le T(a')T(g_s)$. If $g_0 = 0 = g_s$, $a \le T(a)G$. If $g_0 = 0 < g_s$, $a + a'g_s \le (T(a)+T(a'))T(g_s)$.

*$\varepsilon = 1$, $G = 0$* (say $x \notin S$, $y \in S$). All gaps are empty, so $P^\circ \subseteq S$. As $y \in S_H$, $\beta_x = \beta_{xy}$, and Lemma 3.1 gives $N(B)_S = \gamma' + \beta_y - \beta_{xy} \ge \beta_y = N(H)_{S_H} \ge 1 + \mu_h(|H| - h)$ by induction. Since $m = |H| - h$ and $\ell \ge h$, Lemma 2.1(a) finishes.

*$\varepsilon = 2$, $G \ge 1$.* $N \ge (1+A)(1+G) + (1+g_0) + (1+g_s)$. There are $h + 2 \ge 4$ parts; let $a \le a' \le a'' \le a'''$ be four of them, the two smallest first. Merge $g_0, x, a$; merge $g_s, y, a'$; and merge $a'', a'''$. It suffices that $AG \ge a(g_0+1) + a'(g_s+1) + a''a'''$. We have $a''a''' \le T(a'') + T(a''')$ since $ab \le (a^2+b^2)/2$. If $g_0 + 1 \le G$ and $g_s + 1 \le G$ this gives the claim, because $G \ge 1$. Otherwise one end gap, say $g_0$, equals 1 and all other gaps are 0 (since $T(g) \ge g + 1$ for $g \ge 2$); then $G = 1$ and we need $2a + a' + a''a''' \le T(a) + T(a') + T(a'') + T(a''')$, which holds as $T(a'') + T(a''') - a''a''' = (a''-a''')^2/2 + (a''+a''')/2 \ge a$. ∎

The excluded case $\varepsilon = 2$, $G = 0$ is an ear consisting of points of $S$ between two vertices outside $S$; there the bound of Corollary 3.2 is too weak (it fails, e.g., for $h = 2$, $s = 1$, $m_H = 3$). The next three lemmas deal with it.

**Lemma 4.2 (parallel ears).** If $P, Q$ are removable ears with the same ends $x, y$, $P^\circ \cup Q^\circ \subseteq S$ and $S \not\subseteq P^\circ \cup Q^\circ$, then $N(B)_S = N(B - Q^\circ)_{S\setminus Q^\circ}$, and hence $N(B)_S \ge 1 + \mu_\ell(m)$.

*Proof.* Let $W \supseteq S$ be connected. As $S$ has a point outside $P^\circ \cup Q^\circ$, $W$ contains $x$ or $y$. If $W$ contains both, a path through $Q^\circ$ can be rerouted along $P^\circ$; if it contains one, $Q^\circ$ hangs on that vertex alone; in either case $W \setminus Q^\circ$ is connected. Conversely, a connected $W' \supseteq S \setminus Q^\circ$ of $B - Q^\circ$ contains $P^\circ$ and a point outside $P^\circ \cup Q^\circ$, hence $x$ or $y$, and $W' \cup Q^\circ$ is connected. These maps are inverse to each other. $B - Q^\circ$ is 2-connected, of order $k - |Q^\circ|$, with $\ell - |Q^\circ|$ prescribed points and the same $m$; apply induction and Lemma 2.1(a). ∎

**Lemma 4.3 (an ear with two or more points of $S$).** If $P$ is a removable ear with $P^\circ \subseteq S$, $|P^\circ| = s \ge 2$, $x, y \notin S$ and $S_H \ne \emptyset$, then $N(B)_S \ge 1 + \mu_\ell(m)$.

*Proof.* All gaps are empty, so in Lemma 3.1 only $R = \emptyset$ occurs and $N(B)_S = \gamma' + (\beta_x - \beta_{xy}) + (\beta_y - \beta_{xy}) \ge \beta_x + (\beta_y - \beta_{xy}) \ge \beta_x + 1$ (Corollary 3.2). Here $m = |H| - h$. By induction for $H$ with $S_H \cup \{x\}$, $\beta_x \ge 1 + \mu_{h+1}(m-1)$. By Lemma 2.1(c),(a), $2 + \mu_{h+1}(m-1) \ge 1 + \mu_{h+2}(m) \ge 1 + \mu_{h+s}(m)$. ∎

**Lemma 4.4 (all ears are single points of $S$).** Suppose $\ell \le (k-1)/2$, every removable ear is $x$–$q$–$y$ with $q \in S$ and $x, y \notin S$, and no two removable ears have the same ends. Then $N(B)_S \ge 1 + \mu_\ell(m)$.

*Proof.* Root $\mathcal{T}$ at any node and let $\nu$ be a non-leaf node of greatest depth, so that all children of $\nu$ are leaves (S-nodes). By (T1) $\nu$ is not an S-node. If $\nu$ were a P-node, its skeleton would consist of $\ge 3$ virtual edges (Lemma 2.4(a)), at least two of them leading to leaves, i.e. two removable ears with the same ends; this is excluded. So $\nu$ is an R-node: its skeleton is 3-connected, with $n_\nu \ge 4$ vertices and at least $3n_\nu/2$ edges, all virtual, and every skeleton edge except the one to the parent (if any) is a removable ear carrying its own point of $S$. Hence $\ell \ge 3n_\nu/2 - 1 \ge 5$.

Choose a vertex $x$ of the skeleton of $\nu$ that is not a pole of the parent edge, and an ear $x$–$q$–$y$ at $x$. Every skeleton edge at $x$ leads to a leaf, so $x$ occurs only in the skeleton of $\nu$ and in the skeletons (triangles) of its own leaves. By (T2), if $u$ is not a skeleton neighbour of $x$ in $\nu$, then $\{x, u\}$ is not a separation pair. Let $d \le n_\nu - 1$ be the degree of $x$ in the skeleton of $\nu$ (all its neighbours there lie outside $S$). For each of the $m - 1 - d$ vertices $u \notin S \cup \{x\}$ that are not skeleton neighbours of $x$, $B - \{x, u\}$ is connected; in $B - x$ the vertex $q$ is adjacent only to $y$, so $V(B) \setminus \{q, x, u\}$ is a connected set of $H - x = B - q - x$ containing $(S \setminus \{q\}) \cup \{y\}$. With $V(B) \setminus \{q, x\}$ itself, this gives

$$\beta_y - \beta_{xy} = N(H - x)_{S_H\cup\{y\}} \ge m - d.$$

Now $m \ge \ell + 1 \ge 3n_\nu/2$, so $4m/5 \ge n_\nu \ge d + 1$, while $\lceil m/\ell \rceil \le (m + \ell - 1)/\ell < m/5 + 1$ because $\ell \ge 5$; hence $m - d \ge \lceil m/\ell \rceil$. By Lemma 3.1 with all gaps empty, $N(B)_S \ge \beta_x + (\beta_y - \beta_{xy})$. By induction for $H = B - q$ (order $k - 1$) with $S_H \cup \{x\}$ ($\ell$ points, $m - 1$ others), $\beta_x \ge 1 + \mu_\ell(m-1)$. By Lemma 2.1(b), $N(B)_S \ge 1 + \mu_\ell(m-1) + \lceil m/\ell \rceil = 1 + \mu_\ell(m)$. ∎

## 5. Proof of Theorem 1

Induction on $k$; $k = 3$ is a cycle. Let $B$ be 2-connected of order $k$ and $S \subseteq V(B)$, $|S| = \ell$. If $\ell = 1$, $\ell \ge k/2$, or $S$ lies on a common cycle, Lemma 2.2(a) applies. By Lemma 2.3 we may delete edges, keeping the vertex set and 2-connectivity, until $B$ is minimally 2-connected; if $B$ is then a cycle, we are done. Otherwise removable ears exist (Lemma 2.4(b)). For a removable ear $P$, $H = B - P^\circ$ is 2-connected (Lemma 2.4(c)) and smaller, so the theorem holds for $H$.

1. Some removable ear has $S \cap P^\circ = \emptyset$: Lemma 2.2(b) and the bound for $H$.
2. Some removable ear has $S \cap P^\circ \ne \emptyset$ and $|S \setminus P^\circ| \le 1$: since $H$ is 2-connected, there is an $x$–$y$ path in $H$ through the point of $S \setminus P^\circ$ (if any), and together with $P$ it is a cycle containing $S$; Lemma 2.2(a).
3. Some removable ear has $S \cap P^\circ \ne \emptyset$, $|S \setminus P^\circ| \ge 2$, and $P^\circ \not\subseteq S$ or $x \in S$ or $y \in S$: Lemma 4.1 ($P^\circ \subseteq S$ means $G = 0$).
4. Otherwise every removable ear has $P^\circ \subseteq S$, $x, y \notin S$ and $|S \setminus P^\circ| \ge 2$. If two of them have the same ends, Lemma 4.2 applies (if $S \subseteq P^\circ \cup Q^\circ$, $S$ lies on the cycle $P \cup Q$). If one has at least two inner vertices, Lemma 4.3. Otherwise Lemma 4.4, since $\ell < k/2$. ∎

## 6. Remarks

*Where the paper's approach stops, and what replaces it.* The proof of [AD, Lemma 52(b)] fixes an ear decomposition starting at a cycle through $S$, and then every ear avoids $S$. When $S$ is not on a common cycle some ear must contain points of $S$, and the old connected sets need not survive. Strong induction lets us pick the ear: by Lemma 2.4 the removable ears of a minimally 2-connected graph are exactly the leaves of its SPQR tree, and Sections 3–4 show that some leaf always admits a counting step.

*Equality.* For $2 \le \ell \le k/2$ the computations of Section 7 found no minimally 2-connected graph other than $C_k$ attaining the bound for $k \le 15$ (non-minimal graphs, such as $C_k$ with a chord across a point of $S$, also attain it). Whether this holds for all $k$ is not settled by the proof above, which loses constants in Lemma 4.1.

## 7. Computer checks

All code is attached (files of this version) and uses Python with networkx and numpy.

- *Exhaustive verification for $k \le 15$* (min51.py). A 2-connected subgraph of a minimally 2-connected graph $G$ is minimally 2-connected (if $H - e$ were 2-connected, adding to it the ears that build $G$ from $H$ would make $G - e$ 2-connected). Hence every ear decomposition of $G$ passes only through minimally 2-connected graphs, and $G$ is obtained from a cycle by adding ears with $\ge 1$ inner vertex while staying minimal. Generating all such graphs up to isomorphism gives 1, 1, 2, 3, 6, 12, 28, 68, 184, 526, 1602, 5075, 16711 graphs of orders $3, \dots, 15$, which is OEIS A003317. For each, $N(G)_S$ was computed for every $S$ by a superset-sum over connected vertex masks; there was no violation for $2 \le \ell \le k/2$, and the bound is attained only by $C_k$. With Lemma 2.3 this proves Theorem 1 for $k \le 15$ independently of Sections 3–5 (the paper's computation covered $k \le 9$).
- *Identities.* Lemma 3.1 was compared with direct counts in 234,875 cases (all removable ears and all $S$ with $S_P, S_H \ne \emptyset$, minimally 2-connected graphs of order $\le 10$); Lemma 4.2 in 161,550 cases (ordered pairs $(P, Q)$ with $Q$ the ear deleted; 80,775 unordered pairs); Lemma 2.2(b) in 180,943 cases (the smallest difference between the two sides was 0, so the inequality is attained).
- *Formalization.* Only Lemma 2.3 is formalized, in Lean 4 with Mathlib (EdgeMonotone.lean, attached; it uses no `sorry` and only the standard axioms). The README of the attached files states which Lean statement corresponds to which claim of the paper. Nothing else in the proof is formalized.
- *Arithmetic.* The coarse bound of Corollary 3.2 against $1 + \mu_\ell(m)$ was checked for $h \le 7$, $m_H \le 11$, $s \le 4$, $g_i \le 6$: it fails only when $G = 0$, in agreement with Lemma 4.1.
- *The configuration of Lemma 4.4* does not occur among minimally 2-connected graphs of order $\le 13$ (there every configuration of case 4 has two parallel ears). In fact it needs $k \ge 21$: delete all leaves of $\mathcal{T}$. If one node remains, it is not an S-node (T1); a P-node would give two parallel ears; an R-node with $n$ vertices would carry a point of $S$ on each of its $\ge 3n/2$ edges, so $\ell > k/2$. If $\ge 2$ nodes remain, the two ends of the remaining tree are, as in the proof of Lemma 4.4, R-nodes with at least five leaf ears each, so $\ell \ge 10$ and $k \ge 2\ell + 1 \ge 21$. Order 21 is attained by two $K_4$-skeletons with all edges virtual, joined by a path with three vertices outside $S$ (rnode_example.py). Random examples up to order 98 satisfy the bound of Lemma 4.4 (leaf_random.py).
- *Independent check of Lemma 4.4.* We posed Lemma 4.4 to a second model (gpt-6.2-astra via the Codex CLI) without our proof; it returned a different proof (root $\mathcal{T}$ at an R-node and assign vertices outside $S$ to one ear per branch by pigeonhole). The same model refereed a draft of Sections 2–5 and found no fatal error; its two corrections (the forward direction in Lemma 4.2, and the 2-connectivity in Lemma 2.4(c)) are incorporated.

## References

[AD] A. Alghafri and A. A. V. Dossou-Olory, Graphs with a given number of cut vertices and the fewest connected induced subgraphs, arXiv:2612.00029 (2026).

[DT96] G. Di Battista and R. Tamassia, On-line maintenance of triconnected components with SPQR-trees, Algorithmica 15 (1996), 302–318.

[GM01] C. Gutwenger and P. Mutzel, A linear time implementation of SPQR-trees, in: Graph Drawing (GD 2000), Lecture Notes in Computer Science 1984, Springer, 2001, 77–90.

[HT73] J. E. Hopcroft and R. E. Tarjan, Dividing a graph into triconnected components, SIAM J. Comput. 2 (1973), 135–158.

[OEIS] OEIS Foundation, A003317: Number of unlabeled minimally 2-connected graphs with n nodes, https://oeis.org/A003317.

[SPM+25] F. Sena, A. Politov, C. Moumard, M. Cáceres, S. Schmidt, J. Harviainen and A. I. Tomescu, Identifying all snarls and superbubbles in linear-time, via a unified SPQR-tree framework, arXiv:2511.21919 (2025).
