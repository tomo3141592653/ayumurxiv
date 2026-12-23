import NarainLattice.ReductionBasic

/-!
# The height and the two reductions (Lemma `n5l2` of the paper)

`heightSq_split`: for an indecomposable primitive Lagrangian `L` and a torus `j`,

  `H(L)² = a + b + 2 d² covol(N)²`,  `a ≥ H(L_f)²`, `b ≥ H(L_e)²`, `4 d² covol(N)² ≤ H(L)²`,

with `d ≠ 0` an integer and `N = L ∩ V'`.

The proof does not follow the paper.  Write `Z = iC + D` for a basis of `L`, and let `A`, `B'` be
the determinants of `Z` with the `j`-th column replaced by its `e_j`-coordinates, resp. by minus
its `f_j`-coordinates, so that `det Z = iA - B'`.  Let `Z̃` be `Z` with the `j`-th column
conjugated, `det Z̃ = -iA - B'`.  Then

* `|det Z|² + |det Z̃|² = 2 |A|² + 2 |B'|²` (parallelogram identity, `heightSq_add_flip`);
* `|A|² = q² t² H(L_f)²` for nonzero integers `q, t` (`heightSq_Tv_ge`): take a basis of `L`
  made of a basis of `{l ∈ L : e_j-coordinate = 0}` and one more vector;
* `|det Z|² - |det Z̃|² = 4 d² covol(N)²` (`heightSq_sub_flip`): `Z Zᴴ = G` and
  `Z̃ Z̃ᴴ = G - 2i P`, where `G` is the Gram matrix and `P_{rs} = ⟨π_j l_r, π_j l_s⟩`.  In a basis
  of `L` made of a basis of `N` and two vectors `w₁, w₂`, `P` is supported on the `2 × 2` block of
  `w₁, w₂`, and the Schur complement of the block of `N` gives the difference of determinants.

So `a = |A|²`, `b = |B'|²`, and `4 d² covol(N)² ≤ H²` is just `|det Z̃|² ≥ 0`.
-/

open Module Matrix

namespace NarainLattice

/-! ### Determinants -/

section Det

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {R : Type*} [CommRing R]

/-- If `X`, `Y`, `W` agree outside the column `j`, and the column `j` of `X` is
`α · (column of Y) + δ · (column of W)`, then `det X = α det Y + δ det W`. -/
theorem det_col_comb (X Y W : Matrix ι ι R) (j : ι) (α δ : R)
    (hY : ∀ i k, k ≠ j → X i k = Y i k) (hW : ∀ i k, k ≠ j → X i k = W i k)
    (hj : ∀ i, X i j = α * Y i j + δ * W i j) : X.det = α * Y.det + δ * W.det := by
  have hX : X = Y.updateCol j (α • (fun i => Y i j) + δ • (fun i => W i j)) := by
    ext i k
    by_cases hk : k = j
    · subst hk; simp [updateCol_apply, hj]
    · simp [updateCol_apply, hk, hY i k hk]
  have hYY : Y.updateCol j (fun i => Y i j) = Y := by
    ext i k
    by_cases hk : k = j
    · subst hk; simp [updateCol_apply]
    · simp [updateCol_apply, hk]
  have hWW : Y.updateCol j (fun i => W i j) = W := by
    ext i k
    by_cases hk : k = j
    · subst hk; simp [updateCol_apply]
    · simp [updateCol_apply, hk, ← hY i k hk, hW i k hk]
  rw [hX, det_updateCol_add, det_updateCol_smul, det_updateCol_smul, hYY, hWW]

