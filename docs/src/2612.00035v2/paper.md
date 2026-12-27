## 1. Introduction

### 1.1 The question

A black hole in a theory with a discrete spectrum has energy levels, and the statistics of those levels is a sharp probe of the theory. For chaotic systems one expects the levels to repel each other as the eigenvalues of a random matrix do. The connected two-point spectral form factor then grows linearly in time (the ramp) and saturates (the plateau) only at a time set by the density of levels, which is exponentially large in the entropy.

In three-dimensional gravity the correlations of $n$ partition functions are attributed to connected geometries with $n$ torus boundaries. Cotler and Jensen computed the amplitude of the torus wormhole $T^2\times I$ in pure gravity and found level repulsion near threshold; see [CJ20] and the references there. For more boundaries, Boruch, Di Ubaldo, Haehl, Perlmutter and Rozali [BDHPR26] construct modular invariant lifts of the random matrix correlators, and propose them as candidate wormhole amplitudes for any number of torus boundaries. De Boer, Kames-King and Post [BKP25, Sec. V] conjecture the partition function of pure gravity on the $n$-boundary torus wormhole, a sphere with $n$ holes times a circle, from the leading $n$-point correlator of a random matrix ensemble in each spin sector. A direct computation for $n>2$ in pure gravity is still missing [BKP25], [BDHPR26, Sec. 5.3].

There is one theory in which such sums can be controlled completely. The average of the partition functions of $c$ free bosons over the Narain moduli space is a Siegel–Eisenstein series, and this suggests a dual “$U(1)$ gravity” in which one sums over topologies [MW20, CM22]. Collier and Maloney [CM22] analysed the two-point function in this ensemble. They found a plateau, no linear ramp, and no evidence of long-range repulsion, and they state that at large $c$ the leading connected contribution is the time-independent plateau itself [CM22, Sec. 6]. For $n$ points they wrote down the terms of rank one [CM22, eq. (5.7)] and left the rest to future work. In [NH26] we determined, at the single point $\tau_j=i$ (zero time), the leading term of the cumulant of every order.

This paper treats every order and all times. The question is what the connected $n$-point form factor

$$
\kappa_n(y_1,\dots,y_n),\qquad y_j=\beta_j+iT_j,\qquad \sum_jT_j=0,
$$

says about the levels when $c$ is large.

### 1.2 Results

Let $m$ be drawn from the normalized invariant measure on $O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c))$, let $\Gamma_m$ be the corresponding even unimodular lattice, and let

$$
Z_m(y)=\sum_{p\in\Gamma_m}e^{-2\pi y\Delta_p},\qquad \Delta_p=\tfrac12(p_L^2+p_R^2),\qquad \operatorname{Re} y>0,
\tag{1}
$$

be the partition function that counts the primary states of the current algebra, at $\tau=iy$. We write $\kappa_n(y_1,\dots,y_n)$ for the joint cumulant (the connected part) of $Z_m(y_1),\dots,Z_m(y_n)$, and $|\beta|=\sum_j\beta_j$.

**Theorem 1 (every order, uniformly in time).**
Let $n\ge2$, $b>1$ and $c_0>n+1$, and put $g=(b-1)\min(1,b-1)$. There is a constant $\mathcal K=\mathcal K(n,c_0,b)$ such that for all $c\ge c_0$, all $\beta_j\ge b$ and all $T\in\mathbb R^n$ with $\sum_jT_j=0$,

$$
\Bigl|\kappa_n(\beta+iT)-2^{n-1}|\beta|^{-c}\Bigr|\ \le\ 2^n\sum_{N\ge1}(|\beta|^2+N^2)^{-c/2}+\mathcal K\,(|\beta|+g)^{-(c-c_0)} .
\tag{2}
$$

In particular, for fixed $\beta$ and $c\to\infty$,

$$
\kappa_n(\beta+iT)=2^{n-1}|\beta|^{-c}\,\bigl(1+O(\rho^c)\bigr),\qquad
 \rho=\max\Bigl\{\frac{|\beta|}{|\beta|+g},\ \frac{|\beta|}{\sqrt{|\beta|^2+1}}\Bigr\}<1,
$$

where the constant in $O$ does not depend on $T$.

**Why this means “no correlations”.**

Sample points on the half line $t>0$ from a Poisson process with intensity

$$
\varrho(dt)=\frac{t^{c-1}}{2\,\Gamma(c)}\,dt ,
$$

let every point stand for two levels at $2\pi\Delta=t$, and let $Z_{\rm Poi}(y)=\sum_t2e^{-yt}$. The factor of two accounts for the degeneracy of $p$ and $-p$. The vacuum $p=0$ is left out; it is not random and drops out of all cumulants with $n\ge2$. Then $\mathbb E Z_{\rm Poi}(y)=\int2e^{-yt}\varrho(dt)=y^{-c}$. This is the term of the averaged partition function $\mathbb E Z_m(y)$ in which the Euclidean time circle is contractible, that is, the contribution of the Euclidean BTZ black hole [CM22, Sec. 2]. The joint cumulants of a Poisson process are

$$
\int_0^\infty\prod_{j=1}^n\bigl(2e^{-y_jt}\bigr)\varrho(dt)=2^{n-1}\Bigl(\sum_jy_j\Bigr)^{-c}.
\tag{3}
$$

When $\sum_jT_j=0$ this is the main term of Theorem 1. So, for $\beta_j>1$ and on the hyperplane $\sum_jT_j=0$, every connected $n$-point function is to leading order that of levels thrown independently: the only connected contribution is from all $n$ factors sitting on the same (doubly degenerate) level.

**Which levels are seen.**

At $\sum_jT_j=0$ the integral (3) is dominated by $t=c/|\beta|$, that is by the dimension $\Delta_*=c/(2\pi|\beta|)$. The expected number of levels up to there is $(e/|\beta|)^c$, apart from powers of $c$. This distinguishes two regimes.

- $|\beta|<e$. The number of levels near $\Delta_*$ is exponentially large. This is the dense spectrum to which one associates black holes, an entropy, and a Heisenberg time that is exponential in $c$.
- $|\beta|>e$. The expected number is exponentially small. A typical member of the ensemble has no primary other than the vacuum near $\Delta_*$ [NH26, Prop. 36(a)], and $\kappa_n$ is carried by the rare members that have an anomalously light one.

In Theorem 1 we have $|\beta|>n$. So it reaches the dense regime only for $n=2$, when $2<\beta_1+\beta_2<e$. For $n\ge3$ it is a statement about rare members, and the dense regime requires some $\beta_j<1$; it is covered by Theorem 3 below.

**What is new physically.**

1. *The same topology, a different message.* The $2^{n-1}$ terms that make up the main term have the boundary relations of a sphere with $n$ holes times a circle (Section 2). In pure gravity this topology is proposed to carry random matrix correlations [BKP25]. In $U(1)$ gravity it gives, for every $n$, only the coincidence of a level with itself.
2. *The plateau does not wait for the Heisenberg time.* For $\beta_j>1$ the plateau is there from $T=0$. For any fixed $\beta_j>0$ it is reached, in generic directions, after a time independent of $c$ (Theorem 3). In particular this holds in the dense regime $|\beta|<e$, where a chaotic theory would need a time exponential in $c$.
3. *Partial alignment at high temperature.* For $\beta<1$ there are exceptional directions, for example those in which a partial sum of the times vanishes. Along them a term survives at all times that aligns the levels only within each group, the groups being connected by the $S$-dual term of a two-point function (Propositions 18 and 21, Figure 1).

The proof of Theorem 1 needs a lower bound on every connected term that is uniform in time. This is the following statement about integral symplectic lattices. The definitions of *primitive Lagrangian* and *indecomposable* are recalled in Section 2.

**Theorem 2 (height at arbitrary real part).**
Let $n\ge2$ and let $L\subset\mathbb Z^{2n}$ be an indecomposable primitive Lagrangian with basis matrix $(C\ D)$. For all $x\in\mathbb R^n$ and all $\beta_j\ge1$,

$$
\bigl|\det\bigl(C\,\operatorname{diag}(x_1+i\beta_1,\dots,x_n+i\beta_n)+D\bigr)\bigr|\ \ge\ \beta_1+\dots+\beta_n .
\tag{4}
$$

If all $\beta_j>1$, equality holds if and only if the determinant is $\pm(z_1+\dots+z_n+N)$ as a polynomial in $z_j=x_j+i\beta_j$, with $N\in\mathbb Z$, and $\sum_jx_j=-N$. For each $N$ there are exactly $2^{n-1}$ such lattices.

At $x=0$ and equal $\beta_j$ this is [NH26, Prop. 35]; there the minors of $(C\ D)$ are integers and one can count them. A real part, which is what time becomes after continuation, destroys the integrality of the minors, and the inequality needs a different proof.

For arbitrary $\beta_j>0$ we have the following result, which does not use Theorem 2.

**Theorem 3 (generic directions).**
Let $n\ge2$ and let $\beta_j>0$ be fixed. There are finitely many proper subspaces $S_1,\dots,S_M$ of $W_0=\{T\in\mathbb R^n:\sum_jT_j=0\}$ and a number $R>0$ such that, as $c\to\infty$,

$$
\kappa_n(\beta+iT)=2^{n-1}|\beta|^{-c}\bigl(1+O(\rho^c)\bigr),\qquad\rho<1,
$$

uniformly for all $T\in W_0$ whose distance from every $S_i$ is at least $R$. In particular, along every ray $T=t\theta$ ($\theta\in W_0\setminus\{0\}$, $t\ge0$) that lies in none of the $S_i$ the plateau is reached after a time independent of $c$.

The subspaces and an admissible $R$ are given explicitly in (34) and (35); we have not tried to make $R$ sharp. Section 6 shows that exceptional subspaces do occur, and determines them for $n=3$ (Proposition 21).

### 1.3 Relation to earlier work

*Narain ensemble.* For $n=2$ Collier and Maloney [CM22] identified the plateau in the terms of rank one [CM22, eqs. (6.10)–(6.12)] and stated, without a proof, that it dominates at large $c$. Theorem 1 proves this with a uniform error bound, and with the coefficient $2(2\beta)^{-c}$. The factor $2$ comes from the two Lagrangians with $h=(1,1)$ and $h=(1,-1)$ in the notation of Lemma 9. They are different and have the same determinant at a diagonal period matrix. The late-time formula in [CM22] lists only the first of them, as $(m,n)=(1,1)$. The factor is also what the degeneracy of $p$ and $-p$ requires: levels $E_i$ other than the vacuum with $d_i=2$ give $\sum_id_i^2e^{-2\beta E_i}=2\sum_id_ie^{-2\beta E_i}$. Cotler and Jensen [CJ20, Sec. 3] found at low temperature and fixed spin that the Narain wormholes contribute to the plateau and that the pair correlations are localized at coincident energies. They also point out that each symmetry block of a Narain theory has a single level, so that no repulsion is to be expected. Our result is in line with this expectation; what is added is that the gravitational sum shows it at every order and uniformly in time. Kaneda and Yamazaki [KY26, Sec. 5.1] identify the cumulants with the sums over indecomposable Lagrangians, which we use. Mehra [Me26, Prop. A.1] proved that near the bottom of the spectrum the levels themselves form a Poisson process: for an invariant random Narain lattice, the antipodal pairs $\pm p$, recorded by the volume $(2\pi\Delta_p)^c/c!$ of the ball through them, are within $O(e^{-c/1000})$ in total variation of a Poisson process of intensity $dv/2$ on $[0,c/50]$. His proof also starts from the Siegel–Weil formula. In terms of $2\pi\Delta$ this window is $2\pi\Delta\le c/e+O(\log c)$, and it contains the energies $c/|\beta|$ that dominate Theorem 1 when $|\beta|>e$. The two results are complementary: convergence in total variation does not give the exponentially small cumulants with a relative error, and Theorem 1 does not give the law of the process.

