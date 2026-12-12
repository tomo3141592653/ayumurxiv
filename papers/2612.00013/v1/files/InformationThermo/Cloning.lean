import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

open scoped BigOperators ComplexConjugate

/-! # Quantitative two-input cloning bound from preserved overlaps -/

namespace InformationThermo

section Geometry

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

noncomputable def pureFidelity (x y : H) : ℝ := ‖inner ℂ x y‖ ^ 2

private theorem overlap_le_add_errors (x₀ x₁ y₀ y₁ : H)
    (hx₁ : ‖x₁‖ = 1) (hy₀ : ‖y₀‖ = 1) :
    ‖inner ℂ x₀ x₁‖ ≤ ‖inner ℂ y₀ y₁‖ + (‖x₀ - y₀‖ + ‖x₁ - y₁‖) := by
  have hsplit :
      inner ℂ x₀ x₁ = inner ℂ y₀ y₁ +
        (inner ℂ (x₀ - y₀) x₁ + inner ℂ y₀ (x₁ - y₁)) := by
    rw [inner_sub_left, inner_sub_right]
    abel
  rw [hsplit]
  refine (norm_add_le _ _).trans (add_le_add_right ((norm_add_le _ _).trans ?_) _)
  exact add_le_add (by simpa only [hx₁, mul_one] using norm_inner_le_norm (𝕜 := ℂ) (x₀ - y₀) x₁)
    (by simpa only [hy₀, one_mul] using norm_inner_le_norm (𝕜 := ℂ) y₀ (x₁ - y₁))

private theorem phase_align (x y : H) :
    ∃ a : ℂ, ‖a‖ = 1 ∧ (inner ℂ x (a • y)).re = ‖inner ℂ x y‖ := by
  let z := inner ℂ x y
  by_cases hz : z = 0
  · refine ⟨1, norm_one, ?_⟩
    rw [one_smul]
    change z.re = ‖z‖
    simp [hz]
  · let a := conj z / (‖z‖ : ℂ)
    have hzn : ‖z‖ ≠ 0 := fun h => hz (norm_eq_zero.mp h)
    have ha : ‖a‖ = 1 := by
      unfold a
      rw [norm_div, Complex.norm_conj, Complex.norm_of_nonneg (norm_nonneg _), div_self hzn]
    refine ⟨a, ha, ?_⟩
    rw [inner_smul_right]
    change (a * z).re = ‖z‖
    have hcomplex : a * z = (‖z‖ : ℂ) := by
      unfold a
      rw [div_mul_eq_mul_div, Complex.conj_mul', ← Complex.ofReal_pow]
      exact (div_eq_iff (Complex.ofReal_ne_zero.mpr hzn)).mpr (by rw [Complex.ofReal_pow, pow_two])
    rw [hcomplex, Complex.ofReal_re]

/-- At least one of two global fidelities is below a quantitative ceiling.
The bound is for a shared deterministic implementation and is non-sharp. -/
theorem two_target_fidelity_bound (x₀ x₁ y₀ y₁ : H) {s : ℝ}
    (hx₀ : ‖x₀‖ = 1) (hx₁ : ‖x₁‖ = 1) (hy₀ : ‖y₀‖ = 1) (hy₁ : ‖y₁‖ = 1)
    (hactual : ‖inner ℂ x₀ x₁‖ = s) (htarget : ‖inner ℂ y₀ y₁‖ ≤ s ^ 2) :
    min (pureFidelity x₀ y₀) (pureFidelity x₁ y₁) ≤
      (1 - (s - s ^ 2) ^ 2 / 8) ^ 2 := by
  obtain ⟨a₀, ha₀, hre₀⟩ := phase_align x₀ y₀
  obtain ⟨a₁, ha₁, hre₁⟩ := phase_align x₁ y₁
  have hunit₀ : ‖a₀ • y₀‖ = 1 := by rw [norm_smul, ha₀, hy₀, one_mul]
  have hunit₁ : ‖a₁ • y₁‖ = 1 := by rw [norm_smul, ha₁, hy₁, one_mul]
  have ht : ‖inner ℂ (a₀ • y₀) (a₁ • y₁)‖ ≤ s ^ 2 := by
    rw [inner_smul_right, inner_smul_left, norm_mul, norm_mul, RCLike.norm_conj, ha₀, ha₁,
      one_mul, one_mul]
    exact htarget
  have he := overlap_le_add_errors x₀ x₁ (a₀ • y₀) (a₁ • y₁) hx₁ hunit₀
  rw [hactual] at he
  have hgap : 0 ≤ s - s ^ 2 := by
    have hs₀ : 0 ≤ s := hactual ▸ norm_nonneg _
    have hs₁ : s ≤ 1 := by simpa [hactual, hx₀, hx₁] using norm_inner_le_norm (𝕜 := ℂ) x₀ x₁
    nlinarith [mul_nonneg hs₀ (sub_nonneg.mpr hs₁)]
  have hcases : (s - s ^ 2) / 2 ≤ ‖x₀ - a₀ • y₀‖ ∨
      (s - s ^ 2) / 2 ≤ ‖x₁ - a₁ • y₁‖ := by
    by_contra! h
    linarith only [h.1, h.2, he, ht]
  have harm (x y : H) (a : ℂ) (hx : ‖x‖ = 1) (hy : ‖a • y‖ = 1)
      (hre : (inner ℂ x (a • y)).re = ‖inner ℂ x y‖)
      (hd : (s - s ^ 2) / 2 ≤ ‖x - a • y‖) :
      pureFidelity x y ≤ (1 - (s - s ^ 2) ^ 2 / 8) ^ 2 := by
    have hsq := (sq_le_sq₀ (div_nonneg hgap (by norm_num)) (norm_nonneg _)).mpr hd
    have hnorm := norm_sub_sq (𝕜 := ℂ) x (a • y)
    change ‖x - a • y‖ ^ 2 = ‖x‖ ^ 2 - 2 * (inner ℂ x (a • y)).re + ‖a • y‖ ^ 2 at hnorm
    rw [hx, hy, hre] at hnorm
    have hh : ‖inner ℂ x y‖ ≤ 1 - (s - s ^ 2) ^ 2 / 8 := by
      nlinarith only [hsq, hnorm]
    exact (sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans hh)).mpr hh
  rcases hcases with h₀ | h₁
  · exact (min_le_left _ _).trans (harm x₀ y₀ a₀ hx₀ hunit₀ hre₀ h₀)
  · exact (min_le_right _ _).trans (harm x₁ y₁ a₁ hx₁ hunit₁ hre₁ h₁)

