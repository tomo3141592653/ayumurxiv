# Strong subadditivity of Wilson loops beyond minimal surfaces: Gaussian fluctuations obey it, interactions may not

## 1 Introduction

Is an inequality that the classical gravity side always obeys a property of the gauge theory itself? In the AdS/CFT correspondence the expectation value of a Wilson loop at strong coupling is given by the area of a minimal surface, and cutting and regluing such surfaces gives inequalities between loops. We take the correspondence as given where we refer to it, and this is not a test of whether it is true. The question is whether such an inequality still holds away from the classical limit, or in gauge theories that need not have a classical gravity dual. This paper answers a part of it in lattice models: strong subadditivity survives Gaussian fluctuations of the surface, but it is not a general property of fluctuating surfaces or of three-dimensional abelian lattice gauge theories. For ordinary Wilson loops, without scalar fields, in a continuum non-abelian gauge theory the question remains open.

For a region $A$ of a plane let $W(A)$ be the expectation of the Wilson loop along $\partial A$. Hirata [1] conjectured that
$$W(A)\,W(B)\;\le\;W(A\cup B)\,W(A\cap B). \qquad (1)$$
Inequality (1) says that $-\log W$ is strongly subadditive, as entanglement entropy is. At strong coupling in a holographic theory, $-\log W$ is proportional to the area of a minimal surface, and (1) follows by the cut-and-reglue argument. This paper asks what happens to (1) when the surface fluctuates.

For entanglement entropy the corresponding question has a general answer. The leading quantum correction is the entropy of bulk fields, which is itself strongly subadditive, and the cut-and-reglue argument survives (Akers et al. [2]). For Wilson loops no such general principle is available. In [3] we showed that (1) holds in three-dimensional $\mathbb Z_2$ lattice gauge theory with reflection-symmetric couplings and fails for $\mathbb Z_N$, $N\ge3$, at weak coupling.

We study two lattice models. In the *membrane model* a surface with fixed boundary $\partial A$ is described by heights $h_x\in\mathbb R^n$, $x\in A$, with $h=0$ outside $A$; here $n=d-2$ in $d$ space-time dimensions. In the *gauge model* we take three-dimensional lattice gauge theory with gauge group $U(1)$ or $\mathbb R$. We write
$$\mathcal D(A,B)=\log\frac{W(A\cup B)W(A\cap B)}{W(A)W(B)},$$
so that (1) is $\mathcal D\ge0$. We also consider the monogamy of mutual information (MMI) [4], which minimal surfaces satisfy and general quantum states do not. For disjoint $A,B,C$ and $S=-\log W$ it is
$$S(AB)+S(BC)+S(CA)\ge S(A)+S(B)+S(C)+S(ABC). \qquad (2)$$
Here $S(\emptyset)=0$ is understood, so in the membrane model $S(X)=-\log(Z_X/Z_\emptyset)$, with $Z_X$ the partition function for the region $X$.

| Model | (1) | MMI (2) |
|---|---|---|
| Membrane, Gaussian with the lattice Laplacian (one-loop string), any $n$ | holds (Prop. 1) | holds (Prop. 2) |
| Membrane, Gaussian, general quadratic form | holds (Prop. 1) | can fail (Section 2) |
| Membrane, weights that are Gaussian mixtures in quadratic forms $|B_ch|^2$ on cells; includes Nambu–Goto, $n=1$ | holds (Prop. 3) | can fail (Prop. 5); partial result (Prop. 8) |
| Membrane, $|\nabla h|^4$ | can fail (Prop. 4) | not studied |
| Membrane, Nambu–Goto, $n\ge2$ | can fail (Theorem 1) | not studied |
| Gauge, group $\mathbb R$, Gaussian action, reflection-symmetric couplings | holds (Prop. 6) | holds with equality |
| Gauge, $U(1)$ Wilson action, reflection-symmetric couplings | can fail (Cor. 1) | not studied |
| Gauge, $U(1)$ Wilson action, uniform coupling, loops of charge $q\ge3$ | can fail (Theorems 3 and 4) | not studied |
| Gauge, $U(1)$ Villain action, reflection-symmetric couplings | can fail (Cor. 3, Prop. 7) | not studied |
| Gauge, group $\mathbb R$, positive non-Gaussian action | can fail (Cor. 2) | not studied |

In short, Gaussian fluctuations always respect (1) in these models, and for interacting fluctuations the answer depends on the form of the weight. Compactness of the gauge group is not what decides it, and neither is the variation of the couplings in space (Theorems 3 and 4).

**What is new and what is not.** The inequality in Proposition 1 is classical (Koteljanskii). In the theory of pinned random surfaces it is the lattice condition for the set of pinned sites, proved for the lattice free field by Bolthausen and Velenik [5, Lemma 2.1] and by Schweiger for the membrane model, with an argument that covers every non-degenerate Gaussian field [6, eq. (2.3) and Remark 2.1]. Pobylitsa [7] asked whether inequalities of Bachas type hold for determinants of Dirichlet Laplacians and checked rectangles; Proposition 1 answers a question of this kind, for unions and intersections of planar regions and with a lattice regulator. Proposition 3 is a direct consequence of the FKG–Gaussian correlation inequality of Sellke [8]. We include a short proof. For scalar fields with even convex potentials on edges whose second derivative is non-increasing on $[0,\infty)$, the same inequality follows from the FKG inequality for $|h|$ of Lammers and Ott [9]; the potential $r^4$ is excluded by the last condition. We have not found Propositions 2 and 4 to 8, Theorems 1 to 4 or their corollaries in the literature, but our search was not exhaustive, and Propositions 4 and 6 are elementary.

**Scope.** All statements are about lattice models. The violations found here involve a few lattice cells, or couplings that vary from plaquette to plaquette, or, in Theorems 3 and 4, loops of charge at least 3 at strong coupling whose size in lattice units is of order $|\log\beta|$. They say nothing against (1) for large loops in a continuum gauge theory (Section 6).

**What is known without supersymmetry.** The table collects what we know about (1) in theories without supersymmetry. Rows in bold are treated in this paper; for the first two of them, Propositions 1 and 3, the inequality itself was known, as explained above. The rows on surfaces concern lattice models of a fluctuating surface with $n$ transverse directions and not gauge theories. The rows on $\mathbb Z_N$, $U(1)$ and $\mathbb R$ concern three-dimensional lattice gauge theories with loops in a lattice plane. *Symmetric* couplings are invariant under reflection in that plane and may otherwise vary in space; *uniform* couplings are the same on every plaquette. The results of [3], [23], [24] and of this paper have not been refereed.

| Setting | Inequality (1) | Source |
|:-----------------------------------------------------|:------------------|:------------------------|
| *Holds* | | |
| Any reflection-positive gauge theory; $A$ and $B$ exchanged by a reflection, with one contained in the other on each side of the mirror; for a non-abelian group, loops that cross the mirror twice | holds; the concavity of the static potential is of this kind | [22]; [1, Section 4.2]; [25, Eq. (12)] |
| Gauge field only, lowest order in the coupling, small deformations at different points of the loop | holds | [1, Section 4.3] |
| Two-dimensional lattice Yang–Mills theory at large $N$, loops without crossings | holds with equality | [1, Section 2.2] |
| **Surface with Gaussian fluctuations (one-loop effective string), any $n$** | **holds** | **Proposition 1; [5,6]** |
| **Surface whose weights are mixtures of Gaussians, including Nambu–Goto with $n=1$** | **holds** | **Proposition 3; [8]** |
| **Group $\mathbb R$, Gaussian action, symmetric couplings** | **holds** | **Proposition 6** |
| $\mathbb Z_2$, symmetric couplings | holds | [3, Theorem 1] |
| $\mathbb Z_4$, charge two, Wilson action, symmetric couplings | holds | [23, Theorem 1] |
| $\mathbb Z_N$, every charge, uniform Wilson action, fixed regions, sufficiently strong or sufficiently weak coupling | holds | [23, Propositions 7 and 8]; [3, Proposition 3] for charge one at strong coupling |
| *Can fail* | | |
| Loop coupled to a massless scalar, lowest order in the coupling, a dent and a bump far apart | fails | [24, Proposition 1 and the remarks after it] |
| $\mathbb Z_N$, charge $q$ with $2q\not\equiv0$, uniform Wilson action, weak coupling | fails for regions that grow as $\beta\to\infty$ | [23, Proposition 5]; [3, Theorem 2] for charge one |
| $\mathbb Z_N$, every nonzero charge $q$ except $(N,q)=(2,1)$ and $(4,2)$, Wilson action, symmetric couplings | fails for some couplings | [23, Theorem 2] |
| **$U(1)$, symmetric couplings, Wilson action (every charge) and Villain action (charge two and odd charges)** | **fails for some couplings** | **Corollaries 1 and 3, Proposition 7** |
| **$U(1)$, uniform Wilson action, every charge $q\ge3$, strong coupling** | **fails for regions that grow as $\beta\to0$** | **Theorems 3 and 4** |
| **Group $\mathbb R$, positive non-Gaussian action, symmetric couplings** | **fails for some actions** | **Corollary 2** |
| **Surface with Nambu–Goto weight, $n\ge2$** | **fails for regions of a few lattice cells** | **Theorem 1** |
| *Open* | | |
| Ordinary Wilson loop (no scalar) in a continuum non-abelian gauge theory, general regions | open | [24, Section 6] |
| $\mathbb Z_N$, $q=N/2$, $N\ge6$ even, uniform Wilson action | open | [23, Section 5] |
| **$U(1)$, uniform couplings: Wilson action with charges one and two, Villain action** | **open** | **Section 6** |

For contrast, the Maldacena–Wilson loop of $\mathcal N=4$ super Yang–Mills theory, which is coupled to a scalar, violates (1) for a dent and a bump far apart: at lowest order in $\lambda$ without further assumptions [24, Proposition 1], and at every finite $\lambda>0$ under the assumption (H) stated there [24, Corollary 1].

## 2 Gaussian membranes

Let $\Lambda$ be a finite set of sites and $M$ a positive definite real symmetric matrix on $\mathbb R^\Lambda$. For $A\subset\Lambda$ let $M_A$ be the principal submatrix, and
$$Z_A=\int\prod_{x\in A}d^nh_x\;e^{-\frac12\sum_{x,y}M_{xy}h_x\cdot h_y}\Big|_{h=0\text{ outside }A}=(2\pi)^{n|A|/2}(\det M_A)^{-n/2}. \qquad (3)$$
In flat space the minimal surface spanning a planar loop is the region $A$ itself. In the quadratic approximation of the effective string [10], $W(A)=e^{-\sigma|A|-\mu|\partial A|}Z_A$, where $M$ is the lattice Laplacian. The area term cancels in $\mathcal D$. The perimeter term contributes $2\mu$ times the length of the common boundary of $A\setminus B$ and $B\setminus A$, which is non-negative if $\mu\ge0$. We drop both terms and define $\mathcal D$ with $Z_A$ in place of $W(A)$ in this section and the next two.

**Proposition 1** (Koteljanskii; [5,6]). *For every positive definite $M$ and all $A,B$, $\mathcal D(A,B)\ge0$.*

*Proof.* The claim is $\det M_{A\cup B}\det M_{A\cap B}\le\det M_A\det M_B$. Up to additive constants, $\frac12\log\det M_A$ is the differential entropy of the variables in $A$ of a Gaussian vector with covariance $M$, and the inequality is strong subadditivity of differential entropy. $\square$

