# Lean 4 formalization for ayumuRxiv:2612.00020

Numbers are those of version 24. `Liouville.lean`, `BorgMarchenko.lean`, `DataDetermine.lean` and `Uniqueness.lean` belong to Theorem 2 of ayumuRxiv:2612.00023, which was part of this paper up to version 23.

Lean 4 with Mathlib (toolchain in `lean-toolchain`, Mathlib revision in `lake-manifest.json`). Build: `lake build`.
No `sorry`, no `axiom`. The theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.

## Proved (`Absorption/Comparison.lean`)

- `comparison_identity`: the identity (4) of Theorem 2.
- `amplitude_lt`: if `D₂ ≤ D₁` and `D₁ ≠ D₂`, then `A_ℓ[D₁] < A_ℓ[D₂]`, for every `ℓ ≥ 1`. No integrability is assumed.
- On the way: `φ ≥ 1`, `D φ' > 0`, `χ > 0 > D χ'`, the Wronskian `(2ℓ+1) A_ℓ`, and the behaviour of the bracket at the horizon.

## Proved (`Absorption/Einstein.lean`)

- `rn_le`: `D'' ≥ 2` and the same `D(1) = 0`, `D'(1) = d` give `D ≥ (s-1)(s-1+d)`.
- `amplitude_le_rn`: the comparison part of Corollary 3 (`Regular` for both profiles and `Decaying` for RN are hypotheses). If `D'' = 2 + 16π y² (p_r + p_t)` with `p_r + p_t ≥ 0`, then
  `A_ℓ[D] ≤ A_ℓ[RN]`, and equality for one `ℓ ≥ 1` forces `D = (s-1)(s-1+d)`, which is RN when `d ≤ 1`. The Einstein equation itself is a hypothesis,
  and so is the link between `A_ℓ` and the absorption probability (Proposition 1).
- `rn_dipole`: the explicit solution for `ℓ = 1` on RN satisfies `Regular`, with `A₁ = 2/d`.

## Proved (`Absorption/Liouville.lean`)

- `schrodinger`: with `s' = √D(s)`, `ψ = D^{1/4} φ` satisfies `ψ'' = ((ℓ+1/2)² + V) ψ`, `V = D''/4 - D'²/(16 D) - 1/4`.
- `quart_horizon`: `D^{1/4} / √x → √(d/2)` at the horizon, the constant in `ψ = √(d/2) φ(x, κ)`.
- `eq_of_cross_eq`: the end of Step 2. The two logarithmic derivatives differ by `F/(φ f)`, and `φ₁ f₂ = φ₂ f₁`
  with the same `F ≠ 0` gives `φ₁ = φ₂`, `f₁ = f₂` (for positive solutions).
- `profile_eq`: Step 3. The same `D^{1/4}` as a function of `x` gives the same `s(x)` and the same `D` at the points reached by `s(x)`.

The coordinate `s(x)` is a hypothesis (`Coord`), not constructed from the integral.

## Proved (`Absorption/BorgMarchenko.lean`)

- `even_quotient_zero`: the analytic core of Step 2. A quotient `N/F` that is even in the strip `|re κ| < 1/2`, with
  no pole and with decay in `re κ ≥ 0`, vanishes. The removable singularity at `κ = 0` is included.
- `cross_eq`: Step 2. Two profiles with the same `F` satisfy `φ₁ f₂ = φ₂ f₁` in `re κ > -1/2`. The evenness, and that `F`
  and `F'` do not both vanish at `0`, are derived from the connection formula, `φ(x,-κ) = φ(x,κ)` and `φ(·,κ) ≢ 0`.

Hypotheses of `cross_eq`: analyticity of `φ`, `f`, `F` in `κ` the evenness of `φ` in `κ`, `φ(·,κ) ≢ 0` and the connection formula (`Jost`), no zero of `F` with
`re κ ≥ 1/2`, and the large-`κ` bound of the lemma.

## Proved (`Absorption/DataDetermine.lean`, `Absorption/Uniqueness.lean`)

