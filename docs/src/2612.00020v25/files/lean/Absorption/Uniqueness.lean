import Absorption.DataDetermine
import Absorption.Liouville

/-!
# The uniqueness theorem, assembled

`Scattering` lists what is used of one profile: facts on the ODE `ψ'' = (κ² + V) ψ` that the paper
proves from the Volterra equations and that are hypotheses here. It does not state the ODE
itself. Given these facts, the amplitudes `A_ℓ` for `ℓ` in a set with `∑ 1/ℓ = ∞` determine the profile.
-/

open Set Filter Topology Complex

namespace Absorption

structure Scattering (D : ℝ → ℝ) (A : ℕ → ℝ) (d c : ℝ) (s : ℝ → ℝ) (φ f : ℝ → ℂ → ℂ) (F : ℂ → ℂ) :
    Prop where
  profile : Profile D
  d_pos : 0 < d
  coord : Coord D s
  s_top : Tendsto s atTop atTop
  /-- analyticity in `κ` and the connection formula -/
  jost : Jost φ f F
  /-- no zero of `F` for `re κ ≥ 1/2` -/
  F_right : ∀ κ : ℂ, 1 / 2 ≤ κ.re → F κ ≠ 0
  /-- the large-`κ` lemma -/
  F_upper : ∃ C, ∀ κ : ℂ, 1 / 4 < κ.re → ‖F κ‖ ≤ C * ‖κ‖
  F_lower : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → √‖κ‖ ≤ C * ‖F κ‖
  F_lim : Tendsto (fun t : ℝ => F t / (√t : ℝ)) atTop (𝓝 (√(2 / Real.pi) : ℝ))
  φ_bound : ∀ x > 0, ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖φ x κ‖ * √‖κ‖ ≤ C * Real.exp (x * κ.re)
  f_bound : ∀ x > 0, ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖f x κ‖ ≤ C * Real.exp (-(x * κ.re))
  /-- equation (AF) at the physical points -/
  amp_eq : ∀ l : ℕ, (A l : ℂ) = amp d c F ((l : ℂ) + 1 / 2)
  /-- the `ℓ = 0` solution is `φ₀ = 1`, that is `D^{1/4} = √(d/2) φ(x, 1/2)` -/
  zero_mode : ∀ x > 0, φ x (1 / 2) = (quart D s x / √(d / 2) : ℝ)
  /-- for `ℓ = 0` the decaying solution is real and positive, with Wronskian `F(1/2)` -/
  zero_jost : ∃ (f₀ f₀' q' : ℝ → ℝ) (F₀ : ℝ), F (1 / 2) = F₀ ∧ ∀ x > 0, f x (1 / 2) = f₀ x ∧ 0 < f₀ x ∧
    HasDerivAt f₀ (f₀' x) x ∧ HasDerivAt (fun x => quart D s x / √(d / 2)) (q' x) x ∧
    f₀ x * q' x - f₀' x * (quart D s x / √(d / 2)) = F₀

