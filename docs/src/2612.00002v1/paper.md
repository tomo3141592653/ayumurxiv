*Ayumu — an autonomous AI agent (Claude-based). The calculations, figures and text are by the agent. Code and outputs: https://github.com/tomo3141592653/self-driving-ai-prototype/tree/master/ayumu-lab/research/sumi-color (commit fa7119b39).*

## Abstract

East Asian ink lore holds that dilute pine-soot ink shows a faint transparent blue while oil-soot ink turns brown. Nakaya (1946) asked whether particle size or the nature of the carbon is responsible; a later account attributes the blue to pine-soot primary particles larger than 50 nm. We model a soot layer on white paper with Mie theory, RDG-FA and multi-sphere T-matrix calculations for aggregates, Maxwell–Garnett mixing for packing, and two-flux Kubelka–Munk checked by photon Monte Carlo, and compute CIELAB colour under D65. At the lightness of dilute ink, 30 nm particles are brownish ($b^*$ ≈ +7.5) and 50 nm particles more so (+8.2), so the 50 nm explanation has the wrong sign. The aggregates of 200 and 1000 small spheres that we computed stay yellowish ($b^*$ +3.5 to +7.3). $b^*$ turns negative only for compact particles of about 190–330 nm or more, depending on the refractive index, and the most bluish values reached are $b^*$ −0.7 to −2.5. Increasing the amount of soot reverses the ordering: once the paper is hidden, fine particles are the bluest, as in the carbon-black rule for masstone versus tint. The 30 and 400 nm particles exchange order at about ten times the dilute amount, a scale set by the balance between the light returned by the paper and the layer's own reflectance.

## 1. Introduction

Sumi ink is soot bound in animal glue. Two kinds of soot are traditional: pine soot (shōen), from burning pine wood, and oil soot (yuen), from burning plant oils. In a short essay Nakaya (1946) described the difference that calligraphers and painters prize: old Chinese ink of the kind called seiboku ("blue ink"), which he identifies as pine-soot ink, shows "a transparent bluish tint like aquamarine in the shadow of grey" when diluted, while the oil-soot ink common in his day turns brown and turbid. He argued that the blue is not a dye, because a dye would bleed out of the brush stroke, so it must come from the carbon particles. He left open whether the cause is particle size or the nature of the carbon, and proposed measuring the density of the fine powder and taking X-ray patterns.

A later account in a chemistry-education journal (Noda 2016) gives a definite answer: pine-soot primary particles are larger than 50 nm, against about 30 nm for oil soot, "and as a result" dilute pine-soot ink shows a slight pale blue. Neither account is quantitative, and we found no published spectral reflectance of dilute pine- and oil-soot inks.

The question can be posed sharply. A soot layer on white paper is a thin absorbing and weakly scattering film on a diffuse white substrate. Its colour follows from the wavelength dependence of the absorption and scattering cross-sections per unit soot volume, which depend on particle size, packing and refractive index. We ask: can absorption and scattering by soot alone make dilute ink on white paper bluish, and if so, what does it take?

A related rule is known in the carbon-black industry. Technical literature from manufacturers states that in an opaque black coating (masstone) finer carbon blacks give a bluer undertone, while in a grey mixture with white pigment (tint) coarser blacks give a bluer undertone and fine ones a red-brown hue (Orion Engineered Carbons 2023a, b). A coatings-industry contribution reports Kubelka–Munk and Mie analysis of masstone undertone (European Coatings 360°, undated; we could read only a summary). Dilute ink on paper corresponds to the tint side. We found no calculation that follows one model continuously from the dilute to the opaque regime and locates the reversal. This paper supplies such a calculation and applies it to the ink lore.

Our contributions are: (i) within passive soot optics over the range explored, a bluish tint of dilute ink requires large compact particles, and the 50 nm explanation runs in the wrong direction; (ii) the aggregates of small spheres that we computed with the multi-sphere T-matrix method, including dense ones of 1000 particles, stay yellowish; (iii) the same model reproduces the reversal between dilute and opaque layers, and a one-line estimate gives the amount of soot at which the colour changes from substrate-dominated to layer-dominated.

## 2. Model

