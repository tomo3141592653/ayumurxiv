import TasakiThermo.Book.Fluid

/-!
# 温度の熱力学的な意味: `∂S/∂U|_V = 1/T` と `∂U/∂S|_V = T`

Callen の要請 III は、エントロピー `S(U, V)` が `U` について微分可能で単調増加であることを置く。
田崎の体系では `S` は温度 `T` の関数として作られていて、`S` の `T` についての微分可能性は出ない。
それでも、体積を止めて `U` と `S` を互いの関数として見ると、両方向に微分可能で、
`dS/dU = 1/T`, `dU/dS = T` になる。使うのは Kelvin の原理の二つの等温サイクル
（`le_En_sub`, `En_sub_le`）と、`U`, `S` の連続性だけ。
-/

namespace Tasaki

namespace Thermo

open Set Filter Topology

/-- 媒介変数 `t` で表した二つの関数 `φ`, `ψ` について、`ψ` が連続で狭義単調増加、
差分商 `Δφ/Δψ` が連続関数 `r` の `t` と `T` での値に挟まれるなら、
`σ(ψ t) = φ t` を満たす `σ` は `ψ T` で微分可能で、微分は `r T`。 -/
theorem hasDerivAt_of_param {φ ψ r σ : ℝ → ℝ} {T : ℝ} (hT : 0 < T)
    (hψc : ContinuousOn ψ (Ioi 0)) (hψm : StrictMonoOn ψ (Ioi 0))
    (hσ : ∀ t, 0 < t → σ (ψ t) = φ t) (hr : ContinuousAt r T)
    (hq : ∀ t, 0 < t → t ≠ T →
      min (r t) (r T) ≤ (φ t - φ T) / (ψ t - ψ T) ∧
        (φ t - φ T) / (ψ t - ψ T) ≤ max (r t) (r T)) :
    HasDerivAt σ (r T) (ψ T) := by
  rw [hasDerivAt_iff_tendsto_slope, Metric.tendsto_nhdsWithin_nhds]
  intro ε hε
  obtain ⟨η, hη, hη'⟩ := Metric.continuousAt_iff.1 hr ε hε
  obtain ⟨η₁, hη₁p, hη₁a, hη₁b⟩ : ∃ η₁ : ℝ, 0 < η₁ ∧ η₁ ≤ η / 2 ∧ η₁ ≤ T / 2 :=
    ⟨min (η / 2) (T / 2), lt_min (by linarith) (by linarith), min_le_left _ _, min_le_right _ _⟩
  have hlo : 0 < T - η₁ := by linarith
  have hhi : 0 < T + η₁ := by linarith
  have m₁ : ψ (T - η₁) < ψ T := hψm hlo hT (sub_lt_self T hη₁p)
  have m₂ : ψ T < ψ (T + η₁) := hψm hT hhi (lt_add_of_pos_right T hη₁p)
  refine ⟨min (ψ (T + η₁) - ψ T) (ψ T - ψ (T - η₁)), lt_min (by linarith) (by linarith), ?_⟩
  intro u hu hd
  rw [Real.dist_eq] at hd
  have hd₁ := lt_of_lt_of_le hd (min_le_left _ _)
  have hd₂ := lt_of_lt_of_le hd (min_le_right _ _)
  have hu₁ : u ∈ Icc (ψ (T - η₁)) (ψ (T + η₁)) := by
    constructor <;> [linarith [neg_abs_le (u - ψ T)]; linarith [le_abs_self (u - ψ T)]]
  have sub : Icc (T - η₁) (T + η₁) ⊆ Ioi 0 := fun x hx => lt_of_lt_of_le hlo hx.1
  obtain ⟨t, ht, rfl⟩ := intermediate_value_Icc (by linarith) (hψc.mono sub) hu₁
  have ht0 : 0 < t := sub ht
  have htT : t ≠ T := by rintro rfl; exact hu rfl
  have hdist : dist t T < η := by
    rw [Real.dist_eq, abs_lt]
    constructor <;> linarith [ht.1, ht.2]
  have hrt := hη' hdist
  rw [Real.dist_eq] at hrt
  rw [slope_def_field, hσ t ht0, hσ T hT, Real.dist_eq, abs_lt]
  obtain ⟨q₁, q₂⟩ := hq t ht0 htT
  constructor
  · rcases le_total (r t) (r T) with h | h
    · rw [min_eq_left h] at q₁; linarith [abs_lt.1 hrt]
    · rw [min_eq_right h] at q₁; linarith
  · rcases le_total (r t) (r T) with h | h
    · rw [max_eq_right h] at q₂; linarith
    · rw [max_eq_left h] at q₂; linarith [abs_lt.1 hrt]

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] {M : Thermo V} {xr : V} {Sr : ℝ}