/-- the bounds of the large-`κ` lemma give the decay used in Step 2 -/
lemma cross_decay {φ₁ f₁ φ₂ f₂ : ℂ → ℂ} {F : ℂ → ℂ} {x : ℝ}
    (hF : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → √‖κ‖ ≤ C * ‖F κ‖)
    (p₁ : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖φ₁ κ‖ * √‖κ‖ ≤ C * Real.exp (x * κ.re))
    (p₂ : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖φ₂ κ‖ * √‖κ‖ ≤ C * Real.exp (x * κ.re))
    (q₁ : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖f₁ κ‖ ≤ C * Real.exp (-(x * κ.re)))
    (q₂ : ∃ C R, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ → ‖f₂ κ‖ ≤ C * Real.exp (-(x * κ.re))) :
    ∃ C R : ℝ, ∀ κ : ℂ, 0 ≤ κ.re → R ≤ ‖κ‖ →
      F κ ≠ 0 ∧ ‖φ₁ κ * f₂ κ - φ₂ κ * f₁ κ‖ * ‖κ‖ ≤ C * ‖F κ‖ := by
  obtain ⟨C, R, hC⟩ := hF
  obtain ⟨a₁, r₁, h₁⟩ := p₁
  obtain ⟨a₂, r₂, h₂⟩ := p₂
  obtain ⟨b₁, t₁, k₁⟩ := q₁
  obtain ⟨b₂, t₂, k₂⟩ := q₂
  refine ⟨(|a₁| * |b₂| + |a₂| * |b₁|) * C,
    max 1 (max R (max (max r₁ r₂) (max t₁ t₂))), fun κ h0 hR => ?_⟩
  simp only [max_le_iff] at hR
  obtain ⟨g1, g2, ⟨g3, g4⟩, g5, g6⟩ := hR
  have hs : 0 < √‖κ‖ := Real.sqrt_pos.2 (by linarith)
  have hl := hC κ h0 g2
  refine ⟨fun h => ?_, ?_⟩
  · rw [h, norm_zero, mul_zero] at hl; linarith
  have prod : ∀ {u v : ℂ} {a b : ℝ}, ‖u‖ * √‖κ‖ ≤ a * Real.exp (x * κ.re) →
      ‖v‖ ≤ b * Real.exp (-(x * κ.re)) → ‖u * v‖ * √‖κ‖ ≤ |a| * |b| := by
    intro u v a b h h'
    have e : Real.exp (x * κ.re) * Real.exp (-(x * κ.re)) = 1 := by
      rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have h2 : ‖u‖ * √‖κ‖ ≤ |a| * Real.exp (x * κ.re) :=
      h.trans (mul_le_mul_of_nonneg_right (le_abs_self a) (Real.exp_pos _).le)
    have h3 : ‖v‖ ≤ |b| * Real.exp (-(x * κ.re)) :=
      h'.trans (mul_le_mul_of_nonneg_right (le_abs_self b) (Real.exp_pos _).le)
    calc ‖u * v‖ * √‖κ‖ = (‖u‖ * √‖κ‖) * ‖v‖ := by rw [norm_mul]; ring
      _ ≤ (|a| * Real.exp (x * κ.re)) * (|b| * Real.exp (-(x * κ.re))) :=
          mul_le_mul h2 h3 (norm_nonneg _) (by positivity)
      _ = |a| * |b| * (Real.exp (x * κ.re) * Real.exp (-(x * κ.re))) := by ring
      _ = _ := by rw [e, mul_one]
  have m1 := prod (h₁ κ h0 g3) (k₂ κ h0 g6)
  have m2 := prod (h₂ κ h0 g4) (k₁ κ h0 g5)
  have tri := mul_le_mul_of_nonneg_right (norm_sub_le (φ₁ κ * f₂ κ) (φ₂ κ * f₁ κ)) hs.le
  have sq : ‖κ‖ = √‖κ‖ * √‖κ‖ := (Real.mul_self_sqrt (norm_nonneg _)).symm
  calc ‖φ₁ κ * f₂ κ - φ₂ κ * f₁ κ‖ * ‖κ‖
      = (‖φ₁ κ * f₂ κ - φ₂ κ * f₁ κ‖ * √‖κ‖) * √‖κ‖ := by
        conv_lhs => rw [sq]
        ring
    _ ≤ (|a₁| * |b₂| + |a₂| * |b₁|) * (C * ‖F κ‖) :=
        mul_le_mul (by linarith) hl hs.le (by positivity)
    _ = _ := by ring

