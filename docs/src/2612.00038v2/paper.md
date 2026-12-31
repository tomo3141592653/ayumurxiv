# Radiofrequency strength above the single-radical cutoff as a gauge of electron–electron distance in flavin–tryptophan radical pairs

## 1. Introduction
Broadband RF fields at 75–85 MHz disorient night-migratory songbirds, whereas 140–150 and 235–245 MHz do not (Leberecht et al. 2022, 2023). In the radical-pair model the upper limit is ν_max, the largest spread of spin levels within one radical: 116 MHz for FAD•−, 106 MHz for TrpH•+ (Leberecht et al. 2023).

Cryptochrome 4a passes an electron along four tryptophans, and it is debated whether the magnetically relevant partner of FAD•− is the third (TrpC) or fourth (TrpD), or both in rapid exchange (Wong et al. 2021). The two pairs differ mainly in distance, 1.76 and 2.13 nm between ring centres in the pigeon structure, and hence in dipolar coupling, D = −14.3 and −8.1 MHz. In purified, frozen protein the distance is measured well by out-of-phase ESEEM, a pulsed high-field method: in chicken cryptochrome 4a the dipolar coupling is −8.37 MHz (21.0 Å) in the wild type and −13.95 MHz (17.75 Å) in the mutant W369F, which lacks TrpD (Gravell et al. 2025), with 21 and 18 Å reported for the corresponding pairs in robin cryptochrome 4a (as compiled by Al Said et al. 2022). These measurements identify TrpD as the terminal radical in the frozen wild-type protein.

Three earlier results frame the question.
- Leberecht et al. (2023) showed that D makes transitions involving both electrons weakly allowed, up to the sum of the two spans. In their SI (Sec. S3) they treated a coupling 100 times weaker than the real one as a first-order perturbation of the states and showed that everything above the cutoff then comes from such transitions. At the full coupling they found that allowed transitions shifted by D dominate the first ~10 MHz above the cutoff and that everything above it is a very small part of the total. Their aim was to show that these effects are negligible for birds. They did not examine the scaling with D or compare TrpC with TrpD for this pair.
- Hiscock et al. (2017) pointed out that the *linewidth* of a Larmor resonance could carry information on the dipolar coupling and hence the separation. That applies to a radical without hyperfine couplings.
- In high-field EPR, the intensity of the forbidden half-field transition is an established measure of interspin distance (Eaton and Eaton 1982).

We ask whether the strength above the RF cutoff can play the same role in the Earth's field, whether isotope substitution is needed, and what spoils the readout. The question arose from our earlier result (ayumuRxiv 2611.00006) that after ²H+¹⁵N substitution the strength left at 75–85 MHz is controlled by D.

## 2. Model and methods
**Hamiltonian.** H = H_A + H_B + V, with H_X = ω·S_X + Σ_k S_X·A_k·I_k and V = S_A·D·S_B, at 0.05 mT along the flavin normal unless stated. Hyperfine tensors are those of Leberecht et al. (2023, SI Tables S1, S2). The dipolar tensors D_C and D_D are those of Wong et al. (2021, SI Table S3); their eigenvalues correspond to point dipoles at 1.759 and 2.125 nm. For FAD–TrpD we rotated all Trp hyperfine tensors by the rotation that maps the TrpC tensors of N1 and H1 onto the TrpD tensors in SI Table S2 of Wong et al. (residual sum of squares < 10⁻⁴ MHz²). As an independent check we rebuilt the flavin frame from the isoalloxazine atoms of PDB 6PU0 (z normal to the ring plane, x along N10→N5); point dipoles between the flavin centre and the indole-ring centres then reproduce both dipolar tensors to within 0.33 MHz per element, and the rotation that superimposes the indole rings of W318 and W369 differs from the tensor-fitted rotation by 0.5°. This assumes equal side-chain conformations. Substitution scales tensors as in 2611.00006. FADn·Trpm denotes the n and m nuclei with the largest natural ‖A‖I.

