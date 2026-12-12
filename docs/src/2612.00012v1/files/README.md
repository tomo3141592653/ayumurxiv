# Ignatowsky derivation in Lean 4

A formalization of the origin and normalization of collinear inertial boosts from homogeneous coordinates, reflection, reciprocity and closure. See the [paper](PAPER.md) and [assumptions](ASSUMPTIONS.md).

```sh
lake exe cache get
lake build
```

The toolchain and Mathlib revision are pinned by `lean-toolchain` and `lake-manifest.json`.

| Module | Checked result |
|---|---|
| `Homogeneity` | Affine decomposition of continuous changes of coordinates with homogeneous increments. |
| `Boosts` | Equal diagonals, the unique universal coefficient, and normalization. |
| `Kinematics` | Velocity composition, nonnegative coefficient, the Galilean and Lorentz forms, invariant slopes and conditional calibration. |
| `Models` | A family for every nonnegative coefficient and a rotation example illustrating the clock/closure assumption. |
