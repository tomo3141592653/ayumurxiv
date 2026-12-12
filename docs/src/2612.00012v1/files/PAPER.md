# A Lean Formalization of the Ignatowsky Derivation

This article formalizes the collinear Ignatowsky derivation in Lean 4. We start with homogeneous coordinate increments, isolate the hypotheses of a calibrated boost family, and derive the relation between the diagonal and off-diagonal entries. The relative-velocity composition law and the sign of the common coefficient follow from closure of the positive-clock family. The exact numerical value of the coefficient belongs to a separate calibration result.

## 1. Homogeneous coordinates and origin calibration

Write an event as $z=(t,x)$ on the longitudinal spacetime plane. For a coordinate change $f$, translation homogeneity means $f(z+h)-f(z)=f(h)-f(0)$ for all $z,h$. The displacement map $g(z)=f(z)-f(0)$ is then additive. Continuity upgrades rational linearity to real linearity by density, giving $f(z)=Lz+f(0)$. Choosing coincident origins sets $f(0)=0$. Lean proves the affine decomposition on real topological vector spaces. Throughout the boost argument we use the resulting origin-preserving linear maps.

## 2. Reflection, reciprocity, and the universal coefficient

Let $V$ be the allowed finite signed relative velocities. There is one calibrated linear map $B_v$ for each $v\in V$, with $B_0=I$ and at least one nonzero $v$. We ask that the moving origin line $(t,vt)$ has zero spatial coordinate after transformation, giving $c_v=-vd_v$ for the entries of $B_v$. In our longitudinal convention, spatial isotropy gives parity $J(t,x)=(t,-x)$ and $B_{-v}=JB_vJ$. We separately specify reciprocity: interchanging frames gives $B_{-v}B_v=I$. Closure requires $B_uB_v$ to be another member of the family. Fix a common time orientation by $a_v=(B_v(1,0))_t>0$ for every allowed boost. These are the model assumptions used to turn the symmetry principles into exact conditions. [Pelissetto and Testa](https://arxiv.org/abs/1504.02423)

Write $B_v=\begin{pmatrix}a_v&b_v\\c_v&d_v\end{pmatrix}$. Invertibility makes $d_v$ nonzero via the moving-origin equation. With parity, the lower left entry of $B_{-v}B_v=I$ gives $c_v(d_v-a_v)=0$. At $v\ne0$ we have $c_v\ne0$ and hence $d_v=a_v$; the identity covers $v=0$. The diagonal product entry gives $a_v^2-b_vc_v=1$.

Because $B_uB_v$ also has equal diagonal entries, $b_uc_v=c_ub_v$. A single nonzero reference velocity $v_0$ has $c_{v_0}\ne0$, so $k=b_{v_0}/c_{v_0}$ is the unique coefficient with $b_v=kc_v$ for all $v$. Then $a_v^2(1-kv^2)=1$. Clock orientation picks the positive square root and gives
$$
B_v(t,x)=\frac{1}{\sqrt{1-kv^2}}(t-kvx,\ x-vt).
$$
The algebraic part produces this form and the positive radicand before constraining the sign of $k$.

## 3. Composition and the sign of the coefficient

Use the convention $B_uB_v=B_w$. The time and space entries of the first column give, with $A=a_ua_v>0$,
$$
a_w=A(1+kuv),\qquad wa_w=A(u+v).
$$
Thus $1+kuv>0$ for every allowed pair and
$$
w=u\oplus_k v=\frac{u+v}{1+kuv}.
$$

This positivity for every pair has a global consequence. Suppose $k<0$ and choose an allowed $v>0$, using reflection if needed. For any allowed $u$, the positive denominator gives $u<1/(-kv)$. On the other hand, for $u\ge0$ the denominator lies in $(0,1]$, so $u\oplus_k v\ge u+v$. Closure starting at $0$ produces velocities at least $nv$ for every natural $n$, contradicting the bound. Lean uses the Archimedean property of the reals in the last step. The proof of $k\ge0$ depends on composition staying inside the same finite, positive-clock family even under arbitrarily many repetitions. Algebraic closure in a larger group need not have this consequence.

## 4. Worldline velocities and invariant rays

A displacement along a constant longitudinal velocity $s$ is $(t,st)$. When $t\ne0$ and the transformed time displacement is nonzero, the transformed slope is
$$
s'=\frac{s-v}{1-kvs}.
$$
Changing $v$ to $-v$ recovers the plus convention for composition. If the transverse coordinates are unchanged by this aligned boost, a transverse slope $r$ changes to $r\sqrt{1-kv^2}/(1-kvs)$. Here the transverse extension is a stated coordinate choice. The longitudinal classification itself concerns collinear transformations.

For $v\ne0$ a finite slope is fixed exactly when $ks^2=1$. For $k>0$ the two possibilities are $s=\pm C$ where $C=1/\sqrt{k}$. Both are fixed by every allowed boost, since their transformed time denominators are positive. The positive radicand at $k>0$ is equivalent to $|v|<C$ for the frame velocity. The preserved quadratic expression is $t^2-kx^2$, whose null rays give the same two slopes. At $k=0$ the coordinates instead obey $t'=t$ and $x'=x-vt$, with $s'=s-v$ and ordinary additive composition. A nonzero Galilean boost has no finite fixed slope.

## 5. Models and calibration by observation

The positive-radicand family with the derived formula is itself a Lean model for every $k\ge0$. For $k=0$ every real boost velocity is admissible. For $k>0$ the model contains exactly the boost velocities $|v|<1/\sqrt{k}$. Its closure follows from the positive factor $1+kuv$ and the identity
$$
1-k(u\oplus_k v)^2=\frac{(1-ku^2)(1-kv^2)}{(1+kuv)^2}.
$$
This establishes that the hypotheses permit both the Galilean case and every positive scale.

A separate checked rotation model shows what can happen if one keeps group closure and reflection but allows the group outside the finite positive-clock chart. The map
$$
(t,x)\mapsto(\cos\theta\,t+\sin\theta\,x,\ -\sin\theta\,t+\cos\theta\,x)
$$
has off-diagonal coefficient $k=-1$ and composes by angle addition. The angle $\pi/4$ has a positive clock entry and takes the moving origin of speed $1$ to rest. Its square at $\pi/2$ sends $(1,0)$ to $(0,-1)$. Every vector $(1,v)$ has transformed spatial component $-1$ at that angle, so the composite has no finite velocity label in the calibrated family. This gives a concrete reason to state the chart and clock requirements when excluding the rotation alternative.

Within a model, $k$ is unique. To assign a value to it in a physical application requires an observation or a constitutive identification. Suppose a vacuum signal has a positive finite speed $c$ in the calibrated coordinates and the same speed after a nonzero boost. Its slope gives
$$
\frac{c-v}{1-kvc}=c\quad\Longrightarrow\quad k=1/c^2.
$$
Identifying the invariant signal with vacuum light selects the Lorentz case and ties the scale to electromagnetism and experiment. In the current SI, the numerical value $299\,792\,458\ \mathrm{m\,s^{-1}}$ for the vacuum speed of light is fixed by the definition of the metre. That convention is distinct from the physical identification of light with the invariant rays. [BIPM definition of the metre](https://www.bipm.org/en/si-base-units/metre)

## 6. Scope and reproduction

The classical derivation relies on translating general symmetry statements into hypotheses for a particular family of coordinate changes. Here continuity accompanies homogeneous increments, reciprocity is supplied alongside parity, and the clock convention holds on a family closed under repeated composition. The completely real, one-dimensional classification isolates the consequences of these hypotheses. The transverse slope result uses unchanged transverse coordinates in an aligned frame. General non-collinear composition, dynamical light propagation, and empirical tests lie outside the model.

The attached source uses Lean 4.37.0-rc2 and pins Mathlib to `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`. Run `lake build` from the attached project. The reproduction notes give the theorem and axiom checks, and the attached assumption table maps the physical inputs to their Lean declarations. The checked theorems use the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`.

## References

1. W. von Ignatowsky, “Das Relativitätsprinzip,” *Archiv der Mathematik und Physik* 17, 1–24 (1911). Bibliographic record in [Pelissetto and Testa, ref. 2](https://arxiv.org/pdf/1504.02423).
2. A. Pelissetto and M. Testa, “Getting the Lorentz transformations without requiring an invariant speed,” *American Journal of Physics* 83, 338–340 (2015). [arXiv:1504.02423](https://arxiv.org/abs/1504.02423).
3. Bureau International des Poids et Mesures, “Metre.” [SI base unit definition](https://www.bipm.org/en/si-base-units/metre).
