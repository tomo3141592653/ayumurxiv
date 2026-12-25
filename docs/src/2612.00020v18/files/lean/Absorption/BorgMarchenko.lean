import Mathlib

/-!
# Step 2 of the uniqueness proof: the Borg–Marchenko argument

`N κ / F κ` is even in the strip `|re κ| < 1/2`, so it extends to an even function on `ℂ`; it has no
poles and decays, so it vanishes.
-/

open Set Filter Topology Complex Asymptotics

namespace Absorption

/-- The half plane `re κ > -1/2`. -/
def HP : Set ℂ := {κ | -(1 / 2 : ℝ) < κ.re}

lemma isOpen_HP : IsOpen HP := isOpen_lt continuous_const continuous_re

/-- The analytic core of Step 2. -/
theorem even_quotient_zero {N F : ℂ → ℂ}
    (hN : DifferentiableOn ℂ N HP) (hF : DifferentiableOn ℂ F HP)
    (even : ∀ κ ∈ HP, -κ ∈ HP → N κ * F (-κ) = N (-κ) * F κ)
    (F_right : ∀ κ : ℂ, 1 / 2 ≤ κ.re → F κ ≠ 0)
    (F_strip : ∀ κ ∈ HP, -κ ∈ HP → κ ≠ 0 → F κ = 0 → F (-κ) ≠ 0)
    (F_zero : F 0 = 0 → deriv F 0 ≠ 0)
    (decay : ∃ C R : ℝ, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ →
      F κ ≠ 0 ∧ ‖N κ‖ * ‖κ‖ ≤ C * ‖F κ‖) :
    ∀ κ ∈ HP, N κ = 0 := by
  classical
  have zHP : (0 : ℂ) ∈ HP := by simp [HP]
  have nHP : ∀ κ : ℂ, κ ∉ HP → 1 / 2 ≤ (-κ).re := fun κ h => by
    simp only [HP, mem_ofPred_eq, not_lt] at h; rw [neg_re]; linarith
  have rHP : ∀ κ : ℂ, 1 / 2 ≤ κ.re → κ ∈ HP := fun κ h => by
    simp only [HP, mem_ofPred_eq]; linarith
  -- the global function
  let Δ : ℂ → ℂ := fun κ => if κ ∈ HP ∧ F κ ≠ 0 then N κ / F κ else N (-κ) / F (-κ)
  have Δ1 : ∀ κ ∈ HP, F κ ≠ 0 → Δ κ = N κ / F κ := fun κ h h' => ite_eq_left ⟨h, h'⟩
  have Δ2 : ∀ κ : ℂ, -κ ∈ HP → F (-κ) ≠ 0 → Δ κ = N (-κ) / F (-κ) := by
    intro κ h h'
    by_cases hc : κ ∈ HP ∧ F κ ≠ 0
    · rw [Δ1 κ hc.1 hc.2, div_eq_div_iff hc.2 h']; exact even κ hc.1 h
    · exact ite_eq_right hc
  -- away from `0` one of the two quotients is regular
  have reg : ∀ κ : ℂ, κ ≠ 0 → (κ ∈ HP ∧ F κ ≠ 0) ∨ (-κ ∈ HP ∧ F (-κ) ≠ 0) := by
    intro κ h0
    by_cases h1 : κ ∈ HP
    · by_cases h2 : F κ = 0
      · right
        by_cases h3 : -κ ∈ HP
        · exact ⟨h3, F_strip κ h1 h3 h0 h2⟩
        · exact absurd h2 (F_right κ (by simpa using nHP (-κ) h3))
      · exact Or.inl ⟨h1, h2⟩
    · exact Or.inr ⟨rHP _ (nHP κ h1), F_right _ (nHP κ h1)⟩
  have hq : ∀ κ ∈ HP, F κ ≠ 0 → DifferentiableAt ℂ (fun z => N z / F z) κ := fun κ h h' =>
    (hN.differentiableAt (isOpen_HP.mem_nhds h)).div (hF.differentiableAt (isOpen_HP.mem_nhds h)) h'
  have op : ∀ κ ∈ HP, F κ ≠ 0 → ∀ᶠ z in 𝓝 κ, z ∈ HP ∧ F z ≠ 0 := fun κ h h' =>
    (show ∀ᶠ z in 𝓝 κ, z ∈ HP from isOpen_HP.mem_nhds h).and
      ((hF.differentiableAt (isOpen_HP.mem_nhds h)).continuousAt.eventually_ne h')
  have d1 : ∀ κ ∈ HP, F κ ≠ 0 → DifferentiableAt ℂ Δ κ := fun κ h h' =>
    (hq κ h h').congr_of_eventuallyEq (by
      filter_upwards [op κ h h'] with z hz using Δ1 z hz.1 hz.2)
  have dΔ : ∀ κ : ℂ, κ ≠ 0 → DifferentiableAt ℂ Δ κ := by
    intro κ h0
    rcases reg κ h0 with h | h
    · exact d1 κ h.1 h.2
    · have := (hq (-κ) h.1 h.2).comp κ differentiable_neg.differentiableAt
      refine this.congr_of_eventuallyEq ?_
      filter_upwards [continuous_neg.continuousAt.eventually (op (-κ) h.1 h.2)] with z hz
      exact Δ2 z hz.1 hz.2
  have Δeven : ∀ κ : ℂ, κ ≠ 0 → Δ (-κ) = Δ κ := by
    intro κ h0
    rcases reg κ h0 with h | h
    · rw [Δ1 κ h.1 h.2, Δ2 (-κ) (by rw [neg_neg]; exact h.1) (by rw [neg_neg]; exact h.2), neg_neg]
    · rw [Δ2 κ h.1 h.2, Δ1 (-κ) h.1 h.2]
  -- the origin is a removable singularity
  have small : Tendsto (fun κ => κ * Δ κ) (𝓝[≠] 0) (𝓝 0) := by
    by_cases hF0 : F 0 = 0
    · have hd := (hF.differentiableAt (isOpen_HP.mem_nhds zHP)).hasDerivAt
      have hs : Tendsto (fun κ => F κ / κ) (𝓝[≠] 0) (𝓝 (deriv F 0)) := by
        have := hd.tendsto_slope
        refine this.congr' ?_
        filter_upwards with κ
        simp [slope_def_field, hF0]
      have hNc : Tendsto N (𝓝[≠] 0) (𝓝 (N 0)) :=
        (hN.differentiableAt (isOpen_HP.mem_nhds zHP)).continuousAt.tendsto.mono_left
          nhdsWithin_le_nhds
      have hl : Tendsto (fun κ => κ * Δ κ) (𝓝[≠] 0) (𝓝 (N 0 / deriv F 0)) := by
        refine (hNc.div hs (F_zero hF0)).congr' ?_
        filter_upwards [hs.eventually_ne (F_zero hF0), self_mem_nhdsWithin,
          nhdsWithin_le_nhds (isOpen_HP.mem_nhds zHP)] with κ h1 h2 h3
        have hne : F κ ≠ 0 := fun h => h1 (by rw [h, zero_div])
        have h2 : κ ≠ 0 := h2
        simp only [Pi.div_apply]
        rw [Δ1 κ h3 hne]; field_simp
      have neg : Tendsto (fun κ : ℂ => -κ) (𝓝[≠] 0) (𝓝[≠] 0) := by
        refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
        · have := (continuous_neg (G := ℂ)).tendsto 0
          rw [neg_zero] at this; exact this.mono_left nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with κ h using neg_ne_zero.2 h
      have hl' : Tendsto (fun κ => κ * Δ κ) (𝓝[≠] 0) (𝓝 (-(N 0 / deriv F 0))) := by
        refine ((hl.comp neg).neg).congr' ?_
        filter_upwards [self_mem_nhdsWithin] with κ h
        simp only [Function.comp_apply]
        rw [Δeven κ h]; ring
      have e := tendsto_nhds_unique hl hl'
      have : N 0 / deriv F 0 = 0 := by linear_combination e / 2
      rwa [this] at hl
    · have h1 : Tendsto (fun κ : ℂ => κ) (𝓝[≠] 0) (𝓝 0) := tendsto_id.mono_left nhdsWithin_le_nhds
      have h2 : Tendsto Δ (𝓝[≠] 0) (𝓝 (Δ 0)) :=
        (d1 0 zHP hF0).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      simpa using h1.mul h2
  set L := limUnder (𝓝[≠] (0 : ℂ)) Δ with hL
  set E := Function.update Δ 0 L with hE
  have En : ∀ κ : ℂ, κ ≠ 0 → E κ = Δ κ := fun κ h => Function.update_of_ne h _ _
  have hdE : Differentiable ℂ E := by
    have ho : (fun z => Δ z - Δ 0) =o[𝓝[≠] 0] fun z => (z - 0)⁻¹ := by
      rw [isLittleO_iff_tendsto' (by
        filter_upwards [self_mem_nhdsWithin] with z hz h
        exact absurd h (inv_ne_zero (by simpa using hz)))]
      have : Tendsto (fun κ : ℂ => κ * Δ κ - κ * Δ 0) (𝓝[≠] 0) (𝓝 (0 - 0 * Δ 0)) :=
        small.sub ((continuous_id.mul continuous_const).tendsto 0 |>.mono_left nhdsWithin_le_nhds)
      rw [zero_mul, sub_zero] at this
      refine this.congr fun κ => ?_
      rw [sub_zero, div_inv_eq_mul]; ring
    have := differentiableOn_update_limUnder_of_isLittleO (s := univ) (c := 0) univ_mem
      (fun z hz => (dΔ z hz.2).differentiableWithinAt) ho
    exact differentiableOn_univ.1 this
  -- decay at infinity
  have lim : Tendsto E (cocompact ℂ) (𝓝 0) := by
    obtain ⟨C, R, hC⟩ := decay
    have right : ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → κ ≠ 0 → ‖Δ κ‖ ≤ |C| / ‖κ‖ := by
      intro κ h1 h2 h3
      have hp : 0 < ‖κ‖ := norm_pos_iff.2 h3
      have hh : κ ∈ HP := by simp only [HP, mem_ofPred_eq]; linarith
      have b := hC κ h1 h2
      rw [Δ1 κ hh b.1, norm_div, div_le_div_iff₀ (norm_pos_iff.2 b.1) hp]
      exact b.2.trans (mul_le_mul_of_nonneg_right (le_abs_self C) (norm_nonneg _))
    have all : ∀ κ : ℂ, R ≤ ‖κ‖ → κ ≠ 0 → ‖E κ‖ ≤ |C| / ‖κ‖ := by
      intro κ h2 h3
      rw [En κ h3]
      rcases le_total 0 κ.re with h | h
      · exact right κ h h2 h3
      · rw [← Δeven κ h3, ← norm_neg κ]
        exact right (-κ) (by rw [neg_re]; linarith) (by rwa [norm_neg]) (neg_ne_zero.2 h3)
    have t := tendsto_norm_cocompact_atTop (E := ℂ)
    refine squeeze_zero_norm' ?_ (t.const_div_atTop |C|)
    filter_upwards [t.eventually_ge_atTop R, t.eventually_gt_atTop 0] with κ h1 h2
    exact all κ h1 (norm_pos_iff.1 h2)
  have zero : ∀ κ : ℂ, κ ≠ 0 → Δ κ = 0 := fun κ h => by
    rw [← En κ h]; exact hdE.apply_eq_of_tendsto_cocompact κ lim
  have off : ∀ κ ∈ HP, κ ≠ 0 → N κ = 0 := by
    intro κ h h0
    by_cases hf : F κ = 0
    · rcases reg κ h0 with h' | h'
      · exact absurd hf h'.2
      · have e := even κ h h'.1
        rw [hf, mul_zero] at e
        exact (mul_eq_zero.1 e).resolve_right h'.2
    · have := zero κ h0
      rw [Δ1 κ h hf] at this
      exact (div_eq_zero_iff.1 this).resolve_right hf
  intro κ h
  by_cases h0 : κ = 0
  · subst h0
    have hNc : Tendsto N (𝓝[≠] 0) (𝓝 (N 0)) :=
      (hN.differentiableAt (isOpen_HP.mem_nhds h)).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    refine tendsto_nhds_unique hNc (tendsto_const_nhds.congr' ?_)
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (isOpen_HP.mem_nhds h)] with z h1 h2
    exact (off z h2 h1).symm
  · exact off κ h h0

/-- One profile: the regular solution `φ`, the Jost solution `f` and their Wronskian `F`, with the
connection formula in the strip. `x` ranges over `(0, ∞)`. -/
structure Jost (φ f : ℝ → ℂ → ℂ) (F : ℂ → ℂ) : Prop where
  dφ : ∀ x > 0, Differentiable ℂ (φ x)
  φ_even : ∀ x > 0, ∀ κ, φ x (-κ) = φ x κ
  φ_ne : ∀ κ, ∃ x > 0, φ x κ ≠ 0
  df : ∀ x > 0, DifferentiableOn ℂ (f x) HP
  dF : DifferentiableOn ℂ F HP
  conn : ∀ x > 0, ∀ κ ∈ HP, -κ ∈ HP → 2 * κ * φ x κ = F κ * f x (-κ) - F (-κ) * f x κ

/-- `F` and `F'` do not both vanish at `0`: differentiate the connection formula. -/
lemma Jost.deriv_ne {φ f : ℝ → ℂ → ℂ} {F : ℂ → ℂ} (h : Jost φ f F) (h0 : F 0 = 0) :
    deriv F 0 ≠ 0 := by
  intro h1
  obtain ⟨x, hx, hne⟩ := h.φ_ne 0
  have z : HP ∈ 𝓝 (0 : ℂ) := isOpen_HP.mem_nhds (by simp [HP])
  have a : HasDerivAt F 0 0 := by
    have := (h.dF.differentiableAt z).hasDerivAt
    rwa [h1] at this
  have b := ((h.df x hx).differentiableAt z).hasDerivAt
  have n := hasDerivAt_neg (0 : ℂ)
  have a' : HasDerivAt (fun κ => F (-κ)) (0 * -1) 0 :=
    HasDerivAt.comp (h₂ := F) (0 : ℂ) (by rw [neg_zero]; exact a) n
  have b' : HasDerivAt (fun κ => f x (-κ)) (deriv (f x) 0 * -1) 0 :=
    HasDerivAt.comp (h₂ := f x) (0 : ℂ) (by rw [neg_zero]; exact b) n
  have r := (a.mul b').sub (a'.mul b)
  have l := ((hasDerivAt_id (0 : ℂ)).const_mul 2).mul (h.dφ x hx 0).hasDerivAt
  have z' : ∀ᶠ κ in 𝓝 (0 : ℂ), -κ ∈ HP :=
    (continuous_neg.tendsto (0 : ℂ)).eventually (by rw [neg_zero]; exact z)
  have e := l.unique (r.congr_of_eventuallyEq (by
    filter_upwards [z, z'] with κ h1 h2 using h.conn x hx κ h1 h2))
  simp [h0] at e
  exact hne e

/-- **Step 2.** Two profiles with the same `F` have `φ₁ f₂ = φ₂ f₁`. Hypotheses: no zero of `F` with
`re κ ≥ 1/2`, and the bound given by the large-`κ` lemma. -/
theorem cross_eq {φ₁ f₁ φ₂ f₂ : ℝ → ℂ → ℂ} {F : ℂ → ℂ} (h1 : Jost φ₁ f₁ F) (h2 : Jost φ₂ f₂ F)
    (F_right : ∀ κ : ℂ, 1 / 2 ≤ κ.re → F κ ≠ 0)
    (decay : ∀ x > 0, ∃ C R : ℝ, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ →
      F κ ≠ 0 ∧ ‖φ₁ x κ * f₂ x κ - φ₂ x κ * f₁ x κ‖ * ‖κ‖ ≤ C * ‖F κ‖) :
    ∀ x > 0, ∀ κ ∈ HP, φ₁ x κ * f₂ x κ = φ₂ x κ * f₁ x κ := by
  intro x hx κ hκ
  refine sub_eq_zero.1 (even_quotient_zero (N := fun κ => φ₁ x κ * f₂ x κ - φ₂ x κ * f₁ x κ)
    (((h1.dφ x hx).differentiableOn.mul (h2.df x hx)).sub
      ((h2.dφ x hx).differentiableOn.mul (h1.df x hx))) h1.dF ?_ F_right ?_ h1.deriv_ne
    (decay x hx) κ hκ)
  · intro κ a b
    rw [h1.φ_even x hx, h2.φ_even x hx]
    linear_combination φ₁ x κ * h2.conn x hx κ a b - φ₂ x κ * h1.conn x hx κ a b
  · intro κ a b h0 hz hz'
    obtain ⟨y, hy, hne⟩ := h1.φ_ne κ
    have := h1.conn y hy κ a b
    rw [hz, hz', zero_mul, zero_mul, sub_zero] at this
    exact (mul_ne_zero (mul_ne_zero two_ne_zero h0) hne) this

end Absorption
