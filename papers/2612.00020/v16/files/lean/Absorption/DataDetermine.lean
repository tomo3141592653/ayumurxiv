import Absorption.BorgMarchenko

/-!
# Step 1 of the uniqueness proof: the data determine `c`, `d` and `F`

A bounded analytic function in the right half plane whose zeros `a i > 0` have `∑ 1 / a i = ∞`
vanishes. The zeros are divided out one at a time with the Schwarz lemma.
-/

open Set Filter Topology Complex

namespace Absorption

/-- The half plane `re z > 0`. -/
def RH : Set ℂ := {z | 0 < z.re}

lemma isOpen_RH : IsOpen RH := isOpen_lt continuous_const continuous_re

lemma add_ne {a : ℝ} (ha : 0 < a) {z : ℂ} (hz : z ∈ RH) : z + a ≠ 0 := by
  intro h
  have h1 := congrArg re h
  have hz : 0 < z.re := hz
  simp at h1; linarith

lemma cayley_lt {a : ℝ} (ha : 0 < a) {z : ℂ} (hz : z ∈ RH) : ‖(z - a) / (z + a)‖ < 1 := by
  have hz' : 0 < z.re := hz
  rw [norm_div, div_lt_one (norm_pos_iff.2 (add_ne ha hz))]
  refine lt_of_pow_lt_pow_left₀ 2 (norm_nonneg _) ?_
  rw [← normSq_eq_norm_sq, ← normSq_eq_norm_sq, normSq_apply, normSq_apply]
  simp
  nlinarith [mul_pos ha hz']

/-- Schwarz lemma in the half plane. -/
lemma schwarz_half {g : ℂ → ℂ} {M a : ℝ} (hg : DifferentiableOn ℂ g RH)
    (hM : ∀ z ∈ RH, ‖g z‖ ≤ M) (ha : 0 < a) (h0 : g a = 0) :
    ∀ z ∈ RH, ‖g z‖ ≤ M * ‖(z - a) / (z + a)‖ := by
  have ha' : (a : ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  have ne1 : ∀ w ∈ Metric.ball (0 : ℂ) 1, 1 - w ≠ 0 := by
    intro w hw h
    have : w = 1 := (sub_eq_zero.1 h).symm
    simp [this] at hw
  have map : MapsTo (fun w : ℂ => a * ((1 + w) / (1 - w))) (Metric.ball 0 1) RH := by
    intro w hw
    have hw' : normSq w < 1 := by
      rw [normSq_eq_norm_sq]
      have := mem_ball_zero_iff.1 hw
      nlinarith [norm_nonneg w]
    have p : 0 < normSq (1 - w) := normSq_pos.2 (ne1 w hw)
    have e : ((1 + w) / (1 - w)).re = (1 - normSq w) / normSq (1 - w) := by
      rw [div_re, normSq_apply w]; field_simp; simp; ring
    change 0 < ((a : ℂ) * ((1 + w) / (1 - w))).re
    rw [re_ofReal_mul, e]
    exact mul_pos ha (div_pos (by linarith) p)
  have dG : DifferentiableOn ℂ (fun w : ℂ => g (a * ((1 + w) / (1 - w)))) (Metric.ball 0 1) := by
    refine hg.comp (fun w hw => ?_) map
    exact (((differentiableAt_id.const_add 1).div (differentiableAt_id.const_sub 1)
      (ne1 w hw)).const_mul _).differentiableWithinAt
  have G0 : g (a * ((1 + 0) / (1 - 0))) = 0 := by simpa using h0
  intro z hz
  have hn := add_ne ha hz
  have k := dist_le_div_mul_dist_of_mapsTo_ball (R₂ := M) dG
    (fun w hw => by
      simp only [G0]; exact mem_closedBall_zero_iff.2 (hM _ (map hw)))
    (mem_ball_zero_iff.2 (cayley_lt ha hz))
  have e : (a : ℂ) * ((1 + (z - a) / (z + a)) / (1 - (z - a) / (z + a))) = z := by
    have h1 : 1 + (z - a) / (z + a) = 2 * z / (z + a) := by field_simp; ring
    have h2 : 1 - (z - a) / (z + a) = 2 * a / (z + a) := by field_simp; ring
    rw [h1, h2]; field_simp
  simp only [e, G0, dist_zero_right, div_one] at k
  exact k

/-- Dividing out finitely many zeros. -/
lemma finite_blaschke {M : ℝ} (S : Finset ℝ) : ∀ g : ℂ → ℂ, DifferentiableOn ℂ g RH →
    (∀ z ∈ RH, ‖g z‖ ≤ M) → (∀ a ∈ S, 0 < a ∧ g a = 0) →
    ∀ z ∈ RH, ‖g z‖ ≤ M * ∏ a ∈ S, ‖(z - a) / (z + a)‖ := by
  classical
  induction S using Finset.induction_on with
  | empty => intro g _ hM _ z hz; simpa using hM z hz
  | insert a S haS ih =>
    intro g hg hM hS z hz
    obtain ⟨ha, h0⟩ := hS a (Finset.mem_insert_self _ _)
    have haR : (a : ℂ) ∈ RH := by simpa [RH] using ha
    have nb := isOpen_RH.mem_nhds haR
    let h : ℂ → ℂ := fun z => dslope g a z * (z + a)
    have h_ne : ∀ w ∈ RH, w ≠ a → h w = g w / ((w - a) / (w + a)) := by
      intro w hw hne
      have := add_ne ha hw
      have := sub_ne_zero.2 hne
      simp only [h, dslope_of_ne _ hne, slope_def_field, h0]
      field_simp; ring
    have dh : DifferentiableOn ℂ h RH :=
      ((differentiableOn_dslope nb).2 hg).mul (differentiableOn_id.add_const _)
    have b_ne : ∀ w ∈ RH, w ≠ a → ‖h w‖ ≤ M := by
      intro w hw hne
      have p : 0 < ‖(w - a) / (w + a)‖ :=
        norm_pos_iff.2 (div_ne_zero (sub_ne_zero.2 hne) (add_ne ha hw))
      rw [h_ne w hw hne, norm_div, div_le_iff₀ p]
      exact schwarz_half hg hM ha h0 w hw
    have bh : ∀ w ∈ RH, ‖h w‖ ≤ M := by
      intro w hw
      by_cases hne : w = a
      · subst hne
        have t : Tendsto (fun w => ‖h w‖) (𝓝[≠] (a : ℂ)) (𝓝 ‖h a‖) :=
          (dh.differentiableAt nb).continuousAt.norm.tendsto.mono_left nhdsWithin_le_nhds
        refine le_of_tendsto t ?_
        filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds nb] with w h1 h2
        exact b_ne w h2 h1
      · exact b_ne w hw hne
    have zh : ∀ b ∈ S, 0 < b ∧ h b = 0 := by
      intro b hb
      obtain ⟨hb0, hgb⟩ := hS b (Finset.mem_insert_of_mem hb)
      have hne : (b : ℂ) ≠ a := by
        intro e; exact haS (by rwa [← ofReal_injective e])
      refine ⟨hb0, ?_⟩
      rw [h_ne b (by simpa [RH] using hb0) hne, hgb, zero_div]
    have k := ih h dh bh zh z hz
    rw [Finset.prod_insert haS]
    by_cases hne : z = a
    · rw [hne, h0]; simp
    · have q : (z - a) / (z + a) ≠ 0 := div_ne_zero (sub_ne_zero.2 hne) (add_ne ha hz)
      have e : g z = h z * ((z - a) / (z + a)) := by
        rw [h_ne z hz hne, div_mul_cancel₀ _ q]
      rw [e, norm_mul]
      calc _ ≤ (M * ∏ b ∈ S, ‖(z - b) / (z + b)‖) * ‖(z - a) / (z + a)‖ :=
            mul_le_mul_of_nonneg_right k (norm_nonneg _)
        _ = _ := by ring

