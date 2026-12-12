import TasakiThermo.Mixing
import Mathlib.Analysis.Convex.Deriv

/-!
# 二つの熱浴で動く熱機関のカルノー効率

各熱浴は仕事座標を固定したエネルギー切片で表す。
切片のエントロピーの凹性と、初期状態での導関数が `1 / T` であることを仮定する。
有限の熱浴でも、初期状態の接線から効率の上限が得られる。
-/

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {L : LYSpace V} {S : V → ℝ}

/-- 仕事座標を固定し、内部エネルギーだけを変えた熱浴の状態。 -/
structure Reservoir (L : LYSpace V) (S : V → ℝ) where
  domain : Set ℝ
  state : ℝ → V
  mem : ∀ {u}, u ∈ domain → state u ∈ L.C
  concave : ConcaveOn ℝ domain (S ∘ state)

/-- エネルギーだけを座標とする混合系から、凹性を仮定せずに熱浴を作る。 -/
def MixingSystem.toReservoir (M : L.MixingSystem ℝ) (hS : L.IsEntropy S) : L.Reservoir S where
  domain := M.domain
  state := M.state
  mem := M.mem
  concave := M.concave_entropy hS

/-- 初期状態の接線が、熱浴のエントロピー増分の上界を与える。 -/
theorem Reservoir.entropy_change_le (R : L.Reservoir S) {u v T : ℝ}
    (hu : u ∈ R.domain) (hv : v ∈ R.domain)
    (hT : HasDerivWithinAt (S ∘ R.state) T⁻¹ R.domain u) :
    S (R.state v) - S (R.state u) ≤ (v - u) / T := by
  rcases lt_trichotomy v u with h | rfl | h
  · have hs := R.concave.le_slope_of_hasDerivWithinAt hv hu h hT
    rw [slope_def_field, le_div_iff₀ (sub_pos.mpr h)] at hs
    change T⁻¹ * (u - v) ≤ S (R.state u) - S (R.state v) at hs
    rw [div_eq_mul_inv]
    nlinarith only [hs]
  · simp
  · have hs := R.concave.slope_le_of_hasDerivWithinAt hu hv h hT
    rw [slope_def_field, div_le_iff₀ (sub_pos.mpr h)] at hs
    change S (R.state v) - S (R.state u) ≤ T⁻¹ * (v - u) at hs
    rw [div_eq_mul_inv, mul_comm]
    exact hs

/-- 入熱を `hi - hf`、放熱を `cf - ci` とし、その差を一周で取り出す仕事とする。
作業物質は `m₀` から `m₁` を経由して `m₀` に戻る。
各段階で作業物質と交換相手の熱浴の合成系は断熱到達可能と仮定する。 -/
theorem IsEntropy.carnot_efficiency_le (hS : L.IsEntropy S) (hot cold : L.Reservoir S)
    {m₀ m₁ : V} (hm₀ : m₀ ∈ L.C) (hm₁ : m₁ ∈ L.C)
    {hi hf ci cf Th Tc : ℝ}
    (hhi : hi ∈ hot.domain) (hhf : hf ∈ hot.domain)
    (hci : ci ∈ cold.domain) (hcf : cf ∈ cold.domain)
    (hTh : HasDerivWithinAt (S ∘ hot.state) Th⁻¹ hot.domain hi)
    (hTc : HasDerivWithinAt (S ∘ cold.state) Tc⁻¹ cold.domain ci)
    (hTc_pos : 0 < Tc) (hQ : 0 < hi - hf)
    (hHot : L.rel (m₀ + hot.state hi) (m₁ + hot.state hf))
    (hCold : L.rel (m₁ + cold.state ci) (m₀ + cold.state cf)) :
    ((hi - hf) - (cf - ci)) / (hi - hf) ≤ 1 - Tc / Th := by
  have hot_mem := L.rel_mem hHot
  have cold_mem := L.rel_mem hCold
  have hsHot := ((hS.rel_iff _ hot_mem.1 _ hot_mem.2).mp hHot).2
  have hsCold := ((hS.rel_iff _ cold_mem.1 _ cold_mem.2).mp hCold).2
  rw [hS.add m₀ hm₀ _ (hot.mem hhi), hS.add m₁ hm₁ _ (hot.mem hhf)] at hsHot
  rw [hS.add m₁ hm₁ _ (cold.mem hci), hS.add m₀ hm₀ _ (cold.mem hcf)] at hsCold
  have hHotBound := hot.entropy_change_le hhi hhf hTh
  have hColdBound := cold.entropy_change_le hci hcf hTc
  have hClausius : (hi - hf) / Th ≤ (cf - ci) / Tc := by
    rw [← neg_sub hi hf, neg_div] at hHotBound
    linarith only [hsHot, hsCold, hHotBound, hColdBound]
  have hRejected : Tc / Th ≤ (cf - ci) / (hi - hf) := by
    apply (le_div_iff₀ hQ).2
    have h := (le_div_iff₀ hTc_pos).1 hClausius
    convert h using 1; ring
  rw [sub_div, div_self hQ.ne']
  exact sub_le_sub_left hRejected _

end LYSpace
