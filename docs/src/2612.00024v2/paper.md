## Abstract

The static response of a Reissner–Nordström (RN) black hole to a massless test scalar vanishes in every multipole. Does this property single out RN among static spherical black holes? The response depends on the metric only through one function $\mathcal D(\rho)$, equal to $r^2f(r)$ when $g_{tt}g_{rr}=-1$. We prove that two black holes whose functions $\mathcal D$ differ at infinity by $O(e^{-\mu\rho})$, together with two derivatives, for some $\mu>0$, and whose static scalar Love numbers agree for all sufficiently large $\ell$, have the same $\mathcal D$ down to the horizon. The positions of the horizons are not assumed equal, no field equations are used, and the difference need not be small. In particular, if $\mathcal D$ approaches the RN function exponentially and all Love numbers vanish, then $\mathcal D$ is the RN function. The rate is close to necessary: for every $\beta<1$ there are black holes, regular at the horizon to any prescribed finite order, whose $\mathcal D$ approaches that of RN like $\exp(-c\rho^{\beta})$, that have vanishing static scalar Love numbers for all $\ell$, and are not RN. Uniqueness rests on the determinacy of a moment problem, and the counterexamples on its failure together with an inverse spectral construction that is exact rather than perturbative. The results concern a test scalar, not gravitational tides.

## 1. Setting and results

The static Love numbers of the Schwarzschild black hole in four dimensions vanish for perturbations of spin 0, 1 and 2 [3, 4]. For a massless scalar the same holds on Reissner–Nordström (RN) black holes, where the regular static solutions are Legendre polynomials. The property is fragile. Numerical black holes of quadratic gravity have a nonzero response [6]. Sharma, Roy and Sarkar [5] deform the metrics for which $\mathcal D$ below is quadratic (those with “ladder symmetry”) by powers of $1/r$, find to first order that some scalar Love number, or its logarithmic running, is nonzero, and conclude that ladder symmetry is necessary for the Love numbers to vanish. We ask the inverse question for the simplest probe, a massless, minimally coupled test scalar: if two black holes have the same static response in all multipoles, are they the same?

Write the exterior metric as $-f\,dt^2+dr^2/g+r^2d\Omega^2$, and put $d\rho=\sqrt{f/g}\,dr$ and $\mathcal D=r^2f$. The coordinate $\rho$ is fixed up to an additive constant. A static scalar $\phi_\ell(\rho)Y_{\ell m}$ obeys

