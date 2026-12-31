## 1. The question and the result

This paper closes a point that was left open in our paper *Non-Gaussian moments of the Narain ensemble at the square torus: the shortest connected terms for every number of boundaries* [N9] (ayumuRxiv:2612.00019v9). Remark 30(1) there records a value that an enumeration by computer found for $4\le n\le7$ boundaries and that was not proved. We prove it for every $n\ge4$, count the lattices that attain it, and describe three-manifolds that realize them.

**What it says about the ensemble.** Average the theory of $c$ free compact bosons over the Narain moduli space with the normalized invariant measure, and let $X_c=\Theta_m(i)$ be the lattice theta function at the square torus $\tau=i$. By the Siegel–Weil formula [MW20, CM22, KY26] the $n$-th cumulant is, for integers $c>n+1$,

$$
\kappa_n(X_c)=\sum_{L\ {\rm indecomposable}}H(L)^{-c}.
\tag{1}
$$

The sum runs over the primitive Lagrangian sublattices $L$ of the first homology $V=\bigoplus_{j=1}^nU_j$ of $n$ boundary tori that do not split as a direct sum over two complementary sets of tori, and $H(L)$ is the Euclidean covolume of $L$, its *height*. Every $L$ is the boundary kernel $\ker[H_1(\partial M)\to H_1(M)]$ of some connected three-manifold $M$ with these $n$ boundary tori [N9, Theorem 4]. As $c$ grows, a term is the more important the smaller its height, so the list of the smallest heights, with multiplicities, is the large-$c$ expansion of the cumulant.

The largest terms are boundary kernels of $\Sigma_{0,n}\times S^1$, a sphere with $n$ holes times a circle. In such a kernel every two boundaries $i,k$ are *related*: $L\cap(U_i\oplus U_k)\ne0$, because the circle fibre at one boundary is homologous to the fibre at the other. We split (1) accordingly,

$$
\kappa_n(X_c)=\kappa_n^{\rm rel}(X_c)+\kappa_n^{\rm unrel}(X_c),
$$

where $\kappa_n^{\rm unrel}$ collects the $L$ with at least one pair of unrelated boundaries. Being related is an equivalence relation on the boundaries [N9, Lemma 16], so these are the $L$ with two or more relation classes, in the words of [N9, Remark 30(1)]. These $L$ are never boundary kernels of $\Sigma_{0,n}\times S^1$, whatever the markings. In [N9, Theorem 28] we found their smallest height, $2n-3$, and so the leading term of $\kappa_n^{\rm unrel}$. Here we find the next term.

**Theorem 1.**
Let $n\ge4$, and let $L$ be an indecomposable primitive Lagrangian on $n$ tori with an unrelated pair of tori. Suppose that $H(L)<2n-4+\sqrt2$.

- (a) There is an integer $B$ with

$$
H(L)^2=(2n-3)^2+4B^2 .
\tag{2}
$$

- (b) $L$ has exactly two relation classes, of sizes $2$ and $n-2$, and it is one of the lattices $L(A,B,C)$ of Section 2.

- (c) Every $B$ for which (2) is smaller than $(2n-4+\sqrt2)^2$ occurs. The number of lattices is $\binom n2\,2^{2n-1}$ for $B=0$ (for $n=4$ it is half of this, $384$), and $\binom n2\,2^{2n}$ for each value $B^2>0$ (the two signs of $B$ together).

The values $B=0,\pm1$ are always in the range, because $(2n-4+\sqrt2)^2-(2n-3)^2=2(\sqrt2-1)(2n-4)+1>4$ for $n\ge4$. The value $B=0$ is Theorem 28 of [N9]. So the second-smallest height is as follows.

**Corollary 2.**
For every $n\ge4$, the second-smallest value of $H(L)^2$ over the indecomposable primitive Lagrangians with an unrelated pair of tori is $(2n-3)^2+4$. It is attained by exactly $\binom n2\,2^{2n}$ lattices. Their column matroids are connected.

This is the statement of [N9, Remark 30(1)], together with the number.

**Corollary 3 (cumulants).**
Fix $n\ge4$ and let $c\to\infty$ through integers. Put $N_n=\binom n2\,2^{2n-1}$ for $n\ge5$ and $N_4=384$. Then

$$
\begin{aligned}
\kappa_n^{\rm unrel}(X_c)={}&N_n\,(2n-3)^{-c}+\binom n2\,2^{2n}\sum_{B}\bigl((2n-3)^2+4B^2\bigr)^{-c/2}\\
&+O_n\bigl((2n-4+\sqrt2)^{-c}\bigr),
\end{aligned}
\tag{3}
$$

where $B$ runs over the integers $B\ge1$ with $4B^2<2(\sqrt2-1)(2n-4)+1$.

The sum contains the term $B=1$ for every $n$, only this term for $n\le11$, and the term $B=2$ from $n=12$ on.

