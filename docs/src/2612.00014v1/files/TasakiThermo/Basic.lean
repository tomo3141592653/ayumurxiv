import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Order.ConditionallyCompletePartialOrder.Indexed
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Module.LinearMap.Defs

/-!
# Lieb–Yngvason のエントロピー原理（田崎『熱力学』の断熱操作の枠組み）

状態の全体を、実ベクトル空間 `V` の中の凸錐 `C` として扱う
（複合系 `(X, Y)` は `X + Y`、スケール `tX` は `t • X`、
分割・再結合の公理 A5 `X ∼ (tX, (1-t)X)` はベクトル空間の分配則として自動的に成り立つ）。
`size : V →ₗ[ℝ] ℝ` は系の大きさ（物質量）。断熱到達可能性 `X ≺ Y` は同じ大きさの状態の間でだけ考える。
-/

open Filter Topology

/-- Lieb–Yngvason の公理 A1–A4, A6 と比較仮説 CH。 -/
structure LYSpace (V : Type*) [AddCommGroup V] [Module ℝ V] where
  /-- 状態（多重にスケールされた複合系を含む）の全体 -/
  C : Set V
  /-- 系の大きさ -/
  size : V →ₗ[ℝ] ℝ
  /-- 断熱到達可能性 `X ≺ Y` -/
  rel : V → V → Prop
  C_add : ∀ {x y}, x ∈ C → y ∈ C → x + y ∈ C
  C_smul : ∀ {t : ℝ} {x}, 0 < t → x ∈ C → t • x ∈ C
  size_pos : ∀ {x}, x ∈ C → 0 < size x
  rel_mem : ∀ {x y}, rel x y → x ∈ C ∧ y ∈ C
  rel_size : ∀ {x y}, rel x y → size x = size y
  /-- A1 -/
  rel_refl : ∀ {x}, x ∈ C → rel x x
  /-- A2 -/
  rel_trans : ∀ {x y z}, rel x y → rel y z → rel x z
  /-- A3 -/
  rel_add : ∀ {x y x' y'}, rel x y → rel x' y' → rel (x + x') (y + y')
  /-- A4 -/
  rel_smul : ∀ {t : ℝ} {x y}, 0 < t → rel x y → rel (t • x) (t • y)
  /-- A6（安定性） -/
  stability : ∀ {x y z₀ z₁ : V} (ε : ℕ → ℝ), x ∈ C → y ∈ C → z₀ ∈ C → z₁ ∈ C → (∀ n, 0 < ε n) →
    Tendsto ε atTop (𝓝 0) → (∀ n, rel (x + ε n • z₀) (y + ε n • z₁)) → rel x y
  /-- 比較仮説 CH -/
  comparison : ∀ {x y}, x ∈ C → y ∈ C → size x = size y → rel x y ∨ rel y x

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (L : LYSpace V)

lemma mem_comb {x y : V} (hx : x ∈ L.C) (hy : y ∈ L.C) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a • x + b • y ∈ L.C ∨ a • x + b • y = 0 := by
  rcases ha.eq_or_lt with rfl | ha'
  · rcases hb.eq_or_lt with rfl | hb'
    · right; simp
    · left; simpa using L.C_smul hb' hy
  · rcases hb.eq_or_lt with rfl | hb'
    · left; simpa using L.C_smul ha' hx
    · left; exact L.C_add (L.C_smul ha' hx) (L.C_smul hb' hy)

lemma rel_add_const {r u v : V} (hr : r ∈ L.C ∨ r = 0) (h : L.rel u v) :
    L.rel (r + u) (r + v) := by
  rcases hr with hr | rfl
  · exact L.rel_add (L.rel_refl hr) h
  · simpa using h

/-- 定理 2.1（安定性からキャンセル則）: `(X, Z) ≺ (Y, Z) → X ≺ Y`。 -/
theorem cancel {x y z : V} (hx : x ∈ L.C) (hy : y ∈ L.C) (hz : z ∈ L.C)
    (h : L.rel (x + z) (y + z)) : L.rel x y := by
  have key : ∀ n : ℕ, L.rel (x + (1 / ((n : ℝ) + 1)) • z) (y + (1 / ((n : ℝ) + 1)) • z) := by
    intro n
    set N : ℝ := (n : ℝ) + 1 with hN
    have hNpos : 0 < N := by positivity
    set e : ℝ := 1 / N with he
    have hepos : 0 < e := by positivity
    have hNe : N * e = 1 := by rw [he]; field_simp
    have hs : L.rel (e • (x + z)) (e • (y + z)) := L.rel_smul hepos h
    have P : ∀ k : ℕ, k ≤ n + 1 →
        L.rel (x + e • z) ((((N - k) * e) • x) + ((k * e) • y) + e • z) := by
      intro k
      induction k with
      | zero =>
        intro _
        have : (((N - (0 : ℕ)) * e) • x) + (((0 : ℕ) * e) • y) + e • z = x + e • z := by
          simp [hNe]
        rw [this]
        exact L.rel_refl (L.C_add hx (L.C_smul hepos hz))
      | succ k ih =>
        intro hk
        have ih' := ih (by omega)
        have hkN : (k : ℝ) + 1 ≤ N := by
          have : k + 1 ≤ n + 1 := hk
          rw [hN]; exact_mod_cast this
        have hr := L.mem_comb hx hy (a := (N - k - 1) * e) (b := k * e)
          (mul_nonneg (by linarith) hepos.le) (mul_nonneg (Nat.cast_nonneg k) hepos.le)
        have step := L.rel_add_const hr hs
        refine L.rel_trans ih' ?_
        convert step using 1
        · module
        · module
    have := P (n + 1) le_rfl
    have hfin : (((N - ((n + 1 : ℕ) : ℝ)) * e) • x) + ((((n + 1 : ℕ) : ℝ) * e) • y) + e • z
        = y + e • z := by
      have h1 : (N - ((n + 1 : ℕ) : ℝ)) = 0 := by rw [hN]; push_cast; ring
      have h2 : ((n + 1 : ℕ) : ℝ) * e = 1 := by
        have : ((n + 1 : ℕ) : ℝ) = N := by rw [hN]; push_cast; ring
        rw [this, hNe]
      rw [h1, h2]; simp
    rw [hfin] at this
    exact this
  exact L.stability (x := x) (y := y) (z₀ := z) (z₁ := z) (fun n => 1 / ((n : ℝ) + 1)) hx hy hz hz
    (fun n => by positivity) tendsto_one_div_add_atTop_nhds_zero_nat key

end LYSpace
