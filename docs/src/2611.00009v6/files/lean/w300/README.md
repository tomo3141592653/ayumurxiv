# Window statement for K ≤ 300 (Erdős 542, node R2.H2), split into modules

- `W300/Core.lean`: the certificate theorem with sub-bands (`WindowCertQ.window_of_certificate_Q`) and its lemmas (Mathlib only).
- `W300/Table.lean`: the weight table, B = 6, Q = 2, K = 300, scale 10⁹ (entries indexed by z = ⌊2n/m⌋ and gcd(m, 6)).
- `W300/Cover0.lean` … `Cover8.lean`: the local covers, decided by the kernel on ranges of z.
- `W300/LogMass.lean`: rational upper bounds for log(1 + 1/z) and the mass inequality.
- `W300/Final.lean`: assembles everything into `Cert300.window_le_300` and prints its axioms.

Build (about nine minutes, each step below 6 GB of memory):

    FC=/path/to/formal-conjectures ./build.sh Table Core LogMass Cover0 Cover1 Cover2 Cover3 Cover4 Cover5 Cover6 Cover7 Cover8 Final

Expected last log (`build/Final.log`): `'Cert300.window_le_300' depends on axioms: [propext, Classical.choice, Quot.sound]`.
The certificate is `cert_K300_B6_Q2.json`, produced by `lp_subband.py 300 6 2` and `make_cert.py 300 6 2 1000000000 20`.
