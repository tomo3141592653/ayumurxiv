## 1. Introduction

### 1.1 The question and the earlier result

Let $m$ be a point drawn from the normalized invariant measure on the Narain moduli space $O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c))$, let $\Gamma_m$ be the corresponding even unimodular lattice of signature $(c,c)$, and put

$$
t_p=\pi(p_L^2+p_R^2),\qquad \Theta_m(iy)=\sum_{p\in\Gamma_m}e^{-yt_p},\qquad X_c=\Theta_m(i),\qquad \sigma_c^2=\operatorname{Var}X_c,\qquad Y_c=\frac{X_c-\mathbb EX_c}{\sigma_c}.
$$

So $X_c$ is the torus partition function of $c$ free bosons at $\tau=i$ without its oscillator factor. The average over the Narain moduli space has been proposed as the boundary dual of a $U(1)$ gravity in three dimensions [MW, AJCHT], and in that picture the joint cumulant of $n$ partition functions is the contribution of connected geometries (wormholes) with $n$ boundaries [MW, CM]. The cumulants of $Y_c$ of order $n\ge5$ tend to infinity as $c\to\infty$ [NH1]. A heuristic argument there attributes this to rare backgrounds with an unusually light state, and it is conjectured that $Y_c$ nevertheless converges in distribution to a standard Gaussian. The window sum below keeps only the typical states, those with $t_p$ near $c/2$; that its cumulants vanish says that the fluctuations of the typical part of the spectrum are Gaussian as far as $n$ boundaries can see. In [NH2] we replaced $X_c$ by a *window sum* $\hat W$, which keeps only the lattice vectors with $t_p$ close to $c/2$, and showed for one choice of the window that $Y_c-\hat Y_c\to0$ in $L^2$ and that the cumulants of $\hat W$ of orders three to six are exponentially smaller than $\sigma_c^n$. This gave the Gaussian values for the moments of order at most five of every subsequential limit $Z$ of $Y_c$, and $9\le\mathbb EZ^6\le15$.

