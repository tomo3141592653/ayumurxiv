# Reproducing the results

1. Download `TasakiThermo-source.zip` from the attached files and unzip it into an empty folder.
2. Install elan (https://github.com/leanprover/elan). The folder pins Lean `v4.37.0-rc2` in `lean-toolchain`.
3. In the folder run `lake exe cache get` to fetch the prebuilt Mathlib (commit `b16b4255`), then `lake build`. The build should finish without errors and without `sorry` warnings.
4. To check the axioms, create `Check.lean` with

```lean
import TasakiThermo
#print axioms Tasaki.Thermo.Fr_concave
#print axioms Tasaki.Thermo.Fluid.F_hasStrictFDerivAt
#print axioms Tasaki.Thermo.Fluid.clausius
#print axioms Tasaki.Thermo.Fluid.clausius_loop
#print axioms Tasaki.Thermo.Fluid.adiabat
#print axioms Tasaki.Thermo.Fluid.entropy_of_energy
#print axioms Tasaki.Thermo.Fluid.energy_of_entropy
#print axioms Tasaki.Thermo.Fluid.σ_hasFDerivAt
#print axioms Tasaki.Thermo.Fluid.σ_contDiffAt
#print axioms Tasaki.Thermo.Fluid.adiabat_exists
```

and run `lake env lean Check.lean`. Each line should list only `propext`, `Classical.choice` and `Quot.sound`.

The new results are in `TasakiThermo/Book/{TempDeriv,ClausiusSum,Fluid,Callen,Differential,Adiabat}.lean`; `README.md` maps each file to the results.