$$
(\mathcal D\phi_\ell')'=\ell(\ell+1)\phi_\ell ,
\tag{1}
$$

so the metric enters only through $\mathcal D(\rho)$. We assume throughout that $\mathcal D\in C^2[\rho_h,\infty)$, $\mathcal D(\rho_h)=0$, $\mathcal D'(\rho_h)>0$, $\mathcal D>0$ on $(\rho_h,\infty)$, and

$$
\mathcal D=\rho^2+O(\rho\log\rho),\quad \mathcal D'=2\rho+O(\log\rho),\quad \mathcal D''=2+O(\rho^{-1}\log\rho)\qquad(\rho\to\infty).
\tag{2}
$$

For RN, $\rho=r$ and $\mathcal D=(\rho-\rho_+)(\rho-\rho_-)$ with $\rho_+>\rho_-$. Up to a factor, one solution of (1) is regular at $\rho_h$.

**Equality of Love numbers.**  A Love number is the ratio of the decaying to the growing part of the regular solution at infinity, and in general the split needs a convention, since the growing series can contain the decaying one and logarithms. We avoid the convention by comparing two metrics with nearly the same tail. Call $\mathcal D_1,\mathcal D_2$ *exponentially close* if, for a choice of the constants in $\rho$ and some $\mu>0$,

$$
\mathcal D_1^{(j)}-\mathcal D_2^{(j)}=O(e^{-\mu\rho}),\qquad j=0,1,2,
\tag{3}
$$

and one of them is $C^3$ for large $\rho$ with $\mathcal D'''$ bounded. (The choice of constants is unique, since $\mathcal D(\rho+c)-\mathcal D(\rho)\sim2c\rho$.) By Lemma 5 below each solution of (1) for $\mathcal D_1$ then has exactly one partner for $\mathcal D_2$ from which it differs by less than every power of $\rho$. We say that the two holes *have the same Love number $k_\ell$* if the regular solutions are partners up to a factor. This is what equality means in any convention that reads the dimensionful coefficient from the common tail, with no normalization or logarithmic scale tied to the horizon radius; if the numbers vanish, dividing by a power of the horizon radius does no harm. If $\mathcal D_2$ is an RN function we write $k_\ell=0$ for this, because the regular RN solution is the polynomial $P_\ell(z)$, $z=(2\rho-\rho_+-\rho_-)/(\rho_+-\rho_-)$. For $\ell=0$ the regular solution is constant, so $k_0$ always agrees.

**Theorem 1 (Uniqueness).** Let $\mathcal D_1,\mathcal D_2$ be exponentially close and have the same Love numbers $k_\ell$ for all $\ell\ge L$, for some $L$. Then the horizons are at the same $\rho_h$ and $\mathcal D_1=\mathcal D_2$ on $[\rho_h,\infty)$.

**Corollary 2.** If $\mathcal D$ is exponentially close to an RN function $(\rho-\rho_+)(\rho-\rho_-)$, $\rho_+>\rho_-$, and $k_\ell=0$ for all large $\ell$, then $\mathcal D$ equals this function down to the horizon. If moreover $g_{tt}g_{rr}=-1$, then $f=1-2M/r+q/r^2$ for constants $M$ and $q$, which is RN if $q\ge0$.

**Theorem 3 (Counterexamples).** Let $0<\beta<1$, $n\ge2$, and let $\mathcal D_1$ be an RN function with $\rho_+>\rho_-$. There is $\mathcal D_2\ne\mathcal D_1$ in the class above, of class $C^n$ on $[\rho_h,\infty)$, with

$$
\mathcal D_2^{(j)}-\mathcal D_1^{(j)}=O(\exp(-c\rho^{\beta})),\qquad j=0,1,2,
$$

for some $c>0$, and with $k_\ell=0$ for every $\ell\ge0$. No RN function equals $\mathcal D_2$.

(The definition of $k_\ell=0$ makes sense for such tails, since they too are smaller than every power.) If $\rho_+>0$ and the deformation is small, $f=g=\mathcal D_2(r)/r^2$ is a black hole metric with these properties. Thus vanishing of all static scalar Love numbers does not by itself characterize RN, or ladder symmetry. This does not contradict the first-order result of [5], because the deformations of Theorem 3 are smaller at infinity than every power of $1/r$ and do not appear in such an expansion. We do not ask which matter would support such a metric.

**What is determined.**  Only $\mathcal D$ is determined, not the two metric functions separately. Without $g_{tt}g_{rr}=-1$, the relation between $\rho$ and $r$ stays free. The hypothesis (3) is a strong one: it covers short-range fields with Yukawa tails on a common background, but not two metrics that differ in powers of $1/\rho$. For those, equality of Love numbers depends on a convention.

**Relation to earlier work.**  When two radial potentials differ on a bounded interval only, uniqueness from all angular momenta is classical; see Loeffel [7] and Ramm [8] for fixed positive energy. The closest result to Theorem 1 is that of Daudé, Kamran and Nicoleau [9]: for a warped ball with boundary at finite distance the Steklov spectrum, i.e. the zero-energy response in all multipoles, determines the warping function. Here the “boundary” is at infinity, where the metrics agree only asymptotically, and the inner end is a horizon. The local Borg–Marchenko argument used there does not apply directly, and the threshold in Theorems 1 and 3 has no counterpart at finite distance. For exponentially decreasing potentials at fixed *positive* energy uniqueness is due to Novikov [10] and Uhlmann and Vasy [11]; for zero energy see [13], which treats small potentials with other data. In [14] the radial problem at positive energy is solved for potentials analytic in a half-plane plus a compactly supported part, and the exponentially decreasing case is described there as expected but unproved by that method (after (1.14) and in Remark 1.5(3)). The closest precedent for Theorem 3 is due to Grinevich and Novikov [12]: at a fixed positive energy in two dimensions they construct spherically symmetric real potentials in the Schwartz class whose scattering amplitude vanishes, and show that no nonzero real potential with this property decreases exponentially. Version 1 did not mention that work. We did not find Theorems 1 and 3 in the literature on Love numbers. We have read [10] only in abstract. The companion papers [1, 2] treat another set of data for the same equation, the growing amplitudes that govern low-frequency absorption; those determine $\mathcal D$ without any assumption on the tail.

## 2. Reduction to a Schrödinger equation

Let $dx=d\rho/\sqrt{\mathcal D}$ with $x-\log\rho\to0$ as $\rho\to\infty$. The horizon is at a finite $x=a$. With $u=\mathcal D^{1/4}\phi$ and $\kappa=\ell+\frac12$, (1) becomes

$$
u''=(\kappa^2+V)u,\qquad V=\tfrac14\mathcal D''-\frac{\mathcal D'^2}{16\mathcal D}-\tfrac14 ,
\tag{4}
$$

where primes on $u$ are $x$ derivatives and those on $\mathcal D$ are $\rho$ derivatives. From (2), $V=O(xe^{-x})$ at infinity, and since $\mathcal D\in C^2$, $V=-\frac1{4(x-a)^2}+O(1)$ at $a$. Let $u(x,\kappa)$ be the regular solution, $u\sim\sqrt{x-a}$ as $x\to a$. For $\kappa=\frac12$ it is a multiple of $\mathcal D^{1/4}$.

Let $f(x,\kappa)\sim e^{-\kappa x}$ be the Jost solution. Because $V=O(xe^{-x})$, it is analytic in $\operatorname{Re}\kappa>-\frac12$. Put $\operatorname{Wr}(p,q)=pq'-p'q$ and $F(\kappa)=\operatorname{Wr}(f,u)$. Then $\operatorname{Wr}(f(\kappa),f(-\kappa))=2\kappa$ and

$$
u(x,\kappa)=\frac{F(\kappa)f(x,-\kappa)-F(-\kappa)f(x,\kappa)}{2\kappa}\qquad(|\operatorname{Re}\kappa|<\tfrac12).
\tag{5}
$$

**Lemma 4.** (i) $u(x,\cdot)$ is entire and even, and $|u(x,\kappa)|\le C(1+x)(1+|\kappa|)^{-1/2}e^{(x-a)|\operatorname{Re}\kappa|}$ for $x\ge a+1$, with $C$ independent of $x$ and $\kappa$. At each fixed $x>a$, $|u(x,\kappa)|\le C_x(1+|\kappa|)^{-1/2}e^{(x-a)|\operatorname{Re}\kappa|}$ and $|u'(x,\kappa)|\le C_x(1+|\kappa|)^{1/2}e^{(x-a)|\operatorname{Re}\kappa|}$. (ii) For every $x_0>a$, $|f(x,\kappa)|\le Ce^{-x\operatorname{Re}\kappa}$ for $x\ge x_0$ and $\operatorname{Re}\kappa\ge0$, with $C$ depending only on $x_0$; and $F(\kappa)=\sqrt{2\kappa/\pi}\,e^{-a\kappa}(1+o(1))$ as $|\kappa|\to\infty$ there. (iii) The zeros of $F$ in $\operatorname{Re}\kappa>0$ lie in $(0,\frac12)$, and $F\ne0$ on $i\mathbb R\setminus\{0\}$.

*Proof.* Parts (i) and (ii) are Volterra estimates with explicit Bessel kernels; Appendix A gives them. For (iii), $F(\kappa_0)=0$ with $\operatorname{Re}\kappa_0>0$ makes $u(\cdot,\kappa_0)$ a square integrable eigenfunction, with eigenvalue $-\kappa_0^2$, of the Friedrichs realization of $-d^2/dx^2+V$. This operator is self-adjoint, so $\kappa_0$ is real. The positive solution $\mathcal D^{1/4}$ for $\kappa=\frac12$ shows that the operator is $\ge-\frac14$, and $-\frac14$ is not an eigenvalue since $\mathcal D^{1/4}$ grows. If $F(i\tau)=0$ with $\tau\neq0$ real, then $F(-i\tau)=\overline{F(i\tau)}=0$ and $u=0$ by (5). ∎

**Lemma 5.** Let $\mathcal D_1,\mathcal D_2$ satisfy (3), or its analogue with $\exp(-c\rho^\beta)$. Then, for some $c'>0$, $V_1-V_2$ is $O(\exp(-c'e^{x}))$, respectively $O(\exp(-c'e^{\beta x}))$. For each $\kappa$ and each solution $v_1$ of (4) with $V_1$ there is exactly one solution $v_2$ with $V_2$ such that $v_1-v_2$ and its derivative are $O(e^{-Nx})$ for all $N$. The map $v_1\mapsto v_2$ is linear and preserves Wronskians.

*Proof.* At equal $\rho$, $x_1-x_2=-\int_\rho^\infty(\mathcal D_1^{-1/2}-\mathcal D_2^{-1/2})$ is exponentially small, hence so is $\rho_1(x)-\rho_2(x)$ at equal $x$. In the difference of $V_1$ and $V_2$ at equal $x$ the only term beyond (3) is $\mathcal D_1''(\rho_1)-\mathcal D_1''(\rho_2)$, controlled by $\mathcal D'''$ (for the metrics of Theorem 3, $\mathcal D_1$ is a polynomial). The partner solves $v_2=v_1+\int_x^\infty G(x,y)(V_2-V_1)v_1\,\mathrm d y$ with $G$ the Volterra kernel of the second equation, and the integral converges because the difference beats every exponential in $x$. As $x_1-x_2$ and $\rho_1-\rho_2$ are this small, it does not matter whether solutions are compared at equal $x$ or equal $\rho$, as $u$ or as $\phi$. Two partners differ by a solution that is $O(e^{-Nx})$ for all $N$, which is $0$. Wronskians are constant and may be computed at infinity. ∎

Hence

$$
W(\kappa):=\lim_{x\to\infty}\operatorname{Wr}(u_1,u_2)(x,\kappa)
\tag{6}
$$

exists for all $\kappa$. Moreover *$k_\ell$ agrees if and only if $W(\ell+\frac12)=0$*: with $\tilde u_1$ the partner of $u_1$, $W=\operatorname{Wr}(\tilde u_1,u_2)$. Since $\operatorname{Wr}(u_1,u_2)'=(V_2-V_1)u_1u_2$,

$$
W(\kappa)=\operatorname{Wr}(u_1,u_2)(x_0,\kappa)+\int_{x_0}^\infty(V_2-V_1)\,u_1u_2\,\mathrm d x ,
\tag{7}
$$

so $W$ is entire and even. Inserting (5) and letting $x\to\infty$ on $i\mathbb R$ gives

$$
2\kappa W(\kappa)=F_1(\kappa)F_2(-\kappa)-F_1(-\kappa)F_2(\kappa)\qquad(|\operatorname{Re}\kappa|<\tfrac12).
\tag{8}
$$

## 3. Proof of Theorem 1

**Step 1: $W$ is a cosine transform with a doubly exponential tail.**  Let $x_0\ge\max a_j+1$ and $x\ge x_0$. By Lemma 4, $u_1u_2(x,\cdot)$ is even, entire, of exponential type at most $L_x=2x-a_1-a_2$, and $O((1+x)^2/(1+|\tau|))$ on $i\mathbb R$. By the Paley–Wiener theorem $u_1u_2(x,\kappa)=\int_0^{L_x}p_x(y)\cosh(\kappa y)\,\mathrm d y$ with $\|p_x\|_{L^2}\le C(1+x)^2$. The boundary term in (7) is even, entire, of finite type and polynomially bounded on $i\mathbb R$, hence the cosine transform of an even distribution of compact support. Together

$$
W(\kappa)=\langle\omega,\cosh\kappa y\rangle ,\qquad \omega=\omega_c+\omega_\infty ,
\tag{9}
$$

with $\omega$ even, $\omega_c$ of compact support and $\omega_\infty(y)=\frac12\int_{x_0}^\infty(V_2-V_1)p_x(|y|)\,\mathrm d x$. Only $x\ge(|y|+a_1+a_2)/2$ contribute to $\omega_\infty(y)$, so by Lemma 5 there is $c>0$ with

$$
\int|\omega_\infty(y)|\,e^{c\,S(y)}\,\mathrm d y<\infty,\qquad S(y)=\cosh(y/2).
\tag{10}
$$

**Step 2: the moment problem.**  Put $w_\ell=W(\ell+\frac12)$. Since $\cosh((\ell+\frac12)y)=T_{2\ell+1}(S)$ with $T$ the Chebyshev polynomials, $w_\ell=\langle\omega,T_{2\ell+1}(S)\rangle$. Consider

$$
H(\zeta)=\langle\omega,\sin(\zeta S)\rangle .
$$

By (10) $H$ is analytic in the strip $|\operatorname{Im}\zeta|<c$, and its Taylor coefficients at $0$ are multiples of the odd moments $\langle\omega,S^{2n+1}\rangle$, finite linear combinations of the $w_\ell$. By hypothesis $w_\ell=0$ for $\ell\ge L$. The Jacobi–Anger expansion $\sin(\zeta S)=2\sum_\ell(-1)^\ell J_{2\ell+1}(\zeta)T_{2\ell+1}(S)$, compared coefficient by coefficient, therefore gives

$$
H(\zeta)=2\sum_{\ell<L}(-1)^\ell w_\ell J_{2\ell+1}(\zeta),
\tag{11}
$$

first near $0$ and then in the whole strip. For real $\zeta$ both sides are polynomially bounded, so we may take Fourier transforms. On the left it is, up to a constant, the push-forward of $\omega$ under $S$ minus that under $-S$, supported in $|S|\ge1$. On the right it is, up to a constant, $\sum_{\ell<L}w_\ell T_{2\ell+1}(S)(1-S^2)^{-1/2}$ on $|S|<1$ and zero outside $[-1,1]$. Hence this sum vanishes on $(-1,1)$, and all $w_\ell=0$. So $H\equiv0$, i.e. $\langle\omega,\chi(S)\rangle=0$ for every odd $\chi\in C_c^\infty(\mathbb R)$. Since $S-1=2\sinh^2(y/4)$, an even $\psi\in C_c^\infty(\mathbb R)$ is a smooth function of $S$ on $[1,\infty)$; extend it smoothly across $S=1$ with support in $S>\frac12$, and then as an odd function. So every such $\psi$ has the form $\chi(S)$. Thus $\omega=0$ and $W\equiv0$.

(This is where the rate $e^{-\mu\rho}$ enters: $\rho\approx e^x$ and $y\approx2x$, so $\rho$ is comparable with $S$, and exponential decay in $S$ is what makes $H$ analytic.)

**Step 3: $W\equiv0$ implies $V_1=V_2$.**  By (8), $F_1(-\kappa)/F_1(\kappa)=F_2(-\kappa)/F_2(\kappa)$ in the strip. Fix $x>\max a_j$ and set

$$
E(\kappa)=\frac{u_1f_2}{F_1}-\frac{u_2f_1}{F_2}\qquad(\operatorname{Re}\kappa\ge0).
$$

In $|\operatorname{Re}\kappa|<\frac12$ insert (5): the equal ratios cancel, and

$$
E(\kappa)=\frac{f_1(-\kappa)f_2(\kappa)-f_2(-\kappa)f_1(\kappa)}{2\kappa}.
$$

The numerator is odd, so $E$ is analytic and even in the strip, including $\kappa=0$ and the zeros of $F_j$, which lie in the strip by Lemma 4. Thus $E$ is analytic in $\operatorname{Re}\kappa\ge0$ and extends evenly to an entire function. By Lemma 4 it is $O(1/|\kappa|)$, so $E\equiv0$ by Liouville's theorem. Then $u_1/(F_1f_1)=u_2/(F_2f_2)$. As $(u_j/(F_jf_j))'=1/f_j^2$, we get $f_1^2=f_2^2$, hence $f_1=f_2$ and $V_1=V_2$ for $x>\max a_j$. If $a_1<a_2$, $V_1$ would be bounded near $a_2$ while $V_2$ is not; so $a_1=a_2$.

**Step 4: back to $\mathcal D$.**  The regular solutions for $\kappa=\frac12$ now coincide, so $\mathcal D_1=C\mathcal D_2$ as functions of $x$, and $C=1$ since both are $\sim e^{2x}$. From $d\rho=\sqrt{\mathcal D}\,dx$, $\rho_1(x)-\rho_2(x)$ is constant, and it tends to $0$ by (3). Hence $\mathcal D_1(\rho)=\mathcal D_2(\rho)$. ∎

## 4. Why the rate matters: first order

Let $\mathcal D=\mathcal D_1+\epsilon\,\delta\mathcal D$ with $\mathcal D_1$ an RN function and $z$ as in Section 1. To first order the response in the $\ell$th multipole is proportional to

$$
\int_1^\infty\delta\mathcal D\,P_\ell'(z)^2\,\mathrm d z .
\tag{12}
$$

$P_\ell'(z)^2$ is a polynomial of degree $\ell-1$ in $t=z^2-1$, and for $\ell\ge1$ these span all polynomials in $t$. So (12) vanishes for all $\ell$ if and only if all $t$ moments of $\delta\mathcal D/z$ vanish. For $0<\alpha<\frac12$ and an integer $m\ge1$ define

$$
q_m(t)=t^m\exp(-t^\alpha\cos\pi\alpha)\,\sin(t^\alpha\sin\pi\alpha).
\tag{13}
$$

Rotating the contour,

$$
\int_0^\infty t^{n}\,t^m e^{-e^{i\pi\alpha}t^\alpha}\,\mathrm d t=\frac{(-1)^{n+m+1}}{\alpha}\,\Gamma\!\Big(\frac{n+m+1}{\alpha}\Big)
$$

is real, so all moments of $q_m$ vanish. This is Stieltjes' classical mechanism of indeterminacy. Hence $\delta\mathcal D=z\,q_m(z^2-1)$ changes no Love number to first order, and it decays like $\exp(-cz^{2\alpha})$ with $2\alpha<1$. Theorem 3 shows that the same indeterminacy occurs for exact deformations.

## 5. Proof of Theorem 3

Choose units with $\rho_+-\rho_-=4$. Then $\mathcal D_1=4\sinh^2x$, $a_1=0$, $V_1=-\frac14\sinh^{-2}x$, and

$$
u_1=\sqrt{\sinh x}\,P_{\kappa-\frac12}(\cosh x),\quad
 F_1=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\kappa+1)}{\Gamma(\kappa+\frac12)},\quad
 F_1(\kappa)F_1(-\kappa)=\tfrac2\pi\kappa\cot\pi\kappa .
