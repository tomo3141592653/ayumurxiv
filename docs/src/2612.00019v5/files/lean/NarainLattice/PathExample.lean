import NarainLattice.FourTori

/-!
# The path with four vertices: `H² = 25`

The row space of `(I B)`, `B` the adjacency matrix of the path `0 - 1 - 2 - 3`, is an indecomposable
primitive Lagrangian, not a product kernel, with `H² = 25`.
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- `t ↦ ∑ t_i (row i of (I B))`, for symmetric `B`. -/
def graphMap (B : Matrix ι ι ℤ) : (ι → ℤ) →ₗ[ℤ] (ι → ℤ × ℤ) where
  toFun t j := (t j, ∑ k, B j k * t k)
  map_add' s t := by funext j; ext <;> simp [mul_add, Finset.sum_add_distrib]
  map_smul' c t := by
    funext j; ext
    · simp
    · simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Prod.smul_snd, Finset.mul_sum]
      exact Finset.sum_congr rfl fun k _ => by ring

/-- The row space of `(I B)`. -/
def graphLattice (B : Matrix ι ι ℤ) : Submodule ℤ (ι → ℤ × ℤ) := LinearMap.range (graphMap B)

omit [DecidableEq ι] in
theorem mem_graphLattice {B : Matrix ι ι ℤ} {x : ι → ℤ × ℤ} :
    x ∈ graphLattice B ↔ ∀ j, (x j).2 = ∑ k, B j k * (x k).1 := by
  constructor
  · rintro ⟨t, rfl⟩ j; rfl
  · intro h; exact ⟨fun j => (x j).1, funext fun j => Prod.ext rfl (h j).symm⟩

omit [DecidableEq ι] in
theorem graphMap_injective (B : Matrix ι ι ℤ) : Function.Injective (graphMap B) := by
  intro s t h; funext j; exact congrArg (fun x : ι → ℤ × ℤ => (x j).1) h

/-- The rows of `(I B)` as a basis. -/
noncomputable def graphBasis (B : Matrix ι ι ℤ) : Basis ι ℤ (graphLattice B) :=
  (Pi.basisFun ℤ ι).map ((LinearEquiv.ofInjective _ (graphMap_injective B)).trans
    (LinearEquiv.ofEq _ (graphLattice B) rfl))

theorem graphBasis_apply (B : Matrix ι ι ℤ) (i : ι) :
    ((graphBasis B i : graphLattice B) : ι → ℤ × ℤ) = graphMap B (Pi.single i 1) := by
  simp only [graphBasis, Basis.map_apply, Pi.basisFun_apply]
  rfl

omit [DecidableEq ι] in
theorem isPrimLagrangian_graphLattice {B : Matrix ι ι ℤ} (hB : B.IsSymm) :
    IsPrimLagrangian (graphLattice B) := by
  refine ⟨?_, ?_, Module.finrank_eq_card_basis (by classical exact graphBasis B)⟩
  · intro x hx y hy
    rw [mem_graphLattice] at hx hy
    simp only [omega, pr, hx, hy, Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_mul]
    rw [sub_eq_zero, Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
    rw [← hB.apply j k]; ring
  · intro k x hk hx
    rw [mem_graphLattice] at hx ⊢
    intro j
    apply mul_left_cancel₀ hk
    have := hx j
    simp only [Pi.smul_apply, Prod.smul_snd, Prod.smul_fst, smul_eq_mul] at this
    rw [this, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring

/-- Adjacent tori lie on the same side of a splitting. -/
theorem mem_of_splitAcross {B : Matrix ι ι ℤ} {A : Set ι} (h : SplitAcross (graphLattice B) A)
    {j k : ι} (hB : B k j ≠ 0) (hj : j ∈ A) : k ∈ A := by
  classical
  by_contra hk
  have h1 := (splitAcross_iff _ _).1 h _ ⟨Pi.single j 1, rfl⟩
  have h2 := mem_graphLattice.1 h1 k
  rw [Finset.sum_eq_single j] at h2
  · simp [restrict, hj, hk, graphMap] at h2
    exact hB h2.symm
  · intro i _ hi
    by_cases hiA : i ∈ A <;> simp [restrict, hiA, graphMap, hi]
  · simp

/-- The adjacency matrix of the path `0 - 1 - 2 - 3`. -/
def pathMatrix : Matrix (Fin 4) (Fin 4) ℤ :=
  !![0, 1, 0, 0; 1, 0, 1, 0; 0, 1, 0, 1; 0, 0, 1, 0]

/-- **Theorem 14, sharpness.** -/
theorem exists_twentyFive : ∃ L : Submodule ℤ (Fin 4 → ℤ × ℤ), IsPrimLagrangian L ∧
    Indecomposable L ∧ ¬ IsProductKernel L ∧
    ∀ β : Basis (Fin 4) ℤ L, heightSq (fun i => (β i : Fin 4 → ℤ × ℤ)) = 25 := by
  have hP := isPrimLagrangian_graphLattice (B := pathMatrix) (by unfold Matrix.IsSymm; decide)
  refine ⟨graphLattice pathMatrix, hP, ?_, ?_, ?_⟩
  · rintro A ⟨j, hj⟩ ⟨k, hk⟩ hs
    have st : ∀ a b, pathMatrix b a ≠ 0 → a ∈ A → b ∈ A := fun a b => mem_of_splitAcross hs
    have s01 := st 0 1 (by decide); have s10 := st 1 0 (by decide)
    have s12 := st 1 2 (by decide); have s21 := st 2 1 (by decide)
    have s23 := st 2 3 (by decide); have s32 := st 3 2 (by decide)
    have h1 : (1 : Fin 4) ∈ A := by fin_cases j <;> simp at hj <;> tauto
    apply hk
    fin_cases k <;> simp <;> tauto
  · rintro ⟨l, m, hlm, hK⟩
    have hmem : (Pi.single 0 (m 0) + Pi.single 2 (-m 2) : Fin 4 → ℤ × ℤ) ∈
        graphLattice pathMatrix := by
      rw [hK, productKernel]
      refine Submodule.mem_sup_right ⟨![1, 0, -1, 0], by decide, ?_⟩
      funext i; fin_cases i <;> simp
    rw [mem_graphLattice] at hmem
    have h0 := hmem 0; have h1 := hmem 1; have h3 := hmem 3
    simp [Fin.sum_univ_four, pathMatrix] at h0 h1 h3
    have h := hlm 0
    rw [h3] at h1
    simp [pr, h0] at h
    simp at h1
    rw [← h1] at h; simp at h
  · intro β
    rw [heightSq_eq_of_basis β (graphBasis pathMatrix),
      heightSq_eq_gram_det _ fun i k => hP.isotropic _ (Submodule.coe_mem _) _ (Submodule.coe_mem _)]
    simp only [graphBasis_apply]
    have : (gram fun i => graphMap pathMatrix (Pi.single i 1)).det = 25 := by
      decide +kernel
    rw [this]; norm_num

end NarainLattice
