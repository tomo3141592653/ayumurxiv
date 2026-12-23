import NarainLattice.Covol
import NarainLattice.Converse
import NarainLattice.Ineq

/-!
# A reduction that is a product kernel (Lemma `n5l5` of Section 7.2)

`covolSq_Nsub_ge_of_productKernel`: if `L_v` is a product kernel `K(l, m)` (and `n ≥ 4`), then one
torus is related in `L` to all the others, or `covol(N)² ≥ (n - 2)²`, where `N = L ∩ V'`.

`N` is the kernel on `K(l, m)` of the pairing with a vector `r`.  In the orthogonal coordinates
`m_i` and `q = ∑ J m_i / |m_i|²` the Gram matrix of a basis of `N` is `A W Aᵗ` with `W` diagonal,
and Cauchy–Binet with weights (`sum_le_det_mul_diagonal_mul_transpose`) bounds its determinant from
below by the sum over the pairs of tori `i, k` with `c_i ≠ c_k`, `c_i = ⟨m_i, r_i⟩`.
-/

open Module Matrix

namespace NarainLattice

/-! ### Cauchy–Binet with weights, as a lower bound -/

/-- For `W ≥ 0`, `det (A W Aᵗ)` is at least the sum of `det (A_g)² ∏ W_{g r}` over any family of
injective maps `g` from rows to columns with different images. -/
theorem sum_le_det_mul_diagonal_mul_transpose {ρ κ' τ : Type*} [Fintype ρ] [DecidableEq ρ]
    [Fintype κ'] [DecidableEq κ'] (A : Matrix ρ κ' ℝ) (W : κ' → ℝ) (hW : ∀ c, 0 ≤ W c)
    (F : Finset τ) (g : τ → ρ → κ') (hg : ∀ s ∈ F, Function.Injective (g s))
    (hdis : ∀ s ∈ F, ∀ s' ∈ F, Finset.univ.image (g s) = Finset.univ.image (g s') → s = s') :
    ∑ s ∈ F, (A.submatrix id (g s)).det ^ 2 * ∏ r, W (g s r) ≤ (A * diagonal W * Aᵀ).det := by
  classical
  set A' : Matrix ρ κ' ℝ := of fun r c => A r c * Real.sqrt (W c) with hA'
  have h1 : A' * A'ᵀ = A * diagonal W * Aᵀ := by
    ext r s
    rw [Matrix.mul_apply, Matrix.mul_apply]
    simp only [mul_diagonal, transpose_apply, hA', of_apply]
    refine Finset.sum_congr rfl fun c _ => ?_
    have := Real.mul_self_sqrt (hW c)
    linear_combination A r c * A s c * this
  have h2 : ∀ f : ρ → κ', (A'.submatrix id f).det ^ 2 =
      (A.submatrix id f).det ^ 2 * ∏ r, W (f r) := by
    intro f
    have : A'.submatrix id f = A.submatrix id f * diagonal fun r => Real.sqrt (W (f r)) := by
      ext r s
      simp only [mul_diagonal, submatrix_apply, hA', of_apply, id]
    rw [this, det_mul, det_diagonal, mul_pow, ← Finset.prod_pow]
    congr 1
    exact Finset.prod_congr rfl fun r _ => Real.sq_sqrt (hW _)
  have h3 := factorial_mul_det_mul_transpose A'
  rw [h1] at h3
  simp only [h2] at h3
  let Φ : τ × Equiv.Perm ρ → (ρ → κ') := fun p => g p.1 ∘ p.2
  have hΦ : ∀ p ∈ F ×ˢ (Finset.univ : Finset (Equiv.Perm ρ)),
      ∀ p' ∈ F ×ˢ (Finset.univ : Finset (Equiv.Perm ρ)), Φ p = Φ p' → p = p' := by
    rintro ⟨s, σ⟩ hs ⟨s', σ'⟩ hs' h
    have hs1 : s ∈ F := (Finset.mem_product.1 hs).1
    have hs2 : s' ∈ F := (Finset.mem_product.1 hs').1
    have him : ∀ (s : τ) (σ : Equiv.Perm ρ),
        Finset.univ.image (g s ∘ σ) = Finset.univ.image (g s) := by
      intro s σ
      rw [← Finset.image_image, Finset.image_univ_equiv]
    have hss : s = s' := hdis s hs1 s' hs2 (by
      rw [← him s σ, ← him s' σ']
      exact congrArg (fun f => Finset.univ.image f) h)
    subst hss
    have : σ = σ' := Equiv.ext fun i => hg s hs1 (congrFun h i)
    rw [this]
  have hterm : ∀ p : τ × Equiv.Perm ρ,
      (A.submatrix id (Φ p)).det ^ 2 * ∏ r, W (Φ p r) =
        (A.submatrix id (g p.1)).det ^ 2 * ∏ r, W (g p.1 r) := by
    intro p
    have e1 : (A.submatrix id (Φ p)).det =
        ((Equiv.Perm.sign p.2 : ℤ) : ℝ) * (A.submatrix id (g p.1)).det :=
      det_permute' p.2 (A.submatrix id (g p.1))
    have e2 : (((Equiv.Perm.sign p.2 : ℤ) : ℝ)) ^ 2 = 1 := by
      rw [← Int.cast_pow, ← Units.val_pow_eq_pow_val, Int.units_sq]
      simp
    have e3 : ∏ r, W (Φ p r) = ∏ r, W (g p.1 r) := Equiv.prod_comp p.2 fun r => W (g p.1 r)
    rw [e1, mul_pow, e2, one_mul, e3]
  have hfac : (0 : ℝ) < (Fintype.card ρ).factorial := by exact_mod_cast Nat.factorial_pos _
  have h4 : ((Fintype.card ρ).factorial : ℝ) *
      ∑ s ∈ F, (A.submatrix id (g s)).det ^ 2 * ∏ r, W (g s r) ≤
      ∑ f : ρ → κ', (A.submatrix id f).det ^ 2 * ∏ r, W (f r) := by
    calc ((Fintype.card ρ).factorial : ℝ) *
          ∑ s ∈ F, (A.submatrix id (g s)).det ^ 2 * ∏ r, W (g s r)
        = ∑ p ∈ F ×ˢ (Finset.univ : Finset (Equiv.Perm ρ)),
            (A.submatrix id (Φ p)).det ^ 2 * ∏ r, W (Φ p r) := by
          simp only [hterm]
          rw [Finset.sum_product]
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_perm, nsmul_eq_mul]
          rw [← Finset.mul_sum]
      _ = ∑ f ∈ (F ×ˢ (Finset.univ : Finset (Equiv.Perm ρ))).image Φ,
            (A.submatrix id f).det ^ 2 * ∏ r, W (f r) :=
          (Finset.sum_image (f := fun f => (A.submatrix id f).det ^ 2 * ∏ r, W (f r))
            (g := Φ) (s := F ×ˢ (Finset.univ : Finset (Equiv.Perm ρ)))
            (fun x hx y hy h => hΦ x hx y hy h)).symm
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
          fun f _ _ => mul_nonneg (sq_nonneg _) (Finset.prod_nonneg fun r _ => hW _)
  rw [← h3] at h4
  exact le_of_mul_le_mul_left h4 hfac

/-! ### One torus -/

/-- For a marking `(l, m)` of one torus: the Euclidean product of `x` and `w` in the orthogonal
coordinates `m` and `J m / |m|²`. -/
theorem torus_identity_real (l1 l2 m1 m2 x1 x2 w1 w2 : ℝ) (h : l1 * m2 - l2 * m1 = 1)
    (ha : m1 ^ 2 + m2 ^ 2 ≠ 0) :
    x1 * w1 + x2 * w2 =
      ((l1 * x2 - l2 * x1) + (x1 * m2 - x2 * m1) * ((l1 * m1 + l2 * m2) / (m1 ^ 2 + m2 ^ 2))) *
          (m1 ^ 2 + m2 ^ 2) *
          ((l1 * w2 - l2 * w1) + (w1 * m2 - w2 * m1) * ((l1 * m1 + l2 * m2) / (m1 ^ 2 + m2 ^ 2))) +
        (x1 * m2 - x2 * m1) * (w1 * m2 - w2 * m1) * (1 / (m1 ^ 2 + m2 ^ 2)) := by
  have e : ∀ x1 x2 : ℝ,
      (l1 * x2 - l2 * x1) + (x1 * m2 - x2 * m1) * ((l1 * m1 + l2 * m2) / (m1 ^ 2 + m2 ^ 2)) =
        (x1 * m1 + x2 * m2) / (m1 ^ 2 + m2 ^ 2) := by
    intro x1 x2
    rw [eq_div_iff ha]
    have : ((l1 * x2 - l2 * x1) +
        (x1 * m2 - x2 * m1) * ((l1 * m1 + l2 * m2) / (m1 ^ 2 + m2 ^ 2))) * (m1 ^ 2 + m2 ^ 2) =
        (l1 * x2 - l2 * x1) * (m1 ^ 2 + m2 ^ 2) + (x1 * m2 - x2 * m1) * (l1 * m1 + l2 * m2) := by
      field_simp
    rw [this]
    linear_combination (x1 * m1 + x2 * m2) * h
  rw [e, e]
  field_simp
  ring

theorem pr_sum_left {α : Type*} (s : Finset α) (f : α → ℤ × ℤ) (b : ℤ × ℤ) :
    pr (∑ q ∈ s, f q) b = ∑ q ∈ s, pr (f q) b := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, pr_add_left, ih]

theorem pr_sum_right {α : Type*} (s : Finset α) (f : α → ℤ × ℤ) (b : ℤ × ℤ) :
    pr b (∑ q ∈ s, f q) = ∑ q ∈ s, pr b (f q) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, pr_add_right, ih]

