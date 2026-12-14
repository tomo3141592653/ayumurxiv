import TasakiThermo.Book.Entropy
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Order.Filter.Basic

/-!
# 7-1節: 自由エネルギーの温度微分 (7.2) を、微分可能性を仮定せずに

本は `U` と `S` が `T` について微分可能と仮定して (6.16) から `∂F/∂T = −S` (7.2) を導き、
脚注2 で「結果には連続な `U`, `S` しか現れないので、連続性だけで成り立つ」と述べる。

ここでは `F(T;x) = U(T;x) − T S(T;x)` (7.1) について、Kelvin の原理から二つの等温サイクルで
`T (S(T') − S(T)) ≤ U(T') − U(T) ≤ T' (S(T') − S(T))` を示す（(6.24) とその温度 `T` 版）。
すると `F` の差分商は `−S(T')` と `−S(T)` に挟まれ、

* `F` は `T` について上に凸（微分可能性も連続性も仮定しない）
* `S` が `T` で連続なら、`F` はそこで微分可能で `∂F/∂T = −S` (7.2)

が出る。
-/

namespace Tasaki

namespace Thermo

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] (M : Thermo V) {xr : V} {Sr : ℝ}

/-- エネルギー（基準状態 `(T*; xr)`）。 -/
noncomputable def En (xr : V) (T : ℝ) (x : V) : ℝ := M.S.U M.Tr xr T x

/-- (7.1) Helmholtz の自由エネルギー `F = U − T S`。 -/
noncomputable def Fr (xr : V) (Sr : ℝ) (T : ℝ) (x : V) : ℝ :=
  M.En xr T x - T * M.ent xr Sr T x

