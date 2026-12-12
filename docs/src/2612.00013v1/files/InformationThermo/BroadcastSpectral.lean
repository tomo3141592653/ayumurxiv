import InformationThermo.BroadcastDilation
import Mathlib.Analysis.Matrix.Order

open scoped BigOperators Matrix ComplexConjugate ComplexOrder MatrixOrder

/-! # Constructing aligned purifications for positive definite mixed inputs -/

namespace InformationThermo

open Matrix Unitary

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The positive relative amplitude exists for each positive definite pair. -/
theorem exists_positive_relative_amplitude {ρ σ : Matrix ι ι ℂ}
    (hρ : ρ.PosDef) (hσ : σ.PosDef) :
    ∃ M : Matrix ι ι ℂ, M.PosDef ∧ M * σ * M = ρ := by
  let S := CFC.sqrt σ
  have hSn : 0 ≤ S := CFC.sqrt_nonneg σ
  have hSh : Sᴴ = S := hSn.posSemidef.isHermitian.eq
  have hSu : IsUnit S := (CFC.isUnit_sqrt_iff σ hσ.posSemidef.nonneg).mpr hσ.isUnit
  have hdet : IsUnit S.det := (Matrix.isUnit_iff_isUnit_det S).mp hSu
  have hsquare : S * S = σ := CFC.sqrt_mul_sqrt_self σ hσ.posSemidef.nonneg
  have hmid : (S * ρ * S).PosDef := by
    have h := hρ.conjTranspose_mul_mul_same (Matrix.mulVec_injective_of_isUnit hSu)
    rwa [hSh] at h
  let D := CFC.sqrt (S * ρ * S)
  have hd : D.PosDef := (hmid.isStrictlyPositive.sqrt _).posDef
  have hd2 : D * D = S * ρ * S :=
    CFC.sqrt_mul_sqrt_self _ hmid.posSemidef.nonneg
  have hSinv : (S⁻¹)ᴴ = S⁻¹ :=
    (show S.IsHermitian from hSh).inv.eq
  have hSinvu : IsUnit (S⁻¹) := Matrix.isUnit_nonsing_inv_iff.mpr hSu
  refine ⟨S⁻¹ * D * S⁻¹, ?_, ?_⟩
  · have h := hd.conjTranspose_mul_mul_same (Matrix.mulVec_injective_of_isUnit hSinvu)
    rwa [hSinv] at h
  · have hl := S.nonsing_inv_mul hdet
    have hr := S.mul_nonsing_inv hdet
    calc
      _ = S⁻¹ * D * (S⁻¹ * S) * (S * S⁻¹) * D * S⁻¹ := by
        rw [← hsquare]
        noncomm_ring
      _ = S⁻¹ * (D * D) * S⁻¹ := by simp only [hl, hr, mul_one, mul_assoc]
      _ = (S⁻¹ * S) * ρ * (S * S⁻¹) := by rw [hd2]; noncomm_ring
      _ = ρ := by rw [hl, hr, one_mul, mul_one]

/-- View the entries of a square factor as coefficients of a purification. -/
noncomputable def matrixAmplitude (A : Matrix ι ι ℂ) : EuclideanSpace ℂ (ι × ι) :=
  WithLp.toLp 2 (fun z => A z.1 z.2)

theorem gram_matrixAmplitude (A : Matrix ι ι ℂ) :
    gram (row (matrixAmplitude A)) = A * Aᴴ := by
  ext i j
  simp only [gram, PiLp.inner_apply, RCLike.inner_apply, Matrix.mul_apply,
    Matrix.conjTranspose_apply, row, matrixAmplitude]
  rfl

theorem diagonal_amplitudes (μ : ι → ℝ) (A : Matrix ι ι ℂ) (i : ι) :
    row (matrixAmplitude (Matrix.diagonal (fun j => (μ j : ℂ)) * A)) i =
      μ i • row (matrixAmplitude A) i := by
  ext k
  change (Matrix.diagonal (fun j => (μ j : ℂ)) * A) i k =
    (μ i : ℂ) * A i k
  rw [Matrix.diagonal_mul]

/-- The operational interface for a broadcast device, available in any
common matrix basis. A dilation has the same reduced outputs for every
purification of either one of the two given density matrices. -/
def BroadcastsPairInBases (ρ σ : Matrix ι ι ℂ) (env : Type*) [Fintype env] : Prop :=
  ∀ U : unitary (Matrix ι ι ℂ),
    ∃ V : EuclideanSpace ℂ (ι × ι) →ₗᵢ[ℂ] Output ι env,
      ∀ x : EuclideanSpace ℂ (ι × ι),
        gram (row x) = conjStarAlgAut ℂ _ U ρ ∨
        gram (row x) = conjStarAlgAut ℂ _ U σ → Broadcasts x (V x)

