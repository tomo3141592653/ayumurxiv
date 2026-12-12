import InformationThermo.Entropy
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Positivity

open scoped BigOperators

/-! # Initial correlations, reset heat, and the finite Landauer balance -/

namespace InformationThermo
namespace Distribution

variable {α : Type*} {ι : Type*} [Fintype α] [Fintype ι]

def left (r : Distribution (α × ι)) : Distribution α where
  prob i := ∑ j, r.prob (i, j)
  nonneg i := Finset.sum_nonneg fun j _ => r.nonneg (i, j)
  total := (Fintype.sum_prod_type r.prob).symm.trans r.total

def right (r : Distribution (α × ι)) : Distribution ι where
  prob j := ∑ i, r.prob (i, j)
  nonneg j := Finset.sum_nonneg fun i _ => r.nonneg (i, j)
  total := (Fintype.sum_prod_type_right r.prob).symm.trans r.total

def product (p : Distribution α) (q : Distribution ι) : Distribution (α × ι) where
  prob z := p.prob z.1 * q.prob z.2
  nonneg z := mul_nonneg (p.nonneg z.1) (q.nonneg z.2)
  total := by
    rw [Fintype.sum_prod_type]
    simp only [← Finset.mul_sum, q.total, mul_one, p.total]

@[simp] theorem product_left (p : Distribution α) (q : Distribution ι) :
    (p.product q).left = p := by
  ext i
  simp [left, product, ← Finset.mul_sum, q.total]

@[simp] theorem product_right (p : Distribution α) (q : Distribution ι) :
    (p.product q).right = q := by
  ext i
  simp [right, product, ← Finset.sum_mul, p.total]

noncomputable def mutualInformation (r : Distribution (α × ι)) : ℝ :=
  r.left.entropy + r.right.entropy - r.entropy

private theorem pos_left_of_joint (r : Distribution (α × ι)) {i : α} {j : ι}
    (h : 0 < r.prob (i, j)) : 0 < r.left.prob i :=
  h.trans_le (Finset.single_le_sum (fun b _ => r.nonneg (i, b)) (Finset.mem_univ j))

private theorem pos_right_of_joint (r : Distribution (α × ι)) {i : α} {j : ι}
    (h : 0 < r.prob (i, j)) : 0 < r.right.prob j :=
  h.trans_le (Finset.single_le_sum (fun a _ => r.nonneg (a, j)) (Finset.mem_univ i))

theorem mutualInformation_eq_relativeEntropy (r : Distribution (α × ι)) :
    r.mutualInformation = r.relativeEntropy (r.left.product r.right) := by
  have ha : (∑ z, r.prob z * Real.log (r.left.prob z.1)) =
      ∑ i, r.left.prob i * Real.log (r.left.prob i) := by
    rw [Fintype.sum_prod_type]
    simp only [← Finset.sum_mul, left]
  have hb : (∑ z, r.prob z * Real.log (r.right.prob z.2)) =
      ∑ j, r.right.prob j * Real.log (r.right.prob j) := by
    rw [Fintype.sum_prod_type_right]
    simp only [← Finset.sum_mul, right]
  have hterm (z : α × ι) :
      r.prob z * Real.log ((r.left.product r.right).prob z) =
        r.prob z * Real.log (r.left.prob z.1) + r.prob z * Real.log (r.right.prob z.2) := by
    rcases (r.nonneg z).eq_or_lt with hz | hz
    · rw [← hz, zero_mul, zero_mul, zero_mul, add_zero]
    · change r.prob z * Real.log (r.left.prob z.1 * r.right.prob z.2) = _
      rw [Real.log_mul (r.pos_left_of_joint hz).ne' (r.pos_right_of_joint hz).ne', mul_add]
  have hsum := Finset.sum_congr rfl (fun z (_ : z ∈ Finset.univ) => hterm z)
  rw [Finset.sum_add_distrib, ha, hb] at hsum
  simp only [mutualInformation, entropy, relativeEntropy, mul_sub, Finset.sum_sub_distrib]
  linarith only [hsum]

theorem mutualInformation_nonneg (r : Distribution (α × ι)) : 0 ≤ r.mutualInformation := by
  rw [mutualInformation_eq_relativeEntropy]
  exact relativeEntropy_nonneg _ _ fun z hz =>
    mul_pos (r.pos_left_of_joint hz) (r.pos_right_of_joint hz)

theorem mutualInformation_product (p : Distribution α) (q : Distribution ι) :
    (p.product q).mutualInformation = 0 := by
  rw [mutualInformation_eq_relativeEntropy, product_left, product_right]
  simp [relativeEntropy]

theorem entropy_product (p : Distribution α) (q : Distribution ι) :
    (p.product q).entropy = p.entropy + q.entropy := by
  have h := mutualInformation_product p q
  rw [mutualInformation, product_left, product_right] at h
  linarith only [h]

/-- Reversible classical evolution by a permutation of the joint microstates. -/
noncomputable def permute (r : Distribution α) (e : α ≃ α) : Distribution α where
  prob i := r.prob (e.symm i)
  nonneg i := r.nonneg (e.symm i)
  total := (Equiv.sum_comp e.symm r.prob).trans r.total

theorem entropy_permute (r : Distribution α) (e : α ≃ α) :
    (r.permute e).entropy = r.entropy := by
  unfold entropy permute
  rw [Equiv.sum_comp e.symm (fun i => r.prob i * Real.log (r.prob i))]

/-- Reset balance including both the possible help from initial correlations and
the final correlation and finite-bath terms. Energy counted as heat is the
increase in the bath's energy. -/
theorem reset_balance (initial final : Distribution (α × ι)) {β logZ : ℝ} {E : ι → ℝ}
    (hG : initial.right.IsGibbs β E logZ) (hS : final.entropy = initial.entropy) :
    β * (final.right.meanEnergy E - initial.right.meanEnergy E) =
      initial.left.entropy - final.left.entropy +
        final.mutualInformation - initial.mutualInformation +
        final.right.relativeEntropy initial.right := by
  have h := initial.right.gibbs_heat_identity final.right hG
  unfold mutualInformation
  linarith only [h, hS]

/-- For a fresh Gibbs bath initially independent of the memory, the two
correction terms are nonnegative. -/
theorem landauer (memory : Distribution α) (bath : Distribution ι)
    (final : Distribution (α × ι)) {β logZ : ℝ} {E : ι → ℝ}
    (hG : bath.IsGibbs β E logZ) (hS : final.entropy = (memory.product bath).entropy) :
    memory.entropy - final.left.entropy ≤
      β * (final.right.meanEnergy E - bath.meanEnergy E) := by
  have hGi : (memory.product bath).right.IsGibbs β E logZ := by simpa using hG
  have h := reset_balance (memory.product bath) final hGi hS
  rw [product_left, product_right, mutualInformation_product, sub_zero] at h
  have hD := relativeEntropy_nonneg final.right bath (fun i _ => (hG i).1)
  linarith only [h, final.mutualInformation_nonneg, hD]

end Distribution
end InformationThermo
