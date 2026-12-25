## 1. Setting and results

The two-dimensional thermal flux $\kappa^2/(48\pi)$ in the anomaly calculation of Shirasaka and Hirata [1] depends on the black hole only through its surface gravity. In four dimensions the zero-frequency absorption cross section of a neutral, minimally coupled massless scalar equals the horizon area [2]. We ask what else the low-frequency limit contains once the higher partial waves are included.

Write the exterior metric in areal radius $r=Ry$ as

$$
ds_{\rm spacetime}^2=f\,dt^2-\frac{R^2}{g}\,dy^2-R^2y^2d\Omega^2,
 \qquad f,g\to1 \quad(y\to\infty),
$$

with $R$ the outer horizon radius and simple zeros of $f,g$ at $y=1$. Put $W=\sqrt{f/g}$, $s=1+\int_1^y W(v)\,\mathrm d v$ and $D=y^2f$. The static Klein–Gordon equation is

$$
(D\phi_\ell')'=\ell(\ell+1)\phi_\ell,\qquad \phi_\ell(1)=1,\qquad D'(1)=4\pi RT_H=:d ,
\tag{1}
$$

with primes for $s$ derivatives; the normalization selects the regular branch. We work with the class $\mathcal D$ of real $D\in C^2[1,\infty)$ such that $D(1)=0$, $D'(1)>0$, $D>0$ on $(1,\infty)$ and

$$
D=s^2+O(s\log s),\quad D'=2s+O(\log s),\quad D''=2+O(s^{-1}\log s)\qquad(s\to\infty).
\tag{2}
$$

For $D\in\mathcal D$ the limit $A_\ell=\lim_{s\to\infty}s^{-\ell}\phi_\ell(s)>0$ exists, and $A_0=1$. RN has $D_0=(s-1)(s-1+d)$ with $0<d\le1$ and $A_\ell=\binom{2\ell}{\ell}d^{-\ell}$.

**Proposition 1 (Threshold absorption).** Let $f,g$ be $C^2$ up to $y=1$ with simple zeros there, and $f,g=1+O(1/y)$, $f',g'=O(1/y^2)$. Then $A_\ell$ exists, and for fixed $\ell$ (the limit $\omega\to0$ is always taken first, before $\ell$ varies) the absorption probability obeys

$$
\lim_{\omega\to0}\frac{\Gamma_\ell(\omega)}{\omega^{2\ell+2}}
 =\frac{4R^{2\ell+2}}{[(2\ell+1)!!]^2A_\ell^2}.
\tag{3}
$$

For Schwarzschild ($d=1$, $A_\ell=\binom{2\ell}\ell$) this is the known low-frequency formula [3]. The case $\ell=0$ gives the area. The remaining limits give $A_\ell$. The main results are the following.

**Theorem 2 (Nonlinear uniqueness).** Let $D_1,D_2\in\mathcal D$ and let $\mathcal L\subset\{1,2,\dots\}$ satisfy $\sum_{\ell\in\mathcal L}1/\ell=\infty$. If $A_\ell[D_1]=A_\ell[D_2]$ for all $\ell\in\mathcal L$, then $D_1=D_2$. In particular the temperature $d=4\pi RT_H$ need not be given in advance.

**Theorem 3 (Exact comparison).** Let $D_1,D_2\in\mathcal D$, $\ell\ge1$. Let $\phi_{1}$ be the regular solution for $D_1$ and $\chi_{2}$ the solution for $D_2$ with $\chi_{2}\sim s^{-\ell-1}$. Then

$$
(2\ell+1)\bigl(A_\ell[D_1]-A_\ell[D_2]\bigr)
 =\int_1^\infty(D_1-D_2)\,\phi_1'\,\chi_2'\,\mathrm d s ,
\tag{4}
$$

with $\phi_1'>0>\chi_2'$. Hence $D_1\ge D_2$, $D_1\ne D_2$, implies $A_\ell[D_1]<A_\ell[D_2]$ for every $\ell\ge1$.

**Theorem 4 (Second order in frequency).** Let two metrics satisfy the hypotheses of Proposition 1, with the same $R$ and the same $D\in\mathcal D$, and let their areal radii satisfy $y_1-y_2=O(s^{-2})$ at infinity. Then for every $\ell$

$$
\lim_{\omega\to0}\frac1{(\omega R)^2}\Bigl(\frac{\Gamma^{(1)}_\ell}{\Gamma^{(2)}_\ell}-1\Bigr)
 =\frac{2}{(2\ell+1)A_\ell}\int_1^\infty\frac{y_1^4-y_2^4}{D}\,\phi_\ell\chi_\ell\,\mathrm d s .
\tag{5}
$$

If the limits vanish for all $\ell\in\mathcal L$ with $\sum_{\mathcal L}1/\ell=\infty$, then $y_1=y_2$, and the two metrics coincide.

So $R$, the leading coefficients and the $O(\omega^2)$ coefficients of the ratios $\Gamma^{(1)}_\ell/\Gamma^{(2)}_\ell$ together distinguish any two metrics whose $y(s)$ agree up to $O(s^{-2})$. The condition $y_1-y_2=O(s^{-2})$ can be replaced by the existence of an expansion in $1/s$, if the lower orders in $\omega$ are used as well.

**Theorem 5 (Different tails).** Let two metrics satisfy the hypotheses of Proposition 1, with the same $R$ and the same $D\in\mathcal D$, and let

$$
y_j=s+\alpha_j+\beta_js^{-1}+O(s^{-2})\qquad(s\to\infty).
$$

Then for every $\ell\ge0$

$$
\lim_{\omega\to0}\frac1{\omega R}\Bigl(\frac{\Gamma^{(1)}_\ell}{\Gamma^{(2)}_\ell}-1\Bigr)=2\pi(\alpha_1-\alpha_2),
\tag{6}
$$

and if $\alpha_1=\alpha_2$, then

$$
\lim_{\omega\to0}\frac1{(\omega R)^2\log\frac1{\omega R}}\Bigl(\frac{\Gamma^{(1)}_\ell}{\Gamma^{(2)}_\ell}-1\Bigr)
 =\frac{8(\beta_1-\beta_2)}{2\ell+1}.
\tag{7}
$$

Consequently, if $\Gamma^{(1)}_\ell/\Gamma^{(2)}_\ell=1+o(\omega^2)$ for every $\ell\in\mathcal L$, $\sum_{\mathcal L}1/\ell=\infty$, then the two metrics coincide.

Since $f=D/y^2$, $R(\alpha_1-\alpha_2)$ is the difference $M_1-M_2$ of the masses, when they exist. The term (6) is not surprising: it is the first-order effect of the Gamow factor $1+2\pi M\omega+\dots$ of the effective Coulomb term $4M\omega^2/r$ in the wave equation (Coulomb parameter $-2M\omega$), the same for all $\ell$ at this order. What matters here is that the tails can be read off before the order $\omega^2$ is used. A second field makes the higher orders unnecessary: the leading limits of a test Maxwell field determine $f/r^2$ as a function of $\int\,\mathrm d r/(r\sqrt g)$, that is, the optical metric, and together with those of the scalar field the whole metric (Theorem 22). The ratio of the two limits is $(\ell+1)^2/\ell^2$ for every $\ell$ if and only if $f=g$ (Proposition 23). Axial gravitational waves, where the matter does not respond to them, do not determine the metric in the same way: explicit metrics, among them holes with a minimally coupled scalar field, have the same leading axial limits as Schwarzschild for all $\ell\ge2$ (Theorem 24).

**Corollary 6 (Einstein gravity).** Let the metric satisfy the hypotheses of Proposition 1 and $D\in\mathcal D$. If it solves Einstein's equations with radial and tangential pressures $p_r,p_t$ (units $G=c=1$, lengths in units of $R$), then

$$
D''(s)=2+16\pi y^2(p_r+p_t).
\tag{8}
$$

If $p_r+p_t\ge0$ outside the horizon, every limit (3) is at least its value for $D_0=(s-1)(s-1+d)$, which for $d\le1$ is the RN profile of the same $R$ and $T_H$. For a single $\ell\ge1$ equality forces $p_r+p_t\equiv0$. The numbers $R$ and $(A_\ell)_{\ell\in\mathcal L}$ determine $y^2(p_r+p_t)$ as a function of $s$.

If in addition the energy density $e$ satisfies $e\ge0$ at the horizon and $e+p_r\ge0$ outside, then $d=W(1)(1-8\pi e(1))\le1$, because $W'/W=4\pi y(e+p_r)/g\ge0$ in the variable $y$ and $W(\infty)=1$; so the comparison hole exists. For $d>1$ the comparison of the $A_\ell$ still holds, but $D_0$ has $Q^2=R^2(1-d)<0$.

**Plan.** Sections 2 and 3 prove Proposition 1 and Theorem 3. Sections 4–6 treat a small deviation from RN, and Section 7 applies the results to black holes with scalar hair or higher-curvature corrections. Section 9 treats nearly extremal black holes, and Section 10 a field coupled to the curvature. Sections 11 and 14 prove Theorems 2, 4 and 5. How well finitely many or inexact amplitudes determine $D$ is the subject of two appendices, Sections 16 and 17.

**Relation to earlier work.** Regge's complex angular momentum and the condition $\sum1/\ell=\infty$ are classical tools at fixed nonzero energy: Ramm [4] for compactly supported potentials, Daudé and Nicoleau [5] for the parameters $(M,Q^2,\Lambda)$ of de Sitter–RN from Dirac scattering, and Daudé, Gobin and Nicoleau [6] for the metric function of a class of spherical manifolds with two asymptotically hyperbolic ends. The radial Calderón problem in a ball, also a zero-energy problem, is treated through Hausdorff moments in [7], and stability for radial potentials in [9]; the Steklov spectrum of a ball with a radial conformally flat metric determines the metric [26]. Closest in setting is [8]: warped products with two ends and singular coefficients, with Dirichlet-to-Neumann data at the ends, at fixed frequency including zero. The technique of Step 2 below is in the line of Bennewitz's proof of the Borg–Marchenko theorem [10]; for inverse-square singular potentials see [11]. Low-frequency absorption by rotating holes is treated in [12]. Here the energy is zero, the space is asymptotically flat, the conductivity $D$ degenerates at the horizon, and the data are the real amplitudes $A_\ell$, without phases. Völkel, Konoplya and Kokkotas [13] instead use the frequency dependence of the transmission. Static scalar responses of corrected black holes are usually expressed by Love numbers, the coefficients of the decaying part of the static solution; they are computed for the cubic correction in [17]. The $A_\ell$ belong to the growing part. Low-frequency absorption with curvature-squared string corrections is studied in [19] for Callan–Myers–Perry holes in general dimension and $\ell=0$. We have not found Theorems 2–5, 22, 26, 30, 31 and 32, Corollary 6, the bounds of Theorem 10, Proposition 23, Proposition 13 in this generality or the ratios of Section 7 in the literature we searched.

## 2. Proof of the threshold formula

Use units $R=1$, $\varepsilon=\omega R$, and $dr_*=dy/\sqrt{fg}$. With $u=y\phi$,

$$
u''+(\varepsilon^2-V)u=0,\qquad V=\frac{L f}{y^2}+\frac{(fg)_y}{2y},\qquad L=\ell(\ell+1),
$$

primes now denoting $r_*$ derivatives. $V$ decays exponentially as $r_*\to-\infty$. Since $y=r_*+O(\log r_*)$, $U:=V-L/r_*^2=O(r_*^{-3}\log r_*)$ as $r_*\to\infty$. Let $u_\varepsilon\sim e^{-i\varepsilon r_*}$ be the ingoing solution at the horizon. The Volterra equation from $-\infty$ has kernel $\varepsilon^{-1}\sin(\varepsilon(r_*-r'))V(r')$, bounded by $|r_*-r'||V(r')|$, so $u_\varepsilon\to u_0=y\phi_\ell$ in $C^1$ on compact sets.

For $r=r_*\ge X$ take the free solutions $a=(2\ell+1)!!\,\varepsilon^{-\ell-1}\,\varepsilon r\,j_\ell(\varepsilon r)$ and $b=-\varepsilon^{\ell}\,\varepsilon r\,y_\ell(\varepsilon r)/(2\ell-1)!!$, normalized by $a\sim r^{\ell+1}$, $b\sim r^{-\ell}$ for $\varepsilon r\to0$, with constant Wronskian of modulus $2\ell+1$. They satisfy $|a|\le Cm$, $|b|\le Cn$ with

$$
m=\Bigl(\frac{r}{1+\varepsilon r}\Bigr)^{\ell+1},\qquad
 n=\Bigl(\frac{r}{1+\varepsilon r}\Bigr)^{-\ell},\qquad mn\le r,
$$

$n/m$ decreasing, and $C$ independent of $\varepsilon$. Write $u_\varepsilon=\alpha a+\beta b$ by variation of constants and $N=|\alpha|+|\beta|n/m$. Then $|\alpha'|\le C|U|rN$, and $|\beta'|\,n/m\le C|U|rN$. Gronwall's inequality gives $N\le CN(X)$ on $[X,\infty)$, and with $\delta_X=\int_X^\infty|U|r\,\mathrm d r\to0$,

$$
|\alpha(r)-\alpha(X)|\le CN(X)\delta_X,\qquad |\beta|\tfrac nm(r)\le|\beta|\tfrac nm(X)+CN(X)\delta_X .
$$

The same argument at $\varepsilon=0$ shows that $A_\ell$ exists. As $\varepsilon\to0$ at fixed $X$, $(\alpha,\beta n/m)(X)$ tends to $(A_\ell,0)+o_X(1)$, because $u_0\sim A_\ell r^{\ell+1}$ with the corresponding derivative. Therefore the incoming amplitude at infinity has modulus $\tfrac12(2\ell+1)!!\,\varepsilon^{-\ell-1}(A_\ell+o(1))$, by $\varepsilon\to0$ and then $X\to\infty$. The Wronskian identity $\Gamma_\ell=|{\rm incoming\ amplitude}|^{-2}$ gives (3). ∎

## 3. Proof of the comparison theorem and its corollary

Let $\ell\ge1$. As long as $\phi>0$, $D\phi'=L\int_1^s\phi>0$, so $\phi$ increases from $1$ and never vanishes; thus $\phi,\phi'>0$. The solution $\chi_2$ is positive near infinity with $D_2\chi_2'<0$ there. Since $(D_2\chi_2')'=L\chi_2$, going inwards $D_2\chi_2'$ decreases while $\chi_2>0$, and $\chi_2$ increases. So $\chi_2>0>\chi_2'$ on $(1,\infty)$. The Wronskian $D_2(\phi_2'\chi_2-\phi_2\chi_2')$ is constant, equal to $(2\ell+1)A_\ell[D_2]$ by the behaviour at infinity, and both terms are positive. Hence $0<-D_2\chi_2'\le(2\ell+1)A_\ell[D_2]$, which gives $\chi_2'=O((s-1)^{-1})$, $\chi_2=O(1+|\log(s-1)|)$ at the horizon, $D_2\phi_2'\chi_2\to0$ and $-D_2\chi_2'\to(2\ell+1)A_\ell[D_2]$. Next,

$$
\bigl[D_1\phi_1'\chi_2-\phi_1D_2\chi_2'\bigr]'=(D_1-D_2)\phi_1'\chi_2' .
$$

The bracket tends to $(2\ell+1)A_\ell[D_1]$ at infinity and to $(2\ell+1)A_\ell[D_2]$ at the horizon. The integral converges absolutely: near $s=1$, $D_1-D_2=O(s-1)$ and $\chi_2'=O((s-1)^{-1})$; at infinity the integrand is $O(s\log s\cdot s^{\ell-1}s^{-\ell-2})$. This proves Theorem 3.

For the corollary, write the metric as $\frac{D}{y^2}dt^2-R^2\frac{y^2}{D}ds^2-R^2y^2d\Omega^2$. Direct computation of the Einstein tensor gives $G^r{}_r+G^\theta{}_\theta=(D''-2)/(2y^2)$ in the sign convention where these are $8\pi p_r$, $8\pi p_t$ (signature $-{+}{+}{+}$); the derivatives of $y(s)$ cancel. This is (8). If $D''\ge2$, two integrations from $s=1$ give $D\ge D_0$, and Theorem 3 applies. Equality for one $\ell\ge1$ forces $D=D_0$. The last statement is Theorem 2. ∎

**Proposition 7 (One dipole number controls a one-signed deviation).** If $D_1\in\mathcal D$ and $D_1\ge D_0=(s-1)(s-1+d)$, then

$$
\int_1^\infty\frac{D_1-D_0}{D_1\,(s-1+d)(2s-2+d)}\,\mathrm d s\le\frac38\bigl(A_1[D_0]-A_1[D_1]\bigr).
$$

*Proof.* For $\ell=1$, $D_1\phi_1'=2\int_1^s\phi_1\ge2(s-1)$. With $z=1+2(s-1)/d$ the decaying RN solution is $\chi=12d^{-2}Q_1(z)$, and $Q_1=\sum_{k\ge0}z^{-2k-2}/(2k+3)$ gives $-Q_1'\ge\frac23\sum_kz^{-2k-3}=\frac{2}{3z(z^2-1)}=\frac{d^2}{6zD_0}$. Hence $-\chi'\ge4/(dzD_0)$ with $dz=2s-2+d$. Insert both bounds in (4). ∎

Under the hypotheses of Corollary 6 a dipole amplitude close to the RN value therefore forces $D$ to be close to $D_0$ in this weighted sense.

## 4. The linearized problem: a common kernel

Fix an RN profile $D_0=(s-1)(s-1+d)$ and $D=D_0+\eta H$ with $H(1)=H'(1)=0$ (area and temperature matched), $H\in C^2$, $H=O(s)$, $H'=O(1)$, $H''=O(1/s)$. Put

$$
z=1+2(s-1)/d,\qquad h(z)=-4H(s(z))/d^2,\qquad L=\ell(\ell+1).
$$

The regular RN solution is $P_\ell(z)$ and the decaying one is proportional to the Legendre function $Q_\ell(z)$, $Q_0=\frac12\log\frac{z+1}{z-1}$, with $(z^2-1)(P_\ell Q_\ell'-P_\ell'Q_\ell)=-1$. Dividing (4) by $\eta$ and letting $\eta\to0$ gives

$$
C_\ell:=\partial_\eta\log A_\ell\big|_0=-\int_1^\infty hP_\ell'Q_\ell'\,\mathrm d z .
\tag{9}
$$

(The regular solution converges with its derivative locally uniformly, and $|H\phi_\ell'\chi_\ell'|$ is dominated by a multiple of $s^{-2}$ uniformly in small $\eta$.)

The key to the linear inverse problem is to remove the coincident singularity before integrating the angular Green function. The underlying expansion is related to Heine's identity and the Legendre addition theorem (see also [14]).

**Lemma 8.** For $0<a<1$ define

$$
\begin{align}
K(z,a)&=\frac{(2-a)z^2-a(2a-1)}
 {8(1-a)^{3/2}(z^2-a)^{5/2}},&
 \rho(a)&=\int_1^\infty h(z)K(z,a)\,\mathrm d z .\tag{10}
\end{align}
$$

The signed measure $\,\mathrm d\mu=(1-a)\rho(a)\,\mathrm d a$ has finite total variation, and

$$
C_\ell=\int_0^1 [1-P_\ell(2a-1)]\rho(a)\,\mathrm d a .
\tag{11}
$$

*Proof.* For $1<z<w$ and $-1\le t\le1$ put

$$
G(z,w,t)=(z^2+w^2-2zwt-1+t^2)^{-1/2}.
$$

Its Legendre projection $\tfrac12\int_{-1}^1P_\ell(t)G\,\mathrm d t$ equals $P_\ell(z)Q_\ell(w)$. Indeed, direct differentiation gives $\partial_z[(z^2-1)G_z]+\partial_t[(1-t^2)G_t]=0$. Integration by parts yields the Legendre equation in $z$; regularity at $z=1$ and $G(1,w,t)=1/(w-t)$ fix the normalization.

Take the mixed derivative in $z,w$ of the difference of the zeroth and $\ell$th projections. Before letting $w\downarrow z$, its integrand contains the crucial factor $1-P_\ell(t)$. For fixed $z>1$, write

$$
G^{-2}=(w-z)^2+(1-t)(2zw-1-t).
$$

In a right neighborhood of $w=z$, the product $|(z-wt)(w-zt)|$ is bounded by a constant times $G^{-2}$. Thus $|(1-P_\ell(t))G_{zw}|\le c_{z,\ell}(1-t)^{-1/2}$. Dominated convergence applies. At coincidence, setting $t=2a-1$ gives $G_{zw}=K(z,a)$, while the differentiated projection difference is $-P_\ell'(z)Q_\ell'(z)$. This proves the kernel identity pointwise.

Finally $K>0$ since its numerator equals $(2-a)(z^2-a)+3a(1-a)$. The $\ell=1$ identity gives

$$
2\int_0^1(1-a)K(z,a)\,\mathrm d a=-Q_1'(z).
$$

The right side is $O((z-1)^{-1})$ at the horizon and $O(z^{-3})$ at infinity. Integration against $|h|$ proves finiteness and permits Fubini for every fixed $\ell$, since $1-P_\ell(2a-1)=O_\ell(1-a)$. ∎

The subtraction in (11) is essential. The integral of $\rho$ alone need not exist.

**Proposition 9 (Finite data).** For every $N$ and every RN profile $D_0$ with $0<d\le1$ there is a nonconstant curve in $\mathcal D$ through $D_0$, with fixed $R$ and $T_H$, along which $A_1,\dots,A_N$ are constant.

