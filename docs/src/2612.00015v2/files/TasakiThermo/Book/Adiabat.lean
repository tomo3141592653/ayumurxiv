import TasakiThermo.Book.Differential
import Mathlib.Analysis.Calculus.ImplicitFunction.Bivariate
import Mathlib.Analysis.Calculus.ContDiff.Defs

/-!
# σ(U, V) は C¹、どの状態を通っても断熱線があり、その傾きは `−p`

`Differential.lean` で、エントロピーを `(U, V)` の関数 `σ` と見ると全微分可能で、
微分は `(1/T, p/T)` だと示した。ここでは

* 微分が連続で、`σ` は C¹（`σ_contDiffAt`）
* 二変数の陰関数定理（`∂σ/∂U = 1/T ≠ 0`）から、どの状態の近くでも `σ` の等高線は
  `U = u(V)` のグラフで、`u′ = −p`（`adiabat_exists`）。つまり `p = −(∂U/∂V)_S`

を示す。等温操作の仕事で定義した圧力 `p = −∂F/∂V` が、断熱線の傾きに一致する。
-/

namespace Tasaki
namespace Thermo
open Set Filter Topology

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] {M : Thermo V} {xr : V} {Sr : ℝ}

namespace Fluid
variable (L : M.Fluid xr Sr)

/-- `σ` の微分 `(1/T, p/T)` を、`(U, V)` の各点で。 -/
noncomputable def Dσ (w : ℝ × ℝ) : ℝ × ℝ →L[ℝ] ℝ :=
  (1 / L.temp w) • ContinuousLinearMap.fst ℝ ℝ ℝ +
    (L.p (L.temp w) w.2 / L.temp w) • ContinuousLinearMap.snd ℝ ℝ ℝ

