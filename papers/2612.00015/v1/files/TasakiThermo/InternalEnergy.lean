import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-!
# Internal energy from adiabatic work

`State` describes equilibrium states of a fixed system. Work is positive when done
on the system. The first-law input is equality of the work of adiabatic processes
with the same endpoints. A reference state is comparable with every state in at
least one direction. This allows irreversible adiabatic processes.
-/

/-- Adiabatic processes equipped with measured work. -/
structure AdiabaticWork (State : Type*) where
  Process : State → State → Type*
  idle (x : State) : Process x x
  seq {x y z : State} : Process x y → Process y z → Process x z
  workOn {x y : State} : Process x y → ℝ
  work_seq {x y z : State} (p : Process x y) (q : Process y z) :
    workOn (seq p q) = workOn p + workOn q
  work_eq {x y : State} (p q : Process x y) : workOn p = workOn q

namespace AdiabaticWork

variable {State : Type*} (A : AdiabaticWork State)

/-- Every state is linked to the reference by an adiabatic process in some direction. -/
def IsReference (base : State) : Prop :=
  ∀ x, Nonempty (A.Process base x) ∨ Nonempty (A.Process x base)

/-- An internal energy reproduces the measured work of every adiabatic process. -/
def IsInternalEnergy (U : State → ℝ) : Prop :=
  ∀ ⦃x y⦄ (p : A.Process x y), U y - U x = A.workOn p

theorem work_loop {x : State} (p : A.Process x x) : A.workOn p = 0 := by
  have h := A.work_eq (A.seq p p) p
  rw [A.work_seq] at h
  linarith

/-- Use the signed work of a process linking `base` and `x`. A minus sign for the
incoming direction is a convention for the energy difference. -/
noncomputable def internalEnergy {base : State} (h : A.IsReference base) (x : State) : ℝ := by
  classical
  exact if p : Nonempty (A.Process base x) then A.workOn (Classical.choice p)
    else -A.workOn (Classical.choice ((h x).resolve_left p))

theorem internalEnergy_of_outgoing {base x : State} (h : A.IsReference base)
    (p : A.Process base x) : A.internalEnergy h x = A.workOn p := by
  classical
  unfold internalEnergy
  rw [dite_eq_left (Nonempty.intro p)]
  exact A.work_eq _ p

theorem internalEnergy_of_incoming {base x : State} (h : A.IsReference base)
    (p : A.Process x base) : A.internalEnergy h x = -A.workOn p := by
  classical
  by_cases hout : Nonempty (A.Process base x)
  · obtain ⟨q⟩ := hout
    rw [A.internalEnergy_of_outgoing h q]
    have hloop := A.work_loop (A.seq q p)
    rw [A.work_seq] at hloop
    linarith
  · unfold internalEnergy
    rw [dite_eq_right hout, A.work_eq _ p]

theorem internalEnergy_base {base : State} (h : A.IsReference base) :
    A.internalEnergy h base = 0 :=
  (A.internalEnergy_of_outgoing h (A.idle base)).trans (A.work_loop (A.idle base))

theorem isInternalEnergy_internalEnergy {base : State} (h : A.IsReference base) :
    A.IsInternalEnergy (A.internalEnergy h) := by
  intro x y p
  rcases h x with hx | hx
  · obtain ⟨q⟩ := hx
    rw [A.internalEnergy_of_outgoing h (A.seq q p), A.internalEnergy_of_outgoing h q,
      A.work_seq, add_sub_cancel_left]
  · obtain ⟨q⟩ := hx
    rcases h y with hy | hy
    · obtain ⟨r⟩ := hy
      rw [A.internalEnergy_of_outgoing h r, A.internalEnergy_of_incoming h q]
      have hwork := A.work_eq (A.seq q r) p
      rw [A.work_seq] at hwork
      linarith
    · obtain ⟨r⟩ := hy
      rw [A.internalEnergy_of_incoming h r, A.internalEnergy_of_incoming h (A.seq p r),
        A.work_seq]
      linarith

theorem IsInternalEnergy.add_const {U : State → ℝ} (hU : A.IsInternalEnergy U) (c : ℝ) :
    A.IsInternalEnergy (fun x => U x + c) := by
  intro x y p
  linarith [hU p]

/-- Two internal energies differ everywhere by their difference at the reference. -/
theorem IsInternalEnergy.diff_eq {base : State} (h : A.IsReference base)
    {U V : State → ℝ} (hU : A.IsInternalEnergy U) (hV : A.IsInternalEnergy V) (x : State) :
    V x - U x = V base - U base := by
  rcases h x with hx | hx <;> obtain ⟨p⟩ := hx <;> linarith [hU p, hV p]

/-- The additive shift between two internal energies exists and is unique. -/
theorem IsInternalEnergy.existsUnique_add_const {base : State} (h : A.IsReference base)
    {U V : State → ℝ} (hU : A.IsInternalEnergy U) (hV : A.IsInternalEnergy V) :
    ∃! c : ℝ, ∀ x, V x = U x + c := by
  refine ⟨V base - U base, ?_, ?_⟩
  · intro x
    linarith [diff_eq A h hU hV x]
  · intro c hc
    linarith [hc base]

theorem internalEnergy_change_reference {base anchor : State}
    (h : A.IsReference base) (ha : A.IsReference anchor) (x : State) :
    A.internalEnergy ha x = A.internalEnergy h x - A.internalEnergy h anchor := by
  have compare (y : State) := IsInternalEnergy.diff_eq A h
    (A.isInternalEnergy_internalEnergy h) (A.isInternalEnergy_internalEnergy ha) y
  linarith [compare x, compare anchor, A.internalEnergy_base ha]

/-- The normalization can be imposed at any state, including one which is not itself
comparable to all states. -/
theorem existsUnique_internalEnergy {base : State} (h : A.IsReference base) (anchor : State) :
    ∃! U : State → ℝ, A.IsInternalEnergy U ∧ U anchor = 0 := by
  let U := A.internalEnergy h
  have hU := A.isInternalEnergy_internalEnergy h
  have hshift := IsInternalEnergy.add_const A hU (-U anchor)
  refine ⟨fun x => U x + -U anchor, ⟨hshift, add_neg_cancel _⟩, ?_⟩
  intro V hV
  have hz := IsInternalEnergy.diff_eq A h hshift hV.1 anchor
  have hx (x : State) := IsInternalEnergy.diff_eq A h hshift hV.1 x
  funext x
  linarith [hx x, hz, hV.2, add_neg_cancel (U anchor)]

end AdiabaticWork