namespace Fluid

variable (L : M.Fluid xr Sr)

/-- 体積を止めて、`a < b` なら `a ΔS ≤ ΔU ≤ b ΔS` かつ `ΔS > 0`。 -/
theorem bounds {a b v : ℝ} (ha : 0 < a) (hab : a < b) (hv : 0 < v) :
    a * (L.S (b, v) - L.S (a, v)) ≤ L.U (b, v) - L.U (a, v) ∧
      L.U (b, v) - L.U (a, v) ≤ b * (L.S (b, v) - L.S (a, v)) ∧ L.S (a, v) < L.S (b, v) :=
  ⟨M.le_En_sub (L.conn v hv) ha hab, M.En_sub_le (L.conn v hv) ha hab,
    M.ent_strictMono (L.conn v hv) ha hab⟩

theorem U_strictMonoOn {v : ℝ} (hv : 0 < v) : StrictMonoOn (fun t => L.U (t, v)) (Ioi 0) := by
  intro a ha b _ hab
  obtain ⟨h₁, -, h₃⟩ := L.bounds (a := a) (b := b) ha hab hv
  have : 0 < a * (L.S (b, v) - L.S (a, v)) := mul_pos ha (by linarith)
  simp only; linarith

theorem S_strictMonoOn {v : ℝ} (hv : 0 < v) : StrictMonoOn (fun t => L.S (t, v)) (Ioi 0) :=
  fun a ha b _ hab => (L.bounds (a := a) (b := b) ha hab hv).2.2

theorem U_continuousOn {v : ℝ} (hv : 0 < v) : ContinuousOn (fun t => L.U (t, v)) (Ioi 0) :=
  fun t ht => (L.U_continuousAt_T (ht : 0 < t) hv).continuousWithinAt

theorem S_continuousOn {v : ℝ} (hv : 0 < v) : ContinuousOn (fun t => L.S (t, v)) (Ioi 0) :=
  fun t ht => ((L.S_continuousAt (u := (t, v)) ⟨ht, hv⟩).comp
    (f := fun t' : ℝ => (t', v)) (by fun_prop)).continuousWithinAt

