## 1. The question and the results

Consider $c$ compact free bosons with left and right central charges both equal to $c$. Draw the background $m$ from normalized invariant measure on the Narain moduli space

$$
O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c)).
$$

In the convention $h=p_L^2/2$, $\bar h=p_R^2/2$ for lattice primaries, define

$$
X_c(m)=\Theta_m(i)=\sum_{(p_L,p_R)\in\Gamma_m}
 e^{-\pi(p_L^2+p_R^2)},\qquad
 Y_c=\frac{X_c-\mathbb E X_c}{\sqrt{\operatorname{Var} X_c}} .
$$

The oscillator factor $|\eta(i)|^{-2c}$ cancels upon standardization, so $Y_c$ also describes fluctuations of the full torus partition function at fixed $c$. Write $\kappa_n$ for the cumulant of order $n$.

Put $V=\bigoplus_{j=1}^n U_j$, where $U_j=\mathbb Z e_j\oplus\mathbb Z f_j$ is the first homology of the $j$-th torus with intersection pairing $\langle e_j,f_j\rangle=1$. A *primitive Lagrangian* $L\subset V$ is an isotropic sublattice of rank $n$ with torsion-free quotient. Its *height* is the Euclidean covolume

$$
H(L)=\sqrt{\det(RR^t)}=|\det(iC+D)|,
\tag{1}
$$

where the rows of the $n\times 2n$ integer matrix $R=(C\ D)$ form a basis of $L$ in the coordinates $(e_1,\dots,e_n,f_1,\dots,f_n)$. The second equality uses $CD^t=DC^t$. $L$ is *split* across a set of tori $A$ if it is the direct sum of its intersections with $\bigoplus_{j\in A}U_j$ and $\bigoplus_{j\notin A}U_j$, and *indecomposable* if it is split across no proper nonempty $A$.

For each $j$ choose an oriented frame $(u_j,v_j)\in\{(e_j,f_j),(f_j,-e_j)\}$ and a sign $s_j=\pm1$ with $s_1=1$, and set

$$
L_{u,s}=\mathbb Z\Big(\sum_j s_j u_j\Big)
 \ \oplus\ \Big\{\sum_j y_jv_j:\ y\in\mathbb Z^n,\ s\cdot y=0\Big\}.
\tag{2}
$$

With all frames $(e_j,f_j)$ and all signs positive, the first generator is the boundary relation of a common section and the other generators equate the fibre classes. These are the boundary relations of a sphere with $n$ holes times a circle.

**Theorem 1 (shortest connected terms).**
Let $n\ge2$ and let $L\subset V$ be an indecomposable primitive Lagrangian. Then $H(L)^2\ge n^2$. Equality holds if and only if $L=L_{u,s}$ for some frames and signs. If $L$ is not of this form then $H(L)^2\ge n^2+1$. For $n\ge3$ the $2^{2n-1}$ lattices (2) are distinct. For $n=2$ they coincide in pairs and give $4$ lattices.

**Theorem 2 (second shortest terms).**
Let $n\ge2$. The indecomposable primitive Lagrangians with $H(L)^2=n^2+1$ are exactly the lattices

$$
\mathbb Z\Big(\sum_j s_j u_j+\sum_j b_jv_j\Big)
 \ \oplus\ \Big\{\sum_j y_jv_j:\ y\in\mathbb Z^n,\ s\cdot y=0\Big\},\qquad b\in\mathbb Z^n,\ \ b\cdot s=\pm1,
\tag{3}
$$

with frames and signs as in (2). The lattice depends on $b$ only through $b\cdot s$, and there are exactly $2^n\cdot2^{n-1}\cdot2=2^{2n}$ of them.

**Theorem 3 (cumulants).**
As $c\to\infty$ through integers,

$$
\operatorname{Var} X_c=4\cdot 2^{-c}\,\bigl(1+O((4/5)^{c/2})\bigr),
\tag{4}
$$

and for each fixed $n\ge3$

$$
\begin{aligned}
 \kappa_n(X_c)&=2^{2n-1}\,n^{-c}+2^{2n}\,(n^2+1)^{-c/2}+O_n\bigl((n^2+2)^{-c/2}\bigr),\\
 \kappa_n(Y_c)&=2^{n-1}\Bigl(\frac{2^{n/2}}{n}\Bigr)^{c}\bigl(1+o(1)\bigr).
 \end{aligned}
\tag{5}
$$

In particular

$$
\kappa_3(Y_c)=4\Bigl(\frac{2\sqrt2}{3}\Bigr)^{c}(1+o(1))\to0^+,\qquad
 \kappa_4(Y_c)\to8,\qquad \mathbb E Y_c^4\to 11,
$$

and $\kappa_n(Y_c)\to+\infty$ for every fixed $n\ge5$.

**Theorem 4 (fillings).**
For every primitive Lagrangian $L\subset V$ there is a connected compact oriented three-manifold $M_L$ with $n$ marked torus boundaries such that

$$
\ker[H_1(\partial M_L;\mathbb Z)\longrightarrow H_1(M_L;\mathbb Z)]=L,
 \qquad H_1(M_L;\mathbb Z)\simeq\mathbb Z^n .
$$

Real orders are treated in Section 12: for every real $q>4$, $\mathbb E|Y_c|^q=2^{q-1}(2^{q/2}/q)^c(1+o(1))$, and $\lim\frac1c\log\mathbb E|Y_c|^q=\max\{0,\frac q2\log2-\log q\}$ for $q\ge2$ (Theorem 39).

## 2. Connected terms

For $c>n+1$ the Siegel–Weil formula at $\Omega=iI_n$ holds with an absolutely convergent Eisenstein series [MW20, CM22, KY26] and gives

$$
\mathbb E X_c^n=\sum_{L} H(L)^{-c},
\tag{6}
$$

the sum running over all primitive Lagrangians of $V$ (the cosets $P_n\backslash Sp(2n,\mathbb Z)$, via the row space of $(C\ D)$). The discriminant group is trivial and the signatures are equal, so there is neither a vector coefficient nor a phase: every term is positive. Every $L$ is split across a unique finest partition of the tori, heights multiply over blocks, and comparison with the moment–cumulant relation gives [KY26, Sec. 5.1]

$$
\kappa_n(X_c)=\sum_{L\ {\rm indecomposable}} H(L)^{-c}.
\tag{7}
$$

The boundaries are labelled. We sum over sublattices, with no quotient by rotations of individual tori.

**Remark 5 (two boundaries).**
For $n=2$ the indecomposable $L$ are graphs of rational maps $U_1\otimes\mathbb Q\to U_2\otimes\mathbb Q$. Let $B_j$ be the $2\times2$ matrix of the projection of a basis to $U_j$. Both have full rank, isotropy gives $\det B_1=-\det B_2=:\pm k$, and with $A=B_1^{-1}B_2$ (so $\det A=-1$)

$$
H(L)^2=k^2\det(I+AA^t)=k^2\,(2+\|A\|_F^2)\ \ge\ 4k^2 .
$$

Equality at $H^2=4$ forces $k=1$ and $A$ integral orthogonal of determinant $-1$: four signed permutations. By the enumeration of Appendix A the next values are $H^2=5,8,9,13$ with $16$ lattices each. This gives a direct proof of (4).

## 3. Heights count bases

Fix a basis matrix $R$ of $L$ and index its $2n$ columns by $E=\{e_1,f_1,\dots,e_n,f_n\}$. Let $M=M(L)$ be the matroid on $E$ whose independent sets are the linearly independent sets of columns. It does not depend on the basis. Write $\operatorname{r}$ for its rank function, $b(M)$ for its number of bases, and $\tau$ for the involution of $E$ exchanging $e_j$ and $f_j$. For a set of tori $A$ put $E_A=\{e_j,f_j:j\in A\}$.

### Step 1: Cauchy–Binet

By the Cauchy–Binet formula,

$$
H(L)^2=\det(RR^t)=\sum_{S\subset E,\ |S|=n}\det(R_S)^2 ,
\tag{8}
$$

where $R_S$ is the square submatrix on the columns $S$. The minor $\det R_S$ is an integer, and it is nonzero exactly when $S$ is a basis of $M$. Hence

$$
H(L)^2\ \ge\ b(M),\qquad\text{with equality iff every nonzero maximal minor is }\pm1 .
\tag{9}
$$

### Step 2: what isotropy and indecomposability say about $M$

**Lemma 6.**
$M^*=\tau(M)$: the dual matroid is the image of $M$ under the exchange of $e_j$ and $f_j$.

*Proof.*
Let $J$ be the matrix of the pairing, so that isotropy reads $RJR^t=0$. Then the rows of $RJ$ are orthogonal to the rows of $R$ for the standard inner product, and since $RJ$ has rank $n$ its row space is the orthogonal complement of the row space of $R$. The column matroid of a matrix whose row space is the orthogonal complement is the dual matroid. Finally $RJ$ is $R$ with the columns $e_j$ and $f_j$ exchanged and some signs changed, and signs of columns do not affect the matroid. ∎

**Lemma 7.**
$L$ is split across $A$ if and only if $\operatorname{r}(E_A)+\operatorname{r}(E_{A^c})=n$, that is, if and only if $E_A$ is a union of connected components of $M$.

*Proof.*
The intersection of $L$ with $\bigoplus_{j\in A}U_j$ is the kernel of the projection to the coordinates $E_{A^c}$, so it has rank $n-\operatorname{r}(E_{A^c})$. If $L$ is split the two ranks add to $n$, which is the displayed equation. Conversely, if they add to $n$ the direct sum of the two intersections has finite index in $L$. For $w\in L$ some multiple $Nw$ is a sum $a+b$ of elements of the two intersections; then $a/N$ is the part of $w$ on the tori in $A$, an integral vector in the rational span of $L$, so it lies in $L$ by primitivity. Hence $L$ is split. ∎

A matroid and its dual have the same connected components. By Lemma 6, $\tau$ therefore permutes the components of $M$, and the union of a $\tau$-orbit of components is a set of the form $E_A$. Conversely every $E_A$ is $\tau$-invariant, so if it is a union of components it is a union of $\tau$-orbits. By Lemma 7, $L$ is indecomposable if and only if the components form a single $\tau$-orbit. An orbit of an involution has one or two elements, so there are two cases.

- (I) $M$ is connected.

- (II) $M=M_1\oplus M_2$ with two components $C$ and $\tau(C)$. Then $C$ is a transversal (it contains exactly one of $e_j,f_j$ for each $j$, so $|C|=n$), and by Lemma 6 $M_2=\tau(M_1)^*$. If $M_1$ has rank $r$ then $M_2$ has rank $n-r$, and $b(M_2)=b(M_1)$.

### Step 3: a connected matroid has many bases

**Lemma 8.**
A connected matroid with rank $r$ and nullity $r^*$ has at least $rr^*+1$ bases.

*Proof.*
Induction on the number of elements. A one-element matroid has one basis and $rr^*=0$. Let $M$ be connected with at least two elements. Then $M$ has no loop and no coloop. We first record two consequences of the induction hypothesis for a matroid $N$ with fewer elements, of rank $\rho$ and nullity $\sigma$, with components of ranks $\rho_i$ and nullities $\sigma_i$:

$$
b(N)=\prod_i b(N_i)\ \ge\ \prod_i(\rho_i\sigma_i+1)\ \ge\ 1+\sum_i\rho_i\sigma_i .
$$

If $N$ has no loop, every component with $\sigma_i\ge1$ has $\rho_i\ge1$, so $b(N)\ge\sigma+1$. If $N$ has no coloop, every component with $\rho_i\ge1$ has $\sigma_i\ge1$, so $b(N)\ge\rho+1$.

Fix an element $x$ of $M$. Since $x$ is neither a loop nor a coloop, $b(M)=b(M\setminus x)+b(M/x)$, where $M\setminus x$ has rank $r$, nullity $r^*-1$ and no loop, and $M/x$ has rank $r-1$, nullity $r^*$ and no coloop. By a theorem of Tutte [Ox11, Thm. 4.3.1], $M\setminus x$ or $M/x$ is connected. In the first case

$$
b(M)\ \ge\ \bigl(r(r^*-1)+1\bigr)+\bigl((r-1)+1\bigr)=rr^*+1,
$$

and in the second case

$$
b(M)\ \ge\ \bigl((r^*-1)+1\bigr)+\bigl((r-1)r^*+1\bigr)=rr^*+1 .\qquad\blacksquare
$$

The bound is attained by the uniform matroids $U_{1,m}$ ($m$ parallel elements) and $U_{m-1,m}$ (a circuit), and by others. According to [Fe22, Thm. 2.1] it is due to Dinolt and to Murty (1971); we have not consulted these papers, so we give the proof.

### Step 4: proof of Theorem 1

Let $n\ge2$ and let $L$ be indecomposable. In case (I), Lemma 8 with $r=r^*=n$ and (9) give $H(L)^2\ge n^2+1$. In case (II), $M_1$ is connected on $n\ge2$ elements, so its rank $r$ satisfies $1\le r\le n-1$, and

$$
H(L)^2\ \ge\ b(M)=b(M_1)^2\ \ge\ \bigl(r(n-r)+1\bigr)^2\ \ge\ n^2,
\tag{10}
$$

because $r(n-r)+1-n=(r-1)(n-r-1)\ge0$. This proves $H(L)\ge n$. Since $H(L)^2$ is an integer, it remains to identify the lattices with $H(L)^2=n^2$.

Suppose $H(L)^2=n^2$. Then we are in case (II) with equality throughout (10): $r\in\{1,n-1\}$, $b(M_1)=n$, and all nonzero maximal minors are $\pm1$. Exchanging $C$ and $\tau(C)$ if necessary, $r=1$. A connected matroid of rank one is $U_{1,n}$, so the $n$ columns in $C$ are nonzero and mutually proportional. Choose the oriented frames so that $C=\{u_1,\dots,u_n\}$; the columns in $\tau(C)$ are then $v_1,\dots,v_n$ up to signs. Let $N$ be the intersection of $L$ with the span of the $v_j$. It is primitive of rank $n-\operatorname{r}(C)=n-1$. Choose $w\in L$ generating $L/N$ and write $w=\sum_ja_ju_j+\sum_jb_jv_j$ with all $a_j\ne0$. Isotropy of $w$ against $\sum_jy_jv_j\in N$ reads $a\cdot y=0$, so $N=\{y\in\mathbb Z^n: a\cdot y=0\}$ by primitivity and rank. Let $\hat a$ be the primitive vector with $a=g\hat a$, $g\ge1$. Let $B$ be a basis matrix of $N$. The vector of its signed $(n-1)$-minors $\bigl((-1)^{k-1}\det B_{\hat k}\bigr)_k$, where $k$ is the omitted column, is orthogonal to the rows of $B$ and primitive, so it equals $\epsilon\hat a$ with one sign $\epsilon$. So the maximal minor of $L$ on the columns $u_j$ and all $v$ except $v_k$ is $\pm a_j\hat a_k$. These $n^2$ minors are nonzero, hence all equal to $\pm1$, which forces $a_j=\pm1$ for every $j$. The only other maximal minor that can be nonzero uses all the columns $v_1,\dots,v_n$ and equals $\pm\,b\cdot\hat a$ by expansion along the row of $w$. Since $b(M)=n^2$ it vanishes, so $b\in N$, and $w-\sum_jb_jv_j=\sum_ja_ju_j$ lies in $L$. Thus $L=L_{u,s}$ with $s_j=a_j/a_1$.

Conversely every $L_{u,s}$ is primitive, isotropic and has, by the same computation, exactly $n^2$ nonzero maximal minors, all $\pm1$, with matroid $U_{1,n}\oplus U_{n-1,n}$ on $\{u_j\}\sqcup\{v_j\}$. The two parts are exchanged by $\tau$, so $L_{u,s}$ is indecomposable and $H(L_{u,s})^2=n^2$.

For $n\ge3$ the ranks $1$ and $n-1$ differ, so $L$ determines the transversal $\{u_j\}$ of rank one, hence the frames, and then $s$ up to an overall sign: the $2^n\cdot2^{n-1}$ lattices are distinct. For $n=2$ both transversals have rank one, each lattice arises from two choices of frames and signs (one for each transversal), and $8/2=4$ lattices remain. ∎

### Step 5: uniqueness in Lemma 8 and proof of Theorem 2

For $r,k\ge1$ let $T_{r,k}$ be the cycle matroid of the graph obtained from a cycle of length $r+1$ by replacing one edge by $k$ parallel edges. It has rank $r$ and nullity $k$; its ground set is the disjoint union of a set $P$ of $k$ mutually parallel elements and a set $S$ of $r$ elements (for $r\ge2$, $P$ is a parallel class), and its circuits are the pairs in $P$ and the sets $S\cup\{p\}$, $p\in P$. It has $rk+1$ bases, $T_{1,k}=U_{1,k+1}$, $T_{r,1}=U_{r,r+1}$, and $T_{r,k}^*\simeq T_{k,r}$ (planar duality).

**Lemma 9.**
A connected matroid with rank $r\ge1$, nullity $k\ge1$ and exactly $rk+1$ bases is isomorphic to $T_{r,k}$.

*Proof.*
Induction on the number of elements. If $r=1$ the matroid is connected of rank one, so it is $U_{1,k+1}$; the case $k=1$ is dual. Let $r,k\ge2$ and fix an element $x$. As in the proof of Lemma 8, $M\setminus x$ or $M/x$ is connected. If $M/x$ is connected, pass to $M^*$ (which is connected with the same number of bases, and $M^*\setminus x=(M/x)^*$); the family $T_{r,k}$ is closed under duality. So let $M\setminus x$ be connected. Then $b(M\setminus x)\ge r(k-1)+1$ and $b(M/x)\ge r$, and the sum is $rk+1$, so both are equalities.

By induction $M\setminus x\simeq T_{r,k-1}$. For $N=M/x$ (rank $\rho=r-1\ge1$, no coloop, $b(N)=\rho+1$) look at the chain $b(N)\ge\prod_i(\rho_i\sigma_i+1)\ge\prod_{\rho_i\ge1}(1+\rho_i)\ge1+\sum_i\rho_i$ over the components: equality forces exactly one component of positive rank, of nullity one, hence a circuit, and all other elements are loops. There are $k-1$ loops. A loop of $M/x$ is an element of $M$ parallel to $x$. So $x$ is parallel in $M$ to a set $Q$ of $k-1$ mutually parallel elements of $M\setminus x\simeq T_{r,k-1}$. If $k-1\ge2$, the only parallel pairs of $T_{r,k-1}$ lie in $P$ (every circuit meeting $S$ has $r+1\ge3$ elements), so $Q=P$; if $k-1=1$, $T_{r,1}$ is a circuit and all its elements are alike. Adding an element parallel to $Q$ gives $T_{r,k}$. ∎

The statement is known: according to [Fe22, Thm. 2.1], the bound of Lemma 8 and this uniqueness are due to Dinolt and to Murty (1971). We have not seen the two original papers, so we include the proofs.

*Proof of Theorem 2.*
Let $L$ be indecomposable with $H(L)^2=n^2+1$. In case (II), $b(M)=b(M_1)^2$ with $b(M_1)\ge n$. If $b(M_1)\ge n+1$ then $H^2\ge(n+1)^2$. If $b(M_1)=n$ then $H^2=n^2+\sum(d^2-1)$ over the nonzero maximal minors $d$, and a sum of numbers from $\{0,3,8,\dots\}$ is not $1$. So we are in case (I), and by Lemma 8 and (8), $b(M)=n^2+1$ and all nonzero maximal minors are $\pm1$. By Lemma 9, $M\simeq T_{n,n}$.

Since $n\ge2$, $M$ has a unique parallel class $P$ of size $n$, and a unique series class $S$ of size $n$ (the parallel class of $M^*$). By Lemma 6, $\tau$ maps $P$ to a parallel class of size $n$ of $M^*$, so $\tau(P)=S$: $P$ is a transversal. Choose the frames so that $P=\{u_j\}$ and argue as in Step 4: with $N$ and $w=\sum_ja_ju_j+\sum_jb_jv_j$ as there, the $n^2$ minors $\pm a_j\hat a_k$ are $\pm1$, so $a=\pm s$ with $s_j=\pm1$ and $N=\{s\cdot y=0\}$. A set with two columns of $P$ is dependent. The only remaining basis is $\{v_1,\dots,v_n\}$, with minor $\pm\,b\cdot s$, which must be $\pm1$. This is (3).

Conversely, a lattice (3) is isotropic, its nonzero maximal minors are the $n^2$ minors $\pm s_js_k$ and the minor $\pm b\cdot s=\pm1$, so it is primitive with $H^2=n^2+1$. Its matroid is connected: $S=\{v_j\}$ is a basis, and $S-v_k+u_j$ is a basis for all $j,k$, so $S\cup\{u_j\}$ is a circuit for every $j$. So $L$ is indecomposable.

Counting: $L$ determines $P$, hence the frames ($2^n$ choices), then $N$, hence $s$ with $s_1=1$ ($2^{n-1}$ choices). Normalize $w$ so that its $u$-part is $\sum_js_ju_j$. Then $w$ is determined modulo $N$, that is by $b\cdot s\in\{1,-1\}$, and the two values give different lattices. ∎

**Remark 10.**
The same computation shows that (3) with $b\cdot s=m$ for an arbitrary integer $m$ is an indecomposable primitive Lagrangian of height $H^2=n^2+m^2$ ($m=0$ is (2)). These are the lattices $L_{u,s}$ sheared by the integral symmetric matrix $mE_{11}$ in the coordinates of the chosen frames.

## 4. Proof of Theorem 3 and the size of the corrections

Fix $n\ge2$ and $c_0=n+2$. By Theorem 1 and positivity in (7), for $c\ge c_0$

$$
0\ \le\ \kappa_n(X_c)-N_n\,n^{-c}\ \le\ (n^2+1)^{-(c-c_0)/2}\sum_{L\ {\rm indecomposable}}H(L)^{-c_0},
$$

with $N_n=2^{2n-1}$ for $n\ge3$ and $N_2=4$. The last sum is finite by absolute convergence. This gives (4) (for $n=2$ the bound is $H^2\ge5$). For the first formula in (5) use Theorem 2 as well: apart from the $2^{2n-1}$ and the $2^{2n}$ lattices of heights $n^2$ and $n^2+1$, every indecomposable $L$ has $H^2\ge n^2+2$, and the same tail bound applies with $n^2+2$. Dividing by $(\operatorname{Var} X_c)^{n/2}=2^n2^{-cn/2}(1+O((4/5)^{c/2}))$ gives the second; since $4/5<n^2/(n^2+1)$ for $n\ge3$, its error term is also $O_n((1+n^{-2})^{-c/2})$. At $n=4$ the base $2^{n/2}/n$ equals one and the constant is $2^7/2^4=8$; $\mathbb E Y_c^4=3+\kappa_4(Y_c)$. For $n=3$ the base is $2\sqrt2/3<1$, and for $n\ge5$ it exceeds one and increases.

| Order $n$ | Shortest terms | $2^{n/2}/n$ | $\kappa_n(Y_c)$ as $c\to\infty$ |
|---|---|---|---|
| 3 | 32 at $H=3$ | $0.943$ | $\sim4\cdot(0.943)^c\to0$ |
| 4 | 128 at $H=4$ | $1$ | $\to8$ |
| 5 | 512 at $H=5$ | $1.131$ | $\sim16\cdot(1.131)^c$ |
| 6 | 2048 at $H=6$ | $1.333$ | $\sim32\cdot(1.333)^c$ |

**Remark 11 (the limits are approached slowly).**
By Theorem 2 the relative error of the leading term in (5) is $2\,(n^2/(n^2+1))^{c/2}(1+o(1))$, which is close to two unless $c\gg n^2$. For example

$$
\kappa_3(X_c)=32\cdot3^{-c}+64\cdot10^{-c/2}+O(13^{-c/2}),\qquad
 \kappa_4(X_c)=128\cdot4^{-c}+256\cdot17^{-c/2}+O(18^{-c/2}).
$$

(For $n=3$ the next height after $10$ is at least $13$: by (1) $H^2=|\det(iC+D)|^2$ is the norm of a Gaussian integer, hence a sum of two squares, and $11$ and $12$ are not. The enumeration of Appendix A agrees.) So the numerator of $\kappa_4(Y_c)$ exceeds its limit by the factor $1+2\,(16/17)^{c/2}+\cdots$, while the denominator contributes only $1-8\,(4/5)^{c/2}+\cdots$, which is exponentially smaller. Thus $\kappa_4(Y_c)$ tends to $8$ from above, and $(16/17)^{c/2}$ halves only every $23$ units of $c$. The value $8$ is a statement about very large $c$. The asymptotics are not uniform in $n$.

## 5. A connected filling for every boundary kernel

The family (2) has a Seifert representative. What geometry can one assign to an arbitrary term of (7)? Kaneda and Yamazaki give a two-torus construction using an exceptional fibre [KY26, Sec. 5.2]. A different construction works in all degrees if we allow general compact three-manifolds.

*Proof of Theorem 4.*
Start with $n$ torus cylinders and join their upper ends by $n-1$ three-dimensional 1-handles along a tree. The resulting compression body $W$ has upper boundary $\Sigma_n$ of genus $n$. The tree creates no new one-cycle. The standard pairs of cycles on the punctured tori therefore give integral bases under both inclusions

$$
H_1(\partial_- W)\ \xrightarrow{\ \sim\ }\ H_1(W)
 \ \xleftarrow{\ \sim\ }\ H_1(\Sigma_n).
$$

Transport $L$ to the upper boundary. The reversal of the overall boundary orientation preserves isotropy.

A primitive Lagrangian extends to an integral symplectic basis: a primitive first vector has a dual of pairing one by unimodularity; split off this hyperbolic plane, subtract multiples of the first vector from the remaining generators to make them orthogonal to the dual, and iterate in the unimodular complement. So $Sp(2n,\mathbb Z)$ acts transitively on primitive Lagrangians.

Choose a genus-$n$ handlebody $B$ and an orientation-reversing gluing carrying its meridian lattice to the transported $L$. Such a map exists by composing a fixed orientation reversal with a surface mapping class realizing the required symplectic action [FM12, Thm. 6.4]. The map $H_1(\Sigma_n)\to H_1(B)$ is onto with kernel the meridians. Since the gluing surface is connected, Mayer–Vietoris gives

