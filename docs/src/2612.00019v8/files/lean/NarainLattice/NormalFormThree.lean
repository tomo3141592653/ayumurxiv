import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

/-!
# Three boundary tori: the height of a lattice in normal form

For `n = 3` every indecomposable primitive Lagrangian lattice has the form
`L = ℤ (∑ (g h_j u_j + b_j v_j)) ⊕ {∑ y_j v_j : h · y = 0}` with `(u_j, v_j)` an oriented basis of
the `j`-th torus, `h_j ≠ 0`, `g ≥ 1` (classification: not formalized here).  Identifying each
torus with `ℂ`, the height is `|det M|` for the matrix `M` below, where `y, z` is a basis of
`h^⊥` (so `y × z = h` up to sign).  We prove `|det M|² ≥ 32` unless `g = 1` and all `|h_j| = 1`.
-/

open Complex Matrix

namespace NarainLattice

/-- The elementary inequality behind the bound. -/
theorem thirtyTwo_le {n₁ n₂ n₃ s₁ s₂ s₃ G : ℝ} (hn₁ : 1 ≤ n₁) (hn₂ : 1 ≤ n₂) (hn₃ : 1 ≤ n₃)
    (hs₁ : 1 ≤ s₁) (hs₂ : 1 ≤ s₂) (hs₃ : 1 ≤ s₃) (hG : 1 ≤ G)
    (hcase : 4 ≤ G ∨ 4 ≤ s₁ ∨ 4 ≤ s₂ ∨ 4 ≤ s₃) :
    32 * (n₁ * n₂ * n₃) ≤ G * (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂)) ^ 2 := by
  have hA : 0 < n₂ * n₃ := by positivity
  have hB : 0 < n₁ * n₃ := by positivity
  have hC : 0 < n₁ * n₂ := by positivity
  have hN : 0 < n₁ * n₂ * n₃ := by positivity
  -- a general bound: (x + y + z)² ≥ 4 x (y + z)
  have key : ∀ x y z : ℝ, 4 * x * (y + z) ≤ (x + y + z) ^ 2 := by
    intro x y z; nlinarith [sq_nonneg (x - y - z)]
  have sum_ge : n₂ * n₃ + n₁ * n₃ + n₁ * n₂ ≤
      s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂) := by nlinarith
  have S_pos : 0 < s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂) := by nlinarith
  rcases hcase with h | h | h | h
  · -- G ≥ 4: (A+B+C)² ≥ 3(AB+BC+CA) = 3 N (n₁+n₂+n₃) ≥ 9 N
    have h1 : 9 * (n₁ * n₂ * n₃) ≤ (n₂ * n₃ + n₁ * n₃ + n₁ * n₂) ^ 2 := by
      have : 3 * (n₁ * n₂ * n₃) ≤ (n₁ * n₂ * n₃) * (n₁ + n₂ + n₃) := by nlinarith
      nlinarith [sq_nonneg (n₂ * n₃ - n₁ * n₃), sq_nonneg (n₁ * n₃ - n₁ * n₂),
        sq_nonneg (n₂ * n₃ - n₁ * n₂)]
    have h2 : (n₂ * n₃ + n₁ * n₃ + n₁ * n₂) ^ 2 ≤
        (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂)) ^ 2 := by
      apply pow_le_pow_left₀ (by positivity) sum_ge
    nlinarith [sq_nonneg (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂))]
  · have k := key (s₁ * (n₂ * n₃)) (s₂ * (n₁ * n₃)) (s₃ * (n₁ * n₂))
    have : 8 * (n₁ * n₂ * n₃) ≤ s₁ * (n₂ * n₃) * (s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂)) := by
      have e1 : 2 * n₁ ≤ s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂) := by nlinarith
      have e2 : 4 * (n₂ * n₃) ≤ s₁ * (n₂ * n₃) := by nlinarith
      nlinarith [mul_le_mul e2 e1 (by positivity) (by positivity)]
    nlinarith [sq_nonneg (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂))]
  · have k := key (s₂ * (n₁ * n₃)) (s₁ * (n₂ * n₃)) (s₃ * (n₁ * n₂))
    have : 8 * (n₁ * n₂ * n₃) ≤ s₂ * (n₁ * n₃) * (s₁ * (n₂ * n₃) + s₃ * (n₁ * n₂)) := by
      have e1 : 2 * n₂ ≤ s₁ * (n₂ * n₃) + s₃ * (n₁ * n₂) := by nlinarith
      have e2 : 4 * (n₁ * n₃) ≤ s₂ * (n₁ * n₃) := by nlinarith
      nlinarith [mul_le_mul e2 e1 (by positivity) (by positivity)]
    nlinarith [sq_nonneg (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂))]
  · have k := key (s₃ * (n₁ * n₂)) (s₁ * (n₂ * n₃)) (s₂ * (n₁ * n₃))
    have : 8 * (n₁ * n₂ * n₃) ≤ s₃ * (n₁ * n₂) * (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃)) := by
      have e1 : 2 * n₃ ≤ s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) := by nlinarith
      have e2 : 4 * (n₁ * n₂) ≤ s₃ * (n₁ * n₂) := by nlinarith
      nlinarith [mul_le_mul e2 e1 (by positivity) (by positivity)]
    nlinarith [sq_nonneg (s₁ * (n₂ * n₃) + s₂ * (n₁ * n₃) + s₃ * (n₁ * n₂))]