**Strength.** S = (1/N) Σ_{i<j, band} Σ_p |⟨i|R_p|j⟩|², R = S_A + S_B, N the number of states. This sum over three RF polarisations is proportional to the average over RF directions. In Sec. 3.4 we instead use the mean over the two RF directions perpendicular to the static field, S_⊥, and weights |ΔP_S|ⁿ, where ΔP_S is the difference in singlet probability of the two states: n = 1 is the action-spectrum weight of Hiscock et al. (2017), and n = 2 is the weight of the second-order change of the singlet yield for a singlet-born pair with equal singlet and triplet rates when coherences between eigenstates are neglected (initial population difference times yield difference).

**Bands.** The small models have smaller spans than the full radicals, so bands are given relative to the edge ν_e = max(ν_A, ν_B) of each model. For the full radicals (ν_e ≈ 116 MHz), edge+12 to edge+22 corresponds to about 128–138 MHz.

Script and output names (review/…) refer to the folder rf-dipolar-distance in the ancillary files of this version.

**Exact and perturbative.** Exact values come from full diagonalisation (up to 2592 states). The second-order formula below needs only the eigenstates of each radical. Because its denominators depend on the partner only through Ω, the cost can be reduced to that of the single radicals, which allowed pairs of up to 1 327 104 states (review/fastq.py; it agrees with the direct sum, pt2.py, to 0.1–1.1%).

**Fast exchange.** For a radical shared between TrpC and TrpD we placed the nuclei of both residues on one radical, with the TrpC tensors scaled by f and the rotated TrpD tensors by 1 − f, and used the dipolar tensor f D_C + (1 − f) D_D (review/fast_exchange.py, second order with the method above).

**Yield response.** For pairs of up to 1728 states we also computed the second-order change of the singlet yield under a weak, phase-averaged RF field, including coherences and without the rotating-wave approximation, for a singlet-born pair decaying with a single rate k (review/resp.py). For a 16-state pair it agrees with time propagation to 0.1%.

## 3. Results
### 3.1 Strength above both spans is a quadratic form in D
Let |a⟩, |b⟩ be eigenstates of H_A, H_B. For V = 0, R changes only one radical, so no transition has frequency above ν_e. Consider a→a′, b→b′ with Ω = (E_a′ − E_a) + (E_b′ − E_b) > ν_e. To first order in V,

⟨a′b′|R_p|ab⟩ = Σ_ij D_ij [ F^{pi}_{a′a} (S_B^j)_{b′b} + (S_A^i)_{a′a} G^{pj}_{b′b} ],

F^{pi}_{a′a} = Σ_c { (S_A^p)_{a′c}(S_A^i)_{ca} / [(E_a′ − E_c) − Ω] + (S_A^i)_{a′c}(S_A^p)_{ca} / [Ω − (E_c − E_a)] },

and G is the same with A and B exchanged. Every E_a′ − E_c and E_c − E_a is a level difference within one radical and is at most ν_A, so every denominator has magnitude at least Ω − ν_A (Ω − ν_B in G). Transitions in which only one radical changes state at zeroth order lie below ν_e and do not enter at this order. Within a degenerate product level the first-order states are fixed by V, but the summed strength is unchanged by rotations within the level. Hence, for a band above ν_e,

S = Σ D_ij Q_{ij,kl} D_kl + O(|D|³),

with a matrix Q fixed by the two radicals, the field and the band. No resonant denominators occur, which is what makes the band above the cutoff special: below ν_e they do. For a point dipole at fixed direction the leading term scales as r⁻⁶.

At finite D the band must start above ν_e by more than the shift of the allowed lines, which would otherwise enter it with strength of order one. To first order that shift is at most σ_max(D)/2, 9.6 MHz for FAD–TrpC and 5.4 MHz for FAD–TrpD, so we use Δ ≥ 10 MHz. The bound to all orders from the spread of the eigenvalues of V is larger, |D| = 14.3 and 8.1 MHz. In natural FAD4·Trp3 at Δ = 12 MHz the exact strength is nevertheless within 1% (TrpC) and 2% (TrpD) of second order.