$$
H_1(W\cup B)\simeq H_1(W)/L\simeq V/L\simeq\mathbb Z^n,
$$

and the map from the lower boundary is the quotient map in these coordinates. ∎

**Scope of the construction.**

The same construction works for split $L$. A connected manifold can therefore represent statistically disconnected data. The cumulant selects an indecomposable kernel. The theorem neither singles out a homeomorphism class nor guarantees a Seifert fibration or a gravitational saddle.

**The shortest terms and the Seifert core of [KY26].**

Kaneda and Yamazaki contract the $n$ boundary tori with the abelian Chern–Simons functional of the core $(\Sigma_{0,n+1}\times S^1)\cup V_0$: a sphere with $n+1$ holes times a circle, with one boundary filled by a solid torus [KY26]. With section classes $l_j$ and fibre classes $m_j$ on the boundary tori and Euler number $\chi\in\mathbb Z$, the solid torus is attached along $l_0+\chi m_0$, and since $\sum_{j=0}^nl_j=0$ in the core, its boundary relations on the $n$ free tori are $\sum_{j\ge1} l_j=\chi m$ and $m_i=m_j$ (the sign of $\chi$ depends on orientation conventions). In Section 5 of [KY26] the cumulant $\kappa_n$ is the connected part of the average for trivial discriminant group, the term of an indecomposable $L$ with $n=2$ is identified with a wormhole with one exceptional fibre, and the cobordisms for indecomposable blocks of three or more tori are left unidentified.

In the frames $u_j=e_j=l_j$, $v_j=f_j=m_j$ with all $s_j=1$, the lattice of Remark 10 is exactly the kernel of $H_1(\partial M)\to H_1(M)$ for this core $M$, with $b\cdot s=-\chi$: by Mayer–Vietoris $H_1(M)$ is generated by $l_1,\dots,l_n$ and the fibre with the single relation $\sum_{j\ge1}l_j=\chi m$, so a boundary class $\sum_ja_jl_j+\sum_jy_jm_j$ dies in $M$ exactly when all $a_j$ are equal to some $k$ and $\sum_jy_j=-k\chi$. Hence the core with Euler number $\chi$ has $H^2=n^2+\chi^2$, and Theorems 1 and 2 say that among the boundary kernels of all connected terms, the largest weight at $\tau=i$ is that of the core with $\chi=0$, namely $n^{-c}$, and the next is that of the core with $\chi=\pm1$, namely $(n^2+1)^{-c/2}$.

For two boundaries the comparison can be made for a single exceptional fibre of any type. In [KY26, Sec. 5.2] the annulus times a circle with one exceptional fibre of type $(\alpha,\beta)$ ($\alpha\ge1$, $\gcd(\alpha,\beta)=1$) has as boundary kernel the graph of $A_{\alpha,\beta}=\bigl(\begin{smallmatrix}1&0\\-\beta/\alpha&-1\end{smallmatrix}\bigr)$ in the bases $(l_i,m_i)$, acting on column vectors. In the notation of Remark 5, where $A$ acts on rows, this is the transpose, with $k=\alpha$ and $\|A\|_F^2=2+\beta^2/\alpha^2$, so

$$
H^2=4\alpha^2+\beta^2 .
$$

For $\alpha=1$ this is $n^2+\chi^2$ with $n=2$, $\chi=\pm\beta$. The first term with a genuine exceptional fibre is $(\alpha,\beta)=(2,\pm1)$ with $H^2=17$. The value $H^2=9$ of Appendix A is not of this form: there $k=1$ and $A$ is an integral matrix with $\|A\|_F^2=7$, a mapping cylinder of the torus in the description of [KY26].

Three qualifications. First, the kernel does not see the genus: the core $(\Sigma_{g,n+1}\times S^1)\cup V_0$ has the same boundary kernel for every $g\ge0$, and as an unmarked manifold the genus-zero core is $\Sigma_{0,n}\times S^1$ for every $\chi$, so $\chi$ is an Euler number relative to the section framings of the boundaries. This is the geometric side of Remark 10, where $\chi$ appears as a shear of the first torus. Second, the markings. The stabilizer of $\tau=i$ on each torus is generated by $S$, of order four: $S$ exchanges the frames $(e_j,f_j)$ and $(f_j,-e_j)$, and $S^2=-1$ is the sign $s_j$. The group $\langle S\rangle^n$ acts on the lattices of a given height, the diagonal element $(-1,\dots,-1)$ fixes every lattice, and $b\cdot s$ is invariant. For $n\ge3$ the orbit of the core with a given $\chi$ therefore has $4^n/2=2^{2n-1}$ elements, which is the multiplicity in Theorem 1 for $\chi=0$ and, with the two signs of $\chi$, the multiplicity $2^{2n}$ in Theorem 2. Only the standard marking is matched with [KY26] here; we have not worked out which marked Seifert presentations of [KY26] correspond to the other elements of the orbits. Third, we have not identified manifolds for the terms outside these families at larger heights or larger $n$; the first heights at $n=3$ are treated at the end of this section.

The markings that do not preserve the square torus also occur among the connected terms. Change the marking of one boundary torus of $\Sigma_{0,n}\times S^1$ by a Dehn twist, $m_1=f_1+\nu e_1$ with $\nu\in\mathbb Z$, and keep $l_1=e_1$ and the standard markings elsewhere. The boundary kernel is generated by $\sum_jl_j$ and the $m_j-m_1$, and it is a primitive Lagrangian lattice with

$$
H^2=n^2+(n-1)^2\nu^2
$$

for every $n\ge2$ and $\nu$. Indeed a basis is $v_0=\sum_je_j$ and $v_j=f_j-f_1-\nu e_1$ ($2\le j\le n$); the symplectic pairings vanish, the minor on the coordinates $e_2,f_2,\dots,f_n$ is $1$, and the Gram matrix has $v_0\cdot v_0=n$, $v_0\cdot v_j=-\nu$, $v_j\cdot v_k=1+\nu^2+\delta_{jk}$. With $a=1+\nu^2$ and $J$ the all-ones matrix of size $n-1$, $\det(I+aJ)=1+a(n-1)$ and $\mathbf 1^T(I+aJ)^{-1}\mathbf 1=(n-1)/(1+a(n-1))$, so $H^2=n(1+a(n-1))-\nu^2(n-1)=n^2+(n-1)^2\nu^2$. At $n=3$, $\nu=\pm1$ this gives $H^2=13$. The images of these lattices under $\langle S\rangle^3$, for the three choices of the twisted torus and the two signs of $\nu$, are $192$ lattices, and they are exactly the $192$ lattices of height $H^2=13$ in the enumeration of Appendix A that are not of the form of Remark 10 (script `twisted_marking.py`). Together with Theorems 1 and 2 and the enumeration of Appendix A (no lattice with $H^2=11$ or $12$, and $256$ with $H^2=13$), this shows that at $n=3$ the single manifold $\Sigma_{0,3}\times S^1$, with varying boundary markings, realizes the boundary kernel of every connected term with $H^2\le13$. As in the first qualification above, the kernel does not determine the manifold, so this is a statement about one realization. Corollary 13 below extends it to all $H^2<32$ without enumeration.

## 6. Three and four boundaries: which terms are product kernels

Call a basis $(l_j,m_j)$ of $U_j$ with $\langle l_j,m_j\rangle=1$ a *marking* of the $j$-th torus. The boundary kernel of $\Sigma_{0,n}\times S^1$ in the markings $(l_j,m_j)$ is

$$
K(l,m)=\mathbb Z\Big(\sum_jl_j\Big)\ \oplus\ \Big\{\sum_jy_jm_j:\ y\in\mathbb Z^n,\ \textstyle\sum_jy_j=0\Big\}.
\tag{11}
$$

The lattices (2), (3), those of Remark 10 and the twisted lattices of Section 5 are of this form. For every number of boundaries we can say where the first connected term occurs that is not, and for three and four boundaries exactly which connected terms are. Say that two tori $i\ne k$ are *related* in $L$ if $L\cap(U_i\oplus U_k)\ne0$; in a product kernel every pair is related, by $m_i-m_k$.

**Theorem 12 (normal form).**
Let $n\ge3$ and let $L\subset V$ be an indecomposable primitive Lagrangian in which one torus is related to each of the others. For $n=3$ every pair of tori is related in every indecomposable $L$. Then there are markings $(u_j,v_j)$ of the tori, a primitive $h\in\mathbb Z^n$ with all $h_j\ne0$, an integer $g\ge1$ and $b\in\mathbb Z^n$ such that

$$
L=\mathbb Z\Big(\sum_j(g\,h_ju_j+b_jv_j)\Big)\ \oplus\ \Big\{\sum_jy_jv_j:\ y\in\mathbb Z^n,\ h\cdot y=0\Big\}.
\tag{12}
$$

Each $v_j$ is determined by $L$ up to sign; once the signs of the $v_j$ are fixed, $h$ is determined up to an overall sign; and $g$ and the $|h_j|$ are determined by $L$. With $x_j=|v_j|$ the Euclidean length in the basis $e_j,f_j$,

$$
H(L)\ \ge\ g\,\prod_kx_k\,\sum_j\frac{h_j^2}{x_j^2}.
\tag{13}
$$

$L$ is a product kernel (11) for some markings if and only if $g=1$ and $|h_j|=1$ for all $j$. If $L$ is not a product kernel, then $H(L)^2\ge16(n-1)$.

*Proof.*
Write $\pi_j$ for the projection to $U_j$ and $\langle\ ,\ \rangle_j$ for the pairing of $U_j$.

*No vector of $L$ lies in a single torus.* Let $0\ne w\in L\cap U_j$, primitive. For $l\in L$ we get $\langle w,\pi_jl\rangle_j=\langle w,l\rangle=0$, so $\pi_j(L)$ lies on the line of $w$; then $\pi_j(L)=\mathbb Z w\subset L$, and $L$ is the sum of $\mathbb Z w$ and its intersection with the other tori: $L$ is split.

*Three tori are pairwise related.* Let $n=3$. $\pi_j(L)\ne0$, since otherwise $L$ would be an isotropic lattice of rank three in two tori. If $\pi_j(L)$ had rank one, the primitive vector $w$ on its line would satisfy $\langle w,l\rangle=\langle w,\pi_jl\rangle_j=0$ for $l\in L$, so $w\in L$ by primitivity, against the previous step. So $\pi_j(L)$ has rank two and its kernel $L\cap(U_i\oplus U_k)$ has rank one.

*The relations.* Let $U_1$ be related to all the others. For a related pair $i\ne k$ the lattice $N=L\cap(U_i\oplus U_k)$ has rank one. If it had rank two it would be Lagrangian in $U_i\oplus U_k$; the projection of any $l\in L$ to $U_i\oplus U_k$ pairs to zero with $N$, hence lies in $N$ by primitivity, and $L$ would be split. Let $\lambda_{ik}$ generate $N$. Both of its components are nonzero by the first step.

*The directions $v_j$.* Since $\langle\lambda_{1k},\lambda_{1l}\rangle=0$ and the two vectors share only the torus $1$, their components in $U_1$ are proportional. Let $v_1\in U_1$ be the primitive vector on their common line, and for $k\ge2$ let $v_k\in U_k$ be the primitive vector on the line of the component of $\lambda_{1k}$ in $U_k$. All $\lambda_{1k}$ lie in the Lagrangian subspace $\bigoplus_j\mathbb Q v_j$. The rational span of $L$ does not contain this subspace: otherwise $L=\bigoplus_j\mathbb Z v_j$ by primitivity, which is split. The $n-1$ vectors $\lambda_{1k}$ are independent, having different supports. So $L$ meets $\bigoplus_j\mathbb Q v_j$ in a hyperplane $\{\sum y_jv_j:h\cdot y=0\}$ with $h\in\mathbb Z^n$ primitive. If $h_j=0$ the hyperplane would contain $v_j$, so $v_j\in L$ by primitivity, against the first step; so all $h_j\ne0$. Since $L$ and the $v_j$ are primitive, $P=L\cap\bigoplus_j\mathbb Q v_j$ is exactly the second summand of (12).

*The remaining generator.* $P$ is saturated in $L$, so $L=\mathbb Z w\oplus P$. Complete $v_j$ to a marking $(u_j,v_j)$ and write $w=\sum_j(p_ju_j+b_jv_j)$. Isotropy against $\sum y_jv_j$ gives $p\cdot y=0$ whenever $h\cdot y=0$, so $p=gh$ with $g\in\mathbb Z$; $g\ne0$ because $w\notin\bigoplus\mathbb Q v_j$, and we may take $g>0$. This is (12). For the uniqueness, take any presentation (12) with $g\ge1$ and all $h_j\ne0$. A vector $aw+\sum y_rv_r$ of $L$ in $U_j\oplus U_k$ has $agh_l=0$ for a third torus $l$, so $a=0$: $L\cap(U_j\oplus U_k)$ is generated by $h_kv_j-h_jv_k$ divided by $\gcd(h_j,h_k)$. So $\mathbb Q v_j$ is the rational span of the projection of $L\cap(U_j\oplus U_k)$ to $U_j$, the hyperplane is $L\cap\bigoplus\mathbb Q v_j$, and $gh_j=\langle\pi_jw,v_j\rangle_j$ for a generator $w$ of $L/P$.

*The height.* Identify $U_j$ with the Gaussian integers by $ae_j+bf_j\mapsto b+ia$, so that $H(L)=|\det Z|$ for the complex $n\times n$ matrix $Z$ of a basis, and write $\hat u_j,\hat v_j$ for the images of $u_j,v_j$. Then $|\hat v_j|=x_j$ and $\operatorname{Im}(\hat u_j\overline{\hat v_j})=\langle u_j,v_j\rangle_j=1$. Take the basis of $L$ formed by $w$ and the vectors $\sum_jy_jv_j$ for $y$ in a basis of $h^\perp\cap\mathbb Z^n$. The maximal minors of a basis of $h^\perp\cap\mathbb Z^n$ are, up to a common sign, $(-1)^jh_j$: the vector of signed minors is orthogonal to $h^\perp$, hence a multiple of $h$, and the multiple is $\pm1$ because the basis together with a vector $z$, $h\cdot z=1$, is a basis of $\mathbb Z^n$ (for $n=3$ this is $y\times z=\pm h$). Expanding along the first row,

$$
\pm\det Z\cdot\prod_k\overline{\hat v_k}=g\sum_jh_j^2\,\hat u_j\overline{\hat v_j}\prod_{k\ne j}x_k^2\ +\ (b\cdot h)\prod_kx_k^2 ,
$$

and the imaginary part of the right-hand side is $g\sum_jh_j^2\prod_{k\ne j}x_k^2$. Dividing by $\prod_kx_k$ gives (13).

*Product kernels.* If $g=1$ and $h_j=\pm1$, put $m_j=h_jv_j$ and $l_j=h_ju_j+b_jv_j$. These are markings, and (12) is $K(l,m)$. Conversely $K(l,m)$ is (12) with $v_j=m_j$, $u_j=l_j$, $g=1$, $h=(1,\dots,1)$, $b=0$, and $g$ and the $|h_j|$ are determined by $L$.

*The bound.* The $x_j^2$ are positive integers; put $X=\prod_kx_k\ge1$. If $g\ge2$, then by (13) and the inequality of arithmetic and geometric means

$$
H\ \ge\ 2X\sum_jx_j^{-2}\ \ge\ 2n\,X^{1-2/n}\ \ge\ 2n .
$$

If $g=1$ and, say, $|h_1|\ge2$, put $X_1=X/x_1$; then

$$
H\ \ge\ \frac{4X_1}{x_1}+x_1X_1\sum_{j\ge2}x_j^{-2}\ \ge\ 4X_1\Big(\sum_{j\ge2}x_j^{-2}\Big)^{1/2}\ \ge\ 4\sqrt{n-1},
$$

because $X_1^2x_j^{-2}\ge1$ for each $j\ge2$. Since $4n^2\ge16(n-1)$, this proves the bound. ∎

**Corollary 13 (three boundaries).**
For $n=3$ every indecomposable primitive Lagrangian with $H^2<32$ is a product kernel, and there is one with $H^2=32$ that is not.

*Proof.*
The first statement is Theorem 12. For the value $32$ take $v_1=e_1+f_1$, $u_1=e_1$, $(u_j,v_j)=(e_j,f_j)$ for $j=2,3$, $g=1$, $h=(2,1,1)$, $b=(-1,0,0)$ in (12): then $\det Z=-4+4i$. The lattice is isotropic by construction, and it is primitive because its maximal minors have greatest common divisor one (the basis $w=(e_1-f_1)+e_2+e_3$, $v_1-2v_2$, $v_2-v_3$ has the minor $1$ on the coordinates $e_1,e_2,f_3$). It is indecomposable: a split lattice on three tori has a summand in a single torus, but a vector of (12) in a single $U_k$ has no component along $w$ and is then $y_kv_k$ with $h_ky_k=0$. It is not a product kernel because $|h_1|=2$. ∎

**Theorem 14 (four boundaries).**
For $n=4$ every indecomposable primitive Lagrangian with $H^2<25$ is a product kernel. The row space of $(I_4\ B)$, with $B$ the adjacency matrix of the path with four vertices, is indecomposable with $H^2=25$ and is not a product kernel.

*Proof.*
Let $L$ be indecomposable and not a product kernel. If every pair of tori is related, $H(L)^2\ge48$ by Theorem 12. Otherwise let $L\cap(U_c\oplus U_d)=0$ and let $a,b$ be the other two tori. The projection of $L$ to $W=U_a\oplus U_b$ is injective, so its image has finite index $k$ in $W$, and the rational span of $L$ is the graph of a linear map $A$ from $W\otimes\mathbb Q$ to $(U_c\oplus U_d)\otimes\mathbb Q$. Let $J$ be the matrix of the pairing on two tori ($J^t=-J$, $J^2=-I$). Isotropy says that $A$ reverses the pairing, $A^tJA=-J$. Hence $A$ is invertible and $J(AA^t)J^{-1}=(AA^t)^{-1}$, so the eigenvalues of $AA^t$ come in pairs $\mu,1/\mu$. If the rows of $M$ are a basis of the image of $L$ in $W$, then $(M\ \ MA^t)$ is a basis matrix of $L$ and $|\det M|=k$. With $\sigma_i=\mu_i+1/\mu_i\ge2$ for the two pairs,

$$
H(L)^2=k^2\det(I+AA^t)=k^2(2+\sigma_1)(2+\sigma_2)\ \ge\ 4k^2(\sigma_1+\sigma_2)=4k^2\|A\|_F^2\ \ge\ 16k^2 ,
$$

the first inequality because the difference is $k^2(\sigma_1-2)(\sigma_2-2)$. If $H^2<25$ then $k=1$, so $A$ is an integer matrix and $L$ is its graph, and $\|A\|_F^2\le6$; since $24$ is not a sum of two squares, $\|A\|_F^2\le5$. The four columns of $A$ are nonzero integer vectors whose squared lengths add up to at most $5$, so for one of the two tori of $W$, say $U_a$, both columns $Ae_a$, $Af_a$ are signed coordinate vectors. Their pairing is $-\langle e_a,f_a\rangle\ne0$, so they lie in the same torus, say $U_c$, and $A(U_a)=U_c$. Then $A(U_b)$ pairs to zero with $U_c$, so $A(U_b)\subset U_d$, and $L$ is split across $\{a,c\}$. So $H(L)^2\ge25$.

For the example, $R=(I_4\ B)$ is isotropic because $B$ is symmetric and primitive because of the block $I_4$, and $H^2=\det(I+B^2)=25$. The row space of $(I\ B)$ with $B$ symmetric is split across $A$ exactly when $B$ has no entry between $A$ and its complement, and the path is connected, so it is indecomposable. The tori $1$ and $3$ are not related: in a combination $\sum_ic_ir_i$ of the rows supported on these tori, the $e$-coordinates give $c_2=c_4=0$, the coordinate $f_4$ gives $c_3=0$ and then $f_2$ gives $c_1=0$. So it is not a product kernel (the script `product_kernel.py` tests this criterion and agrees). ∎

The script `n4_graph_case.py` lists the integer matrices with $A^tJA=-J$ and $\|A\|_F^2\le6$: the $288$ with $\|A\|_F^2\le5$ have split graphs, as proved, and for one choice of the pair $\{a,b\}$ there are $256$ indecomposable graphs with $\|A\|_F^2=6$, all with $H^2=25$. So at $n=3$ and $n=4$ the connected terms that need a manifold other than $\Sigma_{0,n}\times S^1$ start at $H^2=32$ and $H^2=25$, and they start for different reasons: at $n=3$ with a multiplicity $|h_j|=2$ in the fibre relation, at $n=4$ with a pair of boundaries that is not related at all. For $n\ge5$ the complement of an unrelated pair has rank $2(n-2)>n$, and the lattice is no longer a graph over it. The answer for all $n$ is Theorem 19 of the next section; its upper bound is the following.

**Proposition 15 (more boundaries).**
Let $n\ge4$.

- (a) If one torus is related to each of the others and $L$ is indecomposable and not a product kernel, then $H(L)\ge n+3$. Equality holds for the lattice (12) with $u_j=e_j$, $v_j=f_j$, $g=1$, $h=(2,1,\dots,1)$, $b=0$.

- (b) Let $B$ be the adjacency matrix of the complete bipartite graph $K_{2,n-2}$. The row lattice of $(I_n\ B)$ is indecomposable, has $H=2n-3$, and is not a product kernel.

*Proof.*
(a) By Theorem 12 $L$ has the normal form (12), and (13) holds with $x_j\ge1$. Since $L$ is not a product kernel, $g\ge2$ or some $|h_j|\ge2$. If $g\ge2$, the inequality of arithmetic and geometric means gives $H\ge2\sum_j\prod_{k\ne j}x_k/x_j\ge2n\,(\prod_kx_k)^{(n-2)/n}\ge2n\ge n+3$. If $|h_1|\ge2$, put $Q=\prod_{k\ge2}x_k\ge1$; then

$$
H\ \ge\ \frac{4Q}{x_1}+x_1\sum_{j\ge2}\frac{Q}{x_j^2}\ \ge\ \frac4{x_1}+(n-1)\,x_1\,Q^{(n-3)/(n-1)}\ \ge\ \frac4{x_1}+(n-1)x_1 .
$$

For $n\ge5$ the right side increases for $x_1\ge1$, so it is at least $n+3$. For $n=4$ it is $7$ at $x_1=1$ and at least $5\sqrt2>7$ for $x_1^2\ge2$ (it increases for $x_1\ge2/\sqrt3$, and $x_1^2$ is an integer). For the example, $L$ has the basis $\sum_jh_je_j$ and $\sum_jy_jf_j$ with $y$ in a basis of $h^\perp\cap\mathbb Z^n$, so $H=|\det(h;\,h^\perp)|=|h|^2=n+3$; it is indecomposable by the converse of Theorem 12.

(b) The eigenvalues of $B$ are $\pm\sqrt{2(n-2)}$ and $0$, so $H^2=\det(I+B^2)=(2n-3)^2$. The graph is connected, so $L$ is indecomposable. Tori $1$ and $3$, on different sides, are not related: a vector of $L$ is $(x,\,xB)$, and if $x=ae_1+ce_3$, its $f$-component on torus $2$ is $c$ and on torus $4$ is $a$, so $x=0$. In a product kernel every pair of tori is related ($m_i-m_k\in K(l,m)$), so $L$ is not a product kernel. ∎

### Relation classes and the exact height in the normal form

**Lemma 16 (related is an equivalence relation).**
Let $n\ge3$ and let $L$ be an indecomposable primitive Lagrangian. If $i,k,l$ are distinct tori, $i$ is related to $k$ and $k$ is related to $l$, then $i$ is related to $l$.

*Proof.*
Take $0\ne\lambda\in L\cap(U_i\oplus U_k)$ and $0\ne\mu\in L\cap(U_k\oplus U_l)$. By the first step of the proof of Theorem 12, $L$ contains no nonzero vector of a single torus, so both components of $\lambda$ (in $U_i$ and $U_k$) and of $\mu$ (in $U_k$ and $U_l$) are nonzero. Since $0=\langle\lambda,\mu\rangle=\langle\pi_k\lambda,\pi_k\mu\rangle_k$, the vectors $\pi_k\lambda$ and $\pi_k\mu$ are parallel in $U_k$: there are nonzero integers $\alpha,\beta$ with $\alpha\pi_k\lambda=\beta\pi_k\mu$. Then $\alpha\lambda-\beta\mu\in L$ lies in $U_i\oplus U_l$, and its component in $U_i$ is $\alpha\pi_i\lambda\ne0$. ∎

So for $n\ge3$ the tori of an indecomposable $L$ fall into *relation classes*, and the hypothesis of Theorem 12, that one torus is related to each of the others, holds if and only if every pair of tori is related, that is, if and only if there is one relation class. This agrees with the normal form, in which $L\cap(U_j\oplus U_k)$ is generated by $h_kv_j-h_jv_k$ divided by $\gcd(h_j,h_k)$.

**The exact height.**

Let $L$ be given by (12). Replacing $u_j$ by $u_j+tv_j$ ($t\in\mathbb Z$) changes $b_j$ to $b_j-gh_jt$. Put $x_j=|v_j|$, let $r_j=u_j\cdot v_j$ be the Euclidean inner product, and

$$
S=\sum_j\frac{h_j^2}{x_j^2},\qquad X=\prod_kx_k,\qquad \rho=g\sum_j\frac{h_j^2r_j}{x_j^2}+b\cdot h .
$$

In the expansion of $\det Z$ in the proof of Theorem 12, $\hat u_j\overline{\hat v_j}=r_j+i$. The left-hand side there has modulus $X\,H(L)$, the imaginary part of the right-hand side is $gX^2S$ and the real part is $X^2\rho$, so

$$
H(L)^2=X^2\bigl(g^2S^2+\rho^2\bigr).
\tag{14}
$$