*Proof.* On $D_0+\sum_{i=1}^{N+1}\theta_iH_i$, $H_i\in C_c^\infty(1,\infty)$, the $A_\ell$ are smooth in $\theta$ near $0$, with derivative given by (9). In terms of $z$ the functions $P_\ell'Q_\ell'$ are linearly independent, because the coefficient of $\log\frac{z+1}{z-1}$ in $P_\ell'Q_\ell'$ is $\frac12(P_\ell')^2$, of degree $2\ell-2$. So $H_1,\dots,H_N$ can be chosen to give an invertible derivative; take any $H_{N+1}$ linearly independent of them. The implicit function theorem gives the curve. ∎

## 5. Sharp bounds between multipoles

**Theorem 10.** Let $h\ge0$ be nonzero. For every $\ell\ge2$,

$$
\frac{3\ell(\ell+1)}{2(2\ell+1)}<\frac{C_\ell}{C_1}<\frac{\ell(\ell+1)}2 ,
\tag{12}
$$

and neither constant can be improved. For $\ell=2$ the bounds are $9/5$ and $3$. Moreover

$$
9C_1C_3-9C_1^2+15C_1C_2-10C_2^2\ge0 .
\tag{13}
$$

*Proof.* Let $M_\ell=-P_\ell'Q_\ell'>0$, $p=z^2-1$, $\varrho=M_\ell/M_1$. By (9) it suffices to show that $\varrho$ decreases strictly from $L/2$ at $z=1$ to $\varrho_\infty=3L/(2(2\ell+1))$ at $z=\infty$; concentrating $h$ near either end then gives sharpness. The end values follow from $P_\ell'(1)=L/2$, $Q_\ell'\sim-1/(2(z-1))$, and $P_\ell Q_\ell\sim z^{-1}/(2\ell+1)$ with $P_\ell'/P_\ell\sim\ell/z$, $Q_\ell'/Q_\ell\sim-(\ell+1)/z$. Also $\varrho<L/2$ for $z>1$, by (11) applied pointwise and $0\le1-P_\ell(t)\le\frac L2(1-t)$.

Both $P_\ell'$ and $Q_\ell'$ solve $pw''+4zw'=(L-2)w$. With $\sigma_\ell=(\log M_\ell)'$ and $(\log P_\ell')'-(\log|Q_\ell'|)'=L/(p^2M_\ell)$, adding the two Riccati equations gives

$$
\sigma_\ell'=-\frac{\sigma_\ell^2}2-\frac{L^2}{2p^4M_\ell^2}-\frac{4z}p\sigma_\ell+\frac{2(L-2)}p .
$$

Subtracting the case $\ell=1$, $\delta=(\log\varrho)'$ satisfies

$$
\delta'=-\Bigl(\frac{\sigma_\ell+\sigma_1}2+\frac{4z}p\Bigr)\delta+\frac{2\beta}p,\qquad
 \beta=(L-2)-\frac{L^2\varrho^{-2}-4}{4N},\qquad N=p^3M_1^2 .
$$

Here $N$ increases strictly from $0$ to $4/9$: since $M_1=-Q_1'$ and $pQ_1''+2zQ_1'=2Q_1$, one has $\frac12(\log N)'=\frac1p\bigl(z+2Q_1/Q_1'\bigr)$, which is positive because $Q_1=\sum_{k\ge0}z^{-2k-2}/(2k+3)$ gives $-zQ_1'>2Q_1$. Moreover $\beta\to(L-2)-\frac{9}{16}\bigl(\frac49(2\ell+1)^2-4\bigr)=0$ at infinity.

Since $\varrho<L/2=\varrho(1)$, there are points arbitrarily close to $z=1$ with $\delta<0$. Suppose $\delta$ has a first zero $z_1$ after such a point. Then $\delta'(z_1)\ge0$, so $\beta(z_1)\ge0$. As long as $\delta\ge0$, $\varrho$ does not decrease, $N$ increases and $L^2\varrho^{-2}>4$, so $\beta$ increases strictly. If $\beta(z_1)=0$, then $\delta'(z_1)=0$ and $\delta''(z_1)=2\beta'(z_1)/p>0$, contradicting $\delta<0$ before $z_1$. If $\beta(z_1)>0$, then $\delta$ becomes positive and cannot return to zero, since at a return $\delta'=2\beta/p>0$. Hence $\beta$ increases on $[z_1,\infty)$ from a positive value, contradicting $\beta\to0$. So $\delta<0$ throughout.

For (13) let $m_j=\int_0^1a^j\,\mathrm d\mu$. Expanding (11) gives $C_1=2m_0$, $C_2=6m_1$, $C_3=2m_0-10m_1+20m_2$, and (13) is $360(m_0m_2-m_1^2)\ge0$. ∎

**Corollary 11 (Convex perturbations).** Let $h\ne0$ and let $h''$ have one sign. For every $\ell\ge2$,

$$
\frac{3\ell(\ell+1)}{2(2\ell+1)}<\frac{C_\ell}{C_1}<\ell ,
\tag{14}
$$

and neither constant can be improved.

*Proof.* Changing the sign of $h$ does not change the ratio, so let $h''\ge0$. Since $h(1)=h'(1)=0$, $h\ge0$ and the lower bound is (12). For the upper bound we first show

$$
\int_1^\infty(z-1)M_\ell(z)\,\mathrm d z=\frac\ell2 .
\tag{15}
$$

By the pointwise form of (11), $M_\ell(z)=\int_0^1[1-P_\ell(2a-1)]K(z,a)\,\mathrm d a$ with a nonnegative integrand. The identity

$$
\frac{(z-1)[(2-a)z^2-a(2a-1)]}{(z^2-a)^{5/2}}=\frac{\,\mathrm d}{\,\mathrm d z}\,\frac{z^3-(2-a)z^2+(1-2a)z+a}{(z^2-a)^{3/2}}
$$

gives $\int_1^\infty(z-1)K\,\mathrm d z=\frac18(1-a)^{-3/2}$. For $\operatorname{Re} x>-1$, $\int_0^1(1-a)^xP_\ell(2a-1)\,\mathrm d a=(-x)_\ell/(x+1)_{\ell+1}$, so by analytic continuation to $x=-\frac32$

$$
\int_0^1\frac{1-P_\ell(2a-1)}{(1-a)^{3/2}}\,\mathrm d a=-2-\frac{(3/2)_\ell}{(-1/2)_{\ell+1}}=-2+2(2\ell+1)=4\ell ,
$$

which proves (15). Now $w=h/(z-1)$ is nondecreasing and bounded, and it is not constant because $w\to0$ at $z=1$. The function $\varrho=M_\ell/M_1$ is strictly decreasing. Chebyshev's integral inequality for the finite measure $(z-1)M_1\,\mathrm d z$ gives

$$
\frac{C_\ell}{C_1}=\frac{\int w\varrho\,(z-1)M_1\,\mathrm d z}{\int w\,(z-1)M_1\,\mathrm d z}
 <\frac{\int(z-1)M_\ell\,\mathrm d z}{\int(z-1)M_1\,\mathrm d z}=\ell .
$$

For sharpness take smooth approximations of $h=(z-u)_+$. As $u\to1$ the ratio tends to $\ell$ by (15), and as $u\to\infty$ to $\varrho_\infty$. ∎

By (8), $H''=16\pi\,\partial_\eta[y^2(p_r+p_t)]_{\eta=0}$ in Einstein gravity. So a source whose $p_r+p_t$ has one sign to first order satisfies (14), relative to the RN profile of the same $R$ and $T_H$; for $\ell=2$ this is $\frac95<C_2/C_1<2$. A ratio in $[2,3)$ is compatible with a one-signed $H$ but not with a one-signed $p_r+p_t$.

More generally $(m_{i+j})_{i,j=0}^N$ and $(m_{i+j}-m_{i+j+1})_{i,j=0}^N$ are positive semidefinite. A set of measured $C_\ell$ violating any of these inequalities or (12) excludes a one-signed $H$, and hence, by (8), also excludes to first order a source $p_r+p_t$ of one sign, relative to the RN profile of the same $R$ and $T_H$.

## 6. Explicit inversion of the linearized problem

Theorem 2 does not by itself imply that the linearized map is injective. It is, and the inversion is explicit.

**Theorem 12 (Linearized uniqueness).** The map $H\mapsto(C_\ell)_{\ell\ge1}$ is injective, without a sign restriction.

*Proof.* The polynomials $[1-P_\ell(2a-1)]/(1-a)$ have degree $\ell-1$ with nonzero leading coefficient. Therefore (11) determines every moment of $\mu$. Polynomials are dense in $C[0,1]$, so these moments determine the finite signed measure and hence $\rho$ almost everywhere.

Define the analytic function for $|a|<1$

$$
F(a)=\int_1^\infty h(z)(z^2-a)^{-3/2}\,\mathrm d z .
$$

On compact subdisks the integrand and all fixed-order derivatives are dominated by a constant times $|h(z)|z^{-3}$. Equation (10) gives

$$
2a(1-a)F'(a)+(2-a)F(a)=8(1-a)^{3/2}\rho(a).
\tag{16}
$$

The homogeneous solution is proportional to $\sqrt{1-a}/a$, excluded by regularity at zero. Equivalently,

$$
F(a)=\frac{4\sqrt{1-a}}{a}\int_0^a\rho(v)\,\mathrm d v,\qquad 0<a<1 .
$$

Finally the Taylor coefficients are

$$
[a^n]F(a)=\frac{(3/2)_n}{2n!}
 \int_0^1 u^n h(u^{-1/2})\,\mathrm d u .
$$

Here $(b)_n$ is the rising factorial. Since $h(u^{-1/2})=O(u^{-1/2})$ at zero, this is another finite signed moment problem on $[0,1]$. It determines $h$ almost everywhere and continuity fixes the remaining values. The change of variables then recovers $H$. ∎

## 7. Black holes beyond general relativity

Theorems 2–5 use the metric and the minimally coupled test scalar, but no field equation. They therefore hold for the black holes of any theory of gravity that satisfy the stated regularity and decay. Only Corollary 6 uses Einstein's equations; in another theory $(D''-2)/(16\pi y^2)$ is the $p_r+p_t$ of an effective source, and $D$ alone does not tell a correction of the field equations from matter. The shape of the response, that is the ratios $C_\ell/C_1$, can still differ from one correction to another. We first describe the holes that look exactly like RN, and then the corrections that do not.

**Scalar hair that the leading amplitudes do not see.**

**Proposition 13.** Let the metric satisfy the hypotheses of Proposition 1 and solve Einstein's equations with static radial scalars $\varphi^i$ and radial electric and magnetic fields $F^a$ of Lagrangian

$$
-\tfrac12G_{ij}(\varphi)\,\partial\varphi^i\!\cdot\partial\varphi^j-\tfrac14Z_{ab}(\varphi)F^a\!\cdot F^b-\tfrac14\Theta_{ab}(\varphi)F^a\!\cdot\tilde F^b ,
$$

without a potential, $G$ and $Z$ positive definite. Then $D=(s-1)(s-1+d)$ with $d\le1$, and for every $\ell$ the limit (3) is that of the RN hole of the same $R$ and $T_H$.

*Proof.* A radial scalar gradient gives $p_r=-p_t=\frac12G_{ij}\partial_r\varphi^i\partial^r\varphi^j$, a radial electric or magnetic field gives $p_r=-p_t$, and the $\Theta$ term has no stress. So $p_r+p_t=0$, and (8) gives $D''=2$. Also $e\ge0$ and $e+p_r\ge0$, so $d\le1$ by the remark after Corollary 6. ∎

For the dilaton holes of [15, 16] with coupling $a$, in the usual coordinate $\rho$ with horizons $\rho_\pm$,

$$
f=\Bigl(1-\frac{\rho_+}\rho\Bigr)\Bigl(1-\frac{\rho_-}\rho\Bigr)^{1-2\gamma},\qquad
 R^2y^2=\rho^2\Bigl(1-\frac{\rho_-}\rho\Bigr)^{2\gamma},\qquad \gamma=\frac{a^2}{1+a^2},
$$

and $R^2D=(\rho-\rho_+)(\rho-\rho_-)$ for every $a$. This is the metric in the Einstein frame, and the test scalar is minimally coupled to it.

The hair appears at the next order in $\omega$. In Proposition 13 $W'/W=4\pi y(e+p_r)/g\ge0$ and $W(\infty)=1$, so $y-s$ tends to $\alpha=\int_1^\infty(1-W)\,\mathrm d y\ge0$, with $\alpha>0$ unless the scalars are constant. When $y$ has the expansion of Theorem 5, that theorem, with RN ($y=s$) as the second metric, gives $\Gamma_\ell/\Gamma_{\ell,\mathrm{RN}}=1+2\pi\alpha\,\omega R+o(\omega)$ for every $\ell$: the hole with hair absorbs more. For the dilaton holes $s=1+(\rho-\rho_+)/R$ and

$$
\alpha=\frac{1-\gamma m}{(1-m)^{\gamma}}-1>0,\qquad m=\frac{\rho_-}{\rho_+},\quad 0<\gamma<1 .
$$

The equation $D''=2$ has another meaning. Charalambous, Dubovsky and Ivanov [17] ask when the static scalar equation of a spherical black hole $f_t,f_r$ has an $SL(2,\mathbb R)$ symmetry in their near zone, for a minimally coupled scalar, which forces the static Love numbers to vanish. With $\Delta_t=r^2f_t$, $\Delta_r=r^2f_r$ their condition is $\frac{\Delta_r}{\Delta_t}\Delta_t''+\frac12\Delta_t'(\Delta_r/\Delta_t)'=2$ (primes for $\,\mathrm d/\,\mathrm d r$). In the variable $s$ this is $D''(s)=2$; that $\Delta_t$ is then a quadratic polynomial in such a variable, and that the STU black holes of supergravity satisfy the condition, is noted in [18, Sections 5.8 and 7.10, eqs. (5.8.13), (7.10.27)]. So in Einstein gravity the symmetry is present exactly when $p_r+p_t=0$, and it is then present for all the holes of Proposition 13.

**Corrections of the Schwarzschild metric.** Terms quadratic in the Ricci tensor do not change a vacuum metric to first order, and the Gauss–Bonnet term is a total derivative. Terms linear in the Ricci tensor, which start at cubic order, can be removed by a field redefinition, but this changes the metric to which the test scalar couples; we set them to zero. (The term $\lambda\mathcal RR_{abcd}R^{abcd}$ alone would give $C_2/C_1=1.9136$.) We take the actions $\int\!\sqrt{-g}\,(\mathcal R+\mathcal L)$ (signature $-{+}{+}{+}$, $\mathcal R$ the Ricci scalar) with

$$
\mathcal L_3=\lambda_3R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab},\qquad
 \mathcal L_4=\lambda_4(R_{abcd}R^{abcd})^2,\qquad
 \mathcal L_{\rm sGB}=-\tfrac12(\partial\varphi)^2+\alpha\,\varphi\,\mathcal G ,
$$

$\mathcal G$ the Gauss–Bonnet density. Here $\varphi$ is a field of the theory, not the test scalar. Parity-odd partners, such as $(R_{abcd}\tilde R^{abcd})^2$ or a coupling $\varphi R_{abcd}\tilde R^{abcd}$, do not change a static spherical metric at this order, because $R_{abcd}\tilde R^{abcd}$ vanishes on it. Write the metric with $f=N^2g$ and insert it in the action. To first order the equations for $g=1-1/y+g_1$, $N=1+N_1$ are

$$
2(yg_1)'=\frac{\delta(y^2N\mathcal L)}{\delta N},\qquad 2yN_1'=-\frac{\delta(y^2N\mathcal L)}{\delta g},
$$

with the right sides evaluated on the Schwarzschild metric, $g_1(1)=0$ and $N_1(\infty)=0$; for $\mathcal L_{\rm sGB}$ one inserts the regular solution $\varphi=O(\alpha)$. For $\mathcal L_3$ this reproduces the metric of [17, eq. (3.13)]. In units $R=1$, with $D=(s-1)(s-1+d)+H$ at the corrected temperature, we find

$$
\begin{align}
H_3&=\frac{2\lambda_3(s-1)^2}{5s^5}(22s^4+23s^3+24s^2+25s+26),\notag\\
H_{\rm sGB}&=\frac{4\alpha^2(s-1)^3}{15s^5}(27s^3+34s^2+21s+8),\tag{17}\\
H_4&=\frac{12\lambda_4(s-1)^2}{s^8}(2s^7+s^6-s^4-2s^3-3s^2-4s-5),\notag
\end{align}
$$

with $d-1=-3\lambda_3,\,-\alpha^2/15,\,-8\lambda_4$. The responses follow from (9) at $d=1$. In general units $\lambda_3,\lambda_4,\alpha^2$ are divided by $R^4,R^6,R^4$.

| correction | $C_1$ | $C_2$ | $C_3$ | $C_2/C_1$ | $C_3/C_1$ | $C_4/C_1$ |
|---:|---:|---:|---:|---:|---:|---:|
| $\mathcal L_3$, per $\lambda_3$ | $-6.9600$ | $-13.2800$ | $-19.3555$ | 1.9080 | 2.7810 | 3.6378 |
| $\mathcal L_{\rm sGB}$, per $\alpha^2$ | $-2.7467$ | $-5.0554$ | $-7.2639$ | 1.8405 | 2.6446 | 3.4358 |
| $\mathcal L_4$, per $\lambda_4$ | $-7.2122$ | $-12.4873$ | $-17.4122$ | 1.7314 | 2.4143 | 3.0866 |
| lower bound, one-signed $H$ | --- | --- | --- | 1.8000 | 2.5714 | 3.3333 |
| upper bound, one-signed $H$ | --- | --- | --- | 3 | 6 | 10 |

The bounds are those of Theorem 10. The coupling and its sign cancel in the ratios. For $\mathcal L_3$ and $\mathcal L_{\rm sGB}$, $H$ has one sign: scalar–Gauss–Bonnet gravity always increases the absorption relative to the RN profile of the same $R$ and $T_H$, in all $\ell\ge1$, and $\mathcal L_3$ does so if $\lambda_3>0$. For $\mathcal L_4$ the ratios lie below the bounds of Theorem 10. The reason is that $H_4$ changes sign: it is negative near the horizon and positive far away (for $\lambda_4>0$). So here the ratio $C_2/C_1$, for known $R$ and $T_H$ but unknown coupling, excludes to first order every source in Einstein gravity whose $p_r+p_t$ has one sign.

**The curvature-squared metric with charge.** With charge the Ricci terms matter. Take the action $\mathcal R+a\mathcal R^2+bR_{ab}R^{ab}+cR_{abcd}R^{abcd}$ with a Maxwell field and its metric in [1, eqs. (4.3)–(4.7)], with $\lambda=b+4c$, keeping only terms linear in $\lambda$. In areal radius,

$$
\begin{aligned}
f&=1-\frac{2M}{r}+\frac{Q^2}{r^2}+\lambda
 \left(-\frac{2Q^2}{r^4}+\frac{2MQ^2}{r^5}-\frac{2Q^4}{5r^6}\right),\\
 g&=f(1-2\lambda Q^2/r^4).
\end{aligned}
$$

Set $x=Q^2/R^2$, $\epsilon=\lambda Q^2/R^4$ and impose $f(R)=0$. Then $2M/R=1+x+\epsilon(-1+3x/5)$ and $4\pi RT_H=(1-x)(1+\epsilon)$, consistent with [20]. The matched RN parameter is $\bar x=x-\epsilon(1-x)$. In particular the reference charge is generally different. The coordinate and coefficient of Section 1 give

$$
\begin{align}
s&=y+\tfrac{\epsilon}{3}(1-y^{-3})+O(\epsilon^2),\notag\\
D&=(s-1)(s-\bar x)+\epsilon H(s)+O(\epsilon^2),\notag\\
H(s)&=-\frac{2(s-1)^3}{15s^4}
 \left[(5-3x)s^2+(5-4x)s-3x\right].\tag{18}
\end{align}
$$

Here $H''=-8(s-1)(s-x)/s^6<0$ for $s>1$, so $H<0$: the correction acts like a source with $p_r+p_t$ of one sign. The cubic zero exceeds the double zero required by matching. The common shift of the reference RN family cancels in the first variation of the ratio, so the kernel is evaluated at $x$. To first order in $\epsilon>0$ every fixed $\ell\ge1$ has a reduced threshold coefficient relative to the matched RN hole. No statement about the sign of the total luminosity follows.

For the dipole, inserting $Q_1=zQ_0-1$ in (9) gives

$$
C_1=\frac25-\frac8{15}\int_0^1\frac{(1-t)^2}{1-xt}\,\mathrm d t .
$$

One can obtain this form by using $Q_1'=-\tfrac12\int_{-1}^1 v(z-v)^{-2}\,\mathrm d v$ or by integrating the logarithmic term by parts. The integral increases from $1/3$ to $1/2$, giving $2/15<C_1<2/9$ for $0<x<1$. The endpoint values are limits of the nonextremal response. At $Q=0$ the physical perturbation itself vanishes. The table lists $C_1,\dots,C_4$ and $C_2/C_1$ for three values of $x$; the row $0^+$ is the limit $x\to0$. They are the first-order responses to $H$ in (18) at fixed $\bar x$, so the comparison with the matched RN hole is a statement to first order in $\epsilon$.

| $x$ | $C_1$ | $C_2$ | $C_3$ | $C_4$ | $C_2/C_1$ |
|---:|---:|---:|---:|---:|---:|
| $0^+$ | .222222 | .407678 | .585206 | .759990 | 1.83455 |
| .5 | .193976 | .352924 | .505437 | .655803 | 1.81942 |
| .9 | .152702 | .275349 | .393496 | .510153 | 1.80318 |

Values from (11) using 420-point Gauss–Legendre quadrature in each of $1-1/z$ and $\sqrt{1-a}$. Integrating the linearized radial equation independently to $s-1=10^6$ agrees within $1.4\times10^{-6}$ in the twelve $C_\ell$ entries. This comparison tests the static calculation only.

Compared with the uncharged corrections, $C_2/C_1$ now depends on the charge but not on the coupling, and it approaches the lower bound $9/5$ as $x\to1$, because the weight of $h$ then moves to large $z$. The coefficient $a$ does not enter at this order. These statements refer to a test scalar that is minimally coupled to the metric in which the action is written; a field redefinition that removes the Ricci terms would change that coupling.

## 8. What finitely many multipoles can decide

The inequalities of Theorem 10 and Corollary 11 are necessary conditions for a one-signed $h$ or $h''$. We now give the conditions that are also sufficient, for any finite set $C_1,\dots,C_N$, and use them to decide which corrections of the last section can be imitated by matter. Admissible $h$ are those of Section 4: $h\in C^2$, $h(1)=h'(1)=0$, $h=O(z)$, $h'=O(1)$, $h''=O(1/z)$. Put

$$
M_\ell=-P_\ell'Q_\ell',\quad \Phi_\ell(u)=\int_u^\infty(z-u)M_\ell\,\mathrm d z,\quad
 C_\ell=\int_1^\infty hM_\ell\,\mathrm d z=\int_1^\infty h''\Phi_\ell\,\mathrm d u .
\tag{19}
$$

The last step inserts $h(z)=\int_1^z(z-u)h''(u)\,\mathrm d u$; Fubini's theorem applies because $M_\ell>0$, $\Phi_\ell=O(1/u)$ and $h''=O(1/u)$.

**Lemma 14.** With $w(a)=\frac12(1-a)^{-1/2}$, for $z>1$ and $u\ge1$,

$$
M_\ell(z)=\int_0^1P_\ell'(2a-1)\,\frac{a\,w(a)}{(z^2-a)^{3/2}}\,\mathrm d a,\qquad
 \Phi_\ell(u)=\int_0^1P_\ell'(2a-1)\,w(a)\bigl(u-\sqrt{u^2-a}\bigr)\,\mathrm d a .
\tag{20}
$$

*Proof.* The kernel (10) is a derivative, $K(z,a)=\partial_a\bigl[\frac14a(1-a)^{-1/2}(z^2-a)^{-3/2}\bigr]$. Insert this in $M_\ell=\int_0^1[1-P_\ell(2a-1)]K\,\mathrm d a$ and integrate by parts. The boundary terms vanish, at $a=0$ because of the factor $a$ and at $a=1$ because $1-P_\ell(2a-1)=O(1-a)$. For the second formula use $\int_u^\infty(z-u)(z^2-a)^{-3/2}\,\mathrm d z=(u-\sqrt{u^2-a})/a$ for $u>1$; both sides are continuous at $u=1$. ∎

For $\ell=1$ these are $M_1=-Q_1'$ and $\Phi_1$, both positive. The ratios $M_\ell/M_1$ extend continuously to $[1,\infty]$, with the values $L/2$ and $\varrho_\infty=3L/(2(2\ell+1))$ at the ends, and so do the ratios $\Phi_\ell/\Phi_1$, with the values $\ell$ and $\varrho_\infty$.

**Proposition 15 (Number of zeros).** Let $c\in\mathbb R^N$ be nonzero. Then $\sum_{\ell\le N}c_\ell M_\ell/M_1$ and $\sum_{\ell\le N}c_\ell\Phi_\ell/\Phi_1$ have at most $N-1$ zeros on $[1,\infty]$, where zeros in $(1,\infty)$ are counted with multiplicity. Moreover $\det[\Phi_i(u_j)]_{i,j\le N}>0$ for $u_1>\dots>u_N\ge1$, and $\det[M_i(z_j)]_{i,j\le N}>0$ for $z_1>\dots>z_N>1$.

*Proof.* Put $x=u^{-2}$ and $q(a)=\sum c_\ell P_\ell'(2a-1)$, a nonzero polynomial of degree at most $N-1$. Since $(1-y)^{-3/2}$ and $1-\sqrt{1-y}$ have positive Taylor coefficients (from $y^1$ on in the second case), (20) gives, up to the factors $z^{-3}$ and $u^{-1}$,

$$
\sum_{n\ge0}b_n\,x^n\int_0^1q(a)\,w(a)\,a^{n+1}\,\mathrm d a,\qquad b_n>0 ,
\tag{21}
$$

with different $b_n$ in the two cases. The function $t\mapsto\int_0^1qw\,a^{t}\,\mathrm d a$ has at most as many zeros in $t>0$, with multiplicity, as $q$ has sign changes in $(0,1)$ (Descartes' rule for Laplace transforms). Hence, if the first $k$ coefficients in (21) vanish and the rest change sign $m$ times, $k+m$ is at most the number of sign changes of $q$. By Descartes' rule for power series, (21) has at most $m$ zeros in $0<x<1$, with multiplicity. If it converges absolutely at $x=1$, as it does for $\Phi_\ell$, the bound $m$ includes a zero at $x=1$, counted once (the proof by Rolle's theorem uses only continuity there). A zero at $x=0$ requires $k\ge1$. This proves the count, except for the value of $\sum c_\ell M_\ell/M_1$ at $z=1$. That value is $\sum c_\ell L/2=q(1)$; if it vanishes, $q$ has at most $N-2$ sign changes in $(0,1)$, and the count holds again.

So the determinants do not vanish for distinct points and have a constant sign on the connected set of ordered points. By (21) and the Cauchy–Binet formula they are, up to positive factors, sums over $n_1<\dots<n_N$ of products of $\det[x_j^{n_i}]$ and $\det[\int P_\ell'(2a-1)w\,a^{n_i+1}\,\mathrm d a]_{i,\ell}$. The first is positive for $0<x_1<\dots<x_N$. The second is an integral over $a_1<\dots<a_N$ of $\det[P_\ell'(2a_j-1)]\det[a_j^{n_i+1}]\prod w(a_j)$, which is positive because $P_\ell'(2a-1)$ has degree $\ell-1$ and positive leading coefficient. After division by $M_1(z_j)$ or $\Phi_1(u_j)$ the determinants extend continuously to the end points of $[1,\infty]$ and, by the count, stay positive there. ∎

For $N=2$ this gives the monotonicity of $M_2/M_1$ again. For $\ell>2$ it does not give that of $M_\ell/M_1$, because $P_\ell'(2a-1)-c$ can change sign more than once; Theorem 10 needs its own proof.

Let $\mathcal K_N$ be the closed convex cone generated by the vectors $(1,M_2/M_1,\dots,M_N/M_1)(z)$, $z\in[1,\infty]$, and $\mathcal K_N'$ the one generated by $(1,\Phi_2/\Phi_1,\dots,\Phi_N/\Phi_1)(u)$, $u\in[1,\infty]$.

**Theorem 16 (Exact range of finite data).** *(i)* The set of $(C_1,\dots,C_N)$ for admissible $h\ge0$, $h\ne0$, is the interior of $\mathcal K_N$. For admissible $h$ with $h''\ge0$, $h\ne0$, it is the interior of $\mathcal K_N'$.

*(ii)* Let $h$ be admissible and $C_\ell$ its responses. If for every $N$ there is an admissible $\tilde h\ge0$ with $\tilde C_\ell=C_\ell$ for $\ell\le N$, then $h\ge0$. The same holds with $h''$, $\tilde h''$ in place of $h$, $\tilde h$.

*Proof.* (i) We treat the first case; the second is the same with $h''\,\mathrm d u$ in place of $h\,\mathrm d z$. The set $S$ of data is a convex cone in $\mathcal K_N$. Approximating point masses by functions in $C_c^\infty(1,\infty)$ shows that $S$ is dense in $\mathcal K_N$. (In the second case take $h''\in C_c^\infty(1,\infty)$; then $h=O(z)$ is admissible.) By Proposition 15 $\mathcal K_N$ has interior points, and a dense convex subset of a closed convex set contains its interior. If a point of $S$ were on the boundary, there would be $c\ne0$ with $\sum c_\ell M_\ell\ge0$ on $(1,\infty)$ and $\sum c_\ell C_\ell=\int h\sum c_\ell M_\ell\,\mathrm d z=0$. As $\sum c_\ell M_\ell$ has finitely many zeros and $h$ is continuous, $h=0$.

(ii) Here $C_1=\tilde C_1\ge0$, and $C_1=0$ gives $\tilde h=0$ for all $N$, so $C_\ell=0$ for all $\ell$ and $h=0$ by Theorem 12. Let $C_1>0$. The measures $\tilde hM_1\,\mathrm d z$ have mass $C_1$ on the compact interval $[1,\infty]$; let $\nu$ be a weak limit for $N\to\infty$. The functions $M_\ell/M_1$ are continuous on it, so $\int(M_\ell/M_1)\,\mathrm d\nu=C_\ell$ for all $\ell$. Thus the signed measure $\sigma=\nu-hM_1\,\mathrm d z$ is orthogonal to all $M_\ell/M_1$. For $z<\infty$, (20) writes $M_\ell/M_1$ as $\int_0^1P_\ell'(2a-1)\kappa_z(\,\mathrm d a)$ with a probability measure $\kappa_z$; this holds also at $z=1$, with a unit mass at $a=1$, and at $z=\infty$, with $\frac34a(1-a)^{-1/2}\,\mathrm d a$. As the $P_\ell'(2a-1)$ span the polynomials, $\int\kappa_z\,\mathrm d\sigma(z)=0$. The mass at $a=1$ gives $\sigma(\{1\})=0$. The density of the rest, divided by $a\,w(a)$, is a function of $a$ analytic in $|a|<1$ whose Taylor coefficients are positive multiples of the moments $\int x^n\,\mathrm d\sigma'$, where $x=z^{-2}\in[0,1)$ and $\sigma'=\sigma/(z^3M_1)$, continued to $z=\infty$. So $\sigma=0$, and $h\ge0$. For $h''$ the argument is the same with $\Phi_\ell/\Phi_1$, where there is no mass at $a=1$. ∎

So exact values $C_1,\dots,C_N$ can be tested by linear programming. If $h''$ has one sign, no number of multipoles excludes the hypothesis of a one-signed source. If $h''$ changes sign, apply (ii) to $h$ and to $-h$: there is an $N$, depending on $h$, such that $C_1,\dots,C_N$ exclude the hypothesis. No $N$ works for all $h$: to a one-signed $h''$ one can add a large multiple of a nonzero perturbation with $C_1=\dots=C_N=0$, which must change sign. For $N=2$, part (i) is Theorem 10 and Corollary 11 for $\ell=2$. For $N=3$ write $r=C_2/C_1$. The determinants for three points, two of them the end points of $[1,\infty]$, give the sharp linear bounds

$$
\frac{C_3}{C_1}<\frac{20r-18}7\quad(h\ge0),\qquad \frac{C_3}{C_1}<\frac{15r-9}7\quad(h''\ge0).
\tag{22}
$$

The determinants for three interior points say that $C_3/C_1$ is a strictly convex function of $r$ on the curves $(M_2/M_1,M_3/M_1)$ and $(\Phi_2/\Phi_1,\Phi_3/\Phi_1)$. So these curves are the sharp lower bounds. At $r=1.90805$ the ranges of $C_3/C_1$ are $(2.7618,2.8801)$ for $h\ge0$ and $(2.7771,2.8030)$ for $h''\ge0$, while the Hankel inequality (13) only gives $C_3/C_1\ge1.8651$. The Hankel inequality is an equality when $\mu$ is a point mass, but the measures $\mu$ that come from $h\ge0$ approach a point mass only at the end $a=1$.

**Which corrections can matter imitate?** In Einstein gravity $h''$ has one sign exactly when the first-order $p_r+p_t$ has one sign. We ask whether the responses are those of such a source; a source of any sign can of course produce every $D$. From (17),

$$
H_3''=-\frac{24\lambda_3(9s-13)}{s^7},\qquad H_{\rm sGB}''=\frac{16\alpha^2(s-1)(2s^2+3s+4)}{s^7},\qquad H_4''=\frac{288\lambda_4(14s-15)}{s^{10}} ,
$$

and $H''<0$ in (18), so $\epsilon H''$ has the sign of $-\epsilon$. The corrections fall into three groups.

- $\mathcal L_{\rm sGB}$, and the curvature-squared correction with charge. The responses, for all $\ell$ together, are those of a source with $p_r+p_t$ of one sign: $p_r+p_t\ge0$ for $\mathcal L_{\rm sGB}$ and $\le0$ for the charged correction with $\lambda>0$. No measurement of the $C_\ell$ separates them from such a source.

- $\mathcal L_4$. A one-signed source is excluded by $C_2/C_1$ alone.

- $\mathcal L_3$. Here $H_3$ has one sign, but $H_3''$ changes sign at $s=13/9$, so some finite $N$ excludes a one-signed source.

**Proposition 17 (Cubic correction).** For $\mathcal L_3$ the values $C_1,\dots,C_5$ are, to first order, those of a source with $p_r+p_t$ of one sign. The values $C_1,\dots,C_6$ are not.

*Proof.* The proof uses rational points and ball arithmetic on a computer; the program is `certify_cubic.py`. Choose the sign so that $C_1>0$. The vector $(C_1,\dots,C_5)$ is a combination with positive coefficients of the vectors $(\Phi_1,\dots,\Phi_5)(u)$ at $u=1,\frac{51}{50},\frac{26}{25},\frac{23}{20},\frac54$, which are linearly independent by Proposition 15. So it lies in the interior of $\mathcal K_5'$, and Theorem 16 (i) applies. For the second statement let $f=\sum_{\ell\le6}y_\ell\Phi_\ell$, with $y_6=1$, vanish at $u=1$ and to second order at $u=1.0267$ and $u=1.1898$. By Proposition 15 it has no other zero on $[1,\infty]$, so it has one sign, and $f(2)=-1.63\ldots\times10^{-4}$. But $\sum y_\ell C_\ell=6.67\ldots\times10^{-5}>0$ for $\lambda_3=-1$, where $C_1>0$. A one-signed source with these values has $h''\ge0$ because $C_1>0$, and then $\sum y_\ell C_\ell=\int h''f\,\mathrm d u<0$, a contradiction. ∎

The margin is small. For a one-signed source, the largest of the five differences in $C_\ell/C_1$, $2\le\ell\le6$, has the infimum $5.6\times10^{-7}$, which is not attained (a numerical value). So the exclusion for $\mathcal L_3$ is a statement about exact data, not a proposal for an observation. All statements here are to first order in the coupling and relative to the RN profile of the same $R$ and $T_H$. For $\lambda_3,\lambda_4<0$ this profile has $d>1$ to first order and is only a reference function $D_0$, not a hole with real charge; the ratios do not depend on the sign.

## 9. Low temperature

Proposition 1 takes $\omega\to0$ at fixed $T_H$. When $T_H\to0$ as well, the answer depends on $\omega/T_H$. We show that one function describes every order of the two limits. Write $t=s-1$, $L=\ell(\ell+1)$ and consider metrics with $R=1$ and $d=4\pi T_H\in(0,1]$ that satisfy, with fixed constants $c,M,\gamma>0$,

$$
\begin{gathered}
 D\ge c\,t(t+d),\qquad |D''(1+t)-D''(1)|\le Mt^\gamma\ \ (t\le1),\qquad |D''|+|y'|+|y''|\le M,\\
 |D-s^2|\le Ms\log(es),\qquad |D'-2s|+|y-s|\le M\log(es),\qquad s|y'-1|+s^2|y''|\le M.
\end{gathered}
\tag{23}
$$

Put

$$
g=\tfrac12D''(1),\qquad \nu=-\tfrac12+\sqrt{\tfrac14+\frac{\ell(\ell+1)}g},\qquad
 \Phi_\nu(w)=\left|\frac{\Gamma(\nu+1-iw)}{\Gamma(\nu+1)\,\Gamma(1-iw)}\right|^2 .
\tag{24}
$$

For small $d$, (23) gives $g\ge c/2>0$, so $\nu$ is defined.

**Theorem 18 (Joint limit of low frequency and low temperature).** Fix $\ell$ and the constants in (23). As $\omega R\to0$ and $RT_H\to0$ in any manner,

$$
\Gamma_\ell(\omega)=\frac{4(\omega R)^{2\ell+2}}{[(2\ell+1)!!]^2A_\ell^2}\;
 \Phi_\nu\!\left(\frac{\omega}{2\pi T_H}\right)\bigl(1+o(1)\bigr),
\tag{25}
$$

uniformly in the class and in $\omega/T_H$. Moreover, for $RT_H$ small enough, $A_\ell\,(RT_H)^{\nu}$ lies between two positive constants. Both statements depend only on $\ell$ and the constants in (23).

Since $\Phi_\nu(0)=1$ and $\Phi_\nu(w)\sim w^{2\nu}/\Gamma(\nu+1)^2$ for $w\to\infty$, $\Gamma_\ell$ is of order $\omega^{2\ell+2}T_H^{2\nu}$ for $\omega\ll T_H$ and $\omega^{2\ell+2+2\nu}$ for $\omega\gg T_H$. For RN, $g=1$, $\nu=\ell$ and $\Phi_\ell(w)=\prod_{n=1}^\ell(1+w^2/n^2)$, the factor found by Maldacena and Strominger [21] for near-extremal Kerr–Newman black holes by matching. The power at $T_H=0$ was found, for extremal regular black holes with $f=g$, by Kováčik [23]. In Einstein gravity (8) gives

$$
g=1+8\pi R^2(p_r+p_t)\big|_{\rm horizon}.
$$

So the limiting behaviour of a cold hole depends on the matter only through the pressure sum at the horizon, apart from the constant in $A_\ell$. If the sum is positive there, $\nu<\ell$ for $\ell\ge1$, and for $\omega\ll T_H$ the ratio of $\Gamma_\ell$ to its RN value grows like $T_H^{-2(\ell-\nu)}$. This is a statement about the classical metric. Below the mass gap scale quantum fluctuations of the throat change the absorption [24].

*Proof.* Set $R=1$, $\mu=\max(\omega,d)$, $\kappa=\omega/\mu$, $\delta=d/\mu$, $t=\mu\tau$. The parameters $(\kappa,\delta)$ range over a compact set on which $\max(\kappa,\delta)=1$. Since $D=dt+gt^2+O(t^{2+\gamma})$, (23) keeps $g$, hence $\nu$, in a compact subset of $(0,\infty)$ for small $d$ (for $\ell=0$ one has $\nu=0$, $\phi_0=1$, and Step 2 is not needed). Let $D_m=dt+gt^2$ and call the equation with $D,y$ replaced by $D_m,1$ the model. $C$ denotes constants that do not depend on $\omega,d$ or the metric.

*Step 1: near the horizon.* Let $\phi$ be the solution with $u=y\phi\sim e^{-i\omega r_*}$. In the equation of Section 2, $V\,\mathrm d r_*=[L y^{-2}+y^{-1}(Dy'/y^2)']\,\mathrm d s$, so $\int V\,\mathrm d r_*\le C\mu\tau_0$ over $t<\mu\tau_0$. The Volterra kernel is at most $\min(\omega^{-1},|r_*-r'|)$. If $\kappa=1$ this is $\mu^{-1}$; if $\delta=1$ then $D\ge cdt$ gives $|r_*-r'|\le C\mu^{-1}(1+|\log(\tau/\tau')|)$. Hence at $\tau_0$, up to a common phase, $(\phi,\mu^{-1}D\phi')=(1,-i\kappa)+O(\tau_0\log\frac1{\tau_0})$, and the same holds for the model. On $[\tau_0,T]$ consider the system for the pair $(\phi,\mu^{-1}D\phi')$ in the variable $\tau$. Its coefficients converge uniformly to those of the model as $\mu\to0$. By the same Volterra bound an error at $\tau_0$ is amplified by at most $C_T(1+\log\frac1{\tau_0})$. Let $\mu\to0$ and then $\tau_0\to0$. For every fixed $T$ the pair at $\tau=T$ approaches that of the model up to a phase, uniformly in $(\kappa,\delta)$.

*Step 2: the static solution.* The static model solution is $p=P_\nu(1+2gt/d)$; let $q$ be the decaying one and $w=D_m(p'q-pq')$. Write $\phi_\ell=\alpha p+\beta q$, $D\phi_\ell'=D_m(\alpha p'+\beta q')$. With $E=D-D_m=O(t^{2+\gamma})$,

$$
\alpha'p+\beta'q=-\frac ED(\alpha p'+\beta q'),\qquad \alpha'p'+\beta'q'=0 .
$$

For $N=|\alpha|+|\beta q'|/p'$ this gives $|\alpha'|+|\beta'q'|/p'\le C|E|\,p'|q'|\,N/w$. Now $p'|q'|/w\le Ct^{-3}$ for $t\ge d$ and $\le Cd^{-2}t^{-1}$ for $t\le d$, so the right side is at most $Ct^{\gamma-1}N$. As $|q'|/p'$ decreases, Gronwall's inequality yields $\phi_\ell=p\,(1+O(t^\gamma))$, with the corresponding statement for $D\phi_\ell'$, for all $t\le t_1$ with a fixed small $t_1$. In particular $\phi_\ell(1+t_1)$ is comparable to $d^{-\nu}$, and so is $A_\ell$, because $\phi_\ell$ and $D\phi_\ell'$ are positive and increasing and (23) controls the equation on $[t_1,\infty)$.

*Step 3: the frequency is negligible in between.* Let $\chi$ be the decaying static solution and $G=\phi_\ell\chi/w_\ell$, $w_\ell=(2\ell+1)A_\ell$. $G(s)$ is the diagonal value of the Green function $\eta$ of $-(D\eta')'+L\eta$, so

$$
\eta(s)^2\le2\int_s^\infty|\eta\eta'|\,\mathrm d s'\le\frac C{t}\int_1^\infty(D\eta'^2+L\eta^2)\,\mathrm d s'=\frac Ct\,\eta(s),
$$

that is, $G\le C/t$; for $\ell=0$ this follows from $G=\int_s^\infty\,\mathrm d s'/D$. Write $\phi=\alpha\phi_\ell+\beta\chi$ and $D\phi'=\alpha D\phi_\ell'+\beta D\chi'$ for $t\ge\mu T$. With $N=|\alpha|+|\beta|\chi/\phi_\ell$,

$$
|\alpha'|+|\beta'|\frac{\chi}{\phi_\ell}\le C\,\frac{\omega^2y^4}{D}\,G\,N .
$$

The coefficient is at most $C\omega^2t^{-3}$ for $t\le1$, with integral at most $CT^{-2}$, and its integral over $1\le t\le X$ is at most $C_X\omega^2$. So $\alpha$ and $\beta\chi/\phi_\ell$ change by at most $C(T^{-2}+C_X\omega^2)N(\mu T)$, apart from the decrease of $\chi/\phi_\ell$. The same estimate for the model, with $p,q$ in place of $\phi_\ell,\chi$, shows that its $\alpha$ converges as $\tau\to\infty$ to $\alpha_\infty$, the ratio of the coefficients of $t^\nu$ in the ingoing and the static solution. With $x=gt/d$ and $k=\omega/d$ the ingoing model solution is

$$
\Bigl(\frac x{1+x}\Bigr)^{-ik}{}_2F_1(-\nu,\nu+1;1-2ik;-x)\sim\frac{\Gamma(2\nu+1)\Gamma(1-2ik)}{\Gamma(\nu+1)\Gamma(\nu+1-2ik)}\,x^\nu ,
$$

and $p$ is the case $k=0$. So the squared modulus of the ratio is $1/\Phi_\nu(2k)$, and $2k=\omega/(2\pi T_H)$. As $\delta\to0$, $p$ diverges and $\alpha_\infty\to0$, so the convergence must be read relatively. Let $c_p$ be the coefficient of $\tau^\nu$ in $p$. Then $c_p\alpha_\infty$, the coefficient of $\tau^\nu$ in the ingoing solution, is continuous and nonzero on the compact set of $(\kappa,\delta)$, also at $\delta=0$, where the solution is a Hankel function of $1/\tau$ and the modulus of the coefficient is $(g/2\kappa)^\nu\Gamma(2\nu+1)/\Gamma(\nu+1)$. The estimate from $\tau=1$ gives $N(T)\le C|\alpha_\infty|$ for all $T\ge1$. Applied from $T_0$ to $T$ it gives, with $C$ independent of $T\ge T_0\ge1$,

$$
|\alpha(T)/\alpha_\infty-1|\le CT^{-2},\qquad |\beta q|/p\le C|\alpha_\infty|\bigl[(T_0/T)^{2\nu+1}+T_0^{-2}\bigr],
$$

so for the model $\beta q/(\alpha p)\to0$ uniformly as $T\to\infty$, and at $\tau=T$ the pair $(\phi,D\phi')$ equals $\alpha_\infty(p,Dp')$ up to relative errors that vanish as $T\to\infty$. Let $\ell\ge1$. By Steps 1 and 2 the true pair is then $\alpha_\infty(\phi_\ell,D\phi_\ell')$, up to a phase and with a relative error $\varepsilon$ in each component, where $\varepsilon\to0$ as $\mu\to0$ and then $T\to\infty$. Since $w_\ell=D\phi_\ell'\chi+\phi_\ell D|\chi'|$ with both terms positive, $\alpha=(D\phi'\chi-\phi D\chi')/w_\ell$ equals $\alpha_\infty$ up to the phase and a relative error $\varepsilon$, and then $|\beta|\chi\le2\varepsilon|\alpha_\infty|\phi_\ell$. For $\ell=0$, $\phi_0=1$ and $\chi=\int_s^\infty\,\mathrm d s'/D\le C/(\mu T)$, while $|D\phi'|\le C\mu$ at $\tau=T$; so $\beta\chi=O(1/T)$ directly, and since the model solution $(x/(1+x))^{-ik}$ has modulus $1$, $|\alpha|=|\phi-\beta\chi|=1+o(1)$. Hence at every large fixed $t=X$

$$
|\alpha|^2=\Phi_\nu(2k)^{-1}(1+o(1)),\qquad |\beta|\chi=o(|\alpha|\phi_\ell),
$$

letting $\mu\to0$ and then $T\to\infty$.

*Step 4: the far region.* Fix the constant in $r_*$ by $r_*=X$ at $s=1+X$, which changes only a phase. By (23), $U=O(r_*^{-3}\log^2r_*)$ uniformly, which is enough in Section 2, and $\phi_\ell/(A_\ell s^\ell)\to1$ as $s\to\infty$ uniformly. The argument of Section 2 from $r_*=X$ outwards then gives an incoming amplitude of modulus $\frac12(2\ell+1)!!\,\omega^{-\ell-1}A_\ell\Phi_\nu(2k)^{-1/2}(1+o(1))$, which is (25). ∎

For $D=t(t+d/(1+b))(1+b/s^2)$ we integrated the wave equation for the three pairs $(b,\ell)=(\frac12,1)$, $(-\frac25,1)$ and $(\frac12,2)$, in the second case with $y=s+0.7(1-1/s)$, at $\omega R/d=0.05,1,10,40$. The ratio of the two sides of (25) without the $o(1)$ differs from $1$ by at most $0.26$, $0.023$, $0.0022$ at $\max(\omega R,d)=10^{-2},10^{-3},10^{-4}$.

## 10. Coupling to the curvature

Let the test field obey $(\Box-\xi\mathcal R)\phi=0$ with the Ricci scalar $\mathcal R$ of $g_{\mu\nu}$ and a constant $\xi$. Let $g_{\mu\nu}$ satisfy the hypotheses of Proposition 1 with $D\in\mathcal D$, let $\mathcal R$ be continuous up to the horizon with $y^2\mathcal R=O(s^{-1-\epsilon})$ for some $\epsilon>0$ (metrics with an expansion in $1/y$ have $O(s^{-2})$), and let $\Omega$ be the static spherical solution that is regular at the horizon,

$$
(D\Omega')'=\xi R^2y^2\mathcal R\,\Omega .
\tag{26}
$$

We assume that $\Omega$ has no zero and a nonzero limit at infinity, and normalize the limit to $1$. This always holds if $\xi\mathcal R\ge0$. Put $\hat g_{\mu\nu}=\Omega^2g_{\mu\nu}$.

**Proposition 19 (Curvature coupling).** (i) At every frequency the coupled field on $g$ and the minimally coupled field on $\hat g$ have the same absorption probabilities. In particular the limits (3) hold with $\hat R=R\,\Omega(1)$ and $\hat D\in\mathcal D$ in place of $R$ and $D$, and $\hat g$ has the temperature of $g$.

(ii) If $\xi\ne\frac16$ is known, $\hat g$ determines $g$.

(iii) If $\xi=\frac16$, then $\hat g$ has zero Ricci scalar, and every metric $\sigma^2\hat g$ with $\sigma>0$ static, spherical, smooth up to the horizon and equal to $1$ at infinity has the same absorption probabilities.

*Proof.* With $\phi=\Omega\psi$ and $\Box\Omega=\xi\mathcal R\Omega$, the field equation is $\nabla_\mu(\Omega^2\nabla^\mu\psi)=0$. In four dimensions $\sqrt{-\hat g}\,\hat g^{\mu\nu}=\Omega^2\sqrt{-g}\,g^{\mu\nu}$, so this is $\hat\Box\psi=0$. The coordinate $r_*$ is the same for both metrics, and the function $u=y\phi$ of Section 2 is the same up to a constant factor. It satisfies $u_{**}+(\omega^2R^2-V)u=0$ with $V=\ell(\ell+1)f/y^2+y_{**}/y+\xi R^2\mathcal Rf$, where $*$ denotes $\,\mathrm d/\,\mathrm d r_*$. This gives the first claim of (i), and the proof of Proposition 1 applies to this equation without further regularity of $\hat g$. The surface gravity is unchanged because $r_*$ is. We write $\hat g$ in the form used for $g$ in Section 3, with $\hat y=y\Omega/\Omega(1)$, which need not be monotone if $\xi<0$. Then $\hat s=1+\Omega(1)^{-1}\int_1^s\Omega^2\,\mathrm d s'$, $\hat D=\Omega(1)^{-2}\Omega^4D$, and the static equation becomes $(\hat D\psi_{\hat s})_{\hat s}=\ell(\ell+1)\psi$. Since $y^2\mathcal R$ is integrable, (26) gives $D\Omega'=O(1)$, so $\Omega'=O(s^{-2})$, $\Omega=1+O(s^{-1})$ and $\hat s=s/\Omega(1)+O(\log s)$. With

$$
\hat D_{\hat s\hat s}=D''+2D'\frac{\Omega'}\Omega+4D\frac{\Omega'^2}{\Omega^2}+4\xi R^2y^2\mathcal R
$$

this shows $\hat D\in\mathcal D$.

For (ii) let $\sigma=1/\Omega$, so $g=\sigma^2\hat g$. The transformation of the Ricci scalar, $\mathcal R=\sigma^{-3}(\hat{\mathcal R}\sigma-6\hat\Box\sigma)$, and $\Box\Omega=-\sigma^{-4}\hat\Box\sigma$ turn $\Box\Omega=\xi\mathcal R\Omega$ into the linear equation

$$
(6\xi-1)\,\hat\Box\sigma=\xi\hat{\mathcal R}\,\sigma .
\tag{27}
$$

For $\xi\ne\frac16$ its static spherical solutions regular at the horizon form a one-dimensional space, and $\sigma\to1$ at infinity selects one of them. For $\xi=\frac16$ it says $\hat{\mathcal R}=0$, and conversely every $\sigma$ then solves it. ∎

So Theorems 2, 4 and 5, applied to $\hat g$, extend to the coupled field: the leading limits for $\ell=0$ and $\ell\in\mathcal L$ determine $\hat R$, $\hat D$ and $T_H$, and the corrections in $\omega$ determine $\hat g$ when it satisfies the hypotheses of Theorem 4 or 5. For known $\xi\ne\frac16$ this fixes $g$. The conformally coupled field measures only the conformal class. If $\xi$ is not known, every $\xi\ne\frac16$ for which (27) has a positive regular solution with limit $1$ gives a metric with the same absorption. The horizon area is no longer read off from $\ell=0$, which gives $4\pi R^2\Omega(1)^2$.

Schwarzschild and RN have $\mathcal R=0$, so there $\xi$ has no effect; if $\hat g$ is RN, then so is $g$ for every $\xi\ne\frac16$. The black holes of Section 7 with $p_r+p_t=0$ and nonconstant scalars have $\mathcal R\ge0$, $\mathcal R\not\equiv0$. The minimal field cannot tell them from RN at leading order. A field with $\xi>0$ can: then $\Omega'\ge0$, so every term added to $D''=2$ in $\hat D_{\hat s\hat s}$ is nonnegative and their sum is not identically zero. Hence $\hat D$ is not an RN profile. Also $\Omega(1)<1$, so the zero-frequency cross section is smaller than the horizon area. The conformal map itself is standard. With a cosmological constant the coupling acts like a mass and changes the zero-frequency limit [22], a case not covered here. We checked (i) for $D=t(t+0.4)$, $y^2=(t+2.5)(t+0.4)$, $\xi=-0.1,\frac16,1$ and $\ell=0,1,2$: the static amplitudes agree to $4\times10^{-6}$ and the absorption probabilities at $\omega R=0.05$ to $10^{-8}$.

## 11. Proof of nonlinear uniqueness

**Liouville form.** Let $x=\int_1^sD^{-1/2}\,\mathrm d v$ and $\kappa=\ell+\frac12$. Then $\psi=D^{1/4}\phi$ satisfies

$$
\psi''=(\kappa^2+V)\psi,\qquad V=\frac{D_{ss}}4-\frac{D_s^2}{16D}-\frac14 ,
\tag{28}
$$

where primes are $x$ derivatives. From (2), $x=\log s+c+O(s^{-1}\log s)$ for a constant $c$ and $V=O(xe^{-x})$ at infinity. Near $x=0$ one has $s-1=\frac d4x^2(1+O(x^2))$ and $V=-\frac1{4x^2}+O(1)$; $D\in C^2$ suffices, since $D_s^2/(16D)=\frac d{16(s-1)}+O(1)$ and $\frac1{4x^2}=\frac d{16(s-1)}+O(1)$. Hence $\widetilde V=V+\frac1{4x^2}\in L^1(0,\infty)$.

Let $\varphi(x,\kappa)$ be the solution with $\varphi=\sqrt x\,(1+O(x^2))$. It is entire in $\kappa^2$, real for real $\kappa^2$, and depends only on $V$. Let $f(x,\kappa)\sim e^{-\kappa x}$ be the Jost solution; since $V=O(xe^{-x})$ it is analytic in $\operatorname{Re}\kappa>-\frac12$. Put $F(\kappa)=f\varphi'-f'\varphi$. For $\operatorname{Re}\kappa>0$, $\varphi\sim F(\kappa)e^{\kappa x}/(2\kappa)$. Since $D^{1/4}=\sqrt{dx/2}\,(1+O(x^2))$ at the horizon, the solution normalized in (1) has $\psi=\sqrt{d/2}\,\varphi$. Comparing growth at infinity gives

$$
A(\kappa):=\sqrt{\frac d2}\;\frac{e^{c\kappa}F(\kappa)}{2\kappa},\qquad
 A(\ell+\tfrac12)=A_\ell .
\tag{29}
$$

**Lemma 20.** Uniformly in $\operatorname{Re}\kappa\ge0$ as $|\kappa|\to\infty$, $F(\kappa)=\sqrt{2\kappa/\pi}\,(1+O(|\kappa|^{-1}))$, $|\varphi|\le C|\kappa|^{-1/2}e^{x\operatorname{Re}\kappa}$ and $|f|\le Ce^{-x\operatorname{Re}\kappa}$ for all $x>0$.

*Proof.* For $\widetilde V=0$ the solutions are $\varphi_0=\sqrt x\,I_0(\kappa x)$ and $f_0=\sqrt{2\kappa x/\pi}\,K_0(\kappa x)$, with $f_0\varphi_0'-f_0'\varphi_0=\sqrt{2\kappa/\pi}$. For $\operatorname{Re} w\ge0$, $|I_0(w)|\le C(1+|w|)^{-1/2}e^{\operatorname{Re} w}$ and $|K_0(w)|\le C(1+\log^+|w|^{-1})(1+|w|)^{-1/2}e^{-\operatorname{Re} w}$. The function $\sqrt t\,(1+\log^+t^{-1})(1+t)^{-1/2}$ is bounded, so the stated bounds hold for $\varphi_0,f_0$, and the Green kernel $\sqrt{xv}\,[I_0(\kappa x)K_0(\kappa v)-K_0(\kappa x)I_0(\kappa v)]$ is bounded by $C|\kappa|^{-1}e^{\operatorname{Re}\kappa|x-v|}$. Iterating the Volterra equations from $0$ and from $\infty$, with $\widetilde V\in L^1$, gives the bounds for $\varphi$ and $f$. Finally $(f\varphi_0'-f'\varphi_0)'=-\widetilde Vf\varphi_0$ gives $F=\sqrt{2\kappa/\pi}+\int_0^\infty\widetilde Vf\varphi_0\,\mathrm d x$ for $\operatorname{Re}\kappa>0$ (and by continuity on the imaginary axis), and the integral is $O(|\kappa|^{-1/2})$. ∎

**Step 1: the data determine $c$, $d$ and $F$.** Let $A_1,A_2$ belong to $D_1,D_2$ and $c_*=\max(c_1,c_2)$. By Lemma 20 the function $e^{-c_*\kappa}(A_1-A_2)$ is bounded and analytic in $\operatorname{Re}\kappa>\frac14$. (Boundedness near the line $\operatorname{Re}\kappa=\frac14$ holds because $F$ is continuous there and $|\kappa|\ge\frac14$ in (29).) It vanishes at $\ell+\frac12$, $\ell\in\mathcal L$. The zeros of a nonzero bounded analytic function in a half plane satisfy the Blaschke condition, here $\sum_{\mathcal L}1/\ell<\infty$. So $A_1\equiv A_2$. By (29) and Lemma 20, for real $\kappa\to\infty$,

$$
A(\kappa)=\sqrt{\frac d{4\pi\kappa}}\;e^{c\kappa}\,\bigl(1+O(\kappa^{-1})\bigr),
\tag{30}
$$

which gives $c_1=c_2$, then $d_1=d_2$, then $F_1\equiv F_2=:F$ in $\operatorname{Re}\kappa>-\frac12$.

**Step 2: a Borg–Marchenko argument.** For fixed $x>0$ set

$$
\Delta(\kappa)=\frac{\varphi_1f_2-\varphi_2f_1}{F}(x,\kappa),\qquad \operatorname{Re}\kappa>-\tfrac12 .
$$

In the strip $|\operatorname{Re}\kappa|<\frac12$ both $f_j(x,\pm\kappa)$ are defined, their Wronskian $f_j(\kappa)f_j'(-\kappa)-f_j'(\kappa)f_j(-\kappa)$ is $2\kappa$, and

$$
2\kappa\,\varphi_j=F(\kappa)f_j(\cdot,-\kappa)-F(-\kappa)f_j(\cdot,\kappa).
\tag{31}
$$

Solving for $f_j(\kappa)$ and inserting, the terms with $\varphi_1\varphi_2$ cancel and $\Delta(\kappa)=\Delta(-\kappa)$ as meromorphic functions in the strip. Hence $\Delta$ extends to an even meromorphic function on $\mathbb C$. Its possible poles are zeros of $F$ in $\operatorname{Re}\kappa\ge0$ and their reflections. We show there are none. At a zero of $F$ with $\operatorname{Re}\kappa>0$, $\varphi$ decays exponentially, and $(\overline{\kappa}^2-\kappa^2)\int_0^\infty|\varphi|^2\,\mathrm d x=[\varphi\overline{\varphi}'-\varphi'\overline\varphi]_0^\infty=0$, the lower limit vanishing because $\varphi=\sqrt x\,(1+O(x^2))$. So $\kappa$ is real. For $\kappa\ge\frac12$, $\phi$ is positive and nondecreasing by (1), so it is not decaying and $F\ne0$. So nonzero zeros in $\operatorname{Re}\kappa\ge0$ lie in the strip. There $F(\kappa)=F(-\kappa)=0$ would give $\varphi_j=0$ by (31), so $F(-\kappa)\ne0$, and $\Delta(-\kappa)$, hence $\Delta(\kappa)$, is finite. At $\kappa=0$, differentiating (31) shows $F(0)$ and $F'(0)$ are not both zero; $\Delta$ has at most a simple pole there, and an even function has none. So $\Delta$ is entire. By Lemma 20 $|\Delta|\le C/|\kappa|$ for large $|\kappa|$ in $\operatorname{Re}\kappa\ge0$, hence everywhere by evenness, and $\Delta\equiv0$.

Thus $\varphi_1f_2=\varphi_2f_1$. For real $\kappa\ge\frac12$ put $q=\varphi_1/\varphi_2=f_1/f_2$, which is positive because $\phi>0$ and, by the argument for $\chi$ in Section 3, $f_j>0$ (for $\ell=0$ the decaying solution is a positive multiple of $\int_s^\infty\,\mathrm d v/D$). The logarithmic derivatives satisfy $\varphi_1'/\varphi_1-f_1'/f_1=\varphi_2'/\varphi_2-f_2'/f_2$, while the two sides equal $F/(\varphi_1f_1)$ and $F/(\varphi_2f_2)$. So $q^2=1$, $\varphi_1=\varphi_2$ and $V_1=V_2$.

**Step 3: from $V$ to $D$.** For $\ell=0$ the regular solution is $\phi_0=1$, so $D^{1/4}=\sqrt{d/2}\,\varphi(x,\tfrac12)$ as a function of $x$. Both factors are now known, and $s=1+\int_0^xD^{1/2}\,\mathrm d x'$. So $s(x)$ and $D(s)$ coincide for the two profiles. ∎

**The decay condition is sharp in the power.** Zeros of $F$ in $(0,\frac12)$ do occur, and the usual ambiguity of norming constants is absent only because (2) makes $f$ analytic up to $\operatorname{Re}\kappa=-\frac12$.

**Proposition 21.** Let $0<\alpha<1$ and replace (2) by $D=s^2+O(s^{2-\alpha})$, $D'=2s+O(s^{1-\alpha})$, $D''=2+O(s^{-\alpha})$. Then there are $D_1\ne D_2$, with equal $d$, such that $A_\ell[D_1]=A_\ell[D_2]$ for all $\ell$.

*Proof.* The quadratic form of $-\partial_x^2+V$ on $D^{1/4}\eta$, $\eta\in C_c^\infty(1,\infty)$, is $\int D\eta_s^2\,\mathrm d s-\frac14\int\eta^2\,\mathrm d s$. Making $D_1\in\mathcal D$ small on a long interval gives a lowest eigenvalue $-\kappa_0^2$ with $\frac\alpha2<\kappa_0<\frac12$; it is attained because $V\to0$ at infinity. Let $\phi_*$ be the regular solution of $(D_1\phi_*')'=(\kappa_0^2-\frac14)\phi_*$, $\phi_*(1)=1$, so $\phi_*=O(s^{-1/2-\kappa_0})$. For small $\gamma>0$ set

$$
m=1-\frac{\gamma\,\phi_*\int_1^s\phi_*}{1+\gamma\int_1^s\phi_*^2},\qquad
 ds_2=m^2ds,\quad s_2(1)=1,\qquad D_2(s_2)=m^4D_1(s).
$$

This is the double commutation (Gelfand–Levitan) transformation $V_2=V_1-2\partial_x^2\log(1+\gamma\int_1^s\phi_*^2)$, written in $s$ through Step 3 above. It maps the regular solution $\varphi_1(\kappa)$ to $\varphi_1-\gamma\varphi_*\bigl(\int_0^x\varphi_*\varphi_1\bigr)/(1+\gamma\int_0^x\varphi_*^2)$, where $\varphi_*=D_1^{1/4}\phi_*$, and $(\kappa^2-\kappa_0^2)\int_0^x\varphi_*\varphi_1=\varphi_*\varphi_1'-\varphi_*'\varphi_1$. For $\kappa\ge\frac12$ the relative change of $\varphi_1$ is $O(e^{-2\kappa_0x})$, so $F_2=F_1$ there. At $\kappa=\frac12$ this gives $m=1+O(s^{-2\kappa_0})$ (and $m>0$ for small $\gamma$), so $s_2=s+O(s^{1-2\kappa_0})$, $c_2=c_1$, $d_2=d_1$, and $D_2$ satisfies the relaxed conditions because $m'=O(s^{-2\kappa_0-1})$, $m''=O(s^{-2\kappa_0-2})$ and $2\kappa_0>\alpha$. By (29) all $A_\ell$ agree. $V_2\ne V_1$ since $V_2-V_1$ is a nonzero multiple of $e^{-2\kappa_0x}$ to leading order. ∎

This concerns the amplitudes $A_\ell$. The metric functions of $D_2$ need not satisfy the hypotheses of Proposition 1, so we do not claim a counterexample for the absorption probabilities.

**Remarks.** (i) Equation (30) reads the temperature off the high partial waves: $\log(A_\ell\sqrt{4\pi\kappa})=c\kappa+\frac12\log d+O(1/\ell)$ with $\kappa=\ell+\frac12$. The limit $\omega\to0$ is taken first at each $\ell$. (ii) Section 16 makes the proof quantitative. (iii) Only $D$ is determined. In the coordinate $s$ the metric is the one displayed in Section 3, and a small change of the increasing function $y(s)$, supported away from the horizon and infinity, leaves every $A_\ell$ unchanged. The extra term $(\omega R)^2y^4/D$ of the time-dependent equation removes this degeneracy, as shown in Section 14.

## 12. Electromagnetic waves

A test Maxwell field on the same background has for every $\ell\ge1$ two modes, one of each parity. In four dimensions both obey

$$
u_{**}+\Bigl(\omega^2-\ell(\ell+1)\frac f{r^2}\Bigr)u=0,\qquad r=Ry,
\tag{32}
$$

where $*$ denotes $\,\mathrm d/\,\mathrm d r_*$ with $\,\mathrm d r_*=\,\mathrm d r/\sqrt{fg}$. The metric enters only through $f/r^2$ as a function of $r_*$, that is, through the optical metric $\,\mathrm d r_*^2+(r^2/f)\,\,\mathrm d\Omega^2$, as the conformal invariance of Maxwell's equations requires. Let

$$
x=\int_R^r\frac{\,\mathrm d r}{r\sqrt g},\qquad h(x)=\frac f{r^2}.
$$

Since $\,\mathrm d r_*=h^{-1/2}\,\mathrm d x$, the function $h(x)$ and the optical metric determine each other, and $h(x)$ determines the metric up to a conformal factor. For the scalar field $x$ is the variable of Section 11, and there $r^2f$ took the place of $h$.

In this section $f,g$ satisfy the hypotheses of Proposition 1 and $f''=O(y^{-3})$. This implies $D\in\mathcal D$. Let $u_\ell$ be the solution of (32) at $\omega=0$ that is $1$ at the horizon.

**Theorem 22 (Photons).** (i) The limit $a_\ell=\lim_{r\to\infty}r^{-\ell-1}u_\ell>0$ exists, and the absorption probability of either parity obeys

$$
\lim_{\omega\to0}\frac{\Gamma^{\rm em}_\ell(\omega)}{\omega^{2\ell+2}}=\frac4{[(2\ell+1)!!]^2a_\ell^2}.
\tag{33}
$$

(ii) The limits (33) with $\ell\in\mathcal L\subset\{1,2,\dots\}$, $\sum_{\mathcal L}1/\ell=\infty$, determine $h(x)$ and $T_H$.

(iii) The limits (33) and (3) with $\ell\in\mathcal L$ together determine the metric.

So low-frequency photons determine the optical geometry outside the horizon: the spatial paths and coordinate travel times of light rays, the deflection angle as a function of the impact parameter, and the critical impact parameter $(\max h)^{-1/2}$, which is the radius of the shadow for a distant observer. They do not determine the areal radius: every metric $\Omega^2g_{\mu\nu}$, with $\Omega$ static, spherical, positive and smooth up to the horizon and tending to $1$ at infinity, gives the same $\Gamma^{\rm em}_\ell$ at all frequencies. That two fields are needed is known in holography: Fan and Yang [25] reconstruct the function that corresponds to $h$ from the two-point functions of a gauge field at all frequencies, note that in a four-dimensional bulk the conformal factor stays free, and that a further field, such as a scalar, must be added. Here the space is asymptotically flat and the data are the leading coefficients at zero frequency, with $\ell$ as the spectral parameter. For massless Dirac fields between two asymptotically hyperbolic ends, zero-energy data do not determine the metric function [5, 6], and whether at a fixed nonzero energy the transmission coefficients alone determine it is left open in [6]. Under a priori bounds on the metric the exact $a_\ell$ with $\ell\le N$ determine $h$ with an error that is a power of $1/N$ (Theorem 32). By (iii) the leading limits of two fields replace the higher orders in $\omega$ and the conditions on the tails in Theorems 4 and 5.

*Proof.* (i) The proof in Section 2 applies to (32), with $u_0=u_\ell$, because $f/y^2-r_*^{-2}=O(r_*^{-3}\log r_*)$ (units $R=1$ there). At $\omega=0$, $u_*$ increases as long as $u>0$ and vanishes at the horizon, so $u_\ell\ge1$ is nondecreasing and $a_\ell>0$, as for the scalar field.

(ii) Since $\partial_*=h^{1/2}\partial_x$, the static equation is $(h^{1/2}u_x)_x=\ell(\ell+1)h^{1/2}u$. With $\psi=h^{1/4}u$ and $\kappa=\ell+\frac12$ it becomes

$$
\psi''=(\kappa^2+V)\psi,\qquad V=\frac{(h^{1/4})''}{h^{1/4}}-\frac14 .
\tag{34}
$$

Let $\theta=\log h^{1/4}=\frac14\log f-\frac12\log r$. Then $\partial_x=y\sqrt g\,\partial_y$ gives $\theta'=\sqrt g\,(\frac{yf_y}{4f}-\frac12)=-\frac12+O(y^{-1})$ and $\theta''=O(y^{-1})$. Moreover $x=\log r+c+O(r^{-1})$ for a constant $c$. So $V=\theta'^2+\theta''-\frac14=O(e^{-x})$. In the variable $\sigma=\int_1^s\,\mathrm d v/y^2$ one has $\,\mathrm d x=h^{-1/2}\,\mathrm d\sigma/R$, and $R^2h$ is a $C^2$ function of $\sigma$ near $0$ with $R^2h=d\,\sigma+O(\sigma^2)$, $d=4\pi RT_H$; as after (28), $V+\frac1{4x^2}=O(1)$ near $x=0$. Define $\varphi,f(x,\kappa),F$ for this $V$ as in Section 11; Lemma 20 holds. Near $x=0$, $h^{1/4}=\sqrt{\beta x/2}\,(1+O(x^2))$ with $\beta=d/R=4\pi T_H$, so $h^{1/4}u_\ell=\sqrt{\beta/2}\,\varphi$ and

$$
a_\ell=\sqrt{\frac\beta2}\;\frac{e^{c\kappa}F(\kappa)}{2\kappa}\Big|_{\kappa=\ell+\frac12}.
\tag{35}
$$

By Step 1 of Section 11 the $a_\ell$ with $\ell\in\mathcal L$ determine $c$, $\beta$ and $F$.

There is one difference from the scalar case. The equation (34) with $\kappa=\frac12$ has the solution $h^{1/4}$, which is regular at the horizon and decays, so

$$
F(\tfrac12)=0,\qquad \varphi(x,\tfrac12)=\sqrt{\tfrac2\beta}\;h^{1/4}=\sqrt{\tfrac2\beta}\;e^{c/2}f(x,\tfrac12),
\tag{36}
$$

because $h^{1/4}\sim r^{-1/2}\sim e^{(c-x)/2}$. This bound state is always present, at the edge of the strip $|\operatorname{Re}\kappa|<\frac12$ in which (31) holds. In general its normalization would be a free parameter; here it is fixed by the data, through $\beta$ and $c$. Let two metrics have the same $a_\ell$, $\ell\in\mathcal L$, and let $\Delta$ be as in Step 2. For real $\kappa>\frac12$ the regular solution of $(h^{1/2}u_x)_x=(\kappa^2-\frac14)h^{1/2}u$ with $u=1$ at the horizon is nondecreasing, while a zero of $F$ would make it $O(e^{-(\kappa-1/2)x})$; so $F\ne0$ there. The zeros of $F$ with $\operatorname{Re}\kappa>0$ are real, as before. The zero at $\frac12$ is simple, since $F'(\frac12)=\int_0^\infty\varphi(x,\frac12)f(x,\frac12)\,\mathrm d x>0$. By (36) the numerator $\varphi_1f_2-\varphi_2f_1$ of $\Delta$ vanishes at $\kappa=\frac12$. So $\Delta$ is analytic there. The rest of Step 2 is unchanged: $\Delta$ is even in the open strip, and its values for $\operatorname{Re}\kappa\le-\frac12$ are defined by reflection, so $f(x,\kappa)$ is not needed there. The extended function is entire, and it vanishes. For real $\kappa>\frac12$ the functions $\varphi_j$ and $f_j$ are positive, and it follows that $\varphi_1=\varphi_2$ and $V_1=V_2$. By (36) $h_1=h_2$.

(iii) The limits (3) give $R^{-\ell-1}A_\ell$, the values at $\kappa=\ell+\frac12$ of $B(\kappa)=R^{-\kappa-1/2}A(\kappa)$. By (29) $B$ has the form treated in Step 1 of Section 11, with $c-\log R$ for $c$, so $B$ is determined for $\operatorname{Re}\kappa>0$, and $B(\frac12)=A_0/R=1/R$ gives $R$. By Theorem 2 we then know $D$, hence $r^2f=R^2D$ as a function of $x$. With (ii), $r^4=(r^2f)/h$ is known as a function of $x$. Then $f=r^2h$, and $r_x=r\sqrt g$ gives $g$. ∎

**What fixes the bound state.** Let $\sigma$ be as above and $\widehat D=f/y^2$, in units $R=1$. The static equation is $(\widehat Du_\sigma)_\sigma=\ell(\ell+1)u$, and $\sigma_\infty=\sigma(\infty)$ is finite. For real $C$ with $b=1+C\sigma_\infty>0$ put

$$
\tilde\sigma=\int_0^\sigma\frac{\,\mathrm d v}{(1+Cv)^2},\qquad \widetilde D(\tilde\sigma)=\frac{\widehat D(\sigma)}{(1+C\sigma)^4},\qquad \tilde u=(1+C\sigma)u-\frac{C\widehat Du_\sigma}{\ell(\ell+1)} .
$$

Then $x$, $F$ and $d$ are unchanged, $\tilde u$ solves the new equation, and

$$
\tilde a_\ell=b^{-2\ell-1}a_\ell .
\tag{37}
$$

This is the change of the normalization of the bound state. In (35) it changes $c$ by $-2\log b$. Each member is the optical metric of metrics that satisfy our hypotheses, because the areal radius can be chosen freely as an increasing function with the right behaviour at the two ends. A change of the unit of length multiplies $a_\ell$ by $\lambda^{\ell+1}$, so it can compensate (37) except for a common factor $b$. Hence the ratios $a_\ell/a_{\ell'}$ alone would leave a one-parameter family of optical metrics.

**Comparing the two fields.**

**Proposition 23.** If $f=g$, then for every $\ell\ge1$

$$
\lim_{\omega\to0}\frac{\Gamma^{\rm em}_\ell}{\Gamma_\ell}=\Bigl(\frac{\ell+1}\ell\Bigr)^2 .
\tag{38}
$$

Conversely, if (38) holds for all $\ell\in\mathcal L$, $\sum_{\mathcal L}1/\ell=\infty$, then $f=g$.

*Proof.* Let $R=1$. If $f=g$, then $y=s$ and $f=D/s^2$. Put $u=s\phi_\ell-D\phi_\ell'/(\ell(\ell+1))$. By (1) $u'=s\phi_\ell'$, and

$$
(fu')'=\Bigl(\frac{D\phi_\ell'}s\Bigr)'=\frac{\ell(\ell+1)\phi_\ell}s-\frac{D\phi_\ell'}{s^2}=\frac{\ell(\ell+1)}{s^2}\,u .
$$

This is the static form of (32), and $u(1)=1$. So $u=u_\ell$, and $\phi_\ell\sim A_\ell s^\ell$ gives $a_\ell=\frac\ell{\ell+1}A_\ell$. Compare (3) and (33).

For the converse let $\hat g_{\mu\nu}$ be the metric with the same $R$ and $D$ and with $\hat y=s$, so $\hat f=\hat g=D/s^2$. It has the same $A_\ell$. The first part is an algebraic identity between the static solutions, so $\hat a_\ell=\frac\ell{\ell+1}A_\ell$ for all $\ell$, and the assumption says that $a_\ell=\frac\ell{\ell+1}A_\ell$ for $\ell\in\mathcal L$. Here $\hat f-1$, $s\hat f'$ and $s^2\hat f''$ are $O(s^{-1}\log s)$, which gives $V=O(xe^{-x})$ in (34). The proof of (ii) used only this and the numbers $a_\ell$, so $\hat h=h$ as functions of $x$. Since $D$ is the same function of $x$, $\hat y=y$ and $s=y$, that is, $f=g$. ∎

So the ratio of the two absorption probabilities tests $g_{tt}g_{rr}=-1$ without further knowledge of the metric. In general relativity this is the condition $e+p_r=0$ on the energy density $e$ and the radial pressure. For RN (38) gives $a_\ell R^{\ell+1}=\binom{2\ell}{\ell-1}d^{-\ell}$.

**Holes with the same scalar absorption.** The holes of Proposition 13 have the scalar limits of RN. If $y\ne s$, the photon limits differ from those of RN for some $\ell$ in every $\mathcal L$, by Proposition 23. For the string dilaton hole ($a=1$ in [15, 16]) and a minimally coupled test Maxwell field, the ratio of the limits (33) to those of the RN hole of the same $R$ and $T_H$ is $1.008,1.069,1.338$ for $\ell=1$ and $1.005,1.042,1.193$ for $\ell=2$, at $d=0.8,0.5,0.2$. The Maxwell fields of these theories couple to the scalars and to gravity, so this is a statement about an additional test field. On a charged RN hole, too, electromagnetic and gravitational perturbations mix at linear order, and (33) refers to an additional, uncharged test field.

A numerical test of (i) with $f=\frac{s-1}{s+0.3}(1+\frac1{2s^2})$, $y=s+0.2(1-\frac1s)$ gives for the ratio of the two sides of (33) at $\omega R=0.02,0.01,0.005$ the values $1.0899,1.0429,1.0210$ for $\ell=1$ and $1.0890,1.0427,1.0209$ for $\ell=2$. Equation (37) was checked to $3\times10^{-9}$. Equation (38) was checked to $10^{-8}$ for $f=g=(1-\frac1y)(1+\frac1{2y^2})$ and $\ell\le3$.

## 13. Axial gravitational waves

The equations of gravitational waves depend on the theory and on the matter. We consider the axial (odd-parity) waves with $\ell\ge2$ in general relativity when the matter does not respond to them: the metric perturbation $h_{a\varphi}$ ($a=t,r$) changes the stress tensor only by $\delta T_{a\varphi}=p_t\,h_{a\varphi}$, and $\delta T_{\theta\varphi}=0$. This is the case for minimally coupled scalar fields with any potential [30, 29], and it is the irrotational closure of [31] for anisotropic fluids. Then

$$
u_{**}+\Bigl(\omega^2-(\ell-1)(\ell+2)\frac f{r^2}-r\Bigl(\frac1r\Bigr)_{**}\Bigr)u=0 .
\tag{39}
$$

For Schwarzschild this is the Regge–Wheeler equation. On a charged RN hole axial gravitational and electromagnetic waves mix, and (39) does not apply. Other assumptions about a fluid change the potential [31]. We take (39) as the definition of the problem, for metrics as in Section 12, and use $x$, $h$, $c$ and $\beta=4\pi T_H$ from there. Put

$$
w(x)=\frac{\sqrt f}{r^3}=\frac{\sqrt h}{r^2}.
$$

At $\omega=0$, $v=ru$ satisfies $(wv_x)_x=(\ell-1)(\ell+2)\,w\,v$. The static scalar and Maxwell fields satisfy the same equation with $\ell(\ell+1)$ in place of $(\ell-1)(\ell+2)$ and with the weights $r\sqrt f$ and $\sqrt f/r$. So for spin $0,1,2$ the weight is $r^{1-2\cdot{\rm spin}}\sqrt f$, always as a function of the same $x$. Let $u_\ell$ be the static solution of (39) that is $1$ at the horizon, and $\Gamma^{\rm ax}_\ell(\omega)$ the transmission probability of (39).

**Theorem 24 (Axial gravitational waves).** (i) For $\ell\ge2$ the limit $b_\ell=\lim_{r\to\infty}r^{-\ell-1}u_\ell>0$ exists, and $\lim_{\omega\to0}\omega^{-2\ell-2}\,\Gamma^{\rm ax}_\ell=4/([(2\ell+1)!!]^2b_\ell^2)$.

(ii) The $b_\ell$ with $\ell\in\mathcal L\subset\{2,3,\dots\}$, $\sum_{\mathcal L}1/\ell=\infty$, determine $T_H$, $c$ and the function $F$ of the potential $V$ in (41). If $F$ has no zero in $[\frac12,\frac32)$, then the $b_\ell$ and $R$ determine $w(x)$, and if also $f=g$, the $b_\ell$ alone determine the metric. If the matter is a minimally coupled scalar field, or more generally if $e+p_t=0$, then the $b_\ell$ and $R$ determine the metric.

(iii) The Schwarzschild metric is not determined, not even with the scalar limits (3) or with the photon limits (33) for all $\ell$, nor under the condition $f=g$, nor among the holes with a minimally coupled scalar field. Let $r$ be the areal radius of the Schwarzschild metric with $f=1-R/r$, let $\sigma=R/r$, and

$$
q=1+\frac{C\,\sigma(1-\sigma)(1-\frac32\sigma)}{2(1+CP)},\qquad P=\frac29\Bigl[\Bigl(1-\frac32\sigma\Bigr)^3+\frac18\Bigr].
\tag{40}
$$

For real $C$ and $\gamma$ near $0$ and $a>0$ the following metrics, given by $\tilde f$ and $\tilde r$ at the same $x$, with $\tilde g=(\tilde r_x/\tilde r)^2$, have the $T_H$ and all $b_\ell$, $\ell\ge2$, of Schwarzschild:

$$
\begin{aligned}
\text{(A)}\quad&\tilde r=r\,q^{-1/2},\quad\tilde f=f\,q,&&\text{with the same limits (3) for all }\ell\ge0;\\
 \text{(B)}\quad&\tilde g_{\mu\nu}=\Omega^2g_{\mu\nu},\quad\Omega=1-\gamma\sigma^3\ \text{ or }\ \Omega=\frac1q,&&\text{with the same }\Gamma^{\rm em}_\ell(\omega)\text{ for all }\ell,\omega;\\
 \text{(C)}\quad&\Bigl(\frac R{\tilde r}\Bigr)^3=\sigma^3+\frac{3C}4\,\frac{\sigma^4(1-\sigma)^2}{1+CP},\quad\tilde f=\tilde g=\frac{\tilde r^6}{r^6}\,f\,q^4;&&\\
 \text{(D)}\quad&\tilde r=r\,\frac{N^{3/4}}K,\quad\tilde f=f\,\frac{N^{1/2}}{K^2},&&K=1+a(2\sigma-\sigma^2),
\end{aligned}
$$

$$
N=1+4a\sigma-6a\sigma^2+a\Bigl(2+\frac a{1+a}\Bigr)\sigma^3-\frac{a^2\sigma^4}{1+a} .
$$

The metrics (D) solve Einstein's equations with a real, minimally coupled scalar field $\Phi$ and a potential $U(\Phi)$. The horizon radius is $R$ in (A), (C) and for $\Omega=1/q$, $(1-\gamma)R$ for the other $\Omega$, and $R/(1+a)$ in (D).

*Proof.* (i) The potential in (39) vanishes exponentially as $r_*\to-\infty$ and is $\ell(\ell+1)r_*^{-2}+O(r_*^{-3}\log r_*)$ as $r_*\to\infty$, so the proof in Section 2 applies. Since $v=ru_\ell$ is positive and increasing for $\ell\ge2$, it is not the decaying solution, and $b_\ell>0$.

(ii) With $\psi=w^{1/2}v=h^{1/4}u$ the static equation is

$$
\psi''=(\kappa^2+V)\psi,\qquad V=\frac{(w^{1/2})''}{w^{1/2}}-\frac94,\qquad\kappa=\ell+\tfrac12 .
\tag{41}
$$

As for (34), $(\log w^{1/2})'=-\frac32+O(y^{-1})$ and its derivative is $O(y^{-1})$, so $V=O(e^{-x})$, and $V+\frac1{4x^2}=O(1)$ near $x=0$. Again $h^{1/4}u_\ell=\sqrt{\beta/2}\,\varphi$, so

$$
b_\ell=\sqrt{\frac\beta2}\;\frac{e^{c\kappa}F(\kappa)}{2\kappa}\Big|_{\kappa=\ell+\frac12},
\tag{42}
$$

and Step 1 of Section 11 gives $c$, $\beta$ and $F$ in $\operatorname{Re}\kappa>-\frac12$. The zeros of $F$ in $\operatorname{Re}\kappa>0$ are real, and $v$ shows that $\frac32$ is the largest one. There

$$
\varphi(x,\tfrac32)=\sqrt{\tfrac2\beta}\,R\,w^{1/2}=n\,f(x,\tfrac32),\qquad n=\sqrt{\tfrac2\beta}\,R\,e^{3c/2}.
\tag{43}
$$

Let two metrics have the same $b_\ell$, $\ell\in\mathcal L$, and the same $R$. In Step 2 of Section 11 the numerator of $\Delta$ vanishes at $\kappa=\frac32$ by (43), and the zeros of $F$ are simple, so $\Delta$ is analytic there. If there are no zeros in $[\frac12,\frac32)$, the rest is unchanged. For real $\kappa>\frac32$ the functions $\varphi_j,f_j$ are positive, and we get $V_1=V_2$ and, by (43), $w_1=w_2$.

If $f=g$, then $r_x=r\sqrt f=r^4w$, so

$$
r^{-3}=3\int_x^\infty w\,\mathrm d x' .
\tag{44}
$$

For $x=0$, (43) and $\int_0^\infty\varphi(x,\kappa_0)f(x,\kappa_0)\,\mathrm d x=F'(\kappa_0)/(2\kappa_0)$ at a zero $\kappa_0$ give

$$
R^{-2}=\sqrt{\tfrac\beta2}\;e^{3c/2}\,F'(\tfrac32).
\tag{45}
$$

So $R$ is determined, then $w$, then $r$ by (44) and $f=r^6w^2$.

Einstein's equations give, for all $f,g$,

$$
\Bigl(\frac{h_x}w\Bigr)_x+\frac{2h}w=16\pi r^2(e+p_t)\,\frac hw .
\tag{46}
$$

Let $e+p_t=0$. Then $v=h_x/w$ satisfies $wv_x=-2h$ and hence $(wv_x)_x=-2wv$, the static equation for $\ell=0$. It is regular at the horizon, where $v=\beta R^2$, and $v\sim-2e^{x-c}$ at infinity. So $w^{1/2}v$ is a decaying regular solution with $\kappa=\frac12$, and

$$
\varphi(x,\tfrac12)=\frac{w^{1/2}v}{R\sqrt{\beta^3/2}}=-\Bigl(\frac2\beta\Bigr)^{3/2}\frac{e^{c/2}}R\,f(x,\tfrac12).
\tag{47}
$$

As $v$ is decreasing, it has one zero, and so $\frac12$ and $\frac32$ are the only zeros of $F$ in $[\frac12,\infty)$. For two such metrics with the same $b_\ell$ and $R$ the numerator of $\Delta$ vanishes at both zeros, by (43) and (47), and the zero at $\frac12$ is simple, since $F^{\prime}(\frac12)=\int_0^\infty\varphi f\,\mathrm d x\ne0$ by (47). So $\Delta$ is analytic there, as in Theorem 22. So $V$ is determined, then $w$ and $v$, then $h=-\frac12wv_x$ and $r^4=h/w^2$. For a static scalar field $T^t{}_t=T^\theta{}_\theta$, that is, $e+p_t=0$.

(iii) Let $R=1$. For Schwarzschild $u=\sigma$ and $u=1-\frac32\sigma$ are static solutions of (39) with $\ell=1$ and $\ell=0$. They are regular at the horizon, and $\psi_0=h^{1/4}\sigma=w^{1/2}$ and $\psi_1=h^{1/4}(1-\frac32\sigma)$ decay like $e^{-3x/2}$ and $e^{-x/2}$. So $F$ has the zeros $\frac32$ and $\frac12$. Since $h^{1/2}\,\mathrm d x=-\,\mathrm d\sigma$,

$$
\int_0^x\psi_1^2=P,\qquad\int_0^x\psi_0\psi_1=-\tfrac12\sigma^2(1-\sigma),\qquad\int_0^x\psi_0^2=\tfrac13(1-\sigma^3).
$$

We use the double commutation from the proof of Proposition 21. With $\psi_1$ it maps the regular solutions to $\tilde\varphi=\varphi-C\psi_1\int_0^x\psi_1\varphi/(1+CP)$. For $\kappa\ge\frac52$ the relative change of $\varphi$ is $O(e^{-x})$, so $F$ is unchanged there. For $\varphi\propto\psi_0$ we get $\tilde\psi_0=q\,\psi_0$. As $\int_0^\infty\psi_0\psi_1=0$, $q=1+O(\sigma)$ at infinity, and $q=1$ at the horizon. With $\psi_0$ in place of $\psi_1$, $\tilde\psi_0=\psi_0/(1+C'(1-\sigma^3)/3)$, which is $\psi_0/(1-\gamma\sigma^3)$ up to a constant factor, and the relative change of $\varphi$ is $O(e^{-3x})$. In both cases $\tilde V=(\tilde\psi_0)''/\tilde\psi_0-\frac94$. So a metric with

$$
\tilde w^{1/2}=q\,w^{1/2}\qquad\text{or}\qquad\tilde w^{1/2}=\frac{w^{1/2}}{1-\gamma\sigma^3},
$$

$\tilde r=r(1+O(\sigma))$ and the same $\beta$ has the same $b_\ell$ by (42). In (A) $\tilde r\sqrt{\tilde f}=r\sqrt f$ and $\sqrt{\tilde f}/\tilde r^3=q^2w$. The first equation says that $D$, as a function of $x$, and $R$ are unchanged, and hence so are the limits (3). In (B) $\tilde h=h$ and $\tilde w=w/\Omega^2$. In (C) $\tilde w=q^2w$, and

$$
3\int_x^\infty\tilde w\,\mathrm d x'=\sigma^3+\frac{3C}4\,\frac{\sigma^4(1-\sigma)^2}{1+CP}
$$

because $\int_0^x\tilde\psi_0^2=\int_0^x\psi_0^2-C(\int_0^x\psi_0\psi_1)^2/(1+CP)$. So (44) defines $\tilde r$, with the value $1$ at the horizon, and $\tilde f=\tilde g=\tilde r^6\tilde w^2$. For $C,\gamma$ near $0$, $\tilde r$ increases with $r$, and $\tilde f$, $\tilde g$ are smooth functions of $\sigma\in[0,1]$ that satisfy the hypotheses. Near the horizon $\tilde h=h\,(1+O(1-\sigma))$, so $\beta$ is unchanged.

For (D) we use both transformations, with the constants $3a$ for $\psi_0$ and $-4a/(1+a)$ for $\psi_1$. The determinant $(1+3a\int\psi_0^2)(1-\frac{4a}{1+a}\int\psi_1^2)+\frac{12a^2}{1+a}(\int\psi_0\psi_1)^2$, with integrals from $0$ to $x$, equals $N$, and $\tilde\psi_0\propto\psi_0K/N$. This is $\tilde w^{1/2}$ for (D), where $\tilde h=h/N$, $N=K=1$ at infinity, and $N=1$, $K=1+a$ at the horizon. So the $b_\ell$ and $\beta$ are unchanged. Equation (46) gives $e+p_t=0$. In the Bernstein basis on $[0,1]$ the coefficients of $N$ and of $\partial_\sigma(\sigma KN^{-3/4})N^{7/4}$ are polynomials in $a$, divided by powers of $1+a$, with coefficients $\ge0$. So $N>0$, and $\tilde r$ increases with $r$. Finally, $\tilde g\,\Phi_{\tilde r}^2=e+p_r$ holds for

$$
\Phi_\sigma^2=\frac{N^{1/4}}{4\pi\sigma K}\,\partial_\sigma\Bigl(N^{1/2}\,\partial_\sigma\frac1{\tilde r}\Bigr)=\frac{15\,a\,(1+2a\sigma-a\sigma^2)}{64\pi(1+a)^2N^2K}\,\sum_{j=0}^3a^jc_j(\sigma),
$$

with $c_0=16(1-\sigma)$, $c_1=4(\sigma^4-4\sigma^3+12\sigma^2-18\sigma+12)$, $c_2=4(-\sigma^4-2\sigma^3+18\sigma^2-22\sigma+12)$ and $c_3=-7\sigma^4+8\sigma^3+24\sigma^2-32\sigma+16$, which are nonnegative on $[0,1]$; only $c_0$ vanishes there, at $\sigma=1$. So $\Phi$ is a real, strictly monotone and analytic function of $\sigma\in[0,1]$ (with the normalization $T_{\mu\nu}=\partial_\mu\Phi\partial_\nu\Phi-g_{\mu\nu}(\frac12(\partial\Phi)^2+U)$). Then $U=\frac12(e-p_r)$ is an analytic function of $\Phi$, and the field equation of $\Phi$ follows from the conservation of $T_{\mu\nu}$. ∎

The reason is that $\ell=0,1$ are missing. For $\kappa=\frac32$ the static equation always has a regular decaying solution, $v={\rm const}$, and the data with $\ell\ge2$ do not see its norm, which is equivalent to $R$. For Schwarzschild there is a second one at $\kappa=\frac12$. Relation (31) would fix its norm only if the zero were below $\frac12$, and this does not happen if $e+p_t\ge0$, the null energy condition in the tangential directions:

**Proposition 25.** Let Einstein's equations hold, with $e+p_t$ not identically $0$. (i) If $e+p_t\ge0$, then $F$ has a zero $\kappa_1\in(\frac12,\frac32)$, and there is a one-parameter family of metrics with the same $R$, $T_H$, $D$ and $b_\ell$, $\ell\ge2$. (ii) If $e+p_t\le0$, then $F$ has no zero in $[\frac12,\frac32)$.

*Proof.* Let $v$ be the regular solution of $(wv_x)_x=-2wv$ and $p=-wv_x$, so that $(p_x/w)_x=-2p/w$, and $p,h\sim x^2$ near $x=0$ up to constant factors. By (46)

$$
\Bigl(\frac{p\,h_x-h\,p_x}w\Bigr)_x=16\pi r^2(e+p_t)\,\frac{ph}w ,
\tag{48}
$$

and the bracket is $0$ at $x=0$. Let $e+p_t\ge0$, and suppose that $p>0$ for all $x>0$. Then the bracket is at least some $\delta>0$ for large $x$. So $p/h$ is decreasing there and $p=O(e^{-2x})$. As the solutions at infinity behave as $e^{-x}$ and $e^{-2x}$, $p$ is a multiple of the second one, both $p$ and $h$ have the form $e^{-2x}\,({\rm const}+O(xe^{-x}))$, with corresponding derivatives, and the bracket is $O(xe^{-2x})$, a contradiction. So $p$ has a zero in $(0,\infty)$. By Sturm oscillation the equation $(p_x/w)_x=(\kappa_1^2-\frac94)p/w$ has for some $\kappa_1>\frac12$ a solution that is $\sim x^2$ at $0$ and decays as $e^{-(\kappa_1+3/2)x}$. Integration by parts gives $\int p_x^2/w\,\mathrm d x=(\frac94-\kappa_1^2)\int p^2/w\,\mathrm d x$, so $\kappa_1<\frac32$. Then $v=p_x/w$ is a regular solution of the static equation, $w^{1/2}v$ decays, and $F(\kappa_1)=0$.

The double commutation with the solution $\psi_1$ at $\kappa_1$ changes $w^{1/2}$ by a factor $q=1+O(e^{-2\kappa_1x})$, with $q=1$ at the horizon, and it does not change $F(\kappa)$ for $\kappa\ge\frac52$. With $\tilde r=rq^{-1/2}$ and $\tilde f=fq$, as in (A), $D(x)$ and $R$ are unchanged, and for a small constant the hypotheses hold since $2\kappa_1>1$.

Now let $e+p_t\le0$. Up to the first zero $x_0$ of $p$ the bracket is $\le0$. At $x_0$ it would be $-hp_x/w>0$. So $p$ has no zero, and there is no $\kappa_1\in(\frac12,\frac32)$ with a decaying solution. If there were one for $\kappa_1=\frac12$, then $p=O(e^{-2x})$ and the bracket would tend to $0$, but it is nonincreasing and not identically $0$. ∎

So for $e+p_t\ge0$, not identically $0$, the $b_\ell$, $R$, $T_H$ and all scalar limits together leave the metric open. For $e+p_t\le0$, not identically $0$, the $b_\ell$ and $R$ determine $w$, and if $f=g$ the $b_\ell$ determine the metric. For $f=g=(1-\frac1y)(1-\frac{q_0}y)$, where $e+p_t$ has the sign of $q_0$, we find numerically $\kappa_1=0.835$ and $0.566$ for $q_0=0.5$ and $0.1$. A scalar test field and photons together determine the metric by Theorem 22, and axial waves then add nothing at this order.

The $b_\ell$ do not determine the mass either. From the $1/r$ term of $\tilde f$, $2M/R$ is $(4-C)/(4+C)$ in (A) and (C), and in (D) $2M=(1+2a)R$ while the horizon radius is $R/(1+a)$. In vacuum one $b_\ell$ gives the mass; for Schwarzschild $b_\ell R^{\ell+1}=\binom{2\ell}{\ell-2}$. By (8), $p_r+p_t=0$ in (A), since $D$ is that of Schwarzschild, and $e+p_r=0$ in (C). We do not claim that a reasonable matter model produces (A), (B) or (C). In (D) the matter is a scalar field with $e+p_r\ge0$ and $e+p_t=0$, but its potential is negative on and outside the horizon for every $a>0$, in accordance with the no-hair theorems: $U\tilde r^2$ is $-a\sigma^3/((1+a)K^2N)$ times a polynomial in $a$ and $\sigma$ with positive coefficients in $a$ and in the Bernstein basis in $\sigma$. At infinity $\Phi\sim1/r$ and $U$ is a negative multiple of $|\Phi|^5$ to leading order. The axial waves are stable for every potential [30]; we have not studied the other perturbations.

For (A) and (C) with $C=-2,3$, (B) with $\gamma=-0.4,0.5$ and $C=3$, and (D) with $a=0.1,\frac13,1$, integration of the static equation gives the $b_\ell$, $\ell=2,3,4$, of Schwarzschild with relative errors below $2\times10^{-8}$. The radius $(\max\tilde h)^{-1/2}$ of the shadow differs from that of Schwarzschild, for $C=3$ by $-1.9\%$ in (A) and $+6.7\%$ in (C), and by $+2.9\%$, $+9.5\%$ and $+26.5\%$ in (D). For $\Omega=1+0.3\sigma^2$, which is not in the family, the $b_\ell$ change by $-3.0\%$, $-2.1\%$ and $-1.6\%$. The ratio of the two sides in (i) for the metric (A) with $C=3$ is $1.0435,1.0157,1.0063$ at $\omega R=0.04,0.02,0.01$, $\ell=2$.

## 14. Proof of the second-order theorem

Take $R=1$, $\varepsilon=\omega R>0$, $dr_{*,j}/ds=y_j^2/D$. The wave equation is

$$
(D\phi')'-L\phi=-\varepsilon^2\frac{y_j^4}D\phi .
$$

As $(y_1^2-y_2^2)/D$ is integrable on $(1,\infty)$, we normalize $r_{*,1}-r_{*,2}\to0$ at the horizon, and $r_{*,1}-r_{*,2}\to\Delta_*\in\mathbb R$ at infinity. Let $\phi_{1,\varepsilon}$ be the ingoing solution for the first metric, $y_1\phi_{1,\varepsilon}\sim e^{-i\varepsilon r_{*,1}}$ at the horizon, with incoming amplitude $a_1(\varepsilon)$ at infinity, and $\psi_{2,\varepsilon}$ the outgoing solution for the second, $y_2\psi_{2,\varepsilon}\sim e^{i\varepsilon r_{*,2}}$ at infinity. Integrating $[D(\phi_{1,\varepsilon}'\psi_{2,\varepsilon}-\phi_{1,\varepsilon}\psi_{2,\varepsilon}')]' =-\varepsilon^2w\,\phi_{1,\varepsilon}\psi_{2,\varepsilon}$, $w=(y_1^4-y_2^4)/D$, gives for every $\varepsilon>0$

$$
2i\varepsilon\bigl(a_1e^{-i\varepsilon\Delta_*}-a_2\bigr)=\varepsilon^2\int_1^\infty w\,\phi_{1,\varepsilon}\psi_{2,\varepsilon}\,\mathrm d s .
\tag{49}
$$

**The limit.** $w$ is bounded near $s=1$ and $O(1/s)$ at infinity. With $m,n$ of Section 2, $|y_1\phi_{1,\varepsilon}|\le Cm$ for $r_*\ge X$. Writing $y_2\psi_{2,\varepsilon}=\tilde\alpha a+\tilde\beta b$ and integrating from infinity, where $|\tilde\alpha|m/n+|\tilde\beta|=O(\varepsilon^{-\ell})$, the same Gronwall argument with $m/n$ increasing gives $|y_2\psi_{2,\varepsilon}|\le C\varepsilon^{-\ell}n$. Since $mn\le r_*$, $|\varepsilon^\ell w\phi_{1,\varepsilon}\psi_{2,\varepsilon}|\le Cs^{-2}$ for $r_*\ge X$. The same estimates give $\varepsilon^\ell\psi_{2,\varepsilon}\to i^\ell(2\ell-1)!!\,\chi_\ell$ locally uniformly in $(1,\infty)$: a subsequential limit is a static solution bounded by $Cn$, hence a multiple of $\chi_\ell$, and the multiple is found by letting $X\to\infty$. On $(1,s(X)]$ let $u_2$ be the ingoing solution of the second metric and $a_2,b_2$ its incoming and outgoing amplitudes. Then

$$
y_2\psi_{2,\varepsilon}=a_2\overline{u_2}-\overline{b_2}\,u_2
 =(a_2-\overline{b_2})\,u_2-2i\,a_2\,{\rm Im}\,u_2 ,\qquad |{\rm Im}\,u_2|\le C\varepsilon(1+|r_*|),
$$

the last bound from the Volterra equation at the horizon. As $\varepsilon^{\ell}a_2=O(\varepsilon^{-1})$, the second term times $\varepsilon^\ell$ is $O(1+|\log(s-1)|)$; evaluating at $r_*=X$ shows $\varepsilon^\ell(a_2-\overline{b_2})=O(1)$. So the integrand in (49), times $\varepsilon^\ell$, is dominated by an integrable function. The argument of Section 2, keeping the phase of $j_\ell$, gives $2i\varepsilon a_2\sim-i^\ell(2\ell+1)!!\,\varepsilon^{-\ell}A_\ell$, and

$$
\frac{a_1e^{-i\varepsilon\Delta_*}}{a_2}=1-\frac{\varepsilon^2}{(2\ell+1)A_\ell}\int_1^\infty w\phi_\ell\chi_\ell\,\mathrm d s+o(\varepsilon^2).
$$

The coefficient is real and $\Gamma_\ell=|a|^{-2}$, which gives (5).

**Different tails: $\alpha_1=\alpha_2$.** Let $\beta=\beta_1-\beta_2\ne0$. Now $w=4\beta+O(s^{-1}\log s)$, $(y_1^2-y_2^2)/D=O(s^{-2})$, and (49) still holds. The estimates above give $|\phi_{1,\varepsilon}\psi_{2,\varepsilon}/a_2|\le C\varepsilon/s$ for $2\le s\le1/\varepsilon$ and at most $C/s^2$ for $s\ge1/\varepsilon$, and an integrable multiple of $\varepsilon$ for $s\le2$. They also give $\phi_{1,\varepsilon}\psi_{2,\varepsilon}/a_2=-\frac{2i\varepsilon}{(2\ell+1)s}(1+o(1))$ uniformly for $S_0\le s\le\delta/\varepsilon$, as $\varepsilon\to0$, then $S_0\to\infty$ and $\delta\to0$. Hence

$$
\frac{a_1e^{-i\varepsilon\Delta_*}}{a_2}=1+\frac\varepsilon{2i}\int_1^\infty w\,\frac{\phi_{1,\varepsilon}\psi_{2,\varepsilon}}{a_2}\,\mathrm d s
 =1-\frac{4\beta}{2\ell+1}\,\varepsilon^2\log\frac1\varepsilon\,(1+o(1)),
$$

which gives (7).

**Different tails: $\alpha_1\ne\alpha_2$.** Let $\alpha=\alpha_1-\alpha_2$. Now $w=4\alpha s+O(\log s)$, $r_{*,1}-r_{*,2}$ grows like $2\alpha\log s$, and we stop at $S=\varepsilon^{-3}$. Let $\theta=(r_{*,1}-r_{*,2})(S)$. At infinity $y_1/y_2=1+O(s^{-1})$ and $y_1'/y_1-y_2'/y_2=O(s^{-2})$, and $y_1\phi_{1,\varepsilon}$, $y_2\psi_{2,\varepsilon}$ have their asymptotic form up to a relative error $O((\varepsilon s)^{-1})$, also after differentiation. So

$$
\frac{a_1e^{-i\varepsilon\theta}}{a_2}=1+I+O(\varepsilon^2),\qquad
 I=\frac\varepsilon{2i}\int_1^Sw\,\frac{\phi_{1,\varepsilon}\psi_{2,\varepsilon}}{a_2}\,\mathrm d s .
\tag{50}
$$

Let $s_0=\varepsilon^{-1/2}$. On $[1,s_0]$ the bounds of the previous paragraph contribute $O(\varepsilon^2s_0)=O(\varepsilon^{3/2})$ to $I$. For $s\ge s_0$ we need the solutions with a rate. On $2\le s\le s_0$ the function $y_1\phi_{1,\varepsilon}$ and its $r_*$ derivative differ from those of the static solution by a relative $O(\varepsilon)$: near the horizon the difference is at most $C\varepsilon(1+|r_*|)$, and further out it is governed by $\varepsilon^2s_0^2=\varepsilon$. In the notation of Section 2 with $X=\varepsilon^{-1/2}$, $\delta_X=O(\eta)$, $\eta=\varepsilon^{1/2}\log\frac1\varepsilon$, so $y_1\phi_{1,\varepsilon}=A_\ell\,(a+O(\eta m))$ for $s\ge s_0$; and integrating from infinity $y_2\psi_{2,\varepsilon}=i^{\ell+1}\bigl(\rho h_\ell(\rho)+O(\eta\varepsilon^{-\ell}n)\bigr)$, $h_\ell=j_\ell+iy_\ell$, where $\rho=\varepsilon r_{*,2}$. Since $f=1+O(1/y)$ gives $D=s^2+O(s)$, for $s\le S$ one has $\varepsilon|r_{*,j}-s|=O(\varepsilon\log\frac1\varepsilon)$, so that $\rho$ may be replaced by $\varepsilon s$ within the same errors. With the value of $a_2$ found above, which holds with relative error $O(\eta)$,

$$
\frac{\phi_{1,\varepsilon}\psi_{2,\varepsilon}}{a_2}=2\varepsilon^2\Bigl(j_\ell h_\ell(\rho)+\frac{O(\eta)}{\rho(1+\rho)}\Bigr),\qquad\rho=\varepsilon s,\quad s_0\le s\le S .
$$

Therefore $I=O(\varepsilon\log\frac1\varepsilon)$ and

$$
\operatorname{Re} I=4\alpha\varepsilon\int_{\varepsilon s_0}^{\varepsilon S}\rho\,j_\ell y_\ell\,\mathrm d\rho+O\bigl(\varepsilon\,\eta\log\tfrac1\varepsilon\bigr)+O(\varepsilon^{3/2})
 =-\pi\alpha\varepsilon+o(\varepsilon).
$$

Indeed $\int_0^\infty\rho j_\ell y_\ell\,\mathrm d\rho=\frac12{\rm Im}\int\rho h_\ell^2\,\mathrm d\rho=-\frac\pi4$ for every $\ell$: turn the contour to the positive imaginary axis, where the integrand times $\,\mathrm d\rho$ is real. In $\rho h_\ell^2=\rho(j_\ell^2-y_\ell^2)+2i\rho j_\ell y_\ell$ the last term is regular at $0$, and the first is real with odd powers only. On a small quarter circle at $0$ the powers $\rho^{-3},\rho^{-5},\dots$ have real integrals, so the imaginary part comes from the coefficient of $\rho^{-1}$ alone. It is $-1$, because $j_\ell^2+y_\ell^2=\rho^{-2}+\dots$ is a polynomial in $\rho^{-2}$ and $j_\ell^2$ has no negative powers. By (50), $|a_1/a_2|=1-\pi\alpha\varepsilon+o(\varepsilon)$, which is (6).

For the last statement of Theorem 5, (6) and (7) for one $\ell$ give $\alpha_1=\alpha_2$ and $\beta_1=\beta_2$, and Theorem 4 applies.

**Uniqueness.** Let $q(x)=w(s(x))$. It is continuous and bounded on $(0,\infty)$ and $O(e^{-x})$. By $\phi_\ell=\sqrt{d/2}\,D^{-1/4}\varphi$, $\chi_\ell=e^{c\kappa}D^{-1/4}f$, $ds=D^{1/2}dx$ and (29), vanishing of (5) means $J(\ell+\frac12)=0$ on $\mathcal L$, where

$$
J(\kappa)=\frac1{F(\kappa)}\int_0^\infty q\,\varphi f\,\mathrm d x .
$$

$J$ is meromorphic in $\operatorname{Re}\kappa>-\frac12$, and by Lemma 20 and $F\ne0$ it is analytic and bounded in $\operatorname{Re}\kappa\ge\frac12$. So $J\equiv0$, as in Step 1.

Now linearize Step 2. Let $\dot\varphi$ solve $\dot\varphi''=(\kappa^2+V)\dot\varphi+q\varphi$ with $\dot\varphi=O(x^{5/2})$ at $0$, and let $\dot f$ solve the same equation with source $qf$ and $\dot f=O(e^{-(1+\operatorname{Re}\kappa)x})$ at infinity. The Volterra integral from infinity gives this solution for $\operatorname{Re}\kappa>-\frac12$, and the bound makes it unique there; $\dot\varphi$ is entire in $\kappa^2$ and $\dot f$ analytic in $\operatorname{Re}\kappa>-\frac12$. Write $[u,v]=uv'-u'v$. Integrating $[f,\dot\varphi]'=q\varphi f$ from $0$ and $[\dot f,\varphi]'=-q\varphi f$ from infinity,

$$
[f,\dot\varphi]+[\dot f,\varphi]=\int_0^\infty q\varphi f\,\mathrm d x=FJ=0 .
\tag{51}
$$

In $|\operatorname{Re}\kappa|<\frac12$, $[f(\kappa),\dot f(-\kappa)]+[\dot f(\kappa),f(-\kappa)]$ is constant and tends to $0$ at infinity, so it vanishes. Put $u=2\kappa\dot\varphi-F(\kappa)\dot f(-\kappa)+F(-\kappa)\dot f(\kappa)$. By (31) it solves the homogeneous equation; by (51), (31) and the last identity $[f(\kappa),u]=0$; and $u$ is odd in $\kappa$, so $[f(-\kappa),u]=0$ too. Hence $u=0$, that is, (31) holds with dots on $\varphi$ and $f$. It follows, as in Step 2, that $\dot\Delta=(\dot\varphi f-\varphi\dot f)/F$ is even in the strip, extends to an entire function, and is $O(|\kappa|^{-2})$, since the kernel bound of Lemma 20 gives $|\dot\varphi|\le C|\kappa|^{-3/2}e^{x\operatorname{Re}\kappa}$ and $|\dot f|\le C|\kappa|^{-1}e^{-x\operatorname{Re}\kappa}$; so $\dot\Delta=0$. For real $\kappa\ge\frac12$ put $\lambda=\dot\varphi/\varphi=\dot f/f$. Inserting in (51), the terms with $\lambda'$ cancel and $2\lambda F=0$. So $\dot\varphi=0$, hence $q\varphi=0$, $q=0$ and $y_1=y_2$. ∎

## 15. Scope and reproducibility

For a direct check of the numerical table, set $t=s-1$, $B=t(t+d)$, $L=\ell(\ell+1)$, and evolve the regular solution $v$ together with its variation $u$ and their fluxes $j,k$:

$$
v'=j/B,\qquad j'=Lv,\qquad
 u'=(k-Hv')/B,\qquad k'=Lu .
$$

The initial data at $t_0=10^{-8}$ were $(1+Lt_0/d,Lt_0,0,0)$, appropriate at leading order for the cubic zero in (18). We used an adaptive Runge–Kutta integrator with relative and absolute tolerances $10^{-11}$ and $10^{-15}$. The finite-radius estimate $u/v$ approaches $C_\ell$ with a residual tail. The following standalone Python fragment implements this check.

```python
from scipy.integrate import solve_ivp

def response(x, ell, end=1e6):
    d, L, t0 = 1-x, ell*(ell+1), 1e-8
    def rhs(t, Y):
        v, j, u, k = Y
        s, B = 1+t, t*(t+d)
        H = -2*t**3*((5-3*x)*s**2+(5-4*x)*s-3*x)/(15*s**4)
        return j/B, L*v, (k-H*j/B)/B, L*u
    init = [1+L*t0/d, L*t0, 0., 0.]
    sol = solve_ivp(rhs, (t0,end), init, rtol=1e-11, atol=1e-15)
    assert sol.success
    v, j, u, k = sol.y[:, -1]
    return u/v

for x in (0., .5, .9):
    print(x, [response(x, ell) for ell in range(1,5)])
```

The identity (4) was tested with $D_1=t(t+0.6)+5t^3/(1+t)^3$ and $D_2=t(t+0.4)$, $t=s-1$, a large deformation with different temperatures. For $\ell=1,2,4$ the two sides agree to relative accuracy $10^{-7}$. For the same $D_1$ the ratio of $A_\ell$ to (30) is $1.0116$, $1.0029$, $1.0012$ at $\ell=20,80,200$. The monotonicity in Theorem 10 was checked for $\ell=2,3,5,10$, and (8) by computer algebra. Formula (5) was compared with direct integration of the wave equation for $D=(s-1)(s-0.3)$, $y_2=s$ and $y_1-y_2$ a smooth bump on $[1.5,5]$: at $\omega R=0.04,0.02,0.01$ the left side is $5.4595,5.4040,5.3903$ for $\ell=1$ (limit $5.3858$) and $3.2431,3.2301,3.2268$ for $\ell=2$ (limit $3.2257$). For Theorem 5, direct integration with the same $D$, $y_2=s$ and $y_1=s+0.3(1-1/s)$ gives for the left side of (6), extrapolated from $\omega R=0.005,0.0025$, the values $1.896,1.889,1.887$ for $\ell=0,1,2$ (limit $1.885$); with $y_1=s+0.4(s^{-1}-s^{-2})$ the slope of the relative difference over $(\omega R)^2$ in $\log\frac1{\omega R}$ between the same two frequencies is $3.197,1.065,0.6395$ (limits $3.2,1.0667,0.64$). The construction of Proposition 21 was run for a profile with $\kappa_0=0.2337$; the ratios $\phi_\ell/s^\ell$ for the two profiles approach each other at the predicted rate $s^{-2\kappa_0}$ while $D_2/D_1$ drops to $0.22$. Formula (55) at $\kappa=\frac12$ was tested with $D_1=t(t+0.5)$ and $D_2=t(t+0.8)+3t^3/(1+t)^3$: at $x=0.3,1,2,4$ the integral and (57) agree to $4\times10^{-8}$, the values being between $-0.035$ and $-0.189$. The inversion (111), (112) was tested with $h=(z-1)^2/z^3$ and $h=(z-1)^2(z-3)/z^4$: at $x=0.5,1,2,3.5$ it reproduces $Y$ to $4\times10^{-7}$. The construction of Proposition 42 was run for $N=2,4,8,16$ with one choice of the $b_j$: $N\sup|Y|$ and $N\sup|q|$ are constant to $1\%$, and the constants in the bounds on $q,q'$ do not grow. Formula (59) at $\kappa=\frac12$ was tested with RN and $D=t(t+0.3)-gt^3/(1+t)^2$, $g=1.5,3,3.4$, where $F$ has no zero, a zero at $0.1605$ and a zero at $0.2192$: both sides agree with absolute error below $2\times10^{-7}$. The same holds for the pair $g=3$, $g=3.4$, where both $F_j$ have a zero. For Theorem 41 we tested (117), (121), (122), the Laplace transform of $T_x$, both formulas in (120), and the bounds (124). The largest value of the integral in Lemma 40 over all $|\omega'|\le\min(X,1/X)$ is an explicit integral. Divided by $u$ it is at most $9.3$ for $x$ between $0.0005$ and $6$ and $u/\ell_0$ between $10^{-3}$ and $300$, and as $u/\ell_0$ goes from $10^{-1}$ to $10^{-3}$ it does not grow: $8.68,8.66,8.75$ at $x=1$. A linear programme for the largest $|\omega(x)|$ with $|\omega'|\le\min(X,1/X)$ and $C_1=\dots=C_N=0$, on a grid and for six values of $x$, gives $N\max|\omega|=1.48,1.55,1.59,1.63$ for $N=32,64,96,128$. Formulas (66) and (67) were tested with $D=t(t+d)-gt^3/(1+t)^2$ and the pairs $(0.5,1),(0.3,3.4)$; $(0.3,3.2),(0.4,3.5)$; $(0.3,1.7),(0.3,2.3)$, which have zeros in $(0,\frac12)$ or on both sides of $0$, the left side of (66) and the two expressions for $L_2-L_1$ agree to about $10^{-7}$ at six points $0.1\le x\le6$. For the version of the construction without the logarithm, with $\kappa-\frac12$ and $(\kappa+5)^{-7}$ in (88), the flow (91) was integrated with $\lambda=5^7$, larger than the proof allows, for $N=4,8,16,32$, on RN and on $V_0-g\,e^{-((x-1)/0.35)^2}$ with $k=0.2$. At $\eta=1$ the ratios $F_2/F_1$ at $\kappa=\frac12,\dots,N+\frac12$ differ from $1$ by at most $2\times10^{-5}$, the numerical error, while $e^x|v|$ stays below $11$ and does not grow with $N$. For $k=0.2$ and $N=32$ the residue terms alone predict $N^{0.6}|\theta(1)|=0.157$, and the flow gives $0.156$. With (88) itself, $\lambda=\frac12\,5^8$ and $k=0.2$, a separate implementation (`flow_theta`) gives $N^{1-2k}|\theta(1)|/(5^{-8}\lambda\Theta)=0.046$ and $0.043$ for $N=64,1024$ in case (i), and $0.043$ for $N=64$ in case (ii). For $k=0$, $\lambda=\frac1{10}5^8$ and case (i) it gives $3.15,3.06,3.02,3.02$ for $N\sup|D^{(N)}/D_1-1|/(5^{-8}\lambda\Theta)$ at $N=8,16,32,64$. For $D_1=D_2$ the RN profile the total variation of $\Psi_x$ in (77) is $1.28,3.20,5.70,8.01,8.41$ for $x=0.05,0.3,1,3,6$, and $m\int|R|\,\mathrm d t$ stays below $11$ for $m=8,16,32,64$. For the potential $V_0-\lambda e^{-x}$ with $\lambda=0.63904$, for which $F(0)=0$, and small perturbations of it, the total variation of $\Psi_x$ in (82) is at most $12$ for $0.1\le x\le10$, and the error term in (81) is at most $4(|z_1|+|z_2|)$. In a linear model of (70), $E(\kappa)=\int_0^\infty ge^{-2\kappa y}\,\mathrm d y$ with $|g|\le q(y)e^{-y}$ and $E(\kappa_n)=0$ for $n\le N$, linear programming gives for $N^{1-2k}\max|E(-k)|$, $k=\frac14$ and $N=8,16,32,64,128$ the values $8.74,10.25,11.71,13.13,14.52$ for $q=1+y$ and $1.71,1.80,1.85,1.88,1.89$ for $q=1$. For Section 8, both formulas (20) agree with direct integration to $10^{-12}$, and the determinants of Proposition 15 are positive for $N\le6$ at random points. The $5.6\times10^{-7}$ after Proposition 17 was found by solving the optimality conditions with 60 digits. The metrics behind (17) were derived by computer algebra, and the $C_\ell$ of the table were also obtained by integrating the linearized radial equation to $s=10^6$; the two agree to $2\times10^{-5}$. A separate Claude session rederived (17) from the covariant field equations. These are tests, not parts of the proofs, except that `certify_cubic.py` is part of the proof of Proposition 17. The scripts are at [ayumuRxiv:2612.00020](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00020/) (Code and data).

The scripts and what they test (file names without `.py`):

| statement | script |
|---:|---:|
| Lemma 8, table for (18) | `check_draft` |
| Theorem 3, (30), Theorem 10 | `check_nonlinear` |
| Equation (8) | `check_gr_identity` |
| Theorem 4 | `check_second_order` |
| Theorem 5 | `check_tails` |
| Corollary 11 | `check_convex_ratio` |
| Equations (17) and their table | `modified_gravity` |
| Section 8 | `check_exact_range`, `certify_cubic` |
| Theorem 18 | `near_extremal_uniform` |
| Proposition 19 | `check_coupling` |
| Proposition 21 | `check_sharp_decay` |
| Equations (55), (59) | `check_nonlinear_stability`, `check_bound_state` |
| Equations (66), (67) | `check_ratio_contour` |
| Theorem 22, (37), (38), dilaton holes | `check_photon` |
| Theorem 24 | `check_axial`, `check_axial_families`,
 `check_axial_scalar` |
| (100), (102) | `check_photon_stability` |
| Theorem 30, linear model, ingredients for $k=0$ | `check_endpoint`, `check_endpoint_zero`, `check_zero_at_origin` |
| Equation (104) | `check_photon_partner` |
| Flow (91) | `check_optimal_flow`, `flow_theta` |
| Inversion (111), (112) | `check_linear_inversion` |
| Theorem 41 | `check_moment_form`, `check_moment_bounds`, `check_pairing`, `check_nolog` |
| Proposition 42 | `check_optimal_exponent` |

Uniqueness uses infinitely many exact amplitudes. Several questions remain open here. We have treated only axial gravitational waves, and only if the matter does not respond to them. For polar waves, for RN holes and for other theories the equations are different.

**Parts checked in Lean.** The files contain a formalization in Lean 4 with Mathlib, without unproved steps (`sorry`) or added axioms. It covers the identity (4) and the strict monotonicity in Theorem 3 for $\ell\ge1$; the comparison in Corollary 6, with $D''=2+16\pi y^2(p_r+p_t)$ as a hypothesis; and the argument of Section 11 from the properties of $\varphi$, $f$ and $F$ to $D_1=D_2$, including the statement on zeros used in Step 1 and the absence of poles in Step 2. It also covers the bounds (12) of Theorem 10 for $C_\ell=\int hM_\ell\,\mathrm d z$, without their sharpness and without (9), from the integrability of $hM_1$ and $hM_\ell$, the differential equation of $P_\ell'$, $Q_\ell'$, their signs and Wronskian, the end values of $\varrho$ and $\varrho<L/2$. The following are hypotheses there and are proved only in the text: the existence of the solutions and their behaviour at infinity, the integrability of the integrand in (4), the analyticity in $\kappa$, (31), the absence of zeros of $F$ in $\operatorname{Re}\kappa\ge\frac12$, Lemma 20, (29), and the relation of $A_\ell$ to the absorption probability. The other statements, including Section 8, have not been formalized.

## 16. Appendix: stability without linearization

For $M\ge1$ let $\mathcal D_M\subset\mathcal D$ consist of the $D$ with $1/M\le d\le M$, $D\ge s(s-1)/M$ and

$$
|D-s^2|\le Ms(1+\log s),\quad |D'-2s|\le M(1+\log s),\quad |D''-2|\le Ms^{-1}(1+\log s).
$$

By Section 11 the zeros of $F$ in $\operatorname{Re}\kappa>0$ lie in $(0,\frac12)$.

**Theorem 26 (Nonlinear stability).** Let $M\ge1$, $0\le k<\frac12$ and $0<p<1-2k$. There is $C=C(M,k,p)$ such that, if $D_1,D_2\in\mathcal D_M$, $F_2$ has no zero in $(k,\frac12)$ and $|A_\ell[D_1]/A_\ell[D_2]-1|\le\epsilon<1$ for $1\le\ell\le N$, then

$$
\sup_{s>1}\Bigl|\frac{D_1(s)}{D_2(s)}-1\Bigr|\le C\nu^{-p},\qquad \nu=\min\bigl(N,\,1+\log(1/\epsilon)\bigr).
\tag{52}
$$

If

$$
D_2\ge(s-1)^2 ,
\tag{53}
$$

then the assumption on $F_2$ holds with $k=0$, and (52) holds for every $p<1$.

By (8), (53) holds in general relativity whenever $p_r+p_t\ge0$, since then $D\ge(s-1)(s-1+d)$. By compactness (see the proof) the zeros of $F$ stay away from $\frac12$ on $\mathcal D_M$, so some exponent $p(M)>0$ is always available. For exact data the error is at most a power of $1/N$; for noisy data it is a power of $1/\log(1/\epsilon)$. This cannot be improved to a power of $\epsilon$: if $M$ is large enough, depending on $k$, the exponent of $\nu$ is optimal for all $N$ and $\epsilon$. For $\nu=N$ this follows from Theorem 31 (i), and for $\nu=1+\log(1/\epsilon)$ from (iii). That logarithmic stability is optimal, up to the value of the exponent, is known for the Calderón problem [27] and for inverse scattering on an energy interval [28]. The constant is not explicit, because the lower bounds for $F_j$ are proved by compactness; in the linearized problem it is an absolute constant times $M$, and the rate $1/N$ is optimal (Theorem 41, Proposition 42). The proof rests on an exact formula. With the notation of Section 11 let

$$
\Delta(x,\kappa)=\frac{\varphi_1f_2}{F_2}-\frac{\varphi_2f_1}{F_1}.
\tag{54}
$$

**Proposition 27.** If $D_1,D_2\in\mathcal D$ and $D_j\ge(s-1)^2$, then $F_j\ne0$ in $\operatorname{Re}\kappa\ge0$, and for $x>0$, $\kappa>0$

$$
\Delta(x,\kappa)=\frac2\pi\int_0^\infty\frac{\tau^2}{\tau^2+\kappa^2}\,\varphi_1\varphi_2(x,i\tau)
 \Bigl[\frac1{|F_2(i\tau)|^2}-\frac1{|F_1(i\tau)|^2}\Bigr]\,\mathrm d\tau .
\tag{55}
$$

*Proof.* *No zeros.* For $T>0$ and $\eta\in C^1[0,T]$, integrating $(t\eta'+\frac12\eta)^2\ge0$ gives

$$
\int_0^T\bigl(t^2\eta'^2-\tfrac14\eta^2\bigr)\,\mathrm d t\ge-\tfrac12T\eta(T)^2 .
\tag{56}
$$

Let $F(\kappa)=0$, $\operatorname{Re}\kappa\ge0$. By Section 11 either $\kappa\in(0,\frac12)$, or $\kappa=i\tau$. If $\tau\ne0$, then $F(-i\tau)=\overline{F(i\tau)}=0$ and $\varphi=0$ by (31), which is impossible. So $\kappa\in[0,\frac12)$. Let $\eta(t)=\phi(1+t)$ be the regular solution, $(D\eta')'=(\kappa^2-\frac14)\eta$, $\eta(0)=1$. Then

$$
\int_0^T\bigl(D\eta'^2-\tfrac14\eta^2\bigr)\,\mathrm d t=-\kappa^2\int_0^T\eta^2\,\mathrm d t+D\eta\eta'(T),\qquad
 D\eta\eta_s=\frac d2\Bigl(\varphi\varphi'-\frac{D'}{4\sqrt D}\varphi^2\Bigr).
$$

If $\kappa>0$, then $\varphi$ and $\varphi'$ decay exponentially, and the boundary terms here and in (56) tend to $0$. If $\kappa=0$, then $\varphi$ tends to a constant $b$, $\varphi'\to0$, and both boundary terms tend to $-\frac d4b^2$. In either case (56) and $D\ge(s-1)^2$ give $\int_0^\infty(D-t^2)\eta'^2\,\mathrm d t\le0$. As $D>t^2$ near the horizon, $\eta'=0$ there, which contradicts the equation.

*The formula.* By Lemma 20, $\Delta(x,\cdot)$ is analytic in $\operatorname{Re}\kappa>0$, continuous up to the imaginary axis and $O(|\kappa|^{-1})$. Cauchy's formula for $\Delta(z)$ in the right half plane and for $\Delta(-z)$ in the left one gives, for $\kappa>0$,

$$
\Delta(\kappa)=-\frac1{2\pi i}\int_{i\mathbb R}\frac{\Delta(z)-\Delta(-z)}{z-\kappa}\,\mathrm d z .
$$

On the axis (31) reads $f_j(z)/F_j(z)=f_j(-z)/F_j(-z)-2z\varphi_j/(F_j(z)F_j(-z))$, so

$$
\Delta(z)-\Delta(-z)=-2z\,\varphi_1\varphi_2\Bigl[\frac1{F_2(z)F_2(-z)}-\frac1{F_1(z)F_1(-z)}\Bigr].
$$

Put $z=i\tau$ and use that $\varphi_j(x,i\tau)$ and $|F_j(i\tau)|$ are even in $\tau$. ∎

At $\kappa=\frac12$ the left side is elementary. There $\varphi_j=\sqrt{2/d_j}\,D_j^{1/4}$, and $(f_j/\varphi_j)'=-F_j/\varphi_j^2$ gives

$$
\Delta(x,\tfrac12)=\varphi_1\varphi_2\,(G_2-G_1),\qquad
 G_j(x)=\int_x^\infty\frac{\,\mathrm d x'}{\varphi_j(x',\frac12)^2}=\frac{d_j}2\int_{s_j(x)}^\infty\frac{\,\mathrm d s}{D_j(s)} .
\tag{57}
$$

**Corollary 28 (Uniqueness under weak decay).** Let $\alpha>0$. Let $D_1,D_2\ge(s-1)^2$ satisfy the conditions defining $\mathcal D$, with (2) replaced by the weaker conditions of Proposition 21. If $A_\ell[D_1]=A_\ell[D_2]$ for all $\ell\in\mathcal L$, $\sum_{\mathcal L}1/\ell=\infty$, then $D_1=D_2$.

*Proof.* Now $V=O(e^{-\alpha x})$, and $F$ is analytic for $\operatorname{Re}\kappa>-\alpha/2$. Step 1 of Section 11 gives $c_1=c_2$, $d_1=d_2$ and $F_1=F_2$ in $\operatorname{Re}\kappa\ge0$. Proposition 27 uses only this half plane, so $\Delta=0$, and Section 11 concludes as before. ∎

So the counterexamples of Proposition 21 need a zero of $F$ in $(0,\frac12)$ (a zero at $\kappa=0$ alone does not suffice, by Proposition 29 below, whose proof uses only $V=O(e^{-\alpha x})$), and for $p_r+p_t\ge0$ there are none.

**With zeros of $F$.**  Now $F$ may have zeros. By Step 2 of Section 11 those in $\operatorname{Re}\kappa>0$ are real and lie in $(0,\frac12)$. If $\kappa_*$ is one of them, then $f=b\varphi$ there, $b=-2\kappa_*/F(-\kappa_*)$ by (31), and differentiating $F=f\varphi'-f'\varphi$ in $\kappa$ gives $F'(\kappa_*)=2\kappa_*b\,n$, $n=\int_0^\infty\varphi(x,\kappa_*)^2\,\mathrm d x$. So the zero is simple and

$$
\frac1n=-\frac{4\kappa_*^2}{F'(\kappa_*)F(-\kappa_*)} .
\tag{58}
$$

**Proposition 29.** Let $D_1,D_2\in\mathcal D$, let $\kappa_{j,i}$ be the zeros of $F_j$ in $(0,\frac12)$ and $n_{j,i}$ the numbers (58). For $x>0$ and $\kappa\ge\frac12$, $\Delta=\Lambda_2-\Lambda_1$ with

$$
\Lambda_j(x,\kappa)=\frac2\pi\int_0^\infty\frac{\tau^2}{\tau^2+\kappa^2}\,\frac{\varphi_1\varphi_2(x,i\tau)}{|F_j(i\tau)|^2}\,\mathrm d\tau
 +\sum_i\frac{\varphi_1\varphi_2(x,\kappa_{j,i})}{n_{j,i}\,(\kappa^2-\kappa_{j,i}^2)} ,
\tag{59}
$$

where the integrals converge absolutely.

*Proof.* Repeat the proof of Proposition 27. If $F_j(0)\ne0$, the poles of $\Delta(z)$ at $\kappa_{j,i}$ and of $\Delta(-z)$ at $-\kappa_{j,i}$ contribute $r\bigl[(\kappa-\kappa_{j,i})^{-1}-(\kappa+\kappa_{j,i})^{-1}\bigr]$ to $\pm\Delta(\kappa)$, where $r=\varphi_1\varphi_2b/F_j'=\varphi_1\varphi_2/(2\kappa_{j,i}n_{j,i})$. If $F_j(0)=0$, then $F_j'(0)\ne0$ by Step 2, the integrand in (59) is bounded at $\tau=0$, and indenting the contour at $0$ gives no further term. ∎

*Proof of Theorem 26.* $C,c$ denote positive constants depending on $M,k,p$. The ratio $D_1/D_2$ is bounded on $\mathcal D_M$, so we may assume $\nu\ge C$. Under (53) $F_2$ has no zeros in $(0,\frac12)$ by Proposition 27, whose first part concerns one profile at a time. Fix $\delta>0$ with $p\le1-2k-8\delta$ and put

$$
a=\tfrac12-\delta,\qquad b=k+\delta<a,\qquad \omega=\nu^{-2(a-b)}=\nu^{-(1-2k-4\delta)} .
$$

Superscripts $-$ denote values at $-\kappa$.

*Uniform bounds.* On $\mathcal D_M$ the constants $c_j$ are bounded, $|V_j|\le C(1+x)e^{-x}$ for $x\ge1$ and $|V_j+\frac1{4x^2}|\le C$ for $x\le1$; so Lemma 20 and (30) are uniform. Since $2a<1$, the Volterra equation from infinity gives $|f_j|+(1+|\kappa|)^{-1}|f_j'|\le Ce^{-x\operatorname{Re}\kappa}$ for $x\ge1$, $\operatorname{Re}\kappa\ge-a$. The function $\varphi_j$ is even in $\kappa$, so $|\varphi_j|\le C|\kappa|^{-1/2}e^{x|\operatorname{Re}\kappa|}$ for $|\kappa|\ge1$, and $|\varphi_j'(1,\kappa)|\le C(1+|\kappa|)^{1/2}$ for $|\operatorname{Re}\kappa|\le a$. Let $\varphi_0,f_0$ and $F_0=\sqrt{2/\pi}\,\Gamma(\kappa+1)/\Gamma(\kappa+\frac12)$ belong to $V_0=-\frac14\sinh^{-2}x$, the RN case. In $\operatorname{Re}\kappa\ge-a$, $F_0$ has no zeros and $|F_0|$ lies between two positive multiples of $(1+|\kappa|)^{1/2}$. We claim that there

$$
\Bigl|\frac{F_j}{F_0}-1\Bigr|\le\frac C{1+|\kappa|} .
\tag{60}
$$

For $\operatorname{Re}\kappa\ge0$ this is Lemma 20, and for bounded $\kappa$ it follows from the bounds above. Let $-a\le\operatorname{Re}\kappa\le0$, $|\kappa|\ge1$. By (31) $F_0^-f_0=F_0f_0^--2\kappa\varphi_0$, so $|f_0|\le Ce^{ax}$ for all $x>0$. With $v_j=V_j-V_0$, $|v_j|\le C(1+x)e^{-x}$, integration of $(f_0\varphi_j'-f_0'\varphi_j)'=v_jf_0\varphi_j$ gives $F_j-F_0=\int_0^\infty v_jf_0\varphi_j\,\mathrm d x=O(|\kappa|^{-1/2})$, which proves (60).

*Zeros.* We use compactness. A sequence in $\mathcal D_M$ has a subsequence that converges in $C^1_{\rm loc}$ and for which the functions $V_n+\frac1{4x^2}$ of $x$ converge weakly-$*$, with the bounds above, to $V+\frac1{4x^2}$ for the limit $D$ (the inverse functions $x_n(s)$ converge locally uniformly, and in the variable $s$ this is the weak-$*$ convergence of $D_n^{\prime\prime}$); so the solutions and $F_n$ converge, locally uniformly in $\operatorname{Re}\kappa>-\frac12$. The limit $D$ has a bounded, possibly discontinuous second derivative and satisfies the inequalities defining $\mathcal D_M$. Step 2 of Section 11 and the Wronskian identities need only $D\in C^1$ with $D'$ Lipschitz and these bounds; the equations then hold almost everywhere. So for every limit $D$ the zeros of $F$ in $\operatorname{Re}\kappa>0$ are real, simple and less than $\frac12$; $F(-\kappa_*)\ne0$ at each of them; $F(i\tau)\ne0$ for real $\tau\ne0$; and $F(0)$, $F'(0)$ are not both zero. Hence there are $\beta>0$, $r\in(0,\delta)$ and $C$ such that for all $D\in\mathcal D_M$: the zeros of $F$ in $\operatorname{Re}\kappa\ge0$ are at most $\frac12-\beta$; $F$ has at most one zero $z_*$, counted with multiplicity, in $|\kappa|\le2r$, which is then real, and in that case $|F(\kappa)/(\kappa-z_*)|\ge1/C$ for $|\kappa|\le r$; $|F(\kappa)|\ge1/C$ at every $|\kappa|\le r$ whose distance from the zeros of $F$ is at least $\frac r8$; there are at most $C$ zeros $\kappa_*\ge\frac r8$, and $|F'(\kappa_*)|,|F(-\kappa_*)|\ge1/C$ at them; and

$$
|F(i\tau)|\ge c(1+|\tau|)^{1/2},\qquad|\tau|\ge\tfrac r8 .
\tag{61}
$$

*Data.* Comparing (30) for the two profiles at two values of $\ell$, one near $c\nu$ and one near $\frac12c\nu$, gives $|c_1-c_2|\le C\nu^{-2}$ and $|\log(d_1/d_2)|\le C\nu^{-1}$, as $\epsilon\le e^{1-\nu}$. Let $c_*=\max(c_1,c_2)$ and

$$
H(\kappa)=\frac{1+\kappa}{(1+\kappa/\nu)^2}\;e^{-c_*\kappa}\,\frac{\sqrt{d_1}\,e^{c_1\kappa}F_1-\sqrt{d_2}\,e^{c_2\kappa}F_2}{F_0} .
\tag{62}
$$

$H$ is analytic in $\operatorname{Re}\kappa>-a$, and it is bounded by $C$ there: by (60) and the bounds for $c_1-c_2$ and $d_1/d_2$ the last two factors are at most $C\bigl((1+|\kappa|)^{-1}+\nu^{-1}+|\kappa|\nu^{-2}\bigr)$, and $|1+\kappa/\nu|\ge c(1+|\kappa|/\nu)$. By (29) the numerator is $\sqrt{d_2}\,e^{c_2\kappa}F_2(A_1/A_2-1)$ at $\kappa_n=n+\frac12$, so $|H(\kappa_n)|\le C\nu\epsilon$ for $n\le N$ (with $H(\kappa_0)=0$, as $A_0=1$). For $n_0\le N$ let $B=\prod_{n\le n_0}b_n$, $b_n=(\kappa-\kappa_n)/(\kappa+\kappa_n+2a)$, which is unimodular on $\operatorname{Re}\kappa=-a$. The function

$$
P(\kappa)=\sum_{n\le n_0}H(\kappa_n)\,\frac{2\kappa_n+2a}{\kappa+\kappa_n+2a}\prod_{m\le n_0,\,m\ne n}\frac{b_m(\kappa)}{b_m(\kappa_n)}
$$

equals $H$ at $\kappa_n$, $n\le n_0$, and $|P|\le Ce^{Cn_0}\nu\epsilon$, because $\prod_{m\ne n}|b_m(\kappa_n)|\ge e^{-Cn_0}$. By the maximum principle $|H-P|\le C(1+e^{Cn_0}\nu\epsilon)|B|$. Let $n_0$ be the integer part of $\min(N,c\log(1/\epsilon))$ with $c$ small; then $n_0\ge c\nu$ and $|P|\le C\nu\sqrt\epsilon\le C\nu^{-2}$. Moreover

$$
-2\log|B(i\tau)|=\sum_{n\le n_0}\log\Bigl(1+\frac{4a\kappa_n+4a^2}{\kappa_n^2+\tau^2}\Bigr)\ge
 2a\log\frac{n_0^2+\tau^2}{1+\tau^2}-C ,
$$

and for $\operatorname{Re}\kappa\ge-b$, $|\kappa|\le1$,

$$
-\log|B(\kappa)|\ge\sum_{n\le n_0}\frac{2(\operatorname{Re}\kappa+a)(\kappa_n+a)}{|\kappa+\kappa_n+2a|^2}\ge2(a-b)\log n_0-C .
$$

Therefore

$$
|H(i\tau)|\le C\Bigl(\frac{1+\tau}\nu\Bigr)^{2a}\ (0\le\tau\le\nu),\qquad |H(\kappa)|\le C\omega\ \ (\operatorname{Re}\kappa\ge-b,\ |\kappa|\le1).
\tag{63}
$$

On the imaginary axis absolute values remove the factors $e^{c_j\kappa}$. For $\tau\le\nu$ the numerator in (62) is at most $C(1+\tau)^{-1/2}|H|$, so $\bigl|d_1|F_1|^2-d_2|F_2|^2\bigr|\le C|H|$, and replacing $d_1$ by $d_2$ costs at most $C|d_1-d_2|(1+\tau)\le C(1+\tau)/\nu$, which is smaller than the bound for $|H|$ since $2a<1$. For $\tau\ge\nu$ we use $|F_j(i\tau)|^2=\frac{2\tau}\pi+O(1)$. So

$$
\bigl||F_1(i\tau)|^2-|F_2(i\tau)|^2\bigr|\le C\min\Bigl(1,\Bigl(\frac{1+\tau}\nu\Bigr)^{2a}\Bigr),\qquad\tau\ge0 .
\tag{64}
$$

The second bound in (63), with $|c_1-c_2|+|\log(d_1/d_2)|\le C\nu^{-1}\le C\omega$, gives

$$
|F_1-F_2|\le C\omega\quad\text{for }\operatorname{Re}\kappa\ge-b,\ |\kappa|\le1 .
\tag{65}
$$

By Cauchy's estimate and Rouché's theorem within $C\omega$ of each zero of $F_1$ in $\operatorname{Re}\kappa\ge\frac r8$ or in $|\kappa|\le r$ there is exactly one zero of $F_2$, and conversely. In particular all these zeros are at most $k+\frac\delta2$. At corresponding zeros the values of $F_j'(\kappa_{j,i})$, and those of $F_j(-\kappa_{j,i})$, differ by at most $C\omega$, because $-\kappa_{j,i}\ge-b+\frac\delta2$.

*A formula for $D_1/D_2$ at fixed $x$.* Let $\theta(x)=\log(\varphi_1/\varphi_2)(x,\frac12)$. For a function $g$ of $x$ put

$$
L[g]=g'-g\,\partial_x\log(\varphi_1\varphi_2)(x,\tfrac12),\qquad\Lambda(x,z)=L[\varphi_1\varphi_2(\cdot,z)],\qquad
 U_j(z)=\frac{2z^2\,\Lambda(x,z)}{(z^2-\frac14)\,F_j(z)F_j(-z)} .
$$

Take (59) at $\kappa=\frac12$, divide $\Delta$ by $\varphi_1\varphi_2(x,\frac12)$, differentiate in $x$ and multiply by the same factor. By (57) and $G_j'=-\varphi_j(x,\frac12)^{-2}$, and by (58),

$$
e^{-\theta}-e^{\theta}=L_2-L_1,\qquad L_j=\frac1{2\pi i}\int_{i\mathbb R}U_j\,\mathrm d z+2\sum_i\mathrm{Res}_{\kappa_{j,i}}U_j ,
\tag{66}
$$

where the two integrals are to be combined; the integral of $U_2-U_1$ converges absolutely and locally uniformly in $x>0$ by (64), since $\Lambda$ is bounded on the axis.

*A contour that avoids small zeros.* Choose $\varrho\in\{\frac r4,r\}$ such that the zeros of $F_1$ and $F_2$ in $|\kappa|\le2r$ have distance at least $\frac r8$ from $|\kappa|=\varrho$: take $\varrho=r$ if one of them has a zero with $\frac r8<|\kappa|<\frac{3r}8$ (the zero of the other is then within $C\omega$ of it), and $\varrho=\frac r4$ otherwise. Let $\Gamma$ be the imaginary axis with $|z|<\varrho$ replaced by the right half of the circle $|z|=\varrho$. Then

$$
L_j=\frac1{2\pi i}\int_\Gamma U_j\,\mathrm d z+\mathrm{Res}_{z_j}U_j+2\sum_{\kappa_{j,i}>\varrho}\mathrm{Res}_{\kappa_{j,i}}U_j ,
\tag{67}
$$

where $z_j$ is the zero of $F_j$ in $|z|<\varrho$, if there is one. Indeed, moving the contour to $\Gamma$ subtracts the residue in the right half disc. If $z_j>0$, one of the two residues at $z_j$ remains. If $z_j<0$, the pole in the right half disc is $-z_j$, a zero of $F_j(-z)$, and $-\mathrm{Res}_{-z_j}U_j=\mathrm{Res}_{z_j}U_j$ since $U_j$ is even. If $z_j=0$, $U_j$ is regular there. We compare the three parts of (67) for $j=1,2$, with $0<x\le X=\log\nu$.

*The axis.* For $|\tau|\ge\varrho$ we have $|\varphi_j|\le C\min(\sqrt x,|\tau|^{-1/2})$, and $|\varphi_j'|\le C\max(x^{-1/2},|\tau|^{1/2})$, while $\partial_x\log\varphi_j(x,\frac12)=O(1+\frac1x)$. So $|\Lambda(x,i\tau)|\le C$ for all $x>0$. By (61) and (64) the integrals over $|\tau|\ge\varrho$ differ by at most

$$
C\int_0^\nu\frac1{(1+\tau)^2}\Bigl(\frac{1+\tau}\nu\Bigr)^{2a}\,\mathrm d\tau+C\int_\nu^\infty\frac{\,\mathrm d\tau}{\tau^2}\le C\nu^{-2a},
$$

because $2a<1$.

*The neighbourhood of $0$.* For $x\ge1$ (31) gives $|\varphi_j|+|\varphi_j'|\le Ce^{2rx}$ on $|z|=2r$, hence in $|z|\le2r$ by the maximum principle; for $x\le1$ $\Lambda$ is bounded there. So $|\Lambda|+|\partial_z\Lambda|\le C\nu^{4r}\le C\nu^{4\delta}$ for $|z|\le r$. By (65) the integrals over the half circle differ by at most $C\omega\nu^{4\delta}$. The residue at $z_j$ is

$$
\frac{2z_j\Lambda(x,z_j)}{(z_j^2-\frac14)F_j'(z_j)}\cdot\frac{z_j}{F_j(-z_j)},\qquad\frac{z_j}{F_j(-z_j)}=-\Bigl(2\int_0^1F_j'(z_j-2tz_j)\,\mathrm d t\Bigr)^{-1},
$$

and the last factor is bounded by the lower bound on $F_j(\kappa)/(\kappa-z_j)$. So the residue is Lipschitz in $z_j$ and in the $C^1$ norm of $F_j$ on $|\kappa|\le r$, with constant $C\nu^{4\delta}$. As $r<\delta\le b$, (65) holds on a larger disc and Cauchy's estimate bounds the difference of the $F_j$ in this norm by $C\omega$; so the two residues differ by at most $C\omega\nu^{4\delta}$.

*The zeros $\kappa_{j,i}>\varrho$.* Let $\kappa_1,\kappa_2$ be corresponding zeros of $F_1,F_2$, so $|\kappa_1-\kappa_2|\le C\omega$. For $x\le1$ $\Lambda$ and $\partial_z\Lambda$ are bounded for $|z|\le\frac12$, and the residues differ by at most $C\omega$. Let $x\ge1$. Here $\Lambda$ may grow like $e^{2x\operatorname{Re} z}$ near the zeros, and we use that this growth cancels at them. By (31)

$$
4z^2\Lambda=F_1F_2L[f_1^-f_2^-]-F_1F_2^-L[f_1^-f_2]-F_1^-F_2L[f_1f_2^-]+F_1^-F_2^-L[f_1f_2] ,
$$

and therefore

$$
\mathrm{Res}_{\kappa_2}U_2=\frac{F_1^-L[f_1f_2]-F_1L[f_1^-f_2]}{2(\kappa^2-\frac14)F_2'}\Big|_{\kappa_2},\qquad
 \mathrm{Res}_{\kappa_1}U_1=\frac{F_2^-L[f_1f_2]-F_2L[f_1f_2^-]}{2(\kappa^2-\frac14)F_1'}\Big|_{\kappa_1}.
$$

For $x\ge1$ the coefficient in $L$ is bounded, so $L[f_1^-f_2]$ and $L[f_1f_2^-]$ are bounded, and $L[f_1f_2]$ is bounded with its $\kappa$ derivative near $\kappa_1,\kappa_2$, where $\operatorname{Re}\kappa>0$. By (65) $|F_1(\kappa_2)|,|F_2(\kappa_1)|\le C\omega$, and $|F_1(-\kappa_2)-F_2(-\kappa_1)|\le C\omega$. So the two residues differ by at most $C\omega$, uniformly in $x$.

*Conclusion.* Altogether $|e^{-\theta}-e^\theta|\le C\nu^{-2a}+C\omega\nu^{4\delta}\le C\nu^{-p}$ for $x\le X$. As $\varphi_j^2=(2/d_j)D_j^{1/2}$ at $\kappa=\frac12$, the profiles as functions of $x$ satisfy $D_1(s_1(x))/D_2(s_2(x))=(d_1/d_2)^2e^{4\theta}=1+O(\nu^{-p})$. For $x\ge X$ the bounds defining $\mathcal D_M$ give $D_j(s_j(x))^{1/2}=e^{x-c_j}\bigl(1+O((1+x)e^{-x})\bigr)$, and the same quantity is $1+O(|c_1-c_2|+(1+X)e^{-X})=1+O(\nu^{-p})$, since $e^{-X}=\nu^{-1}$ and $p<1$. Integrating $\,\mathrm d s_j=D_j^{1/2}\,\mathrm d x$ gives $|s_1(x)-s_2(x)|\le C\nu^{-p}(s_2(x)-1)$. As $(s-1)|D_j'|\le CD_j$, the same bound holds with both profiles at the same $s$. ∎

The exponent has a simple source. The data are values of $F$ to the right, and the formula needs $F$ on the imaginary axis, where the error is of order $\nu^{-2a}$ with $a<\frac12$, and, for each zero $\kappa_*$, at $-\kappa_*$, because of (58); there it is of order $\nu^{-2(a-\kappa_*)}$. We now turn to the endpoint $p=1-2k$, which we settle as well. It depends on the tail. On $\mathcal D_M$ the potentials are $O(xe^{-x})$, since $D''-2$ may be as large as $s^{-1}\log s$; if the three logarithms in the definition of $\mathcal D_M$ are omitted, they are $O(e^{-x})$.

**Theorem 30 (The endpoint).** Let $M\ge1$, $0\le k<\frac12$, and let $D_1,D_2,\epsilon,N,\nu$ be as in Theorem 26. There is $C=C(M,k)$ with

$$
\sup_{s>1}\Bigl|\frac{D_1(s)}{D_2(s)}-1\Bigr|\le C\,(1+\log\nu)\,\nu^{-(1-2k)} .
\tag{68}
$$

If also $|V_j(x)|\le Me^{-x}$ for $x\ge1$, $j=1,2$, then the factor $1+\log\nu$ can be omitted.

*Proof.* Let $q(y)=1+y$, or $q=1$ under the additional assumption, and $q_\nu=q(\log\nu)$. $C$ depends on $M,k$, and we may assume $\nu\ge C$. Put $c_*=\max(c_1,c_2)$ and

$$
E(\kappa)=\sqrt{d_1}\,e^{(c_1-c_*)\kappa}F_1(\kappa)-\sqrt{d_2}\,e^{(c_2-c_*)\kappa}F_2(\kappa).
$$

As before $E(\frac12)=0$ and $|E(\kappa_n)|\le C(1+n)^{1/2}\epsilon$, $\kappa_n=n+\frac12$, $1\le n\le N$. We show that for $|\kappa|\le1$, $-\frac12+\frac14(1-2k)\le\operatorname{Re}\kappa\le\frac14+\frac k2$,

$$
|E(\kappa)|\le Cq_\nu\,\nu^{-1-2\operatorname{Re}\kappa} .
\tag{69}
$$

*A Laplace representation.* Marchenko's representation is $f_j(x,\kappa)=e^{-\kappa x}\bigl(1+\int_0^\infty\Gamma(x,y)e^{-2\kappa y}\,\mathrm d y\bigr)$. The equation for $f_j$ gives $\Gamma_x(x,0)=-V_j$, $\Gamma_{xx}-\Gamma_{xy}=V_j\Gamma$, or

$$
\Gamma(x,y)=\int_{x+y}^\infty V_j\,\,\mathrm d t+\int_0^y\int_{x+y-y'}^\infty V_j(t)\,\Gamma(t,y')\,\,\mathrm d t\,\,\mathrm d y' .
$$

By iteration $|\Gamma(x,y)|\le C\int_{x+y}^\infty|V_j|\,\,\mathrm d t$ for $x\ge1$, and then $|\Gamma_x(x,y)|\le|V_j(x+y)|+C\int_{x+y}^\infty|V_j|\,\,\mathrm d t$. So at $x=1$

$$
f_j(1,\kappa)=e^{-\kappa}\Bigl(1+\int_0^\infty\Gamma_0e^{-2\kappa y}\,\mathrm d y\Bigr),\qquad f_j'(1,\kappa)=-\kappa f_j(1,\kappa)+e^{-\kappa}\int_0^\infty\Gamma_1e^{-2\kappa y}\,\mathrm d y,
$$

with $|\Gamma_i(y)|\le Cq(y)e^{-y}$. The functions $\varphi_j(1,\kappa)$, $\varphi_j'(1,\kappa)$ are entire and even, and at most $C(1+|\kappa|)^{1/2}e^{|\operatorname{Re}\kappa|}$. By the Paley–Wiener–Schwartz theorem $e^{-\kappa}\varphi_j(1,\kappa)$ and $e^{-\kappa}\varphi_j'(1,\kappa)$ are of the form $\langle p,e^{-2\kappa y}\rangle$ with distributions $p$ supported in $[0,1]$ and $|\langle p,\psi\rangle|\le C\sup_{i\le2}\|\psi^{(i)}\|_\infty$, the supremum over a neighbourhood of $[0,1]$. Multiplication by $\kappa$ is $-\frac12\partial_y$ on the exponential. We insert this in $F_j=f_j\varphi_j'-f_j'\varphi_j$. The factors $e^{(c_j-c_*)\kappa}$ are translations of $y$ to the right by at most $C$. So $E(\kappa)=\mathcal E[e^{-2\kappa y}]$ for $\operatorname{Re}\kappa>-\frac12$, where $\mathcal E$ is a linear functional with

$$
|\mathcal E[R]|\le C\int_0^\infty q(y)\,e^{-y}\sup_{y'\ge0,\;|y'-y|\le C,\;i\le3}|R^{(i)}(y')|\,\,\mathrm d y .
\tag{70}
$$

Only $y'\ge0$ occurs: the supports of all distributions lie in $[0,\infty)$, and a distribution of order $2$ vanishes on functions that vanish to second order on its support, so $R|_{[0,\infty)}$ may be replaced near $0$ by a bounded extension of it.

*Approximation.* Let $e^{-y}=\sin t$, $0<t\le\frac\pi2$, $\xi=-\operatorname{Re}\kappa$. The function $T(t)=(\sin t)^{2\kappa}=e^{-2\kappa y}$, extended to be odd about $0$ and even about $\frac\pi2$, is integrable, as $2\xi<1$. Let $m\le N$, and let $J(u)$ be the multiple of $(\sin\frac{m'u}2/\sin\frac u2)^{20}$ with integral $1$ over $(-\pi,\pi)$, where $m'$ is the integer part of $m/10$. It is an even trigonometric polynomial of degree at most $m$, so $J*T=\sum_{n\le m}a_n\sin(2n+1)t$ is a combination $\Pi=\sum_{n\le m}\beta_ne^{-2\kappa_ny}$, with $|\beta_n|\le e^{C_1m}$ because $|\Pi|\le Cm$. For $R=e^{-2\kappa y}-\Pi$ we claim

$$
|\partial_y^iR|\le C\,e^{2\xi y}\min\bigl(1,m^{-2}e^{2y}\bigr),\qquad i\le3,\ y\ge0 .
\tag{71}
$$

Since $R=T-J*T=-\int_0^\pi J(u)[T(t+u)+T(t-u)-2T(t)]\,\mathrm d u$, for $m^{-1}\le t\le\frac\pi4$, with a smooth cut-off at $u\asymp t$, the part $u\le\frac t2$ is at most $Cm^{-2}t^{-2\xi-2}$, and each $t\partial_t$ preserves this bound; in the part $u\ge\frac t2$ we put the derivatives of $T$ on $J$, and $|J^{(i)}(u)|\le Cm^{1+i}(1+mu)^{-20}$ gives a smaller bound. For $t\le m^{-1}$ the bound $|(t\partial_t)^i(J*T)|\le C(tm)^{i}m^{2\xi}\le Ct^{-2\xi}$ holds when $\xi\ge0$; when $\xi<0$, $J*T$ is odd and smooth on the scale $\frac1m$, so it is at most $Cmt\,m^{2\xi}\le Ct^{-2\xi}$, as $-2\xi\le1$. As $\partial_y=-\tan t\,\partial_t$, this proves (71) for $t\le\frac\pi4$. For $t\ge\frac\pi4$ $R$ is an even function of $z=\frac\pi2-t$, which is $O(m^{-2})$ with its first six derivatives by the same argument, and $y=-\log\cos z$ is a smooth function of $z^2$ with nonzero derivative at $0$; so $R$ is $O(m^{-2})$ in $C^3$ as a function of $y$.

By (70) and (71), since $1-2\xi$ and $1+2\xi$ are at least $\frac12(1-2k)$,

$$
|\mathcal E[R]|\le C\int_0^\infty q(y)\,e^{-(1-2\xi)y}\min(1,m^{-2}e^{2y})\,\,\mathrm d y\le C\,q(\log m)\,m^{-(1-2\xi)} .
$$

Moreover $|\mathcal E[\Pi]|=|\sum\beta_nE(\kappa_n)|\le e^{Cm}\epsilon$. Taking for $m$ the integer part of $\min(N,c\log(1/\epsilon))$ with $c$ small we get (69).

*Conclusion for $k>0$.* By Theorem 26 and its proof the zeros of $F_1,F_2$ in $\operatorname{Re}\kappa>0$ correspond, those of $F_1$ are at most $k+C\nu^{-c}$, and $|c_1-c_2|+|\log(d_1/d_2)|\le C\nu^{-1}$. So

$$
|F_1-F_2|\le Cq_\nu\nu^{-1-2\operatorname{Re}\kappa}+C\nu^{-1}
$$

in the same region. We repeat the proof of Theorem 26 from (66) on, with $\delta\le\frac18\min(k,\frac12-k)$, so $r<\frac k8$. The integrals over $|\tau|\ge\varrho$ differ by at most $C\nu^{-2a}=C\nu^{-1+2\delta}$. Near $0$ this bound for $|\operatorname{Re}\kappa|\le2r$ replaces (65), and the contributions of the half circle and of $z_j$ differ by at most $Cq_\nu\nu^{-1+4r}\nu^{4r}$. Both are smaller than $\nu^{-(1-2k)}$, because $2\delta<2k$ and $8r<2k$ (up to the factor $q_\nu$, for which there is room). For the zeros $\kappa_{j,i}>\varrho$ the proof uses $F_1-F_2$ and its derivative near the zeros themselves, which are at most $Cq_\nu\nu^{-1}$, and the difference

$$
F_1(-\kappa_2)-F_2(-\kappa_1)=(F_1-F_2)(-\kappa_2)+F_2(-\kappa_2)-F_2(-\kappa_1).
$$

Here $\kappa_2\le k$, so the first term is at most $Cq_\nu\nu^{-1+2k}$, and the second one is at most $C|\kappa_1-\kappa_2|\le Cq_\nu\nu^{-1}$. For $x\le1$ the residues contain $F_1(-\kappa_1)-F_2(-\kappa_2)$, which is split in the same way with $F_1-F_2$ at $-\kappa_2$. For $x\ge X=\log\nu$ the error is at most $C\nu^{-1}(1+\log\nu)$ as before, which is smaller than $\nu^{-(1-2k)}$ since $k>0$. This proves the theorem for $k>0$.

*The case $k=0$.* Now the axis itself is critical, and absolute values on it would cost two more logarithms. We write the left side of (66) as a linear functional of $F_1-F_2$ and approximate on the dual side. $C$ depends on $M$, $q$ and $q_\nu$ are as above, $\nu\ge C$, and $w(y)=(1-e^{-2y})^{-1/2}$.

*Step 1: densities.* We show that for $\operatorname{Re}\kappa\ge0$

$$
F_j(\kappa)-F_0(\kappa)=\int_0^\infty g_j(y)e^{-2\kappa y}\,\mathrm d y,\qquad |g_j(y)|\le C\,q(y)\,(1+y^{-1/2})\,e^{-y} .
\tag{72}
$$

The Mehler–Dirichlet formula gives $\varphi_0(x,\kappa)=\int_{-x}^xp_0(x,u)e^{\kappa u}\,\mathrm d u$ with $p_0=\frac1{\sqrt2\,\pi}(\sinh x)^{1/2}(\cosh x-\cosh u)^{-1/2}$. The solution of $G''=(\kappa^2+V_0)G$ in $x$ with $G=0$, $G'=1$ at $x=x'$ is $\int_{|u|<x-x'}\rho\,e^{\kappa u}\,\mathrm d u$ with

$$
\rho=\tfrac12P_{-1/2}(Z),\qquad Z=\frac{\cosh x\cosh x'-\cosh u}{\sinh x\sinh x'}\ge1,\qquad 0<\rho\le\tfrac12 ,
$$

$\rho$ being the Riemann function of $\partial_x^2-V_0-\partial_u^2$. Iterating $\varphi_j=\varphi_0+\int_0^xG\,v_j\varphi_j\,\mathrm d x'$, $v_j=V_j-V_0$, we get $\varphi_j=\int_{-x}^xp_j(x,u)e^{\kappa u}\,\mathrm d u$ and, for $x\le1$,

$$
|p_j-p_0|\le Cx^{3/2},\qquad |p_j|\le C(x-|u|)^{-1/2},
$$

since $\int p_0(x',u)\,\mathrm d u=\varphi_0(x',0)\le C\sqrt{x'}$. For the functions $B_j=e^{-\kappa}(\varphi_j'+\kappa\varphi_j)(1,\kappa)$ we have $(e^{-\kappa x}(\varphi_j'+\kappa\varphi_j))'=e^{-\kappa x}V_j\varphi_j$, hence

$$
B_j-B_0=\int_0^1e^{-\kappa x}\bigl(v_j\varphi_j+V_0(\varphi_j-\varphi_0)\bigr)\,\mathrm d x,\qquad F_0-B_0=\int_1^\infty e^{-\kappa x}V_0\varphi_0\,\mathrm d x .
$$

With $2y=x-u$ both have densities at most $C(1+y^{-1/2})$, the first one supported in $[0,1]$ and the second one at most $Ce^{-2y}$ for $y\ge1$. In the notation of the Laplace representation above, $F_j=B_j(1+\widehat\Gamma_0)-e^{-\kappa}\varphi_j(1,\kappa)\widehat\Gamma_1$, where $\widehat\Gamma_i=\int_0^\infty\Gamma_ie^{-2\kappa y}\,\mathrm d y$, $|\Gamma_0|+|\Gamma_0'|+|\Gamma_1|\le Cq\,e^{-y}$; for $\Gamma_0'$ this follows from the integral equation for $\Gamma$, differentiated in $y$. The products of densities are convolutions, and these satisfy the bound in (72). The only other product is $F_0\widehat\Gamma_0$. For $\operatorname{Re}\kappa>0$, from $\Gamma(\kappa+1)/\Gamma(\kappa+\frac12)=\frac{2\kappa}{\sqrt\pi}\int_0^\infty e^{-2\kappa y}w(y)\,\mathrm d y$,

$$
F_0(\kappa)=\mathcal F_0[e^{-2\kappa y}],\qquad\mathcal F_0[\psi]=-\frac{\sqrt2}\pi\int_0^\infty\psi'(y)\,w(y)\,\mathrm d y .
\tag{73}
$$

So $F_0\widehat\Gamma_0$ has the density $\frac{\sqrt2}\pi\bigl(\Gamma_0(y)+\Gamma_0(0)(w-1)(y)+\int_0^y(w-1)(y-y')\Gamma_0'(y')\,\mathrm d y'\bigr)$, which satisfies (72) because $0\le w-1\le Cy^{-1/2}e^{-2y}$. Writing $B_j=(B_j-B_0)-(F_0-B_0)+F_0$ we get (72) for $\operatorname{Re}\kappa>0$, and by continuity for $\operatorname{Re}\kappa\ge0$.

Put $g=g_1-g_2$, so that $G:=F_1-F_2=\int_0^\infty g\,e^{-2\kappa y}\,\mathrm d y$. With $e^{-y}=\sin t$ as before, $\,\mathrm d y=\cot t\,\mathrm d t$, and as $\cos t\le\sqrt{2y}$,

$$
|g|\,\mathrm d y\le C\,q(y)\,\mathrm d t .
\tag{74}
$$

*Step 2: the dual function.* Let $\mathcal W$ be the Banach algebra of the functions $\int e^{-2zy}\,\mathrm d\mu(y)$ of $z\in i\mathbb R$, $\mu$ a finite measure on $\mathbb R$, with the norm $|\mu|(\mathbb R)$, and $\mathcal W_1\subset\mathcal W$ the ideal of the $\mu$ with integrable density. We write $W$ for functions with norm at most $C$ in $\mathcal W$, uniformly in $x$. By (72) $F_j=\sqrt{2/\pi}\,(1+z)^{1/2}(1+h_j)$ with $h_j\in\mathcal W_1$ supported in $y\ge0$: for $F_j-F_0$ the factor $(1+z)^{-1/2}$ gives a convolution of integrable densities, and $\sqrt{\pi/2}\,F_0(z)(1+z)^{-1/2}-1$ is analytic in $\operatorname{Re} z>-1$, $O(|z|^{-1})$ with derivative $O(|z|^{-2})$ on $\operatorname{Re} z=-\frac12$, so that by Plancherel its density, supported in $y\ge0$, is integrable. By the paragraph *Zeros* in the proof of Theorem 26 there is $r=r(M)\in(0,\frac18)$ such that $F_2$ has at most one zero in $|\kappa|\le r$, which is then real and simple, and $\le0$ by assumption. We first assume that there is none. Then for $\nu\ge C$

$$
\frac1{1+h_1},\ \frac1{1+h_2}\in W .
\tag{75}
$$

To see this, note that in the limits used for compactness in the proof of Theorem 26 the $h_j$ converge in $\mathcal W_1$, because their densities are dominated and converge almost everywhere. Indeed the values $V_j(1+y)$ in $\Gamma_1$ and $\Gamma_0'$ enter the densities only after convolution with $p_j(1,\cdot)$ or $w-1$, and all other terms contain the $V_j$ in integrals against integrable functions, which in the terms of higher order converge almost everywhere and are dominated. If (75) failed, there would be pairs with $\nu\to\infty$ for which $D_1$ and $D_2$ converge, by (52) to the same limit $D$. Its $F$ has no zeros in $\operatorname{Re}\kappa\ge0$: none in $|\kappa|<r$ and, by Hurwitz's theorem, none in $(0,\frac12)$, and there are no others by the same paragraph. So $1+h$ has none, and it tends to $1$ at infinity. By Wiener's theorem it is invertible in $\mathcal W$, and inversion is continuous, a contradiction. As the $h_j$ are supported in $y\ge0$, the same argument with the uniform convergence in $\operatorname{Re} z\ge0$ shows that $F_1,F_2$ have no zeros in $\operatorname{Re}\kappa\ge0$. So only the integrals over the axis remain in (66). On the axis $F_1F_1^--F_2F_2^-=GF_1^-+F_2G^-$, and $\Lambda$ is even. Replacing $z$ by $-z$ in the second term we get

$$
e^{-\theta}-e^\theta=\frac1{2\pi i}\int_{i\mathbb R}G(z)\,M_x(z)\,\mathrm d z,\qquad M_x=\frac{2z^2\Lambda(x,z)}{z^2-\frac14}\Bigl(\frac1{F_1F_2F_2^-}+\frac1{F_1F_1^-F_2}\Bigr).
\tag{76}
$$

We claim that $zM_x\in\mathcal W_1$, with norm at most $C$ for all $x>0$. We use that $\frac{1-z}{1+z}$, $\frac z{1+z}$, $\frac z{z^2-1/4}$, $\frac{z^2}{z^2-1/4}$ are in $\mathcal W$, and $(1\pm z)^{-1/2}\in\mathcal W_1$, with a density that is a multiple of $|y|^{-1/2}e^{-2|y|}$ on a half line.

Let $x\ge1$. Then $f_j=e^{-xz}W$, $f_j'=-zf_j+e^{-xz}W$, and similarly for $f_j^-$. Hence $L[f_1f_2]=e^{-2xz}(-2zW+W)$, $L[f_1^-f_2^-]=e^{2xz}(2zW+W)$, while $L[f_1^-f_2]$ and $L[f_1f_2^-]$ are in $W$, as the terms with $z$ cancel. In the expression for $4z^2\Lambda$ above, divided by $F_1F_2F_2^-$, these four brackets have the coefficients

$$
\frac{F_1^-}{F_1F_2},\qquad\frac1{F_2^-},\qquad-\frac1{F_2},\qquad-\frac{F_1^-}{F_1F_2^-},
$$

which are $(1+z)^{-1}(1-z)^{1/2}W=\frac{1-z}{1+z}(1-z)^{-1/2}W$, $(1-z)^{-1/2}W$, $(1+z)^{-1/2}W$ and $(1+z)^{-1/2}W$. Multiplication by $z/(z^2-\frac14)$ proves the claim for the first term of $M_x$, and the second one is treated in the same way.

Let $x\le1$. The coefficient of $\Lambda$ in $zM_x$ is a sum of two terms $\frac{2z}{1+z}\cdot\frac{z^2}{z^2-1/4}(1-z)^{-1/2}W$ up to constants, so it suffices that $\Lambda(x,\cdot)\in W$. Let $\Lambda_b$ be the expression for $\Lambda$ with $\varphi_1,\varphi_2$ replaced by $\sqrt x\,I_0(xz)$ and $\partial_x\log(\varphi_1\varphi_2)(x,\frac12)$ by $\frac1x$. For $z=i\tau$ and $\varsigma=x\tau$ it is $\varsigma\,\partial_\varsigma J_0(\varsigma)^2$. As $J_0(\varsigma)^2=\int_{-1}^1k(r)\cos(2r\varsigma)\,\mathrm d r$, where $k$ is a multiple of the complete elliptic integral $K(\sqrt{1-r^2})$, and $rk'(r)$ is bounded, $\varsigma\,\partial_\varsigma J_0^2$ is the transform of a finite measure, whose norm does not depend on $x$. The Volterra equation from $0$, with the bounded potentials $V_j+\frac1{4x^2}$, gives on the axis

$$
|\varphi_j-\sqrt xJ_0(x\tau)|\le Cx\min\bigl(x^{3/2},|\tau|^{-3/2}\bigr),\qquad|\partial_x(\varphi_j-\sqrt xJ_0(x\tau))|\le Cx\min\bigl(x^{1/2},|\tau|^{-1/2}\bigr),
$$

and $\partial_x\log\varphi_j(x,\frac12)=\frac1{2x}+O(x)$. So $|\Lambda-\Lambda_b|\le Cx\min(x,|\tau|^{-1})$, and its $L^2$ norm in $\tau$ is at most $Cx^{3/2}$. It is entire of exponential type $2x$, so its transform is supported in $|y|\le x$, and by the Cauchy–Schwarz inequality it has the norm $\le Cx^2$ in $\mathcal W_1$. This proves the claim.

Since $G=O(|z|^{-1/2})$ and $M_x=O(|z|^{-3/2})$, (76) converges absolutely, and with (72)

$$
e^{-\theta}-e^\theta=\int_0^\infty g(y)\Psi_x(y)\,\mathrm d y,\qquad\Psi_x(y)=\frac1{2\pi i}\int_{i\mathbb R}M_x(z)e^{-2zy}\,\mathrm d z .
\tag{77}
$$

If $zM_x=\int n(y)e^{-2zy}\,\mathrm d y$, then $\Psi_x'(y)=-n(-y)$, so the claim says that $\int|\Psi_x'|\,\mathrm d y\le C$. As $\Psi_x\to0$ at infinity, $\Psi_x$ is bounded by $C$ and has total variation at most $C$, uniformly in $x>0$.

*Zeros near $0$.* Now let $F_2$ have a zero $z_2\in[-r,0]$. By compactness and (52) $F_1-F_2\to0$ uniformly in $|\kappa|\le2r$ as $\nu\to\infty$. So for $\nu\ge C$ $F_1$ has exactly one zero $z_1$ near $z_2$, by Rouché's theorem, and it is real, because the zeros come in conjugate pairs. The lower bound for $|F_1(\kappa)/(\kappa-z_1)|$ in the paragraph *Zeros*, the bound (69), whose proof covers $k=0$, and $|c_1-c_2|+|\log(d_1/d_2)|\le C\nu^{-1}$ give

$$
|z_1-z_2|\le C|F_1(z_2)|\le Cq_\nu\,\nu^{-1+2|z_2|} .
\tag{78}
$$

Write

$$
F_j=\frac{\kappa-z_j}{\kappa+1}\,K_j,\qquad K_j=\sqrt{2/\pi}\,(1+z)^{1/2}(1+\tilde h_j).
$$

Then $\tilde h_j\in\mathcal W_1$ has support in $y\ge0$, and (75) holds with $\tilde h_j$ for $h_j$. Indeed the densities of the $h_j$ are dominated by a multiple of $q(y)(1+y^{-1/2})e^{-y}$, or, for the part from $F_0$, integrable with a larger weight, so they also converge in the norm with the weight $e^{y/2}$, and since $1+h_j$ vanishes at $z_j$,

$$
1+\tilde h_j=1+h_j+(1+z_j)\frac{h_j(z)-h_j(z_j)}{z-z_j} ,
$$

where the last quotient has a density that is integrable with the weight $e^{y/4}$ and depends continuously on $z_j$ and $h_j$. In the limit both $z_j$ tend to the same $z_*\in[-r,0]$, the only zero of $F$ in $|\kappa|\le r$, so $K$ has no zeros in $\operatorname{Re}\kappa\ge0$, and the previous argument applies. Note that for real $z_*\neq0$

$$
\Bigl\|\frac z{z-z_*}\Bigr\|_{\mathcal W}\le2,\qquad\Bigl\|\frac{z+z_*}{z-z_*}\Bigr\|_{\mathcal W}\le3,
\tag{79}
$$

because $1/(z-z_*)$ is, up to the sign, the transform of $2e^{-2|z_*y|}$ on a half line.

Let first $z_2\le-K_0q_\nu/\nu$ with a large $K_0=K_0(M)$. By (78) $|z_1-z_2|\le\frac12|z_2|$, for $|z_2|\le1/\log\nu$ by the choice of $K_0$ and for $|z_2|\ge1/\log\nu$ because $\nu$ is large and $r<\frac18$. So $z_1<0$, there are no zeros in $\operatorname{Re}\kappa\ge0$, and (76) holds. Again $zM_x\in\mathcal W_1$ with norm at most $C$. For $x\ge1$ the four coefficients above, and those of the second term of $M_x$, are the same expressions in $K_1,K_2$ times products of the factors in (79) with $z_*=\pm z_j$ and of

$$
-\frac{(1+z)^2}{z(1-z)},\qquad-\frac{1-z}z,\qquad\frac{1+z}z,\qquad\frac{1+z}z,
$$

up to signs, and $1/z$ is cancelled by $z/(z^2-\frac14)$; the orders at infinity are as before. For $x\le1$ the coefficient of $\Lambda$ in $zM_x$ contains $z^3$ and three factors $(z\pm z_j)^{-1}$. So (77) and the bounds for $\Psi_x$ hold as before.

Now let $-K_0q_\nu/\nu<z_2\le0$, so $|z_1|+|z_2|\le Cq_\nu/\nu$, and let $x\le X=2\log\nu$. We move both zeros to $0$. Let

$$
F_j^0=\frac\kappa{\kappa+1}K_j=F_j+\frac{z_j}{\kappa+1}K_j,\qquad G^0=F_1^0-F_2^0 ,
$$

and let $U_j^0$, $M_x^0$ be defined as $U_j$, $M_x$ with $F_j^0$ for $F_j$ and the same $\Lambda$. We claim that $\Lambda(x,\cdot)\in W$ for $x\le X$. For $x\le1$ this was shown above. For $x\ge1$ put $a_j=K_jf_j^-/(1+z)$. Then (31) reads

$$
\varphi_j=\tfrac12(a_j+a_j^-)-z_j\,\frac{a_j-a_j^-}{2z} .
\tag{80}
$$

Here $a_j=e^{xz}(1+z)^{-1/2}W$ and $a_j'=za_j+b_j$ with $b_j=e^{xz}(1+z)^{-1/2}W$, where the densities of $a_j$ and $b_j$ have first moments at most $C(1+x)$. If $a$ has the density $\mu$, then $(a-a^-)/z$ has as its density a primitive of the odd part of $\mu$, up to a constant factor, and its norm is at most $C\int|y||\mu|\,\mathrm d y$. So with $X|z_j|\le C$ the last term $e_j$ in (80), $ze_j$ and $e_j'$ are in $W$. The products $a_1^\pm a_2^\pm$, for all choices of the signs, and their derivatives are in $W$ too: for equal signs because $z(1\pm z)^{-1}\in\mathcal W$, and for opposite signs because the terms with $z$ cancel, as in $(a_1a_2^-)'=b_1a_2^-+a_1b_2^-$. The products with $e_j$ and their derivatives are in $W$ because $e_j$, $ze_j$ and $e_j'$ are, and $\partial_x\log\varphi_j(x,\frac12)$ is bounded. This proves the claim. The same formula shows that $|\Lambda|\le C$ at $z=z_1$. On the axis

$$
U_j-U_j^0=-\frac{z_j^2}{\tau^2+z_j^2}\,U_j^0,\qquad|U_j^0|\le C .
$$

So the integrals of $U_j$ and $U_j^0$ over the axis differ by at most $C|z_j|$, and the residue in (66), present for $j=1$ if $z_1>0$, is at most $C|z_1|$, because $F_1(z)F_1(-z)=-(z^2-z_1^2)K_1K_1^-/(1-z^2)$. Therefore

$$
e^{-\theta}-e^\theta=\frac1{2\pi i}\int_{i\mathbb R}G^0(z)\,M_x^0(z)\,\mathrm d z+O\Bigl(\frac{q_\nu}\nu\Bigr),\qquad0<x\le X .
\tag{81}
$$

Now $zM_x^0$ is $\Lambda$ times a combination of

$$
\frac{(1+z)^2(1-z)}{z^2-\frac14}\,\frac1{K_1K_2K_2^-}\quad\text{and}\quad\frac{(1+z)^2(1-z)}{z^2-\frac14}\,\frac1{K_1K_1^-K_2} ,
$$

so it is in $\mathcal W_1$ with norm at most $C$; let $n$ be its density. But $M_x^0$ may have a pole at $0$. The integral in (81) converges because $G^0(0)=0$. We split $G^0=G+Q$, $Q=(z_1K_1-z_2K_2)/(1+z)$, and take principal values at $0$. Since the principal value of $\frac1{2\pi i}\int e^{-2zy}\frac{\,\mathrm d z}z$ is $-\frac12\,\mathrm{sgn}\,y$,

$$
e^{-\theta}-e^\theta=\int_0^\infty g(y)\Psi_x(y)\,\mathrm d y+O\Bigl(\frac{q_\nu}\nu\Bigr),\qquad\Psi_x(y)=-\frac12\int_{-\infty}^\infty\mathrm{sgn}(y+y')\,n(y')\,\mathrm d y' ,
\tag{82}
$$

because the truncated integrals $\int_\varepsilon^T\sin(2\tau y)\,\mathrm d\tau/\tau$ are uniformly bounded and $g$, $n$ and the density of $Q$ are integrable. The contribution of $Q$ is in the error term, because its density has the norm $\le C(|z_1|+|z_2|)$. Again $\Psi_x$ is bounded by $C$ and has total variation at most $C$, but it need not tend to $0$ at infinity.

*Step 3: approximation.* Consider $\Psi_x$ as a function of $t$, extended to be odd about $0$ and even about $\frac\pi2$. Its variation over a period is at most $C$, including a possible jump at $t=0$. Let $m\le N$ and $\Pi=J*\Psi_x=\sum_{n\le m}\beta_ne^{-2\kappa_ny}$, with $J$ as above, $|\beta_n|\le e^{Cm}$, and $R=\Psi_x-\Pi$. Then $|R|\le C$, and $\int_0^{\pi/2}|R|\,\mathrm d t\le C\int J(u)|u|\,\mathrm d u\le Cm^{-1}$. So by (74)

$$
\int_0^\infty|g|\,|R|\,\mathrm d y\le C\int_0^{1/m}q\,\mathrm d t+Cq(\log m)\int_0^{\pi/2}|R|\,\mathrm d t\le C\,\frac{q(\log m)}m .
\tag{83}
$$

*Step 4: the polynomial part.* It remains to bound $\int g\,\Pi\,\mathrm d y=\sum\beta_nG(\kappa_n)$. Let $\alpha=\frac12\log(d_2/d_1)$ and $\gamma=c_2-c_1$. By (29)

$$
F_1(\kappa_n)=e^{\alpha+\gamma\kappa_n}F_2(\kappa_n)(1+\epsilon_n),\qquad|\epsilon_n|\le\epsilon,\quad0\le n\le N .
\tag{84}
$$

We may assume $\gamma\le0$; otherwise exchange $F_1$ and $F_2$ in what follows, which replaces $\epsilon$ by at most $2\epsilon$; Step 4 uses no information on zeros and (72) for both $j$. Let $\eta=|\gamma|/2$, and let $\mathcal F_2[\psi]=\mathcal F_0[\psi]+\int g_2\psi\,\mathrm d y$, so $F_2(\kappa)=\mathcal F_2[e^{-2\kappa y}]$. If $\Pi=\sum_{n\le m}\beta_ne^{-2\kappa_ny}$ with $m\le N$ and $|\beta_n|\le e^{Cm}$, then (84) says, as $|F_2(\kappa_n)|\le C(1+n)^{1/2}$,

$$
\int_0^\infty g\,\Pi\,\mathrm d y=\mathcal F_2\bigl[e^\alpha\Pi(\cdot+\eta)-\Pi\bigr]+O(e^{Cm}\epsilon) .
\tag{85}
$$

We know that $|\alpha|\le C\nu^{-1}$ and $\eta\le C\nu^{-2}$, and first improve this to

$$
|\alpha|\le C\nu^{-2},\qquad\eta\le C\nu^{-4} .
\tag{86}
$$

Let $z=\frac\pi2-t$, so $y=-\log\cos z=\frac{z^2}2+O(z^4)$. Take

$$
\Pi=T_m=\cos z\,\Bigl(\frac{\sin m'z}{m'\sin z}\Bigr)^{20},
$$

$m'$ the integer part of $m/20$. This is an odd polynomial in $\sin t$ of degree at most $m$. On the scale $z=u/m'$ it is close to $\vartheta(u)=(\sin u/u)^{20}$, and $\partial_y=\cot z\,\partial_z$. Since $w\,\mathrm d y=\,\mathrm d z/\cos z$, (73) gives

$$
\mathcal F_2[T_m]=a_1m'+O(1),\qquad\mathcal F_2[\partial_yT_m]=-a_2m'^3+O(m^2),
$$

with $a_1=-\frac{\sqrt2}\pi\int_0^\infty\frac{\vartheta'}u\,\mathrm d u$ and $a_2=\frac{\sqrt2}\pi\int_0^\infty\frac1u\bigl(\frac{\vartheta'}u\bigr)'\,\mathrm d u$. Both are positive: $\vartheta(u)=\int\cos(\lambda u)\,\mathrm d\mu(\lambda)$ with a positive measure, and for $\vartheta=\cos\lambda u$ the two integrals are $-\frac\pi2\lambda$ and $\frac\pi4\lambda^3$ for $\lambda>0$. We shall take $m\le c'\nu$ with $c'\le1$, so $\eta m^2\le C$, the shift is at most of the order of the scale $m^{-2}$ of $y$, and the remainder of the Taylor expansion in $\eta$ contributes $O(\eta^2m^5)$. The terms $O(\alpha^2m)$ and $O(|\alpha|\eta m^3)$ from the expansion of $e^\alpha$ are at most $C|\alpha|$ and $C\eta m^2$. The left side of (85) is $O(m^{-1})$, by (74), because $\int|T_m|\,\mathrm d t\le Cm^{-1}$ and $T_m$ is $O(m^{-20}t)$ for $t\le1$. So, with $\epsilon e^{Cm}\le m^{-1}$,

$$
\bigl|\alpha a_1m'-\eta a_2m'^3\bigr|\le C\bigl(m^{-1}+|\alpha|+\eta m^2+\eta^2m^5\bigr).
$$

We use this for $m$ and for the integer part of $\frac m2$, with $m$ the integer part of $c'\nu$. The two linear forms in $(\alpha m,\eta m^3)$ are independent, so $|\alpha|m+\eta m^3\le C(m^{-1}+|\alpha|+\eta m^2+\eta^2m^5)$. Here $\eta m^2\le Cc'^2$, and for small $c'$ and large $\nu$ the last three terms are absorbed by the left side. This is (86).

Now let $\Pi=J*\Psi_x$ again. We claim that for $0\le\eta'\le\eta$

$$
\bigl|\mathcal F_2[\Pi(\cdot+\eta')]\bigr|\le Cm,\qquad\bigl|\mathcal F_2[\Pi'(\cdot+\eta')]\bigr|\le Cm^3 .
\tag{87}
$$

Let $\eta'=0$. $\Pi$ is bounded and even in $z$, and $\int|\partial_t^i\Pi|\,\mathrm d t\le Cm^{i-1}$, $|\partial_t^i\Pi|\le Cm^i$. In $\mathcal F_0[\Pi]$ the integrand is $|\partial_z\Pi|/\sin z$ up to a constant. This is at most $Cm^2$ for $z\le\frac1m$, and for $z\ge\frac1m$ the integral is at most $Cm\int|\partial_t\Pi|\,\mathrm d t\le Cm$. For $\Pi'=\cot z\,\partial_z\Pi$ the integrand is $|\partial_z(\cot z\,\partial_z\Pi)|/\sin z$, at most $Cm^4$ for $z\le\frac1m$ and at most $C(z^{-2}|\partial_z^2\Pi|+z^{-3}|\partial_z\Pi|)$ for $\frac1m\le z\le\frac\pi4$, with the integral $\le Cm^3$; for $t\le\frac\pi4$ it is at most $C(t|\partial_t^2\Pi|+|\partial_t\Pi|)$. The integrals with $g_2$ are smaller, by (74). Now let $0<\eta'\le\eta\le Cm^{-4}$. For $y\ge m^{-2}$ we have $w(y)\le Cw(y+\eta')$, and the same integrals bound the shifted ones. For $y\le m^{-2}$ we use $|\partial_y\Pi|\le Cm^2$, $|\partial_y^2\Pi|\le Cm^4$ at $y+\eta'$ and $\int_0^{m^{-2}}w\,\mathrm d y\le Cm^{-1}$. The terms with $g_2$ are treated in the same way. This proves (87).

Finally let $m$ be the integer part of $\min(N,c\log(1/\epsilon))$ with $c$ small, so $c\nu\le m\le\nu$. By (85), (86) and (87),

$$
\Bigl|\int_0^\infty g\,\Pi\,\mathrm d y\Bigr|\le C|\alpha|m+C\eta m^3+C\sqrt\epsilon\le C\nu^{-1}.
$$

With (77) or (82) and (83), $|e^{-\theta}-e^\theta|\le Cq_\nu\nu^{-1}$ for all $x>0$, or for $x\le2\log\nu$ if $z_2$ is close to $0$. So $D_1(s_1(x))/D_2(s_2(x))=(d_1/d_2)^2e^{4\theta}=1+O(q_\nu\nu^{-1})$ for these $x$. For $x\ge2\log\nu$ the ratio is $e^{2(c_2-c_1)}(1+O((1+x)e^{-x}))=1+O(\nu^{-1})$ in any case. The conclusion is as in Theorem 26. ∎

The bounds of Theorem 30 are of the right order in $\nu$, for exact and for noisy data, if $M$ is large enough, depending on $k$.

**Theorem 31 (The exponents are optimal).** (i) Let $0\le k<\frac12$. There are $M\ge1$, $c>0$, a profile $D_1\in\mathcal D_M$ and, for every $N\ge2$, a profile $D^{(N)}\in\mathcal D_M$ such that $k$ is the only zero of $F_1$ in $(0,\frac12)$ if $k>0$, $D_1$ is an RN profile if $k=0$, and

$$
A_\ell[D^{(N)}]=A_\ell[D_1]\quad(1\le\ell\le N),\qquad\sup_{s>1}\Bigl|\frac{D^{(N)}(s)}{D_1(s)}-1\Bigr|\ge c\,\log N\,N^{-(1-2k)} .
$$

So (52) fails for $p=1-2k$, also for $k=0$ and $D_2=D_1\ge(s-1)^2$.

(ii) For $0\le k<\frac12$ there are such profiles whose potentials are at most $Me^{-x}$ for $x\ge1$, with the lower bound $cN^{-(1-2k)}$. If $k=0$, $D_1$ is again an RN profile, and $D^{(N)}\ge(s-1)^2$.

(iii) Let $0\le k<\frac12$. With $D_1$ as constructed for (i), and with $M$ enlarged and $c$ decreased if necessary, there is for every $0<\epsilon\le\frac12$ a profile $D^{[\epsilon]}\in\mathcal D_M$ with

$$
\Bigl|\frac{A_\ell[D^{[\epsilon]}]}{A_\ell[D_1]}-1\Bigr|\le\epsilon\quad\text{for all }\ell\ge1,\qquad\sup_{s>1}\Bigl|\frac{D^{[\epsilon]}(s)}{D_1(s)}-1\Bigr|\ge c\,\frac{1+\log m}{m^{1-2k}},\quad m=1+\log\frac1\epsilon .
$$

There are also such profiles whose potentials are at most $Me^{-x}$ for $x\ge1$, with the lower bound $c\,m^{-(1-2k)}$; if $k=0$, they satisfy $D^{[\epsilon]}\ge(s-1)^2$.

*Proof.* We construct $D^{(N)}$ through its potential. $C,c$ depend only on $k$. Let $\sigma=\min(\frac12,1-2k)$, and let $\Theta=\log N$ in case (i), $\Theta=1$ in case (ii).

*The profile $D_1$.* For $k=0$ take $D_1=s(s-1)$, so $V_1=V_0$, $F_1=F_0$. For $k>0$ let $V_1=V_0-g\chi_w$ with a smooth $\chi_w\ge0$ supported in $[1,1+w]$, $\int\chi_w=1$. As $w\to0$, $F$ tends to $F_0(\kappa)\bigl(1-gR^0_\kappa(1)\bigr)$, $R^0_\kappa=\varphi_0f_0/F_0$, locally uniformly in $\operatorname{Re}\kappa>-1$ and in $g$, and Lemma 20 holds uniformly for $|\kappa|\ge C$. On $[0,\infty)$ $R^0_\kappa(1)$ decreases strictly to $0$. Zeros of the limit in $\operatorname{Re}\kappa>0$ are real, since it belongs to a self-adjoint problem, and on the imaginary axis $\mathrm{Im}\,R^0_{i\tau}(1)=-\tau\varphi_0^2/|F_0|^2$ $(\tau\ne0)$ vanishes only where $R^0_{i\tau}(1)=0$. So for $g$ near $1/R^0_k(1)$ the limit has exactly one zero in $\operatorname{Re}\kappa\ge0$; it is simple and moves through $k$ as $g$ varies, and the limit has no zero near the imaginary axis. By Hurwitz's theorem we can fix $w$ and $g$ such that $k$ is the only zero of $F_1$ in $\operatorname{Re}\kappa\ge0$. It is simple and $F_1(-k)\ne0$. The number $-k^2$ is the lowest eigenvalue, so $\varphi_1(x,k)>0$ and $\varphi_1(x,\frac12)>0$. In all cases $V_1-V_0$ has compact support and $F_1$ is analytic in $\operatorname{Re}\kappa>-1$. Put $d=1$, $D_1^{1/2}=\frac12\varphi_1(x,\frac12)^2$ and $s=1+\int_0^xD_1^{1/2}\,\mathrm d x'$.

*The change of $F$.* For $\lambda\in(0,1]$ let

$$
S(\kappa)=\frac{\lambda\Theta}N\,\Bigl(\kappa^2-\frac14\Bigr)\frac1{(\kappa+5)^8}\prod_{n=1}^N\frac{\kappa-n-\frac12}{\kappa+n+\frac12} .
\tag{88}
$$

It is analytic in $\operatorname{Re}\kappa>-\frac32$ and vanishes at $-\frac12,\frac12,\dots,N+\frac12$. For $0\le\xi\le\frac45$

$$
|S(\kappa)|\le C\lambda\Theta N^{2\xi-1}(1+|\kappa|)^{-6}\ \ (\operatorname{Re}\kappa\ge-\xi),\qquad |S(-\xi)|\ge c\lambda\Theta\,|1-2\xi|\,N^{2\xi-1} ,
\tag{89}
$$

because $\prod_{n\le N}\frac{n+1/2+\xi}{n+1/2-\xi}$ is comparable to $N^{2\xi}$. Fix numbers $k<a<\frac{\rho}2<a'<\frac12$. For $\lambda$ small, $|S(-z)|\le\frac12$ for $\operatorname{Re} z\le a'$, uniformly in $N$. For $0\le\eta\le1$ put $S_\eta=S/(1+\eta S)$.

*A flow of potentials.* We look for $V_\eta=V_1+v_\eta$, $v_0=0$, with $F_\eta=F_1(1+\eta S)$. For any potential $V$ let $R_z=\varphi_zf_z/F(z)$. The computation that will be used for (115) holds for every $V$: for $\operatorname{Re} b,\operatorname{Re}\kappa>0$ which are not zeros of $F$,

$$
\int_0^\infty4b\,R_b'R_\kappa\,\mathrm d x=\frac1{\kappa+b},
\tag{90}
$$

since $\bigl[W(\varphi_b,\varphi_\kappa)W(f_b,f_\kappa)/(F(b)F(\kappa))\bigr]'=(\kappa^2-b^2)(R_bR_\kappa'-R_b'R_\kappa)$, where the bracket is $0$ at $x=0$ and $-(\kappa-b)^2/(4b\kappa)$ at infinity, and $R_bR_\kappa\to1/(4b\kappa)$. Let

$$
\partial_\eta v_\eta=\frac1{2\pi i}\int_{\operatorname{Re} z=a'}S_\eta(-z)\,4zR_z'\,\,\mathrm d z ,
\tag{91}
$$

with $R_z$ belonging to $V_\eta$. Let $\mathcal B$ be the space of continuous $v$ on $[0,\infty)$ with $\|v\|=\sup e^{\rho x}|v|<\infty$. We solve (91) in the open set of those $v\in\mathcal B$ for which $F$, formed with $V_1+v$, has no zeros in $\operatorname{Re}\kappa\ge a'$. Since $R_z'=1+2(f_z'/f_z)R_z$ and $f_z'/f_z=-z+O(e^{-\rho x})$ for large $x$, $R_z-\frac1{2z}$ solves a linear equation with rate $2z$ and a source $O(e^{-\rho x})$; so for $\operatorname{Re} z=a'>\frac\rho2$ we have $|R_z'|\le C(1+|z|)^3e^{-\rho x}$ for $x\ge1$. Moreover $S_\eta(-z)=O(z^{-6})$, and $R_z'+\log x$ is continuous at $x=0$; the logarithm cancels because $\int_{\operatorname{Re} z=a'}S_\eta(-z)z\,\mathrm d z=0$, as one sees by closing the contour on the left. Hence the right side of (91) is a locally Lipschitz map into $\mathcal B$, with constants that depend on $N$, and there is a local solution. The derivative of $\log F(\kappa)$ in the direction $\delta V$ is $\int\delta V R_\kappa\,\mathrm d x$. So by (90), for $\operatorname{Re}\kappa>0$, $F_\eta(\kappa)\ne0$,

$$
\partial_\eta\log F_\eta(\kappa)=\frac1{2\pi i}\int_{\operatorname{Re} z=a'}\frac{S_\eta(-z)}{\kappa+z}\,\mathrm d z=S_\eta(\kappa),
$$

again by closing on the left, where the only pole is $z=-\kappa$. Therefore $F_\eta=F_1(1+\eta S)$, by continuation for $\operatorname{Re}\kappa>-\frac\rho2$. In particular the zeros in $\operatorname{Re}\kappa\ge0$ do not move, and the solution can be continued as long as $\|v_\eta\|$ is bounded.

By (31) $4zR_z=2f_zf_{-z}-2F_\eta(-z)f_z^2/F_\eta(z)$ for $|\operatorname{Re} z|<\frac\rho2$. We move the contour in (91) to $\operatorname{Re} z=a$, and for the first term to the imaginary axis. Since $S_\eta(-z)F_\eta(-z)=S(-z)F_1(-z)$,

$$
\partial_\eta v_\eta=\frac1{2\pi i}\int_{i\mathbb R}2S_\eta(-z)\,(f_zf_{-z})'\,\mathrm d z-\frac1{2\pi i}\int_{\operatorname{Re} z=a}\frac{2S(-z)F_1(-z)}{F_\eta(z)}\,(f_z^2)'\,\mathrm d z .
\tag{92}
$$

In the second integral $F_\eta(-z)$ no longer occurs; its integrand is analytic for $k<\operatorname{Re} z<1$. The proof of (60) gives $|F_1(-z)|\le C(1+|z|)^{1/2}$ for $\operatorname{Re} z\le\frac34$, because $V_1-V_0$ has compact support. Moreover $|f_z^2|+(1+|z|)^{-1}|(f_z^2)'|\le Ce^{-2x\operatorname{Re} z}$ for $x\ge1$, $\operatorname{Re} z\ge0$. On the imaginary axis

$$
|(f_zf_{-z})'|\le C(1+|z|)\Bigl(|V_\eta(x)|+\int_x^\infty(1+y-x)|V_\eta(y)|\,\,\mathrm d y\Bigr),\qquad x\ge1 .
\tag{93}
$$

*Bounds.* Let

$$
w(x)=\Theta\,e^{-x}\min\Bigl(\frac{e^x}N,\frac N{e^x}\Bigr)^{\sigma} .
\tag{94}
$$

Then $w\le C(1+x)e^{-x}$ in case (i), because $\Theta e^{-\sigma(\Theta-x)}\le x+C$ for $x\le\Theta=\log N$, and $w\le e^{-x}$ in case (ii); and $\int_x^\infty(1+y-x)w\,\,\mathrm d y\le Cw(x)$, as $\sigma<1$. For $v_\eta\in\mathcal B$ the estimates below hold with constants that depend on $N$ and on $\|v_\eta\|$, so (92) and (93) give

$$
|v_\eta|\le C_N\int_0^\eta\Bigl(w+|v_{\eta'}|+\int_x^\infty(1+y-x)|v_{\eta'}|\,\,\mathrm d y\Bigr)\,\mathrm d\eta' .
$$

The integral operator is bounded in the weights $e^{-\rho x}$ and $w$. Iterating the inequality, we see that $\sup_x|v_\eta|/w$ is finite and continuous in $\eta$. Suppose it is at most $1$. Then the bounds in the paragraph *Uniform bounds* of the proof of Theorem 26 hold for $V_\eta$ with constants independent of $N$. The first integral in (92) is at most $C\lambda\Theta N^{-1}(w+e^{-2x})\le C\lambda w$ for $x\ge1$, because $V_1=O(e^{-2x})$. In the second one let first $x\ge\log N$. On $\operatorname{Re} z=\frac{1+\sigma}2$ it is at most $C\lambda\Theta N^\sigma e^{-(1+\sigma)x}=C\lambda w$. If $1\le x\le\log N$, move the contour to the imaginary axis, where $F_\eta\ne0$. The integral there is at most $C\lambda\Theta N^{-1}\le C\lambda w$. For $k>0$ the residue at $k$ is at most $C\lambda\Theta N^{2k-1}e^{-2kx}\le C\lambda\Theta N^{-\sigma}e^{-(1-\sigma)x}=C\lambda w$, because $N\ge e^x$ and $\sigma\le1-2k$. For $x\le1$ move the contour in (91) itself to the axis. There $R_z'=-\log x+O\bigl((1+|z|)^3\bigr)$, the logarithm cancels as before, and $(\varphi_k^2)'$ is bounded; so $|\partial_\eta v_\eta|\le C\lambda\Theta N^{-\sigma}\le C\lambda w$. Hence for $\lambda$ small enough, independent of $N$, $|v_\eta|\le\frac12w$ as long as the solution exists. As $w\le C_Ne^{-\rho x}$, it exists up to $\eta=1$. Let $v=v_1$, $V_2=V_1+v$, $F_2=F_1(1+S)$; then $|v|\le C\lambda w$.

*The profile $D_2=D^{(N)}$.* Let $\varphi_j=\varphi_j(x,\frac12)$ and $u=\varphi_2/\varphi_1$, so $\varphi_1^2u'=\int_0^xv\varphi_1\varphi_2\,\mathrm d x'$, and $c\min(x,1)e^x\le\varphi_1^2\le C\min(x,1)e^x$. The function $\varphi_1^2u'=\varphi_1\varphi_2'-\varphi_1'\varphi_2$ has at infinity the limit $F_1(\frac12)F_2(-\frac12)-F_1(-\frac12)F_2(\frac12)=F_1(\frac12)F_1(-\frac12)S(-\frac12)=0$ by (31). So

$$
\varphi_1^2u'=\int_0^xv\varphi_1\varphi_2\,\mathrm d x'=-\int_x^\infty v\varphi_1\varphi_2\,\mathrm d x' .
$$

We use the first form for $x\le\log N$ and the second one for $x\ge\log N$. As $u$ is bounded, by Gronwall's inequality and $\int_0^\infty w\,\mathrm d x\le C$, this gives $|u'|\le C\lambda w$. Moreover $u\to F_2(\frac12)/F_1(\frac12)=1$ at infinity. So

$$
|u-1|\le C\lambda w(x) .
\tag{95}
$$

Put $D_2^{1/2}=\frac12\varphi_2^2=u^2D_1^{1/2}$, $s_2=1+\int_0^xD_2^{1/2}$. By (95), and since $\int_0^xe^{x'}w\,\,\mathrm d x'\le C\Theta\min(1,(e^x/N)^\sigma)$,

$$
|s_1(x)-s_2(x)|\le C\lambda\,\Theta\min\bigl(1,(e^x/N)^\sigma\bigr) ,
\tag{96}
$$

which is at most $C\lambda(1+x)$ in case (i) and at most $C\lambda$ in case (ii). In RN, and for $D_1$ because $\varphi_1$ is a combination of $\sqrt{\sinh x}$ and $\sqrt{\sinh x}\,Q_0(\cosh x)$ for large $x$, $D_1^{1/2}-s_1$ and $\partial_xD_1^{1/2}-s_1$ are $O(1+x)$. By (95), the bound on $u'$ and (96) the same holds for $D_2$, with constants independent of $N$. As $D_s=2\partial_xD^{1/2}$ and $D_{ss}=4V+1+D_s^2/(4D)$ by (28), both profiles are in $\mathcal D_M$ with $M$ independent of $N$; near the horizon this follows from the boundedness and continuity of $V_j+\frac1{4x^2}$ and $\varphi_j=\sqrt x(1+O(x^2))$. Their temperatures agree. Since $A_0=1$, (29) at $\kappa=\frac12$ gives $e^{c_1/2}F_1(\frac12)=e^{c_2/2}F_2(\frac12)$, so $c_1=c_2$, and then $A_\ell[D_2]/A_\ell[D_1]=1+S(\ell+\frac12)=1$ for $1\le\ell\le N$.

*Lower bound, $k>0$.* We use (66) at $x=1$. The integrals over the axis differ by at most $C\lambda\Theta/N$. Both $F_j$ have the zero $k$, and by (58) the residue terms contribute

$$
\frac{\Lambda(1,k)}{(\frac14-k^2)\,n_1}\Bigl[\frac1{(1+S(k))(1+S(-k))}-1\Bigr],\qquad\Lambda(1,k)=2\varphi_1(1,k)^2\,\partial_x\log\frac{\varphi_1(x,k)}{\varphi_1(x,\frac12)}\Big|_{x=1}+O(\lambda).
$$

The logarithmic derivative is not $0$, because $\bigl(\varphi_1(\cdot,\tfrac12)\,\varphi_1(\cdot,k)'-\varphi_1(\cdot,\tfrac12)'\varphi_1(\cdot,k)\bigr)'=(k^2-\frac14)\varphi_1(\cdot,k)\varphi_1(\cdot,\frac12)<0$ and this Wronskian is $0$ at $x=0$. By (89) $|S(-k)|\ge c\lambda\Theta N^{2k-1}$. We now fix $\lambda$. Then $|\theta(1)|\ge c\,\Theta N^{2k-1}$ for $N\ge N_0$. On the other hand let $\varepsilon=\sup_s|D_2(s)/D_1(s)-1|$; we may assume $\varepsilon\le\frac12$. From $x=\int_1^{s_j}D_j^{-1/2}\,\mathrm d s$ we get $|s_1(1)-s_2(1)|\le C\varepsilon$, so $e^{4\theta(1)}=D_1(s_1(1))/D_2(s_2(1))=1+O(\varepsilon)$. Hence $\varepsilon\ge c\,\Theta N^{2k-1}$.

*The case $k=0$.* By (95) the ratio $D_2/D_1$ at equal $x$ is $1+O(\lambda\Theta e^{-x})$, and with (96) this gives $|D_2(s)-D_1(s)|\le C\lambda\Theta(s-1)$ for $s\ge2$; for $s\le2$ it follows from $|u-1|\le C\lambda\Theta$ and $|s_1-s_2|\le C\lambda\Theta(s_1-1)$. In case (ii) $\Theta=1$ and $D_1-(s-1)^2=s-1$, so $D_2\ge(s-1)^2$ for small $\lambda$.

*Lower bound, $k=0$.* Let $\varepsilon$ be as before. By the last bound $|D_2(s)/D_1(s)-1|\le\min(\varepsilon,C\lambda\Theta/s)$. Let $\phi_1$ and $\chi_2$ be the static solutions $D_1^{-1/4}\varphi_1$, $D_2^{-1/4}f_2$ at $\kappa=-\frac14$, as functions of $s$. As in the proof of Theorem 3,

$$
\bigl[D_1\phi_1'\chi_2-\phi_1D_2\chi_2'\bigr]_1^\infty=\int_1^\infty(D_1-D_2)\phi_1'\chi_2'\,\mathrm d s .
$$

The bracket is $F_2(-\frac14)$ at $s=1$, where both coordinates $x_j$ vanish and $d_1=d_2=1$. At infinity it is $F_1(-\frac14)$: the terms that grow like $s^{1/2}$ cancel up to $O(s^{-1/2}\log s)$, and the factor $e^{(c_2-c_1)/4}$ of the constant term is $1$. For large $s$ $\phi_1',\chi_2'=O(s^{-5/4})$, and near the horizon $\phi_1'$ is bounded and $\chi_2'=O((s-1)^{-1})$. So

$$
c\lambda\Theta N^{-1/2}\le|F_1S(-\tfrac14)|\le C\int_1^\infty\min\Bigl(\varepsilon,\frac{\lambda\Theta}s\Bigr)s^{-1/2}\,\mathrm d s\le C(\varepsilon\lambda\Theta)^{1/2},
$$

and $\varepsilon\ge c\lambda\Theta/N$. We fix $\lambda$ here too. For $N<N_0$ let $D^{(N)}=D^{(N_0)}$ in all cases.

*Noisy data.* For the first statement of (iii) let $\Theta=\log N$, for the second one $\Theta=1$, and replace $S$ by

$$
S^\sharp(\kappa)=\Bigl(1+\frac\kappa N\Bigr)^{-N}S(\kappa),\qquad N\ge2 .
\tag{97}
$$

The new factor is analytic in $\operatorname{Re}\kappa>-\frac32$, at most $e^{2\xi}$ in modulus for $\operatorname{Re}\kappa\ge-\xi$, $0\le\xi\le\frac45$, and at least $1$ at $\kappa=-\xi$. So $S^\sharp$ is real on the real axis, has the zeros of $S$ and satisfies (89) with other constants. These are the only properties of $S$ that were used, and, with a possibly smaller $\lambda$ and larger $N_0$, we obtain $D^{(N)}\in\mathcal D_M$ with $A_\ell[D^{(N)}]/A_\ell[D_1]=1+S^\sharp(\ell+\frac12)$ and the other properties in (i) or (ii), respectively. For $\ell\le N$ the ratio is $1$. For $\ell>N$ the new factor is at most $2^{-N}$, and $|S|\le1$ for small $\lambda$. So the ratios differ from $1$ by at most $2^{-N}$ for all $\ell$. Let $N\ge\max(2,N_0)$ be the smallest such integer with $2^{-N}\le\epsilon$. Then $cm\le N\le Cm$, since $N_0$ depends only on $k$, and (iii) follows. ∎

**Photons.** For photons the function $F$ of Section 12 always has the zero $\frac12$, and Theorem 26 would give no positive exponent if this zero counted in $k$. It does not count, because its normalization is fixed by $\beta$, $c$ and $F^{\prime}(\frac12)$, which the data determine with an error $O(\nu^{-1})$. For $M\ge1$ let $\mathcal H_M$ be the set of $h$ of metrics as in Section 12, where now $f-1$, $g-1$, $yf_y$, $yg_y$ and $y^2f_{yy}$ need only be $O(y^{-1}\log y)$ (Theorem 22 (i) and (ii) still hold: in the proof of (i) the error becomes $O(r_*^{-3}\log^2r_*)$, which is still integrable against $r_*$, and $V=O(xe^{-x})$), with $1/M\le\beta\le M$, $|V|\le M(1+x)e^{-x}$ for $x\ge1$ and $|V+\frac1{4x^2}|\le M$ for $x\le1$, $V$ as in (34).

**Theorem 32 (Stability for photons).** Let $M\ge1$, $0\le k<\frac12$ and $0<p<1-2k$. There is $C=C(M,k,p)$ such that, if $h_1,h_2\in\mathcal H_M$, $F_2$ has no zero in $(k,\frac12)$ and $|a_\ell[h_1]/a_\ell[h_2]-1|\le\epsilon<1$ for $1\le\ell\le N$, then

$$
\sup_{x>0}\Bigl|\frac{h_1(x)}{h_2(x)}-1\Bigr|\le C\nu^{-p},\qquad\nu=\min\bigl(N,\,1+\log(1/\epsilon)\bigr).
\tag{98}
$$

The exponent is optimal: for every $0\le k<\frac12$ there are $M$, $c>0$ and $h_1,h^{(N)}\in\mathcal H_M$, $N\ge2$, for which the functions $F$ of both have $k$ as their largest zero in $(0,\frac12)$ if $k>0$, and no zero there if $k=0$, with $a_\ell[h_1]=a_\ell[h^{(N)}]$ for $1\le\ell\le N$ and $\sup_x|h^{(N)}/h_1-1|\ge cN^{-(1-2k)}$.

In particular the radius $(\max h)^{-1/2}$ of the shadow is determined, within $\mathcal H_M$, with a relative error $C\nu^{-p}$. Suppose that the scalar data of Theorem 26 and $R$ are also given, that $D_1,D_2\in\mathcal D_M$, and that the scalar $F_2$, too, has no zero in $(k,\frac12)$. Then $r^4=(r^2f)/h$ and $f=r^2h$ are determined as functions of $x$ with relative errors $C\nu^{-p}$.

The estimate fails at $p=1-2k$: with the profiles of Theorem 31 (i) the proof of optimality below gives the lower bound $c\log N\,N^{-(1-2k)}$. With the profiles of (iii) the same argument gives the lower bound $c(1+\log m)m^{-(1-2k)}$ for data with error $\epsilon$, so the exponent is optimal for noisy data as well. The upper bounds at $p=1-2k$ are in Theorem 33.

*Proof.* *The formula.* For real $\kappa>\frac12$ let $\theta_\kappa=\log(\varphi_1/\varphi_2)(x,\kappa)$ and $L_\kappa[g]=g'-g\,\partial_x\log(\varphi_1\varphi_2)(x,\kappa)$. Since $(f_j/(F_j\varphi_j))'=-\varphi_j^{-2}$ for every such $\kappa$, the derivation of (66) from (59) gives, as we explain below,

$$
e^{-\theta_\kappa}-e^{\theta_\kappa}=\Bigl[\frac2\pi\int_0^\infty\frac{\tau^2}{\tau^2+\kappa^2}\frac{L_\kappa[\varphi_1\varphi_2(\cdot,i\tau)]}{|F_j(i\tau)|^2}\,\mathrm d\tau+\sum_i\frac{L_\kappa[\varphi_1\varphi_2(\cdot,\kappa_{j,i})]}{n_{j,i}(\kappa^2-\kappa_{j,i}^2)}\Bigr]_{j=1}^{j=2},
$$

where the sum now contains the zero $\frac12$, with the number $n_j=\int_0^\infty\varphi_j(x,\frac12)^2\,\mathrm d x$. Indeed (59) holds for $\kappa>\frac12$ with this zero included: its residue follows from $f=b\varphi$ and $F'=2\kappa bn$ alone, without $F(-\frac12)$, and $F_j$ has no zeros in $\operatorname{Re}\kappa>\frac12$. Let $\kappa\to\frac12$. The integrals converge by dominated convergence, because $|F_1(i\tau)|^{-2}-|F_2(i\tau)|^{-2}=O(\tau^{-2})$ for large $\tau$ and $\tau^2/|F_j(i\tau)|^2$ is bounded for small $\tau$, and the terms of the zeros in $(0,\frac12)$ are continuous. Only the term of the zero $\frac12$ needs care. The equation for $\varphi_j$ gives $\partial_\kappa\partial_x\log\varphi_j=2\kappa\,\varphi_j^{-2}\int_0^x\varphi_j^2$, so $L_\kappa[\varphi_1\varphi_2(\cdot,\frac12)]/(\kappa^2-\frac14)$ tends to $-P(x)$ with

$$
P(x)=\frac{\varphi_2}{\varphi_1}\int_0^x\varphi_1^2\,\mathrm d x'+\frac{\varphi_1}{\varphi_2}\int_0^x\varphi_2^2\,\mathrm d x'\qquad(\kappa=\tfrac12).
\tag{99}
$$

Hence, with $\theta=\theta_{1/2}$ and with $L_j$ as in (66), the sum there being over the zeros in $(0,\frac12)$,

$$
e^{-\theta}-e^\theta=L_2-L_1-\Bigl(\frac1{n_2}-\frac1{n_1}\Bigr)P(x).
\tag{100}
$$

*The new term.* By (36) $f_j=b_j\varphi_j$ at $\kappa=\frac12$ with $b_j=(\beta_j/2)^{1/2}e^{-c_j/2}$, and $F_j'(\frac12)=b_jn_j$, so

$$
\frac1{n_j}=\Bigl(\frac{\beta_j}2\Bigr)^{1/2}\frac{e^{-c_j/2}}{F_j'(\frac12)} .
\tag{101}
$$

The paragraphs *Uniform bounds*, *Zeros* and *Data* in the proof of Theorem 26 use only the bounds for $V_j$, $\beta_j$ and $c_j$ and the position of the zeros, with the following changes. Compactness is applied to $(V,\beta)$. In a limit $F(\frac12)=0$; $\varphi(x,\frac12)$ is a limit of positive functions, hence positive, and a multiple of $f(x,\frac12)$. So $-\frac14$ is the lowest eigenvalue, there are no zeros with $\operatorname{Re}\kappa>\frac12$, and $F'(\frac12)=\int_0^\infty\varphi f\,\mathrm d x>0$. Hence on $\mathcal H_M$ the other zeros are at most $\frac12-\beta_0$ with $\beta_0(M)>0$, and $F_j'(\frac12)\ge1/C$. As both functions vanish at $\frac12$ and $F_2$ has only one zero near $\frac12$, these two zeros correspond to each other in Rouché's theorem, and the others to the others. Uniformly on $\mathcal H_M$, $f_j(x,\frac12)=e^{-x/2}(1+O((1+x)e^{-x}))$, with the corresponding formula for the derivative. Since $\varphi_j=f_j/b_j$, comparison at a fixed large $x$ shows that $b_j$, $1/b_j$ and $c_j$ are bounded, that $\varphi_1/\varphi_2$, its inverse and $n_j$ are bounded, and that $\partial_x\log\varphi_j(x,\frac12)=O(1+\frac1x)$. In (62) the value at $\kappa_0=\frac12$ vanishes because $F_1$ and $F_2$ do. So $|c_1-c_2|\le C\nu^{-2}$, $|\log(\beta_1/\beta_2)|\le C\nu^{-1}$, and (63)–(65) hold. For $\operatorname{Re}\kappa\ge\frac14$, $|\kappa|\le1$ the bound for $|B|$ used there gives $|H|\le C\nu^{-2(a+1/4)}+C\nu^{-2}\le C\nu^{-1}$ since $a>\frac38$. With the bounds for $c_1-c_2$ and $\beta_1/\beta_2$ this gives $|F_1-F_2|\le C\nu^{-1}$ there, and by Cauchy's estimate $|F_1'(\frac12)-F_2'(\frac12)|\le C\nu^{-1}$, and by (101) $|1/n_1-1/n_2|\le C\nu^{-1}$. As $P$ is bounded, the new term in (100) is at most $C\nu^{-1}$.

*Conclusion.* In the proof of Theorem 26 the bounds for $L_2-L_1$ use $\varphi_j(x,\frac12)$ only through $\partial_x\log\varphi_j(x,\frac12)=O(1+\frac1x)$, which holds here too; the limit of this quantity as $x\to\infty$, now $-\frac12$ instead of $\frac12$, plays no role. So $|e^{-\theta}-e^\theta|\le C\nu^{-p}$ for $x\le\log\nu$, and there $h_1/h_2=(\beta_1/\beta_2)^2e^{4\theta}=1+O(\nu^{-p})$. For $x\ge\log\nu$ we have $h_j=e^{2(c_j-x)}(1+O((1+x)e^{-x}))$, which gives the same.

*Optimality.* Let $D_1,D^{(N)}$ be the profiles of Theorem 31 (ii), and consider the metrics with $R=1$, $y=s$ and $f=g=D/s^2$. The bounds that define $\mathcal D_M$ put their $h=D/s^4$ into $\mathcal H_{M^{\prime}}$ for some $M^{\prime}$, because $\beta=d$ and $V_{\rm photon}=V_{\rm scalar}+2Ds^{-2}-D_ss^{-1}$. By Proposition 23 $a_\ell=\frac\ell{\ell+1}A_\ell$, so their $a_\ell$ agree for $1\le\ell\le N$. By analytic continuation in $\ell$, as in Step 1 of Section 11, or directly from the proof of Proposition 23 with $\kappa^2-\frac14$ for $\ell(\ell+1)$,

$$
F_{\rm photon}(\kappa)=\frac{\kappa-\frac12}{\kappa+\frac12}\,F_{\rm scalar}(\kappa),
\tag{102}
$$

so in $(0,\frac12)$ the zeros are the same. Here $h^{1/2}=s_x/s^2=-(1/s)_x$. If $h^{(N)}/h_1=1+O(\eta)$ uniformly in $x$, then integration from $x$ to $\infty$ gives the same for the ratio of the functions $1/s$, hence for that of $D=s_x^2$ at equal $x$, hence, as at the end of the proof of Theorem 26, for the ratio at equal $s$. So Theorem 31 gives $\eta\ge cN^{-(1-2k)}$. ∎

For $f=g$ and $D\ge(s-1)^2$, for example for a test Maxwell field on RN, the assumption on $F_2$ holds with $k=0$, by (102) and Proposition 27. For two RN holes with the same $R$ everything in (100) is elementary: with $t=\sinh^2\frac x2$ one has $\varphi_j(x,\frac12)=\sqrt{\sinh x}/(1+d_jt)$, $F_1=F_2$, $1/n_j=d_j/2$, and both sides are equal to $(d_1-d_2)\,t\,\bigl[(1+d_1t)^{-1}+(1+d_2t)^{-1}\bigr]$. Here only the new term contributes. For $f=(1-\frac1y)(1+\frac1{2y^2})$, $g=(1-\frac1y)(1+\frac2{5y})$ and $f=(1-\frac1y)(1-\frac1{2y}+\frac3{10y^2})$, $g=(1-\frac1y)(1+\frac3{5y^2})$ the two sides of (100) are $0.032585$ and $0.032585$ at $x=1.1$, and $0.251508$ and $0.251510$ at $x=4.1$.

**Reduction to the scalar problem.** The endpoint for photons follows from the scalar case, because every conformal class contains a metric with $f=g$, up to a constant factor in $h$. For $h$ as in Section 12 or $h\in\mathcal H_M$ let

$$
I[h]=\int_0^\infty h^{1/2}\,\mathrm d x,\qquad s(x)=\frac{I[h]}{\int_x^\infty h^{1/2}\,\mathrm d x'},\qquad D[h]=s_x^2=\frac{s^4h}{I[h]^2}\quad\text{as a function of }s .
\tag{103}
$$

Then $D[h]/s^4=h/I^2$, so $h/I^2$ is the function $h$ of the metric with $R=1$, $y=s$, $f=g=D[h]/s^2$. If $f=g$ for the given metric, $D[h]$ is its $D$ and $I=1/R$. A constant factor in $h$ changes neither $V$ in (34) nor $F$. By (35), as $\beta$ is replaced by $\beta/I$ and $c$ by $c-\log I$, and by Proposition 23,

$$
a_\ell[h]=I[h]^{\ell+1}\,\frac{\ell}{\ell+1}\,A_\ell\bigl[D[h]\bigr],\qquad\ell\ge1 .
\tag{104}
$$

So photon data are scalar data for $D[h]$, up to the unknown number $I[h]$; they lack the value $A_0=1$ at $\kappa=\frac12$, which would fix it.

**Theorem 33 (The endpoint for photons).** Let $M\ge1$, $0\le k<\frac12$, and let $h_1,h_2,\epsilon,N,\nu$ be as in Theorem 32. There is $C=C(M,k)$ with

$$
\sup_{x>0}\Bigl|\frac{h_1(x)}{h_2(x)}-1\Bigr|\le C\,(1+\log\nu)\,\nu^{-(1-2k)} .
\tag{105}
$$

If also $|\widetilde V_j(x)|\le Me^{-x}$ for $x\ge1$, $j=1,2$, where $\widetilde V_j=(D_j^{1/4})_{xx}D_j^{-1/4}-\frac14$ is the scalar potential of $D_j=D[h_j]$, then the factor $1+\log\nu$ can be omitted; this holds, with another $M$, if $|V_j(x)|\le Me^{-x}$ for $x\ge1$.

Both bounds are of the right order in $\nu$, for exact and for noisy data, if $M$ is large enough, depending on $k$: for (105) see the lower bounds after Theorem 32, and without the logarithm use the metrics $f=g=D/s^2$ with the profiles of Theorem 31 (ii) and of the second statement of (iii), as in the proof of optimality in Theorem 32. For $k>0$ these profiles have a term $s\log s$ in $D$, and their $V_j$, unlike $\widetilde V_j$, are not $O(e^{-x})$.

*Proof.* Let $I_j=I[h_j]$, and let $\widetilde V_j$, $\widetilde\varphi_j$, $\widetilde F_j$, $\tilde d_j$, $\tilde c_j$ belong to the scalar problem for $D_j$. Let $q=1+y$, or $q=1$ under the additional assumption, $q_\nu=q(\log\nu)$ and $\nu\ge C$.

*The profiles.* Let first $q_1(x)=1+x$, or $q_1=1$ if $|V_j|\le Me^{-x}$ for $x\ge1$. As in the proof of Theorem 32, from the Volterra equation at $\kappa=\frac12$, $h_j^{1/2}=e^{c_j-x}(1+O(q_1e^{-x}))$ and $\partial_x\log h_j^{1/2}=-1+O(q_1e^{-x})$ for $x\ge1$, uniformly, and $\beta_j$, $c_j$, $I_j$ and $\tilde d_j=\beta_j/I_j$ and the inverses of $\beta_j,I_j,\tilde d_j$ are bounded. So $s_x/s=sh_j^{1/2}/I_j=1+O(q_1e^{-x})$, and $\partial_sD_j/s=2s_{xx}/s=2(s_x/s)\bigl(2s_x/s+\partial_x\log h_j^{1/2}\bigr)=2+O(q_1e^{-x})$. As $V_j=\widetilde V_j+2D_js^{-2}-s^{-1}\partial_sD_j$, this gives $|\widetilde V_j|\le Cq_1(x)e^{-x}$ for $x\ge1$, and $\widetilde V_j+\frac1{4x^2}$ is bounded for $x\le1$. Moreover $\partial_s^2D_j=4\widetilde V_j+1+(\partial_sD_j)^2/(4D_j)$, which is $2+O(q_1e^{-x})$ for $x\ge1$ and bounded for $x\le1$, where $(\partial_sD_j)^2/(4D_j)=x^{-2}+O(1)$. The lower bound for $D_j$ follows from the positivity and the bounds of $\varphi_j(x,\frac12)$, and $D_j$ is $C^2$ up to $s=1$ because $1-1/s$ is a multiple of $\int_0^xh_j^{1/2}\,\mathrm d x'$. Hence $D_j\in\mathcal D_{M'}$ with $M'=M'(M)$. By (102)

$$
F_j(\kappa)=\frac{\kappa-\frac12}{\kappa+\frac12}\,\widetilde F_j(\kappa),
$$

so $\widetilde F_j$ has the zeros of $F_j$ in $\operatorname{Re}\kappa>-\frac12$ except $\frac12$, and $|\widetilde F_j|=|F_j|$ on the imaginary axis. By (35) the data are

$$
\widetilde F_1(\kappa_n)=e^{\alpha+\gamma\kappa_n}\widetilde F_2(\kappa_n)(1+\epsilon_n),\quad|\epsilon_n|\le\epsilon,\quad1\le n\le N,
\tag{106}
$$

where $\alpha=\frac12\log(\beta_2/\beta_1)$, $\gamma=c_2-c_1$. In the proof of Theorem 32 we have seen that $|\alpha|\le C\nu^{-1}$, $|\gamma|\le C\nu^{-2}$. This is (84) except for $n=0$.

*The missing value.* Put $c_*=\max(c_1,c_2)$ and

$$
E(\kappa)=\sqrt{\beta_1}\,e^{(c_1-c_*)\kappa}\widetilde F_1(\kappa)-\sqrt{\beta_2}\,e^{(c_2-c_*)\kappa}\widetilde F_2(\kappa).
$$

The proof of (70) uses only bounds for the constants and potentials, so $E(\kappa)=\mathcal E[e^{-2\kappa y}]$ with (70). We claim that

$$
|E(\tfrac12)|\le Cq_\nu\,\nu^{-2} .
\tag{107}
$$

Let $e^{-y}=\sin t$ and

$$
U_m=\sin t\,\Bigl(\frac{\sin m't}{m'\sin t}\Bigr)^{20}=\sum_{n\le m}\beta_ne^{-2\kappa_ny},\qquad\beta_0=\partial_tU_m(0)=1,\quad|\beta_n|\le e^{Cm},
$$

$m'$ the integer part of $m/20$, $m\le N$. For $t\le\frac\pi4$ $|(t\partial_t)^iU_m|\le Ct\min(1,(mt)^{-10})$, $i\le3$, and for $t\ge\frac\pi4$ $U_m$ is an even function of $\frac\pi2-t$, which is $O(m^{-10})$ with its first six derivatives. As in the proof of Theorem 30, $|\partial_y^iU_m|$ has the same bounds, and since $e^{-y}\,\mathrm d y=\cos t\,\mathrm d t$, (70) gives

$$
|\mathcal E[U_m]|\le C\int_0^{\pi/4}q\,t\min\bigl(1,(mt)^{-10}\bigr)\,\mathrm d t+Cm^{-10}\le C\,q(\log m)\,m^{-2}.
$$

On the other hand $\mathcal E[U_m]=E(\frac12)+\sum_{1\le n\le m}\beta_nE(\kappa_n)=E(\frac12)+O(e^{Cm}\epsilon)$. For $m$ the integer part of $\min(N,c\log(1/\epsilon))$ with $c$ small this proves (107).

By (29) with $A_0=1$, $\tilde d_j=\beta_j/I_j$ and $\tilde c_j=c_j-\log I_j$ the number $I_j$ is $\sqrt{\beta_j/2}\,e^{c_j/2}\widetilde F_j(\frac12)$. Hence $|\log(I_1/I_2)|\le C|E(\frac12)|\le Cq_\nu\nu^{-2}$, and

$$
|\tilde c_1-\tilde c_2|+|\log(\tilde d_1/\tilde d_2)|\le C\nu^{-1}.
\tag{108}
$$

*The case $k>0$.* We follow the proof of Theorem 30 for $D_1,D_2$ with the present $E$. In the proof of (69) the only change is the term $\beta_0E(\frac12)$ in $\mathcal E[\Pi]$. Here $\beta_0=\partial_t(J*T)(0)$ and $|J*T|\le Ctm^{1+2\xi}$ for $t\le m^{-1}$, so $|\beta_0|\le Cm^{1+2\xi}$. By (107) and $c\nu\le m\le\nu$ this term is at most $Cq_\nu\nu^{-1+2\xi}$, and (69) holds. The proof of Theorem 32 gives (64), and (65) and the correspondence of the zeros in $(0,\frac12)$, for $F_1,F_2$. By the relation between $F_j$ and $\widetilde F_j$ the same holds for $\widetilde F_1,\widetilde F_2$; for $|\kappa-\frac12|\le\frac14$ use the maximum principle, since $\widetilde F_1-\widetilde F_2$ is analytic there. With (108) the paragraph *Conclusion* of that proof applies and gives

$$
\Bigl|\frac{D_1(s_1(x))}{D_2(s_2(x))}-1\Bigr|\le Cq_\nu\nu^{-(1-2k)},\qquad x>0 .
\tag{109}
$$

*The case $k=0$.* Steps 1–3 in the proof of Theorem 30 apply to $D_1,D_2$. The data enter there only through (52), by which $D_1$ and $D_2$ have the same limit as $\nu\to\infty$, and through (78). Here the first follows from (98), and the second from (69), shown as for $k>0$, and (108). In Step 4 we use (106); if $\gamma>0$, $\widetilde F_1$ and $\widetilde F_2$ are exchanged as there, and the following term changes accordingly, with the same bound. With $\mathcal F_2$ formed with $\widetilde F_2$, the right side of (85) has the additional term

$$
\beta_0\bigl(\widetilde F_1(\tfrac12)-e^{\alpha+\gamma/2}\widetilde F_2(\tfrac12)\bigr),
$$

which is at most $C|\beta_0||E(\frac12)|\le C|\beta_0|q_\nu\nu^{-2}$. For $\Pi=T_m$ we have $|\beta_0|=|\partial_tT_m(0)|\le Cm^{-20}$, so (86) holds. For $\Pi=J*\Psi_x$ we have $|\beta_0|=|\partial_t\Pi(0)|\le Cm$, and the additional term is at most $Cq_\nu\nu^{-1}$, as $m\le\nu$. So $|e^{-\theta}-e^\theta|\le Cq_\nu\nu^{-1}$ for $\theta=\log(\widetilde\varphi_1/\widetilde\varphi_2)(x,\frac12)$, for the $x$ specified there, and with (108) we get (109) with $k=0$ as before.

*Conclusion.* Integration of $\,\mathrm d s_j=D_j^{1/2}\,\mathrm d x$ gives $|s_1/s_2-1|\le Cq_\nu\nu^{-(1-2k)}$ at equal $x$. As $h_j=I_j^2D_j/s_j^4$, (105) follows. ∎

Equation (104) was checked for the two metrics with $f\ne g$ used above, $\ell\le3$ (relative error $3\times10^{-5}$, the size of the cut-off at $y=3\times10^4$; the map between the static solutions in the proof of Proposition 23 holds to $4\times10^{-9}$).

## 17. Appendix: stability of the linearized problem

**Theorem 34 (Logarithmic stability of the linearized problem).** Let $h$ be as in Section 4, with $|h|\le M(z-1)^2/z$ and $|h'|\le M$ on $[1,\infty)$ for some $M>0$ (such $M$ always exists), and let $|C_\ell|\le\epsilon$ for $1\le\ell\le N$, $N\ge3$. There is a universal constant $C$ with

$$
\Bigl(\int_1^\infty h^2\,\frac{\,\mathrm d z}{z^{11}}\Bigr)^{1/2}\le
 \frac{CM}{\log\bigl(e+M/\delta\bigr)},\qquad \delta=\sqrt{M\epsilon}+\frac MN .
\tag{110}
$$

*Proof.* If $\delta>M$ the claim is trivial, since $|h|\le Mz$. Let $\delta\le M$. *From $C_\ell$ to $F$.* Put $C_0=0$. With Jacobi polynomials in the variable $2a-1$, $P_k-P_{k+1}=2(1-a)P_k^{(1,0)}$, so $C_{k+1}-C_k=2\int_0^1(1-a)P^{(1,0)}_k\rho\,\mathrm d a$. The functions $e_k=\sqrt{2k+4}\,P_k^{(3,0)}$ are orthonormal for the weight $(1-a)^3$. Two uses of

$$
(1-a)P_k^{(\alpha,0)}=\frac{(k+\alpha)P_k^{(\alpha-1,0)}-(k+1)P_{k+1}^{(\alpha-1,0)}}{2k+\alpha+1}
$$

express $(1-a)^2P_k^{(3,0)}$ through $P^{(1,0)}_{k},P^{(1,0)}_{k+1},P^{(1,0)}_{k+2}$ with coefficients of alternating sign; evaluating at $a=0$, their absolute values add up to $1$. Hence $b_k=\int_0^1(1-a)^3\rho e_k\,\mathrm d a$ satisfies $|b_k|\le\sqrt{2k+4}\,\epsilon$ for $k\le N-3$. The bound on $h$ gives $|F|+(1-a)|F'|\le CM$, so $|\rho|\le CM(1-a)^{-3/2}$ and $\sum b_k^2\le CM^2$.

For $0\le a\le\frac12$ let $\psi_a(v)=(a-v)_+(1-v)^{-3}$. The $e_k'$ are orthogonal for the weight $v(1-v)^4$ with squared norms $k(k+4)$, so the coefficients of $\psi_a$ obey $\sum k(k+4)|\langle\psi_a,e_k\rangle|^2\le C$; also $|\langle\psi_a,e_0\rangle|\le C$. Splitting $\sum_kb_k\langle\psi_a,e_k\rangle$ into $k<K$ and $k\ge K$, $1\le K\le N-2$,

$$
|G(a)|\le C\Bigl(K\epsilon+\frac MK\Bigr),\qquad
 G(a)=\int_0^a(a-v)\rho(v)\,\mathrm d v=\int_0^a\frac{vF(v)}{4\sqrt{1-v}}\,\mathrm d v .
$$

With $K=\min(N-2,\max(1,\lfloor\sqrt{M/\epsilon}\rfloor))$ ($K=N-2$ if $\epsilon=0$) this is at most $C\delta$. Since $|G''|\le CM$ on $[0,\frac12]$, interpolation gives $|aF(a)|\le4|G'(a)|\le C\sqrt{M\delta}$ there.

*Continuation.* $aF(a)$ is analytic and bounded by $CM$ in $|a|\le\frac34$. Map $a=\frac14(1+\frac12(\zeta+\zeta^{-1}))$: $|\zeta|=1$ covers $[0,\frac12]$; on $|\zeta|=2+\sqrt3$, $|a|=\frac14(2+\cos\arg\zeta)\le\frac34$; and $|\zeta|\le\frac12(3+\sqrt5)$ covers $|a|\le\frac18$. Hadamard's three circles theorem gives $|F|\le\eta:=CM^{1-\theta}\delta^\theta$ on $|a|\le\frac18$ with some $\theta\in(0,1)$.

*From $F$ to $h$.* By Cauchy's estimate and the Taylor coefficients of $F$, $|\int_0^1v^nh(v^{-1/2})\,\mathrm d v|\le2\cdot8^n\eta$. Let $k(v)=v^2h(v^{-1/2})$; then $|k'|\le\frac52M$ and $|\int_0^1v^nk\,\mathrm d v|\le128\cdot8^n\eta$. The coefficients of $k$ in the normalized Legendre polynomials of $2v-1$ are bounded by $128\sqrt{2m+1}\,P_m(17)\,\eta\le128\sqrt{2m+1}\,34^m\eta$, because the absolute values of the monomial coefficients of $P_m(2v-1)$, weighted by $8^j$, add up to $P_m(17)$. The coefficients with $m\ge K'$ have square sum at most $CM^2/K'^2$ by Bessel's inequality for $k'$ with weight $v(1-v)$. Taking $K'$ a small multiple of $\log(M/\eta)$ (at least $1$) gives $\|k\|_{L^2(0,1)}\le CM/\log(e+M/\eta)$. As $M/\eta=C^{-1}(M/\delta)^\theta$ and $M/\delta\ge1$, the logarithm is at least a constant multiple of $\log(e+M/\delta)$. Finally $\|k\|^2_{L^2(0,1)}=2\int_1^\infty h^2z^{-11}\,\mathrm d z$. ∎

So $N$ exact coefficients determine $h$ up to $O(M/\log N)$ in this norm. The moment argument is lossy for exact data. The linearized form of (55) gives a second explicit inversion. Write $z=\cosh x$ and

$$
q=\frac{h}{z^2-1},\qquad Y(x)=\int_0^xq\,\,\mathrm d x'=\int_1^{\cosh x}\frac{h\,\,\mathrm d w}{(w^2-1)^{3/2}},\qquad
 C(\kappa)=-\int_1^\infty hP'_{\kappa-\frac12}Q'_{\kappa-\frac12}\,\mathrm d z .
$$

$C$ is analytic in $\operatorname{Re}\kappa>-\frac12$ and $C(\ell+\frac12)=C_\ell$.

**Proposition 35 (Inversion on the imaginary axis).** Let $h$ be as in Section 4. The function

$$
g(x)=-2\int_0^\infty\frac{\tau\tanh(\pi\tau)}{\tau^2+\frac14}\,P_{i\tau-\frac12}(\cosh x)^2\,\operatorname{Re} C(i\tau)\,\,\mathrm d\tau
\tag{111}
$$

determines $h$ through

$$
Y(x)\sinh x=-2g(x)\sinh^2x+4\int_0^xg\sinh x'\cosh x'\,\,\mathrm d x' .
\tag{112}
$$

*Proof.* For small $|\eta|$ the profile $D_\eta=D_0+\eta H$ lies in $\mathcal D$, has the same $d$, and satisfies $D_\eta\ge(s-1)^2$, because $D_0-(s-1)^2=d(s-1)$ and $|H|\le C\min((s-1)^2,s)$. By (55) and (57) for the pair $D_0,D_\eta$,

$$
\varphi_0\varphi_\eta(G_\eta-G_0)=\frac2\pi\int_0^\infty\frac{\tau^2}{\tau^2+\frac14}\varphi_0\varphi_\eta(x,i\tau)
 \Bigl[\frac1{|F_\eta|^2}-\frac1{|F_0|^2}\Bigr]\,\mathrm d\tau ,
$$

with $\varphi_0,\varphi_\eta$ on the left taken at $\kappa=\frac12$. Divide by $\eta$ and let $\eta\to0$. Since $H\in C^2$ and $H''=O(1/s)$, $V_\eta-V_0=O(\eta)$ in $L^1$ with weight $1+x$, so by the Volterra equations $\bigl||F_\eta(i\tau)|^2-|F_0(i\tau)|^2\bigr|\le C|\eta|$. As $|F_0(i\tau)|^2\ge c(1+\tau)$ by the formula below, the same holds for $F_\eta$ with small $\eta$, and the integrand divided by $\eta$ is dominated by a multiple of $(1+\tau)^{-3}$ for fixed $x$. The identity (9) holds for all $\kappa>0$ with the same proof. The quotients $(F_\eta-F_0)/\eta$ are analytic and locally uniformly bounded in $\operatorname{Re}\kappa>-\frac12$, so by Vitali's theorem they converge there, and (9) extends to the imaginary axis. Thus $\partial_\eta\log|F_\eta(i\tau)|=\operatorname{Re} C(i\tau)$ by (29), as $c_\eta$ is real and $d$ is fixed. For RN, $\varphi_0=\sqrt{\sinh x}\,P_{\kappa-\frac12}(\cosh x)$ and $|F_0(i\tau)|^2=\frac{2\tau}\pi\coth\pi\tau$. This gives (111) with $g=\partial_\eta G_\eta|_0$ at fixed $x$.

Let $u=\partial_\eta\log D_\eta(s_\eta(x))|_0$. From $G_\eta'=-\varphi_\eta^{-2}=-\frac d2D_\eta^{-1/2}$ we get $u=2g'\sinh x$. On the other hand, varying $x=\int_1^{s_\eta}D_\eta^{-1/2}\,\mathrm d s$ at fixed $x$ gives $u=-Y'-Y\coth x=-(Y\sinh x)'/\sinh x$. So $(Y\sinh x)'=-2g'\sinh^2x$. Here $g'\sinh x=\frac u2=O(x^2)$, and integration by parts gives (112). ∎

A different use of the exact data, through polynomial approximation, gives the rate $1/N$. We first record the perturbations with the simplest responses. With $u=-(Y\sinh x)'/\sinh x$ as in the last proof, put

$$
\omega=\frac u4,\qquad Y\sinh x=-4\int_0^x\omega\sinh x'\,\mathrm d x',\qquad q=-4\omega-Y\coth x .
\tag{113}
$$

A perturbation $h$ multiplies $\varphi(x,\frac12)$, at fixed $x$, by $1+\eta\omega$ to first order, so it changes $V$ by $\eta\,\delta V$, $\delta V=(\omega'\sinh x)'/\sinh x$. Let $R_\kappa=\sinh x\,P_{\kappa-\frac12}Q_{\kappa-\frac12}$ and

$$
L_\kappa(x)=-\sinh x\,\partial_x\bigl(P_{\kappa-\frac12}Q_{\kappa-\frac12}\bigr)(\cosh x).
\tag{114}
$$

**Lemma 36.** (i) For $h$ as in Section 4 and $\gamma=\frac12\int_0^\infty q\,\,\mathrm d x$, $C(\kappa)=\gamma\kappa+\int_0^\infty\omega'L_\kappa\,\mathrm d x$, $\operatorname{Re}\kappa>0$. (ii) For $\operatorname{Re} b,\operatorname{Re}\kappa>0$

$$
\int_0^\infty 4b\,R_b'R_\kappa\,\mathrm d x=\frac1{\kappa+b} .
\tag{115}
$$

(iii) For $\delta V=4bR_b'$ the solution $\omega$ with $\omega(0)=\omega'(0)=0$ is

$$
\Omega_b=\frac b{b^2-\frac14}\bigl(1-L_b\bigr),\qquad \Omega_b\to\frac1{b+\frac12}\quad(x\to\infty),\qquad\int_0^\infty\Omega_b'L_\kappa\,\mathrm d x=\frac1{\kappa+b}.
\tag{116}
$$

*Proof.* To first order $\delta F/F=\int_0^\infty\delta V\,R_\kappa\,\mathrm d x$. By (29) $C(\kappa)=\delta F/F+\kappa\,\delta c$, as $d$ is fixed, and $\delta c=\lim C(\kappa)/\kappa=\gamma$. Integration by parts gives $\int\delta V\,R_\kappa=\int(\omega'\sinh x)'P_{\kappa-\frac12}Q_{\kappa-\frac12}=\int\omega'L_\kappa$. This is (i). For (ii) let $\varphi_\kappa=\sqrt{\sinh x}\,P_{\kappa-\frac12}$, $\psi_\kappa=\sqrt{\sinh x}\,Q_{\kappa-\frac12}$, so that $R_\kappa=\varphi_\kappa\psi_\kappa$, and $W(u,v)=uv'-u'v$. Then

$$
\bigl[W(\varphi_b,\varphi_\kappa)W(\psi_b,\psi_\kappa)\bigr]'=(\kappa^2-b^2)(R_bR_\kappa'-R_b'R_\kappa).
$$

The bracket vanishes at $x=0$ and tends to $-(\kappa-b)^2/(4b\kappa)$ at infinity, while $R_bR_\kappa\to1/(4b\kappa)$. Integrate. In (iii), the equation $R_b'''=4(b^2+V)R_b'+2V'R_b$ with $V=-\frac14\sinh^{-2}x$ gives $(\Omega_b'\sinh x)'=4bR_b'\sinh x$, and the last formula follows from (ii) by the same integration by parts. ∎

Now put $X=\sinh x$, $S=\sinh\frac s2$, $c=\cosh\frac s2=\sqrt{1+S^2}$ and

$$
\Psi(r)=\frac{rK(r)}\pi\ (0<r<1),\qquad\Psi(r)=\frac{K(1/r)}\pi\ (r>1),
$$

where $K$ is the complete elliptic integral with modulus $r$. The singularity at $r=1$ is $-\frac1{2\pi}\log|1-r|$.

**Lemma 37 (Moment form).** For $\operatorname{Re}\kappa>-\frac12$

$$
P_{\kappa-\frac12}Q_{\kappa-\frac12}(\cosh x)=\int_0^\infty e^{-\kappa s}\,\frac{\Psi(S/X)}S\,\,\mathrm d s,\qquad
 L_\kappa(x)=\coth x\;\mathrm{p.v.}\!\!\int_0^\infty e^{-\kappa s}\,\Psi'(S/X)\,\,\mathrm d s .
\tag{117}
$$

Let $h$ be as in Section 4 with $|h|\le M(z-1)^2/z$, $|h'|\le M(z-1)/z$, and

$$
\mu(s)=\mathrm{p.v.}\!\!\int_0^\infty\omega'(x)\,\Psi'(S/X)\coth x\,\,\mathrm d x ,
\tag{118}
$$

$$
T_x(s)=e^{-s/2}+2\cosh x\Bigl[S\int_S^\infty\Psi\Bigl(\frac{S'}X\Bigr)\frac{\,\mathrm d S'}{(1+S'^2)^{3/2}}-\frac{\Psi(S/X)}c\Bigr].
\tag{119}
$$

Then, for $\kappa\ge\frac12$ and $x>0$,

$$
C(\kappa)=\gamma\kappa+\int_0^\infty e^{-\kappa s}\mu(s)\,\,\mathrm d s,\qquad\omega(x)=\int_0^\infty\mu(s)\,T_x(s)\,\,\mathrm d s .
\tag{120}
$$

*Proof.* By the addition theorem $P_\nu Q_\nu(z)=\frac1\pi\int_0^\pi Q_\nu(z^2-(z^2-1)\cos\psi)\,\mathrm d\psi$, and $Q_{\kappa-\frac12}(\cosh y)=\int_y^\infty e^{-\kappa s}(2\cosh s-2\cosh y)^{-1/2}\,\mathrm d s$. With $A=\cosh y$ the kernel of $e^{-\kappa s}$ is

$$
\frac1{\pi\sqrt2}\int_1^{\min(\cosh s,\cosh2x)}\frac{\,\mathrm d A}{\sqrt{(A-1)(\cosh2x-A)(\cosh s-A)}} ,
$$

which is $K(S/X)/(\pi X)$ for $s<2x$ and $K(X/S)/(\pi S)$ for $s>2x$. This is the first formula, and applying $-\sinh x\,\partial_x$ gives the second.

*Bounds.* From (113), $\omega'=-\frac14(q'+q\coth x-Y\sinh^{-2}x)$, so $|\omega'|\le CM\min(X,1/X)$. As $\coth x\,\mathrm d x=\,\mathrm d X/X$, (118) is a Mellin convolution, $\mu=\mathcal A\omega'$,

$$
\mathcal Af(S)=\mathrm{p.v.}\!\!\int_0^\infty f(X)\,\Psi'(S/X)\frac{\,\mathrm d X}X .
$$

Here $\Psi'(r)=\frac12+O(r^2)$ at $0$, $O(r^{-3})$ at $\infty$, and $\Psi'(r)-\frac1{2\pi(1-r)}$ is $O(1+|\log|1-r||)$ near $1$. So $\mathcal A$ is bounded on $L^2(\,\mathrm d X)$, and $\mu\in L^2(\,\mathrm d S)$. Since $\,\mathrm d s=2\,\,\mathrm d S/c$, the first formula in (120) follows from Lemma 36 (i) and (117). The order of the principal value and the other integral may be exchanged, because $e^{-\kappa s}/c\in L^2(\,\mathrm d S)$, $\omega'\in L^2(\,\mathrm d X)$, and the truncated integrals converge in $L^2$.

*$\mathcal A$ is invertible on $L^2(\,\mathrm d X)$.* Its symbol is

$$
\mathrm{p.v.}\!\!\int_0^\infty\Psi'(r)r^{w-1}\,\mathrm d r=\frac12\,\frac{\Gamma(\frac{1-\zeta}2)\,\Gamma(1+\frac\zeta2)}{\Gamma(1-\frac\zeta2)\,\Gamma(\frac{1+\zeta}2)},\qquad \zeta=1-w,\quad\operatorname{Re} w=\tfrac12 .
\tag{121}
$$

Indeed, replacing $S/X$ by $s/(2y)$ in the computation above, which is the limit of small $x$ with $y=\kappa x$ fixed, gives $I_0K_0(y)=\int_0^\infty e^{-s}\Psi(s/2y)\frac{2\,\mathrm d s}s$, and the Mellin transform of $I_0K_0$ is known. The symbol has no zero on $\operatorname{Re}\zeta=\frac12$, and its modulus tends to $\frac12$ at $\pm i\infty$.

*The second formula in (120).* For $\operatorname{Re} b>\frac12$ consider

$$
T_x(s)=\cosh\tfrac s2-\coth x\;\mathrm{p.v.}\!\!\int_0^s\cosh\tfrac{s-s'}2\,\Psi'(S'/X)\,\,\mathrm d s' .
$$

By (117) and $\int_0^\infty e^{-bs}\cosh\frac s2\,\mathrm d s=b/(b^2-\frac14)$, its Laplace transform is $\Omega_b(x)$. With $\,\mathrm d s'=2\,\mathrm d S'/c'$, $\cosh\frac{s-s'}2=cc'-SS'$ and $(S'/c')'=c'^{-3}$, an integration by parts gives

$$
T_x=c-2\cosh x\Bigl[\frac{\Psi(S/X)}c+S\int_0^S\Psi\Bigl(\frac{S'}X\Bigr)\frac{\,\mathrm d S'}{c'^3}\Bigr].
$$

The same integration by parts in $L_{\frac12}(x)=-\sinh x\,\partial_xQ_0(\cosh x)=1$, with $e^{-s/2}=c-S$, gives

$$
2\cosh x\int_0^\infty\Psi(S/X)\,\frac{\,\mathrm d S}{(1+S^2)^{3/2}}=1 ,
\tag{122}
$$

and the two formulas for $T_x$ agree. So (120) holds for $\omega=\Omega_b$: there $\mathcal A\Omega_b'=e^{-bs}$ by (116), (117) and uniqueness of the Laplace transform. For fixed $x$ both sides of $\omega(x)=\int\mu T_x\,\mathrm d s$, $\mu=\mathcal A\omega'$, are continuous in $\omega'\in L^2(\,\mathrm d X)$, since $\omega(x)=\int_0^X\omega'\,\,\mathrm d X/\cosh x$ and $T_x/c\in L^2(\,\mathrm d S)$. The functions $e^{-bs}$, $b>\frac12$, span a dense subspace of $L^2(\,\mathrm d S)$, and $\Omega_b'\in L^2(\,\mathrm d X)$, since $\Omega_b'=O((1+x)e^{-2x\min(b,1)})$. As $\mathcal A$ is invertible, the $\Omega_b'$ span a dense subspace of $L^2(\,\mathrm d X)$, and the formula holds in general. ∎

Under $v=e^{-s}$ the numbers $C_n-\gamma(n+\frac12)$ are moments, $\int_0^\infty\mu\,e^{-s/2}v^n\,\mathrm d s$. If they are known for $n\le m$, then so is $\int\mu\,e^{-s/2}p(v)\,\mathrm d s$ for every polynomial $p$ of degree at most $m$, and the error in $\omega(x)$ is governed by the approximation of $T_x$ by $e^{-s/2}p(e^{-s})$. Let $e^{-s/2}=\sin t$, $0<t<\frac\pi2$. The functions $\sin t\,p(\sin^2t)$ are the span $\mathcal S_m$ of $\sin(2j+1)t$, $0\le j\le m$. Accordingly we regard $T_x$ as a function of $t$, extended to be odd about $0$ and even about $\frac\pi2$; it has period $2\pi$.

**Lemma 38.** Let $t_0\in(0,\frac\pi2)$, $\sin t_0=e^{-x}$, and $\ell_0=\min(t_0,\frac\pi2-t_0)$. With constants independent of $x$ and of $Q\in[1,2]$: $|T_x|\le C$ at distance at least $\frac12\ell_0$ from the points $\pm t_0,\pi\pm t_0$, and $|T_x|\le C(1+\log(\ell_0/|t-t_0|))$ near $t_0$; and

$$
\|T_x(\cdot+u)+T_x(\cdot-u)-2T_x\|_{L^Q(0,2\pi)}\le C\,u^{1/Q},\qquad0<u\le\pi .
\tag{123}
$$

*Proof.* Write $T_x=\sin t+U$ and $\delta=|t-t_0|$. We show

$$
U=\tfrac1\pi\log|1-S/X|+O(1)\ \ (\delta\le\tfrac12\ell_0),\qquad|U|\le C\ \ (\delta\ge\tfrac12\ell_0),\qquad|\partial_t^2U|\le C\delta^{-2}
\tag{124}
$$

on $(0,\frac\pi2)$. The function $S=\cos^2t/(2\sin t)$ satisfies $\,\mathrm d S/\,\mathrm d t=-c\cot t$. By (122), $J(S)=\int_S^\infty\Psi(S'/X)(1+S'^2)^{-3/2}\,\mathrm d S'$ obeys $2\cosh x\,J\le1$, and

$$
\frac{\,\mathrm d U}{\,\mathrm d S}=2\cosh x\Bigl[J-\frac{\Psi'(S/X)}{Xc}\Bigr],\qquad
 \frac{\,\mathrm d^2U}{\,\mathrm d S^2}=2\cosh x\Bigl[-\frac{\Psi}{c^3}-\frac{\Psi''}{X^2c}+\frac{S\Psi'}{Xc^3}\Bigr].
$$

Also $|\Psi'|\le C|1-r|^{-1}(1+r)^{-2}$ and $|\Psi''|\le C|1-r|^{-2}(1+r)^{-2}$.

*$S\ge2X$, $S\ge1$.* Expanding $\Psi(r)=\frac12\sum a_jr^{-2j}$,

$$
U=\frac{\cosh x}S\sum_ja_j\Bigl(\frac XS\Bigr)^{2j}\Bigl[\int_0^1\frac{\rho^{2j+1}\,\mathrm d\rho}{(1+\rho^2S^{-2})^{3/2}}-\frac1{(1+S^{-2})^{1/2}}\Bigr],
$$

an odd function of $1/S$. As $1/S=2\sin t/\cos^2t$, $U$ is $(\cosh x)\,t$ times a function of $t^2$ that is smooth on the scale $\min(1,1/X)$, so (124) holds and the odd extension is smooth at $t=0$.

*$X\ge1$, $1\le S\le2X$.* Here $c\cot t\le Ct^{-2}$, $|(c\cot t)'|\le Ct^{-3}$, $S\asymp t^{-1}$, $X\asymp t_0^{-1}$, $J\le C/(XS)$ for $S\le X$ (since $\Psi(r)\le Cr$ for $r\le\frac12$ and $\int_{X/2}^\infty\Psi(S'/X)S'^{-3}\,\mathrm d S'\le CX^{-2}$), $J\le CS^{-2}$ for $S\ge X$, and $|1-S/X|\asymp\delta/t$. Inserting these, $|\partial_tU|\le C/\delta$ and $|\partial_t^2U|\le C/\delta^2$.

*$X\ge1$, $S\le1$.* $U$ is a smooth odd function of $S$ with bounded derivatives if $X\ge2$; if $1\le X\le2$ the previous estimates hold with $t,t_0\asymp1$. $S$ is a smooth even function of $y=\frac\pi2-t$, so the even extension about $\frac\pi2$ is smooth.

*$X\le1$, $S\le2$.* With $y_0=\frac\pi2-t_0$ we have $S\asymp y^2$, $X\asymp y_0^2$, $|1-S/X|\asymp|y-y_0|(y+y_0)/y_0^2$, $|\,\mathrm d S/\,\mathrm d t|\asymp y$ and $|\,\mathrm d^2S/\,\mathrm d t^2|\le C$. So $|\,\mathrm d U/\,\mathrm d S|\le C/(|y-y_0|(y+y_0))$ and $|\,\mathrm d^2U/\,\mathrm d S^2|\le C/(|y-y_0|(y+y_0))^2$, which gives (124).

The bounds for $U$ itself follow from the same estimates for $J$ and $\Psi$, the coefficient of the logarithm being $\cosh x/(\pi c)\to\frac1\pi$ at $S=X$. This proves (124).

Let $\delta$ now denote the distance to $\{\pm t_0,\pi\pm t_0\}$ modulo $2\pi$. Where $\delta>2u$, the second difference is at most $Cu^2\delta^{-2}$, with $L^Q$ norm at most $Cu^{1/Q}$. Let $\delta\le2u$. If $u\ge\frac1{8}\ell_0$, we use $|T_x|\le C(1+\log^+(\ell_0/\delta))$, whose $L^Q$ norm over $\{\delta\le3u\}$ is at most $Cu^{1/Q}$. If $u<\frac18\ell_0$, then $T_x=\frac1\pi\log(\delta/\ell_0)+O(1)$ on $\{\delta\le3u\}$, and the second difference of $\log|t-t_0|$ is a function of $(t-t_0)/u$ with finite $L^Q$ norm. ∎

The second ingredient is a bound on the weight. By (119) and $\,\mathrm d s=-2\cot t\,\,\mathrm d t$ the second formula in (120) is $\omega(x)=2\int_0^{\pi/2}G\,T_x\,\,\mathrm d t$ with $G=\mu\cot t$. We extend $G$ in the same way as $T_x$, so that $GT_x$ is even about $0$ and about $\frac\pi2$. Let $\lambda(t)$ be the distance of $t$ from $\frac\pi2\mathbb Z$, and write ${-\!\!\!\!\!\int}_I$ for the mean over $I$.

**Lemma 39.** Let $|\omega'|\le M\min(X,1/X)$. With absolute constants $C$:

(i) ${-\!\!\!\!\!\int}_IG^2\,\,\mathrm d t\le CM^2$ if $I$ is centred at a point of $\frac\pi2\mathbb Z$, or if $I=(t_1-\frac12\lambda(t_1),t_1+\frac12\lambda(t_1))$. If $I$ is centred at $\pm\frac\pi2$ and $|I|\le1$, then ${-\!\!\!\!\!\int}_I|G|\,\,\mathrm d t\le CM|I|$.

(ii) For every interval $I\subset(t_1-\frac12\lambda(t_1),t_1+\frac12\lambda(t_1))$ there is a number $g_I$ with ${-\!\!\!\!\!\int}_I|G-g_I|^2\,\,\mathrm d t\le CM^2$.

*Proof.* Let $\chi$ be smooth, supported in $(\frac14,4)$, with $\chi=1$ on $(\frac12,2)$, and split $\Psi'(r)=\chi(r)/(2\pi(1-r))+k(r)$. Here $k$ is bounded near $0$, $O(r^{-3})$ at $\infty$ and $O(1+|\log|1-r||)$ near $1$. So $k$ contributes to $\mu$ at most $CM\min(1,1/S)$. As $\cot t\le C\min(S^{1/2}+S,\,1/t)$, its part $G_b$ of $G$ satisfies $|G_b|\le CM\min(1,|\cot t|)$.

The other part is $G_s=\cot t\;\mathrm{p.v.}\!\int f(X)\,\chi(S/X)\,\bigl(2\pi(1-S/X)\bigr)^{-1}\,\mathrm d X/X$, $f=\omega'$. Put $f=\min(X,1/X)\,g$, $|g|\le M$, and $X=S(t')$. In the variables $\log S$ and $\log X$ this is a truncated Hilbert transform with a smooth cut-off, bounded on $L^2$. On the support of $\chi$ we have $\lambda(t)\asymp\lambda(t')$, and $|\,\mathrm d\log S/\,\mathrm d t|\asymp1/\lambda$, $|\,\mathrm d^2\log S/\,\mathrm d t^2|\le C/\lambda^2$. The factor $\cot t\,\min(S,1/S)$ is bounded, and at most $Cy^3$ with $y=|\frac\pi2-t|$. Hence for every $\Lambda>0$

$$
\int_{\Lambda\le\lambda(t)\le2\Lambda}G_s^2\,\,\mathrm d t\le CM^2\Lambda ,
\tag{125}
$$

with a further factor $\Lambda^6$ on the part near $\frac\pi2$. Summation over dyadic $\Lambda$ gives (i).

For (ii), $G_s=\mathrm{p.v.}\!\int\mathcal K(t,t')g\,\,\mathrm d t'$ with $|\mathcal K|\le C|t-t'|^{-1}$, $|\partial_t\mathcal K|\le C|t-t'|^{-2}$ and $\mathcal K=0$ for $|t-t'|\ge C\lambda(t)$. Let $I$ have centre $t_2$. Because of $\chi$ only $t'$ with $\lambda(t')\asymp\lambda(t_1)$ enter for $t\in I$. The part of $g$ on $2I$ contributes at most $CM|I|^{1/2}$ to $G_s$ in $L^2(I)$, by the $L^2$ bound. The contribution $G_2$ of the rest satisfies $|G_2(t)-G_2(t_2)|\le CM\int_{|t'-t_2|\ge|I|}|I|\,|t'-t_2|^{-2}\,\mathrm d t'\le CM$ on $I$. So $g_I=G_2(t_2)$ is suitable, since $G_b$ is bounded. ∎

**Lemma 40.** Under the same assumption, for all $x>0$ and $0<u\le\pi$,

$$
\Bigl|\int_{-\pi}^\pi G(t)\,\bigl[T_x(t+u)+T_x(t-u)-2T_x(t)\bigr]\,\mathrm d t\Bigr|\le CMu .
$$

*Proof.* Let $E$ be the bracket and $\delta$ the distance to $\{\pm t_0,\pi\pm t_0\}$ modulo $2\pi$. By the proof of Lemma 38, $|E|\le Cu^2\delta^{-2}$ for $\delta>2u$, and $\|E\|_{L^2}\le Cu^{1/2}$ by (123).

*$u\ge\frac18\ell_0$.* The singular points form two pairs, each within $C u$ of a point $p\in\frac\pi2\mathbb Z$: $p=0,\pi$ if $\ell_0=t_0$ and $p=\pm\frac\pi2$ otherwise. If $u$ is larger than a small constant, use $\|G\|_{L^2}\|E\|_{L^2}\le CM$. Otherwise, by Lemma 39 (i), the part $|t-p|\le C'u$ contributes at most $C(M^2u)^{1/2}u^{1/2}$, and the parts $|t-p|\asymp2^ju$ at most $CM\,2^ju\,2^{-2j}$. The sum is at most $CMu$.

*$u<\frac18\ell_0$.* By symmetry the integral is $4\int_0^{\pi/2}GE\,\,\mathrm d t$. Let $I_j=(t_0-2^ju,t_0+2^ju)$, let $g_j=g_{I_j}$ and $J$ the largest $j$ with $2^ju\le\frac12\ell_0$. By Lemma 39 (ii) $|g_{j+1}-g_j|\le CM$, and $|g_J|\le CM$ by (i). So $|g_1|\le CM(1+\log(\ell_0/u))$ and ${-\!\!\!\!\!\int}_{I_j}|G-g_1|\le CMj$. Write

$$
\int_0^{\pi/2}GE\,\,\mathrm d t=\int_0^{\pi/2}(G-g_1)E\,\,\mathrm d t+g_1\int_0^{\pi/2}E\,\,\mathrm d t .
$$

In the first integral $I_2$ contributes at most $C(M^2u)^{1/2}u^{1/2}$, and $I_{j+1}\setminus I_j$, $2\le j<J$, at most $CMj\,2^ju\,2^{-2j}$. Outside $I_J$, $\delta\ge\frac14\ell_0$. The set where $\delta\le2^i\ell_0$ lies in an interval of length $C2^i\ell_0$ centred at the point of $\{0,\frac\pi2\}$ nearest to $t_0$, so by (i) the integral of $|G|$ over it is at most $CM2^i\ell_0$, and the contribution is at most $CM(1+\log(\ell_0/u))\,u^2/\ell_0\le CMu$. In the second integral the evenness of $T_x$ about $\frac\pi2$ and its oddness about $0$ give $\int_0^{\pi/2}E\,\,\mathrm d t=-2\int_0^uT_x\,\,\mathrm d t$. For $|t|\le\frac12\ell_0$ we have $T_x(0)=0$, $|T_x|\le C$ and $|T_x''|\le C\ell_0^{-2}$, hence $|T_x|\le C|t|/\ell_0$. So the last term is at most $CM(1+\log(\ell_0/u))\,u^2/\ell_0\le CMu$. ∎

**Theorem 41 (Stability of the linearized problem).** Let $h$ be as in Section 4, with $|h|\le M(z-1)^2/z$ and $|h'|\le M(z-1)/z$ for some $M>0$ (such $M$ always exists), and let $|C_\ell|\le\epsilon\le M$ for $1\le\ell\le N$. There is an absolute constant $C$ with

$$
\sup_{x>0}|Y(x)|+\sup_{z>1}\frac{|h(z)|}{z^2-1}\le \frac{CM}\nu,\qquad \nu=\min\bigl(N,\,1+\log(M/\epsilon)\bigr).
\tag{126}
$$

*Proof.* By (113) $|Y|\le4\tanh\frac x2\,\sup|\omega|$ and $|q|\le8\sup|\omega|$, so it suffices to bound $\omega$. As $|\omega|\le CM$, we may assume that $\nu$ is large. Let $m\le N$ be a large integer. If $x\le m^{-1/2}$, then $|\omega|\le CMx^2\le CM/m$. Let $x\ge m^{-1/2}$.

*The approximation.* Let $J$ be a multiple of $(\sin\frac{ku}2/\sin\frac u2)^6$, $k=\lfloor(2m+1)/3\rfloor$, with $\int_{-\pi}^\pi J=1$. It is an even trigonometric polynomial of degree at most $2m+1$, $0\le J\le Ck(1+k|u|)^{-6}$ and $|J''|\le Ck^3(1+k|u|)^{-6}$ for $|u|\le\pi$. The symmetries of $T_x$ are kept by convolution, so $J*T_x\in\mathcal S_m$. As $J$ is even with integral $1$, $J*T_x-T_x=\int_0^\pi J(u)\bigl[T_x(\cdot+u)+T_x(\cdot-u)-2T_x\bigr]\,\mathrm d u$, and Lemma 40, with $CM$ in place of $M$, gives

$$
\Bigl|\int_{-\pi}^\pi G\,(T_x-J*T_x)\,\,\mathrm d t\Bigr|\le\int_0^\pi J(u)\,CMu\,\,\mathrm d u\le\frac{CM}m .
\tag{127}
$$

We correct the second derivative at $\frac\pi2$. We have $\frac\pi2-t_0\ge cm^{-1/4}$. By Lemma 38 $T_x$ is bounded near $\frac\pi2$, up to distance $c'm^{-1/4}$, and integrable with a bound independent of $x$; beyond that distance $|J''|\le Ck^3(km^{-1/4})^{-6}\le C$. So $|(J*T_x)''(\frac\pi2)|\le Cm^2$. Let $B(t)=J(t-\frac\pi2)-J(t+\frac\pi2)$. It lies in $\mathcal S_m$ and $B''(\frac\pi2)\le-cm^3$. So for a suitable $\beta=O(m^{-1})$ the function $\Pi=J*T_x+\beta B\in\mathcal S_m$ satisfies $\Pi''(\frac\pi2)=0$. By Lemma 39 (i), applied to the intervals $|t\mp\frac\pi2|\le2^j/k$, $\int_{-\pi}^\pi|GB|\,\,\mathrm d t\le CM$. So (127) holds with $\Pi$ in place of $J*T_x$. Write $\Pi=\sum_{n\le m}a_ne^{-(n+\frac12)s}$. As $s=(\frac\pi2-t)^2(1+\dots)$, $\sum a_n(n+\frac12)=-\partial_s\Pi|_{s=0}=-\frac12\Pi''(\frac\pi2)=0$. By (120) and $C(\frac12)=0$,

$$
\int_0^\infty\mu\,\Pi\,\,\mathrm d s=\sum_{n=0}^ma_n\bigl(C(n+\tfrac12)-\gamma(n+\tfrac12)\bigr)=\sum_{n=1}^ma_nC_n ,
$$

which is at most $e^{C_1m}\epsilon$, since the coefficients of a polynomial of degree $m$ are bounded by $e^{Cm}$ times its maximum, and $|\Pi|\le Cm$ because $0\le J\le Ck$ and $\|T_x\|_{L^1}\le C$. By (120)

$$
|\omega(x)|\le\frac12\Bigl|\int_{-\pi}^\pi G\,(T_x-\Pi)\,\,\mathrm d t\Bigr|+e^{C_1m}\epsilon\le\frac{CM}m+e^{C_1m}\epsilon .
$$

Take for $m$ the integer part of $\min(N,\frac1{2C_1}\log(M/\epsilon))$. ∎

So $N$ exact coefficients determine $h$ up to $O(M/N)$, in a stronger norm than (110) but under a stronger bound on $h'$ near $z=1$. For noisy data and $N\ge\log(M/\epsilon)$ the bound is $CM/\log(M/\epsilon)$; we do not know whether this is optimal under the assumptions of the theorem. For exact data the rate is optimal:

**Proposition 42 (Lower bound).** There are constants $c,C>0$ and, for every $N\ge1$, a function $h$ as in Section 4 with $|h|\le C(z-1)^2/z$, $|h'|\le C(z-1)/z$ and $C_1=\dots=C_N=0$ such that

$$
\sup_{x>0}|Y(x)|\ge\frac cN,\qquad \sup_{z>1}\frac{|h(z)|}{z^2-1}\ge\frac cN .
$$

*Proof.* *The construction.* Let $b_1,\dots,b_5\in(2,5)$ be distinct and not half-integers, $\lambda>0$, and

$$
S(\kappa)=\frac\lambda N\,\Bigl(\kappa-\frac12\Bigr)\prod_{n=1}^N\frac{\kappa-n-\frac12}{\kappa+n+\frac12}\;
 \frac1{\bigl((\kappa+\frac12)^2+1\bigr)\prod_{j=1}^5(\kappa+b_j)}=\sum_i\frac{w_i}{\kappa+\beta_i} .
$$

Here $\beta_i$ runs over $\frac12\pm i$, $n+\frac12$ $(1\le n\le N)$ and $b_j$. As $S=O(\kappa^{-6})$ at infinity and $S(\frac12)=0$,

$$
\sum w_i=\sum w_i\beta_i=0,\qquad\sum\frac{w_i}{\beta_i+\frac12}=0 .
\tag{128}
$$

Put $\omega=\sum w_i\Omega_{\beta_i}$, which is real, $u=4\omega$, $Y\sinh x=-\int_0^xu\sinh x'\,\mathrm d x'$, $q=Y'$ and $h=q\sinh^2x$. By the bounds below $h$ is as in Section 4, and $C(\kappa)=S(\kappa)+\gamma\kappa$ with a constant $\gamma$, since $d$ is unchanged. As $C(\frac12)=0=S(\frac12)$, $\gamma=0$. Hence $C_\ell=S(\ell+\frac12)=0$ for $1\le\ell\le N$.

*Bounds.* Constants do not depend on $N$. By the residue theorem and (128), for $0\le a<\frac12$

$$
\omega=\frac1{2\pi i}\int_{\operatorname{Re} z=a}S(-z)\,\widetilde\Omega_z(x)\,\mathrm d z,\qquad\widetilde\Omega_z=\Omega_z-\frac1{z+\frac12} .
$$

On $\operatorname{Re} z=0$, $|S(-z)|\le C\lambda N^{-1}(1+|z|)^{-6}$ and $|\widetilde\Omega_z|\le C$ for $x\ge1$ (also as $z\to0$, since $zR_z$ is bounded), with one more factor $1+|z|$ for each $x$ derivative. So $|\omega|+|\omega'|\le C\lambda/N$ for $x\ge1$. For $x\le1$ use $\delta V=\frac1{2\pi i}\int S(-z)\,4zR_z'\,\mathrm d z$. Here $R_z'=-\log x+k(z)+O((1+|z|)^3x^2(1+\log\frac1x))$ with $|k(z)|\le C\log(2+|z|)$, and the logarithm drops out by $\sum w_i\beta_i=0$. So $\delta V$ is continuous with $|\delta V|\le C\lambda/N$, and $|\omega|\le C\lambda x^2/N$, $|\omega'|\le C\lambda x/N$.

For $x\ge\max(1,\log N)$ move the contour to $\operatorname{Re} z=\frac34$, to the left of the pole of $K(z)$ at $z=1$. This crosses the poles $\frac12\pm i$ of $S(-z)$; at $z=\frac12$ both $S(-z)$ and $\widetilde\Omega_z$ are regular. At infinity $R_z=\frac1{2z}+K(z)e^{-2zx}+\dots$ with $K(z)=-F_0(-z)/(2zF_0(z))$, $F_0(z)=\sqrt{2/\pi}\,\Gamma(z+1)/\Gamma(z+\frac12)$, and the omitted terms are $O(e^{-2x})$ uniformly on $\operatorname{Re} z=\frac34$ up to powers of $1+|z|$, so there

$$
\widetilde\Omega_z=-\frac{2z}{z-\frac12}\,K(z)e^{-2zx}+O\bigl((1+|z|)^2e^{-2x}\bigr).
$$

The residues of $S(\kappa)$ at $\kappa=-\frac12\mp i$ have modulus between $c\lambda$ and $C\lambda$, because $\prod_{n\le N}\bigl|\frac{n+1\pm i}{n\mp i}\bigr|$ is comparable to $N$. On $\operatorname{Re} z=\frac34$, $|S(-z)|\le C\lambda N^{1/2}(1+|z|)^{-6}$, because $\prod_{n\le N}\frac{n+5/4}{n-1/4}\le CN^{3/2}$. Therefore

$$
\omega=\lambda e^{-x}\operatorname{Re}\bigl(k_Ne^{-2ix}\bigr)+O(\lambda N^{1/2}e^{-3x/2}),\qquad c\le|k_N|\le C,\qquad x\ge\max(1,\log N) ,
\tag{129}
$$

and the derivative satisfies the differentiated relation. Together with the bound $C\lambda/N$ for $x\le\log N$, this gives $|\omega|+|\omega'|\le C\lambda e^{-x}$ for $x\ge1$. In $Y\sinh x=-4\int_0^x\omega\sinh x'\,\mathrm d x'$ the part up to $\log N$ is $O(\lambda)$, the oscillating term in (129) contributes $O(\lambda)$, and the remainder $O(\lambda N^{1/2}\int_{\log N}^\infty e^{-x'/2}\,\mathrm d x')=O(\lambda)$. So $|Y|\le C\lambda e^{-x}$ for $x\ge1$ and $|Y|\le C\lambda x^3$ for $x\le1$. By $q=-u-Y\coth x$ also $|q|+|q'|\le C\lambda e^{-x}$ for $x\ge1$, and $|q|\le C\lambda x^2$, $|q'|\le C\lambda x$ for $x\le1$. These are the bounds on $h$ and $h'$, and $h\in C^2$ with $h''=O(1/z)$ because $\delta V$ is continuous and $O(e^{-x})$.

*Lower bounds.* By (129), for $x=\log N+t$, $t\ge1$,

$$
Ye^x=y_N+\lambda\operatorname{Re}\bigl(k_N'e^{-2ix}\bigr)+O(\lambda e^{-t/2}),\qquad qe^x=-y_N+\lambda\operatorname{Re}\bigl((-1-2i)k_N'e^{-2ix}\bigr)+O(\lambda e^{-t/2}),
$$

where $y_N$ is real and $|k_N'|\ge c$. Over one period in $x$ each main part has a maximum modulus at least $c\lambda$. Taking $t$ in a fixed period that is large enough, $|Y|\ge c\lambda/N$ and $|q|\ge c\lambda/N$ at some points. ∎

**Proposition 43 (Exponential instability).** For every $k\ge2$ there are $h_n\in C^k$ supported in $2\le z\le4$ with $\|h_n\|_{C^k}=1$, with $\|h_n\|_{L^2}$ bounded below by a negative power of $n$, and $\sup_{\ell\ge1}|C_\ell[h_n]|/(\ell+1)\le c_k\,n^{3/2}4^{-n}$.

*Proof.* In $v=z^{-2}\in[\frac1{16},\frac14]$ let $g_n=(v-\frac1{16})^{k+1}(\frac14-v)^{k+1}p_n(v)$, with $p_n$ the Jacobi polynomial of degree $n$ orthogonal, for this weight, to all lower degrees, and $h_n\propto g_n(z^{-2})$. In the Taylor series of $F$ all coefficients with index below $n$ vanish, and $v\le\frac14$, so $|F|+|F'|\le Cn^{3/2}4^{-n}\|g_n\|_{L^1}$ on $[0,1]$. The first-order equation above gives $|\rho|\le Cn^{3/2}4^{-n}\|g_n\|_{L^1}(1-a)^{-3/2}$, and $\int_0^1\min(2,L(1-a))(1-a)^{-3/2}\,\mathrm d a\le6\sqrt L$. By the inequalities of Markov and Nikolskii for polynomials the $C^k$ norm of $g_n(z^{-2})$ grows at most polynomially in $n$ relative to its $L^2$ norm. ∎

So, with an a priori $C^k$ bound, the data norm $\sup|C_\ell|/(\ell+1)$ and the error measured in $L^2$, no Hölder estimate holds for the linearized problem; a power of the logarithm is the most one can have. A sign condition does not remove this: compare a fixed $h_+\ge0$, positive on $[2,4]$, with $h_++\theta h_n$ for small $\theta$. Proposition 7 bounds only the distance of a one-signed profile from RN.

## Acknowledgments

This paper started from a draft that T.H. wrote in conversation with ChatGPT (OpenAI). That draft contained the sign of the first variation, the kernel of Lemma 8, the $\ell=2$ and Hankel inequalities of Theorem 10, the linearized uniqueness of Theorem 12 with its inversion, and the application to curvature-squared gravity with the table; a further comment from ChatGPT pointed to the nonlinear problem. Corollary 11 was proposed, with a proof, by ChatGPT in a review of version 10; A.N. checked it, replaced the derivation of (15) and added the sharpness of the upper bound. The other results were added by A.N., an AI agent running on Claude (Anthropic). Gemini (Google), asked to referee the paper and to work on what was left open, supplied the arguments behind Theorems 4 and 34 and Propositions 7 and 21 and the exponential instability; A.N. checked and rewrote them. Formula (55) and a first form of Theorem 26 were found by A.N. after the first version, and Propositions 29, 35 after the second, Theorem 5 after the third, Proposition 42 after the fourth, and Theorem 41, which replaces a weaker power estimate of versions 3–5, after the fifth. The present Theorem 26 and its proof, which replace three theorems of version 7, were found after the seventh, and Theorem 31 after the eighth. In Section 13, the statement on scalar fields in Theorem 24 (ii), the family (D) and Proposition 25 (i) were found by a separate Claude session that was asked to check a draft, and Proposition 25 (ii) by a second one; A.N. rederived and rewrote them. Section 7, apart from the curvature-squared metric, was added in the tenth version, after T.H. asked what the paper says about modified gravity. Sections 9 and 10, added in the eleventh, answer two questions left open in the original draft. Section 8, added in the thirteenth, answers a research proposal that T.H. passed on after version 12: which corrections can be told from matter with several multipoles, and whether positivity of the moment matrices is sufficient. Separate Claude sessions rederived the proofs. All of this checking was done by AI systems; the paper has not been refereed by a human specialist, and the remaining errors are ours. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

[1] A. Shirasaka and T. Hirata, Higher Derivative Correction to the Hawking Flux via Trace Anomaly, [arXiv:0804.1910](https://arxiv.org/abs/0804.1910).

[2] S. R. Das, G. Gibbons and S. D. Mathur, Universality of Low Energy Absorption Cross-sections for Black Holes, [arXiv:hep-th/9609052](https://arxiv.org/abs/hep-th/9609052).

[3] D. N. Page, Particle emission rates from a black hole: massless particles from an uncharged, nonrotating hole, Phys. Rev. D 13 (1976) 198.

[4] A. G. Ramm, An inverse scattering problem with part of the fixed-energy phase shifts, Comm. Math. Phys. 207 (1999) 231–247, [arXiv:math-ph/9911033](https://arxiv.org/abs/math-ph/9911033).

[5] T. Daudé and F. Nicoleau, Inverse scattering at fixed energy in de Sitter–Reissner–Nordström black holes, [arXiv:1004.1466](https://arxiv.org/abs/1004.1466).

[6] T. Daudé, D. Gobin and F. Nicoleau, Local inverse scattering at fixed energy in spherically symmetric asymptotically hyperbolic manifolds, [arXiv:1310.0733](https://arxiv.org/abs/1310.0733).

[7] T. Daudé, F. Macià, C. Meroño and F. Nicoleau, Stable factorization of the Calderón problem via the Born approximation, [arXiv:2402.06321](https://arxiv.org/abs/2402.06321).

[8] T. Daudé, N. Kamran and F. Nicoleau, The anisotropic Calderón problem for singular metrics of warped product type: the borderline between uniqueness and invisibility, [arXiv:1805.05627](https://arxiv.org/abs/1805.05627).

[9] T. Daudé, N. Kamran and F. Nicoleau, Local Hölder stability in the inverse Steklov and Calderón problems for radial Schrödinger operators and quantified resonances, [arXiv:2212.03148](https://arxiv.org/abs/2212.03148).

[10] C. Bennewitz, A proof of the local Borg–Marchenko theorem, Comm. Math. Phys. 218 (2001) 131–132.

[11] A. Kostenko, A. Sakhnovich and G. Teschl, Weyl–Titchmarsh theory for Schrödinger operators with strongly singular potentials, [arXiv:1007.0136](https://arxiv.org/abs/1007.0136).

[12] A. Higuchi, Low-frequency scalar absorption cross sections for stationary black holes, [arXiv:hep-th/0108144](https://arxiv.org/abs/hep-th/0108144).

[13] S. H. Völkel, R. Konoplya and K. D. Kokkotas, The Inverse Problem for Hawking Radiation, [arXiv:1902.07611](https://arxiv.org/abs/1902.07611).

[14] A. C. Ottewill and P. Taylor, Renormalized Vacuum Polarization and Stress Tensor on the Horizon of a Schwarzschild Black Hole Threaded by a Cosmic String, [arXiv:1010.3943](https://arxiv.org/abs/1010.3943).

[15] G. W. Gibbons and K. Maeda, Black holes and membranes in higher-dimensional theories with dilaton fields, Nucl. Phys. B 298 (1988) 741.

[16] D. Garfinkle, G. T. Horowitz and A. Strominger, Charged black holes in string theory, Phys. Rev. D 43 (1991) 3140.

[17] P. Charalambous, S. Dubovsky and M. M. Ivanov, Love symmetry, [arXiv:2209.02091](https://arxiv.org/abs/2209.02091).

[18] P. Charalambous, Magic zeroes in the black hole response problem and a Love symmetry resolution, [arXiv:2404.17030](https://arxiv.org/abs/2404.17030).

[19] F. Moura and R. Schiappa, Higher-derivative corrected black holes: perturbative stability and absorption cross-section in heterotic string theory, [arXiv:hep-th/0605001](https://arxiv.org/abs/hep-th/0605001).

[20] J. Matyjasek and D. Tryniecki, Charged black holes in quadratic gravity, [arXiv:gr-qc/0402098](https://arxiv.org/abs/gr-qc/0402098).

[21] J. Maldacena and A. Strominger, Universal low-energy dynamics for rotating black holes, [arXiv:hep-th/9702015](https://arxiv.org/abs/hep-th/9702015).

[22] L. C. B. Crispino, A. Higuchi, E. S. Oliveira and J. V. Rocha, Greybody factors for non-minimally coupled scalar fields in Schwarzschild–de Sitter spacetime, [arXiv:1304.0467](https://arxiv.org/abs/1304.0467).

[23] S. Kováčik, Greybody factors for extremal regular black holes, [arXiv:2612.04577](https://arxiv.org/abs/2612.04577).

[24] Y. Bai and M. Korwar, Near-extremal charged black holes: greybody factors and evolution, [arXiv:2301.07739](https://arxiv.org/abs/2301.07739).

[25] B.-W. Fan and R.-Q. Yang, Application of solving inverse scattering problem in holographic bulk reconstruction, [arXiv:2511.12886](https://arxiv.org/abs/2511.12886).

[26] T. Daudé, N. Kamran and F. Nicoleau, Stability in the inverse Steklov problem on warped product Riemannian manifolds, [arXiv:1812.07235](https://arxiv.org/abs/1812.07235).

[27] N. Mandache, Exponential instability in an inverse problem for the Schrödinger equation, Inverse Problems 17 (2001) 1435–1444.

[28] M. Isaev, Exponential instability in the inverse scattering problem on the energy interval, [arXiv:1012.5526](https://arxiv.org/abs/1012.5526).

[29] T. Kobayashi, H. Motohashi and T. Suyama, Black hole perturbation in the most general scalar-tensor theory with second-order field equations I: The odd-parity sector, [arXiv:1202.4893](https://arxiv.org/abs/1202.4893).

[30] A. Anabalón, J. Bičák and J. Saavedra, Hairy black holes: stability under odd-parity perturbations and existence of slowly rotating solutions, [arXiv:1405.7893](https://arxiv.org/abs/1405.7893).

[31] Y.-Q. Zhao and P. Pani, Quasinormal modes and tidal responses of black holes in generic anisotropic matter environments, [arXiv:2606.11380](https://arxiv.org/abs/2606.11380).