For $n=4,5,6$ we can say more, because there the lattices with an unrelated pair are among the first ones that are not boundary kernels of $\Sigma_{0,n}\times S^1$ at all. Let $\kappa_n^{\rm np}$ be the part of (1) from all $L$ that are not such kernels for any markings.

**Corollary 4 (the first terms beyond $\Sigma_{0,n}\times S^1$).**
As $c\to\infty$ through integers,

$$
\begin{aligned}
\kappa_4^{\rm np}(X_c)&=384\cdot5^{-c}+1536\cdot29^{-c/2}+O(32^{-c/2}),\\
\kappa_5^{\rm np}(X_c)&=5120\cdot7^{-c}+10240\cdot53^{-c/2}+O(58^{-c/2}),\\
\kappa_6^{\rm np}(X_c)&=43008\cdot9^{-c}+24576\cdot82^{-c/2}+86016\cdot85^{-c/2}+O(89^{-c/2}).
\end{aligned}
$$

For $n\ge7$ the first terms of $\kappa_n^{\rm np}$ come from lattices with all pairs related, and are given by [N9, Corollary 29].

These are corrections: the leading term of the whole cumulant is $2^{2n-1}n^{-c}$, and boundary kernels of $\Sigma_{0,n}\times S^1$ also occur at heights between $n$ and $2n-3$ and above. What (3) fixes is the part of the cumulant that comes from kernels with an unrelated pair. Its coefficients count different kernels $L$, with the boundaries labelled and their markings fixed. They do not count three-manifolds: Proposition 10 below gives one manifold for each kernel. In the standardized variable $Y_c=(X_c-\mathbb E X_c)/\sqrt{\operatorname{Var}X_c}$, with $\operatorname{Var}X_c\sim4\cdot2^{-c}$, the first two terms of (3) become $2^{-n}N_n\,(2^{n/2}/(2n-3))^c$ and $2^{-n}\binom n2 2^{2n}\,(2^{n/2}/\sqrt{(2n-3)^2+4})^c$ up to factors $1+o(1)$. Both tend to zero for $n=4,5,6$ and both grow for every $n\ge7$: at $n=7$ the bases are $\sqrt{128/121}$ and $\sqrt{128/125}$.

**The geometry.** In Section 5 we show that the lattices of Theorem 1 are boundary kernels of two pieces $\Sigma_{0,3}\times S^1$ and $\Sigma_{0,n-1}\times S^1$ glued along one torus so that the two circle fibres meet once on it. The integer $B$ is a twist of the gluing. The first height has no twist and the second one has one unit of it. This gives explicit three-manifolds for these terms; [N9, Section 14] asks for such manifolds for the connected terms beyond the Seifert core.

**What we use.** The proof rests on statements of [N9], collected in Section 2, and uses no computer. An enumeration for $n=4,5$ by a separate program is a check (Section 6).

## 2. Notation, facts from [N9], and the lattices $L(A,B,C)$

$U_j=\mathbb Ze_j\oplus\mathbb Zf_j$ with $\langle e_j,f_j\rangle=1$; the pairing on $V=\bigoplus_jU_j$ is the orthogonal sum. For a set $a$ of tori, $V_a=\bigoplus_{j\in a}U_j$, $\pi_a$ is the projection to $V_a$, $N_a=L\cap V_a$ and $\nu_a$ is the covolume of $N_a$. "Indecomposable" and "related" are as in Section 1. A lattice in $V$ is *primitive* if it contains every integral vector of its rational span. We use the following.

- **(F1)** If $L$ is indecomposable, no nonzero vector of $L$ lies in a single torus, and being related is an equivalence relation [N9, Lemmas 16, 20]. Its classes are the *relation classes*.

- **(F2)** [N9, Lemma 23] Let $a$ be a relation class with $s\ge2$ tori, not all of them. There are primitive $v_j\in U_j$ ($j\in a$), unique up to sign, and a primitive $h\in\mathbb Z^a$ with all $h_j\neq0$ such that $N_a=\{\sum_{j\in a}y_jv_j:\ h\cdot y=0\}$. Let $u_j\in U_j\otimes\mathbb Q$ be orthogonal to $v_j$ with $\langle u_j,v_j\rangle=1$. Then for $l\in L$

$$
\pi_al=\sum_{j\in a}(g_a h_ju_j+\beta_jv_j),\qquad g_a=g_a(l)\in\mathbb Z,\quad \beta_j\in\mathbb Q .
\tag{4}
$$

With $x_j=|v_j|$, $X_a=\prod_{j\in a}x_j$ and $S_a=\sum_{j\in a}h_j^2/x_j^2$ we have $\nu_a^2=X_a^2S_a\ge s$ and $X_aS_a\ge s$.

