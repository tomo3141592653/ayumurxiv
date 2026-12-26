import Absorption.Comparison

/-!
# Theorem 10: the sharp bounds between multipoles

`u = P_ℓ'` and `v = Q_ℓ'` enter through their differential equation, their Wronskian and the end values
of `ϱ = M_ℓ / M₁`. For `ℓ = 1` the function `M₁ = -Q₁'` is explicit and its properties are proved.
-/

open Set Filter Topology MeasureTheory

namespace Absorption

/-! ### The explicit function `M₁ = -Q₁'` -/

/-- `M₁(z) = -Q₁'(z) = z / (z² - 1) - (1/2) log ((z+1)/(z-1))`. -/
noncomputable def M₁ (z : ℝ) : ℝ := z / (z ^ 2 - 1) - (Real.log (z + 1) - Real.log (z - 1)) / 2

lemma p_pos {z : ℝ} (hz : 1 < z) : 0 < z ^ 2 - 1 := by nlinarith

lemma M₁_deriv {z : ℝ} (hz : 1 < z) : HasDerivAt M₁ (-2 / (z ^ 2 - 1) ^ 2) z := by
  have hp := (p_pos hz).ne'
  have a : z + 1 ≠ 0 := by linarith
  have b : z - 1 ≠ 0 := by linarith
  have h := ((hasDerivAt_id z).div (((hasDerivAt_id z).pow 2).sub_const 1) hp).sub
    (((((hasDerivAt_id z).add_const 1).log a).sub (((hasDerivAt_id z).sub_const 1).log b)).div_const 2)
  refine h.congr_deriv ?_
  have e : z ^ 2 - 1 = (z + 1) * (z - 1) := by ring
  simp only [id, Pi.pow_apply, e]
  field_simp
  ring

lemma M₁_zero : Tendsto M₁ atTop (𝓝 0) := by
  have h1 : Tendsto (fun z : ℝ => z⁻¹) atTop (𝓝 0) := tendsto_inv_atTop_zero
  have a : Tendsto (fun z : ℝ => z⁻¹ / (1 - z⁻¹ ^ 2)) atTop (𝓝 (0 / (1 - 0 ^ 2))) :=
    h1.div ((h1.pow 2).const_sub 1) (by norm_num)
  have b : Tendsto (fun z : ℝ => Real.log (1 + z⁻¹) - Real.log (1 - z⁻¹)) atTop
      (𝓝 (Real.log (1 + 0) - Real.log (1 - 0))) :=
    ((h1.const_add 1).log (by norm_num)).sub ((h1.const_sub 1).log (by norm_num))
  have c := a.sub (b.div_const 2)
  simp only [add_zero, sub_zero, Real.log_one, zero_div, sub_self] at c
  refine c.congr' ?_
  filter_upwards [eventually_gt_atTop 1] with z hz
  have z0 : z ≠ 0 := by linarith
  have hp := (p_pos hz).ne'
  have e1 : 1 + z⁻¹ = (z + 1) / z := by field_simp
  have e2 : 1 - z⁻¹ = (z - 1) / z := by field_simp
  have e3 : z⁻¹ / (1 - z⁻¹ ^ 2) = z / (z ^ 2 - 1) := by
    have : 1 - z⁻¹ ^ 2 = (z ^ 2 - 1) / z ^ 2 := by field_simp
    rw [this]; field_simp
  rw [e1, e2, e3, Real.log_div (by linarith) z0, Real.log_div (by linarith) z0, M₁]
  ring

/-- `M₁ > 2 / (3 z (z² - 1))`; this is `-z Q₁' > 2 Q₁`. -/
lemma M₁_gt {z : ℝ} (hz : 1 < z) : 2 / (3 * z * (z ^ 2 - 1)) < M₁ z := by
  have hd : ∀ x ∈ Ioi (1 : ℝ), HasDerivAt (fun z => 2 / (3 * z * (z ^ 2 - 1)) - M₁ z)
      (2 / (3 * x ^ 2 * (x ^ 2 - 1) ^ 2)) x := by
    intro x hx
    have hx : 1 < x := hx
    have hp := (p_pos hx).ne'
    have x0 : x ≠ 0 := by linarith
    have h := ((hasDerivAt_const x (2 : ℝ)).div (((hasDerivAt_id x).const_mul 3).mul
      (((hasDerivAt_id x).pow 2).sub_const 1)) (by simp [x0, hp])).sub (M₁_deriv hx)
    refine h.congr_deriv ?_
    simp only [id, Pi.mul_apply, Pi.pow_apply]
    field_simp
    ring
  have hm : StrictMonoOn (fun z => 2 / (3 * z * (z ^ 2 - 1)) - M₁ z) (Ioi 1) := by
    refine strictMonoOn_of_deriv_pos (convex_Ioi 1)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt) ?_
    rw [interior_Ioi]; intro x hx
    rw [(hd x hx).deriv]
    have hx : 1 < x := hx
    have := p_pos hx
    positivity
  have lim : Tendsto (fun z : ℝ => 2 / (3 * z * (z ^ 2 - 1)) - M₁ z) atTop (𝓝 0) := by
    have : Tendsto (fun z : ℝ => 2 / (3 * z * (z ^ 2 - 1))) atTop (𝓝 0) := by
      refine tendsto_const_nhds.div_atTop ?_
      refine tendsto_atTop_mono' atTop ?_ tendsto_id
      filter_upwards [eventually_ge_atTop 2] with z hz
      simp only [id]
      nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ z) (by nlinarith : (0 : ℝ) ≤ z ^ 2 - 2)]
    simpa using this.sub M₁_zero
  have h1 := hm (mem_Ioi.2 hz) (mem_Ioi.2 (by linarith : 1 < z + 1)) (by linarith)
  have h2 := le_of_mono hm.monotoneOn lim (by linarith : 1 < z + 1)
  simp only at h1 h2
  linarith

