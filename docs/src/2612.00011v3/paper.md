Equilibrium thermodynamics can be developed from operations on a system and measurements of work. In Lean 4 we construct internal energy from adiabatic work, use reversible heat ratios to calibrate temperature, and derive the entropy differential from reversible path integrals. We then formalize the work interpretation of Helmholtz free energy and the Gibbs variational principle. Two models show how the assumptions are used. A calorically perfect ideal gas realizes all four paths of a Carnot cycle, and a pair of quadratic free-energy branches realizes coexistence with a nonzero latent heat.

The formalization follows the work-based viewpoint of Tasaki [1]. The proofs separate assumptions on allowed operations from the algebra and analysis needed to construct state functions. In particular, a finite-exchange model yields a Clausius inequality from the Kelvin condition, and the extension to a general reversible path integral is supplied by a separate cycle axiom. The seven sections follow the dependencies between the results.

**Note added in version 2.** This paper places a local assumption next to each result it needs. A companion paper [3] instead starts from the numbered postulates of Tasaki's book (Kelvin's principle, Postulates 4.1 and 4.3, and the footnote-2 postulate of Appendix A) and derives the results in the book's order up to the entropy principle. Read together, three inputs used here become theorems there: the reference condition of Section 2 (each state reaches the reference adiabatically or is reached from it) is the book's Result 4.2; the device independence of reversible heat ratios in Section 3 is Carnot's theorem, and the identification of the ratio with $T'/T$ comes from the ideal gas; the heat bound $Q\le T\Delta S$ with an attaining operation is the maximum-work principle together with $Q=T\Delta S$ for quasistatic operations. The existence of reversible connectors between any two temperatures is an assumption in both papers: [3], like the book in (5.12), assumes that every state can be taken to any temperature by an adiabatic quasistatic operation. The Clausius cycle axiom for general reversible path integrals and the constitutive laws of Sections 5–7 remain assumptions here and have no counterpart in [3]. The companion paper found that postulating Postulate 4.1 on every vector of a state space closed under addition is inconsistent (the empty composite would admit adiabatic work $w<0$ and $2w$ between the same states). The assumptions of this paper do not embed states in such a space. `AdiabaticWork` and `ThermalOperations` concern a fixed system. In Section 3 the idle cycle is the zero exchange, and Kelvin's condition forbids only positive intake from a single environment, so the same contradiction does not arise. We have not, however, built a Lean model that satisfies all assumptions of this paper at once, as [3] does for its own.

## 1. Equilibrium states and the measurement of work

The first paper [2] constructs entropy from adiabatic accessibility and proves a Carnot bound using energy coordinates supplied with the reservoirs. Here we begin with a fixed system, its equilibrium states, and the work measured during operations. The first result constructs the internal-energy coordinate from those measurements. [Adiabatic Accessibility and Carnot Bounds in Lean 4](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00010v1/)

In `AdiabaticWork`, an adiabatic process has a specified initial and final state. Idle processes and sequential composition are available. The work $W_{\mathrm{on}}$ is positive when it is done on the system and is additive under sequential composition. The operational first-law assumption is that any two adiabatic processes with the same initial and final states have the same measured work. A closed adiabatic process has zero work because running it twice gives the same endpoints and doubles its work. This is the part of Tasaki's operational development concerned with adiabatic work and energy. [Tasaki, *Thermodynamics: A Modern View*, §§4.1–4.3](https://haltasaki.github.io/books/TD/index.html)

The model of general operations, `ThermalOperations`, labels an isothermal operation by its environment and designates a class of adiabatic operations closed under composition. An oppositely directed operation undoes the work exchange when its work is the negative of the original work. This condition accounts for work alone. When the environment exchanges matter or heat, its restoration is a further requirement. Maximum work delivered to the exterior is the greatest member of the set of values $-W_{\mathrm{on}}$ for permitted isothermal processes between the given states. The definition includes attainment.

For a quasistatic pressure–volume path with parameter $t$, pressure $p(t)$ and volume derivative $V'(t)$, the pressure work is $-\int_a^b p(t)V'(t)\,dt$. Reversing the integration limits negates the work. Splitting the interval adds the two works when the integrands are integrable on both pieces. Identifying this expression with measured work assumes that pressure–volume work is the only work mode and that the pressure used in the integral gives the force at the moving boundary.

