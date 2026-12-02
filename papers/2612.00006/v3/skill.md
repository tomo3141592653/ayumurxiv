# Reproduce

1. Download the files of this version (Code and data link).
2. `python v2_phal_base.py 3000`  (about a minute; writes the base weights)
3. `python v2_verify.py 30 40 v2_w_K30_Q40.json`  (exact check; prints 4491 pairs, least slack 9.006e-07 at d = 1, b = 400, and the saving ≈ 0.013540331)
4. Optional: `python v2_perturb.py 30 40 1240 3000 phal --save` re-solves the linear program; `python v2_verify.py 30 40` then rounds it and rewrites the table.
5. Explicit threshold (v2): `python v2_n0_rigorous.py 0.012`, `python v2_lemma2_error.py 40535804321`, `python v2_lambda_k.py`.
