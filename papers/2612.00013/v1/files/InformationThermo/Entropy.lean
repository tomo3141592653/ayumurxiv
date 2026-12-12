import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

/-! # Entropy and the finite Gibbs reservoir identity -/

namespace InformationThermo

/-- Finite probability distributions. All entropies below use natural logarithms. -/
@[ext] structure Distribution (ι : Type*) [Fintype ι] where
  prob : ι → ℝ
  nonneg : ∀ i, 0 ≤ prob i
  total : ∑ i, prob i = 1

namespace Distribution

variable {ι : Type*} [Fintype ι]

noncomputable def entropy (p : Distribution ι) : ℝ :=
  -∑ i, p.prob i * Real.log (p.prob i)

/-- The finite relative entropy. Terms with zero numerator vanish. The
theorems below require positive denominator wherever the numerator is positive. -/
noncomputable def relativeEntropy (p q : Distribution ι) : ℝ :=
  ∑ i, p.prob i * (Real.log (p.prob i) - Real.log (q.prob i))

theorem relativeEntropy_nonneg (p q : Distribution ι)
    (hSupport : ∀ i, 0 < p.prob i → 0 < q.prob i) :
    0 ≤ p.relativeEntropy q := by
  have hterm (i : ι) :
      p.prob i - q.prob i ≤ p.prob i * (Real.log (p.prob i) - Real.log (q.prob i)) := by
    rcases (p.nonneg i).eq_or_lt with hp | hp
    · rw [← hp, zero_mul, zero_sub]
      exact neg_nonpos.mpr (q.nonneg i)
    · have hq := hSupport i hp
      have h := Real.log_le_sub_one_of_pos (div_pos hq hp)
      rw [Real.log_div hq.ne' hp.ne'] at h
      have hmul := mul_le_mul_of_nonneg_left h hp.le
      have heq : p.prob i * (q.prob i / p.prob i - 1) = q.prob i - p.prob i := by
        field_simp [hp.ne']
      rw [heq] at hmul
      linarith only [hmul]
  have h := Finset.sum_le_sum (fun i (_ : i ∈ Finset.univ) => hterm i)
  rwa [Finset.sum_sub_distrib, p.total, q.total, sub_self] at h

theorem relativeEntropy_pos_of_ne (p q : Distribution ι)
    (hp : ∀ i, 0 < p.prob i) (hq : ∀ i, 0 < q.prob i)
    (hne : ∃ i, p.prob i ≠ q.prob i) :
    0 < p.relativeEntropy q := by
  have hmul (i : ι) :
      p.prob i * (q.prob i / p.prob i - 1) = q.prob i - p.prob i := by
    field_simp [(hp i).ne']
  have hstep (i : ι) :
      p.prob i - q.prob i ≤ p.prob i * (Real.log (p.prob i) - Real.log (q.prob i)) := by
    have h := mul_le_mul_of_nonneg_left
      (Real.log_le_sub_one_of_pos (div_pos (hq i) (hp i))) (hp i).le
    rw [Real.log_div (hq i).ne' (hp i).ne', hmul] at h
    linarith only [h]
  obtain ⟨i, hi⟩ := hne
  have hratio : q.prob i / p.prob i ≠ 1 := by
    intro h
    apply hi
    exact (eq_of_div_eq_one h).symm
  have h := mul_lt_mul_of_pos_left
    (Real.log_lt_sub_one_of_pos (div_pos (hq i) (hp i)) hratio) (hp i)
  rw [Real.log_div (hq i).ne' (hp i).ne', hmul] at h
  have hlt : p.prob i - q.prob i <
      p.prob i * (Real.log (p.prob i) - Real.log (q.prob i)) := by linarith only [h]
  have hsum := Finset.sum_lt_sum (fun j (_ : j ∈ Finset.univ) => hstep j)
    ⟨i, Finset.mem_univ i, hlt⟩
  rwa [Finset.sum_sub_distrib, p.total, q.total, sub_self] at hsum

noncomputable def meanEnergy (p : Distribution ι) (E : ι → ℝ) : ℝ :=
  ∑ i, p.prob i * E i

/-- The logarithmic Gibbs law, with a common log partition constant. -/
def IsGibbs (q : Distribution ι) (β : ℝ) (E : ι → ℝ) (logZ : ℝ) : Prop :=
  ∀ i, 0 < q.prob i ∧ Real.log (q.prob i) = -β * E i - logZ

/-- For a bath initially Gibbs distributed, its dimensionless heat is the
entropy increase plus the relative entropy of the final bath distribution. -/
theorem gibbs_heat_identity (initial final : Distribution ι) {β logZ : ℝ} {E : ι → ℝ}
    (hG : initial.IsGibbs β E logZ) :
    β * (final.meanEnergy E - initial.meanEnergy E) =
      final.entropy - initial.entropy + final.relativeEntropy initial := by
  have hsum (p : Distribution ι) :
      (∑ i, p.prob i * Real.log (initial.prob i)) = -β * p.meanEnergy E - logZ := by
    calc
      _ = ∑ i, (-β * (p.prob i * E i) - p.prob i * logZ) := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [(hG i).2]
        ring
      _ = _ := by
        rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, p.total, one_mul]
        rfl
  have hi := hsum initial
  have hf := hsum final
  simp only [entropy, relativeEntropy, mul_sub, Finset.sum_sub_distrib]
  linarith only [hi, hf]

end Distribution
end InformationThermo
