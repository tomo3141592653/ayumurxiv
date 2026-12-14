import TasakiThermo.Principle
import Mathlib.Analysis.Convex.Function

/-!
# 混合操作とエントロピーの凹性

Lieb–Yngvason の公理 A7 を、単純系の座標から複合系の状態への写像を使って表す。
座標の加重平均と、二つの部分系を並べた複合状態は区別する。
-/

namespace LYSpace

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
variable {L : LYSpace V} {S : V → ℝ}

/-- 物質量を固定した単純系の座標領域と混合操作（A7）。
座標空間 `W` の凸結合が混合後の座標を表す。 -/
structure MixingSystem (L : LYSpace V) (W : Type*) [AddCommGroup W] [Module ℝ W] where
  domain : Set W
  convex : Convex ℝ domain
  state : W → V
  mem : ∀ {x}, x ∈ domain → state x ∈ L.C
  mix : ∀ {x y : W} {a b : ℝ}, x ∈ domain → y ∈ domain → 0 < a → 0 < b → a + b = 1 →
    L.rel (a • state x + b • state y) (state (a • x + b • y))

/-- 混合によって、合成系のエントロピーは減らない。 -/
theorem MixingSystem.concave_entropy (M : L.MixingSystem W) (hS : L.IsEntropy S) :
    ConcaveOn ℝ M.domain (S ∘ M.state) := by
  refine ⟨M.convex, ?_⟩
  intro x hx y hy a b ha hb hab
  rcases ha.eq_or_lt with ha₀ | ha
  · have hb₁ : b = 1 := by linarith
    simp [← ha₀, hb₁]
  rcases hb.eq_or_lt with hb₀ | hb
  · have ha₁ : a = 1 := by linarith
    simp [ha₁, ← hb₀]
  have hmix := M.mix hx hy ha hb hab
  have hmem := L.rel_mem hmix
  have h := ((hS.rel_iff _ hmem.1 _ hmem.2).mp hmix).2
  rw [hS.add _ (L.C_smul ha (M.mem hx)) _ (L.C_smul hb (M.mem hy)),
    hS.smul a ha _ (M.mem hx), hS.smul b hb _ (M.mem hy)] at h
  exact h

end LYSpace