The number $\rho$ does not change when $u_j$ is replaced by $u_j+tv_j$: $r_j$ becomes $r_j+tx_j^2$ and $b_j$ becomes $b_j-gh_jt$. If all $x_j=1$, that is $v_j\in\{\pm e_j,\pm f_j\}$, we take for $u_j$ the unit vector orthogonal to $v_j$ with $\langle u_j,v_j\rangle=1$. Then $r_j=0$ and

$$
H(L)^2=g^2|h|^4+c^2,\qquad c=b\cdot h\in\mathbb Z .
\tag{15}
$$

*The integer $c$ is an invariant of $L$* (when all $x_j=1$ and the $u_j$ are chosen in this way). By Theorem 12, once the signs of the $v_j$ are fixed, the $u_j$ are fixed, $h$ is determined up to an overall sign, and a generator $w$ of $L/P$ is determined up to sign and up to adding an element of $P$, where $P$ is the second summand of (12). Since $g>0$, the signs of $w$ and $h$ change together, and $(w,h,b)\mapsto(-w,-h,-b)$ does not change $c$. Adding $\sum_jy_jv_j$ with $h\cdot y=0$ to $w$ does not change $c$. Replacing $v_j$ by $-v_j$ changes the signs of $u_j$, $h_j$ and $b_j$, and $c$ is unchanged.

*Primitivity.* Let $(u_j,v_j)$ be markings, $h\in\mathbb Z^n$ primitive with all $h_j\ne0$, $g\ge1$ and $b\in\mathbb Z^n$. The right-hand side of (12) is an isotropic lattice of rank $n$, and it is primitive if and only if $\gcd(g,\,b\cdot h)=1$. Indeed, a rational combination $\alpha w+\sum_jy_jv_j$ with $h\cdot y=0$, where $w=\sum_j(gh_ju_j+b_jv_j)$, is an integral vector if and only if $\alpha g\in\mathbb Z$ and $y_j+\alpha b_j\in\mathbb Z$ for all $j$. Write $\alpha=t/g$ with $t\in\mathbb Z$. A vector $y$ with $y+\alpha b\in\mathbb Z^n$ and $h\cdot y=0$ exists if and only if $\alpha\,(b\cdot h)\in\mathbb Z$, because $h$ is primitive; that is, if and only if $g$ divides $t\,(b\cdot h)$. The lattice is primitive exactly when this forces $g\mid t$ for every $t$, that is when $\gcd(g,b\cdot h)=1$. For $g=1$ it is always primitive.

*Indecomposability.* A primitive lattice of the form (12) is indecomposable. If it were split across a proper nonempty set $A$, then $L\cap V_A$, with $V_A=\bigoplus_{j\in A}U_j$, would have rank $|A|$ (Lemma 7). But a vector $aw+\sum_jy_jv_j$ of $L$ in $V_A$ has $agh_l=0$ for a torus $l\notin A$, so $a=0$, and $L\cap V_A\subset\{\sum_{j\in A}y_jv_j:\ h\cdot y=0\}$, which has rank $|A|-1$ because the $h_j$ are nonzero.

**Theorem 17 (one relation class).**
Let $n\ge3$ and put $\mathcal B_n=\min\bigl(2(n+1)^2,\,(n+6)^2\bigr)$; this is $2(n+1)^2$ for $n\le11$ and $(n+6)^2$ for $n\ge12$. Let $L$ be an indecomposable primitive Lagrangian in which every pair of tori is related, and suppose that $L$ is not a product kernel.

- (a) If $H(L)^2<\mathcal B_n$, then $L$ has the normal form (12) with $g=1$, with $(|h_1|,\dots,|h_n|)$ a permutation of $(2,1,\dots,1)$, and with $v_j\in\{\pm e_j,\pm f_j\}$ for all $j$; with $u_j$ chosen as in (15),

$$
H(L)^2=(n+3)^2+c^2,\qquad c=b\cdot h\in\mathbb Z .
$$

- (b) Conversely, for each choice of the frames (the line of $v_j$ is that of $e_j$ or that of $f_j$; $2^n$ choices), of the torus $j$ with $|h_j|=2$ ($n$ choices), of the signs of $h$ up to an overall sign ($2^{n-1}$ choices) and of $c\in\mathbb Z$ there is exactly one such lattice. It is primitive, indecomposable and not a product kernel, and different choices give different lattices. So the number of these lattices with $H^2=(n+3)^2+c^2$ is $n\,2^{2n-1}$ for $c=0$ and $n\,2^{2n}$ for each $c^2>0$ (the two signs of $c$ together).

- (c) The bound $\mathcal B_n$ cannot be improved. For $n\le11$ the lattice (12) with $g=1$, $h=(2,1,\dots,1)$, $v_1=e_1+f_1$, $u_1=e_1$, $(u_j,v_j)=(e_j,f_j)$ for $j\ge2$ and $b=(-1,0,\dots,0)$ has $H^2=2(n+1)^2$. For $n\ge12$ the lattice with $g=1$, $h=(2,2,1,\dots,1)$, $(u_j,v_j)=(e_j,f_j)$ for all $j$ and $b=0$ has $H^2=(n+6)^2$. Both are indecomposable, not product kernels, have one relation class, and are not of the form in (a).

*Proof.*
By Theorem 12 $L$ has the normal form, and since it is not a product kernel, $g\ge2$ or some $|h_j|\ge2$. By (14), $H\ge gXS=:gF$, where $F=\sum_jh_j^2X/x_j^2$.

(i) Let $g\ge2$. By the inequality of arithmetic and geometric means $F\ge\sum_jX/x_j^2\ge nX^{1-2/n}\ge n$, so $H\ge2n$, and $4n^2\ge2(n+1)^2$ for $n\ge3$.

(ii) Let $g=1$ and all $x_j=1$. By (15), $H^2=|h|^4+c^2$. Here $|h|^2=n+\sum_j(h_j^2-1)$, and each term of the sum is one of $0,3,8,\dots$. Since $L$ is not a product kernel the sum is not zero, so it is $3$ (exactly one $|h_j|=2$) or at least $6$. In the second case $H\ge n+6$. The first case is the form in (a).

(iii) Let $g=1$, $|h_1|\ge2$, and let some $x_k^2\ge2$. We show $F\ge\sqrt2\,(n+1)$. Put $Q=\prod_{k\ge2}x_k$.

If $x_1^2\ge2$, then

$$
F\ \ge\ \frac{4Q}{x_1}+x_1\sum_{j\ge2}\frac{Q}{x_j^2}\ \ge\ \frac4{x_1}+(n-1)\,x_1\,Q^{(n-3)/(n-1)}\ \ge\ \frac4{x_1}+(n-1)x_1 .
$$

The right side increases for $x_1^2\ge4/(n-1)$, and for $n\ge3$ this range contains $x_1\ge\sqrt2$. At $x_1=\sqrt2$ it equals $(n+1)\sqrt2$.

If $x_1=1$, let $T=\{j\ge2:x_j^2\ge2\}$ and $t=|T|\ge1$. Then $Q=\prod_{j\in T}x_j\ge2^{t/2}$, and

$$
F\ \ge\ 4Q+\sum_{j\ge2}\frac{Q}{x_j^2}\ \ge\ (4+n-1-t)\,Q+t\,Q^{1-2/t}.
$$

For $t=1$ this is $(n+2)Q+1/Q\ge(n+2)\sqrt2$. For $t\ge2$ it is at least $(n+3-t)\,2^{t/2}=\sqrt2\,\varphi(t)$ with $\varphi(t)=(n+3-t)\,2^{(t-1)/2}$. Now $\varphi(t+1)/\varphi(t)=\sqrt2\,(n+2-t)/(n+3-t)\ge1$ when $n+2-t\ge1+\sqrt2$, which holds for $t\le n-2$. So $\varphi(t)\ge\varphi(1)=n+2$ for $1\le t\le n-1$.

In both cases $H^2\ge2(n+1)^2$. Together (i)–(iii) prove (a).

(b) Fix the frames, with $v_j\in\{e_j,f_j\}$, and $h$ and $c$, and choose $b\in\mathbb Z^n$ with $b\cdot h=c$. The lattice (12) with $g=1$ is primitive and indecomposable by the two paragraphs before the theorem. Two choices of $b$ with the same $b\cdot h$ give generators $w$ that differ by an element of $P$, so the lattice depends only on the frames, $h$ and $c$. It is not a product kernel by Theorem 12, because some $|h_j|=2$. The lattices are distinct: by the uniqueness in Theorem 12, $L$ determines the lines of the $v_j$; with $v_j\in\{e_j,f_j\}$ it determines $h$ up to an overall sign; and $c$ is an invariant.

(c) In the first example $X^2=2$, $S=4/2+(n-1)=n+1$, $r_1=e_1\cdot(e_1+f_1)=1$ and $\rho=4\cdot\frac12+b\cdot h=2-2=0$, so $H^2=2(n+1)^2$ by (14). In the second example $|h|^2=n+6$ and $c=0$ in (15). Both are primitive ($g=1$) and indecomposable, every pair of tori is related, and they are not product kernels because some $|h_j|=2$. They are not of the form in (a): in the first $x_1^2=2$, in the second two of the $|h_j|$ are $2$, and $x_j$ and $|h_j|$ are determined by $L$. ∎

**Remark 18.**
The proof of (iii) also shows which lattices with one relation class come next. For $n\le11$ the first of these are lattices with $g=1$, one $|h_j|=2$, $x_j^2=2$ at that torus and $x_k=1$ at the others, of height $H^2=2(n+1)^2+2\rho^2$ by (14). The enumeration of Section 30 finds them for $4\le n\le8$, with the same numbers $n\,2^{2n-1}$ and $n\,2^{2n}$ of lattices; we have not written a proof of these numbers. The next candidates are $(n+6)^2$ (two of the $|h_j|$ equal to $2$), values above $2(n+\frac52)^2$ ($|h_1|=2$ and $x_2^2=2$ at another torus) and $4n^2$ ($g=2$).

## 7. The first height that is not a product kernel

Recall $V=\bigoplus_{j=1}^nU_j$, $L\subset V$ a primitive Lagrangian, $R=(C\ D)$ a basis matrix, $H(L)=|\det(iC+D)|$, $H^2=\sum_S(\det R_S)^2$ over the $n$-sets $S$ of columns. “Product kernel” means $K(l,m)$ of (11) for some markings. Two tori $j\ne k$ are related if $L\cap(U_j\oplus U_k)\ne0$. For a set $Z$ of tori put $V_Z=\bigoplus_{j\in Z}U_j$.

**Theorem 19 (the first height that is not a product kernel).**
Let $h_n$ be the smallest height of an indecomposable primitive Lagrangian on $n$ tori that is not a product kernel. Then

$$
h_3^2=32,\qquad h_n=\min(2n-3,\;n+3)\ \ (n\ge4),
$$

that is $h_4^2=25$, $h_5^2=49$, $h_6^2=81$ and $h_n=n+3$ for $n\ge7$.

The upper bounds are the two families of Proposition 15. The values at $n=3,4$ are Corollary 13 and Theorem 14. The lower bound is proved by hand for all $n\ge4$ in Sections 19–22. The enumeration by computer of Section 30, on which the cases $n=5,6$ rested in the previous version, is now a check. Section 31 keeps the earlier proof for $n\ge7$, an induction that starts from $h_6\ge9$.

The proof separates the lattices by their relation classes (Lemma 16). If there is one class, every pair of tori is related, and Proposition 15(a) gives $H\ge n+3$; Theorem 17 lists the lattices just above this value. If there are two or more classes, Theorem 28 below gives $H\ge2n-3$ and lists the lattices with equality. For two classes this is Theorem 25, and for three or more it is Theorem 27.

### 7.1 Tight cuts

In this section $L\subset V$ is an indecomposable primitive Lagrangian. For a set $a$ of tori write $\pi_a$ for the projection to $V_a$ and

$$
N_a=L\cap V_a,\qquad \nu_a={\rm covol}(N_a),
$$

the Euclidean covolume, with $\nu_a=1$ if $N_a=0$. $N_a$ is isotropic and primitive in $V_a$.

**Lemma 20.**
Let $n\ge2$ and let $Z$ be a set of tori that is neither empty nor the set of all tori. Then $N_Z$ has rank at most $|Z|-1$. In particular $L$ contains no nonzero vector of a single torus.

*Proof.*
An isotropic sublattice of $V_Z$ has rank at most $|Z|$. Suppose that $N_Z$ has rank $|Z|$. For $l\in L$ and $\nu\in N_Z$ we have $\langle\pi_Zl,\nu\rangle=\langle l,\nu\rangle=0$, so $\pi_Zl$ lies in the rational span of the Lagrangian $N_Z$, hence in $N_Z$ by primitivity. Then $\pi_Zl\in L$ and $l-\pi_Zl\in L\cap V_{Z^c}$, so $L$ is split across $Z$. ∎

Call a set $a$ of tori *tight* if it is neither empty nor the set of all tori and $N_a$ has rank $|a|-1$, the largest rank that Lemma 20 allows. A single torus is tight. Let $\mathcal J$ be the rotation by a quarter turn in every $U_j\otimes\mathbb R$, with $\mathcal Je_j=f_j$ and $\mathcal Jf_j=-e_j$, so that $\langle x,y\rangle=(\mathcal Jx)\cdot y$.

**Lemma 21 (the height across a tight cut).**
Let $n\ge2$, let $a$ be a tight set of tori and $b$ its complement. Then $b$ is tight, $N_a\oplus N_b$ is saturated in $L$, and $Q=L/(N_a\oplus N_b)$ is free of rank two. Let $\Pi_a$ be the orthogonal complement of $N_a\otimes\mathbb R\,\oplus\,\mathcal J(N_a\otimes\mathbb R)$ in $V_a\otimes\mathbb R$. It is a plane, and the orthogonal projection of $N_a^\#=\{x\in V_a:\langle x,N_a\rangle=0\}$ to $\Pi_a$ is a lattice $\Gamma_a\subset\Pi_a$ of covolume one. The projection $\pi_a$ followed by the orthogonal projection to $\Pi_a$ induces an injective homomorphism $p_a:Q\to\Gamma_a$. Define $\Pi_b$, $\Gamma_b$, $p_b$ in the same way, and let $\Phi:\Pi_a\to\Pi_b$ be the linear map with $p_b=\Phi\circ p_a$ (it exists because $p_a(Q)$ spans $\Pi_a$). Then $|\det\Phi|=1$. Let $\sigma\ge1$ be the larger singular value of $\Phi$ and $d\ge1$ the index of $p_a(Q)$ in $\Gamma_a$. Then $d$ is also the index of $p_b(Q)$ in $\Gamma_b$, and

$$
H(L)=d\,\nu_a\,\nu_b\,\Bigl(\sigma+\frac1\sigma\Bigr).
\tag{16}
$$

If $w_1,w_2\in L$ represent a basis of $Q$ and $Z_a$, $Z_b$ are the $2\times2$ matrices with rows $p_a(w_k)$ and $p_b(w_k)$ ($k=1,2$) in orthonormal bases of $\Pi_a$ and $\Pi_b$, then $|\det Z_a|=|\det Z_b|=d$ and

$$
H(L)^2=\nu_a^2\,\nu_b^2\,\det\bigl(Z_aZ_a^t+Z_bZ_b^t\bigr).
\tag{17}
$$

*Proof.*
$N_a^\#$ has rank $2|a|-(|a|-1)=|a|+1$. It contains $\pi_a(L)$: for $l\in L$ and $\nu\in N_a$, $\langle\pi_al,\nu\rangle=\langle l,\nu\rangle=0$. The kernel of $\pi_a$ on $L$ is $N_b$, so the rank of $N_b$ is $n$ minus the rank of $\pi_a(L)$, which is at least $n-|a|-1=|b|-1$. By Lemma 20 it is equal to $|b|-1$. So $b$ is tight and $\pi_a(L)$ has finite index in $N_a^\#$.

Since $N_a$ is isotropic, $(\mathcal Jx)\cdot y=\langle x,y\rangle=0$ for $x,y\in N_a$, so $N_a\otimes\mathbb R$ and $\mathcal J(N_a\otimes\mathbb R)$ are orthogonal, and

$$
V_a\otimes\mathbb R=(N_a\otimes\mathbb R)\ \oplus\ \mathcal J(N_a\otimes\mathbb R)\ \oplus\ \Pi_a
$$

is an orthogonal sum. $\Pi_a$ has dimension $2|a|-2(|a|-1)=2$ and is invariant under $\mathcal J$. The vectors $x$ with $\langle x,N_a\rangle=0$ are those orthogonal to $\mathcal JN_a$, so $N_a^\#\otimes\mathbb R=(N_a\otimes\mathbb R)\oplus\Pi_a$. The kernel of the projection of $N_a^\#$ to $\Pi_a$ is $N_a^\#\cap(N_a\otimes\mathbb R)=N_a$, because $N_a$ is primitive. So $\Gamma_a\simeq N_a^\#/N_a$ is a lattice in $\Pi_a$ and ${\rm covol}(\Gamma_a)={\rm covol}(N_a^\#)/{\rm covol}(N_a)$. Now $\mathcal J$ is an integral isometry, so $\mathcal JN_a$ is a primitive sublattice of $V_a$ of covolume $\nu_a$, and $N_a^\#$ is its orthogonal lattice; a primitive sublattice of $\mathbb Z^N$ and its orthogonal lattice have the same covolume. Hence ${\rm covol}(\Gamma_a)=1$. On $\Pi_a$ the map $\mathcal J$ is a rotation by a quarter turn, so $\langle\ ,\ \rangle$ restricted to $\Pi_a$ is the area form up to sign. For $x,y\in N_a^\#$ the pairing $\langle x,y\rangle$ equals the pairing of their projections to $\Pi_a$, because the components in $N_a\otimes\mathbb R$ pair to zero with $N_a^\#\otimes\mathbb R$.

The map $p_a$ is defined on $Q$ because $\pi_a(N_b)=0$ and $N_a$ projects to zero in $\Pi_a$. It is injective: if $l\in L$ and $\pi_al$ projects to zero, then $\pi_al\in(N_a\otimes\mathbb R)\cap V_a=N_a$ and $l-\pi_al\in L\cap V_b=N_b$. The same holds for $p_b$. So $Q$ embeds into the lattice $\Gamma_a$ and is torsion-free; its rank is $n-(|a|-1)-(|b|-1)=2$. Hence $N_a\oplus N_b$ is saturated in $L$, and a basis of $N_a$, a basis of $N_b$ and two vectors $w_1,w_2$ representing a basis of $Q$ form a basis of $L$. The lattices $N_a$ and $N_b$ are orthogonal, so ${\rm covol}(N_a\oplus N_b)=\nu_a\nu_b$. The projection of $w_k$ to the orthogonal complement of $(N_a\oplus N_b)\otimes\mathbb R$ is $(p_a(w_k),p_b(w_k))\in\Pi_a\oplus\Pi_b$, because $\pi_aw_k\in(N_a\otimes\mathbb R)\oplus\Pi_a$ and $\pi_bw_k\in(N_b\otimes\mathbb R)\oplus\Pi_b$. This gives (17).

Isotropy and the remark on the area form give $0=\langle w_1,w_2\rangle=\pm\det Z_a\pm\det Z_b$, the signs depending on the orientations of the bases. So $|\det Z_a|=|\det Z_b|$. This number is the index $d$ of $p_a(Q)$ in $\Gamma_a$, since ${\rm covol}(\Gamma_a)=1$, and $d\ge1$ because $p_a$ is injective. In the chosen bases $Z_b=Z_a\Phi^t$, so $|\det\Phi|=1$ and the singular values of $\Phi$ are $\sigma\ge1$ and $1/\sigma$. Then

$$
\det(Z_aZ_a^t+Z_bZ_b^t)=d^2\det(I+\Phi^t\Phi)=d^2(1+\sigma^2)(1+\sigma^{-2})=d^2\Bigl(\sigma+\frac1\sigma\Bigr)^2 .\qquad\blacksquare
$$

Two consequences for a tight set $b$ with complement $a$. First, $H(L)\ge2\nu_a\nu_b$. Secondly, $\pi_b(L)$ has finite index in $N_b^\#$ and the kernel of $\pi_b$ on $L$ is $N_a$, so over $\mathbb Q$ the projection induces an isomorphism