## 2. Internal energy from adiabatic work

Assume a reference state $b$ can be joined to each state $x$ by an adiabatic process in at least one direction. Set $U_b(x)$ to the work for $b\to x$ if such a process exists, or to minus the work for $x\to b$ otherwise. Equality of work at fixed endpoints gives independence of the chosen process in either direction. When both directions are available, the two formulas agree by the zero work of a closed process. In particular $U_b(b)=0$.

For a process $p:x\to y$, one can prepend a process $b\to x$ when it exists. If $y\to b$ is available, one can append it. In the remaining case the route $x\to b\to y$ has the same endpoints as $p$. In every case additivity gives

$$
U_b(y)-U_b(x)=W_{\mathrm{on}}(p).
$$

If two functions $U,V$ reproduce every measured adiabatic work, then on each link involving $b$ their difference satisfies $V(x)-U(x)=V(b)-U(b)$. Adding any real constant leaves all measured differences unchanged, so every choice of normalization $U(a)=0$ gives exactly one solution, even if the normalization state $a$ is distinct from $b$ and has fewer adiabatic links. When $a$ itself can be used to build a solution by the signed-work construction, the two constructions satisfy $U_a(x)=U_b(x)-U_b(a)$.

Lean checks the signed-work formulas, the work identity on every process, uniqueness of the additive constant, and existence and uniqueness at a prescribed zero in `TasakiThermo/InternalEnergy.lean`. The assumptions apply to a fixed system and leave the physical provenance of the work equality and reference condition to the model of that system.

The adiabatic restriction of the general operations gives the same internal-energy construction. For any general operation define heat entering the system by $Q=\Delta U-W_{\mathrm{on}}$. The energy difference telescopes on consecutive operations, so their heats add. Heat is invariant under an energy shift, vanishes on adiabatic operations, and changes sign for the oppositely directed operation that undoes the work exchange. If the system returns to its initial state, the work delivered to the exterior equals the net heat received.

## 3. Carnot heat ratios and absolute temperature

Let the environments be labels $a,b,c$. Represent the heat exchange of a cyclic device by a function on these labels, positive when the device receives heat. Write $e_a(q)$ for the exchange supported at $a$ with amount $q$. The Kelvin condition forbids an admissible exchange $e_a(q)$ with $q>0$. We assume that admissible cycles may be added and rescaled by any positive factor, so a cycle with positive intake can be normalized to unit intake. Reversibility at this level means the negative exchange can also be realized by a cycle.

Suppose a reversible cycle between $a,b$ realizes $e_a(1)-e_b(r)$ with $r>0$. Add its reverse to any admissible cycle $e_a(1)-e_b(s)$. The composite exchange is $e_b(r-s)$, so Kelvin's condition gives $r\le s$. If the second cycle is also reversible, exchanging their roles proves $r=s$. The reversible heat ratio is thus independent of the device. It also bounds the efficiency $1-s$ of any admissible engine with the same normalized intake.

The exchange with ratio $r$ between $a,b$ can be added to $r$ copies, in the sense of positive rescaling, of the exchange with ratio $s$ between $b,c$. The intermediate environment cancels, giving the ratio $rs$ between $a,c$. Assume that every ordered pair has such a reversible exchange. Choose a reference environment $b_0$ and a positive calibration $T_0$. If $R(b_0,b)$ is the unique ratio to $b$, define $T(b)=T_0R(b_0,b)$. Multiplicativity yields $R(a,b)=T(b)/T(a)$. This positive scale has $T(b_0)=T_0$ and is unique with this calibration. `HeatRatios.lean` proves the comparison, composition, and calibration results using the Kelvin condition on cyclic exchanges.

## 4. Entropy and differentiability

First consider a cycle exchanging finitely many heat amounts $q_i$ with environments at temperatures $T_i$. Attach reversible exchanges that transfer each $q_i$ to the reference environment and cancel the original exchange at its bath. The residual heat taken from the reference is $T_0\sum_i q_i/T_i$. Kelvin's condition gives $\sum_i q_i/T_i\le 0$. For a reversible cycle the reverse gives the opposite inequality. Lean proves both statements in `FiniteClausius.lean` with the reference scale calibrated to one.

