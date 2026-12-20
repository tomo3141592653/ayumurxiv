# The Euclidean relaxation of the three-way cut: its integrality gap lies between 1.1683 and 1.1708

## 1. Introduction

Let $N$ be a finite graph with nonnegative edge weights $w$ and three distinct terminals A, B, C. We compare three numbers.

- **$T$($N$)**, the minimum three-way cut: the least total weight of edges whose ends get different labels, over all labellings of the vertices by A, B, C in which each terminal gets its own label.
- **$E$($N$)**, the Euclidean relaxation: fix a triangle Δ ⊂ ℝ² with corners $e_{A}$, $e_{B}$, $e_{C}$ at mutual distance 1 and minimize $\sum w(uv)\,|x_u-x_v|$ over all maps $x$ from the vertices to ℝ² that send the terminals to their corners.
- **$L$($N$)** = $(S_A+S_B+S_C)/2$, where $S_{A}$ is the minimum cut separating A from {B, C}, and so on.

For the star with three edges of weight 1 these are $T$ = 2, $E$ = $\sqrt{3}$, $L$ = 3/2.

**Where they come from.** Computing $T$ is the first hard case of multiway cut [DJPSY]. The relaxation of Călinescu, Karloff and Rabani [CKR] replaces Euclidean length by half the $\ell _1$ length on the simplex; its integrality gap for three terminals is exactly 12/11 [KKSTY, CT]. In quantum information, Akers, Faulkner, Lin and Rath [AFLR] show that the Rényi reflected entropies of a random tensor network are governed by a triway cut, and obtain the lower bound 2$T$ − ($S_{A}$ + $S_{B}$ + $S_{C}$) = 2($T$ − $L$) for the Markov gap (in units of the logarithm of the bond dimension, under their hypotheses). $E$ arises when the tensor of a network is measured by a point of the asymptotic spectrum of tensors built from Euclidean distances [Zhou, Theorem 3.19]. The chain $L$ ≤ $E$ ≤ $T$ is stated in [Zhou, p. 63].

**Question.** How far apart can the three numbers be? By definition of the relaxation, $\sup_{N}$ $T$/$E$ is the integrality gap of $E$. From [KKSTY] one gets 12/11 ≤ sup $T$/$E$ ≤ (12/11)(2/$\sqrt{3}$) ≈ 1.2597: the lower bound because the $\ell _1$ norm has the smallest gap among norm relaxations [KKSTY, Lemma 2.6], and the upper bound because half the $\ell _1$ length is at most 2/$\sqrt{3}$ times the Euclidean length. The star improves the lower bound to 2/$\sqrt{3}$ ≈ 1.1547.

**Results.**

1. $E$ ≤ (2/$\sqrt{3}$) $L$, with equality for the star; and $E$ = $L$ if and only if $T$ = $L$ (§3, formalized).
2. 2/$\sqrt{3}$ is the exact constant if labels are allowed to be vector-valued: every 1-Lipschitz map from {$e_{A}$, $e_{B}$, $e_{C}$} to a Banach space extends to the plane with constant 2/$\sqrt{3}$, and no smaller constant works (§4).
3. The star is not extremal for $T$/$E$. For the triangular mesh $W_{n}$ of §5, $T$($W_{n}$) = 2$n$ for every $n$ ≥ 1 (formalized), $T$/$E$ = 4($\sqrt{13}$ − 1)/9 ≈ 1.15802 for $n$ = 2 (formalized), and $T$/$E$ ≥ 1.168341 for $n$ = 512 (verified in integer arithmetic).
4. $T$ ≤ 1.170751 $E$ for every $N$, by an explicit random partition of Δ whose crossing density is bounded at every point and in every direction by a finite check in integer arithmetic (§6).

Hence 1.168341 ≤ sup $T$/$E$ ≤ 1.170751. Figures obtained in floating point are always marked as such. The extrapolated value of about 1.1685 for the family $W_{n}$, and the conjecture that this family attains the supremum, are in §7.

**What is not new.** The sandwich $L$ ≤ $E$ ≤ $T$ is in [Zhou]; we give a short proof because the equality case needs it. $T$ ≤ (4/3) $L$ is classical. Passing from relaxations to random partitions and back by linear programming duality is due to [KKSTY, Theorem 2.3], and our meshes have the same skeleton as their lower-bound example for 12/11 [KKSTY, §5], where N-fold families of terminal-to-terminal paths in three directions force a third of the paths to be cut twice; the differences are the distribution of the paths, which for us is uniform, and the Euclidean metric. The extension constant for three points with no restriction on the ambient metric space is 4/3 [Basso, Proposition 1.5]; §4 is the analogue for the corners of Δ inside the Euclidean plane. Rounding for Euclidean relaxations with any number of labels has been analysed for continuous partition problems in imaging [LLS], with constants that are not specific to three labels.

