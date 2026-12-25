## 1. Introduction

### 1.1 The question

Consider $c$ compact free bosons with left and right central charges both equal to $c$. Draw the background $m$ from the normalized invariant measure on the Narain moduli space

$$
O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c)),
$$

let $\Gamma_m$ be the corresponding even unimodular lattice of signature $(c,c)$, and put

$$
t_p=\pi(p_L^2+p_R^2)\quad(p\in\Gamma_m),\qquad \Theta_m(iy)=\sum_{p\in\Gamma_m}e^{-yt_p}\quad(\operatorname{Re}y>0),
$$

$$
X_c=\Theta_m(i),\qquad \sigma_c^2=\operatorname{Var}X_c,\qquad Y_c=\frac{X_c-\mathbb EX_c}{\sigma_c}.
$$

So $X_c$ is the torus partition function at $\tau=i$ without its oscillator factor, which is a constant and cancels in $Y_c$. We ask how $Y_c$ is distributed when $c$ is large.

In [NH] we computed the cumulants of $Y_c$. The variance is $\sigma_c^2=4\cdot2^{-c}(1+o(1))$, the third cumulant tends to $0$, the fourth tends to $8$, and the cumulants of every order $n\ge5$ tend to infinity exponentially in $c$. A heuristic argument there attributes these large cumulants to rare backgrounds with one unusually light primary, whose probability tends to zero. This led to the conjecture that $Y_c$ converges in distribution to a standard Gaussian although its moments do not.

A natural way to approach such a statement is the method of moments applied to a truncated variable: replace $X_c$ by a sum over a part of the lattice, show that the difference is small in mean square, and show that the cumulants of the truncated sum vanish in the limit. This paper carries this out up to order six. The conjecture itself remains open.

This paper can be read independently of [NH]. We use from there only the value of $\sigma_c^2$ (reproved in Section 6) and, for motivation, the other cumulants just quoted.

### 1.2 Results

Fix $s>0$ and $0<\varepsilon<\frac12$, and put

$$
\alpha=\tfrac12-\varepsilon,\quad \beta=\tfrac12+\varepsilon,\quad y^*=1+s,\quad k_-=\lceil\alpha sc\rceil,\quad k_+=\lceil\beta sc\rceil .
$$

Let $N_\lambda$ be a Poisson variable with mean $\lambda$, and define

$$
\hat\omega(t)=\Pr\big(k_-\le N_{st}<k_+\big),\qquad \hat W=\sum_{p\in\Gamma_m}e^{-t_p}\,\hat\omega(t_p),\qquad \hat Y_c=\frac{\hat W-\mathbb E\hat W}{\sigma_c}.
$$

The function $\hat\omega$ is a smoothed indicator function of the interval $\alpha c\le t\le\beta c$; its two edges have width of order $\sqrt{c/s}$. So $\hat W$ keeps only the lattice vectors with $t_p$ close to $c/2$. The point of the Poisson smoothing is the identity

$$
e^{-t}\hat\omega(t)=\sum_{N=k_-}^{k_+-1}\frac{s^N}{N!}\,t^N\,e^{-y^*t},
\tag{1.1}
$$

by which $\hat W$ is a finite linear combination of derivatives of $\Theta_m(iy)$ at the single point $y=y^*$.

**Theorem 1.**
Let $s=3/2$ and $\varepsilon=1/1000$. There is a constant $\delta>0$ such that, as $c\to\infty$ through the integers,

$$
\operatorname{Var}(X_c-\hat W)=O(e^{-\delta c}\,2^{-c}),\qquad \kappa_n(\hat W)=O(e^{-\delta c}\,\sigma_c^n)\quad(n=3,4,5,6).
$$

Hence $Y_c-\hat Y_c\to0$ in $L^2$, and $\mathbb E\hat Y_c^m\to\mathbb E N(0,1)^m$ for $m\le6$.

The proof is computer-assisted. For each $n\le6$ a program lists the finitely many lattices up to a certain height, and an inequality is checked for each of them, $60\,672$ cases for $n=6$, with exact rational arithmetic and interval arithmetic.

*The theorem is purely asymptotic.* The constant $\delta$ that the proof gives is limited by the variance and is about $\frac65\varepsilon^2\approx1.2\cdot10^{-6}$ (Section 6.4). With such a $\delta$ a factor $c^2e^{-\delta c}$ drops below $1$ only for $c$ of order $10^7$. The theorem says nothing about the size of the corrections at moderate $c$.

**Corollary 2.**
Every limit in distribution $Z$ of a subsequence of $Y_c$ satisfies

$$
\mathbb EZ=0,\quad \mathbb EZ^2=1,\quad \mathbb EZ^3=0,\quad \mathbb EZ^4=3,\quad \mathbb EZ^5=0,\quad 9\le\mathbb EZ^6\le15 .
$$

*Proof.*
$Y_c$ has mean zero and variance one, so the sequence is tight and limits along subsequences exist. Let $Y_c\Rightarrow Z$ along a subsequence. Since $Y_c-\hat Y_c\to0$ in probability, $\hat Y_c\Rightarrow Z$ along the same subsequence. By Theorem 1, $\sup_c\mathbb E\hat Y_c^6<\infty$, so $|\hat Y_c|^p$ is uniformly integrable for $p<6$ and the moments of order $m\le5$ pass to the limit. For order six, Fatou's lemma gives $\mathbb EZ^6\le\liminf\mathbb E\hat Y_c^6=15$, and the Cauchy–Schwarz inequality $(\mathbb EZ^4)^2\le\mathbb EZ^2\,\mathbb EZ^6$ gives $\mathbb EZ^6\ge9$. ∎

Three remarks on what the corollary does and does not say.

- By [NH], $\mathbb EY_c^4\to11$, while every limit $Z$ has $\mathbb EZ^4=3$. So exactly eight units of the fourth moment of $Y_c$ escape to infinity and are not seen by the limit law.

- We cannot replace $\mathbb EZ^6\le15$ by an equality. That would follow from a bound on $\mathbb E\hat Y_c^8$, which needs the cumulants of orders seven and eight.

- The corollary does not say that $Z$ is close to a Gaussian. The law with mass $\frac23$ at $0$ and mass $\frac16$ at each of $\pm\sqrt3$ has the Gaussian moments up to order five and sixth moment $9$, so it satisfies every condition of Corollary 2.

### 1.3 Outline of the proof

The joint cumulants of the variables $\Theta_m(iy_j)$ are given by the Siegel–Weil formula as sums over Lagrangian sublattices $L$ of the homology of $n$ tori (Section 2). The proof has three parts.

1. *A contour representation (Section 3).* By (1.1), the contribution $J_L$ of each $L$ to $\kappa_n(\hat W)$ is a Cauchy integral over a product of circles $|y_j-y^*|=r_j$. The radii may be chosen separately for each $L$. On such a circle the kernel contributes a factor $e^{cw_s(u)}$, where $u=y^*-r$ is the point of the circle closest to the origin and $w_s$ is an explicit function with $w_s(1)=0$.

