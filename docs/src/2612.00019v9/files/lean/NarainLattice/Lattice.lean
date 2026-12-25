import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.Dimension.Localization
import Mathlib.LinearAlgebra.FreeModule.PID
import Mathlib.Tactic

/-!
# Primitive Lagrangian sublattices of `V = ⨁_j U_j`, `U_j = ℤ e_j ⊕ ℤ f_j`

`V` is modelled as `ι → ℤ × ℤ`: the `j`-th entry `(a, b)` is `a e_j + b f_j`.  A *primitive
Lagrangian* is an isotropic sublattice of rank `n = card ι` with torsion-free quotient.  The main
result here is `IsPrimLagrangian.mem_iff`: such a lattice equals its own orthogonal complement.
-/

open Module

namespace NarainLattice

/-- The intersection pairing on one torus: `⟨e, f⟩ = 1`. -/
def pr (a b : ℤ × ℤ) : ℤ := a.1 * b.2 - a.2 * b.1

variable {ι : Type*} [Fintype ι]

/-- The intersection pairing on `V`. -/
def omega (x y : ι → ℤ × ℤ) : ℤ := ∑ j, pr (x j) (y j)

/-- Isotropic, of rank `n`, with torsion-free quotient. -/
structure IsPrimLagrangian (L : Submodule ℤ (ι → ℤ × ℤ)) : Prop where
  isotropic : ∀ x ∈ L, ∀ y ∈ L, omega x y = 0
  saturated : ∀ (k : ℤ) (x : ι → ℤ × ℤ), k ≠ 0 → k • x ∈ L → x ∈ L
  finrank_eq : finrank ℤ L = Fintype.card ι

/-- The part of `x` on the tori in `A`. -/
def restrict (A : Set ι) [DecidablePred (· ∈ A)] (x : ι → ℤ × ℤ) : ι → ℤ × ℤ :=
  fun j => if j ∈ A then x j else 0

/-- The vectors supported on the tori in `A`: `⨁_{j ∈ A} U_j`. -/
def supportedOn (A : Set ι) : Submodule ℤ (ι → ℤ × ℤ) where
  carrier := {x | ∀ j ∉ A, x j = 0}
  add_mem' := by intro a b ha hb j hj; simp [ha j hj, hb j hj]
  zero_mem' := by intro j _; rfl
  smul_mem' := by intro c x hx j hj; simp [hx j hj]

/-- `L` is split across `A`: it is the sum of its intersections with `⨁_{j ∈ A} U_j` and
`⨁_{j ∉ A} U_j` (the sum is automatically direct). -/
def SplitAcross (L : Submodule ℤ (ι → ℤ × ℤ)) (A : Set ι) : Prop :=
  L = (L ⊓ supportedOn A) ⊔ (L ⊓ supportedOn Aᶜ)

/-- Split across no proper nonempty set of tori. -/
def Indecomposable (L : Submodule ℤ (ι → ℤ × ℤ)) : Prop :=
  ∀ A : Set ι, A.Nonempty → Aᶜ.Nonempty → ¬ SplitAcross L A

omit [Fintype ι] in
open Classical in
theorem splitAcross_iff (L : Submodule ℤ (ι → ℤ × ℤ)) (A : Set ι) :
    SplitAcross L A ↔ ∀ x ∈ L, restrict A x ∈ L := by
  constructor
  · intro h x hx
    rw [SplitAcross] at h
    rw [h] at hx
    obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.1 hx
    have : restrict A (a + b) = a := by
      funext j
      by_cases hj : j ∈ A
      · have := hb.2 j (by simpa using hj)
        simp [restrict, hj, this]
      · simp [restrict, hj, ha.2 j hj]
    rw [this]; exact ha.1
  · intro h
    apply le_antisymm
    · intro x hx
      refine Submodule.mem_sup.2 ⟨restrict A x, ⟨h x hx, ?_⟩, x - restrict A x,
        ⟨L.sub_mem hx (h x hx), ?_⟩, by abel⟩
      · intro j hj; simp [restrict, hj]
      · intro j hj
        have : j ∈ A := by simpa using hj
        simp [restrict, this]
    · exact sup_le inf_le_left inf_le_left

/-! ### Bilinearity -/

@[simp] theorem pr_self (a : ℤ × ℤ) : pr a a = 0 := by simp [pr]; ring
theorem pr_comm (a b : ℤ × ℤ) : pr a b = - pr b a := by simp [pr]; ring
@[simp] theorem pr_zero_left (a : ℤ × ℤ) : pr 0 a = 0 := by simp [pr]
@[simp] theorem pr_zero_right (a : ℤ × ℤ) : pr a 0 = 0 := by simp [pr]
theorem pr_add_left (a b c : ℤ × ℤ) : pr (a + b) c = pr a c + pr b c := by simp [pr]; ring
theorem pr_add_right (a b c : ℤ × ℤ) : pr a (b + c) = pr a b + pr a c := by simp [pr]; ring
theorem pr_smul_left (k : ℤ) (a b : ℤ × ℤ) : pr (k • a) b = k * pr a b := by simp [pr]; ring
theorem pr_smul_right (k : ℤ) (a b : ℤ × ℤ) : pr a (k • b) = k * pr a b := by simp [pr]; ring

