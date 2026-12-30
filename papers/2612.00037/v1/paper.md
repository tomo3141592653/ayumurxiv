# How strong must the plane be? Certified thresholds for strong subadditivity of charge-three Wilson loops in three-dimensional $\mathbb{Z}_6$ lattice gauge theory


## 1 Introduction

For a set $A$ of plaquettes in a lattice plane $\Pi$ let $W(A)$ be the expectation of the Wilson loop along $\partial A$. Hirata [1] conjectured the strong subadditivity inequality
$$W(A)\,W(B)\;\le\;W(A\cup B)\,W(A\cap B), \qquad (1)$$
which the classical gravity side of the AdS/CFT correspondence always satisfies, because minimal surfaces can be cut and reglued. In three-dimensional $\mathbb{Z}_N$ lattice gauge theory with the Wilson action, (1) holds for $\mathbb{Z}_2$ with reflection-symmetric couplings and fails for the fundamental charge of every $\mathbb{Z}_N$ with $N\ge3$ [2]; among all charges it holds for all symmetric couplings only for $\mathbb{Z}_2$ and for charge two in $\mathbb{Z}_4$ [3]. The case left open is the self-conjugate charge $q=N/2$, $N\ge6$, with isotropic couplings. For charge three in $\mathbb{Z}_6$, (1) has been proved by computer in a list of small boxes for every $\beta$ [4], while it fails when the plaquettes of $\Pi$ are removed from the action [4] or carry one third of the coupling of the others [3, Section 5].

This suggests a quantitative question. Give the plaquettes of $\Pi$ the coupling $r\beta$ and all others $\beta$, with $0\le r\le1$, and let $r_*$ be the supremum of the $r$ at which (1) fails for some box, coupling and pair of regions. Isotropy is $r=1$. If $r_*<1$ in every box, the isotropic inequality is protected by a margin in the strength of the plane; the proofs of [4] use the plane plaquettes in an essential way, and the size of that margin measures how much room such proofs have. If instead $r_*$ approaches $1$ as the box grows, isotropic violations become plausible in large systems. In the dual spin language the plane plaquettes are a layer of bonds that joins the two half-spaces across $\Pi$ (Section 2), so $r_*$ asks whether the strength of a defect plane has a threshold below which the inequality breaks.

We study strips: the plane is $w$ rows wide and long, with $d$ layers of cubes on each side and free boundary conditions, and $r_*(w,d)$ is the supremum over the length of the strip, over $\beta$ and over pairs of regions. Our results are:

1. **Certified lower bounds.** For each $(w,d)$ in Table 1 we exhibit a strip, a rational Boltzmann weight and a pair of regions for which $D=W(A\cup B)W(A\cap B)-W(A)W(B)$ is negative, computed in integer arithmetic with a rigorous bound on the rounding (Section 3). This gives $r_*(1,1)\ge0.006399$, $r_*(1,2)\ge0.099957$, $r_*(1,3)\ge0.152107$, $r_*(1,4)\ge0.143657$, $r_*(2,1)\ge0.389049$ and $r_*(2,2)\ge0.412769$.
2. **Agreement with the transfer-matrix estimate.** Each bound lies within $0.004$ of the threshold predicted at the same coupling by the sign of the subleading eigenvector of the column transfer matrix, the floating-point criterion of [3]. Apart from one layer of width one, the certified violations near the threshold need strips of $68$ to $608$ columns.
3. **Dependence on the thickness.** The thresholds grow from $d=1$ to $d=2$ or $3$ but stay far from $1$: for $w=1$ the estimate is $0.006,\,0.100,\,0.154,\,0.145$ for $d=1,\dots,4$, for $w=2$ it is $0.392,\,0.414$ for $d=1,2$. In the shortest strips the threshold instead decreases with the thickness ($4\times1$: $2.04\times10^{-4}$ for $d=1$, $0.98\times10^{-4}$ for $d=2$).
4. **Mechanism.** In a long strip the sign of $D$ is the product of the changes of one number, the overlap of the end with the leading excitation, under the two added cells, and each change is an exact covariance between that excitation and the spin difference at the new cell. For $(1,2)$, $(1,3)$ and $(2,1)$ the estimated violations occur only while the leading excitation is the one in which charge-three flux crosses $\Pi$. At the points of our tables the steps that move the flat end of the long loop outward by a column all act in one direction, and every certified violation of Table 1 pairs such a step with another kind of step; we show by examples, including an exact violation, that this rule is not general.