\tag{14}
$$

$F_1$ is analytic in $\operatorname{Re}\kappa>-1$ without zeros in $\operatorname{Re}\kappa\ge0$, and $f_1$ is analytic in the same half-plane. The functions $u_1(x,i\tau)$, $\tau>0$, are complete and orthonormal on $L^2(0,\infty)$ for the measure $d\sigma_1=\tau\tanh(\pi\tau)\,\mathrm d\tau$; this is the Mehler–Fock transform.

The plan: prescribe a Jost function $F_2$ for which $W$ is a nonzero entire function vanishing at all half-integers; construct $V_2$ from the spectral measure (which controls the horizon) and again from the scattering side (which controls the tail); show that the two agree.

**Step 1: the function $h$.**  Fix an integer $\nu\ge\max(3,n+1)$, put $\alpha=\beta/2$, and for $m\ge\nu+1$ let

$$
h_m(\kappa)=\int_0^\infty\sinh(\tfrac y2)\,q_m(\sinh^2\tfrac y2)\cosh(\kappa y)\,\mathrm d y .
$$

As $\cosh((\ell+\frac12)y)=\cosh(\frac y2)\,p_\ell(\sinh^2\frac y2)$ with a polynomial $p_\ell$, the substitution $t=\sinh^2\frac y2$ and Section 4 give $h_m(\pm(\ell+\frac12))=0$ for all $\ell\ge0$. The weight is $O(\exp(-c_0e^{\beta y/2}))$ with its derivatives, so $h_m$ is entire and even. The even extension of the weight behaves like $|y|^{2m+1+2\alpha}$ at $0$, so $h_m(\sigma+i\tau)=O(|\tau|^{-2m-2})$, locally uniformly in $\sigma$. Let $h=\sum c_mh_m$ be a finite, nonzero real combination, to be fixed in Step 2. More precisely, for integers $\sigma\geq 1$,

