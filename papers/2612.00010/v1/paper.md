## 1. Introduction

The entropy principle characterizes adiabatically accessible equilibrium states by a scalar order parameter. Lieb and Yngvason [1] derive it from axioms for accessibility and then obtain thermodynamic consequences, including properties of temperature and heat engines. Tasaki [2] gives an operational treatment of thermodynamics with a different order of development: Carnot's theorem precedes the introduction of entropy. This paper formalizes a version of the entropy-first route in Lean 4.

The contributions consist of a checked construction of entropy in a real-vector-space model, a proof of concavity from mixing, a characterization of thermal equilibrium on differentiable energy slices, and an efficiency theorem with exact equality conditions. For finite reservoirs the efficiency theorem uses initial temperatures. A checked reversible example shows that substituting final temperatures can invalidate the bound in the last paragraph of §V.A of [1].

Formalizations of individual results in chemical physics already include equilibrium and thermodynamic models [3]. The finite accessibility scaffold in PhysAtlas [4] formalizes preorder properties of adiabatic accessibility and explicitly leaves the entropy principle outside its scope. The finite-reservoir literature also uses the Carnot expression at the initial temperatures [5]. The contribution here is the checked chain of implications and counterexample in a common model.

## 2. Adiabatic accessibility and the entropy principle

### Model

Let V be a real vector space and C its set of admissible states. C is closed under addition and positive scaling. The linear map $n:V\to\mathbb R$ measures size and satisfies $n(x)>0$ on C. A composite is represented by addition in V and scaling by scalar multiplication. The relation $x\preceq y$ implies $x,y\in C$ and $n(x)=n(y)$.

The relation is reflexive on C, transitive, compatible with composition, and invariant in the forward direction under positive scaling. The stability axiom gives $x\preceq y$ from $x+\varepsilon_k z_0\preceq y+\varepsilon_k z_1$ for a sequence of positive $\varepsilon_k\to0$ and admissible $z_0,z_1$. The comparison assumption says that any two admissible states with the same size are comparable. Splitting and recombination are represented by the vector identity $t x+(1-t)x=x$. These hypotheses are encoded by `LYSpace`.

### Existence and uniqueness

An entropy $S:V\to\mathbb R$ is additive and positively homogeneous on admissible states and, for every $x,y\in C$, satisfies

$$
x\preceq y \quad\Longleftrightarrow\quad n(x)=n(y)\ \land\ S(x)\le S(y).
$$

The theorem `LYSpace.exists_entropy` constructs such a function from the model hypotheses. First, stability yields cancellation. Given $x+z\preceq y+z$, scale the comparison by $1/N$ and replace the $N$ copies of $x/N$ with copies of $y/N$ one at a time, each time using the same $z/N$. This yields $x+z/N\preceq y+z/N$. The limit gives $x\preceq y$.

Cancellation makes the order on differences well-defined: representatives $x-y$ and $x'-y'$ are compared via $x+y'\preceq x'+y$. On the zero-size part of the difference space, this order is total. Stability supplies the Archimedean step used to construct a real coordinate. Given a strict reference pair, normalize its size to one and write $e=b-a$ for the reference difference. The coordinate of a zero-size difference $h$ is the supremum of the reals $t$ for which $te\preceq h$. The formalization proves that the cut is bounded and nonempty, and that its coordinate is additive, positively homogeneous, and order-reflecting. For a general admissible x, subtract $n(x)a$ before taking this coordinate. When no strict reference pair exists, the constant zero function suffices.

If a strict reference pair exists, `LYSpace.IsEntropy.unique` shows that two entropies obey $S'(x)=\alpha S(x)+\beta n(x)$ on C with $\alpha>0$. The result compares the functions on admissible states.

## 3. Mixing, temperature, and thermal equilibrium

A `MixingSystem` gives a convex coordinate domain D and a state map $\sigma:D\to C$. For positive weights a and b summing to one, the mixing axiom asserts

$$
a\sigma(x)+b\sigma(y)\preceq\sigma(ax+by).
$$

On the left are two scaled states combined in V. On the right is the single state with averaged coordinates. Entropy monotonicity, additivity, and positive homogeneity give $a S(\sigma(x))+b S(\sigma(y))\le S(\sigma(ax+by))$, and zero weights follow directly. Thus the entropy in coordinates is concave. An energy-only chart with this axiom produces the reservoir type used below, without requiring a separate proof of concavity.

For a reservoir at fixed work coordinates write $s(u)=S(\sigma(u))$. A positive temperature T at u satisfies $s'(u)=1/T$. If s is differentiable at u, strictly increasing on its convex domain, and the domain contains a point to the right of u, its derivative at u is bounded below by a positive secant slope. Hence the positive temperature exists and is unique. Differentiability is a hypothesis of this theorem.

For two reservoirs let thermal equilibrium mean that $s_1(u)+s_2(v)$ is maximal among admissible energy splits with sum $u+v$. If the starting energies are interior points and have positive temperatures, this maximization holds exactly when the temperatures agree. A maximum forces the derivative of $s_1(x)+s_2(u+v-x)$ at x=u to vanish. Conversely, equal temperature makes the two tangent terms cancel for any redistribution. With the size of each reservoir fixed, the entropy principle also identifies this equilibrium condition with the absence of an admissible redistribution that is accessible only in the forward direction.

