import InformationThermo.Reset
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.NormNum

open scoped BigOperators

/-! # Reversible recording and a cyclic one-bit demon -/

namespace InformationThermo

noncomputable def fairBit : Distribution Bool where
  prob _ := 1 / 2
  nonneg _ := by norm_num
  total := by simp [Fintype.sum_bool]

noncomputable def blankBit : Distribution Bool where
  prob b := if b then 0 else 1
  nonneg b := by cases b <;> simp
  total := by simp [Fintype.sum_bool]

theorem fairBit_entropy : fairBit.entropy = Real.log 2 := by
  unfold Distribution.entropy
  rw [Fintype.sum_bool]
  simp only [fairBit]
  rw [Real.log_div (by norm_num : (1 : ℝ) ≠ 0) (by norm_num : (2 : ℝ) ≠ 0), Real.log_one]
  ring

theorem blankBit_entropy : blankBit.entropy = 0 := by
  simp [Distribution.entropy, blankBit, Fintype.sum_bool]

/-- XOR on the memory with the data bit as control. -/
def record : (Bool × Bool) ≃ (Bool × Bool) where
  toFun s := (s.1, xor s.1 s.2)
  invFun s := (s.1, xor s.1 s.2)
  left_inv := by rintro ⟨a, b⟩; cases a <;> cases b <;> rfl
  right_inv := by rintro ⟨a, b⟩; cases a <;> cases b <;> rfl

theorem record_blank (b : Bool) : record (b, false) = (b, b) := by cases b <;> rfl

theorem unrecord_with_data (b : Bool) : record (b, b) = (b, false) := by cases b <;> rfl

/-- The post-record state has perfect classical correlation and fair marginals. -/
noncomputable def recorded : Distribution (Bool × Bool) :=
  (fairBit.product blankBit).permute record

theorem recorded_left : recorded.left = fairBit := by
  ext b
  cases b <;> norm_num [recorded, Distribution.left, Distribution.permute, record,
    Distribution.product, fairBit, blankBit, Fintype.sum_bool]

theorem recorded_right : recorded.right = fairBit := by
  ext b
  cases b <;> norm_num [recorded, Distribution.right, Distribution.permute, record,
    Distribution.product, fairBit, blankBit, Fintype.sum_bool]

theorem recorded_information : recorded.mutualInformation = Real.log 2 := by
  rw [Distribution.mutualInformation, recorded_left, recorded_right, recorded,
    Distribution.entropy_permute, Distribution.entropy_product, fairBit_entropy, blankBit_entropy]
  ring

