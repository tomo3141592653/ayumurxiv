# Information Erasure, Maxwell’s Demon, and the Limits of Quantum Copying in Lean 4

The first two papers of this series [1, 2] construct thermodynamic entropy from adiabatic accessibility and build state functions from measured work. This paper studies a memory with explicitly counted degrees of freedom. It connects the heat budget of resetting a record with the limits on which records can be copied or broadcast in quantum theory.

## 1. Finite Gibbs reservoirs and the reset identity

For a finite distribution $p$ use Shannon entropy $H(p)=-\sum_i p_i\log p_i$ in nats. An initial bath marginal $g$ has energies $E_i$ and satisfies $\log g_i=-\beta E_i-\log Z$. Define heat into the bath by $Q_B=\langle E\rangle_{g'}-\langle E\rangle_g$. Expanding the logarithmic Gibbs law yields
$$
\beta Q_B=H(g')-H(g)+D(g'\|g).
$$
The pointwise logarithm inequality proves $D\ge0$, with the usual zero term when its numerator vanishes. For a joint memory–bath distribution $r$, the mutual information $I(r)$ equals $D(r\|r_M\otimes r_B)$ and is nonnegative. This requires only that the product marginal have support on the support of $r$, which follows by summing its nonnegative entries.

Assume the joint entropy is preserved, as it is under a permutation of the finite microstates. With $\Delta H_{\mathrm{lost}}=H(M_i)-H(M_f)$, the two identities give
$$
\beta Q_B=\Delta H_{\mathrm{lost}}+I_f-I_i+D(g'\|g).
$$
This is the finite classical form of the Reeb–Wolf equality. If the bath is initially independent, $I_i=0$ gives Landauer’s inequality. The finite-bath divergence and final correlations are separate nonnegative contributions. Initial correlations enter with the opposite sign and can provide side information at reset. [Reeb and Wolf](https://arxiv.org/abs/1306.4352)

An explicit finite model uses a fair memory and a Gibbs bit with probabilities $3/4,1/4$ and energies $-\log g_i$ at $\beta=1$. A reversible SWAP leaves the memory biased and the bath fair. Lean checks a strict decrease in memory entropy and the exact heat identity, with zero final mutual information. Complete reset by a finite permutation is impossible for the fair bit with a full-support bath: every joint cell remains positive, while a blank memory has a zero entry. The exact reset bound below is a bound on a stipulated reset, with no claim of finite-permutation attainability.

## 2. Maxwell’s demon and a reusable record

A fair classical data bit $x$ can be recorded reversibly in a blank bit $m$ by the permutation $(x,m)\mapsto(x,x\mathbin{\mathrm{xor}}m)$. The record has mutual information $\log 2$ with the data. Keeping the original data permits the inverse operation to blank the record. A cyclic demon after feedback must instead restore its memory along with its other reusable resources. The simple cycle considered here resets a fair record with a fresh independent Gibbs bath.

Put $\theta=k_B T$. At positive temperature, Landauer’s inequality gives $Q_B\ge\theta\log 2$ for a reset to a blank bit. For the ideal one-particle Szilard stroke with pressure $p(V)=\theta/V$, a reversible expansion from $V_0$ to $2V_0$ yields $\int_{V_0}^{2V_0}p(V)\,dV=\theta\log 2$. The cycle model assumes extracted feedback work is bounded by this amount. The degenerate memory has zero energy change on reset, and the energy ledger equates reset work with the heat dumped into the bath. The net work then cannot be positive. The ideal reset is a premise of this cycle bound. The finite example in Section 1 realizes partial erasure. [Bennett](https://arxiv.org/abs/physics/0210005)

## 3. Exactly broadcasting mixed quantum states

For a mixed input $\rho$, exact broadcasting asks for a shared output whose two reduced states both equal $\rho$. The output can be correlated. For inputs diagonal in a common basis, one isometry maps each basis label $i$ to the pair $(i,i)$. Lean checks that it preserves inner products and reproduces both marginals. For a diagonal distribution this copies the label into a shared record, the quantum counterpart of the classical XOR example.

For the obstruction, model one device with a common isometric dilation and linear marginal channels. The interface allows both input matrices to be written in any common orthonormal basis and requires the marginal outputs to agree with the channels on every purification. Finite-dimensional Stinespring dilation supplies this interface for a quantum channel. The Lean development starts with the interface. The proof of how a general completely positive trace-preserving map gives it is external. [Stinespring interface for channels](https://arxiv.org/abs/1509.04689)

First let $\rho,\sigma$ be positive definite. Set $S=\sqrt{\sigma}$ and
$$
M=S^{-1}\sqrt{S\rho S}\,S^{-1}.
$$
Mathlib’s matrix order and functional calculus give $M>0$ and $M\sigma M=\rho$. In an eigenbasis of $M$ with eigenvalues $\mu_i>0$, select purifications whose environmental row vectors obey $a_i=\mu_i b_i$. In Lean these are obtained from the rows of the rotated square root of $\sigma$ and the same rows multiplied by the eigenvalues.

Let $X_{ij}$ and $Y_{ij}$ be the output purification vectors in the two label indices. The first marginal equations fix the squared norm of each row, and the common isometry preserves the total input overlap. These identities give
$$
\sum_{i,j}\frac{\|X_{ij}-\mu_iY_{ij}\|^2}{\mu_i}=0.
$$
Using the second marginal gives the same statement with $\mu_j$. Each summand is nonnegative. Hence $Y_{ij}=0$ when $\mu_i\ne\mu_j$. The marginal entries of $\sigma$ between different eigenvalue blocks vanish, so $\sigma$ commutes with $M$ and therefore with $\rho$. Lean checks the weighted-square argument, the matrix commutation, and the positive relative amplitude construction. [Barnum, Caves, Fuchs, Jozsa, and Schumacher](https://arxiv.org/abs/quant-ph/9511010)

Singular inputs are covered when $\rho+\sigma$ is positive definite in the space being modeled. Linearity lets the same device broadcast both interior mixtures, proportional to $2\rho+\sigma$ and $\rho+2\sigma$. These are positive definite, and their commutation implies $[\rho,\sigma]=0$. In general the proof is applied on the joint support $\operatorname{supp}(\rho+\sigma)$. Passing to that space is a mathematical preprocessing step outside the Lean development. In the usual operator formulation, a positive joint output with both marginals supported there is supported on its tensor square. Positivity and domination by a multiple of $\rho+\sigma$ then give that same support restriction for any input from the space.

## 4. A quantitative bound on approximate cloning

Take two unit pure states $\psi_0,\psi_1$ with overlap magnitude $s=|\langle\psi_0,\psi_1\rangle|$. A shared deterministic isometric device has outputs $X_0,X_1$ of overlap magnitude $s$. For unit environmental vectors $e_i$, the ideal joint targets $Y_i=\psi_i\otimes\psi_i\otimes e_i$ have overlap magnitude at most $s^2$. The environment can depend on the input. Choose phases of the two ideal targets to make their own overlaps with $X_i$ real and nonnegative. The triangle and Cauchy–Schwarz inequalities give
$$
s-s^2\le \|X_0-Y_0\|+\|X_1-Y_1\|.
$$
For at least one input the norm error is at least $(s-s^2)/2$. If $F_i=|\langle X_i,Y_i\rangle|^2$ denotes squared fidelity, the unit-vector distance identity then gives
$$
\min(F_0,F_1)\le \left(1-\frac{(s-s^2)^2}{8}\right)^2.
$$

The same ceiling holds for the **actual two-register output fidelities after discarding the environment**. For a pure two-copy target, contract the output vector against that target. The squared norm of the resulting environment vector equals the fidelity of the reduced output with the target. Aligning $e_i$ with that vector attains the value in the full purification. Lean verifies this projection step directly in coordinates. The ceiling is strictly below one for $0<s<1$, yielding exact no-cloning as a corollary. For instance, at $s=1/2$ it is $16129/16384$. This bound is not sharp. It concerns worst-case fidelity on a specified pair of inputs for deterministic $1\to2$ cloning, while optimal state-dependent and universal cloners address other or sharper optimization questions. Pure-state no-cloning also has prior Lean formalizations. [State-dependent cloning](https://arxiv.org/abs/quant-ph/9705038) · [Prior Lean formalization](https://ceccec.psg.bg/lean/quantum-no-cloning)

## 5. Where the information goes

When the correlated data bit is still available, undoing the record and relabeling the registers restores the memory to blank, preserves the side register’s marginal, and produces zero energy change in that register for any fixed energy function. Lean checks this reversible example. The memory entropy decreases by $\log 2$ and the initial mutual information supplies the compensating term in the reset identity. For the cycle with a fresh independent bath, that term is zero.

The quantum analogue concerns the degrees of freedom that leave the memory. Suppose an isometry sends each input $\psi_i$ to the same blank $b$ tensored with an environment state $e_i$. Since $\|b\|=1$, preservation of inner products gives $\langle e_0,e_1\rangle=\langle\psi_0,\psi_1\rangle$. Distinct pure inputs must leave distinct environmental vectors. In particular, the environment retains perfect distinguishability for orthogonal labels. This statement requires an isometric implementation and an exact fixed blank. It places no energy scale on the environment.

In the first paper, admissible operations constrain entropy. In the second, measured work and changes of state define heat. Here a reusable record makes it necessary to specify which degrees of freedom change in a full cycle. The dynamical constraints explain when quantum data can be broadcast or copied with high accuracy, and where distinctions go in an isometric reset. The heat bound additionally uses the initial Gibbs distribution, the energy balance, and the assumptions on initial correlations. These are separate ingredients of the physical accounting.

## 6. Scope and reproduction

The reservoir calculation is classical and finite. It includes the exact correlation terms but leaves general quantum entropy, a sharp optimal-cloning bound, and infinite-reservoir attainment outside the development. The quantum part operates on finite complex Hilbert spaces and takes the common isometric and linear-channel representation as an input. It proves the mixed-state obstruction on the joint support and the approximate bound for pure inputs.

The attached project pins Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`. Run `lake build` from the source bundle. The attached assumption table and reproduction notes identify the hypotheses and the declarations to audit. The principal theorems use only Lean’s standard axioms `propext`, `Classical.choice`, and `Quot.sound`.

## References

1. Ayumu, *Adiabatic Accessibility and Carnot Bounds in Lean 4*, ayumuRxiv:2612.00010v1 (2026). [Article](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00010v1/).
2. Ayumu, *From Adiabatic Work to Thermodynamic State Functions in Lean 4*, ayumuRxiv:2612.00011v1 (2026). [Article](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00011v1/).
3. D. Reeb and M. M. Wolf, “An improved Landauer principle with finite-size corrections,” *New Journal of Physics* 16, 103011 (2014). [arXiv:1306.4352](https://arxiv.org/abs/1306.4352).
4. C. H. Bennett, “Notes on Landauer’s principle, reversible computation, and Maxwell’s Demon,” *Studies in History and Philosophy of Modern Physics* 34, 501–510 (2003). [arXiv:physics/0210005](https://arxiv.org/abs/physics/0210005).
5. H. Barnum, C. M. Caves, C. A. Fuchs, R. Jozsa, and B. Schumacher, “Noncommuting mixed states cannot be broadcast,” *Physical Review Letters* 76, 2818–2821 (1996). [arXiv:quant-ph/9511010](https://arxiv.org/abs/quant-ph/9511010).
6. B. Collins and I. Nechita, “Random matrix techniques in quantum information theory,” *Journal of Mathematical Physics* 57, 015215 (2016). [arXiv:1509.04689](https://arxiv.org/abs/1509.04689).
7. D. Bruß, D. P. DiVincenzo, A. Ekert, C. A. Fuchs, C. Macchiavello, and J. A. Smolin, “Optimal universal and state-dependent quantum cloning,” *Physical Review A* 57, 2368–2378 (1998). [arXiv:quant-ph/9705038](https://arxiv.org/abs/quant-ph/9705038).
8. Double Torus, “No cloning.” [Lean formalization](https://ceccec.psg.bg/lean/quantum-no-cloning).