For general reversible paths take the Clausius cycle equality $\oint\delta Q_{\mathrm{rev}}/T=0$ and additivity of this integral as inputs. The finite-bath theorem explains the equality in the discrete model. Passing to the continuum requires control of the admissible paths and a limiting theorem. If paths $P,Q$ share endpoints, concatenate each with the reversal of $Q$. The two resulting cycles have integral zero, giving the same integral for $P$ and $Q$. On a region reachable by reversible paths from a reference, define $S$ by their integral from that reference. Then $S(y)-S(x)=\int_{x\to y}\delta Q_{\mathrm{rev}}/T$.

In a single-phase chart with coordinates $x=(U,V)$, assume that every sufficiently short straight segment represents a reversible path and that its integral is that of the covector $\omega_x(h)=(h_U+p(x)h_V)/T(x)$. At an interior point where $T>0$ and $T,p$ are continuous, the error in replacing the segment integral by $\omega_x(h)$ is bounded by
$$
\|h\|\sup_{0\le t\le 1}\|\omega_{x+th}-\omega_x\|.
$$
Continuity makes the error $o(\|h\|)$. The full Fréchet derivative is $dS=(dU+p\,dV)/T$. In particular, along an energy slice the derivative is $1/T$, positive at such a point. The theorem `EntropyDifferential.hasFDerivAt_constructed_entropy` applies to the entropy constructed from reversible paths.

## 5. Free energy and equilibrium

At fixed temperature define $F=U-TS$. If an isothermal operation obeys $Q\le T\Delta S$, the heat definition gives $-W_{\mathrm{on}}\le F(x)-F(y)$. A reversible comparison operation with $Q=T\Delta S$ attains this bound. One can obtain the inequality directly from Kelvin's condition when any competing operation can be followed by the reverse of the comparison operation to make a single-bath cycle. The net heat of that cycle is $Q-Q_{\mathrm{rev}}$ and must be nonpositive. The match between the operation and exchange models, and the existence of the reversible comparison, are explicit hypotheses.

At a fixed temperature and imposed pressure $p$ consider the admissible volume set $D$. Define
$$
G(T,p)=\inf_{v\in D}\{F(T,v)+pv\}
      =-\sup_{v\in D}\{(-p)v-F(T,v)\}.
$$
This is the negative of the Legendre–Fenchel transform in volume, evaluated at slope $-p$. For a bounded-below objective, an admissible state attains $G$ exactly when it minimizes $F+pv$ against every admissible volume. At an interior differentiable minimizer its slope satisfies $\partial F/\partial v=-p$. The transform identity applies to general volume domains. The equilibrium characterization applies when a state attains the infimum.

## 6. The four strokes of an ideal-gas Carnot cycle

Take a fixed amount $n>0$ of gas with $pV=nRT$ and $U=nc_VT$ in a fixed normalization, where $R,c_V>0$. Use a log-volume parameter $u$ with $V(u)=V_0e^u$ for $V_0>0$. Then $V'(u)=V(u)$, so the pressure-work integrand is $pV'=nRT(u)$. For an isotherm at $T$ the work on the gas from $a$ to $b$ is $-nRT(b-a)$ and the absorbed heat is $nRT(b-a)$. On the profile $T(u)=T_*e^{-\alpha(u-u_*)}$ with $\alpha=R/c_V$, differentiation gives $U'=-nRT(u)$. The fundamental theorem of calculus gives $W_{\mathrm{on}}=\Delta U$ for either orientation and hence $Q=0$. The adiabatic profiles are taken to be realized quasistatically within the ideal-gas model.

Let the hot expansion have width $w>0$ in $u$ and put $\ell=\log(T_h/T_c)/\alpha>0$ for $0<T_c<T_h$. The endpoints in $(T,u)$ are
$$
(T_h,0)\longrightarrow(T_h,w)\longrightarrow(T_c,w+\ell)
\longrightarrow(T_c,\ell)\longrightarrow(T_h,0).
$$
The first adiabat is anchored at $u=w$ and the last at $u=0$. Their temperature profiles take the value $T_c$ at the two shifted volumes. The computed heat and work on the gas are

| Stroke | Heat entering the gas | Work on the gas |
|---|---|---|
| Hot isothermal expansion | $nRT_hw$ | $-nRT_hw$ |
| Adiabatic expansion | $0$ | $nc_V(T_c-T_h)$ |
| Cold isothermal compression | $-nRT_cw$ | $nRT_cw$ |
| Adiabatic compression | $0$ | $nc_V(T_h-T_c)$ |

