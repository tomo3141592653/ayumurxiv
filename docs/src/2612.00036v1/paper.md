# Local Poisson statistics of Narain primaries at every energy

## 1. Introduction

### 1.1 The question

Let $\Gamma$ be a Narain lattice drawn from the normalized invariant measure on $O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c))$ [MW, AJCHT]. A vector $x=(p_L,p_R)\in\Gamma$ labels a $U(1)^c\times U(1)^c$ primary of dimension and spin

$$
\Delta_x=\tfrac12\,(p_L^2+p_R^2),\qquad s_x=\tfrac12\,(p_L^2-p_R^2)\in\mathbb Z .
$$

The antipodal vector $-x$ has the same $(\Delta,s)$. We record, for each pair $\{x,-x\}\neq\{0\}$, the volume of the Euclidean ball of radius $\|x\|=\sqrt{2\Delta_x}$ in $\mathbb R^{2c}$,

$$
v_x=\frac{(2\pi\Delta_x)^c}{c!} .
$$

Since $\Gamma$ has covolume one, the mean number of pairs with $v_x\le v$ is $\frac v2(1+O(e^{-0.021c}))$ for $v\ge e^{-c/100}$ [Me, Lemma arithmetic-inversion]; equivalently, summing the fixed-spin density of [CM eq. (3.16)] over integer spins gives $\frac12dv$ up to that relative error. (For very small $v$ this fails: when $\Delta\lesssim\sqrt c$ almost all vectors have spin $0$, and the count is not close to $v/2$.) In the coordinate $v$ the averaged spectrum is therefore flat, and $v$ is the natural "unfolded" energy: a window $[v_0,v_0+T]$ contains $T/2$ primaries on average, wherever it sits.

The question is whether the primaries of a single typical theory, seen through such a window, look like independent points (a Poisson process), and for which windows.

Two scales organise the answer. First, $V(E)=E^c/c!$ with $E=2\pi\Delta=\lambda c$ behaves like $(e\lambda)^c/\sqrt{2\pi c}$, so the averaged number of primaries below $\Delta$ is exponentially small for $\lambda<1/e$ and exponentially large for $\lambda>1/e$. The dimension $\Delta=c/(2\pi e)$ is where the typical spectral gap sits [AJCHT §4.5]; AJCHT compare it with the Virasoro scale $c/12$ but note that they do not expect black holes to dominate the canonical ensemble [AJCHT §5.1]. We call the region $\lambda>1/e$ the dense region. Above it, a window of fixed $v$-width $T$ is exponentially thin in energy. Second, the moduli space has real dimension $c^2$.

### 1.2 Results

**Theorem A (local Poisson, window by window).** There are $\kappa>0$ and $c_0$ such that for $c\ge c_0$, every $v_0\ge0$ and every $0<T\le 10^{-3}c$, the point process $\{v_x\}\cap[v_0,v_0+T]$ is within $O(e^{-\kappa c})$ in total variation of the Poisson process of intensity $dv/2$ on $[v_0,v_0+T]$. The constant is uniform in $v_0$; the proof gives $\kappa=0.008$.

For windows inside $[0,c/50]$ this is Mehra's Proposition A.1 [Me] (with $\kappa=10^{-3}$). The content of Theorem A is the dense region, where the window lies on an exponentially thin shell.

**Proposition C (thick windows are never Poisson).** For every window, the total variation distance to the Poisson process is at least $\Pr\{\mathrm{Poi}(T/2)>c^2\}$. In particular it tends to one when $T-2c^2\gg c$.

The reason is dimension counting: with the integer labels fixed, the energies are smooth functions of the $c^2$ moduli, so more than $c^2$ of them lie on a null set, which a Poisson configuration avoids with probability one.

**Theorem B (fixed spin).** For $c\ge c_0$, every $v_0\ge0$ and every $0<T\le10^{-3}c$, the marked process $\{(v_x,s_x)\}$ is within $O(e^{-0.008c})$ in total variation of the Poisson process on $[v_0,v_0+T]\times\mathbb Z$ with intensity

$$
\tfrac12\,f_{\Delta(v)}(m)\,\mathfrak S_c(m)\,dv\,\delta_m ,\qquad
f_\Delta(m)=\frac{\Gamma(\frac{c+1}2)}{\sqrt\pi\,\Gamma(\frac c2)\,\Delta}\Bigl(1-\frac{m^2}{\Delta^2}\Bigr)_+^{c/2-1},\qquad
\mathfrak S_c(m)=\begin{cases}\sigma_{1-c}(|m|)/\zeta(c),&m\ne0\\ \zeta(c-1)/\zeta(c),&m=0.\end{cases}
$$

The one-point intensity is exactly the fixed-spin density of CM eq. (3.16) (we derive it in §5, eq. (5.2)). Theorem B says that, beyond one point, the spin sectors are independent and each is Poisson. Forgetting the spins gives Theorem A again, since $\sum_mf_\Delta(m)\mathfrak S_c(m)=1+O(e^{-0.021c})$ for $v\ge e^{-c/100}$, while below $e^{-c/100}$ the expected number of points is $O(e^{-c/100})$ (as in §4). The restriction matters: for $\Delta<1$ only $m=0$ survives and the sum is proportional to $\Delta^{-1}$.

