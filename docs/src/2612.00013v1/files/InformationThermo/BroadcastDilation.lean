import InformationThermo.Broadcast
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.NoncommRing

open scoped BigOperators

/-! # The purification interface of one isometric broadcast device -/

namespace InformationThermo

section Dilation

variable {ι ref env : Type*} [Fintype ι] [Fintype ref] [Fintype env]

/-- The row of a purification obtained by fixing the system basis index. -/
noncomputable def row (ψ : EuclideanSpace ℂ (ι × ref)) (i : ι) : EuclideanSpace ℂ ref :=
  WithLp.toLp 2 (fun k => ψ (i, k))

/-- Index order for a joint purification is first output, second output, environment. -/
abbrev Output (ι env : Type*) := EuclideanSpace ℂ (ι × (ι × env))

noncomputable def cell (ψ : Output ι env) (i j : ι) : EuclideanSpace ℂ env :=
  row (row ψ i) j

/-- Summing the reference rows recovers the full inner product. -/
theorem inner_sum_rows (x y : EuclideanSpace ℂ (ι × ref)) :
    (∑ i, inner ℂ (row x i) (row y i)) = inner ℂ x y := by
  simp only [PiLp.inner_apply, row]
  exact (Fintype.sum_prod_type (fun z : ι × ref => inner ℂ (x z) (y z))).symm

/-- The isometry supplies the real overlap equality used in the witness theorem. -/
theorem dilation_overlap (V : EuclideanSpace ℂ (ι × ref) →ₗᵢ[ℂ] Output ι env)
    (x y : EuclideanSpace ℂ (ι × ref)) :
    (∑ i, ∑ j, (inner ℂ (cell (V x) i j) (cell (V y) i j)).re) =
      ∑ i, (inner ℂ (row x i) (row y i)).re := by
  have h :
      (∑ i, ∑ j, inner ℂ (cell (V x) i j) (cell (V y) i j)) =
        ∑ i, inner ℂ (row x i) (row y i) := by
    simp only [cell, inner_sum_rows]
    exact V.inner_map_map x y
  have hh := congrArg Complex.reLm h
  simp only [map_sum] at hh
  exact hh

/-- A purification-level broadcast claim is equality of both output
reduced density matrices with the original one. -/
def Broadcasts (input : EuclideanSpace ℂ (ι × ref)) (output : Output ι env) : Prop :=
  (∀ i k, (∑ j, inner ℂ (cell output k j) (cell output i j)) = gram (row input) i k) ∧
    (∀ j k, (∑ i, inner ℂ (cell output i k) (cell output i j)) = gram (row input) j k)

/-- Any common linear isometry broadcasting both purifications forces their
mixed input density matrices to commute. The positive amplitude alignment
is the input spectral interface, independent of the device. -/
theorem no_broadcast_dilation [DecidableEq ι]
    (V : EuclideanSpace ℂ (ι × ref) →ₗᵢ[ℂ] Output ι env)
    (x y : EuclideanSpace ℂ (ι × ref)) (μ : ι → ℝ) (hμ : ∀ i, 0 < μ i)
    (halign : ∀ i, row x i = μ i • row y i)
    (hx : Broadcasts x (V x)) (hy : Broadcasts y (V y)) :
    Commute (gram (row x)) (gram (row y)) := by
  let witness : BroadcastWitness ι (EuclideanSpace ℂ ref) (EuclideanSpace ℂ env) :=
    { μ := μ
      positive := hμ
      input₀ := row x
      input₁ := row y
      output₀ := cell (V x)
      output₁ := cell (V y)
      input_aligned := halign
      overlap := dilation_overlap V x y
      left₀ := hx.1
      left₁ := hy.1
      right₀ := hx.2
      right₁ := hy.2 }
  exact witness.commute

/-- Diagonal copying copies the basis label rather than forming an independent
copy of a mixture. Both reduced states are the original diagonal state. -/
noncomputable def diagonalCopy [DecidableEq ι] (x : EuclideanSpace ℂ (ι × ref)) : Output ι ref :=
  WithLp.toLp 2 (fun z => if z.1 = z.2.1 then x (z.1, z.2.2) else 0)