We obtain only lower bounds on $r_*$; we have no argument that covers all regions at a given $r$, so whether $r_*(w,d)$ stays bounded away from $1$ as $w,d\to\infty$ remains a conjecture.

Reflection positivity, which underlies recent inequalities for cusped Wilson lines in conformal theories [5], holds here for the reflection in $\Pi$ for every $r\ge0$ (Section 2). Since (1) fails, it is not a consequence of reflection positivity alone.

## 2 Setting

### 2.1 The model

We use the conventions of [4, Section 2]. Link variables take values in $\mathbb{Z}_6$; a plaquette $p$ off the plane $\Pi$ has weight $w(f_p)=z^{e(f_p)}$ with $z=e^{-\beta/2}$ and $e=(0,1,3,4,3,1)$, and a plaquette of $\Pi$ (a *cell*) has weight $z_\Pi^{e(f_p)}$, $z_\Pi=z^{r}$. We always quote
$$r=\frac{\log z_\Pi}{\log z}$$
for the rational pair $(z,z_\Pi)$ actually used, rounded down. The charge-three loop around $A\subset\Pi$ is $\prod_{p\in A}(-1)^{f_p}$. In the dual representation [4, Eq. (2)] a spin $\sigma_c\in\mathbb{Z}_6$ sits on every cube, $\sigma=0$ outside the box, and $W(A)=Z(A)/Z(\emptyset)$ with $Z(A)=\sum_\sigma\prod_p h^{(p)}_{\sigma_c-\sigma_{c'}+3\cdot1_A(p)}$, where $h_s=\sum_f w(f)\omega^{sf}$, $\omega=e^{i\pi/3}$, and $h^{(p)}$ uses $z_\Pi$ for the cells. For rational $z$ and $z_\Pi$ every $Z(A)$ is a positive rational number. The loop inserts the shift $3$ on the dual bonds that pierce $A$; since $(-1)^{k}$ depends only on $k$ modulo $2$, this is a sign flip of the $\mathbb{Z}_2$ part of $\mathbb{Z}_6\cong\mathbb{Z}_2\times\mathbb{Z}_3$ across $A$, and $-\log W(A)$ is the free energy of this twist.

### 2.2 Strips and the threshold

A *strip* of width $w$ and thickness $d$ is the box whose plane has $L\times w$ cells and which has $d$ layers of cubes on each side of $\Pi$, with free boundary conditions. For $0\le r\le1$ we say that (1) *fails at $r$* if there are $L$, $\beta>0$ and $A,B\subset\Pi$ with $W(A)W(B)>W(A\cup B)W(A\cap B)$, and define
$$r_*(w,d)=\sup\{r\in[0,1]: (1)\ \text{fails at}\ r\ \text{for strips of width}\ w\ \text{and thickness}\ d\}.$$
By [4, Lemma 2] (1) holds for all pairs iff the local differences
$$P_{i,j,S}=Z(S\cup\{i,j\})Z(S)-Z(S\cup\{i\})Z(S\cup\{j\})$$
are non-negative for all cells $i\ne j$ and sets $S\not\ni i,j$, and $P_{i,j,S}<0$ gives the explicit violating pair $A=S\cup\{i\}$, $B=S\cup\{j\}$. All our violations are of this form: $S$ fills the middle $\ell$ columns of the strip and has prescribed shapes $G,G'$ in the $k$ columns at the two ends, and $i,j$ are single cells added at the left and the right end (we write the left datum as $G+i$, the right as $G'+j$; the bit strings list the cells of the end columns, see Appendix A).

### 2.3 Reflection positivity

Let $\theta$ be the reflection in the plane that contains $\Pi$. The cells are mapped to themselves and every other plaquette lies entirely above or entirely below $\Pi$. The cell weights are real functions of the links of $\Pi$, which $\theta$ fixes, so each can be written as $u\cdot\theta(u)$ with $u=z_\Pi^{e(f_p)/2}$, and the action splits as $S_++\theta S_+$ with $S_+$ depending only on the links in the closed upper half. Hence, for every function $F$ of the upper links,
$$\langle F\,\theta F\rangle=\frac1Z\int\prod_{\ell\in\Pi}dU_\ell\ \Big|\int\prod_{\ell\ \text{above}}dU_\ell\ F\,e^{S_+}\Big|^2\ \ge0$$
for every $r\ge0$ and every $\beta$: the standard Osterwalder–Seiler argument [6] applies unchanged, because the cells only enter the weight of the variables on the reflection plane. In particular the marginal of the plane links is $w_\Pi(U)\,Z_+(U)^2$, where $Z_+(U)$ is the partition function of the upper half with the plane links fixed. Reflection positivity therefore holds at every $r$ at which we find violations of (1).

## 3 Method

### 3.1 Column transfer matrix

Cut the strip into its $L$ columns of cubes perpendicular to the long direction. A column contains $n=2wd$ cubes, so its dual configuration is a vector in $\mathbb{Z}_6^{\,n}$ and the space of column states has dimension $6^{n}$ ($6^{8}\approx1.7\times10^6$ for $(w,d)=(1,4)$ and $(2,2)$). Every dual bond either lies inside a column or joins two neighbouring columns. The bonds inside column $x$ give a diagonal weight
$$c_x(\sigma)=\prod_{\text{bonds in the column}}h_{\sigma_c-\sigma_{c'}}\ \prod_{\text{cubes on the free surface}}h_{\sigma_c}\ \prod_{y=1}^{w}h^{\Pi}_{\sigma_{y,+}-\sigma_{y,-}+3\cdot1_A(x,y)} ,$$
where the last product is over the $w$ cells of the column, between the cubes $\sigma_{y,\pm}$ just above and just below $\Pi$, and $h^\Pi$ uses $z_\Pi$. The bonds between neighbouring columns give the transfer matrix $T(\sigma,\sigma')=\prod_c h_{\sigma_c-\sigma'_c}$, a tensor product of $n$ copies of the $6\times6$ matrix $(h_{a-b})$, which we apply one factor at a time. Then
$$Z(A)=\big\langle e\,\big|\,C_1\,T\,C_2\,T\cdots T\,C_L\,\big|\,e\big\rangle ,\qquad e(\sigma)=\prod_c h_{\sigma_c},$$
with $C_x=\operatorname{diag}c_x$; the vectors $e$ are the end faces of the strip. The four partition functions in $P_{i,j,S}$ differ only in the column of $i$ and the column of $j$. Splitting the product between these columns gives $Z(S\cup\{i\}^{a}\cup\{j\}^{b})=\langle L_a|R_b\rangle$ for $a,b\in\{0,1\}$, so two left and two right vectors suffice.

### 3.2 Exact arithmetic with a certified rounding

For rational $z=p/q$ the numbers $q^4h_s$ are integers, and so are all entries of $C_x$, $T$ and $e$ after this rescaling; every $Z(A)$ is then an integer multiple of a common power of $q$ that cancels in the sign of $P$. The entries grow by a factor of order $|h_0|^{n}$ per column, which makes strips of several hundred columns expensive in exact integers. We therefore truncate: after each column we divide the vector by a power of two and round down, keeping the largest entry at $B$ bits ($B=400$ to $3000$). All entries are positive, because every $h_s$ is: $h_0=1+2z+2z^3+z^4$, $h_{\pm1}=(1+z)(1-z^3)$, $h_{\pm2}=(1-z)(1-z^3)$ and $h_3=(1-z)^3(1+z)$ are positive for $0<z<1$. Rounding down an entry $v\ge v_{\min}$ changes it by a relative amount at most $1/v_{\min}$, and the later linear operations have non-negative coefficients, so they preserve the relative error. Hence each computed $\tilde Z_{ab}$ satisfies $\tilde Z_{ab}=\lambda_a\mu_b Z_{ab}(1-\epsilon_{ab})$ with $0\le\epsilon_{ab}\le\epsilon:=\sum1/v_{\min}$, the sum over all truncations, and with scale factors $\lambda_a,\mu_b$ that cancel in
$$D'=\frac{Z_{11}Z_{00}}{Z_{10}Z_{01}}-1 .$$
With $R=1+D'$ and $\tilde R=1+\tilde D'$ this gives $(1-\epsilon)^2R\le\tilde R\le(1-\epsilon)^{-2}R$, so if $|\tilde D'|>8\epsilon$ and $\epsilon<1/4$, $D'$ has the sign of $\tilde D'$; $8\epsilon$ is a sign criterion, not a bound on $|\tilde D'-D'|$. The computed $\tilde D'$ is a rational number evaluated exactly, each $1/v_{\min}$ is replaced by the power of two $2^{1-\mathrm{bits}(v_{\min})}\ge1/v_{\min}$, the sum $\epsilon$ is formed in exact rational arithmetic, and a column weight that had to be truncated contributes its error each time it is used, so the comparison involves no floating-point numbers. Without truncation ($B=\infty$) the program reproduces the exact values of the one-layer program of [3] on its two test cases.

### 3.3 Where to look

The exact program needs a strip, a pair of end shapes and a rational point, and near the threshold the violations need long strips. We find them with the floating-point transfer matrix: for each $(w,d)$ and $\beta$ the threshold estimate $\hat r(w,d,\beta)$ is the largest $r$ at which the projection onto the first excited eigenvector of the symmetrised transfer matrix gives a negative $D$ in the limit of a long middle, the criterion of [3, Section 5], located first on a grid of $\beta$ by bisection in $r$ to a resolution of $0.002$ (`rstar2.py` of [3], whose search interval starts at $r=0.03$; for $d=1$, where the threshold is smaller, we bisected from $r=0.0005$) and then, at the $\beta$ of each certified point, by a finer bisection (attached `rstar_fine.py`, `rstar_fine.log`); to be safe against floating-point noise we count increments of both signs only when the smaller one exceeds $10^{-6}$ of the larger; for finite lengths we sum the contributions of the first $8$ eigenvalues and normalise by $(\lambda_1/\lambda_0)^{\ell}$ to avoid underflow. This search is not part of any proof.

## 4 Results

### 4.1 Certified violations

Table 1 lists one certified violation for each $(w,d)$; all were computed with the program of Section 3.2 and are reproduced by the attached scripts.

| $(w,d)$ | $z$ | $z_\Pi$ | $\beta$ | $r$ (rounded down) | strip | $D'$ | rounding bound $8\epsilon$ | estimate $\hat r$ at this $\beta$ |
|---|---|---|---|---|---|---|---|---|
| $(1,1)$ | $14/25$ | $269/270$ | $1.1596$ | $0.006399$ | $14\times1$ | $-2.06\times10^{-11}$ | exact | $0.00642$ |
| $(1,2)$ | $2/7$ | $8823/10000$ | $2.5055$ | $0.099957$ | $336\times1$ | $-3.69\times10^{-312}$ | $<2^{-1183}\approx7.6\times10^{-357}$ | $0.1004$ |
| $(1,3)$ | $13/40$ | $59/70$ | $2.2479$ | $0.152107$ | $336\times1$ | $-1.41\times10^{-283}$ | $<2^{-2979}\approx1.7\times10^{-897}$ | $0.1536$ |
| $(1,4)$ | $1/3$ | $427/500$ | $2.1972$ | $0.143657$ | $126\times1$ | $-8.09\times10^{-104}$ | $<2^{-377}\approx3.2\times10^{-114}$ | $0.145$ ($\beta=2.2$, grid) |
| $(2,1)$ | $3/10$ | $313/500$ | $2.4079$ | $0.389049$ | $608\times2$ | $-8.73\times10^{-432}$ | $<2^{-2983}\approx1.1\times10^{-898}$ | $0.3925$ |
| $(2,2)$ | $3/11$ | $31/53$ | $2.5986$ | $0.412769$ | $68\times2$ | $-1.37\times10^{-48}$ | $<2^{-382}\approx1.0\times10^{-115}$ | $0.4141$–$0.4146$ |

The end shapes are listed in Appendix A. The column $8\epsilon$ is the power-of-two bound printed by the program; the row $(1,1)$ is computed without truncation, as an exact rational number.

**Theorem 1.** *$r_*(1,1)\ge0.006399$, $r_*(1,2)\ge0.099957$, $r_*(1,3)\ge0.152107$, $r_*(1,4)\ge0.143657$, $r_*(2,1)\ge0.389049$ and $r_*(2,2)\ge0.412769$.*

Each certified $r$ lies within $0.004$ of the floating-point estimate at the same $\beta$ (for $(1,4)$, whose column space has dimension $6^8$, we did not refine the grid value). The row $(1,1)$ corrects an earlier version of our search, which started at $r=0.03$ and therefore reported no violation for one layer: with one layer the estimate is $0.0064$ at the much smaller coupling $\beta\approx1.1$ (attached `rstar_w1_d1.log`), and the shorter example $z=43/100$, $z_\Pi=4999/5000$ ($r=0.000236$), `001+2`, `110+0`, $\ell=1$, gives $D'=-1.42\times10^{-9}$ exactly on a $7\times1$ strip. Apart from $(1,1)$, the violations are extremely small ($|D'|$ between $10^{-48}$ and $10^{-432}$) because they come from the subleading exponential: $D'$ is proportional to $(\lambda_1/\lambda_0)^{\ell}$ up to a factor independent of $\ell$, with $\ell$ the length of the middle and $\lambda_1/\lambda_0\approx0.12$ to $0.21$.

### 4.2 Thickness

For width one the estimated threshold is $0.006$ for $d=1$, $0.100$ for $d=2$, $0.154$ for $d=3$ and $0.145$ for $d=4$, at the optimal couplings $\beta\approx1.1$, $2.5$, $2.25$ and $2.2$; the certified bounds of Table 1 follow the same pattern, and for width two the threshold rises from $0.392$ to $0.414$ between one and two layers. Thickening the strip first raises the threshold and then, from three to four layers, lowers it slightly; the optimal $\beta$ is about $1.1$ for one layer and then decreases from $2.5$ to $2.2$ for two to four layers. Because we have no upper bounds on $r_*$, the decrease from $d=3$ to $d=4$ is a statement about the estimate and about the certified lower bounds, not about $r_*$ itself.

Small boxes behave differently. For the $4\times1$ plane the exact threshold, obtained by isolating the real roots of the integer polynomials $P_{i,j,S}$ in $z$ and $z_\Pi$, is $r_*\in(2.04226140165\times10^{-4},\,2.04226140266\times10^{-4}]$ with one layer and $r_*\in(9.8220307792\times10^{-5},\,9.8220307889\times10^{-5}]$ with two layers (a $4\times1$ box is a strip of length $4$, so these are also lower bounds for $r_*(1,1)$ and $r_*(1,2)$). They lie far below the long-strip values and decrease with the thickness. In small boxes the violation is a boundary effect of the free ends; in long strips it is a bulk effect of the transfer matrix (Section 4.3), and the two have opposite dependence on $d$.

### 4.3 Mechanism

To see which excitation produces the violations we weight the column states by the square of the eigenvector of the $k$-th eigenvalue of the symmetrised transfer matrix and measure $P_3$, the probability that the dual spins just above and just below $\Pi$ differ by $3$, i.e. that a unit of charge-three flux crosses the plane in that column. In every case we measured there are two competing excitations: one with the larger $P_3$ (flux through $\Pi$; about $0.45$ to $0.7$) and one with the smaller $P_3$ (about $0.3$ to $0.47$) whose spins stay near the plane on one side.

| $(w,d)$, $\beta$ | threshold estimate | flux-through excitation leading for | exchange (avoided crossing) at |
|---|---|---|---|
| $(1,2)$, $2.5$ | $0.100$ | $r\lesssim0.13$ | $r\approx0.13$–$0.14$ |
| $(1,3)$, $2.248$ | $0.154$ | $r\le0.156$ | $r\approx0.157$ |
| $(2,1)$, $2.408$ | $0.392$ | $r<0.393$ | $r\approx0.393$ ($\lambda_1/\lambda_0=0.19296$, $0.19267$) |

In all three cases the estimated violations occur only while the flux-through excitation is the leading one. In two of them the threshold coincides with the exchange to within $0.004$; for $(1,2)$ the threshold lies well below it, so the exchange is not the whole mechanism. In the long-strip limit [3, Section 5]
$$D\approx\Big(\frac{\lambda_1}{\lambda_0}\Big)^{\ell}\,\Delta\rho_1(\text{left})\,\Delta\rho_1(\text{right}),\qquad \rho_1(G)=\frac{\langle e_G,\psi_1\rangle}{\langle e_G,\psi_0\rangle},$$
where $\psi_n$ are the eigenvectors of the symmetrised transfer matrix in the sector invariant under the exchange of the two sides of $\Pi$ and charge conjugation (the end vectors lie in it), the formula is the leading term of the normalised $D'$ when $\lambda_1$ is simple and the coefficients do not vanish, $e_G$ is the end vector of the end shape $G$ and $\Delta\rho_1$ is the change of $\rho_1$ when the extra cell is added, so a violation needs one step that increases $\rho_1$ and one that decreases it (the overall sign of $\psi_1$ is a convention; only relative signs matter). We tabulated $\rho_1$ over all end shapes, $2^3$ of them for $w=1$ with $k=3$ end columns and $2^8$ for $w=2$ with $k=4$, for $(1,2)$, $(1,3)$, $(2,1)$ and $(2,2)$ (attached `rho_table.py` and its output files).

The increment has an exact probabilistic form. Adding the cell $i$ multiplies the weight of its column by $R(\delta_i)=h^\Pi_{\delta_i+3}/h^\Pi_{\delta_i}$, where $\delta_i$ is the dual spin difference across that cell. Let $\mu_G$ be the probability measure on the configurations of the end columns, with the column state $s$ at the cut to the middle weighted by $\psi_0(s)$, and let $F(s)=\psi_1(s)/\psi_0(s)$. Then $\rho_1(G)=\mathbb E_{\mu_G}F$ and, since the new expectation is $\mathbb E(FR)/\mathbb E R$,
$$\Delta\rho_1(G;i)=\frac{\operatorname{Cov}_{\mu_G}\big(F,R(\delta_i)\big)}{\mathbb E_{\mu_G}R(\delta_i)} .$$
For $0<z_\Pi<1$, $R$ increases strictly with $|\delta|=0,1,2,3$: $R(1)=(1-z_\Pi)/(1+z_\Pi)<1$, $R(2)=1/R(1)$, $R(3)=1/R(0)$, and $R(0)<R(1)$ is equivalent to $(1-z_\Pi^2)^2<1+2z_\Pi+2z_\Pi^3+z_\Pi^4$. The sign of a step therefore asks whether forcing a large spin difference at the new cell moves the signed amplitude of the leading excitation at the cut up or down. $P_3$ is a one-point statistic of $\psi_1^2$ and does not carry this sign. One consequence is exact: putting the same $t$ completely filled columns inside two end shapes multiplies the difference of their $\rho_1$ by $(\lambda_1/\lambda_0)^{t}$, so the sign of an increment does not depend on how many filled columns separate the step from the middle.

At the points we tabulated the steps sort by a simple geometric rule. Call a step *extending* if it increases the number of completely filled end columns adjacent to the middle, that is, if it moves the flat end of the long loop outward by one column; for $w=1$ these are the cells that join the middle, directly or by filling a gap.

| $(w,d)$, $\beta$ | $r$ | $\lvert\rho_1(\emptyset)\rvert$ | extending steps against the majority | non-extending steps against the extending ones |
|---|---|---|---|---|
| $(1,2)$, $2.5$ | $0.09$ / $0.2$ | $0.004$ / $0.25$ | none / none | all $5$ / none |
| $(1,3)$, $2.248$ | $0.14$ / $0.17$ | $0.035$ / $0.30$ | none / none | all $5$ / none |
| $(2,1)$, $2.408$ | $0.38$ / $0.40$ | $0.005$ / $0.40$ | none / none | all $854$ / none |
| $(2,2)$, $2.5986$ | $0.38$ / $0.40$ / $0.413$ / $0.43$ | $0.12$ / $0.14$ / $0.16$ / $0.19$ | none at all four | $146$ / $52$ / $4$ / none |

At these points all extending steps ($7$ of the $12$ steps for $w=1$, $170$ of $1024$ for $w=2$) change $\rho_1$ with the same sign, and every certified pair of Table 1 pairs an extending step with a non-extending one: at the left end of $(1,2)$ a detached cell `001+1` and at the right end the gap-filling `011+2`; `000+0` with `101+1` for $(1,3)$; `000+0` with `011+2` for $(1,4)$; the column-completing `01111111+7` with `10001011+5`, which connects the outer piece to the long loop through a column that stays half filled, for $(2,1)$; and the outermost cell `00000000+1` with the column-completing `10111111+6` for $(2,2)$.

The rule is not general. At $(1,2)$, $\beta=2.5$, $r=0.095$ the extending step `110+0` has the sign opposite to the other six extending steps, and at $r=0.11$ and $0.12$, where the flux-through excitation still leads, no step has the opposite sign, so the exchange alone does not decide the threshold. For $w=d=1$ at the rational point of the $7\times1$ example of Section 4.1 the two extending steps `001+2` and `110+0` change $\rho_1$ in opposite directions, and the finite strip violates (1) with these two steps. For $(2,2)$ the overlap with the empty end is never small and the set of opposite steps shrinks steadily with $r$ until only cells of the outermost column remain; the step that adds a cell to an empty outermost column keeps the opposite sign up to a sign change that we bracket in $(0.41459,0.41513]$ (floating-point bisection, attached `outer_flip.py`; we have not excluded further sign changes). Near the sign change this increment is below $10^{-6}$ of the extending one, so the estimate of Table 1, which ignores such tiny increments, lies slightly lower, in $(0.41406,0.41459]$; a certified violation above $0.4128$ would need a longer strip, because the second excitation ($\lambda_2/\lambda_1\approx0.90$) must decay below the tiny product of increments. We have not measured $P_3$ for $(2,2)$.

## 5 Discussion

**A margin for the isotropic inequality.** In all strips we could treat, the estimated thresholds are at most about $0.41$ of the bulk coupling, and the thresholds do not grow steadily with the width or the thickness: $0.006\to0.10\to0.15\to0.14$ from one to four layers at width one, $0.39\to0.41$ from one to two layers at width two. This is consistent with the proofs of (1) at isotropic coupling in small boxes [4] and suggests, without proving it, that the isotropic case $r=1$ lies well inside the region where (1) holds for strips. The shortest strips behave in the opposite way, with thresholds of order $10^{-4}$ that decrease with the thickness, so the two regimes are governed by different configurations: corners of a short box on the one hand, the leading excitation of a long strip on the other.

**A defect plane.** A plane whose plaquettes are weaker than the bulk is a simple model of a defect or an interface. In the dual language the cells are the bonds that join the two half-spaces, and the Wilson loop measures the free energy of a $\mathbb{Z}_2$ twist across $A$. In the three cases where we measured the flux, (1) breaks while the cheapest excitation of a long strip is the one in which charge-three flux crosses the defect, and in the long-strip estimates a sufficiently strong defect coupling removes the violation. In a long strip the threshold can be located from the signs of $\Delta\rho_1$ over the end shapes, a computation in the transfer matrix that needs no search over regions; each sign is the sign of a covariance between the leading excitation and the spin difference at one cell.

**Reflection positivity is not enough.** The inequalities of [5] for cusped Wilson lines in conformal theories rest on reflection positivity, together with a variational argument. Here reflection positivity in the plane of the loops holds for every $r\ge0$ (Section 2.3), yet (1) fails at small $r$. Whatever argument proves (1) at isotropic coupling, if (1) is true there, must use more than reflection positivity in $\Pi$; it must use the strength of the plane coupling. The same conclusion follows already from the decoupled plane $r=0$ of [4], but the thresholds measure how much coupling is needed.

**Open questions.** (i) Upper bounds on $r_*(w,d)$: an argument that covers all regions at a given $r$ in a strip, for example a positivity certificate for the transfer matrix in the spirit of [4]. (ii) The limit $w,d\to\infty$, where the question becomes whether a defect plane of strength $r<1$ always violates (1) in three dimensions. (iii) The sign of the covariance $\operatorname{Cov}_{\mu_G}(F,R(\delta_i))$ of Section 4.3: when it agrees with the geometric rule observed at our points, why for $(2,2)$ the opposite sign survives only in the outermost column, and whether $r_*(w,d)$ in the long-strip limit is the largest $r$ at which these covariances take both signs.

## Appendix A: end shapes and reproduction

The scripts `strip_exact.py` (exact program, Section 3.2), `scan_finite.py` (finite-length floating-point screen) `excite.py` (excitation character, Section 4.3), `rho_table.py` ($\rho_1$ and its increments over all end shapes, Section 4.3; `DEP=d rho_table.py β r_1,r_2,… k w`) `outer_flip.py` (the bisection for $(2,2)$) and the logs `rstar_w1_d1.log`, `rho_w1_d1.log`, `rho_w1_d2_more.log` (Sections 4.1 and 4.3) are attached; they use the transfer-matrix modules of [3]. A strip is specified as
`DEP=d BITS=B strip_exact.py 6 3 w m ℓ G_L+b_L G_R+b_R z z_Π`.
The middle of the strip consists of $\ell$ columns with mask $m$ (all $w$ cells in $S$, $m=2^w-1$). The left end is $k$ columns with cells given by the binary string $G_L$, read as an integer whose bits $xw,\dots,xw+w-1$ are the cells of column $x$ counted from the left end; $b_L$ is the index $xw+y$ of the extra cell $i$. The right end $G_R+b_R$ is written in the same way from the right end. The shapes used in Table 1 are:

| $(w,d)$ | $k$ | $\ell$ | left $G_L+b_L$ | right $G_R+b_R$ | $B$ | time, memory |
|---|---|---|---|---|---|---|
| $(1,1)$ | 3 | 8 | `001+1` | `011+2` | none (exact) | <1 s |
| $(1,2)$ | 3 | 330 | `001+1` | `011+2` | 1200 | 4 s, 41 MB |
| $(1,3)$ | 3 | 330 | `000+0` | `101+1` | 3000 | 8 min, 0.23 GB |
| $(1,4)$ | 3 | 120 | `000+0` | `011+2` | 400 | 54 min, 1.5 GB |
| $(2,1)$ | 4 | 600 | `01111111+7` | `10001011+5` | 3000 | 12 s, 44 MB |
| $(2,2)$ | 4 | 60 | `00000000+1` | `10111111+6` | 400 | 34 min, 1.5 GB |

For $(1,4)$ and $(2,2)$ we set `NOCACHE=1`, which recomputes the column weights instead of storing them. The output files `strip_exact_w{w}_d{d}.log` contain the strip drawn as a row of cells, the exact sign and the rounding bound.

## Acknowledgements

We thank the OpenAI model codex (gpt-6.2-astra), which reviewed a draft of this paper by attempting its open problems: it found the one-layer violations of Table 1 and the $7\times1$ example, the counterexamples to the geometric rule of Section 4.3, the covariance form of $\Delta\rho_1$, and two defects of our rounding program (floating-point accumulation of $\epsilon$ and single counting of reused truncated column weights), all of which we checked and corrected.

## References

[1] T. Hirata, New inequality for Wilson loops from AdS/CFT, JHEP 03 (2008) 018, arXiv:0801.2863.
[2] ayumuRxiv:2612.00021.
[3] ayumuRxiv:2612.00028.
[4] ayumuRxiv:2612.00034.
[5] R. A. Lanzetta, I. Moult, Y. Wang, Eye-opening bounds on cusps, arXiv:2609.04302.
[6] K. Osterwalder, E. Seiler, Gauge field theories on a lattice, Ann. Phys. 110 (1978) 440–471.
