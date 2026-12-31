"""大きい対の帯の強さを乱数ベクトルで。TrpC・TrpD に同じ乱数を使う。方法は 2611.00006 の band_trace.py と同じ（窓のぼかし 0.3 MHz）。
使い方: trace.py <FAD> <Trp> <本数> <seed>; # no-test"""
import sys, time
from core import *
from scipy.sparse.linalg import expm_multiply, eigsh
a, b, nv, seed = map(int, sys.argv[1:5]); sig, lo, hi = 0.3, 75.0, 85.0; R = rotation_CtoD()[0][1]
for nm, rot, D in (('C', None, DC), ('D', R, DD)):
    H, SA, SB = pair(nuclei('fad', a), nuclei('trp', b, rot=rot), D, field()); H = H.tocsr(); V = [(SA[k] + SB[k]).tocsr() for k in range(3)]; N = H.shape[0]
    f = eigsh(H, 1, which='LA', return_eigenvectors=False)[0] - eigsh(H, 1, which='SA', return_eigenvectors=False)[0]
    dt = 1 / (4 * f); nt = int(np.sqrt(np.log(1e10) / (2 * np.pi**2)) / sig / dt) + 2; t = np.arange(nt) * dt
    with np.errstate(all='ignore'): G = np.where(t > 0, (np.exp(2j * np.pi * hi * t) - np.exp(2j * np.pi * lo * t)) / (2j * np.pi * t), hi - lo)
    G = G * np.exp(-2 * np.pi**2 * sig**2 * t**2) * dt; G[0] /= 2; G[-1] /= 2
    rng = np.random.default_rng(seed); est = []; Hs = -2j * np.pi * dt * H
    for k in range(nv):
        t0 = time.time(); r = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2); X = np.stack([r] + [v @ r for v in V], axis=1); tot = 0
        for n in range(nt):
            if n: X = expm_multiply(Hs, X)
            tot += G[n] * sum(np.vdot(X[:, 0], V[k2] @ X[:, 1 + k2]) for k2 in range(3))
        est.append(2 * tot.real / N); print(nm, k, '%.4e' % est[-1], round(time.time() - t0), 's', flush=True)
    print(f'{nm} FAD{a}·Trp{b} N={N} S={np.mean(est):.4e} ± {np.std(est, ddof=1)/np.sqrt(nv):.1e} ({nv}本)', flush=True)