lemma M₁_pos {z : ℝ} (hz : 1 < z) : 0 < M₁ z := by
  have := p_pos hz
  exact lt_trans (by positivity) (M₁_gt hz)

/-- `N = (z² - 1)³ M₁²`. -/
noncomputable def NN (z : ℝ) : ℝ := (z ^ 2 - 1) ^ 3 * M₁ z ^ 2

lemma NN_pos {z : ℝ} (hz : 1 < z) : 0 < NN z := by
  have := p_pos hz; have := M₁_pos hz; unfold NN; positivity

lemma NN_deriv {z : ℝ} (hz : 1 < z) :
    HasDerivAt NN (2 * (z ^ 2 - 1) * M₁ z * (3 * z * (z ^ 2 - 1) * M₁ z - 2)) z := by
  have hp := (p_pos hz).ne'
  have h := ((((hasDerivAt_id z).pow 2).sub_const 1).pow 3).mul ((M₁_deriv hz).pow 2)
  refine h.congr_deriv ?_
  simp only [id, Pi.pow_apply]
  field_simp
  push_cast
  ring

lemma NN_deriv_pos {z : ℝ} (hz : 1 < z) :
    0 < 2 * (z ^ 2 - 1) * M₁ z * (3 * z * (z ^ 2 - 1) * M₁ z - 2) := by
  have h1 := p_pos hz
  have h2 := M₁_pos hz
  have h3 := M₁_gt hz
  rw [div_lt_iff₀ (by positivity)] at h3
  have : 0 < 3 * z * (z ^ 2 - 1) * M₁ z - 2 := by nlinarith
  positivity