$$
(L\otimes\mathbb Q)/\bigl((N_a\oplus N_b)\otimes\mathbb Q\bigr)\ \longrightarrow\ (N_b^\#\otimes\mathbb Q)/(N_b\otimes\mathbb Q)
\tag{18}
$$

of two-dimensional spaces. This holds for every $n\ge2$. For $a=\{j\}$ we have $\nu_a=1$, $N_a=0$, $\Gamma_a=U_j$, and (16) contains the statements $D=d^2\nu_b^2$ and $4D\le H^2$ of Lemma 32 below.

**Lemma 22.**
Let $n\ge3$, let $j$ be a torus and $b$ the set of the other tori. Suppose that

$$
N_b=\Bigl\{\sum_{i\ne j}y_iv_i:\ h\cdot y=0\Bigr\}
$$

with primitive vectors $v_i\in U_i$ and $h\in\mathbb Z^b$ with all $h_i\ne0$. Then every pair of tori is related in $L$.

*Proof.*
For distinct $i,k\ne j$ the vector $h_iv_k-h_kv_i$ lies in $N_b\subset L$. Let $k\ne j$. The vector $v_k$ pairs to zero with $N_b$, so $v_k\in N_b^\#$. The set $\{j\}$ is tight, so $b$ is tight and $\pi_b(L)$ has finite index in $N_b^\#$ (Lemma 21). So there are an integer $t\ge1$ and $l\in L$ with $\pi_bl=tv_k$. This $l$ is a nonzero vector of $L\cap(U_k\oplus U_j)$. ∎

**Lemma 23 (the hyperplane of a relation class).**
Let $n\ge3$ and let $a$ be a relation class of $L$ with $s=|a|\ge2$ that is not the set of all tori. Then there are primitive vectors $v_i\in U_i$ ($i\in a$), unique up to sign, and a primitive $h\in\mathbb Z^a$ with all $h_i\ne0$ such that

$$
N_a=\Bigl\{\sum_{i\in a}y_iv_i:\ y\in\mathbb Z^a,\ h\cdot y=0\Bigr\}.
$$

In particular $a$ is tight. Put $x_i=|v_i|$, $S_a=\sum_{i\in a}h_i^2/x_i^2$ and $X_a=\prod_{i\in a}x_i$. Then

$$
\nu_a^2=X_a^2S_a\ \ge\ s,\qquad X_aS_a\ \ge\ s .
$$

Let $u_i\in U_i\otimes\mathbb Q$ be the vector orthogonal to $v_i$ with $\langle u_i,v_i\rangle=1$. Then every $x\in N_a^\#$ is of the form $x=\sum_{i\in a}(g\,h_iu_i+\beta_iv_i)$ with an integer $g=g(x)$ and $\beta\in\mathbb Q^a$, and there is an orthonormal basis $(\hat\xi,\hat\eta)$ of $\Pi_a$ in which the projection of $x$ to $\Pi_a$ is

$$
\Bigl(g(x)\sqrt{S_a},\ \frac{\beta\cdot h}{\sqrt{S_a}}\Bigr).
\tag{19}
$$

The vectors $x\in N_a^\#$ with $g(x)=0$ are the $\sum_i\beta_iv_i$ with $\beta\in\mathbb Z^a$, and $\Gamma_a\cap\mathbb R\hat\eta=\mathbb Z\cdot(0,1/\sqrt{S_a})$.

*Proof.*
We repeat the step “the directions $v_j$” of the proof of Theorem 12 inside $a$. Call one torus of $a$ the torus $1$. For $k\in a$, $k\ne1$, choose $0\ne\lambda_{1k}\in L\cap(U_1\oplus U_k)$; both components are nonzero by Lemma 20. Two of these vectors pair to zero and share only the torus $1$, so their components in $U_1$ are proportional (for $s=2$ there is only one such vector). Let $v_1$ be the primitive vector on this line and $v_k$ the primitive vector on the line of the component of $\lambda_{1k}$ in $U_k$. The $s-1$ vectors $\lambda_{1k}$ are independent and lie in $\bigoplus_{i\in a}\mathbb Q v_i$, so $L\cap\bigoplus_{i\in a}\mathbb Q v_i$ has rank at least $s-1$. It is isotropic and contained in $V_a$, so by Lemma 20 its rank is $s-1$. Since $L$ and the $v_i$ are primitive, it is a primitive sublattice of corank one in $\bigoplus_{i\in a}\mathbb Z v_i$, so it is $\{\sum y_iv_i:h\cdot y=0\}$ with $h\in\mathbb Z^a$ primitive. If $h_i=0$, then $v_i$ would be a vector of $L$ in a single torus, against Lemma 20. This lattice is contained in $N_a$, both are primitive, and $N_a$ has rank at most $s-1$; so they are equal. The projection of $N_a$ to $U_i$ spans $\mathbb Q v_i$, because $h_kv_i-h_iv_k\in N_a$ for a second torus $k\in a$; so $v_i$ is determined by $L$ up to sign.

The $v_i$ are mutually orthogonal of lengths $x_i$, and the maximal minors of a basis of $h^\perp\cap\mathbb Z^a$ are $\pm h_i$ (proof of Theorem 12). By the Cauchy–Binet formula $\nu_a^2=\sum_ih_i^2\prod_{k\ne i}x_k^2=X_a^2S_a$. Each term is at least $1$, so $\nu_a^2\ge s$. By the inequality of arithmetic and geometric means, $X_aS_a=\sum_ih_i^2X_a/x_i^2\ge s\,X_a^{1-2/s}\ge s$, as $s\ge2$.

We have $|u_i|=1/x_i$. Write $x\in V_a$ as $\sum_i(p_iu_i+\beta_iv_i)$ with rational $p_i,\beta_i$. Then $\langle x,\sum_iy_iv_i\rangle=p\cdot y$, so $x\in N_a^\#$ if and only if $p\in\mathbb Q h$. Also $p_i=\langle x,v_i\rangle\in\mathbb Z$, and $h$ is primitive, so $p=gh$ with $g\in\mathbb Z$. Put $\xi=\sum_ih_iu_i$ and $\eta=\sum_i(h_i/x_i^2)v_i$. Both are orthogonal to $N_a$ and to $\mathcal JN_a$ (note $\mathcal Jv_k=-x_k^2u_k$), they are orthogonal to each other, and $|\xi|^2=|\eta|^2=S_a$. So $\hat\xi=\xi/\sqrt{S_a}$, $\hat\eta=\eta/\sqrt{S_a}$ is an orthonormal basis of $\Pi_a$, and $x\cdot\hat\xi=g\sqrt{S_a}$, $x\cdot\hat\eta=(\beta\cdot h)/\sqrt{S_a}$. If $g=0$ then $x=\sum_i\beta_iv_i$ is integral, and $\beta\in\mathbb Z^a$ because the $v_i$ are primitive. Conversely every $\sum_i\beta_iv_i$ with $\beta\in\mathbb Z^a$ lies in $N_a^\#$. Since $h$ is primitive, $\beta\cdot h$ takes every integer value, which gives the last statement. ∎

In the situation of Lemmas 21 and 23 we write $g_a(q)$ for the integer $g(x)$ of any $x=\pi_al$ with $l\in L$ representing $q\in Q$; then $g_a:Q\to\mathbb Z$ is a homomorphism and $p_a(q)$ has the coordinates (19).

### 7.2 Two classes

The lattices that will give equality have a disconnected matroid, so we first treat case (II) of Section 3.

**Proposition 24 (case (II)).**
Let $n\ge2$ and let $L$ be an indecomposable primitive Lagrangian whose matroid is not connected: $M(L)=M_1\oplus M_2$ with components a transversal $C$ and $\tau(C)$. Choose the frames $(u_j,v_j)\in\{(e_j,f_j),(f_j,-e_j)\}$ so that $C=\{u_j\}$ and $\tau(C)=\{v_j\}$.

- (a) $L=W\oplus W^\perp$, where $W=L\cap\bigoplus_j\mathbb Z u_j$ has some rank $p$ with $1\le p\le n-1$, and $W^\perp=L\cap\bigoplus_j\mathbb Z v_j$ is the orthogonal lattice of $W$ in $\mathbb Z^n$ when both are written in coordinates. Moreover

$$
H(L)={\rm covol}(W)^2=\sum(\text{maximal minors of }W)^2\ \ge\ b(M(W))\ \ge\ p(n-p)+1 .
$$

- (b) If $p\in\{1,n-1\}$, then $L$ has the normal form (12) with $g=1$, $b\cdot h=0$ and all $x_j=1$; every pair of tori is related.

- (c) If $2\le p\le n-2$, then $L$ has at least two relation classes and $H(L)\ge2n-3$. Equality $H(L)=2n-3$ holds if and only if, after exchanging $C$ and $\tau(C)$ if necessary,

$$
W=\Bigl\langle\ u_{s_1}+\sum_{k\in P}\delta_ku_k,\ \ u_{s_2}+\varepsilon\sum_{k\in P}\delta_ku_k\ \Bigr\rangle
\tag{20}
$$

for a partition of the tori into $\{s_1,s_2\}$ and $P$ and signs $\delta_k,\varepsilon=\pm1$. Every lattice $W\oplus W^\perp$ with $W$ as in (20) is an indecomposable primitive Lagrangian in case (II) with $H=2n-3$. Its relation classes are $\{s_1,s_2\}$ and $P$. There are $n(n-1)\,2^{2n-2}$ of these lattices for $n\ge5$ and $384$ for $n=4$.

- (d) Let $L$ be any indecomposable primitive Lagrangian. Its matroid is not connected if and only if, in some frames, $L\otimes\mathbb Q$ is the row space of $(I\ \,S)$ with $S$ rational and symmetric and with $S_{ik}=0$ unless exactly one of $i,k$ lies in $A$, for some set $A$ of tori. For the lattices (20) of (c) one can take $A=\{s_1,s_2\}$, and $L$ is then the row lattice of $(I\ \,B)$, where $B$ has entries $\pm1$ on the edges of the complete bipartite graph $K_{2,n-2}$ between $\{s_1,s_2\}$ and $P$ and $0$ elsewhere, and its $2\times(n-2)$ block has rank one (the columns are $\pm(1,\epsilon)^t$); not every choice of signs on the edges gives such a lattice. The lattice of Proposition 15(b) is one of them.

*Proof.*
(a) Since $M$ is the direct sum of its restrictions to $C$ and $\tau(C)$, the row space of $R$ is the direct sum of its intersections with the coordinate subspaces of $C$ and of $\tau(C)$. For $w\in L$ the two parts of $w$ are integral vectors in the rational span of $L$, so they lie in $L$ by primitivity. Hence $L=W\oplus W'$ with $W'=L\cap\bigoplus_j\mathbb Z v_j$. Since $\langle\sum_ja_ju_j,\sum_jy_jv_j\rangle=a\cdot y$, isotropy gives $W'\subset W^\perp$. Both are primitive of rank $n-p$, so $W'=W^\perp$. The ranks $p$ and $n-p$ are positive, because a transversal consisting of loops would give a split lattice. $W$ and $W^\perp$ lie in orthogonal coordinate subspaces, so $H={\rm covol}(W)\,{\rm covol}(W^\perp)={\rm covol}(W)^2$, a primitive lattice and its orthogonal lattice having the same covolume. The Cauchy–Binet formula gives the sum of squared minors, which is at least the number of bases of $M(W)=M|C$. This matroid is connected of rank $p$ and nullity $n-p$, and Lemma 8 applies.

(b) Let $p=1$. Then $W=\mathbb Z\sum_jh_ju_j$ with $h$ primitive. All $h_j\ne0$: otherwise $v_j\in W^\perp\subset L$, against Lemma 20. So $L=\mathbb Z\sum_jh_ju_j\oplus\{\sum_jy_jv_j:h\cdot y=0\}$, which is (12) with $g=1$ and $b=0$. For $p=n-1$ exchange the roles of $u$ and $v$.

(c) Let $2\le p\le n-2$, so $n\ge4$, and suppose that every pair of tori is related. For a vector of $L\cap(U_i\oplus U_k)$ its part in $W$ and its part in $W^\perp$ lie in $L$ and are supported on the tori $i$ and $k$; by Lemma 20 such a part, if nonzero, has both components nonzero. Write $i\parallel k$ if $W^\perp$ contains a nonzero vector supported on $\{i,k\}$ and $i\perp k$ if $W$ does. Every pair satisfies at least one of the two. If $i\parallel k$ and $k\perp l$ with $l\ne i$, take $\alpha v_i+\beta v_k\in W^\perp$ and $au_k+bu_l\in W$ with nonzero coefficients; the inner product of their coordinate vectors is $a\beta\ne0$, which contradicts $W\perp W^\perp$. If $i\parallel k$ and $i\perp k$, take a third torus $l$; it is related to $k$, and $l\parallel k$ contradicts $k\perp i$, while $l\perp k$ contradicts $i\parallel k$. Hence a given torus $k$ satisfies $k\parallel i$ for all $i\ne k$, or $k\perp i$ for all $i\ne k$. In the first case $W^\perp$ contains $n-1$ independent vectors $\alpha_iv_i+\beta_iv_k$, so $n-p\ge n-1$. In the second case $p\ge n-1$ in the same way. Both contradict $2\le p\le n-2$. So there are at least two relation classes, and $H\ge p(n-p)+1\ge2(n-2)+1$ by (a).

Let $H=2n-3$. Then $p\in\{2,n-2\}$, all nonzero maximal minors of $W$ are $\pm1$, and $M(W)$ has exactly $p(n-p)+1$ bases, so $M(W)\simeq T_{p,n-p}$ by Lemma 9. If $p=n-2$ exchange $C$ and $\tau(C)$; this replaces $W$ by $W^\perp$, whose nonzero maximal minors are also $\pm1$ and whose matroid is $\tau(M(W))^*\simeq T_{2,n-2}$. The matroid $T_{2,n-2}$ consists of a set $P$ of $n-2$ mutually parallel elements and two more elements $s_1,s_2$; its bases are $\{s_1,s_2\}$ and the pairs $\{s_i,k\}$ with $k\in P$. The minor on the columns $s_1,s_2$ is $\pm1$, so $W$ is the row lattice of a matrix $(I_2\ \,A)$ with the identity in the columns $s_1,s_2$. The entries of $A$ are, up to sign, the minors on the pairs $\{s_i,k\}$, so they are $\pm1$, and the columns of $A$ are mutually parallel. So the column $k$ is $\delta_k(1,\varepsilon)^t$ with a common $\varepsilon$, which is (20).

Conversely let $W$ be given by (20). It is primitive, so $L=W\oplus W^\perp$ is a primitive isotropic lattice of rank $n$. The maximal minors of $W$ are $1$ on $\{s_1,s_2\}$, $\pm1$ on the $2(n-2)$ pairs $\{s_i,k\}$ and $0$ on the pairs in $P$, so $H={\rm covol}(W)^2=2n-3$ and $M(W)\simeq T_{2,n-2}$. The matroid of $L$ is the direct sum of $M(W)$ on $C$ and $M(W^\perp)=\tau(M(W))^*$ on $\tau(C)$, two connected matroids exchanged by $\tau$, so $L$ is indecomposable (Section 3) and in case (II).

*The classes.* For $k,k'\in P$ the vector $\delta_kv_k-\delta_{k'}v_{k'}$ lies in $W^\perp$, and $u_{s_1}-\varepsilon u_{s_2}$ lies in $W$. So $P$ lies in one class, and $s_1,s_2$ lie in one class. The torus $s_1$ is not related to $k\in P$. A vector of $W$ supported on $\{s_1,k\}$ is a combination of the two generators in which the second has coefficient zero (look at $u_{s_2}$) and the first has coefficient zero (look at $u_{k'}$ for another $k'\in P$, which exists as $n-2\ge2$). A vector $\sum y_jv_j$ of $W^\perp$ supported on $\{s_1,k\}$ satisfies $y_{s_1}+\delta_ky_k=0$ and $\varepsilon\delta_ky_k=0$, so it is zero. The same holds for $s_2$.

*The number.* For $n\ge5$ the component of rank $2$ is $C$, so $L$ determines $C$, that is the frames ($2^n$ choices). For $n\ge4$, $P$ is the only parallel class of $M(W)$ with $n-2\ge2$ elements, so $L$ determines the pair $\{s_1,s_2\}$ ($\binom n2$ choices), and then $(\delta,\varepsilon)$ by the uniqueness of the reduced row echelon form ($2^{n-1}$ choices). This gives $2^n\binom n22^{n-1}=n(n-1)2^{2n-2}$ lattices. For $n=4$ both $C$ and $\tau(C)$ have rank $2$ and $W^\perp$ is of the form (20) in the frames $(v_j,-u_j)$, so every lattice is counted twice, and $384$ remain.

(d) Let $M(L)$ be not connected, so that (a) holds, and choose a set $A$ of $p$ tori such that the minor of $W$ on the columns $u_j$, $j\in A$, is nonzero. Then the minor of $W^\perp$ on the columns $v_j$, $j\notin A$, is nonzero. Pass to the frames $(u_j',v_j')=(u_j,v_j)$ for $j\in A$ and $(v_j,-u_j)$ for $j\notin A$. The minor of $L$ on the columns $u_j'$ is nonzero, so $L\otimes\mathbb Q$ is the row space of $(I\ \,S)$, and $S$ is symmetric by isotropy. The rows with index in $A$ come from $W$ and are supported on $u_j'$ ($j\in A$) and $v_j'$ ($j\notin A$); the rows with index outside $A$ come from $W^\perp$ and are supported on $u_j'$ ($j\notin A$) and $v_j'$ ($j\in A$). So $S$ has entries only between $A$ and its complement. For (20) and $A=\{s_1,s_2\}$ the rows are $u'_{s_1}-\sum_{k\in P}\delta_kv_k'$, $u'_{s_2}-\varepsilon\sum_{k\in P}\delta_kv_k'$ and $u_k'-\delta_kv'_{s_1}-\varepsilon\delta_kv'_{s_2}$ for $k\in P$; they are integral, and a row lattice of $(I\ \,B)$ is primitive. Conversely, if $S$ has entries only between $A$ and its complement, the row space is the direct sum of its intersections with the coordinate subspaces of the transversal $C'=\{u_j:j\in A\}\cup\{v_j:j\notin A\}$ and of $\tau(C')$. So $\operatorname{r}(C')+\operatorname{r}(\tau(C'))=n$, and $M(L)$ is not connected. ∎

**Theorem 25 (two relation classes).**
Let $n\ge4$ and let $L$ be an indecomposable primitive Lagrangian with exactly two relation classes $a$ and $b$, of sizes $s_a$ and $s_b$. Then $s_a\ge2$, $s_b\ge2$ and

$$
H(L)\ \ge\ s_as_b+1\ \ge\ 2n-3 .
$$

If $H(L)=s_as_b+1$, then the matroid of $L$ is not connected, and in the notation of Proposition 24(a) $p\in\{s_a,s_b\}$, the nonzero maximal minors of $W$ are $\pm1$, and $M(W)\simeq T_{p,n-p}$.

*Proof.*
*No class is a single torus.* Let $a=\{j\}$. Then $b$ is a relation class with $n-1\ge2$ tori and is not the set of all tori, so by Lemma 23 $N_b=L\cap V_b$ is of the form required in Lemma 22. By that lemma $j$ is related to the tori of $b$, a contradiction.

So Lemma 23 applies to $a$ and to $b$. Both are tight, and we use Lemma 21 for the cut $(a,b)$, with the homomorphisms $g_a,g_b:Q\to\mathbb Z$ and the notation $S_a,X_a,S_b,X_b$, $(\hat\xi_a,\hat\eta_a)$, $(\hat\xi_b,\hat\eta_b)$ of Lemma 23.

*If $g_a(q)=g_b(q)=0$ then $q=0$.* Let $l\in L$ represent $q\ne0$ with $g_a(q)=g_b(q)=0$. By Lemma 23, $\pi_al$ and $\pi_bl$ are integral combinations of the $v_i$, so $l$ lies in $L_0=L\cap\bigoplus_{i}\mathbb Q v_i$, the sum over all tori, and $l\notin N_a\oplus N_b$. Since $N_a\oplus N_b\subset L_0$ is saturated in $L$ of rank $n-2$ (Lemma 21), $L_0$ has rank at least $n-1$. Rank $n$ would give $L=\bigoplus_i\mathbb Z v_i$ by primitivity, which is split. So $L_0=\{\sum_iy_iv_i:\tilde h\cdot y=0\}$ with $\tilde h\in\mathbb Z^n$ primitive, and all $\tilde h_i\ne0$ because $v_i\notin L$. Then $\tilde h_kv_i-\tilde h_iv_k\in L$ for all $i\ne k$, and every pair of tori is related. This contradicts the assumption of two classes.

Hence $(g_a,g_b):Q\to\mathbb Z^2$ is injective. Let $G\ne0$ be its determinant in the basis $w_1,w_2$. Apply the Cauchy–Binet formula to the $2\times4$ matrix $(Z_a\ Z_b)$ of (17), in the bases $(\hat\xi_a,\hat\eta_a,\hat\xi_b,\hat\eta_b)$. The minors on the columns $(\hat\xi_a,\hat\eta_a)$ and $(\hat\xi_b,\hat\eta_b)$ are $\pm d$, and by (19) the minor on the columns $(\hat\xi_a,\hat\xi_b)$ is $G\sqrt{S_aS_b}$. With $\nu_a^2\nu_b^2=X_a^2X_b^2S_aS_b$ this gives

$$
H^2\ \ge\ \nu_a^2\nu_b^2\,\bigl(2d^2+G^2S_aS_b\bigr)\ \ge\ Y^2\bigl(2d^2\,\Theta+\Theta^2\bigr),\qquad \Theta=S_aS_b,  Y=X_aX_b .
\tag{21}
$$

By Lemma 23, $Y\Theta\ge s_as_b$ and $Y^2\Theta=\nu_a^2\nu_b^2\ge s_as_b$.

If $d\ge2$, then $H^2\ge(Y\Theta)^2+8Y^2\Theta\ge(s_as_b)^2+8s_as_b>(s_as_b+1)^2$.

Let $d=1$. Then $p_a(Q)=\Gamma_a$, so there is $l_0\in L$ with $p_a(l_0)=(0,1/\sqrt{S_a})$. Since $g_a(l_0)=0$ and $l_0\notin N_a\oplus N_b$, $g_b(l_0)\ne0$, and $p_b(l_0)$ has length at least $\sqrt{S_b}$ by (19). As $p_b=\Phi\circ p_a$, the singular value $\sigma$ of Lemma 21 satisfies $\sigma\ge|p_b(l_0)|/|p_a(l_0)|\ge\sqrt\Theta$. If $\Theta\ge1$, then $\sigma+1/\sigma\ge\sqrt\Theta+1/\sqrt\Theta$, because $t+1/t$ increases for $t\ge1$, and (16) gives

$$
H\ \ge\ Y\sqrt\Theta\,\Bigl(\sqrt\Theta+\frac1{\sqrt\Theta}\Bigr)=Y\Theta+Y\ \ge\ s_as_b+1 .
$$

If $\Theta<1$, then (16) gives $H\ge2\nu_a\nu_b=2Y\sqrt\Theta>2Y\Theta\ge2s_as_b>s_as_b+1$.

Finally $s_a,s_b\ge2$ and $s_a+s_b=n$ give $s_as_b\ge2(n-2)$.

*Equality.* Let $H=s_as_b+1$. By the above $d=1$, $\Theta\ge1$, $Y=1$, $Y\Theta=s_as_b$ and $\sigma=\sqrt\Theta$. From $Y=1$ all $x_i=1$, so the $u_i$ are integral and $(u_i,v_i)$ is one of the frames $(e_i,f_i)$, $(f_i,-e_i)$ up to a common sign; and $S_a=|h^a|^2\ge s_a$, $S_b=|h^b|^2\ge s_b$ with product $s_as_b$, so all $|h_i|=1$. From $\sigma=\sqrt{S_aS_b}$ we get $|p_b(l_0)|\le\sigma|p_a(l_0)|=\sqrt{S_b}$, and with $g_b(l_0)\ne0$ and (19) this forces $p_b(l_0)=(\pm\sqrt{S_b},0)$. So $\pi_bl_0=\pm\sum_{k\in b}h_ku_k+\sum_{k\in b}\beta_k'v_k$ with $\beta'\in\mathbb Z^b$ and $\beta'\cdot h^b=0$, that is, the second sum lies in $N_b$. Subtracting it we get a vector $l_0'\in L$ in the span of the $v_i$ ($i\in a$) and the $u_k$ ($k\in b$), with $l_0'\notin N_a$. The situation is symmetric in $a$ and $b$ (the singular values of $\Phi^{-1}$ are again $\sigma$ and $1/\sigma$), so there is also $l_1'\in L$ in the span of the $u_i$ ($i\in a$) and the $v_k$ ($k\in b$), with $l_1'\notin N_b$. Let $C$ be the transversal $\{u_i:i\in a\}\cup\{v_k:k\in b\}$, in the coordinates of the frames $(u_j,v_j)$. Then $L\cap{\rm span}(C)\supset N_b+\mathbb Z l_1'$ has rank at least $s_b$, and $L\cap{\rm span}(\tau C)\supset N_a+\mathbb Z l_0'$ has rank at least $s_a$. These ranks are $n-\operatorname{r}(\tau C)$ and $n-\operatorname{r}(C)$, so $\operatorname{r}(C)+\operatorname{r}(\tau C)\le n$. Hence $C$ is a union of components of $M$, the matroid is not connected, and we are in case (II); a transversal that is a union of components is one of the two components, so these are $C$ and $\tau(C)$, and $p=\operatorname{r}(C)=s_b$. Now $H=s_as_b+1=p(n-p)+1$, so there is equality in Proposition 24(a): the nonzero maximal minors of $W$ are $\pm1$, $M(W)$ has $p(n-p)+1$ bases, and $M(W)\simeq T_{p,n-p}$ by Lemma 9. ∎

### 7.3 Three or more classes

The following lemma was stated in the previous version for the complement of one torus.

**Lemma 26 ($N_b$ is large or special).**
Let $n\ge3$ and let $b$ be a tight set of $m=|b|\ge2$ tori. Then either $\nu_b^2\ge2m-2$, or there are primitive $v_i\in U_i$ ($i\in b$) and a primitive $h\in\mathbb Z^b$ with all $h_i\ne0$ such that $N_b=\{\sum_{i\in b}y_iv_i:h\cdot y=0\}$. In the second case all tori of $b$ are related to each other.

*Proof.*
$\nu_b^2$ is at least the number of bases of the column matroid $M(N_b)$ of a basis matrix of $N_b$, on the $2m$ columns $e_i,f_i$ ($i\in b$). It has rank $m-1$ and nullity $m+1$. It has no coloop: a coloop is a column whose unit vector lies in the row space, that is a vector $e_i$ or $f_i$ in $N_b$, against Lemma 20. If $e_i$ and $f_i$ were both loops, $N_b$ would be a sublattice of rank $m-1$ on the $m-1$ remaining tori of $b$, against Lemma 20. So there are at most $m$ loops. Let the components that are not loops have ranks $r_1,\dots,r_t$ and nullities $s_1,\dots,s_t$; all $r_i\ge1$ and all $s_i\ge1$, $\sum r_i=m-1$, and $\sum s_i\ge1$ is $m+1$ minus the number of loops. By Lemma 8 the number of bases is at least $\prod_i(1+r_is_i)$.

If $t\ge2$, this is at least $\prod_i(1+r_i)\ge(1+r_1)(1+m-1-r_1)=m+r_1(m-1-r_1)\ge m+(m-2)=2m-2$. If $t=1$ and $s_1\ge2$, it is at least $1+2(m-1)=2m-1$.

If $t=1$ and $s_1=1$, there are $m$ loops, one in each torus of $b$. Let $v_i$ be the other vector of the frame $\{e_i,f_i\}$. Then $N_b\subset\bigoplus\mathbb Z v_i$ is primitive of corank one, $N_b=\{\sum y_iv_i:h\cdot y=0\}$ with $h$ primitive, and all $h_i\ne0$ because $v_i\notin N_b$. The vectors $h_kv_i-h_iv_k\in N_b$ relate all pairs of tori of $b$. ∎

**Theorem 27 (three or more relation classes).**
Let $n\ge4$ and let $L$ be an indecomposable primitive Lagrangian with at least three relation classes.

- (a) If some class $a$ has $s=|a|\ge2$ tori, then $m=n-s\ge3$, so $n\ge5$, and

$$
H(L)^2\ \ge\ s^2m^2+4s(m-1)\ >\ (sm+1)^2\ \ge\ (2n-3)^2 .
$$

- (b) If every class is a single torus, that is, if no two tori are related, then ${\rm covol}(L\cap V_{\{j\}^c})\ge n-1$ for every torus $j$, and $H(L)\ge2(n-1)$.

*Proof.*
(a) Let $b$ be the complement of $a$. It contains at least two classes, so $m\ge2$. By Lemma 23 $a$ is tight, so $b$ is tight by Lemma 21. If $m=2$, then $N_b$ has rank one, and a generator is a nonzero vector of $L\cap(U_i\oplus U_k)$ for the two tori $i,k$ of $b$; they would be related. So $m\ge3$.

*$\nu_b^2\ge2m-2$.* This is Lemma 26: in its second alternative all tori of $b$ would lie in one class.

*A Lagrangian on $b$.* We use the notation of Lemmas 21 and 23 for the cut $(a,b)$. The homomorphism $g_a:Q\to\mathbb Z$ is not zero: otherwise $\pi_a(L)\subset\bigoplus_{i\in a}\mathbb Q v_i$ would have rank at most $s$, and its kernel $N_b$ would have rank at least $n-s=|b|$, against Lemma 20. So the kernel of $g_a$ is a primitive subgroup of rank one of $Q$. Let $l_0\in L$ represent a generator of it, and let $w_2\in L$ represent a second basis vector of $Q$, with $g_a(w_2)=\gamma\ge1$. By (19), $p_a(l_0)=(0,t/\sqrt{S_a})$ with an integer $t$, and $t\ne0$ because $p_a$ is injective; we may take $t\ge1$. Then $d=\gamma t$. Put $w_1=l_0$ and $z_k=p_b(w_k)$. Apply the Cauchy–Binet formula to the $2\times4$ matrix $(Z_a\ Z_b)$ of (17). The minors on the two columns of $\Pi_a$ and on the two columns of $\Pi_b$ are $\pm d$. The two minors on the column $\hat\xi_a$ and one column of $\Pi_b$ have squares adding up to $S_a\,|g_a(w_1)z_2-g_a(w_2)z_1|^2=S_a\gamma^2|z_1|^2$. So

$$
H^2\ \ge\ \nu_a^2\,\nu_b^2\,\bigl(2d^2+S_a\gamma^2|z_1|^2\bigr).
$$

Let $L_b'$ be the primitive closure in $V_b$ of $N_b+\mathbb Z\,\pi_bl_0$. It is isotropic, because $\langle\pi_bl_0,\nu\rangle=\langle l_0,\nu\rangle=0$ for $\nu\in N_b$, and of rank $m$, because $p_b$ is injective. So $L_b'$ is a primitive Lagrangian of $V_b$. It is contained in $N_b^\#$, and its projection to $\Pi_b$ is $\Gamma_b\cap\mathbb R z_1$: a vector $x\in N_b^\#$ whose projection is $rz_1$ has $r$ rational, and $x-r\,\pi_bl_0\in N_b\otimes\mathbb Q$. Let $\ell$ be the length of a generator of $\Gamma_b\cap\mathbb R z_1$. Then $H(L_b')=\nu_b\,\ell$ and $|z_1|\ge\ell$. With $\nu_a^2=X_a^2S_a$, $d\ge1$, $\gamma\ge1$ and Lemma 23,

$$
H^2\ \ge\ 2X_a^2S_a\,\nu_b^2+(X_aS_a)^2\,H(L_b')^2\ \ge\ 2s\,\nu_b^2+s^2\,H(L_b')^2 .
\tag{22}
$$

