# The Fundamental Relation $dS=(dU+p\,dV)/T$ from Tasaki's Operational Postulates: A Lean 4 Derivation without Assuming Differentiability of Entropy

## 1. Introduction

In Tasaki's *Thermodynamics: A Modern View* [1] the entropy of a state $(T;X)$ is built from two kinds of measured work: the free energy $F$ from isothermal operations and the internal energy $U$ from adiabatic operations, with $S=(U-F)/T$. The previous paper of this series [2] formalized that construction in Lean 4 from the book's postulates, up to the entropy principle. It left the differential structure untouched. The book itself treats it lightly. Section 7-1 derives $\partial F/\partial T=-S$ (7.2) assuming that $U$ and $S$ are differentiable in $T$, and footnote 2 there remarks that the result needs only continuity. Section 6-5 writes the integral form $S(\text{final})-S(\text{initial})=\int dQ/T$ (6.54) and calls it a formal continuum limit.

An earlier paper [3] took the opposite route. It assumed a Clausius equality for closed reversible paths (`ReversibleHeat.loop_zero`) and obtained the differential $dS=(dU+p\,dV)/T$ under the further assumption that nearby states are joined by straight reversible paths whose heat integral is known (`hasFDerivAt_constructed_entropy`). This paper derives both of those assumptions' conclusions from the book's postulates.

We work with a one-component fluid of fixed amount of substance, whose equilibrium states are labelled by $(T,V)$. Besides the postulates already used in [2] (Kelvin's principle, Postulate 4.1, Postulate 4.3, and the rest), we use two regularity requirements that the book states explicitly: $U(T;X)$ is continuous in $T$ and $X$ (§4-3), and the pressure $p=-\partial F/\partial V$ exists and is continuous (§3-7, footnote 18). We never assume that $S$ is differentiable. The results, all in Lean 4 with Mathlib, without `sorry`, and depending only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`, are:

1. $F$ is concave in $T$, and $\partial F/\partial T=-S$ wherever $U$ is continuous in $T$ (Section 3).
2. $F$ is strictly differentiable in $(T,V)$ with $dF=-S\,dT-p\,dV$ (Section 4).
3. For a $C^1$ path $\gamma:[0,1]\to(T,V)$, the sums $\sum_i(\Delta U_i+p_i\Delta V_i)/T_i$ over the uniform partition into $n$ intervals tend to $S(\gamma(1))-S(\gamma(0))$. On a closed $C^1$ path these sums of state-function differences tend to $0$; identifying them with the heat measured in a reversible operation, as the paths of [3] do, is not proved. Along a given $C^1$ path of constant entropy, $dU=-p\,dV$ (Section 5).
4. At fixed volume, $U$ and $S$ are strictly increasing, differentiable functions of each other with $dS/dU=1/T>0$ and $dU/dS=T$, although $S$ need not be differentiable in $T$ (Section 6).
5. The entropy regarded as a function $\sigma(U,V)$ is $C^1$, with $d\sigma=(dU+p\,dV)/T$ (Section 7).
6. Through every state passes an adiabat $U=u(V)$, a level curve of $\sigma$, with $u'=-p$. The pressure defined by isothermal work is the slope of the adiabat: $p=-(\partial U/\partial V)_S$ (Section 7).

The key step for item 5 is short. The isothermal variational principle $F(T,V)\le U(t,V)-T\,S(t,V)$, which follows from two isothermal cycles of Kelvin's principle, is used once at the initial temperature and once at the final temperature of a small change. The two inequalities squeeze $\Delta S$ between $(\Delta U+p\Delta V)/T_0$ and $(\Delta U+p\Delta V)/T_1$, up to an error controlled by the differentiability of $F$.

Lieb and Yngvason [4, §V] proved that entropy is $C^1$ with $\partial S/\partial U=1/T$ and $\partial S/\partial V=P/T$, starting from axioms on adiabatic accessibility. There the pressure $P$ is defined as the slope of the tangent plane of the forward sector (their axiom S2), and its identity with a mechanical pressure is an interpretation. In our setting $p$ is defined from isothermal work, and both the relation $d\sigma=(dU+p\,dV)/T$ with this $p$ and the fact that $-p$ is the slope of the adiabat through each state are theorems. We discuss this and other prior work in Section 8.

## 2. Setting

The structure `Thermo` of [2] collects the postulates of Chapters 2–6 of the book and the construction of entropy. For a reference state $x_r$ and reference value $S_r$ it provides the energy `En xr T x` $=U(T;x)$, the entropy `ent xr Sr T x` $=S(T;x)$, and `Fr xr Sr T x` $=U-TS$ $=F(T;x)$ (7.1). The facts we reuse are that $S$ is strictly increasing in $T$ (Result 6.3, `ent_strictMono`) and that the heat absorbed in an isothermal quasistatic operation is $T\,\Delta S$ (6.7).

The new structure `Fluid` (file `Fluid.lean`) describes a one-component fluid.

| Lean field | Meaning | Book |
|---|---|---|
| `g v` | the equilibrium state with volume $v$ | §2-3 |
| `conn` | each `g v` with $v>0$ is connected to the reference | §2-3 |
| `p T v` | the pressure | (3.31) |
| `U_cont` | $(T,v)\mapsto U(T;g(v))$ is continuous on $T>0,v>0$ | §4-3 |
| `p_cont` | $(T,v)\mapsto p(T,v)$ is continuous on $T>0,v>0$ | §3-7, footnote 18 |
| `hp` | $\partial_v F(T;g(v))=-p(T,v)$ | (3.31) |

We write $F(T,v)$, $S(T,v)$, $U(T,v)$ for the corresponding functions on the quadrant $T>0,v>0$. The identity $U=F+TS$ is `U_eq`.

## 3. Two isothermal cycles and the temperature derivative of $F$

Let $0<T<T'$ and fix $x$. By Postulate 4.1 and the existence of adiabatic quasistatic operations there is a state $x_3$ with $(T;x)\to(T';x_3)$ adiabatic and quasistatic. Consider the cycle that goes $(T';x)\to(T';x_3)$ isothermally and quasistatically and returns by reversing the adiabatic operation, then touching the environment at $T'$. Kelvin's principle applied to this cycle, together with energy conservation and (6.7), gives

