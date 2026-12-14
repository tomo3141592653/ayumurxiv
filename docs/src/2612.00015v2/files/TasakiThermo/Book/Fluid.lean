import TasakiThermo.Book.TempDeriv
import Mathlib.Analysis.Calculus.FDeriv.Partial
import Mathlib.Analysis.Calculus.MeanValue
import TasakiThermo.Book.ClausiusSum

/-!
# 一成分の流体: 自由エネルギーは (T, V) について C¹

物質量を固定した一成分の流体の平衡状態を、体積 `v > 0` で `g v` と名づける。
本の要請のうち、ここで使うのは次の二つだけ。

* 4-3節: エネルギー `U(T;V)` は `T, V` について連続
* 3-7節 (3.31): 圧力 `p(T;V) = −∂F/∂V` が存在し、`T, V` について連続（脚注18「F が V で微分可能という要請」）

これと `Fr_hasDerivAt_of_En`（(7.2) `∂F/∂T = −S`）から、

* `F` は `(T, V)` について連続、`S = (U − F)/T` も連続
* `F` は `(T, V)` で強い意味で微分可能で、微分は `(−S, −p)`

が出る。エントロピーの微分可能性はどこでも仮定しない。
-/

namespace Tasaki

namespace Thermo

open Set Filter Topology

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] (M : Thermo V) {xr : V} {Sr : ℝ}

/-- 温度と体積の正の象限。 -/
def quad : Set (ℝ × ℝ) := Ioi 0 ×ˢ Ioi 0

theorem isOpen_quad : IsOpen quad := isOpen_Ioi.prod isOpen_Ioi

/-- 物質量を固定した一成分の流体（3-7節, 4-3節）。 -/
structure Fluid (M : Thermo V) (xr : V) (Sr : ℝ) where
  /-- 体積 `v` の平衡状態 -/
  g : ℝ → V
  conn : ∀ v, 0 < v → M.S.conn (g v) xr
  /-- 圧力 -/
  p : ℝ → ℝ → ℝ
  /-- 4-3節: エネルギーは `T, V` について連続 -/
  U_cont : ContinuousOn (fun z : ℝ × ℝ => M.En xr z.1 (g z.2)) quad
  /-- 3-7節: 圧力は `T, V` について連続 -/
  p_cont : ContinuousOn (fun z : ℝ × ℝ => p z.1 z.2) quad
  /-- (3.31): `p = −∂F/∂V` -/
  hp : ∀ T v, 0 < T → 0 < v → HasDerivAt (fun v => M.Fr xr Sr T (g v)) (-p T v) v

namespace Fluid

variable {M} (L : M.Fluid xr Sr)

/-- `(T, V)` の関数としての自由エネルギー・エントロピー・エネルギー。 -/
noncomputable def F (z : ℝ × ℝ) : ℝ := M.Fr xr Sr z.1 (L.g z.2)
noncomputable def S (z : ℝ × ℝ) : ℝ := M.ent xr Sr z.1 (L.g z.2)
noncomputable def U (z : ℝ × ℝ) : ℝ := M.En xr z.1 (L.g z.2)

theorem U_continuousAt {z : ℝ × ℝ} (hz : z ∈ quad) : ContinuousAt L.U z :=
  L.U_cont.continuousAt (isOpen_quad.mem_nhds hz)

theorem p_continuousAt {z : ℝ × ℝ} (hz : z ∈ quad) :
    ContinuousAt (fun z : ℝ × ℝ => L.p z.1 z.2) z :=
  L.p_cont.continuousAt (isOpen_quad.mem_nhds hz)

/-- 体積を固定したとき、`U` は `T` について連続。 -/
theorem U_continuousAt_T {T v : ℝ} (hT : 0 < T) (hv : 0 < v) :
    ContinuousAt (fun T => M.En xr T (L.g v)) T := by
  have h : ContinuousAt (fun T' : ℝ => L.U (T', v)) T :=
    (L.U_continuousAt (z := (T, v)) ⟨hT, hv⟩).comp (f := fun T' : ℝ => (T', v)) (by fun_prop)
  exact h

/-- (7.2) を流体の座標で: `∂F/∂T = −S`。 -/
theorem hasDerivAt_T {T v : ℝ} (hT : 0 < T) (hv : 0 < v) :
    HasDerivAt (fun T => M.Fr xr Sr T (L.g v)) (-M.ent xr Sr T (L.g v)) T :=
  M.Fr_hasDerivAt_of_En (L.conn v hv) hT (L.U_continuousAt_T hT hv)