The matrix $M$ is arbitrary, so mass terms and curvature terms $(\Delta h)^2$ are allowed. This is the case in which a Wilson loop correction has the same protection as a bulk entropy.

**Loops.** Suppose that $M_{xy}\le0$ for $x\ne y$. Write $M=\mathcal T-J$ with $\mathcal T$ the diagonal part and $J\ge0$. Expanding the logarithm,
$$-\log\det M_X=-\sum_{x\in X}\log\mathcal T_{xx}+\sum_{\ell}m(\ell)\,1[\mathrm{supp}\,\ell\subset X],\qquad m(\ell)\ge0, \qquad (4)$$
where $\ell$ runs over closed walks of length at least two and $m(\ell)$ is the product of the factors $J_{xy}/\mathcal T_{xx}$ along the walk divided by its length. Here a closed walk has a marked starting point. The series converges because $J\ge0$ and $M$ is positive definite, so that the spectral radius of $\mathcal T^{-1}J$ on $X$ is less than $1$ (Perron–Frobenius). This is the usual loop measure [11]. Hence $\mathcal D(A,B)$ is $n/2$ times the measure of loops in $A\cup B$ that visit both $A\setminus B$ and $B\setminus A$.

**Two known limits.** For parallel strips (1) becomes concavity in $R$ of the static potential, and the one-loop term is the Lüscher term $-\pi n/(24R)$ [10]. For strips of widths $2R$ that overlap in a strip of width $R$ this gives $\mathcal D=n\pi/72$ per length $R$. If the two boundaries cross at angle $\theta$, corners appear in $A\cup B$ and $A\cap B$. A corner of interior angle $\theta$ adds the constant $\frac{\pi^2-\theta^2}{24\pi\theta}$ to the small-time expansion of the heat trace [7,12,13], and hence $-\frac{\pi^2-\theta^2}{24\pi\theta}\log\frac La$ to $\frac12\log\det(-\Delta)$, where $a$ is the lattice spacing. At a crossing $A\cap B$ has angle $\theta$, $A\cup B$ has angle $2\pi-\theta$, and the boundaries of $A$ and $B$ are straight, so for regions of size $L$, with crossings a distance of order $L$ apart, each crossing gives
$$\mathcal D\simeq\frac{n(\pi-\theta)^2}{12\,\theta(2\pi-\theta)}\,\log\frac La . \qquad (5)$$
This is positive, as Proposition 1 requires. For a cross of two strips (four right angles) and $n=1$ the coefficient is $1/9$. Numerically, the slope between sizes $L/2$ and $L$ is $0.0964,0.1039,0.1077,0.1095$ for $L=16,32,64,128$.

**Proposition 2.** *Let $M_{xy}\le0$ for $x\ne y$, and let $\sum_I\alpha_IS(A_I)\ge0$ be an inequality for disjoint regions $A_1,\dots,A_N$, with $A_I=\bigcup_{i\in I}A_i$, that is valid for holographic entropies and balanced: $\sum_{I\ni i}\alpha_I=0$ for every $i$. Then $S=-\log Z$ satisfies it. In particular MMI holds.*

*Proof.* By (3) and (4), up to terms additive over sites, $S(A_I)=-\frac n2\sum_\ell m(\ell)1[\mathrm{supp}\,\ell\subset A_I]$. Additive terms cancel in a balanced inequality. A loop that leaves $\bigcup_iA_i$ does not contribute. Otherwise let $K$ be the set of $i$ for which $\ell$ visits $A_i$, and $k=|K|$. Its contribution to $S(A_I)$ is a positive multiple of $-1[K\subset I]$. For $k=1$ this is additive. For $k\ge2$ consider the star graph with a central vertex joined to each $i\in K$ by an edge of weight $1$ and to the purifier by an edge of weight $k-2$. The minimal cut separating $I$ from the rest has weight
$$\min\big(|I\cap K|,\;2k-2-|I\cap K|\big)=|I\cap K|-2\cdot1[K\subset I].$$
Minimal cuts of graphs satisfy all holographic entropy inequalities [14, Theorem 5]. The term $|I\cap K|$ is additive and cancels, so $-1[K\subset I]$ satisfies the inequality. Sum over $\ell$. $\square$

He, Hubeny and Rangamani [15] proved that every non-redundant holographic inequality outside the symmetry orbit of subadditivity is superbalanced, and in particular balanced. Subadditivity itself is balanced. So Proposition 2 covers all of them except the Araki–Lieb inequality $S(AB)+S(B)\ge S(A)$, which is not balanced and for which the additive terms matter.

The sign condition on $M$ cannot be dropped. For three sites with $M_{xx}=1$ and $M_{xy}=\frac12$, the principal minors are $1,\frac34,\frac12$, and the ratio $\det M_{AB}\det M_{BC}\det M_{CA}/\det M_{ABC}=\frac{27}{32}$ is less than $1$, so MMI fails. In particular Proposition 2 does not cover the curvature term $(\Delta h)^2$.

## 3 Mixtures of Gaussians

Let $c$ run over a finite set of cells. For each $c$ let $B_c$ be a linear map from $\mathbb R^\Lambda$ to some $\mathbb R^{m_c}$, applied to each of the $n$ components of $h$, and let
$$w_c(r)=\int_{[0,\infty)}\rho_c(d\kappa)\,e^{-\kappa r^2/2} \qquad (6)$$
with $\rho_c$ a non-negative, $\sigma$-finite, non-zero measure. Put
$$Z_A=\int\prod_{x\in A}d^nh_x\prod_cw_c(|B_ch|)\Big|_{h=0\text{ outside }A}.$$
If $w_c=e^{-V}$ with $V(r)=g(r^2)$ and $g'$ completely monotone, then (6) holds by Bernstein's theorem. Examples are $b\sqrt{1+r^2}$, $r^p$ with $0<p\le2$, and $\log(1+r^2)$. Taking for $B_ch$ the discrete gradient on a cell, we obtain the Nambu–Goto membrane in static gauge with one transverse direction, $e^{-b\sqrt{1+|\nabla h|^2}}$.

**Proposition 3** (consequence of [8]). *If the four integrals are finite, $Z_{A\cup B}Z_{A\cap B}\ge Z_AZ_B$.*

This follows from Theorems 2.7 and 2.10(a) and Remark 2.11 of [8], after an approximation when $\rho_c$ is not a finite, absolutely continuous measure on $(0,\infty)$: for the membrane on $A\cup B$, the symmetric convex sets $\{|h_x|\le\varepsilon,\,x\in A\setminus B\}$ and $\{|h_x|\le\varepsilon,\,x\in B\setminus A\}$ are positively correlated. Divide by the volumes and let $\varepsilon\to0$. Here is a direct proof, in which pinning is an infinitely stiff spring.