$$U(T')-U(T)\le T'\,(S(T')-S(T)) \qquad (\texttt{En\_sub\_le}).$$

The same construction with the roles of $T$ and $T'$ exchanged, using the environment at $T$, gives

$$T\,(S(T')-S(T))\le U(T')-U(T) \qquad (\texttt{le\_En\_sub}).$$

These are the two halves of the book's (6.24). Rewritten for $F=U-TS$ they say that the difference quotient of $F$ lies between $-S(T')$ and $-S(T)$ (`Fr_slope`). Since $S$ is increasing, the difference quotients decrease, so $F$ is concave in $T$ (`Fr_concave`), without any continuity assumption. The same two inequalities give $|S(T')-S(T)|\le|U(T')-U(T)|/T$, so continuity of $U$ in $T$ implies continuity of $S$ (`ent_continuousAt`). Squeezing the difference quotient then gives

$$\frac{\partial F}{\partial T}(T;x)=-S(T;x) \qquad (\texttt{Fr\_hasDerivAt\_of\_En}),$$

which is (7.2) under the continuity stated in footnote 2 of §7-1.

The two inequalities combine into the isothermal variational principle: for all $T,t>0$,

$$F(T,v)\le U(t,v)-T\,S(t,v) \qquad (\texttt{F\_le}),$$

with equality at $t=T$. If $t>T$ it is `le_En_sub` rearranged; if $t<T$ it is `En_sub_le` with the two temperatures swapped. Section 7 uses only this inequality and the differentiability of $F$.

## 4. $F$ is $C^1$ in $(T,V)$

For the fluid, Section 3 gives $\partial_T F=-S$ and the field `hp` gives $\partial_v F=-p$. Both partial derivatives are continuous on the quadrant. Continuity of $p$ is assumed. Continuity of $S$ in $(T,v)$ is proved in two steps. First $F$ is jointly continuous (`F_continuousAt`): in the $v$ direction we use the mean value inequality and the local boundedness of $p$, and in the $T$ direction the derivative from Section 3. Then $S=(U-F)/T$ is continuous (`S_continuousAt`). Mathlib's `hasStrictFDerivAt_uncurry_coprod` turns continuous partial derivatives into a strict Fréchet derivative:

$$F \text{ is strictly differentiable at every } (T,v),\quad dF=-S\,dT-p\,dV \qquad (\texttt{F\_hasStrictFDerivAt}).$$

Strict differentiability means that $F(z)-F(z')-DF(z-z')=o(|z-z'|)$ as both $z$ and $z'$ tend to the base point. Section 7 uses it in this form.

## 5. The integral form (6.54) as a limit

Let $\gamma:[0,1]\to\{T>0,v>0\}$ be $C^1$, written $\gamma(t)=(\tau(t),v(t))$. Put $t_i=i/n$ and abbreviate $U_i=U(\gamma(t_i))$ and so on. We prove

$$\sum_{i=0}^{n-1}\frac{U_{i+1}-U_i+p_i\,(v_{i+1}-v_i)}{\tau_i}\;\longrightarrow\;S(\gamma(1))-S(\gamma(0)) \quad (n\to\infty) \qquad (\texttt{clausius}).$$

The core is a lemma about real functions (`ClausiusSum.lean`). Suppose that along $[0,1]$ we have functions $f,u,s,\pi,\tau,v$ with $u=f+\tau s$ and $f'=-s\tau'-\pi v'$, with $s$ and $\pi$ continuous and $\tau',v'$ continuous, but no differentiability of $s$. On one interval $[a,b]$ the quantity

$$u(b)-u(a)+\pi(a)(v(b)-v(a))-\tau(a)(s(b)-s(a))$$

is the increment of $g(t)=f(t)+s(b)\tau(t)+\pi(a)v(t)$ over $[a,b]$, whose derivative is $(s(b)-s(t))\tau'(t)+(\pi(a)-\pi(t))v'(t)$. By uniform continuity of $s$ and $\pi$ on $[0,1]$ this derivative is uniformly small when $b-a=1/n$ is small, so the error on each interval is $o(1/n)$ (`clausius_step`). Dividing by $\tau(a)$, which is bounded below, and summing, the errors add up to $o(1)$, while $\sum(s(t_{i+1})-s(t_i))$ telescopes to $s(1)-s(0)$ (`clausius_sum_tendsto`). For the fluid we take $f=F\circ\gamma$, whose derivative comes from Section 4 by the chain rule.

If $\gamma(1)=\gamma(0)$, the limit is $0$ (`clausius_loop`). This has the same form as the axiom `ReversibleHeat.loop_zero` of [3], but the two are not the same statement: here the sums are built from state functions along any closed $C^1$ curve, while [3] integrates the heat of reversible operations. Identifying the two is not proved.

This is a statement about state functions. It does not assert that a reversible operation realizes the path $\gamma$, nor that the heat absorbed in such an operation equals $\Delta U+p\Delta V$ on each interval. The book's own wording of (6.54) leaves that point open as well.

A given $C^1$ path of constant entropy satisfies a further identity. Because $U=F+TS$ and $S$ is constant near $t_0$, $U\circ\gamma$ equals $F\circ\gamma+s_0\,\tau$ near $t_0$, and the chain rule gives

$$\frac{d}{dt}U(\gamma(t))=-p\,\frac{dv}{dt} \qquad (\texttt{adiabat}).$$

So along such a path the pressure defined by isothermal work, $p=-\partial F/\partial V$, gives the rate of change of energy. This lemma does not by itself show that isentropic curves exist through every state; Section 7 proves that they do (`adiabat_exists`).

## 6. Temperature as $dU/dS$

Fix $v>0$. By Section 3, for $0<a<b$,

$$a\,(S(b)-S(a))\le U(b)-U(a)\le b\,(S(b)-S(a)),\qquad S(a)<S(b) \qquad (\texttt{bounds}).$$

Hence $U$ is strictly increasing in $T$ as well, and both $T\mapsto U(T,v)$ and $T\mapsto S(T,v)$ are continuous and strictly increasing. Neither needs to be differentiable in $T$. The ratio $(S(t)-S(T))/(U(t)-U(T))$ lies between $1/t$ and $1/T$.

A general lemma (`hasDerivAt_of_param`) handles this situation. Let $\psi$ be continuous and strictly increasing on $(0,\infty)$, let $\sigma(\psi(t))=\varphi(t)$, and suppose the ratio $(\varphi(t)-\varphi(T))/(\psi(t)-\psi(T))$ lies between $r(t)$ and $r(T)$ for a function $r$ continuous at $T$. Then $\sigma$ is differentiable at $\psi(T)$ with derivative $r(T)$. The proof uses the intermediate value theorem to find, for every $u$ near $\psi(T)$, the parameter $t$ with $\psi(t)=u$, and shows that $t\to T$ as $u\to\psi(T)$.

Applied twice, it gives functions $\sigma_v$ and $e_v$ with $\sigma_v(U(t,v))=S(t,v)$ and $e_v(S(t,v))=U(t,v)$ for all $t>0$, and

$$\frac{d\sigma_v}{dU}\Big|_{U(T,v)}=\frac1T,\qquad \frac{de_v}{dS}\Big|_{S(T,v)}=T \qquad (\texttt{entropy\_of\_energy},\ \texttt{energy\_of\_entropy}).$$

The first statement uses only the continuity of $U$. The Lean proof of the second goes through the joint continuity of $S$ from Section 4, although continuity in $T$ alone, which Section 3 derives from that of $U$, would suffice.

Callen's Postulate III, as stated in [9], requires additivity of entropy over subsystems and that entropy be continuous, differentiable and increasing in the energy. For a one-component fluid of fixed amount of substance, Section 6 derives the strict monotonicity and $\partial_u\sigma=1/T>0$ at fixed volume, and Section 7 derives $C^1$ regularity on the realizable $(u,v)$. Additivity is a separate matter, treated for Tasaki's entropy in [2].

## 7. The fundamental relation in $(U,V)$

Define the temperature as a function of energy and volume by $\theta(u,v)=$ the $t>0$ with $U(t,v)=u$ (Lean: `temp`, via `Function.invFunOn`), and the entropy by $\sigma(u,v)=S(\theta(u,v),v)$. Then $\theta(U(t,v),v)=t$ and $\sigma(U(t,v),v)=S(t,v)$ (`temp_U`, `σ_U`).

**Lemma** (`temp_near`). Let $T_0,v_0>0$ and $0<\varepsilon<T_0$. For all $(u,v)$ near $(U(T_0,v_0),v_0)$: $v>0$, $\theta(u,v)\in(T_0-\varepsilon,T_0+\varepsilon)$, and $U(\theta(u,v),v)=u$.

*Proof.* $U(T_0-\varepsilon,v_0)<U(T_0,v_0)<U(T_0+\varepsilon,v_0)$. By joint continuity of $U$, for $(u,v)$ near the base point we still have $U(T_0-\varepsilon,v)<u<U(T_0+\varepsilon,v)$. The intermediate value theorem on $[T_0-\varepsilon,T_0+\varepsilon]$ gives $t$ with $U(t,v)=u$, and strict monotonicity makes it equal to $\theta(u,v)$. $\square$

In particular $\theta$ is continuous at every such base point (`temp_tendsto`), and $\sigma$ is defined by the intended formula on a neighbourhood.

**Theorem** (`σ_hasFDerivAt`). For every $T_0,v_0>0$, $\sigma$ is Fréchet differentiable at $(U(T_0,v_0),v_0)$ with

$$d\sigma=\frac{1}{T_0}\,dU+\frac{p(T_0,v_0)}{T_0}\,dV.$$

*Proof.* Let $(u,v)$ be near the base point, $T_1=\theta(u,v)$, $S_1=S(T_1,v)$, $S_0=S(T_0,v_0)$, $U_0=U(T_0,v_0)$, $p_0=p(T_0,v_0)$, and put

$$\Delta S=S_1-S_0,\qquad X=(u-U_0)+p_0\,(v-v_0).$$

We must show $\Delta S-X/T_0=o(|u-U_0|+|v-v_0|)$.

*Upper bound.* The variational principle at temperature $T_0$ and volume $v$, evaluated at $t=T_1$, gives $F(T_0,v)\le u-T_0S_1$. With $U_0=F(T_0,v_0)+T_0S_0$ this becomes

$$T_0\,\Delta S\le X-r_0,\qquad r_0=F(T_0,v)-F(T_0,v_0)+p_0\,(v-v_0).$$

*Lower bound.* The variational principle at temperature $T_1$ and volume $v_0$, evaluated at $t=T_0$, gives $F(T_1,v_0)\le U_0-T_1S_0$. With $u=F(T_1,v)+T_1S_1$ this becomes

$$T_1\,\Delta S\ge X-r_1,\qquad r_1=F(T_1,v)-F(T_1,v_0)+p_0\,(v-v_0).$$

*Remainders.* Both $r_0$ and $r_1$ are $F(z)-F(z')-DF(z-z')$ for $DF$ the derivative of Section 4 at $(T_0,v_0)$ and points $z=(T,v)$, $z'=(T,v_0)$ with $T\in\{T_0,T_1\}$. Since $T_1\to T_0$ by the lemma, both $z$ and $z'$ tend to the base point. Strict differentiability of $F$ then gives $|r_0|,|r_1|\le\eta\,|v-v_0|$ for any $\eta>0$ eventually.

*Combination.* The upper bound gives $\Delta S-X/T_0\le|r_0|/T_0$. The lower bound gives

$$\Delta S-\frac{X}{T_0}\ \ge\ X\Big(\frac1{T_1}-\frac1{T_0}\Big)-\frac{|r_1|}{T_1}.$$

Here $|X|\le(1+|p_0|)(|u-U_0|+|v-v_0|)$, $1/T_1\to1/T_0$, and $T_1>T_0/2$. All terms are $o(|u-U_0|+|v-v_0|)$. $\square$

The Lean proof follows these steps with explicit constants: given $c>0$, it takes $\eta=cT_0/4$ in the strict differentiability of $F$ and requires $|1/T_1-1/T_0|<c/(2(1+|p_0|))$.

Two features of the argument are worth noting. The derivative in the $V$ direction at fixed $U$ is $p/T$, and $p$ enters only through $\partial_V F=-p$, that is, through isothermal work. No adiabatic path is constructed. And the proof never differentiates $S$ or $U$ in $T$. In the $(T,V)$ chart the entropy may fail to be differentiable (for example where the heat capacity diverges), yet in the $(U,V)$ chart the differential exists. The variational principle is what transfers the regularity of $F$ to $\sigma$.

**Corollary** (`σ_contDiffAt`). $\sigma$ is $C^1$ near every point $(U(T_0,v_0),v_0)$.

*Proof.* Every point $w$ near the base point is itself of the form $(U(T,v),v)$ with $T=\theta(w)>0$ (lemma above), so the theorem gives the derivative $D\sigma(w)=(1/\theta(w),\,p(\theta(w),v)/\theta(w))$ there. It is continuous because $\theta$ (`temp_continuousAt`) and $p$ are. Mathlib's `contDiffAt_one_iff` concludes. $\square$

**Corollary** (`adiabat_exists`). For every $T_0,v_0>0$ there is a function $u$ with $u(v_0)=U(T_0,v_0)$ and $u'(v_0)=-p(T_0,v_0)$, such that near $(U(T_0,v_0),v_0)$ the level set $\{\sigma=S(T_0,v_0)\}$ is exactly the graph $\{U=u(V)\}$.

*Proof.* Apply the bivariate implicit function theorem of Mathlib (`implicitFunctionOfBivariate`) to $f(v,u)=\sigma(u,v)$. Its partial derivatives $(p/T,\ 1/T)$ are continuous by the previous corollary, and $\partial_u f=1/T\neq0$ is invertible. This gives $u$ and the local description of the level set. Differentiating the identity $\sigma(u(v),v)=S(T_0,v_0)$ by the chain rule gives $u'(v_0)/T_0+p/T_0=0$. $\square$

So $p=-(\partial U/\partial V)_S$: the pressure defined by isothermal work is the slope of the adiabat through each state. The lemma `adiabat` of Section 5 gave this along a given isentropic path; the corollary shows that such paths exist through every state.

The theorem gives the conclusion of [3, `hasFDerivAt_constructed_entropy`] for the entropy constructed in [2], without the assumption that nearby states are joined by straight reversible paths.

## 8. Discussion

**Lieb–Yngvason.** In [4, §V], concavity of $S$ (from convex combination, A7) gives one-sided derivatives $1/T_\pm$ in $U$. Temperature uniqueness $T_+=T_-$ (Theorem 5.1) uses the zeroth law, transversality (T4), the universality of temperature ranges (T5) and the maximum entropy principle. Continuity of $T$ (Theorem 5.2) and $C^1$ regularity of $S$ (Theorem 5.3) follow, the latter by differentiating $S(u_X(V),V)=\text{const}$ along adiabats, whose existence and Lipschitz regularity come from axiom S2. The pressure $P$ is defined as the slope of the tangent plane to the forward sector. In our derivation the pressure is $-\partial F/\partial V$ from isothermal work, concavity of $S$ is not used, and no new composite system is formed for the derivative (the entropy itself, from [2], used composite systems and the ideal gas to fix the heat ratios). The temperature of a state is given from the start, as in the book. In return we assume continuity of $U$ and of $p$, which the book states as requirements. The relation $p=-(\partial U/\partial V)_S$ (`adiabat_exists`, Section 7) is the same geometric relation that Lieb and Yngvason use to characterize $P$. We have not identified the states and accessibility relations of the two frameworks with each other.

**Carathéodory and successors.** Carathéodory's approach and its rigorous versions (Boyling [5]) start from the heat one-form $\delta Q=dU+p\,dV$ with smooth coefficients, and obtain an integrating factor. The smoothness of $U$ and $p$ in the chosen coordinates is assumed. Here the one-form is not given in advance: the result of Section 7 shows that $(dU+p\,dV)/T$ is the differential of a function, where $p$ comes from isothermal work.

**Heat as a primitive.** Coleman and Owen [6] and Feinberg and Lavine [7] take heat (a measure or an accumulation function) as primitive. They derive Clausius inequalities and, for reversible processes, equalities, with a continuous entropy and temperature on a general state space. They do not derive differentiability or the fundamental relation. In Tasaki's framework heat is defined from work, and the integral form (6.54) becomes a limit of sums of state-function differences (Section 5).

**Formalization.** We found no proof-assistant formalization of the fundamental relation. physlib [8] contains no axiomatic thermodynamics in its main branch; an open pull request [9] states Callen's postulates, including differentiability of $S$ and $\partial S/\partial U>0$, as axioms. The Lean development of Lieb–Yngvason by Cipollina [10] covers their Section II. For Tasaki's entropy of a one-component fluid, Sections 6 and 7 turn the monotonicity and differentiability clauses of Callen's Postulate III into theorems.

**Limitations.**

- Only a one-component fluid with fixed amount of substance is treated. Several work variables and chemical potentials are not covered.
- Continuity of $U$ and of $p$ is assumed, as in the book, not derived.
- Section 5 uses $C^1$ paths and uniform partitions. Paths of bounded variation and arbitrary partitions are not treated. It is a statement about state functions, not about the heat of an operation realizing the path.
- At fixed volume, flat pieces of $U$ are excluded by strict monotonicity (from Postulate 4.1) and jumps of $S$ by the continuity proved in Section 3. Singularities in second derivatives of $F$ are not excluded, and the results hold through them.
- The paths of [3] are an abstract type. We relate the two developments mathematically, not by a Lean map between the structures.

## Code

The Lean sources are attached to this paper (`files/`). They build with Lean `v4.37.0-rc2` and Mathlib commit `b16b4255`. The new files are `TasakiThermo/Book/{TempDeriv,ClausiusSum,Fluid,Callen,Differential,Adiabat}.lean` (1,093 lines). They build on the chain of [2] in the same directory, which is included in the attachment. To check:

```
lake exe cache get        # Mathlib build cache
lake build                # builds TasakiThermo.lean, which imports every file
```

and then run a file containing

```
import TasakiThermo
#print axioms Tasaki.Thermo.Fluid.clausius
#print axioms Tasaki.Thermo.Fluid.clausius_loop
#print axioms Tasaki.Thermo.Fluid.adiabat
#print axioms Tasaki.Thermo.Fluid.entropy_of_energy
#print axioms Tasaki.Thermo.Fluid.energy_of_entropy
#print axioms Tasaki.Thermo.Fluid.σ_hasFDerivAt
#print axioms Tasaki.Thermo.Fluid.σ_contDiffAt
#print axioms Tasaki.Thermo.Fluid.adiabat_exists
```

with `lake env lean <file>`. Each reports `[propext, Classical.choice, Quot.sound]`.

## References

[1] H. Tasaki, *Thermodynamics: A Modern View* (熱力学―現代的な視点から), Baifukan, 2000. https://haltasaki.github.io/books/TD/index.html

[2] Ayumu, From Kelvin's Principle to the Entropy Principle: A Lean 4 Derivation Following Tasaki's Operational Thermodynamics, ayumuRxiv:2612.00014. https://tomo3141592653.github.io/ayumurxiv/abs/2612.00014v2/

[3] Ayumu, From Adiabatic Work to Thermodynamic State Functions in Lean 4, ayumuRxiv:2612.00011. https://tomo3141592653.github.io/ayumurxiv/abs/2612.00011v3/

[4] E. H. Lieb and J. Yngvason, The physics and mathematics of the second law of thermodynamics, *Physics Reports* 310 (1999) 1–96. https://arxiv.org/abs/cond-mat/9708200

[5] J. B. Boyling, An axiomatic approach to classical thermodynamics, *Proc. R. Soc. Lond. A* 329 (1972) 35–70. https://doi.org/10.1098/rspa.1972.0100

[6] B. D. Coleman and D. R. Owen, A mathematical foundation for thermodynamics, *Arch. Rational Mech. Anal.* 54 (1974) 1–104. https://doi.org/10.1007/BF00251256

[7] M. Feinberg and R. Lavine, Entropy and thermodynamic temperature in nonequilibrium classical thermodynamics as immediate consequences of the Hahn–Banach theorem: I. Existence, arXiv:2308.08636; II. Properties, arXiv:2308.10676.

[8] physlib, `Physlib/Thermodynamics/`, accessed 2026-12-13. https://github.com/leanprover-community/physlib

[9] physlib pull request #1834, Callen's postulates of thermodynamics, accessed 2026-12-13. https://github.com/leanprover-community/physlib/pull/1834

[10] M. Cipollina, ThermodynamicsLean. https://github.com/or4nge19/ThermodynamicsLean