2. *Two lower bounds on a product of circles (Sections 4 and 5).* The term of $L$ is $P_L(y)^{-c/2}$ with a polynomial $P_L$ that has nonnegative integer coefficients. A bound of tangent-plane type (Lemma 4.2) holds for every $L$. It loses too much for some lattices at orders five and six. These have a special form, and an estimate by imaginary parts (Lemma 5.1) handles them.

3. *A finite verification (Section 6).* With all radii equal to $s$, the tangent-plane bound disposes of all $L$ whose height is larger than an explicit constant. For each of the finitely many others the computer exhibits radii for which the term is exponentially smaller than $\sigma_c^n$.

### 1.4 Related work

Averages over Narain moduli space and their interpretation as sums over three-manifolds were introduced by Maloney and Witten [MW] and by Afkhami-Jeddi, Cohn, Hartman and Tajdini [AJCHT]. Collier and Maloney [CM] computed higher moments as Eisenstein series of higher degree and pointed out that, at fixed central charge, the averages diverge above a certain genus. The organization of these averages by Lagrangian sublattices goes back to [CM]; the identification of the sum over indecomposable Lagrangians with the joint cumulant is in Kaneda and Yamazaki [KY, Section 5.1]. In these papers we found no statement on the limiting distribution of the partition function as $c\to\infty$, and a search of the literature in December 2026 did not find one elsewhere. The closest statement on distributions that we found concerns a different part of the lattice: according to its abstract, Mehra [Me] proves that the short antipodal pairs of a random Narain lattice at high central charge follow a Poisson law. These are the few shortest vectors, whereas the variance of $X_c$ comes from the exponentially many vectors with $t_p$ near $c/2$.

For random lattices in $SL(n,\mathbb R)$, Södergren [Sö] proved that the volumes determined by the lengths of the shortest vectors converge to a Poisson process as the dimension grows. Strömbergsson and Södergren [SS] studied the number of lattice points in a set of volume $f(n)$ as the dimension $n$ grows. When $f$ grows subexponentially they proved a central limit theorem. For exponential growth they proved that the $k$-th moment of the normalized count (for sets symmetric about the origin) converges to the Gaussian moment if $f(n)=O(e^{an})$ with $a$ below an explicit threshold depending on $k$. For balls the $k$-th moment ($k\ge3$) tends to infinity when $f$ grows faster than the threshold, and they leave open whether a limit distribution exists then. The present situation is similar in that each order of the method of moments has its own exponential threshold. Alam, Ghosh and Han [AGH] proved higher moment formulas and limit theorems for affine and congruence lattices. In a different regime, where the rank is fixed and the length of the sum grows, Griffin, Marklof and Osman [GMO] proved limit laws with heavy tails for theta sums with a random quadratic form.

## 2. Lagrangian sublattices and cumulants

### 2.1 Definitions

Let $V=\bigoplus_{j=1}^n(\mathbb Ze_j\oplus\mathbb Zf_j)$ with the symplectic pairing $\langle e_j,f_j\rangle=1$; it is the first homology of $n$ tori. A *primitive Lagrangian* $L\subset V$ is a sublattice of rank $n$ on which the pairing vanishes and for which $V/L$ is torsion-free. Let the rows of the $n\times2n$ integer matrix $(C\ D)$ be a basis of $L$ in the coordinates $(e_1,\dots,e_n,f_1,\dots,f_n)$. The pairing vanishes on $L$ if and only if $CD^t$ is symmetric. Define

$$
f_L(z)=\det\big(D+C\operatorname{diag}(z_1,\dots,z_n)\big),\qquad H(L)=|f_L(i,\dots,i)| .
$$

The polynomial $f_L$ has integer coefficients and degree at most one in each variable. A change of basis of $L$ changes at most its sign. $H(L)$ is the *height* of $L$.

$L$ is *split* across a proper nonempty set $A$ of tori if it is the direct sum of its intersections with the span of the tori in $A$ and with the span of the others. If $L$ is split across no such $A$ it is *indecomposable*. If $L$ is split across $A$ and across $B$, then the projections of $V$ to the corresponding summands map $L$ to itself, hence so do their products, and $L$ is split across $A\cap B$ (when this is proper and nonempty). So every $L$ is the direct sum of indecomposable Lagrangians over the blocks of a unique partition of the tori, and $f_L$ is, up to sign, the product of the corresponding polynomials.

Let $\mathbb H$ be the upper half-plane. For $z\in\mathbb H^n$ let

$$
\mathfrak h_L(z)=\frac{|f_L(z)|}{\prod_j(\operatorname{Im}z_j)^{1/2}} .
$$

**Lemma 2.1.**
Let $(C\ D)$ be a real $n\times2n$ matrix of rank $n$ with $CD^t$ symmetric.

- (i) $f_L(z)\ne0$ for $z\in\mathbb H^n$.

- (ii) $\mathfrak h_L(z)$ is the covolume of the lattice spanned by the rows of $(C\ D)$ when a vector $\sum_j(a_je_j+b_jf_j)$ is given the squared length $\sum_j|a_jz_j+b_j|^2/\operatorname{Im}z_j$.

- (iii) For $y\in(0,\infty)^n$,

$$
|f_L(iy)|^2=\sum_B\Delta_B^2\prod_{j=1}^ny_j^{\,1+\chi_j(B)},\qquad \chi_j(B)=[e_j\in B]-[f_j\in B],
\tag{2.1}
$$

where $B$ runs over the $n$-element sets of columns of $(C\ D)$ and $\Delta_B$ is the minor on the columns $B$.

*Proof.*
(i) Let $Z=\operatorname{diag}(z)$ and $v(D+CZ)=0$ with a row vector $v\in\mathbb C^n$. Multiplying $vD=-vCZ$ on the right by $C^t\bar v^t$ gives $vDC^t\bar v^t=-\sum_jz_j|(vC)_j|^2$. The left side is real because $DC^t$ is real and symmetric. Taking imaginary parts, $vC=0$; then $vD=0$ and $v=0$.

(ii) Let $M=(CZ+D)\operatorname{diag}(\operatorname{Im}z_j)^{-1/2}$, so that the rows of $M$ represent the basis vectors in $\mathbb C^n$ and $|\det M|=\mathfrak h_L(z)$. With $z_j=x_j+iy_j$ and $R=\operatorname{diag}(x)$, $Y=\operatorname{diag}(y)$, the imaginary part of $MM^*$ is $(CYY^{-1}(CR+D)^t)-((CR+D)Y^{-1}YC^t)=CD^t-DC^t=0$. So $MM^*$ is real and equals the Gram matrix of the basis, whose determinant is $|\det M|^2$.

(iii) For $z=iy$ the vector $e_j$ has length $y_j^{1/2}$, the vector $f_j$ has length $y_j^{-1/2}$, and all these vectors are orthogonal. By (ii) and the Cauchy–Binet formula, $\mathfrak h_L(iy)^2=\sum_B\Delta_B^2\prod_jy_j^{\chi_j(B)}$. Multiply by $\prod_jy_j$. ∎

We write

$$
P_L(y)=f_L(iy)\,f_L(-iy) .
$$

