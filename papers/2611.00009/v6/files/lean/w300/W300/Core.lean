import Mathlib

/-!
# Certificates for the bounded-cutoff Erdős 542 window (step R2.H2)

Builds on @KagariLinghuasdo's notes #909295 (disjoint-multiples transfer, reproduced as
`sum_le_charge`) and #909280/#909289 (residue-dependent weight tables).

New here: the quotient band `n/m = t` is bounded with a sliding window instead of a
subdivision `Q`, so the certificate condition becomes one inequality
`∑_t (∑_s c t s) * log ((t+1)/t) ≤ B` with `K - 1` logarithms, and no large kernel sum.
-/

namespace WindowCertQ
open Finset

/-- Transfer with sub-bands `z = ⌊Q n/m⌋`: the multiples `j a` of `a` have index `⌊z_a/j⌋`.
Generalizes @KagariLinghuasdo's lemma (note #909295), which is the case `Q = 1`. -/
theorem sum_le_charge_Q {n K B Q : ℕ} (hB : 0 < B) (hQ : 0 < Q) (A : Finset ℕ)
    (hA : A ⊆ Icc 1 n) (sep : (A : Set ℕ).Pairwise fun a b => n < a.lcm b)
    (cut : ∀ a ∈ A, n < K*a)
    (c : ℕ → ℕ → ℝ) (hc : ∀ t s, 0 ≤ c t s)
    (cover : ∀ z, Q ≤ z → z < Q*K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 (z/Q), c (z/j) (s*j%B) / j) :
    ∑ a ∈ A, (1:ℝ)/a ≤ ∑ m ∈ Icc 1 n, c ((Q*n)/m) (m%B) / m := by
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
    _ ≤ ∑ a ∈ A, ∑ m ∈ M a, c ((Q*n)/m) (m%B) / m := by
      apply sum_le_sum
      intro a ha
      have pa := (bounds ha).1
      have hz1 : Q ≤ Q*n/a := (Nat.le_div_iff_mul_le pa).mpr
        (Nat.mul_le_mul_left Q (bounds ha).2)
      have hz2 : Q*n/a < Q*K := (Nat.div_lt_iff_lt_mul pa).mpr (by
        have := cut a ha
        calc Q*n < Q*(K*a) := Nat.mul_lt_mul_of_pos_left this hQ
          _ = Q*K*a := by ring)
      have h := cover (Q*n/a) hz1 hz2 (a%B) (Nat.mod_lt _ hB)
      have hq : Q*n/a/Q = n/a := by
        rw [Nat.div_div_eq_div_mul, mul_comm a Q, Nat.mul_div_mul_left n a hQ]
      rw [hq] at h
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
    _ = ∑ m ∈ A.biUnion M, c ((Q*n)/m) (m%B)/m := (sum_biUnion disj).symm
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

/-- Integers with quotient `N/m = t ≥ 1` lie in `(N/(t+1), N/t]`. -/
lemma band_sub' {N t m : ℕ} (hm : 1 ≤ m) (ht : 1 ≤ t) (h : N/m = t) :
    m ∈ Ioc (N/(t+1)) (N/t) := by
  subst h
  refine mem_Ioc.mpr ⟨?_, ?_⟩
  · apply (Nat.div_lt_iff_lt_mul (Nat.succ_pos _)).mpr
    have := Nat.lt_mul_div_succ N (show 0 < m by omega)
    simpa [mul_comm] using this
  · apply (Nat.le_div_iff_mul_le (by omega)).mpr
    rw [mul_comm]; exact Nat.div_mul_le_self N m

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