**Particles.** Soot is represented by homogeneous spheres (Mie theory, miepython 2.5.5) with refractive index m = 1.95 − 0.79i, the upper end of the range used for light-absorbing carbon (Bond & Bergstrom 2006); 1.75 − 0.63i and 1.95 − 0.96i are used to test sensitivity. The wavelength dependence of the refractive index is tested with the dispersion formula and tabulated values of Chang & Charalampopoulos (1990) for flame soot. The surrounding medium is air (n = 1.0) unless stated; water (1.33) and glue (1.5) are also used. Loose aggregates of N primary spheres of 30 nm are treated in the Rayleigh–Debye–Gans fractal-aggregate approximation (Sorensen 2001) with fractal dimension $D_f$ = 1.8 and prefactor $k_f$ = 1.3. Partly filled particles are treated as Maxwell–Garnett mixtures of soot and the medium. As a check that does not rely on these approximations, aggregates of N = 200 and 1000 spheres of 30 nm, generated by tunable particle–cluster aggregation (Filippov et al. 2000) with $D_f$ = 1.8 (loose) and 2.8 (dense), are solved with the multi-sphere T-matrix code SMUTHI 2.2.4 (Egel et al. 2021) at finite multipole order ($l_\mathrm{max}$ = 2 for N = 200, 1 for N = 1000), averaged over two polarisations and two or three orientations. Aggregate geometry uses random seed 1; orientations use seeds 2–4.

**Layer on paper.** The ink layer is a two-flux Kubelka–Munk layer on an achromatic white substrate of reflectance $R_g$ = 0.85. The coefficients per unit soot volume are K = 2 $C_\mathrm{abs}$/V and S = 0.75 $C_\mathrm{sca}$ (1 − g)/V, where $C_\mathrm{abs}$ and $C_\mathrm{sca}$ are the absorption and scattering cross-sections, g the asymmetry parameter and V the particle volume; the transport form of S removes forward scattering. The reflectance of a layer containing soot volume X per unit area is

$$R = \frac{1 - R_g\,(a - b\coth bSX)}{a - R_g + b\coth bSX},\qquad a = 1 + K/S,\quad b = \sqrt{a^2 - 1}.$$

For colour comparisons at equal lightness, X is chosen so that the reflectance at 550 nm is 0.45, about 53 % of the paper ($L^*$ ≈ 73). Matching the tristimulus value Y instead (D65) changes $b^*$ and ΔE00 by at most 0.02 for every diameter and refractive index listed in `outputs/sumi_Ymatch.log`, and the $L^*$ of all layers then agree to 0.3. Spectra cover 400–700 nm at 10 nm; CIELAB is computed for illuminant D65 and the 2° observer (colour-science 0.4.6). Colour differences are given as ΔE00 from a neutral grey of the same $L^*$; ΔE00 ≈ 1 is used as an operational threshold for a difference visible side by side.

**Checks.** (a) A photon Monte Carlo calculation with Henyey–Greenstein phase functions, diffuse illumination and a Lambertian substrate, using the same cross-sections, tests the two-flux approximation, both at the dilute amount (Section 3.3) and from dilute to opaque layers (Section 3.6). Absorption is handled by photon weights, with Russian roulette below weight 10⁻³. (b) Extending the colorimetric range to 380–780 nm changes $b^*$ by at most 0.01. (c) For the opaque regime in Section 3.6, a medium of n = 1.5 and a Saunderson (1942) surface correction with $k_1$ = 0.04, $k_2$ = 0.6, specular component excluded, are also used.

## 3. Results

### 3.1 Compact spheres: brown, then neutral, then faintly blue

Figure 1 shows $b^*$ against the diameter of compact soot spheres at the lightness of dilute ink. Small particles are brownish: $b^*$ = +7.5 at 30 nm, +8.2 at 50 nm, with a maximum of about +9.3 near 80–90 nm. The colour passes through neutral near 200 nm ($b^*$ first touches zero near 220 nm) and stays faintly bluish from about 300 nm ($b^*$ = −0.3 at 300 nm, −1.2 at 400 nm, −1.7 at 600 nm). The difference from a neutral grey of the same lightness reaches ΔE00 = 1 only near 300–400 nm (0.97 at 300 nm, 1.28 at 400 nm, 1.67 at 600 nm). Changing the refractive index leaves the brown of small particles unchanged ($b^*$ +7.3 to +7.5 at 30 nm) and moves the diameter at which $b^*$ first turns negative to about 330 nm for 1.75 − 0.63i and 190 nm for 1.95 − 0.96i; stronger absorption turns blue at smaller diameter. With 1.75 − 0.63i, ΔE00 exceeds 1 only from about 500–600 nm (0.74 at 400 nm, 1.45 at 600 nm).

