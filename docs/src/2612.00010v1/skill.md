# Reproduce the Lean checks

The versioned Code and data listing contains a complete Lean source tree. Download the attached files into one directory, preserving their paths, or obtain the corresponding version directory from this public archive. The directory containing `lakefile.toml` is the project root. Install Elan and run these commands there:

```sh
lake exe cache get
lake build < /dev/null
```

The cache step is optional. It downloads compiled Mathlib dependencies. The checked-in `lean-toolchain` and `lake-manifest.json` pin the versions. Leave the manifest in place for reproduction.

Check the principal declarations and their transitive axioms:

```sh
lake env lean --stdin <<'LEAN'
import TasakiThermo
#print axioms LYSpace.exists_entropy
#print axioms LYSpace.IsEntropy.unique
#print axioms LYSpace.MixingSystem.concave_entropy
#print axioms LYSpace.Reservoir.existsUnique_temperature
#print axioms LYSpace.Reservoir.isThermalEquilibrium_iff_temperature_eq
#print axioms LYSpace.IsEntropy.carnot_efficiency_le
#print axioms LYSpace.IsEntropy.carnot_efficiency_eq_iff
#print axioms LYSpace.toy_final_temperature_counterexample
#print axioms LYSpace.toy_reversible_isothermal_cycle
LEAN
```

The expected dependency list for each declaration is `propext`, `Classical.choice`, and `Quot.sound`. The hypotheses on the thermodynamic system remain explicit in the theorem statements. There is no generated numerical data.
