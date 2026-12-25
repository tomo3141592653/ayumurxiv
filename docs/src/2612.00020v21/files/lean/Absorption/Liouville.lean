import Absorption.Comparison

/-!
# Liouville form and normalizations (Section "Proof of nonlinear uniqueness")

`x = ∫ ds / √D`, so `s' = √(D(s))` as a function of `x`; `w = D^{1/4}`, `ψ = w φ`, `κ = ℓ + 1/2`.
-/

open Set Filter Topology

namespace Absorption

/-- `D^{1/4}` along `s(x)`. -/
noncomputable def quart (D s : ℝ → ℝ) (x : ℝ) : ℝ := √√(D (s x))

/-- The potential `V = D''/4 - D'²/(16 D) - 1/4`, as a function of `s`. -/
noncomputable def pot (D D' D'' : ℝ → ℝ) (s : ℝ) : ℝ := D'' s / 4 - D' s ^ 2 / (16 * D s) - 1 / 4

/-- A change of variable `s(x)` on `(0, ∞)` with `s' = √D(s)`. -/
structure Coord (D s : ℝ → ℝ) : Prop where
  gt : ∀ x ∈ Ioi (0 : ℝ), 1 < s x
  ds : ∀ x ∈ Ioi (0 : ℝ), HasDerivAt s (√(D (s x))) x
  zero : Tendsto s (𝓝[>] 0) (𝓝 1)

section liouville
variable {l : ℕ} {D D' D'' φ P s : ℝ → ℝ}

lemma quart_pos (hD : Profile D) (hs : Coord D s) {x : ℝ} (hx : x ∈ Ioi (0 : ℝ)) :
    0 < quart D s x := Real.sqrt_pos.2 (Real.sqrt_pos.2 (hD.pos _ (hs.gt x hx)))

lemma quart_sq (D s : ℝ → ℝ) (x : ℝ) : quart D s x ^ 2 = √(D (s x)) :=
  Real.sq_sqrt (Real.sqrt_nonneg _)

lemma quart_four (hD : Profile D) (hs : Coord D s) {x : ℝ} (hx : x ∈ Ioi (0 : ℝ)) :
    quart D s x ^ 4 = D (s x) := by
  have : quart D s x ^ 4 = (quart D s x ^ 2) ^ 2 := by ring
  rw [this, quart_sq, Real.sq_sqrt (hD.pos _ (hs.gt x hx)).le]

lemma quart_deriv (hD : Profile D) (hs : Coord D s)
    (h1 : ∀ t ∈ Ioi (1 : ℝ), HasDerivAt D (D' t) t) {x : ℝ} (hx : x ∈ Ioi (0 : ℝ)) :
    HasDerivAt (quart D s) (D' (s x) / (4 * quart D s x)) x := by
  have hp := hD.pos _ (hs.gt x hx)
  have hw := quart_pos hD hs hx
  have h := (((h1 _ (hs.gt x hx)).comp x (hs.ds x hx)).sqrt hp.ne').sqrt (Real.sqrt_pos.2 hp).ne'
  refine h.congr_deriv ?_
  have e : √(D (s x)) = quart D s x ^ 2 := (quart_sq D s x).symm
  have e' : √√(D (s x)) = quart D s x := rfl
  simp only [Function.comp_apply]
  rw [e', e]; field_simp; ring

/-- `ψ' = D' φ / (4 w) + P / w`. -/
lemma psi_deriv (hD : Profile D) (hs : Coord D s) (h1 : ∀ t ∈ Ioi (1 : ℝ), HasDerivAt D (D' t) t)
    (h : Solves l D φ P) {x : ℝ} (hx : x ∈ Ioi (0 : ℝ)) :
    HasDerivAt (fun x => quart D s x * φ (s x))
      (D' (s x) * φ (s x) / (4 * quart D s x) + P (s x) / quart D s x) x := by
  have hw := (quart_pos hD hs hx).ne'
  refine ((quart_deriv hD hs h1 hx).mul ((h.dφ _ (hs.gt x hx)).comp x (hs.ds x hx))).congr_deriv ?_
  simp only [Function.comp_apply]
  rw [← quart_sq D s x, ← quart_four hD hs hx]; field_simp

/-- **The Schrödinger form.** `ψ'' = (κ² + V) ψ` with `κ = ℓ + 1/2`. -/
theorem schrodinger (hD : Profile D) (hs : Coord D s)
    (h1 : ∀ t ∈ Ioi (1 : ℝ), HasDerivAt D (D' t) t)
    (h2 : ∀ t ∈ Ioi (1 : ℝ), HasDerivAt D' (D'' t) t)
    (h : Solves l D φ P) {x : ℝ} (hx : x ∈ Ioi (0 : ℝ)) :
    HasDerivAt (fun x => D' (s x) * φ (s x) / (4 * quart D s x) + P (s x) / quart D s x)
      ((((l : ℝ) + 1 / 2) ^ 2 + pot D D' D'' (s x)) * (quart D s x * φ (s x))) x := by
  have hw := (quart_pos hD hs hx).ne'
  have g := hs.gt x hx
  have dq := quart_deriv hD hs h1 hx
  have a := (((h2 _ g).comp x (hs.ds x hx)).mul ((h.dφ _ g).comp x (hs.ds x hx))).div
    (dq.const_mul 4) (mul_ne_zero four_ne_zero hw)
  have b := ((h.dP _ g).comp x (hs.ds x hx)).div dq hw
  refine (a.add b).congr_deriv ?_
  simp only [Function.comp_apply, Pi.mul_apply, pot, lam]
  rw [← quart_sq D s x, ← quart_four hD hs hx]; field_simp; ring

/-- **The normalization at the horizon.** `D^{1/4} / √x → √(d/2)`, where `d = D'(1)`. -/
theorem quart_horizon {d : ℝ} (hd : 0 < d) (hD : Profile D) (hs : Coord D s)
    (hlin : Tendsto (fun t => D t / (t - 1)) (𝓝[>] 1) (𝓝 d)) :
    Tendsto (fun x => quart D s x / √x) (𝓝[>] 0) (𝓝 √(d / 2)) := by
  have hsg : Tendsto s (𝓝[>] 0) (𝓝[>] 1) := tendsto_nhdsWithin_iff.2 ⟨hs.zero, by
    filter_upwards [self_mem_nhdsWithin] with x hx using mem_Ioi.2 (hs.gt x hx)⟩
  have hD0 := hlin.comp hsg
  have pos1 : ∀ x ∈ Ioi (0 : ℝ), 0 < s x - 1 := fun x hx => sub_pos.2 (hs.gt x hx)
  -- `√(s-1) / x → √d / 2`
  have hu : Tendsto (fun x => √(s x - 1) / x) (𝓝[>] 0) (𝓝 (√d / 2)) := by
    have dn : ∀ᶠ x in 𝓝[>] (0 : ℝ), HasDerivAt (fun x => √(s x - 1))
        (√(D (s x)) / (2 * √(s x - 1))) x := by
      filter_upwards [self_mem_nhdsWithin] with x hx
      exact ((hs.ds x hx).sub_const 1).sqrt (pos1 x hx).ne'
    refine HasDerivAt.lhopital_zero_nhdsGT dn
      (Eventually.of_forall fun x => hasDerivAt_id x) (Eventually.of_forall fun _ => one_ne_zero)
      ?_ (tendsto_id.mono_left nhdsWithin_le_nhds) ?_
    · have := (hs.zero.sub_const 1).sqrt
      simpa using this
    · have := (hD0.sqrt).div_const 2
      refine this.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with x hx
      simp only [Function.comp_apply]
      rw [Real.sqrt_div (hD.pos _ (hs.gt x hx)).le]
      field_simp
  have hq : Tendsto (fun x => √√(D (s x) / (s x - 1) * (√(s x - 1) / x) ^ 2)) (𝓝[>] 0)
      (𝓝 √√(d * (√d / 2) ^ 2)) := ((hD0.mul (hu.pow 2)).sqrt).sqrt
  have e : √(d * (√d / 2) ^ 2) = d / 2 := by
    rw [div_pow, Real.sq_sqrt hd.le, show d * (d / 2 ^ 2) = (d / 2) ^ 2 by ring,
      Real.sqrt_sq (by positivity)]
  rw [e] at hq
  refine hq.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  have hx' : 0 < x := hx
  have p := pos1 x hx
  have : D (s x) / (s x - 1) * (√(s x - 1) / x) ^ 2 = D (s x) / x ^ 2 := by
    rw [div_pow, Real.sq_sqrt p.le]; field_simp
  rw [this, Real.sqrt_div (hD.pos _ (hs.gt x hx)).le, Real.sqrt_sq hx'.le,
    Real.sqrt_div (Real.sqrt_nonneg _)]
  rfl

end liouville

/-! ### The end of Step 2: `F / (φ f)` -/

/-- With `F = f φ' - f' φ`, the difference of logarithmic derivatives is `F / (φ f)`, not `F`. -/
lemma logDeriv_sub {φ φ' f f' F : ℝ} (hφ : φ ≠ 0) (hf : f ≠ 0) (hF : F = f * φ' - f' * φ) :
    φ' / φ - f' / f = F / (φ * f) := by
  rw [hF]; field_simp

/-- If `φ₁ f₂ = φ₂ f₁` on an open set and the two Wronskians are the same nonzero number, the
positive solutions agree. -/
theorem eq_of_cross_eq {U : Set ℝ} (hU : IsOpen U) {φ₁ φ₂ f₁ f₂ φ₁' φ₂' f₁' f₂' : ℝ → ℝ} {F : ℝ}
    (hF : F ≠ 0)
    (d1 : ∀ x ∈ U, HasDerivAt φ₁ (φ₁' x) x) (d2 : ∀ x ∈ U, HasDerivAt φ₂ (φ₂' x) x)
    (e1 : ∀ x ∈ U, HasDerivAt f₁ (f₁' x) x) (e2 : ∀ x ∈ U, HasDerivAt f₂ (f₂' x) x)
    (p1 : ∀ x ∈ U, 0 < φ₁ x) (p2 : ∀ x ∈ U, 0 < φ₂ x)
    (q1 : ∀ x ∈ U, 0 < f₁ x) (q2 : ∀ x ∈ U, 0 < f₂ x)
    (w1 : ∀ x ∈ U, f₁ x * φ₁' x - f₁' x * φ₁ x = F) (w2 : ∀ x ∈ U, f₂ x * φ₂' x - f₂' x * φ₂ x = F)
    (h : ∀ x ∈ U, φ₁ x * f₂ x = φ₂ x * f₁ x) :
    ∀ x ∈ U, φ₁ x = φ₂ x ∧ f₁ x = f₂ x := by
  intro x hx
  have a := p1 x hx; have b := p2 x hx; have c := q1 x hx; have d := q2 x hx
  have hd : φ₁' x * f₂ x + φ₁ x * f₂' x = φ₂' x * f₁ x + φ₂ x * f₁' x :=
    ((d1 x hx).mul (e2 x hx)).unique (((d2 x hx).mul (e1 x hx)).congr_of_eventuallyEq
      (by filter_upwards [hU.mem_nhds hx] with y hy using h y hy))
  have h0 := h x hx
  -- the logarithmic derivatives agree
  have l1 := logDeriv_sub a.ne' c.ne' (w1 x hx).symm
  have l2 := logDeriv_sub b.ne' d.ne' (w2 x hx).symm
  have l3 : φ₁' x / φ₁ x - f₁' x / f₁ x = φ₂' x / φ₂ x - f₂' x / f₂ x := by
    have k1 : φ₁' x / φ₁ x + f₂' x / f₂ x = (φ₁' x * f₂ x + φ₁ x * f₂' x) / (φ₁ x * f₂ x) := by
      field_simp
    have k2 : φ₂' x / φ₂ x + f₁' x / f₁ x = (φ₂' x * f₁ x + φ₂ x * f₁' x) / (φ₂ x * f₁ x) := by
      field_simp
    have : φ₁' x / φ₁ x + f₂' x / f₂ x = φ₂' x / φ₂ x + f₁' x / f₁ x := by rw [k1, k2, hd, h0]
    linarith
  have m : φ₁ x * f₁ x = φ₂ x * f₂ x := by
    have : F / (φ₁ x * f₁ x) = F / (φ₂ x * f₂ x) := by rw [← l1, ← l2, l3]
    rw [div_eq_div_iff (mul_pos a c).ne' (mul_pos b d).ne'] at this
    exact (mul_left_cancel₀ hF this).symm
  have sq : φ₁ x ^ 2 = φ₂ x ^ 2 := by
    have : φ₁ x ^ 2 * (f₁ x * f₂ x) = φ₂ x ^ 2 * (f₁ x * f₂ x) := by
      calc _ = (φ₁ x * f₁ x) * (φ₁ x * f₂ x) := by ring
        _ = (φ₂ x * f₂ x) * (φ₂ x * f₁ x) := by rw [m, h0]
        _ = _ := by ring
    exact mul_right_cancel₀ (mul_pos c d).ne' this
  have e : φ₁ x = φ₂ x := by nlinarith
  exact ⟨e, by rw [e] at m; exact mul_left_cancel₀ b.ne' m⟩

/-! ### Step 3: from `D^{1/4}(x)` back to `D(s)` -/

/-- If `D₁^{1/4}` and `D₂^{1/4}` are the same function of `x`, then `s₁ = s₂`, and the profiles
agree at every point reached by the coordinate. -/
theorem profile_eq {D₁ D₂ s₁ s₂ : ℝ → ℝ} (hD1 : Profile D₁) (hD2 : Profile D₂)
    (h1 : Coord D₁ s₁) (h2 : Coord D₂ s₂)
    (h : ∀ x ∈ Ioi (0 : ℝ), quart D₁ s₁ x = quart D₂ s₂ x) :
    ∀ x ∈ Ioi (0 : ℝ), s₁ x = s₂ x ∧ D₁ (s₁ x) = D₂ (s₁ x) := by
  have hd : ∀ x ∈ Ioi (0 : ℝ), HasDerivAt (fun x => s₁ x - s₂ x) 0 x := fun x hx => by
    refine ((h1.ds x hx).sub (h2.ds x hx)).congr_deriv ?_
    rw [← quart_sq, ← quart_sq, h x hx, sub_self]
  have hc : ∀ x ∈ Ioi (0 : ℝ), ∀ y ∈ Ioi (0 : ℝ), s₁ x - s₂ x = s₁ y - s₂ y := fun x hx y hy =>
    (convex_Ioi (0 : ℝ)).is_const_of_fderivWithin_eq_zero (𝕜 := ℝ)
      (fun z hz => (hd z hz).differentiableAt.differentiableWithinAt)
      (fun z hz => by
        rw [fderivWithin_of_isOpen isOpen_Ioi hz]
        ext; simp [(hd z hz).deriv]) hx hy
  intro x hx
  have lim : Tendsto (fun y => s₁ y - s₂ y) (𝓝[>] 0) (𝓝 0) := by simpa using h1.zero.sub h2.zero
  have e : s₁ x - s₂ x = 0 := by
    refine tendsto_nhds_unique (Tendsto.congr' ?_ tendsto_const_nhds) lim
    filter_upwards [self_mem_nhdsWithin] with y hy using hc x hx y hy
  have es : s₁ x = s₂ x := sub_eq_zero.1 e
  refine ⟨es, ?_⟩
  rw [← quart_four hD1 h1 hx, h x hx, quart_four hD2 h2 hx, es]

end Absorption
