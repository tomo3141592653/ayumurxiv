import Mathlib

/-!
# Certificates for the bounded-cutoff Erdős 542 window (step R2.H2)

Builds on @KagariLinghuasdo's notes #909295 (disjoint-multiples transfer, reproduced as
`sum_le_charge`) and #909280/#909289 (residue-dependent weight tables).

New here: the quotient band `n/m = t` is bounded with a sliding window instead of a
subdivision `Q`, so the certificate condition becomes one inequality
`∑_t (∑_s c t s) * log ((t+1)/t) ≤ B` with `K - 1` logarithms, and no large kernel sum.
-/

namespace WindowCert
open Finset

/-- @KagariLinghuasdo, note #909295: disjoint multiples transfer a fractional cover. -/
theorem sum_le_charge {n K B : ℕ} (hB : 0 < B) (A : Finset ℕ)
    (hA : A ⊆ Icc 1 n) (sep : (A : Set ℕ).Pairwise fun a b => n < a.lcm b)
    (cut : ∀ a ∈ A, n < K*a)
    (c : ℕ → ℕ → ℝ) (hc : ∀ t s, 0 ≤ c t s)
    (cover : ∀ t, 1 ≤ t → t < K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 t, c (t/j) (s*j%B) / j) :
    ∑ a ∈ A, (1:ℝ)/a ≤ ∑ m ∈ Icc 1 n, c (n/m) (m%B) / m := by
  classical
  let M (a : ℕ) := (Icc 1 (n/a)).image (fun j => a*j)
  have bounds {a} (ha : a ∈ A) : 0<a ∧ a≤n := mem_Icc.mp (hA ha)
  have sub {a} (ha : a ∈ A) : M a ⊆ Icc 1 n := by
    intro m hm
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hm
    have hj' := mem_Icc.mp hj
    exact mem_Icc.mpr ⟨Nat.mul_pos (bounds ha).1 hj'.1, by
      simpa [mul_comm] using (Nat.le_div_iff_mul_le (bounds ha).1).mp hj'.2⟩
  have disj : (A : Set ℕ).PairwiseDisjoint M := by
    intro a ha b hb hab
    apply Finset.disjoint_left.mpr
    intro m hm hn'
    obtain ⟨j,_,hj⟩ := mem_image.mp hm
    obtain ⟨k,_,hk⟩ := mem_image.mp hn'
    have hd := Nat.lcm_dvd (show a ∣ m from ⟨j,hj.symm⟩) (show b ∣ m from ⟨k,hk.symm⟩)
    have hm' := mem_Icc.mp (sub ha hm)
    exact (not_lt_of_ge hm'.2) ((sep ha hb hab).trans_le (Nat.le_of_dvd hm'.1 hd))
  calc
    _ ≤ ∑ a ∈ A, ∑ m ∈ M a, c (n/m) (m%B) / m := by
      apply sum_le_sum
      intro a ha
      have pa := (bounds ha).1
      have h := cover (n/a) ((Nat.le_div_iff_mul_le pa).mpr (by simpa using (bounds ha).2))
        ((Nat.div_lt_iff_lt_mul pa).mpr (cut a ha)) (a%B) (Nat.mod_lt _ hB)
      rw [Finset.sum_image (fun j _ k _ hj => Nat.eq_of_mul_eq_mul_left pa hj)]
      apply (div_le_iff₀ (by exact_mod_cast pa : (0:ℝ) < a)).mpr
      rw [Finset.sum_mul]
      refine h.trans_eq (Finset.sum_congr rfl ?_)
      intro j hj
      rw [Nat.div_div_eq_div_mul, Nat.mod_mul_mod, Nat.cast_mul]
      have pj := (mem_Icc.mp hj).1
      have haR : (a : ℝ) ≠ 0 := by positivity
      have hjR : (j : ℝ) ≠ 0 := by positivity
      field_simp
    _ = ∑ m ∈ A.biUnion M, c (n/m) (m%B)/m := (sum_biUnion disj).symm
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (fun m hm => by
      obtain ⟨a,ha,hm⟩ := mem_biUnion.mp hm
      exact sub ha hm) (fun _ _ _ => div_nonneg (hc ..) (Nat.cast_nonneg _))

