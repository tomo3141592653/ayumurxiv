import Ignatowsky.Boosts
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Positivity

/-! # Closure, sign, and velocity transformations -/

namespace Ignatowsky

/-- Velocity of a composition of two collinear boosts with the same convention. -/
noncomputable def composeVelocity (k u v : ℝ) : ℝ := (u + v) / (1 + k * u * v)

/-- Velocity in the coordinates of a frame moving at `v`. -/
noncomputable def velocityIn (k v s : ℝ) : ℝ := (s - v) / (1 - k * v * s)

namespace Family

variable (F : Family)

theorem composition_velocity {k u v w : ℝ} (hk : ∀ q ∈ F.allowed, F.b q = k * F.c q)
    (hu : u ∈ F.allowed) (hv : v ∈ F.allowed) (hw : w ∈ F.allowed)
    (hcomp : ∀ z, F.transform u (F.transform v z) = F.transform w z) :
    0 < 1 + k * u * v ∧ w = composeVelocity k u v := by
  have ht := congrArg Prod.fst (hcomp timeAxis)
  have hx := congrArg Prod.snd (hcomp timeAxis)
  rw [F.transform_apply u] at ht hx
  change F.a u * F.a v + F.b u * F.c v = F.a w at ht
  change F.c u * F.a v + F.d u * F.c v = F.c w at hx
  rw [hk u hu, F.c_eq hu, F.c_eq hv, F.diagonal_eq hu, F.diagonal_eq hv] at ht
  rw [F.c_eq hu, F.c_eq hv, F.c_eq hw, F.diagonal_eq hu, F.diagonal_eq hv, F.diagonal_eq hw] at hx
  have hfirst : F.a u * F.a v * (1 + k * u * v) = F.a w := by linear_combination ht
  have hsecond : w * F.a w = F.a u * F.a v * (u + v) := by linear_combination hx
  have hpos : 0 < F.a u * F.a v := mul_pos (F.clock hu) (F.clock hv)
  have hp : 0 < 1 + k * u * v := (mul_pos_iff_of_pos_left hpos).mp (hfirst ▸ F.clock hw)
  refine ⟨hp, (eq_div_iff hp.ne').mpr ?_⟩
  apply mul_left_cancel₀ hpos.ne'
  linear_combination hsecond + w * hfirst

theorem composeVelocity_allowed {k u v : ℝ} (hk : ∀ q ∈ F.allowed, F.b q = k * F.c q)
    (hu : u ∈ F.allowed) (hv : v ∈ F.allowed) :
    0 < 1 + k * u * v ∧ composeVelocity k u v ∈ F.allowed := by
  obtain ⟨w, hw, hcomp⟩ := F.composition hu hv
  obtain ⟨hp, heq⟩ := F.composition_velocity hk hu hv hw hcomp
  exact ⟨hp, heq ▸ hw⟩

/-- A negative coefficient would bound all allowed velocities in the direction
of any fixed positive boost. Repeated composition with that boost violates the bound. -/
theorem coefficient_nonneg {k : ℝ} (hk : ∀ q ∈ F.allowed, F.b q = k * F.c q) :
    0 ≤ k := by
  by_contra! hneg
  obtain ⟨v₀, hv₀, hn⟩ := F.nontrivial
  obtain ⟨v, hv, hvp⟩ : ∃ v ∈ F.allowed, 0 < v := by
    rcases lt_or_gt_of_ne hn with h | h
    · exact ⟨-v₀, F.neg_allowed hv₀, neg_pos.mpr h⟩
    · exact ⟨v₀, hv₀, h⟩
  have hfactor : 0 < -k * v := mul_pos (neg_pos.mpr hneg) hvp
  have hbdd (u : ℝ) (hu : u ∈ F.allowed) : u < 1 / (-k * v) := by
    apply (lt_div_iff₀ hfactor).mpr
    have h := (F.composeVelocity_allowed hk hu hv).1
    nlinarith only [h]
  have hgrow (n : ℕ) : ∃ u ∈ F.allowed, (n : ℝ) * v ≤ u := by
    induction n with
    | zero => exact ⟨0, F.zero_allowed, by simp⟩
    | succ n ih =>
      obtain ⟨u, hu, hle⟩ := ih
      have hun : 0 ≤ u := (mul_nonneg (Nat.cast_nonneg n) hvp.le).trans hle
      obtain ⟨hp, hm⟩ := F.composeVelocity_allowed hk hu hv
      refine ⟨composeVelocity k u v, hm, ?_⟩
      have hden : 1 + k * u * v ≤ 1 := by
        linarith [mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg hneg.le hun) hvp.le]
      have hstep : u + v ≤ composeVelocity k u v := by
        apply (le_div_iff₀ hp).mpr
        exact mul_le_of_le_one_right (add_nonneg hun hvp.le) hden
      exact (by push_cast; linarith only [hle] : ((n + 1 : ℕ) : ℝ) * v ≤ u + v).trans hstep
  obtain ⟨n, hn⟩ := exists_nat_gt ((1 / (-k * v)) / v)
  obtain ⟨u, hu, hnu⟩ := hgrow n
  exact ((div_lt_iff₀ hvp).mp hn).not_ge (hnu.trans (hbdd u hu).le)