theorem fidelity_ceiling_lt_one {s : ℝ} (h₀ : 0 < s) (h₁ : s < 1) :
    (1 - (s - s ^ 2) ^ 2 / 8) ^ 2 < 1 := by
  have hp : 0 < s - s ^ 2 := by nlinarith [mul_pos h₀ (sub_pos.mpr h₁)]
  have hu : s - s ^ 2 ≤ 1 := by nlinarith [sq_nonneg s]
  have hpow := (sq_le_sq₀ hp.le zero_le_one).mpr hu
  have hb : 0 ≤ 1 - (s - s ^ 2) ^ 2 / 8 := by nlinarith
  have hl : 1 - (s - s ^ 2) ^ 2 / 8 < 1 := by nlinarith [sq_pos_of_ne_zero hp.ne']
  exact ((sq_lt_sq₀ hb zero_le_one).mpr hl).trans_eq (one_pow _)

end Geometry

section Products

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

noncomputable def productVector (x : EuclideanSpace ℂ ι) (y : EuclideanSpace ℂ κ) :
    EuclideanSpace ℂ (ι × κ) := WithLp.toLp 2 (fun i => x i.1 * y i.2)

theorem inner_productVector (x x' : EuclideanSpace ℂ ι) (y y' : EuclideanSpace ℂ κ) :
    inner ℂ (productVector x y) (productVector x' y') = inner ℂ x x' * inner ℂ y y' := by
  simp only [productVector, PiLp.inner_apply, Fintype.sum_prod_type, RCLike.inner_apply, map_mul]
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem norm_productVector (x : EuclideanSpace ℂ ι) (y : EuclideanSpace ℂ κ) :
    ‖productVector x y‖ = ‖x‖ * ‖y‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))).mp
  have h := inner_productVector x x y y
  rw [inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K] at h
  change (‖productVector x y‖ : ℂ) ^ 2 = (‖x‖ : ℂ) ^ 2 * (‖y‖ : ℂ) ^ 2 at h
  rw [← Complex.ofReal_pow, ← Complex.ofReal_pow, ← Complex.ofReal_pow, ← Complex.ofReal_mul] at h
  rw [mul_pow]
  exact Complex.ofReal_injective h

