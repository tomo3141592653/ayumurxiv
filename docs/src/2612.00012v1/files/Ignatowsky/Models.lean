import Ignatowsky.Kinematics
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! # Models for every nonnegative coefficient and the rotation alternative -/

namespace Ignatowsky

noncomputable def boostLinear (k v : ℝ) : Event →ₗ[ℝ] Event :=
  let t := LinearMap.fst ℝ ℝ ℝ
  let x := LinearMap.snd ℝ ℝ ℝ
  let g := (Real.sqrt (1 - k * v ^ 2))⁻¹
  (g • (t - (k * v) • x)).prod (g • (x - v • t))

theorem boostLinear_apply (k v : ℝ) (z : Event) :
    boostLinear k v z = Family.boost k v z := by
  ext <;> simp [boostLinear, Family.boost, div_eq_inv_mul]

private theorem factor_pos {k u v : ℝ} (hk : 0 ≤ k)
    (hu : 0 < 1 - k * u ^ 2) (hv : 0 < 1 - k * v ^ 2) : 0 < 1 + k * u * v := by
  have hvn : 0 ≤ k * v ^ 2 := mul_nonneg hk (sq_nonneg _)
  have hbound : (k * u * v) ^ 2 < (1 : ℝ) ^ 2 := by
    calc
      (k * u * v) ^ 2 = (k * v ^ 2) * (k * u ^ 2) := by ring
      _ ≤ k * v ^ 2 := mul_le_of_le_one_right hvn (by linarith)
      _ < 1 ^ 2 := by norm_num; linarith
  have habs : |k * u * v| < 1 :=
    (sq_lt_sq₀ (abs_nonneg _) zero_le_one).mp (by simpa only [sq_abs] using hbound)
  linarith [(abs_lt.mp habs).1]

private theorem compose_radicand {k u v : ℝ} (hd : 1 + k * u * v ≠ 0) :
    1 - k * (composeVelocity k u v) ^ 2 =
      (1 - k * u ^ 2) * (1 - k * v ^ 2) / (1 + k * u * v) ^ 2 := by
  unfold composeVelocity
  field_simp [hd]
  ring