/-- The common coefficient is nonnegative, and it fixes the normalized action
at every allowed speed. -/
theorem classification :
    ∃! k : ℝ, 0 ≤ k ∧ (∀ v ∈ F.allowed, F.b v = k * F.c v) ∧
      ∀ v ∈ F.allowed, 0 < 1 - k * v ^ 2 ∧ ∀ z, F.transform v z = boost k v z := by
  obtain ⟨k, hk, huniq⟩ := F.existsUnique_coefficient
  exact ⟨k, ⟨F.coefficient_nonneg hk, hk, fun v hv =>
    ⟨(F.normalization hk hv).1, F.transform_eq_boost hk hv⟩⟩, fun _ h => huniq _ h.2.1⟩

theorem galilean {k : ℝ} (hk : ∀ v ∈ F.allowed, F.b v = k * F.c v)
    (hzero : k = 0) {v : ℝ} (hv : v ∈ F.allowed) (z : Event) :
    F.transform v z = (z.1, z.2 - v * z.1) := by
  subst k
  rw [F.transform_eq_boost hk hv]
  simp [boost]

theorem lorentz {k c v : ℝ} (hk : ∀ q ∈ F.allowed, F.b q = k * F.c q)
    (hcal : k = 1 / c ^ 2) (hv : v ∈ F.allowed) (z : Event) :
    F.transform v z =
      ((z.1 - (v / c ^ 2) * z.2) / Real.sqrt (1 - v ^ 2 / c ^ 2),
       (z.2 - v * z.1) / Real.sqrt (1 - v ^ 2 / c ^ 2)) := by
  rw [F.transform_eq_boost hk hv, hcal]
  simp only [boost, div_mul_eq_mul_div, one_mul]

end Family

theorem velocityIn_neg {k u v : ℝ} : velocityIn k (-u) v = composeVelocity k u v := by
  unfold velocityIn composeVelocity
  congr 1 <;> ring

theorem galilean_velocity (v s : ℝ) : velocityIn 0 v s = s - v := by simp [velocityIn]

/-- Slopes are obtained by transforming two events on the worldline. -/
theorem velocityIn_eq_slope {k v s t : ℝ} (hp : 0 < 1 - k * v ^ 2)
    (ht : t ≠ 0) (hden : 1 - k * v * s ≠ 0) :
    let z := Family.boost k v (t, s * t)
    z.1 ≠ 0 ∧ z.2 / z.1 = velocityIn k v s := by
  have hs := (Real.sqrt_pos.2 hp).ne'
  have ht' : t - k * v * (s * t) = t * (1 - k * v * s) := by ring
  have hx' : s * t - v * t = t * (s - v) := by ring
  dsimp [Family.boost]
  rw [ht', hx']
  refine ⟨div_ne_zero (mul_ne_zero ht hden) hs, ?_⟩
  unfold velocityIn
  rw [div_div_div_cancel_right₀ hs, mul_div_mul_left _ _ ht]

/-- One transverse component of velocity when the aligned boost leaves the
transverse position unchanged. The rule applies to each such component. -/
theorem transverse_velocity {k v s r t : ℝ} (hp : 0 < 1 - k * v ^ 2)
    (ht : t ≠ 0) :
    let z := Family.boost k v (t, s * t)
    (r * t) / z.1 = r * Real.sqrt (1 - k * v ^ 2) / (1 - k * v * s) := by
  have heq : t - k * v * (s * t) = t * (1 - k * v * s) := by ring
  dsimp [Family.boost]
  rw [heq, div_div_eq_mul_div, mul_comm r t, mul_assoc, mul_div_mul_left _ _ ht]