/-- `F` は `(T, V)` について連続。体積方向は圧力の有界性と平均値の定理、温度方向は (7.2)。 -/
theorem F_continuousAt {u : ℝ × ℝ} (hu : u ∈ quad) : ContinuousAt L.F u := by
  have hT₀ : 0 < u.1 := hu.1
  have hv₀ : 0 < u.2 := hu.2
  set P := |L.p u.1 u.2| + 1 with hP
  have hPpos : 0 < P := by positivity
  -- 圧力は u の近くで有界
  obtain ⟨δ₁, hδ₁, hb⟩ := Metric.continuousAt_iff.1 (L.p_continuousAt (z := u) hu) 1 one_pos
  -- 温度方向の連続性
  have hT := (L.hasDerivAt_T hT₀ hv₀).continuousAt
  rw [Metric.continuousAt_iff]
  intro ε hε
  obtain ⟨δ₂, hδ₂, hc⟩ := Metric.continuousAt_iff.1 hT (ε / 2) (half_pos hε)
  set d := min (min δ₁ (u.2 / 2)) (min (u.1 / 2) δ₂) with hd
  have hd₁ : d ≤ δ₁ := (min_le_left _ _).trans (min_le_left _ _)
  have hdv : d ≤ u.2 / 2 := (min_le_left _ _).trans (min_le_right _ _)
  have hdT : d ≤ u.1 / 2 := (min_le_right _ _).trans (min_le_left _ _)
  have hd₂ : d ≤ δ₂ := (min_le_right _ _).trans (min_le_right _ _)
  have hdpos : 0 < d := lt_min (lt_min hδ₁ (by linarith)) (lt_min (by linarith) hδ₂)
  refine ⟨min d (ε / (2 * P)), lt_min hdpos (by positivity), fun {z} hz => ?_⟩
  have hz' : dist z u < d := lt_of_lt_of_le hz (min_le_left _ _)
  have hzε : dist z u < ε / (2 * P) := lt_of_lt_of_le hz (min_le_right _ _)
  rw [Prod.dist_eq] at hz' hzε
  have h1 : dist z.1 u.1 < d := lt_of_le_of_lt (le_max_left _ _) hz'
  have h2 : dist z.2 u.2 < d := lt_of_le_of_lt (le_max_right _ _) hz'
  have h2ε : dist z.2 u.2 < ε / (2 * P) := lt_of_le_of_lt (le_max_right _ _) hzε
  rw [Real.dist_eq] at h1 h2 h2ε
  have hTz : 0 < z.1 := by linarith [(abs_lt.1 h1).1]
  -- 体積方向: |F(T,v) − F(T,v₀)| ≤ P |v − v₀|
  have hvol : |M.Fr xr Sr z.1 (L.g z.2) - M.Fr xr Sr z.1 (L.g u.2)| ≤ P * |z.2 - u.2| := by
    set s := Ioo (u.2 - d) (u.2 + d)
    have hs : Convex ℝ s := convex_Ioo _ _
    have hpos : ∀ w ∈ s, 0 < w := fun w hw => by linarith [hw.1]
    have hder : ∀ w ∈ s, HasDerivWithinAt (fun v => M.Fr xr Sr z.1 (L.g v)) (-L.p z.1 w) s w :=
      fun w hw => (L.hp z.1 w hTz (hpos w hw)).hasDerivWithinAt
    have hbd : ∀ w ∈ s, ‖-L.p z.1 w‖ ≤ P := by
      intro w hw
      have hw' : dist (z.1, w) u < δ₁ := by
        rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
        refine max_lt (by linarith [abs_lt.1 h1]) ?_
        rw [abs_lt]; constructor <;> linarith [hw.1, hw.2]
      have := hb hw'
      rw [Real.dist_eq] at this
      rw [Real.norm_eq_abs, abs_neg]
      have := abs_sub_abs_le_abs_sub (L.p z.1 w) (L.p u.1 u.2)
      simp only at *
      linarith
    have hzs : z.2 ∈ s := ⟨by linarith [(abs_lt.1 h2).1], by linarith [(abs_lt.1 h2).2]⟩
    have hus : u.2 ∈ s := ⟨by linarith, by linarith⟩
    have := hs.norm_image_sub_le_of_norm_hasDerivWithin_le hder hbd hus hzs
    simpa [Real.norm_eq_abs] using this
  -- 温度方向
  have htemp : |M.Fr xr Sr z.1 (L.g u.2) - M.Fr xr Sr u.1 (L.g u.2)| < ε / 2 := by
    have := hc (show dist z.1 u.1 < δ₂ by rw [Real.dist_eq]; linarith)
    rwa [Real.dist_eq] at this
  rw [Real.dist_eq]
  unfold F
  have hPv : P * |z.2 - u.2| ≤ ε / 2 := by
    have := mul_lt_mul_of_pos_left h2ε hPpos
    rw [show P * (ε / (2 * P)) = ε / 2 by field_simp] at this
    linarith [abs_nonneg (z.2 - u.2)]
  calc |M.Fr xr Sr z.1 (L.g z.2) - M.Fr xr Sr u.1 (L.g u.2)|
      ≤ |M.Fr xr Sr z.1 (L.g z.2) - M.Fr xr Sr z.1 (L.g u.2)|
        + |M.Fr xr Sr z.1 (L.g u.2) - M.Fr xr Sr u.1 (L.g u.2)| := abs_sub_le _ _ _
    _ < ε := by linarith