This is a polynomial in $y$. For real $y$ it equals $|f_L(iy)|^2$, because $f_L$ has real coefficients, so by (2.1) it has nonnegative integer coefficients and degree at most two in each variable, and $P_L(1,\dots,1)=H(L)^2$. For $\operatorname{Re}y_j>0$ we have $iy\in\mathbb H^n$, and $-iy$ is the complex conjugate of $i\bar y\in\mathbb H^n$. So $P_L(y)\ne0$ by Lemma 2.1(i). Writing $y=y'+i\sigma$ with real $y',\sigma$,

$$
|P_L(y)|=|f_L(-\sigma+iy')|\,|f_L(\sigma+iy')| .
\tag{2.2}
$$

*Change of frame.* The map $(e_j,f_j)\mapsto(f_j,-e_j)$ on one torus preserves the pairing. It replaces $f_L(z)$ by $\pm z_jf_L(\dots,-1/z_j,\dots)$ and, in every monomial of $P_L$, the exponent $e$ of $y_j$ by $2-e$.

### 2.2 The cumulants

For $c>n+1$ and $y\in(0,\infty)^n$ the Siegel–Weil formula reads [MW; CM, (2.14)]

$$
\mathbb E\prod_{j=1}^n\Theta_m(iy_j)=\sum_L|f_L(iy)|^{-c},
\tag{2.3}
$$

where $L$ runs over all primitive Lagrangians of $V$ and the series converges. Since $f_L$ is multiplicative over the blocks of the finest splitting of $L$, comparison with the moment–cumulant relation shows [KY, Section 5] that the joint cumulant is the sum over indecomposable $L$:

$$
\kappa\big(\Theta_m(iy_1),\dots,\Theta_m(iy_n)\big)=\sum_{L\ \mathrm{indecomposable}}P_L(y)^{-c/2}.
\tag{2.4}
$$