**Open problem.** Theorems A and B and Proposition C leave a gap: Poisson for $T\le10^{-3}c$, never Poisson for $T-2c^2\gg c$. Where the transition happens is not decided by our arguments.

### 1.3 What it means

Cotler and Jensen [CJ §3.2] observe that in a Narain theory, once all Kac–Moody charges are fixed there is at most one state, so there is nothing to repel; whereas in pure 3d gravity the symmetry blocks are spin sectors with $O(e^c)$ primaries each, and the gravity wormhole shows level repulsion inside them. Theorem B answers the question in the gravity's own terms: looking only at the Virasoro quantum numbers $(\Delta,s)$, the Narain primaries of fixed spin form a Poisson process, with no repulsion, at every energy and in every window of $v$-width up to $10^{-3}c$, i.e. containing up to $10^{-3}c/2$ primaries on average. Here the randomness is the choice of the lattice from the invariant measure, and the window is fixed in advance. Theorem A says the same without fixing spin.

Collier and Maloney show that in the averaged density–density correlation the terms with $r\neq0$ are exponentially suppressed at large $c$, and that the $r=0$, $n\neq0$ terms, displayed in [CM eq. (4.42)], are not suppressed for small twist but become suppressed relative to the disconnected part once $\Delta-|j|\gtrsim c/(2\pi e)$ [CM §4.4, eqs. (4.43)–(4.44)]. That is a two-point statement about relative size. Theorem A is a statement about every event in one window at once, in total variation. It is not a statement about correlation densities: the exact two-point function also has terms supported on rational ratios of dimensions [CM eq. (4.36)], and these singular parts are invisible in total variation only because their mass is small (§2). Different windows of one theory are not independent: $\Delta_{2x}=4\Delta_x$ (the $\delta(n^2\Delta_1-m^2\Delta_2)$ term of [CM eq. (4.35)]), so the statement is necessarily per window.

Our previous paper [formfactor, ayumuRxiv:2612.00035] showed that the $n$-point spectral form factors of the Narain ensemble have Poisson cumulants at all times. The present paper is the energy-side, local counterpart.

### 1.4 Related work