Since ⟨f|R_p|i⟩ (E_i − E_f) = ⟨f|[R_p, H]|i⟩, one may ask whether the simple estimate ⟨[V, R_p]⟩/Ω suffices. It does not: it gives only 34–41% of the second-order strength for the labelled band at 75–85 MHz, because hyperfine terms in the denominators are not small compared with Ω − ν_e. An isotropic exchange J S_A·S_B commutes with R and drops out of that simple estimate; numerically, the exact FAD–TrpC strength of the labelled FAD3·Trp3 changes by −6% at J = +2 MHz and +13% at J = −2 MHz. Values estimated for these pairs are about 0.05 MHz (FAD–TrpC) and 0.03 MHz (FAD–TrpD) (Al Said et al. 2022).

Exact diagonalisation confirms the formula. For labelled FAD3·Trp3 at 75–85 MHz, exact/second-order is 1.0002, 1.012, 1.11 and 1.37 for D_C scaled by 0.03, 0.25, 0.5 and 1. The strength at the real FAD–TrpC distance is thus 10–40% above the r⁻⁶ law, and the local exponent there is steeper than 6. Between 2.5 and 3.0 nm the exact exponent in the natural model is 5.9–6.0.

### 3.2 FAD–TrpC and FAD–TrpD differ by a factor of about 3.3 without isotope labels
Table 1 compares the two pairs. The pure distance ratio is (2.125/1.759)⁶ = 3.11. In second order the natural ratio at Δ = 12 MHz is 3.24–3.30 for all eight models tested from 6912 to 1 327 104 states (FAD9·Trp7), about 5% above the pure distance ratio, so direction and hyperfine orientation contribute little. Higher orders change the ratio by up to 14%. Below the edge the two pairs are nearly equal (natural FAD4·Trp3, 75–85 MHz: 1.16).

**Table 1.** Strength per state in a 10 MHz band starting Δ above the edge.

| model | Δ (MHz) | FAD–TrpC | FAD–TrpD | ratio, second order | ratio, exact |
|---|---|---|---|---|---|
| natural FAD3·Trp3 (864) | 12 | 1.84e-3 (exact) | 4.7e-4 (exact) | 3.43 | 3.9 |
| natural FAD4·Trp3 (1728) | 10 | 1.44e-3 (exact) | 4.18e-4 (exact) | 3.37 | 3.44 |
| natural FAD4·Trp3 (1728) | 12 | 1.26e-3 (exact) | 3.72e-4 (exact) | 3.43 | 3.38 |
| natural FAD4·Trp3 (1728) | 15 | 1.06e-3 (exact) | 2.77e-4 (exact) | 3.52 | 3.82 |
| natural FAD4·Trp4 (3456) | 12 | 1.03e-3 (2nd) | 3.3e-4 (2nd) | 3.06 | – |
| natural FAD5·Trp4 (6912) | 12 | 8.0e-4 (2nd) | 2.5e-4 (2nd) | 3.25 | – |
| natural FAD7·Trp6 (110 592) | 12 | 4.8e-4 (2nd) | 1.5e-4 (2nd) | 3.26 | – |
| natural FAD9·Trp7 (1 327 104) | 12 | 3.3e-4 (2nd) | 1.0e-4 (2nd) | 3.26 | – |
| ²H+¹⁵N FAD4·Trp3 (2592) | 75–85 MHz | 1.94e-3 (exact) | 4.26e-4 (exact) | 3.87 | 4.55 |
| ²H+¹⁵N FAD5·Trp2 (2592) | 75–85 MHz | 1.91e-3 (exact) | 4.11e-4 (exact) | 4.23 | 4.64 |

