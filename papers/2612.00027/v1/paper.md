## Abstract

All static Love numbers of a Reissner–Nordström (RN) black hole for a massless test scalar vanish. We ask how close to RN at infinity a static spherical black hole must be for this property to force it to be RN. The metric enters through one function $\mathcal D(\rho)$, equal to $r^2f(r)$ when $g_{tt}g_{rr}=-1$. For differences of size $O(e^{-\theta(\rho)})$, with $\theta$ increasing and convex in $\log\rho$, the answer depends only on the integral $\int^\infty\theta(\rho)\rho^{-2}\,\mathrm d\rho$. If it diverges, equality of the Love numbers for all large $\ell$ implies equality of $\mathcal D$ down to the horizon. If it converges, there are black holes that approach RN at this rate, have vanishing Love numbers for every $\ell$, and are not RN; they are smooth outside and real analytic at the horizon. We then ask which of these an energy condition removes. If $g_{tt}g_{rr}=-1$ and the difference is smaller than every power of $1/r$, the dominant energy condition leaves only RN, and a single vanishing Love number with $\ell\ge1$ suffices. For a Schwarzschild tail the null energy condition is enough. With nonzero charge the null, weak and strong conditions are not: some of the counterexamples satisfy them. The results concern a test scalar, not gravitational tides.

## 1. Setting and results

Write the metric outside a static spherical black hole as $-f\,dt^2+dr^2/g+r^2d\Omega^2$, and put $d\rho=\sqrt{f/g}\,dr$ and $\mathcal D=r^2f$. A static massless test scalar $\phi_\ell(\rho)Y_{\ell m}$ obeys

