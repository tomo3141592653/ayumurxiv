import TasakiThermo.HeatRatios
import Mathlib.Tactic.Abel

/-! # Clausius inequality for finite heat exchanges -/

namespace HeatRatios

variable {Bath : Type*} [DecidableEq Bath]

private theorem heatAt_zero (a : Bath) : heatAt a 0 = 0 := by
  funext b
  simp [heatAt]

private theorem heatAt_add (a : Bath) (q r : ℝ) :
    heatAt a q + heatAt a r = heatAt a (q + r) := by
  funext b
  simp only [Pi.add_apply, heatAt]
  split_ifs <;> ring

private theorem heatAt_neg (a : Bath) (q : ℝ) : heatAt a (-q) = -heatAt a q := by
  funext b
  simp only [heatAt, Pi.neg_apply]
  split_ifs <;> ring

/-- The bath-wise sum of a finite list of heat exchanges. -/
def exchangeSum (xs : List (Bath × ℝ)) : Bath → ℝ :=
  (xs.map fun x => heatAt x.1 x.2).sum

/-- The total heat weighted by the reciprocal absolute temperatures. -/
noncomputable def clausiusSum (T : Bath → ℝ) (xs : List (Bath × ℝ)) : ℝ :=
  (xs.map fun x => x.2 / T x.1).sum

namespace Model

variable (M : Model Bath)

private theorem reversible_neg {q : Bath → ℝ} (h : M.Reversible q) :
    M.Reversible (-q) :=
  ⟨h.2, by simpa using h.1⟩

private theorem transport {b ref : Bath} {r : ℝ} (hr : M.IsRatio b ref r) (q : ℝ) :
    M.Reversible (heatAt ref (q * r) - heatAt b q) := by
  rcases lt_trichotomy q 0 with hneg | rfl | hpos
  · have h := M.reversible_scale (-q) (neg_pos.mpr hneg) hr.2
    have heq : (fun d => -q * pair b ref r d) = heatAt ref (q * r) - heatAt b q := by
      funext d
      simp only [pair, Pi.sub_apply, heatAt]
      split_ifs <;> ring
    exact heq ▸ h
  · simp only [zero_mul, heatAt_zero, sub_self, Reversible, neg_zero]
    exact ⟨M.idle, M.idle⟩
  · have h := M.reversible_neg (M.reversible_scale q hpos hr.2)
    have heq : -(fun d => q * pair b ref r d) = heatAt ref (q * r) - heatAt b q := by
      funext d
      simp only [pair, Pi.neg_apply, Pi.sub_apply, heatAt]
      split_ifs <;> ring
    exact heq ▸ h

variable (available : ∀ a b, ∃ r, M.IsRatio a b r) (ref : Bath)

local notation "T" => M.temperature available ref 1

private theorem collect (xs : List (Bath × ℝ)) :
    M.Reversible (heatAt ref (clausiusSum T xs) - exchangeSum xs) := by
  induction xs with
  | nil =>
    simp [exchangeSum, clausiusSum, heatAt_zero, Reversible, M.idle]
  | cons x xs ih =>
    obtain ⟨r, hr⟩ := available x.1 ref
    have hratio := M.ratio_eq_temperature_div available ref zero_lt_one hr
    rw [M.temperature_ref available ref 1] at hratio
    have h := M.reversible_add (M.transport hr x.2) ih
    rw [hratio, mul_one_div] at h
    have heq :
        (heatAt ref (x.2 / T x.1) - heatAt x.1 x.2) +
          (heatAt ref (clausiusSum T xs) - exchangeSum xs) =
        heatAt ref (clausiusSum T (x :: xs)) - exchangeSum (x :: xs) := by
      simp only [exchangeSum, clausiusSum, List.map_cons, List.sum_cons, ← heatAt_add]
      abel
    exact heq ▸ h

theorem clausiusSum_nonpos (xs : List (Bath × ℝ)) (h : M.cycle (exchangeSum xs)) :
    clausiusSum T xs ≤ 0 := by
  have h' := M.add h (M.collect available ref xs).1
  rw [add_sub_cancel] at h'
  exact M.kelvin ref _ h'

theorem clausiusSum_zero (xs : List (Bath × ℝ)) (h : M.Reversible (exchangeSum xs)) :
    clausiusSum T xs = 0 := by
  have hforward := M.clausiusSum_nonpos available ref xs h.1
  have h' := M.add h.2 (M.collect available ref xs).2
  have heq :
      -exchangeSum xs + -(heatAt ref (clausiusSum T xs) - exchangeSum xs) =
      heatAt ref (-clausiusSum T xs) := by
    rw [heatAt_neg]
    abel
  rw [heq] at h'
  linarith [M.kelvin ref _ h']

end Model
end HeatRatios
