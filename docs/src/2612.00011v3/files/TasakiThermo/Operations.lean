import TasakiThermo.InternalEnergy
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-! # Operations, measured work, and heat -/

/-- Equilibrium-to-equilibrium operations. An isothermal operation is labelled
by its environment; the environment labels carry no numerical scale. -/
structure ThermalOperations (State Bath : Type*) where
  Process : State → State → Type*
  idle (x : State) : Process x x
  seq {x y z : State} : Process x y → Process y z → Process x z
  workOn {x y : State} : Process x y → ℝ
  work_seq {x y z : State} (p : Process x y) (q : Process y z) :
    workOn (seq p q) = workOn p + workOn q
  adiabatic {x y : State} : Process x y → Prop
  adiabatic_idle (x : State) : adiabatic (idle x)
  adiabatic_seq {x y z : State} {p : Process x y} {q : Process y z} :
    adiabatic p → adiabatic q → adiabatic (seq p q)
  isothermal (bath : Bath) {x y : State} : Process x y → Prop

namespace ThermalOperations

variable {State Bath : Type*} (O : ThermalOperations State Bath)

/-- Restrict general operations to their adiabatic part using the first-law work axiom. -/
def toAdiabaticWork (h : ∀ ⦃x y⦄ (p q : O.Process x y),
    O.adiabatic p → O.adiabatic q → O.workOn p = O.workOn q) : AdiabaticWork State where
  Process x y := {p : O.Process x y // O.adiabatic p}
  idle x := ⟨O.idle x, O.adiabatic_idle x⟩
  seq p q := ⟨O.seq p.val q.val, O.adiabatic_seq p.property q.property⟩
  workOn p := O.workOn p.val
  work_seq p q := O.work_seq p.val q.val
  work_eq p q := h p.val q.val p.property q.property

/-- The work component of a reversal undoes the original work exchange. -/
def Reverses {x y : State} (p : O.Process x y) (q : O.Process y x) : Prop :=
  O.workOn q = -O.workOn p

/-- Largest work delivered to the exterior among operations at a given environment. -/
def IsMaximumWork (bath : Bath) (x y : State) (w : ℝ) : Prop :=
  IsGreatest {v | ∃ p : O.Process x y, O.isothermal bath p ∧ v = -O.workOn p} w

/-- Heat received by the system. -/
noncomputable def heatIn (U : State → ℝ) {x y : State} (p : O.Process x y) : ℝ :=
  U y - U x - O.workOn p

theorem heatIn_seq (U : State → ℝ) {x y z : State} (p : O.Process x y) (q : O.Process y z) :
    O.heatIn U (O.seq p q) = O.heatIn U p + O.heatIn U q := by
  simp only [heatIn, O.work_seq]
  ring

theorem heatIn_shift (U : State → ℝ) (c : ℝ) {x y : State} (p : O.Process x y) :
    O.heatIn (fun x => U x + c) p = O.heatIn U p := by
  unfold heatIn
  ring

theorem heatIn_reverse (U : State → ℝ) {x y : State} {p : O.Process x y}
    {q : O.Process y x} (h : O.Reverses p q) :
    O.heatIn U q = -O.heatIn U p := by
  simp only [heatIn, Reverses] at *
  rw [h]
  ring

theorem heatIn_adiabatic (h : ∀ ⦃x y⦄ (p q : O.Process x y),
    O.adiabatic p → O.adiabatic q → O.workOn p = O.workOn q)
    {U : State → ℝ} (hU : (O.toAdiabaticWork h).IsInternalEnergy U)
    {x y : State} {p : O.Process x y} (hp : O.adiabatic p) :
    O.heatIn U p = 0 :=
  sub_eq_zero.mpr (hU ⟨p, hp⟩)

/-- Quasistatic work evaluated from pressure and the derivative of volume in a
path parameter. Equality to a measured work is a constitutive hypothesis. -/
noncomputable def pressureWork (p dV : ℝ → ℝ) (a b : ℝ) : ℝ :=
  -(∫ t in a..b, p t * dV t)

theorem pressureWork_reverse (p dV : ℝ → ℝ) (a b : ℝ) :
    pressureWork p dV b a = -pressureWork p dV a b := by
  unfold pressureWork
  rw [intervalIntegral.integral_symm]

theorem pressureWork_split (p dV : ℝ → ℝ) {a b c : ℝ}
    (hab : IntervalIntegrable (fun t => p t * dV t) MeasureTheory.volume a b)
    (hbc : IntervalIntegrable (fun t => p t * dV t) MeasureTheory.volume b c) :
    pressureWork p dV a c = pressureWork p dV a b + pressureWork p dV b c := by
  unfold pressureWork
  rw [← intervalIntegral.integral_add_adjacent_intervals hab hbc, neg_add]

end ThermalOperations