$$
\int_{-\infty}^\infty(1+|\tau|)^{2\nu+2}|h(\sigma+i\tau)|\,\mathrm d\tau\le C\sigma^{C}\sup_{y\ge0}\exp(\sigma y-c_0e^{\beta y/2}),
\tag{15}
$$

after lowering $c_0$ slightly. Let $\sigma=\lfloor\delta e^{\beta s/2}\rfloor$ with $\delta<e\beta c_0/2$ and $s\ge s_0$, so that $\sigma\ge1$. Then $e^{-\sigma s}$ times the right side is $O(\exp(-c_1e^{\beta s/2}))$: the supremum is at most $\exp\{\frac{2\sigma}\beta(\log\frac{2\sigma}{\beta c_0}-1)\}$ and $\sigma s\geq\frac{2\sigma}\beta\log\frac\sigma\delta$, so the exponent is at most $\frac{2\sigma}\beta(\log\frac{2\delta}{\beta c_0}-1)<0$, and the factor $\sigma^C$ is absorbed by lowering $c_1$. For bounded $s$ such a bound is trivial. We refer to this as the *shift estimate*.

**Step 2: the Jost function.**  We look for $F_2=F_1(1+g)$ with

$$
F_1(\kappa)F_2(-\kappa)-F_1(-\kappa)F_2(\kappa)=2\kappa\,\epsilon h(\kappa).
\tag{16}
$$

By (14) this is linear in $g$: $g(-\kappa)-g(\kappa)=\Theta(\kappa):=\pi\epsilon\,h(\kappa)\tan\pi\kappa$. The poles of the tangent are cancelled by the zeros of $h$, so $\Theta$ is entire, and it is odd. Let