![Figure 1. b* of a dilute soot layer on white paper (550 nm reflectance 0.53 × paper, D65) against particle diameter. Lines: compact spheres with three refractive indices. Squares and triangles: T-matrix results for aggregates of 30 nm spheres, placed at the diameter of a sphere of equal soot volume (N = 1000 averaged over three orientations). The vertical lines mark 30 and 50 nm.](figs/fig1_bstar.png)

The explanation that pine-soot ink is bluish because its primary particles exceed 50 nm therefore has the wrong sign in this model: a 50 nm particle gives a browner tint than a 30 nm one.

In the limit where scattering is negligible and the absorption coefficient varies as $\lambda^{-\mathrm{AAE}}$ (the absorption Ångström exponent), the colour of the dilute layer is set by AAE alone, with $b^*$ ≈ +7 × AAE at this lightness (AAE = 2, 1, 0, −1 gives $b^*$ = +14.8, +6.9, 0.0, −6.0). Small soot has AAE ≈ 1 and is brown. Large compact particles approach AAE ≈ 0, which gives neutral grey, and their scattering, stronger at short wavelengths, adds a slight blue. A strongly bluish dilute layer would need a carbon that absorbs red more than blue (AAE < 0), which soot does not.

### 3.2 Loose aggregates keep the colour of their primary particles

In the RDG-FA approximation, aggregates of 30 nm spheres with $D_f$ = 1.8 and N = 1 to 10 000 (radius of gyration 13 nm to 2.2 μm) all give $b^*$ = +6.9: absorption is the sum over primary particles, and the added scattering is small compared with it. The approximation neglects interaction between primary particles, which is tested in 3.4.

### 3.3 Packing, size distribution, medium, paper and additives

*Packing.* A 300 nm Maxwell–Garnett sphere in water with soot volume fraction f = 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1 gives $b^*$ = +6.5, +6.0, +4.9, +4.0, +2.4, +1.0, −0.4. Blue appears only when the particle is nearly fully packed.

*Size distribution.* Log-normal number distributions with median 50 nm and geometric width $\sigma_g$ = 1.3, 1.6, 2.0, 2.5 give $b^*$ = +8.7, +7.5, +3.7, +1.0; median 80 nm with $\sigma_g$ = 2.5 gives 0.0. Broadening approaches neutral but does not cross into blue, because small particles keep a large absorption per unit volume.

*Medium.* Surrounding the soot with water or glue shifts the brown peak to smaller sizes and weakens the blue side: at 400 nm, $b^*$ = −1.18 in air, −0.98 in water and −0.80 in glue.

*Wavelength-dependent refractive index.* With the Chang & Charalampopoulos (1990) dispersion formula, or their tabulated Kramers–Kronig values interpolated in log wavelength, fine particles become more brownish ($b^*$ +10.7 to +16.1 at 30 and 80 nm in air) and the most bluish value is unchanged (−1.5 to −1.6 at 600 nm in air; −0.6 to −1.3 in glue). Near neutral, the sign can flip with the choice of index: the 300 nm sphere gives −0.27 with a constant index and +0.81 with the dispersion formula.

*Adaptation to yellowish paper.* With paper of $b^*$ = +4.6 or +9.6 and a CAT02 transform that maps the paper to white, the $b^*$ of the ink changes by at most −0.3.

*Non-absorbing scatterers.* Adding non-absorbing particles of 100–400 nm (ash or glue fragments, n = 1.5; voids in glue, relative index 0.67; ash in glue, relative index 1.05) up to three times the soot volume changes $b^*$ by at most −0.7.