/-- `S = (U − F)/T` は `(T, V)` について連続。 -/
theorem S_continuousAt {u : ℝ × ℝ} (hu : u ∈ quad) : ContinuousAt L.S u := by
  have hT₀ : 0 < u.1 := hu.1
  have h : ContinuousAt (fun z : ℝ × ℝ => (L.U z - L.F z) / z.1) u :=
    ((L.U_continuousAt hu).sub (L.F_continuousAt hu)).div continuous_fst.continuousAt hT₀.ne'
  have hev : (fun z : ℝ × ℝ => (L.U z - L.F z) / z.1) =ᶠ[𝓝 u] L.S := by
    filter_upwards [continuous_fst.continuousAt.eventually (lt_mem_nhds hT₀)] with z hz
    simp only [U, F, Fr, S]
    field_simp
    ring
  exact h.congr hev

theorem toSpanSingleton_eq (c : ℝ) :
    ContinuousLinearMap.toSpanSingleton ℝ c = c • ContinuousLinearMap.id ℝ ℝ := by
  ext; simp

/-- 自由エネルギーは `(T, V)` について強い意味で微分可能で、微分は `(−S, −p)`。
`dF = −S dT − p dV`。エントロピーの微分可能性は仮定しない。 -/
theorem F_hasStrictFDerivAt {u : ℝ × ℝ} (hu : u ∈ quad) :
    HasStrictFDerivAt L.F (((-L.S u) • ContinuousLinearMap.id ℝ ℝ).coprod
      ((-L.p u.1 u.2) • ContinuousLinearMap.id ℝ ℝ)) u := by
  have hn : ∀ᶠ z in 𝓝 u, z ∈ quad := isOpen_quad.mem_nhds hu
  refine hasStrictFDerivAt_uncurry_coprod (f := fun T v => M.Fr xr Sr T (L.g v))
    (f₁ := fun T v => (-L.S (T, v)) • ContinuousLinearMap.id ℝ ℝ)
    (f₂ := fun T v => (-L.p T v) • ContinuousLinearMap.id ℝ ℝ) ?_ ?_ ?_ ?_
  · filter_upwards [hn] with z hz
    have := (L.hasDerivAt_T hz.1 hz.2).hasFDerivAt
    rw [toSpanSingleton_eq] at this
    exact this
  · filter_upwards [hn] with z hz
    have := (L.hp z.1 z.2 hz.1 hz.2).hasFDerivAt
    rw [toSpanSingleton_eq] at this
    exact this
  · exact ((L.S_continuousAt hu).neg).smul continuousAt_const
  · exact ((L.p_continuousAt hu).neg).smul continuousAt_const

/-- 微分の値: `dF(h, k) = −S h − p k`。 -/
theorem F_fderiv_apply (u : ℝ × ℝ) (h : ℝ × ℝ) :
    (((-L.S u) • ContinuousLinearMap.id ℝ ℝ).coprod
      ((-L.p u.1 u.2) • ContinuousLinearMap.id ℝ ℝ)) h = -L.S u * h.1 - L.p u.1 u.2 * h.2 := by
  simp [ContinuousLinearMap.coprod_apply]; ring

theorem U_eq (z : ℝ × ℝ) : L.U z = L.F z + z.1 * L.S z := by
  simp only [U, F, S, Fr]; ring