private theorem diagonalCopy_cell [DecidableEq ι] (x : EuclideanSpace ℂ (ι × ref)) (i j : ι) :
    cell (diagonalCopy x) i j = if i = j then row x i else 0 := by
  classical
  by_cases h : i = j <;> ext k <;> simp [cell, row, diagonalCopy, h]

theorem diagonalCopy_broadcasts [DecidableEq ι] (x : EuclideanSpace ℂ (ι × ref))
    (hdiag : ∀ i j, i ≠ j → gram (row x) i j = 0) :
    Broadcasts x (diagonalCopy x) := by
  constructor
  · intro i k
    by_cases h : i = k
    · subst k
      simp [diagonalCopy_cell, gram, apply_ite]
    · rw [hdiag i k h]
      apply Finset.sum_eq_zero
      intro j _
      by_cases hj : i = j
      · have hkj : k ≠ j := fun hh => h (hj.trans hh.symm)
        rw [diagonalCopy_cell, if_neg hkj, inner_zero_left]
      · rw [diagonalCopy_cell x i j, if_neg hj, inner_zero_right]
  · intro i k
    by_cases h : i = k
    · subst k
      simp [diagonalCopy_cell, gram, apply_ite]
    · rw [hdiag i k h]
      apply Finset.sum_eq_zero
      intro j _
      by_cases hj : j = i
      · have hjk : j ≠ k := fun hh => h (hj.symm.trans hh)
        rw [diagonalCopy_cell, if_neg hjk, inner_zero_left]
      · rw [diagonalCopy_cell x j i, if_neg hj, inner_zero_right]

theorem diagonalCopy_inner [DecidableEq ι] (x y : EuclideanSpace ℂ (ι × ref)) :
    inner ℂ (diagonalCopy x) (diagonalCopy y) = inner ℂ x y := by
  rw [← inner_sum_rows x y, ← inner_sum_rows (diagonalCopy x) (diagonalCopy y)]
  apply Finset.sum_congr rfl
  intro i _
  rw [← inner_sum_rows (row (diagonalCopy x) i) (row (diagonalCopy y) i)]
  change (∑ j, inner ℂ (cell (diagonalCopy x) i j) (cell (diagonalCopy y) i j)) = _
  simp [diagonalCopy_cell, apply_ite]

/-- The shared classical copying isometry on the label and its reference. -/
noncomputable def diagonalCopyIsometry [DecidableEq ι] :
    EuclideanSpace ℂ (ι × ref) →ₗᵢ[ℂ] Output ι ref where
  toLinearMap :=
    { toFun := diagonalCopy
      map_add' := by
        intro x y
        ext z
        by_cases h : z.1 = z.2.1 <;> simp [diagonalCopy, h]
      map_smul' := by
        intro a x
        ext z
        by_cases h : z.1 = z.2.1 <;> simp [diagonalCopy, h, smul_eq_mul] }
  norm_map' := by
    intro x
    change ‖diagonalCopy x‖ = ‖x‖
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    rw [← inner_self_eq_norm_sq (𝕜 := ℂ), ← inner_self_eq_norm_sq (𝕜 := ℂ),
      diagonalCopy_inner]

end Dilation

/-- The opposite interior mixtures used in the common-support reduction
commute only if the original pair commutes. Scaling both mixtures by three
does not affect their commutation. -/
theorem commute_of_opposite_mixtures {ι : Type*} [Fintype ι] [DecidableEq ι]
    (ρ σ : Matrix ι ι ℂ)
    (h : Commute (ρ + ρ + σ) (ρ + σ + σ)) : Commute ρ σ := by
  have he :
      (ρ + ρ + σ) * (ρ + σ + σ) - (ρ + σ + σ) * (ρ + ρ + σ) =
        3 * (ρ * σ - σ * ρ) := by noncomm_ring
  rw [h.eq, sub_self] at he
  have hz : ρ * σ - σ * ρ = 0 := by
    have hu : IsUnit (3 : Matrix ι ι ℂ) := by
      change IsUnit ((algebraMap ℂ (Matrix ι ι ℂ)) 3)
      exact (isUnit_iff_ne_zero.mpr (by norm_num : (3 : ℂ) ≠ 0)).map _
    exact hu.mul_left_cancel (he.symm.trans (mul_zero _).symm)
  exact sub_eq_zero.mp hz

end InformationThermo