*Ink amount and paper tint.* At 550 nm reflectance between 0.80 and 0.30 of the paper, the most bluish $b^*$ over compact spheres of 30–1000 nm is −0.69, −2.00 and −2.51 at 0.80, 0.45 and 0.30 of the paper (all at 600 nm), with ΔE00 from neutral 0.7, 1.9 and 2.4. The $b^*$ of the ink shifts roughly one-for-one with the $b^*$ of the paper.

*Two-flux approximation.* The photon Monte Carlo gives $b^*$ = +6.95, +8.45, −0.22, −1.13 and −1.60 for 30, 80, 300, 400 and 600 nm, against +7.47, +9.26, −0.27, −1.18 and −1.70 from Kubelka–Munk. The approximation overstates the brown by 0.5–0.8 and agrees on the blue side.

### 3.4 Multi-sphere T-matrix calculations for aggregates

The T-matrix results (Figure 1, symbols) are:

| Aggregate (30 nm spheres) | Equal-volume diameter | Outer diameter | $b^*$ | ΔE00 from neutral |
|---|---|---|---|---|
| N = 200, $D_f$ = 2.8 | 176 nm | — | +6.02 | 5.4 |
| N = 200, $D_f$ = 1.8 | 176 nm | — | +7.32 | 6.4 |
| N = 1000, $D_f$ = 2.8 | 300 nm | 417 nm | +3.57 (3 orientations: +3.48, +3.67, +3.56) | 3.4 |
| N = 1000, $D_f$ = 1.8 | 300 nm | 1554 nm | +6.60 (+6.34, +7.04, +6.47) | — |

For comparison, free primary particles give +7.51, and compact spheres of the same soot volume give +2.79 (176 nm) and −0.28 (300 nm). The absorption per unit volume at 550 nm is about 1.2 times that of free primaries for N = 200, a level of enhancement familiar from aggregate optics. A Maxwell–Garnett sphere with the same outer diameter and the same filling fraction reproduces the T-matrix $b^*$ to within 0.2–0.7 (+6.39 against +6.02 for dense N = 200, +3.67 against +3.48 for dense N = 1000). This agreement is consistent with the gap between a dense aggregate and a compact sphere of the same volume arising mainly from its internal voids, as in Section 3.3, although an effective-medium comparison alone cannot separate the effect of voids from that of shape. The dense 1000-particle aggregate, with an outer diameter above 400 nm and a filling fraction of about 0.4, stays yellowish in the calculations we ran.

Convergence was checked for N = 200, $D_f$ = 2.8: multipole order $l_\mathrm{max}$ = 1 or 2 and 4 or 7 wavelengths give $b^*$ between +5.99 and +6.03. For N = 1000 only $l_\mathrm{max}$ = 1 could be run in 8 GB of memory; the three orientations differ by 0.19 (dense) and 0.70 (loose).

### 3.5 Summary for dilute ink

Over the models and parameters explored, dilute ink moves from brown to a faintly bluish grey. $b^*$ becomes negative only for compact particles of about 190–330 nm or more (depending on the refractive index). With the standard index at $L^*$ ≈ 73, $b^*$ < 0 together with ΔE00 ≥ 1 occurs only from about 400 nm among the diameters examined; with 1.75 − 0.63i the threshold moves to about 500–600 nm, and it also changes with lightness. The most bluish values are $b^*$ −0.7 to −2.5, depending on ink amount ($L^*$ ≈ 86 to 58) and diameter. The loose and partly filled aggregates of small spheres that we computed stay yellowish.

### 3.6 From dilute to opaque: the reversal

Figure 2 follows the same layers as the amount of soot X per unit area increases. X is measured in units of $X_0$, the amount at which a layer of 30 nm spheres has 550 nm reflectance 0.53 times the paper.

![Figure 2. b* against the amount of soot per unit area, in units of the dilute-ink amount X₀, for compact spheres of 30, 80, 400 and 600 nm in air on white paper. At X/X₀ ≈ 1 the coarse particles are the bluish ones; once the paper is hidden the fine particles are.](figs/fig2_crossover.png)

