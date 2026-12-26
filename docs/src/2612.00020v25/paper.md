## 1. Setting and results

The two-dimensional thermal flux $\kappa^2/(48\pi)$ in the anomaly calculation of Shirasaka and Hirata [4] depends on the black hole only through its surface gravity. In four dimensions the zero-frequency absorption cross section of a neutral, minimally coupled massless scalar equals the horizon area [5]. We ask what the higher partial waves add at low frequency: what they say about the matter around the hole, and whether they can tell a correction of general relativity from matter.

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

For Schwarzschild ($d=1$, $A_\ell=\binom{2\ell}\ell$) this is the known low-frequency formula [6]. The case $\ell=0$ gives the area. The remaining limits give $A_\ell$.

The $A_\ell$ with $\ell$ in any set $\mathcal L\subset\{1,2,\dots\}$ with $\sum_{\mathcal L}1/\ell=\infty$ determine $D$ in the class $\mathcal D$, including $d$ [1, Theorem 2]. Finitely many do not (Proposition 6). Here we ask what the values say.

**Theorem 2 (Exact comparison).** Let $D_1,D_2\in\mathcal D$, $\ell\ge1$. Let $\phi_{1}$ be the regular solution for $D_1$ and $\chi_{2}$ the solution for $D_2$ with $\chi_{2}\sim s^{-\ell-1}$. Then

$$
(2\ell+1)\bigl(A_\ell[D_1]-A_\ell[D_2]\bigr)
 =\int_1^\infty(D_1-D_2)\,\phi_1'\,\chi_2'\,\mathrm d s ,
\tag{4}
$$

with $\phi_1'>0>\chi_2'$. Hence $D_1\ge D_2$, $D_1\ne D_2$, implies $A_\ell[D_1]<A_\ell[D_2]$ for every $\ell\ge1$.

**Corollary 3 (Einstein gravity).** Let the metric satisfy the hypotheses of Proposition 1 and $D\in\mathcal D$. If it solves Einstein's equations with radial and tangential pressures $p_r,p_t$ (units $G=c=1$, lengths in units of $R$), then

$$
D''(s)=2+16\pi y^2(p_r+p_t).
\tag{5}
$$

If $p_r+p_t\ge0$ outside the horizon, every limit (3) is at least its value for $D_0=(s-1)(s-1+d)$, which for $d\le1$ is the RN profile of the same $R$ and $T_H$. For a single $\ell\ge1$ equality forces $p_r+p_t\equiv0$. The numbers $R$ and $(A_\ell)_{\ell\in\mathcal L}$, $\sum_{\mathcal L}1/\ell=\infty$, determine $y^2(p_r+p_t)$ as a function of $s$.

The last statement rests on the uniqueness theorem of [1], which has not been refereed; the rest of the corollary does not. If in addition the energy density $e$ satisfies $e\ge0$ at the horizon and $e+p_r\ge0$ outside, then $d=W(1)(1-8\pi e(1))\le1$, because $W'/W=4\pi y(e+p_r)/g\ge0$ in the variable $y$ and $W(\infty)=1$; so the comparison hole exists. For $d>1$ the comparison of the $A_\ell$ still holds, but $D_0$ has $Q^2=R^2(1-d)<0$.

**Near RN.** Let $C_\ell$ be the first variation of $\log A_\ell$ when $D_0$ is changed with $R$ and $T_H$ fixed. If the change of $D$ has one sign, the ratios $C_\ell/C_1$, $\ell\ge2$, lie between two sharp bounds (Theorem 7), and if $p_r+p_t$ has one sign, the upper bound becomes $\ell$ (Corollary 8). Theorem 13 gives the exact range of $(C_1,\dots,C_N)$ in both cases. In Section 7 we compute the ratios for corrections of general relativity, where the coupling cancels, and in Section 8 we decide which of the corrections can be imitated, to first order in the coupling, by a source with $p_r+p_t$ of one sign: scalar–Gauss–Bonnet gravity and the charged curvature-squared metric of [4] for all $\ell$ together, a cubic curvature term for $\ell\le5$ but not for $\ell\le6$ (Proposition 14), and a quartic term not even for $\ell\le2$.

**Low temperature.** Proposition 1 takes $\omega\to0$ at fixed $T_H$. If $T_H\to0$ as well, then, uniformly in a class of metrics with fixed bounds, $\Gamma_\ell$ is asymptotically the right side of (3), times $\omega^{2\ell+2}$, times one explicit function of $\omega/T_H$. In Einstein gravity the exponent in this function depends on the matter only through $R^2(p_r+p_t)$ at the horizon (Theorem 15).

**Plan.** Sections 2 and 3 prove Proposition 1 and Theorem 2. Sections 4–6 treat a small deviation from RN. Section 7 applies the results to black holes with scalar hair or higher-curvature corrections, and Section 8 to the question of what finitely many multipoles can decide. Section 9 treats nearly extremal black holes.

**Relation to the companion paper.** Versions 1 to 23 of this paper had grown to contain two subjects. Whether the absorption of scalar, electromagnetic and axial gravitational waves determines the metric, and for the first two how precisely, is now the subject of [1], with all proofs. Only the part on matter and on corrections of general relativity remains here. No statement of version 23 is withdrawn, and the only new one is the paragraph on finite deformations at the end of Section 8, added in version 25. Section 10 lists where each result is now. Apart from the last statement of Corollary 3, and the first-order effect of scalar hair in $\omega$ in Section 7, and from statements quoted from it, no result or proof here depends on [1].

**Relation to earlier work.** Low-frequency absorption by rotating holes is treated in [7]. Völkel, Konoplya and Kokkotas [8] use the frequency dependence of the transmission. Static scalar responses of corrected black holes are usually expressed by Love numbers, the coefficients of the decaying part of the static solution; they are computed for the cubic correction in [12]. The $A_\ell$ belong to the growing part. Low-frequency absorption with curvature-squared string corrections is studied in [14] for Callan–Myers–Perry holes in general dimension and $\ell=0$. Work on inverse problems with complex angular momentum is discussed in [1]. Daudé, Macià, Meroño and Nicoleau [3] describe the full sequence of zero-energy responses of a radial conductivity in a ball by Hausdorff moments of an integrable function, and note that this characterization is only partial. Theorem 13 is a statement to first order, for finitely many responses and one-signed perturbations, in the presence of a horizon. We have not found Theorem 2, Corollary 3, the bounds of Theorem 7, Proposition 10 in this generality or the ratios of Section 7 in the literature we searched.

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

The bracket tends to $(2\ell+1)A_\ell[D_1]$ at infinity and to $(2\ell+1)A_\ell[D_2]$ at the horizon. The integral converges absolutely: near $s=1$, $D_1-D_2=O(s-1)$ and $\chi_2'=O((s-1)^{-1})$; at infinity the integrand is $O(s\log s\cdot s^{\ell-1}s^{-\ell-2})$. This proves Theorem 2.

For the corollary, write the metric as $\frac{D}{y^2}dt^2-R^2\frac{y^2}{D}ds^2-R^2y^2d\Omega^2$. Direct computation of the Einstein tensor gives $G^r{}_r+G^\theta{}_\theta=(D''-2)/(2y^2)$ in the sign convention where these are $8\pi p_r$, $8\pi p_t$ (signature $-{+}{+}{+}$); the derivatives of $y(s)$ cancel. This is (5). If $D''\ge2$, two integrations from $s=1$ give $D\ge D_0$, and Theorem 2 applies. Equality for one $\ell\ge1$ forces $D=D_0$. The last statement is [1, Theorem 2]. ∎

**Proposition 4 (One dipole number controls a one-signed deviation).** If $D_1\in\mathcal D$ and $D_1\ge D_0=(s-1)(s-1+d)$, then

$$
\int_1^\infty\frac{D_1-D_0}{D_1\,(s-1+d)(2s-2+d)}\,\mathrm d s\le\frac38\bigl(A_1[D_0]-A_1[D_1]\bigr).
$$

*Proof.* For $\ell=1$, $D_1\phi_1'=2\int_1^s\phi_1\ge2(s-1)$. With $z=1+2(s-1)/d$ the decaying RN solution is $\chi=12d^{-2}Q_1(z)$, and $Q_1=\sum_{k\ge0}z^{-2k-2}/(2k+3)$ gives $-Q_1'\ge\frac23\sum_kz^{-2k-3}=\frac{2}{3z(z^2-1)}=\frac{d^2}{6zD_0}$. Hence $-\chi'\ge4/(dzD_0)$ with $dz=2s-2+d$. Insert both bounds in (4). ∎

