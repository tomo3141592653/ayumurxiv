import NarainLattice.Height

/-!
# Removing one torus: the reductions `L_v` and the lattice `N`

Definitions for Section 7.2 of the paper (the induction for `n ≥ 7`).  Fix a torus `j` and put
`V' = ⨁_{i ≠ j} U_i`, modelled as `{i // i ≠ j} → ℤ × ℤ`.

* `ext j x c` : the vector of `V` with part `x` on `V'` and `c` on `U_j`.
* `Nsub L j = L ∩ V'`, as a sublattice of `V'`.
* `Lv L j v` : the primitive closure of the projection to `V'` of `{l ∈ L : π_j l ∈ ℤ v}`.
* `covolSq M` : the Gram determinant of a basis of a sublattice `M` (the squared covolume).
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [DecidableEq ι]

/-- The vector of `V` with part `x` on the tori other than `j` and `c` on the torus `j`. -/
def ext (j : ι) (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ × ℤ) : ι → ℤ × ℤ :=
  fun i => if h : i = j then c else x ⟨i, h⟩

/-- The part of a vector on the tori other than `j`. -/
def drop (j : ι) (x : ι → ℤ × ℤ) : {i // i ≠ j} → ℤ × ℤ := fun i => x i

@[simp] theorem ext_self (j : ι) (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ × ℤ) : ext j x c j = c := by
  simp [ext]

@[simp] theorem ext_of_ne (j : ι) (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ × ℤ) (i : {i // i ≠ j}) :
    ext j x c i = x i := by
  simp [ext, i.2]

theorem ext_drop (j : ι) (x : ι → ℤ × ℤ) : ext j (drop j x) (x j) = x := by
  funext i
  by_cases h : i = j
  · subst h; simp
  · simp [ext, h, drop]

@[simp] theorem drop_ext (j : ι) (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ × ℤ) : drop j (ext j x c) = x := by
  funext i; simp [drop]

theorem ext_add (j : ι) (x y : {i // i ≠ j} → ℤ × ℤ) (c d : ℤ × ℤ) :
    ext j (x + y) (c + d) = ext j x c + ext j y d := by
  funext i
  by_cases h : i = j <;> simp [ext, h]

theorem ext_smul (j : ι) (k : ℤ) (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ × ℤ) :
    ext j (k • x) (k • c) = k • ext j x c := by
  funext i
  by_cases h : i = j <;> simp [ext, h]

@[simp] theorem ext_zero (j : ι) : ext j 0 0 = 0 := by
  funext i
  by_cases h : i = j <;> simp [ext, h]

/-- The pairing splits into the part on `V'` and the part on `U_j`. -/
theorem omega_ext [Fintype ι] (j : ι) (x y : {i // i ≠ j} → ℤ × ℤ) (c d : ℤ × ℤ) :
    omega (ext j x c) (ext j y d) = omega x y + pr c d := by
  classical
  simp only [omega]
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ j)]
  simp only [ext_self]
  rw [add_comm]
  congr 1
  refine (Finset.sum_bij (fun (i : {i // i ≠ j}) _ => (i : ι)) ?_ ?_ ?_ ?_).symm
  · intro i _; simp [i.2]
  · intro a _ b _ h; exact Subtype.ext h
  · intro b hb
    exact ⟨⟨b, (Finset.mem_erase.1 hb).1⟩, Finset.mem_univ _, rfl⟩
  · intro i _; simp

/-- `N = L ∩ V'`, as a sublattice of `V'`. -/
def Nsub (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) : Submodule ℤ ({i // i ≠ j} → ℤ × ℤ) where
  carrier := {x | ext j x 0 ∈ L}
  add_mem' := by
    intro a b ha hb
    have := L.add_mem ha hb
    rwa [← ext_add, add_zero] at this
  zero_mem' := by simp
  smul_mem' := by
    intro k x hx
    have := L.smul_mem k hx
    rwa [← ext_smul, smul_zero] at this

theorem mem_Nsub {L : Submodule ℤ (ι → ℤ × ℤ)} {j : ι} {x : {i // i ≠ j} → ℤ × ℤ} :
    x ∈ Nsub L j ↔ ext j x 0 ∈ L := Iff.rfl

/-- The reduction `L_v`: the primitive closure of the projection to `V'` of the vectors of `L`
whose component in `U_j` is a multiple of `v`. -/
def Lv (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) (v : ℤ × ℤ) :
    Submodule ℤ ({i // i ≠ j} → ℤ × ℤ) where
  carrier := {x | ∃ k : ℤ, k ≠ 0 ∧ ∃ c : ℤ, ext j (k • x) (c • v) ∈ L}
  add_mem' := by
    rintro a b ⟨k, hk, c, hc⟩ ⟨k', hk', c', hc'⟩
    refine ⟨k * k', mul_ne_zero hk hk', k' * c + k * c', ?_⟩
    have h1 := L.smul_mem k' hc
    have h2 := L.smul_mem k hc'
    have := L.add_mem h1 h2
    rw [← ext_smul, ← ext_smul, ← ext_add] at this
    convert this using 2
    · rw [smul_add, smul_smul, smul_smul, mul_comm k k']
    · rw [add_smul, smul_smul, smul_smul]
  zero_mem' := ⟨1, one_ne_zero, 0, by simp⟩
  smul_mem' := by
    rintro t x ⟨k, hk, c, hc⟩
    refine ⟨k, hk, t * c, ?_⟩
    have := L.smul_mem t hc
    rw [← ext_smul] at this
    convert this using 2
    · rw [smul_smul, smul_smul, mul_comm]
    · rw [smul_smul]

theorem mem_Lv {L : Submodule ℤ (ι → ℤ × ℤ)} {j : ι} {v : ℤ × ℤ} {x : {i // i ≠ j} → ℤ × ℤ} :
    x ∈ Lv L j v ↔ ∃ k : ℤ, k ≠ 0 ∧ ∃ c : ℤ, ext j (k • x) (c • v) ∈ L := Iff.rfl

theorem Nsub_le_Lv (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) (v : ℤ × ℤ) : Nsub L j ≤ Lv L j v := by
  intro x hx
  refine ⟨1, one_ne_zero, 0, ?_⟩
  rw [one_smul, zero_smul]
  exact hx

/-! ### Squared covolume -/

/-- The Gram matrix of a family of vectors, for the Euclidean inner product in the coordinates
`e_i, f_i`. -/
def gramG {ρ κ : Type*} [Fintype κ] (β : ρ → κ → ℤ × ℤ) : Matrix ρ ρ ℤ :=
  of fun r s => ∑ i, ((β r i).1 * (β s i).1 + (β r i).2 * (β s i).2)

open Classical in
/-- The squared covolume of a sublattice: the Gram determinant of a basis.  It does not depend on
the basis (`covolSq_eq`, in `ReductionBasic.lean`). -/
noncomputable def covolSq {κ : Type*} [Fintype κ] (M : Submodule ℤ (κ → ℤ × ℤ)) : ℤ :=
  (gramG fun r : Module.Free.ChooseBasisIndex ℤ M =>
    ((Module.Free.chooseBasis ℤ M r : M) : κ → ℤ × ℤ)).det

end NarainLattice