/-- Reversible isothermal expansion of an ideal one-particle gas by a
factor of two, using the assumed pressure law `p(V) = θ / V`. -/
theorem szilard_expansion_work {v : ℝ} (hv : 0 < v) (θ : ℝ) :
    (∫ V in v..2 * v, θ / V) = θ * Real.log 2 := by
  have hp : 0 < 2 * v := mul_pos (by norm_num) hv
  have heq : (fun V : ℝ => θ / V) = fun V => θ * (1 / V) := by
    funext V
    ring
  rw [heq, intervalIntegral.integral_const_mul, integral_one_div_of_pos hv hp,
    mul_div_cancel_right₀ _ hv.ne']

/-- Here `θ = k_B T`, and bath energy increase is the heat dumped. -/
theorem fair_bit_reset_heat {ι : Type*} [Fintype ι] (bath : Distribution ι)
    (final : Distribution (Bool × ι)) {θ logZ : ℝ} {E : ι → ℝ}
    (hθ : 0 < θ) (hG : bath.IsGibbs θ⁻¹ E logZ)
    (hS : final.entropy = (fairBit.product bath).entropy)
    (hreset : final.left = blankBit) :
    θ * Real.log 2 ≤ final.right.meanEnergy E - bath.meanEnergy E := by
  have h := Distribution.landauer fairBit bath final hG hS
  rw [fairBit_entropy, hreset, blankBit_entropy, sub_zero] at h
  have hh := mul_le_mul_of_nonneg_left h hθ.le
  rwa [← mul_assoc, mul_inv_cancel₀ hθ.ne', one_mul] at hh

/-- Feedback in the ideal single-temperature cycle extracts at most
`θ log 2`. A degenerate memory changes no internal energy when reset, so the
work spent on reset equals the bath heat in the stipulated energy ledger. -/
theorem demon_no_positive_work {ι : Type*} [Fintype ι] (bath : Distribution ι)
    (final : Distribution (Bool × ι)) {θ logZ extracted resetWork : ℝ} {E : ι → ℝ}
    (hθ : 0 < θ) (hG : bath.IsGibbs θ⁻¹ E logZ)
    (hS : final.entropy = (fairBit.product bath).entropy)
    (hreset : final.left = blankBit)
    (hfeedback : extracted ≤ θ * Real.log 2)
    (hwork : resetWork = final.right.meanEnergy E - bath.meanEnergy E) :
    extracted - resetWork ≤ 0 := by
  rw [hwork]
  exact sub_nonpos.mpr (hfeedback.trans (fair_bit_reset_heat bath final hθ hG hS hreset))

/-- Exact reset of a full-support input cannot be implemented by a
permutation of a finite memory and full-support finite bath. -/
theorem finite_permutation_cannot_reset {ι : Type*} [Fintype ι] [Nonempty ι]
    (bath : Distribution ι) (hG : ∀ i, 0 < bath.prob i)
    (e : (Bool × ι) ≃ (Bool × ι)) :
    ((fairBit.product bath).permute e).left ≠ blankBit := by
  intro he
  let j : ι := Classical.choice inferInstance
  have hpoint : 0 < ((fairBit.product bath).permute e).prob (true, j) :=
    mul_pos (by norm_num [fairBit]) (hG (e.symm (true, j)).2)
  have hleft : 0 < ((fairBit.product bath).permute e).left.prob true :=
    hpoint.trans_le (Finset.single_le_sum
      (fun k _ => ((fairBit.product bath).permute e).nonneg (true, k)) (Finset.mem_univ j))
  simpa [he, blankBit] using hleft

noncomputable def biasedBit : Distribution Bool where
  prob b := if b then 1 / 4 else 3 / 4
  nonneg b := by cases b <;> norm_num
  total := by norm_num [Fintype.sum_bool]

noncomputable def bitEnergy (b : Bool) : ℝ := -Real.log (biasedBit.prob b)

theorem biased_isGibbs : biasedBit.IsGibbs 1 bitEnergy 0 := by
  intro i
  exact ⟨by cases i <;> norm_num [biasedBit], by simp [bitEnergy]⟩

theorem biasedBit_entropy_lt : biasedBit.entropy < fairBit.entropy := by
  have hd := Distribution.relativeEntropy_pos_of_ne biasedBit fairBit
    (fun i => by cases i <;> norm_num [biasedBit]) (fun _ => by norm_num [fairBit])
    ⟨true, by norm_num [biasedBit, fairBit]⟩
  have he : biasedBit.relativeEntropy fairBit = fairBit.entropy - biasedBit.entropy := by
    rw [fairBit_entropy]
    unfold Distribution.relativeEntropy Distribution.entropy
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, biasedBit.total, one_mul, fairBit]
    rw [Real.log_div (by norm_num : (1 : ℝ) ≠ 0) (by norm_num : (2 : ℝ) ≠ 0), Real.log_one]
    ring
  rw [he] at hd
  linarith only [hd]

/-- A finite Gibbs bit can partially reset a fair memory by SWAP. The final
bath is fair and the strict entropy decrease is realized without correlations. -/
theorem partial_reset_swap :
    (fairBit.product biasedBit).permute (Equiv.prodComm Bool Bool) =
      biasedBit.product fairBit := by
  ext z
  simp [Distribution.product, Distribution.permute, mul_comm]

theorem partial_reset_energy :
    fairBit.meanEnergy bitEnergy - biasedBit.meanEnergy bitEnergy =
      fairBit.entropy - biasedBit.entropy + fairBit.relativeEntropy biasedBit := by
  simpa using biasedBit.gibbs_heat_identity fairBit biased_isGibbs

/-- When the original data are still available, undoing the record and
swapping labels makes the left register a reusable blank. -/
theorem correlated_unrecord :
    recorded.permute (record.trans (Equiv.prodComm Bool Bool)) =
      blankBit.product fairBit := by
  ext z
  obtain ⟨a, b⟩ := z
  cases a <;> cases b <;>
    norm_num [recorded, Distribution.permute, Distribution.product, record, fairBit, blankBit]

/-- The right register serves as perfectly correlated side information.
It retains its marginal, so its mean energy is unchanged for any fixed
energy function even though the left memory becomes blank. -/
theorem correlated_reset_zero_heat (E : Bool → ℝ) :
    let final := recorded.permute (record.trans (Equiv.prodComm Bool Bool))
    final.left = blankBit ∧
      recorded.left.entropy - final.left.entropy = Real.log 2 ∧
      final.right.meanEnergy E - recorded.right.meanEnergy E = 0 := by
  dsimp only
  rw [correlated_unrecord, Distribution.product_left, Distribution.product_right,
    recorded_left, recorded_right, fairBit_entropy, blankBit_entropy, sub_zero, sub_self]
  exact ⟨rfl, rfl, rfl⟩

end InformationThermo