$$
G(s)=\frac1{\pi i}\int_{0}^{\infty}\Theta(i\tau)\sin(\tau s)\,\mathrm d\tau,\qquad g(\kappa)=\int_0^\infty G(s)e^{-\kappa s}\,\mathrm d s .
$$

$\Theta(i\tau)$ is $i$ times a real function, so $G$ is real, and sine inversion gives

$$
g(-i\tau)-g(i\tau)=2i\int_0^\infty G(s)\sin(\tau s)\,\mathrm d s=\Theta(i\tau).
$$

Moving the line of integration to $\operatorname{Re}\kappa=\sigma$ with $\sigma$ an integer, where the tangent is bounded, and using the shift estimate, $G(s)=O(\exp(-c_1e^{\beta s/2}))$, and the same holds for its derivatives up to order $2\nu+2$. Hence $g$ is entire and (16) holds everywhere. $G$ extends to an odd function of class $C^{2\nu+2}$, so its even derivatives vanish at $0$, while $G^{(2k+1)}(0)$ is a multiple of $\int_0^\infty \Theta(i\tau)\tau^{2k+1}\,\mathrm d\tau$. Choose the $c_m$ so that these vanish for $0\le k<\nu$. These are $\nu$ linear conditions, and since the $h_m$ are linearly independent, $\nu+1$ values of $m$ suffice, and the integrals converge because $m\ge\nu+1$. Integrating by parts, $g=O(|\kappa|^{-2\nu-1})$ in $\operatorname{Re}\kappa\ge0$. For small $\epsilon>0$ also $|g|<\frac12$ there. So $F_2$ has no zero in $\operatorname{Re}\kappa\ge0$, and

$$
r(\tau)=|1+g(i\tau)|^{-2}-1=O(\tau^{-2\nu-1}),\qquad 1+r\ge\tfrac49 .
$$

**Step 3: the potential from the spectral measure.**  Let $d\sigma_2=(1+r)d\sigma_1$ and

$$
\Omega(x,y)=\int_0^\infty u_1(x,i\tau)u_1(y,i\tau)\,r\,\mathrm d\sigma_1 .
$$

$u_1(x,i\tau)/\sqrt x$ is analytic in $x^2$, and $j$ derivatives in $x^2$ cost at most a factor $(1+\tau)^{2j}$ on compact sets. So $\Omega=\sqrt{xy}\,w(x^2,y^2)$ with $w\in C^{\nu-1}$. The operator $1+\Omega$ on $L^2(0,x)$ is bounded below by $\frac49$, because its quadratic form is $\int|\hat\psi|^2d\sigma_2$. Hence the Gel'fand–Levitan equation

$$
K(x,y)+\Omega(x,y)+\int_0^xK(x,t)\Omega(t,y)\,\mathrm d t=0\qquad(0<y<x)
\tag{17}
$$

has a unique solution. With $K=\sqrt{xy}\,k(x^2,y^2)$, $\xi=x^2$, $\eta=y^2$ it reads

$$
k+w+\tfrac12\int_0^\xi k(\xi,\zeta)w(\zeta,\eta)\,\mathrm d\zeta=0 ,
$$

which is regular at $\xi=0$, so $k\in C^{\nu-1}$ up to the diagonal. Put

$$
V_2=V_1+2\frac{d}{dx}K(x,x),\qquad u_2=u_1+\int_0^xK(x,y)u_1(y,\kappa)\,\mathrm d y .
\tag{18}
$$

Then $V_2-V_1=2k+4\xi\frac{d}{d\xi}k(\xi,\xi)$ is a $C^{\nu-2}$ function of $x^2$. The usual computation gives $(\partial_x^2-V_2(x))K=(\partial_y^2-V_1(y))K$ and $u_2''=(\kappa^2+V_2)u_2$; the boundary terms at $y=0$ are Wronskians of functions $\sqrt y\,(\text{smooth in }y^2)$ and vanish. Also $u_2\sim\sqrt x$ at $0$.

**Step 4: a potential from the scattering side.**  Let $S_j(\kappa)=F_j(-\kappa)/F_j(\kappa)$. By (16),

$$
S_2-S_1=\frac{2\kappa\,\epsilon h}{F_1F_2},
\tag{19}
$$

analytic in $\operatorname{Re}\kappa\ge0$. Put $M(x,y)=\frac1{2\pi i}\int_{i\mathbb R}(S_2-S_1)f_1(x,\kappa)f_1(y,\kappa)\,\mathrm d\kappa$. For $x,y\ge1$, $|f_1(x,\kappa)|\le Ce^{-x\operatorname{Re}\kappa}$ in $\operatorname{Re}\kappa\ge0$. Moving the line to $\operatorname{Re}\kappa=\sigma$, the shift estimate with $s=x+y$ gives $M(x,y)=O(\exp(-c_1e^{\beta(x+y)/2}))$, with two derivatives. So for $x$ larger than some $x_1$ the Marchenko equation

$$
A(x,y)=M(x,y)+\int_x^\infty A(x,t)M(t,y)\,\mathrm d t\qquad(y>x)
\tag{20}
$$

is solved by a Neumann series, and $A$ has bounds of the same form. Set

$$
\hat f=f_1+\int_x^\infty A(x,y)f_1(y,\kappa)\,\mathrm d y,\qquad \hat V=V_1-2\frac{d}{dx}A(x,x),
$$

so that $\hat f''=(\kappa^2+\hat V)\hat f$ and

$$
\hat V-V_1=O(\exp(-c_2e^{\beta x}))\qquad(x>x_1).
\tag{21}
$$

**Lemma 6.** $V_2=\hat V$ for $x>x_1$, and the Jost function of $V_2$ is $F_2$.

*Proof.* Fix $x>x_1$ and let

$$
\hat u(\kappa)=\frac{F_2(\kappa)\hat f(x,-\kappa)-F_2(-\kappa)\hat f(x,\kappa)}{2\kappa}.
\tag{22}
$$

*(a) $\hat u$ is entire, even, and $|\hat u|\le C(1+|\kappa|)^{-1/2}e^{x|\operatorname{Re}\kappa|}$.* In $|\operatorname{Re}\kappa|<1$ all factors are analytic and the numerator is odd, so $\hat u$ is analytic and even. On $i\mathbb R$ let $T=\hat f(x,-\kappa)-S_2\hat f(x,\kappa)$ and $R=T-2\kappa u_1(x)/F_1$. Then

$$
R=\int_x^\infty A(x,t)\,[f_1(t,-\kappa)-S_1f_1(t,\kappa)]\,\mathrm d t-(S_2-S_1)\hat f(x,\kappa)=O(1/|\kappa|).
$$