Under the hypotheses of Corollary 3 a dipole amplitude close to the RN value therefore forces $D$ to be close to $D_0$ in this weighted sense.

## 4. The linearized problem: a common kernel

Fix an RN profile $D_0=(s-1)(s-1+d)$ and $D=D_0+\eta H$ with $H(1)=H'(1)=0$ (area and temperature matched), $H\in C^2$, $H=O(s)$, $H'=O(1)$, $H''=O(1/s)$. Put

$$
z=1+2(s-1)/d,\qquad h(z)=-4H(s(z))/d^2,\qquad L=\ell(\ell+1).
$$

The regular RN solution is $P_\ell(z)$ and the decaying one is proportional to the Legendre function $Q_\ell(z)$, $Q_0=\frac12\log\frac{z+1}{z-1}$, with $(z^2-1)(P_\ell Q_\ell'-P_\ell'Q_\ell)=-1$. Dividing (4) by $\eta$ and letting $\eta\to0$ gives, with $\chi_\ell\sim s^{-\ell-1}$ the decaying solution for $D_0$,

$$
C_\ell:=\partial_\eta\log A_\ell\big|_0=-\int_1^\infty hP_\ell'Q_\ell'\,\mathrm d z .
\tag{6}
$$

(The regular solution converges with its derivative locally uniformly, and $|H\phi_\ell'\chi_\ell'|$ is dominated by a multiple of $s^{-2}$ uniformly in small $\eta$.)

The key to the linear inverse problem is to remove the coincident singularity before integrating the angular Green function. The underlying expansion is related to Heine's identity and the Legendre addition theorem (see also [9]).

**Lemma 5.** For $0<a<1$ define

$$
\begin{align}
K(z,a)&=\frac{(2-a)z^2-a(2a-1)}
 {8(1-a)^{3/2}(z^2-a)^{5/2}},&
 \rho(a)&=\int_1^\infty h(z)K(z,a)\,\mathrm d z .\tag{7}
\end{align}
$$

The signed measure $\,\mathrm d\mu=(1-a)\rho(a)\,\mathrm d a$ has finite total variation, and

$$
C_\ell=\int_0^1 [1-P_\ell(2a-1)]\rho(a)\,\mathrm d a .
\tag{8}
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

The subtraction in (8) is essential. The integral of $\rho$ alone need not exist.

**Proposition 6 (Finite data).** For every $N$ and every RN profile $D_0$ with $0<d\le1$ there is a nonconstant curve in $\mathcal D$ through $D_0$, with fixed $R$ and $T_H$, along which $A_1,\dots,A_N$ are constant.