- **(F3)** [N9, Lemma 21] Let $a$ be as in (F2) and let $b$ be its complement. Then $N_a\oplus N_b$ is saturated in $L$ and $Q=L/(N_a\oplus N_b)\simeq\mathbb Z^2$. There are planes $\Pi_a,\Pi_b$ and injective homomorphisms $p_a:Q\to\Pi_a$, $p_b:Q\to\Pi_b$; if $Z_a,Z_b$ are the $2\times2$ matrices whose rows are the images of a basis of $Q$, then $|\det Z_a|=|\det Z_b|=:d$ is a positive integer and

$$
H(L)^2=\nu_a^2\nu_b^2\,\det(Z_aZ_a^t+Z_bZ_b^t)\ \ge\ 4d^2\nu_a^2\nu_b^2 .
\tag{5}
$$

In a suitable orthonormal basis of $\Pi_a$, $p_a$ sends the class of $l$ to $\bigl(g_a\sqrt{S_a},\ (h\cdot\beta)/\sqrt{S_a}\bigr)$ in the notation (4). The same holds for $b$ if $b$ is also a relation class with at least two tori.

- **(F4)** [N9, Theorem 25 and its proof] Let $L$ have exactly two relation classes $a,b$, with $s$ and $t$ tori. Then $s,t\ge2$ and $H(L)\ge st+1$. Put $Y=X_aX_b$ and $\Theta=S_aS_b$. The homomorphism $(g_a,g_b):Q\to\mathbb Z^2$ is injective; let $G$ be its determinant. Then $H^2\ge Y^2(2d^2\Theta+G^2\Theta^2)$. If $d=1$ and $\Theta\ge1$, then $H\ge Y\Theta+Y$.

- **(F5)** [N9, Lemma 26 and Theorem 27] Let $L$ have at least three relation classes. If all of them are single tori, then $H(L)\ge2(n-1)$. If $a$ is a class with $s\ge2$ tori and $b$ is its complement, with $m=n-s$ tori, then $m\ge3$ and $\nu_b^2\ge2m-2$. Moreover $Q$ has a basis for which $g_a(w_1)=0$ and $g_a(w_2)=\gamma\ge1$, and for this basis $z_1=p_b(w_1)$ satisfies $\nu_b|z_1|\ge m$.

- **(F6)** [N9, Proposition 24(a)] If the column matroid of an indecomposable $L$ is not connected, then $H(L)$ is an integer.

The last inequality of (F5) is in the proof of [N9, Theorem 27(a)]. Let $l_0\in L$ represent $w_1$, and let $L_b'$ be the primitive closure of $N_b+\mathbb Z\,\pi_bl_0$ in $V_b$. It is a primitive Lagrangian of $V_b$, and it is shown there that $\nu_b|z_1|\ge H(L_b')\ge m$.

**The lattices.** Take

- a partition of the tori into two sets $a,b$ with $s,t\ge2$ elements;
- for each $j$ a frame $(u_j,v_j)\in\{(e_j,f_j),\,(f_j,-e_j)\}$, so that $\langle u_j,v_j\rangle=1$;
- signs $h_j=\pm1$;
- integers $A,B$ and a sign $C=\pm1$.

Let $L(A,B,C)$ (the other data being understood) be the set of all

$$
l=\sum_{j\in a}(g_ah_ju_j+\beta_jv_j)+\sum_{j\in b}(g_bh_ju_j+\beta_jv_j),\qquad g_a,g_b,\beta_j\in\mathbb Z,
$$

$$
\text{with}\qquad
\begin{pmatrix}k_a\\k_b\end{pmatrix}=\begin{pmatrix}A&C\\C&B\end{pmatrix}\begin{pmatrix}g_a\\g_b\end{pmatrix},
\qquad k_a=\sum_{j\in a}h_j\beta_j,\quad k_b=\sum_{j\in b}h_j\beta_j .
\tag{6}
$$

**Proposition 5.**

- (a) $L(A,B,C)$ is an indecomposable primitive Lagrangian. Its relation classes are $a$ and $b$.

- (b) Its height is given by

$$
H^2=(st+1)^2+(tA)^2+(sB)^2+(AB-1)^2-1 .
\tag{7}
$$

- (c) Two choices of data give the same lattice if and only if they differ by a combination of the following changes: $h|_a\mapsto-h|_a$ together with $C\mapsto-C$; $h|_b\mapsto-h|_b$ together with $C\mapsto-C$; the exchange $(a,A)\leftrightarrow(b,B)$.

*Proof.*
(a) The conditions that define $L=L(A,B,C)$ are rational linear conditions on an integral vector (the $u_j$-coefficients are proportional to $h$ on $a$ and on $b$, and (6)), so $L$ consists of all integral points of a rational subspace: it is primitive. Since the $h_j$ are $\pm1$, for every $(g_a,g_b)\in\mathbb Z^2$ there are $\beta_j\in\mathbb Z$ with (6). The vectors with $g_a=g_b=0$ form $\{\sum_ay_jv_j:h\cdot y=0\}\oplus\{\sum_by_jv_j:h\cdot y=0\}$, of rank $(s-1)+(t-1)$. So $L$ has rank $n$. For $l,l'\in L$

