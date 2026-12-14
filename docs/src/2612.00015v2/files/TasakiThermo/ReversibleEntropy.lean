import TasakiThermo.InternalEnergy
import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

open Filter Topology MeasureTheory

/-! # Entropy from reversible heat integrals -/

/-- The integral of reversible heat divided by absolute temperature.
`loop_zero` is the reversible Clausius equality for the paths under study. -/
structure ReversibleHeat (State : Type*) where
  Path : State → State → Type*
  idle (x : State) : Path x x
  reverse {x y : State} : Path x y → Path y x
  seq {x y z : State} : Path x y → Path y z → Path x z
  integral {x y : State} : Path x y → ℝ
  integral_seq {x y z : State} (p : Path x y) (q : Path y z) :
    integral (seq p q) = integral p + integral q
  loop_zero {x : State} (p : Path x x) : integral p = 0

namespace ReversibleHeat

variable {State : Type*} (H : ReversibleHeat State)

theorem integral_eq {x y : State} (p q : H.Path x y) : H.integral p = H.integral q := by
  have hp := H.loop_zero (H.seq p (H.reverse q))
  have hq := H.loop_zero (H.seq q (H.reverse q))
  rw [H.integral_seq] at hp hq
  linarith

/-- The additive-potential construction applies to the reversible integral
once the cycle identity has established equality at fixed endpoints. -/
def toAdditivePaths : AdiabaticWork State where
  Process := H.Path
  idle := H.idle
  seq := H.seq
  workOn := H.integral
  work_seq := H.integral_seq
  work_eq := H.integral_eq

noncomputable def entropy {base : State} (h : ∀ x, Nonempty (H.Path base x)) : State → ℝ :=
  H.toAdditivePaths.internalEnergy (fun x => Or.inl (h x))

theorem entropy_difference {base x y : State} (h : ∀ u, Nonempty (H.Path base u))
    (p : H.Path x y) : H.entropy h y - H.entropy h x = H.integral p :=
  H.toAdditivePaths.isInternalEnergy_internalEnergy (fun u => Or.inl (h u)) p

theorem entropy_base {base : State} (h : ∀ u, Nonempty (H.Path base u)) :
    H.entropy h base = 0 :=
  H.toAdditivePaths.internalEnergy_base (fun u => Or.inl (h u))

end ReversibleHeat