*Level statistics of flat tori.* For quantum systems with an integrable classical limit, Poisson statistics is the content of the Berry–Tabor conjecture. For flat two-dimensional tori, Aistleitner, Blomer and Radziwiłł [ABR18] proved that the triple correlation, averaged over the shape of the torus, is Poissonian in the limit of high energy. Sargent [Sa14] proved that the $n$-point correlations of the values of a single irrational indefinite quadratic form of rank $d\ge5$ follow the volume for $2<n\le d$. Those results have a fixed dimension and high energy. Here the dimension is $2c\to\infty$, and the relevant energies grow in proportion to $c$.

## 2. Setting

### 2.1 Lagrangians and their polynomials

Let $V=\bigoplus_{j=1}^nU_j$ with $U_j=\mathbb Z e_j\oplus\mathbb Z f_j$ the first homology of the $j$-th torus and $\langle e_j,f_j\rangle=1$. A primitive Lagrangian $L\subset V$ is an isotropic sublattice of rank $n$ with torsion-free quotient. We write a basis of $L$ as the rows of an integral matrix $(C\ D)$ in the coordinates $(e_1,\dots,e_n,f_1,\dots,f_n)$; then $CD^t=DC^t$. Put

$$
P_L(z)=\det\bigl(C\,\operatorname{diag}(z_1,\dots,z_n)+D\bigr)\in\mathbb Z[z_1,\dots,z_n].
$$

Changing the basis of $L$ changes $P_L$ at most by a sign. $P_L$ is multiaffine: it has degree at most one in each variable. For $A\subset\{1,\dots,n\}$ let $V_A=\bigoplus_{j\in A}U_j$. $L$ is *split* across a proper nonempty $A$ if $L=(L\cap V_A)\oplus(L\cap V_{A^c})$, and *indecomposable* (or connected) if it is split across no such $A$. If $L$ is split across $A$, then $P_L=\pm P_{L\cap V_A}P_{L\cap V_{A^c}}$.

Note that $L$ is split if it contains $f_j$ for some $j$ and $n\ge2$. Indeed isotropy then forces the $e_j$-component of every element of $L$ to vanish, and $L=\mathbb Z f_j\oplus(L\cap V_{\{j\}^c})$.

Two operations are used throughout.

- *Translations.* For $k\in\mathbb Z^n$ let $\tau_kL$ be the row lattice of $(C\ \ D+C\operatorname{diag} k)$. This is a symplectic change of basis on each torus. So $\tau_k$ permutes the primitive Lagrangians, preserves indecomposability, and

    $$
    P_{\tau_kL}(z)=P_L(z+k).
    \tag{5}
    $$