theorem sq_eq_one_of_small (a : ℤ) (ha : (a : ℝ) ^ 2 < 4) (ha0 : a ≠ 0) : a ^ 2 = 1 := by
  have ha' : a ^ 2 < 4 := by exact_mod_cast ha
  have l1 : -2 < a := by nlinarith
  have l2 : a < 2 := by nlinarith
  have : a = -1 ∨ a = 1 := by omega
  rcases this with rfl | rfl <;> norm_num

theorem case_split (g : ℤ) (h : Fin 3 → ℤ) (hh : ∀ j, h j ≠ 0) (hg : 1 ≤ g)
    (hnot : ¬ (g = 1 ∧ ∀ j, h j ^ 2 = 1)) :
    (4 : ℝ) ≤ (g : ℝ) ^ 2 ∨ (4 : ℝ) ≤ (h 0 : ℝ) ^ 2 ∨ (4 : ℝ) ≤ (h 1 : ℝ) ^ 2
      ∨ (4 : ℝ) ≤ (h 2 : ℝ) ^ 2 := by
  by_contra hc
  simp only [not_or, not_le] at hc
  obtain ⟨c0, c1, c2, c3⟩ := hc
  apply hnot
  refine ⟨?_, ?_⟩
  · have h4 : g ^ 2 < 4 := by exact_mod_cast c0
    have : g < 2 := by nlinarith
    omega
  · intro j
    fin_cases j
    · exact sq_eq_one_of_small _ c1 (hh 0)
    · exact sq_eq_one_of_small _ c2 (hh 1)
    · exact sq_eq_one_of_small _ c3 (hh 2)