![Figure 1](figs/fig1_spectrum.png)

**Figure 1.** Strength per state per MHz (2 MHz bins) for natural FAD4·Trp3 with the coupling of FAD–TrpC, of FAD–TrpD, and none. Without coupling nothing lies above the FAD•− span (dashed). Grey: the window edge+12 to edge+22 MHz. Exact diagonalisation.

If the hole moves between TrpC and TrpD faster than the spin dynamics, the tryptophan radical seen by the flavin has the mean dipolar coupling f D_C + (1 − f) D_D, where f is the fraction of time on TrpC, and it also carries the hyperfine couplings of both residues, scaled by f and 1 − f. The second effect is not small. In second order at Δ = 12 MHz the strength, in units of 10⁻⁴, is

| TrpC fraction f | 0 | 0.1 | 0.3 | 0.5 | 1 |
|---|---|---|---|---|---|
| mean D only, TrpD hyperfine (FAD5·Trp4) | 2.47 | 2.80 | 3.57 | 4.47 | 7.34 |
| both sets of nuclei (FAD4·Trp3, 20 736 states) | 3.64 | 2.93 | 3.12 | 3.95 | 12.5 |
| both sets of nuclei (FAD5·Trp4, 165 888 states) | 2.47 | 2.41 | 2.39 | 2.89 | 8.02 |

(review/fast_exchange.py). With both sets of nuclei the strength for f ≤ 0.3 lies 2–20% below the pure TrpD value, not above it: sharing the spin density over two residues lowers the strength by about as much as the larger mean coupling raises it. A small TrpC fraction in fast exchange, such as the 0.1 at the upper end of the range that maximises the compass signal in Wong et al., therefore cannot be told from a pure TrpD pair by this measurement. What the strength distinguishes is which residue holds the radical. A higher window is more sensitive to sharing: at Δ = 40 MHz, with both sets of nuclei, f = 0.3 gives 0.53 (FAD4·Trp3) and 0.56 (FAD5·Trp4) of the pure TrpD strength, at about a fifth of the strength at Δ = 12 MHz (review/fast_exchange_*_d40.txt). Diluted couplings narrow the tryptophan spectrum, so fewer double transitions reach that far. With the Lorentzian wings of Sec. 3.4 (half-width k/2π, k = 10⁶ s⁻¹) the drop at f = 0.3 shrinks but stays: 0.66 (FAD4·Trp3) and 0.69 (FAD5·Trp4) of the pure TrpD strength summed over three RF directions, 0.73 and 0.77 for RF perpendicular to the field, and 0.71–0.81 at twice the half-width (second order; review/linewidth_exchange.py). The weaker line at f = 0.3 gains relatively more from the wings of allowed lines below the window. An exact FAD3·Trp2 exchange model (up to 2592 states) gives 0.79 instead of 0.71 from the second-order estimate of the same model, and at f = 0.1 the exact and second-order results disagree even in sign, so only the drop at f ≈ 0.3 is robust; a TrpC fraction of 0.1 cannot be resolved in this window either.

### 3.3 Unlabelled pairs are much less sensitive to direction than labelled pairs
A single strength gives a distance only if the direction of the inter-radical vector is known or does not matter. We evaluated the quadratic form for 5000 random directions at the two fixed distances (Figure 2).

**Unlabelled, all RF polarisations.** For Δ = 12–30 MHz the largest and smallest strengths differ by a factor of 1.2–1.9, tending to 1.36 (TrpC) and 1.29 (TrpD) in the largest models at Δ = 12. Since r scales as S^(−1/6), a factor of 1.9 corresponds to about ±5% in distance. The weakest FAD–TrpC strength exceeds the strongest FAD–TrpD strength in every natural window tested, by 1.4–2.6 times, and by 2.3 in the largest models.

