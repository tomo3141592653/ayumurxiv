import TasakiThermo.Operations
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-! # A closed four-stroke Carnot cycle for a calorically perfect ideal gas -/

namespace IdealGas

/-- A fixed amount of gas, with constant molar heat capacity. -/
structure Gas where
  n : ℝ
  R : ℝ
  cV : ℝ
  V₀ : ℝ
  n_pos : 0 < n
  R_pos : 0 < R
  cV_pos : 0 < cV
  V₀_pos : 0 < V₀

namespace Gas

variable (G : Gas)

/-- The path parameter is log volume relative to the initial volume. -/
noncomputable def volume (t : ℝ) : ℝ := G.V₀ * Real.exp t
noncomputable def pressure (T V : ℝ) : ℝ := G.n * G.R * T / V
noncomputable def energy (T : ℝ) : ℝ := G.n * G.cV * T
noncomputable def exponent : ℝ := G.R / G.cV

theorem volume_pos (t : ℝ) : 0 < G.volume t := mul_pos G.V₀_pos (Real.exp_pos t)

theorem volume_hasDerivAt (t : ℝ) : HasDerivAt G.volume (G.volume t) t :=
  (Real.hasDerivAt_exp t).const_mul G.V₀

theorem pressure_mul_volume (T : ℝ) {V : ℝ} (hV : 0 < V) :
    G.pressure T V * V = G.n * G.R * T := by
  unfold pressure
  exact div_mul_cancel₀ _ hV.ne'

theorem exponent_pos : 0 < G.exponent := div_pos G.R_pos G.cV_pos

/-- Temperature of an adiabat anchored at log volume `anchor`. -/
noncomputable def adiabat (T anchor t : ℝ) : ℝ :=
  T * Real.exp (-G.exponent * (t - anchor))

theorem adiabat_anchor (T anchor : ℝ) : G.adiabat T anchor anchor = T := by
  simp [adiabat]

theorem adiabat_pos {T : ℝ} (hT : 0 < T) (anchor t : ℝ) : 0 < G.adiabat T anchor t :=
  mul_pos hT (Real.exp_pos _)

theorem adiabat_hasDerivAt (T anchor t : ℝ) :
    HasDerivAt (G.adiabat T anchor) (-G.exponent * G.adiabat T anchor t) t := by
  have hid : HasDerivAt (fun x : ℝ => x) 1 t := hasDerivAt_id t
  have h := (((hid.sub_const anchor).const_mul (-G.exponent)).exp).const_mul T
  have heq : T * (Real.exp (-G.exponent * (t - anchor)) * (-G.exponent * 1)) =
      -G.exponent * G.adiabat T anchor t := by
    unfold adiabat
    ring
  rw [heq] at h
  exact h

/-- Shift in log volume to cool from `Th` to `Tc` along an adiabat. -/
noncomputable def coolingWidth (Th Tc : ℝ) : ℝ := Real.log (Th / Tc) / G.exponent

theorem coolingWidth_pos {Th Tc : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) :
    0 < G.coolingWidth Th Tc := by
  exact div_pos (Real.log_pos ((one_lt_div hTc).2 ht)) G.exponent_pos

