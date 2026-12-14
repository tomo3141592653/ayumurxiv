import TasakiThermo.FreeEnergy
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.Calculus.TangentCone.Real
import Mathlib.Tactic.Positivity

/-! # Two-phase coexistence and latent heat -/

open Filter Set Topology

namespace PhaseCoexistence

/-- The affine line `g - p*w` touches the Helmholtz curve at `v`
and lies below it throughout the admissible volume domain. -/
def Supports (D : Set ℝ) (F : ℝ → ℝ) (v p g : ℝ) : Prop :=
  F v + p * v = g ∧ ∀ w ∈ D, g ≤ F w + p * w

theorem supports_iff_equilibrium {D : Set ℝ} {F : ℝ → ℝ} {p v g : ℝ} (hv : v ∈ D) :
    Supports D F v p g ↔ IsLeast ((fun w => F w + p * w) '' D) g ∧ F v + p * v = g := by
  constructor
  · rintro ⟨heq, hbound⟩
    refine ⟨⟨⟨v, hv, heq⟩, ?_⟩, heq⟩
    rintro _ ⟨w, hw, rfl⟩
    exact hbound w hw
  · rintro ⟨hleast, heq⟩
    exact ⟨heq, fun w hw => hleast.2 ⟨w, hw, rfl⟩⟩

theorem tangent_slope {D : Set ℝ} {F : ℝ → ℝ} {v p g dF : ℝ}
    (hD : D ∈ 𝓝 v) (hF : HasDerivAt F dF v) (h : Supports D F v p g) : dF = -p :=
  FreeEnergy.slope_eq_neg_pressure hD hF (by simpa only [h.1] using h.2)

/-- A two-phase state with phase fraction `weight` in the first phase.
The model treats volume and free energy as affine in the fraction. -/
noncomputable def mix (weight a b : ℝ) : ℝ := weight * a + (1 - weight) * b

theorem mixture_lower_bound {D₁ D₂ : Set ℝ} {F₁ F₂ : ℝ → ℝ} {v₁ v₂ p g weight : ℝ}
    (hweight₀ : 0 ≤ weight) (hweight₁ : weight ≤ 1)
    (h₁ : Supports D₁ F₁ v₁ p g) (h₂ : Supports D₂ F₂ v₂ p g)
    {w₁ w₂ : ℝ} (hw₁ : w₁ ∈ D₁) (hw₂ : w₂ ∈ D₂) :
    g ≤ mix weight (F₁ w₁) (F₂ w₂) + p * mix weight w₁ w₂ := by
  have hleft := mul_le_mul_of_nonneg_left (h₁.2 w₁ hw₁) hweight₀
  have hright := mul_le_mul_of_nonneg_left (h₂.2 w₂ hw₂) (sub_nonneg.mpr hweight₁)
  unfold mix
  linarith only [hleft, hright]

theorem mixture_equilibrium {D₁ D₂ : Set ℝ} {F₁ F₂ : ℝ → ℝ} {v₁ v₂ p g : ℝ}
    (h₁ : Supports D₁ F₁ v₁ p g) (h₂ : Supports D₂ F₂ v₂ p g) (weight : ℝ) :
    mix weight (F₁ v₁) (F₂ v₂) + p * mix weight v₁ v₂ = g := by
  have heq : mix weight (F₁ v₁) (F₂ v₂) + p * mix weight v₁ v₂ =
      mix weight (F₁ v₁ + p * v₁) (F₂ v₂ + p * v₂) := by unfold mix; ring
  rw [heq, h₁.1, h₂.1]
  unfold mix
  ring

/-- At fixed temperature and pressure, the enthalpy jump between two
coexisting phases equals the temperature times the entropy jump. -/
theorem enthalpy_jump {G₁ G₂ S₁ S₂ T : ℝ} (h : G₁ = G₂) :
    (G₂ + T * S₂) - (G₁ + T * S₁) = T * (S₂ - S₁) := by
  rw [h]
  ring