namespace EntropyDifferential

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- If nearby straight reversible paths give the increments of a potential by
integrating a continuous covector field, the field is its Fréchet derivative. -/
theorem hasFDerivAt_of_segment_integral {S : E → ℝ} {ω : E → E →L[ℝ] ℝ} {x : E}
    (hc : ContinuousAt ω x)
    (hsegment : ∀ᶠ h in 𝓝 (0 : E),
      IntervalIntegrable (fun t : ℝ => ω (x + t • h) h) volume 0 1 ∧
        S (x + h) - S x = ∫ t in (0 : ℝ)..1, ω (x + t • h) h) :
    HasFDerivAt S (ω x) x := by
  rw [hasFDerivAt_iff_isLittleO_nhds_zero, Asymptotics.isLittleO_iff]
  intro ε hε
  obtain ⟨δ, hδ, hclose⟩ := Metric.continuousAt_iff.mp hc ε hε
  have hsmall : ∀ᶠ h : E in 𝓝 0, ‖h‖ < δ := by
    filter_upwards [Metric.ball_mem_nhds (0 : E) hδ] with h hh
    simpa [Metric.mem_ball, dist_zero_right] using hh
  filter_upwards [hsegment, hsmall] with h hh hnorm
  have hconst : IntervalIntegrable (fun _ : ℝ => ω x h) volume 0 1 :=
    intervalIntegrable_const
  have herror :
      S (x + h) - S x - ω x h =
        ∫ t in (0 : ℝ)..1, (ω (x + t • h) - ω x) h := by
    change _ = ∫ t in (0 : ℝ)..1, (ω (x + t • h)) h - (ω x) h
    rw [intervalIntegral.integral_sub hh.1 hconst, hh.2, intervalIntegral.integral_const]
    simp
  rw [herror]
  have hbound := intervalIntegral.norm_integral_le_of_norm_le_const
    (a := (0 : ℝ)) (b := 1) (C := ε * ‖h‖)
    (f := fun t => (ω (x + t • h) - ω x) h) (by
      intro t ht
      have ht' : t ∈ Set.Ioc (0 : ℝ) 1 := by
        simpa [Set.uIoc_of_le zero_le_one] using ht
      have hdist : dist (x + t • h) x < δ := by
        rw [dist_eq_norm, add_sub_cancel_left, norm_smul_of_nonneg ht'.1.le]
        exact (mul_le_of_le_one_left (norm_nonneg _) ht'.2).trans_lt hnorm
      have hω : ‖ω (x + t • h) - ω x‖ ≤ ε := by
        rw [← dist_eq_norm]
        exact (hclose hdist).le
      exact ((ω (x + t • h) - ω x).le_opNorm h).trans
        (mul_le_mul_of_nonneg_right hω (norm_nonneg _)))
  simpa using hbound

/-- Covector for the heat integral in the `(U,V)` chart. -/
noncomputable def heatForm (T p : ℝ × ℝ → ℝ) (x : ℝ × ℝ) : (ℝ × ℝ) →L[ℝ] ℝ :=
  (T x)⁻¹ • (ContinuousLinearMap.fst ℝ ℝ ℝ + p x • ContinuousLinearMap.snd ℝ ℝ ℝ)

theorem heatForm_apply (T p : ℝ × ℝ → ℝ) (x h : ℝ × ℝ) :
    heatForm T p x h = (h.1 + p x * h.2) / T x := by
  simp [heatForm, div_eq_inv_mul, mul_add]

/-- On a single-phase chart, continuity of the two physical coefficients
and the reversible segment law imply the full two-coordinate derivative. -/
theorem hasFDerivAt_entropy {S T p : ℝ × ℝ → ℝ} {x : ℝ × ℝ}
    (hT : ContinuousAt T x) (hTpos : 0 < T x) (hp : ContinuousAt p x)
    (hsegment : ∀ᶠ h in 𝓝 (0 : ℝ × ℝ),
      IntervalIntegrable (fun t : ℝ => heatForm T p (x + t • h) h) volume 0 1 ∧
        S (x + h) - S x = ∫ t in (0 : ℝ)..1, heatForm T p (x + t • h) h) :
    HasFDerivAt S (heatForm T p x) x := by
  apply hasFDerivAt_of_segment_integral _ hsegment
  exact (hT.inv₀ hTpos.ne').smul (continuousAt_const.add (hp.smul continuousAt_const))


/-- Apply the local derivative theorem to the entropy built from reversible
paths. The chart only needs to describe physical paths in a neighborhood of
the point; its unused values outside the chart do not enter the derivative. -/
theorem hasFDerivAt_constructed_entropy {State : Type*} (H : ReversibleHeat State)
    {base : State} (connected : ∀ u, Nonempty (H.Path base u))
    (state : ℝ × ℝ → State) {T p : ℝ × ℝ → ℝ} {x : ℝ × ℝ}
    (hT : ContinuousAt T x) (hTpos : 0 < T x) (hp : ContinuousAt p x)
    (hpaths : ∀ᶠ h in 𝓝 (0 : ℝ × ℝ),
      IntervalIntegrable (fun t : ℝ => heatForm T p (x + t • h) h) volume 0 1 ∧
        ∃ path : H.Path (state x) (state (x + h)),
          H.integral path = ∫ t in (0 : ℝ)..1, heatForm T p (x + t • h) h) :
    HasFDerivAt (fun y => H.entropy connected (state y)) (heatForm T p x) x := by
  apply hasFDerivAt_entropy hT hTpos hp
  filter_upwards [hpaths] with h hh
  obtain ⟨hi, path, hpath⟩ := hh
  exact ⟨hi, (H.entropy_difference connected path).trans hpath⟩

end EntropyDifferential