theorem adiabat_cold {Th Tc : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) (a : ℝ) :
    G.adiabat Th a (a + G.coolingWidth Th Tc) = Tc := by
  have hTh := hTc.trans ht
  have harg : -G.exponent * (a + G.coolingWidth Th Tc - a) = -Real.log (Th / Tc) := by
    rw [add_sub_cancel_left, coolingWidth]
    field_simp [G.exponent_pos.ne']
  rw [adiabat, harg, Real.exp_neg, Real.exp_log (div_pos hTh hTc)]
  field_simp

/-- A stroke specifies a temperature profile and an oriented interval in log volume. -/
structure Stroke where
  temperature : ℝ → ℝ
  startAt : ℝ
  endAt : ℝ

noncomputable def start (s : Stroke) : ℝ × ℝ := (s.temperature s.startAt, G.volume s.startAt)
noncomputable def finish (s : Stroke) : ℝ × ℝ := (s.temperature s.endAt, G.volume s.endAt)

noncomputable def workOn (s : Stroke) : ℝ :=
  ThermalOperations.pressureWork (fun t => G.pressure (s.temperature t) (G.volume t))
    (deriv G.volume) s.startAt s.endAt

noncomputable def heatIn (s : Stroke) : ℝ :=
  G.energy (s.temperature s.endAt) - G.energy (s.temperature s.startAt) - G.workOn s

theorem work_formula (s : Stroke) :
    G.workOn s = -(∫ t in s.startAt..s.endAt, G.n * G.R * s.temperature t) := by
  unfold workOn ThermalOperations.pressureWork
  have heq : (fun t => G.pressure (s.temperature t) (G.volume t) * deriv G.volume t) =
      (fun t => G.n * G.R * s.temperature t) := by
    funext t
    rw [(G.volume_hasDerivAt t).deriv, G.pressure_mul_volume _ (G.volume_pos t)]
  rw [heq]

def isotherm (T a b : ℝ) : Stroke := ⟨fun _ => T, a, b⟩
noncomputable def adiabatStroke (T anchor a b : ℝ) : Stroke := ⟨G.adiabat T anchor, a, b⟩

theorem isotherm_work (T a b : ℝ) :
    G.workOn (isotherm T a b) = -(G.n * G.R * T * (b - a)) := by
  rw [G.work_formula]
  simp only [isotherm, intervalIntegral.integral_const, smul_eq_mul]
  ring

theorem isotherm_heat (T a b : ℝ) :
    G.heatIn (isotherm T a b) = G.n * G.R * T * (b - a) := by
  rw [heatIn, G.isotherm_work]
  simp [isotherm]

theorem adiabat_energy_hasDerivAt (T anchor t : ℝ) :
    HasDerivAt (fun u => G.energy (G.adiabat T anchor u))
      (-(G.n * G.R * G.adiabat T anchor t)) t := by
  have h := (G.adiabat_hasDerivAt T anchor t).const_mul (G.n * G.cV)
  have heq : G.n * G.cV * (-G.exponent * G.adiabat T anchor t) =
      -(G.n * G.R * G.adiabat T anchor t) := by
    unfold exponent
    field_simp [G.cV_pos.ne']
  rw [heq] at h
  exact h

theorem adiabat_work (T anchor a b : ℝ) :
    G.workOn (G.adiabatStroke T anchor a b) =
      G.energy (G.adiabat T anchor b) - G.energy (G.adiabat T anchor a) := by
  have hcont : Continuous (G.adiabat T anchor) :=
    continuous_iff_continuousAt.mpr fun t => (G.adiabat_hasDerivAt T anchor t).continuousAt
  have hderiv : ∀ t ∈ Set.uIcc a b, HasDerivAt (fun u => G.energy (G.adiabat T anchor u))
      (-(G.n * G.R * G.adiabat T anchor t)) t := fun t _ => G.adiabat_energy_hasDerivAt T anchor t
  have hi : IntervalIntegrable (fun t => -(G.n * G.R * G.adiabat T anchor t))
      MeasureTheory.volume a b := ((continuous_const.mul hcont).neg).intervalIntegrable a b
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hi
  rw [intervalIntegral.integral_neg] at h
  simpa [G.work_formula, adiabatStroke] using h

theorem adiabat_heat (T anchor a b : ℝ) : G.heatIn (G.adiabatStroke T anchor a b) = 0 := by
  rw [heatIn, G.adiabat_work]
  simp [adiabatStroke]

/-- The four oriented paths, in order around the cycle. -/
structure Cycle where
  hotExpansion : Stroke
  insulatedExpansion : Stroke
  coldCompression : Stroke
  insulatedCompression : Stroke

noncomputable def carnot (Th Tc width : ℝ) : Cycle :=
  let cooling := G.coolingWidth Th Tc
  ⟨isotherm Th 0 width, G.adiabatStroke Th width width (width + cooling),
    isotherm Tc (width + cooling) cooling, G.adiabatStroke Th 0 cooling 0⟩

theorem carnot_closed {Th Tc : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) (width : ℝ) :
    let C := G.carnot Th Tc width
    G.finish C.hotExpansion = G.start C.insulatedExpansion ∧
    G.finish C.insulatedExpansion = G.start C.coldCompression ∧
    G.finish C.coldCompression = G.start C.insulatedCompression ∧
    G.finish C.insulatedCompression = G.start C.hotExpansion := by
  have hwidth := G.adiabat_cold hTc ht width
  have hzero := G.adiabat_cold hTc ht 0
  simp only [zero_add] at hzero
  simp [carnot, start, finish, isotherm, adiabatStroke, G.adiabat_anchor, hwidth, hzero]

theorem carnot_directions {Th Tc width : ℝ}
    (hTc : 0 < Tc) (ht : Tc < Th) (hw : 0 < width) :
    let C := G.carnot Th Tc width
    C.hotExpansion.startAt < C.hotExpansion.endAt ∧
    C.insulatedExpansion.startAt < C.insulatedExpansion.endAt ∧
    C.coldCompression.endAt < C.coldCompression.startAt ∧
    C.insulatedCompression.endAt < C.insulatedCompression.startAt := by
  have hc := G.coolingWidth_pos hTc ht
  dsimp [carnot, isotherm, adiabatStroke]
  exact ⟨hw, by linarith, by linarith, hc⟩

theorem carnot_positive_temperature {Th Tc : ℝ}
    (hTc : 0 < Tc) (ht : Tc < Th) (width t : ℝ) :
    let C := G.carnot Th Tc width
    0 < C.hotExpansion.temperature t ∧ 0 < C.insulatedExpansion.temperature t ∧
    0 < C.coldCompression.temperature t ∧ 0 < C.insulatedCompression.temperature t := by
  have hTh := hTc.trans ht
  exact ⟨hTh, G.adiabat_pos hTh width t, hTc, G.adiabat_pos hTh 0 t⟩

theorem carnot_heat (Th Tc width : ℝ) :
    let C := G.carnot Th Tc width
    G.heatIn C.hotExpansion = G.n * G.R * Th * width ∧
    G.heatIn C.insulatedExpansion = 0 ∧
    G.heatIn C.coldCompression = -(G.n * G.R * Tc * width) ∧
    G.heatIn C.insulatedCompression = 0 := by
  simp [carnot, G.isotherm_heat, G.adiabat_heat, mul_neg]

theorem carnot_work {Th Tc : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) (width : ℝ) :
    let C := G.carnot Th Tc width
    G.workOn C.hotExpansion = -(G.n * G.R * Th * width) ∧
    G.workOn C.insulatedExpansion = G.energy Tc - G.energy Th ∧
    G.workOn C.coldCompression = G.n * G.R * Tc * width ∧
    G.workOn C.insulatedCompression = G.energy Th - G.energy Tc := by
  have hwidth := G.adiabat_cold hTc ht width
  have hzero := G.adiabat_cold hTc ht 0
  simp only [zero_add] at hzero
  simp [carnot, G.isotherm_work, G.adiabat_work, G.adiabat_anchor, hwidth, hzero, mul_neg]

noncomputable def netWork (C : Cycle) : ℝ :=
  -(G.workOn C.hotExpansion + G.workOn C.insulatedExpansion +
    G.workOn C.coldCompression + G.workOn C.insulatedCompression)

noncomputable def efficiency (C : Cycle) : ℝ := G.netWork C / G.heatIn C.hotExpansion

theorem carnot_netWork {Th Tc : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) (width : ℝ) :
    G.netWork (G.carnot Th Tc width) = G.n * G.R * (Th - Tc) * width := by
  obtain ⟨hh, he, hc, hcomp⟩ := G.carnot_work hTc ht width
  rw [netWork, hh, he, hc, hcomp]
  ring

theorem carnot_efficiency {Th Tc width : ℝ} (hTc : 0 < Tc) (ht : Tc < Th) (hw : 0 < width) :
    let C := G.carnot Th Tc width
    0 < G.heatIn C.hotExpansion ∧ 0 < G.netWork C ∧ G.efficiency C = 1 - Tc / Th := by
  have hTh := hTc.trans ht
  have hheat := (G.carnot_heat Th Tc width).1
  have hwork := G.carnot_netWork hTc ht width
  dsimp only
  rw [efficiency, hheat, hwork]
  refine ⟨mul_pos (mul_pos (mul_pos G.n_pos G.R_pos) hTh) hw,
    mul_pos (mul_pos (mul_pos G.n_pos G.R_pos) (sub_pos.mpr ht)) hw, ?_⟩
  field_simp [G.n_pos.ne', G.R_pos.ne', hTh.ne', hw.ne']

end Gas
end IdealGas