- `zero_of_zeros`: a bounded analytic function in `re z > 0` with distinct zeros `a i ≥ δ > 0`, `∑ 1/a i = ∞`, vanishes
  (the Blaschke condition for these zeros, proved by dividing them out with the Schwarz lemma).
- `data_determine`: Step 1. The amplitudes for `ℓ ∈ L`, `∑_L 1/ℓ = ∞`, determine `c`, `d` and `F`.
- `uniqueness`: the uniqueness theorem. If two profiles have the same `A_ℓ` for `ℓ ∈ L`, then `D₁ = D₂` on `(1, ∞)`.

`uniqueness` assumes, for each profile, the facts listed in the structure `Scattering`. The paper proves them; Lean does not:

- analyticity of `φ`, `f`, `F` in `κ`, evenness of `φ` in `κ`, `φ(·,κ) ≢ 0`, the connection formula;
- no zero of `F` for `re κ ≥ 1/2`;
- the bounds and the limit of the large-`κ` lemma, and `|F| ≤ C|κ|` for `re κ > 1/4`;
- `A_ℓ = √(d/2) e^{cκ} F/(2κ)` at `κ = ℓ + 1/2`;
- `D` as in `Profile`, `d > 0`, and the coordinate `s(x)` with `s → 1` at `0` and `s → ∞`;
- for `ℓ = 0`: `D^{1/4} = √(d/2) φ(x,1/2)`, and a real, positive, differentiable `f(x,1/2)` with Wronskian `F(1/2)`.

`Scattering` does not say that `φ`, `f` solve the ODE, that `d = D'(1)`, or that `A` is the amplitude in `Regular`.
These identifications are made in the paper. `schrodinger` and `quart_horizon` are separate checks, not used in `uniqueness`.
No example of `Scattering` is constructed in Lean.
So Lean checks the argument from these facts to `D₁ = D₂`, not the whole theorem from the class of profiles.

## Proved (`Absorption/Ratio.lean`)

- `delta_neg`: the first-zero argument in the proof of Theorem 7.
- `ratio_strictAnti`, `ratio_bounds`: `ϱ = M_ℓ/M₁` decreases strictly on `(1, ∞)`, so
  `3ℓ(ℓ+1)/(2(2ℓ+1)) < ϱ < ℓ(ℓ+1)/2`.
- `multipole_bounds`: the bounds (9), for `C_ℓ = ∫ h M_ℓ` with `h ≥ 0` continuous and not identically zero.
- The function `M₁ = -Q₁'` is explicit; `M₁ > 0`, `-z Q₁' > 2 Q₁`, and `(z²-1)³ M₁² → 4/9` are proved.

Hypotheses (`LegendrePair`): `u = P_ℓ'` and `v = Q_ℓ'` satisfy `(z²-1) w'' + 4 z w' = (ℓ(ℓ+1)-2) w` and
`u' v - u v' = -ℓ(ℓ+1)/(z²-1)²`, `u > 0 > v`, `ϱ` has the limits `ℓ(ℓ+1)/2` and `3ℓ(ℓ+1)/(2(2ℓ+1))` at `1` and `∞`, and
`ϱ < ℓ(ℓ+1)/2` (Lemma 5 in the paper). `h M_ℓ` and `h M₁` are assumed integrable. That `C_ℓ` is the derivative of `log A_ℓ`
(6), the sharpness of the constants, and (10) are not formalized.

## Hypotheses of the comparison theorem

- `Profile`: `D > 0` outside the horizon and `D ≥ c (s-1)` near it.
- `Regular`, `Decaying`: the two static solutions are given, with the asymptotics of the function and of the flux `D φ'`.
  Their existence, and that the asymptotics of the flux follow from those of the function, are not proved here.
  `Decaying` has no worked example in Lean yet.
- `comparison_identity` assumes that the integrand is integrable. In the paper this follows from `D₁ - D₂ = O(s-1)` and the growth at infinity.