**Lemma 2.2.**
For $c>n+1$, formula (2.4) holds for all complex $y$ with $\operatorname{Re}y_j>0$, where $P_L^{-c/2}$ is the holomorphic branch that is positive on $(0,\infty)^n$. The series converges absolutely and locally uniformly, and so does $\sum_L|P_L(y)|^{-c'/2}$ for every real $c'>n+1$.

*Proof.*
The domain $\mathcal D=\{\operatorname{Re}y_j>0\}$ is simply connected and $P_L$ has no zero in it, so the branch exists. By (2.2) and the Cauchy–Schwarz inequality,

$$
\sum_L|P_L(y)|^{-c'/2}\le\Big(\sum_L|f_L(-\sigma+iy')|^{-c'}\Big)^{1/2}\Big(\sum_L|f_L(\sigma+iy')|^{-c'}\Big)^{1/2},
$$

and the two sums on the right are, up to a power of $\prod_jy'_j$, Siegel–Eisenstein series of degree $n$ at diagonal points, which converge locally uniformly for $c'>n+1$. So the right side of (2.4) is holomorphic in $\mathcal D$. For the left side, $|\Theta_m(iy)|\le\Theta_m(i\operatorname{Re}y)$, and $\prod_j\Theta_m(i\operatorname{Re}y_j)$ has finite expectation by (2.3), locally uniformly in $y$ since $\Theta_m(iy)$ decreases in $y>0$. So the mixed moments, and hence the joint cumulant, are holomorphic in $\mathcal D$. The two sides agree on $(0,\infty)^n$, hence on $\mathcal D$. ∎

## 3. The contour representation

For $0<r<y^*$ put

$$
u=y^*-r,\qquad \ell=\log\frac sr=\log\frac{s}{1+s-u},\qquad q=q(y)=\frac{-s}{y-y^*} .
$$

On the circle $|y-y^*|=r$ we have $|q|=s/r=e^\ell$, and $u$ is the point of the circle closest to the origin. Note that $u\ge1$, $r\le s$ and $\ell\ge0$ are equivalent. Define

$$
w_s(u)=\begin{cases}\beta s\,\ell & (u\ge1)\\ \alpha s\,\ell&(u\le1).\end{cases}
\tag{3.1}
$$

This is a convex function with $w_s(1)=0$ and with slopes $\alpha$ and $\beta$ to the left and to the right of $u=1$.

**Lemma 3.1.**

- (i) For every $0<r<y^*$,

$$
\hat W=\frac1{2\pi i}\oint_{|y-y^*|=r}\rho_\omega(y)\,\Theta_m(iy)\,dy,\qquad \rho_\omega(y)=\sum_{N=k_-}^{k_+-1}\frac{(-s)^N}{(y-y^*)^{N+1}}=\frac{q^{k_-}-q^{k_+}}{y-1},
$$

and on the circle $|\rho_\omega|\le(2\varepsilon sc+1)\,r^{-1}e^{cw_s(u)}$.

- (ii) For $c>n+1$, $\kappa_n(\hat W)=\sum_LJ_L$ over the indecomposable primitive Lagrangians, with

$$
J_L=\frac1{(2\pi i)^n}\oint\!\cdots\!\oint\prod_{j=1}^n\rho_\omega(y_j)\,P_L(y)^{-c/2}\,dy_1\cdots dy_n,\qquad |y_j-y^*|=r_j .
$$

The value of $J_L$ does not depend on the radii $0<r_j<y^*$, so they may be chosen separately for each $L$.

- (iii) Let $T(r)=\{y:|y_j-y^*|=r_j\}$ and $u_j=y^*-r_j$. Then

$$
|J_L|\le(2\varepsilon sc+1)^n\exp\Big\{c\sum_jw_s(u_j)\Big\}\Big(\min_{T(r)}|P_L|\Big)^{-c/2}.
$$

For a set $\mathcal L$ of Lagrangians, one choice of $r$ for all of them, and $c>n+2$,

$$
\sum_{L\in\mathcal L}|J_L|\le K\,(2\varepsilon sc+1)^n\exp\Big\{c\sum_jw_s(u_j)\Big\}\Big(\inf_{L\in\mathcal L}\min_{T(r)}|P_L|\Big)^{-(c-n-2)/2},
$$

where $K$ depends on $n$ and $r$ but not on $c$.

*Proof.*
(i) By Cauchy's formula, $\frac1{2\pi i}\oint(y-y^*)^{-N-1}e^{-yt}dy=\frac{(-t)^N}{N!}e^{-y^*t}$. Multiplying by $(-s)^N$ and summing over $N$ gives (1.1); then sum over $p\in\Gamma_m$, which converges uniformly on the circle. The closed form is a geometric sum, since $(y-y^*)(1-q)=y-1$. For the bound, there are $k_+-k_-\le2\varepsilon sc+1$ terms, each of modulus $r^{-1}(s/r)^N$. If $s/r\ge1$ the largest is the last one, and $k_+-1<\beta sc$. If $s/r<1$ the largest is the first one, and $k_-\ge\alpha sc$.

(ii) A joint cumulant is multilinear in its arguments and is a polynomial in mixed moments. The mixed moments may be exchanged with the contour integrals by Fubini's theorem, because $\prod_j|\Theta_m(iy_j)|\le\prod_j\Theta_m(i\operatorname{Re}y_j)$ has bounded expectation on $T(r)$. So $\kappa_n(\hat W)$ is the contour integral of $\prod_j\rho_\omega(y_j)$ times (2.4), and the series can be integrated term by term by Lemma 2.2. For fixed $L$ the integrand is holomorphic in each $y_j$ on $\{\operatorname{Re}y_j>0\}\setminus\{y^*\}$; the pole of the closed form at $y=1$ is removable, as the sum shows. So each radius can be moved within $(0,y^*)$.

(iii) The first bound follows from (i); the length $2\pi r_j$ of the circle cancels $r_j^{-1}/2\pi$. For the second, put the sum inside the integral and use $|P_L|^{-c/2}\le(\inf|P_L|)^{-(c-n-2)/2}|P_L|^{-(n+2)/2}$. By Lemma 2.2, $\sum_L|P_L(y)|^{-(n+2)/2}$ is bounded on the compact set $T(r)$. ∎

**The variance.** Put $\hat h(t)=\Pr(N_{st}<k_-)$ and $\hat k(t)=\Pr(N_{st}\ge k_+)$, so that $\hat h+\hat\omega+\hat k=1$ and

$$
X_c-\hat W=\sum_pe^{-t_p}\hat h(t_p)+\sum_pe^{-t_p}\hat k(t_p).
\tag{3.2}
$$

*The piece $\hat h$.* As in Lemma 3.1(i), the first sum is $\frac1{2\pi i}\oint\rho_h\Theta_m(iy)dy$ with

$$
\rho_h=\sum_{N<k_-}\frac{(-s)^N}{(y-y^*)^{N+1}}=\frac{1-q^{k_-}}{y-1},\qquad |\rho_h|\le(\alpha sc+1)\,r^{-1}e^{c\,\alpha s\ell}\quad(r\le s),
$$

since $k_--1<\alpha sc$. Again the pole at $y=1$ is removable and $r$ is arbitrary in $(0,y^*)$. We use this piece only with $r\le s$, that is $u\ge1$.

*The piece $\hat k$.* Here the kernel has a genuine pole and the radius is restricted. The function $e^{-t}\hat k(t)=e^{-t}-\sum_{N<k_+}\frac{s^N}{N!}t^Ne^{-y^*t}$ is not a finite combination of derivatives at $y^*$. The point $y=1$ is at distance $s$ from $y^*$, so it lies inside the circle exactly when $r>s$, and then $e^{-t}=\frac1{2\pi i}\oint\frac{e^{-yt}}{y-1}dy$. Subtracting the representation of the sum over $N<k_+$ gives

$$
\sum_pe^{-t_p}\hat k(t_p)=\frac1{2\pi i}\oint_{|y-y^*|=r}\frac{q^{k_+}}{y-1}\,\Theta_m(iy)\,dy\qquad(s<r<y^*),
\tag{3.3}
$$

$$
\Big|\frac{q^{k_+}}{y-1}\Big|\le\frac{e^{c\,\beta s\ell}}{r-s},
$$

because $s/r<1$ and $k_+\ge\beta sc$. Formula (3.3) holds for every background $m$. The exchange of the contour integrals with the expectation and with the sum over $L$ is justified as in Lemma 3.1(ii), for one fixed radius $r\in(s,y^*)$. After that, for each single $L$, the integrand is holomorphic in $y_j$ on $\{\operatorname{Re}y_j>0\}\setminus\{1,y^*\}$, and the circles with $r\in(s,y^*)$ all enclose both excluded points. So the radius may be moved, for each $L$ separately, within the interval $(s,y^*)$, but not below $s$.

Consequently, for $c>4$, $\operatorname{Var}(X_c-\hat W)$ is the sum over $g_1,g_2\in\{\hat h,\hat k\}$ and over the indecomposable $L$ on two tori of the terms

$$
J_L(g_1,g_2)=\frac1{(2\pi i)^2}\oint\oint\rho_{g_1}(y_1)\,\rho_{g_2}(y_2)\,P_L(y)^{-c/2}\,dy_1dy_2,\qquad \rho_{\hat h}=\rho_h,\quad \rho_{\hat k}=\frac{q^{k_+}}{y-1}.
$$

They satisfy the bounds of Lemma 3.1(iii) with other prefactors, polynomial in $c$ for fixed radii, and with $w_s(u_j)$ replaced by

$$
\alpha s\ell_j\ \text{ with }u_j\ge1\text{ if }g_j=\hat h,\qquad \beta s\ell_j\ \text{ with }u_j<1\text{ if }g_j=\hat k .
\tag{3.4}
$$

For $\hat k$ the prefactor contains $1/(r_j-s)=1/(1-u_j)$, which is $1000$ at the point $u_j=0.999$ used below. It does not depend on $c$.

## 4. The tangent-plane bound

For $v\in(0,\infty)^n$ put

$$
a_j(v)=\frac{v_j\,\partial_jP_L(v)}{2P_L(v)}\in[0,1].
$$

**Lemma 4.1.**
For $\sigma\in\mathbb R^n$, $y'\in(0,\infty)^n$ and $\rho_j=(\sigma_j^2+y_j'^2)^{1/2}$,

$$
|f_L(\sigma+iy')|\,|f_L(-\sigma+iy')|\ \ge\ \prod_jy'_j\cdot\mathfrak h_L(i\rho)^2 .
$$

*Proof.*
We show that $\log\mathfrak h_L$ is convex along geodesics of $\mathbb H^n$. Let $g=(g_j)\in SL_2(\mathbb R)^n$ with $g_j=\bigl(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\bigr)$. For real $(\xi,\eta)$ and $z=g_jw$, a direct computation gives $|\xi z+\eta|^2/\operatorname{Im}z=|\xi'w+\eta'|^2/\operatorname{Im}w$ with $(\xi',\eta')=(\xi,\eta)g_j$. So by Lemma 2.1(ii), $\mathfrak h_L(gw)=\mathfrak h_{L'}(w)$, where $L'$ is spanned by the transformed rows; it is again isotropic of rank $n$, with real entries. A geodesic of $\mathbb H^n$ can be written as $\tau\mapsto(g_j(ie^{\lambda_j\tau}))_j$ with constants $\lambda_j\ge0$. Along it, by (2.1), $\mathfrak h_L^2=\sum_B\Delta_B(L')^2\exp(\tau\sum_j\lambda_j\chi_j(B))$, and the logarithm of a sum of exponentials of linear functions is convex.

In each factor the geodesic from $\sigma_j+iy'_j$ to $-\sigma_j+iy'_j$ lies on the circle $|z|=\rho_j$ (it is constant if $\sigma_j=0$), and by symmetry its midpoint is $i\rho_j$. Convexity gives $\mathfrak h_L(\sigma+iy')\,\mathfrak h_L(-\sigma+iy')\ge\mathfrak h_L(i\rho)^2$. ∎

**Lemma 4.2.**
For $v\in(0,\infty)^n$ and $y\in\mathbb C^n$ with $\operatorname{Re}y_j>0$,

$$
|P_L(y)|\ \ge\ P_L(v)\prod_j\frac{\operatorname{Re}y_j}{v_j}\Big(\frac{|y_j|}{v_j}\Big)^{2a_j(v)-1}.
$$

*Proof.*
By (2.2), Lemma 4.1 and $\mathfrak h_L(i\rho)^2=P_L(\rho)/\prod_j\rho_j$,

$$
|P_L(y)|\ge\prod_j\operatorname{Re}y_j\cdot\frac{P_L(|y|)}{\prod_j|y_j|},\qquad |y|=(|y_1|,\dots,|y_n|).
$$

The function $g(x)=\log P_L(e^{x_1},\dots,e^{x_n})-\sum_jx_j$ is convex on $\mathbb R^n$, because $P_L$ has nonnegative coefficients, and $\partial_jg(\log v)=2a_j(v)-1$. So $g$ at the point $(\log|y_j|)$ is at least the value there of the tangent plane at $(\log v_j)$, which is the claim. ∎

**The minimum on a circle.** Let $|y-y^*|=r$, $0<r<y^*$, write $\operatorname{Re}y=y^*+rx$ with $x\in[-1,1]$, so that $|y|^2=y^{*2}+r^2+2y^*rx$, and take $v=u=y^*-r$. For $a\in[0,1]$ let

$$
m(a,u)=\min_{-1\le x\le1}\frac{(y^*+rx)\,(y^{*2}+r^2+2y^*rx)^{a-1/2}}{u^{2a}} .
$$

The derivative in $x$ of the logarithm of the fraction has the sign of $2ay^{*2}+r^2+(1+2a)y^*rx$, which increases with $x$ and equals $(y^*-r)(2ay^*-r)$ at $x=-1$. Therefore:

- if $r\le2ay^*$, in particular if $a\ge\frac12$, the minimum is at $x=-1$ and $m(a,u)=1$;

- otherwise the minimum is at $x_0=-\dfrac{2ay^{*2}+r^2}{(1+2a)y^*r}\in(-1,0)$.

In all cases

$$
m(a,u)\ge(1-r^2/y^{*2})^{1/2},
\tag{4.1}
$$

because the fraction equals $\frac{\operatorname{Re}y}{|y|}\bigl(\frac{|y|}u\bigr)^{2a}$ with $|y|\ge u$, and $\operatorname{Re}y/|y|$ is the cosine of the argument of $y$, which is smallest at the tangents from the origin to the circle. Lemma 4.2 with $v=u$ now gives

$$
\min_{T(r)}|P_L|\ \ge\ P_L(u)\prod_jm\big(a_j(u),u_j\big).
\tag{4.2}
$$

**Proposition 4.3 (large heights).**
If all $r_j=s$, then $u_j=1$, $w_s(u_j)=0$, and for every primitive Lagrangian $L$

$$
\min_{T(s)}|P_L|\ \ge\ H(L)^2\Big(\frac{(1+2s)^{1/2}}{1+s}\Big)^n .
$$

Let $Q$ be an integer with $(Q+1)\bigl(\frac{(1+2s)^{1/2}}{1+s}\bigr)^n>2^n$. Then the indecomposable $L$ with $H(L)^2>Q$ contribute $O(e^{-\delta c}2^{-nc/2})$ to $\kappa_n(\hat W)$ for some $\delta>0$.

*Proof.*
The first statement is (4.2) with (4.1), since $1-s^2/(1+s)^2=(1+2s)/(1+s)^2$. The second follows from the second bound of Lemma 3.1(iii), because $H(L)^2$ is an integer. ∎

For $s=3/2$ the factor is $(4/5)^n$, and the condition is $Q+1>(5/2)^n$.

## 5. Lattices of sum type

On some lattices the bound (4.2) is too weak. An example is $f=\sum_jz_j$ with $n=6$: at equal $u_j$ each $a_j$ is $\frac16$, so in (4.2) each torus carries a loss $m<1$ as soon as $r_j>y^*/3$, although $|\sum_jz_j|\ge\sum_j\operatorname{Im}z_j$ shows that nothing is lost. The following lemma covers such cases.

**Lemma 5.1.**
Let $f(z)$ have real coefficients and degree at most one in each $z_j$. Suppose that there are real linear forms $l_j(z_j)=c_jz_j+d_j$, not identically zero, and real numbers $\nu_j\ge0$ with

$$
d_j\,\partial_jf-c_j\,f|_{z_j=0}=\nu_j\prod_{k\ne j}l_k(z_k)\qquad(1\le j\le n).
\tag{5.1}
$$

Then for all $z\in\mathbb H^n$

$$
|f(z)|\ \ge\ \prod_k|l_k(z_k)|\ \sum_j\nu_j\frac{\operatorname{Im}z_j}{|l_j(z_j)|^2}.
$$

*Proof.*
Fix $j$ and write $f=A+z_jB$ with $A,B$ independent of $z_j$. Then $l_j\partial_jf-c_jf=d_jB-c_jA$, which is the left side of (5.1). So $G=f/\prod_kl_k$ satisfies $\partial_jG=\nu_j/l_j(z_j)^2$ for every $j$. Let $g_j(z)=-\nu_j/(c_jl_j(z))$ if $c_j\ne0$ and $g_j(z)=\nu_jz/d_j^2$ if $c_j=0$. Then $g_j'=\nu_j/l_j^2$, so $G-\sum_jg_j(z_j)$ is a constant, and it is real because all coefficients are real. Since $\operatorname{Im}g_j(z)=\nu_j\operatorname{Im}z/|l_j(z)|^2\ge0$, we get $|G|\ge\operatorname{Im}G=\sum_j\nu_j\operatorname{Im}z_j/|l_j(z_j)|^2$. ∎

*On the signs.* The polynomial $f_L$ is defined only up to sign, and replacing $f$ by $-f$ changes the sign of all $\nu_j$ in (5.1). What the lemma needs is that all $\nu_j$ have the same sign for a suitable choice of the $l_j$; the sign of $f_L$ is then chosen so that $\nu_j\ge0$. For example, $f=\sum_j\prod_{k\ne j}z_k$ with $l_j=z_j$ has $\nu_j=-1$, and one has to pass to $-f$.

**The bound on a product of circles.** Let $\operatorname{Re}y_j>0$. Apply the lemma to $f_L(iy)$ and to $|f_L(-iy)|=|f_L(i\bar y)|$. For both points the imaginary parts are $\operatorname{Re}y_j$, and $|l_j(iy_j)|\,|l_j(i\bar y_j)|=|d_j^2+c_j^2y_j^2|=:\eta_j$. By the Cauchy–Schwarz inequality in the form $\sum_j\frac{x_j}{A_j^2}\sum_j\frac{x_j}{B_j^2}\ge\bigl(\sum_j\frac{x_j}{A_jB_j}\bigr)^2$,

$$
|P_L(y)|^{1/2}\ \ge\ \prod_k\eta_k^{1/2}\ \sum_j\nu_j\frac{\operatorname{Re}y_j}{\eta_j}.
\tag{5.2}
$$

We need this only when every $l_j$ is $1$ or $z_j$. Let $\Phi=\{j:l_j=z_j\}$ and $\rho_j=|y_j|$, so $\eta_j=\rho_j^2$ for $j\in\Phi$ and $\eta_j=1$ otherwise. On $T(r)$ we have $\operatorname{Re}y_j\ge u_j$ and $\operatorname{Re}y_j=(\rho_j^2+y^{*2}-r_j^2)/2y^*$. Using the first for $j\notin\Phi$ and the second for $j\in\Phi$,

$$
\log|P_L(y)|^{1/2}\ \ge\ \sum_{j\in\Phi}x_j+\log\Big(K_0+\sum_{j\in\Phi}b_je^{-2x_j}\Big),\qquad x_j=\log\rho_j,
\tag{5.3}
$$

$$
K_0=\sum_{j\notin\Phi}\nu_ju_j+\sum_{j\in\Phi}\frac{\nu_j}{2y^*},\qquad b_j=\frac{\nu_j(y^{*2}-r_j^2)}{2y^*}\ge0 .
$$

The right side of (5.3) is a convex function of $x$. On the box $\log u_j\le x_j\le\log(y^*+r_j)$ it is at least the minimum over the box of its tangent plane at any chosen point of the box. That minimum is taken at a corner and can be read off from the signs of the partial derivatives. Call the resulting lower bound $F_L(u)$; thus $\log\min_{T(r)}|P_L|\ge2F_L(u)$. If $\Phi$ is empty no minimization is needed and $F_L(u)=\log\sum_j\nu_ju_j$.

## 6. The finite verification

### 6.1 The list of lattices

**Lemma 6.1.**
Let $L$ be a primitive Lagrangian. After changes of frame $(e_j,f_j)\mapsto(f_j,-e_j)$ on some of the tori, $L$ is the set of integral vectors in the row space of $(I\ \,T/k)$, where $k\ge1$ is an integer, $T$ is a symmetric integer matrix, and with $S=T/k$

- (a) every maximal minor of a basis matrix of $L$ is $\pm k\det S[I,J]$ with $|I|=|J|$, and every pair $(I,J)$ occurs once. These numbers are integers with greatest common divisor $1$, and $H(L)^2=k^2\sum_{I,J}\det(S[I,J])^2$;

- (b) $|\det S[I,I]|\le1$ for every $I$; in particular $|T_{ii}|\le k$ and $T_{ij}^2\le2k^2$;

- (c) $L$ is indecomposable if and only if the graph with an edge $ij$ for every $T_{ij}\ne0$, $i\ne j$, is connected.

*Proof.*
Expanding $f_L(i,\dots,i)=\det(D+iC)\ne0$ in the columns shows that some minor of $(C\ D)$ that uses exactly one of the columns $e_j,f_j$ for every $j$ is nonzero. Change frames so that the largest such minor in absolute value is $|\det C|=:k$, and put $S=C^{-1}D$. It is symmetric because $CD^t$ is. The maximal minors of $(I\ \,S)$ are $\pm\det S[I,J]$ (take the columns $e_j$, $j\notin I$, and $f_j$, $j\in J$), and those of $(C\ D)=C(I\ \,S)$ are $k$ times these. They are integers. Their greatest common divisor is $1$ because $L$ is primitive. The entries of $kS$ are among them, so $T=kS$ is an integer matrix. The formula for $H(L)^2$ is (2.1) at $y=(1,\dots,1)$. The minors with $I=J$ are those with one column from each torus, so $|k\det S[I,I]|\le k$. This gives (b), as $S_{ij}^2\le|S_{ii}S_{jj}|+1\le2$. If $T$ has no entry between $A$ and its complement, the row space is a direct sum and $L$ is split by primitivity. Conversely, if $L$ is split across $A$, its row space is the direct sum of two subspaces that project isomorphically to the $e$-coordinates of $A$ and of its complement, and $S$ is block diagonal. ∎

By (a), $k^2+\sum_{i,j}T_{ij}^2\le H(L)^2$. So for $H(L)^2\le Q$ there are finitely many pairs $(k,T)$. The program `full_enum.cpp` finds all with connected graph by adding one row at a time along a connected ordering of the vertices. The conditions that the numbers $k\det S[I,J]$ are integers, that (b) holds and that $k^2\sum\det(S[I,J])^2\le Q$ are inherited by principal submatrices, so a partial matrix that violates one of them can be discarded. Matrices are kept up to simultaneous permutation of rows and columns, sign changes $T\mapsto\epsilon T\epsilon$ with a diagonal sign matrix $\epsilon$, and $T\mapsto-T$. The first permutes the variables of $P_L$ and the other two do not change $P_L$. (They come from $(e_j,f_j)\mapsto(-e_j,-f_j)$, which does not change $f_L$ up to sign, and from the map $(e_j,f_j)\mapsto(e_j,-f_j)$ on all tori, which reverses the pairing but sends Lagrangians to Lagrangians and $f_L(z)$ to $\pm f_L(-z)$.) So, up to a permutation of the variables, every $P_L$ with $L$ indecomposable and $H(L)^2\le Q$ is obtained from a class $(k,T)$ in the list by changing frames on a subset $\varphi\subset\{1,\dots,n\}$. We call a pair (class, $\varphi$) a *case*.

A second program, `recount.cpp`, checks the lists. It enumerates all labelled matrices $T$ without any reduction by symmetry, tests primitivity in a different way (the columns of $T$ must generate a group of order $k$ in $(\mathbb Z/k)^n$), and compares the number of matrices for every pair $(H^2,k)$ with the total size of the orbits of the listed classes. All counts agree; for $n=6$ there are $11\,105\,280$ labelled matrices.

### 6.2 The inequality

For $n\ge3$ and each case we look for a point $u\in(0,y^*)^n$ with

$$
E_L(u):=\sum_jw_s(u_j)-\frac12\Big[\log P_L(u)+\sum_j\log m\big(a_j(u),u_j\big)\Big]<-\frac n2\log2
\tag{6.1}
$$

or, if none is found (the program also tries this when the margin found for (6.1) is small) and (5.1) holds with every $l_j\in\{1,z_j\}$, with

$$
\sum_jw_s(u_j)-F_L(u)<-\frac n2\log2 .
\tag{6.2}
$$

For $n=2$ and each of the four choices of $(g_1,g_2)$ we look for $u$ as in (3.4) satisfying (6.1) with the weights (3.4). We call the left side minus the right side the *margin*. By (4.2) or (5.3) and Lemma 3.1(iii), a negative margin $-\mu$ gives $|J_L|=O(e^{-\delta c}2^{-nc/2})$ for every $\delta<\mu$.

The search for $u$ uses floating-point arithmetic and is not part of the proof. The point found is rounded to a multiple of $10^{-3}$. Then $P_L(u)$, $a_j(u)$, the minimizer $x_0$, the identity (5.1) between integer coefficients, and the slopes of the tangent plane are computed exactly in $\mathbb Q$. The finitely many logarithms are evaluated in interval arithmetic with 30 digits. The upper end of the interval for the margin is what is compared with zero.

### 6.3 The result for $s=3/2$, $\varepsilon=1/1000$

| $n$ | $(5/2)^n$ | $Q$ | classes | cases | cases with different $P_L$ | (6.2) needed | failures | largest certified margin |
|---|---|---|---|---|---|---|---|---|
| 2 | 6.25 | 8 | 4 | 16 (times 4 pieces) | – | – | 0 | $-1.165\cdot10^{-6}$ ($H^2=4$) |
| 3 | 15.6 | 20 | 14 | 112 | 88 | 0 | 0 | $-0.101$ ($H^2=9$) |
| 4 | 39.1 | 52 | 66 | 1056 | 936 | 0 | 0 | $-0.121$ ($H^2=16$) |
| 5 | 97.7 | 140 | 421 | 13472 | 12288 | 2 | 0 | $-0.0246$ ($H^2=25$) |
| 6 | 244.1 | 244 | 948 | 60672 | 57088 | 215 | 0 | $-0.0186$ ($H^2=36$) |

For $n\ge3$, $Q+1>(5/2)^n$ in every row, as Proposition 4.3 requires; the tightest case is $n=6$, where $245\cdot(4/5)^6=64.2>64$. The last column is the largest of the margins of the certificates, rounded up, after a search in every case where the point $u=(1,\dots,1)$ leaves a margin above $-0.2$ ($n=3,4$) or $-0.02$ ($n=5,6$). Below these thresholds the points were not optimized, so the column and the ranking of the cases refer to the certificates found and not to the best possible margins. The case with the largest certified margin at order six (the next is $-0.0237$, at $H^2=81$, at the point $u=(1,\dots,1)$) is the *sum-zero lattice*, which for general $n$ has $f_L=\pm\sum_j\prod_{k\ne j}z_k$. Its name comes from the fact that its term in a cumulant is an integral over $n$ vectors $p_1,\dots,p_n$ with $\sum_jp_j=0$. For $n=6$ it has $P_L=\bigl(\sum_j\prod_{k\ne j}y_k\bigr)^2$, $H(L)^2=36$. There $a_j=\frac56$, nothing is lost in (4.2), and at $u_1=\dots=u_6=u$ the inequality (6.1) reads

$$
\max_{u>1}\big[5\log u-6w_s(u)\big]>3\log2-\log6=0.28768 .
\tag{6.3}
$$

The left side is $0.30631$ for $s=\frac32$, $\varepsilon=10^{-3}$. It is $0.28763$ for $s=\frac32$, $\varepsilon=10^{-2}$, which is just too small, and $0.25267$ for $s=1$, $\varepsilon\to0$. These values are for the diagonal $u_1=\dots=u_6$; we have not examined unequal $u_j$ for other parameters. This is the reason for our choice of the parameters: a larger $s$ makes the edges of the window sharper but increases the bound $Q$ on the heights that have to be listed.

**Large heights for $n=2$.** For the pieces $\hat h$ and $\hat k$ take $u_j=1$ and $u_j=0.999$ respectively. Then the weights (3.4) are $\le0$. Since $P_L$ has degree at most two in each variable and nonnegative coefficients, $P_L(u)\ge0.999^4H(L)^2$. By (4.1) and (4.2), if $H(L)^2\ge9$,

$$
\min_{T(r)}|P_L|\ge0.999^4\Big(1-\frac{1.501^2}{2.5^2}\Big)\cdot9>5.7>4 .
$$

**The size of $\sigma_c^2$.** Let $n=2$ and let $L$ be indecomposable. Write $\Delta_{e_1f_1}$ etc. for the minors of a basis matrix. Since the pairing vanishes on $L$, $\Delta_{e_2f_2}=-\Delta_{e_1f_1}$. Put $\Delta=\Delta_{e_1f_1}$. If $\Delta=0$, the projections of $L$ to both tori have rank one and $L$ is split; so $\Delta\ne0$. The Plücker relation reads

$$
\Delta_{e_1e_2}\Delta_{f_1f_2}+\Delta_{e_1f_2}\Delta_{e_2f_1}=\Delta_{e_1f_1}\Delta_{e_2f_2}=-\Delta^2 .
$$

So the squares of the four minors on the left add up to at least $2\Delta^2$, and $H(L)^2\ge4\Delta^2\ge4$. Equality forces $\Delta=\pm1$, and exactly one of the two products on the left is nonzero, with factors $\pm1$ of opposite sign. These are eight integral Plücker vectors, that is four lattices up to the common sign: two with $P_L=(1+y_1y_2)^2$ and two with $P_L=(y_1+y_2)^2$. All other indecomposable $L$ have $H(L)^2\ge5$, and by Lemma 2.2 their contribution to (2.4) at $y=(1,1)$ is $O(5^{-c/2})$. Hence $\sigma_c^2=4\cdot2^{-c}(1+o(1))$, as in [NH].

*Proof of Theorem 1.*
By Lemma 3.1, $\kappa_n(\hat W)$ is the sum of the $J_L$. For $n=3,\dots,6$ those with $H(L)^2>Q$ contribute $O(e^{-\delta c}2^{-nc/2})$ by Proposition 4.3, and the others are finite in number (by Lemma 6.1(a) there are finitely many pairs $(k,T)$ and $2^n$ choices of frames) and each is $O(e^{-\delta c}2^{-nc/2})$ by the verification. The same argument with (3.4) and the estimate for large heights at $n=2$ gives the bound on $\operatorname{Var}(X_c-\hat W)$. Since $\sigma_c^n\sim2^n2^{-nc/2}$, the two estimates of the theorem follow. So $\|(X_c-\mathbb EX_c)-(\hat W-\mathbb E\hat W)\|_2=o(\sigma_c)$, which is $Y_c-\hat Y_c\to0$ in $L^2$ and implies $\operatorname{Var}\hat Y_c\to1$. The moments of order $m\le6$ of $\hat Y_c$ are polynomials in its cumulants of orders $2,\dots,6$, of which the second tends to $1$ and the others to $0$. ∎

### 6.4 The size of $\delta$

The margin for $n=2$ can be found by hand. Consider the four lattices with $H(L)^2=4$. At $u=(1,1)$ they have $a_1=a_2=\frac12$, and the margin is $0$. Put $u_j=1+h$ for $\hat h$ and $u_j=1-h$ for $\hat k$. To second order in $h$ the margins are

$$
-2\varepsilon h+\frac{h^2}{2s}+\begin{cases}0\\ \frac{h^2}2\end{cases}
$$

where the lower line applies to equal pieces for $P_L=(y_1+y_2)^2$ and to different pieces for $P_L=(1+y_1y_2)^2$, and the upper line to the other combinations. The minimum of the larger expression is $-\frac{2s}{1+s}\varepsilon^2$, which is $-\frac65\varepsilon^2=-1.2\cdot10^{-6}$ for our parameters. The point $h=10^{-3}$ on the grid gives $-1.167\cdot10^{-6}$ to second order; the certified value is $-1.1658\cdot10^{-6}$. So the method gives $\delta$ of order $\varepsilon^2$, and (6.3), on the diagonal, suggests that $\varepsilon$ cannot be taken much larger at order six with $s=\frac32$.

### 6.5 Numerical tests

The following tests are checks for slips and not part of the proof (`check_lemmas.py`).

- The formula for $m(a,u)$ agrees with a minimum over a grid for $2000$ random pairs $(a,u)$.

- For $1000$ random cases from the lists with $n=3,\dots,6$ and $40$ random points each, $|P_L(y)|$ was never below the bounds of Lemma 4.2, (4.2) and (5.3). The smallest ratios of the two sides were $1.03$, $1.003$ and (for square roots) $1.001$.

- For $P_L=(y_1+y_2)^2$ we have $J_L(g_1,g_2)=\int_0^\infty g_1(t)g_2(t)e^{-2t}t^{c-1}dt/\Gamma(c)$. At $c=12$, $\varepsilon=0.2$ this integral and the double contour integral agree to ten digits for several radii. For the piece $\hat k$ with a radius $r=1.2<s$ the contour integral is wrong, by a factor of ten for $g_1=g_2=\hat k$. This confirms that the restriction $r>s$ in (3.3) is necessary.

The certificate program `recheck.py` was written from the text of the proof alone, as a check of an earlier program, not attached, that is organized differently (it computes $P_L$ from the minors of $(C\ D)$, not from $f_L$). Both certify all cases.

## 7. Beyond order six

**Order seven.** For the sum-zero lattice of order $n$ the inequality corresponding to (6.3) is

$$
\max_{u>1}\big[(n-1)\log u-nw_s(u)\big]>\frac n2\log2-\log n .
$$

For $n=7$ the right side is $0.4801$. The left side is $0.4067$ for $s=\frac32$, $\varepsilon\to0$, which is not enough. For $s=3$ it is $0.5230$ as $\varepsilon\to0$ and $0.5195$ at $\varepsilon=10^{-3}$, which is enough. But with $s=3$ Proposition 4.3 requires a list of all lattices up to $H(L)^2\approx128\,(16/7)^{7/2}\approx2300$, which is out of reach of our enumeration.

Proposition 4.3 is wasteful: it charges the loss $(1+2s)^{1/2}/(1+s)$ to every torus, while by Section 4 a loss at $u=1$ occurs only for tori with $a_j(1)<\frac{s}{2(1+s)}$. One would like to show that lattices with many such tori have large height. More precisely, it would help to find a number $B'_n$ much smaller than $\bigl(2(1+s)/(1+2s)^{1/2}\bigr)^n$ such that every indecomposable $L$ with

$$
H(L)^2\prod_jm\big(a_j(1,\dots,1),1\big)\le(1+\eta)2^n
$$

with a fixed $\eta>0$ satisfies $H(L)^2\le B'_n$. This would shorten the list. The inequalities (6.1) or (6.2) would still have to be checked for each lattice in it.

**Order twelve.** The window alone should not suffice for all orders. The term of the sum-zero lattice is the integral of a nonnegative function over $n$ vectors with sum zero, so there is no cancellation within it. For a sharp window ($s\to\infty$) with $\varepsilon\to0$ the left side of the inequality above becomes $(n-1)\log\frac{2(n-1)}n-\frac{n-2}2$. This exceeds the right side for $n=11$ ($1.478$ against $1.414$) and falls below it for $n=12$ ($1.667$ against $1.674$). A Laplace estimate of the integral, which we have not made rigorous, gives the same exponent, so this term should be exponentially larger than $\sigma_c^n$ for $n\ge12$. The terms $J_L$ of other lattices have no definite sign. Unless they compensate it, the standardized cumulants of $\hat W$ of these orders do not tend to zero, and a truncation has to be found that also controls these terms.

**The conjecture.** Suppose that for every $M$ there were a truncated variable that differs from $Y_c$ by a term tending to zero in probability and whose moments up to order $M$ converge to the Gaussian ones. Then every subsequential limit of $Y_c$ would have all Gaussian moments, and $Y_c\Rightarrow N(0,1)$ would follow because the Gaussian law is determined by its moments. Theorem 1 provides this for $M=6$.

## 8. Limitations

- The result depends on a computation: the completeness of the lists (Lemma 6.1, checked by a second enumeration) and the interval evaluation of (6.1) and (6.2). It has not been formalized in a proof assistant.

- The programs rely on the interval arithmetic of the library mpmath.

- The rate $\delta$ is too small for the theorem to be informative at any $c$ of practical interest.

- Only the point $\tau=i$ is treated.

- Corollary 2 restricts the possible limits but does not show that a limit exists.

## Code and data

The attached files contain the enumeration (`full_enum.cpp`), its check (`recount.cpp`), the certificates (`recheck.py` for $n\ge3$, `recheck_n2.py` for $n=2$), the numerical tests (`check_lemmas.py`), the lists of classes, the outputs, and a `README.md` with the commands.

## Acknowledgments

The contour representation, Lemmas 4.2 and 5.1 and the first certificate programs were found and written by Claude (Anthropic, Claude Opus 5.6) in December 2026. Separate Claude sessions then rewrote the verification from the text of the proof, refereed the proofs and the manuscript, supplied the argument for the radius of the piece $\hat k$ in (3.3) and the bound $\mathbb EZ^6\ge9$, and reran all computations for this version. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

- [AGH] M. Alam, A. Ghosh and J. Han, *Higher moment formulae and limiting distributions of lattice points*, J. Inst. Math. Jussieu 23 (2024) 2081–2125. [arXiv:2111.00848](https://arxiv.org/abs/2111.00848).

- [AJCHT] N. Afkhami-Jeddi, H. Cohn, T. Hartman and A. Tajdini, *Free partition functions and an averaged holographic duality*, JHEP 01 (2021) 130. [arXiv:2006.04839](https://arxiv.org/abs/2006.04839).

- [CM] S. Collier and A. Maloney, *Wormholes and spectral statistics in the Narain ensemble*, JHEP 03 (2022) 004. [arXiv:2106.12760](https://arxiv.org/abs/2106.12760).

- [GMO] J. Griffin, J. Marklof and T. Osman, *Limit laws for Siegel theta sums* (2026). [arXiv:2611.34514](https://arxiv.org/abs/2611.34514).

- [KY] K. Kaneda and M. Yamazaki, *Summing over Seifert Manifolds in Narain Ensemble Averages* (2026). [arXiv:2611.02515](https://arxiv.org/abs/2611.02515).

- [Me] A. Mehra, *Extremal Geometry of Narain Lattices* (2026). [arXiv:2612.03720](https://arxiv.org/abs/2612.03720). (We read the abstract only.)

- [MW] A. Maloney and E. Witten, *Averaging over Narain moduli space*, JHEP 10 (2020) 187. [arXiv:2006.04855](https://arxiv.org/abs/2006.04855).

- [NH] A. Nakanogoya and T. Hirata, *Non-Gaussian moments of the Narain ensemble at the square torus: the shortest connected terms for every number of boundaries*, [ayumuRxiv:2612.00019](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00019) (2026), version 9.

- [Sö] A. Södergren, *On the Poisson distribution of lengths of lattice vectors in a random lattice*, Math. Z. 269 (2011) 945–954. [arXiv:1001.3623](https://arxiv.org/abs/1001.3623). (We read the abstract only.)

- [SS] A. Strömbergsson and A. Södergren, *On the generalized circle problem for a random lattice in large dimension*, Adv. Math. 345 (2019) 1042–1074. [arXiv:1611.06332](https://arxiv.org/abs/1611.06332).
