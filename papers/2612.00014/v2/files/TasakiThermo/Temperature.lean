import TasakiThermo.Carnot
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.LocalExtr.Basic

/-!
# 温度と熱平衡

固定仕事座標のエネルギー切片では、正のエントロピー微分の逆数を温度とする。
内部点で微分可能な二つの系について、全エネルギーを固定したエントロピー最大化と
温度の一致が同値であることを示す。
-/

open Filter Set Topology

namespace LYSpace.Reservoir

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {L : LYSpace V} {S : V → ℝ}

/-- エネルギー `u` における正の絶対温度。 -/
def HasTemperature (R : L.Reservoir S) (u T : ℝ) : Prop :=
  0 < T ∧ HasDerivAt (S ∘ R.state) T⁻¹ u

/-- 凹なエントロピーが微分可能で、より大きなエネルギーまで厳密に増加するなら、
正の温度が一意に存在する。 -/
theorem existsUnique_temperature (R : L.Reservoir S) {u v : ℝ}
    (hu : u ∈ R.domain) (hv : v ∈ R.domain) (huv : u < v)
    (hmono : StrictMonoOn (S ∘ R.state) R.domain)
    (hd : DifferentiableAt ℝ (S ∘ R.state) u) :
    ∃! T, R.HasTemperature u T := by
  have hslope : 0 < slope (S ∘ R.state) u v := by
    rw [slope_def_field]
    exact div_pos (sub_pos.mpr (hmono hu hv huv)) (sub_pos.mpr huv)
  have hdpos := hslope.trans_le (R.concave.slope_le_deriv hu hv huv hd)
  refine ⟨(deriv (S ∘ R.state) u)⁻¹, ⟨inv_pos.mpr hdpos, ?_⟩, ?_⟩
  · simpa only [inv_inv] using hd.hasDerivAt
  · intro T hT
    rw [hT.2.deriv, inv_inv]

/-- 全エネルギーを保つ任意の再配分に対し、現在の総エントロピーが最大である。 -/
def IsThermalEquilibrium (R₁ R₂ : L.Reservoir S) (u v : ℝ) : Prop :=
  ∀ x ∈ R₁.domain, ∀ y ∈ R₂.domain, x + y = u + v →
    S (R₁.state x) + S (R₂.state y) ≤ S (R₁.state u) + S (R₂.state v)

/-- 物質量を固定した熱接触では、熱平衡はエネルギーの再配分で
新しい状態へ一方向に進めないことに等しい。 -/
theorem isThermalEquilibrium_iff_no_strict_transfer (R₁ R₂ : L.Reservoir S)
    (hS : L.IsEntropy S) {u v : ℝ} (hu : u ∈ R₁.domain) (hv : v ∈ R₂.domain)
    (hsize₁ : ∀ x ∈ R₁.domain, L.size (R₁.state x) = L.size (R₁.state u))
    (hsize₂ : ∀ y ∈ R₂.domain, L.size (R₂.state y) = L.size (R₂.state v)) :
    R₁.IsThermalEquilibrium R₂ u v ↔
      ∀ x ∈ R₁.domain, ∀ y ∈ R₂.domain, x + y = u + v →
        L.rel (R₁.state u + R₂.state v) (R₁.state x + R₂.state y) →
        L.rel (R₁.state x + R₂.state y) (R₁.state u + R₂.state v) := by
  have hu' := R₁.mem hu
  have hv' := R₂.mem hv
  have initial := L.C_add hu' hv'
  have hInitial := hS.add _ hu' _ hv'
  constructor
  · intro heq x hx y hy henergy hforward
    have hx' := R₁.mem hx
    have hy' := R₂.mem hy
    apply (hS.rel_iff _ (L.C_add hx' hy') _ initial).mpr
    refine ⟨(L.rel_size hforward).symm, ?_⟩
    rw [hS.add _ hx' _ hy', hInitial]
    exact heq x hx y hy henergy
  · intro heq x hx y hy henergy
    have hx' := R₁.mem hx
    have hy' := R₂.mem hy
    have final := L.C_add hx' hy'
    have hFinal := hS.add _ hx' _ hy'
    by_contra! hlt
    have hforward := (hS.rel_iff _ initial _ final).mpr ⟨by
      rw [map_add, map_add, hsize₁ x hx, hsize₂ y hy], by
      rw [hInitial, hFinal]
      exact hlt.le⟩
    have hreverse := ((hS.rel_iff _ final _ initial).mp (heq x hx y hy henergy hforward)).2
    rw [hInitial, hFinal] at hreverse
    exact hlt.not_ge hreverse

/-- エネルギー領域の内部にある二系は、温度が等しいとき、かつそのときに限り熱平衡にある。 -/
theorem isThermalEquilibrium_iff_temperature_eq (R₁ R₂ : L.Reservoir S) {u v T₁ T₂ : ℝ}
    (hu : u ∈ interior R₁.domain) (hv : v ∈ interior R₂.domain)
    (hT₁ : R₁.HasTemperature u T₁) (hT₂ : R₂.HasTemperature v T₂) :
    R₁.IsThermalEquilibrium R₂ u v ↔ T₁ = T₂ := by
  constructor
  · intro heq
    have hshift : HasDerivAt (fun x : ℝ => u + v - x) (-1) u :=
      (hasDerivAt_id u).const_sub _
    have hshift_u : u + v - u = v := by ring
    have hshift_mem : ∀ᶠ x in 𝓝 u, u + v - x ∈ R₂.domain := by
      apply hshift.continuousAt.preimage_mem_nhds
      rw [hshift_u]
      exact mem_interior_iff_mem_nhds.mp hv
    have hmax : IsLocalMax (fun x => S (R₁.state x) + S (R₂.state (u + v - x))) u := by
      filter_upwards [mem_interior_iff_mem_nhds.mp hu, hshift_mem] with x hx hy
      rw [hshift_u]
      exact heq x hx (u + v - x) hy (by ring)
    have hd₂ := hT₂.2.comp_of_eq u hshift hshift_u.symm
    have hd : HasDerivAt (fun x => S (R₁.state x) + S (R₂.state (u + v - x)))
        (T₁⁻¹ - T₂⁻¹) u := by
      simpa [Function.comp_def, Pi.add_def, sub_eq_add_neg] using hT₁.2.add hd₂
    have hinv := sub_eq_zero.mp (hmax.hasDerivAt_eq_zero hd)
    simpa only [inv_inv] using congrArg (fun t : ℝ => t⁻¹) hinv
  · rintro rfl x hx y hy henergy
    have h₁ := R₁.entropy_change_le (interior_subset hu) hx hT₁.2.hasDerivWithinAt
    have h₂ := R₂.entropy_change_le (interior_subset hv) hy hT₂.2.hasDerivWithinAt
    have hsum : (x - u) / T₁ + (y - v) / T₁ = 0 := by
      rw [← add_div, show x - u + (y - v) = 0 by linarith, zero_div]
    linarith only [h₁, h₂, hsum]

end LYSpace.Reservoir