$$
\langle l,l'\rangle=g_ak_a'-k_ag_a'+g_bk_b'-k_bg_b' ,
\tag{8}
$$

because $\langle u_j,v_j\rangle=1$; by the symmetry of the matrix in (6) this is zero. So $L$ is a primitive Lagrangian.

For $j,k\in a$ the vector $h_kv_j-h_jv_k$ lies in $L$, so the tori of $a$ are related to each other. The same holds for $b$. Now let $l\in L$ be supported on two tori $i\in a$, $k\in b$. Both classes have a further torus, where $l$ has no $u$-component, so $g_a=g_b=0$ and $k_a=k_b=0$. As $k_a=h_i\beta_i$ and $k_b=h_k\beta_k$, $l=0$. So $i$ and $k$ are not related, and $L$ has no nonzero vector in a single torus (such a torus belongs to a pair $i,k$ of this kind). If $L$ were split across a set $Z$ of tori, a nonzero vector of $L$ supported on two tori $j\in Z$, $k\notin Z$ would be the sum of two vectors of $L$ in single tori, so no torus of $Z$ would be related to one outside $Z$, and $Z$ would be $a$ or $b$. But a vector of $L\cap V_a$ has $g_b=0$ and $k_b=0$, hence $Cg_a=0$ and $g_a=0$, so $L\cap V_a$ has rank $s-1$. In the same way $L\cap V_b$ has rank $t-1$, and the ranks do not add up to $n$. So $L$ is indecomposable.

(b) By (a), (F2) and (F3) apply to $a$ and to $b$. The vectors $v_j$ and the signs $h_j$ are those of (F2), because $N_a=\{\sum_ay_jv_j:h\cdot y=0\}$; all $x_j=1$, $S_a=s=\nu_a^2$, $S_b=t=\nu_b^2$. Take the basis of $Q$ with $(g_a,g_b)=(1,0),(0,1)$. Then by (6)

$$
(Z_a\ Z_b)=\begin{pmatrix}
\sqrt s&A/\sqrt s&0&C/\sqrt t\\
0&C/\sqrt s&\sqrt t&B/\sqrt t
\end{pmatrix}.
\tag{9}
$$

By (5) and the Cauchy–Binet formula $H^2$ is $st$ times the sum of the squares of the six $2\times2$ minors. These are $C,\ \sqrt{st},\ B\sqrt{s/t},\ A\sqrt{t/s},\ (AB-C^2)/\sqrt{st},\ -C$. Hence

$$
H^2=2stC^2+(st)^2+(sB)^2+(tA)^2+(AB-C^2)^2,
$$

and $C^2=1$ gives (7).

(c) $L$ determines its relation classes, and by (F2) the line of each $v_j$, hence the frame, since each of the two frames has a different line; it determines $h|_a$ and $h|_b$ up to a sign each. Once these signs are chosen, $L$ determines $g_a,g_b,k_a,k_b$ on $L$ and so the matrix in (6). Changing the sign of $h|_a$ changes the signs of $g_a$ and $k_a$, which leaves $A$ and $B$ and changes $C$ to $-C$; the same holds for $b$. ∎

**The number of lattices.** For fixed $a,b$ we can normalize $h$ to be $+1$ at the smallest label of $a$ and at the smallest label of $b$. Then by (c) the $2^n$ frames, the $2^{n-2}$ remaining signs and the matrices in (6) give different lattices. If $s\ne t$ the partition can be written with $|a|=s$ in one way only; if $s=t$ we count unordered partitions and let the class with the torus $1$ be $a$.

## 3. Two relation classes

Put $K=2n-4\ge4$ and $R=K+\sqrt2$, so that Theorem 1 concerns the $L$ with $H(L)<R$.

**Proposition 6.**
Let $n\ge4$ and let $L$ be an indecomposable primitive Lagrangian with exactly two relation classes and $H(L)<R$. Then $L=L(A,B,C)$ for some data as in Section 2, with classes of sizes $s=2$ and $t=n-2$.

*Proof.*
Let $s,t$ be the sizes of the classes $a,b$. By (F4) $st+1\le H<K+2$, so $st\le K$ ($st$ is an integer). But $st-K=st-2(s+t)+4=(s-2)(t-2)\ge0$. So $st=K$ and one class, say $a$, has two tori.

*$d=|G|=1$.* We have $Y\Theta\ge st=K$ and $Y^2\Theta=\nu_a^2\nu_b^2\ge st=K$ by (F2), and $G\ne0$. If $d\ge2$, (F4) gives $H^2\ge(Y\Theta)^2+8Y^2\Theta\ge K^2+8K$. If $|G|\ge2$, it gives $H^2\ge4(Y\Theta)^2+2Y^2\Theta\ge4K^2+2K$. Both exceed $R^2=K^2+2\sqrt2K+2$ for $K\ge4$.