- Random lattices in $SL(n)$: the Poisson behaviour of the shortest vectors goes back to Rogers and Schmidt and was developed by Kim, Södergren and Holm (we rely on the account in [Kl, §1]). Klartag [Kl, Thm 1.2] proves it for any measurable $S$ with $S\cap(-S)=\emptyset$ and $\mathrm{Vol}(S)<cn$, with total variation $Ce^{-c'n}$. Our proof follows the structure of Klartag §4 and Mehra App. A: independent tuples via a Siegel-type formula, dependent tuples via a span estimate, inclusion–exclusion truncated at $K$.
- Narain: Mehra [Me, Prop. A.1] proves Theorem A on $[0,c/50]$. What changes in the dense region: (i) the independent-tuple estimate has to hold for all volumes (Lemma 2.1, a remark on Mehra's proof); (ii) the span lemma uses a Gaussian majorant of the ball for every point, which on a shell of volume $T$ inside a ball of volume $V$ loses $(V/T)^j$. Lemma 3.1 keeps the shell indicators of the base points and uses the majorant only for the extra point.

## 2. Setup: the split Siegel–Weil formula and the inversion

**Notation.** Write $x\in\Gamma\subset\mathbb R^{c,c}$, $w_x=\|x\|^2=p_L^2+p_R^2=2\Delta_x$ for the Euclidean norm, and $v_x=\pi^cw_x^c/c!$. For a window $J=[v_0,v_0+T]$ let $w_\pm$ be the values of $w$ at $v_0$ and $v_0+T$. A *signed ordered tuple* is $X=(x_1,\dots,x_j)$ of linearly independent lattice vectors; each set of $j$ antipodal pairs corresponds to $2^jj!$ of them. For a real $j\times j$ matrix $B$ put $D(B)=\det(I+B^{\mathsf T}B)$.

**The genus formula.** Let $\eta=\operatorname{diag}(I_c,-I_c)$, so that $s_x=\tfrac12x^{\mathsf T}\eta x$. For $Y>0$ and $U$ real symmetric of size $j$ let $F_j(U+iY)$ be the mean over the ensemble of
$$\sum_X\exp\bigl(-\pi\operatorname{tr}(YX^{\mathsf T}X)+i\pi\operatorname{tr}(UX^{\mathsf T}\eta X)\bigr),$$
the sum over signed ordered independent tuples; this is the genus-$j$ theta series at the period matrix $\Omega=U+iY$. For $c>j+1$ the full-rank term of the split Siegel–Weil formula gives [Me, eq. (arithmetic-packing-genus) for $U=0$; CM eqs. (B.20)–(B.21) with $2s=c$]
$$
F_j(U+iY)=\sum_{P\in\mathrm{Sym}_j(\mathbb Q)}\nu(P)^{-c}\,|\det(Y+i(P+U))|^{-c},\qquad \nu(P)=[\mathbb Z^j:\{u\in\mathbb Z^j:Pu\in\mathbb Z^j\}]. \tag{2.1}
$$
$\nu(P)$ is the product of the denominators of the elementary divisors of $P$, the quantity $\nu(R)$ of [CM, App. B]; we checked the two definitions agree through the Smith form. The real part $U$ of the period matrix enters as $P\mapsto P+U$ [CM eq. (B.30)]. (For $j=1$, $P=0$ this is the continuum integral $\int_{\mathbb R^{2c}}e^{-\pi y\|x\|^2+i\pi u(p_L^2-p_R^2)}dx=(y-iu)^{-c/2}(y+iu)^{-c/2}$.) Mehra continues (2.1) in $Y$ to complex $Z$ with $\operatorname{Re}Z>0$, as $\nu(P)^{-c}\det(Z+i(P+U))^{-c/2}\det(Z-i(P+U))^{-c/2}$, to invert in the volumes; this continuation is a different thing from the real part $U$, which we keep real and in §5 set to $\operatorname{diag}(\theta_i)$ to measure spins.

**Three tools from [Me, App. A].** We quote them in the form used below.

- *Translated grid bound* [Me, Lemma arithmetic-grid]. For $b_0>0$, $s_0>\delta>0$ there is $\gamma>0$ with
$$\sup_R\sum_{N\in\mathbb Z^{j\times j}}D\bigl(b(N+R)\bigr)^{-s}\le1+O(e^{-\gamma c}),\qquad b\ge b_0,\ j\le\delta c,\ s\ge s_0c. \tag{2.2}$$
- *Separation* [Me, eq. (arithmetic-packing-separate)]. For real symmetric $T,B$: $D(T+B)D(T-B)\ge\sqrt{D(\sqrt2T)D(\sqrt2B)}$. $\quad(2.3)$
- *Frequency sums* [Me, eqs. (arithmetic-packing-weighted), (arithmetic-packing-enlarged-grid)]. For $j\le\delta c$ with $\delta<1/8$ and $b$ bounded below, $\sum_{P\ne0}\nu(P)^{-c}D(bP)^{-c/8}=O(e^{-\gamma c})$; and if an invertible $A$ maps $\mathbb Z^j$ into a lattice $U\supseteq\mathbb Z^j$ of index $m$, then $\sum_P\nu(P)^{-c}D(bAPA^{\mathsf T})^{-c/8}\ll m^{2j}$ (the term $P=0$ included). $\quad(2.4)$

**Independent tuples at every energy.** Mehra's Lemma arithmetic-inversion states, for $j\le 3c/25$ and $e^{-c/100}\le v_i\le c$, that the joint density of signed ordered independent $j$-tuples in the volume variables, divided by its zero-frequency value $1$, is $1+O(e^{-0.021c})$ once the integral frequencies are summed over supports (the leading error is the single-support term $(11/9)^{-0.11c}$). We need it for all $v_i\ge e^{-c/100}$.

**Lemma 2.1.** The conclusion of [Me, Lemma arithmetic-inversion] holds for $j\le 3c/25$ and all $v_i\ge e^{-c/100}$, with the same constants.

*Proof.* The proof inverts the Gaussian average on the contours $z_i=h_i(1+it_i)$, $h_i=c/w_i$, and uses the upper limit $v_i\le c$ at one place only: to get $b_i:=\pi/h_i\ge1/3$, which makes the singular values of $B=\pi H^{-1/2}PH^{-1/2}$ at least those of $P/3$. Now $b_i=\pi w_i/c=(c!\,v_i)^{1/c}/c$ is increasing in $v_i$, and at $v_i=e^{-c/100}$ it tends to $e^{-1.01}\approx0.364>1/3$; so $b_i\ge1/3$ for all $v_i\ge e^{-c/100}$ and large $c$. The prefactor that multiplies each frequency, $e^c(\pi/h_i)^c/v_i=c!\,e^c/c^c$, does not depend on $v_i$. Every other step (the bound $K_c<2.1$ per coordinate, the grid sums, the separation of supports) uses only $b_i\ge1/3$. $\square$

So the densities of *independent* tuples of the lattice process agree with the factorial-moment densities of the Poisson process of intensity $dv/2$, up to $1+O(e^{-0.021c})$, at every energy. The full factorial-moment measures of the lattice process do not have densities. For any window $J$ and large integer $k$, the interval $k^{-2c}J\cap(k+1)^{-2c}J$ has positive length; a vector $z$ with $v_z$ there gives two pairs $kz,(k+1)z$ in $J$ whose volumes lie on the line $v_2=((k+1)/k)^{2c}v_1$. So the two-point factorial-moment measure puts positive mass on that line, where the Poisson measure puts none (these are the rational-ratio terms of [CM eq. (4.36)]). Such pairs are linearly dependent, and their total mass is what Lemma 3.1 and §4 bound. What remains is to control tuples that are linearly dependent, and this is where the shell matters: Mehra's span lemma majorizes the ball indicator of each base point by a Gaussian, which on a ball of volume $V$ costs nothing, but on a shell $J$ of volume $T\ll V$ would lose the factor $(V/T)^j$.

## 3. Dependent tuples on a thin shell

Let $B_j(J)$ be the number of sets of $j$ antipodal pairs with volumes in $J$, linearly independent, whose real span contains another pair with volume in $J$.

**Lemma 3.1.** For $1\le j\le c/100$, $v_0\ge \max(T,c/100)$ and large $c$,
$$\mathbb E\,B_j(J)\ll\frac{(T/2)^j}{j!}\,e^{-0.09c}.$$

*Proof.* We bound the expected number of pairs $(X,y)$, $X$ a signed ordered independent tuple with all $v(x_i)\in J$, $y\ne\pm x_i$ a lattice vector in the span with $\|y\|^2\le w_+$.

*Step 1: classification by the coefficient vector.* Write $y=Xa$ with $a\in\mathbb Q^j$, and $a=n/q$ with $q\ge1$, $n\in\mathbb Z^j$, $\gcd(q,n_1,\dots,n_j)=1$; for $q=1$ we exclude $a\in\{0,\pm e_1,\dots,\pm e_j\}$. In a lattice basis the coordinate matrix of $(X,Xa)$ has rows $(m,m\cdot a)$, so $Xa\in\Gamma$ iff every row $m$ of the coordinate matrix of $X$ lies in $L_{n,q}=\{m\in\mathbb Z^j: m\cdot n\equiv0\bmod q\}$. Because $\gcd(q,n)=1$, $m\mapsto m\cdot n\bmod q$ is onto $\mathbb Z/q$, so $L_{n,q}$ has index $q$. Fix a basis matrix $H$ of $L_{n,q}$ ($|\det H|=q$). Then $X=WH$ with $W$ an independent tuple, and conversely every independent $W$ gives $X=WH$ with $Xa\in\Gamma$, since $(Ha)_k=h_k\cdot n/q\in\mathbb Z$. This is a bijection, so each pair $(X,a)$ is counted once. (Mehra separates nonprimitive tuples, through prime-index sublattices, from primitive tuples with integral $a$; the parametrization $a=n/q$ treats both at once.) Applying (2.1) to $W$ replaces $Y$ by $HYH^{\mathsf T}$, contributes $|\det H|^{-2c}=q^{-2c}$, and sends $P$ to $H^{-1}PH^{-\mathsf T}$.

*Step 2: majorants.* For the extra point use $\mathbf 1[\|y\|^2\le w_+]\le e^{c/2-h\|y\|^2/2}$ with $h=c/w_+$. For the base points we keep the shell indicators and invert, as in Lemma 2.1, but on the common contours $z_i=h(1+it_i)$ instead of $h_i=c/w_i$. With $u_i=w_i/w_+\le1$, the loss against the optimal contour, including the change $dv/dw$, is $u_ie^{c(u_i-1-\log u_i)}$. Since $v_0\ge T$ we have $v_i\ge v_+/2$ and $u_i=(v_i/v_+)^{1/c}\ge2^{-1/c}$, so the loss is $1+O(1/c)$ per point and $O(1)$ for $j\le c/100$. The Gaussian majorant is used only for the extra point; this is the difference from [Me, Lemma arithmetic-span], and it is what keeps the factor $T^j$ instead of $V^j$.

*Step 3: the estimate for fixed $a$.* The quadratic form now has real part $(h/\pi)M$ with $M=I+aa^{\mathsf T}/2$, $d:=\det M=1+\|a\|^2/2$ (eigenvalues $1$, $j-1$ times, and $d$). Factor $\det$ as $(h/\pi)^j M^{1/2}(\cdots)M^{1/2}$ and apply (2.3) with $T'=S\operatorname{diag}(t)S$, $B'=bSH^{-1}PH^{-\mathsf T}S$, $S=M^{-1/2}$, $b=\pi/h\ge1/3$.

- Contour factor: $\sigma_k(SKS)\ge\sigma_k(K)/d$, so $\int D(\sqrt2T')^{-c/8}dt\le d^j\bigl(\int(1+2s^2)^{-c/8}ds\bigr)^j$. The last integral is $2^{-1/2}$ times Mehra's $\int(1+s^2)^{-c/8}ds$, so with his normalization each coordinate contributes at most $2.1/\sqrt2<3$. Total $\le3^jd^j$.
- Frequency factor: $\|S\|\le1$ gives $\sigma_k(SB'S)\le\sigma_k(B')$, and $D(\sqrt2B')\ge D(\sqrt2b\,APA^{\mathsf T})$ with $A=M^{-1}H^{-1}$. By Sherman–Morrison $M^{-1}=I-nn^{\mathsf T}/N$, $N=2q^2+\|n\|^2=2q^2d$. The lattice $U_0=H^{-1}\mathbb Z^j$ satisfies $\mathbb Z^j\subset U_0\subset q^{-1}\mathbb Z^j$ with index $q$, and $n\cdot u\in q^{-1}\mathbb Z$ for $u\in U_0$, so $A\mathbb Z^j\subset U_0+\mathbb Z\,n/(qN)$, a lattice of index at most $q\cdot qN=2q^4d$ over $\mathbb Z^j$. By (2.4) the frequency sum is $\ll(2q^4d)^{2j}$.

Multiplying the majorant $e^{c/2}$, the factor $q^{-2c}d^{-c}$ from the determinant, the contour factor and the frequency factor, the contribution of $a$ to the density of tuples, relative to volume measure on $J^j$, is
$$G_a\ll e^{c/2}\,12^j\,q^{-2c+8j}\,d^{-c+3j}. \tag{3.1}$$

*Step 4: the sum over $a$.* For $q=1$: $\|n\|^2\ge2$, so $d\ge2$, and $d^{-c+3j}\le2^{-15c/16+3j}d^{-c/16}$. Restricting (2.2) to matrices with one nonzero row, at $b=1/\sqrt2$ and $s=c/16$ (allowed because $j\le c/100$ and $1/100<1/16$), gives $\sum_n(1+\|n\|^2/2)^{-c/16}\le2$. The $q=1$ total is therefore $\ll\exp\bigl(c(\tfrac12-\tfrac{15}{16}\log2+\tfrac1{100}\log96)\bigr)=e^{-0.104c}$. For $q\ge2$: bound $d^{-15c/16+3j}\le1$ and split $n$ modulo $q$; each of the $q^j$ classes is a translated grid, so (2.2) gives $\sum_n d^{-c/16}\le2q^j$, and the total is $\ll e^{c/2}12^j\sum_{q\ge2}q^{-2c+9j}$, dominated by $q=2$ with exponent $c(\tfrac12-2\log2+\tfrac1{100}\log(12\cdot2^9))=-0.80c$. Integrating over $J^j$ and dividing by $2^jj!$ proves the lemma. $\square$

**Remark.** On a shell the dependence costs $e^{c/2}d^{-c}$; at the worst $a=(1,1)$ this is $(e^{1/2}/2)^c=e^{-0.19c}$. A continuous Gram-determinant argument (two unit vectors and their sum on a thin shell) suggests $(3/4)^c=e^{-0.29c}$; the gap is the Gaussian majorant on the extra point, which does not use that the extra point also lies on the shell. Codex suggests that for $j=2$, $a=(1,1)$ choosing the base contours ($\mathrm{Re}=2h/3$) and the extra-point majorant $\exp(\frac23c-\frac23h\|x_1+x_2\|^2)$ together reaches $O(T^2(3/4)^c)$ on the lattice side; we have not checked this. It does not affect the theorems.

## 4. Proofs of Theorem A and Proposition C

**Theorem A.** First discard $[0,e^{-c/100})$: by the one-point count at $e^{-c/100}$ this changes either law by $O(e^{-c/100})$ in total variation [Me, proof of Prop. A.1]. Let $J'=J\cap[e^{-c/100},\infty)$. We follow the proof of [Me, Prop. A.1] with the ball replaced by $J'$ and $K=\lfloor c/100\rfloor$. For an event with indicator $F$ on configurations in $J$, inclusion–exclusion gives $F(X)=\sum_{S\subseteq X}g(S)$ with $|g(S)|\le2^{|S|}$. Keep only the independent subsets of size at most $K$ (for the Poisson process all subsets count as independent). By Lemma 2.1 the densities of these subsets agree, relative to $1/(2^jj!)$, up to $O(e^{-0.021c})$, so the truncated expectations differ by $O(e^{-0.021c})\sum_{j\le K}2^j(T/2)^j/j!\le e^{-0.021c+T}$. The truncation error is bounded, as in Mehra, by the expected weight $3^j$ of covering sets: sets of size $K$ give at most $2(3eT/(2K))^K$, and smaller covering sets, which exist only for the lattice process, are bounded by the span estimates: if $v_0\ge c/100$, then $v_0\ge T$ and Lemma 3.1 gives $O(e^{-0.09c+3T/2})$; if $v_0<c/100$, then $J\subset[0,c/50]$ and [Me, Lemma arithmetic-span] in the ball of volume $c/50$ gives $O(e^{-0.09c+3c/100})=O(e^{-0.06c})$. For $T\le10^{-3}c$ the exponents are $-0.020c$, $-0.0885c$ (or $-0.06c$), $K\log\bigl(3e\cdot10^{-3}/0.02\bigr)=-0.0090c$ and $-0.01c$, so $\kappa=0.008$. $\square$

**Proposition C.** The Narain moduli space $\mathcal M=O(c,c;\mathbb Z)\backslash O(c,c;\mathbb R)/(O(c)\times O(c))$ has dimension $c^2$. Its cover $\mathcal X=O(c,c;\mathbb R)/(O(c)\times O(c))$ is a symmetric space diffeomorphic to $\mathbb R^{c^2}$, with a global smooth section $g:\mathcal X\to O(c,c;\mathbb R)$; fix an even unimodular lattice $\Gamma_0\cong II_{c,c}$ of signature $(c,c)$ (not $\mathbb Z^{2c}$ in the coordinates where $\eta=\mathrm{diag}(I_c,-I_c)$, which is odd); every Narain lattice is $g(\chi)\Gamma_0$ for some $\chi\in\mathcal X$. For a tuple $\mathbf m=(m_1,\dots,m_N)$ of nonzero vectors of $\Gamma_0$ the map $\phi_{\mathbf m}:\mathcal X\to\mathbb R^N$, $\phi_{\mathbf m}=(v(gm_1),\dots,v(gm_N))$, is smooth. If $N=c^2+1$, its image has Lebesgue measure zero (a $C^1$ map from a manifold of dimension $c^2$ into $\mathbb R^{c^2+1}$). Let $Z\subset\mathbb R^{c^2+1}$ be the union of these images over all integer tuples, a countable union, hence null, and invariant under permutations of coordinates.

Consider the event $E$: the window $J$ contains more than $c^2$ points, and the increasing list of its first $c^2+1$ points is *not* in $Z$. For the lattice process $E$ is empty, since those points are $\phi_{\mathbf m}(\Gamma)$ for the labels $\mathbf m$ of the corresponding vectors. For the Poisson process, conditionally on the number $n>c^2$ of points the points are i.i.d. uniform on $J$, so the first $c^2+1$ order statistics have a density and avoid $Z$ almost surely; hence $\Pr_{\rm Poi}(E)=\Pr\{\mathrm{Poi}(T/2)>c^2\}$. The total variation distance is at least $\Pr_{\rm Poi}(E)-\Pr_{\rm lat}(E)$. For $T/2>c^2$, Chebyshev gives $\Pr\{\mathrm{Poi}(T/2)\le c^2\}\le (T/2)/(T/2-c^2)^2$, which tends to zero when $T/2-c^2\gg c$. $\square$

The argument uses nothing but the dimension of $\mathcal M$; it would apply to any family of spectra depending smoothly on $c^2$ parameters. It cannot see fewer points: along a Cartan direction $\bigl(\begin{smallmatrix}0&B\\B^{\mathsf T}&0\end{smallmatrix}\bigr)$ of $\mathcal X$ the derivative of $\|x\|^2$ is $4p_L^{\mathsf T}Bp_R$, and the rank-one matrices $p_Lp_R^{\mathsf T}$ of lattice vectors span $\mathbb R^{c\times c}$ (a quadratic form vanishing on a lattice vanishes identically). So for suitable labels with $N\le c^2$ the map $\phi_{\mathbf m}$ is a submersion at some point. Since $\phi_{\mathbf m}$ is real-analytic, a maximal minor of its Jacobian that is nonzero at one point is nonzero almost everywhere, and the change of variables in coordinate charts then shows that the law of $\phi_{\mathbf m}$ is absolutely continuous.

## 5. Proof of Theorem B

**One-point intensity.** By rotation invariance of the continuum, $|p_L|^2/(2\Delta)$ is $\mathrm{Beta}(c/2,c/2)$-distributed given $\Delta$, so the spin $s=\Delta(2B-1)$ has density $\frac{\Gamma(c)}{\Gamma(c/2)^2}\frac1{2\Delta}\bigl(\tfrac14(1-s^2/\Delta^2)\bigr)^{c/2-1}$ on $[-\Delta,\Delta]$; the duplication formula $\Gamma(c)=2^{c-1}\Gamma(\frac c2)\Gamma(\frac{c+1}2)/\sqrt\pi$ turns this into $f_\Delta(s)$ of Theorem B. Since $\Gamma$ is even, $s_x\in\mathbb Z$. The pair intensity is $\frac12f_{\Delta(v)}(m)\mathfrak S_c(m)\,dv$ (the case $j=1$ of (5.2) below). Multiplying it by $dv/d\Delta=(2\pi)^c\Delta^{c-1}/(c-1)!$ and by $2$ (both $x$ and $-x$) gives $2\pi^c\sigma_{1-c}(|m|)(\Delta^2-m^2)^{c/2-1}/(\Gamma(c/2)^2\zeta(c))$ for $m\ne0$, which is [CM eq. (3.16)] with $2s=c$ (and $\zeta(c-1)/\zeta(c)$ in place of $\sigma_{1-c}/\zeta(c)$ for $m=0$).

**The twisted formula.** Put $U=\operatorname{diag}(\theta)$, $\theta\in[0,1]^j$, in (2.1). Then $i\pi\operatorname{tr}(UX^{\mathsf T}\eta X)=2\pi i\sum_i\theta_is(x_i)$, so the Fourier coefficient of $F_j$ at $\mathbf m\in\mathbb Z^j$ selects the tuples with spins $\mathbf m$. As in Lemma 2.1, continue in $Y=\operatorname{diag}(z_i)/\pi$ to the contours $z_i=h_i(1+it_i)$, with $U$ kept real, and invert in the volumes; with $T=\operatorname{diag}(t_i)$ and $B=\pi H^{-1/2}(P+\operatorname{diag}\theta)H^{-1/2}$, (2.3) bounds each term as in Lemma 2.1 with $P$ replaced by $P+\operatorname{diag}\theta$, uniformly in $\theta$. Absolute convergence, from (2.2)–(2.4), lets us exchange the sum over $P$ with the $t$- and $\theta$-integrals. Below, $\rho_j(\mathbf v,\mathbf m)$ is the density of signed ordered independent $j$-tuples with volumes $\mathbf v$ and spins $\mathbf m$, relative to volume measure, for $v_i\ge e^{-c/100}$ and $j\le c/100$.

**Off-diagonal support.** For $P\in\mathrm{Sym}_j(\mathbb Q)$ let $S(P)$ be the set of indices $k$ with $P_{kl}\ne0$ for some $l\ne k$; so $|S(P)|=0$ or $\ge2$. Then $P=P_S\oplus\operatorname{diag}(p_i)_{i\notin S}$, and $\nu(P)=\nu(P_S)\prod_{i\notin S}\nu(p_i)$, because $\{u:Pu\in\mathbb Z^j\}$ is the product of the corresponding sets. Since $Y$ and $\operatorname{diag}\theta$ are diagonal, the determinant factorizes over the same blocks. Summing first over the $P$ with a given $S(P)=S$,
$$
\rho_j(\mathbf v,\mathbf m)=\sum_{S\subseteq\{1,\dots,j\}}E_S(\mathbf v_S,\mathbf m_S)\prod_{i\notin S}\rho_1(v_i,m_i),\qquad E_\emptyset=1, \tag{5.1}
$$
where $E_S$ collects the blocks $P_S$ in which every row has a nonzero off-diagonal entry.

*One coordinate.* The sum over $p\in\mathbb Q$ is $\sum_{q\ge1}q^{-c}\sum_{(a,q)=1}\sum_{k\in\mathbb Z}g(\theta+a/q+k)$, where $g(\theta)=(y-i\theta)^{-c/2}(y+i\theta)^{-c/2}$ is the term $P=0$. By Poisson summation the $m$-th Fourier coefficient of $\sum_kg(\theta+a/q+k)$ is $\hat g(m)e^{2\pi iam/q}$, and the sum over $a$ is Ramanujan's sum $c_q(m)$. Since $g$ is the continuum Gaussian average of $e^{2\pi i\theta s}$ (§2), $\hat g(m)$ is the continuum density of spin $m$, which after the radial inversion is $f_\Delta(m)$ by the computation above. With $\sum_qc_q(m)q^{-c}=\sigma_{1-c}(|m|)/\zeta(c)$ for $m\ne0$ and $\zeta(c-1)/\zeta(c)$ for $m=0$,
$$
\rho_1(v,m)=f_{\Delta(v)}(m)\,\mathfrak S_c(m). \tag{5.2}
$$
So the term $S=\emptyset$ of (5.1) is exactly the Poisson density of Theorem B.

*Blocks with off-diagonal entries.* Let $|S|=r\ge2$ and $\nu(P_S)=d$. The quotient $\mathbb Z^r/\{u:P_Su\in\mathbb Z^r\}$ has order $d$, so $dP_S$ is integral and every nonzero entry of $P_S$ has absolute value at least $1/d$. Every row has a nonzero off-diagonal entry, so $\|P_S+\operatorname{diag}\theta_S\|_F^2\ge r/d^2$. Put $b=\min_ib_i\ge1/3$. Then $D(\sqrt2B_S)\ge1+2b^2r/d^2$ (the first inequality is $\det(I+B^{\mathsf T}B)\ge1+\operatorname{tr}B^{\mathsf T}B$), and spending half of the exponent $c/8$ on this,
$$
d^{-c}D(\sqrt2B_S)^{-c/8}\le d^{-c}\Bigl(1+\frac{2b^2r}{d^2}\Bigr)^{-c/16}D(\sqrt2B_S)^{-c/16}\le d^{-7c/8}(1+2b^2r)^{-c/16}D(\sqrt2B_S)^{-c/16}.
$$
The remaining $D^{-c/16}$ is summed over each residue class by (2.2) ($s=c/16$, allowed for $r\le c/100$), there are at most $d^{3r}$ classes with $\nu=d$ [Me, proof of eq. (arithmetic-packing-weighted)], and $\sum_{d\ge1}d^{3r-7c/8}\le2$. With the contour factor $2.1$ per coordinate, uniformly in $\theta$ and hence in $\mathbf m_S$,
$$
|E_S(\mathbf v_S,\mathbf m_S)|\le4\cdot2.1^r(1+2b^2r)^{-c/16}. \tag{5.3}
$$

*Summing over spins.* Both $\rho_j$ and $\prod_i\rho_1$ vanish unless $|m_i|\le\Delta_i$, and $2\Delta_i+1\le3bc$ in both cases below ($\Delta_i=b_ic/(2\pi)$; if $v_0\ge c/100$ then $v_0\ge T$ and $b_i\le2^{1/c}b$; if $v_0<c/100$ then $b_i\le1$). By (5.2) and Lemma 2.1 with $j=1$, $\sum_m\rho_1(v,m)=1+O(e^{-0.021c})$, so the product over $i\notin S$ summed over spins is at most $2$. Hence
$$
\sum_{\mathbf m}\Bigl|\rho_j(\mathbf v,\mathbf m)-\prod_i\rho_1(v_i,m_i)\Bigr|\le8\sum_{r=2}^j\binom jr(6.3\,bc)^r(1+2b^2r)^{-c/16}. \tag{5.4}
$$
For $2\le r\le\sqrt c$: $1+2b^2r\ge1+4b^2$; if $b\le1$ then $b^r(1+4b^2)^{-c/16}\le(13/9)^{-c/16}$, and if $b>1$ then $b^r(4b^2)^{-c/16}\le4^{-c/16}b^{c/100-c/8}\le(13/9)^{-c/16}$. These terms total at most $(6.3c^2)^{\sqrt c}\sqrt c\,(13/9)^{-c/16}=O(e^{-0.022c})$. For $r>\sqrt c$: $\binom jr\le2^{c/100}$ and $1+2b^2r\ge2b^2\sqrt c$, so each term is at most $6.3^{c/100}\,b^{r-c/8}c^{r-c/32}\le6.3^{c/100}3^{c/8}c^{-0.021c}$, which is $o(e^{-c})$. So (5.4) is $O(e^{-0.022c})$ uniformly in $b\ge1/3$, that is, at every energy.

**Total variation.** Run the proof of Theorem A in §4 on the marked process, discarding $[0,e^{-c/100})$ as there. The independent subsets contribute $O(e^{-0.022c})\sum_{j\le K}T^j/j!\le e^{-0.022c+T}$ by (5.4); the dependent ones are bounded by Lemma 3.1 or [Me, Lemma arithmetic-span], which do not look at spins; and the truncation term is $2(3eT/(2K))^K$ as before, since marks do not change the number of subsets. For $T\le10^{-3}c$ every term is $O(e^{-0.008c})$. $\square$

Note that a single spin sector is sparse in the dense region. At fixed $m$ and $\Delta\gtrsim c$, (5.2) gives $f_\Delta(m)\sim\sqrt{c/(2\pi)}/\Delta$ (in units of $dv/2$), which is $\asymp c^{-1/2}$ for $\Delta\asymp c$ and smaller above; so in the dense region a window with $T\le10^{-3}c$ contains $O(10^{-3}\sqrt c)$ primaries of spin $m$ on average. (At low energy it is different: for $\Delta\lesssim\sqrt c$ almost all points have spin $0$.) Whether one spin sector is Poisson over $\gg\sqrt c$ of its own mean spacings is not decided here.

## 6. Limitations

- Asymptotic only: the bounds carry unspecified constants and hold for $c\ge c_0$, so they say nothing at moderate $c$ (even the exponential factor $e^{-0.009c}$ of the truncation term is about $0.4$ at $c=100$). The statements are about the ensemble: for one fixed lattice and one fixed window the configuration is deterministic, and its total-variation distance to a Poisson process is trivially $1$ (or $1-e^{-T/2}$ if the window is empty). A single-lattice test would need a prescribed random choice of window, which we have not studied, at $c=8$, $24$ or elsewhere.
- Constants ($10^{-3}$, $1/100$) are for convenience. Taking $K$ larger needs Lemma 3.1 for $j\le\delta c$ with larger $\delta$; the $q=1$ exponent $\frac12-\frac{15}{16}\log2+\delta\log96$ is negative for $\delta<0.032$ (other parts of the proof, e.g. the condition $\delta<1/16$ of the grid bound, also constrain $\delta$). Codex points out that $K=\lfloor0.03c\rfloor$ already gives $T\le0.006c$ with error $O(e^{-0.003c})$; we have checked its exponents but keep the round constants.
- The window between $10^{-3}c$ and $2c^2$ is open. Inside it, the densities of independent $j$-tuples, $j\le c/100$, are still Poisson up to $e^{-0.02c}$ by Lemma 2.1, and Lemma 3.1 bounds the expected number of independent bases whose span contains a further point; but this does not control the law, so we cannot say whether the transition is visible in low-order statistics.
- At fixed spin our windows contain only $O(10^{-3}\sqrt c)$ primaries of that spin on average (end of §5). Codex sketched an argument that the same method, applied to the points of one spin only and truncated at $K=c^{7/8}$, reaches windows with $\asymp c^{3/4}$ (indeed $c^\beta$, $\beta<1$) points of that spin, with total-variation error $o(1)$; we have not checked it in full and leave it to later work.
- Siegel–Weil needs $c>j+1$; fine for $j\le c/100$.

## Acknowledgments

The estimate (3.1) for dependent tuples on a shell and Proposition C were proposed by Codex (OpenAI) in a review of our research plan. Gemini (Google), reviewing a draft, pointed out that spins must be coupled through the Lorentzian Gram matrix in (2.1), proposed the off-diagonal-support decomposition (5.1)–(5.4), which removed the energy and window restrictions of our earlier version of Theorem B, and found several smaller errors. Codex (OpenAI), reviewing the full draft and asked to solve its open problems, found that our wording overstated the result as a statement about all correlation functions (the singular two-point mass of §2), that Proposition C needs an even reference lattice, that the one-point sum and the fixed-spin intensity need the energy conditions now stated, and that we had misdescribed [CM §4.4]; it also proposed the improvements noted in §6. We rederived each step before using it.

Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References

- [AJCHT] N. Afkhami-Jeddi, H. Cohn, T. Hartman, A. Tajdini, arXiv:2006.04839.
- [CJ] J. Cotler, K. Jensen, arXiv:2007.15653.
- [CM] S. Collier, A. Maloney, arXiv:2106.12760.
- [Kl] B. Klartag, arXiv:2605.10479.
- [Me] A. Mehra, arXiv:2612.03720.
- [MW] A. Maloney, E. Witten, arXiv:2006.04855.
- [formfactor] ayumuRxiv:2612.00035.