/-- **Certificate theorem with sub-bands.** A table `c z s` (`Q ≤ z < Q K`, `s < B`) whose local
covers `∑_{j ≤ z/Q} c (z/j) (s j mod B) / j` are `≥ 1` and whose logarithmic mass
`∑_z (∑_s c z s) log ((z+1)/z)` is `≤ B` proves the cutoff-`K` window bound `1 + o(1)`. -/
theorem window_of_certificate_Q {K B Q : ℕ} (hB : 0 < B) (hQ : 0 < Q)
    (c : ℕ → ℕ → ℝ) (hc : ∀ t s, 0 ≤ c t s)
    (cover : ∀ z, Q ≤ z → z < Q*K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 (z/Q), c (z/j) (s*j%B) / j)
    (hlog : ∑ z ∈ Ico Q (Q*K), (∑ s ∈ range B, c z s) * Real.log (((z:ℝ)+1)/z) ≤ B) :
    ∀ η : ℝ, 0 < η → ∀ᶠ n : ℕ in Filter.atTop, ∀ A : Finset ℕ, A ⊆ Icc 1 n →
      (A : Set ℕ).Pairwise (fun a b => n < a.lcm b) → (∀ a ∈ A, n < K*a) →
      ∑ a ∈ A, (1:ℝ)/a ≤ 1 + η := by
  intro η hη
  classical
  set c' : ℕ → ℕ → ℝ := fun t s => if Q ≤ t ∧ t < Q*K then c t s else 0 with hc'
  have hc'0 : ∀ t s, 0 ≤ c' t s := by
    intro t s; simp only [hc']; split_ifs
    · exact hc t s
    · exact le_rfl
  have cover' : ∀ z, Q ≤ z → z < Q*K → ∀ s < B,
      1 ≤ ∑ j ∈ Icc 1 (z/Q), c' (z/j) (s*j%B) / j := by
    intro z hz hzK s hs
    refine (cover z hz hzK s hs).trans_eq (sum_congr rfl ?_)
    intro j hj
    have hj' := mem_Icc.mp hj
    have hjQ : j*Q ≤ z := (Nat.le_div_iff_mul_le hQ).mp hj'.2
    have h1 : Q ≤ z/j := (Nat.le_div_iff_mul_le (by omega)).mpr (by linarith)
    have h2 : z/j < Q*K := lt_of_le_of_lt (Nat.div_le_self z j) hzK
    simp [hc', h1, h2]
  set S : ℕ → ℝ := fun t => ∑ s ∈ range B, c t s with hS
  have hS0 : ∀ t, 0 ≤ S t := fun t => sum_nonneg (fun s _ => hc t s)
  set E : ℝ := ∑ z ∈ Ico Q (Q*K), S z / B * (2*((B:ℝ)+1)*((z:ℝ)+1)) with hE
  obtain ⟨N0, hN0⟩ := exists_nat_gt (E/η)
  refine Filter.eventually_atTop.2 ⟨max N0 (2*(B+1)*(Q*K+1)) + 1, ?_⟩
  intro n hn A hA sep cut
  have hnK : 2*(B+1)*(Q*K+1) ≤ n := by
    have := le_max_right N0 (2*(B+1)*(Q*K+1)); omega
  have hnN : N0 ≤ n := by
    have := le_max_left N0 (2*(B+1)*(Q*K+1)); omega
  have hnQ : n ≤ Q*n := Nat.le_mul_of_pos_left n hQ
  have npos : (0:ℝ) < ((Q*n : ℕ) : ℝ) := by exact_mod_cast Nat.mul_pos hQ (show 0 < n by omega)
  have BR : (0:ℝ) < B := by exact_mod_cast hB
  have step1 := sum_le_charge_Q hB hQ A hA sep cut c' hc'0 cover'
  have step2 : ∑ m ∈ Icc 1 n, c' ((Q*n)/m) (m%B) / m =
      ∑ z ∈ Ico Q (Q*K), ∑ m ∈ (Icc 1 n).filter (fun m => (Q*n)/m = z), c z (m%B) / m := by
    rw [← sum_fiberwise_of_maps_to (g := fun m => (Q*n)/m) (t := range (Q*n+1))
      (fun m _ => mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_self (Q*n) m)))]
    symm
    calc ∑ z ∈ Ico Q (Q*K), ∑ m ∈ (Icc 1 n).filter (fun m => (Q*n)/m = z), c z (m%B) / m
        = ∑ z ∈ Ico Q (Q*K), ∑ m ∈ (Icc 1 n).filter (fun m => (Q*n)/m = z),
            c' ((Q*n)/m) (m%B) / m := by
          apply sum_congr rfl
          intro z hz
          have hz' := mem_Ico.mp hz
          apply sum_congr rfl
          intro m hm
          rw [(mem_filter.mp hm).2]
          simp [hc', hz'.1, hz'.2]
      _ = _ := by
          apply sum_subset
          · intro z hz
            have := mem_Ico.mp hz
            exact mem_range.mpr (by nlinarith)
          · intro z _ hz
            apply sum_eq_zero
            intro m hm
            rw [(mem_filter.mp hm).2]
            have : ¬ (Q ≤ z ∧ z < Q*K) := fun h => hz (mem_Ico.mpr h)
            simp [hc', this]
  have step3 : ∀ z ∈ Ico Q (Q*K),
      ∑ m ∈ (Icc 1 n).filter (fun m => (Q*n)/m = z), c z (m%B) / m ≤
        S z / B * (Real.log (((z:ℝ)+1)/z) + 2*((B:ℝ)+1)*((z:ℝ)+1)/((Q*n : ℕ) : ℝ)) := by
    intro z hz
    have hz' := mem_Ico.mp hz
    have hz1 : 1 ≤ z := le_trans hQ hz'.1
    have hnt : 2*(B+1)*(z+1) ≤ Q*n := le_trans (le_trans (by
      apply Nat.mul_le_mul_left; omega) hnK) hnQ
    have hq : B + 1 ≤ (Q*n)/(z+1) := by
      apply (Nat.le_div_iff_mul_le (by omega)).mpr; nlinarith
    have hw := window_bound hB (L := (Q*n)/(z+1)) (R := (Q*n)/z) (by omega) (c z) (hc z) ((Icc 1 n).filter (fun m => (Q*n)/m = z))
      (fun m hm => band_sub' (mem_Icc.mp (mem_filter.mp hm).1).1 hz1 (mem_filter.mp hm).2)
    have hab : (Q*n)/(z+1) - B ≤ (Q*n)/z :=
      le_trans (Nat.sub_le _ _) (Nat.div_le_div_left (by omega) (by omega))
    have hh := harmonic_le_log (a := (Q*n)/(z+1) - B) (b := (Q*n)/z) (by omega) hab
    have hg := log_gap (B := B) hz1 hnt
    calc _ ≤ S z / B * ∑ k ∈ Ioc ((Q*n)/(z+1) - B) ((Q*n)/z), (1:ℝ)/k := hw
      _ ≤ S z / B * (Real.log (((Q*n)/z : ℕ) : ℝ) - Real.log (((Q*n)/(z+1) - B : ℕ) : ℝ)) :=
          mul_le_mul_of_nonneg_left hh (div_nonneg (hS0 z) BR.le)
      _ ≤ _ := mul_le_mul_of_nonneg_left hg (div_nonneg (hS0 z) BR.le)
  have split : ∑ z ∈ Ico Q (Q*K), S z / B *
        (Real.log (((z:ℝ)+1)/z) + 2*((B:ℝ)+1)*((z:ℝ)+1)/((Q*n : ℕ) : ℝ))
      = (∑ z ∈ Ico Q (Q*K), S z * Real.log (((z:ℝ)+1)/z)) / B + E / ((Q*n : ℕ) : ℝ) := by
    rw [hE, sum_div, sum_div, ← sum_add_distrib]
    apply sum_congr rfl
    intro z _
    field_simp
  have main : (∑ z ∈ Ico Q (Q*K), S z * Real.log (((z:ℝ)+1)/z)) / B ≤ 1 := by
    rw [div_le_one BR]; exact hlog
  have err : E / ((Q*n : ℕ) : ℝ) ≤ η := by
    have h1 : E / η < ((Q*n : ℕ) : ℝ) :=
      lt_of_lt_of_le hN0 (by exact_mod_cast (le_trans hnN hnQ))
    rw [div_lt_iff₀ hη] at h1
    rw [div_le_iff₀ npos]; linarith
  calc ∑ a ∈ A, (1:ℝ)/a ≤ ∑ m ∈ Icc 1 n, c' ((Q*n)/m) (m%B) / m := step1
    _ = _ := step2
    _ ≤ _ := sum_le_sum step3
    _ = _ := split
    _ ≤ 1 + η := by linarith

end WindowCertQ