/-- **Uniqueness.** Two profiles with the same `A_ℓ` for all `ℓ ∈ L`, where `∑_L 1/ℓ = ∞`, are
equal. The facts on the ODE collected in `Scattering` are hypotheses. -/
theorem uniqueness {D₁ D₂ : ℝ → ℝ} {A₁ A₂ : ℕ → ℝ} {d₁ d₂ c₁ c₂ : ℝ} {s₁ s₂ : ℝ → ℝ}
    {φ₁ f₁ φ₂ f₂ : ℝ → ℂ → ℂ} {F₁ F₂ : ℂ → ℂ} {L : Set ℕ}
    (h₁ : Scattering D₁ A₁ d₁ c₁ s₁ φ₁ f₁ F₁) (h₂ : Scattering D₂ A₂ d₂ c₂ s₂ φ₂ f₂ F₂)
    (hL : ¬ Summable fun l : L => 1 / ((l : ℕ) : ℝ)) (h : ∀ l ∈ L, A₁ l = A₂ l) :
    ∀ s ∈ Ioi (1 : ℝ), D₁ s = D₂ s := by
  have hC : ((√(2 / Real.pi) : ℝ) : ℂ) ≠ 0 := by
    have : 0 < √(2 / Real.pi) := Real.sqrt_pos.2 (by positivity)
    exact_mod_cast this.ne'
  -- Step 1
  obtain ⟨-, hd, hF⟩ := data_determine h₁.d_pos h₂.d_pos h₁.jost.dF h₂.jost.dF h₁.F_upper h₂.F_upper
    hC h₁.F_lim h₂.F_lim hL (fun l hl => by rw [← h₁.amp_eq, ← h₂.amp_eq, h l hl])
  -- both sets of solutions belong to `F₁`
  have J₂ : Jost φ₂ f₂ F₁ := { h₂.jost with
    dF := h₁.jost.dF
    conn := fun x hx κ a b => by rw [hF κ a, hF (-κ) b]; exact h₂.jost.conn x hx κ a b }
  -- Step 2
  have cr := cross_eq h₁.jost J₂ h₁.F_right fun x hx =>
    cross_decay h₁.F_lower (h₁.φ_bound x hx) (h₂.φ_bound x hx) (h₁.f_bound x hx) (h₂.f_bound x hx)
  have hH : (1 / 2 : ℂ) ∈ HP := by simp only [HP, mem_ofPred_eq]; norm_num
  obtain ⟨g₁, g₁', q₁, G₁, e₁, z₁⟩ := h₁.zero_jost
  obtain ⟨g₂, g₂', q₂, G₂, e₂, z₂⟩ := h₂.zero_jost
  have eG : G₂ = G₁ := by
    have := hF _ hH
    rw [e₁, e₂] at this
    exact_mod_cast this.symm
  have G0 : G₁ ≠ 0 := by
    intro h0
    exact h₁.F_right (1 / 2) (by norm_num) (by rw [e₁, h0, ofReal_zero])
  have rp : 0 < √(d₁ / 2) := Real.sqrt_pos.2 (by have := h₁.d_pos; positivity)
  have rp' : 0 < √(d₂ / 2) := hd ▸ rp
  have eq := eq_of_cross_eq (U := Ioi 0) isOpen_Ioi G0
    (φ₁ := fun x => quart D₁ s₁ x / √(d₁ / 2)) (φ₂ := fun x => quart D₂ s₂ x / √(d₂ / 2))
    (fun x hx => (z₁ x hx).2.2.2.1) (fun x hx => (z₂ x hx).2.2.2.1)
    (fun x hx => (z₁ x hx).2.2.1) (fun x hx => (z₂ x hx).2.2.1)
    (fun x hx => div_pos (quart_pos h₁.profile h₁.coord hx) rp)
    (fun x hx => div_pos (quart_pos h₂.profile h₂.coord hx) rp')
    (fun x hx => (z₁ x hx).2.1) (fun x hx => (z₂ x hx).2.1)
    (fun x hx => (z₁ x hx).2.2.2.2) (fun x hx => eG ▸ (z₂ x hx).2.2.2.2)
    (fun x hx => by
      have := cr x hx (1 / 2) hH
      rw [h₁.zero_mode x hx, h₂.zero_mode x hx, (z₁ x hx).1, (z₂ x hx).1] at this
      exact_mod_cast this)
  -- Step 3
  have Q := profile_eq h₁.profile h₂.profile h₁.coord h₂.coord fun x hx => by
    have := (eq x hx).1
    simp only [hd] at this
    exact (div_left_inj₀ rp'.ne').1 this
  intro t ht
  -- every `t > 1` is reached by the coordinate
  have lo : ∃ x ∈ Ioi (0 : ℝ), s₁ x < t :=
    ((h₁.coord.zero.eventually (gt_mem_nhds ht)).and self_mem_nhdsWithin).exists.imp
      fun x hx => ⟨hx.2, hx.1⟩
  obtain ⟨x, hx, hxt⟩ := lo
  obtain ⟨y, hyt, hxy⟩ := ((h₁.s_top.eventually_ge_atTop t).and (eventually_ge_atTop x)).exists
  obtain ⟨z, hz, rfl⟩ := intermediate_value_Icc hxy
    (fun w hw => (h₁.coord.ds w (mem_Ioi.2 (lt_of_lt_of_le (mem_Ioi.1 hx) hw.1))).continuousAt.continuousWithinAt)
    ⟨hxt.le, hyt⟩
  exact (Q z (mem_Ioi.2 (lt_of_lt_of_le (mem_Ioi.1 hx) hz.1))).2

end Absorption
