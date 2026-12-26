import Mathlib

/-!
# Theorem 3 (exact comparison) of ayumuRxiv:2612.00020

The static equation `(D φ')' = ℓ(ℓ+1) φ` on `(1, ∞)` is written as a first-order system for `φ` and
the flux `P = D φ'`: `φ' = P / D`, `P' = ℓ(ℓ+1) φ`.
-/

open Set Filter Topology MeasureTheory

namespace Absorption

/-- `ℓ(ℓ+1)` as a real number. -/
def lam (l : ℕ) : ℝ := l * (l + 1)

/-- `(φ, P)` solves the static equation with profile `D` on `(1, ∞)`. -/
structure Solves (l : ℕ) (D φ P : ℝ → ℝ) : Prop where
  dφ : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt φ (P s / D s) s
  dP : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt P (lam l * φ s) s

/-- The solution regular at the horizon, with growing amplitude `A`. -/
structure Regular (l : ℕ) (D φ P : ℝ → ℝ) (A : ℝ) : Prop extends Solves l D φ P where
  φ_one : Tendsto φ (𝓝[>] 1) (𝓝 1)
  P_one : Tendsto P (𝓝[>] 1) (𝓝 0)
  φ_top : Tendsto (fun s => φ s / s ^ l) atTop (𝓝 A)
  P_top : Tendsto (fun s => P s / s ^ (l + 1)) atTop (𝓝 (l * A))

/-- The decaying solution `χ ∼ s ^ (-ℓ-1)`, with flux `Q`. -/
structure Decaying (l : ℕ) (D χ Q : ℝ → ℝ) : Prop extends Solves l D χ Q where
  χ_top : Tendsto (fun s => χ s * s ^ (l + 1)) atTop (𝓝 1)
  Q_top : Tendsto (fun s => Q s * s ^ l) atTop (𝓝 (-(l + 1)))

/-- What is used of a profile: positive outside the horizon, at least linear at the horizon. -/
structure Profile (D : ℝ → ℝ) : Prop where
  pos : ∀ s ∈ Ioi (1 : ℝ), 0 < D s
  lin : ∃ c > 0, ∃ b > 1, ∀ s ∈ Ioc 1 b, c * (s - 1) ≤ D s

/-! ### Monotonicity helpers -/