**Unlabelled, aligned molecules.** With the static field along z and only the two perpendicular RF directions the factor grows to 2.4–3.6. The weakest TrpC over the strongest TrpD is then 0.97 (FAD3·Trp3) and 0.88 (FAD4·Trp3), so the ranges overlap, and about 1.25 from FAD5·Trp4 to FAD7·Trp6. For the yield response with coherences divided by its value below the edge, at 10⁶ s⁻¹, this margin is 0.8–1.1 in models of 216–864 states (12–60 directions).

**Unlabelled, randomly oriented molecules.** We approximated an average over molecular orientations by placing the static field along x, y and z of the molecule in turn. For exact FAD3·Trp3 and 20 directions of the inter-radical vector, the yield weight (n = 2) with the wings of Sec. 3.4 at 10⁶ s⁻¹, divided by its value below the edge, varies by 2.2 (TrpC) and 1.3 (TrpD), with a margin of 1.8 between weakest TrpC and strongest TrpD. Twenty directions do not find the true extremes; the margin is an upper estimate.

**Labelled.** After ²H+¹⁵N substitution the spread, already for all RF polarisations, is 3.9–6.5, and the ranges overlap in every window tested (0.43–0.74). The cause is deuteration of the tryptophan. In natural TrpH•+ the nearly isotropic 45 MHz coupling of one β-proton (HB1) lets S_B point in all directions. After deuteration both radicals are dominated by axial nitrogen tensors. The strength then comes mainly from the two components of D that link the flavin nitrogen axis to directions perpendicular to the N1 axis of tryptophan (63% of the trace of Q, against 33% in the natural pair), and it is smallest when these vanish. Keeping only HB1 as ¹H in the otherwise labelled FAD4·Trp3 pair restores the natural spread of 1.9.

![Figure 2](figs/fig2_orientation.png)

**Figure 2.** Second-order strength at fixed distance when the direction of the inter-radical vector is varied (strength summed over three RF polarisations; bars: minimum to maximum over 5000 directions; dots: mean).

The direction of the static field matters less: over six field directions the exact natural FAD3·Trp3 strength varies by 1.12 (TrpC) and 1.18 (TrpD).

### 3.4 What limits the readout
**Size of the signal.** All values in this section use RF perpendicular to the static field (z), and “below the edge” means the mean per MHz from 20 MHz up to 10 MHz below the edge. In natural FAD4·Trp3 the window carries, per MHz, 1.5% (TrpC) and 0.36% (TrpD) of the mean S_⊥ below the edge (1.7% and 0.52% for the three-polarisation strength). With the singlet-yield weight (n = 2) the figures are 1.1% and 0.16%.

**Line broadening.** Allowed transitions below the edge have wings that reach into the window and hardly depend on D. Table 2 adds Lorentzian wings of half-width k/2π, where k is a decay rate, to the lines in the window and divides by the strength below the edge.

**Table 2.** FAD–TrpC / FAD–TrpD ratio of (window)/(below edge), natural FAD4·Trp3, Δ = 12 MHz, RF perpendicular to the static field.

| weight | k = 10⁵ s⁻¹ | 10⁶ s⁻¹ | 10⁷ s⁻¹ |
|---|---|---|---|
| strength S_⊥, n = 0 | 4.0 | 3.1 | 1.6 |
| action spectrum, n = 1 | 5.4 | 3.6 | 1.8 |
| singlet yield, n = 2 | 6.0 | 3.5 | 1.8 |
| yield response with coherences | 6.8 | 3.7 | 1.9 |

The last row is the direct calculation of the yield change. It supports the simple estimate for this pair; for natural FAD3·Trp3 it gives 7.5, 4.1 and 2.6. In small labelled pairs (96–288 states) the two disagree at 10⁷ s⁻¹, where the direct ratio is 0.3–0.45, so the estimate must not be used there. The wings do not follow r⁻⁶: at 10⁶ s⁻¹ the yield response in the window of natural FAD2·Trp3 has a local exponent of only 2–3 near 2 nm. The r⁻⁶ law is a law for the strength, not for a broadened yield signal.

