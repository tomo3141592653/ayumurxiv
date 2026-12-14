import TasakiThermo.Book.Callen

/-!
# 熱力学の基本関係 `dS = (dU + p dV)/T` を `(U, V)` の全微分として

`S` は `(T, V)` の関数としては微分可能性が出ないが、`(U, V)` の関数として見ると全微分可能で、
微分は `(1/T, p/T)` になる。2本目（ayumuRxiv:2612.00011）の `hasFDerivAt_constructed_entropy` は
「近くの線分に沿った可逆な経路」を仮定してこれを出したが、ここでは本の要請だけから出す。

証明の芯は等温の変分原理 `F(T, V) ≤ U(t, V) − T S(t, V)`（`F_le`、Kelvin の原理の二つの等温サイクル）を、
始点の温度 `T₀` と終点の温度 `T₁` で一回ずつ使うこと:

* `T₀ ΔS ≤ ΔU + p₀ ΔV − r₀`
* `T₁ ΔS ≥ ΔU + p₀ ΔV − r₁`

剰余 `r₀, r₁` は `F` の強微分（`F_hasStrictFDerivAt`）で `o(ΔV)`、`T₁ → T₀` は `U` の連続性と狭義単調性から。
-/

namespace Tasaki
namespace Thermo
open Set Filter Topology

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] {M : Thermo V} {xr : V} {Sr : ℝ}

namespace Fluid
variable (L : M.Fluid xr Sr)

/-- 等温の変分原理: 体積を止めて、温度 `T` の自由エネルギーは `U(t) − T S(t)` の最小値。 -/
theorem F_le {T t v : ℝ} (hT : 0 < T) (ht : 0 < t) (hv : 0 < v) :
    L.F (T, v) ≤ L.U (t, v) - T * L.S (t, v) := by
  have e := L.U_eq (T, v)
  simp only at e
  rcases lt_trichotomy T t with h | rfl | h
  · have := (L.bounds hT h hv).1; linarith
  · linarith
  · have := (L.bounds ht h hv).2.1; linarith

/-- 体積 `w.2` でエネルギーが `w.1` になる温度。 -/
noncomputable def temp (w : ℝ × ℝ) : ℝ :=
  Function.invFunOn (fun t => L.U (t, w.2)) (Ioi 0) w.1

theorem temp_U {t v : ℝ} (ht : 0 < t) (hv : 0 < v) : L.temp (L.U (t, v), v) = t :=
  (L.U_strictMonoOn hv).injOn.leftInvOn_invFunOn ht