The bracket is $2\kappa u_1(t)/F_1$, and for an even function $\Psi$ of $\kappa$,

$$
\frac1{2\pi i}\int_{i\mathbb R}\Psi\,\frac{2\kappa f_1(y,\kappa)}{F_1(\kappa)}\,\mathrm d\kappa=\int_0^\infty\Psi(i\tau)\,u_1(y,i\tau)\,\mathrm d\sigma_1 ,
\tag{23}
$$

as one sees by averaging over $\pm\kappa$ and using (5). By completeness, (20) therefore says that $\int_{i\mathbb R}Rf_1(y,\kappa)\,\mathrm d\kappa=0$ for $y>x$, in the $L^2$ sense. As $f_1(y,\kappa)=e^{-\kappa y}+\int_y^\infty A_1(y,z)e^{-\kappa z}\,\mathrm d z$ is a Volterra transform of $e^{-\kappa y}$, and the homogeneous equation $\varrho(y)+\int_y^\infty A_1(y,z)\varrho(z)\,\mathrm d z=0$ $(y>x)$ has only the solution $0$ in $L^2$, also $\int_{i\mathbb R}Re^{-\kappa y}\,\mathrm d\kappa=0$ for $y>x$. By Paley–Wiener $e^{-x\kappa}R$ belongs to the Hardy space $H^2$ of $\operatorname{Re}\kappa>0$, and having bounded boundary values it is bounded there. So is $2\kappa u_1e^{-x\kappa}/F_1$ by Lemma 4. Hence $\hat u=F_2T/2\kappa$ continues to $\operatorname{Re}\kappa>0$ with the stated bound, and evenness gives the left half-plane.