lemma factor_le {x a : ℝ} (hx : 0 < x) (h : x ≤ a) :
    ‖((x : ℂ) - a) / (x + a)‖ ≤ Real.exp (-(x * (1 / a))) := by
  have ha : 0 < a := lt_of_lt_of_le hx h
  have e : ((x : ℂ) - a) / (x + a) = (((x - a) / (x + a) : ℝ) : ℂ) := by push_cast; rfl
  rw [e, norm_real, Real.norm_eq_abs, abs_div, abs_of_nonpos (by linarith : x - a ≤ 0),
    abs_of_pos (by linarith : 0 < x + a)]
  refine le_trans ?_ (Real.add_one_le_exp _)
  rw [div_le_iff₀ (by linarith)]
  have : (-(x * (1 / a)) + 1) * (x + a) - -(x - a) = x * (a - x) / a := by field_simp; ring
  have : 0 ≤ x * (a - x) / a := by
    have := sub_nonneg.2 h
    positivity
  linarith

/-- **Blaschke condition** (for zeros on the positive axis, away from `0`). -/
theorem zero_of_zeros {ι : Type*} {g : ℂ → ℂ} {M δ : ℝ} {a : ι → ℝ}
    (hg : DifferentiableOn ℂ g RH) (hM : ∀ z ∈ RH, ‖g z‖ ≤ M) (inj : Function.Injective a)
    (hδ : 0 < δ) (ha : ∀ i, δ ≤ a i) (h0 : ∀ i, g (a i) = 0)
    (div : ¬ Summable fun i => 1 / a i) : ∀ z ∈ RH, g z = 0 := by
  classical
  have small : ∀ x : ℝ, 0 < x → x ≤ δ → g x = 0 := by
    intro x hx hxδ
    by_contra hne
    have hp : 0 < ‖g x‖ := norm_pos_iff.2 hne
    have hxR : (x : ℂ) ∈ RH := by simpa [RH] using hx
    have hMp : 0 < M := lt_of_lt_of_le hp (hM _ hxR)
    refine div (summable_of_sum_le (c := Real.log (M / ‖g x‖) / x)
      (fun i => (one_div_pos.2 (lt_of_lt_of_le hδ (ha i))).le) fun S => ?_)
    have k := finite_blaschke (S.map ⟨a, inj⟩) g hg hM (by
      intro b hb
      obtain ⟨i, _, rfl⟩ := Finset.mem_map.1 hb
      exact ⟨lt_of_lt_of_le hδ (ha i), h0 i⟩) x hxR
    rw [Finset.prod_map] at k
    have k2 : ∏ i ∈ S, ‖((x : ℂ) - a i) / (x + a i)‖ ≤ Real.exp (-(x * ∑ i ∈ S, 1 / a i)) := by
      rw [Finset.mul_sum, ← Finset.sum_neg_distrib, Real.exp_sum]
      gcongr with i _
      exact factor_le hx (hxδ.trans (ha i))
    have k3 := k.trans (mul_le_mul_of_nonneg_left k2 hMp.le)
    rw [le_div_iff₀ hx, Real.le_log_iff_exp_le (div_pos hMp hp), le_div_iff₀ hp]
    rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _)] at k3
    rw [mul_comm (∑ i ∈ S, 1 / a i) x, mul_comm]; exact k3
  have an : AnalyticOnNhd ℂ g RH := hg.analyticOnNhd isOpen_RH
  have conv : IsPreconnected RH := (convex_halfSpace_re_gt 0).isPreconnected
  have zR : ((δ / 2 : ℝ) : ℂ) ∈ RH := by simp only [RH, mem_ofPred_eq, ofReal_re]; positivity
  refine an.eqOn_zero_of_preconnected_of_frequently_eq_zero conv zR ?_
  have t : Tendsto (fun x : ℝ => (x : ℂ)) (𝓝[≠] (δ / 2)) (𝓝[≠] ((δ / 2 : ℝ) : ℂ)) :=
    tendsto_nhdsWithin_iff.2 ⟨(continuous_ofReal.tendsto _).mono_left nhdsWithin_le_nhds, by
      filter_upwards [self_mem_nhdsWithin] with x hx h
      exact hx (ofReal_injective h)⟩
  refine t.frequently (Eventually.frequently ?_)
  filter_upwards [nhdsWithin_le_nhds (Ioo_mem_nhds (by positivity : (0 : ℝ) < δ / 2)
    (by linarith : δ / 2 < δ))] with x hx
  exact small x hx.1 hx.2.le

