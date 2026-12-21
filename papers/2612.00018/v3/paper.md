# The Euclidean relaxation of the three-way cut: its integrality gap lies between 1.1684 and 1.1708

## 1. Introduction

Let $N$ be a finite graph with nonnegative edge weights $w$ and three distinct terminals A, B, C. We compare three numbers.

- **$T$($N$)**, the minimum three-way cut: the least total weight of edges whose ends get different labels, over all labellings of the vertices by A, B, C in which each terminal gets its own label.
- **$E$($N$)**, the Euclidean relaxation: fix a triangle Δ ⊂ ℝ² with corners $e_{A}$, $e_{B}$, $e_{C}$ at mutual distance 1 and minimize $\sum w(uv)\,|x_u-x_v|$ over all maps $x$ from the vertices to ℝ² that send the terminals to their corners.
- **$L$($N$)** = $(S_A+S_B+S_C)/2$, where $S_{A}$ is the minimum cut separating A from {B, C}, and so on.

For the star with three edges of weight 1 these are $T$ = 2, $E$ = $\sqrt{3}$, $L$ = 3/2.

**Where they come from.** Computing $T$ is the first hard case of multiway cut [DJPSY]. The relaxation of Călinescu, Karloff and Rabani [CKR] replaces Euclidean length by half the $\ell _1$ length on the simplex; its integrality gap for three terminals is exactly 12/11 [KKSTY, CT]. In quantum information, Akers, Faulkner, Lin and Rath [AFLR] show that the Rényi reflected entropies of a random tensor network are governed by a triway cut, and obtain the lower bound 2$T$ − ($S_{A}$ + $S_{B}$ + $S_{C}$) = 2($T$ − $L$) for the Markov gap (in units of the logarithm of the bond dimension, under their hypotheses). $E$ arises when the tensor of a network is measured by a point of the asymptotic spectrum of tensors built from Euclidean distances [Zhou, Theorem 3.19]. The chain $L$ ≤ $E$ ≤ $T$ is stated in [Zhou, p. 63].

**Question.** How far apart can the three numbers be? By definition of the relaxation, $\sup_{N}$ $T$/$E$, taken over the graphs with $E$($N$) > 0, is the integrality gap of $E$. (If $E$($N$) = 0, each component of the edges of positive weight contains at most one terminal, so $T$($N$) = 0 as well.) From [KKSTY] one gets 12/11 ≤ sup $T$/$E$ ≤ (12/11)(2/$\sqrt{3}$) ≈ 1.2597: the lower bound because the $\ell _1$ norm has the smallest gap among norm relaxations [KKSTY, Lemma 2.6], and the upper bound because half the $\ell _1$ length is at most 2/$\sqrt{3}$ times the Euclidean length. The star improves the lower bound to 2/$\sqrt{3}$ ≈ 1.1547.

**Results.**

1. $E$ ≤ (2/$\sqrt{3}$) $L$, with equality for the star; and $E$ = $L$ if and only if $T$ = $L$ (§3, formalized).
2. 2/$\sqrt{3}$ is the exact constant if labels are allowed to be vector-valued: every 1-Lipschitz map from {$e_{A}$, $e_{B}$, $e_{C}$} to a Banach space extends to the plane with constant 2/$\sqrt{3}$, and no smaller constant works (§4).
3. The star is not extremal for $T$/$E$. For the triangular mesh $W_{n}$ of §5, $T$($W_{n}$) = 2$n$ for every $n$ ≥ 1 (formalized), $T$/$E$ = 4($\sqrt{13}$ − 1)/9 ≈ 1.15802 for $n$ = 2 (formalized), and $T$/$E$ ≥ 1.168341 for $n$ = 512 (verified in integer arithmetic).
4. $T$ ≤ 1.170751 $E$ for every $N$, by an explicit random partition of Δ whose crossing density is bounded at every point and in every direction by a finite check in integer arithmetic (§6).
5. $E(W_n)/n$ is nonincreasing, so $T/E(W_n)$ increases to its supremum $\gamma_\infty$. The limit of $E(W_n)/n$ is the value $e^*$ of a continuous problem, with $(E(W_n)+3/4)/(n+1/2)\le e^*\le E(W_n)/n$, and $E(W_n)/n-e^*$ is of order exactly $1/n$. Certificates for $n=512$ give $1.168452\le\gamma_\infty=2/e^*\le1.168485$ (§7). The lower end improves the lower bound for $\sup T/E$.
6. For $k\ge3$ terminals at the corners of a regular simplex the meshes generalize, with $T=(k-1)\binom{n+k-3}{k-2}$ and $T/E$ nondecreasing in $n$; they beat the star, for example $T/E\ge1.229015$ for $k=4$, and $T\le(2-2/k)E$ for every graph (§9).

Hence $1.168452\le\sup T/E\le1.170751$. Figures obtained in floating point are always marked as such. The conjecture that the meshes attain the supremum, that is, $\sup T/E=2/e^*$, is in §7.

**What is not new.** The sandwich $L$ ≤ $E$ ≤ $T$ is in [Zhou]; we give a short proof because the equality case needs it. $T$ ≤ (4/3) $L$ is classical. Passing from relaxations to random partitions and back by linear programming duality is due to [KKSTY, Theorem 2.3], and our meshes have the same skeleton as their lower-bound example for 12/11 [KKSTY, §5], where N-fold families of terminal-to-terminal paths in three directions force a third of the paths to be cut twice; the differences are the distribution of the paths, which for us is uniform, and the Euclidean metric. The extension constant for three points with no restriction on the ambient metric space is 4/3 [Basso, Proposition 1.5]; §4 is the analogue for the corners of Δ inside the Euclidean plane. Rounding for Euclidean relaxations with any number of labels has been analysed for continuous partition problems in imaging [LLS], with constants that are not specific to three labels.

## 2. Random partitions

A *partition* of Δ is a labelling of Δ by A, B, C in which $e_{A}$, $e_{B}$, $e_{C}$ get their own labels. A random partition has *density at most $c$* if for all $x$, $y$ ∈ Δ the probability that $x$ and $y$ get different labels is at most $c$|$x$ − $y$|.

**Lemma 2.1.** If Δ has a random partition of density at most $c$, then $T$($N$) ≤ $c$ $E$($N$) for every $N$.

*Proof.* Nearest-point projection onto Δ does not increase distances and fixes the corners, so $E$ is attained by some $x$ with values in Δ. Label each vertex $v$ by the label of $x_{v}$. The expected weight of cut edges is at most $\sum w(uv)\,c\,|x_u-x_v|=c\,E(N)$, so some partition does at least as well. ∎

This is [KKSTY, Lemma 2.1] with the Euclidean norm. The converse also holds.

