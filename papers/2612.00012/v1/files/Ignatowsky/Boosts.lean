import Mathlib.LinearAlgebra.Prod
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! # The collinear boost family and its universal coefficient -/

namespace Ignatowsky

/-- Coordinates are ordered as (time, longitudinal position). -/
abbrev Event := ℝ × ℝ

def timeAxis : Event := (1, 0)
def spaceAxis : Event := (0, 1)

/-- Spatial parity leaves the time coordinate unchanged. -/
def parity (z : Event) : Event := (z.1, -z.2)

/-- A single calibrated, origin-preserving boost for each allowed relative velocity.
Reflection, inversion and closure express the algebraic assumptions on that family. -/
structure Family where
  allowed : Set ℝ
  transform : ℝ → Event →ₗ[ℝ] Event
  zero_allowed : 0 ∈ allowed
  at_rest : ∀ z, transform 0 z = z
  nontrivial : ∃ v ∈ allowed, v ≠ 0
  neg_allowed {v : ℝ} : v ∈ allowed → -v ∈ allowed
  reflection {v : ℝ} : v ∈ allowed → ∀ z, transform (-v) z = parity (transform v (parity z))
  inverse {v : ℝ} : v ∈ allowed → ∀ z, transform (-v) (transform v z) = z
  composition {u v : ℝ} : u ∈ allowed → v ∈ allowed →
    ∃ w ∈ allowed, ∀ z, transform u (transform v z) = transform w z
  origin {v : ℝ} : v ∈ allowed → (transform v (1, v)).2 = 0
  clock {v : ℝ} : v ∈ allowed → 0 < (transform v timeAxis).1

namespace Family

variable (F : Family)

def a (v : ℝ) : ℝ := (F.transform v timeAxis).1
def b (v : ℝ) : ℝ := (F.transform v spaceAxis).1
def c (v : ℝ) : ℝ := (F.transform v timeAxis).2
def d (v : ℝ) : ℝ := (F.transform v spaceAxis).2

theorem transform_apply (v : ℝ) (z : Event) :
    F.transform v z = (F.a v * z.1 + F.b v * z.2, F.c v * z.1 + F.d v * z.2) := by
  have hz : z = z.1 • timeAxis + z.2 • spaceAxis := by
    ext <;> simp [timeAxis, spaceAxis]
  conv_lhs => rw [hz, map_add, map_smul, map_smul]
  ext <;> simp [a, b, c, d, mul_comm]

theorem c_eq {v : ℝ} (hv : v ∈ F.allowed) : F.c v = -v * F.d v := by
  have h := F.origin hv
  rw [F.transform_apply] at h
  dsimp at h
  linarith

private theorem reflected_apply {v : ℝ} (hv : v ∈ F.allowed) (z : Event) :
    F.transform (-v) z =
      (F.a v * z.1 - F.b v * z.2, -F.c v * z.1 + F.d v * z.2) := by
  rw [F.reflection hv, parity, F.transform_apply]
  ext <;> simp [parity] <;> ring

theorem d_ne_zero {v : ℝ} (hv : v ∈ F.allowed) : F.d v ≠ 0 := by
  intro hd
  have h := congrArg Prod.snd (F.inverse hv spaceAxis)
  rw [F.reflected_apply hv, F.transform_apply, F.c_eq hv, hd] at h
  norm_num [spaceAxis] at h

theorem diagonal_eq {v : ℝ} (hv : v ∈ F.allowed) : F.d v = F.a v := by
  by_cases hz : v = 0
  · subst v
    simp [a, d, F.at_rest, timeAxis, spaceAxis]
  · have hc : F.c v ≠ 0 := by rw [F.c_eq hv]; exact mul_ne_zero (neg_ne_zero.mpr hz) (F.d_ne_zero hv)
    have h := congrArg Prod.snd (F.inverse hv timeAxis)
    rw [F.reflected_apply hv] at h
    change -F.c v * F.a v + F.d v * F.c v = 0 at h
    apply sub_eq_zero.mp
    have hprod : F.c v * (F.d v - F.a v) = 0 := by linear_combination h
    exact (mul_eq_zero.mp hprod).resolve_left hc