theorem canonical_composition {k u v : ℝ} (hk : 0 ≤ k)
    (hu : 0 < 1 - k * u ^ 2) (hv : 0 < 1 - k * v ^ 2) :
    let w := composeVelocity k u v
    0 < 1 - k * w ^ 2 ∧
      ∀ z, boostLinear k u (boostLinear k v z) = boostLinear k w z := by
  dsimp only
  have hd := factor_pos hk hu hv
  have hw : 0 < 1 - k * (composeVelocity k u v) ^ 2 := by
    rw [compose_radicand hd.ne']
    exact div_pos (mul_pos hu hv) (pow_pos hd _)
  have hroot :
      Real.sqrt (1 - k * (composeVelocity k u v) ^ 2) =
        (Real.sqrt (1 - k * u ^ 2) * Real.sqrt (1 - k * v ^ 2)) / (1 + k * u * v) := by
    rw [compose_radicand hd.ne', Real.sqrt_div (mul_nonneg hu.le hv.le),
      Real.sqrt_mul hu.le, Real.sqrt_sq_eq_abs, abs_of_pos hd]
  refine ⟨hw, fun z => ?_⟩
  let A := Real.sqrt (1 - k * u ^ 2)
  let B := Real.sqrt (1 - k * v ^ 2)
  let D := 1 + k * u * v
  have hA : A ≠ 0 := (Real.sqrt_pos.2 hu).ne'
  have hB : B ≠ 0 := (Real.sqrt_pos.2 hv).ne'
  have hD : D ≠ 0 := hd.ne'
  simp only [boostLinear_apply, Family.boost, hroot]
  change
    (((z.1 - k * v * z.2) / B - k * u * ((z.2 - v * z.1) / B)) / A,
     ((z.2 - v * z.1) / B - u * ((z.1 - k * v * z.2) / B)) / A) =
    ((z.1 - k * ((u + v) / D) * z.2) / (A * B / D),
     (z.2 - ((u + v) / D) * z.1) / (A * B / D))
  ext <;> dsimp only <;> field_simp [hA, hB, hD] <;> unfold D <;> ring

private theorem reflection_canonical (k v : ℝ) (z : Event) :
    boostLinear k (-v) z = parity (boostLinear k v (parity z)) := by
  simp only [boostLinear_apply, parity, Family.boost, neg_sq]
  ext <;> dsimp only <;> ring

private theorem rest_canonical (k : ℝ) (z : Event) : boostLinear k 0 z = z := by
  simp [boostLinear_apply, Family.boost]

/-- The entire positive-radicand domain is a model for every `k ≥ 0`.
Thus the hypotheses permit the Galilean family and every positive scale. -/
noncomputable def canonical (k : ℝ) (hk : 0 ≤ k) : Family where
  allowed := {v | 0 < 1 - k * v ^ 2}
  transform := boostLinear k
  zero_allowed := by simp
  at_rest := rest_canonical k
  nontrivial := by
    have hp : 0 < 1 + k := by linarith
    refine ⟨1 / (1 + k), ?_, one_div_ne_zero hp.ne'⟩
    change 0 < 1 - k * (1 / (1 + k)) ^ 2
    rw [sub_pos, div_pow, ← mul_div_assoc, one_pow, div_lt_one (pow_pos hp _), mul_one]
    nlinarith only
  neg_allowed := by
    intro v hv
    change 0 < 1 - k * v ^ 2 at hv
    change 0 < 1 - k * (-v) ^ 2
    simpa only [neg_sq] using hv
  reflection := fun {_} _ => reflection_canonical k _
  inverse := by
    intro v hv z
    change 0 < 1 - k * v ^ 2 at hv
    have hn : 0 < 1 - k * (-v) ^ 2 := by simpa only [neg_sq] using hv
    have hcomp := (canonical_composition hk hn hv).2 z
    rw [show composeVelocity k (-v) v = 0 by simp [composeVelocity], rest_canonical] at hcomp
    exact hcomp
  composition := by
    intro u v hu hv
    exact ⟨composeVelocity k u v, (canonical_composition hk hu hv).1,
      (canonical_composition hk hu hv).2⟩
  origin := by
    intro v _
    simp [boostLinear_apply, Family.boost]
  clock := by
    intro v hv
    change 0 < (boostLinear k v timeAxis).1
    rw [boostLinear_apply]
    change 0 < (1 - k * v * 0) / Real.sqrt (1 - k * v ^ 2)
    rw [mul_zero, sub_zero]
    exact one_div_pos.mpr (Real.sqrt_pos.2 hv)

theorem canonical_coefficient (k : ℝ) (hk : 0 ≤ k) (v : ℝ) :
    (canonical k hk).b v = k * (canonical k hk).c v := by
  change (boostLinear k v spaceAxis).1 = k * (boostLinear k v timeAxis).2
  simp [boostLinear_apply, Family.boost, timeAxis, spaceAxis, div_eq_mul_inv]
  ring

/-- A group of rotations in temporal and spatial coordinates is the algebraic
alternative with coefficient -1, including transformations outside the
positive-clock chart. -/
noncomputable def rotation (θ : ℝ) (z : Event) : Event :=
  (Real.cos θ * z.1 + Real.sin θ * z.2, -Real.sin θ * z.1 + Real.cos θ * z.2)

theorem rotation_add (u v : ℝ) (z : Event) :
    rotation u (rotation v z) = rotation (u + v) z := by
  simp only [rotation, Real.cos_add, Real.sin_add]
  ext <;> dsimp only <;> ring

theorem rotation_reflection (θ : ℝ) (z : Event) :
    rotation (-θ) z = parity (rotation θ (parity z)) := by
  simp only [rotation, parity, Real.cos_neg, Real.sin_neg]
  ext <;> dsimp only <;> ring

theorem rotation_at_zero (z : Event) : rotation 0 z = z := by
  simp [rotation]

theorem rotation_inverse (θ : ℝ) (z : Event) :
    rotation (-θ) (rotation θ z) = z := by
  rw [rotation_add, neg_add_cancel, rotation_at_zero]

theorem rotation_coefficient (θ : ℝ) :
    (rotation θ spaceAxis).1 = (-1 : ℝ) * (rotation θ timeAxis).2 := by
  simp [rotation, timeAxis, spaceAxis]

theorem rotation_quarter_turn :
    rotation (Real.pi / 2) timeAxis = (0, -1) := by
  simp [rotation, timeAxis]

theorem rotation_quarter_no_finite_velocity (v : ℝ) :
    (rotation (Real.pi / 2) (1, v)).2 ≠ 0 := by
  simp [rotation]

/-- Two finite positive-clock rotation boosts may compose to a map
that cannot carry a finite velocity label in the chart. -/
theorem rotation_double_exits :
    0 < (rotation (Real.pi / 4) timeAxis).1 ∧
      (rotation (Real.pi / 4) (1, 1)).2 = 0 ∧
      rotation (Real.pi / 4) (rotation (Real.pi / 4) timeAxis) = (0, -1) := by
  refine ⟨?_, ?_, ?_⟩
  · simp [rotation, timeAxis, Real.cos_pi_div_four]
  · simp [rotation, Real.cos_pi_div_four, Real.sin_pi_div_four]
  · rw [rotation_add, show Real.pi / 4 + Real.pi / 4 = Real.pi / 2 by ring, rotation_quarter_turn]

end Ignatowsky