/-- The amplitude as a function of `κ`, equation (AF): `A = √(d/2) e^{c κ} F / (2 κ)`. -/
noncomputable def amp (d c : ℝ) (F : ℂ → ℂ) (κ : ℂ) : ℂ :=
  (√(d / 2) : ℝ) * exp (c * κ) * F κ / (2 * κ)

/-- **Step 1.** If the amplitudes agree at `κ = ℓ + 1/2` for `ℓ` in a set `L` with
`∑_L 1/ℓ = ∞`, then `c`, `d` and `F` agree. Used of `F`: analyticity, a linear bound, and
`F(κ) / √κ → C₀ ≠ 0` for real `κ → ∞`. -/
theorem data_determine {F₁ F₂ : ℂ → ℂ} {c₁ c₂ d₁ d₂ : ℝ} {C₀ : ℂ} {L : Set ℕ}
    (hd₁ : 0 < d₁) (hd₂ : 0 < d₂) (hF₁ : DifferentiableOn ℂ F₁ HP) (hF₂ : DifferentiableOn ℂ F₂ HP)
    (b₁ : ∃ C, ∀ κ : ℂ, 1 / 4 < κ.re → ‖F₁ κ‖ ≤ C * ‖κ‖)
    (b₂ : ∃ C, ∀ κ : ℂ, 1 / 4 < κ.re → ‖F₂ κ‖ ≤ C * ‖κ‖)
    (hC₀ : C₀ ≠ 0)
    (l₁ : Tendsto (fun t : ℝ => F₁ t / (√t : ℝ)) atTop (𝓝 C₀))
    (l₂ : Tendsto (fun t : ℝ => F₂ t / (√t : ℝ)) atTop (𝓝 C₀))
    (hL : ¬ Summable fun l : L => 1 / ((l : ℕ) : ℝ))
    (h : ∀ l ∈ L, amp d₁ c₁ F₁ ((l : ℂ) + 1 / 2) = amp d₂ c₂ F₂ ((l : ℂ) + 1 / 2)) :
    c₁ = c₂ ∧ d₁ = d₂ ∧ ∀ κ ∈ HP, F₁ κ = F₂ κ := by
  -- the bounded function, shifted by `1/4`
  set m := max c₁ c₂ with hm
  let g : ℂ → ℂ := fun z =>
    exp (-(m * (z + 1 / 4))) * (amp d₁ c₁ F₁ (z + 1 / 4) - amp d₂ c₂ F₂ (z + 1 / 4))
  have sre : ∀ z : ℂ, (z + 1 / 4).re = z.re + 1 / 4 := fun z => by
    rw [add_re]; norm_num
  have shift : ∀ z ∈ RH, 1 / 4 < (z + 1 / 4).re := fun z hz => by
    have : 0 < z.re := hz
    rw [sre]; linarith
  have sHP : ∀ κ : ℂ, 1 / 4 < κ.re → κ ∈ HP ∧ κ ≠ 0 := fun κ h => by
    refine ⟨by simp only [HP, mem_ofPred_eq]; linarith, ?_⟩
    rintro rfl; norm_num at h
  have dA : ∀ (d c : ℝ) (F : ℂ → ℂ), DifferentiableOn ℂ F HP →
      ∀ κ : ℂ, 1 / 4 < κ.re → DifferentiableAt ℂ (amp d c F) κ := by
    intro d c F hF κ hκ
    have := hF.differentiableAt (isOpen_HP.mem_nhds (sHP κ hκ).1)
    have := (sHP κ hκ).2
    unfold amp
    fun_prop (disch := simpa using this)
  have dg : DifferentiableOn ℂ g RH := by
    intro z hz
    have s : DifferentiableAt ℂ (fun z : ℂ => z + 1 / 4) z := by fun_prop
    have a1 := (dA d₁ c₁ F₁ hF₁ _ (shift z hz)).comp z s
    have a2 := (dA d₂ c₂ F₂ hF₂ _ (shift z hz)).comp z s
    have e : DifferentiableAt ℂ (fun z : ℂ => exp (-(m * (z + 1 / 4)))) z := by fun_prop
    exact (e.mul (a1.sub a2)).differentiableWithinAt
  have bA : ∀ (d c : ℝ) (F : ℂ → ℂ), c ≤ m → (∃ C, ∀ κ : ℂ, 1 / 4 < κ.re → ‖F κ‖ ≤ C * ‖κ‖) →
      ∃ B, ∀ κ : ℂ, 1 / 4 < κ.re → ‖exp (-(m * κ)) * amp d c F κ‖ ≤ B := by
    rintro d c F hc ⟨C, hC⟩
    refine ⟨√(d / 2) * C / 2, fun κ hκ => ?_⟩
    have k0 : 0 < ‖κ‖ := norm_pos_iff.2 (sHP κ hκ).2
    have e : exp (-(m * κ)) * amp d c F κ
        = (√(d / 2) : ℝ) * exp (((c - m : ℝ) : ℂ) * κ) * F κ / (2 * κ) := by
      have : exp (((c - m : ℝ) : ℂ) * κ) = exp (-(m * κ)) * exp (c * κ) := by
        rw [← exp_add]; congr 1; push_cast; ring
      rw [this, amp]; ring
    have n1 : ‖exp (((c - m : ℝ) : ℂ) * κ)‖ ≤ 1 := by
      rw [norm_exp, re_ofReal_mul, Real.exp_le_one_iff]
      exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
    rw [e, norm_div, norm_mul, norm_mul, norm_mul, norm_real, Real.norm_of_nonneg (Real.sqrt_nonneg _),
      RCLike.norm_ofNat, div_le_iff₀ (by positivity)]
    calc √(d / 2) * ‖exp (((c - m : ℝ) : ℂ) * κ)‖ * ‖F κ‖
        ≤ √(d / 2) * 1 * (C * ‖κ‖) := by
          gcongr
          exact hC κ hκ
      _ = _ := by ring
  obtain ⟨B₁, hB₁⟩ := bA d₁ c₁ F₁ (le_max_left _ _) b₁
  obtain ⟨B₂, hB₂⟩ := bA d₂ c₂ F₂ (le_max_right _ _) b₂
  have bg : ∀ z ∈ RH, ‖g z‖ ≤ B₁ + B₂ := fun z hz => by
    simp only [g, mul_sub]
    exact (norm_sub_le _ _).trans (add_le_add (hB₁ _ (shift z hz)) (hB₂ _ (shift z hz)))
  have g0 : ∀ z ∈ RH, g z = 0 := by
    refine zero_of_zeros (ι := L) (a := fun l => (l : ℕ) + 1 / 4) (δ := 1 / 4) dg bg ?_
      (by norm_num) (fun l => by have : (0 : ℝ) ≤ (l : ℕ) := Nat.cast_nonneg _
                                 linarith) ?_ ?_
    · intro x y hxy
      exact Subtype.ext (by exact_mod_cast (add_right_cancel hxy))
    · intro l
      have e : (((l : ℕ) + 1 / 4 : ℝ) : ℂ) + 1 / 4 = ((l : ℕ) : ℂ) + 1 / 2 := by push_cast; ring
      simp only [g, e, h l l.2, sub_self, mul_zero]
    · intro hs
      refine hL (Summable.of_nonneg_of_le (fun l => by positivity) (fun l => ?_) (hs.mul_left 2))
      by_cases hl : (l : ℕ) = 0
      · simp [hl]
      · have : (1 : ℝ) ≤ (l : ℕ) := by exact_mod_cast Nat.one_le_iff_ne_zero.2 hl
        rw [mul_one_div, div_le_div_iff₀ (by linarith) (by linarith)]
        linarith
  have Aeq : ∀ κ : ℂ, 1 / 4 < κ.re → amp d₁ c₁ F₁ κ = amp d₂ c₂ F₂ κ := by
    intro κ hκ
    have e : κ - 1 / 4 + 1 / 4 = κ := by ring
    have := g0 (κ - 1 / 4) (by
      have := sre (κ - 1 / 4)
      rw [e] at this
      simp only [RH, mem_ofPred_eq]; linarith)
    simp only [g, e] at this
    exact sub_eq_zero.1 ((mul_eq_zero.1 this).resolve_left (exp_ne_zero _))
  -- cancel `2 κ`
  have key : ∀ κ : ℂ, 1 / 4 < κ.re → (√(d₁ / 2) : ℝ) * exp (c₁ * κ) * F₁ κ
      = (√(d₂ / 2) : ℝ) * exp (c₂ * κ) * F₂ κ := by
    intro κ hκ
    have := Aeq κ hκ
    have h2 : 2 * κ ≠ 0 := mul_ne_zero two_ne_zero (sHP κ hκ).2
    simp only [amp] at this
    exact (div_left_inj₀ h2).1 this
  set r₁ := √(d₁ / 2) with hr₁
  set r₂ := √(d₂ / 2) with hr₂
  have p₁ : 0 < r₁ := Real.sqrt_pos.2 (by positivity)
  have p₂ : 0 < r₂ := Real.sqrt_pos.2 (by positivity)
  have hn : 0 < ‖C₀‖ := norm_pos_iff.2 hC₀
  have E : Tendsto (fun t : ℝ => Real.exp ((c₁ - c₂) * t)) atTop (𝓝 (r₂ / r₁)) := by
    have t := (l₂.norm.div l₁.norm hn.ne').const_mul (r₂ / r₁)
    rw [div_self hn.ne', mul_one] at t
    refine t.congr' ?_
    filter_upwards [eventually_gt_atTop (1 / 4), l₁.norm.eventually (lt_mem_nhds hn)] with x hx hF
    have hs : 0 < √x := Real.sqrt_pos.2 (by linarith)
    have k := congrArg norm (key x (by simpa using hx))
    simp only [norm_mul, norm_real, norm_exp, re_ofReal_mul, ofReal_re, Real.norm_of_nonneg p₁.le,
      Real.norm_of_nonneg p₂.le] at k
    simp only [Pi.div_apply, norm_div, norm_real, Real.norm_of_nonneg hs.le] at hF ⊢
    have hF1 : 0 < ‖F₁ x‖ := by
      rcases (norm_nonneg (F₁ x)).eq_or_lt with h | h
      · rw [← h, zero_div] at hF; exact absurd hF (lt_irrefl _)
      · exact h
    have ee : Real.exp ((c₁ - c₂) * x) = Real.exp (c₁ * x) / Real.exp (c₂ * x) := by
      rw [← Real.exp_sub]; congr 1; ring
    have q2 := Real.exp_pos (c₂ * x)
    rw [ee]
    generalize Real.exp (c₁ * x) = e₁ at k ⊢
    generalize Real.exp (c₂ * x) = e₂ at k q2 ⊢
    generalize ‖F₁ x‖ = n₁ at k hF1 ⊢
    generalize ‖F₂ x‖ = n₂ at k ⊢
    field_simp
    first | linear_combination k | linear_combination -k
  have hr : 0 < r₂ / r₁ := div_pos p₂ p₁
  have cc : c₁ = c₂ := by
    have s := E.comp (tendsto_atTop_add_const_right atTop (1 : ℝ) tendsto_id)
    have q := s.div E hr.ne'
    rw [div_self hr.ne'] at q
    have q' : Tendsto (fun _ : ℝ => Real.exp (c₁ - c₂)) atTop (𝓝 1) := by
      refine q.congr fun x => ?_
      simp only [Pi.div_apply, Function.comp_apply, id]
      rw [← Real.exp_sub]; congr 1; ring
    have := tendsto_nhds_unique q' tendsto_const_nhds
    have := Real.exp_eq_one_iff _ |>.1 this.symm
    linarith
  have rr : r₁ = r₂ := by
    rw [cc, sub_self] at E
    simp only [zero_mul, Real.exp_zero] at E
    have := tendsto_nhds_unique tendsto_const_nhds E
    rw [eq_div_iff p₁.ne', one_mul] at this; exact this
  have dd : d₁ = d₂ := by
    have := (Real.sqrt_inj (by positivity) (by positivity)).1 rr
    linarith
  refine ⟨cc, dd, ?_⟩
  have on : ∀ κ : ℂ, 1 / 4 < κ.re → F₁ κ = F₂ κ := by
    intro κ hκ
    have k := key κ hκ
    rw [rr, cc] at k
    exact mul_left_cancel₀ (mul_ne_zero (by exact_mod_cast p₂.ne') (exp_ne_zero _)) k
  have conv : IsPreconnected HP := (convex_halfSpace_re_gt _).isPreconnected
  have oneHP : (1 : ℂ) ∈ HP := (sHP 1 (by norm_num)).1
  refine (hF₁.analyticOnNhd isOpen_HP).eqOn_of_preconnected_of_eventuallyEq
    (hF₂.analyticOnNhd isOpen_HP) conv oneHP ?_
  have op : IsOpen {κ : ℂ | 1 / 4 < κ.re} := isOpen_lt continuous_const continuous_re
  filter_upwards [op.mem_nhds (show (1 / 4 : ℝ) < (1 : ℂ).re by norm_num)] with κ hκ
  exact on κ hκ

end Absorption