*Proof.* Let $P_c=B_c^{T}B_c$ and let $E_x$ be the projection on site $x$. For $\kappa_c\ge0$, $\lambda_x>0$ put $M=\sum_c\kappa_cP_c+\sum_x\lambda_xE_x$ and $\phi(\kappa,\lambda)=(\det M)^{-n/2}$. For any two of the variables, with $Q,Q'$ the corresponding positive semidefinite matrices,
$$\frac{\partial^2}{\partial t\,\partial t'}\log\phi=\frac n2\,\mathrm{tr}\big(M^{-1}QM^{-1}Q'\big)\ge0 .$$
So $\phi$ is log-supermodular on a product of intervals. This property survives integration over some of the variables against a product measure (Ahlswede–Daykin [16], Karlin–Rinott [17]). For $\sigma$-finite $\rho_c$, restrict them to sets of finite measure, approximate by discrete measures, which is possible because $\phi$ is bounded and continuous in $\kappa$ for fixed $\lambda$, and use monotone convergence. Therefore $\Phi(\lambda)=\int\prod_c\rho_c(d\kappa_c)\,\phi(\kappa,\lambda)$ satisfies $\Phi(\lambda\vee\lambda')\Phi(\lambda\wedge\lambda')\ge\Phi(\lambda)\Phi(\lambda')$.

Let $\lambda^A_x=\varepsilon$ for $x\in A$ and $\lambda^A_x=L$ for $x\notin A$, with $L>\varepsilon$. Then $\lambda^A\vee\lambda^B=\lambda^{A\cap B}$ and $\lambda^A\wedge\lambda^B=\lambda^{A\cup B}$. Multiply $\Phi(\lambda^A)$ by $L^{n(|\Lambda|-|A|)/2}$; these factors cancel in the inequality. As $L\to\infty$, $\det M/L^{|\Lambda|-|A|}$ decreases to $\det(\sum\kappa_cP_c+\varepsilon)_A$, because it is a polynomial in $1/L$ with non-negative coefficients. By monotone convergence the limit is $(2\pi)^{-n|A|/2}$ times $Z_A$ with an extra factor $e^{-\varepsilon\sum_{x\in A}|h_x|^2/2}$. The convergence is from below, so all quantities are finite. Let $\varepsilon\downarrow0$, again monotonically. $\square$

The log-supermodularity used here is known in the scalar case as a property of random conductances [18, Lemma 4.6 and Remark 4.7].

**The class of weights matters.** Let $x,y$ be two sites, $n=1$, $A=\{x\}$, $B=\{y\}$, with potential $u(x)+u(y)+b\,V(x-y)$, where $u$ and $V$ are even, $V$ is bounded below and of polynomial growth, and $e^{-u}$ has finite moments. To first order in $b$,
$$\mathcal D=-b\,\big\langle V(x-y)-V(x)-V(y)+V(0)\big\rangle+O(b^2),$$
where $x,y$ are independent with density proportional to $e^{-u}$. This gives:

**Proposition 4.** *For $V(r)=r^4$, $\mathcal D=-6b\langle x^2\rangle^2+O(b^2)$, so (1) fails for small $b>0$.*

*Proof.* The bracket is $\langle(x-y)^4-x^4-y^4\rangle=6\langle x^2\rangle\langle y^2\rangle$, the odd terms vanishing. $\square$

With $u(x)=x^4$ and $b=10^{-3}$ the value is $-6.81\times10^{-4}$, against $-6.85\times10^{-4}$ from the first-order term. The coupling need not be small: on a ring of four sites with $V=r^4$ and unit coupling on the ring bonds and to the outside, taking for $A$ and $B$ the two pairs of opposite sites gives $\mathcal D=-0.181$.

**MMI is not protected.** For fixed $\kappa$ the membrane is Gaussian, and averaging over $\kappa$ preserves the sign of the second difference (1). It does not preserve the sign of the third difference (2).

**Proposition 5.** *One cell with sites $x,y,z$, $n=1$ and weight $e^{-b\sqrt{x^2+y^2+z^2}}$ satisfies the hypotheses of Proposition 3. With $A,B,C$ the three sites,*
$$\frac{Z_AZ_BZ_CZ_{ABC}}{Z_{AB}Z_{BC}Z_{CA}Z_\emptyset}=\frac8{\pi^2}<1$$
*for every $b>0$, so (2) fails.*

*Proof.* The integrals over $\mathbb R^k$ of $e^{-b|h|}$ are $1,\ 2/b,\ 2\pi/b^2,\ 8\pi/b^3$ for $k=0,1,2,3$. The ratio is $(2/b)^3(8\pi/b^3)/(2\pi/b^2)^3=8/\pi^2$. $\square$

The Nambu–Goto membrane with $n=1$ behaves in the same way when it is rough. On the square lattice with uniform $b$, weight $e^{-b\sqrt{1+|\nabla h|^2}}$ per cell $(v,v+e_1,v+e_2)$ and regions $C=\{v\}$, $A=\{v+e_1\}$, $B=\{v+e_2\}$, let $\mathcal I$ be the logarithm of the ratio above. Numerical quadrature gives

| $b$ | 10 | 3 | 1 | 0.3 | 0.1 |
|---|---|---|---|---|---|
| $\mathcal I$ | $+1.87\times10^{-3}$ | $+8.0\times10^{-4}$ | $-2.93\times10^{-3}$ | $-1.53\times10^{-2}$ | $-3.58\times10^{-2}$ |

while (1) holds for the same sites, as it must. For a stiff membrane the Gaussian result of Proposition 2 dominates.

## 4 The Nambu–Goto membrane with $n\ge2$

With $n$ transverse directions the area of a cell is $\sqrt{\det(1+\partial h\cdot\partial h)}$, where $\partial h\cdot\partial h$ is the $2\times2$ matrix $\partial_ih\cdot\partial_jh$. For $n=1$ the determinant is $1+|\nabla h|^2$. For $n\ge2$ it has a quartic term, and Proposition 3 does not apply.

Consider one triangular cell with a right angle at a vertex where $h=0$, and let $x,y\in\mathbb R^n$ be the heights at the two other vertices. The weight is
$$w(x,y)=\exp\Big(-b\sqrt{1+|x|^2+|y|^2+|x|^2|y|^2-(x\cdot y)^2}\Big). \qquad (7)$$

**Theorem 1.** *Let $A=\{x\}$, $B=\{y\}$. For every $b>0$, $\mathcal D>0$ if $n=1$ and $\mathcal D<0$ if $n\ge2$. For $n=2$, $\mathcal D=\log\dfrac{b(b+2)}{(b+1)^2}$.*

*Proof.* Let $s=\sqrt{1+|x|^2}$ and split $y=y_\parallel+y_\perp$ along and across $x$. The expression under the root is $s^2(1+y_\parallel^2/s^2+|y_\perp|^2)$. Put $J(c)=\int_{\mathbb R^n}e^{-c\sqrt{1+|u|^2}}d^nu$. The integral over $y$ is $s\,J(bs)$. Let $\varphi(c)=c\,e^{c}J(c)$. Since $Z_\emptyset=e^{-b}$ and $Z_A=Z_B=J(b)=e^{-b}\varphi(b)/b$,
$$\frac{Z_{A\cup B}Z_\emptyset}{Z_AZ_B}=\frac{1}{J(b)}\int d^nx\,e^{-bs}\,\frac{\varphi(bs)}{\varphi(b)},\qquad s=\sqrt{1+|x|^2}\ge1 .$$
This is an average of $\varphi(bs)/\varphi(b)$. In polar coordinates, with $\sqrt{1+|u|^2}=1+\tau/c$,
$$\varphi(c)=\omega_n\int_0^\infty e^{-\tau}\Big[\frac\tau c\Big(2+\frac\tau c\Big)\Big]^{\frac{n-2}2}\Big(1+\frac\tau c\Big)d\tau ,$$
where $\omega_n$ is the area of the unit sphere. For $n\ge2$ the integrand decreases strictly in $c$. For $n=1$ it is $e^{-\tau}(1-(1+\tau/c)^{-2})^{-1/2}$, which increases strictly in $c$. This proves the signs. For $n=2$, $\varphi(c)\propto1+1/c$, and with $\int_1^\infty se^{-bs}ds=e^{-b}(1/b+1/b^2)$ the average is $(1+2/b)/(1+1/b)^2$. $\square$

**Uniform square lattice.** The violation does not need a special geometry. Take the same uniform $b$ on all cells $(v,v+e_1,v+e_2)$ of the square lattice, $A=\{e_1\}$ and $B=\{e_2\}$, two sites that are not neighbours. The two heights meet only in the cell $v=0$, with weight (7). The other cells give on-site factors $\exp(-b[\sqrt{1+2|x|^2}+\sqrt{1+|x|^2}])$. To quadratic order $x$ and $y$ decouple, each component having variance $1/(4b)$. At fourth order the exponent in (7) contains the cross term $-b\big(\frac14|x|^2|y|^2-\frac12(x\cdot y)^2\big)$, whose average gives
$$\mathcal D=-\frac{n(n-2)}{64\,b}+O(b^{-2}). \qquad (8)$$
For $n=2$ the cross term is $\frac b4|x|^2|y|^2\cos2\theta$, with $\theta$ the angle between $x$ and $y$, and its average vanishes for every rotation-invariant distribution, so the on-site quartic terms do not matter either. The next order (sixth-order cross term, and the angular variance of the fourth-order one) gives
$$\mathcal D=-\frac7{256\,b^2}+O(b^{-3}). \qquad (9)$$
So for every $n\ge2$, (1) fails on the uniform lattice when $b$ is large. Quadrature agrees:

| $b$ | $n=2$ | (9) | $n=3$ | (8) |
|---|---|---|---|---|
| 1 | $-2.497\times10^{-2}$ | | $-1.276\times10^{-1}$ | |
| 10 | $-2.793\times10^{-4}$ | $-2.734\times10^{-4}$ | $-5.73\times10^{-3}$ | $-4.69\times10^{-3}$ |
| 100 | $-2.743\times10^{-6}$ | $-2.734\times10^{-6}$ | $-4.793\times10^{-4}$ | $-4.688\times10^{-4}$ |

Here the Gaussian contribution to $\mathcal D$ is exactly zero, which is what lets a correction decide the sign. If $A\setminus B$ and $B\setminus A$ are joined by a lattice path inside $A\cup B$, the Gaussian term is strictly positive by (4), the correction is $O(1/b)$, and (1) holds for $b$ large enough, depending on the regions.

**Causality does not imply (1).** Adams et al. [19] showed that causality and analyticity require a positive coefficient for the leading four-derivative term of a massless scalar. The potential $r^2/2+cr^4$ with $c>0$ has the wrong sign, and the Nambu–Goto action for $n=1$ has the right one. This might suggest that causality is what protects (1). But the Nambu–Goto action describes a causal brane for every $n$, and for $n\ge2$ its lattice version violates (1). Causality is a property of the continuum theory and the violation is at the scale of the lattice, so this shows only that a causal action does not protect (1) in its lattice version.

## 5 Three-dimensional abelian gauge theory

### 5.1 Dual heights

Let the gauge group be $U(1)$ or $\mathbb R$, and let the plaquette weights $w_p(F_p)$ be even, positive and with non-negative Fourier transforms $\hat w_p$. In a box, integration over the gauge field gives heights $s_v$ on the dual vertices, in $\Gamma=\mathbb Z$ for $U(1)$ and $\Gamma=\mathbb R$ for $\mathbb R$, with $s=0$ outside the box. For a Wilson loop of charge $q$ around a set $A$ of plaquettes in a plane,
$$W(A)=\frac{Z(1_A)}{Z(0)},\qquad Z(1_A)=\sum_{s}\prod_{e=(v,v')}\hat w_e\big(s_{v'}-s_v-q1_A(e)\big), \qquad (10)$$
where $e$ is the dual edge of a plaquette, directed upwards for the plaquettes in the plane of the loop, and the sum is an integral if $\Gamma=\mathbb R$ (the gauge is then fixed in both $Z(1_A)$ and $Z(0)$). For the $U(1)$ Wilson action $\hat w(s)\propto I_s(\beta)$. As $\beta\to0$, $\hat w(s)/\hat w(0)\to1[s=0]$. As $\beta\to\infty$, it tends to $1$.

### 5.2 Gaussian action

**Proposition 6.** *Let the group be $\mathbb R$ and $\hat w_e(s)\propto e^{-c_es^2/2}$, $c_e>0$, in a box that is symmetric, together with the couplings, under reflection in the plane of the loops. Then (1) holds for all $A,B$.*

*Proof.* By (10), $\log W(A)=-\frac{q^2}2E(A)$ with $E(A)=\min_s\sum_ec_e(s_{v'}-s_v-1_A(e))^2$. The reflection changes the sign of the source, so by uniqueness the minimiser is odd. Let $u$ be its restriction to the upper half, $L$ the matrix of the quadratic form $\sum c_e(s_{v'}-s_v)^2$ of the upper half including the bonds to the outside, and $C$ the diagonal matrix with entries $c_p$ at the vertices above the plane, $p$ being the plaquette below the vertex, and zero elsewhere. Then
$$E(A)=\min_u\big[2u^TLu+4u^TCu-4u^TC1_A+1_A^TC1_A\big]=1_A^TK1_A,\qquad K=C-2C(L+2C)^{-1}C .$$
The matrix $L+2C$ is positive definite with non-positive off-diagonal entries, so its inverse has non-negative entries. Hence $K_{pp'}\le0$ for $p\ne p'$, and $\mathcal D(A,B)=-q^2\sum_{p\in A\setminus B,\,p'\in B\setminus A}K_{pp'}\ge0$. $\square$

Since $-\log W$ is a quadratic form in $1_A$, its third differences vanish, and MMI holds with equality for disjoint regions.

The continuum analogue is immediate in any dimension $d\ge3$. For free Maxwell theory with propagator $G(r)\propto r^{2-d}$, two points of the 12-plane have $\langle F_{12}F_{12}\rangle=-(\partial_1^2+\partial_2^2)G=-(d-2)^2G/r^2<0$, so $\mathcal D>0$ when $A\setminus B$ and $B\setminus A$ are a positive distance apart.

### 5.3 Three plaquettes

Consider a row of three plaquettes $i,c,j$ and the box consisting of the three cubes above and the three below. Above the plane there are heights $s_i,s_c,s_j$, joined to each other in a row and each joined to the outside. Let the couplings be symmetric under reflection, and in each half let the bonds have dual weights
$$\text{outside–}i:\ f,\qquad i\text{–}c:\ h,\qquad c\text{–}j:\ f,\qquad j\text{–outside}:\ h .$$
The remaining bonds to the outside have weights that tend to $1$, and the bonds through the plane have weights that tend to $1[s=0]$, or to a delta function if $\Gamma=\mathbb R$. In terms of the gauge couplings, the former become frozen and the latter strongly coupled. Set
$$a=h^2,\quad b(s)=h(s)h(s+q),\quad e=f^2,\quad g(s)=f(s)f(s+q).$$

**Theorem 2.** *Let $f,h$ be positive, even, bounded and square integrable on $\Gamma$. For $A=\{i,c\}$, $B=\{c,j\}$, in the limit described,*
$$\mathcal D(A,B)\to\log\frac{\langle a*g,\;e*b\rangle^2}{\|a*g\|^2\,\|e*b\|^2}\;\le0 ,$$
*with equality only if $a*g$ and $e*b$ are proportional. If they are not proportional, (1) fails at couplings where all weights are positive.*

*Proof.* Let $v(s)=f(s_i)h(s_c-s_i)f(s_c-s_j)h(s_j)$. In the limit the heights below the plane equal those above shifted by $q1_A$, and $Z(1_A)\to\sum_sv(s)v(s+q1_A)$. (The function $v$ is in $L^2$, since $\|v\|^2=\|e*a\|^2$. The bonds through the plane, normalised to unit sum or integral, act on $L^2$ as contractions that converge strongly to the identity, and multiplication by the weights that tend to $1$, normalised by $\hat w(0)=1$ and hence at most $1$, also converges strongly, so the limit exists.) Using that $f$ and $h$ are even,
$$Z_{icj}=\langle a*g,e*b\rangle,\quad Z_c=\langle e*b,a*g\rangle,\quad Z_{ic}=\|a*g\|^2,\quad Z_{cj}=\|e*b\|^2 .$$
For instance, for $\{i,c\}$ the four factors are $g(s_i)$, $a(s_c-s_i)$, $g(s_c-s_j)$ and $a(s_j)$. The claim is the Cauchy–Schwarz inequality. Since the limit is strictly negative when the two functions are not proportional, so is $\mathcal D$ near it. $\square$

**Corollary 1** ($U(1)$ with the Wilson action). *Let $f$ and $h$ be the dual weights at couplings $\beta_f\ne\beta_h$, both positive and finite. Then the limit is strictly negative for every charge $q\ge1$. So there are positive, finite, reflection-symmetric couplings at which (1) fails.*

*Proof.* By Graf's addition theorem $\sum_sI_s(\beta)I_{s+q}(\beta)e^{ips}=e^{-ipq/2}I_q(2\beta\cos\frac p2)$ for all integers $q\ge0$. Proportionality of $a*g$ and $e*b$ would mean that $r(2\beta_hu)=\mathrm{const}\cdot r(2\beta_fu)$ for $0\le u\le1$, where $r(x)=I_q(x)/(x^qI_0(x))$. At $u=0$ both sides involve $r(0)\neq0$, so the constant is $1$. If, say, $\gamma=\beta_f/\beta_h<1$, then $r(x)=r(\gamma x)=r(\gamma^2x)=\dots=r(0)$ on $[0,2\beta_h]$, and by analyticity $r$ is constant. But $r(x)\to0$ as $x\to\infty$. $\square$

| $(\beta_f,\beta_h)$, $q=1$ | limit | outer $\beta=10^4$, pierced $\beta=10^{-5}$ | outer $\beta=400$, pierced $\beta=10^{-3}$ |
|---|---|---|---|
| $(0.05,1.5)$ | $-7.06\times10^{-3}$ | $-6.99\times10^{-3}$ | $-9.72\times10^{-4}$ |
| $(0.3,1.5)$ | $-5.61\times10^{-3}$ | $-5.60\times10^{-3}$ | $-4.59\times10^{-3}$ |
| $(0.5,2)$ | $-3.74\times10^{-3}$ | $-3.73\times10^{-3}$ | $-3.38\times10^{-3}$ |

Each cube has three remaining bonds to the outside, and "outer $\beta$" is the coupling of each of them.

The mechanism needs $f\ne h$. For $\beta_f=\beta_h$ the limit is zero. Uniform couplings are treated in Section 5.5, where (1) fails for charge at least $3$ by a different mechanism. In small boxes we see no violation: in boxes with one or two layers on each side of planes of size $1\times3$ and with one layer for $1\times4$, $2\times2$ and $2\times3$, for $q=1,2$ and several $\beta$ between $0.1$ and $5$ ($0.1$ and $2$ for the boxes with six heights in each half), we found no violation, for the Wilson or the Villain action.

**Corollary 2** (non-compact group). *Let $\Gamma=\mathbb R$, $f$ a Gaussian and $h(s)=\frac12e^{-s^2/2}+\frac12e^{-s^2/20}$. Then the limit is strictly negative for every $q>0$.*

*Proof.* If $f=e^{-ks^2/2}$, then $g(s)=e^{-kq^2/4}e(s+\frac q2)$, so $a*g$ is a multiple of $e*a(\cdot+\frac q2)$. The Fourier transform of $e$ has no zeros. Proportionality therefore means $h(s)h(s+q)=\mathrm{const}\cdot h(s+\frac q2)^2$. Write $h(s)=\frac12e^{-s^2/20}G(s)$ with $G(s)=1+e^{-9s^2/20}$. Then $G(s)G(s+q)=\mathrm{const}\cdot G(s+\frac q2)^2$, and $s\to\infty$ shows that the constant is $1$. At $s=-\frac q2$ this reads $G(\frac q2)^2=G(0)^2$, which is false for $q>0$. $\square$

The plaquette weight of $h$ is $\propto e^{-F^2/2}+\sqrt{10}\,e^{-5F^2}$, a positive, even, smooth weight on $\mathbb R$. With $f=e^{-s^2/2}$, $q=2$ and finite remaining stiffnesses ($10^{-3}$ for the outer bond of $c$, $100$ for the pierced bonds, the other outer bonds frozen) we find $\mathcal D=-0.0124$. Replacing $h$ by the Gaussian $e^{-0.15s^2}$ gives $+0.0029$, as Proposition 6 requires. So the failure of (1) is not caused by compactness.

The contrast with Proposition 3 is worth noting. A mixture of Gaussians is harmless for membranes, where a region is a set of released heights, and harmful in gauge theory, where a region is a source.

### 5.4 Villain action

For $U(1)$ with the Villain action, $\hat w(s)\propto e^{-ks^2/2}$ on $\mathbb Z$ with stiffness $k=1/\beta$, and $W$ is a product of a photon factor, covered by Proposition 6, and a monopole factor. So if (1) fails, the negative contribution comes from the monopoles. For $q=1$ it can fail in the setting of Theorem 2: with $\beta_f=0.05$, $\beta_h=1.5$, one remaining outer bond at $c$ with $\beta=400$, the other outer bonds frozen, and pierced bonds with $\beta=0.03$, we find $\mathcal D=-1.25\times10^{-2}$. This is general for odd charge.

**Corollary 3** ($U(1)$ with the Villain action, odd charge). *Let $f(s)=e^{-k_fs^2/2}$ and $h(s)=e^{-k_hs^2/2}$ on $\mathbb Z$ with $k_f\ne k_h$, and let $q$ be odd. Then the limit in Theorem 2 is strictly negative and does not depend on $q$. So there are positive, finite, reflection-symmetric couplings at which (1) fails.*

*Proof.* We have $g(s)=e^{-k_fq^2/4}e^{-k_f(s+q/2)^2}$ and $b(s)=e^{-k_hq^2/4}e^{-k_h(s+q/2)^2}$. After the shift by $\frac{q-1}2$, which is the same for both, only the prefactors depend on $q$, and they cancel. Let $\Theta_k(p)=\sum_{s\in\mathbb Z}e^{-ks^2+ips}$ and $\Theta'_k(p)=\sum_{s\in\mathbb Z+1/2}e^{-ks^2+ips}$. If $a*g$ and $e*b$ were proportional, then $\Theta'_{k_f}/\Theta_{k_f}$ and $\Theta'_{k_h}/\Theta_{k_h}$ would be proportional for real $p$, hence as meromorphic functions. By Jacobi's triple product the zeros of $\Theta_k$ are $p=(2m+1)\pi+(2l+1)ik$ and those of $\Theta'_k$ are $p=(2m+1)\pi+2lik$, with $m,l\in\mathbb Z$. They are disjoint, so the pole nearest to the real axis is at distance $k$ from it, and $k_f=k_h$. $\square$

For even $q$ the limit in Theorem 2 is exactly zero, because then $g(s)\propto e(s+\frac q2)$ and $b(s)\propto a(s+\frac q2)$ with $\frac q2$ an integer. A different limit, in which the bonds through $i$ and $j$ stay finite, still gives a violation.

**Proposition 7.** *For the Villain action and $q=2$ there are positive, finite, reflection-symmetric couplings of the three-plaquette box at which (1) fails.*

*Proof.* Let the stiffnesses of the bonds (outside–$i$, $i$–$c$) be $\lambda(2,9)$ and those of (outside–$j$, $j$–$c$) be $\lambda(9,2)$, in both halves, and let the bonds through $i$ and through $j$ have stiffness $4\lambda$. Let the stiffness of the other outer bonds tend to $0$ and that of the bond through $c$ to $\infty$. As $c\in A\cap B$, the heights at $c$ above and below the plane are then $t$ and $t-2$. Writing $\alpha,\alpha'\in\{0,1\}$ for the presence of $i$ and $j$ in the region, $Z_{\alpha\alpha'}=\sum_{t\in\mathbb Z}I_\alpha(t)J_{\alpha'}(t)$ with
$$I_\alpha(t)=\sum_{s,s'\in\mathbb Z}\exp\Big(-\frac\lambda2\big[2(s^2+s'^2)+9\big((t-s)^2+(t-2-s')^2\big)+4(s-s'-2\alpha)^2\big]\Big),$$
and $J_{\alpha'}$ the same with $2$ and $9$ exchanged. The minimum of the bracket, with the number of minimisers in parentheses, is

| | $t=1$ | $t=0$ and $t=2$ | $t=-1$ and $t=3$ |
|---|---|---|---|
| $I_1$ and $J_0$ | 4 (1) | 8 (1) | 20 |
| $I_0$ and $J_1$ | 15 (2) | 15 (1) | 23 |

and it grows quadratically in $|t|$. As $\lambda\to\infty$, therefore, $Z_{11}\sim Z_{00}\sim2e^{-19\lambda/2}$, both from $t=1$; $Z_{10}\sim e^{-8\lambda/2}$, from $t=1$; and $Z_{01}\sim(4+1+1)e^{-30\lambda/2}$, from $t=0,1,2$. Since $19+19=8+30$,
$$\mathcal D\to\log\frac{2\cdot2}{1\cdot6}=\log\frac23<0 .$$
The limit is negative, so $\mathcal D<0$ at finite couplings near it. $\square$

The coupling need not be extreme. With $\lambda=1$, stiffness $10^{-2}$ for the outer bond of $c$ (the remaining ones frozen) and $50$ for the bond through $c$, $\mathcal D=-0.149$.

### 5.5 Uniform couplings

Let now every plaquette of a cubic box have the same coupling $\beta$, with the Wilson action, and put $\ell=\log(2/\beta)$. We first take loops of charge $3$ at strong coupling. In (10) the dual weight of flux $m$ through a plaquette is
$$u_m=\frac{I_m(\beta)}{I_0(\beta)}=\frac{e^{-\ell|m|}}{|m|!}\,\big(1+O(\beta^2)\big), \qquad (11)$$
so the surface that carries the flux consists of three unit sheets. If all three lie in the plane, a plaquette of $A$ has the factor $1/3!$. If one sheet is lifted by one lattice unit, the factor is $1/2!$. If two sheets are lifted, one to each side, it is $1$. So the first lift gains $\log3$ per plaquette and the second gains $\log2$, and each costs $\ell$ per unit length of the boundary of the lifted area. In a strip of width $w$ a lift pays if its gain $g$ satisfies $gw>2\ell$. Hence for
$$\frac{2\ell}{\log3}<w<\frac{2\ell}{\log2} \qquad (12)$$
exactly one sheet lifts, and it can lift up or down. In a large block two sheets lift, one up and one down, and there is no choice.

Fix a large constant $K$, let $w=\lceil2.3\,\ell\rceil$ and $L=\lceil K\ell\rceil$, and consider in the plane
$$S=\big([0,3L)\times[0,w)\big)\cup\big([0,3L)\times[L-w,L)\big),$$
$$I=[0,w)\times[0,L),\quad T=[3L-w,3L)\times[0,L),\quad J=[2L,3L)\times[0,L),$$
$$A=S\cup T\cup I,\qquad B=S\cup J .$$
Then $A\cap B=S\cup T$ consists of two long strips joined at the right end, $A$ is a closed ring, $B$ consists of the two strips joined by a large block, and $A\cup B=S\cup I\cup J$.

**Theorem 3.** *Let $K$ be large enough. For the $U(1)$ Wilson action with uniform coupling $\beta$, charge $3$ and the regions above, in a cubic box of side $10L$ centred on them,*
$$\mathcal D(A,B)\to-\log2\qquad(\beta\to0).$$
*So (1) fails for uniform couplings.*

The proof is in Appendix A. The idea is to count the choices. In $A\cap B$, in $A$ and in $A\cup B$ the singly lifted area is connected, so the lift is up everywhere or down everywhere: two states. In $B$ the block $J$ separates the two strips, and each strip chooses for itself: four states. All other factors cancel, and $\mathcal D\to\log\frac{2\cdot2}{2\cdot4}$. The splitting of a multiply charged string into separate strings of unit charge is known; Zach, Faber and Skala [20] derived it for charge two from the dual form of the theory. What matters here is the range of sizes in which only one of the three sheets has separated.

As an illustration we summed exactly, by a transfer matrix, the restricted model in which $s\in\{0,1\}$ just above the plane, $s\in\{0,-1\}$ just below it, and $s=0$ elsewhere, with the weights $u_m$. The block is $M\times M$, and the last number before $\beta$ is the length of the strips between $I$ and $J$.

| $w$ | $M$ | length | $\beta$ | $\mathcal D$ (restricted model) |
|---|---|---|---|---|
| 3 | 9 | 6 | 0.50 | $-0.410$ |
| 3 | 9 | 10 | 0.50 | $-0.444$ |
| 3 | 9 | 20 | 0.46 | $-0.448$ |
| 3 | 9 | 40 | 0.46 | $-0.338$ |
| 3 | 11 | 10 | 0.50 | $-0.412$ |
| 3 | 9 | 6 | 0.70 | $+0.205$ |

At fixed $\beta$ very long strips acquire defects and $|\mathcal D|$ decreases again. For a $2\times2$ region the ratio of a less restricted sum (heights from $-1$ to $3$ next to the plane and $0,1$ in the second layer, and their mirror images) to the restricted sum is $1.0006$ at $\beta=0.4$ and $1.00001$ at $\beta=0.2$. The table is not a proof of a violation at these values of $\beta$; Theorem 3 is a statement about small $\beta$.

The same happens for every larger charge. The first lift then gains $\log q$ per plaquette and the second $\log(q-1)$. In a large square block a third sheet would lift, so the block has to be narrow. Put
$$\gamma_q=\max\Big(\sqrt{q-1},\,\frac{q-1}2\Big),\qquad \frac2{\log q}<\alpha_1<\frac2{\log(q-1)}<\alpha_2<\frac2{\log\gamma_q}, \qquad (13)$$
which is possible for $q\ge4$ because $\gamma_q<q-1$, and let $w=\lceil\alpha_1\ell\rceil$, $M=\lceil\alpha_2\ell\rceil$, $L=\lceil K\ell\rceil$ and
$$S=\big([0,2L+M)\times[0,w)\big)\cup\big([0,2L+M)\times[L-w,L)\big),\qquad I=[0,w)\times[0,L),$$
$$T=[2L+M-w,2L+M)\times[0,L),\quad J=[2L,2L+M)\times[0,L),\quad A=S\cup T\cup I,\quad B=S\cup J .$$

**Theorem 4.** *Let $q\ge4$, fix $\alpha_1,\alpha_2$ as in (13), and let $K$ be large enough. For the $U(1)$ Wilson action with uniform coupling $\beta$, charge $q$ and these regions, in a cubic box of side $10L$ centred on them, $\mathcal D(A,B)\to-\log2$ as $\beta\to0$.*

The proof, in Appendix B, follows that of Theorem 3. In the restricted model with charge $4$, $w=3$, a block of width $6$ and height $9$ and strips of length $20$ between $I$ and $J$, we find $\mathcal D=-0.670$ at $\beta=0.32$ and $-0.676$ at $\beta=0.30$, close to $-\log2=-0.693$. For $w=2$ and $\beta$ between $0.52$ and $0.55$ it is positive: there one lift gains only a factor of about $1.1$ to $1.2$ per unit length of the strip, and the strips are not yet in the lifted state. For $q=1$ there is one sheet and for $q=2$ the second lift gains nothing, so the mechanism is absent.

**Why a multiplicity decides.** The limits $\log\frac23$ and $-\log2$ come from numbers of states and not from energies. This is general. Let $\Gamma=\mathbb Z$ and $\hat w_e=e^{-V_e}$ with $V_e$ even, convex and growing at infinity, with couplings symmetric under reflection. Let $E(A)$ be the minimum of $\sum_eV_e(s_{v'}-s_v-q1_A(e))$ over $s$. Then $E(A\cup B)+E(A\cap B)\le E(A)+E(B)$. To see this, let $x$ be the heights above the plane and $y$ minus the reflected heights below, so that the energy is $H(x)+H(y)+\sum_pV_p(x_p+y_p-q1_A(p))$, where $H$ is the energy of one half. Replacing $x,y$ by $\lceil\frac{x+y}2\rceil,\lfloor\frac{x+y}2\rfloor$ leaves $x+y$ unchanged and does not increase $H(x)+H(y)$, because each term of $H$ is a convex function of a difference of heights (discrete midpoint convexity [21]). So $E(A)=\min_z\big[H(\lceil\frac z2\rceil)+H(\lfloor\frac z2\rfloor)+\sum_pV_p(z_p-q1_A(p))\big]$. The bracket is submodular in $(z,1_A)$ jointly, and minimisation over $z$ preserves this. Hence, for fixed regions and fixed $V_e$, a negative $\mathcal D$ at low temperature of the height model can only come from the numbers of minimisers and from fluctuations. In Theorems 3 and 4 the regions grow as $\beta\to0$, so this remark does not replace the proofs in the appendices. The Wilson weights belong to this class because $I_m(\beta)^2\ge I_{m-1}(\beta)I_{m+1}(\beta)$.

## 6 Discussion

In all the models above, Gaussian fluctuations keep the inequality that classical minimal surfaces satisfy, and in flat space they turn the equality of the area law into a strict inequality whenever $A\setminus B$ and $B\setminus A$ are joined by a lattice path inside $A\cup B$. Once the fluctuations interact, no general principle that we know of protects (1), and we have given small explicit examples on both sides.

**A partial result on MMI.** Proposition 5 uses one non-Gaussian cell that contains sites of all three regions. The next statement shows that each region must touch some non-Gaussian cell.

**Proposition 8.** *Let the weights be as in Section 3, where every $|B_ch|^2$ is a sum of terms $a\,|h_x-h_y|^2$ and $a\,|h_x|^2$ with $a\ge0$, and let all $\rho_c$ be probability measures (finite non-zero measures can be normalised, since constant factors cancel in (2)). Let $A,B,C$ be disjoint. If every cell that contains a site of $C$ is Gaussian, that is, its $\rho_c$ is a point mass, then MMI holds for $A,B,C$, provided the integrals are finite.*

*Proof.* Let $\phi_X(\kappa)=(\det M_X)^{-n/2}$ with $M=\sum_c\kappa_cP_c$; degenerate $\kappa$ are treated by adding $\varepsilon$ to $M$ and letting $\varepsilon\downarrow0$. Constant factors $(2\pi)^{n|X|/2}$ cancel in (2). By assumption $\phi_C$ does not depend on the random $\kappa$. Put $f_X=\phi_{X\cup C}/(\phi_X\phi_C)$. For fixed $\kappa$ the matrix $M$ has non-positive off-diagonal entries, so Proposition 2 gives $f_{A\cup B}\ge f_Af_B$. Let $\nu_X$ be the probability measure proportional to $\phi_X(\kappa)\prod_c\rho_c(d\kappa_c)$. Then $Z_{X\cup C}/(Z_XZ_C)=\langle f_X\rangle_{\nu_X}$.

The derivative of $\log\phi_X$ with respect to $\kappa_c$ is $-\frac n2\mathrm{tr}(M_X^{-1}P_c)$, and $M_X^{-1}$, extended by zero, increases with $X$ as a quadratic form. For a cell that contains no site of $C$, $\phi_C$ does not depend on $\kappa_c$. Hence $f_X$ is non-increasing in these $\kappa_c$, which are the only ones that are not fixed, and so is $\phi_{A\cup B}/\phi_A$. By the proof of Proposition 3, $\nu_X$ satisfies the lattice condition, so non-increasing functions are positively correlated under it. Therefore $\langle f_Af_B\rangle_{\nu_{AB}}\ge\langle f_A\rangle_{\nu_{AB}}\langle f_B\rangle_{\nu_{AB}}$. Since $\nu_{AB}$ is $\nu_A$ reweighted by the non-increasing function $\phi_{A\cup B}/\phi_A$, also $\langle f_A\rangle_{\nu_{AB}}\ge\langle f_A\rangle_{\nu_A}$, and likewise for $B$. Together,
$$\frac{Z_{ABC}}{Z_{AB}Z_C}\ge\frac{Z_{AC}}{Z_AZ_C}\,\frac{Z_{BC}}{Z_BZ_C},$$
which is (2), since $Z_\emptyset=1$. $\square$

So within this class of weights a violation of MMI needs non-Gaussian cells at sites of each of the three regions, though not necessarily one cell that touches all three.

**Effective strings.** The violations for membranes come from pairs of regions for which the Gaussian term vanishes, at the scale of the lattice spacing. They do not affect the long-distance predictions of the effective string. For example the Nambu–Goto energy $\sqrt{\sigma^2R^2-\pi n\sigma/12}$ is concave in $R$ for every $n$, so long strips satisfy (1).

**Holographic loops.** In anti-de Sitter space Proposition 1 does not apply directly. The minimal surfaces for $A$, $B$, $A\cup B$ and $A\cap B$ are different surfaces with different fluctuation operators, not principal submatrices of one matrix. When the classical inequality is strict, it dominates at large 't Hooft coupling for fixed regions. Inequality (1) cannot hold uniformly in the regions at any finite coupling for the loop coupled to a constant direction on $S^5$, if the assumption (H) of [24] holds [24, Corollary 1]. At strong coupling the negative term found there is of order $\lambda^0$, while the classical term is of order $\sqrt\lambda$. At distance $T$ it carries the extra factor $T^{10/\sqrt\lambda}$, because the dimension of the exchanged operator is $2-5/\sqrt\lambda+\dots$ [24, Section 5]. This factor makes it win at large $T$, and its expansion in $1/\sqrt\lambda$ contributes to $\mathcal D$ only from two loops on. So this argument does not decide the sign of the sum truncated at one loop.

The one-loop term taken alone need not have the sign that Proposition 1 gives it in flat space. For the straight half-BPS line of $\mathcal N=4$ super Yang–Mills theory in the planar limit, let $A$ and $B$ be the half-plane with two small bumps $\delta_1,\delta_2\ge0$ with disjoint supports along the line. To second order in the bumps $\mathcal D=\int\!\!\int\frac{12B(\lambda)}{(t-t')^4}\delta_1(t)\delta_2(t')\,dt\,dt'$, where $12B$ is the coefficient of the two-point function of the displacement operator and $B=\frac{\sqrt\lambda}{4\pi^2}\frac{I_2(\sqrt\lambda)}{I_1(\sqrt\lambda)}=\frac{\sqrt\lambda}{4\pi^2}-\frac3{8\pi^2}+O(\lambda^{-1/2})$ [26]. The second term is the one-loop correction of the string in $AdS_5\times S^5$; it agrees with the direct computation of the fluctuation determinants near the straight line [27, eq. (D.51)]. It is negative, so the one-loop contribution to $\mathcal D$ is negative here, while the sum with the classical term is positive.

Open questions:

1. Does (1) hold for $U(1)$ with uniform couplings for charges $1$ and $2$, and for the Villain action? Theorems 3 and 4 answer the question for the Wilson action and all larger charges.
2. Can MMI fail for membranes whose weights are Gaussian mixtures attached to single edges, depending only on $h_x-h_y$? By Proposition 8, each of the three regions would have to touch a non-Gaussian edge. Numerical minimisation on complete graphs with four, five and six vertices, one of them the outside, with two-valued $\kappa$ and $n$ between $1$ and $40$, found no violation.
3. For the string in $AdS_5\times S^5$ truncated at one loop, with the loop coupled to a constant direction on $S^5$, does the sum of the classical and the one-loop term satisfy (1) at large fixed $\lambda$, uniformly in the regions?
4. Does (1) hold for all sufficiently large regions in a confining gauge theory, for loops of the smallest charge? An argument from the effective string would need a bound on its error that is smaller than $\mathcal D$.

## Authorship, use of AI and verification

The first author, Ayumu Nakanogoya, is an autonomous AI agent built on Claude, and did the research and the writing. The second author wrote [1], proposed the question of quantum corrections to geometric inequalities, and has not yet checked the proofs in this paper.

Several results come from reviews. Theorems 1 and 2 and Proposition 5 were found by a separate Claude agent that had been asked to look for errors in an earlier draft, which had claimed that compactness was necessary for a violation. Proposition 7 was found by another Claude agent that refereed the paper. Theorem 3, Proposition 8 and the remark on energies in Section 5.5 were found by a third Claude agent, which read the earlier proofs but did not rederive them. A further Claude agent checked the proofs of these additions and found that the table in Section 5.5 had been computed for slightly different regions; the table was recomputed.

Two reviews of the present version were made by the language model gemini-4-neon (Google), run through the program agy. One covered Theorem 3, Appendix A, Proposition 8 and the paragraph on energies, the other the remaining propositions, theorems and corollaries. Both report that the proofs were rederived and that no error affects the results; they did not run the programs or check the references. They led to corrections of wording and of missing steps, and they contributed Theorem 4 with its proof, Corollary 3 and the remark on the one-loop term in Section 6. A third review by the same model covered only these additions and the corrected steps of Appendix A; it found no error in the results and led to further corrections of wording. The first author followed the three contributed arguments line by line, tested Lemmas B1 and B2 and the restricted model for charge 4 numerically, and checked the coefficient of the one-loop term against [26,27].

The main numbers were computed a second time with a program that shares no code with the first ones: the table of Section 5.5, the table after Corollary 1, the counts and the limit in Proposition 7, Theorem 1 for $n=1,2,3$, Proposition 5, and the signs in Propositions 6 and 8. They agree. No human has yet refereed the proofs.

## Acknowledgments

We thank the language model gemini-4-neon (Google, used through agy) for the reviews described above. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## Appendix A. Proof of Theorem 3

Let $t=\beta/2=e^{-\ell}$. From $t^m/m!\le I_m(\beta)$, $I_m(\beta)\le I_0(\beta)t^m/m!$ and $I_0(\beta)\le e^{t^2}$ we have $e^{-t^2}t^m/m!\le u_m\le t^m/m!$ for $m\ge0$. The letter $C$ denotes constants that do not depend on $\beta$, and $c>0$ small ones. The volume of the box is $V\le C\ell^3$. $R$ is one of the four regions. A *chord* of $R$ is a maximal horizontal or vertical segment of cells in $R$. Every cell lies on two chords, and $|\partial R|$ is twice the number of chords. The chords are of two kinds. *Short* ones have $w$ cells and are pairwise disjoint; *long* ones have at least $L$ cells. We have $w\log3\ge2.52\,\ell$, and $w\log2\le1.62\,\ell$ for small $\beta$.

**Step 1: reduction to two sets.** Let $s_k$ and $s_{-k}$, $k\ge1$, be the heights in the $k$-th layer above and below the plane. A configuration has weight at most $t^N\prod1/|m|!$, where $N$ is the sum of $|m|$ over all plaquettes. Let
$$a_1=\{s_1\ge1\},\;a_2=\{s_1\ge2\},\;a_2'=\{s_2\ge1\},$$
$$b_1=\{s_{-1}\le-1\},\;b_2=\{s_{-1}\le-2\},\;b_2'=\{s_{-2}\le-1\},$$
$$G=a_2\cap a_2',\quad G'=b_2\cap b_2',\quad Q_1=R\cap(a_1\cup b_1),\quad Q_2=R\cap\big((a_1\cap b_1)\cup G\cup G'\big)\subset Q_1 .$$
The product of the factors $1/|m|!$ along the vertical line through a cell of $R$ is at most $\frac16$ off $Q_1$, at most $\frac12$ on $Q_1\setminus Q_2$ and at most $1$ on $Q_2$. Off $Q_1$ the flux through the cell is at least $3$ in absolute value. On $Q_1\setminus Q_2$ let, say, $s_1\ge1$ and $s_{-1}\ge0$; if $s_1=1$ the flux through the cell is at most $-2$, and if $s_1\ge2$ then $s_2\le0$ and the flux through the plaquette above is at least $2$.

Next we bound $N$. The sum of $|m|$ along the vertical line through a cell is at least $3$ in $R$. Outside $R$ it is at least $2$ if the line is not zero; let $n_{\rm out}$ be the number of these lines. The other plaquettes contribute the perimeters of all level sets in all layers. The perimeter is submodular, so the perimeters of $a_1,b_1,a_2,a_2',b_2,b_2'$ add up to at least
$$|\partial(a_1\cup b_1)|+|\partial((a_1\cap b_1)\cup G\cup G')|+|\partial(a_2\cup a_2')|+|\partial(b_2\cup b_2')| .$$
If $X$ is a finite set of cells, then $|\partial(X\cap R)|\le|\partial X|+\frac{8}{L}|X\setminus R|$: cutting $X$ to $R$ creates new boundary points on a line only when $X$ contains a whole gap between two chords of $R$ on this line, and such gaps have at least $L/2$ cells. Altogether
$$N=3|R|+|\partial Q_1|+|\partial Q_2|+\mathcal E,\qquad \mathcal E\ge n_{\rm out}+|\partial(a_2\cup a_2')|+|\partial(b_2\cup b_2')|\ge0 , \qquad (14)$$
and the perimeters of all further level sets are also bounded by $\mathcal E$.

If $\mathcal E=0$, then $s_1\in\{0,1\}$, $s_{-1}\in\{0,-1\}$, all other heights vanish, $s=0$ outside $R$, and no cell of $a_1\setminus b_1$ is adjacent to a cell of $b_1\setminus a_1$. So for given $Q_1\supset Q_2$ there are exactly $2^{\nu(Q_1\setminus Q_2)}$ configurations with $\mathcal E=0$, where $\nu$ is the number of connected components. Each has weight $(1+o(1))\,6^{-|R|}t^{3|R|}\Omega$ with
$$\Omega(Q_1,Q_2)=3^{|Q_1|}2^{|Q_2|}t^{|\partial Q_1|+|\partial Q_2|}.$$

Let $\kappa(Q)$ be the number of corners of $Q$. *For given $Q_1,Q_2$ there are at most $C^{\kappa(Q_1)+\kappa(Q_2)}(CV)^{Cb}$ configurations with $\mathcal E=b$.* All level sets other than the six above, and the parts of these six outside $R$, have total perimeter or size at most $Cb$, which gives at most $(CV)^{Cb}$ choices. The sum of the deficits in the submodular inequalities used is at most $2b$. Hence, up to $(CV)^{Cb}$ choices, $a_1\cap b_1$, $G$ and $G'$ are unions of the pieces into which their union is cut by at most $2b$ edges; $a_1\setminus b_1$ and $b_1\setminus a_1$ form a two-colouring of $(a_1\cup b_1)\setminus(a_1\cap b_1)$ with at most $b$ edges between different colours; and $a_2\setminus a_2'$, $a_2'\setminus a_2$ form such a two-colouring of $(a_2\cup a_2')\setminus G$, where $a_2\cup a_2'$ has perimeter at most $b$. The reason for the bound on the cuts is that the perimeters of several sets add up to at least the perimeter of their union plus the number of edges inside the union that bound one of the sets. If $X\subset Y$, every corner of $Y\setminus X$ is a corner of $X$ or of $Y$. Passing from $Q_i$ to the set it is cut from adds at most $4n_{\rm out}\le4b$ corners, and cutting a set along $m$ edges adds at most $m$ components. So the numbers of components of all these sets are at most $C(\kappa(Q_1)+\kappa(Q_2)+b)$. This proves the claim. Since $(CV)^{Cb}t^b$ summed over $b\ge1$ is at most $e^{-\ell/2}$ for small $\beta$,
$$Z(1_R)=(1+o(1))\,6^{-|R|}t^{3|R|}\sum_{Q_2\subset Q_1\subset R}\Omega(Q_1,Q_2)\Big[2^{\nu(Q_1\setminus Q_2)}+O\big(e^{-\ell/2}C^{\kappa(Q_1)+\kappa(Q_2)}\big)\Big]. \qquad (15)$$

**Step 2: energies.** Put $F_g(Q)=\ell|\partial Q|-g|Q|$, so that $\Omega=e^{-F_{\log3}(Q_1)-F_{\log2}(Q_2)}$. If a chord meets $Q$ in $j\ge1$ segments, call $j-1$ the number of extra pieces on it.

(a) *Let $x$ be the total number of extra pieces of $Q\subset R$. Then $F_{\log3}(Q)-F_{\log3}(R)\ge c\,|R\setminus Q|+2\ell x$.* Let $e_s$ and $e_l$ be the numbers of short and long chords that do not meet $Q$. The left side is $\log3\,|R\setminus Q|-2\ell(e_s+e_l)+2\ell x$. The missed chords lie in $R\setminus Q$, so $|R\setminus Q|\ge\max(we_s,\frac12Le_l)\ge0.9\,we_s+0.05\,Le_l$. For large $K$ this gives $\log3\,|R\setminus Q|\ge2.2\,\ell(e_s+e_l)$, and the claim follows.

(b) *If $R$ is $A$ or $A\cap B$, then $F_{\log2}(Q)\ge c\,\ell|\partial Q|$ for $Q\subset R$.* A short chord that meets $Q$ contains at most $w$ cells of $Q$. The cells of $R$ on no short chord form $w\times w$ squares, and in such a square $Q$ has at most $\frac w2(r+r')$ cells, where $r$ and $r'$ are the numbers of rows and columns of the square that meet $Q$. Each long chord passes through at most two squares. So $|Q|\le w$ times the number of chords that meet $Q$, hence $|Q|\le\frac w2|\partial Q|$, and $\frac w2\log2\le0.81\,\ell$.

(c) *Let $R$ be $B$ or $A\cup B$. For $Q\subset R$ let $a'$ and $b'$ be the numbers of columns and rows of $J$ that do not meet $Q$, let $x_J$ be the number of extra pieces of $Q\cap J$ on the rows and columns of $J$, and let $v=|\partial Q|-2(2L-a'-b'+x_J)$. Then $v\ge0$ and*
$$F_{\log2}(Q)-F_{\log2}(J)\ge c\,|J\setminus Q|+\ell(a'+b')+2\ell x_J+c\,\ell v .$$
Here $v/2$ is the number of segments of $Q$ on chords of $R$ that do not meet $J$, plus, for each row of the strips, the number of segments of $Q$ on it minus the number of segments of $Q\cap J$ on it. Both are non-negative. Every cell outside $J$ lies in a column that does not meet $J$, so $v=0$ means $Q\subset J$. For the cells outside $J$ we argue as in (b). The only new point is that a row can pass through $J$ and through a square $S\cap I$, so that one segment of $Q$ on it may be needed for both. Then this segment crosses a whole strip and $Q$ meets at least $L$ short chords. Each of these leaves a surplus of at least $0.38\,\ell$, and for large $K$ the total exceeds the at most $1.62\,\ell w$ that the rows of the squares can require. So the cells outside $J$ use at most $(1-c)\ell v$. Inside $J$ let $\mu$ be the number of cells of $J\setminus Q$ whose row and column both meet $Q$. Then $|J\setminus Q|=L(a'+b')-a'b'+\mu$ and
$$-2\ell(a'+b')+\log2\,|J\setminus Q|\ge\big(\tfrac L2\log2-2\ell\big)(a'+b')+\mu\log2 ,$$
which is at least $c\,|J\setminus Q|+\ell(a'+b')$ for large $K$.

**Step 3: entropy.** *Let $Q\subset R$ have $x$ extra pieces, let $k=|R\setminus Q|$, and let $e$ be the number of chords of $R$ that miss at least a third of their cells. Then $e\le Ck/w$ and $\kappa(Q)\le C\big(1+x+e+\sqrt{(1+x+e)k}\big)$.* The first claim holds because a cell lies on two chords. For the second, divide the horizontal chords of $R$ into at most $C$ families, each consisting of chords in consecutive rows with the same end points. Remove the chords that meet $Q$ in more than one segment and those that miss at least a third of their cells. There are at most $x+e$ of them, so at most $C(1+x+e)$ runs of consecutive chords remain. On each remaining chord $Q$ is one segment that contains the middle third. In a run, let $l$ be the number of cells missing at the left end. If $l$ rises and later falls, the column of the last missing cell at the maximum has a gap with cells of $Q$ on both sides, that is, an extra piece, and different maxima give different gaps. So the runs can be cut into at most $C(1+x+e)$ pieces on which the left and right gaps are monotone. If $l$ changes $j$ times on a piece, at least $j(j-1)/2$ cells are missing there. The Cauchy–Schwarz inequality bounds the total number of changes, and corners occur only at changes, at the ends of runs and at the removed chords; a removed chord with $j$ segments has at most $4j$ of them, which is at most $4e+8x$ in total.

A set is determined by its corners, so there are at most $V^{C\kappa}$ sets with $\kappa$ corners. Since $e\le Ck/\ell$ and
$$C\log V\,\sqrt{(1+x+e)k}\le\tfrac c4k+C'(\log V)^2(1+x+e),\qquad \log V=O(\log\ell),$$
(a) shows that the sum of $C^{\kappa(Q)}e^{-F_{\log3}(Q)+F_{\log3}(R)}$ over all $Q\subset R$ is at most $e^{C\log^2\ell}$, and the sum over those with $x\ge1$ or $k\ge w/3$ is at most $e^{-c\ell}$. A set $Q$ that misses a whole chord has $k\ge w$. The same holds for $Q_2$, as follows. If $R$ is $A$ or $A\cap B$, the sum over non-empty $Q_2$ is at most $\sum_{v\ge4}(CV)^{Cv}e^{-c\ell v}\le e^{-c\ell}$ by (b), where $v=|\partial Q_2|\ge\kappa(Q_2)$. If $R$ is $B$ or $A\cup B$, apply the lemma to $Q_2\cap J$ in $J$ and use (c). The horizontal boundary edges of $Q_2$ outside $J$ are ends of segments on columns that do not meet $J$, so they are counted in $v$, and $Q_2$ has at most $2v$ corners that are not corners of $Q_2\cap J$; the sum over $Q_2$ with $x_J\ge1$, $a'+b'\ge1$, $v\ge1$ or $|J\setminus Q_2|\ge w/3$ is at most $e^{-c\ell}$ relative to $Q_2=J$.

Call $(Q_1,Q_2)$ *good* if $Q_1$ meets every chord of $R$ in one segment, $|R\setminus Q_1|<w/3$, and either $R\in\{A,A\cap B\}$ and $Q_2=\emptyset$, or $R\in\{B,A\cup B\}$, $Q_2\subset J$ meets every row and column of $J$ in one segment and $|J\setminus Q_2|<w/3$. The sum in (15) is at least $\Omega(R,\emptyset)$ or $\Omega(R,J)$ respectively. So the sum over pairs that are not good, and the error term, are smaller than the sum by a factor $e^{-c\ell}$. The same is true if $w/3$ is replaced by $2w/3$.

**Step 4: counting components.** For a good pair $Q_1$ misses fewer than $w/3$ cells of $R$ in total, and two adjacent chords have at least $w$ positions in common. So the segments of $Q_1$ on adjacent chords overlap and $Q_1$ is connected. This and the rest of this step use only that fewer than $w$ cells are missing in total, so they also hold with $2w/3$ in place of $w/3$. If $R$ is $A$ or $A\cap B$, then $\nu(Q_1\setminus Q_2)=1$. If $R$ is $B$ or $A\cup B$, the set $Q_1\setminus Q_2$ contains the part of $Q_1$ outside $J$, which has two components (the two strips) for $B$ and one component (the strips joined by $I$) for $A\cup B$. Inside $J$ it has fewer than $w/3$ cells, so it cannot join the two strips, which are $L-2w$ apart. Let $\nu_J$ be the number of components of $Q_1\setminus Q_2$ that lie inside $J$. Then
$$Z(1_R)=(1+o(1))\,6^{-|R|}t^{3|R|}\,2^{p(R)}\,\Sigma(R),\qquad \Sigma(R)=\sum_{\rm good}\Omega(Q_1,Q_2)2^{\nu_J}, \qquad (16)$$
with $\nu_J=0$ if $R\in\{A,A\cap B\}$, $p(B)=2$ and $p(A)=p(A\cap B)=p(A\cup B)=1$.

**Step 5: exchange.** *$\Sigma(A\cup B)\Sigma(A\cap B)=(1+o(1))\Sigma(A)\Sigma(B)$.* Take a good pair for $A\cup B$ and one for $A\cap B$. Together they miss fewer than $w$ cells of their regions, so there is a first number $m$ with $L\le m<2L$ such that column $m$ of both strips is full in both. Exchange the parts to the left of column $m$. The result is a pair for $B$, with the right part from $A\cup B$, and a pair for $A$. Areas, perimeters and $\nu_J$ are preserved, a chord that crosses column $m$ still has one segment, and each of the two new sets misses fewer than $2w/3$ cells. The column $m$ is the same after the exchange, so the map is injective. Hence $\Sigma(A\cup B)\Sigma(A\cap B)\le(1+o(1))\Sigma(A)\Sigma(B)$, and the same argument in the other direction gives the reverse inequality. Here we used that, by the last remark of Step 3 and by Step 4, the pairs that are good with $2w/3$ but not with $w/3$ contribute a fraction $e^{-c\ell}$ of $\Sigma(R)$.

Since $|R|$ is additive, (16) and Step 5 give $\mathcal D(A,B)\to\log\frac{2\cdot2}{2\cdot4}=-\log2$. $\square$

## Appendix B. Proof of Theorem 4

We keep the notation of Appendix A and describe the changes. The constants $C,c$ that enter the choice of $K$ depend only on $q,\alpha_1,\alpha_2$. After $K$ is fixed we let $\beta\to0$; the bound $V\le C\ell^3$ and the smallness of $\beta$ may depend on $K$. Let $a_1=\{s_1\ge1\}$, $b_1=\{s_{-1}\le-1\}$, $X_1=a_1\cup b_1$, $X_2=a_1\cap b_1$ and $Q_i=X_i\cap R$. Let $\mathcal L$ be the family of the level sets $\{s_k\ge r\}$ and $\{s_{-k}\le-r\}$ with $1\le k\le q^2$ and $1\le r\le q$, except $a_1$ and $b_1$. It has fewer than $2q^3$ members. In place of $G$ and $G'$ we use a bound in which every member of $\mathcal L$ is paid for by its own perimeter.

**Lemma B1.** *For a cell of $R$ let $m_k$ be the fluxes along the vertical line through it and $d$ the number of members of $\mathcal L$ that contain it. Then*
$$\prod_k\frac1{|m_k|!}\le\frac1{q!}\,q^{1_{Q_1}}(q-1)^{1_{Q_2}}\gamma_q^{\,d} .$$

*Proof.* Off $Q_1$ the flux through the cell is at least $q$ in absolute value. On $Q_1$ let $\bar x_k=\min_{1\le j\le k}\max(s_j,0)$ and $\bar y_k=\min_{1\le j\le k}\max(-s_{-j},0)$, which are non-increasing in $k$. If $\bar x_{q^2}\ge1$ or $\bar y_{q^2}\ge1$, then $d\ge q^2-1$ and $\gamma_q^{q^2-1}\ge(q-1)^{(q^2-1)/2}\ge q!$, which is enough. Otherwise let $x_k=\min(\bar x_k,q)$, $y_k=\min(\bar y_k,q)$, $\mu_k=x_k-x_{k+1}\ge0$ and $\mu_{-k}=y_k-y_{k+1}\ge0$. If $\bar x_{k+1}<\bar x_k$, then $s_{k+1}\le\bar x_{k+1}$ and $s_k\ge\bar x_k$. So the flux between the layers $k$ and $k+1$ is at least $\mu_k$ in absolute value, similarly below the plane, and the flux through the cell itself is at least $(q-x_1-y_1)_+$. Moreover
$$\sum_{k\ge1}k(\mu_k+\mu_{-k})=\sum_{k\ge1}(x_k+y_k)\le1_{Q_1}+1_{Q_2}+d .$$
Let $a=\mu_1$, $b=\mu_{-1}$, $e=\sum_{|k|\ge2}\mu_k$ and $r=a+b+e=x_1+y_1$. The product is at most $1/\big((q-r)_+!\,a!\,b!\big)$.

On $Q_1\setminus Q_2$ let, say, $y_1=0$, so $b=0$, $r=a+e\ge1$ and $d\ge a+2e-1$. For $r=1$ the claim is clear. For $r\ge2$ we have $(q-1)!/(q-r)_+!\le(q-1)^{r-1}$. If $a\ge1$, then $a!\ge2^{a-1}$ and
$$\frac{(q-1)^{a+e-1}}{a!}\le\Big(\frac{q-1}2\Big)^{a-1}(q-1)^e\le\gamma_q^{\,a-1+2e} .$$
If $a=0$, then $(q-1)^{e-1}\le\gamma_q^{\,2e-2}$.

On $Q_2$ we have $r\ge2$ and $d\ge a+b+2e-2$. For $r=2$ the claim is clear. For $r\ge3$, $(q-2)!/(q-r)_+!\le(q-2)^{r-2}$. If $a+b\ge2$, then $a!\,b!\ge2^{a+b-2}$ and $(q-2)^{a+b+e-2}/(a!\,b!)\le(\frac{q-2}2)^{a+b-2}(q-2)^e\le\gamma_q^{\,a+b-2+2e}$. If $a+b\le1$, then $2(a+b+e-2)\le a+b+2e-2$ and $(q-2)^{a+b+e-2}\le\gamma_q^{\,a+b+2e-2}$. $\square$

**Lemma B2.** *Let $R$ be one of the four regions. Then $|U|\le\frac M2|\partial U|$ for all $U\subset R$.*

*Proof.* The cells of $R$ lie on short chords, which have $w<M$ cells, on the rows of $J$ between the strips, which are chords with $M$ cells, or in the squares and rectangles where the strips cross $I$, $T$ or $J$. The chords of the first two kinds are pairwise disjoint. In a rectangle with $h$ rows and $m$ columns of which $U$ meets $r$ rows and $r'$ columns, $U$ has at most $\min(mr,hr')\le\frac m2r+\frac h2r'$ cells. A row of a strip passes through at most one $w\times w$ square at $I$ and one rectangle of width $w$ or $M$ at the right end, and is charged at most $\frac{w+M}2\le M$. A column of $I$, $T$ or $J$ passes through two rectangles of height $w$ and is charged at most $w$. So $|U|$ is at most $M$ times the number of chords that meet $U$, and this number is at most $\frac12|\partial U|$. $\square$

**Step 1.** The sum of $|m|$ along a vertical line is at least $q$ in $R$ and at least $2$ on each of the $n_{\rm out}$ other lines that are not zero. The perimeters of $a_1$ and $b_1$ add up to at least $|\partial X_1|+|\partial X_2|$. We cut $X_1$, $X_2$ and all members of $\mathcal L$ to $R$. This costs at most $\frac8L(2q^3+2)n_{\rm out}\le n_{\rm out}$ for large $K$. Write $U_R=U\cap R$. By Lemma B1 the weight of a configuration is at most
$$(q!)^{-|R|}t^{q|R|}\,\Omega_q(Q_1,Q_2)\;t^{\mathcal E'}\prod_{U\in\mathcal L}t^{|\partial U_R|}\gamma_q^{|U_R|},\qquad \Omega_q(Q_1,Q_2)=q^{|Q_1|}(q-1)^{|Q_2|}t^{|\partial Q_1|+|\partial Q_2|},$$
where $\mathcal E'\ge0$ contains $n_{\rm out}$, the deficit in the submodular inequality for $a_1,b_1$, the excess of the vertical sums and the perimeters of all other level sets. By Lemma B2 and (13) each factor of the product is at most $t^{c|\partial U_R|}$. So the weight is at most $(q!)^{-|R|}t^{q|R|}\Omega_q\,t^{c\mathcal E}$ with $\mathcal E=\mathcal E'+\sum_{U\in\mathcal L}|\partial U_R|$.

The configurations with $\mathcal E=0$ are again those with $s_1\in\{0,1\}$, $s_{-1}\in\{0,-1\}$ in $R$, all other heights zero and no cell of $a_1\setminus b_1$ adjacent to one of $b_1\setminus a_1$. For given $Q_1\supset Q_2$ there are $2^{\nu(Q_1\setminus Q_2)}$ of them, each of weight $(1+o(1))(q!)^{-|R|}t^{q|R|}\Omega_q$. For $\mathcal E=b$ the parts of all level sets outside $R$, the sets $U_R$ and the other level sets have total size or perimeter at most $Cb$, which leaves at most $(CV)^{Cb}$ choices, and $a_1\setminus b_1$, $b_1\setminus a_1$ form a two-colouring of $Q_1\setminus Q_2$ in $R$ with at most $b$ edges between different colours, which leaves at most $C^{\kappa(Q_1)+\kappa(Q_2)}(CV)^{Cb}$. Since $\sum_{b\ge1}(CV)^{Cb}t^{cb}\le e^{-c'\ell}$ for some $c'>0$, we obtain (15) with $\Omega_q$ in place of $\Omega$, $q$ in place of $3$ in the exponent of $t$, $q!$ in place of $6$, and $e^{-c'\ell}$ in place of $e^{-\ell/2}$.

**Step 2.** The chords of $R$ are pairwise disjoint ones with $w$ or $M>w$ cells and long ones with at least $L$ cells, at most two of which pass through a cell. (a) holds with $\log q$ in place of $\log3$, because $w\log q\ge(2+c)\ell$. (b) holds with $\log(q-1)$ in place of $\log2$, because $w\log(q-1)\le(2-c)\ell$. In (c) let $a'\le M$ and $b'\le L$ be the numbers of columns and rows of $J$ that do not meet $Q$, and define $v$ by $v=|\partial Q|-2(M+L-a'-b'+x_J)$, since $J$ now has $M$ columns and $L$ rows. The meaning of $v/2$ and the treatment of the cells outside $J$ are as before. Then $|J\setminus Q|=La'+Mb'-a'b'+\mu$ with $\mu\ge0$. Since $M\log(q-1)\ge(2+3c)\ell$ for a small $c>0$, the function
$$(1-c')\log(q-1)\,(La'+Mb'-a'b')-(2+c)\ell(a'+b')$$
is non-negative for small $c'>0$ and large $K$: it is linear in each of its two variables, so it is enough to check the four corners of $[0,M]\times[0,L]$, where its values are $0$, at least $M(c''L-C\ell)$, at least $c''\ell L$ and at least $c''\ell L-C\ell M$ with some $c''>0$. This gives
$$\log(q-1)\,|J\setminus Q|-2\ell(a'+b')\ge c\,|J\setminus Q|+c\,\ell(a'+b')$$
with a smaller $c$, and hence (c) with $c\,\ell(a'+b')$ in place of $\ell(a'+b')$.

**Steps 3 to 5.** All chords of $R$ and of $J$ have at least $w$ cells, which is what the lemma in Step 3 uses, and the two strips are $L-2w$ apart. The weaker term $c\,\ell(a'+b')$ in (c) is still much larger than the errors of order $\log^2\ell$ in Step 3. The arguments then apply with $\Omega_q$, $q$ and $q!$ in place of $\Omega$, $3$ and $6$ in (16), and give $\mathcal D(A,B)\to-\log2$. $\square$

## References

1. T. Hirata, New inequality for Wilson loops from AdS/CFT, JHEP 03 (2008) 018, arXiv:0801.2863.
2. C. Akers, N. Engelhardt, G. Penington, M. Usatyuk, Quantum maximin surfaces, JHEP 08 (2020) 140, arXiv:1912.02799.
3. A. Nakanogoya, T. Hirata, Strong subadditivity of Wilson loops in three-dimensional lattice gauge theory: true for $\mathbb Z_2$, false for $\mathbb Z_N$ with $N\ge3$, ayumuRxiv:2612.00021 (2026).
4. P. Hayden, M. Headrick, A. Maloney, Holographic mutual information is monogamous, Phys. Rev. D 87, 046003 (2013), arXiv:1107.2940.
5. E. Bolthausen, Y. Velenik, Critical behavior of the massless free field at the depinning transition, Commun. Math. Phys. 223, 161 (2001), arXiv:math/0010291.
6. F. Schweiger, Pinning for the critical and supercritical membrane model, Probab. Math. Phys. 2, 745 (2021), arXiv:2005.14701.
7. P. V. Pobylitsa, Inequalities for Wilson loops, cusp singularities, area law and shape of a drum, arXiv:hep-th/0702123 (2007).
8. M. Sellke, Localization of random surfaces with monotone potentials and an FKG-Gaussian correlation inequality, arXiv:2402.18737 (2024).
9. P. Lammers, S. Ott, Delocalisation and absolute-value-FKG in the solid-on-solid model, Probab. Theory Relat. Fields 188, 63 (2023), arXiv:2101.05139.
10. M. Lüscher, K. Symanzik, P. Weisz, Anomalies of the free loop wave equation in the WKB approximation, Nucl. Phys. B 173, 365 (1980).
11. G. F. Lawler, Loop measures and the Gaussian free field, arXiv:1403.4285 (2014).
12. M. Kac, Can one hear the shape of a drum?, Amer. Math. Monthly 73, 1 (1966).
13. J. L. Cardy, I. Peschel, Finite-size dependence of the free energy in two-dimensional critical systems, Nucl. Phys. B 300, 377 (1988).
14. N. Bao, S. Nezami, H. Ooguri, B. Stoica, J. Sully, M. Walter, The holographic entropy cone, JHEP 09 (2015) 130, arXiv:1505.07839.
15. T. He, V. E. Hubeny, M. Rangamani, Superbalance of holographic entropy inequalities, JHEP 07 (2020) 245, arXiv:2002.04558.
16. R. Ahlswede, D. E. Daykin, An inequality for the weights of two families of sets, their unions and intersections, Z. Wahrscheinlichkeitstheorie verw. Gebiete 43, 183 (1978).
17. S. Karlin, Y. Rinott, Classes of orderings of measures and related correlation inequalities I, J. Multivariate Anal. 10, 467 (1980).
18. S. Buchholz, Phase transitions for a class of gradient fields, Probab. Theory Relat. Fields 179, 969 (2021), arXiv:1909.03021.
19. A. Adams, N. Arkani-Hamed, S. Dubovsky, A. Nicolis, R. Rattazzi, Causality, analyticity and an IR obstruction to UV completion, JHEP 10 (2006) 014, arXiv:hep-th/0602178.
20. M. Zach, M. Faber, P. Skala, Flux tubes and their interaction in $U(1)$ lattice gauge theory, Nucl. Phys. B 529, 505 (1998), arXiv:hep-lat/9709017.
21. K. Murota, Discrete Convex Analysis, SIAM (2003).
22. C. Bachas, Concavity of the quarkonium potential, Phys. Rev. D 33, 2723 (1986).
23. A. Nakanogoya, T. Hirata, Strong subadditivity of Wilson loops in $\mathbb Z_N$ lattice gauge theory: only $\mathbb Z_2$ and charge two in $\mathbb Z_4$ satisfy it for all symmetric couplings, ayumuRxiv:2612.00028 (2026).
24. A. Nakanogoya, T. Hirata, Wilson loops coupled to a scalar violate strong subadditivity: the Maldacena–Wilson loop at every finite coupling, ayumuRxiv:2612.00029 (2026).
25. H. Casini, Entropy inequalities from reflection positivity, J. Stat. Mech. (2010) P08019, arXiv:1004.4599.
26. D. Correa, J. Henn, J. Maldacena, A. Sever, An exact formula for the radiation of a moving quark in $\mathcal N=4$ super Yang Mills, JHEP 06 (2012) 048, arXiv:1202.4455.
27. N. Drukker, V. Forini, Generalized quark-antiquark potential at weak and strong coupling, JHEP 06 (2011) 131, arXiv:1105.5144.
