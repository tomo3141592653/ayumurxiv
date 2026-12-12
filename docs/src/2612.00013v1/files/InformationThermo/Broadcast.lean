import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Normed.Module.RCLike.Real
import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

/-! # No broadcasting from a common purification and two marginal constraints -/

namespace InformationThermo

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

private noncomputable def realOverlap (x y : E) : ℝ := (inner ℂ x y).re

private theorem realOverlap_smul_left (a : ℝ) (x y : E) :
    realOverlap (a • x) y = a * realOverlap x y := by
  simp [realOverlap, inner_smul_left_eq_smul, Algebra.smul_def, Complex.mul_re]

private theorem realOverlap_smul_right (a : ℝ) (x y : E) :
    realOverlap x (a • y) = a * realOverlap x y := by
  simp [realOverlap, inner_smul_right_eq_smul, Algebra.smul_def, Complex.mul_re]

private theorem realOverlap_self (x : E) : realOverlap x x = ‖x‖ ^ 2 :=
  inner_self_eq_norm_sq (𝕜 := ℂ) x

/-- If diagonal row norms have the indicated common ratio, achieving the
input overlap forces each output amplitude to have exactly that ratio. -/
theorem aligned_rows {ι κ : Type*} [Fintype ι] [Fintype κ]
    (μ : ι → ℝ) (X Y : ι → κ → E)
    (hμ : ∀ i, 0 < μ i)
    (hdiag : ∀ i, (∑ j, ‖X i j‖ ^ 2) = μ i ^ 2 * ∑ j, ‖Y i j‖ ^ 2)
    (hoverlap :
      (∑ i, ∑ j, (inner ℂ (X i j) (Y i j)).re) = ∑ i, μ i * ∑ j, ‖Y i j‖ ^ 2) :
    ∀ i j, X i j = μ i • Y i j := by
  let deficit (i : ι) (j : κ) := ‖X i j - μ i • Y i j‖ ^ 2 / μ i
  have hdef (i : ι) (j : κ) :
      deficit i j = ‖X i j‖ ^ 2 / μ i - 2 * realOverlap (X i j) (Y i j) +
        μ i * ‖Y i j‖ ^ 2 := by
    unfold deficit
    rw [norm_sub_sq (𝕜 := ℂ)]
    change (‖X i j‖ ^ 2 - 2 * realOverlap (X i j) (μ i • Y i j) +
      ‖μ i • Y i j‖ ^ 2) / μ i = _
    rw [realOverlap_smul_right, norm_smul_of_nonneg (hμ i).le]
    field_simp [(hμ i).ne']
    <;> ring
  have hrow (i : ι) :
      (∑ j, deficit i j) =
        2 * (μ i * ∑ j, ‖Y i j‖ ^ 2) - 2 * ∑ j, realOverlap (X i j) (Y i j) := by
    simp only [hdef, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.sum_div, ← Finset.mul_sum, hdiag]
    field_simp [(hμ i).ne']
    <;> ring
  have hz : (∑ i, ∑ j, deficit i j) = 0 := by
    simp only [hrow, Finset.sum_sub_distrib, ← Finset.mul_sum]
    change (∑ i, ∑ j, realOverlap _ _) = _ at hoverlap
    rw [hoverlap, sub_self]
  have hn (i : ι) (j : κ) : 0 ≤ deficit i j :=
    div_nonneg (sq_nonneg _) (hμ i).le
  intro i j
  have hle : deficit i j ≤ 0 := by
    rw [← hz]
    exact (Finset.single_le_sum (fun k _ => hn i k) (Finset.mem_univ j)).trans
      (Finset.single_le_sum (fun k _ => Finset.sum_nonneg fun l _ => hn k l) (Finset.mem_univ i))
  have he := (hn i j).antisymm hle
  unfold deficit at he
  have hnorm := (div_eq_zero_iff.mp he.symm).resolve_right (hμ i).ne'
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hnorm))

/-- Density matrix entries obtained by tracing out the purifying register. -/
noncomputable def gram {ι : Type*} (x : ι → E) : Matrix ι ι ℂ :=
  fun i j => inner ℂ (x j) (x i)

/-- Purification data from an isometric implementation of one proposed
broadcasting channel, written in a common eigenbasis for the positive
relative amplitude. Input and output environments can differ. -/
structure BroadcastWitness (ι E₀ E₁ : Type*) [Fintype ι]
    [NormedAddCommGroup E₀] [InnerProductSpace ℂ E₀]
    [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁] where
  μ : ι → ℝ
  positive : ∀ i, 0 < μ i
  input₀ : ι → E₀
  input₁ : ι → E₀
  output₀ : ι → ι → E₁
  output₁ : ι → ι → E₁
  input_aligned : ∀ i, input₀ i = μ i • input₁ i
  overlap : (∑ i, ∑ j, (inner ℂ (output₀ i j) (output₁ i j)).re) =
    ∑ i, (inner ℂ (input₀ i) (input₁ i)).re
  left₀ : ∀ i k, (∑ j, inner ℂ (output₀ k j) (output₀ i j)) = gram input₀ i k
  left₁ : ∀ i k, (∑ j, inner ℂ (output₁ k j) (output₁ i j)) = gram input₁ i k
  right₀ : ∀ j k, (∑ i, inner ℂ (output₀ i k) (output₀ i j)) = gram input₀ j k
  right₁ : ∀ j k, (∑ i, inner ℂ (output₁ i k) (output₁ i j)) = gram input₁ j k