/-- (6.54) の厳密な形。温度と体積が C¹ で動く準静的な道 `γ`（`[0,1]` 上で象限の中）について、
第一法則で書いた熱 `ΔU + p ΔV` を温度で割って足した和は、細かくするとエントロピーの差に収束する。
使うのは 4-3節（U の連続性）と 3-7節（圧力の連続性）の要請だけで、`S` の微分可能性は使わない。 -/
theorem clausius {γ γ' : ℝ → ℝ × ℝ}
    (dγ : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivWithinAt γ (γ' t) (Icc 0 1) t)
    (cγ' : ContinuousOn γ' (Icc 0 1)) (hq : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ quad) :
    Tendsto (fun n : ℕ => ∑ i ∈ Finset.range n,
      (L.U (γ (((i : ℝ) + 1) / n)) - L.U (γ ((i : ℝ) / n)) +
        L.p (γ ((i : ℝ) / n)).1 (γ ((i : ℝ) / n)).2 *
          ((γ (((i : ℝ) + 1) / n)).2 - (γ ((i : ℝ) / n)).2)) / (γ ((i : ℝ) / n)).1)
      atTop (𝓝 (L.S (γ 1) - L.S (γ 0))) := by
  have cγ : ContinuousOn γ (Icc 0 1) := fun t ht => (dγ t ht).continuousWithinAt
  refine clausius_sum_tendsto (f := fun t => L.F (γ t)) (u := fun t => L.U (γ t))
    (s := fun t => L.S (γ t)) (π := fun t => L.p (γ t).1 (γ t).2)
    (τ := fun t => (γ t).1) (v := fun t => (γ t).2)
    (τ' := fun t => (γ' t).1) (v' := fun t => (γ' t).2) ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · exact fun t ht => (L.S_continuousAt (hq t ht)).comp_continuousWithinAt (cγ t ht)
  · exact fun t ht => (L.p_continuousAt (hq t ht)).comp_continuousWithinAt (cγ t ht)
  · exact continuous_fst.comp_continuousOn cγ'
  · exact continuous_snd.comp_continuousOn cγ'
  · exact fun t ht => (hasFDerivAt_fst (p := γ t)).comp_hasDerivWithinAt t (dγ t ht)
  · exact fun t ht => (hasFDerivAt_snd (p := γ t)).comp_hasDerivWithinAt t (dγ t ht)
  · intro t ht
    have := (L.F_hasStrictFDerivAt (hq t ht)).hasFDerivAt.comp_hasDerivWithinAt t (dγ t ht)
    rw [L.F_fderiv_apply] at this
    convert this using 1
    · rfl
    · ring
  · exact fun t ht => (hq t ht).1
  · exact fun t _ => L.U_eq (γ t)

/-- 断熱線（エントロピー一定の道）の上では `dU = −p dV`。等温操作の仕事で定義した圧力 (3.31) が、
断熱準静操作でのエネルギーの変化率に一致する。 -/
theorem adiabat {γ : ℝ → ℝ × ℝ} {γ' : ℝ × ℝ} {t₀ s₀ : ℝ} (dγ : HasDerivAt γ γ' t₀)
    (hq : γ t₀ ∈ quad) (hS : ∀ᶠ t in 𝓝 t₀, L.S (γ t) = s₀) :
    HasDerivAt (fun t => L.U (γ t)) (-L.p (γ t₀).1 (γ t₀).2 * γ'.2) t₀ := by
  have hF := (L.F_hasStrictFDerivAt hq).hasFDerivAt.comp_hasDerivAt t₀ dγ
  rw [L.F_fderiv_apply] at hF
  have hT := (hasFDerivAt_fst (p := γ t₀)).comp_hasDerivAt t₀ dγ
  have h := hF.add (hT.mul_const s₀)
  have e : (fun t => L.U (γ t)) =ᶠ[𝓝 t₀] (fun t => (L.F ∘ γ) t + (Prod.fst ∘ γ) t * s₀) := by
    filter_upwards [hS] with t ht
    simp only [Function.comp, L.U_eq, ht]
  have hS0 : L.S (γ t₀) = s₀ := hS.self_of_nhds
  refine (h.congr_of_eventuallyEq e).congr_deriv ?_
  simp only [ContinuousLinearMap.coe_fst', hS0]
  ring

/-- 閉じた準静的な道では Clausius の和が 0 に収束する（2本目で公理として置いた
`ReversibleHeat.loop_zero` にあたるもの）。 -/
theorem clausius_loop {γ γ' : ℝ → ℝ × ℝ}
    (dγ : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivWithinAt γ (γ' t) (Icc 0 1) t)
    (cγ' : ContinuousOn γ' (Icc 0 1)) (hq : ∀ t ∈ Icc (0 : ℝ) 1, γ t ∈ quad)
    (hc : γ 1 = γ 0) :
    Tendsto (fun n : ℕ => ∑ i ∈ Finset.range n,
      (L.U (γ (((i : ℝ) + 1) / n)) - L.U (γ ((i : ℝ) / n)) +
        L.p (γ ((i : ℝ) / n)).1 (γ ((i : ℝ) / n)).2 *
          ((γ (((i : ℝ) + 1) / n)).2 - (γ ((i : ℝ) / n)).2)) / (γ ((i : ℝ) / n)).1)
      atTop (𝓝 0) := by
  simpa [hc] using L.clausius dγ cγ' hq

end Fluid

end Thermo

end Tasaki
