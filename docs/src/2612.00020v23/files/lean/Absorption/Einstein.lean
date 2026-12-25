import Absorption.Comparison

/-!
# The mathematical part of Corollary 6: `p_r + p_t ≥ 0` gives at least the RN absorption

The Einstein equation enters only as the hypothesis `D'' = 2 + 16 π y² (p_r + p_t)`, equation (8).
-/

open Set Filter Topology

namespace Absorption

/-- The Reissner–Nordström profile. -/
def rn (d s : ℝ) : ℝ := (s - 1) * (s - 1 + d)

lemma rn_profile {d : ℝ} (hd : 0 < d) : Profile (rn d) where
  pos s hs := by
    have : 0 < s - 1 := sub_pos.2 (mem_Ioi.1 hs)
    unfold rn; positivity
  lin := by
    refine ⟨d, hd, 2, by norm_num, fun s hs => ?_⟩
    have : 0 < s - 1 := sub_pos.2 hs.1
    unfold rn; nlinarith

/-- The dipole solution on RN, `φ₁ = 1 + 2 (s-1) / d`, with `A₁ = 2 / d`: the hypotheses
`Regular` are satisfiable and give the amplitude `binom(2ℓ, ℓ) d^{-ℓ}` of the paper at `ℓ = 1`. -/
lemma rn_dipole {d : ℝ} (hd : 0 < d) :
    Regular 1 (rn d) (fun s => 1 + 2 / d * (s - 1)) (fun s => 2 / d * rn d s) (2 / d) where
  dφ s hs := by
    have := ((rn_profile hd).pos s hs).ne'
    have h := (((hasDerivAt_id s).sub_const 1).const_mul (2 / d)).const_add 1
    refine h.congr_deriv ?_
    field_simp
  dP s hs := by
    have h := ((((hasDerivAt_id s).sub_const 1).mul
      (((hasDerivAt_id s).sub_const 1).add_const d))).const_mul (2 / d)
    refine h.congr_deriv ?_
    simp only [lam, id]; field_simp; push_cast; ring
  φ_one := by
    have h : Continuous fun s : ℝ => 1 + 2 / d * (s - 1) := by fun_prop
    simpa using (h.tendsto 1).mono_left nhdsWithin_le_nhds
  P_one := by
    have h : Continuous fun s : ℝ => 2 / d * rn d s := by unfold rn; fun_prop
    have := (h.tendsto 1).mono_left (nhdsWithin_le_nhds (s := Ioi 1))
    simpa [rn] using this
  φ_top := by
    have h : Tendsto (fun s : ℝ => (1 - 2 / d) * s⁻¹ + 2 / d) atTop (𝓝 ((1 - 2 / d) * 0 + 2 / d)) :=
      (tendsto_inv_atTop_zero.const_mul _).add_const _
    rw [mul_zero, zero_add] at h
    refine h.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with s hs
    field_simp; ring
  P_top := by
    have h : Tendsto (fun s : ℝ => 2 / d * ((1 - s⁻¹) * (1 + (d - 1) * s⁻¹))) atTop
        (𝓝 (2 / d * ((1 - 0) * (1 + (d - 1) * 0)))) :=
      ((tendsto_inv_atTop_zero.const_sub 1).mul
        ((tendsto_inv_atTop_zero.const_mul _).const_add 1)).const_mul _
    simp only [sub_zero, mul_zero, add_zero, mul_one] at h
    simp only [Nat.cast_one, one_mul]
    refine h.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with s hs
    unfold rn; field_simp; ring