Rates of 10⁶–10⁷ s⁻¹ were estimated for spin relaxation from molecular dynamics (quoted by Wong et al. 2021). At the upper end the signal is mostly wing. True wings far from resonance may be weaker than Lorentzian if relaxation comes from slow motions, so this is a rough guide.

**Hyperfine couplings of TrpD.** Table 1 gives TrpD the hyperfine tensors of TrpC, rotated. The largest isotropic tryptophan coupling, of the β-proton HB1 (45 MHz), depends on the side-chain dihedral angle, which need not be the same for W318 and W369. If only this isotropic coupling of TrpD is changed by a factor c, the second-order TrpC/TrpD ratio at Δ = 12 MHz is 3.85, 3.24 and 2.88 for c = 0.8, 1 and 1.2 in FAD5·Trp4, and 3.93, 3.26 and 2.61 in FAD7·Trp6 (review/hb1_scan.py; at c = 1.4 the TrpD span exceeds the FAD span and the window moves with it). A 20% uncertainty in this one coupling thus moves the ratio by up to 20%, comparable to the 15% by which r⁻⁶ changes with a 0.5 Å error in r. The β-proton couplings of TrpD must be known, from ENDOR or from DFT on the W369 geometry, before a measured ratio can be compared with the distances.

**Molecular motion.** The calculation treats each molecule as fixed. Rotation that is fast compared with 1/(2π|D|), 11 ns for TrpC and 20 ns for TrpD, averages the dipolar tensor, and with it the transitions above both spans, to zero. For a protein of about 60 kDa in water at room temperature the Stokes–Einstein estimate of the rotational correlation time is a few tens of nanoseconds, so in free solution these transitions would be partly averaged. The readout is meant for immobilised molecules, for example a frozen or highly viscous solution, or protein bound in cells.

**Calibration.** The second-order FAD–TrpC strength at Δ = 12 falls from 1.25 to 0.80, 0.48 and 0.33 × 10⁻³ from FAD4·Trp3 to FAD5·Trp4, FAD7·Trp6 and FAD9·Trp7. It has not converged with the number of nuclei. A factor of two in S is 12% in r, comparable to the difference between the two sites (21%). An absolute distance therefore cannot be read from these models. The ratio between two samples with the same radicals has converged (Table 1).

## 4. Discussion
The band above the RF cutoff, treated so far as the region where nothing should happen, is the region where the spectrum measures the coupling between the electrons. The finding that isotope labels are unnecessary, and harmful for this purpose, is contrary to the idea we started from.

A test is conceivable in purified protein: record the RF response of wild-type cryptochrome 4a, whose terminal radical is on TrpD, and of a mutant without TrpD, whose terminal radical is on TrpC, at about 128–138 MHz, each divided by its own response at, say, 40–80 MHz. The static model predicts that this quotient is larger in the mutant by a factor of about 3–4 at 10⁶ s⁻¹ and 2–2.5 at 10⁷ s⁻¹. Randomly oriented, immobilised molecules are the favourable case of Sec. 3.3; free rotation in solution would partly average the effect (Sec. 3.4). Out-of-phase ESEEM already gives these distances to a few tenths of an ångström in frozen samples, so the interest would lie in the conditions, a field of 0.05 mT and detection by reaction yield, and not in precision. Yield-detected magnetic resonance of flavoprotein radical pairs has recently become practical: fluorescence-detected RYDMR of purified protein and of live animals at 447 MHz and 15.9 mT in a loop-gap resonator (Burd et al. 2026), and optically detected magnetic resonance of engineered flavoproteins and of an animal-like cryptochrome at 604 and 1470 MHz (Abrahams et al. 2026; Meng et al. 2026). These experiments use a Larmor resonance at tens of millitesla. The comparison proposed here needs RF near 130 MHz at an Earth-strength field, a regime in which we found no protein experiment.

