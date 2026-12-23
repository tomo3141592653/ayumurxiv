import NarainLattice.Reduction
import NarainLattice.CauchyBinet

/-!
# The squared covolume does not depend on the basis

* `covolSq_eq` : `covolSq M` is the Gram determinant of any basis of `M`.
* `covolSq_pos` : it is a positive integer.
* `heightSq_eq_covolSq` : for a primitive Lagrangian `L`, `H(L)² = covolSq L`.
* `one_le_heightSq` : `H(L)² ≥ 1`.
-/

open Module Matrix

namespace NarainLattice

variable {κ : Type*}

/-- The coordinate `c = (i, true)` (the `e_i`-coordinate) or `(i, false)` (the `f_i`-coordinate),
as a linear map. -/
def coordL (c : κ × Bool) : (κ → ℤ × ℤ) →ₗ[ℤ] ℤ :=
  if c.2 then (LinearMap.fst ℤ ℤ ℤ).comp (LinearMap.proj c.1)
  else (LinearMap.snd ℤ ℤ ℤ).comp (LinearMap.proj c.1)

@[simp] theorem coordL_true (i : κ) (x : κ → ℤ × ℤ) : coordL (i, true) x = (x i).1 := by
  simp [coordL]

@[simp] theorem coordL_false (i : κ) (x : κ → ℤ × ℤ) : coordL (i, false) x = (x i).2 := by
  simp [coordL]

/-- The integer matrix `R = (C D)` of a family of vectors, with columns `κ × Bool`. -/
def rMat {ρ : Type*} (β : ρ → κ → ℤ × ℤ) : Matrix ρ (κ × Bool) ℤ :=
  of fun r c => coordL c (β r)

theorem gramG_eq_rMat {ρ : Type*} [Fintype κ] (β : ρ → κ → ℤ × ℤ) :
    gramG β = rMat β * (rMat β)ᵀ := by
  ext r s
  simp only [gramG, rMat, Matrix.mul_apply, transpose_apply, of_apply, Fintype.sum_prod_type,
    Fintype.sum_bool, coordL_true, coordL_false, Finset.sum_add_distrib]

