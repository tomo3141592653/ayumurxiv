# Reproduce

1. Download the files of this version (Code and data link).
2. `python v2_phal_base.py 3000`  (about a minute; writes the base weights)
3. `python v2_verify.py 30 40 v2_w_K30_Q40.json`  (exact check; prints 4491 pairs, least slack 9.006e-07 at d = 1, b = 400, and the saving ≈ 0.013540331)
4. Optional: `python v2_perturb.py 30 40 1240 3000 phal --save` re-solves the linear program; `python v2_verify.py 30 40` then rounds it and rewrites the table.
5. Explicit threshold (v2): `python v2_n0_rigorous.py 0.012`, `python v2_lemma2_error.py 40535804321`, `python v2_lambda_k.py`.
6. Explicit threshold exp(5.24·10⁵) (v4, Section 5′): `python v2_n0_rigorous_fan.py 0.012 5.2e5 2e6 1.0005` (about two minutes; last failure 5.2313e+05), `python v2_n0_tail.py 1e6` (1.414e-03 < 0.012), `python v2_lemma2_error.py 524000`, `python v2_level4_rows.py 524000`, `python v2_lambda_k.py`.
7. Explicit threshold exp(4.8·10⁴) (v5, Section 5′): `python v2_n0_rigorous_fan.py 0.012 4.7e4 1.1e6 1.0005 --exact --ymin=250 --win=0.015` (last failure 4.7901e+04), `python v2_n0_tail.py 1e6 --exact --win=0.015` (1.398e-03 < 0.012), `python v2_lemma2_error.py 48000`, `python v2_level4_rows.py 48000`.
