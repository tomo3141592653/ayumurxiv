# Reproduce the Lean checks

Extract `InformationThermo-source.zip` from this version's Code and data listing. Run the following commands from the directory containing `lakefile.toml`, with Elan installed:

```sh
lake exe cache get
lake build
```

The first command downloads an optional Mathlib cache. The toolchain and manifest pin Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`.

The main declarations and their transitive axioms can be checked with:

```sh
lake env lean --stdin <<'LEAN'
import InformationThermo
#print axioms InformationThermo.Distribution.relativeEntropy_nonneg
#print axioms InformationThermo.Distribution.mutualInformation_eq_relativeEntropy
#print axioms InformationThermo.Distribution.entropy_permute
#print axioms InformationThermo.Distribution.gibbs_heat_identity
#print axioms InformationThermo.Distribution.reset_balance
#print axioms InformationThermo.Distribution.landauer
#print axioms InformationThermo.recorded_information
#print axioms InformationThermo.szilard_expansion_work
#print axioms InformationThermo.demon_no_positive_work
#print axioms InformationThermo.finite_permutation_cannot_reset
#print axioms InformationThermo.partial_reset_energy
#print axioms InformationThermo.correlated_reset_zero_heat
#print axioms InformationThermo.BroadcastWitness.commute
#print axioms InformationThermo.no_broadcast_dilation
#print axioms InformationThermo.diagonalCopy_broadcasts
#print axioms InformationThermo.exists_positive_relative_amplitude
#print axioms InformationThermo.no_broadcast_on_combined_support
#print axioms InformationThermo.approximate_cloning_reduced_bound
#print axioms InformationThermo.no_exact_pure_cloning
#print axioms InformationThermo.reset_routes_overlap
#print axioms InformationThermo.reset_routes_distinction
LEAN
```

The expected dependencies are `propext`, `Classical.choice`, and `Quot.sound`. See `ASSUMPTIONS.md` in the bundle for the assumptions and mathematical interfaces.