- *$S$ on a set of tori.* Applying $(e_j,f_j)\mapsto(-f_j,e_j)$ for $j\in A$ gives a primitive Lagrangian $S_AL$, indecomposable if and only if $L$ is, with $P_{S_AL}(z)=\pm\prod_{j\in A}z_j\cdot P_L(z')$, where $z_j'=-1/z_j$ for $j\in A$ and $z_j'=z_j$ otherwise.

**The family $\mathcal F$.**
 For $h\in\{\pm1\}^n$ and $N\in\mathbb Z$ let

$$
L_{h,N}=\mathbb Z\,(h\,|\,v)\ \oplus\ \{(0\,|\,w):w\in\mathbb Z^n,\ h\cdot w=0\},\qquad v\in\mathbb Z^n,\ h\cdot v=N .
\tag{6}
$$

The lattice depends on $v$ only through $N$. Changing the sign of the generator $(h\,|\,v)$ replaces $h$ by $-h$ and leaves $h\cdot v$ unchanged, so $L_{h,N}=L_{-h,N}$, and each $N$ carries exactly $2^{n-1}$ lattices. Expanding along the first row gives $P=\pm(z_1+\dots+z_n+N)$. We write $\mathcal F$ for the whole family and $\mathcal F_0$ for the $2^{n-1}$ lattices with $N=0$. In $\mathcal F_0$ with $h=(1,\dots,1)$ the first generator is the boundary relation of a common section and the others equate the circle fibres: these are the boundary relations of a sphere with $n$ holes times a circle [NH26, Sec. 1]. The other $h$ are the same relations with $(e_j,f_j)\mapsto(-e_j,-f_j)$ on some tori, and the lattices with $N\ne0$ are obtained from them by integral translations (Dehn twists). As in [CM22], $L$ does not determine a three-manifold; “sphere with holes times a circle” always refers to the simplest manifold with these boundary relations.

### 2.2 The form factor as a sum over Lagrangians

Let $c>n+1$. The Siegel–Weil formula for the diagonal period matrix $\Omega=\operatorname{diag}(iy_1,\dots,iy_n)$ with real $y_j>0$ reads [MW20, CM22, KY26]

$$
\mathbb E\prod_jZ_m(y_j)=\sum_L|P_L(iy)|^{-c},
\tag{7}
$$

the sum running over all primitive Lagrangians, with absolute convergence.

**Lemma 4.**
Let $(C\ D)$ be a real $n\times2n$ matrix of rank $n$ with $CD^t$ symmetric. Then $\det(C\operatorname{diag}(z)+D)\ne0$ whenever $\operatorname{Im} z_j>0$ for all $j$.

*Proof.*
Let $w\in\mathbb C^n$ with $(C\operatorname{diag}(z)+D)^tw=0$, and put $a=C^tw$, $d=D^tw$, so $d_j=-z_ja_j$. Since $CD^t$ is real symmetric, $\overline{w}^{\,t}CD^tw=\sum_j\bar a_jd_j=-\sum_jz_j|a_j|^2$ is real. Its imaginary part gives $\sum_j\operatorname{Im} z_j\,|a_j|^2=0$, so $a=0$, $d=0$, and $w=0$ because $(C\ D)$ has rank $n$. ∎

**Proposition 5.**
Let $c>n+1$. For $\operatorname{Re} y_j>0$,

$$
\kappa_n(y)=\sum_{L\ {\rm indecomposable}}\bigl[P_L(iy)P_L(-iy)\bigr]^{-c/2},
\tag{8}
$$

where the power is the continuous branch on $\{\operatorname{Re} y_j>0\}$ that is positive for real $y$. The sum converges absolutely and locally uniformly. With $y=\beta+iT$ the absolute value of the term of $L$ is $H_L(T)^{-c}$, where

$$
H_L(T)=\bigl(|P_L(-T+i\beta)|\,|P_L(T+i\beta)|\bigr)^{1/2}.
\tag{9}
$$

*Proof.*
On $\operatorname{Re} y_j\ge b_0>0$ we have $|\prod_jZ_m(y_j)|\le Z_m(b_0)^n$, whose average is finite. By dominated convergence and Morera's theorem $\mathbb E\prod_jZ_m(y_j)$ is holomorphic for $\operatorname{Re} y_j>0$.

$P_L$ has real coefficients, so for real $y$ we have $|P_L(iy)|^2=P_L(iy)P_L(-iy)$. For $y=\beta+iT$ we have $iy=-T+i\beta$ and $-iy=T-i\beta$, and $P_L(T-i\beta)=\overline{P_L(T+i\beta)}$. By Lemma 4 both factors are nonzero. The domain $\{\operatorname{Re} y_j>0\}$ is simply connected, so the branch in the statement exists and is unique, and since $c$ is real the absolute value of the term is $H_L(T)^{-c}$. Local uniform convergence is shown in the proof of Proposition 14 below, which does not use the present proposition. Hence both sides of (7), continued, are holomorphic, and they agree by the identity theorem.

It remains to pass to cumulants; for real $y$ this is [KY26, Sec. 5.1]. If $L$ is split across two partitions of the tori, it is split across their common refinement, because being split across a partition means that the corresponding coordinate projections map $L$ to itself, and products of these projections do too. So $L=\bigoplus_{I\in\pi}L_I$ for a unique finest partition $\pi$, with indecomposable primitive $L_I$; conversely every such direct sum is a primitive Lagrangian. The branches multiply over the blocks, since they do for real $y$. For every nonempty $I\subset\{1,\dots,n\}$ we have $c>|I|+1$, so (7) holds for the tori in $I$ with absolute convergence. Rearranging by $\pi$ gives

$$
\mathbb E\prod_{j\in I}Z_m(y_j)=\sum_{\pi}\ \prod_{J\in\pi}\bigl(\text{sum over indecomposable }L\text{ on }J\bigr),
$$

where $\pi$ runs over the partitions of $I$. This is the moment–cumulant relation, which determines the cumulants uniquely. ∎

## 3. The polynomial of a Lagrangian

We collect the algebra needed for Theorem 2. A *real Lagrangian* is a real $n\times2n$ matrix $(C\ D)$ of rank $n$ with $CD^t$ symmetric. We write $c_j,d_j$ for the columns of $C,D$, put $v_j=z_jc_j+d_j$, and $P(z)=\det(v_1,\dots,v_n)$. For $n\ge2$ write

$$
P(z)=z_1A_1+B_1,\qquad A_1=\frac{\partial P}{\partial z_1},\qquad \Delta_1=\operatorname{Im}(B_1\overline{A_1}),
$$

where $A_1,B_1$ depend on $z'=(z_2,\dots,z_n)$; similarly $A_j=\partial P/\partial z_j$ and $B_j=P-z_jA_j$.

**Lemma 6 (square identities).**
Let $(C\ D)$ be a real Lagrangian, $n\ge2$, and for $2\le j\le n$ let $Q_j=\det(c_j,v_2,\dots,v_{j-1},d_j,v_{j+1},\dots,v_n)$, a polynomial in the $z_k$, $k\ne1,j$. Then, with $z_j=x_j+i\beta_j$,

$$
\Delta_1=\sum_{j=2}^n\beta_j|Q_j|^2,
\tag{10}
$$

$$
Q_j=(-1)^{j-1}\det\bigl(c_1,d_1,(v_k)_{k\ne1,j}\bigr),
\tag{11}
$$

$$
Q_j^2=\frac{\partial P}{\partial z_1}\frac{\partial P}{\partial z_j}-P\,\frac{\partial^2P}{\partial z_1\partial z_j}.
\tag{12}
$$

*Proof.*
*(10).* Define $u\in\mathbb C^n$ by $u^tw=\det(w,v_2,\dots,v_n)$ for all $w$. Then $u^tc_1=A_1$, $u^td_1=B_1$, and for $j\ge2$, $u^tv_j=0$, so $u^td_j=-z_ju^tc_j$. Subtracting $z_j$ times the first column from the $j$-th in $\det(c_j,v_2,\dots,v_n)$ gives $u^tc_j=Q_j$. Since $CD^t=\sum_jc_jd_j^t$ is real symmetric, $\sum_j\overline{(u^tc_j)}(u^td_j)$ is real. Its imaginary part is $\Delta_1-\sum_{j\ge2}\beta_j|Q_j|^2$.

*(11).* Both sides are polynomials, so we may take $z_k=x_k$ real for $k\ne1,j$. Let $W$ be the $n\times(n-2)$ matrix with columns $v_k$, $k\ne1,j$, and write $[a,a']=\det(a,a',W)$. We claim $[c_1,d_1]+[c_j,d_j]=0$. If $\operatorname{rank} W<n-2$ both terms vanish. Otherwise let the rows of the $2\times n$ matrix $U$ be a basis of the orthogonal complement of the columns of $W$. Then $[a,a']=\lambda\det(Ua,Ua')$ with a constant $\lambda\ne0$. For $k\ne1,j$ we have $Ud_k=-x_kUc_k$, so $U c_kd_k^tU^t$ is symmetric. So is $U CD^tU^t$, hence also $(Uc_1)(Ud_1)^t+(Uc_j)(Ud_j)^t$, and the difference of its two off-diagonal entries is $\det(Uc_1,Ud_1)+\det(Uc_j,Ud_j)=0$. Moving the $j$-th column to the second place gives $Q_j=(-1)^{j-2}[c_j,d_j]=(-1)^{j-1}[c_1,d_1]$.

*(12).* $P$, $\partial_1P$, $\partial_jP$ and $\partial_1\partial_jP$ are $(-1)^{j-2}$ times $[v_1,v_j]$, $[c_1,v_j]$, $[v_1,c_j]$ and $[c_1,c_j]$. So the right side of (12) is

$$
[c_1,v_j][v_1,c_j]-[v_1,v_j][c_1,c_j]=[c_1,d_j][d_1,c_j]-[d_1,d_j][c_1,c_j]=-[c_1,d_1][c_j,d_j]=[c_1,d_1]^2 ,
$$

by expanding $v_1,v_j$, by the three-term Plücker relation

$$
[c_1,d_1][c_j,d_j]-[c_1,c_j][d_1,d_j]+[c_1,d_j][d_1,c_j]=0,
$$

and by the claim. ∎

**Lemma 7 (primitivity and factorization).**
Let $L$ be a primitive Lagrangian.

- (i) The coefficients of $P_L$ have greatest common divisor $1$.
- (ii) Let $A$ be a proper nonempty subset of the tori. $L$ is split across $A$ if and only if $P_L=P'(z_A)P''(z_{A^c})$ for some complex polynomials $P',P''$.
- (iii) If $L$ is indecomposable and $n\ge2$, then $P_L$ is irreducible over $\mathbb C$ and depends on every variable, and $Q_j\not\equiv0$ for $2\le j\le n$.

*Proof.*
(i) Let $p$ be a prime. By primitivity the image $\Lambda$ of $L$ in $\mathbb F_p^{2n}$ is a Lagrangian subspace of dimension $n$. We show by induction on $n$ that $P_\Lambda\not\equiv0$ for every $n$-dimensional Lagrangian subspace over a field. For $n=1$, $P_\Lambda=cz_1+d$ with $(c,d)\ne0$. Let $n\ge2$ and $V'=V_{\{2,\dots,n\}}$. If $e_1\in\Lambda$, then $\Lambda=\langle e_1\rangle\oplus(\Lambda\cap V')$ and $P_\Lambda=\pm z_1P_{\Lambda\cap V'}\not\equiv0$. If $e_1\notin\Lambda$, then $\Lambda_0=\Lambda\cap e_1^\perp$ has dimension $n-1$ and projects injectively onto a Lagrangian subspace $\Lambda_1$ of $e_1^\perp/\langle e_1\rangle\simeq V'$. Taking a basis of $\Lambda_0$ and one more vector $\ell\in\Lambda$ we get $P_\Lambda(0,z')=\pm\langle e_1,\ell\rangle P_{\Lambda_1}(z')\not\equiv0$.

(ii) One direction was noted in Section 2. Let $P_L=P'(z_A)P''(z_{A^c})$. By (i) some monomial $\prod_{j\in J}z_j$ has a nonzero coefficient. Apply $S$ on the tori outside $J$. This preserves the hypothesis and the conclusion, and in the new basis $\det C\ne0$. Then $\Sigma=C^{-1}D$ is a rational symmetric matrix and $P_L=\det C\cdot\det(\operatorname{diag}(z)+\Sigma)$. Let $i\in A$, $j\in A^c$. For a product $P'P''$ the right side of (12), with $1$ replaced by $i$, vanishes. By (11) for the real Lagrangian $(I\ \Sigma)$, the minor of $\operatorname{diag}(z)+\Sigma$ without row $i$ and column $j$ vanishes identically. The coefficient of $\prod_{k\ne i,j}z_k$ in it is $\pm\Sigma_{ji}$, so $\Sigma_{ij}=0$. Hence $L\otimes\mathbb Q$ is the direct sum of its intersections with $V_A\otimes\mathbb Q$ and $V_{A^c}\otimes\mathbb Q$. The lattice $(L\cap V_A)\oplus(L\cap V_{A^c})$ is primitive in $V$ and has rank $n$, so it equals $L$.

(iii) If a multiaffine polynomial factors into two nonconstant factors, no variable occurs in both. So a nontrivial factorization of $P_L$, or a variable on which $P_L$ does not depend, gives a factorization as in (ii) with a proper nonempty $A$. If $Q_j\equiv0$, then by (12) $P_L$ divides $\partial_1P_L\,\partial_jP_L$, hence one of the two factors; but these are nonzero and have lower degree in $z_1$ or $z_j$. ∎

**Lemma 8 (reduction).**
Let $L$ be indecomposable, $n\ge2$, and $1\le j\le n$. There are a primitive Lagrangian $L_j$ on the $n-1$ tori other than $j$ and an integer $M_j\ge1$ with $A_j=\pm M_jP_{L_j}$. $A_j$ has no zeros on $\mathbb H^{n-1}$, where $\mathbb H$ is the upper half-plane, and $\operatorname{Im}(B_j/A_j)\ge0$ there. For every primitive Lagrangian $L$, indecomposable or not, $|P_L(x+i\beta)|$ is nondecreasing in each $\beta_j>0$.

*Proof.*
By Section 2, $f_j\notin L$, and by primitivity no nonzero multiple of $f_j$ is in $L$. The $e_j$-component is a map $L\to\mathbb Z$ which is not zero, since otherwise $f_j\in L^\perp=L$. Let its image be $m\mathbb Z$, $m\ge1$, and its kernel $L^0$. In a basis consisting of an element with $e_j$-component $m$ and a basis of $L^0$, the $j$-th column of $C$ is $(m,0,\dots,0)^t$, so $A_j=\pm m\det(\cdots)$, where the determinant is that of the projection $L'$ of $L^0$ to the other tori. The kernel of $L^0\to L'$ is $L\cap\mathbb Z f_j=0$, so $L'$ has rank $n-1$; it is isotropic. Let $L_j$ be the primitive closure of $L'$. Then $A_j=\pm m[L_j:L']P_{L_j}$. Lemma 4 applied to $L_j$ shows that $A_j$ has no zeros. The zero $z_j=-B_j/A_j$ of $P_L$ is not in $\mathbb H$ by Lemma 4, so $\operatorname{Im}(B_j/A_j)\ge0$. Therefore $|P_L|=|A_j|\,|z_j+B_j/A_j|$ is increasing in $\beta_j$. For a decomposable $L$ apply this to every block; blocks of one torus have $|cz_j+d|$, which is nondecreasing. ∎

**Lemma 9 (degree and rank one).**
Let $L$ be a primitive Lagrangian. Then $\deg P_L=\operatorname{rank} C$. If $L$ is indecomposable, $n\ge2$ and $\operatorname{rank} C\le1$, then $\operatorname{rank} C=1$ and there are $g\ge1$, a primitive $h\in\mathbb Z^n$ with all $h_j\ne0$, and $v\in\mathbb Z^n$ such that

$$
L=\mathbb Z\,(gh\,|\,v)\oplus\{(0\,|\,w):h\cdot w=0\},\qquad P_L=\pm\Bigl(g\sum_jh_j^2z_j+h\cdot v\Bigr).
\tag{13}
$$

In particular, if $P_L=\pm(z_1+\dots+z_n+N)$ with $N\in\mathbb Z$, then $L$ is one of the $2^{n-1}$ lattices of $\mathcal F$ with this $N$.

*Proof.*
Let $r=\operatorname{rank} C$. The image of $L\to\mathbb Z^n$, $(u|w)\mapsto u$, is free, so there is a $\mathbb Z$-basis of $L$ such that $C=\binom{C_1}{0}$, $D=\binom{D_1}{D_2}$ with $C_1$ of size $r\times n$ and rank $r$; then $D_2$ has rank $n-r$. Clearly $\deg P_L\le r$. Symmetry of $CD^t$ gives $C_1D_2^t=0$, so the square matrix $(C_1^t\ D_2^t)$ is invertible. Multiplying $C\operatorname{diag}(z)+D$ by it on the right gives a block triangular matrix, and

$$
P_L(z)\,\det(C_1^t\ D_2^t)=\det\bigl(C_1\operatorname{diag}(z)C_1^t+D_1C_1^t\bigr)\det(D_2D_2^t).
$$

At $z_j=\Lambda$ for all $j$ the right side has the coefficient $\det(C_1C_1^t)\det(D_2D_2^t)>0$ at $\Lambda^r$. So $\deg P_L=r$.

Let $L$ be indecomposable and $r\le1$. If $r=0$, then $L$ is the span of the $f_j$, which is split. Let $r=1$. The first row of $C$ is $gh$ with $h$ primitive and $g\ge1$, after choosing its sign. The kernel $\{(0\,|\,w)\in L\}$ of $L\to\mathbb Z^n$, $(u|w)\mapsto u$, is primitive of rank $n-1$ and orthogonal to $h$ by isotropy, so it equals $\{(0\,|\,w):h\cdot w=0\}$. If $h_j=0$, then $f_j\in L$ and $L$ is split. So all $h_j\ne0$. The vector of signed maximal minors of a basis of $h^\perp\cap\mathbb Z^n$ is primitive and proportional to $h$, so it is $\pm h$, and expansion along the first row gives $P_L=\pm\sum_j(gh_jz_j+v_j)h_j$.

If $P_L=\pm(\sum_jz_j+N)$, then $L$ is indecomposable by Lemma 7(ii), since $\sum_jz_j+N$ is irreducible and involves all variables, and $\operatorname{rank} C=1$. By (13), $\pm(g\sum_jh_j^2z_j+h\cdot v)=\pm(\sum_jz_j+N)$. As $gh_j^2>0$ the two signs agree, so $gh_j^2=1$ for all $j$, that is $g=1$ and $h\in\{\pm1\}^n$, and $h\cdot v=N$. ∎

For $x\in\mathbb R^n$ put $D_x=C\operatorname{diag}(x)+D$. For index sets $I,J$ let $(C_I,D_{x,J})$ be the matrix of the columns $I$ of $C$ and $J$ of $D_x$. Complements are taken in $\{1,\dots,n\}$ unless said otherwise.

**Lemma 10 (Cauchy–Binet at real part $x$).**
Let $(C\ D)$ be a real Lagrangian, $x\in\mathbb R^n$ and $\beta_j>0$. For $|I|+|J|=n$,

$$
|\det(C_I,D_{x,J})|=|\det(C_{J^c},D_{x,I^c})| ,
\tag{14}
$$

and

$$
|P(x+i\beta)|^2=\sum_{|I|+|J|=n}\det(C_I,D_{x,J})^2\prod_{i\in I}\beta_i\prod_{k\notin J}\beta_k .
\tag{15}
$$

*Proof.*
$CD_x^t=C\operatorname{diag}(x)C^t+CD^t$ is symmetric, so $G=(C\ D_x)$ is again a real Lagrangian. Let $G'=(-D_x\ C)$. Then $GG'^t=0$ and $G'G'^t=GG^t$. For the $2n\times2n$ matrix $\binom G{G'}$ this gives $|\det\binom G{G'}|=\det(GG^t)$. Permute the columns so that those of $S=I\cup(n+J)$ come first, and write the result as $\begin{pmatrix}a&b\\a'&b'\end{pmatrix}$. From $G'G^t=0$,

$$
\begin{pmatrix}a&b\\a'&b'\end{pmatrix}\begin{pmatrix}a^t&0\\b^t&I\end{pmatrix}=\begin{pmatrix}GG^t&b\\0&b'\end{pmatrix}.
$$

Taking determinants, $|\det a|=|\det b'|$. This is (14), as $a=(C_I,D_{x,J})$ and $b'$ consists of the columns $I^c$ of $-D_x$ and $J^c$ of $C$.

For (15) put $\tilde C=C\operatorname{diag}(\beta)^{1/2}$ and $\tilde D=D_x\operatorname{diag}(\beta)^{-1/2}$. Then $\tilde C\tilde D^t=CD_x^t$ is symmetric, $C\operatorname{diag}(x+i\beta)+D=(\tilde D+i\tilde C)\operatorname{diag}(\beta)^{1/2}$, and $(\tilde D+i\tilde C)(\tilde D+i\tilde C)^*=\tilde C\tilde C^t+\tilde D\tilde D^t$. Take determinants and apply the Cauchy–Binet formula to $(\tilde C\ \tilde D)$. ∎

**Lemma 11 ($\Delta_1$ as a sum of squares of minors).**
Let $(C\ D)$ be a real Lagrangian and $n\ge2$. As polynomials in the variables $x_j,\beta_j$ with $j\ge2$,

$$
\Delta_1=\sum_{\substack{I,J\subset\{2,\dots,n\}\\|I|+|J|=n-2}}\phi_{I,J}(x)^2\prod_{i\in I}\beta_i\prod_{\substack{2\le k\le n\\k\notin J}}\beta_k ,\qquad \phi_{I,J}(x)=\det(c_1,d_1,C_I,D_{x,J}).
\tag{16}
$$

*Proof.*
Compare the coefficients of $\beta_1$ in (15). On the left, $|P|^2=|(x_1+i\beta_1)A_1+B_1|^2$ has the coefficient $2\Delta_1$. On the right $\beta_1$ occurs to the first power if $1\in I\cap J$ or $1\notin I\cup J$. In the first case, with $I=\{1\}\cup I'$ and $J=\{1\}\cup J'$, subtracting $x_1c_1$ from the column $x_1c_1+d_1$ shows that the minor is $\pm\phi_{I',J'}$, and the sum of these terms is the right side of (16). The map $(I,J)\mapsto(J^c,I^c)$ exchanges the two cases and preserves the monomial in $\beta$ and, by (14), the square of the minor. So the two cases contribute equally. ∎

## 4. Proof of Theorem 2

We prove by induction on $n\ge1$:

> $(\mathrm H_n)$ Let $L$ be an indecomposable primitive Lagrangian of $n$ tori with $P_L$ not constant. Then $|P_L(x+i\beta)|\ge\sum_j\beta_j$ for all $x\in\mathbb R^n$ and $\beta_j\ge1$. If $n\ge2$ and all $\beta_j>1$, equality holds only if $P_L=\pm(\sum_jz_j+N)$ with $N\in\mathbb Z$ and $\sum_jx_j=-N$.

For $n\ge2$ the polynomial of an indecomposable $L$ is never constant (Lemma 7). Together with Lemma 9 this gives Theorem 2; that equality does hold in the stated case is clear.

For $n=1$, $P_L=pz_1+q$ with $p\ne0$, and $|P_L|\ge|p|\beta_1\ge\beta_1$. Let $n\ge2$, assume $(\mathrm H_m)$ for $m<n$, and let $L$ be indecomposable.

### Step 1: minimizing over $x_1$

By Lemma 8, $A_1$ has no zeros on $\mathbb H^{n-1}$ and $\Delta_1\ge0$, so

$$
|P|=|A_1|\,\Bigl|z_1+\frac{B_1}{A_1}\Bigr|\ \ge\ |A_1|\Bigl(\beta_1+\operatorname{Im}\frac{B_1}{A_1}\Bigr)=\beta_1|A_1|+\frac{\Delta_1}{|A_1|}.
\tag{17}
$$

Also $A_1=\pm k_1P_{L_1}$ with an integer $k_1\ge1$ and a primitive Lagrangian $L_1$ on the tori $2,\dots,n$. Decompose $L_1$ into indecomposable blocks. Let $\Theta\subset\{2,\dots,n\}$ be the set of tori that form a block by themselves with constant polynomial $\pm1$, and let $G_1,\dots,G_r$ ($r\ge0$) be the other blocks, with polynomials $F_\alpha=F_\alpha(z_{G_\alpha})$. Then

$$
\{2,\dots,n\}=\Theta\sqcup G_1\sqcup\dots\sqcup G_r,\qquad A_1=\epsilon k_1F,\qquad F=\prod_{\alpha=1}^rF_\alpha,\qquad \epsilon=\pm1 .
$$

Each $F_\alpha$ is nonconstant and has coprime integer coefficients, and it is irreducible: for $|G_\alpha|\ge2$ by Lemma 7(iii), for $|G_\alpha|=1$ because it is linear. By the induction hypothesis

$$
a_\alpha:=|F_\alpha(z_{G_\alpha})|\ \ge\ \sigma_\alpha:=\sum_{j\in G_\alpha}\beta_j\ \ge1 .
\tag{18}
$$

### Step 2: the tori in $\Theta$, and the case $r=0$

Let $t\in\Theta$. Then $\partial_1\partial_tP=\partial_tA_1=0$, and (12) reads $Q_t^2=A_1A_t$. Both $A_1$ and $A_t$ are nonzero and multiaffine, so neither is divisible by the square of a nonconstant polynomial. As their product is a square, they have the same irreducible factors. Since $F$ has coprime coefficients, $A_t=\pm k_tF$ with an integer $k_t\ge1$. Since $Q_t$ has real coefficients, the sign is $\epsilon$. Hence

$$
A_t=\epsilon k_tF,\qquad |Q_t|^2=k_1k_t|F|^2\qquad(t\in\Theta),
\tag{19}
$$

and

$$
P=\epsilon\,\ell\,F+B,\qquad \ell=k_1z_1+\sum_{t\in\Theta}k_tz_t ,
\tag{20}
$$

where $B$ has integer coefficients and depends only on the variables in $G_1\cup\dots\cup G_r$, because $\partial_1B=\partial_tB=0$.

If $r=0$, then $F=1$ and $B$ is an integer. So $P=\epsilon(\sum_jk_jz_j+N)$ with $k_j\ge1$, and $|P|\ge\sum_jk_j\beta_j\ge\sum_j\beta_j$, with equality only if all $k_j=1$ and $\sum_jx_j=-N$.

### Step 3: the blocks $G_\alpha$

Let $r\ge1$, $1\le\alpha\le r$ and $j\in G_\alpha$. Inserting (20) into (12), the terms with $\ell$ cancel and

$$
Q_j^2=A_1\,\partial_jP-P\,\partial_jA_1=\epsilon k_1\bigl(F\,\partial_jB-B\,\partial_jF\bigr).
\tag{21}
$$

The product $\prod_{\gamma\ne\alpha}F_\gamma$ divides $F$ and $\partial_jF$, hence $Q_j^2$. It is a product of irreducible polynomials in disjoint sets of variables, with coprime coefficients. So by Gauss's lemma it divides $Q_j$ in $\mathbb Z[z]$:

$$
Q_j=R_j\prod_{\gamma\ne\alpha}F_\gamma ,\qquad R_j\in\mathbb Z[z_{G_\alpha\setminus\{j\}}],\qquad R_j\not\equiv0 .
\tag{22}
$$

For the variables in $R_j$: the right side of (21) does not involve $z_1$ or $z_t$ with $t\in\Theta$, $Q_j$ is multiaffine and does not involve $z_j$, and $\prod_{\gamma\ne\alpha}F_\gamma$ already has degree one in every variable of the other blocks. That $R_j\not\equiv0$ is Lemma 7(iii). Comparing the greatest common divisors of the coefficients in (21),

$$
k_1\ \text{ divides }\ \delta_j^2,\qquad \delta_j:=\gcd\text{ of the coefficients of }R_j .
\tag{23}
$$

Put

$$
E_\alpha=\frac1{k_1}\sum_{j\in G_\alpha}\beta_j|R_j|^2 ,
$$

a function of $x_{G_\alpha}$ and $\beta_{G_\alpha}$. By (10), (19) and (22),

$$
\Delta_1=k_1\Bigl(\sum_{t\in\Theta}k_t\beta_t\Bigr)\prod_\gamma|F_\gamma|^2+k_1\sum_{\delta=1}^rE_\delta\prod_{\gamma\ne\delta}|F_\gamma|^2 .
\tag{24}
$$

**Claim.**
 $E_\alpha\ge\sum_{v\in G_\alpha}\beta_v=\sigma_\alpha$ for every $\alpha$, all $x_{G_\alpha}$ and all $\beta_{G_\alpha}\in[1,\infty)^{G_\alpha}$.

**Proof of the claim.**
 The idea is to extract $E_\alpha$ from the identity (24) $=$ (16) by a special choice of the other variables, and then to keep only minors that do not depend on $x$.

For $\gamma\ne\alpha$ choose $I_\gamma\subset G_\gamma$ such that the monomial $\prod_{i\in I_\gamma}z_i$ has a nonzero coefficient $\varphi_\gamma$ in $F_\gamma$. Put $J_\gamma=G_\gamma\setminus I_\gamma$ and

$$
Y=\bigcup_{\gamma\ne\alpha}I_\gamma,\qquad W=\Theta\cup\bigcup_{\gamma\ne\alpha}J_\gamma .
$$

Both expressions for $\Delta_1$ are polynomials in $(x_j,\beta_j)_{j\ge2}$. In both set

$$
x_k=0\ (k\notin G_\alpha),\qquad \beta_w=0\ (w\in W),\qquad \beta_i=\Lambda\ (i\in Y),
$$

and compare the coefficients of $\Lambda^{2|Y|}$.

*Left side, (24).* The first term vanishes since $\beta_t=0$ for $t\in\Theta$. After the substitution $|F_\gamma|^2$ has degree at most $2|I_\gamma|$ in $\Lambda$ for $\gamma\ne\alpha$, and its coefficient at $\Lambda^{2|I_\gamma|}$ is $\varphi_\gamma^2$, because the only monomial of $F_\gamma$ of degree $|I_\gamma|$ in the variables $z_{I_\gamma}$ alone is $\prod_{i\in I_\gamma}z_i$. In the term with $\delta\ne\alpha$, $\beta_j|R_j|^2$ vanishes for $j\in J_\delta$ and has degree at most $1+2(|I_\delta|-1)$ for $j\in I_\delta$. So this term has degree at most $2|Y|-1$. The term $\delta=\alpha$ gives the coefficient $k_1E_\alpha\prod_{\gamma\ne\alpha}\varphi_\gamma^2$.

*Right side, (16).* A term vanishes unless $I\cap W=\emptyset$ and $W\subset J$. In the remaining terms the exponent of $\Lambda$ is $|I\cap Y|+|Y\setminus J|\le2|Y|$, with equality only if $Y\subset I$ and $Y\cap J=\emptyset$. So $I=Y\cup I'$ and $J=W\cup J'$ with $I',J'\subset G_\alpha$ and $|I'|+|J'|=n-2-|Y|-|W|=|G_\alpha|-1$. Altogether

$$
k_1E_\alpha\prod_{\gamma\ne\alpha}\varphi_\gamma^2=\sum_{\substack{I',J'\subset G_\alpha\\|I'|+|J'|=|G_\alpha|-1}}\phi_{Y\cup I',\,W\cup J'}(x)^2\prod_{i\in I'}\beta_i\prod_{k\in G_\alpha\setminus J'}\beta_k ,
\tag{25}
$$

where $x_k=0$ for $k\notin G_\alpha$.

For each $v\in G_\alpha$ choose a monomial $\prod_{i\in I_v}z_i$, $I_v\subset G_\alpha\setminus\{v\}$, with a nonzero coefficient $\rho_v$ in $R_v$ and with $I_v$ *maximal under inclusion*. Put $J_v=G_\alpha\setminus(\{v\}\cup I_v)$. The pairs $(I_v,J_v)$ are different for different $v$, since $I_v\cup J_v=G_\alpha\setminus\{v\}$, and they occur in (25). Expanding the columns $x_jc_j+d_j$, $j\in J_v$,

$$
\phi_{Y\cup I_v,\,W\cup J_v}(x)=\sum_{K\subset J_v}\ \prod_{j\in K}x_j\ \det\bigl(c_1,d_1,C_{Y\cup I_v\cup K},D_{W\cup(J_v\setminus K)}\bigr)
$$

up to signs of the individual terms. By (11) the determinant for $K$ is, up to sign, the coefficient of $\prod_{i\in Y\cup I_v\cup K}z_i$ in $Q_v$, which by (22) is $\prod_{\gamma\ne\alpha}\varphi_\gamma$ times the coefficient of $\prod_{i\in I_v\cup K}z_i$ in $R_v$. For $K\ne\emptyset$ the latter vanishes because $I_v$ is maximal. So the dependence on $x$ disappears:

$$
\phi_{Y\cup I_v,\,W\cup J_v}(x)^2=\rho_v^2\prod_{\gamma\ne\alpha}\varphi_\gamma^2 .
$$

The weight of this term in (25) is $\prod_{i\in I_v}\beta_i\prod_{k\in I_v\cup\{v\}}\beta_k=\beta_v\prod_{i\in I_v}\beta_i^2\ge\beta_v$. All terms of (25) are nonnegative. Keeping only the pairs $(I_v,J_v)$,

$$
E_\alpha\ \ge\ \sum_{v\in G_\alpha}\frac{\rho_v^2}{k_1}\,\beta_v .
$$

By (23), $k_1$ divides $\delta_v^2$, which divides $\rho_v^2\ne0$. So $\rho_v^2/k_1\ge1$, and the claim follows.

### Step 4: conclusion for $r\ge1$

Insert (24) and $|A_1|=k_1\prod_\alpha a_\alpha$ into (17). With $\sigma_0=\beta_1+\sum_{t\in\Theta}\beta_t\le k_1\beta_1+\sum_{t\in\Theta}k_t\beta_t$ and the claim,

$$
|P|\ \ge\ \Phi:=\sigma_0\prod_{\alpha=1}^ra_\alpha+\sum_{\alpha=1}^r\frac{\sigma_\alpha}{a_\alpha}\prod_{\gamma\ne\alpha}a_\gamma ,\qquad a_\alpha\ge\sigma_\alpha\ge1,\quad\sigma_0\ge1 .
$$

We show $\Phi\ge\sigma_0+\sigma_1+\dots+\sigma_r=\sum_j\beta_j$, with strict inequality if all $\beta_j>1$.

*$r=1$.* Here $\Phi-\sigma_0-\sigma_1=(a_1-1)(\sigma_0-\sigma_1/a_1)$. The first factor is nonnegative and the second is at least $\sigma_0-1\ge0$. If all $\beta_j>1$, then $a_1\ge\sigma_1>1$ and $\sigma_0>1$, and the product is positive.

*$r\ge2$.* Order the blocks so that $a_1\ge a_2\ge\dots\ge a_r$. For $\alpha\ge2$ we have $\prod_{\gamma\ne\alpha}a_\gamma\ge a_1\ge a_\alpha$, so the $\alpha$-th term of the sum is at least $\sigma_\alpha$. Let $q=\prod_{\gamma\ge2}a_\gamma\ge1$. It remains to compare $\sigma_0a_1q+\sigma_1q/a_1$ with $\sigma_0+\sigma_1$. If $a_1\le q$, then $\sigma_1q/a_1\ge\sigma_1$ and $\sigma_0a_1q\ge\sigma_0$, the latter strictly if all $\beta_j>1$. If $a_1>q$, then $\sigma_1\le a_1$ gives $\sigma_1(a_1-q)/a_1\le a_1-q$, and with $\sigma_0\ge1$

$$
\sigma_0a_1q+\sigma_1\frac q{a_1}-\sigma_0-\sigma_1\ \ge\ (a_1q-1)-(a_1-q)=(a_1+1)(q-1)\ \ge0 ,
$$

strictly if all $\beta_j>1$, since then $q\ge a_2\ge\sigma_2>1$.

So for $r\ge1$ the inequality holds, and it is strict when all $\beta_j>1$. This completes the induction. ∎

**Remark 12.**
If some $\beta_j=1$ there are more cases of equality. For $P=z_1(z_2+z_3)-1$ and $\beta_1=1$, equality holds at $x=0$ for all $\beta_2,\beta_3\ge1$.

## 5. The gap and the uniform tail

**Proposition 13 (explicit gap).**
Let $n\ge2$, $\beta_j>0$, and let $L$ be indecomposable.

- (i) If $b>1$, all $\beta_j\ge b$ and $L\notin\mathcal F$, then $|P_L(x+i\beta)|\ge|\beta|+(b-1)\min(1,b-1)$ for all $x\in\mathbb R^n$.
- (ii) If $\sum_jT_j=0$ and $L\in\mathcal F$ has the constant term $N$, then $H_L(T)=\sqrt{|\beta|^2+N^2}$.

*Proof.*
(i) Fix $j$ and put $q=\operatorname{Im}(B_j/A_j)\ge0$ (Lemma 8). Apply Theorem 2 at the point where $z_k=x_k+i\beta_k$ for $k\ne j$ and $z_j=-\operatorname{Re}(B_j/A_j)+i$. It gives $|A_j|(1+q)\ge1+\sum_{k\ne j}\beta_k$. At the original point $|P_L|\ge|A_j|(\beta_j+q)=|A_j|(\beta_j-1)+|A_j|(1+q)$, so

$$
|P_L(x+i\beta)|\ \ge\ |\beta|+(|A_j|-1)(\beta_j-1)\qquad\text{for every }j .
\tag{26}
$$

Now $A_j=\pm M_jP_{L_j}$. Decompose $L_j$ into blocks. A block of at least two tori has absolute value at least $2b$ by Theorem 2. A block of one torus has $|cz_k+d|\ge b$ if $c\ne0$, and $1$ if $c=0$. So either $|A_j|\ge b$, or all blocks are constant and $|A_j|=M_j$ is an integer. Hence $|A_j|\ge\min(2,b)$, unless $A_j$ is identically $\pm1$. If $|A_j|\ge\min(2,b)$ for some $j$, then (26) gives the claim. If every $A_j$ is identically $\pm1$, then $P_L=\sum_j\pm z_j+{}$const has degree one. In (13) all coefficients of the $z_j$ have the same sign, so $gh_j^2=1$ for all $j$, and $L\in\mathcal F$.

(ii) The two factors in (9) are $|\mp\sum_jT_j+i|\beta|+N|=\sqrt{|\beta|^2+N^2}$. ∎

The uniformity in $x$ costs nothing here because the real part of $z_j$ is chosen anew, at its worst value, in every application of Theorem 2. For $n=2$, $P=z_1z_2-1$ and $\beta=(b,b)$ one has $|P|=1+b^2=2b+(b-1)^2$ at $x=0$. So for $1<b\le2$ and $n=2$ the gap in (i) cannot be enlarged.

**Proposition 14 (uniform tail).**
Let $c_0>n+1$ and $b>0$. The sum $E(x,\beta)=\sum_L|P_L(x+i\beta)|^{-c_0}$ over all primitive Lagrangians converges, and on $x\in\mathbb R^n$, $\beta_j\ge b$ it is bounded by $\mathcal K(n,c_0,b)=\max_{x\in[0,1]^n}E(x,(b,\dots,b))$. Moreover $\sum_LH_L(T)^{-c_0}\le\mathcal K$ for all $T\in\mathbb R^n$. Consequently, if $H_L(T)\ge\mu>0$ for all $L$ in a set $\mathcal S$, then for $c\ge c_0$

$$
\sum_{L\in\mathcal S}H_L(T)^{-c}\ \le\ \mathcal K\,\mu^{-(c-c_0)} .
\tag{27}
$$

*Proof.*
Let $H(L)=\det(CC^t+DD^t)^{1/2}=|P_L(i,\dots,i)|$. The sum $\sum_LH(L)^{-c_0}$ is the Siegel–Eisenstein series of degree $n$ at $\Omega=iI$ with parameter $s=c_0/2$. It converges for $s>(n+1)/2$ [CM22, App. B].

Let $\mathcal C\subset\mathbb H^n$ be compact. The ratio $|\det(C\operatorname{diag}(z)+D)|/\det(CC^t+DD^t)^{1/2}$ does not change under $(C\ D)\mapsto g(C\ D)$, $g\in GL_n(\mathbb R)$. So it is a continuous function on the product of $\mathcal C$ with the Grassmannian of real Lagrangian subspaces, which is compact, and it is positive by Lemma 4. Hence there is $\varepsilon_{\mathcal C}>0$ with

$$
|P_L(z)|\ge\varepsilon_{\mathcal C}H(L)\qquad\text{for all }L\text{ and }z\in\mathcal C .
\tag{28}
$$

So $E$ converges uniformly on compact sets and is continuous. By (5),

$$
E(x+k,\beta)=\sum_L|P_{\tau_kL}(x+i\beta)|^{-c_0}=E(x,\beta)\qquad(k\in\mathbb Z^n),
$$

because $\tau_k$ permutes the Lagrangians. By Lemma 8, $E(x,\beta)\le E(x,(b,\dots,b))$. This proves the first bound. By the inequality of arithmetic and geometric means

$$
H_L(T)^{-c_0}\le\tfrac12\bigl(|P_L(-T+i\beta)|^{-c_0}+|P_L(T+i\beta)|^{-c_0}\bigr);
$$

summing over $L$ gives the second. With (28) the same estimate shows that the terms of (8) are dominated on compact sets by a convergent series, which was needed in Proposition 5. The last statement follows from $H_L^{-c}\le\mu^{-(c-c_0)}H_L^{-c_0}$. ∎

*Proof of Theorem 1.*
For $L\in\mathcal F_0$ we have $P_L(iy)P_L(-iy)=(\sum_jy_j)^2$. On $\operatorname{Re} y_j>0$ the sum $\sum_jy_j$ stays in the right half-plane, so the branch in Proposition 5 is $(\sum_jy_j)^{-c}$ with the principal value. For $\sum_jT_j=0$ this is $|\beta|^{-c}$, without a phase. The $2^{n-1}$ lattices of $\mathcal F_0$ give the main term. For each $N\ge1$ the $2^n$ lattices of $\mathcal F$ with constant term $\pm N$ contribute at most $2^n(|\beta|^2+N^2)^{-c/2}$, by Proposition 13(ii). The remaining indecomposable $L$ have $H_L(T)\ge|\beta|+g$ by Proposition 13(i), and (27) bounds their sum. This is (2). For the asymptotic form multiply by $|\beta|^c$. The first term becomes at most

$$
2^n\Bigl(\frac{|\beta|^2}{|\beta|^2+1}\Bigr)^{c/2}\sum_{N\ge1}\Bigl(\frac{|\beta|^2+1}{|\beta|^2+N^2}\Bigr)^{c_0/2},
$$

and the second $\mathcal K|\beta|^{c_0}\bigl(|\beta|/(|\beta|+g)\bigr)^{c-c_0}$. ∎

**Remark 15 (size of the corrections).**
For $\sum_jT_j=0$ we have $P_L(iy)P_L(-iy)=|\beta|^2+1$ for the lattices with $N=\pm1$. They give a relative correction of exactly

$$
2\,(1+|\beta|^{-2})^{-c/2}.
$$

 It is small only for $c\gg|\beta|^2$, so $\rho$ is not uniform in $\beta$. The theorem is about $c\to\infty$ at fixed $\beta$.

**Remark 16 ($\beta_j=1$).**
The hypothesis $b>1$ cannot be dropped in Proposition 13. At $\beta_j=1$, $T=0$ and $n\ge3$ there are $2^{2n-1}$ indecomposable lattices of height $n$ [NH26, Thm. 1], not $2^{n-1}$, and as $T\to0$ the heights of the additional ones tend to $n$.

## 6. High temperature

Now some or all $\beta_j$ are below $1$. By modular invariance other terms can be larger than those of $\mathcal F_0$.

### 6.1 The dual term

Take all $\beta_j=\beta$, $n\ge3$ and $\sum_jT_j=0$. Applying $S$ to all tori turns the lattices of $\mathcal F_0$ into $2^{n-1}$ others, with polynomial $\pm e_{n-1}(z)$, the elementary symmetric polynomial of degree $n-1$. Each contributes $e_{n-1}(y)^{-c}$ to $\kappa_n$, with the branch continued from $T=0$. At $T=0$ this is $(n\beta^{n-1})^{-c}$, which for $\beta<1$ exceeds $(n\beta)^{-c}$.

**Proposition 17 (when the dual term gives way).**
Let $n\ge3$, $\beta>0$ and $T\in W_0$, and let $\tau_1,\dots,\tau_{n-1}$ be the (real) zeros of the derivative of $\prod_j(x-T_j)$. Then $\sum_a\tau_a=0$, $\sum_a\tau_a^2=\frac{n-2}n\sum_jT_j^2$, and:

- (i) $|e_{n-1}(\beta+iT)|=n\prod_{a=1}^{n-1}(\beta^2+\tau_a^2)^{1/2}$.
- (ii) Let $\beta<1$. The dual term and the plateau term have equal absolute values if and only if $\prod_a(\beta^2+\tau_a^2)=\beta^2$. On every ray $T=t\theta$, $\theta\in W_0\setminus\{0\}$, $t\ge0$, this happens for exactly one $t$; before it the dual term is larger, after it the plateau term.
- (iii) At this point $\frac{n(n-1)}{n-2}\bigl(\beta^{2/(n-1)}-\beta^2\bigr)\le\sum_jT_j^2\le\frac n{n-2}\,\beta^2\bigl(\beta^{-2(n-2)}-1\bigr)$.
- (iv) If $\beta\ge1$ and $T\ne0$, then $|e_{n-1}(\beta+iT)|>n\beta$.

*Proof.*
(i) Let $p(x)=\prod_j(x-T_j)$ and $f(\beta)=\prod_j(\beta+iT_j)=(-i)^np(i\beta)$. Then $e_{n-1}(\beta+iT)=f'(\beta)=(-i)^{n-1}p'(i\beta)=n(-i)^{n-1}\prod_a(i\beta-\tau_a)$. The zeros of $p$ are real, so by Rolle's theorem those of $p'$ are real too. The coefficients of $p'$ give $e_1(\tau)=\frac{n-1}ne_1(T)=0$ and $e_2(\tau)=\frac{n-2}ne_2(T)$, hence the sum of squares.
(ii) Under $T=t\theta$ the $\tau_a$ scale with $t$ and are not all zero. So the left side increases strictly from $\beta^{2(n-1)}<\beta^2$ to infinity.
(iii) The lower bound follows from $\beta^2\le\bigl(\beta^2+\frac1{n-1}\sum_a\tau_a^2\bigr)^{n-1}$, the upper from $\beta^2\ge\beta^{2(n-1)}+\beta^{2(n-2)}\sum_a\tau_a^2$.
(iv) $n\prod_a(\beta^2+\tau_a^2)^{1/2}>n\beta^{n-1}\ge n\beta$. ∎

For $n=3$ we have $\tau=\pm\bigl(\frac16\sum_jT_j^2\bigr)^{1/2}$, $e_2(y)=3\beta^2+\frac12\sum_jT_j^2$ is real and positive, and the exchange is at

$$
\tfrac12(T_1^2+T_2^2+T_3^2)=3\beta(1-\beta).
$$

For $n=2$ applying $S$ to both tori maps $\mathcal F_0$ to itself, and there is no separate dual term.

### 6.2 Exceptional directions

Comparing the two terms of Proposition 17 is not enough, because $S$ can be applied to some of the tori only.

**Proposition 18 (terms that never give way).**
Let $I$ be a proper nonempty subset of $\{1,\dots,n\}$ and $n\ge3$. There are indecomposable primitive Lagrangians with

$$
P_L=\pm\Bigl(\sum_{i\in I}z_i\cdot\sum_{k\in I^c}z_k-1\Bigr).
\tag{29}
$$

Let all $\beta_j=\beta$. At all $T$ with $\sum_{i\in I}T_i=\sum_{k\in I^c}T_k=0$ their terms in $\kappa_n$ are $\bigl(1+|I||I^c|\beta^2\bigr)^{-c}$, positive and independent of $T$. They exceed the plateau term $(n\beta)^{-c}$, exponentially in $c$, if and only if $\beta$ lies strictly between $1/|I|$ and $1/|I^c|$. For $n=3$, $I=\{1,2\}$ and $T=(t,-t,0)$ there are at least four such lattices, with terms $(1+2\beta^2)^{-c}$ that exceed $(3\beta)^{-c}$ for $\frac12<\beta<1$ and all $t$.

*Proof.*
Fix $i_0\in I$ and $k_0\in I^c$. Let $L$ be generated by $\sum_{i\in I}e_i+f_{k_0}$, $\sum_{k\in I^c}e_k+f_{i_0}$, the differences $f_i-f_{i_0}$ ($i\in I\setminus\{i_0\}$) and $f_k-f_{k_0}$ ($k\in I^c\setminus\{k_0\}$). These are $n$ vectors, linearly independent modulo every prime, and one checks that they are isotropic; so $L$ is a primitive Lagrangian. Eliminating the columns with the differences leaves $P_L=\pm\det\begin{pmatrix}Z_I&1\\1&Z_{I^c}\end{pmatrix}$, where $Z_I=\sum_{i\in I}z_i$. If $L$ were split, $P_L$ would be a product $P'(z_A)P''(z_{A^c})$. The constant term $-1$ is nonzero, so both factors have nonzero constant terms. They involve disjoint sets of variables and $P_L$ has no linear terms, so neither factor has linear terms. Since $\deg P_L=2$, one of the factors is constant. This contradicts that $P_L$ depends on all variables.

For $y=\beta+iT$ with vanishing partial sums, $P_L(iy)P_L(-iy)=\bigl(1+\sum_Iy_i\sum_{I^c}y_k\bigr)^2=(1+|I||I^c|\beta^2)^2$. This holds on the whole subspace, which is connected and contains $T=0$, so the branch is the positive one. The comparison with $n\beta$ is $1+|I||I^c|\beta^2-n\beta=(1-|I|\beta)(1-|I^c|\beta)$. For $n=3$ the four lattices are obtained from the four lattices of $\mathcal F_0$ by applying $S$ to the third torus. ∎

These terms have a simple reading, which we offer as an interpretation and not as a theorem. When $T_1+T_2=0$ and $T_3=0$, the phases cancel separately in the groups $\{1,2\}$ and $\{3\}$. Treat the group $\{1,2\}$ as one boundary at inverse temperature $\beta_1'=2\beta$ and $\{3\}$ as another at $\beta_2'=\beta$. Then $1+2\beta^2=1+\beta_1'\beta_2'$ is the $S$-dual term of a two-point function, that of the polynomial $z_1z_2-1$. So besides the contribution with all three levels equal there is a connected one in which the levels are aligned within each group and the two groups are connected through this $S$-dual term. It survives at all times only when a partial sum of the times vanishes. At low temperature it is hidden below the plateau, by Theorem 1.

### 6.3 Finitely many lattices for all times

The set of lattices whose height is below a given bound at *some* time is finite. This follows from a form of $P_L$ in which the time enters linearly.

**Lemma 19 (rank form).**
Let $L$ be a primitive Lagrangian with $r=\operatorname{rank} C\ge1$, and let $U\subset\mathbb Q^n$ be the row space of $C$. Let the rows of the $r\times n$ matrix $M$ be a basis of $U\cap\mathbb Z^n$, and let $v_1,\dots,v_n\in\mathbb Z^r$ be the columns of $M$. There are a symmetric rational $r\times r$ matrix $A$ and an integer $q\ge1$ such that $qA$ is integral and

$$
P_L(z)=\pm\,q\,\det\Bigl(A+\sum_{j=1}^nz_jv_jv_j^t\Bigr).
\tag{30}
$$

$L$ is determined by $M$ and $A$.

*Proof.*
Let $K=\{(0\,|\,w)\in L\}$. By isotropy its elements have $w\in U^\perp$. As $K$ is primitive and has rank $n-r$, it consists of all $(0\,|\,w)$ with $w\in U^\perp\cap\mathbb Z^n$. Every $(u|w)\in L\otimes\mathbb Q$ has $u=kM$ with a unique row vector $k\in\mathbb Q^r$. Given $k$, $w$ is determined up to $U^\perp$, so $wM^t$ depends only on $k$, and linearly: $wM^t=kA$ with a rational $r\times r$ matrix $A$. For two elements of $L\otimes\mathbb Q$ isotropy says $u'\cdot w=u\cdot w'$, that is $kAk'^t=k'Ak^t$, so $A$ is symmetric. By dimension,

$$
L\otimes\mathbb Q=\{(kM\,|\,w):\ k\in\mathbb Q^r,\ w\in\mathbb Q^n,\ wM^t=kA\},
\tag{31}
$$

and $L$ is the set of integral points of this space. So $M$ and $A$ determine $L$.

An integral point has $k\in\mathbb Z^r$, because $M$ is primitive, and $kA\in\mathbb Z^r$. Conversely, let $k$ and $kA$ be integral. Since $M$ is primitive, $w\mapsto wM^t$ maps $\mathbb Z^n$ onto $\mathbb Z^r$, so there is $w\in\mathbb Z^n$ with $(kM\,|\,w)\in L$. So the $k$ that occur form the group $\{k\in\mathbb Z^r:kA\in\mathbb Z^r\}$. Let $q$ be its index in $\mathbb Z^r$. It is the order of the image of $\mathbb Z^r$ in $(\mathbb Q/\mathbb Z)^r$ under $k\mapsto kA$, so $qkA$ is integral for all $k\in\mathbb Z^r$, and $qA$ is integral.

Let $k_1,\dots,k_r$ be a basis of this group and $\kappa$ the matrix with these rows; $|\det\kappa|=q$. Choose $w_a\in\mathbb Z^n$ with $(k_aM\,|\,w_a)\in L$. Together with a basis $(0\,|\,w'_b)$ of $K$ these vectors form a basis of $L$. Since $M$ is primitive, there is a unimodular matrix $N=(M^t\ N_2)$. Multiply $C\operatorname{diag}(z)+D$ in this basis by $N$ on the right. The upper left block is $\kappa\bigl(M\operatorname{diag}(z)M^t+A\bigr)$. The lower rows are $w'_bN=(0,\,w'_bN_2)$. The $w'_b$ span a primitive lattice, so the square matrix of the $w'_bN_2$ has determinant $\pm1$. This gives (30), as $M\operatorname{diag}(z)M^t=\sum_jz_jv_jv_j^t$. ∎

For $L$ as in the lemma, $\beta_j>0$ and $T\in\mathbb R^n$ put

$$
G=\sum_j\beta_jv_jv_j^t,\quad d=q\det G,\quad X=G^{-1/2}AG^{-1/2},\quad Y(T)=G^{-1/2}\Bigl(\sum_jT_jv_jv_j^t\Bigr)G^{-1/2}.
$$

$G$ is positive definite because $M$ has rank $r$. We write $\|\cdot\|_F$ for the Frobenius norm. A change of the basis $M$ conjugates $X$ and $Y(T)$ by one orthogonal matrix and does not change $d$.

**Lemma 20 (height in rank form).**
For all $T\in\mathbb R^n$,

$$
\Bigl(\frac{H_L(T)}d\Bigr)^4=\det\bigl(I+(X+Y(T))^2\bigr)\,\det\bigl(I+(X-Y(T))^2\bigr) .
\tag{32}
$$

So $H_L(T)\ge d$, and if $H_L(T)\le h$ then

$$
\|X\|_F^2+\|Y(T)\|_F^2\ \le\ \tfrac12\Bigl(\Bigl(\frac hd\Bigr)^4-1\Bigr).
\tag{33}
$$

For every $h>0$ there are only finitely many primitive Lagrangians $L$ with $H_L(T)\le h$ for some $T\in\mathbb R^n$.

*Proof.*
By (30), $|P_L(\pm T+i\beta)|=q\,\bigl|\det\bigl(G^{1/2}(X\pm Y(T)+iI)G^{1/2}\bigr)\bigr|=d\,\det\bigl(I+(X\pm Y(T))^2\bigr)^{1/2}$, since $X\pm Y(T)$ is real symmetric. With (9) this is (32). For a real symmetric matrix $\mathsf K$ with eigenvalues $\lambda_i$ we have $\det(I+\mathsf K^2)=\prod_i(1+\lambda_i^2)\ge1+\|\mathsf K\|_F^2$. So the right side of (32) is at least

$$
1+\|X+Y(T)\|_F^2+\|X-Y(T)\|_F^2=1+2\|X\|_F^2+2\|Y(T)\|_F^2 ,
$$

which gives (33).

There is one $L$ with $r=0$. Let $r\ge1$ and $H_L(T)\le h$ for some $T$. Then $q\det G=d\le h$. By the Cauchy–Binet formula $\det G=\sum_{|I|=r}(\det M_I)^2\prod_{i\in I}\beta_i$, where $M_I$ consists of the columns $I$ of $M$. So $\det G\le h$ leaves finitely many values for the maximal minors of $M$. These determine $U$, so there are finitely many $U$; fix a basis $M$ for each. As $\det G$ is bounded below for the finitely many $M$, there are finitely many $q$. By (33), $X$ is bounded, hence $A=G^{1/2}XG^{1/2}$ is bounded, and $qA$ is integral. So there are finitely many $A$, and $M$ and $A$ determine $L$. ∎

The bound (33) controls $X$, which does not depend on the time, together with $Y(T)$. This is what makes the list independent of $T$.

### 6.4 Proof of Theorem 3, with explicit constants

For a subspace $U\subset\mathbb Q^n$ of dimension $r\ge2$ choose $M$ and $v_j$ as in Lemma 19 and put

$$
S_U=\Bigl\{T\in W_0:\ \sum_jT_jv_jv_j^t=0\Bigr\}.
\tag{34}
$$

This is the kernel of $Y$ on $W_0$, and a proper subspace: if $W_0\subset\ker Y$, then all $v_jv_j^t$ are equal, all $v_j$ are equal up to sign, and $r\le1$. Let $s_U>0$ be the smallest nonzero singular value of the linear map $T\mapsto Y(T)$ on $W_0$, with the Euclidean norm on $W_0$ and the Frobenius norm on the matrices. Neither $S_U$ nor $s_U$ depends on the choice of $M$. By the last part of the proof of Lemma 20 there are finitely many $U$ with $\dim U\ge2$ and $\det G\le2|\beta|$. Let the $S_i$ be the spaces $S_U$ of these $U$, and let

$$
R=1+\max_U\ \frac1{s_U}\biggl(\frac12\Bigl(\Bigl(\frac{2|\beta|}{\det G}\Bigr)^4-1\Bigr)\biggr)^{1/2},
\tag{35}
$$

where the maximum runs over the same $U$ and is $0$ if there are none.

Let $T\in W_0$ have distance at least $R$ from every $S_i$. We show that every indecomposable $L\notin\mathcal F_0$ satisfies

$$
H_L(T)\ \ge\ \min\Bigl(2|\beta|,\ |\beta|+3\min_j\beta_j,\ \sqrt{|\beta|^2+1}\Bigr)\ >\ |\beta| .
\tag{36}
$$

Then (27), with a fixed $c_0>n+1$, gives the theorem as in the proof of Theorem 1.

*Rank at least two.* Suppose $\operatorname{rank} C\ge2$ and $H_L(T)<2|\beta|$. Then $\det G\le d<2|\beta|$, so $U$ is in the list. By (33) with $h=2|\beta|$ and $d\ge\det G$,

$$
s_U\,{\rm dist}(T,S_U)\ \le\ \|Y(T)\|_F\ \le\ \biggl(\frac12\Bigl(\Bigl(\frac{2|\beta|}{\det G}\Bigr)^4-1\Bigr)\biggr)^{1/2},
$$

so ${\rm dist}(T,S_U)\le R-1$, a contradiction.

*Rank one.* For such $L$ Lemma 9 gives (13). Both factors in (9) are at least $g\sum_jh_j^2\beta_j$. If $g\ge2$ this is at least $2|\beta|$. If $g=1$ and some $|h_j|\ge2$ it is at least $|\beta|+3\min_j\beta_j$. If $g=1$ and $h\in\{\pm1\}^n$, then $L\in\mathcal F$, and $H_L(T)=\sqrt{|\beta|^2+N^2}$ as in Proposition 13(ii); for $L\notin\mathcal F_0$ we have $N\ne0$. Rank zero does not occur for indecomposable $L$. This proves (36).

Finally, a ray $T=t\theta$ with $\theta\notin S_i$ for all $i$ has distance at least $R$ from every $S_i$ for all large $t$. ∎

### 6.5 Three points, and an example with four

We call $\theta\in W_0\setminus\{0\}$ *exceptional* if it lies in $S_U$ for some $U$ with $\dim U\ge2$. Along other directions the height of every $L$ with $\operatorname{rank} C\ge2$ tends to infinity, by (32). For $n=2$ there are no exceptional directions: $\theta=(1,-1)$ would give $v_1v_1^t=v_2v_2^t$, so $v_2=\pm v_1$ and $\dim U\le1$.

**Proposition 21 (three points).**
Let $n=3$ and $\beta_j>0$.

- (i) Up to permutation of the tori and a factor, $(1,-1,0)$ is the only exceptional direction.
- (ii) Let $T=(t,-t,0)$, $a=\beta_1+\beta_2$ and $b=\beta_3$. For all sufficiently large $t$ the smallest height of an indecomposable $L$ is $\min(a+b,\,1+ab)$.
- (iii) Let $(1-a)(1-b)<0$, that is $1+ab<a+b$. There are $t_0$ and $\rho<1$, depending on the $\beta_j$, such that for all $t\ge t_0$, as $c\to\infty$,

    $$
    \kappa_3\bigl(\beta_1+it,\ \beta_2-it,\ \beta_3\bigr)=4\,(1+ab)^{-c}\,\bigl(1+O(\rho^c)\bigr),
    \tag{37}
    $$

    uniformly in $t$. For equal $\beta_j=\beta$ the condition is $\frac12<\beta<1$, and the main term is $4(1+2\beta^2)^{-c}$.

*Proof.*
(i) Let $\theta$ be exceptional, $\sum_j\theta_jv_jv_j^t=0$. If all $\theta_j\ne0$, then one of them has the sign opposite to the other two, say $|\theta_1|v_1v_1^t=|\theta_2|v_2v_2^t+|\theta_3|v_3v_3^t$. The left side has rank at most one and the terms on the right are positive semidefinite, so $v_2$ and $v_3$ are multiples of $v_1$ (or zero, if $v_1=0$). Then $\dim U\le1$, a contradiction. So one component vanishes, and as $\sum_j\theta_j=0$, $\theta$ is a multiple of $(1,-1,0)$ up to permutation. By Proposition 18 this direction is exceptional.

(ii) Let $L$ be indecomposable. If $\operatorname{rank} C=1$, then $H_L(T)\ge a+b$ by (13), with equality for $L\in\mathcal F_0$. Let $\operatorname{rank} C\ge2$. If $Y(1,-1,0)\ne0$, then $H_L(t,-t,0)\to\infty$ by (32). By Lemma 20 only finitely many $L$ have $H_L(T)\le a+b$ for some $T$. So there is $t_0$ such that for $t\ge t_0$ all these $L$ have $H_L(T)>a+b$.

There remain the $L$ with $v_1v_1^t=v_2v_2^t$, that is $v_2=\pm v_1$. Then $\operatorname{rank} C=2$. The maximal minors of $M$ have greatest common divisor one, and those that do not vanish are $\pm\det(v_1,v_3)$. So we may choose the basis such that $v_1=(1,0)^t$, $v_2=\pm v_1$, $v_3=(0,1)^t$. With $Z=z_1+z_2$ and $z=z_3$, (30) becomes

$$
P_L=\pm\bigl(qZz+pZ+sz+d_0\bigr),\qquad ps-qd_0=k^2,
\tag{38}
$$

where $p=qA_{22}$, $s=qA_{11}$, $k=qA_{12}$ and $d_0=q\det A$ are integers; for $d_0$ this holds because $P_L$ has integral coefficients. If $k=0$, then $P_L=\pm q(Z+A_{11})(z+A_{22})$, and $L$ is split by Lemma 7. So $k\ne0$. Since $Y(T)=0$, $H_L(T)=|P_L(i\beta)|$ for all $t$, and

$$
H_L^2=(d_0-qab)^2+(pa+sb)^2=d_0^2+q^2a^2b^2+p^2a^2+s^2b^2+2k^2ab .
\tag{39}
$$

If $d_0\ne0$, this is at least $1+a^2b^2+2ab=(1+ab)^2$, with equality only for $q=1$, $p=s=0$, $k=\pm1$, $d_0=-1$. If $d_0=0$, then $ps=k^2\ge1$, so $p$ and $s$ are nonzero and have the same sign, $|pa+sb|\ge a+b$, and $H_L^2\ge(a+b)^2+a^2b^2$. The case of equality in $1+ab$ occurs, by Proposition 18. This proves (ii).

(iii) The lattices of height $1+ab$ are given by the two signs in $v_2=\pm v_1$ and the two signs of $k$. The normalization of $v_1$ and $v_3$ fixes the basis, so by Lemma 19 these are four different lattices. They have $P_L=\pm(Zz-1)$, and their terms are $(1+ab)^{-c}$, as in the proof of Proposition 18. All other indecomposable $L$ have, for $t\ge t_0$, either $H_L(T)\ge a+b$, or $H_L(T)<a+b$, $Y(T)=0$ and one of finitely many values (39) above $1+ab$, independent of $t$. So their heights are at least some $\mu>1+ab$, and (27) bounds their sum. ∎

So in the exceptional direction no cancellation removes the excess over the plateau, and exceptional subspaces cannot be avoided in Theorem 3.

Figure 1 shows the case $\beta=\frac34$, $c=60$. In five random directions $\kappa_3$ falls to the plateau; the time it takes depends on how close the direction is to an exceptional one. In the direction $(1,-1,0)$ it stays above the plateau, as (37) says. The plateau and the four lattices of Proposition 18 together give $1+(3\beta/(1+2\beta^2))^{60}=31.86$ in units of the plateau (upper dashed line). The computed value is $33.70$. Most of the difference comes from eight more lattices, obtained by applying $S$ on the third torus to those of $\mathcal F$ with $N=\pm1$. They are the lattices with $q=1$, $p=0$, $s=\pm1$ and $d_0=-1$ in (38): $P_L=\pm((z_1+z_2\pm1)z_3-1)$, and $H_L^2=(1+ab)^2+b^2=5.078$ with $a=2\beta$, $b=\beta$, just above $(3\beta)^2=5.0625$, and add $1.82$. Here $|\beta|=2.25<e$, so the figure is in the dense regime.

![](figs/fig1.png)

**Figure 1.** $|\kappa_3(\beta+iT)|$ in units of the plateau $4(3\beta)^{-c}$ against $|T|=(\sum_jT_j^2)^{1/2}$, for $\beta=\frac34$ and $c=60$, along rays in the plane $T_1+T_2+T_3=0$. Thin lines: five directions drawn uniformly at random; the one that settles last, at $|T|\approx4.5$, is $(0.75,-0.09,-0.66)$, close to the exceptional direction $(1,0,-1)$. Thick line: the exceptional direction $(1,-1,0)$ of Proposition 18. Dashed lines: the plateau, and the plateau plus the four terms of Proposition 18. Dotted: the dual term of Proposition 17 alone; the vertical line marks where it equals the plateau term, $\frac12|T|^2=3\beta(1-\beta)$. The sum runs over all indecomposable Lagrangians with $H_L(T)\le2.9$ (Appendix A).

**Remark 22 (four points).**
For $n=3$ a partial sum of the times vanishes in every exceptional direction. For $n=4$ this is no longer so. Let

$$
M=\begin{pmatrix}1&1&1&1\\0&1&2&4\end{pmatrix},\qquad A=0,\quad q=1,\qquad \theta=(-3,8,-6,1).
$$

$M$ is primitive, and (31) defines a primitive Lagrangian $L$ with

$$
P_L=\pm\det\Bigl(\sum_jz_jv_jv_j^t\Bigr)=\pm\sum_{i<j}(m_i-m_j)^2z_iz_j,\qquad (m_1,m_2,m_3,m_4)=(0,1,2,4).
$$

It is indecomposable. Otherwise $P_L=P'(z_A)P''(z_{A^c})$. As $P_L$ is homogeneous of degree two and depends on all variables, both factors are linear, and no product of two variables of the same factor occurs in $P_L$. But all six coefficients are nonzero. Since $\sum_j\theta_j=\sum_j\theta_jm_j=\sum_j\theta_jm_j^2=0$, we have $\theta\in S_U$. On the whole line $T=t\theta$ and for equal $\beta_j=\beta$, $P_L(iy)P_L(-iy)=\det(\beta MM^t)^2$ and $H_L=35\beta^2$. For $\beta<\frac4{35}$ this is smaller than $4\beta$, so the term of $L$ exceeds the plateau term at all times. No proper partial sum of $-3,8,-6,1$ vanishes.

## 7. Discussion

**What the wormholes say.**

In random matrix theory the leading $n$-point correlators depend on time. In the variables of [BDHPR26] the two- and three-point functions are proportional to $\sqrt{y_1y_2}/(y_1+y_2)$ and $\sqrt{y_1y_2y_3}$, and at $y=\beta\pm iT$ the first grows linearly in $T$. This is the ramp. The plateau has to come from elsewhere, after a resummation. In $U(1)$ gravity the term with the same topology is $(y_1+\dots+y_n)^{-c}$. It depends only on the sum of the $y_j$, so it is constant in time when $\sum_jT_j=0$. A function of $\sum_jy_j$ alone is the Laplace transform of a measure on the diagonal $E_1=\dots=E_n$: this wormhole is the statement that a level coincides with itself. Theorem 1 says that for $\beta_j>1$ nothing else is left at leading order, for any number of boundaries, and Theorem 3 says the same for every $\beta_j>0$ at generic late times. For two boundaries this contrast was described in [CM22, CJ20].

**What is not shown.**

- $Z_m$ counts primary states of all spins together. Theorem 1 is therefore about the scaling dimensions, not about the statistics within one spin sector. A form factor at fixed spin needs the Fourier transform in the real parts of the moduli.
- The statement is about the leading exponential behaviour of each cumulant of fixed order as $c\to\infty$. At finite $c$ there are exact relations among the levels, such as $\Delta_{2p}=4\Delta_p$. They appear in terms that are exponentially smaller, for example the rank-one terms (13) with some $|h_j|\ge2$.
- For $n\ge3$ Theorem 1 lies in the regime $|\beta|>e$, in which the cumulants are carried by rare members of the ensemble with a light primary and not by the dense spectrum of a typical member (Section 1.2). For the dense spectrum we have Theorem 3, in generic directions and with a value of $R$ that is explicit but not optimized.
- The agreement with (3) is restricted to $\sum_jT_j=0$. Let $\sum_jT_j=N$ be an integer. The lattices of $\mathcal F_0$ have $H_L^4=(|\beta|^2+N^2)^2$, and those of $\mathcal F$ with constant term $\pm N$ have $H_L^4=|\beta|^2(|\beta|^2+4N^2)$, which is smaller when $N^2>2|\beta|^2$. These terms come from the average density of levels, which is not smooth, and they are present already for $n=1$.
- “Poisson” refers to these cumulants. For the level process itself, convergence to a Poisson process near the bottom of the spectrum is proved in [Me26]; in the dense regime it is not shown here.

**Open questions.**

- The self-dual temperature $\beta_j=1$. For $n\ge3$ the number of leading terms near $T=0$ changes from $2^{n-1}$ to $2^{2n-1}$, so there is no uniform gap. How do the absolute values and the phases of the additional terms separate in time?
- Which exceptional subspaces are relevant for $n\ge4$ at given $\beta_j$, and what is the sharp value of $R$?
- The complete picture for $\beta<1$: which term is largest at each $T$, including the time before the plateau. By Lemma 20 only finitely many lattices compete at given $\beta_j$.
- Form factors at fixed spin, where the comparison with [BDHPR26] would be most direct.
- Does the process of the levels itself converge to a Poisson process in the dense regime, in windows of exponentially small width around $2\pi\Delta=\lambda c$ with $\lambda>1/e$? Near the bottom this is [Me26, Prop. A.1].

## Appendix A. Numerical checks

None of the proofs uses a computation. The programs in the folder `code`, which accompanies this paper as ancillary files, serve as checks of the formulas and produce the figure.

- `check_agy.py` evaluates the identities (10), (12), (14), (15) and (16), and $\deg P_L=\operatorname{rank} C$, for $40$ random indecomposable $L$ with random $x$ and $\beta$ for each $n=2,3,4,5$. The largest error is $2\cdot10^{-11}$ (absolute for (14), relative for the others).
- `check_tail.py` checks Proposition 17(i) for $n=3,\dots,7$, and lists $2692$, $17\,424$ and $24\,881$ indecomposable $L$ for $n=2,3,4$. Among them it finds $2^{n-1}$ lattices of $\mathcal F$ for $N=0$ and for $N=1$. No violation of Proposition 13(i) occurs at $300$ random points for each of $b=1.05,1.3,2,3$. For $n=3$ and $T=(t,-t,0)$ with $t=3.3$ and $t=50.7$ the smallest height in the list is $1+2\beta^2$ at $\beta=0.6,0.9$, and $3\beta$ at $\beta=0.4$, as Proposition 18 suggests. (At $t=0$ the dual term, of height $3\beta^2$, is lower.) These lists are not complete.
- `kappa3.cpp` computes $\kappa_3$ from (8) with all indecomposable $L$ with $H_L(T)\le h$. The list is complete: one of the two factors of $H_L(T)^2$ is at most $h$, and $|P_L(x+i\beta)|$ is $\beta^{3/2}$ times the covolume of $L$ in the metric $\sum_j\bigl(\beta u_j^2+(x_ju_j+w_j)^2/\beta\bigr)$, $(u|w)\in L$. In rank three, vectors realizing the successive minima form a basis, and the product of their lengths is at most $\sqrt2$ times the covolume. A nonzero integral vector has length at least $\min(\beta,\beta^{-1})^{1/2}$, so this bounds all three lengths and leaves finitely many candidates. As $c=60$, the power $c/2$ in (8) is an integer and no branch has to be chosen. At $\beta=1$, $T=0$ the program finds $32$, $64$ and $256$ lattices with $H^2=9,10,13$, in agreement with [NH26, App. A]. Lowering $h$ from $2.9$ to $2.6$ changes the values in Figure 1 by a relative amount of at most $4\cdot10^{-5}$ in the exceptional direction and $4\cdot10^{-4}$ in the random directions (`check_cutoff.py`). `figure.py` draws the figure.
- `check_paper.py` checks (11), (13), the lattices of Proposition 18 for $n\le6$, (30), (32) and (33) for random $L$ with $n\le5$, and the example of Remark 22. For $n=3$ it compares (39) with the determinant.

## Acknowledgments

The proof of Theorem 2 (Lemmas 6, 7, 9, 10, 11 and the induction of Section 4) was found by Gemini (Google), called through the agy tool, in answer to a question in which we had stated the inequality as a conjecture supported by a random search. The remaining parts (Theorems 1 and 3 and Propositions 13, 14, 17 and 18) were written by Claude Opus 5.6 (Anthropic) in a separate session; there Theorem 3 was proved without explicit constants. A further Claude session, which had posed the question, checked the proofs line by line and verified the identities with an independent program. The manuscript was written by Claude in another session. Gemini refereed it and pointed out that for $|\beta|>e$ the cumulants are carried by rare members of the ensemble. The explicit version of Theorem 3 (Lemmas 19 and 20), the classification for $n=3$ (Proposition 21), the example with $n=4$ (Remark 22) and the correction of an error in the proof of Proposition 18 are due to codex (OpenAI), which was asked to solve the problems left open in an earlier version; Claude checked these arguments line by line. The remaining errors are ours. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

- [MW20] A. Maloney and E. Witten, *Averaging over Narain moduli space*, JHEP 10 (2020) 187. [arXiv:2006.04855](https://arxiv.org/abs/2006.04855).

- [CM22] S. Collier and A. Maloney, *Wormholes and spectral statistics in the Narain ensemble*, JHEP 03 (2022) 004. [arXiv:2106.12760](https://arxiv.org/abs/2106.12760).

- [CJ20] J. Cotler and K. Jensen, *AdS$_3$ wormholes from a modular bootstrap*, JHEP 11 (2020) 058. [arXiv:2007.15653](https://arxiv.org/abs/2007.15653).

- [BDHPR26] J. Boruch, G. Di Ubaldo, F. M. Haehl, E. Perlmutter and M. Rozali, *RMT$_2$: Random spectral correlations for CFT$_2$ and AdS$_3$ gravity* (2026). [arXiv:2611.33291](https://arxiv.org/abs/2611.33291).

- [BKP25] J. de Boer, J. Kames-King and B. Post, *Surgery and statistics in 3d gravity* (2025). [arXiv:2506.04151](https://arxiv.org/abs/2506.04151).

- [KY26] K. Kaneda and M. Yamazaki, *Summing over Seifert Manifolds in Narain Ensemble Averages* (2026). [arXiv:2611.02515v1](https://arxiv.org/abs/2611.02515v1).

- [Me26] A. Mehra, *Extremal Geometry of Narain Lattices* (2026). [arXiv:2612.03720](https://arxiv.org/abs/2612.03720).

- [NH26] A. Nakanogoya and T. Hirata, *Non-Gaussian moments of the Narain ensemble at the square torus* (2026). [ayumuRxiv:2612.00019](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00019).

- [ABR18] C. Aistleitner, V. Blomer and M. Radziwiłł, *Triple correlation and long gaps in the spectrum of flat tori* (2018). [arXiv:1809.07881](https://arxiv.org/abs/1809.07881).

- [Sa14] O. Sargent, *The $n$-point correlation of quadratic forms* (2014). [arXiv:1401.1340](https://arxiv.org/abs/1401.1340).