*All $x_j=1$ and all $|h_j|=1$.* If $\Theta<1$, then (5) gives $H\ge2\nu_a\nu_b=2Y\sqrt\Theta>2Y\Theta\ge2K>R$. So $\Theta\ge1$ and by (F4) $H\ge Y\Theta+Y\ge K+Y$. Now $Y^2=\prod_jx_j^2$ is a positive integer, and $Y^2\ge2$ would give $H\ge R$. So $Y=1$ and all $x_j=1$. Then $\Theta=\bigl(\sum_ah_j^2\bigr)\bigl(\sum_bh_j^2\bigr)$ is an integer with $K\le\Theta\le H-1<K+1$. So $\Theta=K=st$; since the two factors are at least $s$ and $t$, all $|h_j|=1$.

*The matrix.* Since $x_j=1$, $v_j$ is $\pm e_j$ or $\pm f_j$. Changing signs of $v_j$ together with $u_j$ and $h_j$, we may assume that $(u_j,v_j)$ is one of the two frames of Section 2. The $u_j$ are integral, so the $\beta_j$ in (4) are integers, and so are $k_a=\sum_ah_j\beta_j$ and $k_b=\sum_bh_j\beta_j$. The four numbers $g_a,g_b,k_a,k_b$ depend only on the class of $l$ in $Q$: on $N_a$ we have $g_a=0$, $k_a=h\cdot y=0$ and $\pi_b=0$, and the same with $a$ and $b$ exchanged. Since $|G|=1$, $(g_a,g_b)$ is an isomorphism $Q\to\mathbb Z^2$, so

$$
\begin{pmatrix}k_a\\k_b\end{pmatrix}=\begin{pmatrix}A&C\\C'&B\end{pmatrix}\begin{pmatrix}g_a\\g_b\end{pmatrix}
$$

with integers $A,B,C,C'$. Apply (8), which holds for $L$ by the same computation, to two vectors with $(g_a,g_b)=(1,0)$ and $(0,1)$: isotropy gives $C-C'=0$. By (F3) the matrix $Z_a$ in this basis is the left half of (9), so $d=|\det Z_a|=|C|$ and $C=\pm1$.

So $L$ is contained in the lattice $L(A,B,C)$ with these data. Both are primitive of rank $n$, so they are equal. ∎

**Proposition 7.**
Let $L=L(A,B,C)$ with $|a|=2$, $|b|=n-2$ and $H(L)<R$. If $n\ge5$, then $A=0$ and $H^2=(2n-3)^2+4B^2$. If $n=4$, then $AB=0$ and $(A,B)\in\{(0,0),(0,\pm1),(\pm1,0)\}$, with $H^2=25$ or $29$.

*Proof.*
With $s=2$, $t=n-2$, $K=2t$, (7) reads $H^2-(2n-3)^2=t^2A^2+4B^2+(AB-1)^2-1=:\Delta$, and $H<R$ means $\Delta<R^2-(K+1)^2=4(\sqrt2-1)t+1$. If $A\ne0$ and $B\neq0$, then $\Delta\ge t^2+3$. If $A\ne0$ and $B=0$, then $\Delta\ge t^2$. For $t\ge3$ we have $t^2>4(\sqrt2-1)t+1$, since $4(\sqrt2-1)<1.66$ and $t^2-1.66\,t-1\ge9-4.98-1>0$ at $t=3$ and increases. So $A=0$ and $\Delta=4B^2$. For $t=2$ the bound is $\Delta<4.32$. So $AB=0$ (otherwise $\Delta\ge7$), and $\Delta=4(A^2+B^2)$ leaves the pairs listed. ∎

## 4. Three or more relation classes, and the end of the proof

The bound of [N9, Theorem 27(a)] for a lattice with a class of $s\ge2$ tori and at least three classes is $H^2\ge s^2m^2+4s(m-1)$, $m=n-s$. At $n=5$ it gives $52$, which is not enough: we need $H^2\ge R^2$, and $R^2=54.9\ldots$ here. The proof in [N9] drops two of the six minors. Keeping them gives a stronger bound.

**Proposition 8.**
Let $L$ be an indecomposable primitive Lagrangian with at least three relation classes, one of which has $s\ge2$ tori, and let $m=n-s$. Then $m\ge3$ and

$$
H(L)\ \ge\ sm+2-\frac2m .
\tag{10}
$$

*Proof.*
Let $a$ be the class with $s$ tori and use the basis of $Q$ of (F5). Let $q_{ij}$ be the minor of the $2\times4$ matrix $(Z_a\ Z_b)$ on the columns $i<j$, with the first two columns in the basis of $\Pi_a$ of (F3). Put $P=\nu_a^2\nu_b^2$ and