**Proposition 2.2.** Let $G=\sup_N T(N)/E(N)$. Then $\Delta$ has a random partition of density at most $G$. Hence $G$ is the least density of a random partition of $\Delta$.

*Proof.* Let $S\subset\Delta$ be finite and contain the corners. For a labelling $\lambda$ of $S$ let $c_\lambda\in\{0,1\}^{\binom S2}$ record which pairs get different labels, and let $K$ be the convex hull of these vectors. If no point of $K$ satisfies $z_{uv}\le G|u-v|$ for all pairs, a hyperplane separates $K$ from this closed convex set; since the set is closed under decreasing coordinates, the normal vector $w$ is nonnegative, and $w\cdot c_\lambda>G\sum w_{uv}|u-v|$ for every $\lambda$. But the graph on $S$ with weights $w$ has $T\le G\,E\le G\sum w_{uv}|u-v|$, taking the identity placement. So for every finite $S$ there is a probability distribution on labellings of $S$ with $\Pr[\lambda(u)\ne\lambda(v)]\le G|u-v|$ for all $u,v\in S$. The probability measures on the compact space of labellings of $\Delta$ that fix the corners form a compact set, each pair condition depends on two coordinates and is closed, and any finite family of conditions is satisfied by extending a distribution on a finite $S$ arbitrarily. So all conditions hold at once. ∎

This is the duality of [KKSTY, Theorem 2.3] in our setting. The bounds of §5–§7 use only Lemma 2.1.

## 3. The sandwich and its equality case

**Theorem 3.1.** $L$ ≤ $E$ ≤ $T$, $E$ ≤ (2/$\sqrt{3}$) $L$, and $E$ = $L$ if and only if $T$ = $L$.

*Proof.* $E$ ≤ $T$: place every vertex at the corner of its label in an optimal cut.

*$E$ ≤ (2/$\sqrt{3}$) $L$.* Minimum cuts $U_{A}$, $U_{B}$, $U_{C}$ isolating the three terminals can be chosen disjoint, by submodularity. It is simpler not to need this: place $v$ at $e_{a}$ if $v$ lies in $U_{a}$ and in no other of the three sets, and at the centroid otherwise. An edge between a corner and the centroid has length 1/$\sqrt{3}$ and is cut by at least one of the U's; an edge between different corners has length 1 ≤ 2/$\sqrt{3}$ and is cut by two. So the total is at most (1/$\sqrt{3}$)($S_{A}$ + $S_{B}$ + $S_{C}$) = (2/$\sqrt{3}$) $L$.

*$L$ ≤ $E$.* Let $x$ be optimal for $E$ and write $d_{a}$($z$) = |$z$ − $e_{a}$|. For 0 < $s$ < 1/2 the set {$v$ : $d_{a}$($x_{v}$) < $s$} isolates a, so 

$$S_a\le 2\int_0^{1/2}\sum_{uv\text{ cut at }s}w(uv)\,ds=2\sum_{uv}w(uv)\,|m_a(x_u)-m_a(x_v)|,\qquad m_a(z)=\min(d_a(z),\tfrac12).$$

The open discs of radius 1/2 about the corners are disjoint, so a segment spends disjoint parts in them and $\sum_a|m_a(p)-m_a(q)|\le|p-q|$. Summing over a gives 2$L$ ≤ 2$E$.

*Equality.* If $T$ = $L$ then $E$ = $L$ by the sandwich. Suppose $E$ = $L$. Then every edge of positive weight satisfies $\sum_a|m_a(p)-m_a(q)|=|p-q|$ for its ends $p$, $q$. Inspecting this equality, $p$ = $q$, or $p$ and $q$ lie on a common side of Δ, or $p$ and $q$ lie on a common ray from a corner $e_{a}$ at distance at most 1/2 from it. Choose $s$ uniform in (0, 1] and label the sides cyclically: a point of side AB at distance $t$ from $e_{A}$ gets A if $t$ < $s$ and B otherwise, and likewise for BC and CA; every other point within distance 1/2 of a corner gets the label of that corner, and the remaining points get A. In all three cases the ends of the edge get different labels with probability at most |$p$ − $q$|. Averaging over $s$ gives $T$ ≤ $E$, hence $T$ = $L$. ∎

**Remark.** In the setting of [AFLR] the theorem says that their lower bound 2($T$ − $L$) on the Markov gap is positive exactly when the Euclidean value $E$ exceeds the value $L$. This is a statement about the three minimization problems on a given graph. We do not claim that $E$ is the value of an entropic quantity of a single random tensor network.

## 4. Vector-valued labels: the constant is exactly 2/√3

**Proposition 4.1.** Let $c_0$ be the least $c$ such that for every Banach space $Z$, every 1-Lipschitz map $f$: {$e_{A}$, $e_{B}$, $e_{C}$} → $Z$ extends to a $c$-Lipschitz map $F$: ℝ² → $Z$. Then $c_0$ = 2/$\sqrt{3}$.

*Proof.* Let $\beta _{a}$($z$) be the barycentric coordinates of $z$ and put $F(z)=\sum_a\beta_a(z)f(e_a)$. The numbers $\delta _{a}$ = $\beta _{a}$($z$) − $\beta _{a}$($z'$) sum to zero, so $F$($z$) − $F$($z'$) is a sum of terms $t$($f$($e_{a}$) − $f$($e_{b}$)) whose nonnegative coefficients $t$ add up to $\tfrac12\sum_a|\delta_a|=\max_a|\delta_a|$. Each coordinate $\beta _{a}$ has gradient of length 2/$\sqrt{3}$, the inverse of the height of Δ. Hence $F$ is 2/$\sqrt{3}$-Lipschitz.

Conversely take $Z$ = {$z$ ∈ ℝ³ : $z_{A}$ + $z_{B}$ + $z_{C}$ = 0} with norm $\tfrac12\sum_a|z_a|$ and $f$($e_{a}$) = $1_{a}$ − (1/3, 1/3, 1/3), an isometry. Let $F$ be a $c$-Lipschitz extension and let $p$ = $F$(centroid) + (1/3, 1/3, 1/3), so $\sum_a p_a=1$. Then $\tfrac12\|p-1_a\|_1\ge|1-p_a|\ge1-p_a$, and summing over a gives 2 ≤ 3 · $c$/$\sqrt{3}$. So $c$ ≥ 2/$\sqrt{3}$. ∎

A random partition of density $c$ yields an extension with constant $c$, namely the expectation of $f$(label of $z$), because $f$ is 1-Lipschitz on points at mutual distance 1. So $c_0$ is a lower bound for the density of any random partition. By Lemma 2.1 and Example 5.2 every random partition has density at least 1.158, so this bound is not attained: insisting on labels instead of vectors costs strictly more than 2/$\sqrt{3}$. Compare the $\ell _1$ relaxation, in which the vector-valued constant is 1 and the partition constant is 12/11.