lemma mono_of_hasDerivAt {f f' : ℝ → ℝ} (h : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt f (f' s) s)
    (h0 : ∀ s ∈ Ioi (1 : ℝ), 0 ≤ f' s) : MonotoneOn f (Ioi 1) := by
  refine monotoneOn_of_deriv_nonneg (convex_Ioi 1)
    (fun s hs => (h s hs).continuousAt.continuousWithinAt) ?_ ?_
  · rw [interior_Ioi]; exact fun s hs => (h s hs).differentiableAt.differentiableWithinAt
  · rw [interior_Ioi]; intro s hs; rw [(h s hs).deriv]; exact h0 s hs

lemma ge_of_mono {f : ℝ → ℝ} {c s : ℝ} (h : MonotoneOn f (Ioi 1))
    (hc : Tendsto f (𝓝[>] 1) (𝓝 c)) (hs : 1 < s) : c ≤ f s := by
  refine le_of_tendsto hc ?_
  filter_upwards [Ioo_mem_nhdsGT hs] with x hx
  exact h hx.1 hs hx.2.le

lemma le_of_mono {f : ℝ → ℝ} {c s : ℝ} (h : MonotoneOn f (Ioi 1))
    (hc : Tendsto f atTop (𝓝 c)) (hs : 1 < s) : f s ≤ c := by
  refine ge_of_tendsto hc ?_
  filter_upwards [eventually_ge_atTop s] with x hx
  exact h hs (lt_of_lt_of_le hs hx) hx

lemma gt_one {s x : ℝ} (hs : s ∈ Ioi (1 : ℝ)) (h : s ≤ x) : x ∈ Ioi (1 : ℝ) :=
  lt_of_lt_of_le (mem_Ioi.1 hs) h

lemma lam_pos {l : ℕ} (hl : 1 ≤ l) : 0 < lam l := by
  have : (1 : ℝ) ≤ l := by exact_mod_cast hl
  unfold lam; positivity

/-! ### Signs -/

section signs
variable {l : ℕ} {D φ P χ Q : ℝ → ℝ} {A : ℝ}

lemma Solves.mul_mono (h : Solves l D φ P) (hD : Profile D) (hl : 1 ≤ l) :
    MonotoneOn (fun s => φ s * P s) (Ioi 1) := by
  refine mono_of_hasDerivAt (fun s hs => (h.dφ s hs).mul (h.dP s hs)) fun s hs => ?_
  have := hD.pos s hs
  have := lam_pos hl
  have e : P s / D s * P s + φ s * (lam l * φ s) = P s ^ 2 / D s + lam l * φ s ^ 2 := by ring
  rw [e]; positivity

lemma Regular.one_le (h : Regular l D φ P A) (hD : Profile D) (hl : 1 ≤ l) :
    ∀ s ∈ Ioi (1 : ℝ), 1 ≤ φ s := by
  have hE : ∀ s ∈ Ioi (1 : ℝ), 0 ≤ φ s * P s := fun s hs =>
    ge_of_mono (f := fun s => φ s * P s) (h.mul_mono hD hl) (by simpa using h.φ_one.mul h.P_one) hs
  have hsq : MonotoneOn (fun s => φ s * φ s) (Ioi 1) := by
    refine mono_of_hasDerivAt (fun s hs => (h.dφ s hs).mul (h.dφ s hs)) fun s hs => ?_
    have h1 := hD.pos s hs
    have e : P s / D s * φ s + φ s * (P s / D s) = 2 * (φ s * P s) / D s := by ring
    rw [e]; have := hE s hs; positivity
  have h1 : ∀ s ∈ Ioi (1 : ℝ), 1 ≤ φ s * φ s := fun s hs =>
    ge_of_mono (f := fun s => φ s * φ s) hsq (by simpa using h.φ_one.mul h.φ_one) hs
  intro s hs
  have hpos : 0 < φ s := by
    by_contra hneg
    push Not at hneg
    have ev : ∀ᶠ x in 𝓝[>] (1 : ℝ), 0 < φ x := h.φ_one.eventually (lt_mem_nhds one_pos)
    obtain ⟨t, ht, ht1⟩ := (ev.and (Ioo_mem_nhdsGT hs)).exists
    have hc : ContinuousOn φ (Icc t s) := fun x hx =>
      (h.dφ x (lt_of_lt_of_le ht1.1 hx.1)).continuousAt.continuousWithinAt
    obtain ⟨x, hx, hx0⟩ := intermediate_value_Icc' ht1.2.le hc ⟨hneg, ht.le⟩
    have := h1 x (lt_of_lt_of_le ht1.1 hx.1)
    rw [hx0] at this; norm_num at this
  nlinarith [h1 s hs]

lemma Regular.flux_ge (h : Regular l D φ P A) (hD : Profile D) (hl : 1 ≤ l) :
    ∀ s ∈ Ioi (1 : ℝ), lam l * (s - 1) ≤ P s := by
  have hm : MonotoneOn (fun s => P s - lam l * (s - 1)) (Ioi 1) := by
    refine mono_of_hasDerivAt (f' := fun s => lam l * φ s - lam l * 1)
      (fun s hs => (h.dP s hs).sub (((hasDerivAt_id s).sub_const 1).const_mul _)) fun s hs => ?_
    have := h.one_le hD hl s hs
    have := lam_pos hl
    nlinarith
  have hlim : Tendsto (fun s : ℝ => P s - lam l * (s - 1)) (𝓝[>] 1) (𝓝 0) := by
    have : Tendsto (fun s : ℝ => lam l * (s - 1)) (𝓝[>] 1) (𝓝 (lam l * (1 - 1))) :=
      (by fun_prop : Continuous fun s : ℝ => lam l * (s - 1)).continuousAt.tendsto.mono_left
        nhdsWithin_le_nhds
    simpa using h.P_one.sub this
  intro s hs
  linarith [ge_of_mono hm hlim hs]

lemma Regular.flux_pos (h : Regular l D φ P A) (hD : Profile D) (hl : 1 ≤ l) :
    ∀ s ∈ Ioi (1 : ℝ), 0 < P s := fun s hs =>
  lt_of_lt_of_le (mul_pos (lam_pos hl) (sub_pos.2 hs)) (h.flux_ge hD hl s hs)

lemma Decaying.signs (h : Decaying l D χ Q) (hD : Profile D) (hl : 1 ≤ l) :
    ∀ s ∈ Ioi (1 : ℝ), 0 < χ s ∧ Q s < 0 := by
  have evχ : ∀ᶠ s in atTop, 0 < χ s := by
    filter_upwards [h.χ_top.eventually (lt_mem_nhds one_pos), eventually_gt_atTop 0] with s h1 h2
    exact pos_of_mul_pos_left h1 (by positivity)
  have evQ : ∀ᶠ s in atTop, Q s < 0 := by
    have : (-((l : ℝ) + 1)) < 0 := by have : (0 : ℝ) ≤ l := l.cast_nonneg
                                      linarith
    filter_upwards [h.Q_top.eventually (gt_mem_nhds this), eventually_gt_atTop 0] with s h1 h2
    by_contra hq
    push Not at hq
    have : 0 ≤ Q s * s ^ l := by positivity
    linarith
  have lim0 : Tendsto (fun s => χ s * Q s) atTop (𝓝 0) := by
    have h3 : Tendsto (fun s : ℝ => (s ^ (2 * l + 1))⁻¹) atTop (𝓝 0) :=
      (tendsto_pow_atTop (by omega)).inv_tendsto_atTop
    have := (h.χ_top.mul h.Q_top).mul h3
    simp only [mul_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with s hs
    have : s ^ (2 * l + 1) = s ^ (l + 1) * s ^ l := by ring
    rw [this]; field_simp
  have hE : ∀ s ∈ Ioi (1 : ℝ), χ s * Q s ≤ 0 := fun s hs =>
    le_of_mono (f := fun s => χ s * Q s) (h.mul_mono hD hl) lim0 hs
  have hsq : MonotoneOn (fun s => -(χ s * χ s)) (Ioi 1) := by
    refine mono_of_hasDerivAt (fun s hs => ((h.dφ s hs).mul (h.dφ s hs)).neg) fun s hs => ?_
    have h1 := hD.pos s hs
    have e : -(Q s / D s * χ s + χ s * (Q s / D s)) = 2 * (-(χ s * Q s)) / D s := by ring
    rw [e]; have : 0 ≤ -(χ s * Q s) := by linarith [hE s hs]
    positivity
  have hne : ∀ s ∈ Ioi (1 : ℝ), χ s ≠ 0 := by
    intro s hs h0
    obtain ⟨t, ht, hts⟩ := (evχ.and (eventually_ge_atTop s)).exists
    have := hsq hs (gt_one hs hts) hts
    simp only [h0] at this
    nlinarith
  have hpos : ∀ s ∈ Ioi (1 : ℝ), 0 < χ s := by
    intro s hs
    by_contra hneg
    push Not at hneg
    obtain ⟨t, ht, hts⟩ := (evχ.and (eventually_ge_atTop s)).exists
    have hc : ContinuousOn χ (Icc s t) := fun x hx =>
      (h.dφ x (gt_one hs hx.1)).continuousAt.continuousWithinAt
    obtain ⟨x, hx, hx0⟩ := intermediate_value_Icc hts hc ⟨hneg, ht.le⟩
    exact hne x (gt_one hs hx.1) hx0
  have hQm : MonotoneOn Q (Ioi 1) := mono_of_hasDerivAt h.dP fun s hs =>
    (mul_pos (lam_pos hl) (hpos s hs)).le
  intro s hs
  refine ⟨hpos s hs, ?_⟩
  obtain ⟨t, ht, hts⟩ := (evQ.and (eventually_ge_atTop s)).exists
  exact lt_of_le_of_lt (hQm hs (gt_one hs hts) hts) ht

end signs

/-! ### The bracket `P₁ χ₂ - φ₁ Q₂` -/

section bracket
variable {l : ℕ} {D₁ D₂ φ₁ P₁ φ₂ P₂ χ Q : ℝ → ℝ} {A₁ A₂ : ℝ}

lemma bracket_deriv (h1 : Solves l D₁ φ₁ P₁) (h2 : Solves l D₂ χ Q)
    (hD1 : Profile D₁) (hD2 : Profile D₂) :
    ∀ s ∈ Ioi (1 : ℝ), HasDerivAt (fun s => P₁ s * χ s - φ₁ s * Q s)
      ((D₁ s - D₂ s) * (P₁ s / D₁ s) * (Q s / D₂ s)) s := by
  intro s hs
  have a := (hD1.pos s hs).ne'
  have b := (hD2.pos s hs).ne'
  convert ((h1.dP s hs).mul (h2.dφ s hs)).sub ((h1.dφ s hs).mul (h2.dP s hs)) using 1
  field_simp
  ring

lemma bracket_top (h1 : Regular l D₁ φ₁ P₁ A₁) (h2 : Decaying l D₂ χ Q) :
    Tendsto (fun s => P₁ s * χ s - φ₁ s * Q s) atTop (𝓝 ((2 * l + 1) * A₁)) := by
  have := (h1.P_top.mul h2.χ_top).sub (h1.φ_top.mul h2.Q_top)
  have e : (l : ℝ) * A₁ * 1 - A₁ * -(l + 1) = (2 * l + 1) * A₁ := by ring
  rw [e] at this
  refine this.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with s hs
  field_simp

/-- The Wronskian of the two solutions for one profile. -/
lemma wronskian (h1 : Regular l D₂ φ₂ P₂ A₂) (h2 : Decaying l D₂ χ Q) (hD2 : Profile D₂) :
    ∀ s ∈ Ioi (1 : ℝ), P₂ s * χ s - φ₂ s * Q s = (2 * l + 1) * A₂ := by
  have hd := bracket_deriv h1.toSolves h2.toSolves hD2 hD2
  have m1 := mono_of_hasDerivAt hd (fun s _ => by simp)
  have m2 := mono_of_hasDerivAt (fun s hs => (hd s hs).neg) (fun s _ => by simp)
  have ht := bracket_top h1 h2
  intro s hs
  have a := le_of_mono m1 ht hs
  have b := le_of_mono m2 ht.neg hs
  simp only [Pi.neg_apply] at b
  linarith

/-- Near the horizon the flux of a regular solution beats the logarithm in `χ`. -/
lemma flux_mul_tendsto (h1 : Regular l D₁ φ₁ P₁ A₁) (h : Regular l D₂ φ₂ P₂ A₂)
    (h2 : Decaying l D₂ χ Q) (hD1 : Profile D₁) (hD2 : Profile D₂) (hl : 1 ≤ l) :
    Tendsto (fun s => P₁ s * χ s) (𝓝[>] 1) (𝓝 0) := by
  obtain ⟨c, hc, b, hb, hlin⟩ := hD2.lin
  set w := (2 * (l : ℝ) + 1) * A₂ with hw
  have hL := lam_pos hl
  have sg := h2.signs hD2 hl
  have hQ : ∀ s ∈ Ioi (1 : ℝ), -Q s ≤ w := by
    intro s hs
    have e := wronskian h h2 hD2 s hs
    have a := h.one_le hD2 hl s hs
    have p := h.flux_pos hD2 hl s hs
    obtain ⟨x, q⟩ := sg s hs
    nlinarith [mul_pos p x, mul_nonneg (sub_nonneg.2 a) (neg_nonneg.2 q.le)]
  have hwpos : 0 < w := lt_of_lt_of_le (neg_pos.2 (sg b hb).2) (hQ b hb)
  -- `χ` grows at most logarithmically
  have hχ : ∀ s ∈ Ioo 1 b, χ s ≤ χ b + w / c * Real.log (b - 1) - w / c * Real.log (s - 1) := by
    intro s hs
    have hm : MonotoneOn (fun s => χ s + w / c * Real.log (s - 1)) (Icc s b) := by
      have hd : ∀ x ∈ Icc s b, HasDerivAt (fun s => χ s + w / c * Real.log (s - 1))
          (Q x / D₂ x + w / c * (1 / (x - 1))) x := by
        intro x hx
        have hx1 : 1 < x := lt_of_lt_of_le hs.1 hx.1
        exact (h2.dφ x hx1).add
          ((((hasDerivAt_id x).sub_const 1).log (sub_pos.2 hx1).ne').const_mul _)
      refine monotoneOn_of_deriv_nonneg (convex_Icc s b)
        (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
        (fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt) ?_
      intro x hx
      have hx := interior_subset hx
      have hx1 : 1 < x := lt_of_lt_of_le hs.1 hx.1
      rw [(hd x hx).deriv]
      have y : 0 < x - 1 := sub_pos.2 hx1
      have hD := hD2.pos x hx1
      have h3 : -Q x / D₂ x ≤ w / (c * (x - 1)) :=
        div_le_div₀ hwpos.le (hQ x hx1) (by positivity) (hlin x ⟨hx1, hx.2⟩)
      have e : w / c * (1 / (x - 1)) = w / (c * (x - 1)) := by field_simp
      rw [e]; rw [neg_div] at h3; linarith
    have := hm ⟨le_rfl, hs.2.le⟩ ⟨hs.2.le, le_rfl⟩ hs.2.le
    simp only at this
    linarith
  -- the flux is at most linear
  have hP : ∀ s ∈ Ioo 1 b, P₁ s ≤ lam l * φ₁ b * (s - 1) := by
    have hφm : MonotoneOn φ₁ (Ioi 1) := mono_of_hasDerivAt h1.dφ fun s hs =>
      (div_pos (h1.flux_pos hD1 hl s hs) (hD1.pos s hs)).le
    intro s hs
    have hbd : ∀ t ∈ Ioo 1 s, P₁ s - P₁ t ≤ lam l * φ₁ b * (s - t) := by
      intro t ht
      have hcv : ∀ x ∈ Icc t s, 1 < x := fun x hx => lt_of_lt_of_le ht.1 hx.1
      refine (convex_Icc t s).image_sub_le_mul_sub_of_deriv_le
        (fun x hx => (h1.dP x (hcv x hx)).continuousAt.continuousWithinAt)
        (fun x hx => (h1.dP x (hcv x (interior_subset hx))).differentiableAt.differentiableWithinAt)
        ?_ t ⟨le_rfl, ht.2.le⟩ s ⟨ht.2.le, le_rfl⟩ ht.2.le
      intro x hx
      have hx := interior_subset hx
      rw [(h1.dP x (hcv x hx)).deriv]
      exact mul_le_mul_of_nonneg_left (hφm (hcv x hx) hb (hx.2.trans hs.2.le)) hL.le
    have l1 : Tendsto (fun t => P₁ s - P₁ t) (𝓝[>] 1) (𝓝 (P₁ s - 0)) :=
      tendsto_const_nhds.sub h1.P_one
    have l2 : Tendsto (fun t : ℝ => lam l * φ₁ b * (s - t)) (𝓝[>] 1)
        (𝓝 (lam l * φ₁ b * (s - 1))) :=
      (by fun_prop : Continuous fun t : ℝ => lam l * φ₁ b * (s - t)).continuousAt.tendsto.mono_left
        nhdsWithin_le_nhds
    have := le_of_tendsto_of_tendsto l1 l2 (by
      filter_upwards [Ioo_mem_nhdsGT hs.1] with t ht using hbd t ht)
    simpa using this
  -- squeeze
  have sh : Tendsto (fun s : ℝ => s - 1) (𝓝[>] 1) (𝓝[>] 0) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · have : Tendsto (fun s : ℝ => s - 1) (𝓝 1) (𝓝 (1 - 1)) :=
        (by fun_prop : Continuous fun s : ℝ => s - 1).continuousAt.tendsto
      rw [sub_self] at this; exact this.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with s hs using mem_Ioi.2 (sub_pos.2 (mem_Ioi.1 hs))
  have lg : Tendsto (fun s : ℝ => Real.log (s - 1) * (s - 1)) (𝓝[>] 1) (𝓝 0) := by
    have := (tendsto_log_mul_rpow_nhdsGT_zero (r := 1) one_pos).comp sh
    simpa [Function.comp_def] using this
  have up : Tendsto (fun s : ℝ => lam l * φ₁ b * ((χ b + w / c * Real.log (b - 1)) * (s - 1)
      - w / c * (Real.log (s - 1) * (s - 1)))) (𝓝[>] 1) (𝓝 0) := by
    have s0 : Tendsto (fun s : ℝ => s - 1) (𝓝[>] 1) (𝓝 0) := sh.mono_right nhdsWithin_le_nhds
    simpa using ((s0.const_mul (χ b + w / c * Real.log (b - 1))).sub
      (lg.const_mul (w / c))).const_mul (lam l * φ₁ b)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds up ?_ ?_
  · filter_upwards [self_mem_nhdsWithin] with s hs
    exact (mul_pos (h1.flux_pos hD1 hl s hs) (sg s hs).1).le
  · filter_upwards [Ioo_mem_nhdsGT hb] with s hs
    have k1 := hP s hs
    have k2 := hχ s hs
    have k3 := (sg s hs.1).1
    have k4 := h1.flux_pos hD1 hl s hs.1
    calc P₁ s * χ s ≤ (lam l * φ₁ b * (s - 1)) *
          (χ b + w / c * Real.log (b - 1) - w / c * Real.log (s - 1)) :=
          mul_le_mul k1 k2 k3.le (k4.le.trans k1)
      _ = _ := by ring

lemma bracket_one (h1 : Regular l D₁ φ₁ P₁ A₁) (h : Regular l D₂ φ₂ P₂ A₂)
    (h2 : Decaying l D₂ χ Q) (hD1 : Profile D₁) (hD2 : Profile D₂) (hl : 1 ≤ l) :
    Tendsto (fun s => P₁ s * χ s - φ₁ s * Q s) (𝓝[>] 1) (𝓝 ((2 * l + 1) * A₂)) := by
  have a := flux_mul_tendsto h1 h h2 hD1 hD2 hl
  have b := flux_mul_tendsto h h h2 hD2 hD2 hl
  have hq : Tendsto Q (𝓝[>] 1) (𝓝 (-((2 * l + 1) * A₂))) := by
    have := (b.sub_const ((2 * (l : ℝ) + 1) * A₂)).div h.φ_one one_ne_zero
    rw [zero_sub, div_one] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have e := wronskian h h2 hD2 s hs
    have p := h.one_le hD2 hl s hs
    simp only [Pi.div_apply]
    rw [div_eq_iff (by linarith)]
    linarith
  have := a.sub (h1.φ_one.mul hq)
  simpa using this

/-- **Theorem 3, the identity (4).** -/
theorem comparison_identity (h1 : Regular l D₁ φ₁ P₁ A₁) (h : Regular l D₂ φ₂ P₂ A₂)
    (h2 : Decaying l D₂ χ Q) (hD1 : Profile D₁) (hD2 : Profile D₂) (hl : 1 ≤ l)
    (hint : IntegrableOn (fun s => (D₁ s - D₂ s) * (P₁ s / D₁ s) * (Q s / D₂ s)) (Ioi 1)) :
    (2 * l + 1) * (A₁ - A₂) = ∫ s in Ioi 1, (D₁ s - D₂ s) * (P₁ s / D₁ s) * (Q s / D₂ s) := by
  set B : ℝ → ℝ := fun s => P₁ s * χ s - φ₁ s * Q s with hB
  set g := Function.update B 1 ((2 * l + 1) * A₂) with hg
  have ne : ∀ s ∈ Ioi (1 : ℝ), g =ᶠ[𝓝 s] B := fun s hs => by
    filter_upwards [Ioi_mem_nhds (mem_Ioi.1 hs)] with x hx
    exact Function.update_of_ne (ne_of_gt hx) _ _
  have hcont : ContinuousWithinAt g (Ici 1) 1 := by
    rw [continuousWithinAt_update_same]
    simpa using bracket_one h1 h h2 hD1 hD2 hl
  have htop : Tendsto g atTop (𝓝 ((2 * l + 1) * A₁)) := by
    refine (bracket_top h1 h2).congr' ?_
    filter_upwards [eventually_gt_atTop 1] with s hs
    exact (Function.update_of_ne (f := B) (ne_of_gt hs) _).symm
  rw [integral_Ioi_of_hasDerivAt_of_tendsto hcont
    (fun s hs => (bracket_deriv h1.toSolves h2.toSolves hD1 hD2 s hs).congr_of_eventuallyEq
      (ne s hs)) hint htop]
  simp [hg]; ring

/-- **Theorem 3, monotonicity.** A larger profile has a smaller amplitude, strictly. -/
theorem amplitude_lt (h1 : Regular l D₁ φ₁ P₁ A₁) (h : Regular l D₂ φ₂ P₂ A₂)
    (h2 : Decaying l D₂ χ Q) (hD1 : Profile D₁) (hD2 : Profile D₂) (hl : 1 ≤ l)
    (hle : ∀ s ∈ Ioi (1 : ℝ), D₂ s ≤ D₁ s) (hne : ∃ s ∈ Ioi (1 : ℝ), D₂ s ≠ D₁ s) :
    A₁ < A₂ := by
  have hd := bracket_deriv h1.toSolves h2.toSolves hD1 hD2
  have hsg : ∀ s ∈ Ioi (1 : ℝ), 0 < (P₁ s / D₁ s) * (-(Q s / D₂ s)) := fun s hs =>
    mul_pos (div_pos (h1.flux_pos hD1 hl s hs) (hD1.pos s hs))
      (neg_pos.2 (div_neg_of_neg_of_pos (h2.signs hD2 hl s hs).2 (hD2.pos s hs)))
  have m := mono_of_hasDerivAt (fun s hs => (hd s hs).neg) (fun s hs => by
    have := mul_nonneg (sub_nonneg.2 (hle s hs)) (hsg s hs).le
    linarith)
  have b1 := (bracket_one h1 h h2 hD1 hD2 hl).neg
  have bt := (bracket_top h1 h2).neg
  have hl0 : (0 : ℝ) < 2 * l + 1 := by positivity
  have key : ∀ s ∈ Ioi (1 : ℝ), -((2 * (l : ℝ) + 1) * A₂) ≤ -(P₁ s * χ s - φ₁ s * Q s) ∧
      -(P₁ s * χ s - φ₁ s * Q s) ≤ -((2 * (l : ℝ) + 1) * A₁) := fun s hs =>
    ⟨ge_of_mono (f := fun s => -(P₁ s * χ s - φ₁ s * Q s)) m b1 hs,
      le_of_mono (f := fun s => -(P₁ s * χ s - φ₁ s * Q s)) m bt hs⟩
  have hle' : A₁ ≤ A₂ := by
    have := key 2 (by norm_num)
    nlinarith [this.1.trans this.2]
  refine lt_of_le_of_ne hle' fun heq => ?_
  obtain ⟨s, hs, hsne⟩ := hne
  have hconst : (fun s => P₁ s * χ s - φ₁ s * Q s) =ᶠ[𝓝 s] fun _ => (2 * (l : ℝ) + 1) * A₂ := by
    filter_upwards [Ioi_mem_nhds (mem_Ioi.1 hs)] with x hx
    have := key x hx
    rw [heq] at this
    linarith [this.1, this.2]
  have h0 := (hd s hs).unique ((hasDerivAt_const s _).congr_of_eventuallyEq hconst)
  have : 0 < (D₁ s - D₂ s) * ((P₁ s / D₁ s) * (-(Q s / D₂ s))) :=
    mul_pos (sub_pos.2 (lt_of_le_of_ne (hle s hs) hsne)) (hsg s hs)
  linarith

end bracket

end Absorption
