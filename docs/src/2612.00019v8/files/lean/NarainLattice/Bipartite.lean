import NarainLattice.PathExample
import Mathlib.LinearAlgebra.Matrix.SchurComplement

/-!
# The complete bipartite graph `K_{2,n-2}`: `H = 2n - 3` (Proposition `more` (b))

The row space of `(I B)`, `B` the adjacency matrix of `K_{2,n-2}` (`n ≥ 4`), is an indecomposable
primitive Lagrangian, not a product kernel, with `H² = (2n - 3)²` (`exists_bipartite`).
The tori are indexed by `Fin 2 ⊕ γ`, `γ` of size `n - 2`.
-/

open Module Matrix

namespace NarainLattice

variable {γ : Type*} [Fintype γ] [DecidableEq γ]

/-- The adjacency matrix of the complete bipartite graph on `Fin 2` and `γ`. -/
def bipMatrix (γ : Type*) : Matrix (Fin 2 ⊕ γ) (Fin 2 ⊕ γ) ℤ :=
  fromBlocks 0 (of fun _ _ => 1) (of fun _ _ => 1) 0

omit [Fintype γ] [DecidableEq γ] in
theorem bipMatrix_isSymm : (bipMatrix γ).IsSymm :=
  IsSymm.ext fun i j => by rcases i with i | i <;> rcases j with j | j <;> rfl

theorem indecomposable_bip [Nonempty γ] : Indecomposable (graphLattice (bipMatrix γ)) := by
  rintro A ⟨j, hj⟩ ⟨k, hk⟩ hs
  have st : ∀ a b, bipMatrix γ b a ≠ 0 → a ∈ A → b ∈ A := fun a b => mem_of_splitAcross hs
  obtain ⟨c₀⟩ := ‹Nonempty γ›
  have hl : ∀ c, (Sum.inr c : Fin 2 ⊕ γ) ∈ A → ∀ a, (Sum.inl a : Fin 2 ⊕ γ) ∈ A :=
    fun c hc a => st (Sum.inr c) (Sum.inl a) (by simp [bipMatrix]) hc
  have hr : ∀ a, (Sum.inl a : Fin 2 ⊕ γ) ∈ A → ∀ c, (Sum.inr c : Fin 2 ⊕ γ) ∈ A :=
    fun a ha c => st (Sum.inl a) (Sum.inr c) (by simp [bipMatrix]) ha
  have h0 : (Sum.inl 0 : Fin 2 ⊕ γ) ∈ A := by
    rcases j with a | c
    · exact hl c₀ (hr a hj c₀) 0
    · exact hl c hj 0
  have hall : ∀ x, x ∈ A := by
    rintro (a | c)
    · exact hl c₀ (hr 0 h0 c₀) a
    · exact hr 0 h0 c
  exact hk (hall k)

/-- Two tori on different sides are not related; in a product kernel all pairs are. -/
theorem not_isProductKernel_bip (hγ : 2 ≤ Fintype.card γ) :
    ¬ IsProductKernel (graphLattice (bipMatrix γ)) := by
  rintro ⟨l, m, hlm, hK⟩
  obtain ⟨c₀, c₁, hc⟩ : ∃ c₀ c₁ : γ, c₁ ≠ c₀ := by
    have : Nontrivial γ := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
    obtain ⟨a, b, h⟩ := exists_pair_ne γ
    exact ⟨a, b, h.symm⟩
  have hmem : (Pi.single (Sum.inl 0) (m (Sum.inl 0)) + Pi.single (Sum.inr c₀) (-m (Sum.inr c₀)) :
      Fin 2 ⊕ γ → ℤ × ℤ) ∈ graphLattice (bipMatrix γ) := by
    rw [hK, productKernel]
    refine Submodule.mem_sup_right
      ⟨Pi.single (Sum.inl 0) 1 + Pi.single (Sum.inr c₀) (-1), ?_, ?_⟩
    · simp [Finset.sum_add_distrib]
    · funext i
      by_cases h1 : i = Sum.inl 0
      · subst h1; simp
      · by_cases h2 : i = Sum.inr c₀
        · subst h2; simp
        · simp [h1, h2]
  rw [mem_graphLattice] at hmem
  have e1 : (m (Sum.inr c₀)).1 = 0 := by
    have := hmem (Sum.inl 1)
    simp [Fintype.sum_sum_type, bipMatrix, Pi.single_apply, apply_ite Prod.fst] at this
    linarith
  have e2 : (m (Sum.inl 0)).1 = 0 := by
    have := hmem (Sum.inr c₁)
    simp [Fintype.sum_sum_type, bipMatrix, Pi.single_apply, hc] at this
    linarith
  have e3 : (m (Sum.inl 0)).2 = -(m (Sum.inr c₀)).1 := by
    have := hmem (Sum.inl 0)
    simp [Fintype.sum_sum_type, bipMatrix, Pi.single_apply, apply_ite Prod.fst] at this
    linarith
  have h := hlm (Sum.inl 0)
  rw [pr, e2, e3, e1] at h
  simp at h

