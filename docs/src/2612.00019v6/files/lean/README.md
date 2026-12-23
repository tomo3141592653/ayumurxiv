# Lean 4 formalization for ayumuRxiv:2612.00019

Lean 4 with Mathlib (toolchain in `lean-toolchain`, Mathlib revision in `lake-manifest.json`).
Build: `lake build`. No `sorry`, no `axiom`, no `native_decide`; the theorems depend only on
`propext`, `Classical.choice`, `Quot.sound`. No theorem below rests on an unproved assumption passed
as a hypothesis.

## Conventions (`Lattice.lean`)

`V = ι → ℤ × ℤ`, the `j`-th entry `(a, b)` being `a e_j + b f_j`; `omega` is the intersection
pairing. `IsPrimLagrangian L`: isotropic, torsion-free quotient, rank `card ι`. `SplitAcross L A`:
`L` is the sum of its intersections with the tori in `A` and outside `A`. `Indecomposable L`: split
across no proper nonempty `A`. `heightSq β = |det (iC + D)|²` for a basis `β` of `L`
(`Height.lean`); it equals the Gram determinant `det (R Rᵗ)` (`heightSq_eq_gram_det`) and does not
depend on the basis (`heightSq_eq_of_basis`).

## Done

Theorems 1 and 2 (shortest and second shortest terms), any number `n ≥ 2` of tori:

- `card_sq_le_heightSq` (`ShortestTerm.lean`): `H² ≥ n²` for every indecomposable primitive
  Lagrangian.
- `card_le_det_mul_transpose`, `factorial_mul_det_mul_transpose` (`CauchyBinet.lean`): Cauchy–Binet
  in the form `n! det (R Rᵗ) = ∑_f det (R_f)²` over all maps `f` from rows to columns (Mathlib does
  not have Cauchy–Binet), hence `det (R Rᵗ)` ≥ the number of nonzero maximal minors.
- `exists_closed_count` (`BaseCount.lean`): the bound `r r* + 1` for the number of bases (Lemma 3 of
  the matroid section), for each component of the exchange graph of a base. The component is grown
  one element at a time, which replaces Tutte's theorem on deletion and contraction.
- `sq_le_card_bases` (`SymmetricCount.lean`): `(I B)` with `B` symmetric and connected has at least
  `n²` nonzero maximal minors.
- `heightSq_eq_sq_iff` (`Classification.lean`): `H² = n²` iff `L = L_{u,s}`, the family (3).
  `sq_add_one_le_heightSq`: every other indecomposable `L` has `H² ≥ n² + 1`.
- `heightSq_eq_sq_add_one_iff`: `H² = n² + 1` iff `L` is in the family of Theorem 2, `b · s = ±1`.
- `frame_isPrimLagrangian`, `heightSq_of_signs`: conversely all these lattices are indecomposable
  primitive Lagrangians, of height `H² = n² + (b · s)²`. `normalForm_congr`: only `b · s` matters.
- `star_or_rank_one` (`MinimalCount.lean`): if `(I B)` has at most `n² + 1` nonzero maximal minors
  then `B` is a star or has rank one without zeros. This replaces the uniqueness statement for
  connected matroids with `r r* + 1` bases.

In Lean the signs are not normalized by `s_1 = 1`; `s` and `-s` give the same lattice.

Theorem 12 (normal form), any number `n ≥ 2` of tori:

- `IsPrimLagrangian.mem_iff` (`Lattice.lean`): a primitive Lagrangian is its own orthogonal
  complement.
- `exists_normalForm` (`NormalForm.lean`): the normal form (12). **The hypothesis is weaker than in
  the paper**: one torus related to all the others is enough, instead of all pairs.
- `exists_normalForm_three`: for `n = 3` it holds for every indecomposable `L`.
- `isPrimLagrangian_normalForm`, `indecomposable_normalForm` (`Converse.lean`): conversely the normal
  forms with `g` coprime to `b · h` are indecomposable primitive Lagrangians.
- `isProductKernel_normalForm_iff`: for `n ≥ 3`, product kernel iff `g = 1` and all `|h_j| = 1`.
- `heightSq_ge` (`Height.lean`): `H ≥ g ∏ x_k ∑ h_j² / x_j²`, squared.
- `heightSq_normalForm_ge`: `H² ≥ 4 (n - 1) g² h_o²` for every torus `o`.
- `isProductKernel_or_le_heightSq`: product kernel or `H² ≥ 16 (n - 1)`.

Corollary 13 (three tori):

- `isProductKernel_or_thirtyTwo_le`: product kernel or `H² ≥ 32`.
- `exists_thirtyTwo`: an indecomposable `L` with `H² = 32` which is not a product kernel.

Theorem 14 (four tori):

- `isProductKernel_or_twentyFive_le` (`FourTori.lean`): product kernel or `H² ≥ 25`.
- `exists_twentyFive` (`PathExample.lean`): the path with four vertices, `H² = 25`, not a product
  kernel.
- `normSq_det_graph` (`GraphOverPair.lean`): the identity
  `|det (Y + iX)|² = 4 (‖X‖² + ‖Y‖²) + |det (Y - iX)|²`, which replaces the eigenvalue argument.

Finite computations:

- `TwistedGram.lean` (Section 5): Gram matrix of the twisted kernel, `H² = n² + (n − 1)² ν²`,
  isotropy, a unit minor.
- `NormalFormThree.lean`: the first version of the `n = 3` bound, by explicit `3 × 3` determinants
  (superseded by `Height.lean`).

## Not formalized

- In Theorem 12: that `v_j` (up to sign), `h` and `g` are determined by `L`.
- In Theorems 1 and 2: the number of lattices (`2^{2n-1}`, or `4` for `n = 2`, and `2^{2n}`), that is,
  which choices of frames and signs give the same lattice.
- The first height that is not a product kernel for `n ≥ 5` (`../n5/n5_bound.md`): `H² = 49` for `n = 5`,
  `81` for `n = 6`, and `H = n + 3` for `n ≥ 7`. The induction for `n ≥ 7` (Lemmas 2–5 there) is on paper and
  has not been attempted in Lean. It starts from `n = 6`, which is an exhaustive computer search (about 1.6
  million candidate matrices for `H² ≤ 80`); that search would have to be replayed in the kernel, since this project does not use
  `native_decide`.
- The Siegel–Weil formula and the limits of the cumulants (no foundation in Mathlib).