/-! ### The inequality for the two classes of tori -/

theorem kernel_ineq {α : Type*} (S S' : Finset α) (a : α → ℝ) (ha : ∀ i, 1 ≤ a i)
    (hS : 1 ≤ S.card) (hS' : 1 ≤ S'.card) (hm : 3 ≤ S.card + S'.card) :
    ((S.card : ℝ) + S'.card - 1) ^ 2 ≤
      (∑ i ∈ S, 1 / a i + ∑ i ∈ S', 1 / a i) *
        ((∏ i ∈ S, a i) * (∏ i ∈ S', a i) * ((∑ i ∈ S, 1 / a i) * ∑ i ∈ S', 1 / a i)) := by
  have hpos : ∀ i, 0 < a i := fun i => lt_of_lt_of_le one_pos (ha i)
  have h1 := prod_mul_sum_inv_ge S a (fun i _ => ha i)
  have h1' := prod_mul_sum_inv_ge S' a (fun i _ => ha i)
  set P := ∏ i ∈ S, a i with hP
  set P' := ∏ i ∈ S', a i with hP'
  set σ := ∑ i ∈ S, 1 / a i with hσ
  set σ' := ∑ i ∈ S', 1 / a i with hσ'
  have hσ0 : 0 ≤ σ := Finset.sum_nonneg fun i _ => by have := hpos i; positivity
  have hσ0' : 0 ≤ σ' := Finset.sum_nonneg fun i _ => by have := hpos i; positivity
  have hP0 : 0 ≤ P := Finset.prod_nonneg fun i _ => (hpos i).le
  have hP0' : 0 ≤ P' := Finset.prod_nonneg fun i _ => (hpos i).le
  have hs : (1 : ℝ) ≤ S.card := by exact_mod_cast hS
  have hs' : (1 : ℝ) ≤ S'.card := by exact_mod_cast hS'
  have e : (σ + σ') * (P * P' * (σ * σ')) = P * σ ^ 2 * (P' * σ') + P * σ * (P' * σ' ^ 2) := by
    ring
  rw [e]
  have n1 : 0 ≤ P * σ ^ 2 * (P' * σ') := by positivity
  have n2 : 0 ≤ P * σ * (P' * σ' ^ 2) := by positivity
  rcases Nat.lt_or_ge S.card 2 with c1 | c1
  · have hs1 : (S.card : ℝ) = 1 := by
      have : S.card = 1 := by omega
      exact_mod_cast this
    have h2' := prod_mul_sq_sum_inv_ge S' a (fun i _ => ha i) (by omega)
    have h3 : (S.card : ℝ) * (S'.card : ℝ) ^ 2 ≤ P * σ * (P' * σ' ^ 2) :=
      mul_le_mul h1 h2' (sq_nonneg _) (by positivity)
    have h4 : ((S.card : ℝ) + S'.card - 1) ^ 2 = (S.card : ℝ) * (S'.card : ℝ) ^ 2 := by
      rw [hs1]; ring
    linarith
  · rcases Nat.lt_or_ge S'.card 2 with c2 | c2
    · have hs1 : (S'.card : ℝ) = 1 := by
        have : S'.card = 1 := by omega
        exact_mod_cast this
      have h2 := prod_mul_sq_sum_inv_ge S a (fun i _ => ha i) (by omega)
      have h3 : (S.card : ℝ) ^ 2 * (S'.card : ℝ) ≤ P * σ ^ 2 * (P' * σ') :=
        mul_le_mul h2 h1' (by positivity) (by positivity)
      have h4 : ((S.card : ℝ) + S'.card - 1) ^ 2 = (S.card : ℝ) ^ 2 * (S'.card : ℝ) := by
        rw [hs1]; ring
      linarith
    · have h2 := prod_mul_sq_sum_inv_ge S a (fun i _ => ha i) c1
      have h2' := prod_mul_sq_sum_inv_ge S' a (fun i _ => ha i) c2
      have t1 : (2 : ℝ) ≤ S.card := by exact_mod_cast c1
      have t2 : (2 : ℝ) ≤ S'.card := by exact_mod_cast c2
      have h3 : (S.card : ℝ) ^ 2 * (S'.card : ℝ) ≤ P * σ ^ 2 * (P' * σ') :=
        mul_le_mul h2 h1' (by positivity) (by positivity)
      have h3' : (S.card : ℝ) * (S'.card : ℝ) ^ 2 ≤ P * σ * (P' * σ' ^ 2) :=
        mul_le_mul h1 h2' (sq_nonneg _) (by positivity)
      have k1 : 2 * ((S.card : ℝ) + S'.card) - 4 ≤ (S.card : ℝ) * S'.card := by
        nlinarith [mul_nonneg (sub_nonneg.2 t1) (sub_nonneg.2 t2)]
      have k2 : (2 * ((S.card : ℝ) + S'.card) - 4) * ((S.card : ℝ) + S'.card) ≤
          (S.card : ℝ) * S'.card * ((S.card : ℝ) + S'.card) :=
        mul_le_mul_of_nonneg_right k1 (by linarith)
      nlinarith

/-! ### Product kernels -/

section kernel

variable {κ : Type*} [Fintype κ]

theorem mem_productKernel {l μ : κ → ℤ × ℤ} {x : κ → ℤ × ℤ} :
    x ∈ productKernel l μ ↔
      ∃ (t : ℤ) (y : κ → ℤ), ∑ i, y i = 0 ∧ x = t • l + fun i => y i • μ i := by
  rw [productKernel, Submodule.mem_sup]
  constructor
  · rintro ⟨a, ha, _, ⟨y, hy, rfl⟩, rfl⟩
    obtain ⟨t, rfl⟩ := Submodule.mem_span_singleton.1 ha
    exact ⟨t, y, by simpa using hy, rfl⟩
  · rintro ⟨t, y, hy, rfl⟩
    exact ⟨_, Submodule.mem_span_singleton.2 ⟨t, rfl⟩, _, ⟨y, by simpa using hy, rfl⟩, rfl⟩

omit [Fintype κ] in
/-- The coordinates `t` and `y_i` of a vector of a product kernel. -/
theorem productKernel_coords {l μ : κ → ℤ × ℤ} (hlμ : ∀ i, pr (l i) (μ i) = 1) (t : ℤ)
    (y : κ → ℤ) (i : κ) :
    pr ((t • l + fun i => y i • μ i) i) (μ i) = t ∧
      pr (l i) ((t • l + fun i => y i • μ i) i) = y i := by
  constructor
  · rw [Pi.add_apply, Pi.smul_apply, pr_add_left, pr_smul_left, pr_smul_left, hlμ, pr_self]
    ring
  · rw [Pi.add_apply, Pi.smul_apply, pr_add_right, pr_smul_right, pr_smul_right, hlμ, pr_self]
    ring

theorem omega_productKernel (l μ r : κ → ℤ × ℤ) (t : ℤ) (y : κ → ℤ) :
    omega (t • l + fun i => y i • μ i) r = t * omega l r + ∑ i, y i * pr (μ i) (r i) := by
  rw [omega_add_left, omega_smul_left]
  congr 1
  simp only [omega, pr_smul_left]

/-- The pairing with `r`, as a linear map. -/
def omegaL (r : κ → ℤ × ℤ) : (κ → ℤ × ℤ) →ₗ[ℤ] ℤ where
  toFun x := omega x r
  map_add' x y := omega_add_left x y r
  map_smul' k x := omega_smul_left k x r

theorem isPrimLagrangian_productKernel [Nonempty κ] {l μ : κ → ℤ × ℤ}
    (hlμ : ∀ i, pr (l i) (μ i) = 1) : IsPrimLagrangian (productKernel l μ) := by
  classical
  have hs : sectionVec l μ 1 (fun _ => 1) (fun _ => 0) = l := by
    funext i
    simp [sectionVec]
  have e : productKernel l μ = normalForm l μ 1 (fun _ => 1) (fun _ => 0) := by
    rw [productKernel, normalForm, hs]
  have hgcd : Finset.univ.gcd (fun _ : κ => (1 : ℤ)) = 1 := by
    obtain ⟨i⟩ := ‹Nonempty κ›
    have h1 : Finset.univ.gcd (fun _ : κ => (1 : ℤ)) ∣ 1 :=
      Finset.gcd_dvd (f := fun _ : κ => (1 : ℤ)) (Finset.mem_univ i)
    exact Int.eq_one_of_dvd_one (Int.nonneg_of_normalize_eq_self Finset.normalize_gcd) h1
  rw [e]
  exact isPrimLagrangian_normalForm hlμ (fun _ => one_ne_zero) one_ne_zero hgcd isCoprime_one_left

/-- The kernel on a product kernel of the pairing with `r` has rank `m - 1`, if the numbers
`c_i = ⟨m_i, r_i⟩` are not all equal. -/
theorem finrank_kernel [Nonempty κ] {l μ r : κ → ℤ × ℤ} (hlμ : ∀ i, pr (l i) (μ i) = 1)
    {N : Submodule ℤ (κ → ℤ × ℤ)}
    (hN : ∀ x, x ∈ N ↔ x ∈ productKernel l μ ∧ omega x r = 0) {i k : κ}
    (hik : pr (μ i) (r i) ≠ pr (μ k) (r k)) : finrank ℤ N = Fintype.card κ - 1 := by
  classical
  have hKL := isPrimLagrangian_productKernel hlμ
  let f : productKernel l μ →ₗ[ℤ] ℤ := (omegaL r).comp (productKernel l μ).subtype
  have hf : ∀ x : productKernel l μ, f x = omega (x : κ → ℤ × ℤ) r := fun _ => rfl
  have hNmap : N = (LinearMap.ker f).map (productKernel l μ).subtype := by
    ext x
    rw [hN, Submodule.mem_map]
    constructor
    · rintro ⟨hx, h0⟩
      exact ⟨⟨x, hx⟩, LinearMap.mem_ker.2 (by rw [hf]; exact h0), rfl⟩
    · rintro ⟨y, hy, rfl⟩
      have := LinearMap.mem_ker.1 hy
      rw [hf] at this
      exact ⟨y.2, this⟩
  have h1 : finrank ℤ N = finrank ℤ (LinearMap.ker f) := by
    rw [hNmap]
    exact (Submodule.equivMapOfInjective (productKernel l μ).subtype
      (productKernel l μ).injective_subtype _).finrank_eq.symm
  have h2 := (LinearMap.ker f).finrank_quotient_add_finrank
  rw [LinearEquiv.finrank_eq f.quotKerEquivRange, hKL.finrank_eq] at h2
  have h3 : finrank ℤ (LinearMap.range f) = 1 := by
    obtain ⟨d, hd⟩ := (IsPrincipalIdealRing.principal (LinearMap.range f)).principal
    have hd0 : d ≠ 0 := by
      rintro rfl
      obtain ⟨y, hy⟩ : ∃ y : κ → ℤ, y = fun i' =>
          (if i' = i then (1 : ℤ) else 0) - (if i' = k then 1 else 0) := ⟨_, rfl⟩
      have hys : ∑ i', y i' = 0 := by
        rw [hy]; simp [Finset.sum_sub_distrib]
      have hx0 : ((0 : ℤ) • l + fun i' => y i' • μ i') ∈ productKernel l μ :=
        mem_productKernel.2 ⟨0, y, hys, rfl⟩
      have hmem : f ⟨_, hx0⟩ ∈ LinearMap.range f := ⟨_, rfl⟩
      rw [hd, Submodule.span_zero_singleton, Submodule.mem_bot, hf, omega_productKernel,
        zero_mul, zero_add] at hmem
      have : ∑ i', y i' * pr (μ i') (r i') = pr (μ i) (r i) - pr (μ k) (r k) := by
        rw [hy]; simp [sub_mul, Finset.sum_sub_distrib]
      rw [this] at hmem
      exact hik (sub_eq_zero.1 hmem)
    rw [hd, ← (LinearEquiv.toSpanNonzeroSingleton ℤ ℤ d hd0).finrank_eq, finrank_self]
  omega

variable [DecidableEq κ]

/-- The Gram determinant of a basis of the kernel `N` on `K(l, m)` of the pairing with `r` is at
least `(m - 1)²`, if the numbers `c_i = ⟨m_i, r_i⟩` are not all equal (`m ≥ 3` tori). -/
theorem gram_det_ge_of_kernel {ρ : Type*} [Fintype ρ] [DecidableEq ρ] {l μ r : κ → ℤ × ℤ}
    (hlμ : ∀ i, pr (l i) (μ i) = 1) {N : Submodule ℤ (κ → ℤ × ℤ)}
    (hN : ∀ x, x ∈ N ↔ x ∈ productKernel l μ ∧ omega x r = 0) (b : Basis ρ ℤ N) {i₁ k₁ : κ}
    (hik : pr (μ i₁) (r i₁) ≠ pr (μ k₁) (r k₁)) (hm : 3 ≤ Fintype.card κ) :
    ((Fintype.card κ : ℤ) - 1) ^ 2 ≤ (gramG fun q => (b q : κ → ℤ × ℤ)).det := by
  classical
  have : Nonempty κ := ⟨i₁⟩
  have hρ : Fintype.card ρ = Fintype.card κ - 1 := by
    rw [← Module.finrank_eq_card_basis b]
    exact finrank_kernel hlμ hN hik
  have hμ0 : ∀ i, μ i ≠ 0 := by
    intro i h0
    have := hlμ i
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  -- the basis, as vectors
  obtain ⟨β, hβ⟩ : ∃ β : ρ → κ → ℤ × ℤ, β = fun q => (b q : κ → ℤ × ℤ) := ⟨_, rfl⟩
  rw [← hβ]
  have hβN : ∀ q, β q ∈ N := fun q => by rw [hβ]; exact (b q).2
  have hβli : ∀ w : ρ → ℤ, ∑ q, w q • β q = 0 → w = 0 := by
    intro w h
    have e : ((∑ q, w q • b q : N) : κ → ℤ × ℤ) = ∑ q, w q • β q := by
      simp only [hβ, Submodule.coe_sum, Submodule.coe_smul]
    have h0 : ∑ q, w q • b q = 0 := Subtype.ext (by rw [e, h]; rfl)
    funext q
    exact Fintype.linearIndependent_iff.1 b.linearIndependent w h0 q
  have hNK : ∀ x ∈ N, x ∈ productKernel l μ := fun x hx => ((hN x).1 hx).1
  -- coordinates on the product kernel
  have hcoord : ∀ x ∈ productKernel l μ, (∀ i, pr (x i) (μ i) = pr (x i₁) (μ i₁)) ∧
      ∑ i, pr (l i) (x i) = 0 ∧
      x = pr (x i₁) (μ i₁) • l + fun i => pr (l i) (x i) • μ i := by
    intro x hx
    obtain ⟨t, y, hy, rfl⟩ := mem_productKernel.1 hx
    have h1 : ∀ i, pr ((t • l + fun i => y i • μ i) i) (μ i) = t :=
      fun i => (productKernel_coords hlμ t y i).1
    have h2 : ∀ i, pr (l i) ((t • l + fun i => y i • μ i) i) = y i :=
      fun i => (productKernel_coords hlμ t y i).2
    refine ⟨fun i => by rw [h1 i, h1 i₁], by simp only [h2, hy], ?_⟩
    rw [h1 i₁]
    simp only [h2]
  obtain ⟨c, hc⟩ : ∃ c : κ → ℤ, ∀ i, pr (μ i) (r i) = c i := ⟨_, fun _ => rfl⟩
  rw [hc, hc] at hik
  obtain ⟨tv, htv⟩ : ∃ tv : ρ → ℤ, ∀ q, pr (β q i₁) (μ i₁) = tv q := ⟨_, fun _ => rfl⟩
  obtain ⟨yv, hyv⟩ : ∃ yv : ρ → κ → ℤ, ∀ q i, pr (l i) (β q i) = yv q i := ⟨_, fun _ _ => rfl⟩
  have ht : ∀ q i, pr (β q i) (μ i) = tv q := fun q i => by
    rw [(hcoord _ (hNK _ (hβN q))).1 i, htv]
  -- the real data
  obtain ⟨aR, haR⟩ : ∃ aR : κ → ℝ, ∀ i, aR i = (((μ i).1 ^ 2 + (μ i).2 ^ 2 : ℤ) : ℝ) :=
    ⟨_, fun _ => rfl⟩
  have ha1 : ∀ i, 1 ≤ aR i := fun i => by
    have := one_le_normSq_toC (hμ0 i)
    rw [normSq_toC] at this
    rw [haR]; exact this
  have ha0 : ∀ i, 0 < aR i := fun i => lt_of_lt_of_le one_pos (ha1 i)
  obtain ⟨rho, hrho⟩ : ∃ rho : κ → ℝ, ∀ i,
      rho i = (((l i).1 * (μ i).1 + (l i).2 * (μ i).2 : ℤ) : ℝ) / aR i := ⟨_, fun _ => rfl⟩
  obtain ⟨U, hU⟩ : ∃ U : ℝ, U = ∑ i, 1 / aR i := ⟨_, rfl⟩
  obtain ⟨W, hWn, hWs⟩ : ∃ W : Option κ → ℝ, W none = U ∧ ∀ i, W (some i) = aR i :=
    ⟨fun c' => c'.elim U aR, rfl, fun _ => rfl⟩
  obtain ⟨rhoc, hrn, hrs⟩ : ∃ rhoc : Option κ → ℝ, rhoc none = 0 ∧ ∀ i, rhoc (some i) = rho i :=
    ⟨fun c' => c'.elim 0 rho, rfl, fun _ => rfl⟩
  obtain ⟨B, hBn, hBs⟩ : ∃ B : Matrix ρ (Option κ) ℤ,
      (∀ q, B q none = tv q) ∧ ∀ q i, B q (some i) = yv q i :=
    ⟨of fun q c' => c'.elim (tv q) (yv q), fun _ => rfl, fun _ _ => rfl⟩
  obtain ⟨A, hA⟩ : ∃ A : Matrix ρ (Option κ) ℝ,
      ∀ q c', A q c' = (B q c' : ℝ) + (B q none : ℝ) * rhoc c' := ⟨of fun q c' => _, fun _ _ => rfl⟩
  have hW0 : ∀ c', 0 ≤ W c' := by
    intro c'
    cases c' with
    | none =>
      rw [hWn, hU]
      exact Finset.sum_nonneg fun i _ => by have := ha0 i; positivity
    | some i => rw [hWs]; exact (ha0 i).le
  -- the Gram matrix
  have hgram : (gramG β).map (Int.cast : ℤ → ℝ) = A * diagonal W * Aᵀ := by
    ext q s
    rw [Matrix.mul_apply]
    simp only [mul_diagonal, transpose_apply, Fintype.sum_option, hA, hBn, hBs, hWn, hWs, hrn,
      hrs, Matrix.map_apply, gramG, of_apply]
    have key : ∀ i, (((β q i).1 * (β s i).1 + (β q i).2 * (β s i).2 : ℤ) : ℝ) =
        ((yv q i : ℝ) + tv q * rho i) * aR i * ((yv s i : ℝ) + tv s * rho i) +
          (tv q : ℝ) * tv s * (1 / aR i) := by
      intro i
      have h := torus_identity_real (l i).1 (l i).2 (μ i).1 (μ i).2 (β q i).1 (β q i).2
        (β s i).1 (β s i).2
        (by have := hlμ i; simp only [pr] at this; exact_mod_cast this)
        (by have := ha0 i; rw [haR] at this; push_cast at this; exact this.ne')
      rw [← ht q i, ← ht s i, ← hyv, ← hyv, hrho, haR]
      simp only [pr]
      push_cast
      linear_combination h
    rw [Int.cast_sum, Finset.sum_congr rfl fun i _ => key i, Finset.sum_add_distrib,
      ← Finset.mul_sum, ← hU]
    ring
  -- the pairs of tori
  obtain ⟨S₀, hS₀⟩ : ∃ S₀ : Finset κ, S₀ = Finset.univ.filter fun i => c i = c i₁ := ⟨_, rfl⟩
  obtain ⟨S₁, hS₁⟩ : ∃ S₁ : Finset κ, S₁ = Finset.univ.filter fun i => ¬ c i = c i₁ := ⟨_, rfl⟩
  have hF : ∀ p ∈ S₀ ×ˢ S₁, c p.1 = c i₁ ∧ ¬ c p.2 = c i₁ ∧ p.1 ≠ p.2 := by
    intro p hp
    rw [Finset.mem_product, hS₀, hS₁, Finset.mem_filter, Finset.mem_filter] at hp
    exact ⟨hp.1.2, hp.2.2, fun h => hp.2.2 (h ▸ hp.1.2)⟩
  have hcardC : ∀ i k : κ, i ≠ k →
      Fintype.card {c' : Option κ // c' ≠ some i ∧ c' ≠ some k} = Fintype.card ρ := by
    intro i k hne
    rw [Fintype.card_subtype, hρ]
    have : (Finset.univ.filter fun c' : Option κ => c' ≠ some i ∧ c' ≠ some k) =
        (Finset.univ.erase (some i)).erase (some k) := by
      ext c'
      simp [and_comm]
    rw [this, Finset.card_erase_of_mem
      (Finset.mem_erase.2 ⟨by simpa using Ne.symm hne, Finset.mem_univ _⟩),
      Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_option]
    omega
  have H : ∀ p : κ × κ, ∃ g : ρ → Option κ, p.1 ≠ p.2 →
      Function.Injective g ∧ ∀ c', (∃ q, g q = c') ↔ (c' ≠ some p.1 ∧ c' ≠ some p.2) := by
    rintro ⟨i, k⟩
    by_cases hne : i = k
    · exact ⟨fun _ => none, fun h => absurd hne h⟩
    · let e := Fintype.equivOfCardEq (hcardC i k hne).symm
      refine ⟨fun q => (e q).1, fun _ => ⟨Subtype.val_injective.comp e.injective, fun c' =>
        ⟨?_, fun h => ⟨e.symm ⟨c', h⟩, by simp⟩⟩⟩⟩
      rintro ⟨q, rfl⟩
      exact (e q).2
  choose g hg using H
  -- different pairs give different sets of columns
  have hdis : ∀ p ∈ S₀ ×ˢ S₁, ∀ p' ∈ S₀ ×ˢ S₁,
      Finset.univ.image (g p) = Finset.univ.image (g p') → p = p' := by
    rintro ⟨i, k⟩ hp ⟨i', k'⟩ hp' him
    have hci : c i = c i₁ := (hF _ hp).1
    have hck : ¬ c k = c i₁ := (hF _ hp).2.1
    have hci' : c i' = c i₁ := (hF _ hp').1
    have hck' : ¬ c k' = c i₁ := (hF _ hp').2.1
    obtain ⟨-, hgim⟩ := hg (i, k) (hF _ hp).2.2
    obtain ⟨-, hgim'⟩ := hg (i', k') (hF _ hp').2.2
    have key : ∀ c', (c' ≠ some i ∧ c' ≠ some k) ↔ (c' ≠ some i' ∧ c' ≠ some k') := by
      intro c'
      rw [← hgim, ← hgim']
      have h1 : c' ∈ Finset.univ.image (g (i, k)) ↔ c' ∈ Finset.univ.image (g (i', k')) := by
        rw [him]
      simpa only [Finset.mem_image, Finset.mem_univ, true_and] using h1
    have hi' : i = i' := by
      by_contra hcon
      have h := (key (some i)).2 ⟨by simpa using hcon, fun h => hck' (Option.some.inj h ▸ hci)⟩
      exact h.1 rfl
    have hk' : k = k' := by
      by_contra hcon
      have h := (key (some k)).2 ⟨fun h => hck (Option.some.inj h ▸ hci'), by simpa using hcon⟩
      exact h.2 rfl
    rw [hi', hk']
  -- the minors of `B` do not vanish
  have hdetB : ∀ p ∈ S₀ ×ˢ S₁, (B.submatrix id (g p)).det ≠ 0 := by
    rintro ⟨i, k⟩ hp h0
    have hci : c i = c i₁ := (hF _ hp).1
    have hck : ¬ c k = c i₁ := (hF _ hp).2.1
    have hne : i ≠ k := (hF _ hp).2.2
    obtain ⟨-, hgim⟩ := hg (i, k) hne
    obtain ⟨w, hw0, hw⟩ := Matrix.exists_vecMul_eq_zero_iff.2 h0
    have hw' : ∀ s, ∑ q, w q * B q (g (i, k) s) = 0 := by
      intro s
      have := congrFun hw s
      simpa [Matrix.vecMul, dotProduct] using this
    obtain ⟨x, hx⟩ : ∃ x : κ → ℤ × ℤ, x = ∑ q, w q • β q := ⟨_, rfl⟩
    have hxN : x ∈ N := by
      rw [hx]; exact N.sum_mem fun q _ => N.smul_mem _ (hβN q)
    have hxT : ∀ i', pr (x i') (μ i') = ∑ q, w q * tv q := by
      intro i'
      rw [hx, Finset.sum_apply, pr_sum_left]
      exact Finset.sum_congr rfl fun q _ => by rw [Pi.smul_apply, pr_smul_left, ht]
    have hxY : ∀ i', pr (l i') (x i') = ∑ q, w q * yv q i' := by
      intro i'
      rw [hx, Finset.sum_apply, pr_sum_right]
      exact Finset.sum_congr rfl fun q _ => by rw [Pi.smul_apply, pr_smul_right, hyv]
    have hT0 : ∑ q, w q * tv q = 0 := by
      obtain ⟨s, hs⟩ := (hgim none).2 ⟨by simp, by simp⟩
      have := hw' s
      simpa only [hs, hBn] using this
    have hYz : ∀ i', i' ≠ i → i' ≠ k → pr (l i') (x i') = 0 := by
      intro i' h1 h2
      obtain ⟨s, hs⟩ := (hgim (some i')).2 ⟨by simpa using h1, by simpa using h2⟩
      have := hw' s
      rw [hxY]
      simpa only [hs, hBs] using this
    obtain ⟨-, hsum, hxeq⟩ := hcoord x (hNK x hxN)
    have hom := ((hN x).1 hxN).2
    rw [hxeq, omega_productKernel, hxT i₁, hT0, zero_mul, zero_add] at hom
    simp only [hc] at hom
    rw [Finset.sum_eq_add i k hne (fun i' _ h => by rw [hYz i' h.1 h.2, zero_mul])
      (fun h => absurd (Finset.mem_univ _) h) (fun h => absurd (Finset.mem_univ _) h)] at hom
    rw [Finset.sum_eq_add i k hne (fun i' _ h => hYz i' h.1 h.2)
      (fun h => absurd (Finset.mem_univ _) h) (fun h => absurd (Finset.mem_univ _) h)] at hsum
    have hYi : pr (l i) (x i) = 0 := by
      have h3 : pr (l i) (x i) * (c i - c k) = 0 := by linear_combination hom - c k * hsum
      rcases mul_eq_zero.1 h3 with h | h
      · exact h
      · exact absurd (by rw [← hci]; linarith) hck
    have hYk : pr (l k) (x k) = 0 := by linarith
    have hx0 : x = 0 := by
      rw [hxeq, hxT i₁, hT0, zero_smul, zero_add]
      funext i'
      by_cases h1 : i' = i
      · rw [h1, hYi, zero_smul]; rfl
      · by_cases h2 : i' = k
        · rw [h2, hYk, zero_smul]; rfl
        · rw [hYz i' h1 h2, zero_smul]; rfl
    exact hw0 (hβli w (by rw [← hx]; exact hx0))
  -- hence the minors of `A` have square at least one
  have hdetA : ∀ p ∈ S₀ ×ˢ S₁, 1 ≤ (A.submatrix id (g p)).det ^ 2 := by
    intro p hp
    obtain ⟨-, hgim⟩ := hg p (hF _ hp).2.2
    obtain ⟨q₀, hq₀⟩ := (hgim none).2 ⟨by simp, by simp⟩
    have e1 : (A.submatrix id (g p)).det =
        ((B.submatrix id (g p)).map (Int.cast : ℤ → ℝ)).det := by
      rw [← det_transpose, ← det_transpose ((B.submatrix id (g p)).map (Int.cast : ℤ → ℝ))]
      refine det_eq_of_forall_row_eq_smul_add_const (fun s => rhoc (g p s)) q₀
        (by simp only [hq₀, hrn]) fun s q => ?_
      simp only [transpose_apply, submatrix_apply, Matrix.map_apply, id, hA, hq₀]
      ring
    have e2 : ((B.submatrix id (g p)).map (Int.cast : ℤ → ℝ)).det =
        ((B.submatrix id (g p)).det : ℝ) :=
      ((Int.castRingHom ℝ).map_det _).symm
    rw [e1, e2]
    have h0 := hdetB p hp
    have : (1 : ℤ) ≤ (B.submatrix id (g p)).det ^ 2 := by
      have : 0 < (B.submatrix id (g p)).det ^ 2 := by positivity
      omega
    exact_mod_cast this
  -- the weights
  have hprodW : ∀ p ∈ S₀ ×ˢ S₁,
      ∏ q, W (g p q) = U * ((∏ i, aR i) * (1 / aR p.1 * (1 / aR p.2))) := by
    rintro ⟨i, k⟩ hp
    have hne : i ≠ k := (hF _ hp).2.2
    obtain ⟨hinj, hgim⟩ := hg (i, k) hne
    have hE : Finset.univ.image (g (i, k)) = (Finset.univ.erase (some i)).erase (some k) := by
      ext c'
      simp only [Finset.mem_image, Finset.mem_univ, true_and, Finset.mem_erase, and_true]
      rw [hgim]
      exact and_comm
    have h1 : ∏ q, W (g (i, k) q) =
        ∏ c' ∈ (Finset.univ.erase (some i)).erase (some k), W c' := by
      rw [← hE, Finset.prod_image fun a _ b _ h => hinj h]
    have h2 := Finset.mul_prod_erase Finset.univ W (Finset.mem_univ (some i))
    have h3 := Finset.mul_prod_erase (Finset.univ.erase (some i)) W
      (Finset.mem_erase.2 ⟨by simpa using Ne.symm hne, Finset.mem_univ (some k)⟩)
    have h4 : ∏ c', W c' = U * ∏ i, aR i := by
      rw [Fintype.prod_option, hWn]
      simp only [hWs]
    rw [hWs] at h2 h3
    have h5 : aR i * (aR k * ∏ c' ∈ (Finset.univ.erase (some i)).erase (some k), W c') =
        U * ∏ i, aR i := by rw [h3, h2, h4]
    have hai := (ha0 i).ne'
    have hak := (ha0 k).ne'
    rw [h1]
    calc ∏ c' ∈ (Finset.univ.erase (some i)).erase (some k), W c'
        = aR i * (aR k * ∏ c' ∈ (Finset.univ.erase (some i)).erase (some k), W c') *
            (1 / aR i * (1 / aR k)) := by field_simp
      _ = U * ((∏ i, aR i) * (1 / aR i * (1 / aR k))) := by rw [h5]; ring
  -- Cauchy–Binet
  have hmain := sum_le_det_mul_diagonal_mul_transpose A W hW0 (S₀ ×ˢ S₁) g
    (fun p hp => (hg p (hF _ hp).2.2).1) hdis
  have hlow : ∑ p ∈ S₀ ×ˢ S₁, U * ((∏ i, aR i) * (1 / aR p.1 * (1 / aR p.2))) ≤
      (A * diagonal W * Aᵀ).det := by
    refine le_trans (Finset.sum_le_sum fun p hp => ?_) hmain
    rw [hprodW p hp]
    have h2 : 0 ≤ U * ((∏ i, aR i) * (1 / aR p.1 * (1 / aR p.2))) := by
      rw [← hprodW p hp]
      exact Finset.prod_nonneg fun q _ => hW0 _
    exact le_mul_of_one_le_left h2 (hdetA p hp)
  have hsumF : ∑ p ∈ S₀ ×ˢ S₁, U * ((∏ i, aR i) * (1 / aR p.1 * (1 / aR p.2))) =
      U * ((∏ i, aR i) * ((∑ i ∈ S₀, 1 / aR i) * ∑ k ∈ S₁, 1 / aR k)) := by
    rw [← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_product, Finset.sum_mul_sum]
  have hUsplit : U = ∑ i ∈ S₀, 1 / aR i + ∑ i ∈ S₁, 1 / aR i := by
    rw [hU, hS₀, hS₁]
    exact (Finset.sum_filter_add_sum_filter_not Finset.univ (fun i => c i = c i₁)
      (fun i => 1 / aR i)).symm
  have hPsplit : ∏ i, aR i = (∏ i ∈ S₀, aR i) * ∏ i ∈ S₁, aR i := by
    rw [hS₀, hS₁]
    exact (Finset.prod_filter_mul_prod_filter_not Finset.univ (fun i => c i = c i₁) aR).symm
  have hcardS : S₀.card + S₁.card = Fintype.card κ := by
    have := Finset.sum_filter_add_sum_filter_not Finset.univ (fun i => c i = c i₁)
      (fun _ => (1 : ℕ))
    rw [hS₀, hS₁]
    simpa using this
  have hS₀1 : 1 ≤ S₀.card := Finset.card_pos.2 ⟨i₁, by rw [hS₀]; simp⟩
  have hS₁1 : 1 ≤ S₁.card :=
    Finset.card_pos.2 ⟨k₁, by rw [hS₁]; simpa using fun h : c k₁ = c i₁ => hik h.symm⟩
  have hfin := kernel_ineq S₀ S₁ aR ha1 hS₀1 hS₁1 (by omega)
  rw [← hUsplit, ← hPsplit, ← hsumF] at hfin
  have hdet : ((gramG β).det : ℝ) = (A * diagonal W * Aᵀ).det := by
    rw [← hgram]
    exact (Int.castRingHom ℝ).map_det _
  have hreal : ((Fintype.card κ : ℝ) - 1) ^ 2 ≤ ((gramG β).det : ℝ) := by
    rw [hdet]
    have : (Fintype.card κ : ℝ) = (S₀.card : ℝ) + S₁.card := by exact_mod_cast hcardS.symm
    rw [this]
    exact le_trans hfin hlow
  exact_mod_cast hreal

/-- The squared covolume of the kernel `N` on `K(l, m)` of the pairing with `r` is at least
`(m - 1)²`, if the numbers `c_i = ⟨m_i, r_i⟩` are not all equal (`m ≥ 3` tori). -/
theorem covolSq_ge_of_kernel {l μ r : κ → ℤ × ℤ} (hlμ : ∀ i, pr (l i) (μ i) = 1)
    {N : Submodule ℤ (κ → ℤ × ℤ)}
    (hN : ∀ x, x ∈ N ↔ x ∈ productKernel l μ ∧ omega x r = 0)
    (hc : ¬ ∀ i k, pr (μ i) (r i) = pr (μ k) (r k)) (hm : 3 ≤ Fintype.card κ) :
    ((Fintype.card κ : ℤ) - 1) ^ 2 ≤ covolSq N := by
  classical
  push Not at hc
  obtain ⟨i₁, k₁, hik⟩ := hc
  rw [covolSq_eq (Module.Free.chooseBasis ℤ N)]
  exact gram_det_ge_of_kernel hlμ hN _ hik hm

end kernel

/-! ### The lattice `N = L ∩ V'` -/

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [Fintype ι] in
theorem card_ne_torus [Fintype ι] (j : ι) : Fintype.card {i // i ≠ j} = Fintype.card ι - 1 := by
  rw [Fintype.card_subtype_compl]
  simp

/-- (F2) The projection of `L` to `U_j` has rank two. -/
theorem exists_pr_ne_zero' {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, pr (w₁ j) (w₂ j) ≠ 0 := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  by_contra hcon
  push Not at hcon
  by_cases h0 : ∀ w ∈ L, w j = 0
  · have h1 : Pi.single j ((1, 0) : ℤ × ℤ) ∈ L := (hL.mem_iff _).2 fun y hy => by
      rw [omega_single_left, h0 y hy, pr_zero_right]
    have h2 := hL.eq_zero_of_single_mem hi j _ h1
    exact absurd (congrArg Prod.fst h2) one_ne_zero
  · push Not at h0
    obtain ⟨w, hw, hwj⟩ := h0
    have h1 : Pi.single j (w j) ∈ L := (hL.mem_iff _).2 fun y hy => by
      rw [omega_single_left]; exact hcon w hw y hy
    exact hwj (hL.eq_zero_of_single_mem hi j _ h1)

/-- If all the vectors of `N` are, on the torus `a`, parallel to one vector `v_a`, then `a` is
related to `j` in `L`. -/
theorem related_of_Nsub_line' {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) (a : {i // i ≠ j}) (va : ℤ × ℤ)
    (hva : va ≠ 0) (hline : ∀ x ∈ Nsub L j, pr (x a) va = 0) : Related L a j := by
  obtain ⟨w₁, hw₁, w₂, hw₂, hd⟩ := exists_pr_ne_zero' hL hi hn j
  have key : ∀ y ∈ L, pr (w₁ j) (w₂ j) * pr (y a) va =
      pr (y j) (w₂ j) * pr (w₁ a) va - pr (y j) (w₁ j) * pr (w₂ a) va := by
    intro y hy
    obtain ⟨z, hz⟩ : ∃ z : ι → ℤ × ℤ, z = pr (w₁ j) (w₂ j) • y + (-pr (y j) (w₂ j)) • w₁ +
        pr (y j) (w₁ j) • w₂ := ⟨_, rfl⟩
    have hzL : z ∈ L := by
      rw [hz]
      exact L.add_mem (L.add_mem (L.smul_mem _ hy) (L.smul_mem _ hw₁)) (L.smul_mem _ hw₂)
    have hzj : z j = 0 := by
      rw [hz]
      ext <;> simp [pr] <;> ring
    have e := ext_drop j z
    rw [hzj] at e
    have hzN : drop j z ∈ Nsub L j := by
      rw [mem_Nsub, e]; exact hzL
    have h2 : pr (z a) va = 0 := hline _ hzN
    rw [hz] at h2
    simp only [Pi.add_apply, Pi.smul_apply, pr_add_left, pr_smul_left] at h2
    linarith
  refine ⟨Pi.single (a : ι) (pr (w₁ j) (w₂ j) • va) +
    Pi.single j ((-pr (w₁ a) va) • w₂ j + pr (w₂ a) va • w₁ j),
    (hL.mem_iff _).2 fun y hy => ?_, ?_, ?_⟩
  · rw [omega_add_left, omega_single_left, omega_single_left, pr_smul_left, pr_add_left,
      pr_smul_left, pr_smul_left, pr_comm va (y a), pr_comm (w₂ j) (y j), pr_comm (w₁ j) (y j)]
    linear_combination (-1 : ℤ) * key y hy
  · intro h0
    have := congrFun h0 (a : ι)
    rw [Pi.add_apply, Pi.single_eq_same, Pi.single_eq_of_ne a.2, add_zero, Pi.zero_apply] at this
    rcases smul_eq_zero.1 this with h | h
    · exact hd h
    · exact hva h
  · intro i h1 h2
    rw [Pi.add_apply, Pi.single_eq_of_ne h1, Pi.single_eq_of_ne h2, add_zero]

/-- **Lemma `n5l5`.**  If the reduction `L_v` is a product kernel, then one torus is related in `L`
to all the others, or `covol(N)² ≥ (n - 2)²`. -/
theorem covolSq_Nsub_ge_of_productKernel {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (j : ι) (v : ℤ × ℤ) (hv : v ≠ 0)
    (hpk : IsProductKernel (Lv L j v)) :
    (∃ o, ∀ k, k ≠ o → Related L o k) ∨
      ((Fintype.card ι : ℤ) - 2) ^ 2 ≤ covolSq (Nsub L j) := by
  classical
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨l, μ, hlμ, hK⟩ := hpk
  have hcard := card_ne_torus j
  have hne : Nonempty {i // i ≠ j} := Fintype.card_pos_iff.1 (by omega)
  have hKL : IsPrimLagrangian (productKernel l μ) := isPrimLagrangian_productKernel hlμ
  have hμ0 : ∀ i, μ i ≠ 0 := by
    intro i h0
    have := hlμ i
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  -- a vector of `L` whose component in `U_j` is not parallel to `v`
  obtain ⟨w₁, hw₁, w₂, hw₂, hd⟩ := exists_pr_ne_zero' hL hi (by omega) j
  obtain ⟨w₀, hw₀, hw₀v⟩ : ∃ w₀ ∈ L, pr v (w₀ j) ≠ 0 := by
    by_contra hcon
    push Not at hcon
    exact hd (pr_eq_zero_of_parallel hv (hcon w₁ hw₁) (hcon w₂ hw₂))
  obtain ⟨r, hr⟩ : ∃ r, r = drop j w₀ := ⟨_, rfl⟩
  have hw₀' : ext j r (w₀ j) = w₀ := by rw [hr, ext_drop]
  -- `N` is the kernel of the pairing with `r` on `L_v`
  have hNiff : ∀ x, x ∈ Nsub L j ↔ x ∈ productKernel l μ ∧ omega x r = 0 := by
    intro x
    rw [← hK]
    constructor
    · intro hx
      refine ⟨Nsub_le_Lv L j v hx, ?_⟩
      have h1 : omega (ext j x 0) (ext j r (w₀ j)) = 0 := by
        rw [hw₀']; exact hL.isotropic _ hx _ hw₀
      rw [omega_ext, pr_zero_left, add_zero] at h1
      exact h1
    · rintro ⟨⟨k, hk, c, hc⟩, h0⟩
      have h1 : omega (ext j (k • x) (c • v)) (ext j r (w₀ j)) = 0 := by
        rw [hw₀']; exact hL.isotropic _ hc _ hw₀
      rw [omega_ext, omega_smul_left, h0, mul_zero, zero_add, pr_smul_left] at h1
      have hc0 : c = 0 := (mul_eq_zero.1 h1).resolve_right hw₀v
      rw [hc0, zero_smul] at hc
      refine hL.saturated k _ hk ?_
      rw [← ext_smul, smul_zero]
      exact hc
  by_cases hconst : ∀ i k, pr (μ i) (r i) = pr (μ k) (r k)
  · left
    obtain ⟨a⟩ := hne
    have hom : ∀ (t : ℤ) (y : {i // i ≠ j} → ℤ), ∑ i, y i = 0 →
        omega (t • l + fun i => y i • μ i) r = t * omega l r := by
      intro t y hy
      rw [omega_productKernel]
      have : ∑ i, y i * pr (μ i) (r i) = (∑ i, y i) * pr (μ a) (r a) := by
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl fun i _ => by rw [hconst i a]
      rw [this, hy, zero_mul, add_zero]
    have hφ : omega l r ≠ 0 := by
      intro h0
      have hrK : r ∈ productKernel l μ := (hKL.mem_iff _).2 fun y hy => by
        obtain ⟨t, y', hy', rfl⟩ := mem_productKernel.1 hy
        rw [omega_comm, hom t y' hy', h0, mul_zero, neg_zero]
      have hrN : ext j r 0 ∈ L := (hNiff r).2 ⟨hrK, omega_self r⟩
      have h1 : Pi.single j (w₀ j) ∈ L := by
        have h := L.sub_mem hw₀ hrN
        convert h using 1
        funext i
        by_cases hij : i = j
        · rw [hij]; simp
        · simp [ext, hij, hr, drop]
      have h2 := hL.eq_zero_of_single_mem hi j _ h1
      rw [h2, pr_zero_right] at hw₀v
      exact hw₀v rfl
    refine ⟨(a : ι), fun k hk => ?_⟩
    by_cases hkj : k = j
    · rw [hkj]
      refine related_of_Nsub_line' hL hi (by omega) j a (μ a) (hμ0 a) fun x hx => ?_
      obtain ⟨hxK, hx0⟩ := (hNiff x).1 hx
      obtain ⟨t, y, hy, rfl⟩ := mem_productKernel.1 hxK
      rw [hom t y hy] at hx0
      have ht : t = 0 := (mul_eq_zero.1 hx0).resolve_right hφ
      rw [(productKernel_coords hlμ t y a).1, ht]
    · obtain ⟨k', hk'⟩ : ∃ k' : {i // i ≠ j}, (k' : ι) = k := ⟨⟨k, hkj⟩, rfl⟩
      have hak : a ≠ k' := fun h => hk (by rw [← hk', ← h])
      obtain ⟨y, hy⟩ : ∃ y : {i // i ≠ j} → ℤ, y = fun i =>
          (if i = a then (1 : ℤ) else 0) - (if i = k' then 1 else 0) := ⟨_, rfl⟩
      have hys : ∑ i, y i = 0 := by
        rw [hy]; simp [Finset.sum_sub_distrib]
      have hya : y a = 1 := by rw [hy]; simp [hak]
      have hyz : ∀ i, i ≠ a → i ≠ k' → y i = 0 := fun i h1 h2 => by rw [hy]; simp [h1, h2]
      have hxN : ext j ((0 : ℤ) • l + fun i => y i • μ i) 0 ∈ L :=
        (hNiff _).2 ⟨mem_productKernel.2 ⟨0, y, hys, rfl⟩, by rw [hom 0 y hys, zero_mul]⟩
      refine ⟨_, hxN, ?_, ?_⟩
      · intro h0
        have h1 : ((0 : ℤ) • l + fun i => y i • μ i) a = 0 := by
          have := congrFun h0 (a : ι)
          rw [ext_of_ne] at this
          exact this
        rw [Pi.add_apply, Pi.smul_apply, zero_smul, zero_add, hya, one_smul] at h1
        exact hμ0 a h1
      · intro i h1 h2
        by_cases hij : i = j
        · rw [hij, ext_self]
        · have e : ext j ((0 : ℤ) • l + fun i => y i • μ i) 0 i =
              ((0 : ℤ) • l + fun i => y i • μ i) ⟨i, hij⟩ := ext_of_ne j _ _ ⟨i, hij⟩
          rw [e, Pi.add_apply, Pi.smul_apply, zero_smul, zero_add,
            hyz ⟨i, hij⟩ (fun h => h1 (congrArg Subtype.val h))
              (fun h => h2 (by rw [← hk', ← h])), zero_smul]
  · right
    have h := covolSq_ge_of_kernel hlμ hNiff hconst (by omega)
    have e : (Fintype.card {i // i ≠ j} : ℤ) - 1 = (Fintype.card ι : ℤ) - 2 := by
      rw [hcard]; omega
    rw [e] at h
    exact h

end NarainLattice
