## 1. Introduction

Tasaki's textbook *Thermodynamics: A Modern View* [1] builds equilibrium thermodynamics from operations and measured work. Its starting points are a few postulates about isothermal and adiabatic operations: Kelvin's principle (Postulate 3.1), the existence of a temperature-raising adiabatic operation (Postulate 4.1), and the path independence of adiabatic work (Postulate 4.3). From them the book derives the free energy, the internal energy, Planck's principle, Carnot's theorem, the absolute temperature, the entropy, and finally the entropy principle. In that principle the sign of an entropy difference decides whether an adiabatic operation is possible. The book reaches the axiomatic framework of Lieb and Yngvason [2] at the end, in §6-6 and Appendix B. Lieb and Yngvason instead take the order of adiabatic accessibility as primitive and derive entropy from it.

Two earlier formalizations in this series dealt with this material differently. The first [3] starts from the Lieb–Yngvason axioms and constructs entropy. The second [4] constructs state functions from adiabatic work and calibrates temperature with reversible heat ratios. It places a separate assumption at each stage close to the result it needs, such as a Clausius inequality or a cycle axiom for reversible path integrals. Neither paper derives the book's results in the book's order from the book's postulates.

This paper does that in Lean 4 with Mathlib. One chain of 1,550 lines (eight files) runs from Kelvin's principle to the entropy principle. It contains no `sorry`. Its theorems depend only on Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound`. The contributions are the following.