theorem omega_comm (x y : ι → ℤ × ℤ) : omega x y = - omega y x := by
  simp only [omega, ← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun j _ => pr_comm _ _
theorem omega_self (x : ι → ℤ × ℤ) : omega x x = 0 := by simp [omega]
theorem omega_add_left (x y z : ι → ℤ × ℤ) : omega (x + y) z = omega x z + omega y z := by
  simp [omega, pr_add_left, Finset.sum_add_distrib]
theorem omega_add_right (x y z : ι → ℤ × ℤ) : omega x (y + z) = omega x y + omega x z := by
  simp [omega, pr_add_right, Finset.sum_add_distrib]
theorem omega_smul_left (k : ℤ) (x y : ι → ℤ × ℤ) : omega (k • x) y = k * omega x y := by
  simp only [omega, Finset.mul_sum, Pi.smul_apply, pr_smul_left]
theorem omega_smul_right (k : ℤ) (x y : ι → ℤ × ℤ) : omega x (k • y) = k * omega x y := by
  simp only [omega, Finset.mul_sum, Pi.smul_apply, pr_smul_right]

/-! ### Self-duality -/

/-- Rotation by a quarter turn on every torus. -/
def rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] (ι → ℤ × ℤ) where
  toFun x j := (-(x j).2, (x j).1)
  invFun x j := ((x j).2, -(x j).1)
  map_add' x y := by funext j; ext <;> simp; ring
  map_smul' k x := by funext j; ext <;> simp
  left_inv x := by funext j; ext <;> simp
  right_inv x := by funext j; ext <;> simp

theorem eq_zero_of_omega_rot (x : ι → ℤ × ℤ) (h : omega x (rot x) = 0) : x = 0 := by
  have h' : ∑ j, ((x j).1 ^ 2 + (x j).2 ^ 2) = 0 := by
    rw [← h]; refine Finset.sum_congr rfl fun j _ => ?_
    simp [rot, pr]; ring
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun j _ => by positivity)] at h'
  funext j
  have := h' j (Finset.mem_univ j)
  ext
  · simp; nlinarith [sq_nonneg (x j).1, sq_nonneg (x j).2]
  · simp; nlinarith [sq_nonneg (x j).1, sq_nonneg (x j).2]

theorem finrank_sup_of_disjoint (s t : Submodule ℤ (ι → ℤ × ℤ)) (h : s ⊓ t = ⊥) :
    finrank ℤ (s ⊔ t : Submodule ℤ (ι → ℤ × ℤ)) = finrank ℤ s + finrank ℤ t := by
  have := Submodule.rank_sup_add_rank_inf_eq s t
  rw [h, rank_bot, add_zero, ← finrank_eq_rank, ← finrank_eq_rank, ← finrank_eq_rank] at this
  exact_mod_cast this

/-- An isotropic sublattice has rank at most `n`. -/
theorem finrank_le_of_isotropic (L : Submodule ℤ (ι → ℤ × ℤ))
    (h : ∀ x ∈ L, ∀ y ∈ L, omega x y = 0) : finrank ℤ L ≤ Fintype.card ι := by
  have hd : L ⊓ L.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap = ⊥ := by
    rw [eq_bot_iff]
    rintro x ⟨hx, y, hy, rfl⟩
    have : y = 0 := eq_zero_of_omega_rot y (h _ hy _ hx)
    simp [this]
  have h1 := finrank_sup_of_disjoint _ _ hd
  have h2 := Submodule.finrank_le (L ⊔ L.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap)
  have h3 : finrank ℤ (L.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap) = finrank ℤ L :=
    LinearEquiv.finrank_map_eq rot L
  have h4 : finrank ℤ (ι → ℤ × ℤ) = 2 * Fintype.card ι := by
    simp [Module.finrank_pi_fintype, Module.finrank_prod, mul_comm]
  omega

/-- **Self-duality**: a primitive Lagrangian is its own orthogonal complement. -/
theorem IsPrimLagrangian.mem_iff {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (x : ι → ℤ × ℤ) : x ∈ L ↔ ∀ y ∈ L, omega x y = 0 := by
  refine ⟨fun hx y hy => hL.isotropic x hx y hy, fun hx => ?_⟩
  by_contra hxL
  have hx0 : x ≠ 0 := by rintro rfl; exact hxL L.zero_mem
  have hd : L ⊓ Submodule.span ℤ {x} = ⊥ := by
    rw [eq_bot_iff]
    rintro y ⟨hy, hy'⟩
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hy'
    by_cases hk : k = 0
    · simp [hk]
    · exact absurd (hL.saturated k x hk hy) hxL
  have h1 := finrank_sup_of_disjoint _ _ hd
  rw [← (LinearEquiv.toSpanNonzeroSingleton ℤ _ x hx0).finrank_eq, finrank_self,
    hL.finrank_eq] at h1
  have h2 := finrank_le_of_isotropic (L ⊔ Submodule.span ℤ {x}) (by
    intro a' ha' b' hb'
    obtain ⟨a, ha, _, hk, rfl⟩ := Submodule.mem_sup.1 ha'
    obtain ⟨b, hb, _, hl, rfl⟩ := Submodule.mem_sup.1 hb'
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hk
    obtain ⟨l, rfl⟩ := Submodule.mem_span_singleton.1 hl
    rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
      omega_smul_left, omega_smul_right, omega_self, hx b hb, omega_comm a x, hx a ha,
      hL.isotropic a ha b hb]
    simp)
  omega

/-- Conversely, a self-orthogonal lattice is saturated and isotropic. -/
theorem saturated_of_mem_iff {L : Submodule ℤ (ι → ℤ × ℤ)}
    (h : ∀ x, x ∈ L ↔ ∀ y ∈ L, omega x y = 0) (k : ℤ) (x : ι → ℤ × ℤ) (hk : k ≠ 0)
    (hx : k • x ∈ L) : x ∈ L := by
  rw [h]; intro y hy
  have := (h _).1 hx y hy
  rw [omega_smul_left] at this
  exact (mul_eq_zero.1 this).resolve_left hk

end NarainLattice