lemma NN_top : Tendsto NN atTop (𝓝 (4 / 9)) := by
  have hi : Tendsto (fun z : ℝ => (z ^ 2)⁻¹) atTop (𝓝 0) :=
    (tendsto_pow_atTop two_ne_zero).inv_tendsto_atTop
  have h3 : Tendsto (fun z : ℝ => (z ^ 3)⁻¹) atTop (𝓝 0) :=
    (tendsto_pow_atTop three_ne_zero).inv_tendsto_atTop
  have hM : Tendsto (fun z => M₁ z / (z ^ 3)⁻¹) atTop (𝓝 (2 / 3)) := by
    refine HasDerivAt.lhopital_zero_atTop (f' := fun z => -2 / (z ^ 2 - 1) ^ 2)
      (g' := fun z => -3 / z ^ 4) ?_ ?_ ?_ M₁_zero h3 ?_
    · filter_upwards [eventually_gt_atTop 1] with z hz using M₁_deriv hz
    · filter_upwards [eventually_gt_atTop 1] with z hz
      have z0 : z ≠ 0 := by linarith
      refine (((hasDerivAt_id z).pow 3).inv (by simp [z0])).congr_deriv ?_
      simp only [id, Pi.pow_apply]; field_simp; push_cast; ring
    · filter_upwards [eventually_gt_atTop 1] with z hz
      have z0 : z ≠ 0 := by linarith
      exact div_ne_zero (by norm_num) (pow_ne_zero _ z0)
    · have : Tendsto (fun z : ℝ => 2 / 3 / (1 - (z ^ 2)⁻¹) ^ 2) atTop
          (𝓝 (2 / 3 / (1 - 0) ^ 2)) :=
        tendsto_const_nhds.div ((hi.const_sub 1).pow 2) (by norm_num)
      norm_num at this
      refine this.congr' ?_
      filter_upwards [eventually_gt_atTop 1] with z hz
      have z0 : z ≠ 0 := by linarith
      have hp := (p_pos hz).ne'
      have e : 1 - (z ^ 2)⁻¹ = (z ^ 2 - 1) / z ^ 2 := by field_simp
      rw [e]; field_simp
  have h := ((hi.const_sub 1).pow 3).mul (hM.pow 2)
  norm_num at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 1] with z hz
  have z0 : z ≠ 0 := by linarith
  have e : 1 - (z ^ 2)⁻¹ = (z ^ 2 - 1) / z ^ 2 := by field_simp
  rw [e, NN]; field_simp

/-! ### The first-zero argument -/

lemma right_of_deriv_pos {f : ℝ → ℝ} {f' x : ℝ} (h : HasDerivAt f f' x) (hp : 0 < f') :
    ∀ᶠ t in 𝓝[>] x, f x < f t := by
  have := (hasDerivAt_iff_tendsto_slope.1 h).eventually (lt_mem_nhds hp)
  filter_upwards [this.filter_mono (nhdsWithin_mono x fun t ht => ne_of_gt ht), self_mem_nhdsWithin]
    with t ht htx
  have hx : 0 < t - x := sub_pos.2 htx
  rw [slope_def_field, div_pos_iff_of_pos_right hx] at ht
  linarith

lemma left_of_deriv_pos {f : ℝ → ℝ} {f' x : ℝ} (h : HasDerivAt f f' x) (hp : 0 < f') :
    ∀ᶠ t in 𝓝[<] x, f t < f x := by
  have := (hasDerivAt_iff_tendsto_slope.1 h).eventually (lt_mem_nhds hp)
  filter_upwards [this.filter_mono (nhdsWithin_mono x fun t ht => ne_of_lt ht), self_mem_nhdsWithin]
    with t ht htx
  have hx : t - x < 0 := sub_neg.2 htx
  rw [slope_def_field, div_pos_iff] at ht
  rcases ht with h | h <;> linarith [h.1, h.2]

/-- The core of the proof. `δ = (log ϱ)'`. -/
theorem delta_neg {ϱ δ c β β' p : ℝ → ℝ} {m : ℝ}
    (hp : ∀ z ∈ Ioi (1 : ℝ), 0 < p z) (hϱ : ∀ z ∈ Ioi (1 : ℝ), 0 < ϱ z)
    (dϱ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt ϱ (ϱ z * δ z) z)
    (dδ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt δ (-c z * δ z + 2 * β z / p z) z)
    (dβ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt β (β' z) z)
    (β'_pos : ∀ z ∈ Ioi (1 : ℝ), 0 ≤ δ z → 0 < β' z)
    (β_top : Tendsto β atTop (𝓝 0))
    (ϱ_one : Tendsto ϱ (𝓝[>] 1) (𝓝 m)) (ϱ_lt : ∀ z ∈ Ioi (1 : ℝ), ϱ z < m)
    (cc : ∀ z ∈ Ioi (1 : ℝ), ContinuousAt c z) :
    ∀ z ∈ Ioi (1 : ℝ), δ z < 0 := by
  intro z₁ hz₁
  by_contra hneg
  push Not at hneg
  have hz₁' : 1 < z₁ := hz₁
  -- a point before `z₁` with `δ < 0`
  obtain ⟨a, ha, ha0⟩ : ∃ a ∈ Ioo 1 z₁, δ a < 0 := by
    by_contra hno
    push Not at hno
    have hm : MonotoneOn ϱ (Ioc 1 z₁) := by
      refine monotoneOn_of_deriv_nonneg (convex_Ioc 1 z₁)
        (fun x hx => (dϱ x hx.1).continuousAt.continuousWithinAt) ?_ ?_
      · rw [interior_Ioc]; exact fun x hx => (dϱ x hx.1).differentiableAt.differentiableWithinAt
      · rw [interior_Ioc]; intro x hx
        rw [(dϱ x hx.1).deriv]
        exact mul_nonneg (hϱ x hx.1).le (hno x hx)
    have : m ≤ ϱ z₁ := by
      refine le_of_tendsto ϱ_one ?_
      filter_upwards [Ioo_mem_nhdsGT hz₁'] with x hx
      exact hm ⟨hx.1, hx.2.le⟩ ⟨hz₁', le_rfl⟩ hx.2.le
    exact absurd (ϱ_lt z₁ hz₁) (not_lt.2 this)
  have cδ : ∀ z ∈ Ioi (1 : ℝ), ContinuousAt δ z := fun z hz => (dδ z hz).continuousAt
  -- the first zero after `a`
  have hcl : IsCompact (Icc a z₁ ∩ δ ⁻¹' Ici 0) := by
    have : ContinuousOn δ (Icc a z₁) := fun x hx =>
      (cδ x (mem_Ioi.2 (lt_of_lt_of_le ha.1 hx.1))).continuousWithinAt
    exact isCompact_Icc.of_isClosed_subset
      (this.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici) inter_subset_left
  obtain ⟨z₀, ⟨hz₀, h₀⟩, least⟩ := hcl.exists_isLeast ⟨z₁, ⟨ha.2.le, le_rfl⟩, hneg⟩
  have h₀ : 0 ≤ δ z₀ := h₀
  have haz : a < z₀ := lt_of_le_of_ne hz₀.1 fun h => by rw [← h] at h₀; linarith
  have h1z : z₀ ∈ Ioi (1 : ℝ) := mem_Ioi.2 (ha.1.trans haz)
  have before : ∀ t ∈ Ico a z₀, δ t < 0 := by
    intro t ht
    by_contra h
    push Not at h
    exact absurd (least ⟨⟨ht.1, ht.2.le.trans hz₀.2⟩, h⟩) (not_le.2 ht.2)
  have hδ₀ : δ z₀ = 0 := by
    refine le_antisymm (le_of_tendsto ((cδ z₀ h1z).tendsto.mono_left
      (nhdsWithin_le_nhds (s := Iio z₀))) ?_) h₀
    filter_upwards [Ioo_mem_nhdsLT haz] with t ht using (before t ⟨ht.1.le, ht.2⟩).le
  -- `β z₀ > 0`
  have hβ₀ : 0 < β z₀ := by
    by_contra hb
    push Not at hb
    have ev : ∀ᶠ t in 𝓝[<] z₀, β t < 0 := by
      filter_upwards [left_of_deriv_pos (dβ z₀ h1z) (β'_pos z₀ h1z h₀)] with t ht
      linarith
    have evc : ∀ᶠ t in 𝓝[<] z₀, c t < c z₀ + 1 :=
      ((cc z₀ h1z).tendsto.mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds (by linarith))
    obtain ⟨e, he, hsub⟩ := (mem_nhdsLT_iff_exists_Ioo_subset).1
      (ev.and (evc.and (Ioo_mem_nhdsLT haz)))
    have he : e < z₀ := he
    set t₀ := (e + z₀) / 2 with ht₀
    have hh : ∀ x ∈ Ico t₀ z₀, β x < 0 ∧ c x < c z₀ + 1 ∧ x ∈ Ioo a z₀ := fun x hx =>
      hsub ⟨by have := hx.1; rw [ht₀] at this; linarith, hx.2⟩
    have ht₀z : t₀ < z₀ := by rw [ht₀]; linarith
    have dw : ∀ x ∈ Ioi (1 : ℝ), HasDerivAt (fun x => δ x * Real.exp ((c z₀ + 1) * x))
        (((c z₀ + 1 - c x) * δ x + 2 * β x / p x) * Real.exp ((c z₀ + 1) * x)) x := by
      intro x hx
      refine ((dδ x hx).mul (((hasDerivAt_id x).const_mul (c z₀ + 1)).exp)).congr_deriv ?_
      simp only [id]; ring
    have h1x : ∀ x ∈ Icc t₀ z₀, x ∈ Ioi (1 : ℝ) := fun x hx =>
      mem_Ioi.2 (lt_of_lt_of_le (ha.1.trans (hh t₀ ⟨le_rfl, ht₀z⟩).2.2.1) hx.1)
    have anti : AntitoneOn (fun x => δ x * Real.exp ((c z₀ + 1) * x)) (Icc t₀ z₀) := by
      refine antitoneOn_of_deriv_nonpos (convex_Icc _ _)
        (fun x hx => (dw x (h1x x hx)).continuousAt.continuousWithinAt)
        (fun x hx => (dw x (h1x x (interior_subset hx))).differentiableAt.differentiableWithinAt) ?_
      intro x hx
      rw [interior_Icc] at hx
      rw [(dw x (h1x x ⟨hx.1.le, hx.2.le⟩)).deriv]
      obtain ⟨b1, b2, b3⟩ := hh x ⟨hx.1.le, hx.2⟩
      have b4 := before x ⟨b3.1.le, b3.2⟩
      have b5 : 2 * β x / p x < 0 :=
        div_neg_of_neg_of_pos (by linarith) (hp x (h1x x ⟨hx.1.le, hx.2.le⟩))
      have b6 : (c z₀ + 1 - c x) * δ x < 0 := mul_neg_of_pos_of_neg (by linarith) b4
      exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (Real.exp_pos _).le
    have k := anti ⟨le_rfl, ht₀z.le⟩ ⟨ht₀z.le, le_rfl⟩ ht₀z.le
    simp only [hδ₀, zero_mul] at k
    have b3 := (hh t₀ ⟨le_rfl, ht₀z⟩).2.2
    have := mul_neg_of_neg_of_pos (before t₀ ⟨b3.1.le, b3.2⟩) (Real.exp_pos ((c z₀ + 1) * t₀))
    linarith
  -- from `z₀` on, `β` stays above `β z₀`
  have stay : ∀ b, z₀ ≤ b → β z₀ ≤ β b := by
    intro b hb
    have h1x : ∀ x, z₀ ≤ x → x ∈ Ioi (1 : ℝ) := fun x hx => mem_Ioi.2 (lt_of_lt_of_le h1z hx)
    have hc : IsClosed ({t | 0 ≤ δ t ∧ β z₀ ≤ β t} ∩ Icc z₀ b) := by
      have c1 : ContinuousOn δ (Icc z₀ b) := fun x hx => (cδ x (h1x x hx.1)).continuousWithinAt
      have c2 : ContinuousOn β (Icc z₀ b) := fun x hx =>
        (dβ x (h1x x hx.1)).continuousAt.continuousWithinAt
      have := (c1.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici (t := Ici 0)).inter
        (c2.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici (t := Ici (β z₀)))
      convert this using 1
      ext t
      simp only [mem_inter_iff, mem_preimage, mem_Ici, mem_ofPred_eq]
      tauto
    refine (hc.Icc_subset_of_forall_exists_gt ⟨h₀, le_rfl⟩ ?_ ⟨hb, le_rfl⟩).2
    rintro x ⟨⟨hx1, hx2⟩, hx3⟩ y hy
    have hx := h1x x hx3.1
    have pos : ∀ᶠ t in 𝓝[>] x, 0 < δ t := by
      rcases hx1.eq_or_lt with h | h
      · have := right_of_deriv_pos (dδ x hx) (by
          rw [← h, mul_zero, zero_add]
          exact div_pos (by linarith) (hp x hx))
        rwa [← h] at this
      · exact ((cδ x hx).tendsto.mono_left nhdsWithin_le_nhds).eventually (lt_mem_nhds h)
    obtain ⟨e, he, hsub⟩ := (mem_nhdsGT_iff_exists_Ioo_subset).1 pos
    have he : x < e := he
    have hy : x < y := hy
    set t := min y ((x + e) / 2) with ht
    have hxt : x < t := lt_min hy (by linarith)
    have hte : t < e := lt_of_le_of_lt (min_le_right _ _) (by linarith)
    have mono : StrictMonoOn β (Icc x t) := by
      refine strictMonoOn_of_deriv_pos (convex_Icc _ _)
        (fun w hw => (dβ w (h1x w (hx3.1.trans hw.1))).continuousAt.continuousWithinAt) ?_
      rw [interior_Icc]; intro w hw
      have hw1 := h1x w (hx3.1.trans hw.1.le)
      rw [(dβ w hw1).deriv]
      exact β'_pos w hw1 (le_of_lt (hsub ⟨hw.1, hw.2.trans hte⟩))
    refine ⟨t, ⟨le_of_lt (hsub ⟨hxt, hte⟩), ?_⟩, hxt, min_le_left _ _⟩
    exact hx2.trans (mono ⟨le_rfl, hxt.le⟩ ⟨hxt.le, le_rfl⟩ hxt).le
  have : β z₀ ≤ 0 := ge_of_tendsto β_top (by
    filter_upwards [eventually_ge_atTop z₀] with b hb using stay b hb)
  linarith

/-! ### Theorem 10 -/

/-- What is used of `u = P_ℓ'` and `v = Q_ℓ'` (with derivatives `u'`, `v'`). -/
structure LegendrePair (l : ℕ) (u u' v v' : ℝ → ℝ) : Prop where
  du : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt u (u' z) z
  dv : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt v (v' z) z
  /-- `(z² - 1) w'' + 4 z w' = (ℓ(ℓ+1) - 2) w` -/
  du' : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt u' (((lam l - 2) * u z - 4 * z * u' z) / (z ^ 2 - 1)) z
  dv' : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt v' (((lam l - 2) * v z - 4 * z * v' z) / (z ^ 2 - 1)) z
  u_pos : ∀ z ∈ Ioi (1 : ℝ), 0 < u z
  v_neg : ∀ z ∈ Ioi (1 : ℝ), v z < 0
  wronskian : ∀ z ∈ Ioi (1 : ℝ), u' z * v z - u z * v' z = -lam l / (z ^ 2 - 1) ^ 2
  /-- the end values of `ϱ = M_ℓ / M₁`, and `ϱ < ℓ(ℓ+1)/2` -/
  one : Tendsto (fun z => -(u z * v z) / M₁ z) (𝓝[>] 1) (𝓝 (lam l / 2))
  top : Tendsto (fun z => -(u z * v z) / M₁ z) atTop (𝓝 (3 * lam l / (2 * (2 * l + 1))))
  lt : ∀ z ∈ Ioi (1 : ℝ), -(u z * v z) / M₁ z < lam l / 2

section thm10
variable {l : ℕ} {u u' v v' : ℝ → ℝ}

/-- `ϱ = M_ℓ / M₁` decreases strictly. -/
theorem ratio_strictAnti (hl : 1 ≤ l) (h : LegendrePair l u u' v v') :
    StrictAntiOn (fun z => -(u z * v z) / M₁ z) (Ioi 1) := by
  have hL := lam_pos hl
  set L := lam l with hLd
  set ϱ : ℝ → ℝ := fun z => -(u z * v z) / M₁ z with hϱ
  let δ : ℝ → ℝ := fun z => u' z / u z + v' z / v z + 2 / ((z ^ 2 - 1) ^ 2 * M₁ z)
  let c : ℝ → ℝ := fun z =>
    (u' z / u z + v' z / v z - 2 / ((z ^ 2 - 1) ^ 2 * M₁ z)) / 2 + 4 * z / (z ^ 2 - 1)
  let β : ℝ → ℝ := fun z => (L - 2) - (L ^ 2 / ϱ z ^ 2 - 4) / (4 * NN z)
  have ϱpos : ∀ z ∈ Ioi (1 : ℝ), 0 < ϱ z := fun z hz =>
    div_pos (neg_pos.2 (mul_neg_of_pos_of_neg (h.u_pos z hz) (h.v_neg z hz))) (M₁_pos hz)
  have dϱ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt ϱ (ϱ z * δ z) z := by
    intro z hz
    have a1 := (h.u_pos z hz).ne'
    have a2 := (h.v_neg z hz).ne
    have a3 := (M₁_pos hz).ne'
    have a4 := (p_pos hz).ne'
    refine ((((h.du z hz).mul (h.dv z hz)).neg).div (M₁_deriv hz) a3).congr_deriv ?_
    simp only [hϱ, δ, Pi.neg_apply, Pi.mul_apply]
    field_simp
    ring
  have dδ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt δ (-c z * δ z + 2 * β z / (z ^ 2 - 1)) z := by
    intro z hz
    have a1 := (h.u_pos z hz).ne'
    have a2 := (h.v_neg z hz).ne
    have a3 := (M₁_pos hz).ne'
    have a4 := (p_pos hz).ne'
    have dp : HasDerivAt (fun z : ℝ => (z ^ 2 - 1) ^ 2 * M₁ z)
        (4 * z * (z ^ 2 - 1) * M₁ z - 2) z := by
      refine ((((hasDerivAt_pow 2 z).sub_const 1).pow 2).mul (M₁_deriv hz)).congr_deriv ?_
      simp only [Pi.pow_apply]
      field_simp
      push_cast
      ring
    have ric : ∀ {w w' : ℝ → ℝ}, HasDerivAt w (w' z) z →
        HasDerivAt w' (((L - 2) * w z - 4 * z * w' z) / (z ^ 2 - 1)) z → w z ≠ 0 →
        HasDerivAt (fun z => w' z / w z)
          ((L - 2) / (z ^ 2 - 1) - 4 * z / (z ^ 2 - 1) * (w' z / w z) - (w' z / w z) ^ 2) z := by
      intro w w' h1 h2 h3
      refine (h2.div h1 h3).congr_deriv ?_
      generalize z ^ 2 - 1 = q at a4 ⊢
      field_simp
    have ds : HasDerivAt (fun z : ℝ => 2 / ((z ^ 2 - 1) ^ 2 * M₁ z))
        (-(4 * z / (z ^ 2 - 1)) * (2 / ((z ^ 2 - 1) ^ 2 * M₁ z))
          + (2 / ((z ^ 2 - 1) ^ 2 * M₁ z)) ^ 2) z := by
      refine ((hasDerivAt_const z (2 : ℝ)).div dp
        (mul_ne_zero (pow_ne_zero 2 a4) a3)).congr_deriv ?_
      generalize z ^ 2 - 1 = q at a4 ⊢
      generalize M₁ z = m at a3 ⊢
      field_simp
      ring
    have d := ((ric (h.du z hz) (h.du' z hz) a1).add (ric (h.dv z hz) (h.dv' z hz) a2)).add ds
    refine d.congr_deriv ?_
    have W := h.wronskian z hz
    have W' : u' z / u z - v' z / v z = -L / (z ^ 2 - 1) ^ 2 / (u z * v z) := by
      rw [← W]; field_simp
    have e1 : L ^ 2 / ϱ z ^ 2 / (4 * NN z)
        = (z ^ 2 - 1) / 4 * (-L / (z ^ 2 - 1) ^ 2 / (u z * v z)) ^ 2 := by
      simp only [hϱ, NN]; field_simp
    have e2 : 4 / (4 * NN z) = (z ^ 2 - 1) / 4 * (2 / ((z ^ 2 - 1) ^ 2 * M₁ z)) ^ 2 := by
      simp only [NN]; field_simp; norm_num
    have e3 : β z = (L - 2) - (z ^ 2 - 1) / 4 * (u' z / u z - v' z / v z) ^ 2
        + (z ^ 2 - 1) / 4 * (2 / ((z ^ 2 - 1) ^ 2 * M₁ z)) ^ 2 := by
      simp only [β]
      rw [sub_div, e1, e2, W']; ring
    rw [e3]
    simp only [c, δ]
    clear_value L
    generalize 2 / ((z ^ 2 - 1) ^ 2 * M₁ z) = t
    generalize u' z / u z = a
    generalize v' z / v z = b
    generalize z ^ 2 - 1 = q at a4 ⊢
    field_simp
    ring
  let β' : ℝ → ℝ := fun z => 2 * L ^ 2 * δ z / (ϱ z ^ 2 * (4 * NN z))
    + (L ^ 2 / ϱ z ^ 2 - 4) * (2 * (z ^ 2 - 1) * M₁ z * (3 * z * (z ^ 2 - 1) * M₁ z - 2))
      / (4 * NN z ^ 2)
  have dβ : ∀ z ∈ Ioi (1 : ℝ), HasDerivAt β (β' z) z := by
    intro z hz
    have a1 := (ϱpos z hz).ne'
    have a2 := (NN_pos hz).ne'
    have d := ((((hasDerivAt_const z (L ^ 2)).div ((dϱ z hz).pow 2) (pow_ne_zero 2 a1)).sub_const
      4).div ((NN_deriv hz).const_mul 4) (mul_ne_zero four_ne_zero a2)).const_sub (L - 2)
    refine d.congr_deriv ?_
    simp only [β', Pi.pow_apply, Pi.div_apply]
    generalize 2 * (z ^ 2 - 1) * M₁ z * (3 * z * (z ^ 2 - 1) * M₁ z - 2) = n'
    generalize NN z = n at a2 ⊢
    generalize δ z = dd
    generalize ϱ z = r at a1 ⊢
    field_simp
    push_cast
    ring
  have key := delta_neg (fun z hz => p_pos hz) ϱpos dϱ dδ dβ ?_ ?_ h.one h.lt ?_
  · refine strictAntiOn_of_deriv_neg (convex_Ioi 1)
      (fun z hz => (dϱ z hz).continuousAt.continuousWithinAt) ?_
    rw [interior_Ioi]; intro z hz
    rw [(dϱ z hz).deriv]
    exact mul_neg_of_pos_of_neg (ϱpos z hz) (key z hz)
  · intro z hz hδ
    have a1 := ϱpos z hz
    have a2 := NN_pos hz
    have a3 : 0 < L ^ 2 / ϱ z ^ 2 - 4 := by
      rw [sub_pos, lt_div_iff₀ (by positivity)]
      have := h.lt z hz
      nlinarith
    exact add_pos_of_nonneg_of_pos (by positivity)
      (div_pos (mul_pos a3 (NN_deriv_pos hz)) (by positivity))
  · have hl0 : (0 : ℝ) < 2 * l + 1 := by positivity
    have t := (((tendsto_const_nhds (x := L ^ 2)).div (h.top.pow 2)
      (by positivity)).sub_const 4).div (NN_top.const_mul 4) (by norm_num) |>.const_sub (L - 2)
    have e : L - 2 - (L ^ 2 / (3 * L / (2 * (2 * (l : ℝ) + 1))) ^ 2 - 4) / (4 * (4 / 9)) = 0 := by
      field_simp
      rw [hLd, lam]; ring
    rw [e] at t
    exact t
  · intro z hz
    have a1 := (h.u_pos z hz).ne'
    have a2 := (h.v_neg z hz).ne
    have a3 := (M₁_pos hz).ne'
    have a4 := (p_pos hz).ne'
    have q1 := (h.du' z hz).continuousAt.div (h.du z hz).continuousAt a1
    have q2 := (h.dv' z hz).continuousAt.div (h.dv z hz).continuousAt a2
    have q3 : ContinuousAt (fun z : ℝ => (z ^ 2 - 1) ^ 2 * M₁ z) z :=
      (by fun_prop : ContinuousAt (fun z : ℝ => (z ^ 2 - 1) ^ 2) z).mul (M₁_deriv hz).continuousAt
    have q4 := (continuousAt_const (y := (2 : ℝ))).div q3 (mul_ne_zero (pow_ne_zero 2 a4) a3)
    have q5 : ContinuousAt (fun z : ℝ => 4 * z / (z ^ 2 - 1)) z :=
      ContinuousAt.div (f := fun z : ℝ => 4 * z) (g := fun z : ℝ => z ^ 2 - 1)
        (by fun_prop) (by fun_prop) a4
    exact (((q1.add q2).sub q4).div_const 2).add q5

/-- The pointwise bounds. -/
theorem ratio_bounds (hl : 1 ≤ l) (h : LegendrePair l u u' v v') {z : ℝ} (hz : 1 < z) :
    3 * lam l / (2 * (2 * l + 1)) * M₁ z < -(u z * v z) ∧ -(u z * v z) < lam l / 2 * M₁ z := by
  have an := ratio_strictAnti hl h
  have hz' : 1 < z + 1 := by linarith
  have h1 := an (mem_Ioi.2 hz) (mem_Ioi.2 hz') (by linarith)
  have h2 : 3 * lam l / (2 * (2 * l + 1)) ≤ -(u (z + 1) * v (z + 1)) / M₁ (z + 1) := by
    refine le_of_tendsto h.top ?_
    filter_upwards [eventually_ge_atTop (z + 1)] with x hx
    exact an.antitoneOn (mem_Ioi.2 hz') (mem_Ioi.2 (lt_of_lt_of_le hz' hx)) hx
  have hM := M₁_pos hz
  exact ⟨(lt_div_iff₀ hM).1 (lt_of_le_of_lt h2 h1), (div_lt_iff₀ hM).1 (h.lt z hz)⟩

lemma integral_pos {h g : ℝ → ℝ} (ch : ContinuousOn h (Ioi 1)) (h0 : ∀ z ∈ Ioi (1 : ℝ), 0 ≤ h z)
    (hne : ∃ z ∈ Ioi (1 : ℝ), h z ≠ 0) (hg : ∀ z ∈ Ioi (1 : ℝ), 0 < g z)
    (hi : IntegrableOn (fun z => h z * g z) (Ioi 1)) : 0 < ∫ z in Ioi 1, h z * g z := by
  rw [setIntegral_pos_iff_support_of_nonneg_ae _ hi]
  · obtain ⟨z, hz, hzne⟩ := hne
    have o : IsOpen (Ioi (1 : ℝ) ∩ h ⁻¹' {0}ᶜ) :=
      ch.isOpen_inter_preimage isOpen_Ioi isOpen_compl_singleton
    refine lt_of_lt_of_le (o.measure_pos volume ⟨z, hz, hzne⟩) (measure_mono ?_)
    rintro x ⟨hx, hx'⟩
    exact ⟨mul_ne_zero hx' (hg x hx).ne', hx⟩
  · filter_upwards [ae_restrict_mem measurableSet_Ioi] with z hz
    exact mul_nonneg (h0 z hz) (hg z hz).le

/-- **Theorem 10, the bounds (12)**, for `C_ℓ = ∫ h M_ℓ`, `M_ℓ = -P_ℓ' Q_ℓ'`. -/
theorem multipole_bounds (hl : 1 ≤ l) (H : LegendrePair l u u' v v') {h : ℝ → ℝ}
    (ch : ContinuousOn h (Ioi 1)) (h0 : ∀ z ∈ Ioi (1 : ℝ), 0 ≤ h z)
    (hne : ∃ z ∈ Ioi (1 : ℝ), h z ≠ 0)
    (i₁ : IntegrableOn (fun z => h z * M₁ z) (Ioi 1))
    (iₗ : IntegrableOn (fun z => h z * -(u z * v z)) (Ioi 1)) :
    3 * lam l / (2 * (2 * l + 1)) < (∫ z in Ioi 1, h z * -(u z * v z)) / ∫ z in Ioi 1, h z * M₁ z ∧
      (∫ z in Ioi 1, h z * -(u z * v z)) / (∫ z in Ioi 1, h z * M₁ z) < lam l / 2 := by
  have p₁ := integral_pos ch h0 hne (fun z hz => M₁_pos hz) i₁
  have lower : ∀ a : ℝ, (fun z => h z * (-(u z * v z) - a * M₁ z))
      = fun z => h z * -(u z * v z) - a * (h z * M₁ z) := fun a => by ext z; ring
  have upper : ∀ a : ℝ, (fun z => h z * (a * M₁ z - -(u z * v z)))
      = fun z => a * (h z * M₁ z) - h z * -(u z * v z) := fun a => by ext z; ring
  have q1 := integral_pos (g := fun z => -(u z * v z) - 3 * lam l / (2 * (2 * l + 1)) * M₁ z)
    ch h0 hne (fun z hz => sub_pos.2 (ratio_bounds hl H hz).1)
    (by rw [lower]; exact iₗ.sub (i₁.const_mul _))
  have q2 := integral_pos (g := fun z => lam l / 2 * M₁ z - -(u z * v z))
    ch h0 hne (fun z hz => sub_pos.2 (ratio_bounds hl H hz).2)
    (by rw [upper]; exact (i₁.const_mul _).sub iₗ)
  rw [lower, integral_sub iₗ (i₁.const_mul _), integral_const_mul] at q1
  rw [upper, integral_sub (i₁.const_mul _) iₗ, integral_const_mul] at q2
  exact ⟨(lt_div_iff₀ p₁).2 (by linarith), (div_lt_iff₀ p₁).2 (by linarith)⟩

end thm10

end Absorption
