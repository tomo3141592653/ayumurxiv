import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! # Heat ratios for reversible cyclic operations -/

namespace HeatRatios

variable {Bath : Type*} [DecidableEq Bath]

/-- Positive heat is taken from the environment by the cyclic device. -/
def heatAt (bath : Bath) (q : ℝ) : Bath → ℝ := fun c => if c = bath then q else 0

/-- A unit heat intake from `a` and a heat delivery `r` to `b`. -/
def pair (a b : Bath) (r : ℝ) : Bath → ℝ := heatAt a 1 - heatAt b r

/-- Admissible cyclic heat exchanges. The work delivered by a cycle equals
the total heat it takes in (the working body returns to its initial state).
The Kelvin restriction forbids positive intake from a single environment. -/
structure Model (Bath : Type*) [DecidableEq Bath] where
  cycle : (Bath → ℝ) → Prop
  idle : cycle 0
  add {q r : Bath → ℝ} : cycle q → cycle r → cycle (q + r)
  scale (u : ℝ) (hu : 0 < u) {q : Bath → ℝ} :
    cycle q → cycle (fun b => u * q b)
  kelvin (b : Bath) (q : ℝ) : cycle (heatAt b q) → q ≤ 0

namespace Model

variable (M : Model Bath)

/-- A reversible exchange is admissible in both directions. -/
def Reversible (q : Bath → ℝ) : Prop := M.cycle q ∧ M.cycle (-q)

/-- Candidate heat-delivery ratio per unit intake. -/
def IsRatio (a b : Bath) (r : ℝ) : Prop := 0 < r ∧ M.Reversible (pair a b r)

theorem reversible_add {q r : Bath → ℝ} (hq : M.Reversible q) (hr : M.Reversible r) :
    M.Reversible (q + r) := by
  refine ⟨M.add hq.1 hr.1, ?_⟩
  simpa only [neg_add] using M.add hq.2 hr.2

theorem reversible_scale (u : ℝ) (hu : 0 < u) {q : Bath → ℝ} (hq : M.Reversible q) :
    M.Reversible (fun b => u * q b) := by
  refine ⟨M.scale u hu hq.1, ?_⟩
  simpa only [Pi.neg_def, mul_neg] using M.scale u hu hq.2

/-- Cancelling intake against the reverse of a reversible exchange tests the
remaining cycle against the single-bath restriction. -/
theorem ratio_le_of_cycle {a b : Bath} {r s : ℝ}
    (hr : M.Reversible (pair a b r)) (hs : M.cycle (pair a b s)) : r ≤ s := by
  have h := M.add hs hr.2
  have heq : pair a b s + -pair a b r = heatAt b (r - s) := by
    funext c
    simp only [pair, Pi.add_apply, Pi.neg_apply, Pi.sub_apply, heatAt]
    split_ifs <;> ring
  rw [heq] at h
  linarith [M.kelvin b (r - s) h]

theorem ratio_unique {a b : Bath} {r s : ℝ}
    (hr : M.IsRatio a b r) (hs : M.IsRatio a b s) : r = s :=
  le_antisymm (M.ratio_le_of_cycle hr.2 hs.2.1) (M.ratio_le_of_cycle hs.2 hr.2.1)

theorem ratio_refl (a : Bath) : M.IsRatio a a 1 := by
  have h : pair a a 1 = 0 := sub_self _
  exact ⟨zero_lt_one, by rw [h]; exact ⟨M.idle, by simpa using M.idle⟩⟩

theorem ratio_mul {a b c : Bath} {r s : ℝ}
    (hr : M.IsRatio a b r) (hs : M.IsRatio b c s) : M.IsRatio a c (r * s) := by
  have h := M.reversible_add hr.2 (M.reversible_scale r hr.1 hs.2)
  have heq : pair a b r + (fun d => r * pair b c s d) = pair a c (r * s) := by
    funext d
    simp only [pair, Pi.add_apply, Pi.sub_apply, heatAt]
    split_ifs <;> ring
  exact ⟨mul_pos hr.1 hs.1, heq ▸ h⟩

/-- Temperature scale calibrated by a positive value at a reference bath. -/
noncomputable def temperature (available : ∀ a b, ∃ r, M.IsRatio a b r)
    (ref : Bath) (Tref : ℝ) (b : Bath) : ℝ :=
  Tref * Classical.choose (available ref b)

theorem temperature_pos (available : ∀ a b, ∃ r, M.IsRatio a b r)
    (ref : Bath) {Tref : ℝ} (hT : 0 < Tref) (b : Bath) :
    0 < M.temperature available ref Tref b :=
  mul_pos hT (Classical.choose_spec (available ref b)).1

theorem temperature_ref (available : ∀ a b, ∃ r, M.IsRatio a b r)
    (ref : Bath) (Tref : ℝ) : M.temperature available ref Tref ref = Tref := by
  unfold temperature
  rw [M.ratio_unique (Classical.choose_spec (available ref ref)) (M.ratio_refl ref), mul_one]

theorem ratio_eq_temperature_div (available : ∀ a b, ∃ r, M.IsRatio a b r)
    (ref : Bath) {Tref : ℝ} (hT : 0 < Tref) {a b : Bath} {r : ℝ}
    (hr : M.IsRatio a b r) :
    r = M.temperature available ref Tref b / M.temperature available ref Tref a := by
  have h := M.ratio_unique
    (M.ratio_mul (Classical.choose_spec (available ref a)) hr)
    (Classical.choose_spec (available ref b))
  apply (eq_div_iff (M.temperature_pos available ref hT a).ne').mpr
  unfold temperature
  rw [← h]
  ring


/-- The positive scale is unique once its reference value is fixed. -/
theorem temperature_unique (available : ∀ a b, ∃ r, M.IsRatio a b r)
    (ref : Bath) {Tref : ℝ} (hT : 0 < Tref) {T : Bath → ℝ}
    (href : T ref = Tref)
    (hscale : ∀ {a b r}, M.IsRatio a b r → r = T b / T a) :
    T = M.temperature available ref Tref := by
  funext b
  have h := hscale (Classical.choose_spec (available ref b))
  rw [href, eq_div_iff hT.ne'] at h
  simp only [temperature]
  linarith only [h]

end Model
end HeatRatios
