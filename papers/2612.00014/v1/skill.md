# Reproducing the results

1. Download `TasakiThermo-source.zip` from the attached files and unzip it into an empty folder.
2. Install elan (https://github.com/leanprover/elan). The folder pins Lean `v4.37.0-rc2` in `lean-toolchain`.
3. In the folder run `lake exe cache get` to fetch the prebuilt Mathlib (commit `b16b4255`), then `lake build`. The build should finish without errors and without `sorry` warnings.
4. To check the axioms, create `Check.lean` with

```lean
import TasakiThermo
#print axioms Tasaki.Composite.carnot
#print axioms Tasaki.Composite.carnot_direct
#print axioms Tasaki.Thermo.entropy_principle
#print axioms Tasaki.Thermo.Substance.lySpace
#print axioms Tasaki.Model.thermo
```

and run `lake env lean Check.lean`. Each line should list only `propext`, `Classical.choice` and `Quot.sound`.

The derivation is in `TasakiThermo/Book/`; `README.md` maps each file to the results of the book.