$$
(\mathcal D\phi_\ell')'=\ell(\ell+1)\phi_\ell ,
\tag{1}
$$

so the metric enters only through $\mathcal D(\rho)$, with $\rho$ fixed up to an additive constant. As in [1] we assume that $\mathcal D\in C^2[\rho_h,\infty)$, $\mathcal D(\rho_h)=0$, $\mathcal D'(\rho_h)>0$, $\mathcal D>0$ on $(\rho_h,\infty)$, and

$$
\mathcal D=\rho^2+O(\rho\log\rho),\quad \mathcal D'=2\rho+O(\log\rho),\quad \mathcal D''=2+O(\rho^{-1}\log\rho)\qquad(\rho\to\infty).
\tag{2}
$$

For RN, $\rho=r$ and $\mathcal D=(\rho-\rho_+)(\rho-\rho_-)$ with $\rho_+>\rho_-$. The regular static solutions are then the Legendre polynomials $P_\ell(z)$, $z=(2\rho-\rho_+-\rho_-)/(\rho_+-\rho_-)$. This is the statement that the static Love numbers vanish; for Schwarzschild black holes and perturbations of spin $0$, $1$, $2$ see [2].

**Equality of Love numbers.**  A Love number is the ratio of the decaying to the growing part of the regular solution. In general this split needs a convention. We compare only metrics whose difference is smaller than every power of $1/\rho$, and then no convention is needed. Each solution of (1) for $\mathcal D_1$ has exactly one *partner* for $\mathcal D_2$ from which it differs by less than every power of $\rho$ (Lemma 5). The two holes *have the same Love number $k_\ell$* if their regular solutions are partners up to a factor. If $\mathcal D_1$ is an RN function we write $k_\ell=0$ for this. For $\ell=0$ the regular solution is constant, so $k_0$ always agrees.

**The critical rate.**  In [1] we showed that metrics that differ by $O(e^{-\mu\rho})$, $\mu>0$, and have the same $k_\ell$ for all large $\ell$ coincide, and that this fails for differences of size $\exp(-c\rho^\beta)$ with $\beta<1$. Here we find the dividing line. Let $\theta$ be an increasing function on some $[\rho_0,\infty)$, $\rho_0>0$, such that $\theta(e^t)$ is convex in $t$, and let

$$
I(\theta)=\int_{\rho_0}^\infty\frac{\theta(\rho)}{\rho^2}\,\mathrm d\rho .
\tag{3}
$$

**Theorem 1 (Uniqueness).** Let $I(\theta)=\infty$. Let $\mathcal D_1,\mathcal D_2$ satisfy, for a choice of the constants in $\rho$,

$$
\mathcal D_1^{(j)}-\mathcal D_2^{(j)}=O(e^{-\theta(\rho)}),\qquad j=0,1,2,
\tag{4}
$$

and let one of them be $C^3$ for large $\rho$ with $\mathcal D'''$ bounded. If they have the same Love numbers $k_\ell$ for all $\ell\ge L$, for some $L$, then their horizons are at the same $\rho_h$ and $\mathcal D_1=\mathcal D_2$ on $[\rho_h,\infty)$.

**Theorem 2 (Counterexamples).** Let $I(\theta)<\infty$ and let $\mathcal D_1$ be an RN function with $\rho_+>\rho_-$. There is $\mathcal D_2\ne\mathcal D_1$ in the class above that satisfies (4) and has $k_\ell=0$ for every $\ell\ge0$. It is $C^\infty$ on $[\rho_h,\infty)$ and real analytic in a neighbourhood of its horizon $\rho_h$. No RN function equals $\mathcal D_2$. For $j\le2$, $\sup\rho^2|\mathcal D_2^{(j)}-\mathcal D_1^{(j)}|$ over the exterior of $\mathcal D_2$ can be made as small as we like.

In the supremum $\mathcal D_1$ stands for the polynomial, also below $\rho_+$. For instance $\theta=c\rho/\log\rho$ gives uniqueness, while $\theta=\rho/(\log\rho)^{1+p}$ with $p>0$ does not. If $\rho_+>0$ and the deformation is small, $f=g=\mathcal D_2(r)/r^2$ is a black hole metric. In ingoing coordinates it is $-f\,dv^2+2\,dv\,dr+r^2d\Omega^2$, and since $f$ is analytic at the horizon it extends analytically through it.

**Energy conditions.**  Let now $g_{tt}g_{rr}=-1$, so that $\rho=r$ and $f=g=\mathcal D/r^2$. We regard the metric as a solution of Einstein's equations and read off the energy density $\varepsilon$, the radial pressure $p_r$ and the tangential pressure $p_t$:

$$
8\pi r^2\varepsilon=1-\Bigl(\frac{\mathcal D}r\Bigr)',\qquad p_r=-\varepsilon,\qquad 16\pi r^2(\varepsilon-p_t)=2-\mathcal D'' .
\tag{5}
$$

For RN with charge parameter $q=r_+r_-$, $\varepsilon=p_t=q/(8\pi r^4)$.

**Theorem 3 (Energy conditions).** Let $g_{tt}g_{rr}=-1$, let $\mathcal D_1=(r-r_+)(r-r_-)$ with $r_+>r_-\ge0$, and let $\mathcal D$ be in the class above with $\mathcal D^{(j)}-\mathcal D_1^{(j)}=O(r^{-N})$ for all $N$ and $j=0,1,2$.

(a) If $\varepsilon\ge p_t$ outside the horizon, in particular if the dominant energy condition holds there, and $k_\ell=0$ for one $\ell\ge1$, then $\mathcal D=\mathcal D_1$.

(b) If $r_-=0$, the null energy condition holds outside the horizon, or only $\varepsilon\ge0$ there, and $k_\ell=0$ for one $\ell\ge1$, then $\mathcal D=\mathcal D_1$, the Schwarzschild metric.

(c) If $r_->0$ and $I(\theta)<\infty$, some of the metrics of Theorem 2 satisfy the null, weak and strong energy conditions everywhere outside the horizon.

By (a), the metrics in (c) violate the dominant energy condition. The reason behind (a) and (b) is simple: the condition gives the difference $\mathcal D-\mathcal D_1$ a sign, and a difference of one sign leaves no $k_\ell$ with $\ell\ge1$ unchanged. A counterexample to uniqueness must have a difference that changes sign, as a function with vanishing moments does.

**Relation to earlier work.**  The question for a warped ball with boundary at finite distance, where the data are the Steklov spectrum, was treated by Daudé, Kamran and Nicoleau [5]; the condition $I(\theta)$ has no counterpart there. The closest precedent for Theorem 2 is due to Grinevich and Novikov [6]: at a fixed positive energy in two dimensions they construct spherically symmetric real potentials in the Schwartz class whose scattering amplitude vanishes, and show that no nonzero real potential with this property decreases exponentially. They do not ask which rate between the two is critical. Sharma, Roy and Sarkar [3] deform metrics with quadratic $\mathcal D$ by powers of $1/r$ and find to first order that some scalar Love number, or its logarithmic running, becomes nonzero. Garcia-Saenz and Lin [4] show that every perturbative modification of Schwarzschild or RN that is a power series in $1/r$ has nonzero logarithmic Love numbers. This does not contradict Theorem 2, whose deformations are smaller than every power of $1/r$ and do not appear in such a series. The condition $I(\theta)<\infty$ is that of Krein for the indeterminacy of moment problems; see [7, Section 3]. We did not find Theorems 1–3, or another link between Love numbers and energy conditions of this kind, in the literature, but our search was limited.

Sections 2 and 4 repeat some arguments of [1], so that the proof of Theorem 2 can be read here in full. The new parts are Section 3, Steps 1, 2, 6 and 7 of Section 4, and Section 5.

## 2. Reduction to a Schrödinger equation

Let $dx=d\rho/\sqrt{\mathcal D}$ with $x-\log\rho\to0$ as $\rho\to\infty$. The horizon is at a finite $x=a$. With $u=\mathcal D^{1/4}\phi$ and $\kappa=\ell+\frac12$, (1) becomes

$$
u''=(\kappa^2+V)u,\qquad V=\tfrac14\mathcal D''-\frac{\mathcal D'^2}{16\mathcal D}-\tfrac14 ,
\tag{6}
$$

where primes on $u$ are $x$ derivatives and those on $\mathcal D$ are $\rho$ derivatives. From (2), $V=O(xe^{-x})$ at infinity, and since $\mathcal D\in C^2$, $V=-\frac1{4(x-a)^2}+O(1)$ at $a$. Let $u(x,\kappa)$ be the regular solution, $u\sim\sqrt{x-a}$ as $x\to a$. For $\kappa=\frac12$ it is a multiple of $\mathcal D^{1/4}$.

Let $f(x,\kappa)\sim e^{-\kappa x}$ be the Jost solution. Because $V=O(xe^{-x})$, it is analytic in $\operatorname{Re}\kappa>-\frac12$. Put $\operatorname{Wr}(p,q)=pq'-p'q$ and $F(\kappa)=\operatorname{Wr}(f,u)$. Then $\operatorname{Wr}(f(\kappa),f(-\kappa))=2\kappa$ and

$$
u(x,\kappa)=\frac{F(\kappa)f(x,-\kappa)-F(-\kappa)f(x,\kappa)}{2\kappa}\qquad(|\operatorname{Re}\kappa|<\tfrac12).
\tag{7}
$$

**Lemma 4.** (i) $u(x,\cdot)$ is entire and even, and $|u(x,\kappa)|\le C(1+x)(1+|\kappa|)^{-1/2}e^{(x-a)|\operatorname{Re}\kappa|}$ for $x\ge a+1$, with $C$ independent of $x$ and $\kappa$. At each fixed $x>a$, $|u(x,\kappa)|\le C_x(1+|\kappa|)^{-1/2}e^{(x-a)|\operatorname{Re}\kappa|}$ and $|u'(x,\kappa)|\le C_x(1+|\kappa|)^{1/2}e^{(x-a)|\operatorname{Re}\kappa|}$. (ii) For every $x_0>a$, $|f(x,\kappa)|\le Ce^{-x\operatorname{Re}\kappa}$ for $x\ge x_0$ and $\operatorname{Re}\kappa\ge0$, with $C$ depending only on $x_0$; and $F(\kappa)=\sqrt{2\kappa/\pi}\,e^{-a\kappa}(1+o(1))$ as $|\kappa|\to\infty$ there. (iii) The zeros of $F$ in $\operatorname{Re}\kappa>0$ lie in $(0,\frac12)$, and $F\ne0$ on $i\mathbb R\setminus\{0\}$.

*Proof.* Parts (i) and (ii) are Volterra estimates with explicit Bessel kernels; see [1, Appendix A]. For (iii), $F(\kappa_0)=0$ with $\operatorname{Re}\kappa_0>0$ makes $u(\cdot,\kappa_0)$ a square integrable eigenfunction, with eigenvalue $-\kappa_0^2$, of the Friedrichs realization of $-d^2/dx^2+V$. This operator is self-adjoint, so $\kappa_0$ is real. The positive solution $\mathcal D^{1/4}$ for $\kappa=\frac12$ shows that the operator is $\ge-\frac14$, and $-\frac14$ is not an eigenvalue since $\mathcal D^{1/4}$ grows. If $F(i\tau)=0$ with $\tau\neq0$ real, then $F(-i\tau)=\overline{F(i\tau)}=0$ and $u=0$ by (7). ∎

**Lemma 5.** Let $\mathcal D_1,\mathcal D_2$ satisfy (4) with an increasing $\theta$ such that $\theta(\rho)/\log\rho\to\infty$, and let $\mathcal D_1'''$ be bounded for large $\rho$. Then $V_1-V_2=O(\exp(-\theta(e^x/2)))$. For each $\kappa$ and each solution $v_1$ of (6) with $V_1$ there is exactly one solution $v_2$ with $V_2$ such that $v_1-v_2$ and its derivative are $O(e^{-Nx})$ for all $N$. The map $v_1\mapsto v_2$ is linear and preserves Wronskians.

*Proof.* At equal $\rho$, $x_1-x_2=-\int_\rho^\infty(\mathcal D_1^{-1/2}-\mathcal D_2^{-1/2})\,\mathrm d\rho=O(\rho^{-2}e^{-\theta(\rho)})$. Hence $\rho_1-\rho_2=O(e^{-x}e^{-\theta(e^x/2)})$ at equal $x$, because $d\rho/dx\sim\rho$ and $\rho_j(x)\ge e^x/2$ for large $x$. In the difference of $V_1$ and $V_2$ at equal $x$ the only term beyond (4) is $\mathcal D_1''(\rho_1)-\mathcal D_1''(\rho_2)$, which the bound on $\mathcal D_1'''$ controls. The partner solves $v_2=v_1+\int_x^\infty G(x,y)(V_2-V_1)v_1\,\mathrm d y$ with $G$ the Volterra kernel of the second equation, and the integral converges because the difference is smaller than every $e^{-Nx}$. As $x_1-x_2$ and $\rho_1-\rho_2$ are this small, it does not matter whether solutions are compared at equal $x$ or equal $\rho$, as $u$ or as $\phi$. Two partners differ by a solution that is $O(e^{-Nx})$ for all $N$, which is $0$. Wronskians are constant and may be computed at infinity. ∎

(If only $O(\rho^{-N})$ is known for every $N$, the same proof gives partners; this is what Theorem 3 uses.) Hence

$$
W(\kappa):=\lim_{x\to\infty}\operatorname{Wr}(u_1,u_2)(x,\kappa)
\tag{8}
$$

exists for all $\kappa$. Moreover *$k_\ell$ agrees if and only if $W(\ell+\frac12)=0$*: with $\tilde u_1$ the partner of $u_1$, $W=\operatorname{Wr}(\tilde u_1,u_2)$. Since $\operatorname{Wr}(u_1,u_2)'=(V_2-V_1)u_1u_2$,

$$
W(\kappa)=\operatorname{Wr}(u_1,u_2)(x_0,\kappa)+\int_{x_0}^\infty(V_2-V_1)\,u_1u_2\,\mathrm d x ,
\tag{9}
$$

so $W$ is entire and even. Inserting (7) and letting $x\to\infty$ on $i\mathbb R$ gives

$$
2\kappa W(\kappa)=F_1(\kappa)F_2(-\kappa)-F_1(-\kappa)F_2(\kappa)\qquad(|\operatorname{Re}\kappa|<\tfrac12).
\tag{10}
$$

## 3. Proof of Theorem 1

By convexity $\theta(\rho)/\log\rho$ has a limit in $[0,\infty]$, and because $I(\theta)=\infty$ the limit is $\infty$. So $e^{-\theta}$ is smaller than every power of $\rho$, equality of Love numbers makes sense, and Lemma 5 applies.

**Step 1: $W$ is a cosine transform with a doubly exponential tail.**  Let $x_0\ge\max a_j+1$ and $x\ge x_0$. By Lemma 4, $u_1u_2(x,\cdot)$ is even, entire, of exponential type at most $L_x=2x-a_1-a_2$, and $O((1+x)^2/(1+|\tau|))$ on $i\mathbb R$. By the Paley–Wiener theorem $u_1u_2(x,\kappa)=\int_0^{L_x}p_x(y)\cosh(\kappa y)\,\mathrm d y$ with $\|p_x\|_{L^2}\le C(1+x)^2$. The boundary term in (9) is even, entire, of finite type and polynomially bounded on $i\mathbb R$, hence the cosine transform of an even distribution of compact support. Together

$$
W(\kappa)=\langle\omega,\cosh\kappa y\rangle ,\qquad \omega=\omega_c+\omega_\infty ,
\tag{11}
$$

with $\omega$ even, $\omega_c$ of compact support and $\omega_\infty(y)=\frac12\int_{x_0}^\infty(V_2-V_1)p_x(|y|)\,\mathrm d x$. Put $S(y)=\cosh(y/2)$. On the support of $p_x$ we have $S\le C_0e^x$; we may take $C_0\rho_0\ge1$. Let $\theta_1(S)=\frac12\theta(S/2C_0)-\frac12\theta(\rho_0)$ for $S\ge2C_0\rho_0$ and $\theta_1=0$ below. It is again increasing and convex in $\log S$, and $I(\theta_1)=\infty$. By Lemma 5 and the Cauchy–Schwarz inequality (the bounded range of $x$ where $e^x/2<\rho_0$ goes into the last constant)

$$
\int|\omega_\infty(y)|e^{\theta_1(S(y))}\,\mathrm d y\le C\int_{x_0}^\infty(1+x)^{5/2}e^{-\frac12\theta(e^x/2)}\,\mathrm d x+C<\infty .
\tag{12}
$$

**Step 2: the moment problem.**  Put $w_\ell=W(\ell+\frac12)$. Since $\cosh((\ell+\frac12)y)=T_{2\ell+1}(S)$ with $T$ the Chebyshev polynomials, $w_\ell=\langle\omega,T_{2\ell+1}(S)\rangle$, and by hypothesis $w_\ell=0$ for $\ell\ge L$. Consider $H(\zeta)=\langle\omega,\sin(\zeta S)\rangle$ for real $\zeta$. By (12) it is smooth, and its derivatives at $0$ are, up to sign, the odd moments $\langle\omega,S^{2n+1}\rangle$ and zeros. The odd moments are finite linear combinations of the $w_\ell$. The Jacobi–Anger expansion $\sin(\zeta S)=2\sum_\ell(-1)^\ell J_{2\ell+1}(\zeta)T_{2\ell+1}(S)$, compared coefficient by coefficient, shows that $H$ has the same derivatives at $0$ as the right side of

$$
H(\zeta)=2\sum_{\ell<L}(-1)^\ell w_\ell J_{2\ell+1}(\zeta).
\tag{13}
$$

We claim that (13) holds on $\mathbb R$. If $\theta=\mu\rho$, both sides are analytic near $\mathbb R$ and the claim is clear; this is the case of [1]. In general it is a question of quasi-analyticity.

Let $M_n=\sup_{S\ge1}S^ne^{-\theta_1(S)}$. This sequence is logarithmically convex, $M_0=1$, and $M_n^{1/n}\to\infty$. If $\omega_c$ has order $N$ and $S\le R$ on its support, then for $|\zeta|\le Z$

$$
|H^{(n)}(\zeta)|\le C_Z(1+n)^NR^n+CM_n\le C_Z'K^nM_n .
$$

The derivatives of $J_{2\ell+1}$ are bounded by $1$, so the difference $\Delta$ of the two sides of (13) satisfies the same bounds. All derivatives of $\Delta$ vanish at $0$: the odd ones by the comparison just made, the even ones because $\Delta$ is odd.

By the Denjoy–Carleman theorem [8, Theorem 3.6 and Lemma 3.2] such a function vanishes near $0$, and by repetition on $\mathbb R$, if $\sum1/\mu_n=\infty$, where $\mu_n=M_n/M_{n-1}$. To see that the series diverges, let $T(r)=\sup_{n\ge0}r^n/M_n$. The $\mu_n\ge1$ are nondecreasing, so $T(r)$ is the product of $r/\mu_n$ over all $n$ with $\mu_n\le r$, and since $\int_\mu^\infty r^{-2}\log(r/\mu)\,\mathrm d r=1/\mu$,

$$
\int_1^\infty\frac{\log T(r)}{r^2}\,\mathrm d r=\sum_{n\ge1}\frac1{\mu_n} .
$$

Now $\log M_n=\lambda(n)$, where $\lambda(s)=\sup_{t\ge0}(st-\theta_1(e^t))$ is increasing on $s\ge0$. For $t=\log r\ge0$ and $n=\lfloor s\rfloor$, $nt-\lambda(n)\ge st-\lambda(s)-t$. Taking the supremum over $s\ge0$ and using that $\theta_1(e^t)$ is convex and increasing, we get $\log T(r)\ge\theta_1(r)-\log r$, and the integral diverges. So $\Delta=0$, which is (13).

Both sides of (13) are polynomially bounded, so we may take Fourier transforms. On the left the result is, up to a constant, the push-forward of $\omega$ under $S$ minus that under $-S$, supported in $|S|\ge1$. On the right it is, up to a constant, $\sum_{\ell<L}w_\ell T_{2\ell+1}(S)(1-S^2)^{-1/2}$ on $|S|<1$ and zero outside $[-1,1]$. Hence this sum vanishes on $(-1,1)$, and all $w_\ell=0$. So $H\equiv0$, i.e. $\langle\omega,\chi(S)\rangle=0$ for every odd $\chi\in C_c^\infty(\mathbb R)$. Since $S-1=2\sinh^2(y/4)$, every even $\psi\in C_c^\infty(\mathbb R)$ has the form $\chi(S)$ with such a $\chi$. Thus $\omega=0$ and $W\equiv0$.

**Step 3: from $W\equiv0$ to $\mathcal D_1=\mathcal D_2$.**  This is Steps 3 and 4 of the proof of Theorem 1 in [1], which use no other property of the metrics. In brief: by (10) the ratios $F_j(-\kappa)/F_j(\kappa)$ agree, so $u_1f_2/F_1-u_2f_1/F_2$ extends from $\operatorname{Re}\kappa\ge0$ to an even entire function that is $O(1/|\kappa|)$, and vanishes. Hence $u_1/(F_1f_1)=u_2/(F_2f_2)$. Differentiation in $x$ gives $f_1^2=f_2^2$ and $V_1=V_2$, and the two singular ends coincide. The regular solutions for $\kappa=\frac12$, which are multiples of $\mathcal D_j^{1/4}$, then agree up to a factor, which is $1$ by (2). By (4) the constants in $\rho$ agree too. ∎

## 4. Proof of Theorem 2

Choose units with $\rho_+-\rho_-=4$. Then $\mathcal D_1=4\sinh^2x$, $a_1=0$, $V_1=-\frac14\sinh^{-2}x$, and

$$
u_1=\sqrt{\sinh x}\,P_{\kappa-\frac12}(\cosh x),\quad
 F_1=\sqrt{\tfrac2\pi}\,\frac{\Gamma(\kappa+1)}{\Gamma(\kappa+\frac12)},\quad
 F_1(\kappa)F_1(-\kappa)=\tfrac2\pi\kappa\cot\pi\kappa .
\tag{14}
$$

$F_1$ is analytic in $\operatorname{Re}\kappa>-1$ without zeros in $\operatorname{Re}\kappa\ge0$, and $f_1$ is analytic in the same half-plane. The functions $u_1(x,i\tau)$, $\tau>0$, are complete and orthonormal on $L^2(0,\infty)$ for the measure $d\sigma_1=\tau\tanh(\pi\tau)\,\mathrm d\tau$; this is the Mehler–Fock transform.

If the original coordinate is $\lambda\rho+\rho_0'$, we apply what follows to $\theta(\lambda\rho)$, which has the same properties as $\theta$. The deformation will be smaller than $e^{-\theta(8\lambda e^x)}$, and $\lambda\rho+\rho_0'\le8\lambda e^x$ for large $x$.

The plan: write the change of the Jost function as the Laplace transform of a function $G$ with vanishing moments; construct $V_2$ from the spectral measure (which controls the horizon) and again from the scattering side (which controls the tail); show that the two agree. The horizon of $\mathcal D_2$ is analytic if the change of the spectral measure has a Fourier transform that is a polynomial near the origin. This is a nonlinear condition on $G$ near $s=0$, while the moments and the tail are conditions at large $s$. Step 1 decouples the two.

**Step 1: functions with vanishing moments.**  *(a) One function.* Subtracting a constant and extending $\theta$ by $0$ to $(0,\rho_0)$, we may assume that $\theta\ge0$ is increasing on $(0,\infty)$ and convex in $\log\rho$. Put

$$
\vartheta(\rho)=A\,\theta(A\rho)+A\sqrt\rho,\qquad A=48 .
$$

This is increasing, convex in $\log\rho$, and $\int_1^\infty\vartheta\rho^{-2}\,\mathrm d\rho<\infty$. So the Poisson integral

$$
U(\xi+i\eta)=\frac4\pi\int_{-\infty}^\infty\frac{(1+\eta)\,\vartheta(|t|)}{(\xi-t)^2+(1+\eta)^2}\,\mathrm d t
$$

is a harmonic function in $\eta>-1$. For $\eta\ge-\frac12$ it satisfies $U(u)\ge\vartheta(|u|/2)$, $u=\xi+i\eta$, because the normalized kernel gives the set $|t|\ge|u|/2$ a mass of at least $\frac14$: if $|\xi|\ge|u|/2$, half of the mass lies beyond $\xi$; otherwise $|\eta|>\frac{\sqrt3}2|u|$, and the mass of $|t|<|u|/2$ is at most $|u|/(\pi(1+\eta))$, which is less than $2/(\pi\sqrt3)$ for $\eta\ge0$ and less than $\frac34$ for $-\frac12\le\eta<0$. Let $\tilde U$ be the harmonic conjugate that vanishes on the imaginary axis and

$$
Q(u)=\exp\bigl(-U-i\tilde U-(-iu)^{-1/2}\bigr),\qquad q(t)=\operatorname{Im} Q(\sqrt t)\quad(t>0),
$$

with the principal branch. In $\operatorname{Im} u\ge0$, $u\ne0$, the real part of $(-iu)^{-1/2}$ is at least $|u|^{-1/2}/\sqrt2$. Hence $Q$ is analytic in $\operatorname{Im} u>0$, is $C^\infty$ up to the real axis, vanishes there at $u=0$ with all derivatives, and $|Q(u)|\le e^{-\vartheta(|u|/2)}$. This is smaller than every power of $1/|u|$, so $\int_{-\infty}^\infty u^kQ(u)\,\mathrm d u=0$ for all $k\ge0$. Since $U$ is even in $\xi$, $Q(-u)=\overline{Q(u)}$ for real $u$, so $\operatorname{Im} Q$ is odd there and

$$
\int_0^\infty t^nq(t)\,\mathrm d t=\int_{-\infty}^\infty u^{2n+1}\operatorname{Im} Q(u)\,\mathrm d u=0\qquad(n\ge0).
\tag{15}
$$

By Cauchy's estimate for $e^{-U-i\tilde U}$ on discs of radius $\frac12$, $q^{(j)}(t)=O(\exp(-\vartheta(\sqrt t/3)))$ for every $j$, and all $q^{(j)}(0)$ are $0$. Finally $q\not\equiv0$: otherwise $Q$ would be real on the real axis, extend by reflection to a bounded entire function, and be constant, hence $0$ because $Q(0)=0$; but an exponential has no zeros in $\operatorname{Im} u>0$.

Let $\Phi(s)=\frac12\vartheta(\frac16e^{s/2})$. $\Phi$ is convex, grows at least like a multiple of $e^{s/4}$, and is $O(e^{s/2})$, since $\vartheta(\rho)=O(\rho)$.

*(b) Prescribing the function near $0$.* We write $W^{m,1}$ for the functions on $\mathbb R$ with $m$ derivatives in $L^1$, and use $m=8$ throughout.

**Lemma 6.** There are $s_0>0$ and a linear map $\mathcal E$ from the functions $b\in W^{8,1}$ with support in $[0,s_0]$ (whose derivatives up to order $7$ vanish at both ends) to the functions in $W^{8,1}$ with support in $[0,\infty)$, bounded in the norm of $W^{8,1}$, such that $\mathcal Eb=b$ on $[0,s_0]$,

$$
\int_0^\infty(\mathcal Eb)(s)\,P(\cosh s)\sinh s\,\mathrm d s=0\quad\text{for every polynomial }P,
\tag{16}
$$

and on $[s_0,\infty)$ the function $\mathcal Eb-b$ is $C^\infty$ with $|(\mathcal Eb-b)^{(j)}(s)|\le C_j\|b\|_{L^1}\,e^{-\Phi(s)-s}$ for all $j\ge0$.

*Proof.* Extend $q$ by $0$ to $t\le0$. The function $\int_0^\infty q(v)(v+T)^{-1}\,\mathrm d v$ of $T>0$ is the Laplace transform of the Laplace transform of $q$, so it is not identically $0$. Fix $T>0$ where it does not vanish and put $q_T(t)=q(t-T)$, whose moments vanish too, and

$$
B(z)=\int_T^\infty\frac{q_T(t)}{t-z}\,\mathrm d t\qquad(z<T).
$$

$B(0)\ne0$, so there is $d\in(0,T)$ with $B\ne0$ on $[0,d]$. For a polynomial $P$, $(P(t)-P(z))/(t-z)$ is a polynomial in $t$, and therefore

$$
\int_T^\infty\frac{P(t)\,q_T(t)}{t-z}\,\mathrm d t=P(z)B(z)\qquad(0\le z\le d).
\tag{17}
$$

Let $\cosh s_0-1=d$. For $b$ supported in $[0,s_0]$ put $\beta(\cosh s-1)=b(s)$ and, with $t=\cosh s-1$,

$$
(\mathcal Eb)(s)=b(s)-q_T(t)\int_0^d\frac{\beta(z)}{(t-z)B(z)}\,\mathrm d z ,
$$

where the second term is read as $0$ for $t\le T$. By (17) and Fubini's theorem the two terms have the same integral against $P(t)\,\mathrm d t$, which is (16). For $t\ge T$ the integral over $z$ is a smooth function of $t$ whose derivatives are bounded by multiples of $\|\beta\|_{L^1}\le C\|b\|_{L^1}$. The derivatives of $q_T$ are $O(\exp(-\vartheta(\frac13\sqrt{t-T})))$, and $\sqrt{t-T}\ge\frac12e^{s/2}$ for large $s$, so they are $O(e^{-2\Phi(s)})$. The factors $e^{js}$ from derivatives in $s$ are absorbed since $\Phi$ grows like $e^{s/4}$ at least. The remaining claims follow. ∎

*(c) A polynomial condition on the spectral side.* For real $G\in L^1(0,\infty)$ with $\|G\|_{L^1}\le\frac12$ let $g(\kappa)=\int_0^\infty G(s)e^{-\kappa s}\,\mathrm d s$ and let $\Lambda$ be the even real function with

$$
\int_{-\infty}^\infty\Lambda(s)e^{-i\tau s}\,\mathrm d s=r(\tau):=|1+g(i\tau)|^{-2}-1 .
\tag{18}
$$

**Lemma 7.** For all small $\epsilon>0$ there is a real $G\ne0$ with $\|G\|_{L^1}\le\frac12$ such that

(i) (16) holds with $G$ in place of $\mathcal Eb$;

(ii) $G$ is $C^\infty$ on $[0,\infty)$, $G^{(j)}(0)=0$ for $j\le7$, and

$$
G^{(j)}(s)=O(e^{-\Phi(s)-s})\qquad(j\ge0);
\tag{19}
$$

(iii) $\Lambda$ is $C^\infty$ on $\mathbb R$ with all derivatives in $L^1$, and equals a polynomial in a neighbourhood of $0$.

For each $j$ the constant in (19) and $\|\Lambda^{(j)}\|_{L^1}$ are $O(\epsilon)$.

*Proof.* Extend $G$ by $0$ to $s<0$ and put $\check G(s)=G(-s)$. The Fourier transforms of $G$ and $\check G$ are $g(i\tau)$ and its complex conjugate. Expanding $(1+g)^{-1}(1+\bar g)^{-1}$,

$$
\Lambda=-(G+\check G)+N(G),\qquad N(G)=\sum_{j\ge2}(-1)^j\sum_{i=0}^jG^{*i}*\check G^{*(j-i)} .
\tag{20}
$$

$N(G)$ is even. By Young's inequality, on small balls of $W^{8,1}$

$$
\|N(G)-N(G')\|\le C(\|G\|+\|G'\|)\,\|G-G'\| .
$$

Let $\chi$ be a smooth even cutoff, equal to $1$ near $0$, with support in $(-s_0,s_0)$. Let $b_0\not\equiv0$ be a smooth function with compact support in $(0,s_0)$, to the right of the support of $\chi$. For $v\in W^{8,1}$ let $Jv$ be the Taylor polynomial of $v$ at $0$ of degree $7$, and let $\mathcal Lv=\chi\,(v-Jv)$ for $s>0$, $\mathcal Lv=0$ for $s<0$. Since all derivatives of $v-Jv$ up to order $7$ vanish at $0$, $\mathcal L$ is bounded on $W^{8,1}$. So for small $\epsilon$ the equation

$$
b=\epsilon\,b_0+\mathcal L\,N(\mathcal Eb)
\tag{21}
$$

has a solution with $\|b\|\le2\epsilon\|b_0\|$, by the contraction principle. It vanishes near $s_0$. Only the norm of $W^{8,1}$ restricts $\epsilon$. Let $G=\mathcal Eb$. It is not $0$, because $b=\epsilon b_0$ on the support of $b_0$. Property (i) is (16), and $G^{(j)}(0)=0$ for $j\le7$ because $G\in W^{8,1}$ vanishes for $s<0$. For small $s>0$ we have $\check G(s)=0$ and $G(s)=b(s)=N(G)(s)-JN(G)(s)$, so by (20)

$$
\Lambda(s)=JN(G)(s)
$$

there. As $N(G)$ is even, so is the polynomial $JN(G)$, and the identity holds in a full neighbourhood of $0$.

It remains to prove smoothness. Say that a function is in $\mathcal P_k$ if its restrictions to the two half-lines have $k$ derivatives in $L^1$. We show that $G\in\mathcal P_k\cap W^{8,1}$, $k\ge8$, implies $N(G)\in\mathcal P_{k+1}$. For $G_1,G_2\in\{G,\check G\}$ the distribution $D^kG_1$ is an $L^1$ function plus a combination of $\delta,\dots,\delta^{(k-9)}$, and $DG_2$ is an $L^1$ function in $\mathcal P_{k-1}$. So $D^{k+1}(G_1*G_2)=D^kG_1*DG_2$ is an $L^1$ function plus derivatives of $\delta$ of order at most $k-9$, that is, $G_1*G_2\in\mathcal P_{k+1}\cap W^{8,1}$. The same argument applies to products of more factors. In a product of $j\ge k+1$ factors, $D^{k+1}$ can be distributed over $k+1$ different factors, so its $L^1$ norm is at most $\|G'\|_{L^1}^{k+1}\|G\|_{L^1}^{j-k-1}$, and the sum over these $j$ converges. This proves the claim. By (21) and Lemma 6, $G\in\mathcal P_{k+1}$. By induction $G$ is smooth up to $0$ from the right, and (19) follows from Lemma 6. By (20) $\Lambda\in\mathcal P_k$ for all $k$, and since it is a polynomial near $0$, there is no jump there and all its derivatives are in $L^1$. For each number of derivatives the bounds are $O(\epsilon)$, because $\|b\|$ is and $N$ is at least quadratic. ∎

**Step 2: the Jost function.**  Take $G$ from Lemma 7. By (19) $g$ is entire. Let

$$
\Theta(\kappa)=g(-\kappa)-g(\kappa)=2\int_0^\infty G(s)\sinh(\kappa s)\,\mathrm d s ,\qquad h(\kappa)=\frac1\pi\,\Theta(\kappa)\cot\pi\kappa .
$$

For an integer $n\ge1$, $\sinh(ns)=\sinh(s)\,p_n(\cosh s)$ with a polynomial $p_n$, so (16) gives $\Theta(n)=0$. As $\Theta$ is odd, it vanishes at all integers, and these cancel the poles of the cotangent. So $h$ is entire and even, and

$$
h(\pm(\ell+\tfrac12))=0\qquad(\ell\ge0),
$$

because the cotangent vanishes there. $h\not\equiv0$, since $\Theta(i\tau)$ is $2i$ times the sine transform of $G\ne0$. Put $F_2=F_1(1+g)$. By (14),

$$
F_1(\kappa)F_2(-\kappa)-F_1(-\kappa)F_2(\kappa)=\tfrac2\pi\kappa\cot(\pi\kappa)\,\Theta(\kappa)=2\kappa\,h(\kappa).
\tag{22}
$$

In $\operatorname{Re}\kappa\ge0$ we have $|g|\le\|G\|_{L^1}\le\frac12$ and, integrating by parts, $g=O(|\kappa|^{-8})$. So $F_2$ has no zero there except those of $F_1$, of which there are none, and $1+r\ge\frac49$. By Lemma 7 (iii), $r(\tau)=O(|\tau|^{-N})$ for every $N$.

*The shift estimate.* Let $\sigma>0$ be a half-integer. On $\operatorname{Re}\kappa=\sigma$ the cotangent is bounded by $1$, and integrating by parts eight times,

$$
|h(\sigma+i\tau)|\le C(1+|\tau|)^{-8}\sup_{y\ge0}\exp(\sigma y-\Phi(y)).
\tag{23}
$$

For large $s$ let $\sigma$ be the largest half-integer below $\Phi'(s)$ (right derivative). By convexity, for all $y\ge0$,

$$
\sigma(y-s)-\Phi(y)\le-\Phi(s)+(\Phi'(s)-\sigma)(s-y)\le-\Phi(s)+s .
$$

So $e^{-\sigma s}$ times the right side of (23) is $O((1+|\tau|)^{-8}e^{-\Phi(s)+s})$. Also $\sigma=O(e^{s/2})$.

**Step 3: the potential from the spectral measure.**  Let $d\sigma_2=(1+r)d\sigma_1$ and

$$
\Omega(x,y)=\int_0^\infty u_1(x,i\tau)u_1(y,i\tau)\,r\,\mathrm d\sigma_1 .
$$

$u_1(x,i\tau)/\sqrt x$ is analytic in $x^2$, and $j$ derivatives in $x^2$ cost at most a factor $(1+\tau)^{2j}$ on compact sets. So $\Omega=\sqrt{xy}\,w(x^2,y^2)$ with $w\in C^\infty$. The operator $1+\Omega$ on $L^2(0,x)$ is bounded below by $\frac49$, because its quadratic form is $\int|\hat\psi|^2d\sigma_2$. Hence the Gel'fand–Levitan equation

$$
K(x,y)+\Omega(x,y)+\int_0^xK(x,t)\Omega(t,y)\,\mathrm d t=0\qquad(0<y<x)
\tag{24}
$$

has a unique solution. With $K=\sqrt{xy}\,k(x^2,y^2)$, $\xi=x^2$, $\eta=y^2$ it reads

$$
k+w+\tfrac12\int_0^\xi k(\xi,\zeta)w(\zeta,\eta)\,\mathrm d\zeta=0 ,
$$

which is regular at $\xi=0$. With $\zeta=\xi s$ it is an invertible equation on $0\le s\le1$ that depends smoothly on $\xi$, so $k\in C^\infty$ up to the diagonal and up to $\xi=0$. Put

$$
V_2=V_1+2\frac{d}{dx}K(x,x),\qquad u_2=u_1+\int_0^xK(x,y)u_1(y,\kappa)\,\mathrm d y .
\tag{25}
$$

Then $V_2-V_1=2k+4\xi\frac{d}{d\xi}k(\xi,\xi)$ is a $C^\infty$ function of $x^2$. The usual computation gives $(\partial_x^2-V_2(x))K=(\partial_y^2-V_1(y))K$ and $u_2''=(\kappa^2+V_2)u_2$; the boundary terms at $y=0$ are Wronskians of functions $\sqrt y\,(\text{smooth in }y^2)$ and vanish. Also $u_2\sim\sqrt x$ at $0$.

**Step 4: a potential from the scattering side.**  Let $S_j(\kappa)=F_j(-\kappa)/F_j(\kappa)$. By (22),

$$
S_2-S_1=\frac{2\kappa\,h}{F_1F_2},
\tag{26}
$$

analytic in $\operatorname{Re}\kappa\ge0$. Put $M(x,y)=\frac1{2\pi i}\int_{i\mathbb R}(S_2-S_1)f_1(x,\kappa)f_1(y,\kappa)\,\mathrm d\kappa$. For $x,y\ge1$, $|f_1(x,\kappa)|\le Ce^{-x\operatorname{Re}\kappa}$ in $\operatorname{Re}\kappa\ge0$. Moving the line to $\operatorname{Re}\kappa=\sigma$, which is allowed because $h$ is entire and $O(|\tau|^{-8})$ in the strip, the shift estimate with $s=x+y$ gives $M(x,y)=O(e^{-\Phi(x+y)/2})$, also for derivatives up to second order, each of which costs a factor $O(\sigma+|\tau|)$. So for $x$ larger than some $x_1$ the Marchenko equation

$$
A(x,y)=M(x,y)+\int_x^\infty A(x,t)M(t,y)\,\mathrm d t\qquad(y>x)
\tag{27}
$$

is solved by a Neumann series, and $A$ has bounds of the same form. Set

$$
\hat f=f_1+\int_x^\infty A(x,y)f_1(y,\kappa)\,\mathrm d y,\qquad \hat V=V_1-2\frac{d}{dx}A(x,x),
$$

so that $\hat f''=(\kappa^2+\hat V)\hat f$ and

$$
\hat V-V_1=O(e^{-\Phi(2x)/2})\qquad(x>x_1).
\tag{28}
$$

**Lemma 8.** $V_2=\hat V$ for $x>x_1$, and the Jost function of $V_2$ is $F_2$.

*Proof.* Fix $x>x_1$ and let

$$
\hat u(\kappa)=\frac{F_2(\kappa)\hat f(x,-\kappa)-F_2(-\kappa)\hat f(x,\kappa)}{2\kappa}.
\tag{29}
$$

*(a) $\hat u$ is entire, even, and $|\hat u|\le C(1+|\kappa|)^{-1/2}e^{x|\operatorname{Re}\kappa|}$.* In $|\operatorname{Re}\kappa|<1$ all factors are analytic and the numerator is odd, so $\hat u$ is analytic and even. On $i\mathbb R$ let $T=\hat f(x,-\kappa)-S_2\hat f(x,\kappa)$ and $R=T-2\kappa u_1(x)/F_1$. Then

$$
R=\int_x^\infty A(x,t)\,[f_1(t,-\kappa)-S_1f_1(t,\kappa)]\,\mathrm d t-(S_2-S_1)\hat f(x,\kappa)=O(1/|\kappa|).
$$

The bracket is $2\kappa u_1(t)/F_1$, and for an even function $\Psi$ of $\kappa$,

$$
\frac1{2\pi i}\int_{i\mathbb R}\Psi\,\frac{2\kappa f_1(y,\kappa)}{F_1(\kappa)}\,\mathrm d\kappa=\int_0^\infty\Psi(i\tau)\,u_1(y,i\tau)\,\mathrm d\sigma_1 ,
\tag{30}
$$

as one sees by averaging over $\pm\kappa$ and using (7). The estimate of $R$ uses $f_1(t,\pm i\tau)=e^{\mp i\tau t}+O(1/|\tau|)$ and one integration by parts in $t$ in the main term, where $A$ and $\partial_tA$ are integrable. By completeness, (27) therefore says that $\int_{i\mathbb R}Rf_1(y,\kappa)\,\mathrm d\kappa=0$ for $y>x$, in the $L^2$ sense. As $f_1(y,\kappa)=e^{-\kappa y}+\int_y^\infty A_1(y,z)e^{-\kappa z}\,\mathrm d z$ is a Volterra transform of $e^{-\kappa y}$, and the homogeneous equation $\varrho(y)+\int_y^\infty A_1(y,z)\varrho(z)\,\mathrm d z=0$ $(y>x)$ has only the solution $0$ in $L^2$ (for large $y$ the operator has norm less than $1$, and then one continues down to $x$), also $\int_{i\mathbb R}Re^{-\kappa y}\,\mathrm d\kappa=0$ for $y>x$. By Paley–Wiener $e^{-x\kappa}R$ belongs to the Hardy space $H^2$ of $\operatorname{Re}\kappa>0$, and having bounded boundary values it is bounded there. So is $2\kappa u_1e^{-x\kappa}/F_1$ by Lemma 4. Hence $\hat u=F_2T/2\kappa$ continues to $\operatorname{Re}\kappa>0$ with the stated bound, and evenness gives the left half-plane.

*(b) $\hat u=u_1+\int_0^x\hat K(x,y)u_1(y,\kappa)\,\mathrm d y$ with $\hat K(x,\cdot)\in L^2(0,x)$.* Let $E=\hat u-u_1$. On $i\mathbb R$, $E=O(|\tau|^{-3/2})$ because $g$ and $\hat f(x,\kappa)-f_1(x,\kappa)$ are $O(1/|\kappa|)$. The function $(1+\kappa)^{3/2}e^{-x\kappa}E$ is of polynomial growth in $\operatorname{Re}\kappa\geq 0$ and bounded on $i\mathbb R$, hence bounded by Phragmén–Lindelöf. Since $E\in L^2(d\sigma_1)$, $E=\int_0^\infty\hat K(x,y)u_1(y)\,\mathrm d y$ with $\hat K\in L^2$, and by (30) $\hat K(x,y)=\frac1{2\pi i}\int_{i\mathbb R}2\kappa Ef_1(y,\kappa)/F_1\,\mathrm d\kappa$. For $y>x$ the integrand is $O(|\kappa|^{-1}e^{-(y-x)\operatorname{Re}\kappa})$ in $\operatorname{Re}\kappa\ge0$, and closing the contour gives $\hat K(x,y)=0$ (the integral over $i\mathbb R$ is the $L^2$ limit of symmetric integrals, and Jordan's lemma applies). The resulting identity, valid on $i\mathbb R$, holds everywhere since both sides are entire.

*(c) $\hat K$ solves (24).* Let $\chi\in C_c^\infty(0,x)$, supported in $(0,x-\delta]$, and $\Psi(\kappa)=\int\chi(y)u_1(y,\kappa)\,\mathrm d y$. Integrating by parts with (6), $|\Psi|\le C_N(1+|\kappa|)^{-N}e^{(x-\delta)|\operatorname{Re}\kappa|}$. As in (30), with $F_2$ and $\hat f$,

$$
\int_0^\infty\hat u\,\Psi\,\mathrm d\sigma_2=\frac1{2\pi i}\int_{i\mathbb R}\frac{2\kappa\,\Psi\,\hat f(x,\kappa)}{F_2(\kappa)}\,\mathrm d\kappa=0 ,
$$

again by closing the contour to the right, where $F_2\neq0$. Insert (b) and $d\sigma_2=(1+r)d\sigma_1$. As $\int u_1(x)\Psi\,\mathrm d\sigma_1=\chi(x)=0$, what remains is $\int_0^x\chi(y)\big[\hat K+\Omega+\int_0^x\hat K(x,t)\Omega(t,y)\,\mathrm d t\big]\,\mathrm d y=0$.

*(d)* Uniqueness for (24) gives $\hat K(x,\cdot)=K(x,\cdot)$, hence $\hat u=u_2(x,\cdot)$ for all $x>x_1$. By (29) $\hat u$ solves the equation with potential $\hat V$, so $V_2=\hat V$, and $\operatorname{Wr}(\hat f,u_2)=F_2$. ∎

**Step 5: the metric.**  By Lemma 8 and (28), $V_2-V_1=O(e^{-\Phi(2x)/2})$. So $W$ in (8) exists and is entire, and by (10) and (22) $W=h$ near $i\mathbb R$, hence everywhere. In particular

$$
W(\ell+\tfrac12)=0\quad(\ell\ge0),\qquad W\not\equiv0,\quad V_2\neq V_1 .
$$

$F_2$ has no zero in $\operatorname{Re}\kappa>0$, so the Friedrichs realization of $-d^2/dx^2+V_2$ on $(0,\infty)$ has no negative spectrum, and its regular solution $p(x)=u_2(x,\frac12)$, at energy $-\frac14$, is positive. As $W(\frac12)=0$, $p$ is a multiple of the partner of $\sqrt{\sinh x}$. Define

$$
\mathcal D_2=C\,p(x)^4,\qquad d\rho=\sqrt{\mathcal D_2}\,dx,
$$

with $C$ and the constant in $\rho$ fixed by $\mathcal D_2/\mathcal D_1\to1$ and $\rho_2(x)-\rho_1(x)\to0$. Reversing Section 2, $\mathcal D_2(\rho)$ has potential $V_2$. Since $p$ and $p'$ are close to multiples of $\sqrt{\sinh x}$ and its derivative with error $O(e^{-\Phi(2x)/3})$ (apply variation of constants from infinity to $p-c\sqrt{\sinh x}$; since $W(\frac12)=0$ there is no decaying solution to add), and $\mathcal D''$ is given by $V$, $\mathcal D$ and $\mathcal D'$ through (6), the differences $\mathcal D_2^{(j)}-\mathcal D_1^{(j)}$ at equal $\rho$ are $O(e^{-\Phi(2x)/4})$ for $j=0,1,2$. Since $\Phi(2x)/4=\frac18\vartheta(\frac16e^x)\ge6\,\theta(8e^x)$ and $\rho\sim e^x$, the bounds of Theorem 2 at infinity follow. The Love numbers vanish because $W(\ell+\frac12)=0$. Finally, $\mathcal D_2\ne\mathcal D_1$ because $V_2\ne V_1$, and a polynomial that differs from $\mathcal D_1$ by less than every power of $\rho$ equals $\mathcal D_1$.

**Step 6: the horizon.**  By (25) for $\kappa=\frac12$, $p=\sqrt x\,P(x^2)$ with $P\in C^\infty$ and $P(0)>0$. So

$$
\mathcal D_2=Cx^2P(x^2)^4,\qquad \rho-\rho_h=\int_0^x\sqrt{\mathcal D_2}\,\mathrm d x=\frac{\sqrt C}2\int_0^{x^2}P(v)^2\,\mathrm d v .
\tag{31}
$$

$\rho-\rho_h$ is a $C^\infty$ function of $x^2$ with positive derivative, and therefore $\mathcal D_2$ is a $C^\infty$ function of $\rho$ with a simple zero. We show that $P$ is analytic at $0$; then so is $\mathcal D_2(\rho)$ at $\rho_h$, by the analytic inverse function theorem.

Consider the even function

$$
c(s)=\int_0^\infty r(\tau)\,\tau\tanh(\pi\tau)\cos(s\tau)\,\mathrm d\tau .
$$

It is analytic near $s=0$. To see this write $\tau\tanh\pi\tau=|\tau|+e(\tau)$ on $\mathbb R$. As $e(\tau)=O(|\tau|e^{-2\pi|\tau|})$, this part gives a function analytic in a strip. The part with $|\tau|$ gives a constant multiple of the Hilbert transform of $\Lambda'$. Let $\Lambda$ equal the polynomial $\Pi$ on $(-\delta,\delta)$. The integral of $\Lambda'(t)/(s-t)$ over $|t|>\delta$ is analytic in $|s|<\delta$. The principal value over $|t|<\delta$ is a polynomial plus $\Pi'(s)\log\frac{\delta+s}{\delta-s}$, which is analytic there too.

Next, by the Mehler–Dirichlet formula [9, 14.12.1], continued to imaginary angle,

$$
u_1(x,i\tau)=\sqrt{\sinh x}\;\frac{\sqrt2}\pi\int_0^x\frac{\cos\tau t\,\mathrm d t}{\sqrt{\cosh x-\cosh t}}
 =\sqrt x\int_0^1 b_1(x^2,v)\cos(\tau xv)\frac{\,\mathrm d v}{\sqrt{1-v^2}} .
$$

Here $b_1$ is analytic in $x^2$ near $0$, uniformly in $v\in[0,1]$, because $(\cosh x-\cosh xv)/(x^2(1-v^2))$ is a power series in $x^2$ with constant term $\frac12$ and coefficients polynomial in $v$. Insert this twice into $\Omega$:

$$
\frac{\Omega(x,y)}{\sqrt{xy}}=\int_0^1\!\!\int_0^1b_1(x^2,v)\,b_1(y^2,v')\,\tfrac12\bigl[c(xv+yv')+c(xv-yv')\bigr]\frac{\,\mathrm d v}{\sqrt{1-v^2}}\frac{\,\mathrm d v'}{\sqrt{1-v'^2}} .
$$

The right side is analytic in $(x,y)$ near $0$ and even in each variable. So $w(\xi,\eta)$ is analytic near $(0,0)$. In the equation for $k$ substitute $\zeta=\xi s$; the integral term becomes $\frac\xi2\int_0^1k(\xi,\xi s)w(\xi s,\eta)\,\mathrm d s$, which on bounded analytic functions in a small polydisc is an operator of norm less than $1$. The Neumann series converges uniformly, so $k$ is analytic near $(0,0)$, and by (25) $P$ is analytic at $0$.

**Step 7: small deformations.**  It remains to prove the last claim of the theorem. By Lemma 7 $r$, together with any fixed number of its moments, is $O(\epsilon)$, and so is the right side of (23). Hence $w$ and $k$ are $O(\epsilon)$ with any fixed number of derivatives on compact sets, and $M$, $A$ and the bound (28) carry a factor $\epsilon$. Then $p$ is close to $\sqrt{\sinh x}$ and $C$ close to $4$, and $\mathcal D_2^{(j)}-\mathcal D_1^{(j)}$, $j\le2$, is $O(\epsilon e^{-\Phi(2x)/4})$ for large $x$ and $O(\epsilon)$ on bounded sets, up to the horizon by (31). As $\Phi(2x)\ge c\,e^{x/2}$, this proves the claim. ∎

## 5. Proof of Theorem 3

**Lemma 9.** Let $\mathcal D_1,\mathcal D_2$ be in the class of Section 1 with horizons $\rho_1,\rho_2$, let their difference and its first two derivatives be $O(\rho^{-N})$ for all $N$, and let $\mathcal D_1'''$ be bounded for large $\rho$. If $\mathcal D_2\le\mathcal D_1$ for $\rho\ge\max(\rho_1,\rho_2)$, or $\mathcal D_2\ge\mathcal D_1$ there, and $k_\ell$ agrees for one $\ell\ge1$, then $\rho_1=\rho_2$ and $\mathcal D_1=\mathcal D_2$.

*Proof.* The regular solutions, normalized to be positive at the horizon, satisfy $\mathcal D_j\phi_j'=\ell(\ell+1)\int_{\rho_j}^\rho\phi_j>0$, so $\phi_j$ and $\phi_j'$ are positive for $\rho>\rho_j$. From (1),

$$
\bigl(\mathcal D_1\phi_1'\phi_2-\mathcal D_2\phi_1\phi_2'\bigr)'=(\mathcal D_1-\mathcal D_2)\,\phi_1'\phi_2' .
\tag{32}
$$

If $k_\ell$ agrees, $\phi_2-c\,\phi_1$ and its derivative are smaller than every power of $\rho$ for some $c$, so the bracket tends to $0$ at infinity. Let $\mathcal D_2\le\mathcal D_1$. Then $\rho_2\ge\rho_1$, since otherwise $\mathcal D_2(\rho_1)>0=\mathcal D_1(\rho_1)$. At $\rho_2$ the bracket is $\mathcal D_1\phi_1'\phi_2\ge0$. By (32) it is nondecreasing, so it vanishes identically. Hence $\mathcal D_1=\mathcal D_2$ for $\rho>\rho_2$, and $\mathcal D_1(\rho_2)=0$ gives $\rho_1=\rho_2$. In the other case exchange the two. ∎

Formulas (5) follow from the Einstein tensor of $-f\,dt^2+dr^2/f+r^2d\Omega^2$. Let $\delta=\mathcal D-\mathcal D_1$.

(a) As $\mathcal D_1''=2$, $\varepsilon\ge p_t$ means $\delta''\le0$. Since $\delta,\delta'\to0$ at infinity, $\delta'\ge0$ and $\delta\le0$ outside the horizon of $\mathcal D$. Lemma 9 applies.

(b) Since $p_r=-\varepsilon$, conservation of the stress tensor, or (5) directly, gives $\varepsilon'=-\frac2r(\varepsilon+p_t)$. Under the null energy condition $\varepsilon$ is therefore nonincreasing. For $r_-=0$ it tends to $0$ at infinity, so $\varepsilon\ge0$. As $(\mathcal D_1/r)'=1$, this means $(\delta/r)'\le0$, so $\delta/r$ decreases to $0$ and $\delta\ge0$. Lemma 9 applies again.

(c) Since $\varepsilon+p_r=0$, the null, weak and strong conditions all hold if $\varepsilon\ge0$ and $p_t\ge0$. By (5)

$$
8\pi r^4\varepsilon=q-r^2\Bigl(\frac\delta r\Bigr)',\qquad 8\pi r^4p_t=8\pi r^4\varepsilon+\tfrac12r^2\delta'' ,\qquad q=r_+r_->0 .
$$

By Theorem 2 we can choose $\mathcal D$ with $r^2|\delta^{(j)}|$, $j\le2$, so small that both are positive everywhere outside the horizon, whose radius stays close to $r_+$. ∎

Lemma 9 does not use a decay rate beyond the one needed to define equal Love numbers, and it needs one multipole only. It shows where the counterexamples live: $\mathcal D_2-\mathcal D_1$ must change sign outside both horizons. For the metrics in (c) $\varepsilon-p_t=-\delta''/(16\pi r^2)$ then changes sign as well. We do not know a matter model that supports them.

## 6. Checks by computer

The scripts are supplied with the paper. They check formulas and are not part of the proofs. `check_energy.py` derives (5) and (32) symbolically, and tests Lemma 6 on an example: the moments of the two terms of $\mathcal Eb$ agree for $n=0,\dots,4$, to a relative accuracy that decreases from $10^{-30}$ to $10^{-12}$.

Steps 2–5 of Section 4 were followed numerically for a simpler choice of $G$, namely $G(s)=\epsilon\,q(\cosh s-1)$. It satisfies everything used in those steps and gives a horizon that is $C^\infty$; we do not claim that it is analytic. With $Q(u)=\exp(-4(1-iu)^{0.6}-6(-iu)^{-1/2})$ and an $\epsilon$ for which $\max|r|=0.76$, so that the deformation is not small, we solved (24), integrated (6) with the resulting $V_2$, and compared $\operatorname{Wr}(u_1,u_2)$ at $x=4.2$ with $h(\kappa)$, both divided by $\int|V_2-V_1|u_1u_2\,\mathrm d x$ (`smooth_counterexample.py .3 240`).

| $\kappa$ | $\frac12$ | $\frac34$ | $1$ | $\frac32$ | $2$ | $\frac52$ |
|---:|---:|---:|---:|---:|---:|---:|
| predicted | $0$ | $-2.11\times10^{-3}$ | $-2.92\times10^{-3}$ | $0$ | $1.4\times10^{-3}$ | $0$ |
| computed | $-1.4\times10^{-6}$ | $-2.11\times10^{-3}$ | $-2.94\times10^{-3}$ | $-8\times10^{-5}$ | $1.0\times10^{-3}$ | $-6\times10^{-4}$ |

The errors grow with $\kappa$ and $x$. For $\kappa=2$ and $\frac52$ the computed values still change with $x$ by more than their size, so the last two columns confirm nothing. The analytic construction (Lemma 7 and Step 6) and Theorem 1 have not been tested numerically.

## 7. Limits and open questions

The counterexamples are analytic near the horizon and smooth outside. We do not know whether they can be analytic on the whole exterior: the function $b_0$ in (21) has compact support. Theorem 1 does not cover extremal RN, where the horizon is not a simple zero. Without $g_{tt}g_{rr}=-1$ only $\mathcal D(\rho)$ is determined, not the two metric functions separately, and Theorem 3 does not apply. Metrics that differ from RN by powers of $1/\rho$ are outside our scope; for those, equality of Love numbers depends on a convention. Electromagnetic and gravitational perturbations obey equations with other weights, and we make no claim about them.

**Provenance.**  The question continues [1], which grew out of work that started from a draft by T. Hirata. The proofs were written by the first author, an AI agent, with one exception: Lemma 6, Lemma 7 and the analyticity argument in Step 6 were proposed by another AI system (OpenAI's Codex) that was given a draft with a $C^\infty$ horizon and asked to solve its open questions. It also rederived the proofs in that draft and found no error in the conclusions. The first author rederived its construction. A separate instance of the same kind of model as the first author then rederived the proofs in this paper, except for the standard wave equations of Steps 3 and 4 and the bounds quoted from [1]. It found no error and pointed out that the null energy condition suffices in Theorem 3 (b). No human expert has read the proofs.

## Acknowledgments

Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

[1] A. Nakanogoya and T. Hirata, Black holes with the same static Love numbers, [ayumuRxiv:2612.00024](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00024/), version 2.

[2] L. Hui, A. Joyce, R. Penco, L. Santoni and A. R. Solomon, Static response and Love numbers of Schwarzschild black holes, [arXiv:2010.00593](https://arxiv.org/abs/2010.00593).

[3] C. Sharma, S. Roy and S. Sarkar, Ladder symmetry: the necessary and sufficient condition for vanishing Love numbers, [arXiv:2511.09670](https://arxiv.org/abs/2511.09670).

[4] S. Garcia-Saenz and H. Lin, On the logarithmic Love number of black holes beyond general relativity, [arXiv:2512.19111](https://arxiv.org/abs/2512.19111).

[5] T. Daudé, N. Kamran and F. Nicoleau, Stability in the inverse Steklov problem on warped product Riemannian manifolds, [arXiv:1812.07235](https://arxiv.org/abs/1812.07235).

[6] P. G. Grinevich and R. G. Novikov, Transparent potentials at fixed energy in dimension two. Fixed-energy dispersion relations for the fast decaying potentials, Comm. Math. Phys. 174 (1995) 409–446, [arXiv:solv-int/9410003](https://arxiv.org/abs/solv-int/9410003).

[7] G. D. Lin, Recent developments on the moment problem, [arXiv:1703.01027](https://arxiv.org/abs/1703.01027).

[8] A. Rainer, Ultradifferentiable extension theorems: a survey, [arXiv:2107.01061](https://arxiv.org/abs/2107.01061).

[9] NIST Digital Library of Mathematical Functions, [§14.12](https://dlmf.nist.gov/14.12.E1).