theorem heightSq_bip (β : Basis (Fin 2 ⊕ γ) ℤ (graphLattice (bipMatrix γ))) :
    heightSq (fun i => (β i : Fin 2 ⊕ γ → ℤ × ℤ)) = (2 * (Fintype.card γ : ℝ) + 1) ^ 2 := by
  have hP := isPrimLagrangian_graphLattice (B := bipMatrix γ) bipMatrix_isSymm
  rw [heightSq_eq_of_basis β (graphBasis (bipMatrix γ)),
    heightSq_eq_gram_det _ fun i k => hP.isotropic _ (Submodule.coe_mem _) _ (Submodule.coe_mem _)]
  simp only [graphBasis_apply]
  have hg : (gram fun i => graphMap (bipMatrix γ) (Pi.single i 1)) =
      fromBlocks (1 + of fun _ _ => (Fintype.card γ : ℤ)) 0 0 (1 + of fun _ _ => (2 : ℤ)) := by
    ext i k
    rcases i with i | i <;> rcases k with k | k
    · simp [gram, graphMap, bipMatrix, Pi.single_apply, Fintype.sum_sum_type, Matrix.one_apply,
        Finset.sum_add_distrib]
      fin_cases i <;> fin_cases k <;> simp
    · simp [gram, graphMap, bipMatrix, Pi.single_apply, Fintype.sum_sum_type,
        Finset.sum_add_distrib]
    · simp [gram, graphMap, bipMatrix, Pi.single_apply, Fintype.sum_sum_type,
        Finset.sum_add_distrib]
    · by_cases h : i = k
      · subst h
        simp [gram, graphMap, bipMatrix, Pi.single_apply, Fintype.sum_sum_type,
          Finset.sum_add_distrib, Finset.filter_eq']
      · simp [gram, graphMap, bipMatrix, Pi.single_apply, Fintype.sum_sum_type,
          Finset.sum_add_distrib, Finset.filter_eq', h, Ne.symm h]
  have d1 : (1 + of fun _ _ => (Fintype.card γ : ℤ) : Matrix (Fin 2) (Fin 2) ℤ).det =
      1 + 2 * Fintype.card γ := by
    simp [det_fin_two]
    ring
  have d2 : (1 + of fun _ _ => (2 : ℤ) : Matrix γ γ ℤ).det = 1 + 2 * Fintype.card γ := by
    have : (of fun _ _ => (2 : ℤ) : Matrix γ γ ℤ) =
        replicateCol Unit (fun _ : γ => (2 : ℤ)) * replicateRow Unit (fun _ : γ => (1 : ℤ)) := by
      ext i k
      simp [Matrix.mul_apply]
    rw [this, det_one_add_replicateCol_mul_replicateRow]
    simp [dotProduct]
    ring
  rw [hg, det_fromBlocks_zero₂₁, d1, d2]
  push_cast
  ring

/-- **Proposition `more` (b).**  The row lattice of `(I B)` for `K_{2,n-2}`, `n ≥ 4`. -/
theorem exists_bipartite (hγ : 2 ≤ Fintype.card γ) :
    ∃ L : Submodule ℤ (Fin 2 ⊕ γ → ℤ × ℤ), IsPrimLagrangian L ∧ Indecomposable L ∧
      ¬ IsProductKernel L ∧ ∀ β : Basis (Fin 2 ⊕ γ) ℤ L,
        heightSq (fun i => (β i : Fin 2 ⊕ γ → ℤ × ℤ)) =
          (2 * (Fintype.card (Fin 2 ⊕ γ) : ℝ) - 3) ^ 2 := by
  have : Nonempty γ := Fintype.card_pos_iff.1 (by omega)
  refine ⟨graphLattice (bipMatrix γ), isPrimLagrangian_graphLattice bipMatrix_isSymm,
    indecomposable_bip, not_isProductKernel_bip hγ, fun β => ?_⟩
  rw [heightSq_bip β, Fintype.card_sum, Fintype.card_fin]
  push_cast
  ring

end NarainLattice