/-- 体積を止めたエントロピーをエネルギーの関数と見ると、微分は `1/T`（Callen の要請 III の中身）。 -/
theorem entropy_of_energy {v : ℝ} (hv : 0 < v) :
    ∃ σ : ℝ → ℝ, (∀ t, 0 < t → σ (L.U (t, v)) = L.S (t, v)) ∧
      ∀ T, 0 < T → HasDerivAt σ (1 / T) (L.U (T, v)) := by
  set ψ := fun t => L.U (t, v)
  have inv : LeftInvOn (Function.invFunOn ψ (Ioi 0)) ψ (Ioi 0) :=
    (L.U_strictMonoOn hv).injOn.leftInvOn_invFunOn
  refine ⟨fun u => L.S (Function.invFunOn ψ (Ioi 0) u, v), fun t ht => congrArg (fun x => L.S (x, v)) (inv ht), ?_⟩
  intro T hT
  refine hasDerivAt_of_param (σ := fun u => L.S (Function.invFunOn ψ (Ioi 0) u, v)) (ψ := ψ)
    (φ := fun t => L.S (t, v)) (r := fun t => 1 / t) hT
    (L.U_continuousOn hv) (L.U_strictMonoOn hv) (fun t ht => congrArg (fun x => L.S (x, v)) (inv ht))
    (continuousAt_const.div continuousAt_id hT.ne') ?_
  intro t ht htT
  rcases lt_or_gt_of_ne htT with h | h
  · obtain ⟨b₁, b₂, b₃⟩ := L.bounds ht h hv
    have hD : 0 < ψ T - ψ t := by
      have : 0 < t * (L.S (T, v) - L.S (t, v)) := mul_pos ht (by linarith)
      simp only [ψ]; linarith
    have e : (L.S (t, v) - L.S (T, v)) / (ψ t - ψ T) = (L.S (T, v) - L.S (t, v)) / (ψ T - ψ t) := by
      rw [← neg_sub, ← neg_sub (ψ T), neg_div_neg_eq]
    simp only [e]
    rw [min_eq_right (one_div_le_one_div_of_le ht h.le), max_eq_left (one_div_le_one_div_of_le ht h.le)]
    constructor
    · rw [le_div_iff₀ hD]; rw [div_mul_eq_mul_div, div_le_iff₀ hT]; simp only [ψ]; linarith
    · rw [div_le_iff₀ hD]; rw [div_mul_eq_mul_div, le_div_iff₀ ht]; simp only [ψ]; linarith
  · obtain ⟨b₁, b₂, b₃⟩ := L.bounds hT h hv
    have hD : 0 < ψ t - ψ T := by
      have : 0 < T * (L.S (t, v) - L.S (T, v)) := mul_pos hT (by linarith)
      simp only [ψ]; linarith
    rw [min_eq_left (one_div_le_one_div_of_le hT h.le), max_eq_right (one_div_le_one_div_of_le hT h.le)]
    constructor
    · rw [le_div_iff₀ hD]; rw [div_mul_eq_mul_div, div_le_iff₀ ht]; simp only [ψ]; linarith
    · rw [div_le_iff₀ hD]; rw [div_mul_eq_mul_div, le_div_iff₀ hT]; simp only [ψ]; linarith

/-- 逆向き: 体積を止めたエネルギーをエントロピーの関数と見ると、微分は温度 `T`。 -/
theorem energy_of_entropy {v : ℝ} (hv : 0 < v) :
    ∃ e : ℝ → ℝ, (∀ t, 0 < t → e (L.S (t, v)) = L.U (t, v)) ∧
      ∀ T, 0 < T → HasDerivAt e T (L.S (T, v)) := by
  set ψ := fun t => L.S (t, v)
  have inv : LeftInvOn (Function.invFunOn ψ (Ioi 0)) ψ (Ioi 0) :=
    (L.S_strictMonoOn hv).injOn.leftInvOn_invFunOn
  refine ⟨fun u => L.U (Function.invFunOn ψ (Ioi 0) u, v), fun t ht => congrArg (fun x => L.U (x, v)) (inv ht), ?_⟩
  intro T hT
  refine hasDerivAt_of_param (σ := fun u => L.U (Function.invFunOn ψ (Ioi 0) u, v)) (ψ := ψ)
    (φ := fun t => L.U (t, v)) (r := fun t => t) hT
    (L.S_continuousOn hv) (L.S_strictMonoOn hv) (fun t ht => congrArg (fun x => L.U (x, v)) (inv ht))
    continuousAt_id ?_
  intro t ht htT
  rcases lt_or_gt_of_ne htT with h | h
  · obtain ⟨b₁, b₂, b₃⟩ := L.bounds ht h hv
    have hD : 0 < ψ T - ψ t := by simp only [ψ]; linarith
    have e : (L.U (t, v) - L.U (T, v)) / (ψ t - ψ T) = (L.U (T, v) - L.U (t, v)) / (ψ T - ψ t) := by
      rw [← neg_sub, ← neg_sub (ψ T), neg_div_neg_eq]
    simp only [e]
    rw [min_eq_left h.le, max_eq_right h.le]
    constructor
    · rw [le_div_iff₀ hD]; simp only [ψ]; linarith
    · rw [div_le_iff₀ hD]; simp only [ψ]; linarith
  · obtain ⟨b₁, b₂, b₃⟩ := L.bounds hT h hv
    have hD : 0 < ψ t - ψ T := by simp only [ψ]; linarith
    rw [min_eq_right h.le, max_eq_left h.le]
    constructor
    · rw [le_div_iff₀ hD]; simp only [ψ]; linarith
    · rw [div_le_iff₀ hD]; simp only [ψ]; linarith

end Fluid

end Thermo

end Tasaki