private theorem slope_min_right {f g : ℝ → ℝ} {t x : ℝ} (heq : f t = g t) (hx : t < x) :
    slope (fun u => min (f u) (g u)) t x = min (slope f t x) (slope g t x) := by
  simp only [slope_def_field, ← heq, min_self]
  rcases le_total (f x) (g x) with h | h
  · rw [min_eq_left h, min_eq_left]
    exact div_le_div_of_nonneg_right (sub_le_sub_right h _) (sub_nonneg.mpr hx.le)
  · rw [min_eq_right h, min_eq_right]
    exact div_le_div_of_nonneg_right (sub_le_sub_right h _) (sub_nonneg.mpr hx.le)

private theorem slope_min_left {f g : ℝ → ℝ} {t x : ℝ} (heq : f t = g t) (hx : x < t) :
    slope (fun u => min (f u) (g u)) t x = max (slope f t x) (slope g t x) := by
  simp only [slope_def_field, ← heq, min_self]
  rcases le_total (f x) (g x) with h | h
  · rw [min_eq_left h, max_eq_left]
    exact (div_le_div_right_of_neg (sub_neg.mpr hx)).mpr (sub_le_sub_right h _)
  · rw [min_eq_right h, max_eq_right]
    exact (div_le_div_right_of_neg (sub_neg.mpr hx)).mpr (sub_le_sub_right h _)