/-- On full support the square-root and spectral steps are checked as well
as the isometry obstruction. No commutation or equality of amplitudes is
supplied as an input. -/
theorem no_broadcast_posDef {env : Type*} [Fintype env] {ρ σ : Matrix ι ι ℂ}
    (hρ : ρ.PosDef) (hσ : σ.PosDef) (hB : BroadcastsPairInBases ρ σ env) : Commute ρ σ := by
  obtain ⟨M, hM, hrel⟩ := exists_positive_relative_amplitude hρ hσ
  let U := star hM.isHermitian.eigenvectorUnitary
  let R := conjStarAlgAut ℂ (Matrix ι ι ℂ) U
  let μ := hM.isHermitian.eigenvalues
  let D := Matrix.diagonal (fun i => (μ i : ℂ))
  have hdiag : R M = D := hM.isHermitian.conjStarAlgAut_star_eigenvectorUnitary
  have hdherm : Dᴴ = D := by
    ext i j
    by_cases h : i = j
    · subst j
      simp [D, Matrix.conjTranspose_apply]
    · simp [D, Matrix.conjTranspose_apply, Matrix.diagonal_apply_ne _ h,
        Matrix.diagonal_apply_ne _ (show j ≠ i from fun hh => h hh.symm)]
  have hconj : D * R σ * D = R ρ := by
    rw [← hdiag, ← map_mul, ← map_mul, hrel]
  let S := CFC.sqrt σ
  let A := R S
  have hSh : Sᴴ = S := (CFC.sqrt_nonneg σ).posSemidef.isHermitian.eq
  have hAh : Aᴴ = A := by
    change star (R S) = R S
    rw [← map_star, show star S = S from hSh]
  have hA2 : A * A = R σ := by
    rw [show A = R S from rfl, ← map_mul]
    congr 1
    exact CFC.sqrt_mul_sqrt_self σ hσ.posSemidef.nonneg
  let x := matrixAmplitude (D * A)
  let y := matrixAmplitude A
  have hy : gram (row y) = R σ := by rw [gram_matrixAmplitude, hAh, hA2]
  have hx : gram (row x) = R ρ := by
    rw [gram_matrixAmplitude, Matrix.conjTranspose_mul, hdherm, hAh]
    calc
      _ = D * (A * A) * D := by noncomm_ring
      _ = R ρ := by rw [hA2, hconj]
  obtain ⟨V, hV⟩ := hB U
  have hc := no_broadcast_dilation V x y μ hM.eigenvalues_pos
    (diagonal_amplitudes μ A) (hV x (Or.inl hx)) (hV y (Or.inr hy))
  rw [hx, hy] at hc
  show ρ * σ = σ * ρ
  apply R.injective
  change R (ρ * σ) = R (σ * ρ)
  rw [map_mul, map_mul]
  exact hc.eq

/-- A single pair of linear marginal channels in each common basis, with
a shared isometry realizing those marginals on purifications. -/
def LinearBroadcastDevice (ρ σ : Matrix ι ι ℂ) (env : Type*) [Fintype env] : Prop :=
  ∀ U : unitary (Matrix ι ι ℂ),
    ∃ (V : EuclideanSpace ℂ (ι × ι) →ₗᵢ[ℂ] Output ι env)
      (L R : Matrix ι ι ℂ →ₗ[ℂ] Matrix ι ι ℂ),
      let C := conjStarAlgAut ℂ _ U
      L (C ρ) = C ρ ∧ R (C ρ) = C ρ ∧ L (C σ) = C σ ∧ R (C σ) = C σ ∧
        ∀ x : EuclideanSpace ℂ (ι × ι),
          (∀ i k, (∑ j, inner ℂ (cell (V x) k j) (cell (V x) i j)) =
            L (gram (row x)) i k) ∧
          (∀ j k, (∑ i, inner ℂ (cell (V x) i k) (cell (V x) i j)) =
            R (gram (row x)) j k)

/-- The no-broadcasting conclusion allows singular inputs whenever their
combined support is the entire space in the coordinates used. -/
theorem no_broadcast_on_combined_support {env : Type*} [Fintype env]
    {ρ σ : Matrix ι ι ℂ} (hρ : ρ.PosSemidef) (hσ : σ.PosSemidef)
    (hsupport : (ρ + σ).PosDef) (hB : LinearBroadcastDevice ρ σ env) : Commute ρ σ := by
  have h₀ : (ρ + ρ + σ).PosDef := by
    rw [add_assoc]
    exact Matrix.PosDef.posSemidef_add hρ hsupport
  have h₁ : (ρ + σ + σ).PosDef := hsupport.add_posSemidef hσ
  apply commute_of_opposite_mixtures
  apply no_broadcast_posDef (env := env) h₀ h₁
  intro U
  obtain ⟨V, L, R, hLρ, hRρ, hLσ, hRσ, hV⟩ := hB U
  refine ⟨V, fun x hx => ?_⟩
  have hL : L (gram (row x)) = gram (row x) := by
    rcases hx with hx | hx <;> rw [hx] <;> simp only [map_add, hLρ, hLσ]
  have hR : R (gram (row x)) = gram (row x) := by
    rcases hx with hx | hx <;> rw [hx] <;> simp only [map_add, hRρ, hRσ]
  obtain ⟨hl, hr⟩ := hV x
  constructor
  · intro i k
    rw [hl, hL]
  · intro j k
    rw [hr, hR]

end InformationThermo