namespace BroadcastWitness

variable {ι E₀ E₁ : Type*} [Fintype ι]
  [NormedAddCommGroup E₀] [InnerProductSpace ℂ E₀]
  [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁]
  (B : BroadcastWitness ι E₀ E₁)

private theorem diagonal_norm {X : ι → ι → E₁} {a : ι → E₀}
    (h : ∀ i k, (∑ j, inner ℂ (X k j) (X i j)) = gram a i k) (i : ι) :
    ∑ j, ‖X i j‖ ^ 2 = ‖a i‖ ^ 2 := by
  have he := congrArg Complex.reLm (h i i)
  rw [map_sum] at he
  change (∑ j, realOverlap (X i j) (X i j)) = realOverlap (a i) (a i) at he
  simpa only [realOverlap_self] using he

private theorem aligned {X Y : ι → ι → E₁}
    (hX : ∀ i k, (∑ j, inner ℂ (X k j) (X i j)) = gram B.input₀ i k)
    (hY : ∀ i k, (∑ j, inner ℂ (Y k j) (Y i j)) = gram B.input₁ i k)
    (hI : (∑ i, ∑ j, realOverlap (X i j) (Y i j)) =
      ∑ i, realOverlap (B.input₀ i) (B.input₁ i)) :
    ∀ i j, X i j = B.μ i • Y i j := by
  apply aligned_rows B.μ X Y B.positive
  · intro i
    rw [diagonal_norm hX, diagonal_norm hY, B.input_aligned i,
      norm_smul_of_nonneg (B.positive i).le, mul_pow]
  · change (∑ i, ∑ j, realOverlap (X i j) (Y i j)) = _
    rw [hI]
    apply Finset.sum_congr rfl
    intro i _
    rw [diagonal_norm hY, B.input_aligned i, realOverlap_smul_left, realOverlap_self]

theorem aligned_left (i j : ι) : B.output₀ i j = B.μ i • B.output₁ i j :=
  B.aligned B.left₀ B.left₁ B.overlap i j

theorem aligned_right (i j : ι) : B.output₀ i j = B.μ j • B.output₁ i j := by
  apply B.aligned (X := fun j i => B.output₀ i j) (Y := fun j i => B.output₁ i j)
    B.right₀ B.right₁ _ j i
  rw [Finset.sum_comm]
  exact B.overlap

theorem off_block_zero {i j : ι} (h : B.μ i ≠ B.μ j) :
    B.output₁ i j = 0 := by
  have hzero : (B.μ i - B.μ j) • B.output₁ i j = 0 := by
    rw [sub_smul, ← B.aligned_left i j, ← B.aligned_right i j, sub_self]
  exact (smul_eq_zero.mp hzero).resolve_left (sub_ne_zero.mpr h)

private theorem marginal_off_block {i k : ι} (h : B.μ i ≠ B.μ k) : gram B.input₁ i k = 0 := by
  rw [← B.left₁]
  apply Finset.sum_eq_zero
  intro j _
  by_cases hij : B.μ i = B.μ j
  · have hkj : B.μ k ≠ B.μ j := fun hh => h (hij.trans hh.symm)
    rw [B.off_block_zero hkj, inner_zero_left]
  · rw [B.off_block_zero hij, inner_zero_right]

theorem gram_scaled (i j : ι) :
    gram B.input₀ i j = (B.μ i : ℂ) * (B.μ j : ℂ) * gram B.input₁ i j := by
  unfold gram
  rw [B.input_aligned i, B.input_aligned j, inner_smul_right_eq_smul, inner_smul_left_eq_smul]
  change (B.μ i : ℂ) * ((B.μ j : ℂ) * inner ℂ (B.input₁ j) (B.input₁ i)) = _
  ring

/-- No broadcast witness exists for a pair with noncommuting density matrices. -/
theorem commute [DecidableEq ι] : Commute (gram B.input₀) (gram B.input₁) := by
  show gram B.input₀ * gram B.input₁ = gram B.input₁ * gram B.input₀
  ext i j
  rw [Matrix.mul_apply, Matrix.mul_apply]
  apply Finset.sum_congr rfl
  intro k _
  rw [B.gram_scaled i k, B.gram_scaled k j]
  by_cases hik : B.μ i = B.μ k
  · by_cases hkj : B.μ k = B.μ j
    · rw [hik, ← hkj]
      ring
    · simp [B.marginal_off_block hkj]
  · simp [B.marginal_off_block hik]

end BroadcastWitness
end InformationThermo