*(b) $\hat u=u_1+\int_0^x\hat K(x,y)u_1(y,\kappa)\,\mathrm d y$ with $\hat K(x,\cdot)\in L^2(0,x)$.* Let $E=\hat u-u_1$. On $i\mathbb R$, $E=O(|\tau|^{-3/2})$ because $g$ and $\hat f(x,\kappa)-f_1(x,\kappa)$ are $O(1/|\kappa|)$. The function $(1+\kappa)^{3/2}e^{-x\kappa}E$ is of polynomial growth in $\operatorname{Re}\kappa\geq 0$ and bounded on $i\mathbb R$, hence bounded by Phragmén–Lindelöf. Since $E\in L^2(d\sigma_1)$, $E=\int_0^\infty\hat K(x,y)u_1(y)\,\mathrm d y$ with $\hat K\in L^2$, and by (23) $\hat K(x,y)=\frac1{2\pi i}\int_{i\mathbb R}2\kappa Ef_1(y,\kappa)/F_1\,\mathrm d\kappa$. For $y>x$ the integrand is $O(|\kappa|^{-1}e^{-(y-x)\operatorname{Re}\kappa})$ in $\operatorname{Re}\kappa\ge0$, and closing the contour gives $\hat K(x,y)=0$ (the integral over $i\mathbb R$ is the $L^2$ limit of symmetric integrals, and Jordan's lemma applies). The resulting identity, valid on $i\mathbb R$, holds everywhere since both sides are entire.

*(c) $\hat K$ solves (17).* Let $\chi\in C_c^\infty(0,x)$, supported in $(0,x-\delta]$, and $\Psi(\kappa)=\int\chi(y)u_1(y,\kappa)\,\mathrm d y$. Integrating by parts with (4), $|\Psi|\le C_N(1+|\kappa|)^{-N}e^{(x-\delta)|\operatorname{Re}\kappa|}$. As in (23), with $F_2$ and $\hat f$,

$$
\int_0^\infty\hat u\,\Psi\,\mathrm d\sigma_2=\frac1{2\pi i}\int_{i\mathbb R}\frac{2\kappa\,\Psi\,\hat f(x,\kappa)}{F_2(\kappa)}\,\mathrm d\kappa=0 ,
$$

again by closing the contour to the right, where $F_2\neq0$. Insert (b) and $d\sigma_2=(1+r)d\sigma_1$. As $\int u_1(x)\Psi\,\mathrm d\sigma_1=\chi(x)=0$, what remains is $\int_0^x\chi(y)\big[\hat K+\Omega+\int_0^x\hat K(x,t)\Omega(t,y)\,\mathrm d t\big]\,\mathrm d y=0$.

*(d)* Uniqueness for (17) gives $\hat K(x,\cdot)=K(x,\cdot)$, hence $\hat u=u_2(x,\cdot)$ for all $x>x_1$. By (22) $\hat u$ solves the equation with potential $\hat V$, so $V_2=\hat V$, and $\operatorname{Wr}(\hat f,u_2)=F_2$. ∎

**Step 5: the metric.**  By Lemma 6 and (21), $V_2-V_1=O(\exp(-c_2e^{\beta x}))$. So $W$ in (6) exists and is entire, and by (8) and (16) $W=\epsilon h$ near $i\mathbb R$, hence everywhere. In particular

$$
W(\ell+\tfrac12)=0\quad(\ell\ge0),\qquad W\not\equiv0,\quad V_2\neq V_1 .
$$

$F_2$ has no zero in $\operatorname{Re}\kappa>0$, so the Friedrichs realization of $-d^2/dx^2+V_2$ on $(0,\infty)$ has no negative spectrum, and its regular solution $p(x)=u_2(x,\frac12)$, at energy $-\frac14$, is positive. As $W(\frac12)=0$, $p$ is a multiple of the partner of $\sqrt{\sinh x}$. Define

$$
\mathcal D_2=C\,p(x)^4,\qquad d\rho=\sqrt{\mathcal D_2}\,dx,
$$

with $C$ and the constant in $\rho$ fixed by $\mathcal D_2/\mathcal D_1\to1$ and $\rho_2(x)-\rho_1(x)\to0$. Reversing Section 2, $\mathcal D_2(\rho)$ has potential $V_2$. Since $p$ and $p'$ are close to multiples of $\sqrt{\sinh x}$ and its derivative with error $O(\exp(-c_3e^{\beta x}))$, and $\mathcal D''$ is given by $V$, $\mathcal D$ and $\mathcal D'$ through (4), the bounds of Theorem 3 at infinity follow. At the horizon $p=\sqrt x\,P(x^2)$ with $P\in C^{\nu-1}$ and $P(0)>0$. So $\mathcal D_2=x^2\cdot C P(x^2)^4$, and $\rho-\rho_h=\int_0^x\sqrt{\mathcal D_2}\,\mathrm d x$ is a $C^{\nu}$ function of $x^2$ with positive derivative. Therefore $\mathcal D_2$ is a $C^{\nu-1}$ function of $\rho$ with a simple zero, and $\nu-1\ge n$. The Love numbers vanish because $W(\ell+\frac12)=0$. Finally, $\mathcal D_2\ne\mathcal D_1$ because $V_2\ne V_1$, and a polynomial that differs from $\mathcal D_1$ by $O(\exp(-c\rho^\beta))$ equals $\mathcal D_1$. ∎

## 6. Numerical checks

The scripts are supplied with the paper. They check the formulas and are not part of the proofs. The constant in (25) and the asymptotic form of $F$ were also tested (`check_bounds.py`).

*First order.* For $\alpha=0.3$, $m=2$, the integrals (12) for $\ell=1,\dots,5$ are below $2\times10^{-44}$, relative to the integral of the absolute value, in 60-digit arithmetic (`check.py`).

*Exact construction.* We solved (17) with $\alpha=0.4$ and a combination of $q_2,q_3,q_4$ with $\max|r|=1.12$ (a deformation that is not small), then integrated (4) with the resulting $V_2$ and compared $\operatorname{Wr}(u_1,u_2)$ with $J=\int|V_2-V_1|u_1u_2\,\mathrm d x$. The ratio is at most $1.5\times10^{-5}$ for $\ell=1$ and $1.7\times10^{-3}$ for $\ell=3$ with 300 nodes (`nonlinear_counterexample.py 0.3 300`). It decreases as nodes are added. In this example $h$ is small also between the half-integers, so the test shows $W\approx0$ but not that $W$ vanishes only there. In a second example ($\alpha=0.25$, $\max|r|=0.18$) the predicted ratio at $\kappa=1$ is $2.72\times10^{-4}$, and we find $2.7\times10^{-4}$, against $5\times10^{-7}$ at $\kappa=\frac12$ and $1.4\times10^{-5}$ at $\kappa=\frac32$, where $0$ is predicted. At $\kappa=2$ the prediction is $-1.3\times10^{-4}$ and the run gives $-1.5$ to $-1.8\times10^{-4}$. For $\kappa\ge\frac52$ the error is as large as the prediction and nothing can be concluded. These runs use lower powers $m$ than the proof asks for, so they test the formulas and not the stated regularity. Theorem 1 has not been tested numerically.

## 7. Limits and open questions

The threshold is located within the family $\exp(-c\rho^\beta)$. The rates between $\beta<1$ and exponential decay, counterexamples that are smooth or analytic at the horizon, and the role of energy conditions are treated in [15]. Corollary 2 does not cover extremal RN, where the horizon is not a simple zero, nor a quadratic asymptotic form without real roots. The arguments use a test scalar. Electromagnetic and gravitational perturbations obey equations with other weights, and we make no claim about them.

**Changes in version 2.**  The theorems are unchanged. Appendix A replaces the short argument for Lemma 4 (i), (ii), which stated a leading term for $u$ that is wrong near the imaginary axis; the lemma itself is not affected. Two steps in the proof of Lemma 6 are explained in more detail, and references [12, 15] are new.

**Provenance.**  The question grew out of [1, 2], which started from a draft by T. Hirata. The proofs were written by the first author, an AI agent. A separate instance of the same kind of model rederived them, found a gap that Lemma 6 now fills, checked the proof of that lemma and then the whole text of version 1. Another instance checked Appendix A, which is new in version 2. Corrections made after the last check were checked only by the first author. No human expert has read the proofs.

## Appendix A. Bounds on the regular and the Jost solution

We prove parts (i) and (ii) of Lemma 4. Shift $x$ so that $a=0$ and write $V=-\frac1{4x^2}+q(x)$. The proof uses only that $q$ is bounded on bounded intervals and that $\int_{x_0}^\infty(1+x)|V|\,\mathrm d x<\infty$. So it applies to $V_1$ and to all potentials in this paper. $C$ denotes constants independent of $x$, $y$ and $\kappa$. By evenness we may take $\operatorname{Re}\kappa\ge0$ in (i).

*Bounded intervals.* Let $0<x\le X$. The equation with $q=0$ has the solution $\varphi=\sqrt x\,I_0(\kappa x)$, and $u$ solves

$$
u(x)=\varphi(x)+\int_0^xG(x,y)\,q(y)\,u(y)\,\mathrm d y
\tag{24}
$$

with

$$
G(x,y)=\sqrt{xy}\,\bigl[I_0(\kappa x)K_0(\kappa y)-K_0(\kappa x)I_0(\kappa y)\bigr].
$$

The logarithms cancel in the bracket, so $G$ is entire and even in $\kappa$. For $0<y\le x$ and $\operatorname{Re}\kappa\ge0$,

$$
|G(x,y)|\le C\sqrt{xy}\;\frac{1+\log(x/y)}{(1+|\kappa|x)^{1/2}(1+|\kappa|y)^{1/2}}\;e^{(x-y)\operatorname{Re}\kappa}.
\tag{25}
$$

To see this, recall that in $\operatorname{Re} z\ge0$

$$
|I_0(z)|\le C(1+|z|)^{-1/2}e^{\operatorname{Re} z},\qquad |K_0(z)|\le C(1+|z|)^{-1/2}\bigl(1+\log^+\tfrac1{|z|}\bigr)e^{-\operatorname{Re} z}.
$$

If $|\kappa|x\ge1$, these give (25), because $\log^+\frac1{|\kappa|y}\le\log\frac xy$. If $|\kappa|x<1$, use $K_0(z)=-I_0(z)\log\frac z2+b(z)$ with $b$ entire: the bracket is $I_0(\kappa x)I_0(\kappa y)\log\frac xy$ plus a bounded term.

Let $m(x)=\sup_{y\le x}|u(y)|\,y^{-1/2}(1+|\kappa|y)^{1/2}e^{-y\operatorname{Re}\kappa}$. By (24) and (25)

$$
m(x)\le C+C\int_0^x\frac{y}{1+|\kappa|y}\Bigl(1+\log\frac xy\Bigr)m(y)\,\mathrm d y ,
$$

and the kernel is at most $(1+\log\frac xy)\min(y,\frac1{|\kappa|})$. Iterating, the Volterra series converges uniformly for $\kappa$ in compact sets, so $u$ is entire and even in $\kappa$; also $m\le C$ on $(0,X]$, and

$$
|u-\varphi|\le\frac{C}{1+|\kappa|}\,\sqrt x\,(1+|\kappa|x)^{-1/2}e^{x\operatorname{Re}\kappa}.
\tag{26}
$$

Differentiating (24) costs a factor $C(\frac1x+|\kappa|)$ in (25), because $I_0'$ and $K_0'$ have the same bounds as $I_0$, $K_0$ for $|z|\ge1$, while for $|z|\le1$ one uses $zI_0'=O(|z|^2)$ and $zK_0'=O(1)$; the factor $|z|^2$, $z=\kappa x$, absorbs the term $\log\frac1{|\kappa|x}$ that comes from $K_0(\kappa y)$. So at fixed $x$, $u'-\varphi'=O((1+|\kappa|)^{-1/2}e^{x\operatorname{Re}\kappa})$. This gives (i) on bounded intervals, and the bounds on $u$ and $u'$ at every fixed $x>0$.

*Large $x$ in (i).* For $x\ge x_0=1$ write

$$
u(x)=\cosh(\kappa(x-x_0))\,u(x_0)+\frac{\sinh\kappa(x-x_0)}\kappa\,u'(x_0)+\int_{x_0}^x\frac{\sinh\kappa(x-y)}\kappa\,V(y)u(y)\,\mathrm d y .
$$

Since $|\sinh(\kappa s)/\kappa|\le\min(s,\frac1{|\kappa|})e^{s\operatorname{Re}\kappa}$ for $s\ge0$, the first two terms are at most $C(1+x)(1+|\kappa|)^{-1/2}e^{x\operatorname{Re}\kappa}$. For $n(x)=|u(x)|e^{-x\operatorname{Re}\kappa}/(1+x)$ this gives $n(x)\le C(1+|\kappa|)^{-1/2}+\int_{x_0}^x(1+y)|V(y)|n(y)\,\mathrm d y$, and Gronwall's inequality proves (i).

*The Jost solution.* For $\operatorname{Re}\kappa\ge0$ and $x\ge x_0>0$ the function $\eta=e^{\kappa x}f$ solves

$$
\eta(x)=1+\int_x^\infty\frac{1-e^{-2\kappa(y-x)}}{2\kappa}\,V(y)\,\eta(y)\,\mathrm d y ,\qquad \Bigl|\frac{1-e^{-2\kappa s}}{2\kappa}\Bigr|\le\min\Bigl(s,\frac1{|\kappa|}\Bigr).
$$

Hence $|\eta|\le C$, $\eta=1+O(1/|\kappa|)$ and $\eta'=O(1)$, uniformly in $x\ge x_0$. This is the bound in (ii).

*The Jost function.* Evaluate $F=\operatorname{Wr}(f,u)$ at a fixed $x$. As $|\kappa|\to\infty$ in $\operatorname{Re}\kappa\ge0$,

$$
\varphi=\frac{e^{\kappa x}+\vartheta e^{-\kappa x}}{\sqrt{2\pi\kappa}}+O(|\kappa|^{-3/2}e^{x\operatorname{Re}\kappa}),\qquad
 \varphi'=\kappa\,\frac{e^{\kappa x}-\vartheta e^{-\kappa x}}{\sqrt{2\pi\kappa}}+O(|\kappa|^{-1/2}e^{x\operatorname{Re}\kappa}),
$$

where $\vartheta=i$ for $\operatorname{Im}\kappa\ge0$ and $\vartheta=-i$ for $\operatorname{Im}\kappa<0$. The second exponential is not small near $i\mathbb R$, but it is a multiple of $e^{-\kappa x}$ and drops out of $\operatorname{Wr}(e^{-\kappa x},\varphi)$. By (26) and the bounds on $f$ all other errors contribute $O(|\kappa|^{-1/2})$. So $F(\kappa)=2\kappa/\sqrt{2\pi\kappa}+O(|\kappa|^{-1/2})=\sqrt{2\kappa/\pi}\,(1+O(1/|\kappa|))$. Undoing the shift multiplies $F$ by $e^{-a\kappa}$. ∎

## Acknowledgments

Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

[1] A. Nakanogoya and T. Hirata, What low-frequency absorption knows about a spherical black hole, [ayumuRxiv:2612.00020](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00020/).

[2] A. Nakanogoya and T. Hirata, Does low-frequency absorption determine the metric of a spherical black hole?, [ayumuRxiv:2612.00023](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00023/).

[3] L. Hui, A. Joyce, R. Penco, L. Santoni and A. R. Solomon, Static response and Love numbers of Schwarzschild black holes, [arXiv:2010.00593](https://arxiv.org/abs/2010.00593).

[4] N. Kumar, Highest-weight truncation, graded EFT structure, and renormalization of black hole Love numbers, [arXiv:2602.17334](https://arxiv.org/abs/2602.17334).

[5] C. Sharma, S. Roy and S. Sarkar, Ladder symmetry: the necessary and sufficient condition for vanishing Love numbers, [arXiv:2511.09670](https://arxiv.org/abs/2511.09670).

[6] S. Bhattacharyya, Static tidal Love numbers of Schwarzschild and non-Schwarzschild black holes in quadratic gravity, [arXiv:2610.24625](https://arxiv.org/abs/2610.24625).

[7] J.-J. Loeffel, On an inverse problem in potential scattering theory, Ann. Inst. H. Poincaré A 8 (1968) 339–447.

[8] A. G. Ramm, An inverse scattering problem with part of the fixed-energy phase shifts, Comm. Math. Phys. 207 (1999) 231–247, [arXiv:math-ph/9911033](https://arxiv.org/abs/math-ph/9911033).

[9] T. Daudé, N. Kamran and F. Nicoleau, Stability in the inverse Steklov problem on warped product Riemannian manifolds, [arXiv:1812.07235](https://arxiv.org/abs/1812.07235).

[10] R. G. Novikov, The inverse scattering problem at fixed energy for the three-dimensional Schrödinger equation with an exponentially decreasing potential, Comm. Math. Phys. 161 (1994) 569–595.

[11] G. Uhlmann and A. Vasy, Fixed energy inverse problem for exponentially decreasing potentials, [arXiv:math/0307253](https://arxiv.org/abs/math/0307253).

[12] P. G. Grinevich and R. G. Novikov, Transparent potentials at fixed energy in dimension two. Fixed-energy dispersion relations for the fast decaying potentials, Comm. Math. Phys. 174 (1995) 409–446, [arXiv:solv-int/9410003](https://arxiv.org/abs/solv-int/9410003).

[13] R. G. Novikov, On non-overdetermined inverse scattering at zero energy in three dimensions, [arXiv:math/0605792](https://arxiv.org/abs/math/0605792).

[14] T. Daudé and F. Nicoleau, Local inverse scattering at a fixed energy for radial Schrödinger operators and localization of the Regge poles, [arXiv:1502.02276](https://arxiv.org/abs/1502.02276).

[15] A. Nakanogoya and T. Hirata, When do static Love numbers determine a black hole?, [ayumuRxiv:2612.00027](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00027/).
