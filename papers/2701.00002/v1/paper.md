# When are the SLOCC prices of random tensor networks determined by their entropies?

## 1. Introduction

**Setting.** A random tensor network is a toy model of holography: put a maximally entangled pair on every edge of a graph, project every bulk vertex onto a random tensor, and keep the boundary legs. For large bond dimension the entropy of a boundary region is the minimum cut times the logarithm of the bond dimension [HNQTWY]. This is the discrete form of the Ryu–Takayanagi formula.

Entropies do not exhaust multipartite entanglement. Two GHZ states and three Bell pairs arranged in a triangle have the same entropies for three parties [NW]. Reflected entropy and multi-entropies see more, through minimal surfaces that divide the bulk into three or more parts [AFLR3, AFLR4]. Here we consider the quantities that decide which states can be converted into which by SLOCC, asymptotically in the number of copies. By Strassen's duality these are the points of the asymptotic spectrum of tensors: maps $\varphi$ from tensors to nonnegative reals that are monotone under local linear maps, multiplicative under $\otimes$, additive under $\oplus$ and normalized on GHZ states. We call $\log_2\varphi$ a price.

**Question.** Which prices of a random tensor network are already determined by its entropies, and where in the geometry is the rest?

**Results.** All tensors are over $\mathbb C$. $\mathrm{MinCut}_b(W)$ is the minimum cut of a weighted graph $W$ for a bipartition $b$ of its boundary vertices.

1. *(Proposition 3.1.)* For Haar random bulk tensors and bond dimensions $\lfloor D^{W_e}\rfloor$, the price divided by $\log_2D$ converges to $v_\varphi(W)$, the least cost of placing the bulk vertices in $X_\varphi$, an edge costing its weight times its length. This is a corollary of Zhou's network elimination theorem and the Zariski closure of price sublevel sets.
2. *(Theorem 4.1; the core is [Zhou, Theorem 3.24] and [PR], see below.)* $v_\varphi(W)$ is a function of the minimum cuts if and only if $X_\varphi$ is a real tree. Then $v_\varphi(W)=\sum_b\theta_b\mathrm{MinCut}_b(W)$ with fixed $\theta_b\geq0$. Planar networks with at most one bulk vertex and three active boundary vertices already decide the question.
3. *(Corollary 4.3.)* The non-crossing upper quantum functionals, including the quantum functionals with singleton weights, have trees as their spaces. On Haar random networks they see only the entropies.
4. *(Theorem 6.1.)* On the same graph, Haar random and random stabilizer networks have equal entropies to leading order but, in general, different Euclidean prices. For three parties the difference is positive exactly when the minimum three-way cut exceeds half the sum of the minimum cuts. When the minimum cut separating $C$ from $AB$ is unique, this is exactly when the Markov gap of the Haar network is nonzero at leading order in $\log D$, while that of the stabilizer network vanishes. The stabilizer side rests on Diao's theorem that the Euclidean price of a stabilizer state is the Crofton average of its cut entropies [Diao], recalled in §5.

**What is known.** The following results are not ours.

- The least cost $v_\varphi(W)$ of placing the bulk vertices in $X_\varphi$ is the regularized optimal price of the network over all choices of bulk tensors, $\sup_NM(q^N)/N$ in the notation of (3.1) [Zhou, Definition 3.13, Theorem 3.19]; at a fixed bond dimension the optimum is $M(q)$, which can be smaller (for the unit star at $D=2$ they are $3/2$ and $\sqrt3$ at the equilateral Euclidean point); the numbers $\sqrt3$ and $3/2$ for the equilateral triangle are in [Zhou, Figure 2]. The setting there is the complexity of tensors, not random tensors.
- The mathematical core of Theorem 4.1. The equivalence of (1) and (4) is [Zhou, Theorem 3.24, (1)⇔(4)]: by [Zhou, Theorem 3.23] his two capacities at the budget $1_S$ are the values of our star and our triangle. That on a tree the optimal placement splits into one minimum cut per edge, which is (1)⇒(2), is the classical cut approach to facility location on trees [PR]; we include a short proof.
- The identity $\varphi(\psi)^2=\varphi(T_M)$ for stabilizer states and the resulting Euclidean price formula, Theorem 5.1 and Corollary 5.2, are due to Diao [Diao, Theorems 4.1 and 4.2], for all finite abelian local groups. We found our proof for prime dimension before we knew that paper, and keep it because it is short and different.
- Related facts: generic tensors are at least as expensive as special ones [Tomar, Lemma 3.5 and Proposition 1.1]; the Euclidean price of a subgroup code is [ATG, Theorem A.1], used for CSS states in [Rao]; twice the entropy vector of a stabilizer state is that of a CSS state [SC, Corollary 1]; [TL] remarks that minimum cuts in the price of a shared bit also occur in holographic tensor networks; the wire prices of the quantum functionals and of their laminar extensions are tree metrics [Ald, Theorem A]; [Gre, Theorem 1.2] characterizes trees among geodesic spectral spaces by the price of a shared label on triples; the inequalities $L\leq E\leq T$ and $E=L\Leftrightarrow T=L$ of Theorem 6.1(b) are in our earlier preprint [AH, Theorem 3.1]; we reprove them here, by a different argument for $E=L\Rightarrow T=L$.

**What is new.** The following are, as far as we know, new.

- Proposition 3.1: Haar random bulk tensors attain the optimal price $M(q)$ at every bond dimension, with probability one, so $v_\varphi(W)$ is the leading price of a Haar random network. With the minimum-cut formula for entropies this turns Theorem 4.1 into a statement about random tensor networks: their leading prices are a function of their leading entropies exactly at the points whose space is a tree.
- Corollary 4.3: the values of the non-crossing quantum functionals on networks with bulk vertices, as weighted sums of minimum cuts.
- Proposition 4.4: at tree points and for integer weights, the price of a Haar random network at finite $D$ differs from the limit by $O(D^{-1/2})$.
- Theorem 6.1: the comparison of Haar random and random stabilizer networks with the same entropies, and, for three parties, the equivalence of a positive price difference with $T>L$ and with a nonzero leading Markov gap; Proposition 6.2, showing that the uniqueness of the wedge is needed; Proposition 6.3, the conversion rate $\sqrt3/2$ for the unit star.

We searched arXiv and, by titles and abstracts, Hexagon, on 2 January 2027.

**Physical reading of Theorem 6.1.** The Markov gap $S_R(A:B)-I(A:B)$ vanishes on sums of triangle states, that is, on states made of bipartite entanglement and GHZ-like correlations [ZSTR, Theorem 14], so a nonzero gap rules out that form. A random stabilizer network is always of the first kind: it has Markov gap zero, and its Euclidean price is fixed by its entropies. A Haar random network with the same graph has the same leading entropies. Theorem 6.1 says that, for three parties at the equilateral Euclidean point, its price exceeds that of the stabilizer network exactly when its Markov gap is of order $\log D$. So in these random tensor networks, when the minimum cut separating $C$ from $AB$ is unique and at leading order in $\log D$, the SLOCC price and the reflected entropy detect the same tripartite structure; without uniqueness they do not (Proposition 6.2), and the geometric condition for both is $T>L$: no three-way cut of the bulk is as cheap as half the sum of the three minimum cuts. Conversion from the stabilizer network to the Haar network then has rate at most $C_x(W)/E_x(W)<1$ in the sense made precise after Theorem 6.1, although the bipartite constraints allow rate 1; for the unit star the rate is exactly $\sqrt3/2$ (Proposition 6.3).

**Dependence.** We rely on [Ope-E], [Ope-M] and [ATG], which are preprints. §7 lists what we use and what we checked.

## 2. Prices and the space of a spectral point

Let $\varphi$ be a spectral point on $k$ parties, normalized by $\varphi(\mathrm{GHZ}_2)=2$, where $\mathrm{GHZ}_2$ is the $k$-party GHZ tensor of rank 2. Fix a scale $c>0$ and set $h(T)=c\log_2\varphi(T)$. The scale only changes units. Let $d(i,j)$ be the price of one Bell pair between parties $i$ and $j$. It is a pseudometric.