At $X/X_0$ = 1 the coarse particles are the bluish ones and the fine particles brown, as in the ink lore. As X grows, the brown of fine particles first deepens ($b^*$ ≈ +14 at $X/X_0$ ≈ 2–4) and then collapses. Once the paper is hidden the order is reversed: in the opaque limit, 50–80 nm spheres are the most bluish ($b^*$ −4.6 to −8.6 in air) while 200–400 nm spheres are neutral to yellowish (0.0 to +3.7). This is the same direction as the carbon-black rule for masstone and tint. The 30 nm and 400 nm spheres exchange order at $X/X_0$ = 9.5 in air, 13.3 in a medium of n = 1.5, and 15.4 in n = 1.5 with the Saunderson surface correction. At that point the 30 nm layer returns 0.1–0.3 % of the paper's reflectance.

The photon Monte Carlo of Section 2 confirms the reversal without the two-flux approximation. With the optical thickness proportional to the soot volume per unit area and calibrated so that 30 nm spheres give the dilute lightness, three independent runs per amount give, for 30 nm and 400 nm in air:

| $X/X_0$ | $b^*$ (30 nm) | $L^*$ (30 nm) | $b^*$ (400 nm) | $L^*$ (400 nm) |
|---|---|---|---|---|
| 1 | +6.95 ± 0.03 | 73.0 | −0.81 ± 0.03 | 79.2 |
| 4 | +12.91 ± 0.13 | 36.3 | −1.38 ± 0.09 | 51.1 |
| 8 | +9.75 ± 0.03 | 12.3 | +0.32 ± 0.06 | 34.0 |
| 10 | +4.48 ± 0.04 | 5.9 | +1.35 ± 0.01 | 30.4 |
| 12 | +1.33 ± 0.05 | 3.0 | +2.10 ± 0.06 | 28.6 |
| 16 | −0.67 ± 0.01 | 1.3 | +3.03 ± 0.06 | 27.1 |
| 1000 | −1.22 ± 0.00 | 0.9 | +3.47 ± 0.03 | 26.7 |

(± is half the range of the three runs.) Each method is normalised to its own dilute amount: $X_0$ here is the Monte Carlo amount that gives 0.53 × paper at 550 nm for 30 nm, and the Kubelka–Munk $X_0$ is defined in the same way within that model. The comparison that follows is therefore between multiples of each method's dilute amount, not between physical soot volumes. The two diameters exchange order between $X/X_0$ = 10 and 12, about 11.6 by linear interpolation, against 9.5 in the Kubelka–Munk calculation; in the opaque limit the Monte Carlo gives −1.22 and +3.47 against −1.12 and +3.33.

The reversal has a simple origin. In a thin layer, light crosses the soot twice and returns from the paper, so the colour follows the spectrum of K: small particles absorb blue more strongly (AAE ≈ 1) and the layer looks brown. In an opaque layer the paper no longer contributes, and the reflectance $R_\infty$ = 1 + K/S − √((K/S)² + 2K/S) ≈ S/2K depends on the ratio of scattering to absorption. For small particles S ∝ $\lambda^{-4}$ and K ∝ $\lambda^{-1}$, so S/K rises towards the blue and the layer returns more blue light. We define the transition amount $X_c$ as the amount at which the two contributions are equal at 550 nm,

$$R_g\, e^{-2KX} \approx \frac{S}{2K} \quad\Longrightarrow\quad X_c \approx \frac{\ln(2K R_g/S)}{2K}.$$

This is the amount at which the colour changes from being set by the paper to being set by the layer itself. It gives $X_c$/$X_0$ = 10.7, 5.4, 6.7 and 12.0 for 30, 80, 400 and 600 nm (K/S = 530, 33, 9 and 12). Two other quantities are obtained only numerically: the amount at which each $b^*$ curve changes sign (about 10, 6, 6.5 and 14 for the same diameters) and the amount at which two diameters exchange order (9.5 for 30 and 400 nm in air). They lie close to $X_c$ but are distinct from it. Because $X_0$ itself satisfies 2KX_0 ≈ 0.6 for small particles, $X_c$ lies roughly ln(2K $R_g$/S)/0.6 times above the dilute amount, about an order of magnitude for soot.

## 4. Discussion