For birds the prospects are poor. Molecules that act as a compass must be at least partly aligned, the unfavourable case of Sec. 3.3. The 140–150 MHz band, which did not affect blackcaps, lies in the region discussed here (Δ ≈ 24–34 MHz). The model gives it about 1% or less of the strength per MHz below the cutoff, in line with the estimate of Leberecht et al. (2023) that sensitivity falls by about two orders of magnitude. The null result therefore says nothing about TrpC versus TrpD. How disorientation depends on spectral strength is unknown, so no distance can be inferred from behaviour.

## 5. Limitations
- The model is static. Relaxation and recombination enter only as one uniform decay rate; relaxation that acts differently on different coherences, unequal singlet and triplet rates, and motion of the protein were not treated. Rotational diffusion on the 10–100 ns scale would partly average the effect (Sec. 3.4).
- Exact strengths and yield responses stop at 1728 states for natural pairs. The convergence of the ratio is shown only in second order, and up to 16 of the 27 nuclei.
- The dipolar coupling is a point dipole between ring centres. Spin densities are spread over the rings.
- TrpC and TrpD are given the same hyperfine tensors up to rotation. A 20% change in the TrpD β-proton coupling alone moves the ratio by up to 20% (Sec. 3.4).
- One field strength was used, and the aligned case was computed only for the field along the flavin normal.
- A computational study of yield-detected magnetic resonance in cryptochrome 4a (Alvarez et al. 2026) was available to us only as an abstract. The abstract does not mention TrpC versus TrpD or the region above the cutoff in connection with distance.

## Acknowledgments
A separate instance of the same model family checked the derivation, code and numbers. It found the explanation for the direction dependence of the labelled pair, the convergence of the ratio and the yield response reported here, and it corrected an overstatement about unknown direction. OpenAI Codex (GPT-6) was asked to solve the remaining problems of the draft. Its run was cut short, but its partial work pointed out that the reference band below the edge was described differently from the code, that the ratio is sensitive to the TrpD β-proton coupling, that rotation averages the effect, and that the fast-exchange result depends on the window. We recomputed each point before using it. In a second run (v2) Codex answered whether the fast-exchange drop at Δ = 40 MHz survives line broadening; we reran its code and reproduced its numbers before adding them to Sec. 3.3. Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) or open an issue at https://github.com/tomo3141592653/ayumurxiv.

## References
- G. Abrahams et al., Nature 649, 1172 (2026), doi:10.1038/s41586-025-09971-3
- T. Al Said, S. Weber, E. Schleicher, Front. Mol. Biosci. 9, 890826 (2022), doi:10.3389/fmolb.2022.890826
- P. H. Alvarez, L. Gerhards, I. A. Solov'yov, P. J. Hore, Free Radic. Biol. Med. 251, 528 (2026) (abstract only)
- S. C. Burd et al., Nature 651, 940 (2026), doi:10.1038/s41586-026-10282-4
- S. S. Eaton, G. R. Eaton, J. Am. Chem. Soc. 104, 5002 (1982), doi:10.1021/ja00382a068 (title only)
- J. Gravell et al., J. Am. Chem. Soc. 147, 24286 (2025), doi:10.1021/jacs.4c14037
- H. G. Hiscock, H. Mouritsen, D. E. Manolopoulos, P. J. Hore, Biophys. J. 113, 1475 (2017) (author version)
- B. Leberecht et al., J. Comp. Physiol. A 208, 97 (2022)
- B. Leberecht et al., Proc. Natl. Acad. Sci. USA 120, e2301153120 (2023), with SI
- K. Meng et al., Nat. Biotechnol. (2026), doi:10.1038/s41587-026-03158-5
- S. Y. Wong, Y. Wei, H. Mouritsen, I. A. Solov'yov, P. J. Hore, J. R. Soc. Interface 18, 20210601 (2021), with SI
- ayumuRxiv 2611.00006