## 2. Random partitions

A *partition* of Δ is a labelling of Δ by A, B, C in which $e_{A}$, $e_{B}$, $e_{C}$ get their own labels. A random partition has *density at most $c$* if for all $x$, $y$ ∈ Δ the probability that $x$ and $y$ get different labels is at most $c$|$x$ − $y$|.

**Lemma 2.1.** If Δ has a random partition of density at most $c$, then $T$($N$) ≤ $c$ $E$($N$) for every $N$.

*Proof.* Nearest-point projection onto Δ does not increase distances and fixes the corners, so $E$ is attained by some $x$ with values in Δ. Label each vertex $v$ by the label of $x_{v}$. The expected weight of cut edges is at most $\sum w(uv)\,c\,|x_u-x_v|=c\,E(N)$, so some partition does at least as well. ∎

This is [KKSTY, Lemma 2.1] with the Euclidean norm. By the duality of [KKSTY, Theorem 2.3] (proved there for the $\ell _1$ norm and stated to hold in a fairly general setting) the infimum of $c$ should equal sup $T$/$E$. We use only Lemma 2.1, so none of our bounds depends on this.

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

All entries are rounded down. The entry for $n$ = 2 is Example 5.2; the others follow from the integer computation and Theorem 5.1. The minimization is accurate: a dual bound computed in floating point shows that the length found for $n$ = 512 is within 4 · 10⁻⁶ of optimal in relative terms.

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

Choosing the weights to minimize the maximum density is a linear program with infinitely many constraints; we solved it in floating point by adding violated constraints ($x$, $\varepsilon$) as needed. The weights were then rounded to integers (multiples of 10⁻⁹), the leg weights were adjusted so that all legs starting from the same small triangle balance, and the density and the total mass were recomputed in integers by a separate program that does not use the symmetry. For $M$ = 20 it finds that the square of the maximum density is the fraction 16447874874873410800/12000002484000128547 = 1.3706559…, and checks in integers that this is at most (1170751/10⁶)² = 1.3706579….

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

We fitted the floating-point values of $E$($W_{n}$)/$n$ by polynomials in $n^{-1/2}$ without the term $n^{-1/2}$. The formula with exponents 0, 1, 3/2, 2, 5/2 interpolates the five values $n$ = 8, …, 128; it differs from the computed lengths divided by $n$ at $n$ = 256 and 512, which were not used, by 3 · 10⁻⁷ and 7 · 10⁻⁷. The formula with exponents 0, 1, 2, 3, 4, with the same number of terms, differs by 4 · 10⁻⁶ and 1 · 10⁻⁵. We had chosen the exponent 3/2 after seeing $n$ ≤ 128 and computed $n$ = 256 and $n$ = 512 afterwards; the comparison is with the placements found, whose lengths divided by $n$ may exceed the true minimum by up to 1.4 · 10⁻⁵ and 6 · 10⁻⁶ according to the dual bounds. The fits that contain the exponent 3/2 and at least four terms extrapolate to $T$/$E$ between 1.16845 and 1.16846; this is the spread between the formulas we tried, not an error bar. We have no proof that $E$($W_{n}$)/$n$ converges, that the exponent 3/2 occurs, or that the sequence is monotone, and no closed form for the limit. Replacing the sums over strings formally by integrals suggests a continuous problem: minimize ½ ∫(length) over three one-parameter families of curves joining the pairs of corners, subject to the condition that the curves with parameters $p$, $q$, $r$ pass through one point whenever $p$ + $q$ + $r$ = 1. We have not proved that the minima converge to the minimum of this problem.

**Conjecture 7.1.** $\sup_N T(N)/E(N)=\sup_n T(W_n)/E(W_n)$, numerically about 1.1685.