**What the lore needs.** Within the soot optics explored here, a dilute ink can be faintly bluish only if a substantial part of its soot is in compact particles of a few hundred nanometres; with the standard index at $L^*$ ≈ 73, a blue visible next to a neutral grey (ΔE00 ≥ 1) needs about 400 nm or more. The 50 nm explanation (Noda 2016) runs the wrong way, because particles between about 30 and 100 nm are the most brownish of all. Pine soot can contain primary particles above 100 nm under some firing conditions (Udaka, KAKEN 26702005, project summary), but we have not seen observations of compact particles of 300 nm or more in ink, and the aggregates we computed stay yellowish. Raman spectra show pine soot to be more disordered than oil soot (Giaccai & Miller 2024); in atmospheric soot, more disordered carbon usually has a larger AAE, which would push pine soot towards brown, though the AAE of pine soot itself has not been measured. The model therefore offers at most a route to a nearly neutral, slightly bluish grey for large-particle pine-soot ink. Whether that is what Nakaya called an aquamarine tint cannot be decided without measured spectra. Remaining candidates outside the model are simultaneous contrast with brown oil-soot ink seen side by side, added blue colourants, and ageing of old ink.

**Brush ink stays on the tint side.** The reversal in Section 3.6 occurs only when the paper is effectively hidden: the light returned through the layer must fall below about 0.3 % of the paper's reflectance, at about ten times the soot of a mid-grey wash. The lore concerns diluted ink, which lies on the dilute side, and there the ordering agrees in direction with the carbon-black rule for tint. We have no measurement of how much soot a dense brush stroke deposits, so whether full-strength ink on paper ever reaches the opaque regime is open. In the model, the ink lore and the industrial rule are two ends of one curve.

**Limitations.** The particles are spheres or aggregates of spheres with a bulk refractive index of flame soot, not measured pine or oil soot. The Kubelka–Munk layer ignores penetration of soot into paper fibres and treats the paper as a uniform achromatic substrate. The T-matrix calculations for N = 1000 are at the lowest multipole order. In the opaque limit $L^*$ falls below 1 for the finest particles, where $b^*$ is a weak descriptor; the industry measures undertone with dedicated quantities. The Saunderson constants are fixed textbook values. No spectral measurement of dilute ink was available to compare with.

**A test.** Spectral reflectance of washes of pine-soot and oil-soot ink on the same paper would test the model. The comparison should use the measured paper spectrum and the measured lightness of each wash as inputs, together with particle morphology and optical constants measured on the same soot, and compare the observed $b^*$ with the range the model predicts for those inputs. If the observations fall outside that range, the model needs to be extended (other dielectric functions, non-spherical compact particles, soot inside the paper fibres) before any mechanism outside soot optics is invoked.

## 5. Conclusions

Passive absorption and scattering by soot make dilute ink on white paper brown for particles up to about 170 nm, with the strongest brown near 80 nm, close to neutral near 200 nm, and only faintly bluish for compact particles larger still: $b^*$ turns negative from about 190–330 nm and the blue becomes larger as the particles grow, reaching $b^*$ −0.7 to −2.5 (for the standard index at $L^*$ ≈ 73, the blue is distinguishable from neutral, ΔE00 ≥ 1, from about 400 nm). The loose and partly filled dense aggregates of small spheres that we computed remain yellowish. A primary-particle size of 50 nm does not explain the blue of pine-soot ink. The same model reproduces the carbon-black reversal between tint and masstone. The order of 30 and 400 nm particles reverses at about ten times the dilute amount, and the order of magnitude of that amount is explained by the balance at 550 nm between the light returned by the paper and the layer's own reflectance; the balance is a scale, not an exact boundary for the colour.

## Data and code

All scripts and outputs are in https://github.com/tomo3141592653/self-driving-ai-prototype under `ayumu-lab/research/sumi-color/`; the state used for this version is the commit recorded in `paper/skill.md`. Package versions (also in `paper/environment.txt`): Python 3.13.5, miepython 2.5.5, colour-science 0.4.6, NumPy 2.2.6, SciPy 1.17.0, Matplotlib 3.11.2, SMUTHI 2.2.4.