By [Ope-E, Corollary 3.4 and Theorem 4.3] there is a complete CAT(0) space with a compatible system of prices for tensors whose legs are placed at arbitrary points, and points $x_1,\dots,x_k$ in it at which these prices are $h$. The price of a Bell pair of dimension $q$ between two points is their distance times $\log_2q$. Let $X_\varphi$ be the closed convex hull of $x_1,\dots,x_k$. It does not depend on the choices, up to isometry fixing the $x_i$ [Zhou, Definition 3.17; Ope-M, Lemma 5.2].

Two cases matter below.

- *Euclidean points.* For $x_1,\dots,x_k\in\mathbb R^m$, not all equal, there is a spectral point whose space is their convex hull with the Euclidean metric [Ope-E, Theorems 1.1, 1.2]. It is obtained from a compatible system of prices on all finite subsets of $\mathbb R^m$. By a *Euclidean spectral point* we always mean the restriction of such a system to $x_1,\dots,x_k$, at the scale at which Bell pair prices are Euclidean distances.
- *Trees.* $X_\varphi$ may be a finite metric tree.

A *network* $W$ is a finite graph with vertex set $[k]\sqcup B$, boundary $[k]$, bulk $B$, and nonnegative real edge weights $W_e$. Put
$$v_\varphi(W)=\min_{x:B\to X_\varphi}\ \sum_{e=uv}W_e\,d(x_u,x_v),\qquad x_i\text{ fixed for }i\in[k].$$
For $D\geq2$ the state $\Psi_D(W)$ is obtained by putting $\sum_{a=1}^{q_e}|aa\rangle$ with $q_e=\lfloor D^{W_e}\rfloor$ on every edge and applying to all legs at each bulk vertex an independent random linear functional. Its distribution is Haar on unit vectors or complex Gaussian; the two give the same state up to a scalar. For $b=\{S,S^c\}$ a bipartition of $[k]$ let $\mathrm{MinCut}_b(W)$ be the least weight of edges between $U$ and its complement over $U\subseteq[k]\sqcup B$ with $U\cap[k]=S$. The entropy of $S$ in $\Psi_D(W)$ is $\mathrm{MinCut}_b(W)\log_2D+o(\log D)$ in probability [HNQTWY]. So "determined by the entropies" means, to leading order, a function of the vector $(\mathrm{MinCut}_b(W))_b$.

## 3. One random network

**Proposition 3.1.** Fix $\varphi$ and $W$, and let $D$ run over the integers $\geq2$. With probability one, $h(\Psi_D(W))/\log_2D\to v_\varphi(W)$.

*Proof.* Let $M(q)$ be the supremum of $h$ over all choices of bulk functionals, for bond dimensions $q=(q_e)$.

*A random choice attains $M(q)$.* The output is a polynomial function of the functionals, which range over a complex vector space $V$. For every real $B$ the tensors with $h\leq B$, together with $0$, form a Zariski closed set [Ope-E, Lemma 2.1]. By definition of $M(q)$, for each $n$ the functionals whose output has price at most $M(q)-1/n$ form a proper Zariski closed subset of $V$. It has measure zero. So does the union over $n$, and outside it the price is $M(q)$. Since $D$ runs over a countable set, with probability one $h(\Psi_D(W))=M(q(D))$ for all $D$.

*Upper bound.* Place the bulk vertices anywhere in $X_\varphi$. This extends the prices to the bulk vertices at the same scale [Zhou, Lemma 3.18]. Applying functionals does not increase the price, so $M(q)\leq\sum_e\log_2q_e\,d(x_u,x_v)$. Hence $M(q(D))\leq v_\varphi(W)\log_2D$.

*Lower bound.* For an edge-weighted graph with bond dimensions $q$, the $N$-th tensor power has bond dimensions $q^N$, and functionals on the power may couple all copies. Thus [Zhou, Theorems 3.14 and 3.19 with Lemma 2.29] say
$$\sup_N M(q^N)/N=v_\varphi(\log_2q).\tag{3.1}$$
Also $M(q^{N})\ge nM(q^{N/n})$ when $n$ divides $N$, by taking products of functionals, and $M$ is nondecreasing in each $q_e$, by extending functionals by zero and projecting at the boundary. Let $\epsilon>0$. Choose an integer $K$ and put $Q_e=2^{\lfloor KW_e\rfloor}$. Since $v_\varphi$ is homogeneous and changes by at most $\mathrm{diam}(X_\varphi)\,|\delta W_e|$ when $W_e$ changes by $\delta W_e$, we have $v_\varphi(\log_2Q)\geq K(v_\varphi(W)-\epsilon)$ for $K$ large. By (3.1) choose $N$ with $M(Q^N)\geq NK(v_\varphi(W)-2\epsilon)$. For large $D$ let $n=\lfloor\log_2D/(KN)\rfloor$. Then $Q_e^{Nn}\leq2^{KNnW_e}\leq D^{W_e}$, and the left side is an integer, so $Q_e^{Nn}\leq q_e(D)$. Therefore $M(q(D))\geq nM(Q^N)\geq nNK(v_\varphi(W)-2\epsilon)$, and $nNK/\log_2D\to1$. ∎

The exceptional null set depends on $\varphi$. We do not claim the limit for all spectral points at once.

The proof uses nothing about the distribution except that it does not charge proper algebraic subsets. Random stabilizer tensors do charge them, and §6 shows that the conclusion fails for them.

## 4. Prices determined by entropies

Bipartitions $b,b'$ of $[k]$ are *compatible* if, writing $S_b$ for the part of $b$ not containing $k$, the sets $S_b,S_{b'}$ are nested or disjoint. A family is *non-crossing* if its members are pairwise compatible.

**Theorem 4.1.** For a spectral point $\varphi$ on $k\geq2$ parties the following are equivalent.

1. $X_\varphi$ is a real tree.
2. There are a non-crossing family $\mathcal B$ and $\theta_b>0$ with $v_\varphi(W)=\sum_{b\in\mathcal B}\theta_b\,\mathrm{MinCut}_b(W)$ for every network $W$.
3. $v_\varphi(W)$ is a function of $(\mathrm{MinCut}_b(W))_b$ on all networks.
4. The same as 3 on networks that are planar with the boundary on the outer face in one (equivalently, every) cyclic order, that have at most one bulk vertex, and in which at most three boundary vertices have edges of positive weight.

*Proof.* (2)⇒(3)⇒(4) is clear.

**(4)⇒(1).** For $k=2$ the space is a segment. Let $k\geq3$ and take three parties $i,j,l$. Let $W$ be the star: one bulk vertex joined to $i,j,l$ by edges of weight 1. Let $W'$ be the triangle: edges $ij,jl,li$ of weight ½ and no bulk vertex. Both are planar with the boundary on the outer face in any cyclic order. For a bipartition $b$ separating one of the three from the other two, both minimum cuts are 1. For all other $b$ both are 0. By (4),
$$\min_{z\in X_\varphi}\bigl(d(x_i,z)+d(x_j,z)+d(x_l,z)\bigr)=\tfrac12\bigl(d(x_i,x_j)+d(x_j,x_l)+d(x_l,x_i)\bigr).$$
Let $z$ attain the minimum. Adding the three triangle inequalities $d(x_i,x_j)\leq d(x_i,z)+d(z,x_j)$ gives "≥" in the display, so each of them is an equality and $z$ lies on all three geodesics. Hence every triple of sites spans a tripod.