theorem temp_continuousAt {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    ContinuousAt L.temp (L.U (T₀, v₀), v₀) := by
  have := L.temp_tendsto hT hv
  rwa [ContinuousAt, L.temp_U hT hv]

theorem Dσ_continuousAt {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    ContinuousAt L.Dσ (L.U (T₀, v₀), v₀) := by
  have ht := L.temp_continuousAt hT hv
  have t₀ := L.temp_U hT hv
  have hpos : L.temp (L.U (T₀, v₀), v₀) ≠ 0 := by rw [t₀]; exact hT.ne'
  have hpair : ContinuousAt (fun w : ℝ × ℝ => (L.temp w, w.2)) (L.U (T₀, v₀), v₀) :=
    ht.prodMk continuousAt_snd
  have hp : ContinuousAt (fun w : ℝ × ℝ => L.p (L.temp w) w.2) (L.U (T₀, v₀), v₀) := by
    have h := L.p_continuousAt (z := (T₀, v₀)) ⟨hT, hv⟩
    refine h.comp_of_eq hpair ?_
    simp [t₀]
  unfold Dσ
  exact ((continuousAt_const.div ht hpos).smul continuousAt_const).add
    ((hp.div ht hpos).smul continuousAt_const)

/-- 近くの各点は「ある温度・体積の状態」の `(U, V)` で、そこで `σ` は微分 `Dσ` をもつ。 -/
theorem near {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    ∀ᶠ w in 𝓝 (L.U (T₀, v₀), v₀), HasFDerivAt L.σ (L.Dσ w) w ∧ ContinuousAt L.Dσ w := by
  filter_upwards [L.temp_near hT hv (half_pos hT) (half_lt_self hT)] with w hw
  obtain ⟨hv₁, hTw, hU⟩ := hw
  have hT₁ : 0 < L.temp w := by linarith [hTw.1]
  have e : ((L.U (L.temp w, w.2), w.2) : ℝ × ℝ) = w := by rw [hU]
  have h₁ := L.σ_hasFDerivAt hT₁ hv₁
  have h₂ := L.Dσ_continuousAt hT₁ hv₁
  rw [e] at h₁ h₂
  exact ⟨h₁, h₂⟩

/-- `σ` は C¹。 -/
theorem σ_contDiffAt {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    ContDiffAt ℝ 1 L.σ (L.U (T₀, v₀), v₀) := by
  rw [contDiffAt_one_iff]
  exact ⟨L.Dσ, _, L.near hT hv, fun w hw => hw.2.continuousWithinAt, fun w hw => hw.1⟩

/-- 断熱線: どの状態 `(T₀, V₀)` の近くでも、`σ` の等高線は `U = u(V)` のグラフで、`u′(V₀) = −p`。
二変数の陰関数定理（`∂σ/∂U = 1/T ≠ 0`）による。 -/
theorem adiabat_exists {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    ∃ u : ℝ → ℝ, u v₀ = L.U (T₀, v₀) ∧ HasDerivAt u (-L.p T₀ v₀) v₀ ∧
      ∀ᶠ x in 𝓝 (v₀, L.U (T₀, v₀)), (L.σ (x.2, x.1) = L.S (T₀, v₀) ↔ u x.1 = x.2) := by
  set w₀ : ℝ × ℝ := (L.U (T₀, v₀), v₀)
  have t₀ : L.temp w₀ = T₀ := L.temp_U hT hv
  have σ₀ : L.σ w₀ = L.S (T₀, v₀) := L.σ_U hT hv
  -- 体積 x.1・エネルギー x.2 の近くの点
  have hsw : Tendsto Prod.swap (𝓝 (v₀, L.U (T₀, v₀))) (𝓝 w₀) :=
    continuous_swap.tendsto (v₀, L.U (T₀, v₀))
  have hnear := hsw.eventually (L.near hT hv)
  set f : ℝ → ℝ → ℝ := fun v u => L.σ (u, v)
  set g₁ : ℝ × ℝ → ℝ := fun x => L.p (L.temp (x.2, x.1)) x.1 / L.temp (x.2, x.1)
  set g₂ : ℝ × ℝ → ℝ := fun x => 1 / L.temp (x.2, x.1)
  set f₁ : ℝ → ℝ → ℝ →L[ℝ] ℝ := fun v u => g₁ (v, u) • ContinuousLinearMap.id ℝ ℝ
  set f₂ : ℝ → ℝ → ℝ →L[ℝ] ℝ := fun v u => g₂ (v, u) • ContinuousLinearMap.id ℝ ℝ
  have df₁ : ∀ᶠ x in 𝓝 (v₀, L.U (T₀, v₀)), HasFDerivAt (f · x.2) (f₁ x.1 x.2) x.1 := by
    filter_upwards [hnear] with x hx
    have h := hx.1.comp x.1 (hasFDerivAt_prodMk_right x.2 x.1)
    convert h using 1
    · rfl
    · ext; simp [f₁, g₁, Dσ, Prod.swap]
  have df₂ : ∀ᶠ x in 𝓝 (v₀, L.U (T₀, v₀)), HasFDerivAt (f x.1 ·) (f₂ x.1 x.2) x.2 := by
    filter_upwards [hnear] with x hx
    have h := hx.1.comp x.2 (hasFDerivAt_prodMk_left x.2 x.1)
    convert h using 1
    · rfl
    · ext; simp [f₂, g₂, Dσ, Prod.swap]
  have ht : ContinuousAt (fun x : ℝ × ℝ => L.temp (x.2, x.1)) (v₀, L.U (T₀, v₀)) :=
    (L.temp_continuousAt hT hv).comp_of_eq continuous_swap.continuousAt rfl
  have hpos : L.temp (w₀.2, w₀.1).swap ≠ 0 := by simp [t₀, w₀, hT.ne']
  have hpos' : L.temp ((v₀, L.U (T₀, v₀)).2, (v₀, L.U (T₀, v₀)).1) ≠ 0 := by
    simpa [w₀] using hpos
  have hp : ContinuousAt (fun x : ℝ × ℝ => L.p (L.temp (x.2, x.1)) x.1) (v₀, L.U (T₀, v₀)) := by
    have h := L.p_continuousAt (z := (T₀, v₀)) ⟨hT, hv⟩
    refine h.comp_of_eq (ht.prodMk continuousAt_fst) ?_
    simp [t₀, w₀] at *
  have cf₁ : ContinuousAt (Function.uncurry f₁) (v₀, L.U (T₀, v₀)) :=
    (hp.div ht hpos').smul continuousAt_const
  have cf₂ : ContinuousAt (Function.uncurry f₂) (v₀, L.U (T₀, v₀)) :=
    (continuousAt_const.div ht hpos').smul continuousAt_const
  have hc : g₂ (v₀, L.U (T₀, v₀)) ≠ 0 := by
    simp only [g₂]; exact one_div_ne_zero hpos'
  have if₂ : (f₂ (v₀, L.U (T₀, v₀)).1 (v₀, L.U (T₀, v₀)).2).IsInvertible :=
    ⟨ContinuousLinearEquiv.unitsEquivAut ℝ (Units.mk0 _ hc), by ext; simp [f₂]⟩
  set ψ := implicitFunctionOfBivariate df₁ df₂ cf₁ cf₂ if₂
  have hiff := eventually_apply_eq_iff_implicitFunctionOfBivariate df₁ df₂ cf₁ cf₂ if₂
  have hψ₀ : ψ v₀ = L.U (T₀, v₀) := (hiff.self_of_nhds).1 rfl
  have hval := eventually_apply_implicitFunctionOfBivariate df₁ df₂ cf₁ cf₂ if₂
  have hd := (hasStrictFDerivAt_implicitFunctionOfBivariate df₁ df₂ cf₁ cf₂ if₂).hasFDerivAt
  set a := (-(f₂ v₀ (L.U (T₀, v₀))).inverse ∘L f₁ v₀ (L.U (T₀, v₀))) 1
  have hda : HasDerivAt ψ a v₀ := hd.hasDerivAt
  -- σ(ψ v, v) は一定なので、連鎖律で a/T₀ + p/T₀ = 0
  have hσ : HasFDerivAt L.σ (L.Dσ w₀) w₀ := (L.near hT hv).self_of_nhds.1
  have hcurve : HasDerivAt (fun v => (ψ v, v)) (a, 1) v₀ := hda.prodMk (hasDerivAt_id v₀)
  have hcomp : HasDerivAt (fun v => L.σ (ψ v, v)) (L.Dσ w₀ (a, 1)) v₀ := by
    have e : w₀ = ((ψ v₀, v₀) : ℝ × ℝ) := by rw [hψ₀]
    exact hσ.comp_hasDerivAt_of_eq v₀ hcurve e
  have hconst : HasDerivAt (fun v => L.σ (ψ v, v)) 0 v₀ := by
    refine (hasDerivAt_const v₀ (L.σ w₀)).congr_of_eventuallyEq ?_
    filter_upwards [hval] with v hv'
    exact hv'
  have h0 := hcomp.unique hconst
  simp only [Dσ, t₀] at h0
  simp [w₀] at h0
  have ha : a = -L.p T₀ v₀ := by
    have : a + L.p T₀ v₀ = 0 := by
      have := congrArg (· * T₀) h0
      field_simp at this
      linarith
    linarith
  refine ⟨ψ, hψ₀, ha ▸ hda, ?_⟩
  filter_upwards [hiff] with x hx
  rw [← σ₀]; exact hx

end Fluid
end Thermo
end Tasaki