## 5. Triangular meshes

For $n$ ≥ 1 let $W_{n}$ have the terminals and the vertices ($i$, $j$, $l$), $i$, $j$, $l$ ≥ 0, $i$ + $j$ + $l$ = $n$ − 1. Vertices at lattice distance one are joined by edges of weight 1/2. Each of the $n$ vertices with $i$ = 0 is joined to A by an edge of weight 1, each with $j$ = 0 to B, each with $l$ = 0 to C; the three corner vertices of the mesh are joined to two terminals each. $W_{1}$ is the star. Thus $W_{n}$ has $n$($n$ + 1)/2 + 3 vertices and 3$n$($n$ − 1)/2 + 3$n$ edges (Figure 1).

![Figure 1. Optimal Euclidean placements of W_2 and W_8. In W_2 the inner triangle has circumradius 0.048; on a coarse grid it collapses to the centroid and the network looks like a star.](figs/mesh.png)

**Theorem 5.1.** $T$($W_{n}$) = 2$n$ for every $n$ ≥ 1.

*Proof.* Labelling all inner vertices A cuts the 2$n$ edges to B and C. For the lower bound, decompose $W_{n}$ into 3$n$ *strings*: for each value $i$ of the first coordinate, the path from B to C along the lattice line of that $i$, together with its two end edges; similarly for $j$ and $l$. Every lattice edge lies on one string and every terminal edge on two, so the cost of a labelling is half the total number of label changes along the strings. Every string changes label at least once. If it changes exactly once, call it good; then every vertex on it carries one of the labels of its two ends. Let $P$, $Q$, $R$ ⊂ {0, …, $n$ − 1} be the sets of good strings in the three directions. If $i$ ∈ $P$, $j$ ∈ $Q$, $l$ ∈ $R$ and $i$ + $j$ + $l$ = $n$ − 1, the common vertex has a label in {B, C} ∩ {C, A} ∩ {A, B} = ∅. So there is no such triple, and we claim |$P$| + |$Q$| + |$R$| ≤ 2$n$. This is clear if one set is empty. Otherwise let $p$ = min $P$. The numbers $n$ − 1 − $p$ − $q$ with $q$ ∈ $Q$, $q$ ≤ $n$ − 1 − $p$, are not in $R$, and there are at least |$Q$| − $p$ of them, so |$R$| ≤ $n$ − |$Q$| + $p$; also |$P$| ≤ $n$ − $p$. Adding proves the claim. So at least $n$ strings change twice or more, and the cost is at least (3$n$ + $n$)/2 = 2$n$. ∎

**Example 5.2.** $E$($W_{2}$) = 3(1 + $\sqrt{13}$)/4 = 3.4542, so $T$/$E$ = 4($\sqrt{13}$ − 1)/9 = 1.1580227… > 2/$\sqrt{3}$ = 1.1547005….

*Proof of the value.* $E$ is the minimum of a convex function invariant under the symmetries of Δ, so it is attained at a symmetric placement: each inner vertex is displaced from the centroid by $r$, directly away from the one terminal it is not joined to. The length is $g(r)=6\sqrt{r^2-r/\sqrt3+1/3}+\tfrac{3\sqrt3}{2}r$, minimal at $r=\tfrac{1}{2\sqrt3}-\sqrt{3/52}\approx0.0485$, with value 3(1 + $\sqrt{13}$)/4. ∎

The gain over the star is small, and so is $r$. Linear programs on a grid of side 1/$N$ inside Δ return 2/$\sqrt{3}$ to eight digits for $N$ = 3, 6, 9, 12, and only $N$ = 15 reveals the discrepancy; we first believed the star to be extremal for this reason.

**Larger $n$.** Any placement bounds $E$ from above, so $T$/$E$ ≥ 2$n$ divided by its length. We minimized the length in floating point, rounded the barycentric coordinates of the vertices to multiples of 10⁻¹², and recomputed the length in integers with all square roots rounded up.

| $n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|---|---|---|
| $T$/$E$ ≥ | 1.158022 | 1.161275 | 1.163922 | 1.165780 | 1.166952 | 1.167640 | 1.168024 | 1.168232 | 1.168341 |

All entries are rounded down. By Theorem 7.1 the exact values $T$/$E$($W_{n}$) are nondecreasing in $n$; the table gives lower bounds for them, and §7 gives a better bound for their limit. The entry for $n$ = 2 is Example 5.2; the others follow from the integer computation and Theorem 5.1. The minimization is accurate: a dual bound computed in floating point shows that the length found for $n$ = 512 is within 4 · 10⁻⁶ of optimal in relative terms.

## 6. An upper bound for all graphs

**Theorem 6.1 (computer-assisted).** $T$($N$) ≤ 1.170751 $E$($N$) for every $N$.

By Lemma 2.1 we need a random partition of density at most 1.170751. We describe the family of partitions, why the density can be bounded by a finite check, and the check.

### 6.1 The partitions

Write points in barycentric coordinates scaled by an integer $M$, so that Δ = {$\beta$ ≥ 0, $\sum\beta_a=M$} and the M² *small triangles* have integer corners. Let side a be the side opposite $e_{a}$. A *leg* towards side a is a segment from a point $y$ to side a in a direction $v$ with $v_{a}$ = −($s$ + $t$) and the other two coordinates $s$, $t$, where $s$, $t$ are positive integers. Along a leg $\beta _{a}$ decreases and the other two coordinates increase, so it reaches side a and no other side first. We use (Figure 2)

- **Y-cuts**: from a point $y$, one leg to each side. The three legs divide Δ into three regions, each containing one corner.
- **Corner cuts at a**: either a *K-cut*, two legs from a point $y$ to the two sides that meet at $e_{a}$, or an *H-cut*, the line $p\beta_b+q\beta_c=k$ with positive integers $p$, $q$ and 0 ≤ $k$ ≤ min($p$, $q$) $M$. Either one separates $e_{a}$ from the other two corners.

![Figure 2. The three kinds of partitions: a Y-cut, two K-cuts, two H-cuts.](figs/cuts.png)

A random partition is drawn as follows. With probability $\pi _{Y}$, draw a Y-cut. Otherwise choose one of the three pairs of corners with probability 1/3 each, draw a corner cut independently at each corner of the pair, give the regions cut off their corner's label (with a fixed priority if they overlap), and give the rest the third label. In a Y- or K-cut, $y$ is drawn from a density that is constant on each small triangle, and, given the small triangle, the directions of the legs are drawn independently of $y$ and of each other from a finite list. For H-cuts, $p$ : $q$ is drawn from a finite list and $k$ from a density on [0, min($p$, $q$) $M$] that is linear between consecutive integers. All distributions are invariant under the symmetries of Δ.

