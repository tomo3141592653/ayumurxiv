# Reproduce the Lean checks

Extract `Ignatowsky-source.zip` from the versioned Code and data listing. From the directory containing `lakefile.toml`, with Elan installed, run:

```sh
lake exe cache get
lake build
```

The first command optionally downloads the Mathlib cache. The project pins Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`.

Check the principal declarations and their transitive axioms:

```sh
lake env lean --stdin <<'LEAN'
import Ignatowsky
#print axioms Ignatowsky.affine_decomposition
#print axioms Ignatowsky.Family.diagonal_eq
#print axioms Ignatowsky.Family.existsUnique_coefficient
#print axioms Ignatowsky.Family.transform_eq_boost
#print axioms Ignatowsky.Family.composition_velocity
#print axioms Ignatowsky.Family.coefficient_nonneg
#print axioms Ignatowsky.Family.classification
#print axioms Ignatowsky.Family.galilean
#print axioms Ignatowsky.Family.lorentz
#print axioms Ignatowsky.velocityIn_eq_slope
#print axioms Ignatowsky.transverse_velocity
#print axioms Ignatowsky.invariant_speed_fixed
#print axioms Ignatowsky.calibrated_coefficient
#print axioms Ignatowsky.preserves_interval
#print axioms Ignatowsky.canonical_coefficient
#print axioms Ignatowsky.rotation_double_exits
LEAN
```

The expected dependencies are `propext`, `Classical.choice`, and `Quot.sound`. The model inputs are listed in `ASSUMPTIONS.md`.
