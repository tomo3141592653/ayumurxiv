import TasakiThermo.Temperature

/-!
# カルノー効率の等号条件

有限熱浴では、サイクルの両段階が可逆で、かつ各熱浴で初期状態の接線による
エントロピーの評価が等号になることが必要十分。
温度一定の熱浴では後者が成り立ち、効率の等号は可逆性に一致する。
-/

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {L : LYSpace V} {S : V → ℝ}

private theorem IsEntropy.reverse_iff_entropy_eq (hS : L.IsEntropy S)
    {x y : V} (hxy : L.rel x y) : L.rel y x ↔ S x = S y := by
  have hm := L.rel_mem hxy
  have hf := ((hS.rel_iff _ hm.1 _ hm.2).mp hxy).2
  rw [hS.rel_iff _ hm.2 _ hm.1]
  exact ⟨fun h => le_antisymm hf h.2, fun h => ⟨(L.rel_size hxy).symm, h.ge⟩⟩

/-- 二つの熱浴を使うサイクルが上限に達する条件。初期状態の接線による
二つの不等式と、断熱操作による二つのエントロピー増大の不等式がすべて等号になる。 -/
theorem IsEntropy.carnot_efficiency_eq_iff (hS : L.IsEntropy S) (hot cold : L.Reservoir S)
    {m₀ m₁ : V} (hm₀ : m₀ ∈ L.C) (hm₁ : m₁ ∈ L.C)
    {hi hf ci cf Th Tc : ℝ}
    (hhi : hi ∈ hot.domain) (hhf : hf ∈ hot.domain)
    (hci : ci ∈ cold.domain) (hcf : cf ∈ cold.domain)
    (hTh : HasDerivWithinAt (S ∘ hot.state) Th⁻¹ hot.domain hi)
    (hTc : HasDerivWithinAt (S ∘ cold.state) Tc⁻¹ cold.domain ci)
    (hTh_pos : 0 < Th) (hTc_pos : 0 < Tc) (hQ : 0 < hi - hf)
    (hHot : L.rel (m₀ + hot.state hi) (m₁ + hot.state hf))
    (hCold : L.rel (m₁ + cold.state ci) (m₀ + cold.state cf)) :
    ((hi - hf) - (cf - ci)) / (hi - hf) = 1 - Tc / Th ↔
      L.rel (m₁ + hot.state hf) (m₀ + hot.state hi) ∧
      L.rel (m₀ + cold.state cf) (m₁ + cold.state ci) ∧
      S (hot.state hf) - S (hot.state hi) = (hf - hi) / Th ∧
      S (cold.state cf) - S (cold.state ci) = (cf - ci) / Tc := by
  have hot_mem := L.rel_mem hHot
  have cold_mem := L.rel_mem hCold
  have hForwardHot := ((hS.rel_iff _ hot_mem.1 _ hot_mem.2).mp hHot).2
  have hForwardCold := ((hS.rel_iff _ cold_mem.1 _ cold_mem.2).mp hCold).2
  have hReverseHot := hS.reverse_iff_entropy_eq hHot
  have hReverseCold := hS.reverse_iff_entropy_eq hCold
  rw [hS.add m₀ hm₀ _ (hot.mem hhi), hS.add m₁ hm₁ _ (hot.mem hhf)] at hForwardHot hReverseHot
  rw [hS.add m₁ hm₁ _ (cold.mem hci), hS.add m₀ hm₀ _ (cold.mem hcf)] at hForwardCold hReverseCold
  have hHotBound := hot.entropy_change_le hhi hhf hTh
  have hColdBound := cold.entropy_change_le hci hcf hTc
  have hRatio : ((hi - hf) - (cf - ci)) / (hi - hf) = 1 - Tc / Th ↔
      (hf - hi) / Th + (cf - ci) / Tc = 0 := by
    have hsign : (hf - hi) / Th = -((hi - hf) / Th) := by rw [← neg_sub hi hf, neg_div]
    rw [sub_div, div_self hQ.ne', sub_right_inj, div_eq_div_iff hQ.ne' hTh_pos.ne',
      hsign, neg_add_eq_sub, sub_eq_zero, div_eq_div_iff hTc_pos.ne' hTh_pos.ne']
    rw [mul_comm Tc (hi - hf)]
  rw [hRatio, hReverseHot, hReverseCold]
  constructor
  · intro h
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨h₁, h₂, h₃, h₄⟩
    linarith

/-- 温度が一定なら、端点での接線評価は両方向に成り立つ。 -/
theorem Reservoir.entropy_change_eq_of_same_temperature (R : L.Reservoir S) {u v T : ℝ}
    (hu : u ∈ R.domain) (hv : v ∈ R.domain)
    (hTu : R.HasTemperature u T) (hTv : R.HasTemperature v T) :
    S (R.state v) - S (R.state u) = (v - u) / T := by
  have h₁ := R.entropy_change_le hu hv hTu.2.hasDerivWithinAt
  have h₂ := R.entropy_change_le hv hu hTv.2.hasDerivWithinAt
  rw [← neg_sub v u, neg_div] at h₂
  exact le_antisymm h₁ (by linarith)

/-- 温度一定の二つの熱浴では、カルノー上限に達することと両段階の可逆性が同値。 -/
theorem IsEntropy.carnot_efficiency_eq_iff_reversible (hS : L.IsEntropy S)
    (hot cold : L.Reservoir S) {m₀ m₁ : V} (hm₀ : m₀ ∈ L.C) (hm₁ : m₁ ∈ L.C)
    {hi hf ci cf Th Tc : ℝ}
    (hhi : hi ∈ hot.domain) (hhf : hf ∈ hot.domain)
    (hci : ci ∈ cold.domain) (hcf : cf ∈ cold.domain)
    (hThi : hot.HasTemperature hi Th) (hThf : hot.HasTemperature hf Th)
    (hTci : cold.HasTemperature ci Tc) (hTcf : cold.HasTemperature cf Tc)
    (hQ : 0 < hi - hf)
    (hHot : L.rel (m₀ + hot.state hi) (m₁ + hot.state hf))
    (hCold : L.rel (m₁ + cold.state ci) (m₀ + cold.state cf)) :
    ((hi - hf) - (cf - ci)) / (hi - hf) = 1 - Tc / Th ↔
      L.rel (m₁ + hot.state hf) (m₀ + hot.state hi) ∧
      L.rel (m₀ + cold.state cf) (m₁ + cold.state ci) := by
  rw [hS.carnot_efficiency_eq_iff hot cold hm₀ hm₁ hhi hhf hci hcf
    hThi.2.hasDerivWithinAt hTci.2.hasDerivWithinAt hThi.1 hTci.1 hQ hHot hCold]
  simp [hot.entropy_change_eq_of_same_temperature hhi hhf hThi hThf,
    cold.entropy_change_eq_of_same_temperature hci hcf hTci hTcf]

end LYSpace