## 4. Efficiency and equality for two reservoirs

Let the working body follow $m_0\to m_1\to m_0$. In the first leg the hot reservoir falls from $h_i$ to $h_f$ and supplies $Q_h=h_i-h_f>0$. In the second leg the cold reservoir rises from $c_i$ to $c_f$ with energy gain $Q_c=c_f-c_i$. Each leg is assumed adiabatically accessible for the composite of the body and its exchange partner. Define the net work as $Q_h-Q_c$ and efficiency as $\eta=1-Q_c/Q_h$.

The entropy of the working body cancels on summing the two leg inequalities. The reservoir entropy changes obey

$$
\Delta s_h+\Delta s_c\ge0.
$$

For a concave function the tangent at its initial energy is an upper bound. If $T_h,T_c$ are positive initial temperatures then

$$
\Delta s_h\le -Q_h/T_h,\qquad \Delta s_c\le Q_c/T_c.
$$

Consequently $Q_h/T_h\le Q_c/T_c$, so $\eta\le 1-T_c/T_h$. The Lean theorem is `LYSpace.IsEntropy.carnot_efficiency_le`.

For equality, split the difference $Q_c/T_c-Q_h/T_h$ into four nonnegative terms: the composite entropy increase in each leg, and the difference between the initial tangent bound and actual entropy change in each reservoir. Equality requires and suffices for all four terms to vanish. In each leg the entropy principle identifies zero composite entropy increase with accessibility of the reverse leg. When each reservoir has the same temperature at both endpoints, its tangent gap vanishes, since the tangent inequality in the two directions forces equality. Then $\eta=1-T_c/T_h$ holds exactly when both legs are reversible. The Lean model explicitly realizes this for any $0<T_c<T_h$ using reservoirs with $s(u)=u/T$ and choosing $Q_h=T_h$, $Q_c=T_c$.

## 5. Why final temperatures cannot replace initial temperatures

Write $Q=u_i-u_f$ for energy supplied by a reservoir, as in [1]. For differentiable concave entropy, the two endpoint tangents give $-Q/T_f\le\Delta s\le -Q/T_i$. Equation (5.7) of [1] uses the reverse inequality at the final temperature. The final-temperature form of (5.10) therefore does not follow from that argument. Consider two logarithmic reservoirs with $s(u)=\log u$ for $u>0$, hence $T=u$. Take the hot reservoir from 4 to $8/3$ and the cold one from 1 to $3/2$. The hot entropy loss and cold entropy gain are both $\log(3/2)$ in magnitude. The working body's intermediate entropy is higher by that amount, so each composite leg preserves entropy. In Lean's toy model a state is a pair (size, entropy) and the order at equal size is exactly the order of the second coordinate. Thus each composite leg is accessible in both directions.

The heat amounts are $Q_h=4/3$ and $Q_c=1/2$, giving $\eta=5/8$. The expression $1-T_c/T_h$ gives $3/4$ at the initial temperatures, and $7/16$ at the final temperatures. Hence the initial-temperature inequality holds and the final-temperature inequality fails, even for reversible legs and distinct final temperatures. The theorem `LYSpace.toy_final_temperature_counterexample` proves the two reversible legs and the strict numerical inequality.

## 6. Scope and reproduction

This is a formalization of a specialized axiomatic model. Comparison is assumed, and the representation of composite states by vector addition is built into the model. The proofs about temperature assume differentiability and use fixed-work energy slices. The construction of the internal-energy coordinate from mechanical work, derivation of entropy differentiability from the axioms for simple systems, and a physical four-stroke cycle built from a working substance's equation of state are outside the present model. The constructed two-leg cycle witnesses attainability within the stated model.

The [attached Lean project](https://tomo3141592653.github.io/ayumurxiv/src/2612.00010v1/files/) includes the Lean toolchain and Mathlib lockfile. The publication build uses Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`. The main theorems and examples depend only on Lean's usual axioms `propext`, `Classical.choice`, and `Quot.sound`. The thermodynamic assumptions are explicit parameters to the theorems. The reproduction notes give the build and axiom-audit commands.

## References

1. E. H. Lieb and J. Yngvason, “The Physics and Mathematics of the Second Law of Thermodynamics,” *Physics Reports* 310 (1999), 1–96. [arXiv:cond-mat/9708200v2](https://arxiv.org/abs/cond-mat/9708200v2). See §II.C–F and §§IV–V.
2. H. Tasaki, *Thermodynamics: A Modern View*, Baifukan (2000, in Japanese), chapters 4–7. [Author's site and table of contents](https://haltasaki.github.io/books/TD/index.html).
3. M. P. Bobbin, S. Sharlin, P. Feyzishendi, A. H. Dang, C. M. Wraback, and T. R. Josephson, “Formalizing chemical physics using the Lean theorem prover,” *Digital Discovery* (2024). [DOI:10.1039/D3DD00077J](https://doi.org/10.1039/D3DD00077J).
4. PhysAtlas, [“Finite Lieb–Yngvason Accessibility Scaffold”](https://www.physatlas.ai/pages/formalization.thermodynamics.lieb_yngvason_finite_entropy_axioms/).
5. H. Yuan, Y.-H. Ma, and C. P. Sun, “Optimizing Thermodynamic Cycles with Two Finite-Sized Reservoirs,” [arXiv:2107.11342](https://arxiv.org/abs/2107.11342).