theorem determinant_eq_one {v : ℝ} (hv : v ∈ F.allowed) :
    F.a v ^ 2 - F.b v * F.c v = 1 := by
  have h := congrArg Prod.fst (F.inverse hv timeAxis)
  rw [F.reflected_apply hv] at h
  change F.a v * F.a v - F.b v * F.c v = 1 at h
  simpa [pow_two] using h

/-- The equality of diagonals persists under composition and forces the
off-diagonal entries to be proportional with a common coefficient. -/
theorem cross_eq {u v : ℝ} (hu : u ∈ F.allowed) (hv : v ∈ F.allowed) :
    F.b u * F.c v = F.c u * F.b v := by
  obtain ⟨w, hw, hcomp⟩ := F.composition hu hv
  have h₁ := congrArg Prod.fst (hcomp timeAxis)
  have h₂ := congrArg Prod.snd (hcomp spaceAxis)
  rw [F.transform_apply u] at h₁ h₂
  change F.a u * F.a v + F.b u * F.c v = F.a w at h₁
  change F.c u * F.b v + F.d u * F.d v = F.d w at h₂
  rw [F.diagonal_eq hu, F.diagonal_eq hv, F.diagonal_eq hw] at h₂
  linarith only [h₁, h₂]

/-- Existence and uniqueness of the coefficient across the entire family.
This step is algebraic and still permits either sign of the coefficient. -/
theorem existsUnique_coefficient :
    ∃! k : ℝ, ∀ v ∈ F.allowed, F.b v = k * F.c v := by
  obtain ⟨v₀, hv₀, hn⟩ := F.nontrivial
  have hc : F.c v₀ ≠ 0 := by
    rw [F.c_eq hv₀]
    exact mul_ne_zero (neg_ne_zero.mpr hn) (F.d_ne_zero hv₀)
  refine ⟨F.b v₀ / F.c v₀, ?_, ?_⟩
  · intro v hv
    have h := F.cross_eq hv hv₀
    field_simp
    linarith only [h]
  · intro k hk
    apply (eq_div_iff hc).mpr
    exact (hk v₀ hv₀).symm

/-- The normalized candidate in coordinates. Its real domain is checked below. -/
noncomputable def boost (k v : ℝ) (z : Event) : Event :=
  ((z.1 - k * v * z.2) / Real.sqrt (1 - k * v ^ 2),
   (z.2 - v * z.1) / Real.sqrt (1 - k * v ^ 2))

theorem normalization {k v : ℝ} (hk : ∀ u ∈ F.allowed, F.b u = k * F.c u)
    (hv : v ∈ F.allowed) :
    0 < 1 - k * v ^ 2 ∧ F.a v = 1 / Real.sqrt (1 - k * v ^ 2) := by
  have ha : 0 < F.a v := F.clock hv
  have h := F.determinant_eq_one hv
  rw [hk v hv, F.c_eq hv, F.diagonal_eq hv] at h
  have hprod : F.a v ^ 2 * (1 - k * v ^ 2) = 1 := by
    linear_combination h
  have hpos : 0 < 1 - k * v ^ 2 := by
    by_contra! hn
    have := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg (F.a v)) hn
    linarith
  have hs := Real.sqrt_pos.2 hpos
  have hsq := Real.sq_sqrt hpos.le
  refine ⟨hpos, (eq_div_iff hs.ne').mpr ?_⟩
  have hsquare : (F.a v * Real.sqrt (1 - k * v ^ 2)) ^ 2 = 1 := by
    rw [mul_pow, hsq, hprod]
  have hnonneg := (mul_pos ha hs).le
  nlinarith

theorem transform_eq_boost {k v : ℝ} (hk : ∀ u ∈ F.allowed, F.b u = k * F.c u)
    (hv : v ∈ F.allowed) (z : Event) : F.transform v z = boost k v z := by
  have ⟨hp, ha⟩ := F.normalization hk hv
  rw [F.transform_apply, hk v hv, F.c_eq hv, F.diagonal_eq hv, ha]
  ext <;> dsimp [boost] <;> field_simp [(Real.sqrt_pos.2 hp).ne'] <;> ring

end Family
end Ignatowsky
