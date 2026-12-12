import TasakiThermo.CarnotEquality
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-!
# 公理が無矛盾であることの確認

`V = ℝ × ℝ`（大きさ, エントロピー）で、`(s, u) ≺ (s', u') ⇔ s = s' ∧ u ≤ u'`
（大きさが同じで、エントロピーが減らない）とすると、公理 A1–A4, A6 と CH が全部成り立つ。
-/

open Filter Topology

namespace LYSpace

/-- 最も単純な模型。 -/
noncomputable def toy : LYSpace (ℝ × ℝ) where
  C := {x | 0 < x.1}
  size := LinearMap.fst ℝ ℝ ℝ
  rel x y := 0 < x.1 ∧ 0 < y.1 ∧ x.1 = y.1 ∧ x.2 ≤ y.2
  C_add := fun hx hy => by simpa using add_pos hx hy
  C_smul := fun ht hx => by simpa using mul_pos ht hx
  size_pos := fun hx => hx
  rel_mem := fun h => ⟨h.1, h.2.1⟩
  rel_size := fun h => h.2.2.1
  rel_refl := fun hx => ⟨hx, hx, rfl, le_rfl⟩
  rel_trans := fun h h' => ⟨h.1, h'.2.1, h.2.2.1.trans h'.2.2.1, h.2.2.2.trans h'.2.2.2⟩
  rel_add := fun h h' => ⟨by simpa using add_pos h.1 h'.1, by simpa using add_pos h.2.1 h'.2.1,
    by simp [h.2.2.1, h'.2.2.1], by simpa using add_le_add h.2.2.2 h'.2.2.2⟩
  rel_smul := fun ht h => ⟨by simpa using mul_pos ht h.1, by simpa using mul_pos ht h.2.1,
    by simp [h.2.2.1], by simpa using mul_le_mul_of_nonneg_left h.2.2.2 ht.le⟩
  stability := by
    intro x y z₀ z₁ ε hx hy hz₀ hz₁ hε hlim h
    have h1 : Tendsto (fun n => (x.1 + ε n * z₀.1) - (y.1 + ε n * z₁.1)) atTop
        (𝓝 (x.1 - y.1)) := by
      have := (hlim.mul_const z₀.1).const_add x.1 |>.sub ((hlim.mul_const z₁.1).const_add y.1)
      simpa using this
    have hn : ∀ n, x.1 + ε n * z₀.1 = y.1 + ε n * z₁.1 := fun n => by
      have := (h n).2.2.1
      simpa using this
    have h2 : Tendsto (fun n => (x.1 + ε n * z₀.1) - (y.1 + ε n * z₁.1)) atTop (𝓝 0) :=
      tendsto_const_nhds.congr fun n => by rw [hn n, sub_self]
    have hxy : x.1 = y.1 := sub_eq_zero.1 (tendsto_nhds_unique h1 h2)
    have h3 : Tendsto (fun n => (x.2 + ε n * z₀.2) - (y.2 + ε n * z₁.2)) atTop
        (𝓝 (x.2 - y.2)) := by
      have := (hlim.mul_const z₀.2).const_add x.2 |>.sub ((hlim.mul_const z₁.2).const_add y.2)
      simpa using this
    have h4 : x.2 - y.2 ≤ 0 :=
      le_of_tendsto h3 (Eventually.of_forall fun n => by
        have := (h n).2.2.2
        simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul] at this
        linarith)
    exact ⟨hx, hy, hxy, by linarith⟩
  comparison := fun {x y} hx hy hs => by
    rcases le_total x.2 y.2 with h | h
    · exact Or.inl ⟨hx, hy, hs, h⟩
    · exact Or.inr ⟨hy, hx, hs.symm, h⟩

/-- 模型には本物の基準点 `a ≺≺ b` がある。 -/
example : toy.IsRef (1, 0) (1, 1) :=
  ⟨by simp [toy], by simp [toy], by simp [toy], by simp [toy]⟩

