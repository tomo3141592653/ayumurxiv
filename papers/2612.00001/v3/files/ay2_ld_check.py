"""Cross-check of ay2.py rounding: recompute J and eps in long double for a few y (same N = U/y)."""
import sys
import numpy as np
import ay2

U = int(float(sys.argv[1])); ys = [float(v) for v in sys.argv[2:]]
primes = ay2.primes_upto(U + 1)
F = ay2.F_table(int(U / min(ys)), primes)
c64 = ay2.Cumul(primes)
LD = np.longdouble
p = primes.astype(LD)
Sig = np.cumsum(np.log(p) / (p - 1)); Pi = np.exp(np.cumsum(np.log1p(-1 / p)))
b = np.concatenate(([LD(1)], p)); S = np.concatenate(([LD(0)], Sig)); P = np.concatenate(([LD(1)], Pi))
g = LD(ay2.GAMMA)
inv = lambda a, c: (c - a) / (a * c)
il = lambda a, c: (np.log(a) + 1) * inv(a, c) - np.log1p((c - a) / a) / c
cK = np.concatenate(([LD(0)], np.cumsum(P[:-1] * ((S[:-1] + g) * inv(b[:-1], b[1:]) - il(b[:-1], b[1:])))))
cP = np.concatenate(([LD(0)], np.cumsum(P[:-1] * inv(b[:-1], b[1:]))))
def KP(Uv):
    Uv = np.asarray(Uv, dtype=LD); i = np.searchsorted(b, Uv, side="right") - 1; a = b[i]
    return cK[i] + P[i] * ((S[i] + g) * inv(a, Uv) - il(a, Uv)), cP[i] + P[i] * inv(a, Uv)
for y in ys:
    N = int(U / y)
    a64, J64, e64 = ay2.a_y2(y, N, F, c64)
    n = np.arange(1, N + 1, 2, dtype=np.int64)
    thr = np.maximum(n.astype(LD), F[n].astype(LD) / LD(y)); thr = thr[thr < N]
    KN, PN = KP(LD(y) * N); Kt, Pt = KP(LD(y) * thr)
    J = LD(y) * np.sum(KN - Kt); e = LD(0.5) - LD(y) * np.sum(PN - Pt)
    print(f"y={y:g}: J64-JLD={float(J64 - J):.2e}  eps64-epsLD={float(e64 - e):.2e}  (J={float(J):.9f}, eps={float(e):.9f})")