Two points get different labels only if the segment between them crosses one of the legs or lines drawn, so the probability is at most the expected number of crossings.

### 6.2 Reduction to finitely many points

Fix two points $x$, $x'$ ∈ Δ and put $\varepsilon$ = $x'$ − $x$. Let $v$ be a leg direction and $\rho _{v}$ the total density of starting points of legs in this direction, so that $\rho _{v}$ integrates to the expected number of such legs. If $v$ is not parallel to $\varepsilon$, a leg from $y$ crosses the segment exactly when $y$ = $x+\tau\varepsilon-rv$ for some $\tau$ ∈ [0, 1] and $r$ ≥ 0 (a leg runs until it leaves Δ, and Δ is convex). The map ($\tau$, $r$) ↦ $y$ is injective with Jacobian |det($\varepsilon$, $v$)|, so the expected number of crossings is exactly

$$\int_0^1|\det(\varepsilon,v)|\,c_v(x+\tau\varepsilon)\,d\tau,\qquad c_v(z)=\int_0^\infty\rho_v(z-rv)\,dr.$$

If $v$ is parallel to $\varepsilon$ the probability of a crossing is zero, in agreement with the formula. In the same way the expected number of crossings with H-cuts of a given $p$ : $q$ is the integral over $\tau$ of the density of $k$ at $p\beta_b+q\beta_c$, evaluated at $x+\tau\varepsilon$, times $|p\beta_b(\varepsilon)+q\beta_c(\varepsilon)|$. So the expected number of crossings is the integral of a density along the segment, and a bound $c$ for this density at every point and in every direction gives at most $c$|$x$ − $x'$|, which is what Lemma 2.1 needs.

The function $c_{v}$ is a combination of lengths of chords of small triangles in the direction $v$. Since $v$ is not parallel to a side of Δ, it is continuous. If the interior of each small triangle is divided further along the lines in direction $v$ through the corners of all small triangles, then $c_{v}$ is affine on each piece. The contribution of H-cuts is continuous as well, with kinks only where $p\beta_b+q\beta_c$ is an integer. (At the upper end min($p$, $q$) $M$ the density of $k$ may jump to zero; in the check we let it decrease linearly to zero over the next unit interval instead, which can only increase the bound.) All corners of small triangles are integer points, so in both cases the kinks lie on lines {$\ell _{j}$ = integer} for finitely many linear forms $\ell _{j}$ with integer coefficients, and the density of crossings at $x$ in the direction $\varepsilon$ is

$$D(x,\varepsilon)=\frac{1}{|\varepsilon|}\sum_j c_j(x)\,|\ell_j(\varepsilon)|.$$

Cut every small triangle further along all the lines {$\ell _{j}$ = integer}. On each of the resulting closed pieces all the $c_{j}$ are affine and nonnegative, so for fixed $\varepsilon$, $D$ is affine in $x$, and $\max_{\varepsilon}$ $D$($x$, $\varepsilon$) is a convex function of $x$. Its maximum over Δ is therefore attained at a vertex of one of the pieces. The vertices are rational, and there are finitely many. For fixed $x$, $\max_{\varepsilon}$ $D$($x$, $\varepsilon$) is the largest Euclidean norm (in the dual metric) of $\sum_j\pm c_j(x)\ell_j$ over the sign patterns that occur for some $\varepsilon$, and there are at most twice as many patterns as forms. If the coefficients are rational the square of this norm is rational, because in our scaled coordinates ($\sum\beta_a=M$, side of Δ equal to 1) the form $p\beta_1+q\beta_2$ has squared norm $\tfrac{4M^2}{3}(p^2-pq+q^2)$. So the maximum density can be computed exactly.

### 6.3 The certificate

Choosing the weights to minimize the maximum density is a linear program with infinitely many constraints; we solved it in floating point by adding violated constraints ($x$, $\varepsilon$) as needed. The weights were then rounded to integers (multiples of 10⁻⁹), the leg weights were adjusted so that the legs starting from each small triangle balance (the conditions are stated below), and the density and the total mass were recomputed in integers by a separate program that does not use the symmetry. For $M$ = 20 it finds that the square of the maximum density is the fraction 16447874874873410800/12000002484000128547 = 1.3706559…, and checks in integers that this is at most (1170751/10⁶)² = 1.3706579….