/-- A finite speed fixed by one nontrivial boost already fixes the parameter.
This is the conditional calibration theorem for an invariant light signal. -/
theorem velocityIn_eq_self_iff {k v s : ℝ} (hv : v ≠ 0) (hd : 1 - k * v * s ≠ 0) :
    velocityIn k v s = s ↔ k * s ^ 2 = 1 := by
  rw [velocityIn, div_eq_iff hd]
  constructor
  · intro h
    have hz : v * (k * s ^ 2 - 1) = 0 := by linear_combination h
    exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hv)
  · intro h
    linear_combination v * h

theorem calibrated_coefficient {k v c : ℝ} (hv : v ≠ 0) (hc : 0 < c)
    (hden : 1 - k * v * c ≠ 0) (hobs : velocityIn k v c = c) : k = 1 / c ^ 2 := by
  apply (eq_div_iff (pow_ne_zero _ hc.ne')).mpr
  exact (velocityIn_eq_self_iff hv hden).mp hobs

/-- Finite invariant ray slopes have nonzero forward time denominator
throughout the real positive-clock boost chart. -/
theorem invariant_ray_time_pos {k v s : ℝ} (hv : 0 < 1 - k * v ^ 2)
    (hs : k * s ^ 2 = 1) : 0 < 1 - k * v * s := by
  have hsq : (k * v * s) ^ 2 = k * v ^ 2 := by linear_combination (k * v ^ 2) * hs
  have hlt : (k * v * s) ^ 2 < (1 : ℝ) ^ 2 := by rw [hsq]; linarith
  have habs : |k * v * s| < 1 := by
    apply (sq_lt_sq₀ (abs_nonneg _) zero_le_one).mp
    simpa only [sq_abs] using hlt
  linarith [(abs_lt.mp habs).2]

theorem invariant_speed_spec {k : ℝ} (hk : 0 < k) {s : ℝ} :
    k * s ^ 2 = 1 ↔ s = 1 / Real.sqrt k ∨ s = -(1 / Real.sqrt k) := by
  have hroot := Real.sqrt_pos.2 hk
  have hsq := Real.sq_sqrt hk.le
  have hcalc : (1 / Real.sqrt k) ^ 2 = 1 / k := by rw [div_pow, hsq, one_pow]
  rw [← sq_eq_sq_iff_eq_or_eq_neg, hcalc, eq_div_iff hk.ne', mul_comm]

theorem subluminal_iff {k v : ℝ} (hk : 0 < k) :
    0 < 1 - k * v ^ 2 ↔ |v| < 1 / Real.sqrt k := by
  have hlimit : 0 ≤ 1 / Real.sqrt k := (one_div_pos.mpr (Real.sqrt_pos.2 hk)).le
  rw [← sq_lt_sq₀ (abs_nonneg _) hlimit, sq_abs, div_pow, one_pow, Real.sq_sqrt hk.le,
    lt_div_iff₀ hk, mul_comm (v ^ 2), sub_pos]

theorem invariant_speed_fixed {k v : ℝ} (hk : 0 < k)
    (hv : 0 < 1 - k * v ^ 2) :
    let c := 1 / Real.sqrt k
    velocityIn k v c = c ∧ velocityIn k v (-c) = -c := by
  dsimp only
  have hfix (s : ℝ) (hs : k * s ^ 2 = 1) : velocityIn k v s = s :=
    (div_eq_iff (invariant_ray_time_pos hv hs).ne').mpr (by linear_combination v * hs)
  exact ⟨hfix _ ((invariant_speed_spec hk).mpr (Or.inl rfl)),
    hfix _ ((invariant_speed_spec hk).mpr (Or.inr rfl))⟩

/-- The preserved quadratic expression degenerates to the time square at `k=0`. -/
theorem preserves_interval {k v : ℝ} (hv : 0 < 1 - k * v ^ 2) (z : Event) :
    let z' := Family.boost k v z
    z'.1 ^ 2 - k * z'.2 ^ 2 = z.1 ^ 2 - k * z.2 ^ 2 := by
  dsimp [Family.boost]
  have hs := (Real.sqrt_pos.2 hv).ne'
  have hsq := Real.sq_sqrt hv.le
  field_simp [hs]
  linear_combination -(z.1 ^ 2 - k * z.2 ^ 2) * hsq

end Ignatowsky