/-- The lower Gibbs envelope has one-sided slopes given by the phase
entropies. Phase 2 has higher entropy and the steeper negative slope. -/
theorem gibbs_one_sided {f g : ℝ → ℝ} {t S₁ S₂ : ℝ} (heq : f t = g t)
    (hf : HasDerivAt f (-S₁) t) (hg : HasDerivAt g (-S₂) t) (hS : S₁ < S₂) :
    HasDerivWithinAt (fun u => min (f u) (g u)) (-S₁) (Iio t) t ∧
    HasDerivWithinAt (fun u => min (f u) (g u)) (-S₂) (Ioi t) t := by
  have hl : -S₂ ≤ -S₁ := neg_le_neg hS.le
  constructor
  · rw [hasDerivWithinAt_iff_tendsto_slope' (by simp)]
    have h := (hasDerivAt_iff_tendsto_slope_left_right.mp hf).1.max
      (hasDerivAt_iff_tendsto_slope_left_right.mp hg).1
    rw [max_eq_left hl] at h
    apply h.congr'
    filter_upwards [self_mem_nhdsWithin (s := Iio t)] with x hx
    exact (slope_min_left heq hx).symm
  · rw [hasDerivWithinAt_iff_tendsto_slope' (by simp)]
    have h := (hasDerivAt_iff_tendsto_slope_left_right.mp hf).2.min
      (hasDerivAt_iff_tendsto_slope_left_right.mp hg).2
    rw [min_eq_right hl] at h
    apply h.congr'
    filter_upwards [self_mem_nhdsWithin (s := Ioi t)] with x hx
    exact (slope_min_right heq hx).symm

/-- The jump of the equilibrium Gibbs slope equals minus latent heat divided
by the coexistence temperature. The equilibrium function has no derivative there. -/
theorem first_order_transition {f g : ℝ → ℝ} {t S₁ S₂ : ℝ}
    (ht : 0 < t) (heq : f t = g t) (hf : HasDerivAt f (-S₁) t)
    (hg : HasDerivAt g (-S₂) t) (hS : S₁ < S₂) :
    let eqG := fun u => min (f u) (g u)
    let L := t * (S₂ - S₁)
    0 < L ∧ derivWithin eqG (Ioi t) t - derivWithin eqG (Iio t) t = -L / t ∧
      ¬ DifferentiableAt ℝ eqG t := by
  obtain ⟨hl, hr⟩ := gibbs_one_sided heq hf hg hS
  have hleft := hl.derivWithin (uniqueDiffWithinAt_Iio t)
  have hright := hr.derivWithin (uniqueDiffWithinAt_Ioi t)
  refine ⟨mul_pos ht (sub_pos.mpr hS), ?_, ?_⟩
  · rw [hleft, hright]
    field_simp [ht.ne']
    <;> ring
  · intro hd
    have hdl := hd.hasDerivAt.hasDerivWithinAt (s := Iio t)
    have hdr := hd.hasDerivAt.hasDerivWithinAt (s := Ioi t)
    linarith [hdl.derivWithin (uniqueDiffWithinAt_Iio t), hdr.derivWithin
      (uniqueDiffWithinAt_Ioi t), hleft, hright]

namespace Example

/-- Two quadratic Helmholtz curves with distinct volumes and entropy slopes. -/
noncomputable def phase₁ (T v : ℝ) : ℝ := (v - 1)^2 - (T - 1)
noncomputable def phase₂ (T v : ℝ) : ℝ := (v - 2)^2 - 2 * (T - 1)

theorem coexistence :
    Supports (Ioi 0) (phase₁ 1) 1 0 0 ∧ Supports (Ioi 0) (phase₂ 1) 2 0 0 := by
  simp [Supports, phase₁, phase₂, sq_nonneg]

private theorem gibbs₁ (T : ℝ) : FreeEnergy.gibbs (Ioi 0) (phase₁ T) 0 = -(T - 1) := by
  apply IsLeast.csInf_eq
  refine (supports_iff_equilibrium (v := 1) (by norm_num : (1 : ℝ) ∈ Ioi 0)).mp ?_ |>.1
  refine ⟨by simp [phase₁], fun w _ => ?_⟩
  unfold phase₁
  linarith only [sq_nonneg (w - 1)]

private theorem gibbs₂ (T : ℝ) : FreeEnergy.gibbs (Ioi 0) (phase₂ T) 0 = -2 * (T - 1) := by
  apply IsLeast.csInf_eq
  refine (supports_iff_equilibrium (v := 2) (by norm_num : (2 : ℝ) ∈ Ioi 0)).mp ?_ |>.1
  refine ⟨by simp [phase₂, mul_comm], fun w _ => ?_⟩
  unfold phase₂
  linarith only [sq_nonneg (w - 2)]

theorem coexistence_mixture (weight : ℝ) (h₀ : 0 ≤ weight) (h₁ : weight ≤ 1) :
    mix weight (phase₁ 1 1) (phase₂ 1 2) = 0 ∧
      ∀ w₁ ∈ Ioi 0, ∀ w₂ ∈ Ioi 0, 0 ≤ mix weight (phase₁ 1 w₁) (phase₂ 1 w₂) := by
  refine ⟨?_, ?_⟩
  · simpa using mixture_equilibrium coexistence.1 coexistence.2 weight
  · intro w₁ hw₁ w₂ hw₂
    simpa using mixture_lower_bound h₀ h₁ coexistence.1 coexistence.2 hw₁ hw₂

theorem latent_heat :
    (FreeEnergy.gibbs (Ioi 0) (phase₂ 1) 0 + 1 * 2) -
      (FreeEnergy.gibbs (Ioi 0) (phase₁ 1) 0 + 1 * 1) = 1 := by
  rw [gibbs₁, gibbs₂]
  norm_num

noncomputable def equilibrium (T : ℝ) : ℝ :=
  min (FreeEnergy.gibbs (Ioi 0) (phase₁ T) 0) (FreeEnergy.gibbs (Ioi 0) (phase₂ T) 0)

theorem transition :
    derivWithin equilibrium (Ioi 1) 1 - derivWithin equilibrium (Iio 1) 1 = -1 ∧
      ¬ DifferentiableAt ℝ equilibrium 1 := by
  have hf : HasDerivAt (fun T : ℝ => -(T - 1)) (-1) 1 :=
    ((hasDerivAt_id (1 : ℝ)).sub_const 1).neg
  have hg : HasDerivAt (fun T : ℝ => -2 * (T - 1)) (-2) 1 := by
    simpa using ((hasDerivAt_id (1 : ℝ)).sub_const 1).const_mul (-2)
  have ht := first_order_transition (by norm_num : (0 : ℝ) < 1) (by norm_num) hf hg
    (by norm_num : (1 : ℝ) < 2)
  have heq : equilibrium = (fun T : ℝ => min (-(T - 1)) (-2 * (T - 1))) := by
    funext T
    simp only [equilibrium, gibbs₁, gibbs₂]
  rw [heq]
  have hjump := ht.2
  norm_num at hjump ⊢
  exact hjump

end Example
end PhaseCoexistence