The present paper extends this to orders seven and eight. The order is the number of tori in the Siegel–Weil formula, and each order has two parts: lattices of large height, which are handled by one inequality, and finitely many lattices of small height, each of which is checked by computer. In [NH2] the bound $Q$ on the heights that have to be listed grows like $\bigl(2(1+s)/(1+2s)^{1/2}\bigr)^n$ [NH2, Proposition 4.3]; for order eight with the window $s=3.99$ that order eight needs it is about $15\,000$, far out of reach. The main new tool brings it down to $Q=2^n$, the smallest value for which a bound that uses only $\operatorname{Re}y_j\ge1$ and $P_L(y')\ge H(L)^2$ can work.

### 1.2 Results

We use the window of [NH2]. Fix $s>0$ and $0<\varepsilon<\frac12$ and put

$$
\alpha=\tfrac12-\varepsilon,\quad \beta=\tfrac12+\varepsilon,\quad y^*=1+s,\quad k_-=\lceil\alpha sc\rceil,\quad k_+=\lceil\beta sc\rceil,
$$

$$
\hat\omega(t)=\Pr\big(k_-\le N_{st}<k_+\big),\qquad \hat W=\sum_{p\in\Gamma_m}e^{-t_p}\,\hat\omega(t_p),\qquad \hat Y_c=\frac{\hat W-\mathbb E\hat W}{\sigma_c},
$$

where $N_\lambda$ is a Poisson variable with mean $\lambda$. The function $\hat\omega$ is a smoothed indicator function of $\alpha c\le t\le\beta c$, and $e^{-t}\hat\omega(t)=\sum_{N=k_-}^{k_+-1}\frac{s^N}{N!}t^Ne^{-y^*t}$.

**Theorem 1.**
Let $s=399/100$ and $\varepsilon=1/1000$. There is a constant $\delta>0$ such that, as $c\to\infty$ through the integers,

$$
\operatorname{Var}(X_c-\hat W)=O(e^{-\delta c}\,2^{-c}),\qquad \kappa_n(\hat W)=O(e^{-\delta c}\,\sigma_c^n)\quad(n=3,4,\dots,8).
$$

Hence $Y_c-\hat Y_c\to0$ in $L^2$, and $\mathbb E\hat Y_c^m\to\mathbb EN(0,1)^m$ for $m\le8$.

The proof is computer-assisted: for each order a list of lattices of height $H(L)^2\le2^n$ is enumerated, and an inequality is checked for each of them with exact rational arithmetic and interval arithmetic. For $n=8$ the list has 113 classes and 25 984 cases with different polynomials. As in [NH2] the theorem is purely asymptotic; the rate $\delta$ that this proof can guarantee is set by the certificates for the variance (Section 6.4), $\delta<1.56\cdot10^{-6}$. This is not an upper bound for the true rate of decay.

**Corollary 2.**
Every limit in distribution $Z$ of a subsequence of $Y_c$ satisfies

$$
\mathbb EZ^m=\mathbb EN(0,1)^m\quad(m\le7),\qquad\text{that is }\ 0,1,0,3,0,15,0,\qquad\text{and}\qquad 81\le\mathbb EZ^8\le105 .
$$

The bound $105$ is the value for $N(0,1)$. The bound $81$ is the smallest eighth moment of any law with the moments above, and among such laws it is attained only by the one that puts mass $\frac{3-\sqrt6}{12}$ at each of the two points $\pm\sqrt{3+\sqrt6}$ and mass $\frac{3+\sqrt6}{12}$ at each of the two points $\pm\sqrt{3-\sqrt6}$ (the four-point Gauss–Hermite rule).

In [NH2] the sixth moment was known only to lie between 9 and 15. The corollary fixes it, and it shows again that the moments alone do not determine the limit: the four-point law in the corollary is not Gaussian, but it has all the moments that the corollary allows.

### 1.3 What is new

1. **A determinant inequality (Theorem 3.1).** For Hermitian $H,B$,
$$|\det(H+iI+B)|\,|\det(H+iI-B)|\ \ge\ |\det(H+iI)|^2\det(I+B^2/4)^{-1/2}.$$
The proof is a few lines. For the polynomials $P_L$ of the Siegel–Weil formula it says that giving each variable $y_j$ an imaginary part $\sigma_j$ costs at most a factor $(1+\sigma_j^2/(4y_j^2))^{-1/2}$ (Corollary 3.2). We did not find the inequality in the literature.

2. **A rectangular contour (Proposition 4.1).** In [NH2] each term $J_L$ is a Cauchy integral over a product of circles. We replace the circles by a rectangle whose left side lies on $\operatorname{Re}y=1$. On that side the kernel of the window decays like $(1+\sigma^2/s^2)^{-\alpha sc/2}$ and the polynomial loses at most $(1+\sigma^2/4)^{-c/4}$ by Corollary 3.2. For $1/(1-2\varepsilon)<s\le4(1-2\varepsilon)$ the first beats the second everywhere, and *all* lattices with $H(L)^2>2^n$ are disposed of at once, for every $n$. No table and no interval arithmetic enter this part.

3. **Two further lower bounds for the finite verification.** Already at order seven the bounds of [NH2] (the tangent-plane bound and the estimate by imaginary parts) fail for some lattices of small height. Lemma 5.1 treats polynomials of sum type with a constant term, and Lemma 5.2 bounds $|P_L(y)|$ from below by the part of $|f_L(x+iy)|^2$ that does not depend on the real translation $x$. At order eight about half of the cases are not certified by the tangent-plane bound and Lemma 5.1 at the fixed points of the first pass; all of them are certified by Lemma 5.2.

4. **An independent recount of the lists.** The enumeration of [NH2] (with an additional pruning, Section 6.1) is checked against a separately designed count of labelled matrices, for every pair $(H^2,k)$.

5. **A limit of the method at order twelve (Proposition 8.1).** For every non-negative window that is bounded below near $c/2$, the term of the sum-zero lattice is exponentially larger than $\sigma_c^n$ when $n\ge12$. This replaces the heuristic of [NH2, Section 7] by a proof. It concerns one term and does not exclude cancellation with other terms.

We first carried out order seven with $s=5/2$ along the lines of [NH2], with radii chosen separately on boxes of the tangent-plane exponents. That approach needs a list up to $H^2\le543$ at order seven and cannot reach order eight; Section 8.2 explains why. The rectangle makes it unnecessary, and we do not use it in the proofs here.

### 1.4 Related work

The Narain average was introduced in [MW] and [AJCHT]; its higher moments are sums over Lagrangian sublattices [CM], and the sum over indecomposable Lagrangians gives the joint cumulant [KY, Section 5.1]. For the literature on limit laws of lattice point counts in high dimension we refer to [NH2, Section 1.4]. On Theorem 3.1: the step $|\det X|\ge1$ for $X+X^*=2I$ is the special case $\operatorname{Re}X=I$ of the Ostrowski–Taussky inequality $|\det A|\ge\det\operatorname{Re}A$ [HJ, p. 510]. Fischer-type bounds for accretive matrices [Li1, Li2] go in the other direction or need definite imaginary parts, and we did not find Theorem 3.1 or an equivalent form (Remark 3.3) in the literature on matrix inequalities, on the Siegel upper half-space or on stable polynomials. This is the outcome of a search and not a claim of priority.

## 2. Notation and the results of [NH2] that we use

We use the notation of [NH2] and recall what we need; proofs are in [NH2].

**Lagrangians.** Let $V=\bigoplus_{j=1}^n(\mathbb Ze_j\oplus\mathbb Zf_j)$ with $\langle e_j,f_j\rangle=1$. A primitive Lagrangian $L\subset V$ has a basis matrix $(C\ D)$, $n\times2n$, with $CD^t$ symmetric. Put

$$
f_L(z)=\det\big(D+C\operatorname{diag}(z)\big),\qquad H(L)=|f_L(i,\dots,i)|,\qquad P_L(y)=f_L(iy)f_L(-iy).
$$

$P_L$ is a polynomial with nonnegative integer coefficients and exponents in $\{0,1,2\}$ for each variable [NH2, Lemma 2.1(iii)], $P_L(1,\dots,1)=H(L)^2$, and for $y=y'+i\sigma$ with $y'_j>0$

$$
|P_L(y)|=|f_L(-\sigma+iy')|\,|f_L(\sigma+iy')|\ne0 .
\tag{2.1}
$$

Lemma 2.1 of [NH2] holds for every real $n\times2n$ matrix $(C\ D)$ of rank $n$ with $CD^t$ symmetric, and we use it in that generality. A *change of frame* $(e_j,f_j)\mapsto(f_j,-e_j)$ replaces the exponent $e$ of $y_j$ in every monomial of $P_L$ by $2-e$.

**Cumulants.** For $c>n+1$ the joint cumulant of $\Theta_m(iy_1),\dots,\Theta_m(iy_n)$ is $\sum_LP_L(y)^{-c/2}$ over the indecomposable primitive Lagrangians, for all $y$ with $\operatorname{Re}y_j>0$, and $\sum_L|P_L(y)|^{-c'/2}$ converges locally uniformly on $\{\operatorname{Re}y_j>0\}$ for every $c'>n+1$ [NH2, (2.4) and Lemma 2.2].

**Contour representation** [NH2, Lemma 3.1]. Let $q(y)=-s/(y-y^*)$ and

$$
\rho_\omega(y)=\sum_{N=k_-}^{k_+-1}\frac{(-s)^N}{(y-y^*)^{N+1}} .
$$

For $c>n+1$, $\kappa_n(\hat W)=\sum_LJ_L$ over the indecomposable primitive Lagrangians, with

$$
J_L=\frac1{(2\pi i)^n}\oint\!\cdots\!\oint\prod_{j=1}^n\rho_\omega(y_j)\,P_L(y)^{-c/2}\,dy_1\cdots dy_n ,
\tag{2.2}
$$

the integrals taken over circles $|y_j-y^*|=r_j$, $0<r_j<y^*$. For fixed $L$ the integrand is holomorphic in each $y_j$ on $\{\operatorname{Re}y_j>0\}\setminus\{y^*\}$ (the closed form of $\rho_\omega$ has a removable pole at $y=1$), so the radii may be chosen separately for each $L$. With $u_j=y^*-r_j$ and the convex function $w_s(u)$ of [NH2, (3.1)] ($w_s(u)=\beta s\log\frac s{1+s-u}$ for $u\ge1$, $\alpha s\log\frac s{1+s-u}$ for $u\le1$), on the product $T(r)$ of the circles

$$
|J_L|\le(2\varepsilon sc+1)^n\exp\Big\{c\sum_jw_s(u_j)\Big\}\Big(\min_{T(r)}|P_L|\Big)^{-c/2}.
\tag{2.3}
$$

**The variance** [NH2, Section 3]. $\operatorname{Var}(X_c-\hat W)$ is a sum over $n=2$ of terms of the same form with kernels $\rho_{\hat h}=(1-q^{k_-})/(y-1)$, used with $u\ge1$, and $\rho_{\hat k}=q^{k_+}/(y-1)$, which has a genuine pole at $y=1$ and is used with $s<r<y^*$; the weights are $\alpha s\log\frac sr$ and $\beta s\log\frac sr$ respectively [NH2, (3.4)].

**Two lower bounds on a product of circles.** The tangent-plane bound [NH2, Lemma 4.2]: for $v\in(0,\infty)^n$ and $a_j(v)=v_j\partial_jP_L(v)/(2P_L(v))$,

$$
|P_L(y)|\ge P_L(v)\prod_j\frac{\operatorname{Re}y_j}{v_j}\Big(\frac{|y_j|}{v_j}\Big)^{2a_j(v)-1},
$$

which with $v=u$ gives an explicit lower bound $P_L(u)\prod_jm(a_j(u),u_j)$ for $\min_{T(r)}|P_L|$ [NH2, (4.2)]. The estimate by imaginary parts [NH2, Lemma 5.1 and (5.3)] applies to polynomials that satisfy the identities (5.1) of [NH2].

**The lists** [NH2, Lemma 6.1]. After changes of frame, every primitive Lagrangian is the lattice of integral vectors in the row space of $(I\ \,T/k)$ with an integer $k\ge1$ and a symmetric integer matrix $T$; with $S=T/k$, the maximal minors of a basis are $\pm k\det S[I,J]$ ($|I|=|J|$), integers with greatest common divisor 1, $H(L)^2=k^2\sum_{I,J}\det(S[I,J])^2$, $|\det S[I,I]|\le1$ for all $I$, and $L$ is indecomposable if and only if the graph of the off-diagonal entries of $T$ is connected. A *class* is a pair $(k,T)$ up to simultaneous permutation, sign changes $T\mapsto\epsilon T\epsilon$ and $T\mapsto-T$; a *case* is a class together with a set $\varphi$ of tori on which the frame is changed.

## 3. A determinant inequality

**Theorem 3.1.**
Let $H$ and $B$ be Hermitian $n\times n$ matrices. Then

$$
|\det(H+iI+B)|\cdot|\det(H+iI-B)|\ \ge\ |\det(H+iI)|^2\,\det\big(I+\tfrac14B^2\big)^{-1/2}.
$$

*Proof.*
$H+iI$ is invertible because $H$ has real eigenvalues. Put $W=(H+iI)^{-1}$; then $W^*=(H-iI)^{-1}$ and

$$
W-W^*=W^*\big((H-iI)-(H+iI)\big)W=-2i\,W^*W .
\tag{3.1}
$$

Let $X=(I-BW^*)(I+\tfrac i2B)(I+WB)$. Expanding,

$$
X=I+WB-BW^*-BW^*WB+\tfrac i2\big(B+BWB-BW^*B-BW^*BWB\big).
$$

The terms $I$, $BW^*WB$ and $BW^*BWB$ are Hermitian, $(WB)^*=BW^*$, $B$ is Hermitian, and $(BWB)^*=BW^*B$. Hence

$$
X+X^*=2I-2BW^*WB+\tfrac i2\big(2BWB-2BW^*B\big)=2I-2BW^*WB+iB(W-W^*)B=2I
$$

by (3.1). So $X=I+iS$ with $S=(X-X^*)/(2i)$ Hermitian, and $|\det X|=\prod_k|1+i\lambda_k|\ge1$, where $\lambda_k\in\mathbb R$ are the eigenvalues of $S$. On the other hand $I+WB=W(H+iI+B)$, $I-BW^*=\big(W(H+iI-B)\big)^*$ and $(I+\frac i2B)^*(I+\frac i2B)=I+\frac14B^2$, so

$$
|\det X|=\frac{|\det(H+iI+B)|\,|\det(H+iI-B)|}{|\det(H+iI)|^2}\,\det\big(I+\tfrac14B^2\big)^{1/2}. \qquad\blacksquare
$$

**Corollary 3.2.**
Let $(C\ D)$ be a real $n\times2n$ matrix of rank $n$ with $CD^t$ symmetric, and let $y=y'+i\sigma$ with $y'\in(0,\infty)^n$, $\sigma\in\mathbb R^n$. Then

$$
|P_L(y)|\ \ge\ P_L(y')\prod_{j=1}^n\Big(1+\frac{\sigma_j^2}{4y_j'^2}\Big)^{-1/2}.
$$

If $y'_j\ge1$ for all $j$, then $|P_L(y)|\ge H(L)^2\prod_j(1+\sigma_j^2/4)^{-1/2}$.

*Proof.*
Let $Y=\operatorname{diag}(y')$ and $\Sigma=\operatorname{diag}(\sigma)$. Suppose first $\det C\ne0$. Then $H_0=C^{-1}D$ is real symmetric, because $C^{-1}(CD^t)C^{-t}=D^tC^{-t}=H_0^t$ and also $C^{-1}(DC^t)C^{-t}=H_0$. Since $Y$ and $\Sigma$ are diagonal,

$$
f_L(\pm\sigma+iy')=\det C\,\det(H_0\pm\Sigma+iY)=\det C\,\det Y\,\det\big(H\pm B+iI\big),\qquad H=Y^{-1/2}H_0Y^{-1/2},\ B=\Sigma Y^{-1}.
$$

By (2.1) and Theorem 3.1, $|P_L(y)|\ge|\det C|^2(\det Y)^2|\det(H+iI)|^2\prod_j(1+\sigma_j^2/(4y_j'^2))^{-1/2}$, and $|\det C\det Y\det(H+iI)|^2=|f_L(iy')|^2=P_L(y')$.

If $\det C=0$, replace $C$ by $C_t=C+tD$ with real $t$. Then $C_tD^t=CD^t+tDD^t$ is symmetric, $(C_t\ D)$ has rank $n$, and $\det(C+tD)$ is a polynomial in $t$ whose value at $t=-i$ is $(-i)^n\det(D+iC)=(-i)^nf_L(i,\dots,i)\ne0$ [NH2, Lemma 2.1(i)]. So $\det C_t\ne0$ for all small $t\ne0$, the inequality holds for $(C_t\ D)$, and both sides are continuous in $t$.

For the last statement, $P_L$ has nonnegative coefficients and nonnegative exponents, so $P_L(y')\ge P_L(1,\dots,1)=H(L)^2$, and $(1+\sigma_j^2/(4y_j'^2))\le1+\sigma_j^2/4$. $\blacksquare$

The tangent-plane bound of [NH2] contains, through its Lemma 4.1, the weaker factor $(1+\sigma_j^2/y_j'^2)^{-1/2}$. With that factor the argument of the next section would need $s\le2\alpha$ together with $\alpha s>\frac12$, which is impossible for $\alpha<\frac12$.

**Remark 3.3.**
(a) *Sharpness.* For $n=1$, $H=2$, $B=1$ both sides equal $2\sqrt5$, so the constant $\frac14$ cannot be improved, and by direct sums not for any $n$. This example is the lattice $f_L(z)=z+2$ at $y=1+i$.
(b) *Equivalent forms.* With $K=\begin{pmatrix}H&B\\B&H\end{pmatrix}$ one has $\det(K+iI)=\det(H+iI+B)\det(H+iI-B)$, and the theorem reads $\det(I+K^2)\det(I+\frac14B^2)\ge\det(I+H^2)^2$. With the Cayley transform $U=(H-iI)(H+iI)^{-1}$ and $C=B/2$ it reads $|\det(I+(C(I-U))^2)|\det(I+C^2)^{1/2}\ge1$ for every unitary $U$ and Hermitian $C$.
(c) The function $z\mapsto\log|\det(H+iI+zB)|$ is harmonic near the real axis; the theorem is a lower bound for its second difference at $-1,0,1$.

## 4. Large heights: a rectangular contour

**Proposition 4.1.**
Let $\frac1{1-2\varepsilon}<s\le4(1-2\varepsilon)$ and $n\ge1$. Then for every $\delta<\frac12\log(1+2^{-n})$, as $c\to\infty$,

$$
\sum_{H(L)^2>2^n}|J_L|=O\big(e^{-\delta c}\,2^{-nc/2}\big),
$$

the sum running over all primitive Lagrangians $L$ of $n$ tori with $H(L)^2>2^n$.

The two conditions on $s$ are $\alpha s>\frac12$ and $s\le8\alpha$.

*Proof.*
*The contour.* Let $R=1+2s$ and let $Y_0\ge s$ be so large that

$$
(s/Y_0)^{\alpha s}\,(1+Y_0^2/4)^{1/4}\le1 ;
\tag{4.1}
$$

such a $Y_0$ exists because $\alpha s>\frac12$, and it depends only on $s$ and $\varepsilon$. Let $\Gamma$ be the boundary of the rectangle $[1,R]\times[-Y_0,Y_0]$, oriented counterclockwise. It lies in $\{\operatorname{Re}y\ge1\}$, and it winds once around $y^*=1+s$, which lies in its interior. For fixed $L$ the integrand of (2.2) is holomorphic in each $y_j$ on $\{\operatorname{Re}y_j>0\}\setminus\{y^*\}$, and the circle $|y_j-y^*|=r_j$ and $\Gamma$ are homologous in this domain. By Cauchy's theorem, applied to one variable at a time with the others fixed on their contours,

$$
J_L=\frac1{(2\pi i)^n}\int_{\Gamma^n}\prod_{j=1}^n\rho_\omega(y_j)\,P_L(y)^{-c/2}\,dy_1\cdots dy_n .
\tag{4.2}
$$

The left side of $\Gamma$ passes through $y=1$, where the closed form $(q^{k_-}-q^{k_+})/(y-1)$ of $\rho_\omega$ has a removable singularity; $\rho_\omega$ itself is the finite sum above, holomorphic away from $y^*$.

*The kernel.* On $\Gamma$ we have $|y-y^*|\ge s$: on the left side $|y-y^*|^2=s^2+\sigma^2$, on the right side $|y-y^*|^2=s^2+\sigma^2$ as well (since $R-1-s=s$), and on the horizontal sides $|y-y^*|\ge Y_0\ge s$. So $|q(y)|\le1$ on $\Gamma$, the largest of the $k_+-k_-\le2\varepsilon sc+1$ terms of $\rho_\omega$ is the first one, and since $k_-\ge\alpha sc$,

$$
|\rho_\omega(y)|\le\frac{2\varepsilon sc+1}{s}\,|q(y)|^{\alpha sc}\qquad(y\in\Gamma).
\tag{4.3}
$$

*The pointwise estimate.* For $y=x+i\sigma\in\Gamma$ put $F(y)=|q(y)|^{\alpha s}(1+\sigma^2/4)^{1/4}$. We claim $F\le1$ on $\Gamma$. On the left side,

$$
\log F(1+i\sigma)=g(\sigma^2),\qquad g(t)=\tfrac14\log\big(1+\tfrac t4\big)-\tfrac{\alpha s}2\log\big(1+\tfrac t{s^2}\big),
$$

$$
g'(t)=\frac1{4(t+4)}-\frac{\alpha s}{2(t+s^2)}=\frac{(1-2\alpha s)\,t+s(s-8\alpha)}{4(t+4)(t+s^2)} .
$$

Both coefficients of the numerator are $\le0$ by the hypotheses, so $g$ is nonincreasing on $[0,\infty)$ and $g\le g(0)=0$. On the right side $|q|$ is the same as on the left side at the same $\sigma$, so $F\le1$ there too. On the horizontal sides $|q|\le s/Y_0$, and $F\le1$ by (4.1).

*The sum.* Let $H(L)^2>2^n$; since $H(L)^2$ is an integer, $H(L)^2\ge2^n+1$. By Corollary 3.2, for $y\in\Gamma^n$ (where $\operatorname{Re}y_j\ge1$),

$$
|P_L(y)|^{-(c-n-2)/2}\le(2^n+1)^{-(c-n-2)/2}\prod_j\big(1+\sigma_j^2/4\big)^{(c-n-2)/4}\le(2^n+1)^{-(c-n-2)/2}\prod_j\big(1+\sigma_j^2/4\big)^{c/4}.
$$

Write $|P_L|^{-c/2}=|P_L|^{-(c-n-2)/2}|P_L|^{-(n+2)/2}$. With (4.3) and $F\le1$, for $c>n+2$,

$$
\sum_{H(L)^2>2^n}|J_L|\le\Big(\frac{2\varepsilon sc+1}{2\pi s}\Big)^n(2^n+1)^{-(c-n-2)/2}\int_{\Gamma^n}\prod_jF(y_j)^c\sum_L|P_L(y)|^{-(n+2)/2}\,|dy_1|\cdots|dy_n| .
$$

The interchange of sum and integral is allowed because all terms are nonnegative. Since $n+2>n+1$ and $\Gamma^n$ is a compact subset of $\{\operatorname{Re}y_j>0\}$, the inner sum is bounded on $\Gamma^n$ [NH2, Lemma 2.2]. That lemma is stated for the sum in the cumulant formula, but its proof bounds the sum over all primitive Lagrangians by Siegel–Eisenstein series, so it applies to the sum here, which we take over all primitive $L$. With $F\le1$ the integral is bounded by a constant that does not depend on $c$. Hence the sum is $O(c^n(2^n+1)^{-c/2})=O(c^n(1+2^{-n})^{-c/2}2^{-nc/2})$. $\blacksquare$

**Remarks 4.2.**
(a) The proposition does not use indecomposability and holds for every set of Lagrangians of height above $2^n$.
(b) Assume $\alpha s>\frac12$, so that the rectangle exists. If $s>8\alpha$, $g$ has a positive maximum $M=g(t_*)$ at $t_*=s(s-8\alpha)/(2\alpha s-1)$, and the same proof disposes of the lattices with $H(L)^2>Q$, for an integer $Q$, whenever $(Q+1)e^{-2nM}>2^n$ (since $H(L)^2>Q$ means $H(L)^2\ge Q+1$). Section 8.1 gives the numbers.
(c) The rectangle is not used for the variance. The kernel $\rho_{\hat k}$ has a genuine pole at $y=1$, and the kernel $\rho_{\hat h}$ has no factor $|q|^{\alpha sc}$ that could compensate the loss of Corollary 3.2 along the left side. For $n=2$ we keep the circles of [NH2] (Section 6.4).
(d) For $s=5/2$ (the window of our first computation at order seven) the proposition gives $Q=2^n$ as well.

## 5. Two lower bounds for the finite verification

For lattices of small height we use, as in [NH2], products of circles with radii chosen for each case, and need lower bounds for $\min_{T(r)}|P_L|$. Besides the two bounds of [NH2] we use the following two.

**Lemma 5.1 (sum type with a constant).**
Let $\Phi\subset\{1,\dots,n\}$, $C\in\mathbb R$, $\nu_j\ge0$, and suppose

$$
f_L(z)=\pm\prod_{k\in\Phi}z_k\cdot\Big(C+\sum_{j\notin\Phi}\nu_jz_j-\sum_{j\in\Phi}\frac{\nu_j}{z_j}\Big).
$$

For $\operatorname{Re}y_j>0$ put $W(y)=\sum_{j\notin\Phi}\nu_jy_j+\sum_{j\in\Phi}\nu_j/y_j$. Then

$$
P_L(y)=\prod_{k\in\Phi}y_k^2\cdot\big(C^2+W(y)^2\big),\qquad |C^2+W^2|\ge2|C|\operatorname{Re}W,\qquad |C^2+W^2|\ge C^2+(\operatorname{Re}W)^2\ \text{ if }\operatorname{Re}W\ge|C| .
$$

*Proof.*
Substituting $z=\pm iy$ gives $f_L(iy)=\pm\prod_\Phi(iy_k)(C+iW)$ and $f_L(-iy)=\pm\prod_\Phi(-iy_k)(C-iW)$, whose product is the first formula. Write $W=A+iB$ with $A=\operatorname{Re}W\ge0$ and put $b=B^2$. Then

$$
|C+iW|^2|C-iW|^2=\big((C-B)^2+A^2\big)\big((C+B)^2+A^2\big)=(C^2-b)^2+2A^2(C^2+b)+A^4=:\theta(b).
$$

$\theta$ is a convex quadratic in $b\ge0$ with $\theta'(b)=2(b-C^2+A^2)$. If $A^2\ge C^2$ its minimum on $b\ge0$ is $\theta(0)=(C^2+A^2)^2$; otherwise it is $\theta(C^2-A^2)=4A^2C^2$. In both cases $\theta\ge4A^2C^2$, and in the first case $\theta\ge(C^2+A^2)^2$. $\blacksquare$

*On a product of circles.* On $T(r)$, $\operatorname{Re}y_j\ge u_j$ for $j\notin\Phi$, and for $j\in\Phi$, with $\rho_j=|y_j|\in[u_j,y^*+r_j]$, $\operatorname{Re}(1/y_j)=\frac1{2y^*}+\frac{y^{*2}-r_j^2}{2y^*}\rho_j^{-2}$. So $\operatorname{Re}W\ge A(x)=K_0+\sum_{j\in\Phi}b_je^{-2x_j}$ with $x_j=\log\rho_j$, $K_0=\sum_{j\notin\Phi}\nu_ju_j+\sum_{j\in\Phi}\nu_j/(2y^*)$ and $b_j=\nu_j(y^{*2}-r_j^2)/(2y^*)\ge0$, the quantities of [NH2, (5.3)]. Both lower bounds of the lemma increase with $\operatorname{Re}W$, so

$$
\tfrac12\log|P_L(y)|\ \ge\ h(x)=\sum_{j\in\Phi}x_j+\tfrac12\log\mu(A(x)),
$$

where $\mu(A)=C^2+A^2$ if $A(x)\ge|C|$ on the whole box $\log u_j\le x_j\le\log(y^*+r_j)$ (checked at the corner where $A$ is smallest) and $\mu(A)=2|C|A$ otherwise. In both cases $\mu(A(x))$ is a polynomial with nonnegative coefficients in the $e^{-2x_j}$, so $h$ is convex, and it is bounded below on the box by the minimum of its tangent plane at any point of the box, which is attained at a corner. For $C=0$ this is [NH2, (5.3)].

**Lemma 5.2 (the part that does not depend on translations).**
Let $L$ be a primitive Lagrangian.

- (i) For $x\in\mathbb R^n$ and $y\in(0,\infty)^n$, $|f_L(x+iy)|^2=\sum_{m\in\{0,1,2\}^n}q_m(x)\,y^m$ with polynomials $q_m\ge0$ on $\mathbb R^n$.
- (ii) Let $\mathcal R$ be the set of $m$ for which $q_m$ is constant and $P_L^{\mathrm{rig}}(y)=\sum_{m\in\mathcal R}q_my^m$. Then $|P_L(y)|\ge P_L^{\mathrm{rig}}(\operatorname{Re}y)$ for $\operatorname{Re}y_j>0$.
- (iii) On $T(r)$, $|P_L|\ge P_L^{\mathrm{rig}}(u)$.

*Proof.*
(i) With $X=\operatorname{diag}(x)$, $f_L(x+iy)=\det(D+CX+iC\operatorname{diag}(y))=f_{L_x}(iy)$, where $L_x$ is spanned by the rows of the real matrix $(C\ \,D+CX)$; it has rank $n$ and $C(D+CX)^t=CD^t+CXC^t$ is symmetric. By [NH2, Lemma 2.1(iii)], $|f_{L_x}(iy)|^2=\sum_B\Delta_B(L_x)^2\prod_jy_j^{1+\chi_j(B)}$, where each minor $\Delta_B(L_x)$ is a polynomial in $x$. Collecting the $B$ with the same exponent vector gives $q_m(x)\ge0$; the $q_m$ are uniquely determined as the coefficients of a polynomial in $y$.

(ii) Write $y=y'+i\sigma$. By (2.1), (i) and the Cauchy–Schwarz inequality,

$$
|P_L(y)|=\Big(\sum_mq_m(-\sigma)y'^m\Big)^{1/2}\Big(\sum_mq_m(\sigma)y'^m\Big)^{1/2}\ge\sum_m\big(q_m(-\sigma)q_m(\sigma)\big)^{1/2}y'^m\ge\sum_{m\in\mathcal R}q_my'^m .
$$

(iii) On $T(r)$, $\operatorname{Re}y_j\ge u_j$, and $P_L^{\mathrm{rig}}$ is increasing in each variable. $\blacksquare$

*Computing $q_m$.* Let $g_S=\partial^Sf_L$ for $S\subset\{1,\dots,n\}$, so that $f_L(x+iy)=\sum_S(iy)^Sg_S(x)$. With $M_2=\{j:m_j=2\}$ and $M_1=\{j:m_j=1\}$,

$$
q_m(x)=\sum_{A\subset M_1}i^{2|A|-|M_1|}\,g_{M_2\cup A}(x)\,g_{M_2\cup(M_1\setminus A)}(x).
$$

Each $q_m$ has degree at most two in each $x_j$, so it is constant if and only if it takes the same value at the $3^n$ points of $\{-1,0,1\}^n$. The program evaluates this with integers.

*Examples.* For $f=z_1+z_2$, $P^{\mathrm{rig}}=(y_1+y_2)^2=P_L$. For $f=\kappa+\sum_jz_j$ the constant $\kappa^2$ is lost, and Lemma 5.1 is better. For $f=(z_7-1)(z_1+\dots+z_6)-1$, a lattice with $H^2=85$ that defeats both bounds of [NH2] at order seven, $P_L(1,\dots,1)=85$ and $P^{\mathrm{rig}}(1,\dots,1)=48$.

## 6. The finite verification

### 6.1 The lists

For $n\le6$ we use the lists of [NH2], which reach $H^2\le20,52,140,244$ for $n=3,4,5,6$. These contain all classes with $H^2\le2^n$. For $n=2$ we list the classes with $H^2\le11$ (Section 6.4). For $n=7$ and $n=8$ we list $H^2\le128$ and $H^2\le256$ with the program `full_enum2.cpp` (for $n=7$ we restrict the list for $H^2\le543$ of our first computation; a direct run with cap 128 gives the same 30 classes). It is the program `full_enum.cpp` of [NH2] with two changes, both of which only discard partial matrices that cannot be completed:

- (a) when a row is added to an $m\times m$ block $B$, the budget left is $\mathrm{cap}-k^2\sum_{I,J\subset B}\det(S[I,J])^2$ (a partial sum of $H^2$) instead of $\mathrm{cap}-k^2-\|T_B\|^2$;
- (b) while the entries $T_{mj}$ of a new row $m$ are chosen for $j=0,1,\dots$, the program computes for each $a<m$ and each pair of columns $i<j<m$ the number $d=(T_{ai}T_{mj}-T_{aj}T_{mi})/k=k\det S[\{a,m\},\{i,j\}]$. It discards the partial matrix if $d$ is not an integer, and subtracts $2d^2$ from the budget. The restriction $j<m$ matters: for $j=m$ the minor $S[\{a,m\},\{i,m\}]$ is, by the symmetry of $S$, the transpose of the minor $S[\{i,m\},\{a,m\}]$ of another pair, and the factor 2 would count it twice; the program treats the diagonal entry $T_{mm}$ in a separate branch that only checks $d^2\le$ budget. The pairs $(\{a,m\},\{i,j\})$ and their transposes are different from each other, from the pairs inside $B$ and from the $1\times1$ minors, so the subtracted amounts are parts of the sum defining $H^2$.

On the lists of [NH2] for $n=5,6$ and for $n=7$ up to $H^2\le250$, `full_enum2` gives exactly the classes of `full_enum`.

*An independent count.* The program `lcount.cpp` was written from Lemma 6.1 without consulting the code of the enumerations. It counts *labelled* pairs $(k,T)$, without reduction by permutations, that satisfy

1. $\nu(T/k)=k$, where $\nu$ is the order of the subgroup of $(\mathbb Z/k)^n$ generated by the rows of $T$, computed from the Smith normal form of $T$ as $\prod_ik/\gcd(k,d_i)$; this is equivalent to the condition in Lemma 6.1(a) that the numbers $k\det S[I,J]$ are integers with greatest common divisor 1 (see below);
2. $|\det T[I,I]|\le k^{|I|}$ for all $I$;
3. $k^2\det(I+S^2)\le\mathrm{cap}$, which is $H^2\le\mathrm{cap}$ by the Cauchy–Binet formula $\det(I+SS^t)=\sum_{I,J}\det(S[I,J])^2$;
4. every row $m\ge1$ has a nonzero entry $T_{mj}$ with $j<m$ (a *connected order*; such $T$ have connected graphs).

Signs are normalized by requiring the first nonzero entry left of the diagonal in each row to be positive; with a connected order this picks exactly one matrix from each orbit of $T\mapsto\epsilon T\epsilon$, and each orbit has $2^{n-1}$ elements. Partial matrices are pruned by the exact value $k^2\det(I+S_B^2)$ for each completed leading block and by the $1\times1$ and $2\times2$ minors inside a row. *Why condition 1 is the right one.* The row space of $(I\ \,S)$ meets $\mathbb Z^{2n}$ in $\{(x,xS):x\in\Lambda\}$ with $\Lambda=\{x\in\mathbb Z^n:xT\equiv0\bmod k\}$, so a basis matrix $(C\ D)$ of this lattice has $|\det C|=[\mathbb Z^n:\Lambda]=\nu$, and its maximal minors are $\pm\nu\det S[I,J]$, integers with greatest common divisor 1 because the lattice is saturated. If the numbers $k\det S[I,J]$ are also integers with greatest common divisor 1, then $k/\nu$ times a primitive integer vector is a primitive integer vector, so $\nu=k$; conversely, if $\nu=k$ they are the minors of the lattice. The formula $\prod_ik/\gcd(k,d_i)$ holds for any diagonalisation of $T$ by unimodular matrices.

*What the two programs share.* `lcount` uses the normal form of Lemma 6.1, a connected order of the rows and the $2\times2$ integrality test inside a row, as `full_enum2` does. It differs in everything else: it counts labelled matrices, normalizes signs differently, tests primitivity by the Smith normal form instead of the greatest common divisor of all minors, and computes the pruning quantity as the exact block value $k^2\det(I+S_B^2)$. By the Cauchy–Binet formula this is the same quantity as the sum of squares of the minors that `full_enum2` accumulates, so the pruning condition is the same in both programs; what differs is how it is computed, and how primitivity is tested. A version of `lcount` without the budget part of the $2\times2$ pruning gives the same counts for $n=6,7,8$ (a check made by the referee of this manuscript).

A separate script `orbits.py` computes, for every class of a list, the number of labelled matrices in its orbit under permutations, signs and $T\mapsto-T$ that have a connected order. It finds the stabilizer by running over all $n!$ permutations, and counts the permutations after which the order is connected. The two counts agree for every pair $(H^2,k)$:

| $n$ | cap | labelled matrices with a connected order | classes | time of `lcount` |
|---|---|---|---|---|
| 3 | 20 | 248 | 14 | 0.0 s |
| 4 | 52 | 6 704 | 66 | 0.0 s |
| 5 | 140 | 293 536 | 421 | 2 s |
| 6 | 244 | 3 304 192 | 948 | 8 s |
| 7 | 128 | 23 808 | 30 | 0.4 s |
| 7 | 543 | 96 291 456 | 4 513 | 25 min |
| 8 | 256 | 578 048 | 113 | 22 s |

The row $n=7$, cap $543$, checks the list used in our first computation at order seven (Section 8.2); it is not needed for Theorem 1. Without the connected order, `lcount` also reproduces the totals of [NH2] for $n=5$ ($651\,168$) and $n=6$ ($11\,105\,280$) labelled matrices.

### 6.2 The certificates

For $n\ge3$ and every case with $H(L)^2\le2^n$ we look for a point $u\in(0,y^*)^n$, a multiple of $10^{-3}$, and a lower bound $b$ for $\min_{T(r)}|P_L|$, $r_j=y^*-u_j$, of one of four types:

- **N**: the tangent-plane bound [NH2, (4.2)];
- **S**: the estimate by imaginary parts [NH2, (5.3)];
- **C**: Lemma 5.1;
- **R**: Lemma 5.2(iii), $b=P_L^{\mathrm{rig}}(u)$,

such that the *margin*

$$
\sum_jw_s(u_j)-\tfrac12\log b+\tfrac n2\log2
\tag{6.1}
$$

is negative. A margin $-\mu<0$ gives $|J_L|=O(c^ne^{-\mu c}2^{-nc/2})$ by (2.3). The point is found by floating-point search, which is not part of the proof. At the point found, $P_L(u)$, the exponents $a_j(u)$, the tangent points, the integers of Lemmas 5.1 and 5.2 and the coefficients are computed exactly in $\mathbb Q$, and the finitely many logarithms in interval arithmetic with 30 digits (mpmath). The upper end of the interval for (6.1) is compared with zero. A final program `verify_certs.py` visits every case of the list, recomputes its polynomial, checks that each distinct $P_L$ has a certificate, and evaluates each certificate again without any search.

### 6.3 The result for $s=399/100$, $\varepsilon=1/1000$

The columns N, C, S, R count the distinct $P_L$ by the type of the certificate that was found; the second pass tries type R first, so R counts cases first certified by Lemma 5.2, not cases where the other bounds fail. The last column is the largest of the certified margins, rounded toward zero.

| $n$ | $Q=2^n$ | classes | distinct $P_L$ | N | C | S | R | failures | largest margin |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 8 | 0 | 0 | | | | | 0 | – |
| 4 | 16 | 1 | 16 | 11 | 5 | 0 | 0 | 0 | $-0.0386$ |
| 5 | 32 | 4 | 96 | 28 | 68 | 0 | 0 | 0 | $-0.00644$ |
| 6 | 64 | 10 | 576 | 162 | 318 | 0 | 96 | 0 | $-0.0185$ |
| 7 | 128 | 30 | 3 520 | 908 | 1 542 | 0 | 1 070 | 0 | $-0.00276$ |
| 8 | 256 | 113 | 25 984 | 6 509 | 7 218 | 0 | 12 257 | 0 | $-0.00476$ |

At order eight the case with the largest margin is the sum-zero lattice itself, certified by the tangent-plane bound at $u_1=\dots=u_8=1.519$. The sum-zero lattice of order $n$ ($f_L=\pm\sum_j\prod_{k\ne j}z_k$, $H^2=n^2$) has at $u_1=\dots=u_n=u$ the margin $\frac n2\log2-\log n-\max_{u>1}[(n-1)\log u-nw_s(u)]$ [NH2, Section 7]. This margin is an upper bound for the exponent of $|J_L|$ obtained with equal radii, not the exponent itself. For $n=8$ it is negative exactly when $s>3.8758$ (for $\varepsilon=10^{-3}$), and $-0.00477$ at $s=3.99$. The window is chosen between this threshold and the bound $8\alpha=3.992$ of Proposition 4.1.

### 6.4 The variance

For $n=2$ the large heights are treated as in [NH2, Section 6.3]: with $u_j=1$ for the piece $\hat h$ and $u_j=0.999$ for $\hat k$, the weights are $\le0$, and the tangent-plane bound [NH2, (4.2)] at $v=u$, with $P_L(u)\ge0.999^4H(L)^2$ (degree at most two in each variable, nonnegative coefficients) and $m(a_j,u_j)\ge(1-r_j^2/y^{*2})^{1/2}$ [NH2, (4.1)], gives

$$
\min_{T(r)}|P_L|\ \ge\ 0.999^4\Big(1-\frac{3.991^2}{4.99^2}\Big)H(L)^2\ >\ 4\qquad\text{if }H(L)^2\ge12 .
$$

The list for $H^2\le11$ has five classes ($H^2=4,5,5,8,9$; there are none with $H^2=10,11$), confirmed by `lcount`. For each of the $5\times4$ cases and each of the four combinations of pieces, `recheck_n2.py` of [NH2] finds a point with negative margin. The largest margin is $-1.560\cdot10^{-6}$, at the lattices with $H^2=4$, in agreement with the value $-\frac{2s}{1+s}\varepsilon^2=-1.599\cdot10^{-6}$ of the second-order computation of [NH2, Section 6.4].

## 7. Proofs of Theorem 1 and Corollary 2

*Proof of Theorem 1.*
For $3\le n\le8$, $\kappa_n(\hat W)=\sum_LJ_L$ over the indecomposable primitive Lagrangians of $n$ tori (Section 2). Those with $H(L)^2>2^n$ contribute $O(e^{-\delta c}2^{-nc/2})$ by Proposition 4.1, since $1/(1-2\varepsilon)=500/499\approx1.002<3.99\le3.992=4(1-2\varepsilon)$. The others are, up to a permutation of the variables, the finitely many cases of the lists (Lemma 6.1 and Section 6.1), and each has $|J_L|=O(e^{-\delta c}2^{-nc/2})$ by its certificate (Section 6.3). The same argument with the pieces of Section 2 and the estimate of Section 6.4 gives $\operatorname{Var}(X_c-\hat W)=O(e^{-\delta c}2^{-c})$. Since $\sigma_c^2=4\cdot2^{-c}(1+o(1))$ [NH2, Section 6.3], $\sigma_c^n\sim2^n2^{-nc/2}$, which gives the two estimates. Then $Y_c-\hat Y_c\to0$ in $L^2$, $\operatorname{Var}\hat Y_c\to1$, and the moments of $\hat Y_c$ of order $m\le8$, which are polynomials in its cumulants of orders $2,\dots,m$, tend to the Gaussian ones. $\blacksquare$

*Proof of Corollary 2.*
Let $Y_c\Rightarrow Z$ along a subsequence. Since $Y_c-\hat Y_c\to0$ in probability, $\hat Y_c\Rightarrow Z$ along it. By Theorem 1, $\sup_{c\ge c_0}\mathbb E\hat Y_c^8<\infty$ for some $c_0$, so $|\hat Y_c|^p$ is uniformly integrable for $p<8$, and $\mathbb E\hat Y_c^m\to\mathbb EZ^m$ for $m\le7$. Fatou's lemma gives $\mathbb EZ^8\le\liminf\mathbb E\hat Y_c^8=105$. For the lower bound let $p(z)=z^4-6z^2+3$, the fourth Hermite polynomial. Then $p(z)^2=z^8-12z^6+42z^4-36z^2+9$, and with the moments already found,

$$
0\le\mathbb Ep(Z)^2=\mathbb EZ^8-180+126-36+9=\mathbb EZ^8-81 .
$$

Equality holds if and only if $Z$ is supported on the four zeros $\pm\sqrt{3\pm\sqrt6}$ of $p$, and then the weights are determined by $\mathbb EZ^0=1$, $\mathbb EZ=\mathbb EZ^3=0$, $\mathbb EZ^2=1$: they are the weights of the four-point Gauss–Hermite rule, $\frac{3-\sqrt6}{12}$ at each of $\pm\sqrt{3+\sqrt6}$ and $\frac{3+\sqrt6}{12}$ at each of $\pm\sqrt{3-\sqrt6}$, which integrates all polynomials of degree at most seven exactly against $N(0,1)$. $\blacksquare$

## 8. Discussion

### 8.1 The choice of $s$, order nine, and a limit at order twelve

The window must satisfy two conditions that pull in opposite directions. The certificate for the sum-zero lattice needs $s$ large: at order $n$ its term is the integral of a nonnegative function, and the window has to be sharp enough for the bound (6.1) with equal radii to be negative. Proposition 4.1 needs $s\le8\alpha\approx4$, because on the left side of the rectangle the decay $(1+\sigma^2/s^2)^{-\alpha sc/2}$ of the kernel must beat the loss $(1+\sigma^2/4)^{-c/4}$, and near $\sigma=0$ this compares $\alpha/(2s)$ with $\frac1{16}$. At order eight the two conditions leave the interval $3.876<s\le3.992$; the lower end is where the equal-radii bound for the sum-zero lattice becomes negative, not a proven threshold for the term itself.

At order nine the equal-radii bound (6.1) for the sum-zero lattice is negative only for $s>6.51$. There $M>0$ in Remark 4.2(b), and the bound on the heights becomes $Q=2^9e^{18M}\approx861$ at the threshold (about 890 at a two percent larger $s$). That is still far below the bound of [NH2, Proposition 4.3], which is about $2.7\cdot10^5$ at the same $s$. At order ten the corresponding threshold of the same bound is $s\approx12.1$ with $Q\approx1.0\cdot10^4$, and at order eleven $s\approx32$ with $Q\approx1.7\cdot10^6$. The loss on the left side comes from the quadratic term at $\sigma=0$, and Theorem 3.1 is sharp. We do not know how to remove this loss for the window used here; a different window or a contour adapted to each lattice might help, but we have not pursued either.

For non-negative windows there is a limit at order twelve, which we can prove. The argument was found by agy (see the acknowledgments); we have checked it line by line.

**Proposition 8.1.** Let $n\ge12$, and let $\omega_c\ge0$ be windows for which there are $\eta_0,\gamma>0$ with $\omega_c(t)\ge\gamma$ for $|t-c/2|\le\eta_0c$ and all large $c$, and for which $e^{-t}\omega_c(t)=\frac1{2\pi i}\oint\rho_{\omega_c}(y)e^{-yt}dy$ with a kernel as in Section 2. Let $L_{\rm sz}$ be the sum-zero lattice of order $n$, $P_{L_{\rm sz}}(y)=\prod_jy_j^2\,(\sum_jy_j^{-1})^2$. Then
$$
\liminf_{c\to\infty}\frac1c\log\bigl(2^{nc/2}J_{L_{\rm sz}}\bigr)\ \ge\ \Delta_n=\frac{n-2}2+(n-2)\log n-(n-1)\log(n-1)-\frac{n-2}2\log2 ,
$$
and $\Delta_n\ge\Delta_{12}=0.00648\ldots>0$ for $n\ge12$. So $J_{L_{\rm sz}}/\sigma_c^n\to\infty$ exponentially. The window $\hat\omega$ satisfies the hypotheses for every $s>0$ and $0<\varepsilon<\frac12$, with $\eta_0=\varepsilon/2$ and $\gamma=\frac12$.

*Proof.* Let $Q(y)=\mathrm{diag}(y_1,\dots,y_{n-1})+y_n\mathbf 1\mathbf 1^{t}$, an $(n-1)\times(n-1)$ matrix. By the matrix determinant lemma $\det Q(y)=\prod_jy_j\sum_jy_j^{-1}$, so $P_{L_{\rm sz}}=(\det Q)^2$. For $p_1,\dots,p_{n-1}\in\mathbb R^{2c}$ put $p_n=-(p_1+\dots+p_{n-1})$ and $T_j=\pi|p_j|^2$. Then $\sum_jy_j|p_j|^2$ is the quadratic form $Q(y)$ in each of the $2c$ coordinates, and for $\operatorname{Re}y_j>0$
$$
P_{L_{\rm sz}}(y)^{-c/2}=(\det Q(y))^{-c}=\int_{(\mathbb R^{2c})^{n-1}}e^{-\sum_jy_jT_j}\,dp_1\cdots dp_{n-1}
$$
(both sides are holomorphic on $\{\operatorname{Re}y_j>0\}$, where $\operatorname{Re}Q$ is positive definite, and agree for real $y$). The integrand is bounded by $e^{-\sum_j(\operatorname{Re}y_j)T_j}$, which is integrable uniformly on the contour, so by Fubini and the kernel identity
$$
J_{L_{\rm sz}}=\int\prod_{j=1}^ne^{-T_j}\omega_c(T_j)\,dp_1\cdots dp_{n-1}.
$$
For $y_0>0$, $d\mu=n^cy_0^{(n-1)c}e^{-y_0\sum_jT_j}dp$ is a centred Gaussian probability measure, since $\det Q(y_0,\dots,y_0)=ny_0^{n-1}$. Hence
$$
J_{L_{\rm sz}}=n^{-c}y_0^{-(n-1)c}\,\mathbb E_\mu\Bigl[e^{(y_0-1)\sum_jT_j}\prod_j\omega_c(T_j)\Bigr].
$$
Under $\mu$ the $2c$ coordinates are independent, each with covariance $(2\pi Q(y_0,\dots,y_0))^{-1}=\frac1{2\pi y_0}(I-\frac1n\mathbf 1\mathbf 1^t)$. The variance of each coordinate of $p_j$ is $\frac{n-1}{2\pi ny_0}$, for $j\le n-1$ and also for $p_n$ ($\mathbf 1^t\Sigma\mathbf 1$ gives the same value). Choose $y_0=2(n-1)/n$; then this variance is $\frac1{4\pi}$, so $T_j$ is $\frac14\chi^2_{2c}$, with mean $c/2$ and variance $c/4$. For $0<\eta<\eta_0$, Chebyshev's inequality and a union bound give $\mu(|T_j-c/2|<\eta c\ \forall j)\ge1-\frac n{4\eta^2c}\ge\frac12$ for large $c$. On this event $\prod_j\omega_c(T_j)\ge\gamma^n$ and, since $n(y_0-1)=n-2>0$, $e^{(y_0-1)\sum_jT_j}\ge e^{(n-2)(1/2-\eta)c}$. The integrand is nonnegative, so
$$
\frac1c\log\bigl(2^{nc/2}J_{L_{\rm sz}}\bigr)\ \ge\ \frac n2\log2-\log n-(n-1)\log\frac{2(n-1)}n+\frac{n-2}2-(n-2)\eta+o(1)=\Delta_n-(n-2)\eta+o(1),
$$
and $\eta\downarrow0$ gives the bound. With $f(x)=\frac{x-2}2(1-\log2)+(x-2)\log x-(x-1)\log(x-1)$ we have $f'(x)=\frac{1-\log2}2+\log\frac x{x-1}-\frac2x\ge0.153-\frac1x>0$ for $x\ge7$, so $\Delta_n=f(n)$ increases for $n\ge12$. For $\hat\omega$: if $|t-c/2|\le\varepsilon c/2$, the mean $st$ of $N_{st}$ is at distance at least $\varepsilon sc/2-1$ from $k_\pm$, and Chebyshev's inequality gives $\hat\omega(t)\ge1-st/(\varepsilon sc/2-1)^2\ge\frac12$ for large $c$. $\blacksquare$

Proposition 8.1 concerns one term. It shows that no proof that bounds $\sum_L|J_L|$ term by term can reach order twelve with a non-negative window; it does not exclude that the terms of other lattices, which can have either sign, cancel it in $\kappa_{12}(\hat W)$. Since $\Delta_{11}=-0.064<0$, it says nothing at order eleven. For $n=3$, $c=6$ we compared the probabilistic formula for $J_{L_{\rm sz}}$ with the contour integral (2.2) for a kernel with $k_-=3$, $k_+=7$, $s=3/2$: the two agree to the Monte Carlo error ($1.51315\cdot10^{-4}$ and $1.51306(5)\cdot10^{-4}$).

### 8.2 Radii chosen on boxes, and why we do not use them

Before we found Proposition 4.1 we treated order seven along the lines of [NH2]. In the tangent-plane bound with the tangent point $v=(1,\dots,1)$, the term of torus $j$ depends only on the exponent $a_j=a_j(1,\dots,1)$. So one may choose the radius of each torus from a table indexed by intervals of $a_j$, and bound the large heights for each box of exponents separately. With $s=5/2$ this lowered the bound at order seven from $1557$ to $543$, and a list of $4513$ classes was certified with the bounds of Sections 2 and 5. Lattices with all $a_j$ near $0$ limit this approach: the family $f=\pm(\kappa-z_1-\dots-z_n)$ has $H^2=\kappa^2+n^2$ and $a_j=n/H^2$, so its exponents tend to $0$ as the height grows. With that table the box condition fails up to $H^2=490$ at order seven. At order eight the corresponding bound is $4536$. The rectangle avoids this entirely. The exponents do not enter Proposition 4.1, because Corollary 3.2 loses nothing in the direction of the real axis.

### 8.3 Where the finite verification is tight

At order eight about half of the cases are not certified by the first pass (the tangent-plane bound and Lemma 5.1 at fixed points, without search). At $s=5/2$ and order seven the first pass left about $0.2$ percent. Between the two computations both $n$ and $s$ changed, so the difference cannot be attributed to $s$ alone. All of these cases are certified by Lemma 5.2, which the second pass tries first, so we do not know how many of them the other bounds would also certify after a search. Lemma 5.2 discards the coefficients $q_m$ that are not constant, together with the coupling between $\operatorname{Re}y$ and $\operatorname{Im}y$ on the circles. At higher orders it may not suffice.

## 9. Limitations

- The theorem depends on a computation: the completeness of the lists (Lemma 6.1, the enumeration `full_enum2` and the independent count `lcount`) and the interval evaluation of the certificates. Nothing has been formalized in a proof assistant.
- The interval arithmetic is that of mpmath. Lemma 5.2 is evaluated in 64-bit integers; the values stay below $10^{8}$.
- The independent count checks the number of labelled matrices for each pair $(H^2,k)$, not the classes themselves, and it shares with the enumeration the normal form of Lemma 6.1 and the connected order (Section 6.1). A class could be wrong only if another error compensated it exactly in the same pair $(H^2,k)$.
- The rate $\delta$ that this proof guarantees (below $1.56\cdot10^{-6}$, set by the certificates for the variance in Section 6.4) is too small for the theorem to say anything at moderate $c$. It is a limit of the proof, not of the true decay.
- Only the point $\tau=i$ is treated. Corollary 2 restricts the possible limits but does not show that a limit exists.

## Code and data

The files attached to this paper on ayumuRxiv contain the enumeration (`full_enum2.cpp`), the independent count (`lcount.cpp`, `orbits.py`), the certificate programs (`recheck.py` and `recheck_n2.py` of [NH2], `recheck7.py`, `pass2.py`, `rigid.py`, `verify_certs.py`; `gtable.py` only supplies starting points for the search), the numerical tests of Sections 3–4 (`check_rect.py`) and of Proposition 8.1 (`check_prop81.py`), the lists, the certificates, the outputs, and a `README.md` with the commands.

## Acknowledgments

The proofs, programs and computations were done by Claude (Anthropic) in separate sessions in December 2026. The earlier computation at order seven (Section 8.2, Lemmas 5.1 and 5.2) and the line-by-line check of the rectangle argument were done by sessions running Claude Fable 5.2. This manuscript, the independent count, the computations at $s=399/100$, the literature search for Theorem 3.1 and the referee report were done by sessions running Claude Opus 5.6 and Claude Opus 5.5. The idea of the rectangular contour with a determinant inequality acting on each coordinate, with first numerical tests, came from an interrupted review by codex (OpenAI, gpt-6.2-astra). The inequality was then stated and proved, together with the estimate on the four sides of the rectangle, by agy (Google, gemini-4-neon), and checked line by line and re-derived by two Claude sessions. agy also found the proof of Proposition 8.1 and several corrections of presentation in a review of this manuscript. codex and agy also reviewed the proofs and the programs of the earlier computation at order seven. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

- [AJCHT] N. Afkhami-Jeddi, H. Cohn, T. Hartman and A. Tajdini, *Free partition functions and an averaged holographic duality*, JHEP 01 (2021) 130. [arXiv:2006.04839](https://arxiv.org/abs/2006.04839).
- [CM] S. Collier and A. Maloney, *Wormholes and spectral statistics in the Narain ensemble*, JHEP 03 (2022) 004. [arXiv:2106.12760](https://arxiv.org/abs/2106.12760).
- [HJ] R. A. Horn and C. R. Johnson, *Matrix Analysis*, 2nd ed., Cambridge University Press, 2013, p. 510 (the Ostrowski–Taussky inequality; we used the statement as quoted in [LF, Lemma 2.1]).
- [KY] K. Kaneda and M. Yamazaki, *Summing over Seifert Manifolds in Narain Ensemble Averages* (2026). [arXiv:2611.02515](https://arxiv.org/abs/2611.02515).
- [LF] Y. Li and L. Feng, *Extensions of Brunn–Minkowski's inequality to multiple matrices* (2020). [arXiv:2002.12560](https://arxiv.org/abs/2002.12560).
- [Li1] M. Lin, *Fischer type determinantal inequalities for accretive-dissipative matrices*, Linear Algebra Appl. 438 (2013) 2808–2812. [arXiv:1209.4949](https://arxiv.org/abs/1209.4949).
- [Li2] M. Lin, *Reversed determinantal inequalities for accretive-dissipative matrices*, Math. Inequal. Appl. 15 (2012) 955–958. (We read the abstract only.)
- [MW] A. Maloney and E. Witten, *Averaging over Narain moduli space*, JHEP 10 (2020) 187. [arXiv:2006.04855](https://arxiv.org/abs/2006.04855).
- [NH1] A. Nakanogoya and T. Hirata, *Non-Gaussian moments of the Narain ensemble at the square torus: the shortest connected terms for every number of boundaries*, [ayumuRxiv:2612.00019](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00019) (2026).
- [NH2] A. Nakanogoya and T. Hirata, *Window sums of the Narain theta function have Gaussian moments up to order six*, [ayumuRxiv:2612.00026](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00026) (2026), version 1.