/-- 模型の第2座標はエントロピー。 -/
theorem toy_isEntropy : toy.IsEntropy (fun x : ℝ × ℝ => x.2) := by
  constructor
  · intros; rfl
  · intros; rfl
  · intro x hx y hy
    change (0 < x.1 ∧ 0 < y.1 ∧ x.1 = y.1 ∧ x.2 ≤ y.2) ↔
      (x.1 = y.1 ∧ x.2 ≤ y.2)
    exact ⟨fun h => h.2.2, fun h => ⟨hx, hy, h⟩⟩

/-- 熱容量が 1 の模型を、エネルギーだけを座標にして混合する。 -/
noncomputable def toyLogMixing : toy.MixingSystem ℝ where
  domain := Set.Ioi 0
  convex := convex_Ioi 0
  state := fun u => (1, Real.log u)
  mem := by intros; simp [toy]
  mix := by
    intro x y a b hx hy ha hb hab
    change (0 < a * 1 + b * 1) ∧ (0 : ℝ) < 1 ∧
      (a * 1 + b * 1 = 1) ∧
      a * Real.log x + b * Real.log y ≤ Real.log (a • x + b • y)
    have h := strictConcaveOn_log_Ioi.concaveOn.2 hx hy ha.le hb.le hab
    simpa [hab] using h

/-- 熱容量が 1 の熱浴。エントロピーは `log U`、温度は `U`。 -/
noncomputable def toyReservoir : toy.Reservoir (fun x => x.2) :=
  toyLogMixing.toReservoir toy_isEntropy

theorem toyReservoir_deriv {u : ℝ} (hu : 0 < u) :
    HasDerivWithinAt (fun v => (toyReservoir.state v).2) u⁻¹ toyReservoir.domain u :=
  (Real.hasDerivAt_log hu.ne').hasDerivWithinAt

theorem toyReservoir_hasTemperature {u : ℝ} (hu : 0 < u) :
    toyReservoir.HasTemperature u u :=
  ⟨hu, Real.hasDerivAt_log hu.ne'⟩

/-- 同じ熱容量の二つの対数熱浴は、内部エネルギーが等しいときに熱平衡にある。 -/
theorem toyReservoir_equilibrium_iff {u v : ℝ} (hu : 0 < u) (hv : 0 < v) :
    toyReservoir.IsThermalEquilibrium toyReservoir u v ↔ u = v := by
  have hu' : u ∈ interior toyReservoir.domain := by
    change u ∈ interior (Set.Ioi (0 : ℝ))
    simpa using hu
  have hv' : v ∈ interior toyReservoir.domain := by
    change v ∈ interior (Set.Ioi (0 : ℝ))
    simpa using hv
  exact toyReservoir.isThermalEquilibrium_iff_temperature_eq toyReservoir hu' hv'
    (toyReservoir_hasTemperature hu) (toyReservoir_hasTemperature hv)

/-- 有限熱浴では、熱交換後の温度を使うとカルノー効率の上限が破れる例。
高温側は `4 → 8/3`、低温側は `1 → 3/2`。両段階ともエントロピーは保存される。 -/
theorem toy_final_temperature_counterexample :
    let a : ℝ × ℝ := (1, 0)
    let b : ℝ × ℝ := (1, Real.log (3 / 2))
    let x := a + toyReservoir.state 4
    let y := b + toyReservoir.state (8 / 3)
    let z := b + toyReservoir.state 1
    let w := a + toyReservoir.state (3 / 2)
    (toy.rel x y ∧ toy.rel y x) ∧ (toy.rel z w ∧ toy.rel w z) ∧
      (1 - (3 / 2) / (8 / 3) : ℝ) <
        ((4 - (8 / 3)) - ((3 / 2) - 1)) / (4 - (8 / 3)) := by
  have hlog : Real.log (3 / 2) + Real.log (8 / 3) = Real.log 4 := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]
    congr 1
    norm_num
  norm_num [toy, toyReservoir, MixingSystem.toReservoir, toyLogMixing, hlog]