*$H(L_b')\ge m$.* Write $L_b'=\bigoplus_iL_i$ with $L_i$ an indecomposable primitive Lagrangian on a set $Z_i$ of tori, the $Z_i$ forming a partition of $b$. If there is one part, $H(L_b')\ge m$ by Theorem 1, as $m\ge2$. Let there be at least two parts. No part is a single torus. Suppose $Z_1=\{i\}$ and $L_1=\mathbb Z v'$ with $v'\in U_i$. Then $cv'=c_0\pi_bl_0+\nu$ with integers $c\ne0$, $c_0$ and $\nu\in N_b$. If $c_0=0$, then $cv'\in L$, against Lemma 20. So $c_0\ne0$. The vector $l=c_0l_0+\nu\in L$ has $\pi_bl=cv'$ and $\pi_al=\sum_{k\in a}\beta_kv_k$ with $\beta\in\mathbb Z^a$ and $\beta\cdot h=c_0t\ne0$. Take $k_0\in a$ and let $y\in\mathbb Z^a$ be $h_{k_0}\beta$ minus $(\beta\cdot h)$ times the unit vector of $k_0$. Then $h\cdot y=0$, so $\sum_ky_kv_k\in N_a$, and

$$
h_{k_0}\,l-\sum_{k\in a}y_kv_k=(\beta\cdot h)\,v_{k_0}+h_{k_0}c\,v'
$$

is a nonzero vector of $L\cap(U_{k_0}\oplus U_i)$. So $i\in b$ is related to $k_0\in a$, which contradicts that $a$ is a class. Hence all $|Z_i|\ge2$, and by Theorem 1 for each part $H(L_b')=\prod_iH(L_i)\ge\prod_i|Z_i|\ge\sum_i|Z_i|=m$, a product of numbers $\ge2$ being at least their sum.

With these two bounds (22) gives $H^2\ge s^2m^2+2s(2m-2)$. The difference to $(sm+1)^2$ is $2s(m-2)-1\ge3$. Finally $2\le s\le n-3$ gives $sm=s(n-s)\ge2(n-2)$, as $n\ge5$.

(b) Fix $j$, let $N=L\cap V_{\{j\}^c}$, $\nu={\rm covol}(N)$ and $m=n-1$. The set $\{j\}$ is tight, so $H\ge2\nu$ by (16). By the Cauchy–Binet formula $\nu^2\ge b(M(N))$, where $M(N)$ is the column matroid of $N$ on $2m$ columns, of rank $m-1$ and nullity $m+1$.

*Every cocircuit has at least three elements.* The cocircuits are the minimal supports of the nonzero vectors of the row space. A vector of $N$ supported on at most two columns lies in one torus or in two tori; the first contradicts Lemma 20, the second that no two tori are related.

*There is no loop.* Let $e_i$ be a loop (the case of $f_i$ is the same). Then $\pi_i(N)\subset\mathbb Z f_i$. Let $Z$ be the set of tori other than $i$ and $j$; it is not empty. Then $L\cap V_Z$ is the kernel of $\pi_i$ on $N$, of rank at least $m-2=|Z|-1$. So $Z$ is tight, its complement $\{i,j\}$ is tight by Lemma 21, and $L\cap(U_i\oplus U_j)\ne0$, a contradiction.

*The components.* Let the components $M_i$ have ranks $r_i$ and nullities $s_i$. There is no loop, so $r_i\ge1$. A matroid of positive rank has a cocircuit, so $M_i$ has at least three elements. Being connected with at least two elements, it has no coloop, so $s_i\ge1$. If $s_i=1$, then $M_i$ is a circuit, and all its cocircuits have two elements. So $s_i\ge2$. Also $\sum r_i=m-1$ and $\sum s_i=m+1$.

*The product.* For $r,r'\ge1$ and $s,s'\ge2$,

$$
(1+rs)(1+r's')-1-(r+r')(s+s')=xy-x-y\ \ge\ 0,\qquad x=rs'\ge2,  y=r's\ge2 .
$$

By induction on the number of components $\prod_i(1+r_is_i)\ge1+(\sum r_i)(\sum s_i)=m^2$. By Lemma 8, $b(M(N))\ge m^2$. Hence $\nu\ge m$ and $H\ge2m$. ∎

### 7.4 Proof of Theorem 19, and the next heights

**Theorem 28 (two or more relation classes).**
Let $n\ge4$ and let $L$ be an indecomposable primitive Lagrangian with a pair of tori that is not related. Then $H(L)\ge2n-3$. Equality holds exactly for the lattices (20) of Proposition 24(c): their relation classes have $2$ and $n-2$ tori, and there are $n(n-1)\,2^{2n-2}$ of them for $n\ge5$ and $384$ for $n=4$.

*Proof.*
If there are exactly two classes, $H\ge s_as_b+1\ge2n-3$ by Theorem 25. If $H=2n-3$, then $H=s_as_b+1$, the matroid is not connected and $p\in\{s_a,s_b\}$, so $2\le p\le n-2$ and Proposition 24(c) applies. Conversely the lattices (20) of Proposition 24(c) have two classes and $H=2n-3$. If there are at least three classes, then $H>2n-3$ by Theorem 27: in case (a) directly, and in case (b) because $2(n-1)>2n-3$. For $n=4$ the classes then have sizes $(2,1,1)$, which is excluded by Theorem 27(a), or $(1,1,1,1)$, where $H\ge6>5$. ∎

*Proof of Theorem 19.*
The value $h_3^2=32$ is Corollary 13. Let $n\ge4$ and let $L$ be indecomposable and not a product kernel. If every pair of tori is related, then $H(L)\ge n+3$ by Proposition 15(a). Otherwise $H(L)\ge2n-3$ by Theorem 28. So $h_n\ge\min(2n-3,n+3)$. The two lattices of Proposition 15 give the upper bound. ∎

No computer enters this proof. It uses Theorems 1 and 12, Proposition 15 and Lemmas 8 and 9, together with the statements of this section.

**Corollary 29 (the heights above $h_n$).**
Let $n\ge7$ and let $L$ be an indecomposable primitive Lagrangian that is not a product kernel. If

$$
H(L)^2<\min\bigl((2n-3)^2,\ \mathcal B_n\bigr),
$$

then $L$ is one of the lattices of Theorem 17(a),(b), and $H(L)^2=(n+3)^2+c^2$. The bound is $121$ for $n=7$ (so $c^2\in\{0,1,4,9,16\}$), $162$ for $n=8$ ($|c|\le6$), $2(n+1)^2$ for $8\le n\le11$ and $(n+6)^2$ for $n\ge12$ ($c^2<6n+27$). In particular, for every $n\ge7$ the three smallest values of $H^2$ on the indecomposable primitive Lagrangians that are not product kernels are

$$
(n+3)^2,\qquad(n+3)^2+1,\qquad(n+3)^2+4,
$$

taken by exactly $n\,2^{2n-1}$, $n\,2^{2n}$ and $n\,2^{2n}$ lattices. For $n=7$ the lattices with $H^2=121$ that are not product kernels are exactly the $172032$ lattices (20) of Proposition 24(c).

*Proof.*
Since $H<2n-3$, every pair of tori is related by Theorem 28, and Theorem 17 applies because $H^2<\mathcal B_n$. The values of the bound follow from $2(n+1)^2\le(n+6)^2$ for $n\le11$, from $(2n-3)^2=121<128$ at $n=7$, and from $(2n-3)^2>\mathcal B_n$ for $n\ge8$. For $n=7$ we have $(n+3)^2+4=104<121$, and for $n\ge8$ the bound exceeds $(n+3)^2+4$. For $n=7$ and $H^2=121$: if every pair of tori is related, Theorem 17 applies ($121<128$) and would require $c^2=21$; so some pair is not related, and Theorem 28 applies with equality. ∎

For $n=4,5,6$ we have $(2n-3)^2\le(n+3)^2$ and the range of the corollary is empty. By Theorems 17 and 28, at $n=6$ the value $h_6^2=81$ is taken by the lattices of both families ($12288+30720$ of them), at $n=5$ the value $49$ only by the $5120$ lattices (20) of Proposition 24(c), and at $n=4$ the value $25$ only by the $384$ lattices (20) of Proposition 24(c); the lattices with one relation class that are not product kernels start at $(n+3)^2=64$ and $49$.

**Remark 30 (not proved).**
(1) The second height among the lattices with two or more relation classes. In the enumeration of Section 30 it is $(2n-3)^2+4$ for $n=4,5,6,7$, taken by lattices with connected matroid and classes of sizes $2$ and $n-2$. We have not proved this. A proof would also settle the second height at $n=4$ and $n=5$ (found by the enumeration: $29$ and $53$).
(2) The smallest height of a lattice with three or more relation classes. The bound of Theorem 27(a) is $s^2m^2+4s(m-1)$, which is $52$ for $n=5$ and $88$ for $n=6$; the enumeration finds $64$ and $121$. The bound is not sharp.
(3) The lattices with one relation class above $\mathcal B_n$ (Remark 18).
(4) Whether the bound $2(n-1)$ of Theorem 27(b) is attained. No lattice without related tori occurs in the ranges of the enumeration.

### 7.5 Check by enumeration

The lower bounds no longer depend on this search. It was the proof of $h_5^2=49$ and $h_6^2=81$ in the previous version; it now checks Theorems 17 and 28, including the numbers of lattices, in a larger range.

Exchanging the frame $(e_j,f_j)$ for $(f_j,-e_j)$ is an isometry of $V$ that preserves the pairing. A *transversal* contains one of $e_j,f_j$ for each $j$.

**Lemma 31.**
Let $k$ be the largest $|\det R_S|$ over the transversals $S$. Then $k\ge1$. After a change of frames $L$ is the primitive lattice of the row space of $(I\ \,S)$ with $S$ symmetric and rational, and

- every maximal minor of $L$ is $\pm k\det S[I,J]$ with $|I|=|J|$, and each pair $(I,J)$ occurs once; hence $k\det S[I,J]\in\mathbb Z$, the greatest common divisor of these integers is $1$, and $H^2=k^2\sum_{I,J}\det(S[I,J])^2$;

- $|\det S[I,I]|\le1$ for every $I$; in particular $|S_{ii}|\le1$ and $S_{ij}^2\le2$;

- $L$ is split across $A$ if and only if $S$ has no nonzero entry between $A$ and its complement.

*Proof.*
Expand $\det(iC+D)$ in the columns: $\det(iC+D)=\sum_Ai^{|A|}\det R_{S_A}$, where $S_A$ takes $e_j$ for $j\in A$ and $f_j$ for $j\notin A$, and the $j$-th column of $R_{S_A}$ is the one from the torus $j$. The left side has absolute value $H\ne0$, so some transversal minor is nonzero. Choose the frames so that the largest one is $|\det C|=k$. Put $S=C^{-1}D$; it is symmetric because $CD^t=DC^t$. The maximal minors of $(I\ \,S)$ are $\pm\det S[I,J]$ (take the columns $e_j$, $j\notin I$, and $f_j$, $j\in J$), and those of $R=C(I\ \,S)$ are $k$ times these. They are integers, with greatest common divisor $1$ because $L$ is primitive. The transversal minors are those with $I=J$, which gives $|\det S[I,I]|\le1$. Then $S_{ij}^2\le|S_{ii}S_{jj}|+1\le2$. If $S$ has no entry between $A$ and $A^c$, the row space is a direct sum, so $L$ is split by primitivity (Lemma 7). Conversely, if $L$ is split across $A$, the row space is a direct sum of subspaces of $V_A\otimes\mathbb Q$ and $V_{A^c}\otimes\mathbb Q$ that project isomorphically to the $e$-coordinates of $A$ and of $A^c$, so $S$ is block diagonal. ∎

So $S=T/k$ with $T$ a symmetric integer matrix, and for $H^2\le X$ the terms $|I|=0,1$ of the sum give $k^2+\sum_{i,j}T_{ij}^2\le X$. If $L$ is indecomposable the graph of $T$ is connected, so $k^2+2(n-1)\le X$. The search is finite.

**The search**
 (`full_enum.cpp`, integer arithmetic only). For each $k$ with $k^2+2(n-1)\le X$ it builds $T$ one row at a time. A connected graph has an ordering of its vertices in which every initial segment is connected, so it suffices to extend connected blocks by a row with a nonzero off-diagonal entry. The conditions "$k\det S[I,J]\in\mathbb Z$", "$|k\det S[I,I]|\le k$" and "$k^2\sum\det(S[I,J])^2\le X$" for a leading block only involve minors of that block, and the last sum only grows when rows are added; so a block that violates one of them can be discarded. Blocks are kept up to simultaneous permutation, simultaneous change of signs of a row and column, and $T\mapsto-T$. The first two come from permuting tori and from $(e_j,f_j)\mapsto(-e_j,-f_j)$. The third comes from $f_j\mapsto-f_j$ for all $j$, which changes the sign of the pairing. All three preserve $H$, primitivity, indecomposability and the set of product kernels, and all preserve the conditions. At the end the matrices with greatest common divisor $1$ in Lemma 31(1) are kept.

`classify.py` computes a basis of each primitive lattice $\{(x,xT/k):x\in\mathbb Z^n,\ xT\equiv0\bmod k\}$, recomputes $H^2$ exactly, and decides whether it is a product kernel. If it is, the script exhibits a certificate: primitive vectors $m_j$ with $m_1-m_k\in L$ for all $k$, and the check that some $w\in L$ has $\langle\pi_jw,m_j\rangle=1$ for all $j$. Then $L\supset K(l,m)$ with $l_j=\pi_jw$, and both are primitive of rank $n$, so they are equal. If the search for the certificate fails, some torus $k$ is not related to torus $1$, or a relation has an imprimitive component, or $g>1$; none of these happens in a product kernel. `classify_hub.py` computes in addition the relation classes (and asserts that the relation is transitive), whether the matroid is connected (case (I)) or not (case (II)), for one relation class the invariants $g$, $|h_j|$, $x_j^2$ and $\rho^2$ of the normal form, and the number of lattices in the class. That number is $2^n\cdot{\rm orb}/t$, where ${\rm orb}$ is the number of labelled matrices $T$ in the class and $t$ is the number of transversals on which the minor of the lattice has the largest absolute value $k$: the pairs of a lattice and such a transversal correspond to the pairs of a labelled matrix $T$ and a set of tori whose frames are exchanged. For $n=3$ ($H^2=9,10,13$) and $n=4$ ($H^2=16,17,20,25$) this count agrees with the direct count of orbits by `classify.py –count`: $32,64,256$ and $128,256,256,1664$.

**Result**
 (`./full_enum 5 80`, `./full_enum 6 130`, seconds each; `./full_enum 7 150`, 8 minutes; `./full_enum 8 170`, 13 minutes). Classes are counted up to the symmetries above; different classes can still be the same lattice in different frames. The table lists, for the classes that are not product kernels, the values of $H^2$ that occur.

{\small

| p{31mm}p{35mm}p{14mm}p{16mm}} |  |  | \multicolumn{2}{l}{two relation classes} | three |
|---|---|---|---|---|
| $n$ | bound | one relation class | matroid connected (I) | not (II) | or more |
| 5 | $H^2\le80$ | 64, 65, 68, 72, 73, 74, 80 | 53, 58, 61, 64, 65, 68, 72, 74, 80 | **49** | 64, 73, 80 |
| 6 | $H^2\le130$ | **81**, 82, 85, 90, 97, 98, 100, 106, 116, 117, 130 | 85, 97, 100, 104, 106, 109, 113, 116, 117, 121, 122, 130 | **81**, 100 | 121, 130 |
| 7 | $H^2\le150$ | **100**, 101, 104, 109, 116, 125, 128, 130, 136, 146, 149 | 125, 137, 144, 146, 148, 149 | 121 | none |
| 8 | $H^2\le170$ | **121**, 122, 125, 130, 137, 146, 157, 162, 164, 170 | none | 169 | none |

}

The table agrees with Theorem 19 and with the statements of this section, as follows.

- One relation class. Below $\mathcal B_n=72,98,128,162$ the values are $(n+3)^2+c^2$ and nothing else, and the numbers of lattices are $n\,2^{2n-1}=2560,12288,57344,262144$ for $c=0$ and twice that for each $c^2>0$, as in Theorem 17. For $n=4$ ($H^2\le60$) the number at $c=0$ is $512$. At $\mathcal B_n$ the lattices with $x_1^2=2$ of Remark 18 begin.

- Two or more relation classes. The smallest value is $(2n-3)^2=25,49,81,121,169$ for $n=4,\dots,8$. It is taken only in case (II) with classes of sizes $2$ and $n-2$, by $384$, $5120$, $30720$, $172032$ and $917504$ lattices, as in Theorem 28.

- Found by the enumeration and not proved: the second value for two or more classes is $(2n-3)^2+4=29,53,85,125$ for $n=4,\dots,7$; three or more classes first occur at $64$ for $n=5$ (sizes $1,2,2$) and at $121$ for $n=6$ (sizes $1,2,3$), and not at all for $n=7$, $H^2\le150$ and $n=8$, $H^2\le170$; no class in these ranges is without related tori.

A second script, `check_cut.py`, tests (16) and (17), the inequalities of Theorems 25 and 27 and $H\ge2n-3$ on all the classes listed and on random lattices with $4\le n\le7$; it found no violation (a cut for which the script finds no basis of $Q$ among pairs of rows of its basis matrix is skipped; about $3\%$ of the cuts in a sample with $n=4$). These tests are a check for slips, not part of the proof.

*Checks of the program.* (i) For $n=2$ ($H^2\le13$), $n=3$ ($H^2\le14$) and $n=4$ ($H^2\le17$) the number of lattices in the orbits of the classes equals the table of Appendix A, which was made by a different method (`classify.py –count`): $4,16,16,16,16$; $32,64,256$; $128,256$. (ii) `brute.cpp` lists all labelled matrices $T$ with no reduction by symmetry and no use of connected orderings, and computes $H^2$ from principal minors only. Its counts for each $(H^2,k)$ equal the orbit sizes of the classes (`orbit_counts.py`) for $n=3$ and $n=4$ ($H^2\le32$) and for $n=5$ ($H^2\le53$). (iii) For six tori, `./brute 6 81` (21 minutes) gives twelve pairs $(H^2,k)$ with $H^2\le81$, and the number of matrices for each of them equals the orbit size of the classes found by `full_enum`: $(36,1)$ $192$; $(37,1)$ $448$; $(61,1)$ $4224$; $(81,1)$ $4320$; $(40,2)$ $64$; $(65,2)$ $384$; $(45,3)$ $64$; $(73,3)$ $384$; $(52,4)$ $64$; $(81,4)$ $192$; $(61,5)$ $64$; $(72,6)$ $64$. So the lower bound $h_6\ge9$, on which the induction of Section 31 rests, has been checked by a second program that uses neither the reduction by symmetry nor the connected orderings.

### 7.6 A second proof for $n\ge7$ by induction

This section proves $h_n\ge n+3$ for $n\ge7$ from $h_6\ge9$ without Theorem 28. It is the proof of the previous version. Both routes have been checked in Lean (Section 9); in this one $h_6\ge9$ enters as a hypothesis. We use Proposition 15(a).

Throughout $n\ge5$, $L\subset V$ is indecomposable, $j$ is a torus, $V'=\bigoplus_{i\ne j}U_i$ and $m=n-1$. We use the following facts.

- (F1) $L$ contains no nonzero vector of a single torus, and no Lagrangian sublattice of $V_Z$ for $Z$ a proper nonempty set of tori (Lemma 20).

- (F2) $\pi_j(L)$ has rank two, so $N:=L\cap V'$ is isotropic of rank $n-2=m-1$; it is primitive in $V'$. In the notation of Section 19, $N=N_b$ for the tight set $b$ of the tori other than $j$.

- (F3) By (F1), $N$ contains no Lagrangian sublattice of $V_Z$ for any nonempty $Z\not\ni j$. For $Z$ the set of all tori other than $j$ this is clear from the rank.

Over $\mathbb Q$ let $N^\perp$ be the orthogonal complement in $V'\otimes\mathbb Q$. Then $N^\perp/N$ is a symplectic plane. The projection of $L$ to $V'$ lies in $N^\perp$, and by (18) it induces an isomorphism $L_{\mathbb Q}/N_{\mathbb Q}\to N^\perp/N$. Also $\pi_j$ induces an isomorphism $L_{\mathbb Q}/N_{\mathbb Q}\to U_j\otimes\mathbb Q$. For a primitive $v\in U_j$ let $L_v\subset V'$ be the primitive closure of the projection to $V'$ of $\{l\in L:\pi_jl\in\mathbb Z v\}$. It is a primitive Lagrangian of $V'$ (isotropic because the components in $U_j$ are parallel, and of rank $n-1$ because $L\cap U_j=0$), and it contains $N$. By (18), $L_v\ne L_{v'}$ if $v,v'$ are independent.

The first lemma refines Lemma 21 for the cut $(\{j\},\{j\}^c)$: the statements about $D$ are contained in (16), and those about $\alpha$ and $\beta$ are new.

**Lemma 32 (height and reductions).**
There are positive integers $\alpha,\beta$ and $D$ with

$$
H(L)^2=\alpha+\beta+2D,\qquad \alpha\ge H(L_{f_j})^2,  \beta\ge H(L_{e_j})^2,  D\ge{\rm covol}(N)^2,  4D\le H(L)^2 .
$$

*Proof.*
Let $A$ (resp. $B$) be the determinant obtained from $\det(iC+D)$ by replacing the $j$-th column by that of $C$ (resp. of $D$). They are Gaussian integers and $\det(iC+D)=iA+B$. Let $\alpha,\beta,D,D'$ be the sums of $(\det R_S)^2$ over the $n$-sets $S$ that contain, from $\{e_j,f_j\}$: only $e_j$; only $f_j$; both; neither. Since $\det R_S=\pm\det R_{\tau(S^c)}$ for a primitive Lagrangian (this is Lemma 6 for the minors: the rows of $RJ$ are a basis of the orthogonal complement, and complementary minors of a primitive lattice and its orthogonal complement agree up to sign), $D'=D$, so $H^2=\alpha+\beta+2D$.

Take a basis of $L$ whose first $n-1$ members span $\{l\in L:\ e_j\text{-coordinate}=0\}$, and let $q\geq 1$ be the absolute value of the $e_j$-coordinate of the last one. Expansion along the column $e_j$ shows that $\alpha=q^2\cdot(\text{squared covolume of the projection to }V'\text{ of these }n-1\text{ vectors})=|A|^2$. Here we used that the projection is injective ($L\cap U_j=0$) and isotropic (the $U_j$-components are multiples of $f_j$), so that its squared covolume is $|\det(iC'+D')|^2$ for its basis matrix $(C'\ D')$. All these quantities are independent of the basis of $L$. The projection is a sublattice of finite index in $L_{f_j}$, so $\alpha\ge H(L_{f_j})^2$. The same argument gives $\beta=|B|^2\ge H(L_{e_j})^2$. For $D$ take a basis formed by a basis of $N$ and two more vectors $w_1,w_2$; then $D=\det(\pi_jw_1,\pi_jw_2)^2\,{\rm covol}(N)^2$, with a nonzero integer determinant by (F2). Finally $\alpha+\beta+2D=|iA+B|^2\le(|A|+|B|)^2$ gives $D\le|A||B|$, and $\alpha+\beta\ge2|A||B|\ge2D$ gives $H^2\ge4D$. ∎

**Lemma 33 (one of the two reductions is indecomposable).**
If $v,v'\in U_j$ are independent, then $L_v$ or $L_{v'}$ is indecomposable.

*Proof.*
For a set $Z$ of tori of $V'$ write $x|_Z$ for the part of $x\in V'$ on the tori in $Z$. Suppose that $L_v$ is split across $A\sqcup A'$ and $L_{v'}$ across $B\sqcup B'$, where these are partitions of the $m$ tori of $V'$ into nonempty sets. $L_v\cap V_A$ is Lagrangian in $V_A$, so by (F3) it is not contained in $N$, and likewise for $A'$, $B$, $B'$. A vector of $L_v$ that is not in $N$ has a nonzero multiple $x$ with $x+cv\in L$ for an integer $c\ne0$. So there are

$$
x_A\in V_A,  x_{A'}\in V_{A'},  y_B\in V_B,  y_{B'}\in V_{B'}
$$

and nonzero integers $c_A,c_{A'},d_B,d_{B'}$ with