/-- 温度 `T'` の等温サイクル (6.24) から: `U(T') − U(T) ≤ T' (S(T') − S(T))`。 -/
theorem En_sub_le {T T' : ℝ} {x : V} (hx : M.S.conn x xr) (hT : 0 < T) (hlt : T < T') :
    M.En xr T' x - M.En xr T x ≤ T' * (M.ent xr Sr T' x - M.ent xr Sr T x) := by
  have hT' : 0 < T' := hT.trans hlt
  obtain ⟨x₃, w, hw⟩ := M.reach (M.S.conn_self hx) hT hT'
  have c₃ : M.S.conn x x₃ := M.S.ad_conn (M.S.adQS_sub hw)
  have h₃ : M.S.conn x₃ xr := M.S.conn_trans (M.S.conn_symm c₃) hx
  have cyc := M.S.kelvin (M.S.iso_comp (M.S.isoQS_sub (M.S.Wmax_mem hT' c₃))
    (M.S.iso_of_ad (M.S.adQS_sub (M.S.adQS_rev hw))))
  have e := M.S.Wad_eq_U_sub M.hTr hx h₃ (M.S.adQS_sub hw)
  have q := M.S.Q_eq_Qmax M.hTr hT' hx h₃ (T := T')
  unfold System.Qmax at q
  have qe := M.Q_eq (Sr := Sr) hT' hx h₃
  have s₃ := M.ent_eq_of_adQS (Sr := Sr) hx hw
  rw [← s₃] at qe
  unfold En
  nlinarith

/-- 温度 `T` の等温サイクルから: `T (S(T') − S(T)) ≤ U(T') − U(T)`。 -/
theorem le_En_sub {T T' : ℝ} {x : V} (hx : M.S.conn x xr) (hT : 0 < T) (hlt : T < T') :
    T * (M.ent xr Sr T' x - M.ent xr Sr T x) ≤ M.En xr T' x - M.En xr T x := by
  have hT' : 0 < T' := hT.trans hlt
  obtain ⟨x₄, w, hw⟩ := M.reach (M.S.conn_self hx) hT' hT
  have c₄ : M.S.conn x x₄ := M.S.ad_conn (M.S.adQS_sub hw)
  have h₄ : M.S.conn x₄ xr := M.S.conn_trans (M.S.conn_symm c₄) hx
  -- (T;x) → (T;x₄) を等温準静に、(T;x₄) → (T';x) を断熱準静に戻し、温度 T の環境に触れさせる
  have cyc := M.S.kelvin (M.S.iso_comp (M.S.isoQS_sub (M.S.Wmax_mem hT c₄))
    (M.S.iso_of_ad (M.S.adQS_sub (M.S.adQS_rev hw))))
  have e := M.S.Wad_eq_U_sub M.hTr hx h₄ (M.S.adQS_sub hw)
  have q := M.S.Q_eq_Qmax M.hTr hT hx h₄ (T := T)
  unfold System.Qmax at q
  have qe := M.Q_eq (Sr := Sr) hT hx h₄
  have s₄ := M.ent_eq_of_adQS (Sr := Sr) hx hw
  rw [← s₄] at qe
  unfold En
  nlinarith

/-- `F` の差分商は `−S(T')` と `−S(T)` に挟まれる。 -/
theorem Fr_slope {T T' : ℝ} {x : V} (hx : M.S.conn x xr) (hT : 0 < T) (hlt : T < T') :
    -M.ent xr Sr T' x ≤ (M.Fr xr Sr T' x - M.Fr xr Sr T x) / (T' - T) ∧
      (M.Fr xr Sr T' x - M.Fr xr Sr T x) / (T' - T) ≤ -M.ent xr Sr T x := by
  have h₁ := M.En_sub_le (Sr := Sr) hx hT hlt
  have h₂ := M.le_En_sub (Sr := Sr) hx hT hlt
  have hd : 0 < T' - T := by linarith
  unfold Fr
  constructor
  · rw [le_div_iff₀ hd]; nlinarith
  · rw [div_le_iff₀ hd]; nlinarith

/-- `F` は温度について上に凸（本の問題8.5）。微分可能性も連続性も使わない。 -/
theorem Fr_concave {x : V} (hx : M.S.conn x xr) :
    ConcaveOn ℝ (Set.Ioi 0) (fun T => M.Fr xr Sr T x) := by
  refine concaveOn_of_slope_anti_adjacent (convex_Ioi 0) ?_
  intro a b c ha _ hab hbc
  have hb : 0 < b := lt_trans (Set.mem_Ioi.1 ha) hab
  exact ((M.Fr_slope (Sr := Sr) hx hb hbc).2).trans (M.Fr_slope (Sr := Sr) hx ha hab).1

/-- (7.2): `S` が温度 `T₀` で連続なら、`F` はそこで温度について微分可能で `∂F/∂T = −S`。 -/
theorem Fr_hasDerivAt {T₀ : ℝ} {x : V} (hx : M.S.conn x xr) (hT₀ : 0 < T₀)
    (hc : ContinuousAt (fun T => M.ent xr Sr T x) T₀) :
    HasDerivAt (fun T => M.Fr xr Sr T x) (-M.ent xr Sr T₀ x) T₀ := by
  rw [hasDerivAt_iff_tendsto_slope]
  set s : ℝ → ℝ := fun T => M.ent xr Sr T x with hs
  have hlim : Filter.Tendsto (fun T => -s T) (nhdsWithin T₀ {T₀}ᶜ) (nhds (-s T₀)) :=
    (hc.neg).tendsto.mono_left nhdsWithin_le_nhds
  have hlo : Filter.Tendsto (fun T => min (-s T) (-s T₀)) (nhdsWithin T₀ {T₀}ᶜ) (nhds (-s T₀)) := by
    have h := hlim.min (tendsto_const_nhds (x := -s T₀)); rwa [min_self] at h
  have hhi : Filter.Tendsto (fun T => max (-s T) (-s T₀)) (nhdsWithin T₀ {T₀}ᶜ) (nhds (-s T₀)) := by
    have h := hlim.max (tendsto_const_nhds (x := -s T₀)); rwa [max_self] at h
  have hpos : ∀ᶠ T in nhdsWithin T₀ {T₀}ᶜ, 0 < T :=
    nhdsWithin_le_nhds (lt_mem_nhds hT₀)
  have hne : ∀ᶠ T in nhdsWithin T₀ {T₀}ᶜ, T ≠ T₀ := self_mem_nhdsWithin
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo hhi ?_ ?_
  · filter_upwards [hpos, hne] with T hT hne
    rw [slope_def_field]
    rcases lt_or_gt_of_ne hne with h | h
    · have := M.Fr_slope (Sr := Sr) hx hT h
      rw [← neg_div_neg_eq, neg_sub, neg_sub]
      exact (min_le_right _ _).trans this.1
    · have := M.Fr_slope (Sr := Sr) hx hT₀ h
      exact (min_le_left _ _).trans this.1
  · filter_upwards [hpos, hne] with T hT hne
    rw [slope_def_field]
    rcases lt_or_gt_of_ne hne with h | h
    · have := M.Fr_slope (Sr := Sr) hx hT h
      rw [← neg_div_neg_eq, neg_sub, neg_sub]
      exact this.2.trans (le_max_left _ _)
    · have := M.Fr_slope (Sr := Sr) hx hT₀ h
      exact this.2.trans (le_max_right _ _)

/-- 4-3節の要請（`U` は `T` について連続）から、エントロピーも `T` について連続。
`T ΔS ≤ ΔU` と `S` の単調性で `S` の変化が `U` の変化で抑えられる。 -/
theorem ent_continuousAt {T₀ : ℝ} {x : V} (hx : M.S.conn x xr) (hT₀ : 0 < T₀)
    (hU : ContinuousAt (fun T => M.En xr T x) T₀) :
    ContinuousAt (fun T => M.ent xr Sr T x) T₀ := by
  rw [Metric.continuousAt_iff] at hU ⊢
  intro ε hε
  obtain ⟨δ, hδ, h⟩ := hU (ε * (T₀ / 2)) (by positivity)
  refine ⟨min δ (T₀ / 2), lt_min hδ (by linarith), fun {T} hTd => ?_⟩
  have hTδ : dist T T₀ < δ := lt_of_lt_of_le hTd (min_le_left _ _)
  have hT2 : dist T T₀ < T₀ / 2 := lt_of_lt_of_le hTd (min_le_right _ _)
  rw [Real.dist_eq] at hT2 ⊢
  have hUd := h hTδ
  rw [Real.dist_eq] at hUd
  have hTpos : T₀ / 2 < T := by linarith [(abs_lt.1 hT2).1]
  rcases lt_trichotomy T T₀ with hlt | heq | hgt
  · have lo := M.le_En_sub (Sr := Sr) hx (by linarith) hlt
    have mono := (M.ent_strictMono (Sr := Sr) hx (by linarith) hlt).le
    rw [abs_lt] at hUd ⊢
    constructor
    · nlinarith [hUd.1, hUd.2]
    · linarith
  · subst heq; simpa using hε
  · have lo := M.le_En_sub (Sr := Sr) hx hT₀ hgt
    have mono := (M.ent_strictMono (Sr := Sr) hx hT₀ hgt).le
    rw [abs_lt] at hUd ⊢
    constructor
    · linarith
    · nlinarith [hUd.1, hUd.2]

/-- (7.2) を本の 4-3節の要請（`U` の連続性）だけから。 -/
theorem Fr_hasDerivAt_of_En {T₀ : ℝ} {x : V} (hx : M.S.conn x xr) (hT₀ : 0 < T₀)
    (hU : ContinuousAt (fun T => M.En xr T x) T₀) :
    HasDerivAt (fun T => M.Fr xr Sr T x) (-M.ent xr Sr T₀ x) T₀ :=
  M.Fr_hasDerivAt hx hT₀ (M.ent_continuousAt hx hT₀ hU)

end Thermo

end Tasaki