/-- `D'' ≥ 2` and the same horizon data give `D ≥ D_RN`. -/
theorem rn_le {D D' D'' : ℝ → ℝ} {d : ℝ}
    (h1 : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt D (D' s) s)
    (h2 : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt D' (D'' s) s)
    (D_one : Tendsto D (𝓝[>] 1) (𝓝 0)) (D'_one : Tendsto D' (𝓝[>] 1) (𝓝 d))
    (h : ∀ s ∈ Ioi (1 : ℝ), 2 ≤ D'' s) :
    ∀ s ∈ Ioi (1 : ℝ), rn d s ≤ D s := by
  have lin : Tendsto (fun s : ℝ => 2 * (s - 1) + d) (𝓝[>] 1) (𝓝 d) := by
    have h : Continuous fun s : ℝ => 2 * (s - 1) + d := by fun_prop
    simpa using (h.tendsto 1).mono_left (nhdsWithin_le_nhds (s := Ioi 1))
  have m1 : MonotoneOn (fun s => D' s - (2 * (s - 1) + d)) (Ioi 1) :=
    mono_of_hasDerivAt (f' := fun s => D'' s - 2 * 1)
      (fun s hs => (h2 s hs).sub ((((hasDerivAt_id s).sub_const 1).const_mul 2).add_const d))
      fun s hs => by linarith [h s hs]
  have p1 : ∀ s ∈ Ioi (1 : ℝ), 2 * (s - 1) + d ≤ D' s := fun s hs => by
    have := ge_of_mono (f := fun s => D' s - (2 * (s - 1) + d)) m1 (D'_one.sub lin) hs
    simp only [sub_self] at this; linarith
  have q : Tendsto (rn d) (𝓝[>] 1) (𝓝 0) := by
    have h : Continuous (rn d) := by unfold rn; fun_prop
    have := (h.tendsto 1).mono_left (nhdsWithin_le_nhds (s := Ioi 1))
    simpa [rn] using this
  have m2 : MonotoneOn (fun s => D s - rn d s) (Ioi 1) :=
    mono_of_hasDerivAt (f' := fun s => D' s - (1 * (s - 1 + d) + (s - 1) * 1))
      (fun s hs => (h1 s hs).sub (((hasDerivAt_id s).sub_const 1).mul
        (((hasDerivAt_id s).sub_const 1).add_const d)))
      fun s hs => by linarith [p1 s hs]
  intro s hs
  have := ge_of_mono (f := fun s => D s - rn d s) m2 (D_one.sub q) hs
  simp only [sub_self] at this; linarith

/-- **Corollary 6, mathematical part.** If `D'' = 2 + 16 π y² (p_r + p_t)` with `p_r + p_t ≥ 0`,
then `A_ℓ[D] ≤ A_ℓ[RN]` for the RN profile with the same `d`, with equality only if `D` is the RN
profile. The leading absorption is proportional to `A_ℓ⁻²`. -/
theorem amplitude_le_rn {l : ℕ} {D D' D'' y p φ P φ₀ P₀ χ Q : ℝ → ℝ} {A A₀ d : ℝ}
    (hl : 1 ≤ l) (hd : 0 < d) (hD : Profile D)
    (h1 : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt D (D' s) s)
    (h2 : ∀ s ∈ Ioi (1 : ℝ), HasDerivAt D' (D'' s) s)
    (D_one : Tendsto D (𝓝[>] 1) (𝓝 0)) (D'_one : Tendsto D' (𝓝[>] 1) (𝓝 d))
    (einstein : ∀ s ∈ Ioi (1 : ℝ), D'' s = 2 + 16 * Real.pi * y s ^ 2 * p s)
    (hp : ∀ s ∈ Ioi (1 : ℝ), 0 ≤ p s)
    (r : Regular l D φ P A) (r₀ : Regular l (rn d) φ₀ P₀ A₀) (c₀ : Decaying l (rn d) χ Q) :
    A ≤ A₀ ∧ (A = A₀ → ∀ s ∈ Ioi (1 : ℝ), D s = rn d s) := by
  have hle := rn_le h1 h2 D_one D'_one fun s hs => by
    rw [einstein s hs]
    have := hp s hs
    have : 0 ≤ 16 * Real.pi * y s ^ 2 * p s := by positivity
    linarith
  by_cases hne : ∃ s ∈ Ioi (1 : ℝ), rn d s ≠ D s
  · have := amplitude_lt r r₀ c₀ hD (rn_profile hd) hl hle hne
    exact ⟨this.le, fun e => absurd e this.ne⟩
  · push Not at hne
    refine ⟨?_, fun _ s hs => (hne s hs).symm⟩
    -- equal profiles: both brackets have the same limits
    have b1 := bracket_deriv r.toSolves c₀.toSolves hD (rn_profile hd)
    have m := mono_of_hasDerivAt (fun s hs => (b1 s hs).neg) fun s hs => by simp [hne s hs]
    have x := ge_of_mono (f := fun s => -(P s * χ s - φ s * Q s)) m
      (bracket_one r r₀ c₀ hD (rn_profile hd) hl).neg (s := 2) (by norm_num)
    have z := le_of_mono (f := fun s => -(P s * χ s - φ s * Q s)) m
      (bracket_top r c₀).neg (s := 2) (by norm_num)
    have : (0 : ℝ) < 2 * l + 1 := by positivity
    nlinarith [x.trans z]

end Absorption