/-- エントロピーが `U/T` の理想熱浴。 -/
noncomputable def toyIsothermalReservoir (T : ℝ) : toy.Reservoir (fun x => x.2) where
  domain := Set.univ
  state := fun u => (1, u / T)
  mem := by intros; simp [toy]
  concave := by
    refine ⟨convex_univ, ?_⟩
    intro x _ y _ a b _ _ _
    change a * (x / T) + b * (y / T) ≤ (a * x + b * y) / T
    ring_nf
    exact le_rfl

theorem toyIsothermalReservoir_hasTemperature {T : ℝ} (hT : 0 < T) (u : ℝ) :
    (toyIsothermalReservoir T).HasTemperature u T := by
  refine ⟨hT, ?_⟩
  simpa [toyIsothermalReservoir, Function.comp_def, div_eq_mul_inv] using
    (hasDerivAt_id u).mul_const T⁻¹

/-- 正の低温とそれより高い任意の温度に対し、模型の二段階サイクルは可逆で、
正の仕事を生みカルノー上限に達する。 -/
theorem toy_reversible_isothermal_cycle {Th Tc : ℝ} (hTc : 0 < Tc) (hTcTh : Tc < Th) :
    let hot := toyIsothermalReservoir Th
    let cold := toyIsothermalReservoir Tc
    let m₀ : ℝ × ℝ := (1, 0)
    let m₁ : ℝ × ℝ := (1, 1)
    (toy.rel (m₀ + hot.state Th) (m₁ + hot.state 0) ∧
      toy.rel (m₁ + hot.state 0) (m₀ + hot.state Th)) ∧
    (toy.rel (m₁ + cold.state 0) (m₀ + cold.state Tc) ∧
      toy.rel (m₀ + cold.state Tc) (m₁ + cold.state 0)) ∧
    0 < Th - Tc ∧ (Th - Tc) / Th = 1 - Tc / Th := by
  let hot := toyIsothermalReservoir Th
  let cold := toyIsothermalReservoir Tc
  let m₀ : ℝ × ℝ := (1, 0)
  let m₁ : ℝ × ℝ := (1, 1)
  have hTh := hTc.trans hTcTh
  have hHot : toy.rel (m₀ + hot.state Th) (m₁ + hot.state 0) ∧
      toy.rel (m₁ + hot.state 0) (m₀ + hot.state Th) := by
    norm_num [toy, hot, m₀, m₁, toyIsothermalReservoir, hTh.ne']
  have hCold : toy.rel (m₁ + cold.state 0) (m₀ + cold.state Tc) ∧
      toy.rel (m₀ + cold.state Tc) (m₁ + cold.state 0) := by
    norm_num [toy, cold, m₀, m₁, toyIsothermalReservoir, hTc.ne']
  have hQ : 0 < Th - 0 := by simpa using hTh
  have hmem₀ : m₀ ∈ toy.C := by simp [toy, m₀]
  have hmem₁ : m₁ ∈ toy.C := by simp [toy, m₁]
  have heff := (toy_isEntropy.carnot_efficiency_eq_iff_reversible hot cold hmem₀ hmem₁
    (Set.mem_univ Th) (Set.mem_univ 0) (Set.mem_univ 0) (Set.mem_univ Tc)
    (toyIsothermalReservoir_hasTemperature hTh Th) (toyIsothermalReservoir_hasTemperature hTh 0)
    (toyIsothermalReservoir_hasTemperature hTc 0) (toyIsothermalReservoir_hasTemperature hTc Tc)
    hQ hHot.1 hCold.1).mpr ⟨hHot.2, hCold.2⟩
  exact ⟨hHot, hCold, sub_pos.mpr hTcTh, by simpa only [sub_zero] using heff⟩

end LYSpace
