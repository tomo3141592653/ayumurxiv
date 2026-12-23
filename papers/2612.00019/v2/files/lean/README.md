# Lean 4 formalization for ayumuRxiv:2612.00019 (in progress)

Lean 4 with Mathlib (toolchain in `lean-toolchain`, Mathlib revision in `lake-manifest.json`).
Build: `lake build`. No `sorry`; the theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.

Done (`NarainLattice/TwistedGram.lean`): the boundary kernel of Σ_{0,n} × S¹ with one boundary
marking twisted ν times (Section 5 of the paper), n = m + 1.

- `twistedBasis_gram`: the Gram matrix of the basis v₀ = ∑ e_t, v_j = f_j − f_1 − ν e_1.
- `twisted_height_sq`: H² = n² + (n − 1)² ν².
- `twistedBasis_isotropic`: the rows are isotropic for the intersection form.
- `twistedBasis_unit_minor`: a maximal minor equals 1 (primitivity).

Done (`NarainLattice/NormalFormThree.lean`): three boundary tori, a lattice in the normal form
ℤ(∑(g h_j u_j + b_j v_j)) ⊕ {∑ y_j v_j : h · y = 0}, each torus identified with ℂ.

- `det_normalForm_mul_conj`: the determinant times conj(V₀V₁V₂) in closed form.
- `thirtyTwo_le_normSq_det`: H² ≥ 32 unless g = 1 and all |h_j| = 1.
- `normSq_det_example`: a lattice in normal form with H² = 32.

Not formalized yet: that every indecomposable primitive Lagrangian lattice for n = 3 has this
normal form, and that g = 1, |h_j| = 1 gives exactly the kernels of Σ_{0,3} × S¹ (proofs on paper).

Not formalized: the Siegel–Weil formula and the limits of the cumulants (no foundation in Mathlib);
Theorems 1 and 2 (planned next, after the n = 3 normal form).