/-- A matrix whose column `j` vanishes outside the row `j`. -/
theorem det_eq_mul_det_of_col (M : Matrix ι ι R) (j : ι) (h : ∀ i, i ≠ j → M i j = 0) :
    M.det = M j j * (M.submatrix (Subtype.val : {i // i ≠ j} → ι) Subtype.val).det := by
  let e : {i // i ≠ j} ⊕ {i // ¬ i ≠ j} ≃ ι := Equiv.sumCompl (fun i => i ≠ j)
  have : Unique {i // ¬ i ≠ j} := ⟨⟨⟨j, by simp⟩⟩, fun x => Subtype.ext (not_not.1 x.2)⟩
  rw [← det_submatrix_equiv_self e M, ← fromBlocks_toBlocks (M.submatrix e e)]
  have h12 : (M.submatrix e e).toBlocks₁₂ = 0 := by
    ext ⟨i, hi⟩ ⟨k, hk⟩
    have hkj : k = j := not_not.1 hk
    subst hkj
    simpa [toBlocks₁₂, e] using h i hi
  rw [h12, det_fromBlocks_zero₁₂, det_unique (M.submatrix e e).toBlocks₂₂, mul_comm]
  have hd : (default : {i // ¬ i ≠ j}) = ⟨j, by simp⟩ := Subsingleton.elim _ _
  rw [hd]
  rfl

/-- The difference of the determinants of two block matrices which differ by a skew term in a
`2 × 2` block. -/
theorem det_sub_det_block {ρ : Type*} [Fintype ρ] [DecidableEq ρ] (A : Matrix ρ ρ ℂ)
    (B : Matrix ρ (Fin 2) ℂ) (D : Matrix (Fin 2) (Fin 2) ℂ) (hA : Aᵀ = A) (hD : Dᵀ = D)
    (hdet : A.det ≠ 0) (t : ℂ) :
    (fromBlocks A B Bᵀ D).det - (fromBlocks A B Bᵀ (D - !![0, t; -t, 0])).det =
      -(A.det * t ^ 2) := by
  letI := invertibleOfIsUnitDet A (IsUnit.mk0 _ hdet)
  rw [det_fromBlocks₁₁, det_fromBlocks₁₁, ← mul_sub]
  have hS : (D - Bᵀ * ⅟A * B)ᵀ = D - Bᵀ * ⅟A * B := by
    simp only [transpose_sub, transpose_mul, transpose_transpose, invOf_eq_nonsing_inv,
      transpose_nonsing_inv, hA, hD, Matrix.mul_assoc]
  have e : D - !![0, t; -t, 0] - Bᵀ * ⅟A * B = (D - Bᵀ * ⅟A * B) - !![0, t; -t, 0] := by abel
  rw [e]
  generalize D - Bᵀ * ⅟A * B = S at hS ⊢
  have h10 : S 1 0 = S 0 1 := by
    have := congrFun (congrFun hS 0) 1
    rwa [transpose_apply] at this
  rw [det_fin_two, det_fin_two]
  simp [Matrix.sub_apply, h10]
  ring

end Det

/-! ### Changing the basis -/

section Change

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {M : Type*} [AddCommGroup M]

omit [Fintype ι] [DecidableEq ι] in
theorem addHom_int_smul [h : Module ℤ M] (f : M →+ ℂ) (n : ℤ) (x : M) :
    f (h.smul n x) = (n : ℂ) * f x := by
  rw [int_smul_eq_zsmul, map_zsmul, zsmul_eq_mul]

variable [Module ℤ M]

/-- The coordinates of a family `x` in a basis `β`. -/
def reprMat {ρ σ : Type*} (β : Basis ρ ℤ M) (x : σ → M) : Matrix σ ρ ℤ :=
  of fun s r => β.repr (x s) r

omit [Fintype ι] [DecidableEq ι] in
theorem cMat_repr_mul {ρ σ : Type*} [Fintype ρ] (β : Basis ρ ℤ M)
    (T : M →ₗ[ℤ] (ι → ℤ × ℤ)) (x : σ → M) :
    cMat (fun s => T (x s)) =
      (reprMat β x).map (Int.castRingHom ℂ) * cMat (fun r => T (β r)) := by
  ext s k
  let f : M →+ ℂ :=
    (AddMonoidHom.mk' toC toC_add).comp ((Pi.evalAddMonoidHom _ k).comp T.toAddMonoidHom)
  have hf : ∀ y, f y = toC (T y k) := fun y => rfl
  have h := congrArg f (β.sum_repr (x s))
  rw [map_sum] at h
  simp only [cMat, of_apply, Matrix.mul_apply, map_apply, reprMat, eq_intCast]
  rw [← hf, ← h]
  refine Finset.sum_congr rfl fun r _ => ?_
  exact addHom_int_smul f _ _

theorem heightSq_family (β : Basis ι ℤ M) (T : M →ₗ[ℤ] (ι → ℤ × ℤ)) (x : ι → M) :
    heightSq (fun i => T (x i)) =
      ((reprMat β x).det : ℝ) ^ 2 * heightSq (fun i => T (β i)) := by
  rw [heightSq, heightSq, cMat_repr_mul β T x, det_mul, map_mul, ← RingHom.mapMatrix_apply,
    ← RingHom.map_det]
  congr 1
  rw [eq_intCast, Complex.normSq_intCast, sq]

/-- `|det (iC + D)|²` of the image of a basis under a linear map does not depend on the basis. -/
theorem heightSq_basis_T (T : M →ₗ[ℤ] (ι → ℤ × ℤ)) (β β' : Basis ι ℤ M) :
    heightSq (fun i => T (β' i)) = heightSq (fun i => T (β i)) := by
  rw [heightSq_family β T β']
  have e : reprMat β β' = (β.toMatrix β')ᵀ := by
    ext s r; simp [reprMat, Basis.toMatrix_apply]
  have hu : IsUnit (β.toMatrix β').det := by
    apply IsUnit.of_mul_eq_one (β'.toMatrix β).det
    rw [← det_mul, Basis.toMatrix_mul_toMatrix_flip, det_one]
  rw [e, det_transpose]
  rcases Int.isUnit_iff.1 hu with h | h <;> rw [h] <;> simp

theorem biadd_matrix_basis_change {ρ : Type*} [Fintype ρ] [DecidableEq ρ] (F : M → M → ℂ)
    (hl : ∀ x y z, F (x + y) z = F x z + F y z) (hr : ∀ x y z, F x (y + z) = F x y + F x z)
    (b b' : Basis ρ ℤ M) :
    (of fun r s => F (b' r) (b' s) : Matrix ρ ρ ℂ) =
      (b.toMatrix b')ᵀ.map (Int.castRingHom ℂ) * (of fun r s => F (b r) (b s)) *
        (b.toMatrix b').map (Int.castRingHom ℂ) := by
  have hL' : ∀ (r : ρ) (y : M), F (b' r) y = ∑ k, (b.toMatrix b' k r : ℂ) * F (b k) y := by
    intro r y
    let f : M →+ ℂ := AddMonoidHom.mk' (fun x => F x y) (fun a a' => hl a a' y)
    have h := congrArg f (b.sum_toMatrix_smul_self b' r)
    rw [map_sum] at h
    show f (b' r) = ∑ k, (b.toMatrix b' k r : ℂ) * f (b k)
    rw [← h]
    exact Finset.sum_congr rfl fun k _ => addHom_int_smul f _ _
  have hR' : ∀ (s : ρ) (y : M), F y (b' s) = ∑ k, (b.toMatrix b' k s : ℂ) * F y (b k) := by
    intro s y
    let f : M →+ ℂ := AddMonoidHom.mk' (fun x => F y x) (fun a a' => hr y a a')
    have h := congrArg f (b.sum_toMatrix_smul_self b' s)
    rw [map_sum] at h
    show f (b' s) = ∑ k, (b.toMatrix b' k s : ℂ) * f (b k)
    rw [← h]
    exact Finset.sum_congr rfl fun k _ => addHom_int_smul f _ _
  ext r s
  simp only [of_apply, Matrix.mul_apply, transpose_apply, map_apply, eq_intCast]
  rw [hL']
  simp only [hR', Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun l _ => Finset.sum_congr rfl fun k _ => ?_
  ring

/-- The determinant of the matrix of a biadditive form does not depend on the basis. -/
theorem biadd_det_eq {ρ ρ' : Type*} [Fintype ρ] [DecidableEq ρ] [Fintype ρ'] [DecidableEq ρ']
    (F : M → M → ℂ) (hl : ∀ x y z, F (x + y) z = F x z + F y z)
    (hr : ∀ x y z, F x (y + z) = F x y + F x z) (b : Basis ρ ℤ M) (b' : Basis ρ' ℤ M) :
    (of fun r s => F (b r) (b s) : Matrix ρ ρ ℂ).det =
      (of fun r s => F (b' r) (b' s) : Matrix ρ' ρ' ℂ).det := by
  have same : ∀ c c' : Basis ρ ℤ M, (of fun r s => F (c' r) (c' s) : Matrix ρ ρ ℂ).det =
      (of fun r s => F (c r) (c s) : Matrix ρ ρ ℂ).det := by
    intro c c'
    have hu : IsUnit (c.toMatrix c').det := by
      apply IsUnit.of_mul_eq_one (c'.toMatrix c).det
      rw [← det_mul, Basis.toMatrix_mul_toMatrix_flip, det_one]
    rw [biadd_matrix_basis_change F hl hr c c', det_mul, det_mul, ← RingHom.mapMatrix_apply,
      ← RingHom.mapMatrix_apply, ← RingHom.map_det, ← RingHom.map_det, det_transpose]
    rcases Int.isUnit_iff.1 hu with h | h <;> rw [h] <;> simp
  let e : ρ ≃ ρ' := b.indexEquiv b'
  rw [same (b'.reindex e.symm) b]
  have : (of fun r s => F (b'.reindex e.symm r) (b'.reindex e.symm s) : Matrix ρ ρ ℂ) =
      (of fun r s => F (b' r) (b' s) : Matrix ρ' ρ' ℂ).submatrix e e := by
    ext r s
    simp [Basis.reindex_apply]
  rw [this, det_submatrix_equiv_self]

/-- A nonzero functional on a lattice takes a value which divides all its values. -/
theorem exists_generator {M' : Submodule ℤ M} (φ : M →ₗ[ℤ] ℤ) (h : ∃ x ∈ M', φ x ≠ 0) :
    ∃ u ∈ M', φ u ≠ 0 ∧ ∀ l ∈ M', φ u ∣ φ l := by
  classical
  have hex : ∃ n : ℕ, 0 < n ∧ ∃ x ∈ M', (φ x).natAbs = n := by
    obtain ⟨x, hx, hne⟩ := h
    exact ⟨_, Int.natAbs_pos.2 hne, x, hx, rfl⟩
  obtain ⟨hpos, u, hu, hun⟩ := Nat.find_spec hex
  have hq : φ u ≠ 0 := by
    intro h0
    rw [h0, Int.natAbs_zero] at hun
    omega
  refine ⟨u, hu, hq, fun l hl => ?_⟩
  by_contra hnd
  have hr : φ l % φ u ≠ 0 := fun h0 => hnd (Int.dvd_of_emod_eq_zero h0)
  have key : ∀ (m : ℤ) (z : M), z ∈ M' → ∃ y ∈ M', φ y = φ l - m * φ z := fun m z hz =>
    ⟨_, M'.sub_mem hl (M'.smul_mem m hz), by rw [map_sub, φ.map_smul, smul_eq_mul]⟩
  obtain ⟨y, hy, hyv'⟩ := key (φ l / φ u) u hu
  have hyv : φ y = φ l % φ u := by rw [hyv', Int.emod_def]; ring
  have hlt : (φ l % φ u).natAbs < Nat.find hex := by
    rw [← hun, ← Int.natAbs_abs (φ u)]
    exact Int.natAbs_lt_natAbs_of_nonneg_of_lt (Int.emod_nonneg _ hq) (Int.emod_lt_abs _ hq)
  exact Nat.find_min hex hlt ⟨Int.natAbs_pos.2 hr, y, hy, by rw [hyv]⟩

end Change

/-! ### The Euclidean inner product -/

section Ip

/-- The Euclidean inner product in the coordinates `e_i, f_i`. -/
def ip {κ : Type*} [Fintype κ] (x y : κ → ℤ × ℤ) : ℤ :=
  ∑ i, ((x i).1 * (y i).1 + (x i).2 * (y i).2)

variable {κ : Type*} [Fintype κ]

theorem gramG_apply {ρ : Type*} (β : ρ → κ → ℤ × ℤ) (r s : ρ) : gramG β r s = ip (β r) (β s) :=
  rfl

theorem ip_comm (x y : κ → ℤ × ℤ) : ip x y = ip y x := by
  simp only [ip]
  exact Finset.sum_congr rfl fun i _ => by ring

theorem ip_add_left (x y z : κ → ℤ × ℤ) : ip (x + y) z = ip x z + ip y z := by
  simp only [ip, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by simp only [Pi.add_apply, Prod.fst_add, Prod.snd_add]; ring

theorem ip_add_right (x y z : κ → ℤ × ℤ) : ip x (y + z) = ip x y + ip x z := by
  rw [ip_comm, ip_add_left, ip_comm y, ip_comm z]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem ip_ext (j : ι) (x y : {i // i ≠ j} → ℤ × ℤ) (c d : ℤ × ℤ) :
    ip (ext j x c) (ext j y d) = ip x y + (c.1 * d.1 + c.2 * d.2) := by
  rw [ip, Fintype.sum_eq_add_sum_subtype_ne _ j]
  simp only [ext_self, ext_of_ne, ip]
  ring

omit [DecidableEq ι] in
theorem cMat_mul_conjTranspose {ρ σ : Type*} (x : ρ → ι → ℤ × ℤ) (y : σ → ι → ℤ × ℤ) (r : ρ)
    (s : σ) : (cMat x * (cMat y)ᴴ) r s =
      (ip (x r) (y s) : ℂ) + (omega (x r) (y s) : ℂ) * Complex.I := by
  simp only [Matrix.mul_apply, conjTranspose_apply, cMat, of_apply]
  have : ∀ i, toC (x r i) * star (toC (y s i)) = _ := fun i => toC_mul_conj (x r i) (y s i)
  simp only [this, Finset.sum_add_distrib, ← Finset.sum_mul, ip, omega]
  push_cast
  rw [Finset.sum_add_distrib]

theorem normSq_det_eq (Z : Matrix ι ι ℂ) : ((Complex.normSq Z.det : ℝ) : ℂ) = (Z * Zᴴ).det := by
  rw [det_mul, det_conjTranspose]
  exact (Complex.mul_conj _).symm

end Ip

/-! ### The maps on the torus `j` -/

section Maps

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem pr_e (a : ℤ × ℤ) : pr a (0, 1) = a.1 := by simp [pr]
theorem pr_f (a : ℤ × ℤ) : pr a (1, 0) = -a.2 := by simp [pr]

theorem toC_snd (n : ℤ) : toC (0, n) = (n : ℂ) := by
  apply Complex.ext <;> simp [toC]

/-- Change the sign of the `e_j`-coordinate (complex conjugation of the `j`-th column). -/
def flipJ (j : ι) (x : ι → ℤ × ℤ) : ι → ℤ × ℤ :=
  fun i => if i = j then (-(x i).1, (x i).2) else x i

omit [Fintype ι] in
@[simp] theorem flipJ_self (j : ι) (x : ι → ℤ × ℤ) : flipJ j x j = (-(x j).1, (x j).2) := by
  simp [flipJ]

omit [Fintype ι] in
theorem flipJ_of_ne' (j : ι) (x : ι → ℤ × ℤ) {k : ι} (hk : k ≠ j) : flipJ j x k = x k := by
  simp [flipJ, hk]

omit [Fintype ι] in
@[simp] theorem flipJ_of_ne (j : ι) (x : ι → ℤ × ℤ) (i : {i // i ≠ j}) : flipJ j x i = x i :=
  flipJ_of_ne' j x i.2

/-- Replace the component in `U_j` by `⟨π_j x, v⟩ f_j`. -/
def Tv (j : ι) (v : ℤ × ℤ) : (ι → ℤ × ℤ) →ₗ[ℤ] (ι → ℤ × ℤ) where
  toFun x i := if i = j then (0, pr (x j) v) else x i
  map_add' x y := by
    funext i
    by_cases h : i = j <;> simp [h, pr_add_left]
  map_smul' k x := by
    funext i
    by_cases h : i = j <;> simp [h, pr_smul_left, -zsmul_eq_mul]

omit [Fintype ι] in
theorem Tv_self (j : ι) (v : ℤ × ℤ) (x : ι → ℤ × ℤ) : Tv j v x j = (0, pr (x j) v) := by
  simp [Tv]

omit [Fintype ι] in
theorem Tv_of_ne' (j : ι) (v : ℤ × ℤ) (x : ι → ℤ × ℤ) {k : ι} (hk : k ≠ j) :
    Tv j v x k = x k := by
  simp [Tv, hk]

theorem ip_flip (j : ι) (x y : ι → ℤ × ℤ) : ip (flipJ j x) (flipJ j y) = ip x y := by
  simp only [ip]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : i = j <;> simp [flipJ, h]

theorem omega_flip (j : ι) (x y : ι → ℤ × ℤ) :
    omega (flipJ j x) (flipJ j y) = omega x y - 2 * pr (x j) (y j) := by
  simp only [omega]
  rw [Fintype.sum_eq_add_sum_subtype_ne _ j,
    Fintype.sum_eq_add_sum_subtype_ne (fun i => pr (x i) (y i)) j]
  simp only [flipJ_self, flipJ_of_ne]
  simp only [pr]
  ring

/-- The form whose matrix is `Z̃ Z̃ᴴ`. -/
noncomputable def Fc (j : ι) (x y : ι → ℤ × ℤ) : ℂ :=
  (ip x y : ℂ) - 2 * (pr (x j) (y j) : ℂ) * Complex.I

theorem Fc_add_left (j : ι) (x y z : ι → ℤ × ℤ) : Fc j (x + y) z = Fc j x z + Fc j y z := by
  simp only [Fc, ip_add_left, Pi.add_apply, pr_add_left]
  push_cast
  ring

theorem Fc_add_right (j : ι) (x y z : ι → ℤ × ℤ) : Fc j x (y + z) = Fc j x y + Fc j x z := by
  simp only [Fc, ip_add_right, Pi.add_apply, pr_add_right]
  push_cast
  ring

theorem heightSq_flip_eq_det (β : ι → ι → ℤ × ℤ) (h : ∀ i k, omega (β i) (β k) = 0) (j : ι) :
    ((heightSq (fun i => flipJ j (β i)) : ℝ) : ℂ) =
      (of fun r s => Fc j (β r) (β s) : Matrix ι ι ℂ).det := by
  rw [heightSq, normSq_det_eq]
  congr 1
  ext r s
  rw [cMat_mul_conjTranspose, ip_flip, omega_flip, h r s]
  simp only [Fc, of_apply]
  push_cast
  ring

theorem normSq_parallelogram (z w : ℂ) :
    Complex.normSq (Complex.I * z + (-1) * w) + Complex.normSq (-Complex.I * z + (-1) * w) =
      2 * Complex.normSq z + 2 * Complex.normSq w := by
  simp [Complex.normSq_apply]
  ring

/-- **Parallelogram identity** for the `j`-th column. -/
theorem heightSq_add_flip (β : ι → ι → ℤ × ℤ) (j : ι) :
    heightSq β + heightSq (fun i => flipJ j (β i)) =
      2 * heightSq (fun i => Tv j (0, 1) (β i)) + 2 * heightSq (fun i => Tv j (1, 0) (β i)) := by
  have h1 : (cMat β).det = Complex.I * (cMat fun i => Tv j (0, 1) (β i)).det +
      (-1) * (cMat fun i => Tv j (1, 0) (β i)).det := by
    apply det_col_comb _ _ _ j
    · intro i k hk; simp only [cMat, of_apply, Tv_of_ne' _ _ _ hk]
    · intro i k hk; simp only [cMat, of_apply, Tv_of_ne' _ _ _ hk]
    · intro i
      simp only [cMat, of_apply, Tv_self, pr_e, pr_f]
      apply Complex.ext <;> simp [toC]
  have h2 : (cMat fun i => flipJ j (β i)).det =
      -Complex.I * (cMat fun i => Tv j (0, 1) (β i)).det +
        (-1) * (cMat fun i => Tv j (1, 0) (β i)).det := by
    apply det_col_comb _ _ _ j
    · intro i k hk; simp only [cMat, of_apply, Tv_of_ne' _ _ _ hk, flipJ_of_ne' _ _ hk]
    · intro i k hk; simp only [cMat, of_apply, Tv_of_ne' _ _ _ hk, flipJ_of_ne' _ _ hk]
    · intro i
      simp only [cMat, of_apply, Tv_self, pr_e, pr_f, flipJ_self]
      apply Complex.ext <;> simp [toC]
  rw [heightSq, heightSq, heightSq, heightSq, h1, h2]
  exact normSq_parallelogram _ _

end Maps

/-! ### Adapted bases -/

section Adapted

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The inclusion of `N` in `L`. -/
def incN (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) : Nsub L j →ₗ[ℤ] L where
  toFun x := ⟨ext j x 0, x.2⟩
  map_add' a b := Subtype.ext (by
    show ext j ((a : {i // i ≠ j} → ℤ × ℤ) + b) 0 = ext j a 0 + ext j b 0
    rw [← ext_add, add_zero])
  map_smul' k a := Subtype.ext (by
    show ext j (k • (a : {i // i ≠ j} → ℤ × ℤ)) 0 = k • ext j a 0
    rw [← ext_smul, smul_zero])

omit [Fintype ι] in
theorem incN_coe (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) (x : Nsub L j) :
    ((incN L j x : L) : ι → ℤ × ℤ) = ext j x 0 := rfl

/-- `π_j L` is generated by two vectors. -/
theorem exists_generating_pair {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, pr (w₁ j) (w₂ j) ≠ 0 ∧
      ∀ l ∈ L, ∃ m₁ m₂ : ℤ, l j = m₁ • w₁ j + m₂ • w₂ j := by
  obtain ⟨w₁, hw₁, hq, hdiv⟩ := exists_generator (M' := L) (prL j (0, 1))
    (exists_prL_ne_zero hL hi hn j (by simp))
  have hK : ∃ x ∈ Lker L j (0, 1), prL j (1, 0) x ≠ 0 := by
    obtain ⟨a, ha, b, hb, hne⟩ := exists_pr_ne_zero hL hi hn j
    refine ⟨(b j).1 • a - (a j).1 • b,
      mem_Lker.2 ⟨L.sub_mem (L.smul_mem _ ha) (L.smul_mem _ hb), ?_⟩, ?_⟩
    · simp only [pr_e, Pi.sub_apply, Pi.smul_apply, Prod.fst_sub, Prod.smul_fst, smul_eq_mul]
      ring
    · have e : prL j (1, 0) ((b j).1 • a - (a j).1 • b) = pr (a j) (b j) := by
        simp only [prL_apply, pr_f, Pi.sub_apply, Pi.smul_apply, Prod.snd_sub, Prod.smul_snd,
          smul_eq_mul, pr]
        ring
      rw [e]; exact hne
  obtain ⟨w₂, hw₂K, hs, hdiv₂⟩ := exists_generator (M' := Lker L j (0, 1)) (prL j (1, 0)) hK
  obtain ⟨hw₂, hw₂e⟩ := mem_Lker.1 hw₂K
  rw [pr_e] at hw₂e
  rw [prL_apply, pr_e] at hq
  rw [prL_apply, pr_f, neg_ne_zero] at hs
  refine ⟨w₁, hw₁, w₂, hw₂, ?_, fun l hl => ?_⟩
  · rw [pr, hw₂e, mul_zero, sub_zero]
    exact mul_ne_zero hq hs
  · obtain ⟨m₁, hm₁⟩ := hdiv l hl
    simp only [prL_apply, pr_e] at hm₁
    have hl'K : l - m₁ • w₁ ∈ Lker L j (0, 1) := by
      refine mem_Lker.2 ⟨L.sub_mem hl (L.smul_mem _ hw₁), ?_⟩
      simp only [pr_e, Pi.sub_apply, Pi.smul_apply, Prod.fst_sub, Prod.smul_fst, smul_eq_mul]
      linear_combination hm₁
    obtain ⟨m₂, hm₂⟩ := hdiv₂ _ hl'K
    simp only [prL_apply, pr_f, Pi.sub_apply, Pi.smul_apply, Prod.snd_sub, Prod.smul_snd,
      smul_eq_mul] at hm₂
    refine ⟨m₁, m₂, Prod.ext ?_ ?_⟩
    · simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul]
      linear_combination hm₁ - m₂ * hw₂e
    · simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul]
      linear_combination -hm₂

/-- A basis of `L` made of a basis of `N` and two vectors which generate `π_j L`. -/
theorem exists_adapted_basis {ρ : Type*} [Fintype ρ] {L : Submodule ℤ (ι → ℤ × ℤ)} {j : ι}
    (bN : Basis ρ ℤ (Nsub L j)) {w₁ w₂ : ι → ℤ × ℤ} (hw₁ : w₁ ∈ L) (hw₂ : w₂ ∈ L)
    (hd : pr (w₁ j) (w₂ j) ≠ 0)
    (hgen : ∀ l ∈ L, ∃ m₁ m₂ : ℤ, l j = m₁ • w₁ j + m₂ • w₂ j) :
    ∃ γ : Basis (ρ ⊕ Fin 2) ℤ L,
      (∀ r, ((γ (Sum.inl r) : L) : ι → ℤ × ℤ) = ext j (bN r) 0) ∧
      ∀ s, ((γ (Sum.inr s) : L) : ι → ℤ × ℤ) = ![w₁, w₂] s := by
  classical
  let g : ρ ⊕ Fin 2 → L := Sum.elim (fun r => incN L j (bN r)) ![⟨w₁, hw₁⟩, ⟨w₂, hw₂⟩]
  have hgl : ∀ r, g (Sum.inl r) = incN L j (bN r) := fun r => rfl
  have hg0 : g (Sum.inr 0) = ⟨w₁, hw₁⟩ := rfl
  have hg1 : g (Sum.inr 1) = ⟨w₂, hw₂⟩ := rfl
  have hli : LinearIndependent ℤ g := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    rw [Fintype.sum_sum_type, Fin.sum_univ_two] at hc
    have hV := congrArg L.subtype hc
    simp only [map_add, map_sum, map_smul, map_zero, Submodule.subtype_apply, hgl, hg0, hg1,
      incN_coe] at hV
    have hj := congrFun hV j
    simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, ext_self, smul_zero,
      Finset.sum_const_zero, zero_add, Pi.zero_apply] at hj
    have h0 : c (Sum.inr 0) = 0 := by
      have := congrArg (fun z => pr z (w₂ j)) hj
      simp only [pr_add_left, pr_smul_left, pr_self, mul_zero, add_zero, pr_zero_left] at this
      exact (mul_eq_zero.1 this).resolve_right hd
    have h1 : c (Sum.inr 1) = 0 := by
      have := congrArg (fun z => pr (w₁ j) z) hj
      simp only [pr_add_right, pr_smul_right, pr_self, mul_zero, zero_add, pr_zero_right] at this
      exact (mul_eq_zero.1 this).resolve_right hd
    rw [h0, h1, zero_smul, zero_smul, add_zero, add_zero] at hV
    have hdrop := congrArg (dropL j) hV
    simp only [map_sum, map_smul, map_zero, dropL_apply, drop_ext] at hdrop
    have hN : ∑ r, c (Sum.inl r) • bN r = 0 := by
      apply (Nsub L j).injective_subtype
      simp only [map_sum, map_smul, map_zero, Submodule.subtype_apply]
      exact hdrop
    have hc' := Fintype.linearIndependent_iff.1 bN.linearIndependent (fun r => c (Sum.inl r)) hN
    rintro (r | s)
    · exact hc' r
    · fin_cases s
      · exact h0
      · exact h1
  have hsp : ⊤ ≤ Submodule.span ℤ (Set.range g) := by
    rintro x -
    obtain ⟨m₁, m₂, hm⟩ := hgen x x.2
    have hyL : (x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂ ∈ L :=
      L.sub_mem (L.sub_mem x.2 (L.smul_mem _ hw₁)) (L.smul_mem _ hw₂)
    have hyj : ((x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂) j = 0 := by
      simp only [Pi.sub_apply, Pi.smul_apply, hm]; abel
    have hye : ext j (drop j ((x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂)) 0 =
        (x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂ := by
      have := sub_ext_drop j ((x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂)
      rw [hyj, Pi.single_zero, sub_eq_zero] at this
      exact this.symm
    have hyN : drop j ((x : ι → ℤ × ℤ) - m₁ • w₁ - m₂ • w₂) ∈ Nsub L j := by
      rw [mem_Nsub, hye]; exact hyL
    have hrep := bN.sum_repr ⟨_, hyN⟩
    have hx : x = incN L j ⟨_, hyN⟩ + m₁ • g (Sum.inr 0) + m₂ • g (Sum.inr 1) := by
      apply Subtype.ext
      simp only [Submodule.coe_add, Submodule.coe_smul, hg0, hg1, incN_coe, hye]
      abel
    rw [hx, ← hrep, map_sum]
    refine add_mem (add_mem (Submodule.sum_mem _ fun r _ => ?_)
      (Submodule.smul_mem _ _ (Submodule.subset_span ⟨_, rfl⟩)))
      (Submodule.smul_mem _ _ (Submodule.subset_span ⟨_, rfl⟩))
    rw [map_smul]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨Sum.inl r, rfl⟩)
  refine ⟨Basis.mk hli hsp, fun r => ?_, fun s => ?_⟩
  · rw [Basis.mk_apply]; rfl
  · rw [Basis.mk_apply]
    fin_cases s <;> rfl

end Adapted

/-! ### The three parts of the lemma -/

section Main

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- `|A|² ≥ H(L_v)²`: the determinant with the `j`-th column replaced by `⟨π_j ·, v⟩`. -/
theorem heightSq_Tv_ge {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0)
    (β : Basis ι ℤ L) (βv : Basis {i // i ≠ j} ℤ (Lv L j v)) :
    heightSq (fun i => (βv i : {i // i ≠ j} → ℤ × ℤ)) ≤
        heightSq (fun i => Tv j v (β i : ι → ℤ × ℤ)) ∧
      1 ≤ heightSq (fun i => Tv j v (β i : ι → ℤ × ℤ)) := by
  classical
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  have hLv := Lv_isPrimLagrangian hL hi hn j hv
  obtain ⟨u, hu, hq, hdiv⟩ := exists_generator (M' := L) (prL j v)
    (exists_prL_ne_zero hL hi hn j hv)
  have hcard : Fintype.card (Module.Free.ChooseBasisIndex ℤ (Lker L j v)) =
      Fintype.card {i // i ≠ j} := by
    rw [← Module.finrank_eq_card_chooseBasisIndex, finrank_Lker hL hi hn j hv]
  obtain ⟨bK, -⟩ : ∃ _ : Basis {i // i ≠ j} ℤ (Lker L j v), True :=
    ⟨(Module.Free.chooseBasis ℤ (Lker L j v)).reindex (Fintype.equivOfCardEq hcard), trivial⟩
  have hbK1 : ∀ i, ((bK i : Lker L j v) : ι → ℤ × ℤ) ∈ L := fun i => (mem_Lker.1 (bK i).2).1
  have hbK2 : ∀ i, pr (((bK i : Lker L j v) : ι → ℤ × ℤ) j) v = 0 :=
    fun i => (mem_Lker.1 (bK i).2).2
  obtain ⟨g, hgj, hgne⟩ : ∃ g : ι → L, g j = ⟨u, hu⟩ ∧
      ∀ i : {i // i ≠ j}, g i = ⟨bK i, hbK1 i⟩ :=
    ⟨fun i => if h : i = j then ⟨u, hu⟩ else ⟨bK ⟨i, h⟩, hbK1 _⟩, dif_pos rfl,
      fun i => dif_neg i.2⟩
  have hli : LinearIndependent ℤ g := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    rw [Fintype.sum_eq_add_sum_subtype_ne _ j] at hc
    have hV := congrArg L.subtype hc
    simp only [map_add, map_sum, map_smul, map_zero, Submodule.subtype_apply, hgj, hgne] at hV
    have hφ := congrArg (prL j v) hV
    simp only [map_add, map_sum, map_smul, map_zero, prL_apply, hbK2, mul_zero,
      Finset.sum_const_zero, add_zero, smul_eq_mul] at hφ
    have hcj : c j = 0 := (mul_eq_zero.1 hφ).resolve_right hq
    rw [hcj, zero_smul, zero_add] at hV
    have hN : ∑ i : {i // i ≠ j}, c (i : ι) • bK i = 0 := by
      apply (Lker L j v).injective_subtype
      simp only [map_sum, map_smul, map_zero, Submodule.subtype_apply]
      exact hV
    have hc' := Fintype.linearIndependent_iff.1 bK.linearIndependent (fun i => c i) hN
    intro i
    by_cases h : i = j
    · rw [h]; exact hcj
    · exact hc' ⟨i, h⟩
  have hsp : ⊤ ≤ Submodule.span ℤ (Set.range g) := by
    rintro x -
    obtain ⟨m, hm⟩ := hdiv x x.2
    have hyK : (x : ι → ℤ × ℤ) - m • u ∈ Lker L j v := by
      refine mem_Lker.2 ⟨L.sub_mem x.2 (L.smul_mem _ hu), ?_⟩
      show prL j v ((x : ι → ℤ × ℤ) - m • u) = 0
      rw [map_sub, LinearMap.map_smul, hm, smul_eq_mul]; ring
    have hrep := bK.sum_repr ⟨_, hyK⟩
    have h2 := congrArg (Lker L j v).subtype hrep
    simp only [map_sum, map_smul, Submodule.subtype_apply] at h2
    have hx : x = m • g j + ∑ i : {i // i ≠ j}, bK.repr ⟨_, hyK⟩ i • g i := by
      apply L.injective_subtype
      simp only [map_add, map_sum, map_smul, Submodule.subtype_apply, hgj, hgne]
      rw [h2]; abel
    rw [hx]
    exact add_mem (Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩))
      (Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩))
  obtain ⟨γ, hγ⟩ : ∃ γ : Basis ι ℤ L, ∀ i, γ i = g i :=
    ⟨Basis.mk hli hsp, Basis.mk_apply hli hsp⟩
  have hγj : ((γ j : L) : ι → ℤ × ℤ) = u := by rw [hγ, hgj]
  have hγne : ∀ i : {i // i ≠ j}, ((γ i : L) : ι → ℤ × ℤ) = bK i := by
    intro i
    rw [hγ, hgne]
  have h5 : heightSq (fun i => Tv j v (β i : ι → ℤ × ℤ)) =
      heightSq (fun i => Tv j v (γ i : ι → ℤ × ℤ)) :=
    heightSq_basis_T ((Tv j v).comp L.subtype) γ β
  have hcol : ∀ i, i ≠ j → cMat (fun i => Tv j v (γ i : ι → ℤ × ℤ)) i j = 0 := by
    intro i hi
    have := hγne ⟨i, hi⟩
    simp only at this
    simp only [cMat, of_apply, Tv_self, this, hbK2]
    rw [toC_snd]; simp
  have hjj : cMat (fun i => Tv j v (γ i : ι → ℤ × ℤ)) j j = ((prL j v u : ℤ) : ℂ) := by
    simp only [cMat, of_apply, Tv_self, hγj, toC_snd, prL_apply]
  have hsub : (cMat (fun i => Tv j v (γ i : ι → ℤ × ℤ))).submatrix
      (Subtype.val : {i // i ≠ j} → ι) Subtype.val =
      cMat (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) := by
    ext i k
    simp only [submatrix_apply, cMat, of_apply, Tv_of_ne' _ _ _ k.2, hγne, drop]
  have h6 : heightSq (fun i => Tv j v (γ i : ι → ℤ × ℤ)) = ((prL j v u : ℤ) : ℝ) ^ 2 *
      heightSq (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) := by
    rw [heightSq, det_eq_mul_det_of_col _ j hcol, map_mul, hjj, hsub, Complex.normSq_intCast,
      heightSq, sq]
  obtain ⟨x, hx⟩ : ∃ x : {i // i ≠ j} → Lv L j v, ∀ i,
      ((x i : Lv L j v) : {i // i ≠ j} → ℤ × ℤ) = drop j ((bK i : Lker L j v) : ι → ℤ × ℤ) :=
    ⟨fun i => ⟨drop j (bK i), drop_mem_Lv hv (bK i).2⟩, fun i => rfl⟩
  have h7 : heightSq (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) =
      ((reprMat βv x).det : ℝ) ^ 2 *
        heightSq (fun i => (βv i : {i // i ≠ j} → ℤ × ℤ)) := by
    have h := heightSq_family βv (Lv L j v).subtype x
    simp only [Submodule.subtype_apply, hx] at h
    exact h
  have h8 : 1 ≤ heightSq
      (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) := by
    have hiso : ∀ i k, omega (drop j ((bK i : Lker L j v) : ι → ℤ × ℤ))
        (drop j ((bK k : Lker L j v) : ι → ℤ × ℤ)) = 0 :=
      fun i k => by
        rw [← hx i, ← hx k]
        exact Lv_isotropic hL.isotropic j v _ (x i).2 _ (x k).2
    rw [heightSq_eq_gram_det _ hiso, gram_eq_gramG]
    have hLI : LinearIndependent ℤ
        (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) := by
      rw [Fintype.linearIndependent_iff]
      intro c hc
      have hmem : ∑ i, c i • ((bK i : Lker L j v) : ι → ℤ × ℤ) ∈ L :=
        Submodule.sum_mem _ fun i _ => L.smul_mem _ (hbK1 i)
      have hdz : drop j (∑ i, c i • ((bK i : Lker L j v) : ι → ℤ × ℤ)) = 0 := by
        have := map_sum (dropL j) (fun i => c i • ((bK i : Lker L j v) : ι → ℤ × ℤ))
          Finset.univ
        simp only [map_smul, dropL_apply] at this
        rw [this]; exact hc
      have hz := eq_zero_of_drop_eq_zero hL hi hmem hdz
      have hN : ∑ i, c i • bK i = 0 := by
        apply (Lker L j v).injective_subtype
        simp only [map_sum, map_smul, map_zero, Submodule.subtype_apply]
        exact hz
      exact Fintype.linearIndependent_iff.1 bK.linearIndependent c hN
    have hpos := Int.add_one_le_iff.2 (gramG_det_pos _ hLI)
    rw [zero_add] at hpos
    exact_mod_cast hpos
  have hH := one_le_heightSq hLv βv
  have ht : (1 : ℝ) ≤ ((reprMat βv x).det : ℝ) ^ 2 := by
    have ht0 : (reprMat βv x).det ≠ 0 := by
      intro h0
      rw [h7, h0] at h8
      norm_num at h8
    have : (0 : ℤ) < (reprMat βv x).det ^ 2 := by positivity
    have h1 : (1 : ℤ) ≤ (reprMat βv x).det ^ 2 := by linarith
    exact_mod_cast h1
  have hq2 : (1 : ℝ) ≤ ((prL j v u : ℤ) : ℝ) ^ 2 := by
    have : (0 : ℤ) < (prL j v u) ^ 2 := by positivity
    have h1 : (1 : ℤ) ≤ (prL j v u) ^ 2 := by linarith
    exact_mod_cast h1
  have hX : heightSq (fun i => (βv i : {i // i ≠ j} → ℤ × ℤ)) ≤ heightSq
      (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) := by
    rw [h7]
    nlinarith [mul_nonneg (sub_nonneg.2 ht) (zero_le_one.trans hH)]
  have ha : heightSq (fun i : {i // i ≠ j} => drop j ((bK i : Lker L j v) : ι → ℤ × ℤ)) ≤
      heightSq (fun i => Tv j v (β i : ι → ℤ × ℤ)) := by
    rw [h5, h6]
    nlinarith [mul_nonneg (sub_nonneg.2 hq2) (zero_le_one.trans h8)]
  exact ⟨hX.trans ha, h8.trans ha⟩

/-- `|det Z|² - |det Z̃|² = 4 d² covol(N)²`. -/
theorem heightSq_sub_flip {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) (β : Basis ι ℤ L) :
    ∃ d : ℤ, d ≠ 0 ∧ heightSq (fun i => (β i : ι → ℤ × ℤ)) -
      heightSq (fun i => flipJ j (β i : ι → ℤ × ℤ)) =
        4 * (d : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ) := by
  classical
  obtain ⟨w₁, hw₁, w₂, hw₂, hd, hgen⟩ := exists_generating_pair hL hi hn j
  let bN := Module.Free.chooseBasis ℤ (Nsub L j)
  obtain ⟨γ, hγl, hγr⟩ := exists_adapted_basis bN hw₁ hw₂ hd hgen
  refine ⟨pr (w₁ j) (w₂ j), hd, ?_⟩
  let A : Matrix _ _ ℂ := of fun r s =>
    ((ip ((bN r : Nsub L j) : {i // i ≠ j} → ℤ × ℤ) (bN s) : ℤ) : ℂ)
  let B : Matrix _ (Fin 2) ℂ := of fun r s =>
    ((ip ((γ (Sum.inl r) : L) : ι → ℤ × ℤ) (γ (Sum.inr s)) : ℤ) : ℂ)
  let D : Matrix (Fin 2) (Fin 2) ℂ := of fun s t =>
    ((ip ((γ (Sum.inr s) : L) : ι → ℤ × ℤ) (γ (Sum.inr t)) : ℤ) : ℂ)
  let t : ℂ := 2 * ((pr (w₁ j) (w₂ j) : ℤ) : ℂ) * Complex.I
  have hG : (of fun r s => ((ip ((γ r : L) : ι → ℤ × ℤ) (γ s) : ℤ) : ℂ)) =
      fromBlocks A B Bᵀ D := by
    ext (r | r) (s | s)
    · simp only [of_apply, fromBlocks_apply₁₁, A, hγl, ip_ext]
      simp
    · simp only [of_apply, fromBlocks_apply₁₂, B]
    · simp only [of_apply, fromBlocks_apply₂₁, transpose_apply, B]
      rw [ip_comm]
    · simp only [of_apply, fromBlocks_apply₂₂, D]
  have hj0 : ∀ r, ((γ (Sum.inl r) : L) : ι → ℤ × ℤ) j = 0 := fun r => by
    rw [hγl, ext_self]
  have hFe : ∀ r s, Fc j (γ r) (γ s) = fromBlocks A B Bᵀ D r s -
      2 * ((pr (((γ r : L) : ι → ℤ × ℤ) j) (((γ s : L) : ι → ℤ × ℤ) j) : ℤ) : ℂ) *
        Complex.I := fun r s => by
    rw [← hG]; rfl
  have hF : (of fun r s => Fc j (γ r) (γ s)) =
      fromBlocks A B Bᵀ (D - !![0, t; -t, 0]) := by
    ext (r | r) (s | s)
    · rw [of_apply, hFe, hj0, pr_zero_left]; simp
    · rw [of_apply, hFe, hj0, pr_zero_left]; simp
    · rw [of_apply, hFe, hj0, pr_zero_right]; simp
    · rw [of_apply, hFe, hγr, hγr]
      have hd' : pr (w₂ j) (w₁ j) = -pr (w₁ j) (w₂ j) := pr_comm _ _
      fin_cases r <;> fin_cases s <;> simp [t, hd']
  have hA : Aᵀ = A := by
    ext r s
    simp only [transpose_apply, A, of_apply]
    rw [ip_comm]
  have hD : Dᵀ = D := by
    ext r s
    simp only [transpose_apply, D, of_apply]
    rw [ip_comm]
  have hdetA : A.det = ((covolSq (Nsub L j) : ℤ) : ℂ) := by
    have : A = (gramG fun r => ((bN r : Nsub L j) : {i // i ≠ j} → ℤ × ℤ)).map
        (Int.castRingHom ℂ) := by
      ext r s
      simp [A, gramG_apply]
    rw [this, ← RingHom.mapMatrix_apply, ← RingHom.map_det, covolSq_eq bN]
    simp
  have hdetA0 : A.det ≠ 0 := by
    rw [hdetA]
    exact_mod_cast (covolSq_pos (Nsub L j)).ne'
  have hH : ((heightSq (fun i => (β i : ι → ℤ × ℤ)) : ℝ) : ℂ) = (fromBlocks A B Bᵀ D).det := by
    rw [← hG, heightSq_eq_covolSq hL β, covolSq_eq γ]
    have : (of fun r s => ((ip ((γ r : L) : ι → ℤ × ℤ) (γ s) : ℤ) : ℂ)) =
        (gramG fun r => ((γ r : L) : ι → ℤ × ℤ)).map (Int.castRingHom ℂ) := by
      ext r s
      simp [gramG_apply]
    rw [this, ← RingHom.mapMatrix_apply, ← RingHom.map_det]
    simp
  have hc : ((heightSq (fun i => flipJ j (β i : ι → ℤ × ℤ)) : ℝ) : ℂ) =
      (fromBlocks A B Bᵀ (D - !![0, t; -t, 0])).det := by
    rw [heightSq_flip_eq_det _ (fun i k => hL.isotropic _ (β i).2 _ (β k).2) j, ← hF]
    exact biadd_det_eq (fun x y : L => Fc j x y)
      (fun x y z => by simp only [Submodule.coe_add]; exact Fc_add_left j _ _ _)
      (fun x y z => by simp only [Submodule.coe_add]; exact Fc_add_right j _ _ _) β γ
  have key := det_sub_det_block A B D hA hD hdetA0 t
  have hfin : ((heightSq (fun i => (β i : ι → ℤ × ℤ)) -
      heightSq (fun i => flipJ j (β i : ι → ℤ × ℤ)) : ℝ) : ℂ) =
      ((4 * ((pr (w₁ j) (w₂ j) : ℤ) : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ) : ℝ) : ℂ) := by
    push_cast
    rw [hH, hc, key, hdetA]
    simp only [t]
    rw [mul_pow, mul_pow, Complex.I_sq]
    ring
  exact_mod_cast hfin

/-- **Lemma `n5l2` (height and reductions).** -/
theorem heightSq_split {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) (β : Basis ι ℤ L)
    (βf : Basis {i // i ≠ j} ℤ (Lv L j (0, 1))) (βe : Basis {i // i ≠ j} ℤ (Lv L j (1, 0))) :
    ∃ a b : ℝ, ∃ d : ℤ, d ≠ 0 ∧
      heightSq (fun i => (β i : ι → ℤ × ℤ)) =
        a + b + 2 * (d : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ) ∧
      heightSq (fun i => (βf i : {i // i ≠ j} → ℤ × ℤ)) ≤ a ∧
      heightSq (fun i => (βe i : {i // i ≠ j} → ℤ × ℤ)) ≤ b ∧
      1 ≤ a ∧ 1 ≤ b ∧
      4 * ((d : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ)) ≤ heightSq (fun i => (β i : ι → ℤ × ℤ)) := by
  have hI := heightSq_add_flip (fun i => (β i : ι → ℤ × ℤ)) j
  obtain ⟨d, hd, hIII⟩ := heightSq_sub_flip hL hi hn j β
  obtain ⟨hf1, hf2⟩ := heightSq_Tv_ge hL hi hn j (v := (0, 1)) (by simp) β βf
  obtain ⟨he1, he2⟩ := heightSq_Tv_ge hL hi hn j (v := (1, 0)) (by simp) β βe
  have hc : 0 ≤ heightSq (fun i => flipJ j (β i : ι → ℤ × ℤ)) := Complex.normSq_nonneg _
  refine ⟨_, _, d, hd, ?_, hf1, he1, hf2, he2, ?_⟩ <;> linarith

end Main

end NarainLattice
