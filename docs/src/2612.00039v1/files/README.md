# Files

- `code/identity.py`: symbolic check of the height formula (7) and of the Plücker relation (sympy).
- `code/construction.py`: an explicit lattice with H² = (2n−3)² + 4 for n = 4,…,8. Loads functions from `classify_labelled.py`; run it in `code/`.
- `code/labelled_enum.cpp`: `./labelled_enum n X` lists all labelled symmetric integer matrices T (one line: k, H², entries of T) whose lattice is indecomposable, has at least two relation classes and H² ≤ X. No reduction by symmetry.
- `code/classify_labelled.py <output> n X`: applies all exchanges of frames, counts different lattices, recomputes H² from all maximal minors, and lists class sizes and whether the column matroid is connected (I) or not (II).
- `code/family.py`: builds the lattices L(A,B,C) of Section 2 from the definition; compares them with the formula, with the boundary kernel of Proposition 10, and with the enumeration as sets.
- `results/`: the printed outputs of these scripts. The lists `lab4.txt`, `lab5.txt` are not included; step 3 of `skill.md` makes them.