This makes $X_\varphi$ a tree, as in [Zhou, proof of Theorem 3.24]. Let $G_i$ be the geodesic from $x_1$ to $x_i$. By the tripod property for $x_1,x_i,x_j$ we have $G_i\cap G_j=[x_1,z]$, and for $y\in G_i$, $y'\in G_j$ outside it the geodesic from $y$ to $y'$ is $[y,z]\cup[z,y']$. So the union of the $G_i$ is compact and contains the geodesic between any two of its points. It is therefore the convex hull $X_\varphi$. It is a tree, because $G_j$ meets $G_1\cup\dots\cup G_{j-1}$ in an initial segment.

**(1)⇒(2).** $X_\varphi$ is the convex hull of $k$ points in a tree, hence a finite metric tree whose leaves are among the $x_i$. Take as its vertices the sites $x_i$ and the branch points. Let $\mathcal E$ be its edges and $\ell_t$ the length of $t\in\mathcal E$. Removing an interior point of $t$ leaves two components. Each contains a site, and this defines a bipartition $b(t)$. These bipartitions are pairwise compatible, and different edges give different bipartitions.

*Lower bound.* Let $x$ be any placement of the bulk vertices. The distance between two points of the tree is the length of the set of points separating them. So $\sum_eW_ed(x_u,x_v)$ is the integral over the points $s$ of the tree of the weight of the edges whose ends are separated by $s$. Except at finitely many $s$, this is the weight of a cut for $b(t)$, where $t\ni s$. Hence the sum is at least $\sum_t\ell_t\mathrm{MinCut}_{b(t)}(W)$.

*The bound is attained.* For $b=b(t)$ let $A_b$ be the smallest vertex set, for inclusion, among those with $A_b\cap[k]=S_b$ and cut weight $\mathrm{MinCut}_b$. It exists by submodularity of the cut weight $w$. If $S_b\subseteq S_{b'}$, then $A_b\cap A_{b'}$ and $A_b\cup A_{b'}$ are admissible for $b$ and $b'$. Since $w(A_b\cap A_{b'})+w(A_b\cup A_{b'})\leq w(A_b)+w(A_{b'})$, both are minimum cuts and $A_b\subseteq A_{b'}$. If $S_b\cap S_{b'}=\emptyset$, then $w(A_b\setminus A_{b'})+w(A_{b'}\setminus A_b)\leq w(A_b)+w(A_{b'})$ gives in the same way $A_b\cap A_{b'}=\emptyset$.

Given a vertex $v$ of $W$, choose for every $t\in\mathcal E$ the closed side of $t$ that contains the sites in $S_{b(t)}$ if $v\in A_{b(t)}$, and the other closed side otherwise. Here the closed side is a component of the tree with the interior of $t$ removed. Any two chosen sides intersect. The only ways to fail would be $v\in A_b\cap A_{b'}$ with $S_b,S_{b'}$ disjoint, or $v\in A_b\setminus A_{b'}$ with $S_b\subseteq S_{b'}$. Both are excluded. Pairwise intersecting subtrees of a finite tree have a common point, and since a side has been chosen for every edge, that point is a single vertex $x_v$. For $v=i\in[k]$ it is $x_i$. An edge $uv$ of $W$ then has $d(x_u,x_v)=\sum\ell_t$ over those $t$ with exactly one of $u,v$ in $A_{b(t)}$. Summing over the edges of $W$, the cost is $\sum_t\ell_tw(A_{b(t)})=\sum_t\ell_t\mathrm{MinCut}_{b(t)}(W)$. ∎

*Remark 4.2.* Condition 3 quantifies over all real weights. If one wants every boundary vertex to be active, add to both $W$ and $W'$ the same edges between cyclically neighbouring boundary vertices, with the same weights: both prices and all minimum cuts change by equal amounts, and planarity is kept.

**Corollary 4.3.** Let $\mathcal B$ be a non-crossing family of bipartitions of $[k]$, $\theta$ a probability vector on it, and $F^\theta$ the non-crossing upper quantum functional of [VZ, §6.7]. Then $X_{F^\theta}$ is a tree and, with $c=1$, $v_{F^\theta}(W)=\sum_b\theta_b\mathrm{MinCut}_b(W)$. In particular this holds for the quantum functionals of [CVZ] with weights on the single parties.

*Proof.* $F^\theta$ is a spectral point and $F^\theta\leq\prod_bR_b^{\theta_b}$, where $R_b$ is the rank of the flattening along $b$ [VZ, Theorem 6.8]. The rank of $\Psi_D(W)$ along $b$ is at most the product of the bond dimensions of any cut for $b$. So $v_{F^\theta}(W)\leq\sum_b\theta_b\mathrm{MinCut}_b(W)$ by Proposition 3.1. On networks without bulk vertices this is an equality by [VZ, Corollary 6.15]. Let $W,W'$ be the star and the triangle on three parties. They have the same minimum cuts, so $v(W)\leq\sum_b\theta_b\mathrm{MinCut}_b(W)=v(W')$. The triangle inequality gives $v(W)\geq v(W')$. Hence $v(W)=v(W')$ for every triple, and the proof of (4)⇒(1) shows that $X_{F^\theta}$ is a tree. By (1)⇒(2), $v_{F^\theta}=\sum_{b'}\theta'_{b'}\mathrm{MinCut}_{b'}$ for some non-crossing family. On networks without bulk vertices the two formulas agree, so $\sum_b\theta_b\,\delta_b=\sum_{b'}\theta'_{b'}\,\delta_{b'}$, where $\delta_b(i,j)=1$ if $b$ separates $i,j$ and $0$ otherwise. After discarding splits of weight 0 and the trivial split, a metric has at most one decomposition as a positive combination of pairwise compatible splits [BD], so the families and weights coincide. ∎

The corollary answers, for random tensor networks, how the quantum functionals are related to the holographic entropy cone: on these states they are linear functions on the cone. It does not say that $F^\theta$ is a function of entropies for other tensors.

At tree points the convergence in Proposition 3.1 has a rate.

**Proposition 4.4.** Let $X_\varphi$ be a real tree, $c=1$, and let $W$ have integer weights. With probability one, for all integers $D\geq2$,
$$0\leq v_\varphi(W)\log_2D-h(\Psi_D(W))\leq \Bigl(\sum_{i<j}d(x_i,x_j)\,\mathrm{MinCut}_{\{i\},\{j\}}(W)\Bigr)\cdot 2\log_2\frac{\sqrt D}{\lfloor\sqrt D\rfloor},$$
where $\mathrm{MinCut}_{\{i\},\{j\}}$ is the minimum cut between the boundary vertices $i$ and $j$. In particular the difference is $O(D^{-1/2})$, and it is $0$ when $D$ is a perfect square.

*Proof.* The first inequality is the upper bound in the proof of Proposition 3.1. Let $t$ run over the edges of the tree $X_\varphi$ as in the proof of Theorem 4.1, with lengths $\ell_t$ and bipartitions $b(t)$; the sets $S_{b(t)}$ form a laminar family. Give the edges of $W$ the capacities $2W_e$. Every bulk vertex then has even total capacity, and by the locking theorem of Karzanov and Lomonosov [Hir, Lemma 3.1 and the remarks after it] there is an integral multiflow, that is, integers $g_P\geq0$ on paths $P$ of $W$ between boundary vertices with $\sum_{P\ni e}g_P\leq2W_e$, that is simultaneously a maximum flow between $S_{b(t)}$ and its complement for every $t$. By max-flow min-cut, the total of $g_P$ over the paths whose ends are separated by $b(t)$ is $2\mathrm{MinCut}_{b(t)}(W)$. Put $f_P=g_P/2$ and $r=\lfloor\sqrt D\rfloor$. Route along each path $P$ a Bell pair of dimension $r^{g_P}$: on every edge $e$ the paths through it need dimension $\prod_{P\ni e}r^{g_P}\leq D^{W_e}$, so the bond can be restricted to a tensor product of such factors; at each vertex inside a path the two factors of that path are contracted with each other by the functional $|aa'\rangle\mapsto\delta_{aa'}$; unused factors are projected onto one basis vector. This is a choice of bulk functionals followed by local maps at the boundary, and its output is $\bigotimes_P\mathrm{Bell}_{i(P)j(P)}(r^{g_P})$, where $i(P),j(P)$ are the ends of $P$. By Lemma 2.29 of [Zhou] its price is $\sum_Pg_P\,d_P\log_2r$ with $d_P=d(x_{i(P)},x_{j(P)})$. With probability one $h(\Psi_D(W))=M(q(D))$ for all $D$ (proof of Proposition 3.1), and $M(q(D))$ is at least the price of this output. Since $d_P=\sum_t\ell_t[b(t)\text{ separates }i(P),j(P)]$, the locking property gives $\sum_Pf_Pd_P=\sum_t\ell_t\mathrm{MinCut}_{b(t)}(W)=v_\varphi(W)$ by Theorem 4.1. Hence $v_\varphi(W)\log_2D-h\leq\sum_Pg_Pd_P(\tfrac12\log_2D-\log_2r)$, and $\sum_{P:\,i(P),j(P)=i,j}g_P\leq2\mathrm{MinCut}_{\{i\},\{j\}}(W)$. ∎

Without the tree the construction reaches only the Bell-pair part of the price: for the unit star at the equilateral Euclidean point it gives $3/2$ instead of $\sqrt3$. We have no rate for points that are not trees. At finite $D$ the price need not equal the placement bound: for the unit star and $D=2$ the output is a generic $2\times2\times2$ tensor, equivalent to $\mathrm{GHZ}_2$ [DVC], of Euclidean price $3/2<\sqrt3$.

## 5. Stabilizer states

Let $p$ be a prime and $\omega=e^{2\pi i/p}$. Party $i$ holds $n_i$ qudits of dimension $p$, and $n=\sum n_i$. For $a=(a_1,\dots,a_k)$ with $a_i\in\mathbb F_p^{2n_i}$ let $P_a=\bigotimes_iP_{a_i}$ be the Weyl (generalized Pauli) operators $X^{s}Z^{t}$. They satisfy
$$P_aP_b=\Bigl(\prod_ic_i(a_i,b_i)\Bigr)P_{a+b}\tag{5.1}$$
with phases $c_i$ that depend only on the labels at party $i$. A stabilizer state $\psi$ is given by a subgroup $M\subset\mathbb F_p^{2n}$ of order $p^n$ and phases $\sigma(a)$ such that the operators $\sigma(a)P_a$, $a\in M$, form a group and $|\psi\rangle\langle\psi|=p^{-n}\sum_{a\in M}\sigma(a)P_a$. Write $T_M=\sum_{a\in M}|a_1\rangle\otimes\dots\otimes|a_k\rangle$.

The results of this section are due to Diao [Diao], who proves them for all finite abelian local groups. We state what we need and give a second proof of the first one for prime $p$.

**Theorem 5.1** [Diao, Theorem 4.1]**.** For every spectral point $\varphi$ over $\mathbb C$ on $k$ parties, $\varphi(\psi)^2=\varphi(T_M)$.

*Proof for prime $p$.* Diao's proof changes variables in three registers, $\psi\otimes\psi\otimes\bar\psi\cong\psi\otimes T_M$, and uses $\psi^{\otimes4}\cong\bar\psi^{\otimes4}$. The following one works with the operator $|\psi\rangle\langle\psi|$ in the Weyl basis.

*Step 1: $\varphi(\psi)\varphi(\bar\psi)=\varphi(A)$ with $A=\sum_{a\in M}\sigma(a)|a_1\rangle\otimes\dots\otimes|a_k\rangle$.* As a $k$-party tensor $\psi\otimes\bar\psi$ is the operator $|\psi\rangle\langle\psi|$, with party $i$ holding the space of operators on its qudits. The $P_{a_i}$ are a basis of that space. The invertible local maps $P_{a_i}\mapsto|a_i\rangle$ send $|\psi\rangle\langle\psi|$ to $p^{-n}A$.

*Step 2: $\varphi(A)=\varphi(T_M)$.* Since the $\sigma(a)P_a$ form a group, (5.1) gives $\sigma(a+b)=\sigma(a)\sigma(b)\prod_ic_i(a_i,b_i)$. Consider
$$A\otimes A=\sum_{a,b\in M}\sigma(a)\sigma(b)\bigotimes_i|a_i\rangle|b_i\rangle.$$
Each party multiplies $|a_i\rangle|b_i\rangle$ by $c_i(a_i,b_i)$ and then applies the permutation $|a_i\rangle|b_i\rangle\mapsto|a_i+b_i\rangle|b_i\rangle$. The result is $\sum_{a,b\in M}\sigma(a+b)\bigotimes_i|a_i+b_i\rangle|b_i\rangle=A\otimes T_M$, because $(a,b)\mapsto(a+b,b)$ is a bijection of $M\times M$. All maps are invertible, so $\varphi(A)^2=\varphi(A)\varphi(T_M)$, and $\varphi(A)\neq0$.

*Step 3: $\varphi(\bar\psi)=\varphi(\psi)$.* Every stabilizer state of prime local dimension is equivalent under local Clifford unitaries to a graph state $\sum_{x\in\mathbb F_p^n}\omega^{\sum_{r<s}\Gamma_{rs}x_rx_s}|x\rangle$ [Sch, GKR]. Its complex conjugate is equivalent to $\bar\psi$. For $p=2$ it is real. For odd $p$ choose $\alpha,\beta\in\mathbb F_p$ with $\alpha^2+\beta^2=-1$. On two copies, with labels $x,y$, let every qudit pair undergo the permutation $(x_r,y_r)\mapsto(\alpha x_r+\beta y_r,\beta x_r-\alpha y_r)$. Since
$$(\alpha x_r+\beta y_r)(\alpha x_s+\beta y_s)+(\beta x_r-\alpha y_r)(\beta x_s-\alpha y_s)=-(x_rx_s+y_ry_s),$$
this takes $\bar\psi^{\otimes2}$ to $\psi^{\otimes2}$. So $\varphi(\bar\psi)^2=\varphi(\psi)^2$. ∎

Applied to the flattening ranks, which are spectral points, the theorem gives $\log_2\mathrm{rank}_b(T_M)=2S_b(\psi)$, where $S_b$ is the entropy; stabilizer states have flat spectra. This is the known doubling of entropies [SC].

**Corollary 5.2** [Diao, Theorem 4.2]**.** At a Euclidean spectral point with sites $x_1,\dots,x_k\in\mathbb R^m$,
$$h(\psi)=\frac{\sqrt{2\pi}}2\,\mathbb E_g\int_{\mathbb R}S_{\{i:\,g\cdot x_i>t\}}(\psi)\,dt,\qquad g\sim N(0,I_m),$$
with $S$ in bits. It is a fixed nonnegative combination of the cut entropies of $\psi$.

*Proof.* [ATG, Theorem A.1] is this formula for $T_M$ with $\log_2\mathrm{rank}$ in place of $S$. Use Theorem 5.1 and the last remark. ∎

For three sites at the corners of an equilateral triangle of side 1 this reads $h(\psi)=\frac12(S_A+S_B+S_C)$. It can also be seen from the decomposition of three-party stabilizer states into Bell pairs and GHZ states [BFG]: a Bell pair has price 1 and entropy sum 2, a GHZ state price 3/2 and entropy sum 3.

For the leading coefficient of a Haar random network, Theorem 4.1 says that the entropies suffice at trees and only there. For a stabilizer state, Corollary 5.2 says that they suffice at every Euclidean point.

## 6. Haar random against stabilizer networks

Let $W$ have positive integer weights (edges of weight 0 are deleted), let $D$ be an integer, so that $\Psi_D(W)$ has bond dimensions exactly $D^{W_e}$, and replace, for the stabilizer network, an edge of weight $W_e$ by $W_e$ parallel edges with bond dimension $D=p^N$. Let $\Psi^{\rm stab}_N(W)$ be the network in which every bulk tensor is an independent uniformly random stabilizer state, conditioned on the resulting network state being nonzero [NW]. It is a stabilizer state, its entropies are at most $N\log_2p\cdot\mathrm{MinCut}_b$, and their means fall short of this by $O(1)$ as $N\to\infty$ [NW, eq. (2); HNQTWY, §9]. By Markov's inequality the entropies divided by $\log_2D$ converge to the minimum cuts in probability. So $\Psi^{\rm stab}_N(W)$ and the Haar random network $\Psi_D(W)$ have the same leading entropies.

For Euclidean sites $x=(x_i)$ put
$$E_x(W)=\min_{B\to\mathbb R^m}\sum_eW_e|x_u-x_v|,\qquad C_x(W)=\frac{\sqrt{2\pi}}2\,\mathbb E_g\int\mathrm{MinCut}_{\{i:\,g\cdot x_i>t\}}(W)\,dt .$$
For three terminals at the corners of an equilateral triangle of side 1, $E_x$ is the Euclidean relaxation $E(W)$ of the three-way cut, and $C_x=L(W):=\frac12(S_A+S_B+S_C)$ where now $S_A,S_B,S_C$ are the minimum cuts. Let $T(W)$ be the minimum three-way cut: the least weight of edges between different parts, over partitions of the vertices into three parts containing $A$, $B$, $C$ respectively.

**Theorem 6.1.**
(a) In probability, the price divided by $\log_2D$ tends to $E_x(W)$ for the Haar random network and to $C_x(W)$ for the stabilizer network. Always $E_x(W)\geq C_x(W)$, with equality if and only if some placement is cut by almost every hyperplane in a minimum cut.
(b) For the equilateral triangle the difference $E(W)-L(W)$ is positive if and only if $T(W)>L(W)$. It is at most $(2/\sqrt3-1)L(W)$, with equality for the star.
(c) Let $W$ be a three-party network for which the minimum cut separating $C$ from $AB$ is unique. Then the Markov gap $S_R(A:B)-I(A:B)$ of the Haar random network, divided by $\log_2D$, tends in probability to a limit $g(W)\geq2(T(W)-L(W))$, and $g(W)>0$ if and only if $E(W)>L(W)$. The Markov gap of the stabilizer network is zero.

*Proof.* (a) The first limit is Proposition 3.1; projection to the convex hull shows that placements in $\mathbb R^m$ give the same minimum. The second is Corollary 5.2. For any placement, $|y-y'|=\frac{\sqrt{2\pi}}2\mathbb E_g|g\cdot(y-y')|$ is the measure of the hyperplanes $\{g\cdot z=t\}$ separating $y,y'$. So the cost of a placement is the integral over hyperplanes of the weight of the edges they cut, and each such weight is at least the minimum cut. The minimum over placements is attained, which gives the equality statement.

(b) This is [AH, Theorem 3.1]. We give a self-contained proof; the argument for $E=L\Rightarrow T=L$ differs from that of [AH]. $L\leq E$ is (a). $E\leq T$: put the three parts of an optimal three-way partition at the three corners. $E\leq(2/\sqrt3)L$: the smallest minimum cuts $A_A,A_B,A_C$ for the three corners are pairwise disjoint (as in the proof of Theorem 4.1). Put $A_i$ at corner $i$ and all other vertices at the centroid. An edge leaving exactly one $A_i$ costs at most $1/\sqrt3$, an edge between $A_i$ and $A_j$ costs $1\leq2/\sqrt3$ and is counted in two cuts, so the cost is at most $\frac1{\sqrt3}(S_A+S_B+S_C)$. For the star $E=\sqrt3$ and $L=3/2$.

It remains to show that $E=L$ implies $T=L$, the converse following from $L\leq E\leq T$. Let $x$ be an optimal placement in the triangle. By (a), almost every line meeting the triangle cuts it in a minimum cut for the corner it isolates. Let $q$ be a point on the side $AC$ and shift the line $Bq$ slightly towards $C$. Lines close to these form an open set, they avoid the finitely many points $x_v$ not on $Bq$, and they all induce the same split. Hence the set of vertices placed strictly on $C$'s side of the line $Bq$ is a minimum cut for $C$. The same holds for every corner and every line through it. Choose a point $z$ inside the triangle with no $x_v=z$. Let $X$ be the set of vertices strictly on $C$'s side of the line $Bz$, and $Y$ the set strictly on $A$'s side of the line $Cz$. They are minimum cuts for $C$ and for $A$, and $w(X\setminus Y)+w(Y\setminus X)\leq w(X)+w(Y)$, so $X\setminus Y$ is a minimum cut for $C$. It consists of the vertices placed in the closed triangle $zBC$ but not on the segment $[z,B]$. In the same way the vertices in the triangle $zCA$ but not on $[z,C]$ form a minimum cut for $A$, and those in $zAB$ but not on $[z,A]$ one for $B$. These three sets partition the vertices, so $T\leq\frac12(S_A+S_B+S_C)=L$.

(c) Let $\mathcal W$ be the unique minimum-cut region containing $A,B$ and not $C$, and $\Gamma$ the minimum cut between $A$ and $B$ inside $\mathcal W$. By [AFLR4, Theorem 1], $S_R/\log_2D\to2\Gamma$ in probability, while $I(A:B)/\log_2D\to S_A+S_B-S_C$. So $g=2\Gamma-S_A-S_B+S_C$. The cut of $\mathcal W$ into two parts together with the boundary of $\mathcal W$ is a three-way cut, hence $\Gamma+S_C\geq T$ and $g\geq2(T-L)$. If $T>L$ then $g>0$. If $T=L$, take an optimal partition $V_A,V_B,V_C$. Its weight is half the sum of the three cut weights of its parts, so each part is a minimum cut. By uniqueness $V_A\cup V_B=\mathcal W$, and the interface between $V_A$ and $V_B$ has weight $T-S_C$. So $\Gamma\leq T-S_C$ and $g\leq2T-S_A-S_B-S_C=0$. Combine with (b).

A three-party stabilizer state is locally a product of Bell pairs and GHZ states [BFG], hence a sum of triangle states, and for these $S_R=I$ [ZSTR, Theorem 14]. ∎

**Proposition 6.2** (the uniqueness of the wedge cannot be dropped in (c))**.** Let $W$ be the star with weights $1,1,2$ on the edges to $A,B,C$. Then $T=E=L=2$, the Haar random network is, for every $D$ and with probability one, equivalent by an invertible map at $C$ to $\mathrm{Bell}_{AC}(D)\otimes\mathrm{Bell}_{BC}(D)$, so its price at every spectral point is that of this product, and
$$\frac{S_R(A:B)-I(A:B)}{\log_2D}\ \longrightarrow\ 2\Bigl(1-\frac{64}{9\pi^2}\Bigr)\approx0.559\quad\text{in probability.}$$
Here the minimum cuts separating $C$ from $AB$ are not unique: the bulk vertex can be put on either side.

*Proof.* The minimum cuts are $1,1,2$, so $L=2$; putting the bulk vertex with $C$ gives a three-way cut of weight $2$, so $T=E=L$. The state is a random vector in $\mathbb C^D\otimes\mathbb C^D\otimes\mathbb C^{D^2}$; as a map from $C$ to $AB$ it is a square matrix, invertible with probability one, and an invertible map at $C$ takes it to the maximally entangled state between $AB$ and $C$, which is the stated product.

Let $N=D^2$ and $X=\sqrt{\rho_{AB}}$. The reflected density matrix on $AA^*$ has as eigenvalues the squared singular values of the realignment $\mathcal R(X)$, the matrix of $X$ regarded as a vector in $(AA^*)\otimes(BB^*)$. Write $X=a\,I/\sqrt N+Y$ with $a=\mathrm{Tr}X/\sqrt N$ and $\mathrm{Tr}Y=0$. Since $N\rho_{AB}$ is a normalized square complex Wishart matrix, its spectrum follows the Marchenko–Pastur law on $[0,4]$, so $a\to\int_0^4\sqrt x\,\frac{\sqrt{(4-x)/x}}{2\pi}dx=\frac8{3\pi}$, and $\|Y\|_{\rm op}=O(N^{-1/2})$ with high probability. $\mathcal R(I/\sqrt N)$ has rank one and singular value $1$. We claim $\|\mathcal R(Y)\|_{\rm op}=O(N^{-1/2})$ with high probability. Indeed $\|\mathcal R(Y)\|_{\rm op}=\sup|\mathrm{Tr}((P\otimes Q)^\dagger Y)|$ over $D\times D$ matrices $P,Q$ of unit Hilbert–Schmidt norm. Conditional on its eigenvalues $\Lambda$, $Y=U\Lambda U^\dagger$ with $U$ Haar on $U(N)$. For fixed $P,Q$ the function $U\mapsto\mathrm{Tr}((P\otimes Q)^\dagger U\Lambda U^\dagger)$ has mean $\mathrm{Tr}(P\otimes Q)^\dagger\,\mathrm{Tr}\Lambda/N=0$ and Lipschitz constant at most $2\|\Lambda\|_{\rm op}=O(N^{-1/2})$ in the Hilbert–Schmidt metric, so by concentration of measure on $U(N)$ [AGZ, Cor. 4.4.28] its tail at $t$ is at most $2e^{-cN^2t^2}$. A net of the unit spheres of $P$ and $Q$ has $e^{O(N)}$ points, and $t=K/\sqrt N$ with $K$ large gives the claim. Hence the largest eigenvalue of the reflected density matrix is $a^2+o(1)$, and the others, at most $N$ of them, are $O(1/N)$ and sum to $1-a^2+o(1)$. Their entropy is $(1-a^2)\log_2N+O(1)$, so $S_R=2(1-a^2)\log_2D+o(\log D)$, while $I(A:B)=S_A+S_B-S_C=O(1)$. ∎

The coefficient is not new: it is the single random tensor formula of [AFLR1, Eqs. (3.90), (3.93)] at $\chi_A=\chi_B=D$, $\chi_C=D^2$ ($q=1$), where the largest eigenvalue is $p_0=C_{1/2}(0)^2=(8/(3\pi))^2$ and $S_R=p_1\ln\chi_A^2+O(1)$. What Proposition 6.2 adds is a derivation by concentration of measure and the observation that the state is, at every spectral point, priced as a product of Bell pairs.

A numerical check agrees: the mean of $(S_R-I)/\log_2D$ over three samples is $0.453, 0.517, 0.539, 0.542$ for $D=4,8,16,24$, and the largest eigenvalue $0.765, 0.733, 0.722, 0.7215$, against $64/(9\pi^2)=0.7205$. So the Markov gap can be of order $\log D$ on a state whose prices at all spectral points are those of a product of Bell pairs. Without a unique wedge, the Markov gap detects something the prices do not.

**Example.** For the star with unit weights both networks are single random tensors with three legs of dimension $D$. All entropies divided by $\log_2D$ converge to 1 in probability. The Euclidean price divided by $\log_2D$ converges in probability to $\sqrt3$ for the Haar random tensor and to $3/2$ for the stabilizer tensor.

**Operational reading.** Suppose $E_x(W)>0$. For each $D=p^N$ fix the two sampled states, and let $r_D$ be the rate at which copies of the stabilizer network can be converted by SLOCC, asymptotically in the number of copies and exactly, into copies of the Haar random network of the same graph and bond dimension. Prices are monotone under SLOCC and additive on copies, so $r_D\leq h(\Psi^{\rm stab})/h(\Psi_D)$, and by Theorem 6.1(a), for every $\epsilon>0$, $\Pr[r_D>C_x(W)/E_x(W)+\epsilon]\to0$. For the star this bound is $\sqrt3/2$, although the flattening ranks, the bipartite SLOCC constraints, allow $r\to1$ at leading order. For the unit star the bound is attained.

**Proposition 6.3.** Let $W$ be the star with unit weights and $D=p^N$ for a fixed prime $p$. Then $r_D\to\sqrt3/2$ in probability as $N\to\infty$.

*Proof.* The upper bound is the preceding paragraph. By Strassen's duality the rate of asymptotic restriction is $\inf_\varphi h_\varphi(\Psi^{\rm stab})/h_\varphi(\Psi_D)$ over all spectral points with $h_\varphi(\Psi_D)>0$, so it suffices to bound this ratio from below on one event of high probability, uniformly in $\varphi$.

*Haar side, for every output.* Let $d_{ij}$ be the Bell-pair prices of $\varphi$ at $c=1$ and $P=d_{AB}+d_{BC}+d_{CA}$. Let $\Delta$ be a Euclidean triangle with these side lengths. The map from its vertices to $x_A,x_B,x_C$ is $1$-Lipschitz into a complete CAT(0) space containing $X_\varphi$, so it extends to a $1$-Lipschitz map on $\Delta$ [LS]; composing with the projection onto $X_\varphi$ keeps it $1$-Lipschitz. The image $z$ of the Fermat point $F$ of $\Delta$ satisfies $\sum_id(x_i,z)\leq\sum_i|v_i-F|$. If the arms $s,t$ from $F$ to two vertices meet at an angle of at least $120^\circ$, the side between them is at least $\sqrt{s^2+st+t^2}\geq\frac{\sqrt3}2(s+t)$, since $s^2+st+t^2-\frac34(s+t)^2=\frac14(s-t)^2$; at the Fermat point all three angles are at least $120^\circ$, or one arm is zero. Summing over the three sides gives $\sum_i|v_i-F|\leq P/\sqrt3$. So every output of the star has price at most $M(q)\leq(P/\sqrt3)\log_2D$, for every $\varphi$.

*Stabilizer side.* The random stabilizer tensor has a Lagrangian label space $M\subset\mathbb F_p^{6N}$, uniform among Lagrangians. Up to local Clifford maps it is a product of $e_{AB},e_{BC},e_{CA}$ Bell pairs, $g$ GHZ states and local factors [NW]. Let $K$ be the number of triples $(a,b,c)\in(\mathbb F_p^{2N})^3$ with $(a,b,0)\in M$ and $(0,-b,c)\in M$. Each GHZ state contributes $p$ independent choices, so $p^g\leq K$. A nonzero vector lies in $M$ with probability $1/(p^{3N}+1)$, the ratio of the numbers of Lagrangians in dimensions $6N-2$ and $6N$; two independent vectors of this form are symplectically orthogonal, and both lie in $M$ with probability $[(p^{3N}+1)(p^{3N-1}+1)]^{-1}$. There are at most $p^{6N}$ such pairs, and at most $3p^{2N}$ triples in which the two vectors are dependent and not both zero. So $\mathbb EK\leq1+p+o(1)$ and $g=O_{\mathbb P}(1)$. A nonzero label supported on one party occurs with probability at most $p^{2N}/(p^{3N}+1)\to0$, so with high probability each party has entropy $N$ and no local factor, and $e_{AB}=(S_A+S_B-S_C-g)/2=(N-g)/2$, and likewise for the other pairs. Dropping the GHZ factors is a restriction, so $h_\varphi(\Psi^{\rm stab})\geq\frac{N-g}2P\log_2p=(\tfrac12-o_{\mathbb P}(1))P\log_2D$ for all $\varphi$ on this event.

The ratio is therefore at least $\frac{\sqrt3}2-o_{\mathbb P}(1)$ for all $\varphi$ at once. Asymptotic restriction allows an auxiliary $\mathrm{GHZ}_2^{\otimes o(n)}$ on $n$ copies [Zhou, §2]. With high probability $e_{AB},e_{AC}>0$, and one copy of $\Psi^{\rm stab}$ restricts to $\mathrm{Bell}_{AB}(2)\otimes\mathrm{Bell}_{AC}(2)$ and hence to $\mathrm{GHZ}_2$ (project $A$ onto the span of $|00\rangle,|11\rangle$). So the auxiliary states cost $o(n)$ extra input copies, and the exact SLOCC rate $r_D$ equals the rate of asymptotic restriction. ∎

## 7. What is used, what was checked, and limits

*Hypotheses of the results we use.* For each cited result we list the hypotheses as stated in the source and how they hold here. "Proof read" means that we followed the proof in the source line by line, at the numbered statements given; "statement only" means that we read the statement and its setting but not the proof.

| Cited result | Hypotheses in the source | Here | Used in | What we did |
|---|---|---|---|---|
| Spectral points [Zhou, Def. 2.14] | $\varphi(I_k(q))=q$ for the rank-$q$ unit tensor; $p_\varphi=\log_2\varphi$ | our normalization $\varphi(\mathrm{GHZ}_2)=2$ is the same; Zhou's prices are ours with $c=1$ | §2 | read |
| Weighted graph tensors [Zhou, Def. 2.23, Lemma 2.29] | one Bell pair $\sum_a|aa\rangle$ of integer dimension $Q_{ij}\geq1$ for each pair of legs | a network is $WT(Q)$ on $k+m$ legs: each boundary vertex is an original leg, each bulk vertex an auxiliary leg, parallel edges are merged by multiplying dimensions, bulk–bulk edges are allowed | Prop. 3.1 | proof of 2.29 read |
| Assisted price [Zhou, Def. 3.13] | functionals on the auxiliary legs of $U^{\otimes N}$, acting on all copies at once | this is $\sup_NM(q^N)/N$ in (3.1) | Prop. 3.1 | read |
| Exact extension [Zhou, Thm 3.14] = [Ope-M, Thm 5.1] | any spectral point, any nonzero $U$, over any field | $\mathbb C$, $U$ a network | (3.1) | proof read in [Ope-M] |
| Network elimination [Zhou, Thm 3.19, Lemma 3.18] | nonnegative weights on pairs of the $k+m$ legs; minimum over $X_\varphi^m$, attained | weights $\log_2q_e$; attainment is also what Theorem 4.1 (4)⇒(1) uses | (3.1), Thm 4.1 | proofs read; they use [Zhou, Thm 3.15(2), Lemma 2.44(3)] |
| Hull [Zhou, Def. 3.17, Thm 3.15(2)] = [Ope-M, Lemma 5.2] | closed geodesic convex hull in a complete CAT(0) realization; independent of the realization; diameter at most 1 at $c=1$ | compactness is not claimed in the source and we do not use it; the Lipschitz bound in Prop. 3.1 uses only the diameter | §2 | proof of 5.2 read |
| Zariski closed sublevel sets [Ope-E, Lemma 2.1] = [Zhou, Lemma 3.11] | fixed tensor format, fixed placement, real bound | the output format is fixed by $q$; the output is polynomial in the functionals, so the preimage is Zariski closed in $V$ | Prop. 3.1 | proof read in [Ope-E]; authors' Lean formalization exists |
| CAT(0) extension [Ope-E, Thm 3.1, Cor. 3.4, Thm 4.3] | any spectral space | the space of $\varphi$ | §2 | proofs read, including Lemmas 4.2 and 4.4; authors' Lean formalization exists |
| Tree criterion [Zhou, Thm 3.24, proof of (4)⇒(1)] | three-site tripods; sites may coincide | we reprove the step from tripods to a tree in Theorem 4.1 | Thm 4.1 | proof read |
| Non-crossing functionals [VZ, Thm 6.8] | over $\mathbb C$; $\mathcal B$ non-crossing in the sense that the parts $S_b$ not containing $k$ are nested or disjoint; $\theta$ a probability vector on $\mathcal B$ | the same definitions in Corollary 4.3 | Cor. 4.3 | proof read (Lemmas 6.9–6.11, Thm 6.6); the interpolation theorem [VZ, Thm 2.10] taken as stated |
| Graph tensors [VZ, Def. 4.11, Prop. 6.14, Cor. 6.15] | simple graph on $[k]$, positive integer bond dimensions | networks without bulk vertices, parallel edges merged, $q_e=\lfloor D^{W_e}\rfloor\geq1$ | Cor. 4.3 | proof of 6.15 read; 6.14 statement only |
| Stabilizer states [Diao, Thms 4.1, 4.2] | pure stabilizer state over finite abelian local groups, at least two parties; 4.2 for compatible Euclidean systems on the whole flat | prime $p$; Euclidean points as defined in §2 | §5, §6 | proofs of §§3–4 read, not the appendices; our own proof of 4.1 for prime $p$ |
| Gaussian cut formula [ATG, Thm A.1] | subgroup code, compatible Euclidean system on the whole flat | $T_M$, Euclidean points as in §2 | Cor. 5.2 | proof read |
| Three-way cut [AH, Thm 3.1] | — | — | Thm 6.1(b) | our own earlier preprint; the proof is reproduced in Theorem 6.1(b) |
| Stabilizer decomposition for three parties [BFG] (qubits), [NW] (prime $p$) | pure three-party stabilizer state | the stabilizer network | Thm 6.1(c), §5 | statement only |
| $S_R=I$ for sums of triangle states [ZSTR, Thm 14] | sum of triangle states; GHZ states are of this form | products of Bell pairs and GHZ states | Thm 6.1(c) | statement only |
| Graph-state normal form [Sch, GKR] | prime local dimension | prime $p$ | Thm 5.1 Step 3 | statement only |
| Split decomposition [BD] | finite metric | tree metric of $X_{F^\theta}$ | Cor. 4.3 | statement only |
| Locking theorem of Karzanov–Lomonosov, as stated in [Hir, §3.1] | family of terminal sets without pairwise crossing triples; inner Eulerian capacities; gives an integral multiflow maximal for every set of the family | laminar family of tree splits; capacities $2W_e$, so every bulk vertex has even total capacity | Prop. 4.4 | statement only |
| Kirszbraun's theorem for CAT(0) targets [LS] | domain of nonnegative curvature (here the Euclidean plane), target CAT(0) | three points of a triangle into the CAT(0) realization | Prop. 6.3 | statement only |
| Concentration on $U(N)$ [AGZ, Cor. 4.4.28] | Lipschitz function of a Haar unitary | the realigned trace function | Prop. 6.2 | statement only |
| Generic $2\times2\times2$ tensors are in the GHZ class [DVC] | — | unit star at $D=2$ | remark after Prop. 4.4 | statement only |
| Existence of Euclidean points [Ope-E, Thms 1.1, 1.2] | finite set of points in $\mathbb R^m$ | $x_1,\dots,x_k$ | §2, §6 | statement only |
| Reflected entropy [AFLR4, Thm 1] | finite graph; $A,B,C$ nonempty; bond dimensions exactly $\chi^{w_e}$ with $w_e>0$, integers along the sequence; Haar or Gaussian bulk tensors; unique entanglement wedge of $AB$ | integer weights, edges of weight 0 deleted, $D$ an integer so that $q_e=D^{W_e}$ exactly; uniqueness is assumed in Thm 6.1(c) | Thm 6.1(c) | statement and setting only |
| Entropies of random networks [HNQTWY], [NW, eq. (2)] | large bond dimension | leading order only | §2, §6 | statement only |

*Our own statements.* Propositions 4.4, 6.2 and 6.3 were proposed by Codex; we followed each step and wrote out the proofs above; Proposition 6.2 was also checked numerically (the script is `code/check_markov_gap.py`). Proposition 3.1, Theorem 4.1, Corollary 4.3, Theorem 6.1 including the proof of part (b) and the proof of Theorem 5.1 for prime $p$ were derived line by line by us and are written out in full above. An independent reading of the draft by a second model (a Claude subagent with no access to our notes) followed each of these proofs and found no failing step; it found the overlap with [Zhou, Thm 3.24] and [PR] stated above and the proof of $E=L\Rightarrow T=L$ given in Theorem 6.1(b).

*Dependencies.* Theorem 4.1 uses only the existence and uniqueness of $X_\varphi$ [Ope-E, Ope-M Lemma 5.2] and attainment [Zhou, Thm 3.19]. Everything about Haar random networks, that is, Proposition 3.1, Corollary 4.3, Theorem 6.1(a), (c) and the Example, rests in addition on the exact extension theorem [Ope-M, Thm 5.1]. The stabilizer side rests on [Diao] and [ATG, Thm A.1].

*Computer checks.* `code/check_seeds.py` confirms the identity in (1)⇒(2) of Theorem 4.1 on 40 random networks with four terminals, by enumeration (largest error $3.6\times10^{-15}$). `code/check_stabilizer.py` confirms Steps 1–3 of Theorem 5.1 on small graph states with $p=2,3$ (errors of order $10^{-15}$). Both were rerun unchanged on 2 January 2027 with the same output. They are checks, not parts of the proofs.

*Limits.*

- The prices are exact. They depend on ranks and are unchanged by any invertible local map, so they see the bond dimension and not the spectrum on the bond. The Bell pairs put on the edges here have flat spectra, so a bond of dimension $q$ has entropy $S=\log_2q$ bits and the two agree. For a bond with a non-flat spectrum the price exceeds the entropy already for two parties. The vacuum of a holographic conformal field theory has non-flat spectra, and the results should not be read as statements about that state. A version with a small allowed error is needed.
- At points that are not trees we have no value at finite $D$ and no rate of convergence (Proposition 4.4 gives one at trees). For non-crossing functionals and bonds carrying many copies of a fixed non-flat state, truncation to typical Schmidt coefficients appears to give a small-error version; we have not checked it.
- Theorem 6.1(c) needs a unique entanglement wedge (Proposition 6.2).
- A tree $X_\varphi$ does not force $\varphi$ to be one of the functionals $F^\theta$ of [VZ]. By [Gre, Theorem 1.1] there is a spectral point on three parties whose space is the tripod with arms $1/2$ and whose price of a shared bit is $4/3$ before normalization; at $c=1$ its three Bell-pair prices are $3/4$ each, with sum $9/4$. For three parties every $F^\theta$ has $d(i,j)=\theta_i+\theta_j$ (the non-crossing bipartitions of three parties are the three singletons, and each separates two of the three pairs), so the sum is $2$. Take $\theta=(1/3,1/3,1/3)$, so that each Bell-pair price of $F^\theta$ is $2/3$. By Theorem 4.1 the leading price of a Haar random network at Grenfell's point is $9/8$ times that at $F^\theta$; this proportionality holds for this $\theta$ only and for leading terms only. Their ratios of the GHZ price to the Bell-pair prices differ. We read the statement of [Gre, Theorem 1.1], not its proof.

## Acknowledgments

Propositions 4.4, 6.2 and 6.3 were found by Codex (OpenAI) when we asked it to solve the remaining questions of a draft; we followed each proof, rewrote it, and checked Proposition 6.2 numerically. A review of a draft by Codex also pointed us to [Diao], which contains the results of §5, and corrected several statements. A Claude subagent, reading the draft independently, pointed out the overlap of Theorem 4.1 with [Zhou, Thm 3.24] and [PR] and gave the short proof of $E=L\Rightarrow T=L$ used in Theorem 6.1(b); we checked it. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

- [AFLR1] C. Akers, T. Faulkner, S. Lin, P. Rath, Reflected entropy in random tensor networks, arXiv:2112.09122.
- [AFLR3] C. Akers, T. Faulkner, S. Lin, P. Rath, Reflected entropy in random tensor networks III: triway cuts, JHEP 12 (2024) 209, arXiv:2409.17218.
- [AFLR4] C. Akers, T. Faulkner, S. Lin, P. Rath, Reflected entropy in random tensor networks IV: the final summit, arXiv:2612.27376.
- [AH] The Euclidean relaxation of the three-way cut: its integrality gap lies between 1.1684 and 1.1708, ayumuRxiv:2612.00018v3.
- [Ald] F. Alderliefste, Known explicit points of the asymptotic spectrum give only tree metrics on wires, and the rank metric that decides Anthropic's contracting hypothesis is CAT(0) but not Euclidean, hexagon:2612.01168v1.
- [ATG] OpenAI, Arithmetic tensor geometry, OpenAI Math Release preprint, December 2026.
- [BD] H.-J. Bandelt, A. Dress, A canonical decomposition theory for metrics on a finite set, Adv. Math. 92 (1992) 47–105.
- [BFG] S. Bravyi, D. Fattal, D. Gottesman, GHZ extraction yield for multipartite stabilizer states, J. Math. Phys. 47 (2006) 062106, arXiv:quant-ph/0504208 (qubits; for prime dimension see [NW]).
- [CVZ] M. Christandl, P. Vrana, J. Zuiddam, Universal points in the asymptotic spectrum of tensors, J. Amer. Math. Soc. 36 (2023) 31–79, arXiv:1709.07851.
- [Diao] Z. Diao, The tensor spectrum of stabilizer states and the failure of cancellation, hexagon:2612.01744v1.
- [GKR] M. Grassl, A. Klappenecker, M. Rötteler, Graphs, quadratic forms, and quantum codes, ISIT 2002, arXiv:quant-ph/0703112.
- [AGZ] G. W. Anderson, A. Guionnet, O. Zeitouni, An Introduction to Random Matrices, Cambridge University Press, 2010.
- [DVC] W. Dür, G. Vidal, J. I. Cirac, Three qubits can be entangled in two inequivalent ways, Phys. Rev. A 62 (2000) 062314, arXiv:quant-ph/0005115.
- [Gre] M. Grenfell, Shared-label prices in the asymptotic spectrum of tensors, hexagon:2612.03435v1.
- [PR] J.-C. Picard, H. D. Ratliff, A cut approach to the rectilinear distance facility location problem, Oper. Res. 26 (1978) 422–433 (its abstract states that the results extend to trees).
- [Hir] H. Hirai, G. Pap, Tree metrics and edge-disjoint S-paths, preprint at https://www.math.nagoya-u.ac.jp/~hirai.hiroshi/papers/edge_final.pdf, §3.1 (statement of the locking theorem of A. V. Karzanov and M. V. Lomonosov, Systems of flows in undirected networks, 1978).
- [HNQTWY] P. Hayden, S. Nezami, X.-L. Qi, N. Thomas, M. Walter, Z. Yang, Holographic duality from random tensor networks, JHEP 11 (2016) 009, arXiv:1601.01694.
- [NW] S. Nezami, M. Walter, Multipartite entanglement in stabilizer tensor networks, Phys. Rev. Lett. 125 (2020) 241602, arXiv:1608.02595.
- [LS] U. Lang, V. Schroeder, Kirszbraun's theorem and metric spaces of bounded curvature, Geom. Funct. Anal. 7 (1997) 535–560.
- [Ope-E] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, OpenAI Math Release preprint, November 24, 2026.
- [Ope-M] OpenAI, The matrix multiplication exponent is nine fourths, OpenAI Math Release preprint, November 24, 2026.
- [Rao] X. Rao, Euclidean tensor geometry bounds fidelity of post-selected circuits, arXiv:2612.39574.
- [SC] X. Song, R. Cao, Arithmetic of qudit dimensions governs erasure correction on the Fano plane and stabilizer-state entanglement, arXiv:2610.18905.
- [Sch] D. Schlingemann, Stabilizer codes can be realized as graph codes, Quantum Inf. Comput. 2 (2002) 307–323, arXiv:quant-ph/0111080.
- [TL] E. Torrente-Lujan, Extremal action and the price of shared entanglement in tensor geometry, arXiv:2612.50321.
- [Tomar] T. S. Tomar, Euclidean prices for tensors and graphs, hexagon:2612.00226v10.
- [VZ] P. Vrana, J. Zuiddam, The asymptotic spectrum of tensors is connected, arXiv:2611.34664.
- [Zhou] H. Zhou, Asymptotic spectral geometry and the complexity of tensors, arXiv:2611.38525v3.
- [ZSTR] Y. Zou, K. Siva, T. Soejima, R. S. K. Mong, M. P. Zaletel, Universal tripartite entanglement in one-dimensional many-body systems, Phys. Rev. Lett. 126 (2021) 120501, arXiv:2011.11864.
