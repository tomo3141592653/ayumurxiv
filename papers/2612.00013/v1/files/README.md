# Information thermodynamics in Lean 4

The finite classical Landauer equality, a cyclic Maxwell demon and limits on quantum copying. See the [paper](PAPER.md) and the [physical assumptions and mathematical interfaces](ASSUMPTIONS.md).

```sh
lake exe cache get
lake build
```

The Lake manifest pins Mathlib and the toolchain file pins Lean.

| Modules | Checked results |
|---|---|
| `Entropy`, `Reset` | Finite Gibbs heat identity, mutual information, correlated reset balance and Landauer inequality. |
| `Demon` | XOR recording, Szilard expansion work, the cycle bound, partial reset by SWAP and zero-energy unrecording with side information. |
| `Broadcast`, `BroadcastDilation`, `BroadcastSpectral` | No broadcasting of noncommuting mixed inputs on joint support, and a broadcasting isometry for a common diagonal basis. |
| `Cloning` | Two-input fidelity ceiling after discarding the environment, exact no-cloning and overlap preservation through fixed-blank reset. |