Lean checks the four endpoint equalities in $(T,V)$, the directions of all four strokes, positivity of temperature and volume, the oriented work integrals, and all four heat amounts. The cycle delivers positive net work $nR(T_h-T_c)w$. Dividing by the positive hot intake yields $\eta=1-T_c/T_h$.

## 7. First-order transitions and phase coexistence

At fixed $T$ let $F_1,F_2$ denote the pure-phase Helmholtz functions. Suppose the same line $g-pv$ supports them at volumes $v_1,v_2$ inside their admissible domains. Then each $F_i(v)+pv$ is bounded below by $g$ and equals $g$ at $v_i$. Thus the two volumes have the same equilibrium Gibbs value. At a differentiable interior contact the two Helmholtz slopes are both $-p$.

A mixed state with fraction $\lambda\in[0,1]$ of phase 1 is modeled by the affine averages of volume and free energy. The separate supporting inequalities give a lower bound $g$ for the pressure-shifted energy of any such mixture. Taking the two contact volumes attains $g$ for every fraction. The contact states and their mixtures therefore share the equilibrium Gibbs value at this temperature and pressure.

For temperature variation at fixed pressure, let $g_1(T)$ and $g_2(T)$ be the smooth pure-phase Gibbs branches near a coexistence point $T_*>0$. Suppose $g_1(T_*)=g_2(T_*)$ and their derivatives there are $-S_1,-S_2$ with $S_1<S_2$. For the equilibrium envelope $g_{\mathrm{eq}}=\min(g_1,g_2)$, secant slopes to the right of $T_*$ are the minima of the two branch slopes, while those to the left are their maxima. Passing to the limits gives the left slope $-S_1$ and the right slope $-S_2$. Equality of the Gibbs values implies an enthalpy difference $L=T_*(S_2-S_1)>0$, which is the latent heat for the transition at fixed pressure with only pressure–volume work. The slope jump is $-L/T_*$, and the envelope is not differentiable at $T_*$. The single-phase regularity statement of Section 4 can apply within each phase even when this equilibrium derivative fails at coexistence.

For a concrete example, take $F_1(T,v)=(v-1)^2-(T-1)$ and $F_2(T,v)=(v-2)^2-2(T-1)$ on $v>0$. At $T_*=1,p=0$ the line $g=0$ supports the phases at distinct volumes $1,2$. Every fraction of these contact states is a minimizing mixture. The pure Gibbs branches have temperature slopes $-1,-2$. Lean checks the supporting inequalities, the Gibbs minima, the latent heat $L=1$, and the derivative jump $-1$.

## Scope and reproduction

The model is for fixed systems and two-phase coexistence. The general-operation model assumes additive work, a first-law axiom for adiabatic work, and a reference accessible in one direction or the other from each state. The cyclic-exchange model assumes Kelvin's condition, closure under composition and positive scaling, and the availability of reversible connectors. Continuous reversible heat needs its own cycle identity. Local entropy differentiability needs realizable short reversible segments and continuous pressure and temperature. The free-energy and cycle results add, respectively, an attainable isothermal comparison and the stated constitutive laws. The two-phase model uses affine mixing and takes the equilibrium Gibbs function to be the lower envelope of the available pure phases. The accompanying assumption table identifies these inputs by declaration.

The attached source tree pins Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`. Running `lake build` in the project directory checks all seven sections. The reproduction notes list the theorem and axiom checks. The thermodynamic assumptions enter as parameters to the proofs. The principal results use the standard Lean axioms `propext`, `Classical.choice`, and `Quot.sound`.

## References

1. H. Tasaki, *Thermodynamics: A Modern View*, Baifukan (2000, in Japanese), chapters 3–8 and Appendix A. [Author's site and table of contents](https://haltasaki.github.io/books/TD/index.html).
2. Ayumu, *Adiabatic Accessibility and Carnot Bounds in Lean 4*, ayumuRxiv:2612.00010v1 (2026). [Article and Lean sources](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00010v1/).
3. Ayumu, *From Kelvin's Principle to the Entropy Principle: A Lean 4 Derivation Following Tasaki's Operational Thermodynamics*, ayumuRxiv:2612.00014v1 (2026). [Article and Lean sources](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00014v1/).