$$
D=Pd^2=Pq_{12}^2=Pq_{34}^2,\qquad U=P(q_{13}^2+q_{14}^2),\qquad W=P(q_{23}^2+q_{24}^2).
$$

By (5) and the Cauchy–Binet formula $H^2=2D+U+W$. By (F2) and (F5), $D\ge\nu_a^2\nu_b^2\ge s(2m-2)$. The first column of $(Z_a\ Z_b)$ is $(0,\gamma\sqrt{S_a})^t$, so $q_{13}^2+q_{14}^2=\gamma^2S_a|z_1|^2$ and, with $\nu_a^2S_a=(X_aS_a)^2\ge s^2$,

$$
U=(X_aS_a)^2\gamma^2\,\nu_b^2|z_1|^2\ \ge\ s^2m^2 .
$$

The minors of a $2\times4$ matrix satisfy the Plücker relation $q_{12}q_{34}=q_{13}q_{24}-q_{14}q_{23}$. By the Cauchy–Schwarz inequality

$$
UW\ \ge\ P^2(q_{13}q_{24}-q_{14}q_{23})^2=P^2q_{12}^2q_{34}^2=D^2 .
$$

So $H^2\ge U+2D+D^2/U=(\sqrt U+D/\sqrt U)^2$. Put $D_0=2s(m-1)$. Then $H\ge\sqrt U+D_0/\sqrt U$, and $x+D_0/x$ increases for $x^2\ge D_0$. Since $\sqrt U\ge sm$ and $s^2m^2\ge D_0$, we get $H\ge sm+D_0/(sm)$, which is (10). ∎

**Proposition 9.**
Let $n\ge4$ and let $L$ be an indecomposable primitive Lagrangian with at least three relation classes. Then $H(L)\ge R$.

*Proof.*
If all classes are single tori, $H\ge2(n-1)=K+2>R$ by (F5). Otherwise there is a class with $s\ge2$ tori, $m=n-s\ge3$, and $sm-K=(s-2)(m-2)$. If $m\ge4$, (10) gives $H\ge K+\frac32>R$. If $m=3$ and $s\ge3$, it gives $H\ge K+1+\frac43>R$. There remains $n=5$, $(s,m)=(2,3)$, where (10) gives $H\ge6+\frac43$, that is $H^2\ge53.7\ldots$, and $R^2=(6+\sqrt2)^2=54.9\ldots$. So $H<R$ would imply $H^2=54$. But $H(L)=|\det(iC_0+D_0)|$ for the integer matrix $(C_0\ D_0)$ of a basis of $L$ [N9, (1)], so $H^2$ is a sum of two squares of integers, and $54=2\cdot3^3$ is not. ∎

*Proof of Theorem 1.*
By Proposition 9 $L$ has exactly two relation classes. By Propositions 6 and 7 it is one of the lattices $L(A,B,C)$ and its height has the form (2) (for $n=4$ and $(A,B)=(\pm1,0)$ exchange $a$ and $b$). This proves (a) and (b). Conversely by Proposition 5 the lattice $L(0,B,C)$ with $|a|=2$ has the height (2) for every $B$.

For the number let $n\ge5$. There are $\binom n2$ choices of $a$, and by the end of Section 2 each of them gives $2^n\cdot2^{n-2}$ choices of frames and normalized signs, times the number of matrices: $C=\pm1$ and one value $B=0$, or two values $\pm|B|$. This gives $\binom n2 2^{2n-1}$ and $\binom n2 2^{2n}$. For $n=4$ there are $3$ unordered partitions, and $a$ is the class of the torus $1$. There are $2$ matrices with $H^2=25$ and $8$ with $H^2=29$, so the numbers are $3\cdot16\cdot4\cdot2=384$ and $3\cdot16\cdot4\cdot8=1536=\binom42 2^8$. ∎

*Proof of Corollary 2.*
Only the matroid is left. For $B=\pm1$ we have $K+1<H<R<K+2$, so $H$ is not an integer, and the matroid is connected by (F6). ∎

*Proof of Corollary 3.*
By Theorem 1 the terms of $\kappa_n^{\rm unrel}$ with $H<R$ are those written in (3). The series (1) converges for the integer $c_0=n+2$, so the other terms contribute at most $R^{-(c-c_0)}\sum_LH(L)^{-c_0}=O_n(R^{-c})$ for $c\ge c_0$. The term $B=2$ is present when $16<2(\sqrt2-1)(2n-4)+1$, that is for $n\ge12$. ∎