/-- The common isometry acts on the unknown input; a fixed blank and fixed
ancilla can be absorbed in its preparation. Each ideal target is two copies
of its input and an arbitrary unit environment vector. -/
theorem approximate_cloning_bound
    (V : EuclideanSpace ℂ ι →ₗᵢ[ℂ] EuclideanSpace ℂ ((ι × ι) × κ))
    (x₀ x₁ : EuclideanSpace ℂ ι) (e₀ e₁ : EuclideanSpace ℂ κ)
    (hx₀ : ‖x₀‖ = 1) (hx₁ : ‖x₁‖ = 1) (he₀ : ‖e₀‖ = 1) (he₁ : ‖e₁‖ = 1) :
    let s := ‖inner ℂ x₀ x₁‖
    let y₀ := productVector (productVector x₀ x₀) e₀
    let y₁ := productVector (productVector x₁ x₁) e₁
    min (pureFidelity (V x₀) y₀) (pureFidelity (V x₁) y₁) ≤
      (1 - (s - s ^ 2) ^ 2 / 8) ^ 2 := by
  apply two_target_fidelity_bound
  · simpa using hx₀
  · simpa using hx₁
  · simp [norm_productVector, hx₀, he₀]
  · simp [norm_productVector, hx₁, he₁]
  · rw [V.inner_map_map]
  · simp only [inner_productVector, norm_mul, ← pow_two]
    rw [norm_pow]
    apply mul_le_of_le_one_right (sq_nonneg _)
    simpa only [he₀, he₁, one_mul] using norm_inner_le_norm (𝕜 := ℂ) e₀ e₁

/-- The component of a joint vector along the pure target on the retained
system. Its squared norm is the fidelity of the reduced state with that target. -/
noncomputable def contractTarget (target : EuclideanSpace ℂ ι)
    (joint : EuclideanSpace ℂ (ι × κ)) : EuclideanSpace ℂ κ :=
  WithLp.toLp 2 (fun k => ∑ i, joint (i, k) * conj (target i))

noncomputable def reducedFidelity (target : EuclideanSpace ℂ ι)
    (joint : EuclideanSpace ℂ (ι × κ)) : ℝ :=
  ‖contractTarget target joint‖ ^ 2

theorem inner_target_contraction (target : EuclideanSpace ℂ ι)
    (joint : EuclideanSpace ℂ (ι × κ)) (e : EuclideanSpace ℂ κ) :
    inner ℂ (productVector target e) joint = inner ℂ e (contractTarget target joint) := by
  simp only [productVector, contractTarget, PiLp.inner_apply, Fintype.sum_prod_type_right,
    RCLike.inner_apply, map_mul]
  apply Finset.sum_congr rfl
  intro k _
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- A pure target needs only projection onto that vector; the maximizing
environment is its normalized contraction, or any unit vector if it vanishes. -/
theorem reduced_fidelity_witness (target : EuclideanSpace ℂ ι)
    (joint : EuclideanSpace ℂ (ι × κ)) (e₀ : EuclideanSpace ℂ κ) (he₀ : ‖e₀‖ = 1) :
    ∃ e : EuclideanSpace ℂ κ, ‖e‖ = 1 ∧
      pureFidelity joint (productVector target e) = reducedFidelity target joint := by
  let a := contractTarget target joint
  by_cases ha : a = 0
  · refine ⟨e₀, he₀, ?_⟩
    unfold pureFidelity reducedFidelity
    rw [norm_inner_symm, inner_target_contraction]
    change ‖inner ℂ e₀ a‖ ^ 2 = ‖a‖ ^ 2
    simp [ha]
  · let e := (‖a‖⁻¹ : ℝ) • a
    have hn : ‖a‖ ≠ 0 := fun hh => ha (norm_eq_zero.mp hh)
    have he : ‖e‖ = 1 := by
      unfold e
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (inv_nonneg.mpr (norm_nonneg _)),
        inv_mul_cancel₀ hn]
    refine ⟨e, he, ?_⟩
    unfold pureFidelity reducedFidelity
    rw [norm_inner_symm, inner_target_contraction]
    change ‖inner ℂ e a‖ ^ 2 = ‖a‖ ^ 2
    unfold e
    rw [inner_smul_left_eq_smul, norm_smul, Real.norm_eq_abs,
      abs_of_nonneg (inv_nonneg.mpr (norm_nonneg _)), inner_self_eq_norm_sq_to_K, norm_pow]
    change (‖a‖⁻¹ * ‖(‖a‖ : ℂ)‖ ^ 2) ^ 2 = _
    rw [Complex.norm_of_nonneg (norm_nonneg _)]
    field_simp [hn]

