import TasakiThermo.Operations
import TasakiThermo.HeatRatios
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Algebra.Order.Archimedean.Real.Basic

open Topology Filter

/-! # Helmholtz work and the Gibbs variational principle -/

namespace FreeEnergy

/-- Helmholtz free energy at constant temperature. -/
noncomputable def helmholtz {State : Type*} (U S : State → ℝ) (T : ℝ) (x : State) : ℝ :=
  U x - T * S x

variable {State Bath : Type*} (O : ThermalOperations State Bath)
variable {U S : State → ℝ} {T : ℝ} {bath : Bath} {x y : State}

/-- The isothermal entropy inequality bounds the work delivered in the operation. -/
theorem work_le_helmholtz {p : O.Process x y}
    (h : O.heatIn U p ≤ T * (S y - S x)) :
    -O.workOn p ≤ helmholtz U S T x - helmholtz U S T y := by
  unfold helmholtz ThermalOperations.heatIn at *
  linarith only [h]

/-- If an admissible isothermal operation saturates the heat inequality,
the Helmholtz drop is the attained maximum work. -/
theorem maximum_work_helmholtz
    (hbound : ∀ p : O.Process x y, O.isothermal bath p → O.heatIn U p ≤ T * (S y - S x))
    (hattain : ∃ p : O.Process x y, O.isothermal bath p ∧ O.heatIn U p = T * (S y - S x)) :
    O.IsMaximumWork bath x y (helmholtz U S T x - helmholtz U S T y) := by
  obtain ⟨p, hp, heq⟩ := hattain
  refine ⟨⟨p, hp, ?_⟩, ?_⟩
  · unfold helmholtz ThermalOperations.heatIn at *
    linarith only [heq]
  · intro w hw
    obtain ⟨q, hq, rfl⟩ := hw
    exact work_le_helmholtz O (hbound q hq)

/-- A reversible isothermal witness supplies both the bound and its attainment.
For this comparison the operation model must realize a forward operation
followed by the witness's reverse as a single-bath cycle. -/
theorem maximum_work_of_kelvin [DecidableEq Bath] (M : HeatRatios.Model Bath)
    (forward : O.Process x y) (backward : O.Process y x)
    (hiso : O.isothermal bath forward) (hrev : O.Reverses forward backward)
    (heq : O.heatIn U forward = T * (S y - S x))
    (hcycle : ∀ p : O.Process x y, O.isothermal bath p →
      M.cycle (HeatRatios.heatAt bath (O.heatIn U p + O.heatIn U backward))) :
    O.IsMaximumWork bath x y (helmholtz U S T x - helmholtz U S T y) := by
  refine maximum_work_helmholtz O ?_ ⟨forward, hiso, heq⟩
  intro p hp
  have h := M.kelvin bath _ (hcycle p hp)
  rw [O.heatIn_reverse U hrev, heq] at h
  linarith

/-- A process saturates the isothermal entropy inequality precisely
when it reaches the Helmholtz drop. -/
theorem work_eq_helmholtz_iff {p : O.Process x y} :
    -O.workOn p = helmholtz U S T x - helmholtz U S T y ↔
      O.heatIn U p = T * (S y - S x) := by
  unfold helmholtz ThermalOperations.heatIn
  constructor <;> intro h <;> linarith only [h]

/-- Gibbs free energy at fixed temperature after minimizing over volumes. -/
noncomputable def gibbs (D : Set ℝ) (F : ℝ → ℝ) (p : ℝ) : ℝ :=
  sInf ((fun v => F v + p * v) '' D)

/-- Negative Legendre–Fenchel transform at slope `-p`, restricted to `D`. -/
theorem gibbs_eq_neg_legendreFenchel (D : Set ℝ) (F : ℝ → ℝ) (p : ℝ) :
    gibbs D F p = -sSup ((fun v => (-p) * v - F v) '' D) := by
  unfold gibbs
  rw [← Real.sInf_neg]
  congr 1
  ext a
  constructor
  · rintro ⟨v, hv, rfl⟩
    change -(F v + p * v) ∈ ((fun v => (-p) * v - F v) '' D)
    exact ⟨v, hv, by ring⟩
  · intro ha
    change -a ∈ ((fun v => (-p) * v - F v) '' D) at ha
    obtain ⟨v, hv, heq⟩ := ha
    exact ⟨v, hv, by linarith only [heq]⟩

theorem equilibrium_iff_gibbs {D : Set ℝ} {F : ℝ → ℝ} {p v : ℝ} (hv : v ∈ D)
    (hbdd : BddBelow ((fun w => F w + p * w) '' D)) :
    (∀ w ∈ D, F v + p * v ≤ F w + p * w) ↔ F v + p * v = gibbs D F p := by
  constructor
  · intro h
    have hleast : IsLeast ((fun w => F w + p * w) '' D) (F v + p * v) :=
      ⟨⟨v, hv, rfl⟩, by rintro _ ⟨w, hw, rfl⟩; exact h w hw⟩
    exact hleast.csInf_eq.symm
  · intro h w hw
    rw [h]
    exact csInf_le hbdd ⟨w, hw, rfl⟩

/-- For a differentiable interior volume, minimization imposes mechanical balance. -/
theorem slope_eq_neg_pressure {D : Set ℝ} {F : ℝ → ℝ} {p v dF : ℝ}
    (hD : D ∈ 𝓝 v) (hF : HasDerivAt F dF v)
    (hmin : ∀ w ∈ D, F v + p * v ≤ F w + p * w) :
    dF = -p := by
  have hlocal : IsLocalMin (fun w => F w + p * w) v := by
    filter_upwards [hD] with w hw using hmin w hw
  have hderiv : HasDerivAt (fun w => F w + p * w) (dF + p) v := by
    have hp : HasDerivAt (fun w : ℝ => p * w) p v := by
      simpa using (hasDerivAt_id v : HasDerivAt (fun x : ℝ => x) 1 v).const_mul p
    change HasDerivAt (F + (fun w : ℝ => p * w)) (dF + p) v
    exact hF.add hp
  linarith [hlocal.hasDerivAt_eq_zero hderiv]

end FreeEnergy
