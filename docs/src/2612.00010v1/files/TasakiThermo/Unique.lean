import TasakiThermo.Principle

/-!
# エントロピーの一意性（Lieb–Yngvason Theorem 2.3）

`a ≺≺ b` となる状態があるとき、エントロピーは `S' = α S + β · size`（`α > 0`）の違いを除いて一意。
-/

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] {L : LYSpace V}

lemma IsEntropy.eq_of_equiv {S : V → ℝ} (E : L.IsEntropy S) {x y : V} (hx : x ∈ L.C)
    (hy : y ∈ L.C) (h₁ : L.rel x y) (h₂ : L.rel y x) : S x = S y :=
  le_antisymm ((E.rel_iff x hx y hy).1 h₁).2 ((E.rel_iff y hy x hx).1 h₂).2

lemma IsEntropy.equiv_of_eq {S : V → ℝ} (E : L.IsEntropy S) {x y : V} (hx : x ∈ L.C)
    (hy : y ∈ L.C) (hs : L.size x = L.size y) (h : S x = S y) : L.rel x y ∧ L.rel y x :=
  ⟨(E.rel_iff x hx y hy).2 ⟨hs, h.le⟩, (E.rel_iff y hy x hx).2 ⟨hs.symm, h.ge⟩⟩

/-- 一方のエントロピーで同値な状態は、他方のエントロピーでも同じ値を持つ。 -/
lemma IsEntropy.transfer {S S' : V → ℝ} (E : L.IsEntropy S) (E' : L.IsEntropy S') {x y : V}
    (hx : x ∈ L.C) (hy : y ∈ L.C) (hs : L.size x = L.size y) (h : S x = S y) :
    S' x = S' y := by
  obtain ⟨h₁, h₂⟩ := E.equiv_of_eq hx hy hs h
  exact E'.eq_of_equiv hx hy h₁ h₂

/-- 基準点を大きさ 1 に正規化する。 -/
lemma IsRef.normalize {a b : V} (R : L.IsRef a b) :
    ∃ a₀ b₀ : V, L.IsRef a₀ b₀ ∧ L.size a₀ = 1 ∧ L.size b₀ = 1 := by
  have hsa : 0 < L.size a := L.size_pos R.ha
  have hsab : L.size a = L.size b := L.rel_size R.hab
  have hsb : 0 < L.size b := hsab ▸ hsa
  refine ⟨(L.size a)⁻¹ • a, (L.size b)⁻¹ • b, ⟨L.C_smul (inv_pos.2 hsa) R.ha,
    L.C_smul (inv_pos.2 hsb) R.hb, ?_, ?_⟩, ?_, ?_⟩
  · rw [← hsab]; exact L.rel_smul (inv_pos.2 hsa) R.hab
  · intro h
    have := L.rel_smul hsa h
    rw [smul_smul, smul_smul, ← hsab, mul_inv_cancel₀ hsa.ne', one_smul, one_smul] at this
    exact R.hba this
  · rw [map_smul, smul_eq_mul, inv_mul_cancel₀ hsa.ne']
  · rw [map_smul, smul_eq_mul, inv_mul_cancel₀ hsb.ne']

/-- **一意性**: 基準点があれば、エントロピーは `α S + β · size` の違いを除いて一意。 -/
theorem IsEntropy.unique {S S' : V → ℝ} (E : L.IsEntropy S) (E' : L.IsEntropy S') {a b : V}
    (R : L.IsRef a b) : ∃ α β : ℝ, 0 < α ∧ ∀ x ∈ L.C, S' x = α * S x + β * L.size x := by
  obtain ⟨a₀, b₀, R0, h1a, h1b⟩ := R.normalize
  have hlt : ∀ T : V → ℝ, L.IsEntropy T → T a₀ < T b₀ := fun T ET => by
    by_contra hle
    push_neg at hle
    exact R0.hba ((ET.rel_iff b₀ R0.hb a₀ R0.ha).2 ⟨by rw [h1a, h1b], hle⟩)
  have hσ := hlt S E
  have hσ' := hlt S' E'
  set σ := S a₀
  set τ := S b₀
  set σ' := S' a₀
  set τ' := S' b₀
  have hτσ : τ - σ ≠ 0 := (sub_pos.2 hσ).ne'
  refine ⟨(τ' - σ') / (τ - σ), σ' - (τ' - σ') / (τ - σ) * σ, div_pos (sub_pos.2 hσ') (sub_pos.2 hσ), ?_⟩
  intro x hx
  set s := L.size x with hs
  set q := (S x - s * σ) / (τ - σ) with hq
  have hq' : q * (τ - σ) = S x - s * σ := div_mul_cancel₀ _ hτσ
  set p := s - q with hp
  set r := |p| + 1 with hr
  set r' := |q| + 1 with hr'
  have hrpos : 0 < r := by positivity
  have hr'pos : 0 < r' := by positivity
  have hp'pos : 0 < p + r := by linarith [neg_abs_le p]
  have hq'pos : 0 < q + r' := by linarith [neg_abs_le q]
  have hyC : x + r • a₀ + r' • b₀ ∈ L.C :=
    L.C_add (L.C_add hx (L.C_smul hrpos R0.ha)) (L.C_smul hr'pos R0.hb)
  have hzC : (p + r) • a₀ + (q + r') • b₀ ∈ L.C :=
    L.C_add (L.C_smul hp'pos R0.ha) (L.C_smul hq'pos R0.hb)
  have hsize : L.size (x + r • a₀ + r' • b₀) = L.size ((p + r) • a₀ + (q + r') • b₀) := by
    simp only [map_add, map_smul, smul_eq_mul, h1a, h1b]
    rw [← hs]; linarith
  have hxa : x + r • a₀ ∈ L.C := L.C_add hx (L.C_smul hrpos R0.ha)
  have hSy : ∀ T : V → ℝ, L.IsEntropy T →
      T (x + r • a₀ + r' • b₀) = T x + r * T a₀ + r' * T b₀ := fun T ET => by
    rw [ET.add _ hxa _ (L.C_smul hr'pos R0.hb), ET.add _ hx _ (L.C_smul hrpos R0.ha),
      ET.smul _ hrpos _ R0.ha, ET.smul _ hr'pos _ R0.hb]
  have hSz : ∀ T : V → ℝ, L.IsEntropy T →
      T ((p + r) • a₀ + (q + r') • b₀) = (p + r) * T a₀ + (q + r') * T b₀ := fun T ET => by
    rw [ET.add _ (L.C_smul hp'pos R0.ha) _ (L.C_smul hq'pos R0.hb),
      ET.smul _ hp'pos _ R0.ha, ET.smul _ hq'pos _ R0.hb]
  have hEq : S (x + r • a₀ + r' • b₀) = S ((p + r) • a₀ + (q + r') • b₀) := by
    rw [hSy S E, hSz S E]
    have : S x = p * σ + q * τ := by
      have : q * τ - q * σ = S x - s * σ := by linarith [hq']
      rw [hp]; linarith
    rw [this]; ring
  have h2 := E.transfer E' hyC hzC hsize hEq
  rw [hSy S' E', hSz S' E'] at h2
  have hα : (τ' - σ') / (τ - σ) * (τ - σ) = τ' - σ' := div_mul_cancel₀ _ hτσ
  have hkey : (τ' - σ') / (τ - σ) * (S x - s * σ) = q * (τ' - σ') := by
    rw [← hq']; calc (τ' - σ') / (τ - σ) * (q * (τ - σ)) = q * ((τ' - σ') / (τ - σ) * (τ - σ)) := by ring
      _ = q * (τ' - σ') := by rw [hα]
  have hS'x : S' x = p * σ' + q * τ' := by linarith [h2]
  rw [hS'x, hp]
  linarith [hkey]

end LYSpace
