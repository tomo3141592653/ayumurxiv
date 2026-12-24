import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Multilinear.Basic
import Mathlib.Tactic

/-!
# The Cauchy–Binet formula for `det (R Rᵗ)`, summed over all maps

`n! det (R Rᵗ) = ∑_{f : rows → columns} det (R_f)²`, and the consequence used in the paper: for an
integer matrix, `det (R Rᵗ)` is at least the number of sets of columns with nonzero minor.
-/

open Matrix Finset

namespace NarainLattice

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]

theorem det_mul_eq_sum {R : Type*} [CommRing R] (A : Matrix ι κ R) (B : Matrix κ ι R) :
    (A * B).det = ∑ f : ι → κ, (∏ i, A i (f i)) * (B.submatrix f id).det := by
  classical
  have h : A * B = fun i => ∑ k, A i k • B k := by
    ext i j; simp [Matrix.mul_apply, Finset.sum_apply]
  have h2 := (detRowAlternating (R := R) (n := ι)).toMultilinearMap.map_sum
    (fun i k => A i k • B k)
  calc (A * B).det = detRowAlternating (R := R) (n := ι) (fun i => ∑ k, A i k • B k) := by
        rw [h]; rfl
    _ = ∑ f : ι → κ, detRowAlternating (R := R) (n := ι) (fun i => A i (f i) • B (f i)) := h2
    _ = _ := by
        refine Finset.sum_congr rfl fun f _ => ?_
        exact (detRowAlternating (R := R) (n := ι)).toMultilinearMap.map_smul_univ
          (fun i => A i (f i)) (fun i => B (f i))

/-- **Cauchy–Binet**, summed over all maps instead of all sets of columns. -/
theorem factorial_mul_det_mul_transpose {R : Type*} [CommRing R] (A : Matrix ι κ R) :
    ((Fintype.card ι).factorial : R) * (A * Aᵀ).det = ∑ f : ι → κ, (A.submatrix id f).det ^ 2 := by
  have h1 : ∀ f : ι → κ, (A.submatrix id f).det ^ 2 =
      ∑ σ : Equiv.Perm ι, (Equiv.Perm.sign σ : R) * (∏ i, A (σ i) (f i)) *
        (Aᵀ.submatrix f id).det := by
    intro f
    rw [← Finset.sum_mul, sq]
    congr 1
    · rw [det_apply']; rfl
    · rw [← det_transpose]; rfl
  simp only [h1]
  rw [Finset.sum_comm]
  have h2 : ∀ σ : Equiv.Perm ι, ∑ f : ι → κ, (Equiv.Perm.sign σ : R) * (∏ i, A (σ i) (f i)) *
      (Aᵀ.submatrix f id).det = (A * Aᵀ).det := by
    intro σ
    rw [det_mul_eq_sum, ← Equiv.sum_comp (Equiv.arrowCongr σ (Equiv.refl κ)).symm]
    refine Finset.sum_congr rfl fun g _ => ?_
    have e1 : ∏ i, A (σ i) (((Equiv.arrowCongr σ (Equiv.refl κ)).symm g) i) = ∏ i, A i (g i) := by
      rw [← Equiv.prod_comp σ fun i => A i (g i)]
      rfl
    have e2 : (Aᵀ.submatrix ((Equiv.arrowCongr σ (Equiv.refl κ)).symm g) id).det =
        (Equiv.Perm.sign σ : R) * (Aᵀ.submatrix g id).det := by
      rw [← det_permute]; rfl
    have e3 : (Equiv.Perm.sign σ : R) * (Equiv.Perm.sign σ : R) = 1 := by
      rw [← Int.cast_mul, ← Units.val_mul, Int.units_mul_self]; simp
    rw [e1, e2]
    linear_combination (∏ i, A i (g i)) * (Aᵀ.submatrix g id).det * e3
  simp only [h2, Finset.sum_const, Finset.card_univ, Fintype.card_perm, nsmul_eq_mul]

/-- The number of sets of columns with nonzero maximal minor is at most `det (R Rᵗ)`. -/
theorem card_le_det_mul_transpose [DecidableEq κ] (A : Matrix ι κ ℤ) (F : Finset (Finset κ))
    (hF : ∀ S ∈ F, ∃ g : ι → κ, Function.Injective g ∧ Finset.univ.image g = S ∧
      (A.submatrix id g).det ≠ 0) : (F.card : ℤ) ≤ (A * Aᵀ).det := by
  have H : ∀ S : F, ∃ g : ι → κ, Function.Injective g ∧ Finset.univ.image g = S ∧
      (A.submatrix id g).det ≠ 0 := fun S => hF S S.2
  choose g hg hgS hgd using H
  let Φ : F × Equiv.Perm ι → (ι → κ) := fun p => g p.1 ∘ p.2
  have hΦ : Function.Injective Φ := by
    rintro ⟨S, σ⟩ ⟨T, τ⟩ h
    have hi : ∀ (S : F) (σ : Equiv.Perm ι), Finset.univ.image (g S ∘ σ) = S := by
      intro S σ
      rw [← Finset.image_image, Finset.image_univ_equiv, hgS]
    have hST : S = T := by
      apply Subtype.ext
      rw [← hi S σ, ← hi T τ]
      exact congrArg (fun f => Finset.univ.image f) h
    subst hST
    have : σ = τ := Equiv.ext fun i => hg S (congrFun h i)
    rw [this]
  have h1 : ((F.card * (Fintype.card ι).factorial : ℕ) : ℤ) ≤
      ∑ f : ι → κ, (A.submatrix id f).det ^ 2 := by
    calc ((F.card * (Fintype.card ι).factorial : ℕ) : ℤ)
        = ∑ _p : F × Equiv.Perm ι, (1 : ℤ) := by
          simp [Fintype.card_perm]
      _ ≤ ∑ p : F × Equiv.Perm ι, (A.submatrix id (Φ p)).det ^ 2 := by
          refine Finset.sum_le_sum fun p _ => ?_
          have : (A.submatrix id (Φ p)).det =
              Equiv.Perm.sign p.2 * (A.submatrix id (g p.1)).det := by
            have := det_permute' p.2 (A.submatrix id (g p.1))
            rw [Int.cast_id] at this; exact this
          rw [this, mul_pow]
          have h2 : ((Equiv.Perm.sign p.2 : ℤ)) ^ 2 = 1 := by
            rw [← Units.val_pow_eq_pow_val, Int.units_sq]; rfl
          rw [h2, one_mul]
          have := hgd p.1
          have : 0 < (A.submatrix id (g p.1)).det ^ 2 := by positivity
          omega
      _ = ∑ f ∈ Finset.univ.map ⟨Φ, hΦ⟩, (A.submatrix id f).det ^ 2 := by
          rw [Finset.sum_map]; rfl
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
          fun f _ _ => sq_nonneg _
  rw [← factorial_mul_det_mul_transpose] at h1
  have hpos : (0 : ℤ) < (Fintype.card ι).factorial := by exact_mod_cast Nat.factorial_pos _
  push_cast at h1
  exact le_of_mul_le_mul_left (by linarith) hpos

end NarainLattice