/-- `(U, V)` の近くでは温度が決まり、`T₀` の近くにある。 -/
theorem temp_near {T₀ v₀ ε : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) (hε : 0 < ε) (hεT : ε < T₀) :
    ∀ᶠ w in 𝓝 (L.U (T₀, v₀), v₀), 0 < w.2 ∧ L.temp w ∈ Ioo (T₀ - ε) (T₀ + ε) ∧
      L.U (L.temp w, w.2) = w.1 := by
  have h₁ : 0 < T₀ - ε := by linarith
  have h₂ : 0 < T₀ + ε := by linarith
  have a₁ : L.U (T₀ - ε, v₀) < L.U (T₀, v₀) := L.U_strictMonoOn hv h₁ hT (sub_lt_self T₀ hε)
  have a₂ : L.U (T₀, v₀) < L.U (T₀ + ε, v₀) :=
    L.U_strictMonoOn hv hT h₂ (lt_add_of_pos_right T₀ hε)
  have c : ∀ T, 0 < T → ContinuousAt (fun w : ℝ × ℝ => L.U (T, w.2)) (L.U (T₀, v₀), v₀) := by
    intro T hT'
    have : ContinuousAt (fun w : ℝ × ℝ => (T, w.2)) (L.U (T₀, v₀), v₀) := by fun_prop
    exact (L.U_continuousAt (z := (T, v₀)) ⟨hT', hv⟩).comp_of_eq this rfl
  have e₁ := (continuousAt_fst.sub (c _ h₁)).eventually (lt_mem_nhds (sub_pos.2 a₁))
  have e₂ := ((c _ h₂).sub continuousAt_fst).eventually (lt_mem_nhds (sub_pos.2 a₂))
  have e₃ := (continuousAt_snd (p := (L.U (T₀, v₀), v₀))).eventually (lt_mem_nhds (a := 0) (b := v₀) hv)
  filter_upwards [e₁, e₂, e₃] with w w₁ w₂ w₃
  have w₁' : L.U (T₀ - ε, w.2) < w.1 := sub_pos.1 w₁
  have w₂' : w.1 < L.U (T₀ + ε, w.2) := sub_pos.1 w₂
  have cont : ContinuousOn (fun t => L.U (t, w.2)) (Icc (T₀ - ε) (T₀ + ε)) :=
    (L.U_continuousOn w₃).mono fun x hx => lt_of_lt_of_le h₁ hx.1
  obtain ⟨t, ht, hUt⟩ := intermediate_value_Ioo (by linarith) cont ⟨w₁', w₂'⟩
  have ht0 : 0 < t := h₁.trans ht.1
  have ex : ∃ a ∈ Ioi (0 : ℝ), (fun t => L.U (t, w.2)) a = w.1 := ⟨t, ht0, hUt⟩
  have hU : L.U (L.temp w, w.2) = w.1 := Function.invFunOn_eq ex
  have hm : L.temp w ∈ Ioi (0 : ℝ) := Function.invFunOn_mem ex
  have he : L.temp w = t := (L.U_strictMonoOn w₃).injOn hm ht0 (hU.trans hUt.symm)
  exact ⟨w₃, he ▸ ht, hU⟩

theorem temp_tendsto {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    Tendsto L.temp (𝓝 (L.U (T₀, v₀), v₀)) (𝓝 T₀) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  have hm : 0 < min ε (T₀ / 2) := lt_min hε (by linarith)
  filter_upwards [L.temp_near hT hv hm (lt_of_le_of_lt (min_le_right _ _) (by linarith))]
    with w hw'
  have hw := hw'.2.1
  rw [Real.dist_eq, abs_lt]
  have := min_le_left ε (T₀ / 2)
  constructor <;> linarith [hw.1, hw.2]

/-- 体積とエネルギーの関数としてのエントロピー。 -/
noncomputable def σ (w : ℝ × ℝ) : ℝ := L.S (L.temp w, w.2)

theorem σ_U {t v : ℝ} (ht : 0 < t) (hv : 0 < v) : L.σ (L.U (t, v), v) = L.S (t, v) := by
  simp only [σ, L.temp_U ht hv]

/-- 熱力学の基本関係: エントロピーを `(U, V)` の関数と見ると全微分可能で、
`dS = (dU + p dV)/T`。2本目（2612.00011）で仮定として置いた `hasFDerivAt_constructed_entropy` の結論を、
本の要請（Kelvin、要請4.1、U と p の連続性）から導く。 -/
theorem σ_hasFDerivAt {T₀ v₀ : ℝ} (hT : 0 < T₀) (hv : 0 < v₀) :
    HasFDerivAt L.σ ((1 / T₀) • ContinuousLinearMap.fst ℝ ℝ ℝ +
      (L.p T₀ v₀ / T₀) • ContinuousLinearMap.snd ℝ ℝ ℝ) (L.U (T₀, v₀), v₀) := by
  set p₀ := L.p T₀ v₀
  set w₀ : ℝ × ℝ := (L.U (T₀, v₀), v₀)
  rw [hasFDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro c hc
  have hz : ((T₀, v₀) : ℝ × ℝ) ∈ quad := ⟨hT, hv⟩
  have hP : 0 < 1 + |p₀| := by positivity
  -- 自由エネルギーの強微分
  have hs := Asymptotics.isLittleO_iff.1 (hasStrictFDerivAt_iff_isLittleO.1
    (L.F_hasStrictFDerivAt hz)) (c := c * T₀ / 4) (by positivity)
  have tT := L.temp_tendsto hT hv
  have t₀ : L.temp w₀ = T₀ := L.temp_U hT hv
  have k₀ : Tendsto (fun w : ℝ × ℝ => (((T₀, w.2) : ℝ × ℝ), ((T₀, v₀) : ℝ × ℝ))) (𝓝 w₀)
      (𝓝 (((T₀, v₀) : ℝ × ℝ), ((T₀, v₀) : ℝ × ℝ))) := by
    have : Continuous (fun w : ℝ × ℝ => (((T₀, w.2) : ℝ × ℝ), ((T₀, v₀) : ℝ × ℝ))) := by fun_prop
    simpa [w₀] using this.tendsto w₀
  have k₁ : Tendsto (fun w : ℝ × ℝ => (((L.temp w, w.2) : ℝ × ℝ), ((L.temp w, v₀) : ℝ × ℝ)))
      (𝓝 w₀) (𝓝 (((T₀, v₀) : ℝ × ℝ), ((T₀, v₀) : ℝ × ℝ))) := by
    have hsnd : Tendsto (fun w : ℝ × ℝ => w.2) (𝓝 w₀) (𝓝 v₀) := continuousAt_snd
    exact ((tT.prodMk_nhds hsnd).prodMk_nhds (tT.prodMk_nhds tendsto_const_nhds))
  have hinv : Tendsto (fun w => 1 / L.temp w) (𝓝 w₀) (𝓝 (1 / T₀)) :=
    tendsto_const_nhds.div tT hT.ne'
  have e_inv := (Metric.tendsto_nhds.1 hinv) (c / (2 * (1 + |p₀|))) (by positivity)
  filter_upwards [k₀.eventually hs, k₁.eventually hs, e_inv,
    L.temp_near hT hv (half_pos hT) (half_lt_self hT)] with w h₀ h₁ hi hnear
  obtain ⟨hv₁, hTw, hU⟩ := hnear
  -- 記号
  set T₁ := L.temp w
  set v₁ := w.2
  have hT₁ : 0 < T₁ := by linarith [hTw.1]
  have hT₁' : T₀ / 2 < T₁ := by linarith [hTw.1]
  set N := ‖w - w₀‖
  have hΔv : |v₁ - v₀| ≤ N := by
    have : (w - w₀).2 = v₁ - v₀ := rfl
    rw [← this, ← Real.norm_eq_abs]; exact norm_snd_le _
  have hΔu : |w.1 - L.U (T₀, v₀)| ≤ N := by
    have : (w - w₀).1 = w.1 - L.U (T₀, v₀) := rfl
    rw [← this, ← Real.norm_eq_abs]; exact norm_fst_le _
  -- 自由エネルギーの剰余
  simp only [L.F_fderiv_apply, Prod.fst_sub, Prod.snd_sub, sub_self, mul_zero, zero_sub,
    Real.norm_eq_abs] at h₀ h₁
  have n₀ : ‖((T₀, v₁) : ℝ × ℝ) - (T₀, v₀)‖ = |v₁ - v₀| := by
    simp [Prod.norm_def]
  have n₁ : ‖((T₁, v₁) : ℝ × ℝ) - (T₁, v₀)‖ = |v₁ - v₀| := by
    simp [Prod.norm_def]
  rw [n₀] at h₀
  rw [n₁] at h₁
  set r₀ := L.F (T₀, v₁) - L.F (T₀, v₀) + p₀ * (v₁ - v₀)
  set r₁ := L.F (T₁, v₁) - L.F (T₁, v₀) + p₀ * (v₁ - v₀)
  have hN : 0 ≤ N := norm_nonneg _
  have cv : c * T₀ / 4 * |v₁ - v₀| ≤ c * T₀ / 4 * N :=
    mul_le_mul_of_nonneg_left hΔv (by positivity)
  have br₀ : |r₀| ≤ c * T₀ / 4 * N := by
    have : r₀ = L.F (T₀, v₁) - L.F (T₀, v₀) - -(L.p T₀ v₀ * (v₁ - v₀)) := by
      simp only [r₀, p₀]; ring
    rw [this]; exact h₀.trans cv
  have br₁ : |r₁| ≤ c * T₀ / 4 * N := by
    have : r₁ = L.F (T₁, v₁) - L.F (T₁, v₀) - -(L.p T₀ v₀ * (v₁ - v₀)) := by
      simp only [r₁, p₀]; ring
    rw [this]; exact h₁.trans cv
  -- 変分原理を二回
  have A := L.F_le hT hT₁ hv₁
  have B := L.F_le hT₁ hT hv
  have E₀ := L.U_eq (T₀, v₀)
  have E₁ := L.U_eq (T₁, v₁)
  simp only at E₀ E₁
  set ΔS := L.S (T₁, v₁) - L.S (T₀, v₀)
  set X := (w.1 - L.U (T₀, v₀)) + p₀ * (v₁ - v₀)
  have hA : T₀ * ΔS ≤ X - r₀ := by simp only [ΔS, X, r₀]; linarith
  have hB : X - r₁ ≤ T₁ * ΔS := by simp only [ΔS, X, r₁]; linarith
  have hX : |X| ≤ (1 + |p₀|) * N := by
    calc |X| ≤ |w.1 - L.U (T₀, v₀)| + |p₀ * (v₁ - v₀)| := abs_add_le _ _
      _ = |w.1 - L.U (T₀, v₀)| + |p₀| * |v₁ - v₀| := by rw [abs_mul]
      _ ≤ N + |p₀| * N := add_le_add hΔu (mul_le_mul_of_nonneg_left hΔv (abs_nonneg _))
      _ = (1 + |p₀|) * N := by ring
  have q₁ : ΔS - X / T₀ ≤ c * N / 4 := by
    have e : ΔS - X / T₀ = (T₀ * ΔS - X) / T₀ := by field_simp
    rw [e, div_le_iff₀ hT]
    have := le_abs_self (-r₀); rw [abs_neg] at this
    nlinarith
  have a₁ : -(c * N / 2) ≤ ΔS - X / T₁ := by
    have e : ΔS - X / T₁ = (T₁ * ΔS - X) / T₁ := by field_simp
    rw [e, le_div_iff₀ hT₁]
    have := le_abs_self r₁
    have : c * N * T₀ ≤ c * N * (2 * T₁) := mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    nlinarith
  have a₂ : -(c * N / 2) ≤ X * (1 / T₁ - 1 / T₀) := by
    have hi' : |1 / T₁ - 1 / T₀| ≤ c / (2 * (1 + |p₀|)) := by
      rw [← Real.dist_eq]; exact hi.le
    have : |X * (1 / T₁ - 1 / T₀)| ≤ c * N / 2 := by
      rw [abs_mul]
      calc |X| * |1 / T₁ - 1 / T₀| ≤ ((1 + |p₀|) * N) * (c / (2 * (1 + |p₀|))) :=
            mul_le_mul hX hi' (abs_nonneg _) (by positivity)
        _ = c * N / 2 := by field_simp
    linarith [neg_abs_le (X * (1 / T₁ - 1 / T₀))]
  have eσ : L.σ w = L.S (T₁, v₁) := rfl
  have eσ₀ : L.σ w₀ = L.S (T₀, v₀) := by simp only [σ, t₀, w₀]
  have eD : ((1 / T₀) • ContinuousLinearMap.fst ℝ ℝ ℝ +
      (p₀ / T₀) • ContinuousLinearMap.snd ℝ ℝ ℝ) (w - w₀) = X / T₀ := by
    simp [X, w₀, v₁]
    field_simp
  rw [eσ, eσ₀, eD, Real.norm_eq_abs, abs_le]
  have : ΔS - X / T₀ = (ΔS - X / T₁) + X * (1 / T₁ - 1 / T₀) := by field_simp; ring
  constructor
  · rw [this]; linarith
  · nlinarith


end Fluid
end Thermo
end Tasaki