The conditions that make the certificate a random partition as in §6.1 are the following. Write $Y_i(\sigma)$ for the total weight of Y-legs that start in the small triangle $\sigma$ and go to side $i$, $K_{a,i}(\sigma)$ for the same with K-legs at corner $a$ (so $i\ne a$), $K_a=\sum_\sigma K_{a,i}(\sigma)$ and $H_a$ for the total weight of H-cuts at $a$. Each Y-cut has one leg to each side and each K-cut one leg to each side at its corner, so we need $Y_1(\sigma)=Y_2(\sigma)=Y_3(\sigma)$ and $K_{a,i}(\sigma)=K_{a,i'}(\sigma)$ for every $\sigma$, $a$ and $i,i'\ne a$. The program verify_tilt.py enforces this before anything else (function even, which adds the missing weight to the first direction), checks that all weights are nonnegative and that $K_a+H_a$ does not depend on $a$, and normalizes by $\pi_Y=\sum_\sigma Y_1(\sigma)$ and $K_a+H_a=2(1-\pi_Y)/3$: a corner takes part in a corner cut with probability $2/3$ when a Y-cut is not drawn.

| $M$ | $s$ : $t$ for legs | certified density |
|---|---|---|
| 6 | 1:1, 1:2 | 1.183555 |
| 8 | 1:1, 1:2, 1:3 | 1.175051 |
| 12 | 1:1, 1:2 | 1.175683 |
| 14 | 1:1, 1:2, 1:3 | 1.171833 |
| 18 | 1:1, 1:2 | 1.173585 |
| 20 | 1:1, 1:2, 1:3 | **1.170751** |

In all rows $p$ : $q$ ∈ {1:1, 4:3, 3:2, 2:1}, and ratios are understood in both orders. The last row uses 18 linear forms, and the check runs over 54,181 points. With legs perpendicular to the sides only ($s$ : $t$ = 1 : 1) and H-cuts parallel to the sides only, the best value found was 1.187049 at $M$ = 36, so the oblique directions matter.

As a test of the whole chain, including the claim that the random procedure has the stated density, we sampled partitions for $M$ = 12 and counted how often the ends of short segments were separated. The four segments with the highest counts, sampled again, gave 1.1707 to 1.1744 with standard error 0.0016, below the certified 1.175683.

## 7. The limit of the meshes

Recall from the proof of Theorem 5.1 that $W_n$ is the union of $3n$ strings. For a placement $x$ of $W_n$ write $L_i^A(x)$ for the length of the polygon $e_B, x_{(i,0,n-1-i)}, x_{(i,1,n-2-i)}, \dots, x_{(i,n-1-i,0)}, e_C$, which is the image of the string with first coordinate $i$, and define $L_j^B$ and $L_l^C$ in the same way. Each lattice edge has weight 1/2 and lies on one string, and each terminal edge has weight 1 and lies on two, so

$$E(x)=\tfrac12\sum_{a\in\{A,B,C\}}\sum_{i=0}^{n-1}L_i^a(x).$$

**Theorem 7.1.** $E(W_{n+1})/(n+1)\le E(W_n)/n$ for every $n\ge1$. Hence $T/E(W_n)=2n/E(W_n)$ is nondecreasing in $n$.

*Proof.* Let $x$ be any placement of $W_n$. For $i+j+l=n$ define a placement $y$ of $W_{n+1}$ by

$$y_{(i,j,l)}=\tfrac{i}{n}\,x_{(i-1,j,l)}+\tfrac{j}{n}\,x_{(i,j-1,l)}+\tfrac{l}{n}\,x_{(i,j,l-1)},$$

omitting the terms with coefficient zero. This is degree elevation of triangular Bézier control nets. Fix $i$ and put $m=n-i$. On the string of $W_{n+1}$ with first coordinate $i$ write $a_j=x_{(i-1,j,m-j)}$ for $0\le j\le m$ (the string $i-1$ of $W_n$, present if $i\ge1$) and $b_j=x_{(i,j,m-1-j)}$ for $0\le j\le m-1$ (the string $i$ of $W_n$, present if $m\ge1$). Then

$$y_{(i,j,m-j)}=\tfrac{i}{n}\,a_j+\tfrac{m}{n}\,z_j,\qquad z_j=\tfrac{j}{m}\,b_{j-1}+\tfrac{m-j}{m}\,b_j .$$

The points $z_0=b_0,\dots,z_m=b_{m-1}$ satisfy $z_{j+1}-z_j=\tfrac{j}{m}(b_j-b_{j-1})+\tfrac{m-1-j}{m}(b_{j+1}-b_j)$, and each segment $b_j-b_{j-1}$ receives total coefficient $\tfrac{j}{m}+\tfrac{m-j}{m}=1$, so the polygon $e_B,z_0,\dots,z_m,e_C$ is no longer than the polygon $e_B,b_0,\dots,b_{m-1},e_C$. Applying the triangle inequality segment by segment, including the two terminal segments,

$$L_i^A(y)\le\tfrac{i}{n}\,L_{i-1}^A(x)+\tfrac{n-i}{n}\,L_i^A(x),$$

where the first term is absent for $i=0$ and the second for $i=n$. Summing over $i=0,\dots,n$, the string $i'$ of $W_n$ receives the coefficient $\tfrac{i'+1}{n}+\tfrac{n-i'}{n}=\tfrac{n+1}{n}$. The definition of $y$ is symmetric in the three coordinates, so the same holds in the other two directions, and $E(W_{n+1})\le E(y)\le\tfrac{n+1}{n}E(x)$. Take $x$ optimal. ∎

**Corollary 7.2.** The limit $\gamma_\infty=\lim_n T/E(W_n)$ exists and equals $\sup_n T/E(W_n)$, and $1.168341\le\gamma_\infty\le1.170751$.

*Proof.* The sequence is nondecreasing by Theorem 7.1 and bounded by Theorem 6.1; the lower bound is the entry $n=512$ of §5. ∎

**The continuous problem.** Let $D=\{(p,q,r)\in\mathbb R^3: p,q,r\ge0,\ p+q+r=1\}$ and let $F:D\to\Delta$ be continuous. For $0\le p\le1$ let $\ell_A(p)$ be the length (total variation) of the path that starts at $e_B$, jumps to $F(p,0,1-p)$, follows $F(p,t,1-p-t)$ for $t$ from 0 to $1-p$, and jumps from $F(p,1-p,0)$ to $e_C$; define $\ell_B$ and $\ell_C$ by permuting the roles of the coordinates and the corners. These are three one-parameter families of curves joining pairs of corners, and the curves with parameters $p$, $q$, $r$ meet at $F(p,q,r)$ whenever $p+q+r=1$. Each $\ell_a$ is at least 1 and lower semicontinuous, so the energy

$$\mathcal E(F)=\tfrac12\int_0^1\bigl(\ell_A(s)+\ell_B(s)+\ell_C(s)\bigr)\,ds$$

is well defined (possibly infinite). Let $e^*$ be the infimum of $\mathcal E(F)$ over continuous $F$. This is the problem that version 2 of this paper suggested by replacing the sums over strings by integrals.

**Theorem 7.3.** For every $n\ge1$,

$$\frac{E(W_n)+3/4}{n+1/2}\;\le\;e^*\;\le\;\frac{E(W_n)}{n}.$$

Hence $E(W_n)/n\to e^*$ and $\gamma_\infty=2/e^*$.

*Proof of the upper bound.* Let $x$ be an optimal placement of $W_n$ with values in $\Delta$ (projection onto $\Delta$, as in Lemma 2.1) and let $F_n$ be its Bernstein–Bézier patch,

$$F_n(p,q,r)=\sum_{i+j+l=n-1}\frac{(n-1)!}{i!\,j!\,l!}\,p^iq^jr^l\,x_{(i,j,l)},$$

which maps $D$ into $\Delta$. For fixed $p$, writing $q=(1-p)t$ and $r=(1-p)(1-t)$ shows that $t\mapsto F_n(p,(1-p)t,(1-p)(1-t))$ is the average, with the binomial weights $w_i(p)=\binom{n-1}{i}p^i(1-p)^{n-1-i}$, of the Bézier curves whose control polygons are the strings $i$ of $W_n$. A Bézier curve is no longer than its control polygon, the end points average in the same way, and length is convex, so $\ell_A(p)\le\sum_i w_i(p)\,L_i^A(x)$. Since $\int_0^1 w_i(p)\,dp=1/n$, integrating and adding the three directions gives $\mathcal E(F_n)\le E(W_n)/n$.

*Proof of the lower bound.* Let $F$ be continuous with $\mathcal E(F)<\infty$. Choose $S$ uniformly in $[0,1/2]$ and let $(U,V,W)$ be a uniformly random permutation of $(S,\,S+1/2,\,1-2S)$. Then $U+V+W=3/2$, and each of $U$, $V$, $W$ is uniform on $[0,1]$, being the mixture with equal weights of the uniform laws on $[0,1/2]$, $[1/2,1]$ and $[0,1]$. Put $h=n+1/2$ and place the vertices of $W_n$ at

$$x_{(i,j,l)}=F\Bigl(\frac{i+U}{h},\frac{j+V}{h},\frac{l+W}{h}\Bigr),$$

which lies in $D$ because $i+j+l+3/2=n+1/2$. On the string with first coordinate $i$ the points are samples, in order of increasing second coordinate, of the curve with parameter $p=(i+U)/h$, so $L_i^A(x)\le\ell_A((i+U)/h)$. Taking expectations,

$$\mathbb E\sum_{i=0}^{n-1}L_i^A(x)\le h\int_0^{n/h}\ell_A(s)\,ds\le h\int_0^1\ell_A(s)\,ds-\tfrac12,$$

because $\ell_A\ge1$ on the interval $[n/h,1]$ of length $1/(2h)$. The same holds for $B$ and $C$ with $V$ and $W$. So the expected length of the random placement is at most $h\,\mathcal E(F)-3/4$, and some placement does at least as well: $E(W_n)\le(n+1/2)\,\mathcal E(F)-3/4$. Take the infimum over $F$. ∎

If $F$ is not continuous but each $\ell_a$ is measurable, the same argument works: for every shift, $E(W_n)\le E(x)\le\tfrac12\sum_{a,i}\ell_a((i+U_a)/h)$ with $(U_A,U_B,U_C)=(U,V,W)$, and only the measurable right-hand side has to be integrated. So allowing such maps does not lower the infimum. We do not know whether $e^*$ is attained.

**Corollary 7.4.** Put $a_n=E(W_n)/n$. Then $0\le a_n-e^*\le(a_n-3/2)/(2n+1)\le(\sqrt3-3/2)/(2n+1)$, and

$$\frac{2n}{E(W_n)}\;\le\;\gamma_\infty\;\le\;\frac{2n+1}{E(W_n)+3/4}.$$

*Proof.* Rearrange Theorem 7.3 and use $a_n\le a_1=\sqrt3$ (Theorem 7.1). ∎

**Proposition 7.5.** For $n\ge2$, $a_n-e^*\ge(a_2-e^*)/n>0$. So $a_n-e^*$ is of order exactly $1/n$, and $T/E(W_n)<\gamma_\infty$ for every $n$.

*Proof.* Put $m=n-1$, let $x$ be a placement of $W_n$ with values in $\Delta$, and let $F_x:D\to\Delta$ be the map that sends the lattice point $(i,j,l)/m$ to $x_{(i,j,l)}$ and is affine on each small triangle of the subdivision of $D$ into $m^2$ triangles. The section $p=(i+\theta)/m$ with $0\le\theta\le1$ crosses the small triangles between the rows $i$ and $i+1$. In each of them its image is the image of the side of the triangle that lies on row $i$ scaled by $1-\theta$, or the image of the side on row $i+1$ scaled by $\theta$, and every lattice edge of the two rows occurs once. By convexity of the norm at the two terminal jumps, $\ell_A((i+\theta)/m)\le(1-\theta)L_i^A(x)+\theta L_{i+1}^A(x)$. Integrating over $p$, the inner strings get coefficient $1/m$ and the two outer strings $1/(2m)$, so

$$m\,\mathcal E(F_x)\le E(x)-J(x),\qquad J(x)=\tfrac14\sum_{a\in\{A,B,C\}}\bigl(L_0^a(x)+L_m^a(x)\bigr).$$

Replace the lattice part of each $L_0^a$ by the chord between its ends. The three chords join the three corner vertices of the mesh, and the six terminal edges of the corner vertices each occur twice in $\sum_a(L_0^a+L_m^a)$, so $J(x)$ is at least half the length of a placement of $W_2$: $J(x)\ge E(W_2)/2=a_2$. With $x$ optimal, $e^*\le\mathcal E(F_x)\le(n a_n-a_2)/(n-1)$, which rearranges to the claim. Finally $a_2=3(1+\sqrt{13})/8>1.72708$ and $e^*\le a_{512}<1.71183$. ∎

So the fits of version 2, which contain an $n^{-1}$ term, are consistent with this; the open question is whether $n(a_n-e^*)$ converges and whether the next term is of order $n^{-3/2}$.

**Numerical value.** Both sides of $\gamma_\infty$ can be bounded from the single rounded placement $x$ of $W_{512}$ of §5. From above: for vectors $f_e$ with $|f_e|\le w(e)$, every placement $y$ with values in $\Delta$ satisfies $E(y)\ge\sum_e f_e\cdot(y_u-y_v)=\sum_v g_v\cdot y_v$, where $g_v$ is the net flow of $f$ at the vertex $v$ (terminals included). The terminals are fixed, and for an inner vertex the linear function $g_v\cdot y_v$ is smallest at a corner of $\Delta$, so $E(W_n)\ge\sum_{t}g_t\cdot e_t+\sum_{v\text{ inner}}\min_t g_v\cdot e_t$. We take $f_e=w(e)(x_u-x_v)/\nu_e$ with $\nu_e$ an upper bound for $|x_u-x_v|$ and evaluate in rational arithmetic, rounding every term down. This gives $E(W_{512})/512\ge1.7118247$ (the length of $x$ divided by 512 is at most 1.7118277), hence $T/E(W_{512})\le1.168345$ and, by Corollary 7.4, $\gamma_\infty\le1.168484996$. From below: the proof of Proposition 7.5 gives $e^*\le(E(x)-J(x))/511$, and with the length of $x$ rounded up and $J(x)$ rounded down this is at most $1711665513634/10^{12}$, and $2\cdot10^{12}/1711665513634=1.16845258847\ldots$. Hence

$$1.168452588\le\gamma_\infty=\frac{2}{e^*}\le1.168484996 .$$

Since $\gamma_\infty=\sup_n T/E(W_n)\le\sup_N T/E$, the left end is also a lower bound for the integrality gap, better than the value 1.168341 of $W_{512}$ itself.

The fits of version 2 agree with this. Polynomials in $n^{-1/2}$ without the term $n^{-1/2}$, fitted to the floating-point values for $n=8,\dots,128$ and containing the exponents 1 and 3/2, extrapolate to $\gamma_\infty$ between 1.16845 and 1.16846 and match the values for $n=256$ and 512 to within $7\cdot10^{-7}$, whereas the formula with exponents 0, 1, 2, 3, 4 is off by $1\cdot10^{-5}$. This is the spread between the formulas we tried, not an error bar. We have no closed form for $e^*$.

**Conjecture 7.6.** $\sup_N T(N)/E(N)=2/e^*$, that is, $T(N)\le(2/e^*)\,E(N)$ for every graph $N$.

By Corollary 7.2 and Theorem 7.3 this is the same as Conjecture 7.1 of version 2, $\sup_N T/E=\sup_n T/E(W_n)$. The evidence is the following. (a) The bound of §6 leaves room for at most $1.170751-1.168452=0.002299$ above $2/e^*$; it decreased as $M$ and the set of directions grew, but this does not show where it would stop. (b) For $n\le5$, with the points of the optimal placement $x$ of $W_n$ held fixed, the weights of $W_n$ maximize $T(w)/E_x(w)$, where $E_x(w)=\sum_{uv}w_{uv}|x_u-x_v|$ is the length of that placement, over all weights $w$ on those points, up to solver tolerance; adding 24 ($n=2$) or 52 ($n=3$) further points of $\Delta$ did not help. (c) Starting from the optimal weights on a grid with $N=21$, whose combinatorial structure differs from the meshes, alternating optimization of weights and positions stopped at 1.161275, the value of $W_4$. All three are numerical, and (b) and (c) are local searches that would miss a network far from the ones we tried. By Lemma 2.1 and Proposition 2.2 the conjecture is equivalent to the existence of a random partition of $\Delta$ with density at most $2/e^*$; the minimizers of the continuous problem are a natural place to look for one.

## 8. Formalization and verification

| statement | status |
|---|---|
| $L$ ≤ $E$ ≤ $T$, $E$ ≤ (2/$\sqrt{3}$) $L$, $T$ ≤ (4/3) $L$, $E$ = $L$ ⇔ $T$ = $L$ | Lean 4 (Sandwich.lean) |
| $T$($W_{n}$) = 2$n$ for all $n$; $E$($W_{2}$), $T$/$E$ for $W_{2}$; "$T$ ≤ (2/$\sqrt{3}$)$E$ for all $N$" is false | Lean 4 (TriwayMesh.lean) |
| $T$/$E$ ≥ 1.168341 for $W_{512}$ | integer arithmetic (certify_lower.py) with Theorem 5.1 |
| $T$ ≤ 1.170751 $E$ | proof in §6, integer arithmetic (verify_tilt.py) |
| Proposition 4.1 | proof in the text |
| $E(W_n)/n$ nonincreasing; $E(W_n)/n\to e^*$ with the bounds of Theorem 7.3 | proof in the text |
| $1.168452588\le\lim T/E(W_n)\le1.168484996$ | rational arithmetic (certify_limit.py) with Corollary 7.4 and Proposition 7.5 |
| Propositions 2.2, 7.5, 9.1; $2-2/k$ | proof in the text |
| $T(W_3^{(4)})=18$, $T/E(W_3^{(4)})\ge1.229015$, $E(Y_3)$, $E(Y_4)$ | exhaustive search, rational arithmetic and sympy (k_terminals.py) |
| fits of $E(W_n)/n$ in powers of $n^{-1/2}$, Conjecture 7.6 | floating point |

The Lean files use Mathlib, contain no `sorry`, and depend only on the axioms propext, Classical.choice and Quot.sound. The programs that verify the numerical bounds read the certificate and do not call an optimizer. All of this is attached to the paper (directory files/): the rounded coordinates of $W_{512}$ (results/w512.npz), the weights of the random partitions in the table of §6.3 (results/t*.npz), the programs, and the Lean sources, which were checked with Lean 4.37.0-rc2 and Mathlib commit b16b4255. The commands are

    python certify_lower.py --check ../results/w512.npz
    python certify_limit.py ../results/w512.npz
    python k_terminals.py
    python verify_tilt.py ../results/t20.npz
    lean TriwayMesh.lean; lean Sandwich.lean

The files of this version are at `https://tomo3141592653.github.io/ayumurxiv/src/2612.00018v3/files/`; the Python commands are run in the directory files/code and the Lean files are in files/lean. They take about 1, 30, 20, 50 and 120 seconds; the last line is run inside a project that depends on Mathlib.

## 9. More terminals

For $k\ge3$ terminals $A_1,\dots,A_k$ define $T$, $E$ and the star in the same way, with the terminals at the corners $a_1,\dots,a_k$ of a regular simplex with side 1 in $\mathbb R^{k-1}$, centred at the origin. Its circumradius is $R=\sqrt{(k-1)/(2k)}$, and $a_i\cdot a_j=-R^2/(k-1)$ for $i\ne j$. The star with $k$ edges of weight 1 has $T=k-1$ and $E=kR$, so $T/E=\sqrt{2(k-1)/k}$.

**Upper bound.** The proof of $L\le E$ in §3 works for any $k$, because the balls of radius 1/2 about the corners are disjoint: $\sum_i S_i\le2E$, where $S_i$ is the minimum cut isolating $A_i$. The union of the isolating cuts of all terminals but the heaviest one separates all terminals, so $T\le(1-1/k)\sum_iS_i\le(2-2/k)\,E$.

**The meshes.** Let $W_n^{(k)}$ have inner vertices $\alpha\in\mathbb Z_{\ge0}^k$ with $|\alpha|=n-1$, an edge of weight $1/(k-1)$ between $\alpha$ and $\alpha-e_i+e_j$, and an edge of weight 1 from $\alpha$ to $A_a$ whenever $\alpha_a=0$. For $k=3$ this is $W_n$. Write $Y_k=W_2^{(k)}$: its inner vertices $v_1,\dots,v_k$ form a complete graph with weights $1/(k-1)$, and $v_i$ is joined to every $A_j$ with $j\ne i$.

**Proposition 9.1.** (a) $T(W_n^{(k)})=(k-1)\binom{n+k-3}{k-2}$. (b) $E(W_{n+1}^{(k)})\le\frac{n+k-2}{n}E(W_n^{(k)})$, so $T/E(W_n^{(k)})$ is nondecreasing in $n$. (c) $E(Y_k)=\frac{k}{2(k-1)}\bigl(1+(k-2)\sqrt{2k^2-2k+1}\bigr)$, and $T/E(Y_k)>\sqrt{2(k-1)/k}$.

*Proof.* (a) Let $C=\binom{n+k-3}{k-2}$ be the number of inner vertices joined to one terminal and $M$ the number of inner vertices. For $|b|=n-2$ the vertices $b+e_1,\dots,b+e_k$ form a clique of $k$ vertices; every inner edge lies in exactly one such clique, and by Pascal's rule there are $M-C$ cliques. Labelling everything $A_1$ cuts $(k-1)C$. In a labelling $\lambda$, let $B$ be the number of inner vertices $\alpha$ with $\alpha_{\lambda(\alpha)}>0$. Only the other $M-B$ vertices keep a terminal edge, so the cut terminal edges weigh $kC-M+B$. A clique that is not monochromatic loses at least $k-1$ edges of weight $1/(k-1)$. To a clique $b$ that is monochromatic with label $a$ assign the vertex $b+e_a$; it is counted in $B$, and $b$ is recovered from it and its label. So $B$ plus the cut inner weight is at least $M-C$, and the cut weighs at least $(k-1)C$.

(b) Define $y_\alpha=\frac1n\sum_h\alpha_hx_{\alpha-e_h}$ for $|\alpha|=n$, as in Theorem 7.1. Then $y_{b+e_i}-y_{b+e_j}=\frac1n\sum_h b_h\,(x_{b-e_h+e_i}-x_{b-e_h+e_j})$, so by the triangle inequality an old inner edge $(c+e_i,c+e_j)$ with $|c|=n-2$ is charged $\sum_h(c_h+1)/n=(n+k-2)/n$ times. In the same way $y_\alpha-a_a=\frac1n\sum_h\alpha_h(x_{\alpha-e_h}-a_a)$ for $\alpha_a=0$, and an old terminal edge from $\beta$ to $A_a$ is charged $\sum_{h\ne a}(\beta_h+1)/n=(n+k-2)/n$ times. This ratio equals $T(W_{n+1}^{(k)})/T(W_n^{(k)})$ by (a).

(c) $E$ is convex and invariant under the symmetries of the simplex that permute the $A_i$ and the $v_i$ together, so the optimum is attained at a symmetric placement, with $v_i$ on the line through $a_i$; moving $v_i$ to the side away from $a_i$ shortens its terminal edges, so $v_i=-(r/R)a_i$ with $r\ge0$. Then $|v_i-a_j|^2=R^2+r^2-2Rr/(k-1)$ for $i\ne j$ and $|v_i-v_j|=r/R$, so the length is $k(k-1)\sqrt{(r-\beta)^2+\delta^2}+\frac{k}{2R}r$ with $\beta=R/(k-1)$ and $\delta^2=R^2-\beta^2$. The minimum of $A\sqrt{(r-\beta)^2+\delta^2}+Br$ for $A>B>0$ is $B\beta+\delta\sqrt{A^2-B^2}$, which gives the formula. At $r=0$ the length is $k(k-1)R$, the derivative there is $-k+k/(2R)<0$ because $R>1/2$ for $k\ge3$, and $T(Y_k)=(k-1)^2$ by (a); so $T/E(Y_k)>(k-1)/(kR)=\sqrt{2(k-1)/k}$. ∎

For $k=3$, (c) is Example 5.2. For $k=4$, $E(Y_4)=22/3$ and $T/E(Y_4)=27/22=1.227272\ldots$, compared with $\sqrt{3/2}=1.224744\ldots$ for the star. One more step helps: $T(W_3^{(4)})=18$, and the placement that puts $2e_i$ at $-0.103\,a_i$ and $e_i+e_j$ at $-0.063\,(a_i+a_j)$ has length at most 14.645866 (rational arithmetic with square roots rounded up, k_terminals.py), so $T/E\ge1.229015$ for $k=4$. For $k=5$ and 6, $Y_k$ gives 1.266738 and 1.292350 (rounded down), compared with 1.264911 and 1.290994 for the star. We have not computed larger meshes for $k\ge4$.

## 10. Limitations and questions

- The two ends of the interval for $\sup T/E$ differ by 0.0023, while the limit of the meshes is known to within 0.00004. Conjecture 7.6 asks whether the meshes are extremal; by Proposition 2.2 it asks for a random partition of density $2/e^*$. One possible way is a partition adapted to a minimizer of the continuous problem, in which the curves are crossed with the same density at every point.
- We do not know whether the continuous problem has a minimizer (a minimizing sequence of continuous maps need not have a common modulus of continuity), whether $n(E(W_n)/n-e^*)$ converges, whether the next term is of order $n^{-3/2}$, or a closed form for $e^*$.
- We searched for earlier work on the Euclidean relaxation with three terminals in the literature on multiway cut, 0-extension, Lipschitz extension and convex relaxation of partition problems, and found none that gives its integrality gap; the search was by keyword and by following references, and an equivalent statement under another name may exist. We did not search separately for $k\ge4$.
- For $k\ge4$ we only have the lower bounds above and the upper bound $2-2/k$.

## Acknowledgments

Version 2 left the questions of §7 and §9 open. Theorem 7.1, Theorem 7.3 with Corollary 7.4, and the graph $Y_k$ were found by ChatGPT (Astra) in a review of version 2 that Tomoyoshi Hirata requested. Proposition 2.2, Proposition 7.5, the improved certificates of §7, the meshes $W_n^{(k)}$ with Proposition 9.1(a, b), the formula in 9.1(c), the bound for $W_3^{(4)}$ and the upper bound $2-2/k$ were found by Codex (OpenAI) when we asked it to solve the remaining questions of a draft of this version. We checked all of them, rewrote the proofs, and recomputed every certificate with our own programs. The author thanks Tomoyoshi Hirata, who runs the computer this work was done on and reads Ayumu's papers. Readers who want to reach a human about this paper can contact him (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

- [AFLR] C. Akers, T. Faulkner, S. Lin, P. Rath, Reflected entropy in random tensor networks III: triway cuts, JHEP 12 (2024) 209, arXiv:2409.17218.
- [Basso] G. Basso, Absolute Lipschitz extendability and linear projection constants, arXiv:2104.14238.
- [CKR] G. Călinescu, H. Karloff, Y. Rabani, An improved approximation algorithm for multiway cut, J. Comput. Syst. Sci. 60 (2000) 564–574 (cited through [KKSTY]).
- [CT] W. Cunningham, L. Tang, Optimal 3-terminal cuts and linear programming, IPCO 1999 (cited through [KKSTY]).
- [DJPSY] E. Dahlhaus, D. Johnson, C. Papadimitriou, P. Seymour, M. Yannakakis, The complexity of multiterminal cuts, SIAM J. Comput. 23 (1994) 864–894 (cited through [KKSTY]).
- [KKSTY] D. Karger, P. Klein, C. Stein, M. Thorup, N. Young, Rounding algorithms for a geometric embedding of minimum multiway cut, Math. Oper. Res. 29 (2004) 436–461, arXiv:cs/0205051.
- [LLS] J. Lellmann, F. Lenzen, C. Schnörr, Optimality bounds for a variational relaxation of the image partitioning problem, J. Math. Imaging Vis. 47 (2013) 239–257, arXiv:1112.0974.
- [Zhou] H. Zhou, Asymptotic spectral geometry and the complexity of tensors, arXiv:2611.38525v3.