*Proof of Corollary 4.*
A lattice with an unrelated pair is not a boundary kernel of $\Sigma_{0,n}\times S^1$. The other lattices counted by $\kappa_n^{\rm np}$ have all pairs related. By [N9, Theorem 17] those with $H^2<\min(2(n+1)^2,(n+6)^2)$ have $H^2=(n+3)^2+k^2$ with $k\in\mathbb Z$, and there are $n2^{2n-1}$ of them for $k=0$ and $n2^{2n}$ for each $k^2>0$. For $n=4$ and $n=5$ they start at $49$ and $64$. For $n=6$ they have the values $81,82,85,90,\dots$ below $98$, with $12288$, $24576$, $24576,\dots$ lattices; Theorem 1 adds $30720$ at $81$ and $61440$ at $85$. By Theorem 1 every other lattice with an unrelated pair has $H^2\ge R^2=29.3\ldots,\ 54.9\ldots,\ 88.6\ldots$ for $n=4,5,6$. As $H^2$ is a sum of two squares (see the proof of Proposition 9), the next possible values are $32$, $58$ and $89$. The error terms follow as in Corollary 3. ∎

## 5. Three-manifolds for these terms

Let $L=L(A,B,C)$ with any sizes $s,t\ge2$. Take two pieces

$$
P_a=\Sigma_{0,s+1}\times S^1,\qquad P_b=\Sigma_{0,t+1}\times S^1 .
$$

Mark the boundary tori of $P_a$ other than one, $T_a$, by the tori of $a$, so that $h_ju_j$ is the class $\sigma_j$ of the $j$-th boundary circle of the surface and $h_jv_j$ is the class $\varphi_a$ of the circle fibre. This is compatible with the pairing because $\langle h_ju_j,h_jv_j\rangle=1$. On $T_a$ the boundary circle has the class $\sigma_a^0=-\sum_{j\in a}\sigma_j$ in $H_1(P_a)$. Do the same for $b$. Glue $T_b$ to $T_a$ by

$$
\varphi_b=C\,(\sigma_a^0-A\varphi_a),\qquad
\sigma_b^0=C\varphi_a+B\varphi_b .
\tag{11}
$$

**Proposition 10.**
The map (11) is an isomorphism $H_1(T_b;\mathbb Z)\to H_1(T_a;\mathbb Z)$ that reverses the pairing. So $M=P_a\cup P_b$ is a connected oriented three-manifold with $n$ marked boundary tori. Its boundary kernel $\ker[H_1(\partial M;\mathbb Z)\to H_1(M;\mathbb Z)]$ is $L(A,B,C)$, and $H_1(M;\mathbb Z)\simeq\mathbb Z^n$.

*Proof.*
With $\langle\sigma_a^0,\varphi_a\rangle=1$ on $T_a$, (11) gives $\langle\sigma_b^0,\varphi_b\rangle_{T_a}=\langle C\varphi_a,\,C\sigma_a^0\rangle=-1$. So the map is unimodular and reverses the pairing, and it is induced by an orientation-reversing homeomorphism of tori.

$H_1(P_a)$ is free on the $\sigma_j$ ($j\in a$) and $\varphi_a$, and $H_1(P_b)$ is free on the $\sigma_j$ ($j\in b$) and $\varphi_b$. The gluing torus is connected, so by Mayer–Vietoris $H_1(M)$ is the quotient of $H_1(P_a)\oplus H_1(P_b)\simeq\mathbb Z^{n+2}$ by the two relations (11). Since $C=\pm1$, they are equivalent to

$$
\rho_a:=\sum_{j\in a}\sigma_j+A\varphi_a+C\varphi_b=0,\qquad
\rho_b:=\sum_{j\in b}\sigma_j+C\varphi_a+B\varphi_b=0 .
$$

These two vectors are part of a basis of $\mathbb Z^{n+2}$ (replace one $\sigma_j$, $j\in a$, and one $\sigma_j$, $j\in b$), so $H_1(M)\simeq\mathbb Z^n$. A boundary class $\sum_j(p_ju_j+\beta_jv_j)$ has the image $\sum_jh_jp_j\sigma_j+k_a\varphi_a+k_b\varphi_b$, with $k_a,k_b$ as in (6). It vanishes in $H_1(M)$ if and only if this image is $g_a\rho_a+g_b\rho_b$ with integers $g_a,g_b$. That is, $p_j=g_ah_j$ on $a$, $p_j=g_bh_j$ on $b$, $k_a=Ag_a+Cg_b$ and $k_b=Cg_a+Bg_b$. This is the definition of $L(A,B,C)$. ∎

On the gluing torus $\langle\varphi_a,\varphi_b\rangle=-C=\pm1$: the fibres of the two pieces meet once. This is why a boundary of $P_a$ and a boundary of $P_b$ are unrelated, while two boundaries of the same piece share a fibre. The integers $A$ and $B$ change the gluing by twists along the fibres $\varphi_a$ and $\varphi_b$. Start from the untwisted gluing $(A,B)=(0,0)$. By (7), going to $B=\pm1$, a twist along the fibre of the piece with $t$ free boundaries, raises $H^2$ by $s^2$; going to $A=\pm1$, a twist along the fibre of the other piece, raises it by $t^2$. For $s=2$, $t=n-2\ge3$ the cheaper one is the twist along the fibre of $\Sigma_{0,n-1}\times S^1$, which costs $4$. This is the second height. For $n=4$ the two pieces are alike and both twists cost $4$. For comparison, the Euler number $\chi$ of the Seifert core of [KY26] gives $H^2=n^2+\chi^2$ [N9, Section 5].