/-- The matrix of a lattice in normal form, each torus identified with `ℂ`. -/
def normalFormMatrix (U V : Fin 3 → ℂ) (g : ℤ) (h b y z : Fin 3 → ℤ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![g * h 0 * U 0 + b 0 * V 0, g * h 1 * U 1 + b 1 * V 1, g * h 2 * U 2 + b 2 * V 2;
     y 0 * V 0, y 1 * V 1, y 2 * V 2;
     z 0 * V 0, z 1 * V 1, z 2 * V 2]

/-- The determinant, multiplied by `conj (V₀ V₁ V₂)`. -/
theorem det_normalForm_mul_conj (U V : Fin 3 → ℂ) (g : ℤ) (h b y z : Fin 3 → ℤ) (n : Fin 3 → ℝ)
    (hn : ∀ j, V j * (starRingEnd ℂ) (V j) = n j)
    (h0 : y 1 * z 2 - y 2 * z 1 = h 0) (h1 : y 2 * z 0 - y 0 * z 2 = h 1)
    (h2 : y 0 * z 1 - y 1 * z 0 = h 2) :
    (normalFormMatrix U V g h b y z).det * (starRingEnd ℂ) (V 0 * V 1 * V 2) =
      g * ((h 0 : ℂ) ^ 2 * (U 0 * (starRingEnd ℂ) (V 0)) * (n 1 * n 2)
        + (h 1 : ℂ) ^ 2 * (U 1 * (starRingEnd ℂ) (V 1)) * (n 0 * n 2)
        + (h 2 : ℂ) ^ 2 * (U 2 * (starRingEnd ℂ) (V 2)) * (n 0 * n 1))
      + (b 0 * h 0 + b 1 * h 1 + b 2 * h 2 : ℤ) * (n 0 * n 1 * n 2) := by
  have e0 : (h 0 : ℂ) = y 1 * z 2 - y 2 * z 1 := by exact_mod_cast h0.symm
  have e1 : (h 1 : ℂ) = y 2 * z 0 - y 0 * z 2 := by exact_mod_cast h1.symm
  have e2 : (h 2 : ℂ) = y 0 * z 1 - y 1 * z 0 := by exact_mod_cast h2.symm
  rw [← hn 0, ← hn 1, ← hn 2]
  simp only [normalFormMatrix, det_fin_three, map_mul, Int.cast_add, Int.cast_mul]
  simp only [Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.empty_val', Matrix.cons_val_fin_one, Matrix.head_cons,
    Matrix.tail_cons, Matrix.head_fin_const]
  rw [e0, e1, e2]
  ring

/-- **Height bound for `n = 3`.**  A lattice in normal form has `H² ≥ 32` unless `g = 1` and all
`|h_j| = 1` (in which case it is the kernel of `Σ_{0,3} × S¹` with some markings). -/
theorem thirtyTwo_le_normSq_det (U V : Fin 3 → ℂ) (g : ℤ) (h b y z : Fin 3 → ℤ) (n : Fin 3 → ℝ)
    (hn : ∀ j, V j * (starRingEnd ℂ) (V j) = n j) (hn1 : ∀ j, 1 ≤ n j)
    (hor : ∀ j, (U j * (starRingEnd ℂ) (V j)).im = 1)
    (h0 : y 1 * z 2 - y 2 * z 1 = h 0) (h1 : y 2 * z 0 - y 0 * z 2 = h 1)
    (h2 : y 0 * z 1 - y 1 * z 0 = h 2)
    (hh : ∀ j, h j ≠ 0) (hg : 1 ≤ g) (hnot : ¬ (g = 1 ∧ ∀ j, h j ^ 2 = 1)) :
    32 ≤ normSq (normalFormMatrix U V g h b y z).det := by
  set D := (normalFormMatrix U V g h b y z).det with hD
  set S : ℝ := (h 0 : ℝ) ^ 2 * (n 1 * n 2) + (h 1 : ℝ) ^ 2 * (n 0 * n 2)
    + (h 2 : ℝ) ^ 2 * (n 0 * n 1) with hS
  have key := det_normalForm_mul_conj U V g h b y z n hn h0 h1 h2
  -- imaginary part of the right-hand side
  have him : (D * (starRingEnd ℂ) (V 0 * V 1 * V 2)).im = g * S := by
    rw [key]
    have r : ∀ (a : ℤ) (p : ℂ) (r : ℝ), ((a : ℂ) ^ 2 * p * r).im = (a : ℝ) ^ 2 * p.im * r := by
      intro a p r
      have : ((a : ℂ) ^ 2 * p * r) = (((a : ℝ) ^ 2 * r : ℝ) : ℂ) * p := by push_cast; ring
      rw [this, Complex.im_ofReal_mul]; ring
    have r2 : ∀ (a : ℤ) (r : ℝ), ((a : ℂ) * (r : ℂ)).im = 0 := by
      intro a r
      have : ((a : ℂ) * (r : ℂ)) = (((a : ℝ) * r : ℝ) : ℂ) := by push_cast; ring
      rw [this, Complex.ofReal_im]
    have e : ∀ (a b c : ℝ), ((a : ℂ) * b * c) = ((a * b * c : ℝ) : ℂ) := by
      intro a b c; push_cast; ring
    have e' : ∀ (a b : ℝ), ((a : ℂ) * b) = ((a * b : ℝ) : ℂ) := by
      intro a b; push_cast; ring
    rw [Complex.add_im, e, r2, add_zero]
    have : ((g : ℂ) * ((h 0 : ℂ) ^ 2 * (U 0 * (starRingEnd ℂ) (V 0)) * (n 1 * n 2)
        + (h 1 : ℂ) ^ 2 * (U 1 * (starRingEnd ℂ) (V 1)) * (n 0 * n 2)
        + (h 2 : ℂ) ^ 2 * (U 2 * (starRingEnd ℂ) (V 2)) * (n 0 * n 1))).im
        = g * (((h 0 : ℂ) ^ 2 * (U 0 * (starRingEnd ℂ) (V 0)) * ((n 1 * n 2 : ℝ) : ℂ)).im
        + ((h 1 : ℂ) ^ 2 * (U 1 * (starRingEnd ℂ) (V 1)) * ((n 0 * n 2 : ℝ) : ℂ)).im
        + ((h 2 : ℂ) ^ 2 * (U 2 * (starRingEnd ℂ) (V 2)) * ((n 0 * n 1 : ℝ) : ℂ)).im) := by
      rw [← e', ← e', ← e']
      have : ((g : ℂ)) = ((g : ℝ) : ℂ) := by push_cast; rfl
      rw [this, Complex.im_ofReal_mul, Complex.add_im, Complex.add_im]
    rw [this, r, r, r, hor 0, hor 1, hor 2, hS]; ring
  -- |D|² N = |D conj(V)|² ≥ (g S)²
  have hN : normSq (V 0 * V 1 * V 2) = n 0 * n 1 * n 2 := by
    have q : ∀ j, normSq (V j) = n j := by
      intro j
      have := hn j
      rw [Complex.mul_conj] at this
      exact_mod_cast this
    rw [map_mul, map_mul, q 0, q 1, q 2]
  have hle : ((g : ℝ) * S) ^ 2 ≤ normSq D * (n 0 * n 1 * n 2) := by
    have : normSq (D * (starRingEnd ℂ) (V 0 * V 1 * V 2)) = normSq D * (n 0 * n 1 * n 2) := by
      rw [map_mul, Complex.normSq_conj, hN]
    rw [← this, ← him, Complex.normSq_apply]
    nlinarith [sq_nonneg (D * (starRingEnd ℂ) (V 0 * V 1 * V 2)).re]
  -- the elementary inequality
  have hs : ∀ j, (1 : ℝ) ≤ (h j : ℝ) ^ 2 := by
    intro j
    have : (1 : ℤ) ≤ h j ^ 2 := by
      have := hh j
      have : 0 < h j ^ 2 := by positivity
      linarith
    exact_mod_cast this
  have hG : (1 : ℝ) ≤ (g : ℝ) ^ 2 := by
    have : (1 : ℤ) ≤ g ^ 2 := by nlinarith
    exact_mod_cast this
  have hcase := case_split g h hh hg hnot
  have ineq := thirtyTwo_le (hn1 0) (hn1 1) (hn1 2) (hs 0) (hs 1) (hs 2) hG hcase
  have hNpos : 0 < n 0 * n 1 * n 2 := by
    have := hn1 0; have := hn1 1; have := hn1 2; positivity
  have : 32 * (n 0 * n 1 * n 2) ≤ normSq D * (n 0 * n 1 * n 2) := by
    calc 32 * (n 0 * n 1 * n 2) ≤ (g : ℝ) ^ 2 * S ^ 2 := by rw [hS]; exact ineq
      _ = ((g : ℝ) * S) ^ 2 := by ring
      _ ≤ _ := hle
  exact le_of_mul_le_mul_right this hNpos

/-- The bound is attained: `V₀ = 1 + i`, `h = (2, 1, 1)`, `g = 1`, `b = (-1, 0, 0)` gives
`H² = 32`. -/
theorem normSq_det_example :
    normSq (normalFormMatrix ![I, I, I] ![1 + I, 1, 1] 1 ![2, 1, 1] ![-1, 0, 0]
      ![1, -2, 0] ![0, 1, -1]).det = 32 := by
  have : (normalFormMatrix ![I, I, I] ![1 + I, 1, 1] 1 ![2, 1, 1] ![-1, 0, 0]
      ![1, -2, 0] ![0, 1, -1]).det = -4 + 4 * I := by
    simp [normalFormMatrix, det_fin_three]
    apply Complex.ext <;> simp <;> norm_num
  rw [this, Complex.normSq_apply]
  simp
  norm_num

end NarainLattice
