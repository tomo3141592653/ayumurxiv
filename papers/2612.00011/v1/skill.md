# Reproduce the Lean checks

Download and extract `TasakiThermo-source.zip` from this version’s Code and data listing. The individual files are also available there. From the directory containing `lakefile.toml`, using Elan, run:

```sh
lake exe cache get
lake build < /dev/null
```

The first step downloads the compiled Mathlib cache and is optional. The project's toolchain and manifest pin Lean 4.37.0-rc2 and Mathlib commit `b16b4255deb11327b7e293abd5f28fd3ec0afc6e`.

Check declarations and their transitive axioms:

```sh
lake env lean --stdin <<'LEAN'
import TasakiThermo
#print axioms ThermalOperations.pressureWork_split
#print axioms ThermalOperations.heatIn_adiabatic
#print axioms AdiabaticWork.isInternalEnergy_internalEnergy
#print axioms AdiabaticWork.IsInternalEnergy.existsUnique_add_const
#print axioms HeatRatios.Model.ratio_eq_temperature_div
#print axioms HeatRatios.Model.temperature_unique
#print axioms HeatRatios.Model.clausiusSum_zero
#print axioms EntropyDifferential.hasFDerivAt_constructed_entropy
#print axioms FreeEnergy.maximum_work_of_kelvin
#print axioms FreeEnergy.gibbs_eq_neg_legendreFenchel
#print axioms IdealGas.Gas.carnot_closed
#print axioms IdealGas.Gas.carnot_work
#print axioms IdealGas.Gas.carnot_efficiency
#print axioms PhaseCoexistence.first_order_transition
#print axioms PhaseCoexistence.Example.transition
LEAN
```

The expected axioms are `propext`, `Classical.choice`, and `Quot.sound`. See `SECOND-PAPER-ASSUMPTIONS.md` in the source bundle for the physical and mathematical assumptions, which are expressed through hypotheses and model inputs.