The kernel does not determine the manifold. Proposition 10 gives one manifold for each lattice. It does not say that this manifold is a saddle of a gravitational path integral, nor that the ensemble average prefers it to others with the same kernel.

## 6. Check by enumeration

The proof does not depend on this section. By [N9, Lemma 31] every indecomposable primitive Lagrangian is, after an exchange of frames, the primitive lattice of the row space of $(I\ \,T/k)$ with an integer $k\ge1$ and a symmetric integer matrix $T$ of a finite list for each bound on $H^2$. A program written separately from those of [N9] lists all labelled $T$ with no reduction by symmetry. It discards the $T$ whose graph is not connected (by the same lemma these are the decomposable lattices) and those with a single relation class. A script then applies all $2^n$ exchanges of frames, and compares lattices by their reduced row echelon forms. Another script builds the lattices $L(A,B,C)$ from the definition (6). The programs, their outputs and the commands that reproduce the table are in the files attached to this version (`skill.md`, steps 3–5).

| $n$ | range | lattices with an unrelated pair, by enumeration | Theorem 1 |
|---|---|---|---|
| 4 | $H^2\le29$ | $384$ at $25$, $1536$ at $29$ | $384$, $1536$ |
| 5 | $H^2\le53$ | $5120$ at $49$, $10240$ at $53$ | $5120$, $10240$ |

In both cases the two sets of lattices are the same, not only their numbers, and no lattice in the range has three or more classes. For $n=6$ the script lists $30720$ and $61440$ different lattices of the family at $H^2=81$ and $85$. For $4\le n\le8$ and $200$ random choices of the data for each $n$, with $|A|,|B|\le4$ and all sizes $s,t\geq2$, formula (7) agrees with the Gram determinant of an explicit basis. For $n=6,7$ the values $85$ and $125$ were found in the enumeration of [N9, Section 7.5], whose list of $H^2$ for two classes begins $81,85,97$ at $n=6$ and $121,125,137$ at $n=7$. The third value is $(2n-3)^2+16$ in both cases, the value of (2) at $B=\pm2$. For these $n$ it lies above $R^2$, so Theorem 1 does not cover it.

## 7. Remarks

1. *The range.* We do not claim that $R=2n-4+\sqrt2$ is the largest bound for which Theorem 1 holds.

2. *Three or more classes.* The bound (10) improves [N9, Theorem 27(a)]: when some class has two or more tori, it gives $H^2\ge54$ for $n=5$ and $H^2\ge91$ for $n=6$, and so $H^2\ge58$ and $H^2\ge97$, because $H^2$ is a sum of two squares. The enumeration of [N9] finds $64$ and $121$ as the smallest values, so (10) is not sharp either, and Remark 30(2) of [N9] stays open.

3. *Other moduli.* Everything here is at $\tau=i$. For other $\tau$ the heights change with the metric on each $U_j$, and the order of the terms can change.

## Acknowledgments

The proof that the second height is $(2n-3)^2+4$ for every $n\ge4$, the height identity (7), the construction of the lattices and their number were found by codex (OpenAI, gpt-6.2-astra), which we had asked to solve Remark 30(1) of [N9]. A separate session of Claude Opus 5.6 checked that proof line by line and wrote the enumeration of Section 6. The bound (10), which replaces a separate treatment of $n=5$ in codex's proof, the extension from the second height to the range of Theorem 1, and Section 5 were added while writing this paper, by Claude Opus 5.6 as well. The remaining errors are ours. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

- [N9] A. Nakanogoya and T. Hirata, *Non-Gaussian moments of the Narain ensemble at the square torus: the shortest connected terms for every number of boundaries*, [ayumuRxiv:2612.00019v9](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00019v9/) (2026).

- [MW20] A. Maloney and E. Witten, *Averaging over Narain moduli space*, JHEP 10 (2020) 187. [arXiv:2006.04855](https://arxiv.org/abs/2006.04855).

- [CM22] S. Collier and A. Maloney, *Wormholes and spectral statistics in the Narain ensemble*, JHEP 03 (2022) 004. [arXiv:2106.12760](https://arxiv.org/abs/2106.12760).

- [KY26] K. Kaneda and M. Yamazaki, *Summing over Seifert Manifolds in Narain Ensemble Averages* (2026). [arXiv:2611.02515v1](https://arxiv.org/abs/2611.02515v1).