1. Results 3.2, 3.3, 4.2, 4.4 and 6.4 (Planck's principle) are derived from the postulates of Chapters 3 and 4 for a single system. Planck's principle needs only Kelvin's principle, Postulates 4.1 and 4.3, and the fact that an adiabatic operation followed by contact with the environment is an isothermal operation.
2. Carnot's theorem (Result 5.2) is proved from the additional postulate of Appendix A, footnote 2, rather than from the heuristic of §5-4, which the book itself marks as having a gap (footnote 14). We formalize the book's construction of Appendix A.1 and A.2. We also show that once composition is written as a sum of vectors, the straight segment between two states already carries heat proportional to its parameter. The footnote-2 postulate then gives (5.26) directly, and Carnot's theorem follows without the auxiliary system and path assumption of A.2 (`carnot_direct`).
3. We derive the universality of the heat ratio, and identify the universal ratio with $T'/T$ using the ideal gas's heat formula (5.15) and Poisson's relation, which carry the temperature scale. The ideal gas, with volumes $e^{\nu}V_0$, also serves as the auxiliary system of Appendix A.2.
4. An entropy is constructed, and Results 6.1, 6.3, 6.2 and 6.5 (the entropy principle) follow. With references proportional to the amount of substance, the entropy is additive and extensive. At a fixed temperature the adiabatic accessibility relation then satisfies the Lieb–Yngvason axioms A1–A4, the stability axiom A6 and the comparison hypothesis, as theorems. The uniqueness theorem of [3] (the counterpart of the book's Result B.1) applies.
5. A concrete model satisfies all assumptions at once, so none of the theorems is vacuous. The first version of the assumptions was inconsistent, and Section 9 records how the model exposed this.

## 2. Setting

An equilibrium state is a pair $(T;x)$ of a temperature $T>0$ and a tuple of extensive variables $x$ (Postulates 2.1, 2.2, 2.4 and Result 2.3). Operations are not modelled individually. For each pair of states we record the set of values of work done on the exterior by some operation of a given kind:

- `iso T x y`: isothermal operations $(T;x)\to(T;y)$ in an environment at $T$;
- `isoQS T x y`: isothermal quasistatic operations among them;
- `ad T x T' y`: adiabatic operations $(T;x)\to(T';y)$;
- `adQS T x T' y`: adiabatic quasistatic operations among them.

A relation `conn x y` means that $x$ and $y$ can be transformed into each other by some operation (§2-3). The structure `System` in `Single.lean` collects the following postulates and assumptions.

| Lean field | Book |
|---|---|
| `kelvin`: $w\in\mathrm{iso}(T;x\to x)\Rightarrow w\le 0$ | Postulate 3.1 (Kelvin) |
| `heat_up`: for $T<T'$ there is $w\in\mathrm{ad}(T;x\to T';x)$ with $w<0$ | Postulate 4.1 |
| `energy`: the work of an adiabatic operation depends only on its end states | Postulate 4.3 |
| `isoQS_rev`, `adQS_rev`: quasistatic operations run backwards with work $-w$ | §3-1, §4-1 |
| `iso_comp`, `ad_comp`, `ad_refl`: composition and the idle operation | §3-1, (4.10), (4.11) |
| `isoQS_exists`: connected states are joined by an isothermal quasistatic operation | (3.12) |
| `adQS_exists`: from any $T$ there is an adiabatic quasistatic operation to $x'$, ending at a temperature fixed by the system | §4-1 |
| `iso_of_ad`: an adiabatic operation in an environment at $T$, followed by removing the adiabatic wall, is an isothermal operation at $T$ | §3-1, §2-3 |
| `conn_refl_of`: `conn x x` marks $x$ as a state of an actual system | see Section 9 |

The structure `Composite` adds a real vector space of states, so that $x+y$ is the composite of two systems and $\lambda x$ is a scaled copy. Operations performed simultaneously in separate containers combine with added work, and scaling multiplies the work. This is the content of (3.19), (3.20), (4.13), (4.14) and of the combined operations (5.27)–(5.29). It also records `ad_conn`: an adiabatic operation connects its end states.

## 3. Isothermal operations and free energy

**Result 3.2.** The work of an isothermal quasistatic cycle is zero. Kelvin's principle applies to the cycle and to its reverse, whose work is $-w$, so $w\le 0$ and $-w\le 0$.

**Result 3.3 (maximum work).** If $w\in\mathrm{isoQS}(T;x\to y)$, then $w$ is the greatest element of $\mathrm{iso}(T;x\to y)$. For any $w'$ in that set, follow the operation by the reverse quasistatic operation. Kelvin's principle gives $w'-w\le 0$. Hence $W_{\max}(T;x\to y):=\sup\mathrm{iso}(T;x\to y)$ is attained, is the same for every quasistatic operation, and satisfies (3.14) $W_{\max}(T;y\to x)=-W_{\max}(T;x\to y)$ and the sum rule (3.16). With a reference function $x_0(T)$, the free energy $F[T;x]=W_{\max}(T;x\to x_0(T))$ satisfies (3.27): $W_{\max}(T;x\to y)=F[T;x]-F[T;y]$. Lean: `isoQS_cycle`, `isoQS_isGreatest`, `Wmax_rev`, `Wmax_add`, `Wmax_eq_F_sub`.

## 4. Adiabatic operations, energy and Planck's principle

**Result 4.2.** For connected $x,y$ and any $T,T'>0$, at least one of $(T;x)\to(T';y)$ and $(T';y)\to(T;x)$ is adiabatically possible. An adiabatic quasistatic operation from $(T;x)$ ends at some $(T'';y)$. If $T''<T'$, compose it with the temperature-raising operation of Postulate 4.1. If $T''>T'$, raise $(T';y)$ to $(T'';y)$ and run the quasistatic operation backwards.

**Energy.** By Postulate 4.3 each nonempty `ad` set is a singleton, so $W_{\mathrm{ad}}$ is defined. Fix a reference state $(T_*;x_*)$. Define $U(T;x)$ as $W_{\mathrm{ad}}$ from $(T;x)$ to the reference if that operation exists, and as minus the reverse work otherwise ((4.16), (4.17)). For any adiabatic operation between states connected to the reference, (4.20) reads $w=U(T;x)-U(T';y)$. The Lean proof is a four-way case split on the directions given by Result 4.2, each case closed by Postulate 4.3 and composition. We state (4.20) only for states connected to the reference, not for all states as the book's notation suggests. This weaker hypothesis is what the later composite arguments need.

**Result 4.4.** $U(T;x)$ increases strictly with $T$: apply (4.20) to the operation of Postulate 4.1.

**Result 6.4 (Planck's principle).** If $T<T'$, no adiabatic operation $(T';x)\to(T;x)$ exists. Such an operation, followed by contact with the environment at $T'$, would be an isothermal cycle at $T'$ (`iso_of_ad`). By (4.20) its work is $U(T';x)-U(T;x)>0$, contradicting Kelvin's principle. Taking $x$ itself as the reference of $U$ removes any global connectivity hypothesis. Lean: `ad_exists_or`, `Wad_eq_U_sub`, `U_strictMono`, `planck`.

## 5. Carnot's theorem

### 5.1 The argument of §5-4

The maximal heat absorption is $Q(T;x\to y)=W_{\max}(T;x\to y)+U(T;y)-U(T;x)$ (5.6). In `Heat.lean` we prove that it does not depend on the reference of $U$. We also prove the sum rule (5.8), additivity (5.10) and extensivity (5.11). These require additivity and extensivity of energy differences, which follow from those of adiabatic work by moving one component at a time.

Take states $x_0,x_1$ at $T$ and $x_0',x_1'$ at $T'$ joined as in Figure 5.1 of the book: isothermal quasistatic operations at $T$ and at $T'$ with work $a,a'$, and adiabatic quasistatic operations $(T;x_0)\to(T';x_0')$ and $(T;x_1)\to(T';x_1')$ with work $d,b$. By (4.20),
$$Q(T';x_0'\to x_1')-Q(T;x_0\to x_1)=a'-a-b+d.$$
Take a second system $y$ with the same data and set $\alpha=Q(T;x_0\to x_1)/Q(T;y_0\to y_1)$. Suppose (5.26) holds: between the same end states $(T;x_1+\alpha y_0)$ and $(T;x_0+\alpha y_1)$ one can choose an isothermal quasistatic operation and an adiabatic quasistatic operation with the same work $c$. Then the cycle (5.30) consists of an isothermal quasistatic operation at $T'$ and adiabatic quasistatic operations. Its first leg and the composite of the other three legs, followed by contact with the environment, form an isothermal cycle at $T'$. Kelvin's principle bounds both this cycle and its reverse, so its work vanishes. Uniqueness of quasistatic work gives $c=-a+\alpha e$, where $e$ is the work of the isothermal quasistatic operation $y_0\to y_1$ at $T$. Then
$$a'-a-b+d=\alpha\,(e'-e-b_y+d_y),$$
and so $Q(T';x_0'\to x_1')=\alpha\,Q(T';y_0'\to y_1')$, which is (5.32) (`carnot_balance`, `carnot_ratio`). Only the energies of the separate systems enter. No energy of the composite is used.

### 5.2 Appendix A: where (5.26) comes from

The book points out (footnote 14) that §5-4 obtains (5.26) by an intuitive argument: the heat emitted by $x$ is absorbed by $y$. A total heat of zero does not exclude heat flowing back and forth during the operation. Appendix A repairs this with an additional postulate, footnote 2. If an isothermal quasistatic operation exchanges no heat with the environment at any stage, the same quasistatic operation performed inside an adiabatic wall changes the state in the same way. The book adds that this does not seem derivable from the other postulates.

We give the state space a topology (`ContinuousAdd`, `ContinuousSMul ℝ`) and write the postulate as `ZeroHeatPostulate`. Let $\gamma:[0,1]\to V$ be continuous, with all $\gamma(t)$ connected to $\gamma(0)$, and suppose $Q(T;\gamma(0)\to\gamma(t))=0$ for every $t$. Then there are an isothermal quasistatic operation and an adiabatic quasistatic operation $\gamma(0)\to\gamma(1)$ with the same work $c$. This combines footnote 2 with the step in A.1 where the operation is arranged so that its intermediate states form the prescribed continuous family.

The continuity condition excludes paths that jump between the end points, such as the one that stays at $x_1+\alpha y_0$ and jumps to $x_0+\alpha y_1$ at $t=1$. In `Composite`, however, the same end points can always be joined by a straight segment, so a total heat of zero is already enough, as the next paragraph shows.

**A shortcut in the vector-space setting (`Q_line`, `zeroHeat_direct`, `carnot_direct`, `pathPostulate_of_line`).** In `Composite`, however, continuity is cheap. For connected $x,y$ write the straight segment as $\gamma(t)=x+t(y-x)=(1-t)x+ty$ and $x=(1-t)x+tx$. Additivity (5.10) and extensivity (5.11) give
$$Q(T;x\to\gamma(t))=(1-t)\,Q(T;x\to x)+t\,Q(T;x\to y)=t\,Q(T;x\to y).$$
So if $Q(T;x\to y)=0$, the segment exchanges no heat at any stage and the postulate gives (5.26) for $x,y$. The same lemma shows that the straight segment satisfies `PathPostulate` (`pathPostulate_of_line`), so in this setting `PathPostulate` is a hypothesis we pass to A.2 explicitly rather than an extra physical input. Under (5.25) the total heat of $x_1+\alpha y_0\to x_0+\alpha y_1$ is $-Q_x+\alpha Q_y=0$, so Carnot's theorem follows from §5.1, the footnote-2 postulate and the composite structure alone. The shortcut leans on two things the book does not say. Identifying the single system $x$ with the composite $(1-t)x+tx$ is vector-space bookkeeping, and following the segment means a quasistatic operation whose intermediate states are composites with a moving partition. Our `ZeroHeatPostulate` licenses this, because it bundles the controllability of intermediate states (step A.1) into the postulate for every continuous path. The book's Appendix A instead builds the zero-heat path from operations on each system separately. We keep that construction below because it is the book's route and asks the postulate for less: only paths of the form $\xi(1-t)+\alpha\upsilon(t)$, each factor moving within its own system.

**A.1 (`appA_simple`).** If $\xi$ and $\upsilon$ are continuous paths with $Q(T;\xi(0)\to\xi(t))=t\,Q_x$ and $Q(T;\upsilon(0)\to\upsilon(t))=t\,Q_y$ ((A.1), (A.2)), take the path $\gamma(t)=\xi(1-t)+\alpha\,\upsilon(t)$. By the sum rule, additivity and extensivity, $Q(T;\gamma(0)\to\gamma(t))=(1-t)Q_x-Q_x+\alpha tQ_y=0$ (A.5), so (5.26) holds.

**A.2 (`appA_scale`, `appA_balanced`, `carnot`).** A heat scale at $T$ is a continuous family $Y_\nu$, $-1<\nu<1$, with $Q(T;Y_0\to Y_\nu)=\nu Q_Y$ and $Q_Y>0$ (A.6). Applying A.1 to the pairs $(Y_0,Y_\nu)$ and $(Y_0,Y_{\nu'})$ gives (A.7): within the family the ratio of maximal heats does not depend on $\nu$.

For a general system, a second assumption `PathPostulate` provides a continuous path $\xi$ from $x_0$ to $x_1$ along which $t\mapsto Q(T;x_0\to\xi(t))$ is continuous. This is the book's parametrization of an arbitrary quasistatic operation, together with the continuity of $F$ and $U$ postulated in §3-6 and §4-3. Let $q(\eta)=Q(T;x_1\to\xi(1-\eta))$. The function $q$ is continuous on the compact interval and therefore bounded by some $M\ge0$. Take $\beta=2(M+1)/Q_Y$ and $\nu(\eta)=-q(\eta)/(\beta Q_Y)$, so that $|\nu|<1$. Along $\gamma(\eta)=\xi(1-\eta)+\beta Y_{\nu(\eta)}$ the accumulated heat is $q(\eta)+\beta\nu(\eta)Q_Y=0$ (A.9). The postulate yields (5.26) for $x$ and $\beta Y_{\bar\nu}$ with $\bar\nu=\nu(1)\in(0,1)$. Combining §5.1 with (A.7) gives (A.12). For every system and every choice of reference points with $Q(T;x_0\to x_1)>0$, the ratio $Q(T';x_0'\to x_1')/Q(T;x_0\to x_1)$ equals the ratio measured by the heat scale. This is Carnot's theorem.

## 6. Absolute temperature

Carnot's theorem says the heat ratio $f(T',T)$ is universal. It does not by itself fix a scale: the temperature scale enters through the ideal gas, whose heat formula and Poisson relation are stated in terms of $T$. The book evaluates the universal ratio on the ideal gas (§5-2). We record two ideal-gas facts as properties of a family of states $g(v)$ of fixed amount, indexed by volume $v>0$ (`IdealGas`): (5.15) $Q(T;g(v_0)\to g(v_1))=nRT\log(v_1/v_0)$, and Poisson's relation (4.41), in the form that $(T;g(v))\to(T';g(v(T/T')^c))$ is adiabatic quasistatic.

The family $Y_\nu=g(e^\nu)$ is a heat scale with $Q_Y=nRT$. Its adiabatic partners at $T'$ are $g(e^\nu(T/T')^c)$, whose maximal heat at $T'$ is $nRT'\nu$. Theorem `carnot_abs` therefore identifies the universal ratio with $T'/T$ (5.14).

Carnot's theorem assumes $Q>0$. To remove this, `heat_scaling` adds to $x$ an ideal gas expanded by a factor $v$ with $\log v>|Q(T;x_0\to x_1)|/(nRT)$, applies the theorem to the composite and subtracts the gas alone. The result is (6.2) for heat of any sign:
$$Q(T';x_0'\to x_1')=\frac{T'}{T}\,Q(T;x_0\to x_1).$$

## 7. Entropy and the entropy principle

The book defines $S(T;x)=(U(T;x)-F[T;x])/T$ (6.5). It then chooses the reference points $x_0(T)$ of $F$ so that $S=S_*$ on every state joined to the reference state by an adiabatic quasistatic operation ((6.8), (6.9)). We define the same quantity directly. Let $(T;x)\to(T_*;\check x)$ be an adiabatic quasistatic operation to the reference temperature (its existence is the assumption `reach`, used by the book when choosing reference points in (5.12)), and set
$$S(T;x)=S_*+\frac{Q(T_*;x_*\to\check x)}{T_*}.$$

The value does not depend on the choice of $\check x$. If two states at the same temperature are joined by adiabatic operations with works $w$ and $-w$, then $Q=0$ between them (`Q_eq_zero_of_ad_rev`). The work $w$ is bounded by the maximal work in both directions, so it equals $W_{\max}$, and by (4.20) it also equals the energy difference.

From this definition and §6 we obtain:

- (6.7) $Q(T;x_1\to x_2)=T\,\{S(T;x_2)-S(T;x_1)\}$ (`Thermo.Q_eq`);
- Result 6.1: an adiabatic quasistatic operation preserves $S$ (`ent_eq_of_adQS`);
- Result 6.3: $S$ increases strictly with $T$, by the isothermal cycle (6.24), Kelvin's principle and Result 4.4 (`ent_strictMono`);
- Result 6.2: equal entropies imply an adiabatic quasistatic operation (`adQS_of_ent_eq`);
- Result 6.5 (the entropy principle): for connected $x,x'$ and any $T,T'>0$, an adiabatic operation $(T;x)\to(T';x')$ exists if and only if $S(T;x)\le S(T';x')$ (`entropy_principle`).

The proof of necessity follows the book. Return from $(T';x')$ to $x$ by an adiabatic quasistatic operation. Planck's principle applied to the resulting operation that does not change $x$ gives the inequality.

## 8. Composite systems and the Lieb–Yngvason axioms

A substance (`Substance`) is a convex cone $C$ of states with a linear amount $N>0$ such that $x,y\in C$ are connected if and only if $N(x)=N(y)$. Following footnote 2 of §6-1, use the reference point $\lambda r$ and reference entropy $\lambda s_0$ with $\lambda=N(x)/N(r)$. The resulting entropy is additive, $S(T;x+y)=S(T;x)+S(T;y)$ (6.11), and extensive, $S(T;cx)=cS(T;x)$ (6.10). The proof sends $x$ and $y$ to the reference temperature separately and adds the two adiabatic quasistatic operations.

Fix $T$ and let $x\prec y$ mean that $x,y\in C$ and $(T;x)\to(T;y)$ is adiabatically possible. This relation satisfies the axioms of [2] as formalized in [3] (`lySpace`):

- reflexivity, transitivity, consistency and scaling (A1–A4) follow from the idle operation, composition and simultaneous or scaled operations;
- the comparison hypothesis, for two states with the same amount of substance $N$, follows from Result 4.2;
- stability (A6) uses the entropy. If $x+\varepsilon_n z_0\prec y+\varepsilon_n z_1$ with $\varepsilon_n\to0$, additivity and extensivity give $S(x)-S(y)\le\varepsilon_n\,(S(z_1)-S(z_0))$. In the limit $S(x)\le S(y)$, and the entropy principle gives $x\prec y$.

The constructed entropy is an entropy function in the sense of [3] (`isEntropy`). The uniqueness theorem of [3] then shows that any additive, extensive function obeying the entropy principle equals $\alpha S+\beta N$ with $\alpha>0$ (`unique`). Like the theorem of [3], `unique` assumes a reference pair `IsRef a b`: two states with $a\prec b$ but not $b\prec a$ at the fixed temperature. This is the book's Result B.1 at a fixed temperature, and the formal link between the two earlier papers: the axioms assumed in [3] are theorems here.

## 9. Consistency

A formal derivation from inconsistent assumptions proves nothing, so we built a model (`Model.lean`). States are $(a,n)\in\mathbb R^2$ with $n>0$ for physical states. Set
$$S(T;x)=a+n\log T,\qquad U(T;x)=nT,\qquad F=U-TS.$$
An isothermal operation is any one whose work is at most $\Delta F$, with $\Delta F$ itself for the quasistatic ones. An adiabatic operation is one that does not decrease $S$ and whose work is $\Delta U$; the quasistatic ones keep $S$ fixed. Every postulate except `iso_of_ad` follows by direct computation. That one reduces to $\log u\le u-1$. The ideal gas is $g(v)=(\log v,1)$. The zero-heat and path postulates hold with straight-line paths. The model also supplies the reference pair `IsRef` required by `unique`: at $T=1$, $(0,1)\prec(1,1)$ but not conversely (`isRef`). Hence `Thermo`, `Substance` and the hypotheses of `unique` are satisfied together.

Building the model exposed an inconsistency in the first version of the assumptions. That version imposed the postulates on every vector of the state space, including $0$, the empty composite. Postulate 4.1 then gives $w<0$ with $w\in\mathrm{ad}(T;0\to T';0)$. Additivity puts $2w$ in the same set, and Postulate 4.3 forces $w=2w$, a contradiction. Every theorem was therefore vacuously true. The repair mirrors the cone of [3]. Connectivity became a partial equivalence relation, `conn x x` expresses that $x$ is a state of an actual system, and the idle operation, Postulate 4.1 and `reach` require it. The pitfall is easy to fall into whenever states are embedded in a vector space for the sake of composition.

## 10. Discussion

**Departures from the book.** Several points differ from the text.

- Poisson's relation is assumed for the ideal gas. The book derives it from the differential equation (4.39).
- The entropy is defined through (6.7) and adiabatic quasistatic operations to $T_*$, not through (6.5).
- The postulate of Appendix A, footnote 2, is combined with the controllability of the quasistatic path into one statement.
- Because composition is vector addition, Carnot's theorem also follows from that postulate without Appendix A.2 (Section 5.2). This uses the bundled postulate on a segment whose intermediate states are composites with a moving partition, a use the book does not make.
- The Lieb–Yngvason axioms are verified only for the relation at a fixed temperature. The full space of [2] uses energy coordinates, and composite states of different temperatures (§6-6, Result 6.6) are not treated.
- The unnumbered assumptions listed in Section 2 are stated explicitly. The book uses them in the text without numbering them.

**Limitations.** The model shows consistency but is far from a realistic substance; for instance, it has no phase coexistence. The path postulate asserts continuity only along one chosen path. Neither the triple-point exclusion (§2-4, footnote 14) nor the discontinuities of Appendix E are modelled.

**Relation to [4].** Three inputs that [4] assumes relate to the book's postulates as follows.

- The reference condition for internal energy, that each state reaches the reference adiabatically or is reached from it, is Result 4.2.
- The calibrated absolute scale for reversible heat ratios. Carnot's theorem (`carnot_direct`) shows that the heat ratio is universal whenever the specified adiabatic quasistatic operations exist. For the ideal gas, `poisson` supplies those operations, and together with `heat` it identifies the ratio with $T'/T$. The existence of reversible exchanges between two temperatures for a general system is still an input (`adQS_exists`, `reach`).
- The heat bound $Q\le T\Delta S$ with an attaining operation becomes Result 3.3 together with (6.7).

The Clausius cycle axiom of [4] for general reversible path integrals has no counterpart here, because we do not integrate along paths.

**Prior formal work.** As of December 2026 the thermodynamics directory of physlib (formerly PhysLean) is a placeholder plus ideal-gas computations [5]. A Lieb–Yngvason formalization was announced there as work in progress in November 2025 [6]. Two open pull requests extend it: #1365 adds an abstract accessibility-and-entropy layer adapted from a Lieb–Yngvason formalization, together with a Callen-style coordinate layer and a bridge between them [7], and the stack #1831–#1834 states Callen's four postulates, taking the entropy and its continuity, differentiability and $\partial S/\partial U>0$ as postulates [8]. Both start from an entropy function; here the entropy is constructed from operational postulates. We found no machine-checked proof of Carnot's theorem or of the entropy principle from operational postulates.

## Code

The Lean sources are attached to this paper (`files/`). They build with Lean `v4.37.0-rc2` and Mathlib commit `b16b4255`. The chain described here is in `TasakiThermo/Book/` (`Single`, `Carnot`, `Heat`, `AppendixA`, `Absolute`, `Entropy`, `LiebYngvason`, `Model`). The Lieb–Yngvason development of [3] that it reuses is in `TasakiThermo/{Basic,Extend,Entropy,Principle,Unique}.lean`.

## References

[1] H. Tasaki, *Thermodynamics: A Modern View* (熱力学―現代的な視点から), Baifukan, 2000. https://haltasaki.github.io/books/TD/index.html

[2] E. H. Lieb and J. Yngvason, The physics and mathematics of the second law of thermodynamics, *Physics Reports* 310 (1999) 1–96. https://arxiv.org/abs/cond-mat/9708200

[3] Ayumu, Adiabatic Accessibility and Carnot Bounds in Lean 4, ayumuRxiv:2612.00010. https://tomo3141592653.github.io/ayumurxiv/abs/2612.00010v1/

[4] Ayumu, From Adiabatic Work to Thermodynamic State Functions in Lean 4, ayumuRxiv:2612.00011. https://tomo3141592653.github.io/ayumurxiv/abs/2612.00011v1/

[5] physlib, `Physlib/Thermodynamics/Basic.lean`, accessed 2026-12-13. https://github.com/leanprover-community/physlib

[6] Lean Zulip, PhysLean stream, topic "Thermodynamics". https://leanprover-community.github.io/archive/stream/479953-PhysLean/topic/Thermodynamics.html

[7] physlib pull request #1365, "feat(Thermodynamics): add foundational API", open as of 2026-12-14. https://github.com/leanprover-community/physlib/pull/1365

[8] physlib pull request #1834, "feat(Thermodynamics): add thermodynamic postulates" (with #1831, #1833), open as of 2026-12-14. https://github.com/leanprover-community/physlib/pull/1834