$$
x_A+c_Av,  x_{A'}+c_{A'}v,  y_B+d_Bv',  y_{B'}+d_{B'}v'\ \in\ L .
$$

The vector $n=d_By_{B'}-d_{B'}y_B$ lies in $L\cap V'=N\subset L_v$. Since $L_v$ is split across $A$, the part $n|_A$ lies in $L_v$: there are integers $k\ne0$ and $c$ with $k\,n|_A+cv\in L$. Pair this vector with $y_B+d_Bv'\in L$. Now $\langle n|_A,y_B\rangle=d_B\langle y_{B'}|_A,y_B\rangle-d_{B'}\langle y_B|_A,y_B\rangle=0$, the first term because $B'$ and $B$ are disjoint and the second because the pairing of a vector with itself vanishes on every torus. So $c\,d_B\langle v,v'\rangle=0$, hence $c=0$ and

$$
a:=n|_A=d_B\,y_{B'}|_A-d_{B'}\,y_B|_A\ \in\ L
$$

by primitivity. In the same way, with the roles of $(v,A)$ and $(v',B)$ exchanged,

$$
a':=c_A\,x_{A'}|_B-c_{A'}\,x_A|_B\ \in\ L .
$$

The four parts are supported on $A\cap B'$, $A\cap B$ and on $A'\cap B$, $A\cap B$, so only one pairing survives:

$$
\langle a,a'\rangle=d_{B'}c_{A'}\,\langle y_B|_A,\,x_A|_B\rangle=d_{B'}c_{A'}\,\langle y_B,x_A\rangle ,
$$

because $x_A$ is supported on $A$ and $y_B$ on $B$. Finally $\langle x_A+c_Av,\ y_B+d_Bv'\rangle=0$ gives $\langle x_A,y_B\rangle=-c_Ad_B\langle v,v'\rangle\ne0$. So $\langle a,a'\rangle\ne0$ for two vectors of $L$, a contradiction. ∎

We also use Lemma 26 for the set $b$ of the tori other than $j$, where $|b|=m$ and $N_b=N$: either ${\rm covol}(N)^2\ge2n-4$, or $N$ is of the form required in Lemma 22, and then every pair of tori is related in $L$.

**Lemma 34 (a reduction that is a product kernel).**
Suppose that $L_v$ is a product kernel for some primitive $v\in U_j$. Then either one torus is related in $L$ to all the others, or ${\rm covol}(N)\ge n-2$ and $H(L)\ge2n-4$.

*Proof.*
Let $L_v=K(l,m)$, with markings $(l_i,m_i)$ of the $m$ tori of $V'$, and $P=\{\sum y_im_i:\sum y_i=0\}$. $N$ is a primitive sublattice of corank one in $L_v$, so it is the kernel of a surjective homomorphism $\phi:L_v\to\mathbb Z$. If $\phi|_P=0$ then $N=P$, and by Lemma 22 every pair of tori is related. Otherwise $\phi(\sum y_im_i)=c\cdot y$ on $P$ for some $c\in\mathbb Z^m$ that is not a multiple of $(1,\dots,1)$. Put $N_0=N\cap P=\{\sum y_im_i:\ \sum y_i=0,\ c\cdot y=0\}$, of rank $m-2$, which is saturated in $N$, and write $N=N_0\oplus\mathbb Z w$ with $w=g\sum l_i+\sum b_im_i$; the integer $g$ is not $0$ because $N\not\subset P$, so $g^2\ge1$. Let $a_i=|m_i|^2$, a positive integer.

The lattice $\Lambda=\{y:\sum y_i=0,\ c\cdot y=0\}\subset\mathbb Z^m$ is primitive, so its maximal minors are up to sign the complementary Pl\"ucker coordinates $p_{ik}$ of its orthogonal complement; these are integers, proportional to $c_k-c_i$. The $m_i$ are mutually orthogonal, so

$$
{\rm covol}(N_0)^2=\sum_{i<k}p_{ik}^2\prod_{l\ne i,k}a_l\ \ge\ \Pi\sum_{i<k,\,c_i\ne c_k}\frac1{a_ia_k},\qquad \Pi=\prod_la_l .
$$

The distance of $w$ from the span of $N_0$ is at least its distance from $\bigoplus\mathbb R m_i$, and the distance of $l_i$ from $\mathbb R m_i$ is $a_i^{-1/2}$ because $\langle l_i,m_i\rangle=1$. Hence

$$
{\rm covol}(N)^2\ \ge\ \Pi\Big(\sum_{i<k,\,c_i\ne c_k}\frac1{a_ia_k}\Big)\Big(\sum_i\frac1{a_i}\Big).
$$

Let $S=\{i:c_i=c_1\}$ and $S'$ its complement, both nonempty, of sizes $s+s'=m$. With $\sigma=\sum_S1/a_i$, $\sigma'=\sum_{S'}1/a_i$, $\Pi_S=\prod_Sa_i$, $\Pi_{S'}=\prod_{S'}a_i$ the right side is at least $\Pi_S\Pi_{S'}(\sigma^2\sigma'+\sigma\sigma'^2)$. The inequality of arithmetic and geometric means gives $\sigma\ge s\,\Pi_S^{-1/s}$ and $\sigma'\ge s'\,\Pi_{S'}^{-1/s'}$.

- If $s=1$, then $\Pi_S\sigma=1$ and the second term is $\Pi_{S'}\sigma'^2\ge(m-1)^2\,\Pi_{S'}^{1-2/(m-1)}\ge(m-1)^2$. The case $s'=1$ is the same.

- If $s,s'\ge2$, the two terms are at least $s^2s'\,\Pi_S^{1-2/s}\Pi_{S'}^{1-1/s'}\ge s^2s'$ and $ss'^2$, with sum $ss'm\ge2(m-2)m\ge(m-1)^2$, as $m\ge4$.

So ${\rm covol}(N)^2\ge(m-1)^2=(n-2)^2$, and $H(L)^2\ge4D\ge4(n-2)^2$ by Lemma 32. ∎

*Second proof of the lower bound in Theorem 19 for $n\ge7$.*
We show $h_n\ge n+3$ by induction on $n\ge6$. For $n=6$ this is Theorem 28 with Proposition 15(a), or the enumeration of Section 30. Let $n\ge7$, $h_{n-1}\ge n+2$, and let $L$ be indecomposable on $n$ tori and not a product kernel. If one torus is related to all the others, $H(L)\ge n+3$ by Proposition 15(a). Otherwise fix any torus $j$. By Lemma 33 one of $L_{e_j},L_{f_j}$ is indecomposable; call it $L_v$.

- If $L_v$ is a product kernel, Lemma 34 gives $H(L)\ge2n-4\ge n+3$.

- If $L_v$ is not a product kernel, $H(L_v)\ge h_{n-1}\ge n+2$, and Lemma 26 gives $D\ge{\rm covol}(N)^2\ge2n-4\ge n+2$ (its second alternative is excluded, because by Lemma 22 every pair of tori would be related). In Lemma 32 one of $\alpha,\beta$ is at least $(n+2)^2$ and the other is at least $1$, so

$$
H(L)^2\ \ge\ (n+2)^2+1+2(n+2)=(n+3)^2 .\qquad\blacksquare
$$

**Remarks.**
 (1) In this proof the case $n\ge7$ rests on $h_6\ge9$ only. From $h_5=7$ the same step would give only $H^2\ge\min\{64,\ 49+1+16\}=64$ at $n=6$, so the induction cannot start lower without a sharper argument. By Theorem 28 the bound $h_6\ge9$ itself is now proved by hand.

(2) Lemma 34 explains the family $2n-3$: for unit lengths $a_i=1$ and $c=(1,0,\dots,0)$ the bound in its proof is ${\rm covol}(N)^2\ge(n-1)(n-2)$, and $4(n-1)(n-2)=(2n-3)^2-1$.

(3) The tests in `check_step.py` (Lemmas 32, 33, 34 and Lemma 26 for the complement of one torus, on random lattices with $n\le7$ and on the lattices found by the search for $n=4$, $H^2\le32$, for $n=5$, $H^2\le53$, and for $n=6,7$, $H^2\le100$, every torus) found no violation. The second alternative of Lemma 34 occurred only for $n=4,5,6$ (smallest ${\rm covol}$-term $D=6,12,20$). They are a check for slips, not part of the proof.

## 8. Away from the square torus

At the modulus $\Omega=iy\,I_n$ ($y>0$) the term of a primitive Lagrangian $L$ in the Siegel–Weil sum is $H_y(L)^{-c}$ with $H_y(L)=|\det(iyC+D)|$, as in [CM22, (4.39), (4.41)] for $n=2$. The shortest connected terms are as follows.

**Proposition 35.**
Let $n\ge2$. The minimum of $H_y(L)$ over indecomposable primitive Lagrangians is $ny$ for $y\ge1$ and $ny^{n-1}$ for $y\le1$.

*Proof.*
For $y=1$ this is Theorem 1. Put $x=y^2$. Multiplying the $e$-columns of $R$ by $y$ in (8) gives

$$
H_y(L)^2=\det(x\,CC^t+DD^t)=\sum_{S}x^{|S\cap\{e_1,\dots,e_n\}|}\det(R_S)^2 ,
$$

and by Step 4 of Section 3 the matroid of an indecomposable $L$ has at least $n^2$ bases. Let $x>1$ and let $F=\{f_1,\dots,f_n\}$.

If $C$ has rank at least two, two independent $e$-columns extend to a basis, which has weight at least $x^2$. If $F$ is not a basis, each of the other bases contains an $e$-column, and $H_y^2\ge x^2+(n^2-1)x>n^2x$. If $F$ is a basis, it has weight at least $1$ and the remaining bases at least $x$ each, so $H_y^2\ge1+x^2+(n^2-2)x=n^2x+(x-1)^2>n^2x$.

If $C$ has rank one, the kernel of $L\to\mathbb Z^n$, $(c\,|\,d)\mapsto c$, is a saturated sublattice $L_F$ of rank $n-1$ consisting of vectors $(0\,|\,d)$, and $L=\mathbb Z w\oplus L_F$ with $w=(gh\,|\,b)$, $h\in\mathbb Z^n$ primitive, $g\ge1$. Isotropy gives $h\cdot d=0$ on $L_F$, and by primitivity $L_F=\{(0\,|\,d):h\cdot d=0\}$. If some $h_j$ vanished, $f_j$ would lie in $L$, no vector of $L$ would have an $e_j$-component, and $L$ would be split; so $|h|^2\ge n$. The covolume of $h^\perp\cap\mathbb Z^n$ is $|h|$, and the squared distance of $(ygh\,|\,b)$ from the span of $L_F$ is $xg^2|h|^2+(b\cdot h)^2/|h|^2$. Hence

$$
H_y(L)^2=x\,g^2|h|^4+(b\cdot h)^2\ \ge\ n^2x .
$$

If $C=0$ then $L$ is the span of the $f_j$, which is split.

The lattice (2) with all frames $(e_j,f_j)$ has $H_y^2=n^2x$, so the minimum is $ny$. For $y<1$ apply $S$ on every torus, $(C\ D)\mapsto(-D\ C)$. It permutes the indecomposable primitive Lagrangians and $H_y(SL)=|\det(-iyD+C)|=y^n\,|\det(iy^{-1}C+D)|=y^nH_{1/y}(L)$, so the minimum is $y^n\cdot n/y$. ∎

The proof also identifies the minimizers. For $y>1$ equality requires $C$ of rank one, $g=1$, $|h_j|=1$ and $b\cdot h=0$; then $(0\,|\,b)\in L_F$, so $L=\mathbb Z(h\,|\,0)\oplus L_F$ is the lattice (2) with all frames $(e_j,f_j)$ and signs $h$, and $h$ is determined by $L$ up to an overall sign. So for every $n\ge2$ and $y>1$ the minimum is attained on exactly $2^{n-1}$ lattices, instead of $2^{2n-1}$ at $y=1$ ($4$ for $n=2$). The other lattices $L_{u,s}$ move up: if $k$ of the frames are $(e_j,f_j)$, then $H_y(L_{u,s})^2=(kx+n-k)^2x^{\,n-k-1}$. The lattices of minimal height thus contribute $2^{n-1}(ny)^{-c}$ to the order-$n$ cumulant of $\Theta_m(iy)$ for $y>1$ and $c>n+1$; we have not bounded the remaining terms.

## 9. Machine-checked statements

The classification theorems of this paper have been formalized in Lean 4 with Mathlib; the files are attached (`lean/`, about 11800 lines). They contain no `sorry` and no added axiom, and the theorems depend only on the three standard axioms. One theorem takes a mathematical statement as a hypothesis, the induction of Section 31 (`first_height_ge`, which assumes $H^2\ge81$ on six tori); it is named below, and nothing else depends on it. A lattice is a submodule of $(\mathbb Z^2)^n$; “primitive Lagrangian” means isotropic, of rank $n$, with torsion-free quotient; $H^2$ is defined as $|\det(iC+D)|^2$ for a basis and shown to be independent of the basis.

*Checked, for every $n\ge2$.* Theorem 1: $H^2\ge n^2$ for every indecomposable primitive Lagrangian, with equality exactly for the family (2), and $H^2\ge n^2+1$ otherwise. Theorem 2: $H^2=n^2+1$ exactly for the family described there. Theorem 12: the normal form (12), its converse, the criterion for a product kernel, and the bound $H^2\ge16(n-1)$. Corollary 13, including the example with $H^2=32$. Theorem 14, including the example with $H^2=25$. For the twisted lattices of Section 5: the Gram matrix, $H^2=n^2+(n-1)^2\nu^2$, isotropy and the unit minor.

*Checked, Theorem 19.* The lower bound for every $n\ge4$, with no hypothesis (`first_height`): an indecomposable primitive Lagrangian that is not a product kernel has $H^2\ge\min\bigl((2n-3)^2,(n+3)^2\bigr)$. The Lean proof follows Sections 19–22: the relation is transitive (Lemma 16); Lemma 23; the formula of Lemma 21 in the form $H^2=|A_a(w_1)A_b(w_2)-A_a(w_2)A_b(w_1)|^2$, where $A_a(w)$ is the complex determinant of a basis of $N_a$ and the part of $w$ on $a$; Theorem 25 without its case of equality; Theorem 27(a) and (b); Lemma 26 for a tight set; and Proposition 15(a) for the lattices with one class. The upper bounds are the two examples: $H=n+3$ for $n\ge3$ and $H=2n-3$ for the graph $K_{2,n-2}$, neither a product kernel. No enumeration enters. The second proof for $n\ge7$ is also checked: Lemmas 32, 33, 34 with no hypothesis, and the induction itself as the statement “if $H^2\ge81$ for every such lattice on six tori, then $H^2\ge(n+3)^2$ on $n\ge6$ tori” (`first_height_ge`). Since `first_height` gives the case of six tori, this hypothesis is in fact a theorem, but the file keeps the two routes separate.

*Not formalized.* The numbers of lattices in Theorems 1 and 2 ($2^{2n-1}$ and $2^{2n}$: which frames and signs give the same lattice), the uniqueness of $v_j$, $h$, $g$ in Theorem 12, the numbers of lattices and the cases of equality in Theorems 17, 25 and 28, the classification below $\mathcal B_n$ in Theorem 17, Proposition 24 apart from the example, Corollary 29, the enumeration of Section 30, and everything that uses the Siegel–Weil formula or a limit in $c$.

The formalization changed some of the proofs, and the Lean files follow the new routes. (i) Theorem 12 was first proved here for lattices in which every pair of tori is related; the formalization showed that one torus related to each of the others is enough, and the statement above is now in this form. (ii) In the normal form $H^2\ge4(n-1)g^2h_o^2$ for every torus $o$, which gives $16(n-1)$ without the inequality of arithmetic and geometric means. (iii) In the proof of Theorem 14, write the graph as $(e,f)\mapsto eX+fY$ with complex $2\times2$ matrices $X,Y$ (each torus of the target identified with $\mathbb C$). Isotropy says that $XX^*$ and $YY^*$ are real and $\mathrm{Im}\,XY^*=-I$, and then

$$
|\det(Y+iX)|^2=4\bigl(\|X\|^2+\|Y\|^2\bigr)+|\det(Y-iX)|^2 ,
$$

an identity that replaces the inequality $(2+\sigma_1)(2+\sigma_2)\ge4(\sigma_1+\sigma_2)$. (iv) The bound $rr^*+1$ for the number of bases is proved by growing a component of the basis exchange graph one element at a time, without Tutte's theorem on deletion and contraction. (v) Theorem 2 follows from the statement that if $(I\ B)$ with $B$ symmetric and connected has at most $n^2+1$ nonzero maximal minors, then $B$ is a star or has rank one without zero entries; this replaces the uniqueness theorem for connected matroids with $rr^*+1$ bases. Apart from (i), the proofs in the text above are the original ones.

## 10. Light vectors are rare and carry no variance

Write $t_p=\pi(p_L^2+p_R^2)=2\pi\Delta$ for a lattice vector $p$ of dimension $\Delta=h+\bar h$, so that $\Theta_m(iy)=\sum_pe^{-yt_p}$ and $X_c=\sum_pe^{-t_p}$. For $\theta>0$ let

$$
N_\theta=\#\{p\ne0:\ t_p\le\theta c\},\qquad S_\theta=\sum_{p\ne0,\ t_p\le\theta c}e^{-t_p}
$$

be the number of light vectors and their part of $X_c$. Let $\theta_*=0.3806\ldots$ be the root of $\theta e^{1-\theta}=1/\sqrt2$ in $(0,1)$, and $\sigma_c^2=\operatorname{Var} X_c$.

**Proposition 36.**

- (a) For fixed $\theta$, $\ \Pr(N_\theta>0)\le\mathbb E N_\theta\le(e\theta)^c(1+o(1))$. This tends to zero for $\theta<1/e$.

- (b) For fixed $\theta<\theta_*$, $\ \mathbb E S_\theta^2=o(2^{-c})$.

- (c) For fixed $\theta<\theta_*$ and fixed real $a$, $\operatorname{Var}(X_c-aS_\theta)=\sigma_c^2(1+o(1))$, and the standardized variable of $X_c-aS_\theta$ differs from $Y_c$ by a term that tends to zero in $L^2$.

So $Y_c$ converges in law if and only if the standardized $X_c-aS_\theta$ does, with the same limit. Note that $1/e<\theta_*$: (b) and (c) hold in the whole range $\theta<1/e$ in which light vectors are absent with high probability.

The proof uses the formulas of Section 2 at $\Omega=iyI_n$, $y>0$. There the height is replaced by

$$
H_y(L)=|\det(iyC+D)|,\qquad H_y(L)^2=\sum_{B}y^{2|B\cap\{e_1,\dots,e_n\}|}\,\Delta_B^2,
\tag{23}
$$

the sum running over the $n$-element sets $B$ of columns and $\Delta_B$ being the maximal minors (Cauchy–Binet for $(yC\ D)$, as in (8)). For $c>n+1$, $\mathbb E\,\Theta_m(iy)^n=\sum_LH_y(L)^{-c}$ and the $n$-th cumulant of $\Theta_m(iy)$ is the sum over indecomposable $L$. For one torus, $L=\mathbb Z(g e+d f)$ with $\gcd(g,d)=1$, so

$$
\mathbb E\,\Theta_m(iy)-1=\sum_{g\ge1,\ \gcd(g,d)=1}(g^2y^2+d^2)^{-c/2}=y^{-c}\bigl(1+O_y((1+y^{-2})^{-c/2})\bigr).
\tag{24}
$$

**Lemma 37.**
For $y>0$ and integers $c\ge4$,

$$
\operatorname{Var}\Theta_m(iy)=2\bigl(\mathbb E\,\Theta_m(2iy)-1\bigr)+R_y,\qquad 0\le R_y=O_y\bigl(\min(y^4+2y^2,\,25y^2)^{-c/2}\bigr).
$$

*Proof.*
Let $n=2$ and let $L$ be indecomposable, with basis matrix $(C\ D)$. By (23), $H_y^2=y^4(\det C)^2+y^2m+(\det D)^2$, where $m$ is the sum of the squares of the four minors with one column $e_j$ and one column $f_k$. The matroid $M(L)$ has at least four bases (Lemma 8 in case (I), $b(M)=b(M_1)^2\ge4$ in case (II)).

If $\det C\ne0$, at least two of the four mixed minors are nonzero, so $H_y^2\ge y^4+2y^2$.

If $\det C=0$, then $C\ne0$ (otherwise $L$ is spanned by $f_1,f_2$ and splits), so $N=L\cap\langle f_1,f_2\rangle$ has rank one. Write $N=\mathbb Z(\alpha f_1+\beta f_2)$ with $\gcd(\alpha,\beta)=1$ and $L=\mathbb Z w\oplus N$, $w=a_1e_1+a_2e_2+b_1f_1+b_2f_2$. Isotropy gives $a=g(\beta,-\alpha)$ with an integer $g\ge1$ (after a change of sign of $w$). The mixed minors are $a_j\alpha$ and $a_j\beta$, and the remaining minor is $d=b_1\beta-b_2\alpha$, so

$$
H_y(L)^2=g^2(\alpha^2+\beta^2)^2y^2+d^2,\qquad\gcd(g,d)=1 .
$$

$L$ is determined by $(\alpha,\beta)$ up to sign, $g$ and $d$ (changing the sign of $(\alpha,\beta)$ and of $w$ leaves $d$ unchanged), every $g\ge1$ and $d$ with $\gcd(g,d)=1$ occurs (the maximal minors have greatest common divisor $\gcd(g,d)$), and $L$ is indecomposable exactly when $\alpha\beta\ne0$. For $(\alpha,\beta)=(1,\pm1)$ the sum of $H_y^{-c}$ over $g$ and $d$ is $\mathbb E\,\Theta_m(2iy)-1$ by (24). For all other $(\alpha,\beta)$, $\alpha^2+\beta^2\ge5$ and $H_y^2\ge25y^2$.

So all indecomposable $L$ outside the two families $(\alpha,\beta)=(1,\pm1)$ have $H_y^2\ge b_y:=\min(y^4+2y^2,25y^2)$, and their sum $R_y$ is at most $b_y^{-(c-4)/2}\sum_LH_y(L)^{-4}=O_y(b_y^{-c/2})$. ∎

The two families are the Lagrangians of pairs $(p,\pm p)$: the term $2(\mathbb E\,\Theta_m(2iy)-1)$ is the mean of $\sum_{p\ne0,\,q=\pm p}e^{-y(t_p+t_q)}$.

*Proof of Proposition 36.*
(a) For $s>0$, $\mathbf 1[t\le\theta c]\le e^{s(\theta c-t)}$, so $N_\theta\le e^{s\theta c}(\Theta_m(is)-1)$. Take $s=1/\theta$ and use (24): $\mathbb E N_\theta\le e^{c}\theta^{c}(1+o(1))$.

(b) $S_\theta$ increases with $\theta$, so we may assume $0.3\le\theta<\theta_*$. Write $h(p)=e^{-t_p}\mathbf 1[t_p\le\theta c]$. Then

$$
S_\theta^2=2\sum_{p\ne0}h(p)^2+\sum_{p,q\ne0,\ q\ne\pm p}h(p)h(q).
$$

For the first sum use $h(p)^2\le e^{2\mu\theta c}e^{-2(1+\mu)t_p}$ with $1+\mu=1/(2\theta)$ ($\mu>0$ since $\theta<1/2$). By (24) its mean is at most $2e^{(1-2\theta)c}\theta^{c}(1+o(1))$, and $2\theta e^{1-2\theta}<1$ because $2\theta\ne1$. So the first sum is $o(2^{-c})$ in mean.

For the second sum use $h(p)\le e^{\lambda\theta c}e^{-yt_p}$ with $y=1+\lambda=1/\theta$ (so $\lambda>0$). The sum of $e^{-y(t_p+t_q)}$ over all $p,q\ne0$ is $(\Theta_m(iy)-1)^2$, the pairs $q=\pm p$ contribute $2(\Theta_m(2iy)-1)$. So Lemma 37 gives

$$
\mathbb E\sum_{p,q\ne0,\ q\ne\pm p}e^{-y(t_p+t_q)}=\bigl(\mathbb E\,\Theta_m(iy)-1\bigr)^2+R_y .
$$

Multiplied by $2^ce^{2\lambda\theta c}=2^ce^{2(1-\theta)c}$, the first term is $(2\theta^2e^{2-2\theta})^c(1+o(1))$, which tends to zero exactly when $\theta<\theta_*$. Here $y=1/\theta<\sqrt{23}$, so $b_y=y^4+2y^2$ and the second term is $O\bigl((2\theta^2e^{2-2\theta}/\sqrt{1+2\theta^2})^c\bigr)$, which is smaller.

(c) By (b) and Theorem 3, $\|S_\theta\|_2=o(\sigma_c)$. So $\|(X_c-aS_\theta)-\mathbb E(X_c-aS_\theta)-(X_c-\mathbb E X_c)\|_2\le2|a|\,\|S_\theta\|_2=o(\sigma_c)$, and the claims follow. ∎

## 11. The event that carries the moments

Count the pairs $\pm p$ of nonzero lattice vectors once, and write

$$
T_y=\sum_{\{\pm p\}}e^{-yt_p}=\tfrac12\bigl(\Theta_m(iy)-1\bigr),\qquad Z=X_c-\mathbb E X_c .
$$

For $0<a<1/e$ let $A_c(a)$ be the event that exactly one pair has $t_p\le ac+c^{2/3}$ and that this pair has $|t_p-ac|\le c^{2/3}$. On $A_c(a)$ the lattice has one primary of dimension $\frac{ac}{2\pi}(1+o(1))$ and nothing below it.

**Theorem 38 (one light primary).**

- (a) For fixed $0<a<1/e$, $\Pr(A_c(a))=\exp\{c(1+\log a)+o(c)\}$.

- (b) Let $n\ge5$ and $A_n=A_c(1/n)$. Then

$$
\mathbb E\bigl[Z^n\mathbf 1_{A_n}\bigr]=2^{2n-1}n^{-c}(1+o(1)),\qquad \mathbb E\bigl[|Z|^n\mathbf 1_{A_n^c}\bigr]=o(n^{-c}).
$$

- (c) $\liminf_{c\to\infty}\mathbb E\bigl[Y_c^4\mathbf 1_{A_4}\bigr]\ge8$.

By Theorem 3, $2^{2n-1}n^{-c}$ is the leading term of $\kappa_n(X_c)$ and of $\mathbb E Z^n$ for $n\ge5$. So (b) says that the moments of order at least five come, to leading order, from an event of probability $e^{-c(\log n-1)+o(c)}$, and (c) that this event holds at least the excess $8$ of the fourth moment. No Poisson assumption is used. The proof rests on three facts.

*Off-diagonal sums.* Let $O_y=\sum_{\{\pm p\}\ne\{\pm r\}}e^{-y(t_p+t_r)}$, the sum over ordered pairs of distinct pairs. Since $T_y^2=T_{2y}+O_y$ and $\Theta_m=1+2T$, Lemma 37 and (24) give

$$
\mathbb E\,O_y=\tfrac14R_y+(\mathbb E T_y)^2=O_y\bigl(y^{-2c}+\min(y^4+2y^2,25y^2)^{-c/2}\bigr).
\tag{25}
$$

*A mixed covariance.* For $b>0$ the product $\Theta_m(i)\Theta_m(ib)$ is the genus-two theta function at $\Omega=\mathrm{diag}(i,ib)$, and the Siegel–Weil formula there ($c>3$) gives $\mathbb E[ZT_b]=\frac12\sum_LH_{(1,b)}(L)^{-c}$, the sum over indecomposable $L$ for $n=2$ with $H_{(1,b)}(L)=|\det(iC\,\mathrm{diag}(1,b)+D)|$; all terms are positive. The four families of lattices with basis $e_1+\epsilon f_2$, $\ f_1+\epsilon e_2+df_2$ and $e_1+\epsilon e_2+df_2$, $\ f_1-\epsilon f_2$ ($\epsilon=\pm1$, $d\in\mathbb Z$) have $H_{(1,b)}^2=(b+1)^2+d^2$. They are graphs of integral maps $U_1\to U_2$ of determinant $-1$, hence primitive, isotropic and indecomposable, and they are distinct ($\det C\ne0$ in the first two families and $\det C=0$ in the others). Since $T_{n-1}$ counts pairs, the covariance carries the factor $\frac12$, and with $F_n=\sum_{d\in\mathbb Z}(n^2+d^2)^{-c/2}$,

$$
\mathbb E[ZT_{n-1}]\ \ge\ 2F_n\ \ge\ 2n^{-c}.
\tag{26}
$$

*The tilted measure.* Let $\mu_c$ be the mean counting measure of the $t_p$ over pairs. By (24), $\int e^{-st}d\mu_c=\mathbb E T_s=\frac12s^{-c}(1+O(e^{-\eta c}))$ uniformly for $s$ in a compact subset of $(0,\infty)$ (every term of the sum in (24) other than $s^{-c}$ is at most $s^{-c}(1+s^{-2})^{-c/2}$ times a convergent sum). Under the probability measure proportional to $e^{-st}d\mu_c$ the variable $(t-c/s)/\sqrt c$ has moment generating function $(1-u/(s\sqrt c))^{-c}e^{-u\sqrt c/s}(1+o(1))\to e^{u^2/2s^2}$, so all but an $o(1)$ fraction of $\int e^{-st}d\mu_c$ comes from the window $|t-c/s|\le c^{2/3}$.

*Proof of (a).*
Let $s=1/a$, let $N$ be the number of pairs in the window $|t-ac|\le c^{2/3}$ and $K$ the number of pairs with $t\le ac+c^{2/3}$. On the window $e^{st}=e^{c+o(c)}$, so by the tilted measure $\mathbb E N=e^{c+o(c)}\cdot\frac12a^c=(ea)^{c+o(c)}$. Since $\mathbf 1_{A_c(a)}=N\mathbf 1_{K=1}$,

$$
0\le\mathbb E N-\Pr(A_c(a))=\mathbb E[N\mathbf 1_{K\ge2}]\le\mathbb E[K(K-1)]\le e^{2s(ac+c^{2/3})}\,\mathbb E\,O_s ,
$$

by Markov's inequality for each of the two pairs. By (25) with $y=s$ the right side is $e^{o(c)}\{(ea)^{2c}+(e^2a/\min(\sqrt{a^{-2}+2},5))^c\}$. Both bases are smaller than $ea$, because $ea<1$ and $a^{-1}>e$. ∎

*Proof of (b) and (c).*
Let $n\ge4$, $b=n-1$, $q=n/(n-1)$ and $w_p=e^{-bt_p}$, so that $T_b=\sum w_p$ and $\sum w_p^q=T_n$.

*Step 1: $\mathbb E T_b^q=\frac12n^{-c}(1+o(1))$ and $\mathbb E[T_b^q\mathbf 1_{A_n^c}]=o(n^{-c})$.* From below, $T_b^q\ge\sum w_p^q=T_n$ and $\mathbb E T_n=\frac12n^{-c}(1+o(1))$. From above, for $n\ge5$ we use $(\sum w_p)^{q/2}\le\sum w_p^{q/2}$ ($q<2$):

$$
T_b^q\le\Bigl(\sum w_p^{q/2}\Bigr)^2=T_n+O_{n/2},
$$

and $\mathbb E\,O_{n/2}=o(n^{-c})$ by (25), because $n^2/4>n$ and $\min(n^4/16+n^2/2,\,25n^2/4)>n^2$. For $n=4$ we use instead $T_b^q=(T_{2b}+O_b)^{q/2}\le T_{2b}^{q/2}+O_b^{q/2}\le T_n+O_b^{q/2}$ and Jensen's inequality: $\mathbb E\,O_3^{2/3}\le(\mathbb E\,O_3)^{2/3}=O\bigl((9^{-c}+99^{-c/2})^{2/3}\bigr)=o(4^{-c})$. In both cases $0\le T_b^q-T_n$ has expectation $o(n^{-c})$, so it remains to bound $\mathbb E[T_n\mathbf 1_{A_n^c}]$. The pairs outside the window $|t-c/n|\le c^{2/3}$ contribute $o(n^{-c})$ to $\mathbb E T_n$ by the tilted measure with $s=n$. A pair in the window has $e^{-nt_p}\le e^{-c+o(c)}$, and if $A_n$ fails although the window contains a pair, then $K\ge2$; so these pairs contribute at most $e^{-c+o(c)}\mathbb E[K(K-1)]$, which by the proof of (a) with $a=1/n$ is $e^{o(c)}\{(e/n^2)^c+(e/\min(\sqrt{n^4+2n^2},5n))^c\}=o(n^{-c})$.

*Step 2: Hölder.* Suppose that $\mathbb E|Z|^n=O(n^{-c})$. By Hölder's inequality and Step 1, $\mathbb E[|Z|T_b\mathbf 1_{A_n^c}]\le(\mathbb E|Z|^n)^{1/n}(\mathbb E[T_b^q\mathbf 1_{A_n^c}])^{1/q}=o(n^{-c})$, so $\mathbb E[ZT_b\mathbf 1_{A_n}]\ge(2-o(1))n^{-c}$ by (26). With $Z_+=\max(Z,0)$ and $T_b\ge0$, Hölder's inequality again gives

$$
\mathbb E\bigl[Z_+^n\mathbf 1_{A_n}\bigr]\ \ge\ \frac{\bigl(\mathbb E[ZT_b\mathbf 1_{A_n}]\bigr)^n}{\bigl(\mathbb E T_b^q\bigr)^{n-1}}\ \ge\ \frac{\bigl((2-o(1))n^{-c}\bigr)^n}{\bigl((\frac12+o(1))n^{-c}\bigr)^{n-1}}=(2^{2n-1}-o(1))\,n^{-c}.
\tag{27}
$$

*Step 3: even $n$.* The central moment $\mathbb E Z^n$ is a sum over partitions of $\{1,\dots,n\}$ into blocks of size at least two of products of cumulants, and by Theorem 3 a product with block sizes $n_1,\dots,n_k$ is $O((n_1\cdots n_k)^{-c})$. For $k\ge2$ the product $n_1\cdots n_k$ is at least $n$, with equality only for $2\cdot2$. So $\mathbb E Z^4=O(4^{-c})$ and $\mathbb E Z^n=2^{2n-1}n^{-c}(1+o(1))$ for $n\ge5$. For $n=4$, (27) and $\sigma_c^4=16\cdot4^{-c}(1+o(1))$ give (c). For even $n\ge6$, (27) gives $\mathbb E[Z^n\mathbf 1_{A_n^c}]\le\mathbb E Z^n-\mathbb E[Z_+^n\mathbf 1_{A_n}]=o(n^{-c})$, which is (b).

*Step 4: the negative part.* Let $m\ge6$ be even and $Z_-=\max(-Z,0)$. Without the event, the same two inequalities give $\mathbb E Z_+^m\ge(2F_m)^m/(\mathbb E T_{m-1}^{m/(m-1)})^{m-1}$. By (24), $\mathbb E T_m=\frac12F_m+O((4m^2)^{-c/2})$, and by Step 1 and (25), $\mathbb E T_{m-1}^{m/(m-1)}\le\mathbb E T_m+\mathbb E\,O_{m/2}=\frac12F_m+O((m^2+1)^{-c/2})$. Hence $\mathbb E Z_+^m\ge2^{2m-1}F_m-O((m^2+1)^{-c/2})$. On the other hand $2^{2m-1}F_m=2^{2m-1}m^{-c}+2^{2m}(m^2+1)^{-c/2}+\cdots$ agrees with $\kappa_m(X_c)$ in the two leading terms (Theorems 1 and 2), and the other partitions contribute less, so $\mathbb E Z^m=2^{2m-1}F_m+O((m^2+1)^{-c/2})$. Therefore

$$
\mathbb E Z_-^m=\mathbb E Z^m-\mathbb E Z_+^m=O\bigl((m^2+1)^{-c/2}\bigr).
$$

For $m=6$ one can say more. Since $38$ and $39$ are not sums of two squares, Theorems 1 and 2 give $\kappa_6(X_c)=2^{11}6^{-c}+2^{12}37^{-c/2}+O(40^{-c/2})$, the other partitions contribute $O(64^{-c/2})$, and $2^{11}F_6=2^{11}6^{-c}+2^{12}37^{-c/2}+O(40^{-c/2})$; so $\mathbb E Z^6=2^{11}F_6+O(40^{-c/2})$. On the other side $\mathbb E T_6=\frac12F_6+O(144^{-c/2})$ and $\mathbb E\,O_3=O(81^{-c/2})$, so $\mathbb E Z_+^6\ge2^{11}F_6-O(81^{-c/2})$. Hence $\mathbb E Z_-^6=O(40^{-c/2})$.

*Step 5: odd $n$.* For odd $n\ge7$ the Cauchy–Schwarz inequality gives $\mathbb E Z_-^n\le(\mathbb E Z_-^{n-1}\mathbb E Z_-^{n+1})^{1/2}=O\bigl((n^4+4)^{-c/4}\bigr)=o(n^{-c})$, since $((n-1)^2+1)((n+1)^2+1)=n^4+4$. For $n=5$, $\mathbb E Z_-^5\le(\mathbb E Z^4\,\mathbb E Z_-^6)^{1/2}=O\bigl((4\sqrt{40})^{-c/2}\bigr)=o(5^{-c})$, since $4\sqrt{40}>25$. As in Step 3, $\mathbb E Z^n=2^{2n-1}n^{-c}(1+o(1))$ for odd $n\ge5$, so $\mathbb E|Z|^n=\mathbb E Z^n+2\mathbb E Z_-^n=2^{2n-1}n^{-c}(1+o(1))$ and (27) applies. Then $\mathbb E[|Z|^n\mathbf 1_{A_n^c}]=\mathbb E|Z|^n-\mathbb E[|Z|^n\mathbf 1_{A_n}]\le\mathbb E|Z|^n-\mathbb E[Z_+^n\mathbf 1_{A_n}]=o(n^{-c})$, and therefore $\mathbb E[Z^n\mathbf 1_{A_n}]=\mathbb E Z^n+o(n^{-c})$, which is (b). ∎

For $n=3$ the argument proves only the probability (a): the Gaussian scale $\sigma_c^3$ of the absolute third moment is larger than $3^{-c}$, so the part of $\mathbb E Z^3$ outside $A_3$ cannot be discarded by Hölder's inequality. For $n=4$ it gives the lower bound (c) and not the limit; if $Y_c$ converges in law to a Gaussian, then $\mathbb E[Y_c^4\mathbf 1_{A_4}]\to8$, because the complement then carries at least $3$ by bounded truncation and the total tends to $11$.

## 12. Real moments: the transition at order four and the lightest primary

Theorem 3 gives the cumulants of integer order. This section treats $\mathbb E|Y_c|^q$ for real $q$, and shows that the whole fluctuation, measured in $L^n$ for even $n\ge6$, is the contribution of the lightest primary. Let $t_1=\min_{p\ne0}t_p=2\pi\Delta_1$, where $\Delta_1$ is the smallest dimension of a nonzero lattice primary, and put

$$
M=e^{-t_1}=\max_{p\ne0}e^{-t_p},\qquad D=Z-4M,\qquad Z=X_c-\mathbb E X_c .
$$

**Theorem 39 (real moments).**

- (a) $\mathbb E D^4=O(4^{-c})$, $\ \mathbb E D^6=O(61^{-c/2})$, and $\mathbb E D^n=O\bigl((n^2+2)^{-c/2}\bigr)$ for every even $n\ge8$.

- (b) For every fixed real $q>4$ there is $\delta=\delta(q)>0$ with $\mathbb E|D|^q=O\bigl(e^{-\delta c}q^{-c}\bigr)$, and

$$
\mathbb E|Z|^q=2^{2q-1}q^{-c}\,(1+o(1)),\qquad \mathbb E|Y_c|^q=2^{q-1}\Bigl(\frac{2^{q/2}}{q}\Bigr)^{c}(1+o(1)).
$$

The negative part $Z_-=\max(-Z,0)$ has $\mathbb E Z_-^q=O\bigl(e^{-\delta c}q^{-c}\bigr)$, and with the event $A_c(a)$ of Theorem 38, $\mathbb E\bigl[|Z|^q\mathbf 1_{A_c(1/q)^c}\bigr]=o(q^{-c})$.

- (c) For every real $q\ge2$

$$
\lim_{c\to\infty}\frac1c\log\mathbb E|Y_c|^q=\max\Bigl\{0,\ \frac q2\log2-\log q\Bigr\},
$$

and the right side is $0$ for $2\le q\le4$ and positive for $q>4$. For $0<q<2$ the limit is $0$. For $0<q\le4$ the moments $\mathbb E|Y_c|^q$ are bounded above and below by positive constants.

- (d) Let $a_0=0.3186\ldots$ be the root of $6a-\log a=1+\frac12\log61$ in $(\frac14,\frac1e)$. For fixed $0<a<a_0$

$$
\Pr\bigl(Z\ge4e^{-ac}\bigr)=\exp\{c(1+\log a)+o(c)\},\qquad \Pr\bigl(Z\le-e^{-ac}\bigr)=O\bigl(e^{-\delta c}(ea)^{c}\bigr)
$$

with some $\delta=\delta(a)>0$. Equivalently, for $\frac12\log2-a_0<x<\frac12\log2$,

$$
\Pr\bigl(Y_c\ge e^{xc}\bigr)=\exp\{-c\,I(x)+o(c)\},\qquad I(x)=-1-\log\bigl(\tfrac12\log2-x\bigr).
$$

The formula in (b) is the leading term of $\kappa_n(Y_c)$ in Theorem 3 with the integer $n$ replaced by the real number $q$. In (c) the two regimes meet at $q=4$, the order at which $\kappa_n(Y_c)$ stops tending to zero. Below $q=4$ the moment is bounded, and no rare event carries a fixed fraction of it: if $q<4$ and $\Pr(B_c)\to0$, then $\mathbb E[|Y_c|^q\mathbf 1_{B_c}]\le(\mathbb E Y_c^4)^{q/4}\Pr(B_c)^{1-q/4}\to0$ by Hölder's inequality. At $q=4$ this fails, by Theorem 38(c). Above $q=4$ it is carried by backgrounds with a primary of dimension $c/(2\pi q)\,(1+o(1))$, of probability $(e/q)^{c+o(c)}$: by (b), $Z$ can be replaced by $4e^{-2\pi\Delta_1}$, and the complement of the event $A_c(1/q)$ of Theorem 38 carries a vanishing fraction of the moment. This extends Theorem 38(b) from integers $n\ge5$ to real orders $q>4$. The rate function in (d) and the growth rate in (c) are related by $\sup_x\{qx-I(x)\}=\frac q2\log2-\log q$ for $q>4$, the supremum being attained at $x=\frac12\log2-\frac1q$. The range of (d) contains $a\le\frac14$, which are the values $a=1/q$ met in (b). For $\frac14<a<a_0$, that is $0.028<x<0.0966$, part (d) says more than the moments do: there $I(x)>4x$, so the bound is stronger than Chebyshev's inequality with the fourth moment, and it rests on Lemma 41. The range does not reach $a=\frac12\log2=0.3466$, where $4e^{-ac}$ is of the order of the standard deviation. For $q<4$ we prove only that $\mathbb E|Y_c|^q$ is bounded above and below; its limit would follow from the conjecture of Section 13.

The proof has three ingredients: the two Hölder inequalities of Section 11, the fact that for even $n\ge6$ they are equalities up to an exponentially small factor, and Clarkson's inequality, which turns near-equality in Hölder's inequality into closeness in $L^n$.

**Lemma 40 (near-equality in Hölder's inequality).**
Let $n\ge2$ be real, $n'=n/(n-1)$, $f\in L^n$ real-valued, $h\in L^{n'}$ with $h\ge0$, both nonzero, and suppose that $\mathbb E[fh]\ge(1-\epsilon)\|f\|_n\|h\|_{n'}$ with $0\le\epsilon\le1$. Then

$$
\mathbb E\bigl|f-\lambda\,h^{1/(n-1)}\bigr|^n\le n\,2^{n-1}\epsilon\,\mathbb E|f|^n,\qquad \lambda=\|f\|_n\,\|h\|_{n'}^{-1/(n-1)} .
$$

*Proof.*
Put $u=f/\|f\|_n$ and $v=h^{1/(n-1)}/\|h\|_{n'}^{1/(n-1)}$. Then $\|u\|_n=\|v\|_n=1$ because $\mathbb E h^{n/(n-1)}=\|h\|_{n'}^{n'}$, the function $v^{n-1}=h/\|h\|_{n'}$ has norm one in $L^{n'}$, $\mathbb E[v\,v^{n-1}]=1$ and $\mathbb E[u\,v^{n-1}]\ge1-\epsilon$. By Hölder's inequality

$$
\Bigl\|\frac{u+v}2\Bigr\|_n\ \ge\ \mathbb E\Bigl[\frac{u+v}2\,v^{n-1}\Bigr]\ \ge\ 1-\frac\epsilon2 .
$$

Clarkson's inequality for exponents at least two says $\|\frac{u+v}2\|_n^n+\|\frac{u-v}2\|_n^n\le\frac12(\|u\|_n^n+\|v\|_n^n)=1$. (Pointwise, for real $\alpha,\beta$ and $n\ge2$: $|\frac{\alpha+\beta}2|^n+|\frac{\alpha-\beta}2|^n\le\bigl(|\frac{\alpha+\beta}2|^2+|\frac{\alpha-\beta}2|^2\bigr)^{n/2}=\bigl(\frac{\alpha^2+\beta^2}2\bigr)^{n/2}\le\frac12(|\alpha|^n+|\beta|^n)$, the first step because the $\ell^n$ norm is at most the $\ell^2$ norm and the last by the convexity of $s\mapsto s^{n/2}$.) Hence $\|u-v\|_n^n\le2^n\bigl(1-(1-\frac\epsilon2)^n\bigr)\le n2^{n-1}\epsilon$, and $f-\lambda h^{1/(n-1)}=\|f\|_n(u-v)$. ∎

**Lemma 41 (six boundaries).**
For $n=6$ every indecomposable primitive Lagrangian with $H(L)^2<61$ has the normal form (12) with $g=1$, all $|h_j|=1$ and all $v_j\in\{\pm e_j,\pm f_j\}$, and $H(L)^2=36+m^2$ with $m\in\mathbb Z$. For each $m$ there are at most $2^{11}$ such lattices. Hence

$$
\kappa_6(X_c)\le2^{11}F_6+O(61^{-c/2}),\qquad F_n=\sum_{d\in\mathbb Z}(n^2+d^2)^{-c/2}.
$$

*Proof.*
By Theorem 19, $h_6=9$, so $L$ is a product kernel. By Theorem 12 it has the normal form with $g=1$ and $|h_j|=1$, and by (14) $H\ge XS=\sum_jX/x_j^2$, where the $x_j^2$ are positive integers and $X=\prod_kx_k$. Let $T$ be the set of $j$ with $x_j^2\ge2$ and $t=|T|$. If $t=1$, say $T=\{1\}$, then $XS=5x_1+1/x_1\ge5\sqrt2+1/\sqrt2$. If $t\ge2$, each $j\notin T$ contributes $X\ge2^{t/2}$, and by the inequality of arithmetic and geometric means the $j\in T$ contribute at least $t\,(X^t/X^2)^{1/t}=tX^{1-2/t}\ge t\,2^{t/2-1}$; so $XS\ge2^{t/2}(6-t/2)$, which is $10,\ 9\sqrt2,\ 16,\ 14\sqrt2,\ 24$ for $t=2,\dots,6$. In all cases $XS\ge11/\sqrt2$, so $H^2\ge60.5$, and $H^2\ge61$ because it is an integer. So $H^2<61$ forces all $x_j=1$, and (15) gives $H^2=|h|^4+m^2=36+m^2$ with $m=b\cdot h$. As in the proof of Theorem 17(b), the lattice is determined by the lines of the $v_j$ ($2^6$ choices), by $h$ up to an overall sign ($2^5$ choices) and by $m$. The terms of (7) with $H^2<61$ therefore add up to at most $2^{11}F_6$, and the others to $O(61^{-c/2})$ by the tail bound in the proof of Theorem 3. ∎

*Proof of Theorem 39.*
Write $w_p=e^{-t_p}$, so that $T_y=\sum w_p^y$ (pairs $\pm p$ counted once) and $M=\max w_p$. We use three facts about these sums for real $y>0$. First, by (24), $\mathbb E T_y=\frac12\sum_{g\ge1,\,\gcd(g,d)=1}(g^2y^2+d^2)^{-c/2}$, so $\frac12F_y\le\mathbb E T_y\le\frac12F_y+O_y((4y^2)^{-c/2})$ and $\mathbb E T_y=\frac12y^{-c}(1+o(1))$. Second, by (25), $\mathbb E\,O_y=O_y\bigl(y^{-2c}+\min(y^4+2y^2,25y^2)^{-c/2}\bigr)$. Third,

$$
T_y-\tfrac12O_{y/2}\ \le\ M^y\ \le\ T_y ,
\tag{28}
$$

because $T_y-M^y$ is the sum of $w_p^y$ over the pairs other than one pair $p_1$ with $w_{p_1}=M$, each term is at most $w_p^{y/2}w_{p_1}^{y/2}$, and $O_{y/2}$ contains the products $w_p^{y/2}w_{p_1}^{y/2}$ twice. For $y>4$ we have $y^2/4>y$ and $y^4/16+y^2/2>y^2$, so $\mathbb E\,O_{y/2}$ is smaller than $y^{-c}$ by an exponential factor, and

$$
\mathbb E M^y=\tfrac12\,y^{-c}\,(1+o(1))\qquad(y>4).
\tag{29}
$$

*Proof of (a).* $\mathbb E Z^4=O(4^{-c})$ by Step 3 of the proof of Theorem 38, and $\mathbb E M^4\le\mathbb E T_4=O(4^{-c})$, so $\mathbb E D^4=O(4^{-c})$.

Let $n\ge6$ be even, $b=n-1$, $n'=n/(n-1)$ and $W=T_b^{1/(n-1)}$, the $\ell^b$ norm of the sequence $(w_p)$; so $W\ge M$ and $W^n=T_b^{n'}$. Let $\rho_6=61$ and $\rho_n=n^2+2$ for $n\ge8$, and $\epsilon_c=(n^2/\rho_n)^{c/2}$. We collect three estimates.

(i) $\mathbb E Z^n\le2^{2n-1}F_n\,(1+O(\epsilon_c))$. The central moment is the sum over the partitions of $\{1,\dots,n\}$ into blocks of size at least two of the products of the cumulants of the block sizes. A partition with at least two blocks of sizes $n_1,\dots,n_k$ contributes $O((n_1\cdots n_k)^{-c})$ by Theorem 3, and $n_1\cdots n_k\ge2(n-2)$, where $4(n-2)^2\ge\rho_n$ for $n\ge6$. For the single block, Theorems 1 and 2 give $\kappa_n(X_c)\le2^{2n-1}n^{-c}+2^{2n}(n^2+1)^{-c/2}+O((n^2+2)^{-c/2})\le2^{2n-1}F_n+O((n^2+2)^{-c/2})$, and for $n=6$ Lemma 41 gives the error $O(61^{-c/2})$. Finally $F_n\ge n^{-c}$.

(ii) $\mathbb E[ZT_b]\ge2F_n$. This is (26).

(iii) $\frac12F_n\le\mathbb E T_n\le\mathbb E W^n\le\mathbb E T_n+\mathbb E\,O_{n/2}=\frac12F_n\,(1+O(\epsilon_c))$. The inequalities $T_n\le T_b^{n'}\le T_n+O_{n/2}$ are in Step 1 of the proof of Theorem 38. For the last equality, $4n^2>\rho_n$, $n^4/16\ge\rho_n$ and $\min(n^4/16+n^2/2,\,25n^2/4)\ge\rho_n$ for even $n\ge6$ (for $n=6$: $144$, $81$ and $99$ against $61$).

By (i)–(iii),

$$
\frac{\mathbb E[ZT_b]}{\|Z\|_n\,\|T_b\|_{n'}}\ \ge\ \frac{2F_n}{\bigl(2^{2n-1}F_n\bigr)^{1/n}\bigl(\frac12F_n\bigr)^{(n-1)/n}}\,(1-O(\epsilon_c))=1-O(\epsilon_c),
$$

since $(2^{2n-1})^{1/n}\,2^{-(n-1)/n}=2$. Lemma 40 with $f=Z$ and $h=T_b$ gives $\mathbb E|Z-\lambda W|^n=O(\epsilon_c\,\mathbb E Z^n)=O(\rho_n^{-c/2})$ with $\lambda^n=\mathbb E Z^n/\mathbb E W^n$. Here $\lambda^n\le2^{2n}(1+O(\epsilon_c))$ by (i) and (iii), and $\lambda^n\ge(\mathbb E[ZT_b]/\mathbb E W^n)^n\ge4^n(1-O(\epsilon_c))$ by Hölder's inequality, (ii) and (iii). So $|\lambda-4|=O(\epsilon_c)$ and $\mathbb E|(\lambda-4)W|^n=O(\epsilon_c^n\,n^{-c})$. Since $W\ge M\ge0$ and $(A-B)^n\le A^n-B^n$ for $A\ge B\ge0$, (28) and (iii) give

$$
\mathbb E(W-M)^n\le\mathbb E W^n-\mathbb E M^n\le\tfrac32\,\mathbb E\,O_{n/2}=O(\rho_n^{-c/2}).
$$

By Minkowski's inequality, $\|D\|_n\le\|Z-\lambda W\|_n+|\lambda-4|\,\|W\|_n+4\|W-M\|_n=O(\rho_n^{-c/(2n)})$. This is (a).

*Proof of (b).* Let $4<q\le6$ and $\theta=(q-4)/2$. By the convexity of $q\mapsto\log\mathbb E|D|^q$ and (a),

$$
\mathbb E|D|^q\le(\mathbb E D^4)^{1-\theta}(\mathbb E D^6)^{\theta}=O\bigl(e^{-r(q)c}\bigr),\qquad r(q)=(1-\theta)\log4+\tfrac\theta2\log61 .
$$

The function $r(q)-\log q$ vanishes at $q=4$, and its derivative is $\frac12(\frac12\log61-\log4)-\frac1q\ge0.334-0.25>0$ on $[4,6]$. So $r(q)>\log q$ for $4<q\le6$.

Let $n\ge6$ be even, $n\le q\le n+2$ and $\theta=(q-n)/2$. In the same way $\mathbb E|D|^q=O(e^{-r(q)c})$ with $r(q)=(1-\theta)r_n+\theta r_{n+2}$, where $r_n=\frac12\log\rho_n\ge\frac12\log(n^2+2)$. The chord of the logarithm lies below its graph by at most $\frac18\cdot2^2\cdot n^{-2}$ on $[n,n+2]$, and $r_n-\log n$ and $r_{n+2}-\log(n+2)$ are at least $\frac12\log(1+2/(n+2)^2)$. So

$$
r(q)-\log q\ \ge\ \tfrac12\log\Bigl(1+\frac2{(n+2)^2}\Bigr)-\frac1{2n^2}\ \ge\ \frac1{(n+2)^2}-\frac1{(n+2)^4}-\frac1{2n^2}\ >0 ,
$$

using $\log(1+x)\ge x-x^2/2$. The last inequality is equivalent to $2n^2\bigl((n+2)^2-1\bigr)>(n+2)^4$. It holds for $n\ge6$: then $2n^2\ge(n+2)^2+2$ (that is, $n^2-4n-6\ge0$), and $\bigl((n+2)^2+2\bigr)\bigl((n+2)^2-1\bigr)=(n+2)^4+(n+2)^2-2>(n+2)^4$.

So for every real $q>4$, $\mathbb E|D|^q=O(e^{-\delta c}q^{-c})$ with $\delta=r(q)-\log q>0$. By (29), $\|4M\|_q=4\,(\frac12q^{-c})^{1/q}(1+o(1))$, and $\|D\|_q$ is smaller by the factor $O(e^{-\delta c/q})$. Minkowski's inequality in both directions, $\bigl|\|Z\|_q-\|4M\|_q\bigr|\le\|D\|_q$, gives $\mathbb E|Z|^q=4^q\cdot\frac12q^{-c}(1+o(1))$. The formula for $Y_c$ follows from $\sigma_c^q=2^q2^{-cq/2}(1+o(1))$. Since $M\ge0$, $Z_-\le|D|$. For the event $A=A_c(1/q)$: the last part of Step 1 in the proof of Theorem 38 uses the integer $n$ only through $n>e$, the tilted measure with $s=n$ and the proof of Theorem 38(a) with $a=1/n$, and with $n$ replaced by $q$ it gives $\mathbb E[T_q\mathbf 1_{A^c}]=o(q^{-c})$. Since $M^q\le T_q$, $\|Z\mathbf 1_{A^c}\|_q\le4\|M\mathbf 1_{A^c}\|_q+\|D\|_q=o(q^{-c/q})$.

*Proof of (c).* For $q>4$ this is (b). Since $\mathbb E Y_c^2=1$ and $\mathbb E Y_c^4\to11$, Hölder's inequality gives $1\le\mathbb E|Y_c|^q\le(\mathbb E Y_c^4)^{(q-2)/2}$ for $2\le q\le4$, and for $0<q<2$ it gives $\mathbb E|Y_c|^q\le1$ and $1=\mathbb E Y_c^2\le(\mathbb E|Y_c|^q)^{2/(4-q)}(\mathbb E Y_c^4)^{(2-q)/(4-q)}$, so $\mathbb E|Y_c|^q\ge(\mathbb E Y_c^4)^{-(2-q)/2}$. The function $\frac q2\log2-\log q$ vanishes at $q=2$ and $q=4$ and is convex, so it is negative between them and positive for $q>4$.

*Proof of (d).* First let $a<\frac14$ and $q=1/a$, or $\frac14\le a<a_0$ and $q=6$. Then by Markov's inequality, with (b) in the first case and (a) in the second, for every fixed $\eta>0$,

$$
\Pr\bigl(|D|\ge\eta e^{-ac}\bigr)\le\eta^{-q}e^{qac}\,\mathbb E|D|^q=O\bigl(e^{-\delta c}(ea)^c\bigr)
\tag{30}
$$

with some $\delta>0$: for $q=1/a$ the right side of (b) is $e^{-\delta c}q^{-c}e^{c}$, and for $q=6$ it is $\exp\{-c(\frac12\log61-6a)\}$, where $\frac12\log61-6a>-1-\log a$ exactly when $6a-\log a<1+\frac12\log61$, that is for $a<a_0$ (the function $6a-\log a$ increases for $a>\frac16$).

Upper bound: if $Z\ge4e^{-ac}$ then $4M\ge2e^{-ac}$ or $|D|\ge2e^{-ac}$. The first event is $t_1\le ac+\log2$, and as in the proof of Proposition 36(a) with $s=1/a$ its probability is at most $e^{s(ac+\log2)}\,2\,\mathbb E T_s=O((ea)^c)$. The second is bounded by (30).

Lower bound: let $0<a'<a$. For large $c$ the event $A_c(a')$ of Theorem 38 implies $t_1\le a'c+c^{2/3}$, hence $4M\ge8e^{-ac}$, and then $Z\ge4e^{-ac}$ unless $|D|\ge4e^{-ac}$. So $\Pr(Z\ge4e^{-ac})\ge\exp\{c(1+\log a')+o(c)\}-O(e^{-\delta c}(ea)^c)$ by Theorem 38(a) and (30). Choose $a'$ so close to $a$ that $1+\log a'>1+\log a-\delta$, and then let $a'\to a$.

The lower tail: $Z\le-e^{-ac}$ implies $|D|\ge e^{-ac}$, and (30) applies. For the last statement put $a=\frac12\log2-x$: since $\sigma_c=2\cdot2^{-c/2}(1+o(1))$, the event $Y_c\ge e^{xc}$ lies between $Z\ge4e^{-a''c}$ and $Z\ge4e^{-a'c}$ for any fixed $a'<a<a''$ and large $c$, and $1+\log a$ is continuous. ∎

**Remark 42 (what the proof uses).**
Parts (b) and (c) for $q\ge6$ use only Theorems 1 and 2, which give $\mathbb E D^6=O(38^{-c/2})$; the sharper bound $61^{-c/2}$ in (a) is Lemma 41. For $4<q<6$ the interpolation between the orders $4$ and $6$ needs $\mathbb E D^6=O(\rho^{-c/2})$ with $\rho\ge16e=43.5$, and therefore the absence of connected terms with $H^2\in\{40,41\}$ outside the family of Remark 10 at $n=6$; this is where Theorem 19 enters, through Lemma 41. The order $4$ itself cannot be improved by this method: $\mathbb E D^4$ is of the same order $4^{-c}$ as $\mathbb E Z^4$. Indeed $\mathbb E Z^4=176\cdot4^{-c}(1+o(1))$ and $\mathbb E(4M)^4\le4^4\,\mathbb E T_4=128\cdot4^{-c}(1+o(1))$, so $\|D\|_4\ge\|Z\|_4-\|4M\|_4\ge(176^{1/4}-128^{1/4}-o(1))\,4^{-c/4}$, and $176^{1/4}-128^{1/4}=0.279$. This agrees with the Gaussian part $3$ of $\mathbb E Y_c^4\to11$.

## 13. Where the non-Gaussian weight sits: a heuristic

This section is not a proof. It explains the numbers in Theorems 3 and 38 in terms of light primaries and leads to a conjecture.

With $t=t_p$ as in Section 10, for fixed $y>0$ the mean of $\Theta_m(iy)$ is $1+y^{-c}$ up to exponentially smaller terms, and $y^{-c}=\int_0^\infty e^{-yt}\,t^{c-1}dt/\Gamma(c)$. So to leading order, in the range $t\asymp c$ used below, the pairs $\pm p$ of nonzero vectors have mean density

$$
\rho(dt)=\frac{t^{c-1}}{2\,\Gamma(c)}\,dt .
$$

The expected number of pairs below $t$ is $t^c/(2\,c!)$, which is of order one at $t\approx c/e$.

Now observe that for $n\ge3$ the leading term of Theorem 3 is exactly

$$
2^{2n-1}n^{-c}=\int_0^\infty\bigl(4e^{-t}\bigr)^n\rho(dt).
\tag{31}
$$

The right side is the order-$n$ cumulant of a Poisson sum of jumps of size $4e^{-t}$ with intensity $\rho$. The integrand peaks at $t=c/n$, that is at

$$
\Delta_n=\frac{c}{2\pi n},
$$

and the probability of a pair that low is about $(e/n)^c$. For $n=2$ this is the bulk of the spectrum ($2<e$): many pairs, each with a tiny weight. For $n\ge3$ it lies below the typical gap ($n>e$): the cumulant is carried by rare lattices with one unusually light primary. The comparison of $(e/n)^c$ with the weight $(4e^{-c/n})^n$ in units of the standard deviation $2\cdot2^{-c/2}$ reproduces the base $2^{n/2}/n$.

Why is the jump $4e^{-t}$ and not the $2e^{-t}$ contributed by $\pm p$ themselves? If $p$ is short, every lattice vector $q$ has integral Lorentzian product with $p$, so the lattice lies on hyperplanes at Euclidean spacing $1/|p|$. Smoothing the lattice inside the hyperplanes and applying Poisson summation across them multiplies the continuum part of the sum, which is $1$ for a typical lattice, by $\sum_{k}e^{-k^2t}=1+2e^{-t}+\cdots$. So a short pair contributes $2e^{-t}$ directly and $2e^{-t}$ through its modular image. In the language of (2) these are the two frames at each boundary. The same picture with the multiples $kp$ reproduces the rank-one terms $\sum_m(\sum_im_i^2)^{-c}$ of [CM22, (5.7)]. For $n=2$ formula (31) would give $8\cdot2^{-c}$, twice the true variance: in the bulk the direct and the dual sums are the same sum, and changing the frames at both boundaries at once gives the same Lagrangian.

In this picture a jump of size at least $\delta$ standard deviations needs a pair with $t\le\tfrac c2\log2+O(1)$, an event of probability about $(\tfrac e2\log2)^c\approx(0.942)^c\to0$, while the variance comes from $t\approx c/2$, well above that threshold. This suggests the following.

**Conjecture.**

$Y_c$ converges in distribution to a standard Gaussian, although $\kappa_4(Y_c)\to8$ and $\kappa_n(Y_c)\to\infty$ for $n\ge5$. For $n=3,4$ the leading part of $\kappa_n$ is carried by backgrounds with a primary of dimension $c/(2\pi n)\,(1+o(1))$, as it is for $n\ge5$ by Theorem 38.

**What removing the light vectors does.**

By Proposition 36 the conjecture is equivalent to a Gaussian limit for the standardized $X_c-aS_\theta$, for any fixed $a$ and $\theta<\theta_*$. The picture above says which $a$ to take. A light pair carries $2e^{-t}$ directly and $2e^{-t}$ through its modular image. Removing $S_\theta$ removes only the direct part, so the jump of a light pair becomes $2e^{-t}$ and the Poisson model gives the cumulant $2^{n-1}n^{-c}$ in place of (31) whenever $\theta>1/n$: the excess kurtosis would drop from $8$ to $1/2$ and not to zero. Removing $2S_\theta$ removes both parts. Formally, $X_c-2S_\theta=\sum_p\phi(p)$ with $\phi=e^{-t}(1-2\chi)$, $\chi=\mathbf 1[t\le\theta c]$; the lattice is self-dual, so $\phi$ may be replaced by $\psi=(\phi+\hat\phi)/2$, and for a general test function the terms of the family (2) sum to $2^{n-1}\int(\phi+\hat\phi)^n$ in place of $2^{2n-1}n^{-c}$. The main part of $\psi$ is $e^{-t}(1-\chi)$, and

$$
\frac{2^{2n-1}}{\sigma_c^n}\int\bigl(e^{-t}(1-\chi)\bigr)^n=2^{n-1}\bigl(2^{n/2}\,\theta e^{1-n\theta}\bigr)^{c+o(c)}\qquad(n\theta>1),
$$

which tends to zero for every $n\ge3$ when $\theta>\tfrac12\log2=0.3466$ (for $n=3$, $\theta=0.36$ the base is $0.94$). So in the window $\tfrac12\log2<\theta<1/e$ the shortest terms no longer contribute in any order, light vectors are absent with probability tending to one, and the variance is unchanged. The lower end of the window is the threshold $t\le\frac c2\log2$ found above. This computation is formal: the Siegel–Weil formula was used for a test function that is not a Gaussian, and a sharp cutoff has to be replaced by a smooth one before the transform $\hat\phi$ can be summed over the lattice.

With a smooth cutoff the integral itself can be bounded without neglecting $\hat\phi$.

**Lemma 43 (the family after the cutoff).**
Fix $\frac12\log2<\alpha<\beta<1/e$. For each $c$ let $0\le\chi\le1$ be a smooth function of $t=\pi|p|^2$ on $\mathbb R^{2c}$ with $\chi=1$ for $t\le\alpha c$ and $\chi=0$ for $t\ge\beta c$, and put $G=e^{-t}$, $h=G\chi$, $\phi=G-2h$. Then for every fixed $n\ge3$

$$
2^{n-1}\int_{\mathbb R^{2c}}(\phi+\hat\phi)^n\,dp=o(\sigma_c^n).
$$

*Proof.*
$G$ is its own Fourier transform, so $\frac12(\phi+\hat\phi)=(G-h)-\hat h$, and by Minkowski's inequality it suffices to show $\|G-h\|_n=o(\sigma_c)$ and $\|\hat h\|_n=o(\sigma_c)$, where $\sigma_c=2\cdot2^{-c/2}(1+o(1))$. For a function $f(t)$, $\int_{\mathbb R^{2c}}f\,dp=\int_0^\infty f(t)\,t^{c-1}dt/\Gamma(c)$. Since $t^ce^{-t}$ increases on $(0,c)$ and $t^ce^{-2t}$ on $(0,c/2)$, and $\beta<\frac12$,

$$
\|h\|_1\le\int_0^{\beta c}\frac{e^{-t}t^{c-1}}{\Gamma(c)}dt\le(\beta e^{1-\beta})^{c+o(c)},\qquad
 \|h\|_2^2\le\int_0^{\beta c}\frac{e^{-2t}t^{c-1}}{\Gamma(c)}dt\le(\beta e^{1-2\beta})^{c+o(c)} .
$$

Here $\beta e^{1-\beta}<1/\sqrt2$ because $\beta<1/e<\theta_*$, and $\beta e^{1-2\beta}<\frac12$ because the left side increases on $(0,\frac12)$ and equals $0.479$ at $1/e$. By $\|\hat h\|_\infty\le\|h\|_1$ and Plancherel, $\|\hat h\|_n^n\le\|h\|_1^{n-2}\|h\|_2^2=o(2^{-cn/2})$. Next, $0\le G-h\le G\,\mathbf 1[t\ge\alpha c]$ and $t^ce^{-nt}$ decreases for $t>c/n$, where $\alpha>\frac13\ge\frac1n$; so $\|G-h\|_n^n\le\int_{\alpha c}^\infty e^{-nt}t^{c-1}dt/\Gamma(c)\le(\alpha e^{1-n\alpha})^{c+o(c)}$, and

$$
2^{n/2}\,\alpha e^{1-n\alpha}=e\alpha\,(\sqrt2\,e^{-\alpha})^n\le e\alpha\,(\sqrt2\,e^{-\alpha})^3<1 ,
$$

since $\sqrt2e^{-\alpha}<1$ for $\alpha>\frac12\log2$ and $\alpha e^{-3\alpha}$ decreases for $\alpha>\frac13$, with the value $0.942$ of the left side at $n=3$, $\alpha=\frac12\log2$. ∎

The Siegel–Weil formula in the convergent range holds for Schwartz functions [KR88], and there the terms of the family (2) for the test function $\phi^{\otimes n}$ are the integrals $\int\phi^k\hat\phi^{\,n-k}$ over the diagonal, one for each of the $2^n$ choices of frames and $2^{n-1}$ choices of signs; we have not written out this identification. Granting it, Lemma 43 says that after removing $2S_\theta$ with a smooth cutoff the family contributes $o(\sigma_c^n)$ to every cumulant of order $n\ge3$.

What is missing for a proof is a bound on the terms outside the family for such test functions. For Gaussians every term is $H(L)^{-c}>0$; for $\psi$ the terms are oscillatory integrals. For $n=3,4$ the terms with $H^2\ge n^2+2$ are small enough that a bound uniform in $L$, losing only $e^{o(c)}$, would suffice ($10>2^3$, $17>2^4$). For $n\ge5$ Gaussian terms with $n^2<H^2<2^n$ are themselves larger than $\sigma_c^n$, so one must show Lagrangian by Lagrangian that the cutoff removes them.

The analogous question for random unimodular lattices in $\mathbb R^n$ is open as well: Strömbergsson and Södergren [SS19] prove a central limit theorem for the number of lattice points in a set of volume $f(n)$ when $f$ grows subexponentially, show that the $k$-th moment converges to the Gaussian value for $f(n)=O(e^{\epsilon n})$ below an explicit threshold $\epsilon<c_k$ and diverges above it, and leave open whether a limit distribution exists for more rapidly growing $f$.

If $Y_c$ did converge in law to a standard normal $G$, bounded continuous truncations would satisfy $\mathbb E\min(Y_c^4,R)\to\mathbb E\min(G^4,R)$ for every fixed $R$, and Theorem 3 would give

$$
\lim_{R\to\infty}\lim_{c\to\infty}\mathbb E[(Y_c^4-R)_+]=8,\qquad z_+=\max(z,0),
$$

so exactly eight units of fourth moment would escape into the tails. The conjecture says that they escape to the region of moduli space with a primary near $\Delta_4=c/(8\pi)$. By Theorem 38(c) at least eight units do sit there: $\liminf\mathbb E[Y_c^4\mathbf 1_{A_4}]\ge8$. Whether the limit is exactly $8$ is equivalent, given tightness of the fourth moment on the complement, to the Gaussian value $3$ on $A_4^c$.

## 14. Open issues

- Real orders below four. Theorem 39 gives $\mathbb E|Y_c|^q$ for $q>4$ and bounds for $q\le4$. The limit of $\mathbb E|Y_c|^q$ for $q<4$, and the tail $\Pr(Y_c\ge e^{xc})$ for $0<x\le\frac12\log2-a_0=0.028$, are not known; at $q=4$ the difference $D$ of Theorem 39 is no longer small.

- Prove or refute the conjecture. By Proposition 36 it suffices to treat $X_c-2S_\theta$ with a smooth cutoff supported in $t\le\theta c$, in the window $\frac12\log2<\theta<1/e$. A proof needs the Siegel–Weil formula for such test functions and a bound on the Lagrangians outside the family (2); see the end of Section 13.

- Away from the fixed point only the leading term is known (Proposition 35), and only on the diagonal $\Omega=iy\,I_n$.

- For nontrivial discriminant groups the Weil coefficients carry phases, so the terms are not positive and a subset of them does not bound the sum.

- The next heights. By Remark 10 the values $n^2+m^2$ occur. Since $H^2$ is a sum of two squares, $11$, $12$ and $14$ do not occur for any $n$. For $n=3$ the enumeration finds $256$ lattices at $H^2=13$, of which $64$ are those of Remark 10 with $m=\pm2$. A classification of all $L$ with $H^2<(1+\delta)n^2$ is not known to us. Among the lattices that are not product kernels, Theorem 17 and Corollary 29 give the first heights for $n\ge7$; what is not proved there is listed in the remark after Corollary 29: the second height with two or more relation classes (the enumeration finds $(2n-3)^2+4$ for $n\le7$), the smallest height with three or more classes, and the smallest height of a lattice in which no two tori are related (Theorem 27(b) gives $H\ge2n-2$).

- Identify the three-manifolds of the connected terms beyond the Seifert core, starting with the lattices of Theorem 12 with $g\ge2$ or some $|h_j|\ge2$ and the lattices of Theorem 14, and find the first such heights for $n\ge5$, and find the marked presentations of [KY26] that give the images of the core under $\langle S\rangle^n$.

- A state-level version of Theorem 4 would require control of the compression-body map and its framing.

**Note added.**
 A review of this manuscript by codex (OpenAI), asked to solve what is left open here, arrived on the day the first version was posted. It contains arguments for the following statements. Five of them have been checked line by line and are now Theorem 12 with Corollary 13, Theorem 14, Proposition 35, Theorem 38 and Lemma 43. The last one is recorded as a claim and not as a result of this paper.

- A normalization of the states of Theorem 4, and the leading coefficient for a nontrivial discriminant group $D$ of order $d$: summed over the family (2), the vacuum component would be $2^{2n-1}\bigl((1+d^{-1/2})^n+(d-1)d^{-n/2}\bigr)/(2^n\sqrt d)$ times $n^{-c}$. The algebra is correct (the vacuum row of the projection $\frac14\sum_{a=0}^3\rho(S)^a$ is $(\delta_{x,0}+d^{-1/2})/2$), but the vector-valued form of the average that it presupposes is not set up in this paper.

## Appendix A. Enumeration for $n\le4$

Independently of Section 3, all indecomposable primitive Lagrangians of small height were listed by computer: a reduced basis of $L$ consists of short isotropic vectors, none supported on a single torus, with product of squared norms at most $\gamma_n^nH^2$ (Hermite's constant). The script `enum_lagr.py` lists them (`python enum_lagr.py 2 13`, `python enum_lagr.py 3 14`, `python enum_lagr.py 4 17`; the attached `.out` and `.npy` files are its output), and `matroid_lemma_check.py` recomputes their minors.

| $n$ | range searched | indecomposable primitive Lagrangians ($H^2$: number) |
|---|---|---|
| 2 | $H^2\le13$ | $4$: 4,  $5$: 16,  $8$: 16,  $9$: 16,  $13$: 16 |
| 3 | $H^2\le14$ | $9$: 32,  $10$: 64,  $13$: 256 |
| 4 | $H^2\le17$ | $16$: 128,  $17$: 256 |

In every case with $H^2=n^2$ the matroid has $n^2$ bases and unit minors; in every case with $H^2=n^2+1$ it has $n^2+1$ bases, unit minors and exactly one transversal of rank one (`check_n2p1.py`), as in the proof of Theorem 2. Lemma 8 was also tested on $2052$ random connected matroids of rank at most $4$ on at most $8$ elements.

## Acknowledgments

The question, the lower bounds of Theorem 3 from the family (2), and Theorem 4 come from a conversation of T.H. with ChatGPT (OpenAI), whose note was the starting point of this paper. The classification (Theorems 1 and 2), Section 10 and the comparison with [KY26] were added afterwards. A review by codex (OpenAI) pointed out that $H^2$ is a sum of two squares and supplied the testable form of the conjecture at the end of Section 13; it also supplied the arguments behind Theorems 12, 14 and 38 and Proposition 35, which we checked and rewrote, and its further claims are listed in the Note added. Gemini (Google) refereed Sections 6 and 8, corrected the count of minimizers for $n=2$ there shortened the proof of Proposition 35, replaced an enumeration in the proof of Theorem 14 by the argument given there, and refereed Section 11. The Lean formalization of Section 9 beyond the finite computations was written by Claude Opus 5.6 in a separate session, which also found the simplifications (i)–(v) listed there; the authors checked the statements, the definitions and the axioms. Section 7 (Lemmas 31–34, the search programs and the induction) was found and written by Claude Opus 5.6 in another separate session, after the authors had found the two families of Proposition 15 and conjectured the value $\min(2n-3,n+3)$; Gemini and a further Claude session refereed it, and the authors then checked the proofs line by line and the search was rerun independently. Gemini (Google) and Claude (Anthropic) checked the proofs line by line and found the references for Lemma 8; the remaining errors are ours. The conjecture that the growth rate of the real moments is $\max\{0,\frac q2\log2-\log q\}$ for $q\ge2$, with the transition at $q=4$, was proposed in a note on the previous version that T.H. obtained from an AI assistant; Section 12 proves it. A separate Claude session refereed that section. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

- [MW20] A. Maloney and E. Witten, *Averaging over Narain moduli space*, JHEP 10 (2020) 187. [arXiv:2006.04855](https://arxiv.org/abs/2006.04855).

- [CM22] S. Collier and A. Maloney, *Wormholes and spectral statistics in the Narain ensemble*, JHEP 03 (2022) 004. [arXiv:2106.12760](https://arxiv.org/abs/2106.12760).

- [KY26] K. Kaneda and M. Yamazaki, *Summing over Seifert Manifolds in Narain Ensemble Averages* (2026). [arXiv:2611.02515v1](https://arxiv.org/abs/2611.02515v1).

- [FM12] B. Farb and D. Margalit, *A Primer on Mapping Class Groups*, Princeton Mathematical Series 49, Princeton University Press (2012).

- [Fe22] L. Ferroni, *On the Ehrhart polynomial of minimal matroids*, Discrete Comput. Geom. 68 (2022) 255–273. [arXiv:2003.02679](https://arxiv.org/abs/2003.02679).

- [SS19] A. Strömbergsson and A. Södergren, *On the generalized circle problem for a random lattice in large dimension*, Adv. Math. 345 (2019) 1042–1074. [arXiv:1611.06332](https://arxiv.org/abs/1611.06332).

- [KR88] S. S. Kudla and S. Rallis, *On the Weil–Siegel formula II: the isotropic convergent case*, J. Reine Angew. Math. 391 (1988) 65–84.

- [Ox11] J. Oxley, *Matroid Theory*, 2nd ed., Oxford Graduate Texts in Mathematics 21, Oxford University Press (2011).