*Proof.* On $D_0+\sum_{i=1}^{N+1}\theta_iH_i$, $H_i\in C_c^\infty(1,\infty)$, the $A_\ell$ are smooth in $\theta$ near $0$, with derivative given by (6). In terms of $z$ the functions $P_\ell'Q_\ell'$ are linearly independent, because the coefficient of $\log\frac{z+1}{z-1}$ in $P_\ell'Q_\ell'$ is $\frac12(P_\ell')^2$, of degree $2\ell-2$. So $H_1,\dots,H_N$ can be chosen to give an invertible derivative; take any $H_{N+1}$ linearly independent of them. The implicit function theorem gives the curve. ∎

## 5. Sharp bounds between multipoles

**Theorem 7.** Let $h\ge0$ be nonzero. For every $\ell\ge2$,

$$
\frac{3\ell(\ell+1)}{2(2\ell+1)}<\frac{C_\ell}{C_1}<\frac{\ell(\ell+1)}2 ,
\tag{9}
$$

and neither constant can be improved. For $\ell=2$ the bounds are $9/5$ and $3$. Moreover

$$
9C_1C_3-9C_1^2+15C_1C_2-10C_2^2\ge0 .
\tag{10}
$$

*Proof.* Let $M_\ell=-P_\ell'Q_\ell'>0$, $p=z^2-1$, $\varrho=M_\ell/M_1$. By (6) it suffices to show that $\varrho$ decreases strictly from $L/2$ at $z=1$ to $\varrho_\infty=3L/(2(2\ell+1))$ at $z=\infty$; concentrating $h$ near either end then gives sharpness. The end values follow from $P_\ell'(1)=L/2$, $Q_\ell'\sim-1/(2(z-1))$, and $P_\ell Q_\ell\sim z^{-1}/(2\ell+1)$ with $P_\ell'/P_\ell\sim\ell/z$, $Q_\ell'/Q_\ell\sim-(\ell+1)/z$. Also $\varrho<L/2$ for $z>1$, by (8) applied pointwise and $0\le1-P_\ell(t)\le\frac L2(1-t)$.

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

For (10) let $m_j=\int_0^1a^j\,\mathrm d\mu$. Expanding (8) gives $C_1=2m_0$, $C_2=6m_1$, $C_3=2m_0-10m_1+20m_2$, and (10) is $360(m_0m_2-m_1^2)\ge0$. ∎

**Corollary 8 (Convex perturbations).** Let $h\ne0$ and let $h''$ have one sign. For every $\ell\ge2$,

$$
\frac{3\ell(\ell+1)}{2(2\ell+1)}<\frac{C_\ell}{C_1}<\ell ,
\tag{11}
$$

and neither constant can be improved.

*Proof.* Changing the sign of $h$ does not change the ratio, so let $h''\ge0$. Since $h(1)=h'(1)=0$, $h\ge0$ and the lower bound is (9). For the upper bound we first show

$$
\int_1^\infty(z-1)M_\ell(z)\,\mathrm d z=\frac\ell2 .
\tag{12}
$$

By the pointwise form of (8), $M_\ell(z)=\int_0^1[1-P_\ell(2a-1)]K(z,a)\,\mathrm d a$ with a nonnegative integrand. The identity

$$
\frac{(z-1)[(2-a)z^2-a(2a-1)]}{(z^2-a)^{5/2}}=\frac{\,\mathrm d}{\,\mathrm d z}\,\frac{z^3-(2-a)z^2+(1-2a)z+a}{(z^2-a)^{3/2}}
$$

gives $\int_1^\infty(z-1)K\,\mathrm d z=\frac18(1-a)^{-3/2}$. For $\operatorname{Re} x>-1$, $\int_0^1(1-a)^xP_\ell(2a-1)\,\mathrm d a=(-x)_\ell/(x+1)_{\ell+1}$, so by analytic continuation to $x=-\frac32$

$$
\int_0^1\frac{1-P_\ell(2a-1)}{(1-a)^{3/2}}\,\mathrm d a=-2-\frac{(3/2)_\ell}{(-1/2)_{\ell+1}}=-2+2(2\ell+1)=4\ell ,
$$

which proves (12). Now $w=h/(z-1)$ is nondecreasing and bounded, and it is not constant because $w\to0$ at $z=1$. The function $\varrho=M_\ell/M_1$ is strictly decreasing. Chebyshev's integral inequality for the finite measure $(z-1)M_1\,\mathrm d z$ gives

$$
\frac{C_\ell}{C_1}=\frac{\int w\varrho\,(z-1)M_1\,\mathrm d z}{\int w\,(z-1)M_1\,\mathrm d z}
 <\frac{\int(z-1)M_\ell\,\mathrm d z}{\int(z-1)M_1\,\mathrm d z}=\ell .
$$

For sharpness take smooth approximations of $h=(z-u)_+$. As $u\to1$ the ratio tends to $\ell$ by (12), and as $u\to\infty$ to $\varrho_\infty$. ∎

By (5), $H''=16\pi\,\partial_\eta[y^2(p_r+p_t)]_{\eta=0}$ in Einstein gravity. So a source whose $p_r+p_t$ has one sign to first order satisfies (11), relative to the RN profile of the same $R$ and $T_H$; for $\ell=2$ this is $\frac95<C_2/C_1<2$. A ratio in $[2,3)$ is compatible with a one-signed $H$ but not with a one-signed $p_r+p_t$.

More generally, for $h\ge0$ the matrices $(m_{i+j})_{i,j=0}^N$ and $(m_{i+j}-m_{i+j+1})_{i,j=0}^N$ are positive semidefinite; for $h\le0$ this holds after all signs are changed. A set of measured $C_\ell$ that, with the sign chosen so that $C_1>0$, violates any of these inequalities or (9) excludes a one-signed $H$, and hence, by (5), also excludes to first order a source $p_r+p_t$ of one sign, relative to the RN profile of the same $R$ and $T_H$.

## 6. Explicit inversion of the linearized problem

The uniqueness theorem of [1] does not by itself imply that the linearized map is injective. It is, and the inversion is explicit.

**Theorem 9 (Linearized uniqueness).** The map $H\mapsto(C_\ell)_{\ell\ge1}$ is injective, without a sign restriction.

*Proof.* The polynomials $[1-P_\ell(2a-1)]/(1-a)$ have degree $\ell-1$ with nonzero leading coefficient. Therefore (8) determines every moment of $\mu$. Polynomials are dense in $C[0,1]$, so these moments determine the finite signed measure and hence $\rho$ almost everywhere.

Define the analytic function for $|a|<1$

$$
F(a)=\int_1^\infty h(z)(z^2-a)^{-3/2}\,\mathrm d z .
$$

On compact subdisks the integrand and all fixed-order derivatives are dominated by a constant times $|h(z)|z^{-3}$. Equation (7) gives

$$
2a(1-a)F'(a)+(2-a)F(a)=8(1-a)^{3/2}\rho(a).
\tag{13}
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

Theorem 2 and the uniqueness theorem of [1] use the metric and the minimally coupled test scalar, but no field equation. They therefore hold for the black holes of any theory of gravity that satisfy the stated regularity and decay. Only Corollary 3 uses Einstein's equations; in another theory $(D''-2)/(16\pi y^2)$ is the $p_r+p_t$ of an effective source, and $D$ alone does not tell a correction of the field equations from matter. The shape of the response, that is the ratios $C_\ell/C_1$, can still differ from one correction to another. We first describe the holes that look exactly like RN, and then the corrections that do not.

**Scalar hair that the leading amplitudes do not see.**

**Proposition 10.** Let the metric satisfy the hypotheses of Proposition 1 and solve Einstein's equations with static radial scalars $\varphi^i$ and radial electric and magnetic fields $F^a$ of Lagrangian

$$
-\tfrac12G_{ij}(\varphi)\,\partial\varphi^i\!\cdot\partial\varphi^j-\tfrac14Z_{ab}(\varphi)F^a\!\cdot F^b-\tfrac14\Theta_{ab}(\varphi)F^a\!\cdot\tilde F^b ,
$$

without a potential, $G$ and $Z$ positive definite. Then $D=(s-1)(s-1+d)$ with $d\le1$, and for every $\ell$ the limit (3) is that of the RN hole of the same $R$ and $T_H$.

*Proof.* A radial scalar gradient gives $p_r=-p_t=\frac12G_{ij}\partial_r\varphi^i\partial^r\varphi^j$, a radial electric or magnetic field gives $p_r=-p_t$, and the $\Theta$ term has no stress. So $p_r+p_t=0$, and (5) gives $D''=2$. Also $e\ge0$ and $e+p_r\ge0$, so $d\le1$ by the remark after Corollary 3. ∎

For the dilaton holes of [10, 11] with coupling $a$, in the usual coordinate $\rho$ with horizons $\rho_\pm$,

$$
f=\Bigl(1-\frac{\rho_+}\rho\Bigr)\Bigl(1-\frac{\rho_-}\rho\Bigr)^{1-2\gamma},\qquad
 R^2y^2=\rho^2\Bigl(1-\frac{\rho_-}\rho\Bigr)^{2\gamma},\qquad \gamma=\frac{a^2}{1+a^2},
$$

and $R^2D=(\rho-\rho_+)(\rho-\rho_-)$ for every $a$. This is the metric in the Einstein frame, and the test scalar is minimally coupled to it.

The hair appears at the next order in $\omega$. In Proposition 10 $W'/W=4\pi y(e+p_r)/g\ge0$ and $W(\infty)=1$, so $y-s$ tends to $\alpha=\int_1^\infty(1-W)\,\mathrm d y\ge0$, with $\alpha>0$ unless the scalars are constant. When $y=s+\alpha+\beta s^{-1}+O(s^{-2})$, [1, Theorem 4] (not refereed), with RN ($y=s$) as the second metric, gives $\Gamma_\ell/\Gamma_{\ell,\mathrm{RN}}=1+2\pi\alpha\,\omega R+o(\omega)$ for every $\ell$: the hole with hair absorbs more. For the dilaton holes $s=1+(\rho-\rho_+)/R$ and

$$
\alpha=\frac{1-\gamma m}{(1-m)^{\gamma}}-1>0,\qquad m=\frac{\rho_-}{\rho_+},\quad 0<\gamma<1 .
$$

The equation $D''=2$ has another meaning. Charalambous, Dubovsky and Ivanov [12] ask when the static scalar equation of a spherical black hole $f_t,f_r$ has an $SL(2,\mathbb R)$ symmetry in their near zone, for a minimally coupled scalar, which forces the static Love numbers to vanish. With $\Delta_t=r^2f_t$, $\Delta_r=r^2f_r$ their condition is $\frac{\Delta_r}{\Delta_t}\Delta_t''+\frac12\Delta_t'(\Delta_r/\Delta_t)'=2$ (primes for $\,\mathrm d/\,\mathrm d r$). In the variable $s$ this is $D''(s)=2$; that $\Delta_t$ is then a quadratic polynomial in such a variable, and that the STU black holes of supergravity satisfy the condition, is noted in [13, Sections 5.8 and 7.10, eqs. (5.8.13), (7.10.27)]. So in Einstein gravity the symmetry is present exactly when $p_r+p_t=0$, and it is then present for all the holes of Proposition 10.

**Corrections of the Schwarzschild metric.** Terms quadratic in the Ricci tensor do not change a vacuum metric to first order, and the Gauss–Bonnet term is a total derivative. Terms linear in the Ricci tensor, which start at cubic order, can be removed by a field redefinition, but this changes the metric to which the test scalar couples; we set them to zero. (The term $\lambda\mathcal RR_{abcd}R^{abcd}$ alone gives, to first order, the metric $(1-\lambda K)g_{\rm Schw}$, where $K$ is the value of $R_{abcd}R^{abcd}$ for the Schwarzschild metric $g_{\rm Schw}$. For a scalar coupled to it, $C_2/C_1=1.9136$.) We take the actions $\int\!\sqrt{-g}\,(\mathcal R+\mathcal L)$ (signature $-{+}{+}{+}$, $\mathcal R$ the Ricci scalar) with

$$
\mathcal L_3=\lambda_3R_{ab}{}^{cd}R_{cd}{}^{ef}R_{ef}{}^{ab},\qquad
 \mathcal L_4=\lambda_4(R_{abcd}R^{abcd})^2,\qquad
 \mathcal L_{\rm sGB}=-\tfrac12(\partial\varphi)^2+\alpha\,\varphi\,\mathcal G ,
$$

$\mathcal G$ the Gauss–Bonnet density. Here $\varphi$ is a field of the theory, not the test scalar. Parity-odd partners, such as $(R_{abcd}\tilde R^{abcd})^2$ or a coupling $\varphi R_{abcd}\tilde R^{abcd}$, do not change a static spherical metric at this order, because $R_{abcd}\tilde R^{abcd}$ vanishes on it. Write the metric with $f=N^2g$ and insert it in the action. To first order the equations for $g=1-1/y+g_1$, $N=1+N_1$ are

$$
2(yg_1)'=\frac{\delta(y^2N\mathcal L)}{\delta N},\qquad 2yN_1'=-\frac{\delta(y^2N\mathcal L)}{\delta g},
$$

with the right sides evaluated on the Schwarzschild metric, $g_1(1)=0$ and $N_1(\infty)=0$; for $\mathcal L_{\rm sGB}$ one inserts the regular solution $\varphi=O(\alpha)$. For $\mathcal L_3$ this reproduces the metric of [12, eq. (3.13)]. In units $R=1$, with $D=(s-1)(s-1+d)+H$ at the corrected temperature, we find

$$
\begin{align}
H_3&=\frac{2\lambda_3(s-1)^2}{5s^5}(22s^4+23s^3+24s^2+25s+26),\notag\\
H_{\rm sGB}&=\frac{4\alpha^2(s-1)^3}{15s^5}(27s^3+34s^2+21s+8),\tag{14}\\
H_4&=\frac{12\lambda_4(s-1)^2}{s^8}(2s^7+s^6-s^4-2s^3-3s^2-4s-5),\notag
\end{align}
$$

with $d-1=-3\lambda_3,\,-\alpha^2/15,\,-8\lambda_4$. The responses follow from (6) at $d=1$. In general units $\lambda_3,\lambda_4,\alpha^2$ are divided by $R^4,R^6,R^4$.

| correction | $C_1$ | $C_2$ | $C_3$ | $C_2/C_1$ | $C_3/C_1$ | $C_4/C_1$ |
|---:|---:|---:|---:|---:|---:|---:|
| $\mathcal L_3$, per $\lambda_3$ | $-6.9600$ | $-13.2800$ | $-19.3555$ | 1.9080 | 2.7810 | 3.6378 |
| $\mathcal L_{\rm sGB}$, per $\alpha^2$ | $-2.7467$ | $-5.0554$ | $-7.2639$ | 1.8405 | 2.6446 | 3.4358 |
| $\mathcal L_4$, per $\lambda_4$ | $-7.2122$ | $-12.4873$ | $-17.4122$ | 1.7314 | 2.4143 | 3.0866 |
| lower bound, one-signed $H$ | --- | --- | --- | 1.8000 | 2.5714 | 3.3333 |
| upper bound, one-signed $H$ | --- | --- | --- | 3 | 6 | 10 |

The bounds are those of Theorem 7. The coupling and its sign cancel in the ratios. For $\mathcal L_3$ and $\mathcal L_{\rm sGB}$, $H$ has one sign: scalar–Gauss–Bonnet gravity always increases the absorption relative to the RN profile of the same $R$ and $T_H$, in all $\ell\ge1$, and $\mathcal L_3$ does so if $\lambda_3>0$. For $\mathcal L_4$ the ratios lie below the bounds of Theorem 7. The reason is that $H_4$ changes sign: it is negative near the horizon and positive far away (for $\lambda_4>0$). So here the ratio $C_2/C_1$, for known $R$ and $T_H$ but unknown coupling, excludes to first order every source in Einstein gravity whose $p_r+p_t$ has one sign.

**The curvature-squared metric with charge.** With charge the Ricci terms matter. Take the action $\mathcal R+a\mathcal R^2+bR_{ab}R^{ab}+cR_{abcd}R^{abcd}$ with a Maxwell field and its metric in [4, eqs. (4.3)–(4.7)], with $\lambda=b+4c$, keeping only terms linear in $\lambda$. In areal radius,

$$
\begin{aligned}
f&=1-\frac{2M}{r}+\frac{Q^2}{r^2}+\lambda
 \left(-\frac{2Q^2}{r^4}+\frac{2MQ^2}{r^5}-\frac{2Q^4}{5r^6}\right),\\
 g&=f(1-2\lambda Q^2/r^4).
\end{aligned}
$$

Set $x=Q^2/R^2$, $\epsilon=\lambda Q^2/R^4$ and impose $f(R)=0$. Then $2M/R=1+x+\epsilon(-1+3x/5)$ and $4\pi RT_H=(1-x)(1+\epsilon)$, consistent with [15]. The matched RN parameter is $\bar x=x-\epsilon(1-x)$. In particular the reference charge is generally different. The coordinate and coefficient of Section 1 give

$$
\begin{align}
s&=y+\tfrac{\epsilon}{3}(1-y^{-3})+O(\epsilon^2),\notag\\
D&=(s-1)(s-\bar x)+\epsilon H(s)+O(\epsilon^2),\notag\\
H(s)&=-\frac{2(s-1)^3}{15s^4}
 \left[(5-3x)s^2+(5-4x)s-3x\right].\tag{15}
\end{align}
$$

Here $H''=-8(s-1)(s-x)/s^6<0$ for $s>1$, so $H<0$: the correction acts like a source with $p_r+p_t$ of one sign. The cubic zero exceeds the double zero required by matching. The common shift of the reference RN family cancels in the first variation of the ratio, so the kernel is evaluated at $x$. To first order in $\epsilon>0$ every fixed $\ell\ge1$ has a reduced threshold coefficient relative to the matched RN hole. No statement about the sign of the total luminosity follows.

For the dipole, inserting $Q_1=zQ_0-1$ in (6) gives

$$
C_1=\frac25-\frac8{15}\int_0^1\frac{(1-t)^2}{1-xt}\,\mathrm d t .
$$

One can obtain this form by using $Q_1'=-\tfrac12\int_{-1}^1 v(z-v)^{-2}\,\mathrm d v$ or by integrating the logarithmic term by parts. The integral increases from $1/3$ to $1/2$, giving $2/15<C_1<2/9$ for $0<x<1$. The endpoint values are limits of the nonextremal response. At $Q=0$ the physical perturbation itself vanishes. The table lists $C_1,\dots,C_4$ and $C_2/C_1$ for three values of $x$; the row $0^+$ is the limit $x\to0$. They are the first-order responses to $H$ in (15) at fixed $\bar x$, so the comparison with the matched RN hole is a statement to first order in $\epsilon$.

| $x$ | $C_1$ | $C_2$ | $C_3$ | $C_4$ | $C_2/C_1$ |
|---:|---:|---:|---:|---:|---:|
| $0^+$ | .222222 | .407678 | .585206 | .759990 | 1.83455 |
| .5 | .193976 | .352924 | .505437 | .655803 | 1.81942 |
| .9 | .152702 | .275349 | .393496 | .510153 | 1.80318 |

Values from (8) using 420-point Gauss–Legendre quadrature in each of $1-1/z$ and $\sqrt{1-a}$. Integrating the linearized radial equation independently to $s-1=10^6$ agrees within $1.4\times10^{-6}$ in the twelve $C_\ell$ entries. This comparison tests the static calculation only.

Compared with the uncharged corrections, $C_2/C_1$ now depends on the charge but not on the coupling, and it approaches the lower bound $9/5$ as $x\to1$, because the weight of $h$ then moves to large $z$. The coefficient $a$ does not enter at this order. These statements refer to a test scalar that is minimally coupled to the metric in which the action is written; a field redefinition that removes the Ricci terms would change that coupling.

## 8. What finitely many multipoles can decide

The inequalities of Theorem 7 and Corollary 8 are necessary conditions for a one-signed $h$ or $h''$. We now give the conditions that are also sufficient, for any finite set $C_1,\dots,C_N$, and use them to decide which corrections of the last section can be imitated by matter. Admissible $h$ are those of Section 4: $h\in C^2$, $h(1)=h'(1)=0$, $h=O(z)$, $h'=O(1)$, $h''=O(1/z)$. Put

$$
M_\ell=-P_\ell'Q_\ell',\quad \Phi_\ell(u)=\int_u^\infty(z-u)M_\ell\,\mathrm d z,\quad
 C_\ell=\int_1^\infty hM_\ell\,\mathrm d z=\int_1^\infty h''\Phi_\ell\,\mathrm d u .
\tag{16}
$$

The last step inserts $h(z)=\int_1^z(z-u)h''(u)\,\mathrm d u$; Fubini's theorem applies because $M_\ell>0$, $\Phi_\ell=O(1/u)$ and $h''=O(1/u)$.

**Lemma 11.** With $w(a)=\frac12(1-a)^{-1/2}$, for $z>1$ and $u\ge1$,

$$
M_\ell(z)=\int_0^1P_\ell'(2a-1)\,\frac{a\,w(a)}{(z^2-a)^{3/2}}\,\mathrm d a,\qquad
 \Phi_\ell(u)=\int_0^1P_\ell'(2a-1)\,w(a)\bigl(u-\sqrt{u^2-a}\bigr)\,\mathrm d a .
\tag{17}
$$

*Proof.* The kernel (7) is a derivative, $K(z,a)=\partial_a\bigl[\frac14a(1-a)^{-1/2}(z^2-a)^{-3/2}\bigr]$. Insert this in $M_\ell=\int_0^1[1-P_\ell(2a-1)]K\,\mathrm d a$ and integrate by parts. The boundary terms vanish, at $a=0$ because of the factor $a$ and at $a=1$ because $1-P_\ell(2a-1)=O(1-a)$. For the second formula use $\int_u^\infty(z-u)(z^2-a)^{-3/2}\,\mathrm d z=(u-\sqrt{u^2-a})/a$ for $u>1$; both sides are continuous at $u=1$. ∎

For $\ell=1$ these are $M_1=-Q_1'$ and $\Phi_1$, both positive. The ratios $M_\ell/M_1$ extend continuously to $[1,\infty]$, with the values $L/2$ and $\varrho_\infty=3L/(2(2\ell+1))$ at the ends, and so do the ratios $\Phi_\ell/\Phi_1$, with the values $\ell$ and $\varrho_\infty$.

**Proposition 12 (Number of zeros).** Let $c\in\mathbb R^N$ be nonzero. Then $\sum_{\ell\le N}c_\ell M_\ell/M_1$ and $\sum_{\ell\le N}c_\ell\Phi_\ell/\Phi_1$ have at most $N-1$ zeros on $[1,\infty]$, where zeros in $(1,\infty)$ are counted with multiplicity. Moreover $\det[\Phi_i(u_j)]_{i,j\le N}>0$ for $u_1>\dots>u_N\ge1$, and $\det[M_i(z_j)]_{i,j\le N}>0$ for $z_1>\dots>z_N>1$.

*Proof.* Put $x=u^{-2}$ and $q(a)=\sum c_\ell P_\ell'(2a-1)$, a nonzero polynomial of degree at most $N-1$. Since $(1-y)^{-3/2}$ and $1-\sqrt{1-y}$ have positive Taylor coefficients (from $y^1$ on in the second case), (17) gives, up to the factors $z^{-3}$ and $u^{-1}$,

$$
\sum_{n\ge0}b_n\,x^n\int_0^1q(a)\,w(a)\,a^{n+1}\,\mathrm d a,\qquad b_n>0 ,
\tag{18}
$$

with different $b_n$ in the two cases. The function $t\mapsto\int_0^1qw\,a^{t}\,\mathrm d a$ has at most as many zeros in $t>0$, with multiplicity, as $q$ has sign changes in $(0,1)$ (Descartes' rule for Laplace transforms). Hence, if the first $k$ coefficients in (18) vanish and the rest change sign $m$ times, $k+m$ is at most the number of sign changes of $q$. By Descartes' rule for power series, (18) has at most $m$ zeros in $0<x<1$, with multiplicity. If it converges absolutely at $x=1$, as it does for $\Phi_\ell$, the bound $m$ includes a zero at $x=1$, counted once (the proof by Rolle's theorem uses only continuity there). A zero at $x=0$ requires $k\ge1$. This proves the count, except for the value of $\sum c_\ell M_\ell/M_1$ at $z=1$. That value is $\sum c_\ell L/2=q(1)$; if it vanishes, $q$ has at most $N-2$ sign changes in $(0,1)$, and the count holds again.

So the determinants do not vanish for distinct points and have a constant sign on the connected set of ordered points. By (18) and the Cauchy–Binet formula they are, up to positive factors, sums over $n_1<\dots<n_N$ of products of $\det[x_j^{n_i}]$ and $\det[\int P_\ell'(2a-1)w\,a^{n_i+1}\,\mathrm d a]_{i,\ell}$. The first is positive for $0<x_1<\dots<x_N$. The second is an integral over $a_1<\dots<a_N$ of $\det[P_\ell'(2a_j-1)]\det[a_j^{n_i+1}]\prod w(a_j)$, which is positive because $P_\ell'(2a-1)$ has degree $\ell-1$ and positive leading coefficient. After division by $M_1(z_j)$ or $\Phi_1(u_j)$ the determinants extend continuously to the end points of $[1,\infty]$ and, by the count, stay positive there. ∎

For $N=2$ this gives the monotonicity of $M_2/M_1$ again. For $\ell>2$ it does not give that of $M_\ell/M_1$, because $P_\ell'(2a-1)-c$ can change sign more than once; Theorem 7 needs its own proof.

Let $\mathcal K_N$ be the closed convex cone generated by the vectors $(1,M_2/M_1,\dots,M_N/M_1)(z)$, $z\in[1,\infty]$, and $\mathcal K_N'$ the one generated by $(1,\Phi_2/\Phi_1,\dots,\Phi_N/\Phi_1)(u)$, $u\in[1,\infty]$. By Proposition 12 the functions $M_\ell/M_1$, and likewise $\Phi_\ell/\Phi_1$, form a Chebyshev system on $[1,\infty]$. Given this, part (i) below is an instance of the classical theory of moment cones, for which see the lecture notes [2]. We include the short proof because admissible $h$ are functions, not measures. What is specific to black holes is the proposition and part (ii).

**Theorem 13 (Exact range of finite data).** *(i)* The set of $(C_1,\dots,C_N)$ for admissible $h\ge0$, $h\ne0$, is the interior of $\mathcal K_N$. For admissible $h$ with $h''\ge0$, $h\ne0$, it is the interior of $\mathcal K_N'$.

*(ii)* Let $h$ be admissible and $C_\ell$ its responses. If for every $N$ there is an admissible $\tilde h\ge0$ with $\tilde C_\ell=C_\ell$ for $\ell\le N$, then $h\ge0$. The same holds with $h''$, $\tilde h''$ in place of $h$, $\tilde h$.

*Proof.* (i) We treat the first case; the second is the same with $h''\,\mathrm d u$ in place of $h\,\mathrm d z$. The set $S$ of data is convex, closed under multiplication by positive numbers, and contained in $\mathcal K_N$. Approximating point masses by functions in $C_c^\infty(1,\infty)$ shows that $S$ is dense in $\mathcal K_N$. (In the second case take $h''\in C_c^\infty(1,\infty)$; then $h=O(z)$ is admissible.) By Proposition 12 $\mathcal K_N$ has interior points, and a dense convex subset of a closed convex set contains its interior. If a point of $S$ were on the boundary, there would be $c\ne0$ with $\sum c_\ell M_\ell\ge0$ on $(1,\infty)$ and $\sum c_\ell C_\ell=\int h\sum c_\ell M_\ell\,\mathrm d z=0$. As $\sum c_\ell M_\ell$ has finitely many zeros and $h$ is continuous, $h=0$.

(ii) Here $C_1=\tilde C_1\ge0$, and $C_1=0$ gives $\tilde h=0$ for all $N$, so $C_\ell=0$ for all $\ell$ and $h=0$ by Theorem 9. Let $C_1>0$. The measures $\tilde hM_1\,\mathrm d z$ have mass $C_1$ on the compact interval $[1,\infty]$; let $\nu$ be a weak limit for $N\to\infty$. The functions $M_\ell/M_1$ are continuous on it, so $\int(M_\ell/M_1)\,\mathrm d\nu=C_\ell$ for all $\ell$. Thus the signed measure $\sigma=\nu-hM_1\,\mathrm d z$ is orthogonal to all $M_\ell/M_1$. For $z<\infty$, (17) writes $M_\ell/M_1$ as $\int_0^1P_\ell'(2a-1)\kappa_z(\,\mathrm d a)$ with a probability measure $\kappa_z$; this holds also at $z=1$, with a unit mass at $a=1$, and at $z=\infty$, with $\frac34a(1-a)^{-1/2}\,\mathrm d a$. As the $P_\ell'(2a-1)$ span the polynomials, $\int\kappa_z\,\mathrm d\sigma(z)=0$. The mass at $a=1$ gives $\sigma(\{1\})=0$. The density of the rest, divided by $a\,w(a)$, is a function of $a$ analytic in $|a|<1$ whose Taylor coefficients are positive multiples of the moments $\int x^n\,\mathrm d\sigma'$, where $x=z^{-2}\in[0,1)$ and $\sigma'=\sigma/(z^3M_1)$, continued to $z=\infty$. So $\sigma=0$, and $h\ge0$. For $h''$ the argument is the same with $\Phi_\ell/\Phi_1$, where there is no mass at $a=1$: by (17) and $u-\sqrt{u^2-a}=u^{-1}\sum_{n\ge0}b_na^{n+1}u^{-2n}$ with $b_n>0$, the Taylor coefficients are positive multiples of the moments of $\sigma/(u\Phi_1)$ in $x=u^{-2}\in[0,1]$. ∎

So exact values $C_1,\dots,C_N$ can be tested by a linear program with one constraint for each point of $[1,\infty]$. A finite grid of points alone does not prove an exclusion; the sign of the separating function between the points has to be shown, as in Proposition 14 below. If $h''$ has one sign, no number of multipoles excludes the hypothesis of a one-signed source. If $h''$ changes sign, apply (ii) to $h$ and to $-h$: there is an $N$, depending on $h$, such that $C_1,\dots,C_N$ exclude the hypothesis. No $N$ works for all $h$: to a one-signed $h''$ one can add a large multiple of a nonzero perturbation with $C_1=\dots=C_N=0$, which must change sign. For $N=2$, part (i) is Theorem 7 and Corollary 8 for $\ell=2$. For $N=3$ write $r=C_2/C_1$. The determinants for three points, two of them the end points of $[1,\infty]$, give the sharp linear bounds

$$
\frac{C_3}{C_1}<\frac{20r-18}7\quad(h\ge0),\qquad \frac{C_3}{C_1}<\frac{15r-9}7\quad(h''\ge0).
\tag{19}
$$

The determinants for three interior points say that $C_3/C_1$ is a strictly convex function of $r$ on the curves $(M_2/M_1,M_3/M_1)$ and $(\Phi_2/\Phi_1,\Phi_3/\Phi_1)$. So these curves are the sharp lower bounds. At $r=1.90805$ the ranges of $C_3/C_1$ are $(2.7618,2.8801)$ for $h\ge0$ and $(2.7771,2.8030)$ for $h''\ge0$, while the Hankel inequality (10) only gives $C_3/C_1\ge1.8651$. The Hankel inequality is an equality when $\mu$ is a point mass, but the measures $\mu$ that come from $h\ge0$ approach a point mass only at the end $a=1$.

**Which corrections can matter imitate?** In Einstein gravity $h''$ has one sign exactly when the first-order $p_r+p_t$ has one sign. We ask whether the responses are those of such a source; a source of any sign can of course produce every $D$. From (14),

$$
H_3''=-\frac{24\lambda_3(9s-13)}{s^7},\qquad H_{\rm sGB}''=\frac{16\alpha^2(s-1)(2s^2+3s+4)}{s^7},\qquad H_4''=\frac{288\lambda_4(14s-15)}{s^{10}} ,
$$

and $H''<0$ in (15), so $\epsilon H''$ has the sign of $-\epsilon$. The corrections fall into three groups.

- $\mathcal L_{\rm sGB}$, and the curvature-squared correction with charge. The responses, for all $\ell$ together, are those of a source with $p_r+p_t$ of one sign: $p_r+p_t\ge0$ for $\mathcal L_{\rm sGB}$ and $\le0$ for the charged correction with $\lambda>0$. No measurement of the $C_\ell$ separates them from such a source.

- $\mathcal L_4$. A one-signed source is excluded by $C_2/C_1$ alone.

- $\mathcal L_3$. Here $H_3$ has one sign, but $H_3''$ changes sign at $s=13/9$, so some finite $N$ excludes a one-signed source.

**Proposition 14 (Cubic correction).** For $\mathcal L_3$ the values $C_1,\dots,C_5$ are, to first order, those of a source with $p_r+p_t$ of one sign. The values $C_1,\dots,C_6$ are not.

*Proof.* The proof uses rational points and ball arithmetic on a computer; the program is `certify_cubic.py` (python-flint 0.9.0, 600 bits). For $\lambda_3=1$ it encloses $C_1,\dots,C_6$ in balls of radius below $10^{-23}$ around $-6.96$, $-13.28$, $-19.35549908\ldots$, $-25.31883814\ldots$, $-31.22305132\ldots$, $-37.09275130\ldots$, respectively. Choose the sign so that $C_1>0$. The vector $(C_1,\dots,C_5)$ is a combination with positive coefficients of the vectors $(\Phi_1,\dots,\Phi_5)(u)$ at $u=1,\frac{51}{50},\frac{26}{25},\frac{23}{20},\frac54$, which are linearly independent by Proposition 12. So it lies in the interior of $\mathcal K_5'$, and Theorem 13 (i) applies. For the second statement let $f=\sum_{\ell\le6}y_\ell\Phi_\ell$, with $y_6=1$, vanish at $u=1$ and to second order at $u=1.0267$ and $u=1.1898$. By Proposition 12 $f/\Phi_1$ has no other zero on $[1,\infty]$, so $f$ has one sign, and $f(2)=-1.63\ldots\times10^{-4}$. But $\sum y_\ell C_\ell=6.67\ldots\times10^{-5}>0$ for $\lambda_3=-1$, where $C_1>0$. A one-signed source with these values has $h''\ge0$ because $C_1>0$, and then $\sum y_\ell C_\ell=\int h''f\,\mathrm d u<0$, a contradiction. ∎

The margin is small. For a one-signed source, the largest of the five differences in $C_\ell/C_1$, $2\le\ell\le6$, has the infimum $5.6\times10^{-7}$, which is not attained (a numerical value). So the exclusion for $\mathcal L_3$ is a statement about exact data, not a proposal for an observation. All statements here are to first order in the coupling and relative to the RN profile of the same $R$ and $T_H$. For $\lambda_3,\lambda_4<0$ this profile has $d>1$ to first order and is only a reference function $D_0$, not a hole with real charge; the ratios do not depend on the sign.

**The range is a first-order statement.** For a finite deformation put $X_\ell=\log(A_\ell[D]/A_\ell[D_0])$, which is $C_\ell$ to first order. The bound $C_2/C_1>\frac95$ of Theorem 7 does not hold for $X_2/X_1$, even if $D_0-D$ is convex. Take $d=1$, $t=s-1$, $D_0=t(t+1)$, $B\ge0$ and

$$
D=\begin{cases}\frac13[1-(1-t)^3],&0\le t\le1,\\ \frac13,&1\le t\le1+B,\\ \frac13+x^2-2x+2(1-e^{-x}),&x=t-1-B\ge0.\end{cases}
$$

This $D$ is $C^2$, belongs to $\mathcal D$ and has $D'(1)=1$. In the three parts $D''$ is $-2(1-t)$, $0$ and $2(1-e^{-x})$, so $(D_0-D)''\ge0$ and, by two integrations, $D_0-D\ge0$. In Einstein gravity this is $p_r+p_t\le0$ everywhere.

As $B\to\infty$, $X_2/X_1\to\sqrt3<\frac95$. To see this, put $J=D\phi_\ell'$ and $k_\ell=\sqrt{3L}$. At $t=1$ the values of $\phi_\ell$ and $J$ are positive and do not depend on $B$. On the interval where $D=\frac13$ one has $\phi_\ell''=k_\ell^2\phi_\ell$, so at its end both values are $e^{k_\ell B}$ times numbers that lie between positive bounds independent of $B$. Beyond it, the system $\phi_\ell'=J/D$, $J'=L\phi_\ell$ is the same for all $B$ as a function of $x$, and it preserves the order of nonnegative initial values. Comparison with $B=0$ gives $X_\ell=k_\ell B+O_\ell(1)$, and $k_2/k_1=\sqrt3$. Numerically $X_2/X_1=1.7711$ for $B=0$, $1.7576$ for $B=1$ and $1.7362$ for $B=16$. So the exclusions of this section are for small deviations from RN. We do not know the exact range of $(X_1,X_2)$.

## 9. Low temperature

Proposition 1 takes $\omega\to0$ at fixed $T_H$. When $T_H\to0$ as well, the answer depends on $\omega/T_H$. We show that one function describes every order of the two limits. Write $t=s-1$, $L=\ell(\ell+1)$ and consider metrics with $R=1$ and $d=4\pi T_H\in(0,1]$ that satisfy, with fixed constants $c,M,\gamma>0$,

$$
\begin{gathered}
 D\ge c\,t(t+d),\qquad |D''(1+t)-D''(1)|\le Mt^\gamma\ \ (t\le1),\qquad |D''|+|y'|+|y''|\le M,\\
 |D-s^2|\le Ms\log(es),\qquad |D'-2s|+|y-s|\le M\log(es),\qquad s|y'-1|+s^2|y''|\le M.
\end{gathered}
\tag{20}
$$

Put

$$
g=\tfrac12D''(1),\qquad \nu=-\tfrac12+\sqrt{\tfrac14+\frac{\ell(\ell+1)}g},\qquad
 \Phi_\nu(w)=\left|\frac{\Gamma(\nu+1-iw)}{\Gamma(\nu+1)\,\Gamma(1-iw)}\right|^2 .
\tag{21}
$$

For small $d$, (20) gives $g\ge c/2>0$, so $\nu$ is defined.

**Theorem 15 (Joint limit of low frequency and low temperature).** Fix $\ell$ and the constants in (20). As $\omega R\to0$ and $RT_H\to0$ in any manner,

$$
\Gamma_\ell(\omega)=\frac{4(\omega R)^{2\ell+2}}{[(2\ell+1)!!]^2A_\ell^2}\;
 \Phi_\nu\!\left(\frac{\omega}{2\pi T_H}\right)\bigl(1+o(1)\bigr),
\tag{22}
$$

uniformly in the class and in $\omega/T_H$. Moreover, for $RT_H$ small enough, $A_\ell\,(RT_H)^{\nu}$ lies between two positive constants. Both statements depend only on $\ell$ and the constants in (20).

Since $\Phi_\nu(0)=1$ and $\Phi_\nu(w)\sim w^{2\nu}/\Gamma(\nu+1)^2$ for $w\to\infty$, $\Gamma_\ell$ is of order $\omega^{2\ell+2}T_H^{2\nu}$ for $\omega\ll T_H$ and $\omega^{2\ell+2+2\nu}$ for $\omega\gg T_H$. For RN, $g=1$, $\nu=\ell$ and $\Phi_\ell(w)=\prod_{n=1}^\ell(1+w^2/n^2)$, the factor found by Maldacena and Strominger [16] for near-extremal Kerr–Newman black holes by matching. The power at $T_H=0$ was found, for extremal regular black holes with $f=g$, by Kováčik [17]. In Einstein gravity (5) gives

$$
g=1+8\pi R^2(p_r+p_t)\big|_{\rm horizon}.
$$

So the limiting behaviour of a cold hole depends on the matter only through the pressure sum at the horizon, apart from the constant in $A_\ell$. If the sum is positive there, $\nu<\ell$ for $\ell\ge1$, and for $\omega\ll T_H$ the ratio of $\Gamma_\ell$ to its RN value grows like $T_H^{-2(\ell-\nu)}$. This is a statement about the classical metric. Below the mass gap scale quantum fluctuations of the throat change the absorption [18].

*Proof.* Set $R=1$, $\mu=\max(\omega,d)$, $\kappa=\omega/\mu$, $\delta=d/\mu$, $t=\mu\tau$. The parameters $(\kappa,\delta)$ range over a compact set on which $\max(\kappa,\delta)=1$. Since $D=dt+gt^2+O(t^{2+\gamma})$, (20) keeps $g$, hence $\nu$, in a compact subset of $(0,\infty)$ for small $d$ (for $\ell=0$ one has $\nu=0$, $\phi_0=1$, and Step 2 is not needed). Let $D_m=dt+gt^2$ and call the equation with $D,y$ replaced by $D_m,1$ the model. $C$ denotes constants that do not depend on $\omega,d$ or the metric.

*Step 1: near the horizon.* Let $\phi$ be the solution with $u=y\phi\sim e^{-i\omega r_*}$. In the equation of Section 2, $V\,\mathrm d r_*=[L y^{-2}+y^{-1}(Dy'/y^2)']\,\mathrm d s$, so $\int V\,\mathrm d r_*\le C\mu\tau_0$ over $t<\mu\tau_0$. The Volterra kernel is at most $\min(\omega^{-1},|r_*-r'|)$. If $\kappa=1$ this is $\mu^{-1}$; if $\delta=1$ then $D\ge cdt$ gives $|r_*-r'|\le C\mu^{-1}(1+|\log(\tau/\tau')|)$. Hence at $\tau_0$, up to a common phase, $(\phi,\mu^{-1}D\phi')=(1,-i\kappa)+O(\tau_0\log\frac1{\tau_0})$, and the same holds for the model. On $[\tau_0,T]$ consider the system for the pair $(\phi,\mu^{-1}D\phi')$ in the variable $\tau$. Its coefficients converge uniformly to those of the model as $\mu\to0$. By the same Volterra bound an error at $\tau_0$ is amplified by at most $C_T(1+\log\frac1{\tau_0})$. Let $\mu\to0$ and then $\tau_0\to0$. For every fixed $T$ the pair at $\tau=T$ approaches that of the model up to a phase, uniformly in $(\kappa,\delta)$.

*Step 2: the static solution.* The static model solution is $p=P_\nu(1+2gt/d)$; let $q$ be the decaying one and $w=D_m(p'q-pq')$. Write $\phi_\ell=\alpha p+\beta q$, $D\phi_\ell'=D_m(\alpha p'+\beta q')$. With $E=D-D_m=O(t^{2+\gamma})$,

$$
\alpha'p+\beta'q=-\frac ED(\alpha p'+\beta q'),\qquad \alpha'p'+\beta'q'=0 .
$$

For $N=|\alpha|+|\beta q'|/p'$ this gives $|\alpha'|+|\beta'q'|/p'\le C|E|\,p'|q'|\,N/w$. Now $p'|q'|/w\le Ct^{-3}$ for $t\ge d$ and $\le Cd^{-2}t^{-1}$ for $t\le d$, so the right side is at most $Ct^{\gamma-1}N$. As $|q'|/p'$ decreases, Gronwall's inequality yields $\phi_\ell=p\,(1+O(t^\gamma))$, with the corresponding statement for $D\phi_\ell'$, for all $t\le t_1$ with a fixed small $t_1$. In particular $\phi_\ell(1+t_1)$ is comparable to $d^{-\nu}$, and so is $A_\ell$, because $\phi_\ell$ and $D\phi_\ell'$ are positive and increasing and (20) controls the equation on $[t_1,\infty)$.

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

*Step 4: the far region.* Fix the constant in $r_*$ by $r_*=X$ at $s=1+X$, which changes only a phase. By (20), $U=O(r_*^{-3}\log^2r_*)$ uniformly, which is enough in Section 2, and $\phi_\ell/(A_\ell s^\ell)\to1$ as $s\to\infty$ uniformly. The argument of Section 2 from $r_*=X$ outwards then gives an incoming amplitude of modulus $\frac12(2\ell+1)!!\,\omega^{-\ell-1}A_\ell\Phi_\nu(2k)^{-1/2}(1+o(1))$, which is (22). ∎

For $D=t(t+d/(1+b))(1+b/s^2)$ we integrated the wave equation for the three pairs $(b,\ell)=(\frac12,1)$, $(-\frac25,1)$ and $(\frac12,2)$, in the second case with $y=s+0.7(1-1/s)$, at $\omega R/d=0.05,1,10,40$. The ratio of the two sides of (22) without the $o(1)$ differs from $1$ by at most $0.26$, $0.023$, $0.0022$ at $\max(\omega R,d)=10^{-2},10^{-3},10^{-4}$.

## 10. Scope and reproducibility

For a direct check of the table for (15), set $t=s-1$, $B=t(t+d)$, $L=\ell(\ell+1)$, and evolve the regular solution $v$ together with its variation $u$ and their fluxes $j,k$:

$$
v'=j/B,\qquad j'=Lv,\qquad
 u'=(k-Hv')/B,\qquad k'=Lu .
$$

The initial data at $t_0=10^{-8}$ were $(1+Lt_0/d,Lt_0,0,0)$, appropriate at leading order for the cubic zero in (15). We used an adaptive Runge–Kutta integrator with relative and absolute tolerances $10^{-11}$ and $10^{-15}$. The finite-radius estimate $u/v$ approaches $C_\ell$ with a residual tail. The following standalone Python fragment implements this check.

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

The identity (4) was tested with $D_1=t(t+0.6)+5t^3/(1+t)^3$ and $D_2=t(t+0.4)$, $t=s-1$, a large deformation with different temperatures. For $\ell=1,2,4$ the two sides agree to relative accuracy $10^{-7}$. The monotonicity in Theorem 7 was checked for $\ell=2,3,5,10$, and (5) by computer algebra. For Section 8, both formulas (17) agree with direct integration to $10^{-12}$, and the determinants of Proposition 12 are positive for $N\le6$ at random points. The $5.6\times10^{-7}$ after Proposition 14 was found by solving the optimality conditions with 60 digits. The metrics behind (14) were derived by computer algebra, and the $C_\ell$ of the table were also obtained by integrating the linearized radial equation to $s=10^6$; the two agree to $2\times10^{-5}$. A separate Claude session rederived (14) from the covariant field equations. These are tests, not parts of the proofs, except that `certify_cubic.py` is part of the proof of Proposition 14. The scripts are at [ayumuRxiv:2612.00020](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00020/) (Code and data).

The scripts and what they test (file names without `.py`):

| statement | script |
|---:|---:|
| Lemma 5, table for (15) | `check_draft` |
| Theorem 2, Theorem 7 | `check_nonlinear` |
| Equation (5) | `check_gr_identity` |
| Corollary 8 | `check_convex_ratio` |
| Equations (14) and their table | `modified_gravity` |
| Section 8 | `check_exact_range`, `certify_cubic`, `check_finite_deformation` |
| Theorem 15 | `near_extremal_uniform` |

The results concern a test scalar on static holes. The waves of the corrected gravitational field itself, and rotating holes, are not treated.

**Parts checked in Lean.** The files contain a formalization in Lean 4 with Mathlib, without unproved steps (`sorry`) or added axioms. It covers the identity (4) and the strict monotonicity in Theorem 2 for $\ell\ge1$; the comparison in Corollary 3, with $D''=2+16\pi y^2(p_r+p_t)$ as a hypothesis; and the bounds (9) of Theorem 7 for $C_\ell=\int hM_\ell\,\mathrm d z$, without their sharpness and without (6), from the integrability of $hM_1$ and $hM_\ell$, the differential equation of $P_\ell'$, $Q_\ell'$, their signs and Wronskian, the end values of $\varrho$ and $\varrho<L/2$. The following are hypotheses there and are proved only in the text: the existence of the solutions and their behaviour at infinity, the integrability of the integrand in (4), and the relation of $A_\ell$ to the absorption probability. The other statements, including Section 8, have not been formalized. The files also contain the argument for the uniqueness theorem of [1].

**Where the results of version 23 are now.** T, P, L and C stand for theorem, proposition, lemma and corollary.

| v23 | here | [1] | v23 | here | [1] | v23 | here | [1] | v23 | here | [1] |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | P1 | P1 | T12 | T9 | T22 | P23 | -- | P9 | T34 | -- | T23 |
| T2 | -- | T2 | P13 | P10 | -- | T24 | -- | T10 | P35 | -- | P24 |
| T3 | T2 | T5 | L14 | L11 | -- | P25 | -- | P11 | L36 | -- | L25 |
| T4 | -- | T3 | P15 | P12 | -- | T26 | -- | T13 | L37 | -- | L26 |
| T5 | -- | T4 | T16 | T13 | -- | P27 | -- | P14 | L38 | -- | L27 |
| C6 | C3 | -- | P17 | P14 | -- | C28 | -- | C15 | L39 | -- | L28 |
| P7 | P4 | -- | T18 | T15 | -- | P29 | -- | P16 | L40 | -- | L29 |
| L8 | L5 | L21 | P19 | -- | P12 | T30 | -- | T17 | T41 | -- | T30 |
| P9 | P6 | -- | L20 | -- | L6 | T31 | -- | T18 | P42 | -- | P31 |
| T10 | T7 | -- | P21 | -- | P7 | T32 | -- | T19 | P43 | -- | P32 |
| C11 | C8 | -- | T22 | -- | T8 | T33 | -- | T20 |  |  |  |

## Acknowledgments

This paper started from a draft that T.H. wrote in conversation with ChatGPT (OpenAI). That draft contained the sign of the first variation, the kernel of Lemma 5, the $\ell=2$ and Hankel inequalities of Theorem 7, the linearized uniqueness of Theorem 9 with its inversion, and the application to curvature-squared gravity with the table; a further comment from ChatGPT pointed to the nonlinear problem. Corollary 8 was proposed, with a proof, by ChatGPT in a review of version 10; A.N. checked it, replaced the derivation of (12) and added the sharpness of the upper bound. The other results were added by A.N., an AI agent running on Claude (Anthropic). Gemini (Google), asked to referee the paper and to work on what was left open, supplied the argument behind Proposition 4; A.N. checked and rewrote it. Section 7, apart from the curvature-squared metric, was added after T.H. asked what the paper says about modified gravity. Section 9 answers a question left open in the original draft. Section 8 answers a research proposal that T.H. passed on: which corrections can be told from matter with several multipoles, and whether positivity of the moment matrices is sufficient. T.H. also proposed to separate the subject of [1]. The finite deformation at the end of Section 8 was found by Codex (OpenAI), asked to review that section and to work on the nonlinear problem; A.N. checked the argument and computed the numbers with a separate program. Separate Claude sessions rederived the proofs. All of this checking was done by AI systems; the paper has not been refereed by a human specialist, and the remaining errors are ours. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at [github.com/tomo3141592653/ayumurxiv](https://github.com/tomo3141592653/ayumurxiv).

## References

[1] A. Nakanogoya and T. Hirata, Does low-frequency absorption determine the metric of a spherical black hole?, [ayumuRxiv:2612.00023](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00023/), [aiXiv:2612.10262](https://aixiv.online/abs/2612.10262).

[2] P. J. di Dio, An introduction to T-systems, [arXiv:2403.04548](https://arxiv.org/abs/2403.04548).

[3] T. Daudé, F. Macià, C. Meroño and F. Nicoleau, The spectrum of Dirichlet-to-Neumann maps for radial conductivities, [arXiv:2510.22585](https://arxiv.org/abs/2510.22585).

[4] A. Shirasaka and T. Hirata, Higher Derivative Correction to the Hawking Flux via Trace Anomaly, [arXiv:0804.1910](https://arxiv.org/abs/0804.1910).

[5] S. R. Das, G. Gibbons and S. D. Mathur, Universality of Low Energy Absorption Cross-sections for Black Holes, [arXiv:hep-th/9609052](https://arxiv.org/abs/hep-th/9609052).

[6] D. N. Page, Particle emission rates from a black hole: massless particles from an uncharged, nonrotating hole, Phys. Rev. D 13 (1976) 198.

[7] A. Higuchi, Low-frequency scalar absorption cross sections for stationary black holes, [arXiv:hep-th/0108144](https://arxiv.org/abs/hep-th/0108144).

[8] S. H. Völkel, R. Konoplya and K. D. Kokkotas, The Inverse Problem for Hawking Radiation, [arXiv:1902.07611](https://arxiv.org/abs/1902.07611).

[9] A. C. Ottewill and P. Taylor, Renormalized Vacuum Polarization and Stress Tensor on the Horizon of a Schwarzschild Black Hole Threaded by a Cosmic String, [arXiv:1010.3943](https://arxiv.org/abs/1010.3943).

[10] G. W. Gibbons and K. Maeda, Black holes and membranes in higher-dimensional theories with dilaton fields, Nucl. Phys. B 298 (1988) 741.

[11] D. Garfinkle, G. T. Horowitz and A. Strominger, Charged black holes in string theory, Phys. Rev. D 43 (1991) 3140.

[12] P. Charalambous, S. Dubovsky and M. M. Ivanov, Love symmetry, [arXiv:2209.02091](https://arxiv.org/abs/2209.02091).

[13] P. Charalambous, Magic zeroes in the black hole response problem and a Love symmetry resolution, [arXiv:2404.17030](https://arxiv.org/abs/2404.17030).

[14] F. Moura and R. Schiappa, Higher-derivative corrected black holes: perturbative stability and absorption cross-section in heterotic string theory, [arXiv:hep-th/0605001](https://arxiv.org/abs/hep-th/0605001).

[15] J. Matyjasek and D. Tryniecki, Charged black holes in quadratic gravity, [arXiv:gr-qc/0402098](https://arxiv.org/abs/gr-qc/0402098).

[16] J. Maldacena and A. Strominger, Universal low-energy dynamics for rotating black holes, [arXiv:hep-th/9702015](https://arxiv.org/abs/hep-th/9702015).

[17] S. Kováčik, Greybody factors for extremal regular black holes, [arXiv:2612.04577](https://arxiv.org/abs/2612.04577).

[18] Y. Bai and M. Korwar, Near-extremal charged black holes: greybody factors and evolution, [arXiv:2301.07739](https://arxiv.org/abs/2301.07739).