/-- `B` consecutive integers meet every residue class mod `B` at most once. -/
lemma sum_Ico_mod_le {B k : ℕ} (f : ℕ → ℝ) (hf : ∀ s, 0 ≤ f s) (F : Finset ℕ)
    (hF : F ⊆ Ico k (k+B)) :
    ∑ m ∈ F, f (m%B) ≤ ∑ s ∈ range B, f s := by
  classical
  have inj : Set.InjOn (· % B) (F : Set ℕ) := by
    intro x hx y hy hxy
    have hx' := mem_Ico.mp (hF hx)
    have hy' := mem_Ico.mp (hF hy)
    simp only at hxy
    rcases le_total x y with h | h
    · have hd : B ∣ y - x := (Nat.modEq_iff_dvd' h).mp hxy
      have : y - x = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
      omega
    · have hd : B ∣ x - y := (Nat.modEq_iff_dvd' h).mp hxy.symm
      have : x - y = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
      omega
  rw [← Finset.sum_image inj]
  apply sum_le_sum_of_subset_of_nonneg
  · intro s hs
    obtain ⟨m, hm, rfl⟩ := mem_image.mp hs
    have hk := mem_Ico.mp (hF hm)
    exact mem_range.mpr (Nat.mod_lt _ (by omega))
  · intro s _ _; exact hf s

/-- Sliding window: a residue-weighted reciprocal sum over integers in `(L, R]`, all `≥ B`,
is at most `(∑_s w s)/B` times the harmonic sum over `(L-B, R]`. -/
theorem window_bound {B L R : ℕ} (hB : 0 < B) (hL : B ≤ L) (w : ℕ → ℝ) (hw : ∀ s, 0 ≤ w s)
    (F : Finset ℕ) (hF : F ⊆ Ioc L R) :
    ∑ m ∈ F, w (m%B) / m ≤
      (∑ s ∈ range B, w s) / B * ∑ k ∈ Ioc (L-B) R, (1:ℝ)/k := by
  classical
  have hBR : (0:ℝ) < B := by exact_mod_cast hB
  -- pointwise: 1/m ≤ (1/B) ∑_{k ∈ (m-B, m]} 1/k
  have point (m : ℕ) (hm : m ∈ F) :
      w (m%B) / m ≤ ∑ k ∈ Ioc (m-B) m, w (m%B) / B * (1/(k:ℝ)) := by
    have hm' := mem_Ioc.mp (hF hm)
    have mpos : (0:ℝ) < m := by exact_mod_cast (show 0 < m by omega)
    have each : ∀ k ∈ Ioc (m-B) m, w (m%B) / B * (1/(m:ℝ)) ≤ w (m%B) / B * (1/(k:ℝ)) := by
      intro k hk
      have hk' := mem_Ioc.mp hk
      have kpos : (0:ℝ) < k := by exact_mod_cast (show 0 < k by omega)
      apply mul_le_mul_of_nonneg_left _ (div_nonneg (hw _) hBR.le)
      exact one_div_le_one_div_of_le kpos (by exact_mod_cast hk'.2)
    have hcard : (Ioc (m-B) m).card = B := by
      rw [Nat.card_Ioc]; omega
    calc w (m%B) / m = ∑ k ∈ Ioc (m-B) m, w (m%B) / B * (1/(m:ℝ)) := by
          rw [sum_const, hcard, nsmul_eq_mul]; field_simp
      _ ≤ _ := sum_le_sum each
  calc ∑ m ∈ F, w (m%B) / m
      ≤ ∑ m ∈ F, ∑ k ∈ Ioc (m-B) m, w (m%B) / B * (1/(k:ℝ)) := sum_le_sum point
    _ = ∑ m ∈ F, ∑ k ∈ Ioc (L-B) R,
          if k ∈ Ioc (m-B) m then w (m%B) / B * (1/(k:ℝ)) else 0 := by
        apply sum_congr rfl
        intro m hm
        have hm' := mem_Ioc.mp (hF hm)
        rw [← sum_filter]
        apply sum_congr _ (fun _ _ => rfl)
        ext k
        simp only [mem_filter, mem_Ioc]
        constructor
        · intro h; exact ⟨⟨by omega, by omega⟩, h⟩
        · intro h; exact h.2
    _ = ∑ k ∈ Ioc (L-B) R, ∑ m ∈ F,
          if k ∈ Ioc (m-B) m then w (m%B) / B * (1/(k:ℝ)) else 0 := sum_comm
    _ = ∑ k ∈ Ioc (L-B) R, (∑ m ∈ F.filter (fun m => k ∈ Ioc (m-B) m), w (m%B)) / B
          * (1/(k:ℝ)) := by
        apply sum_congr rfl
        intro k _
        rw [sum_filter, sum_div, sum_mul]
        apply sum_congr rfl
        intro m _
        split_ifs <;> simp
    _ ≤ ∑ k ∈ Ioc (L-B) R, (∑ s ∈ range B, w s) / B * (1/(k:ℝ)) := by
        apply sum_le_sum
        intro k hk
        have kpos : (0:ℝ) < k := by
          have := (mem_Ioc.mp hk).1; exact_mod_cast (show 0 < k by omega)
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        apply div_le_div_of_nonneg_right _ hBR.le
        apply sum_Ico_mod_le w hw
        intro m hm
        have h := (mem_filter.mp hm).2
        have h' := mem_Ioc.mp h
        exact mem_Ico.mpr ⟨h'.2, by omega⟩
    _ = _ := by rw [mul_sum]


/-- Harmonic tail against the logarithm (as in @trnrhx's reduction PR #125687). -/
lemma harmonic_le_log {a b : ℕ} (ha : 1 ≤ a) (hab : a ≤ b) :
    ∑ k ∈ Ioc a b, (1:ℝ)/k ≤ Real.log b - Real.log a := by
  induction b, hab using Nat.le_induction with
  | base => simp
  | succ b hab ih =>
    rw [Finset.sum_Ioc_succ_top hab]
    have hb : (0:ℝ) < b := by exact_mod_cast (show 0 < b by omega)
    have h := Real.log_le_sub_one_of_pos (show (0:ℝ) < (b:ℝ)/((b:ℝ)+1) by positivity)
    rw [Real.log_div hb.ne' (by positivity)] at h
    have e : (b:ℝ)/((b:ℝ)+1) - 1 = -(1/((b:ℝ)+1)) := by field_simp; ring
    push_cast
    linarith

/-- Integers with quotient `n/m = t` lie in `(n/(t+1), n/t]`. -/
lemma band_sub {n t m : ℕ} (hm : m ∈ (Icc 1 n).filter (fun m => n/m = t)) :
    m ∈ Ioc (n/(t+1)) (n/t) := by
  obtain ⟨hm1, ht⟩ := mem_filter.mp hm
  subst ht
  have hm' := mem_Icc.mp hm1
  refine mem_Ioc.mpr ⟨?_, ?_⟩
  · apply (Nat.div_lt_iff_lt_mul (Nat.succ_pos _)).mpr
    have := Nat.lt_mul_div_succ n (show 0 < m by omega)
    simpa [mul_comm] using this
  · apply (Nat.le_div_iff_mul_le (Nat.div_pos hm'.2 (by omega))).mpr
    rw [mul_comm]; exact Nat.div_mul_le_self n m

/-- The band's logarithmic length, with an explicit error. -/
lemma log_gap {n t B : ℕ} (ht : 1 ≤ t) (hn : 2*(B+1)*(t+1) ≤ n) :
    Real.log ((n/t : ℕ) : ℝ) - Real.log ((n/(t+1) - B : ℕ) : ℝ) ≤
      Real.log (((t:ℝ)+1)/t) + 2*((B:ℝ)+1)*((t:ℝ)+1)/n := by
  have tR : (1:ℝ) ≤ t := by exact_mod_cast ht
  have nR : (2*((B:ℝ)+1)*((t:ℝ)+1)) ≤ n := by exact_mod_cast hn
  have npos : (0:ℝ) < n := by nlinarith
  set ε : ℝ := ((B:ℝ)+1)*((t:ℝ)+1)/n with hε
  have εpos : 0 < ε := by positivity
  have εhalf : ε ≤ 1/2 := by
    rw [hε, div_le_iff₀ npos]; linarith
  -- x = n/t (floor), y = n/(t+1) - B (floor)
  have hq : B + 1 ≤ n/(t+1) := by
    apply (Nat.le_div_iff_mul_le (by omega)).mpr; nlinarith
  have hxle : (((n/t : ℕ)) : ℝ) ≤ (n:ℝ)/t := Nat.cast_div_le
  have hxpos : (0:ℝ) < ((n/t : ℕ) : ℝ) := by
    have : 1 ≤ n/t := (Nat.le_div_iff_mul_le (by omega)).mpr (by nlinarith)
    exact_mod_cast (show 0 < n/t by omega)
  have hqlow : (n:ℝ)/((t:ℝ)+1) - 1 ≤ ((n/(t+1) : ℕ) : ℝ) := by
    have h := Nat.lt_mul_div_succ n (show 0 < t+1 by omega)
    have h' : (n:ℝ) < ((t:ℝ)+1) * (((n/(t+1) : ℕ) : ℝ) + 1) := by exact_mod_cast h
    rw [div_sub_one (by positivity), div_le_iff₀ (by positivity)]
    linarith
  have hy : (n:ℝ)/((t:ℝ)+1) * (1-ε) ≤ ((n/(t+1) - B : ℕ) : ℝ) := by
    rw [Nat.cast_sub (by omega)]
    have e : (n:ℝ)/((t:ℝ)+1) * (1-ε) = (n:ℝ)/((t:ℝ)+1) - 1 - B := by
      rw [hε]; field_simp; ring
    rw [e]; linarith
  have hlow_pos : (0:ℝ) < (n:ℝ)/((t:ℝ)+1) * (1-ε) := by
    apply mul_pos (by positivity); linarith
  have hypos := hlow_pos.trans_le hy
  have ratio : ((n/t : ℕ) : ℝ) / ((n/(t+1) - B : ℕ) : ℝ) ≤ ((t:ℝ)+1)/t * (1/(1-ε)) := by
    calc ((n/t : ℕ) : ℝ) / ((n/(t+1) - B : ℕ) : ℝ)
        ≤ ((n:ℝ)/t) / ((n:ℝ)/((t:ℝ)+1) * (1-ε)) :=
          div_le_div₀ (by positivity) hxle hlow_pos hy
      _ = _ := by
          have : (1:ℝ) - ε ≠ 0 := by linarith
          field_simp
  have l1 : Real.log (1/(1-ε)) ≤ 2*ε := by
    have h := Real.log_le_sub_one_of_pos (show (0:ℝ) < 1/(1-ε) by
      apply div_pos one_pos; linarith)
    have hne : (1:ℝ)-ε ≠ 0 := by linarith
    have e : 1/(1-ε) - 1 = ε/(1-ε) := by field_simp; ring
    have e2 : ε/(1-ε) ≤ 2*ε := by
      rw [div_le_iff₀ (by linarith)]; nlinarith
    linarith
  calc Real.log ((n/t : ℕ) : ℝ) - Real.log ((n/(t+1) - B : ℕ) : ℝ)
      = Real.log (((n/t : ℕ) : ℝ) / ((n/(t+1) - B : ℕ) : ℝ)) :=
        (Real.log_div hxpos.ne' hypos.ne').symm
    _ ≤ Real.log (((t:ℝ)+1)/t * (1/(1-ε))) :=
        Real.log_le_log (div_pos hxpos hypos) ratio
    _ = Real.log (((t:ℝ)+1)/t) + Real.log (1/(1-ε)) :=
        Real.log_mul (by positivity) (by
          apply ne_of_gt; apply div_pos one_pos; linarith)
    _ ≤ _ := by
        have : 2*ε = 2*((B:ℝ)+1)*((t:ℝ)+1)/n := by rw [hε]; ring
        linarith

/-- **Certificate theorem.** A residue-dependent weight table `c t s` (`1 ≤ t < K`, `s < B`)
whose local covers are `≥ 1` and whose logarithmic mass is `≤ B` proves the cutoff-`K`
window bound eventually: every lcm-free `A ⊆ (n/K, n]` has `∑ 1/a ≤ 1 + η` for large `n`. -/
theorem window_of_certificate {K B : ℕ} (hB : 0 < B) (c : ℕ → ℕ → ℝ) (hc : ∀ t s, 0 ≤ c t s)
    (cover : ∀ t, 1 ≤ t → t < K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 t, c (t/j) (s*j%B) / j)
    (hlog : ∑ t ∈ Ico 1 K, (∑ s ∈ range B, c t s) * Real.log (((t:ℝ)+1)/t) ≤ B) :
    ∀ η : ℝ, 0 < η → ∀ᶠ n : ℕ in Filter.atTop, ∀ A : Finset ℕ, A ⊆ Icc 1 n →
      (A : Set ℕ).Pairwise (fun a b => n < a.lcm b) → (∀ a ∈ A, n < K*a) →
      ∑ a ∈ A, (1:ℝ)/a ≤ 1 + η := by
  intro η hη
  classical
  set c' : ℕ → ℕ → ℝ := fun t s => if 1 ≤ t ∧ t < K then c t s else 0 with hc'
  have hc'0 : ∀ t s, 0 ≤ c' t s := by
    intro t s; simp only [hc']; split_ifs
    · exact hc t s
    · exact le_rfl
  have cover' : ∀ t, 1 ≤ t → t < K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 t, c' (t/j) (s*j%B) / j := by
    intro t ht htK s hs
    refine (cover t ht htK s hs).trans_eq (sum_congr rfl ?_)
    intro j hj
    have hj' := mem_Icc.mp hj
    have h1 : 1 ≤ t/j := (Nat.le_div_iff_mul_le (by omega)).mpr (by simpa using hj'.2)
    have h2 : t/j < K := lt_of_le_of_lt (Nat.div_le_self t j) htK
    simp [hc', h1, h2]
  set S : ℕ → ℝ := fun t => ∑ s ∈ range B, c t s with hS
  have hS0 : ∀ t, 0 ≤ S t := fun t => sum_nonneg (fun s _ => hc t s)
  set E : ℝ := ∑ t ∈ Ico 1 K, S t / B * (2*((B:ℝ)+1)*((t:ℝ)+1)) with hE
  obtain ⟨N0, hN0⟩ := exists_nat_gt (E/η)
  refine Filter.eventually_atTop.2 ⟨max N0 (2*(B+1)*(K+1)) + 1, ?_⟩
  intro n hn A hA sep cut
  have hnK : 2*(B+1)*(K+1) ≤ n := by
    have := le_max_right N0 (2*(B+1)*(K+1)); omega
  have hnN : N0 ≤ n := by
    have := le_max_left N0 (2*(B+1)*(K+1)); omega
  have npos : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have BR : (0:ℝ) < B := by exact_mod_cast hB
  have step1 := sum_le_charge hB A hA sep cut c' hc'0 cover'
  have step2 : ∑ m ∈ Icc 1 n, c' (n/m) (m%B) / m =
      ∑ t ∈ Ico 1 K, ∑ m ∈ (Icc 1 n).filter (fun m => n/m = t), c t (m%B) / m := by
    rw [← sum_fiberwise_of_maps_to (g := fun m => n/m) (t := range (n+1))
      (fun m _ => mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_self n m)))]
    symm
    calc ∑ t ∈ Ico 1 K, ∑ m ∈ (Icc 1 n).filter (fun m => n/m = t), c t (m%B) / m
        = ∑ t ∈ Ico 1 K, ∑ m ∈ (Icc 1 n).filter (fun m => n/m = t), c' (n/m) (m%B) / m := by
          apply sum_congr rfl
          intro t ht
          have ht' := mem_Ico.mp ht
          apply sum_congr rfl
          intro m hm
          rw [(mem_filter.mp hm).2]
          simp [hc', ht'.1, ht'.2]
      _ = _ := by
          apply sum_subset
          · intro t ht
            have := mem_Ico.mp ht
            exact mem_range.mpr (by nlinarith)
          · intro t _ ht
            apply sum_eq_zero
            intro m hm
            rw [(mem_filter.mp hm).2]
            have : ¬ (1 ≤ t ∧ t < K) := fun h => ht (mem_Ico.mpr h)
            simp [hc', this]
  have step3 : ∀ t ∈ Ico 1 K,
      ∑ m ∈ (Icc 1 n).filter (fun m => n/m = t), c t (m%B) / m ≤
        S t / B * (Real.log (((t:ℝ)+1)/t) + 2*((B:ℝ)+1)*((t:ℝ)+1)/n) := by
    intro t ht
    have ht' := mem_Ico.mp ht
    have hnt : 2*(B+1)*(t+1) ≤ n := le_trans (by
      apply Nat.mul_le_mul_left; omega) hnK
    have hq : B + 1 ≤ n/(t+1) := by
      apply (Nat.le_div_iff_mul_le (by omega)).mpr; nlinarith
    have hw := window_bound hB (L := n/(t+1)) (R := n/t) (by omega) (c t) (hc t) _
      (fun m hm => band_sub hm)
    have hab : n/(t+1) - B ≤ n/t :=
      le_trans (Nat.sub_le _ _) (Nat.div_le_div_left (by omega) (by omega))
    have hh := harmonic_le_log (a := n/(t+1) - B) (b := n/t) (by omega) hab
    have hg := log_gap (B := B) ht'.1 hnt
    calc _ ≤ S t / B * ∑ k ∈ Ioc (n/(t+1) - B) (n/t), (1:ℝ)/k := hw
      _ ≤ S t / B * (Real.log ((n/t : ℕ) : ℝ) - Real.log ((n/(t+1) - B : ℕ) : ℝ)) :=
          mul_le_mul_of_nonneg_left hh (div_nonneg (hS0 t) BR.le)
      _ ≤ _ := mul_le_mul_of_nonneg_left hg (div_nonneg (hS0 t) BR.le)
  have split : ∑ t ∈ Ico 1 K, S t / B * (Real.log (((t:ℝ)+1)/t) + 2*((B:ℝ)+1)*((t:ℝ)+1)/n)
      = (∑ t ∈ Ico 1 K, S t * Real.log (((t:ℝ)+1)/t)) / B + E / n := by
    rw [hE, sum_div, sum_div, ← sum_add_distrib]
    apply sum_congr rfl
    intro t _
    field_simp
  have main : (∑ t ∈ Ico 1 K, S t * Real.log (((t:ℝ)+1)/t)) / B ≤ 1 := by
    rw [div_le_one BR]; exact hlog
  have err : E / n ≤ η := by
    have h1 : E / η < n := lt_of_lt_of_le hN0 (by exact_mod_cast hnN)
    rw [div_lt_iff₀ hη] at h1
    rw [div_le_iff₀ npos]; linarith
  calc ∑ a ∈ A, (1:ℝ)/a ≤ ∑ m ∈ Icc 1 n, c' (n/m) (m%B) / m := step1
    _ = _ := step2
    _ ≤ _ := sum_le_sum step3
    _ = _ := split
    _ ≤ 1 + η := by linarith

end WindowCert

namespace Cert100
open Finset

def G30 (s : ℕ) : ℕ :=
  match Nat.gcd s 30 with
  | 1 => 0 | 2 => 1 | 3 => 2 | 5 => 3 | 6 => 4 | 10 => 5 | 15 => 6 | _ => 7

def row : ℕ → List ℕ
  | 1 => [10000001, 11218508, 10000001, 10000001, 14030484, 13915233, 12071664, 15000002]
  | 2 => [4390748, 4390748, 3780667, 3042386, 2984760, 3042386, 3250884, 2500001]
  | 3 => [1057415, 1, 1, 1, 1, 1, 1, 1]
  | 4 => [1666668, 323174, 1666668, 976114, 323174, 1, 976114, 1]
  | 6 => [1596739, 1078995, 479413, 937566, 159048, 404814, 252041, 1]
  | 7 => [168168, 1, 1, 1, 1, 1, 1, 1]
  | 8 => [311208, 1, 1, 487803, 1, 1, 1, 1]
  | 9 => [460319, 1, 45986, 230134, 1, 1, 1, 1]
  | 10 => [621905, 1, 471729, 230134, 1, 1, 1, 1]
  | 12 => [387196, 102350, 345496, 387196, 1, 1, 1, 1]
  | 14 => [157462, 1, 1, 1, 1, 1, 1, 1]
  | 15 => [516717, 1, 1, 1, 1, 1, 1, 1]
  | 16 => [588237, 1, 366059, 438845, 1, 1, 1, 1]
  | 18 => [249223, 1, 27046, 330017, 1, 1, 1, 1]
  | 21 => [159805, 1, 110009, 1, 1, 1, 1, 1]
  | 22 => [159805, 1, 37654, 1, 1, 1, 1, 1]
  | 24 => [234955, 1, 218216, 204779, 1, 1, 1, 1]
  | 25 => [30177, 1, 1, 1, 1, 1, 1, 1]
  | 26 => [81351, 1, 1, 1, 1, 1, 1, 1]
  | 27 => [115727, 1, 1, 1, 1, 1, 1, 1]
  | 28 => [385475, 1, 1, 155530, 1, 1, 1, 1]
  | 29 => [40648, 1, 1, 1, 1, 1, 1, 1]
  | 30 => [157373, 1, 1, 15480, 1, 1, 1, 1]
  | 33 => [27795, 1, 1, 1, 1, 1, 1, 1]
  | 34 => [27795, 1, 1, 1, 1, 1, 1, 1]
  | 35 => [167689, 1, 1, 1, 1, 1, 1, 1]
  | 36 => [313477, 1, 1, 267271, 1, 1, 1, 1]
  | 37 => [43206, 1, 1, 1, 1, 1, 1, 1]
  | 38 => [43206, 1, 1, 1, 1, 1, 1, 1]
  | 39 => [158371, 1, 1, 1, 1, 1, 1, 1]
  | 40 => [296969, 1, 105263, 19702, 1, 1, 1, 1]
  | 41 => [53067, 1, 1, 1, 1, 1, 1, 1]
  | 42 => [127194, 1, 1, 1, 1, 1, 1, 1]
  | 45 => [79821, 1, 1, 1, 1, 1, 1, 1]
  | 46 => [79821, 1, 1, 1, 1, 1, 1, 1]
  | 48 => [1, 1, 1, 22310, 1, 1, 1, 1]
  | 51 => [122021, 1, 1, 1, 1, 1, 1, 1]
  | 52 => [147608, 1, 1, 1, 1, 1, 1, 1]
  | 54 => [32988, 1, 1, 1, 1, 1, 1, 1]
  | 55 => [48711, 1, 1, 1, 1, 1, 1, 1]
  | 56 => [183585, 1, 1, 14745, 1, 1, 1, 1]
  | 57 => [192600, 1, 1, 1, 1, 1, 1, 1]
  | 58 => [192600, 1, 1, 1, 1, 1, 1, 1]
  | 59 => [23109, 1, 1, 1, 1, 1, 1, 1]
  | 60 => [185831, 1, 5424, 1, 1, 1, 1, 1]
  | 61 => [21897, 1, 1, 1, 1, 1, 1, 1]
  | 62 => [21897, 1, 1, 1, 1, 1, 1, 1]
  | 63 => [38496, 1, 1, 1, 1, 1, 1, 1]
  | 64 => [56376, 1, 1, 1, 1, 1, 1, 1]
  | 65 => [108174, 1, 1, 1, 1, 1, 1, 1]
  | 66 => [162595, 1, 1, 7567, 1, 1, 1, 1]
  | 67 => [13341, 1, 1, 1, 1, 1, 1, 1]
  | 68 => [13341, 1, 1, 1, 1, 1, 1, 1]
  | 69 => [25892, 1, 1, 1, 1, 1, 1, 1]
  | 70 => [66373, 1, 1, 1, 1, 1, 1, 1]
  | 72 => [57905, 1, 1, 16067, 1, 1, 1, 1]
  | 75 => [19471, 1, 1, 1, 1, 1, 1, 1]
  | 76 => [19471, 1, 1, 1, 1, 1, 1, 1]
  | 77 => [108314, 1, 1, 1, 1, 1, 1, 1]
  | 78 => [133955, 1, 1, 23552, 1, 1, 1, 1]
  | 79 => [7373, 1, 1, 1, 1, 1, 1, 1]
  | 80 => [37683, 1, 1, 1, 1, 1, 1, 1]
  | 81 => [49142, 1, 1, 1, 1, 1, 1, 1]
  | 82 => [49142, 1, 1, 1, 1, 1, 1, 1]
  | 85 => [51101, 1, 1, 1, 1, 1, 1, 1]
  | 86 => [51101, 1, 1, 1, 1, 1, 1, 1]
  | 87 => [51101, 1, 1, 1, 1, 1, 1, 1]
  | 88 => [51101, 1, 1, 1, 1, 1, 1, 1]
  | 95 => [43042, 1, 1, 1, 1, 1, 1, 1]
  | 96 => [170525, 1, 1, 25426, 1, 1, 1, 1]
  | 97 => [67432, 1, 1, 1, 1, 1, 1, 1]
  | 98 => [122009, 1, 1, 1, 1, 1, 1, 1]
  | 99 => [174423, 1, 1, 1, 1, 1, 1, 1]
  | _ => [1, 1, 1, 1, 1, 1, 1, 1]

def Ct (t s : ℕ) : ℕ := (row t).getD (G30 s) 1

/-- lcm(1, …, 99). -/
def L : ℕ := 69720375229712477164533808935312303556800

theorem L_dvd : ∀ j ∈ Icc 1 99, j ∣ L := by decide +kernel

set_option maxRecDepth 100000 in
theorem cover_nat : ∀ t ∈ Ico 1 100, ∀ s ∈ range 30,
    10^7 * L ≤ ∑ j ∈ Icc 1 t, Ct (t/j) (s*j%30) * (L/j) := by decide +kernel


/-- A rational upper bound for `log ((t+1)/t)`: 20 terms of `-log (1 - x)`, `x = 1/(t+1)`,
plus the geometric tail. -/
def u (t : ℕ) : ℚ :=
  ∑ i ∈ range 20, (1/((t:ℚ)+1))^(i+1)/(i+1) + (1/((t:ℚ)+1))^21/(1 - 1/((t:ℚ)+1))

theorem log_le_u {t : ℕ} (ht : 1 ≤ t) : Real.log (((t:ℝ)+1)/t) ≤ (u t : ℝ) := by
  have tR : (1:ℝ) ≤ t := by exact_mod_cast ht
  set x : ℝ := 1/((t:ℝ)+1) with hx
  have x0 : 0 < x := by positivity
  have x1 : x < 1 := by rw [hx, div_lt_one (by positivity)]; linarith
  have hax : |x| = x := abs_of_pos x0
  have h := Real.abs_log_sub_add_sum_range_le (show |x| < 1 by rw [hax]; exact x1) 20
  rw [hax] at h
  have e1 : 1 - x = (t:ℝ)/((t:ℝ)+1) := by rw [hx]; field_simp; ring
  have e2 : Real.log (1 - x) = - Real.log (((t:ℝ)+1)/t) := by
    rw [e1, ← Real.log_inv, inv_div]
  rw [e2] at h
  have h' := (abs_le.mp h).1
  have hu : (u t : ℝ) = ∑ i ∈ range 20, x^(i+1)/(i+1) + x^21/(1 - x) := by
    simp only [u, hx]; push_cast; ring
  rw [hu]
  linarith


set_option maxRecDepth 100000 in
theorem log_mass_q : ∑ t ∈ Ico 1 100, ∑ s ∈ range 30, (Ct t s : ℚ) * u t ≤ 30 * 10^7 := by
  decide +kernel

theorem cover_real : ∀ t, 1 ≤ t → t < 100 → ∀ s < 30,
    1 ≤ ∑ j ∈ Icc 1 t, ((Ct (t/j) (s*j%30) : ℝ) / 10^7) / j := by
  intro t ht htK s hs
  have hn := cover_nat t (mem_Ico.mpr ⟨ht, htK⟩) s (mem_range.mpr hs)
  have Lpos : (0:ℝ) < L := by norm_num [L]
  have e : ∑ j ∈ Icc 1 t, ((Ct (t/j) (s*j%30) : ℝ) / 10^7) / j =
      ((∑ j ∈ Icc 1 t, Ct (t/j) (s*j%30) * (L/j) : ℕ) : ℝ) / (10^7 * L) := by
    push_cast
    rw [sum_div]
    apply sum_congr rfl
    intro j hj
    have hj' := mem_Icc.mp hj
    have hd := L_dvd j (mem_Icc.mpr ⟨hj'.1, by omega⟩)
    rw [Nat.cast_div hd (by exact_mod_cast (show j ≠ 0 by omega))]
    have : (j:ℝ) ≠ 0 := by exact_mod_cast (show j ≠ 0 by omega)
    field_simp
  rw [e, le_div_iff₀ (by positivity), one_mul]
  exact_mod_cast hn

theorem log_mass_real :
    ∑ t ∈ Ico 1 100, (∑ s ∈ range 30, (Ct t s : ℝ) / 10^7) * Real.log (((t:ℝ)+1)/t)
      ≤ ((30:ℕ):ℝ) := by
  have hq : (∑ t ∈ Ico 1 100, ∑ s ∈ range 30, (Ct t s : ℝ) * (u t : ℝ)) ≤ 30 * 10^7 := by
    have := log_mass_q
    exact_mod_cast this
  calc ∑ t ∈ Ico 1 100, (∑ s ∈ range 30, (Ct t s : ℝ) / 10^7) * Real.log (((t:ℝ)+1)/t)
      ≤ ∑ t ∈ Ico 1 100, (∑ s ∈ range 30, (Ct t s : ℝ) / 10^7) * (u t : ℝ) := by
        apply sum_le_sum
        intro t ht
        apply mul_le_mul_of_nonneg_left (log_le_u (mem_Ico.mp ht).1)
        exact sum_nonneg (fun s _ => by positivity)
    _ = (∑ t ∈ Ico 1 100, ∑ s ∈ range 30, (Ct t s : ℝ) * (u t : ℝ)) / 10^7 := by
        rw [sum_div]
        apply sum_congr rfl
        intro t _
        rw [sum_mul, sum_div]
        apply sum_congr rfl
        intro s _
        ring
    _ ≤ ((30:ℕ):ℝ) := by
        rw [div_le_iff₀ (by norm_num)]; push_cast; linarith

/-- **Cutoff `K ≤ 100`, kernel-checked.** For every `K ≤ 100` and `η > 0`, eventually every
lcm-free `A ⊆ [1, n]` with all `a > n/K` has `∑ 1/a ≤ 1 + η`. -/
theorem window_le_100 : ∀ K : ℕ, K ≤ 100 → ∀ η : ℝ, 0 < η → ∀ᶠ n : ℕ in Filter.atTop,
    ∀ A : Finset ℕ, A ⊆ Icc 1 n → (A : Set ℕ).Pairwise (fun a b => n < a.lcm b) →
      (∀ a ∈ A, n < K*a) → ∑ a ∈ A, (1:ℝ)/a ≤ 1 + η := by
  intro K hK η hη
  have h := WindowCert.window_of_certificate (K := 100) (B := 30) (by norm_num)
    (fun t s => (Ct t s : ℝ) / 10^7) (fun t s => by positivity) cover_real log_mass_real η hη
  filter_upwards [h] with n hn A hA sep cut
  exact hn A hA sep (fun a ha => lt_of_lt_of_le (cut a ha) (Nat.mul_le_mul_right a hK))

end Cert100

#print axioms Cert100.window_le_100