theorem rMat_basis_change {ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    {M : Submodule ℤ (κ → ℤ × ℤ)} (b b' : Basis ρ ℤ M) :
    rMat (fun r => (b' r : κ → ℤ × ℤ)) =
      (b.toMatrix b')ᵀ * rMat (fun r => (b r : κ → ℤ × ℤ)) := by
  ext r c
  have h := congrArg (fun x : M => coordL c (M.subtype x)) (b.sum_toMatrix_smul_self b' (j := r))
  simp only [map_sum, map_smul, smul_eq_mul, Submodule.subtype_apply] at h
  simp only [rMat, of_apply, Matrix.mul_apply, transpose_apply]
  exact h.symm

/-- The Gram determinant is the same for two bases with the same index type. -/
theorem gramG_det_eq_of_basis {ρ : Type*} [Fintype κ] [Fintype ρ] [DecidableEq ρ]
    {M : Submodule ℤ (κ → ℤ × ℤ)} (b b' : Basis ρ ℤ M) :
    (gramG fun r => (b' r : κ → ℤ × ℤ)).det = (gramG fun r => (b r : κ → ℤ × ℤ)).det := by
  have hu : IsUnit (b.toMatrix b').det := by
    apply IsUnit.of_mul_eq_one (b'.toMatrix b).det
    rw [← det_mul, Basis.toMatrix_mul_toMatrix_flip, det_one]
  rw [gramG_eq_rMat, gramG_eq_rMat, rMat_basis_change b b', transpose_mul, transpose_transpose,
    Matrix.mul_assoc, ← Matrix.mul_assoc (rMat _), det_mul, det_mul, det_transpose]
  rcases Int.isUnit_iff.1 hu with h | h <;> rw [h] <;> simp

/-- The Gram determinant is the same for any two bases. -/
theorem gramG_det_eq_of_bases {ρ ρ' : Type*} [Fintype κ] [Fintype ρ] [DecidableEq ρ]
    [Fintype ρ'] [DecidableEq ρ'] {M : Submodule ℤ (κ → ℤ × ℤ)} (b : Basis ρ ℤ M)
    (b' : Basis ρ' ℤ M) :
    (gramG fun r => (b r : κ → ℤ × ℤ)).det = (gramG fun r => (b' r : κ → ℤ × ℤ)).det := by
  let e : ρ ≃ ρ' := b.indexEquiv b'
  rw [gramG_det_eq_of_basis (b'.reindex e.symm) b]
  have : (gramG fun r => ((b'.reindex e.symm r : M) : κ → ℤ × ℤ)) =
      (gramG fun r => (b' r : κ → ℤ × ℤ)).submatrix e e := by
    ext r s
    simp [gramG]
  rw [this, det_submatrix_equiv_self]

/-- **The squared covolume is the Gram determinant of any basis.** -/
theorem covolSq_eq {ρ : Type*} [Fintype κ] [Fintype ρ] [DecidableEq ρ]
    {M : Submodule ℤ (κ → ℤ × ℤ)} (b : Basis ρ ℤ M) :
    covolSq M = (gramG fun r => (b r : κ → ℤ × ℤ)).det := by
  unfold covolSq
  exact gramG_det_eq_of_bases _ b

/-- The Gram determinant of linearly independent integer vectors is positive. -/
theorem gramG_det_pos {ρ : Type*} [Fintype κ] [Fintype ρ] [DecidableEq ρ]
    (β : ρ → κ → ℤ × ℤ) (h : LinearIndependent ℤ β) : 0 < (gramG β).det := by
  have h0 : 0 ≤ (gramG β).det := by
    have h1 := factorial_mul_det_mul_transpose (rMat β)
    rw [← gramG_eq_rMat] at h1
    have h2 : 0 ≤ ∑ f : ρ → κ × Bool, ((rMat β).submatrix id f).det ^ 2 :=
      Finset.sum_nonneg fun f _ => sq_nonneg _
    rw [← h1] at h2
    have h3 : (0 : ℤ) < ((Fintype.card ρ).factorial : ℤ) := by
      exact_mod_cast Nat.factorial_pos _
    exact nonneg_of_mul_nonneg_right h2 h3
  refine lt_of_le_of_ne h0 fun hd => ?_
  obtain ⟨v, hv, hGv⟩ := Matrix.exists_mulVec_eq_zero_iff.2 hd.symm
  have h1 : (v ᵥ* rMat β) ⬝ᵥ (v ᵥ* rMat β) = 0 := by
    have := congrArg (fun w => v ⬝ᵥ w) hGv
    simp only [dotProduct_zero] at this
    rw [gramG_eq_rMat, dotProduct_mulVec, ← vecMul_vecMul, ← dotProduct_mulVec,
      mulVec_transpose] at this
    exact this
  have h2 : v ᵥ* rMat β = 0 := dotProduct_self_eq_zero.1 h1
  have h3 : ∑ r, v r • β r = 0 := by
    funext i
    have ht := congrFun h2 (i, true)
    have hf := congrFun h2 (i, false)
    simp only [vecMul, dotProduct, rMat, of_apply, coordL_true, coordL_false,
      Pi.zero_apply] at ht hf
    ext
    · simpa [Finset.sum_apply, Prod.fst_sum] using ht
    · simpa [Finset.sum_apply, Prod.snd_sum] using hf
  exact hv (funext fun r => Fintype.linearIndependent_iff.1 h v h3 r)

/-- The squared covolume is a positive integer. -/
theorem covolSq_pos [Fintype κ] (M : Submodule ℤ (κ → ℤ × ℤ)) : 0 < covolSq M := by
  classical
  rw [covolSq_eq (Module.Free.chooseBasis ℤ M)]
  apply gramG_det_pos
  exact (Module.Free.chooseBasis ℤ M).linearIndependent.map' M.subtype (Submodule.ker_subtype M)

theorem one_le_covolSq [Fintype κ] (M : Submodule ℤ (κ → ℤ × ℤ)) : 1 ≤ covolSq M :=
  covolSq_pos M

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem gram_eq_gramG (β : ι → ι → ℤ × ℤ) : gram β = gramG β := rfl

/-- For an isotropic lattice of full rank, `H² = covolSq`. -/
theorem heightSq_eq_covolSq_of_isotropic {L : Submodule ℤ (ι → ℤ × ℤ)}
    (h : ∀ x ∈ L, ∀ y ∈ L, omega x y = 0) (β : Basis ι ℤ L) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) = (covolSq L : ℝ) := by
  rw [heightSq_eq_gram_det _ fun i k => h _ (β i).2 _ (β k).2, gram_eq_gramG, covolSq_eq β]

/-- **For a primitive Lagrangian, `H(L)² = covolSq L`.** -/
theorem heightSq_eq_covolSq {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (β : Basis ι ℤ L) : heightSq (fun i => (β i : ι → ℤ × ℤ)) = (covolSq L : ℝ) :=
  heightSq_eq_covolSq_of_isotropic hL.isotropic β

/-- **`H(L)² ≥ 1`.** -/
theorem one_le_heightSq {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (β : Basis ι ℤ L) : 1 ≤ heightSq (fun i => (β i : ι → ℤ × ℤ)) := by
  rw [heightSq_eq_covolSq hL β]
  exact_mod_cast one_le_covolSq L

end NarainLattice