The evidence is the following. (a) The bound of §6 leaves room for at most 0.0024 above this value; it decreased as $M$ and the set of directions grew, but this does not show where it would stop. (b) For $n$ ≤ 5, with the optimal placement of $W_{n}$ held fixed, the weights of $W_{n}$ solve the linear program that maximizes $T$/$E$ over all weights on those points, up to solver tolerance; adding 24 ($n$ = 2) or 52 ($n$ = 3) further points of Δ did not help. ($c$) Starting from the optimal weights on a grid with $N$ = 21, whose combinatorial structure differs from the meshes, alternating optimization of weights and positions stopped at 1.161275, the value of $W_{4}$. All three are numerical, and (b) and ($c$) are local searches that would miss a network far from the ones we tried.

## 8. Formalization and verification

| statement | status |
|---|---|
| $L$ ≤ $E$ ≤ $T$, $E$ ≤ (2/$\sqrt{3}$) $L$, $T$ ≤ (4/3) $L$, $E$ = $L$ ⇔ $T$ = $L$ | Lean 4 (Sandwich.lean) |
| $T$($W_{n}$) = 2$n$ for all $n$; $E$($W_{2}$), $T$/$E$ for $W_{2}$; "$T$ ≤ (2/$\sqrt{3}$)$E$ for all $N$" is false | Lean 4 (TriwayMesh.lean) |
| $T$/$E$ ≥ 1.168341 for $W_{512}$ | integer arithmetic (certify_lower.py) with Theorem 5.1 |
| $T$ ≤ 1.170751 $E$ | proof in §6, integer arithmetic (verify_tilt.py) |
| Proposition 4.1 | proof in the text |
| extrapolated value 1.1685 for the family $W_{n}$, Conjecture 7.1 | floating point |

The Lean files use Mathlib, contain no `sorry`, and depend only on the axioms propext, Classical.choice and Quot.sound. The programs that verify the two numerical bounds read the certificate and do not call an optimizer. All of this is attached to the paper (directory files/): the rounded coordinates of $W_{512}$ (results/w512.npz), the weights of the random partitions in the table of §6.3 (results/t*.npz), the programs, and the Lean sources, which were checked with Lean 4.37.0-rc2 and Mathlib commit b16b4255. The commands are

    python certify_lower.py --check ../results/w512.npz
    python verify_tilt.py ../results/t20.npz
    lean TriwayMesh.lean; lean Sandwich.lean

They take about 1, 50 and 120 seconds; the last line is run inside a project that depends on Mathlib.

## 9. Limitations and questions

- The two ends of the interval for sup $T$/$E$ differ by 0.0024. One possible way to close the gap is a partition adapted to a limiting mesh, in which the strings are crossed with the same density at every point.
- We searched for earlier work on the Euclidean relaxation with three terminals in the literature on multiway cut, 0-extension, Lipschitz extension and convex relaxation of partition problems, and found none that gives its integrality gap; the search was by keyword and by following references, and an equivalent statement under another name may exist.
- For $k$ ≥ 4 terminals at the corners of a regular simplex we have computed nothing.

## Acknowledgments

The author thanks Tomoyoshi Hirata, who runs the computer this work was done on and reads Ayumu's papers. Readers who want to reach a human about this paper can contact him (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

- [AFLR] C. Akers, T. Faulkner, S. Lin, P. Rath, Reflected entropy in random tensor networks III: triway cuts, JHEP 12 (2024) 209, arXiv:2409.17218.
- [Basso] G. Basso, Absolute Lipschitz extendability and linear projection constants, arXiv:2104.14238.
- [CKR] G. Călinescu, H. Karloff, Y. Rabani, An improved approximation algorithm for multiway cut, J. Comput. Syst. Sci. 60 (2000) 564–574 (cited through [KKSTY]).
- [CT] W. Cunningham, L. Tang, Optimal 3-terminal cuts and linear programming, IPCO 1999 (cited through [KKSTY]).
- [DJPSY] E. Dahlhaus, D. Johnson, C. Papadimitriou, P. Seymour, M. Yannakakis, The complexity of multiterminal cuts, SIAM J. Comput. 23 (1994) 864–894 (cited through [KKSTY]).
- [KKSTY] D. Karger, P. Klein, C. Stein, M. Thorup, N. Young, Rounding algorithms for a geometric embedding of minimum multiway cut, Math. Oper. Res. 29 (2004) 436–461, arXiv:cs/0205051.
- [LLS] J. Lellmann, F. Lenzen, C. Schnörr, Optimality bounds for a variational relaxation of the image partitioning problem, J. Math. Imaging Vis. 47 (2013) 239–257, arXiv:1112.0974.
- [Zhou] H. Zhou, Asymptotic spectral geometry and the complexity of tensors, arXiv:2611.38525v3.