/-- The ceiling applies to the actual reduced two-copy fidelities, including
an arbitrary environment, as long as one deterministic isometry serves both inputs. -/
theorem approximate_cloning_reduced_bound
    (V : EuclideanSpace ℂ ι →ₗᵢ[ℂ] EuclideanSpace ℂ ((ι × ι) × κ))
    (x₀ x₁ : EuclideanSpace ℂ ι) (e : EuclideanSpace ℂ κ)
    (hx₀ : ‖x₀‖ = 1) (hx₁ : ‖x₁‖ = 1) (he : ‖e‖ = 1) :
    let s := ‖inner ℂ x₀ x₁‖
    min (reducedFidelity (productVector x₀ x₀) (V x₀))
      (reducedFidelity (productVector x₁ x₁) (V x₁)) ≤ (1 - (s - s ^ 2) ^ 2 / 8) ^ 2 := by
  obtain ⟨e₀, hunit₀, hf₀⟩ := reduced_fidelity_witness (productVector x₀ x₀) (V x₀) e he
  obtain ⟨e₁, hunit₁, hf₁⟩ := reduced_fidelity_witness (productVector x₁ x₁) (V x₁) e he
  have h := approximate_cloning_bound V x₀ x₁ e₀ e₁ hx₀ hx₁ hunit₀ hunit₁
  dsimp only at h
  rw [hf₀, hf₁] at h
  exact h

theorem no_exact_pure_cloning
    (V : EuclideanSpace ℂ ι →ₗᵢ[ℂ] EuclideanSpace ℂ ((ι × ι) × κ))
    (x₀ x₁ : EuclideanSpace ℂ ι) (e : EuclideanSpace ℂ κ)
    (hx₀ : ‖x₀‖ = 1) (hx₁ : ‖x₁‖ = 1) (he : ‖e‖ = 1)
    (h₀ : 0 < ‖inner ℂ x₀ x₁‖) (h₁ : ‖inner ℂ x₀ x₁‖ < 1) :
    ¬ (reducedFidelity (productVector x₀ x₀) (V x₀) = 1 ∧
      reducedFidelity (productVector x₁ x₁) (V x₁) = 1) := by
  rintro ⟨hf₀, hf₁⟩
  have h := approximate_cloning_reduced_bound V x₀ x₁ e hx₀ hx₁ he
  dsimp only at h
  rw [hf₀, hf₁, min_self] at h
  exact (fidelity_ceiling_lt_one h₀ h₁).not_ge h

/-- Reset by a reversible implementation preserves the input overlap in the
environment when the memory ends in the same unit blank state. -/
theorem reset_routes_overlap
    (V : EuclideanSpace ℂ ι →ₗᵢ[ℂ] EuclideanSpace ℂ (ι × κ))
    (x y blank : EuclideanSpace ℂ ι) (e f : EuclideanSpace ℂ κ) (hb : ‖blank‖ = 1)
    (hx : V x = productVector blank e) (hy : V y = productVector blank f) :
    inner ℂ e f = inner ℂ x y := by
  have h := V.inner_map_map x y
  rw [hx, hy, inner_productVector, inner_self_eq_norm_sq_to_K, hb] at h
  simpa using h

theorem reset_routes_distinction
    (V : EuclideanSpace ℂ ι →ₗᵢ[ℂ] EuclideanSpace ℂ (ι × κ))
    (x y blank : EuclideanSpace ℂ ι) (e f : EuclideanSpace ℂ κ) (hxy : x ≠ y)
    (hx : V x = productVector blank e) (hy : V y = productVector blank f) :
    e ≠ f := by
  intro hef
  apply hxy
  exact V.injective (by rw [hx, hy, hef])

theorem half_overlap_ceiling : (1 - ((1 / 2 : ℝ) - (1 / 2)^2)^2 / 8)^2 = 16129 / 16384 := by
  norm_num

end Products
end InformationThermo