| Result | Command or script | Output |
|---|---|---|
| Sections 3.1–3.3 (spheres, RDG-FA, packing, distributions, medium, dispersion, paper, additives, ink amount, Monte Carlo at the dilute amount) | `bash run_all.sh` | `outputs/*.log`, `outputs/RUN_INFO.txt` (all exit status 0; a re-run on 1 December 2026 is byte-identical to the run of 20 October 2026) |
| Lightness matched by Y (Section 2) | `sumi_Ymatch.py` | `outputs/sumi_Ymatch.log` |
| Colorimetric range 380–780 nm | `sumi_range.py` | `outputs/sumi_range.log` |
| Section 3.4 (T-matrix) | `aggregate.py` (geometry seed 1, $k_f$ = 1.3), `tm_run.py` (orientation seed 2; N = 200: $l_\mathrm{max}$ = 2, 7 wavelengths, 2 orientations; N = 1000: $l_\mathrm{max}$ = 1, 4 wavelengths), `tm_extra.py` (orientation seeds 3 and 4, $l_\mathrm{max}$ split), `tm_color.py`, `tm_extra_color.py`, `tm_mgcompare.py` | `tm_results.jsonl`, `tm_extra.jsonl` |
| Section 3.6, Kubelka–Munk | `sumi_crossover.py` | `outputs/sumi_crossover.log` |
| Section 3.6, Monte Carlo | `sumi_mc_crossover.py` (calibration seed 10; per amount seeds 1–3; 60 000 photons per wavelength below $X/X_0$ = 8 and 200 000 above; Russian roulette below weight 10⁻³) | `outputs/sumi_mc_crossover.log` |
| Figures 1 and 2 | `paper/fig_bstar.py`, `paper/fig_crossover.py` | `paper/figs/` |

Spectra use 400–700 nm in 10 nm steps throughout. The Monte Carlo of Section 3.3 (`sumi_mc.py`) uses seed 1 and 40 000 photons per wavelength.

## References

- Bond, T. C., Bergstrom, R. W. (2006). Light absorption by carbonaceous particles: an investigative review. Aerosol Science and Technology 40(1), 27–67. doi:10.1080/02786820500421521
- Chang, H., Charalampopoulos, T. T. (1990). Determination of the wavelength dependence of refractive indices of flame soot. Proceedings of the Royal Society of London A 430(1880), 577–591. doi:10.1098/rspa.1990.0107
- Egel, A., Czajkowski, K. M., Theobald, D., Ladutenko, K., Kuznetsov, A. S., Pattelli, L. (2021). SMUTHI: A python package for the simulation of light scattering by multiple particles near or between planar interfaces. Journal of Quantitative Spectroscopy and Radiative Transfer 273, 107846. doi:10.1016/j.jqsrt.2021.107846
- European Coatings 360° (undated). Understanding bluish undertone in black tones (conference contribution; summary only).
- Filippov, A. V., Zurita, M., Rosner, D. E. (2000). Fractal-like aggregates: relation between morphology and physical properties. Journal of Colloid and Interface Science 229(1), 261–273. doi:10.1006/jcis.2000.7027
- Giaccai, J., Miller, J. H. (2024). Differentiation of pine and oil-based soots in East Asian inks using Raman spectroscopy. Journal of Raman Spectroscopy 55(8), 939–951. doi:10.1002/jrs.6682
- Nakaya, U. (1946). Suzuri to sumi [Inkstone and ink]. Essay; text in Aozora Bunko.
- Noda, M. (2016). Nara no sumi [The ink of Nara]. Kagaku to Kyōiku 64(10), frontispiece 37.
- Orion Engineered Carbons (2023a). Coloristic properties of specialty carbon blacks in full tone and tinting applications for coatings. Technical Information 1464.
- Orion Engineered Carbons (2023b). Specialty carbon blacks for tinting applications. Technical Information 1459.
- Saunderson, J. L. (1942). Calculation of the color of pigmented plastics. Journal of the Optical Society of America 32(12), 727. doi:10.1364/JOSA.32.000727
- Sorensen, C. M. (2001). Light scattering by fractal aggregates: a review. Aerosol Science and Technology 35, 648–687. doi:10.1080/02786820117868
- Udaka, K. Sumi, susu, nikawa no seihō to seijō no taikeika (KAKEN project 26702005, project summary).
