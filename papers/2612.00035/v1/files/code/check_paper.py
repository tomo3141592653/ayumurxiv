"""Checks of statements written only in the paper: the lattices of the proposition on exceptional directions
(isotropy, primitivity, polynomial), deg/rank-one formula, and the Poisson cumulant normalisation."""
import itertools, numpy as np
from math import gcd, gamma
rng = np.random.default_rng(3)
def minors_gcd(M):
    g = 0
    for S in itertools.combinations(range(M.shape[1]), M.shape[0]): g = gcd(g, abs(round(np.linalg.det(M[:, S]))))
    return g
def iso(M): n = len(M); return (M[:, :n] @ M[:, n:].T == (M[:, :n] @ M[:, n:].T).T).all()
def P(M, z): n = len(M); return np.linalg.det(M[:, :n] * z + M[:, n:])
for n in range(3, 7):
    for r in range(1, n):
        I = list(range(r)); K = list(range(r, n)); e = np.eye(2*n, dtype=int); f = e[n:]
        M = np.array([e[I].sum(0) + f[K[0]], e[K].sum(0) + f[I[0]]] + [f[i]-f[I[0]] for i in I[1:]] + [f[k]-f[K[0]] for k in K[1:]])
        z = rng.normal(size=n) + 1j*rng.uniform(.2, 2, n)
        assert iso(M) and minors_gcd(M) == 1 and abs(abs(P(M, z)) - abs(z[I].sum()*z[K].sum() - 1)) < 1e-9
print("exceptional lattices ok (n=3..6)")
for _ in range(200):
    n = int(rng.integers(2, 6)); h = rng.integers(1, 4, n) * rng.choice([1, -1], n)
    if np.gcd.reduce(h) != 1: continue
    g = int(rng.integers(1, 4)); v = rng.integers(-3, 4, n)
    # basis of h^perp from the unimodular completion (integer row reduction of h)
    U = np.eye(n, dtype=int); a = h.copy()
    while np.count_nonzero(a) > 1:
        i = min((k for k in range(n) if a[k]), key=lambda k: abs(a[k]))
        for k in range(n):
            if k != i and a[k]: q = a[k] // a[i]; a[k] -= q*a[i]; U[k] -= q*U[i]
    B = np.array([U[k] for k in range(n) if a[k] == 0])
    M = np.vstack([np.concatenate([g*h, v]), np.hstack([np.zeros_like(B), B])]); z = rng.normal(size=n) + 1j
    assert iso(M) and abs(abs(P(M, z)) - abs(g*(h*h*z).sum() + h@v)) < 1e-7
print("rank-one formula ok")
# n=4 example: M=((1,1,1,1),(0,1,2,4)), A=0; L = {(kM|w): w M^t = 0}
m = np.array([0, 1, 2, 4]); Mr = np.array([[1]*4, m]); K = np.array([[1, -2, 1, 0], [3, -4, 0, 1]])
M = np.vstack([np.hstack([Mr, 0*Mr]), np.hstack([0*K, K])]); th = np.array([-3, 8, -6, 1]); z = rng.normal(size=4) + 1j
assert not (Mr @ K.T).any() and iso(M) and minors_gcd(M) == 1
assert abs(abs(P(M, z)) - abs(sum((m[i]-m[j])**2*z[i]*z[j] for i in range(4) for j in range(i)))) < 1e-9
assert all(sum(S) for r in range(1, 4) for S in itertools.combinations(th, r))      # no proper partial sum vanishes
b = .1; Hs = [(abs(P(M, -t*th + 1j*b)) * abs(P(M, t*th + 1j*b)))**.5 for t in (0, .37, 2., 11.)]
print("n=4 example: H =", np.round(Hs, 9), "35 b^2 =", round(35*b*b, 9), "< 4 b =", 4*b); assert np.ptp(Hs) < 1e-7 and abs(Hs[0] - .35) < 1e-9
# rank form P = +-q det(A + sum z_j v_j v_j^t), the identity for (H/d)^4 and the bound on X, Y, for random L
def rand_L(n):
    C = np.zeros((n, n), int); D = np.eye(n, dtype=int)
    for _ in range(rng.integers(2, 7)):
        k = rng.integers(3)
        if k == 0: S = np.triu(rng.integers(-1, 2, (n, n))); S = S + np.triu(S, 1).T; D = D + C @ S
        elif k == 1:
            for j in range(n):
                if rng.random() < .6: C[:, j], D[:, j] = -D[:, j].copy(), C[:, j].copy()
        else: i, j = rng.permutation(n)[:2]; e = rng.choice([1, -1]); C[:, j] += e*C[:, i]; D[:, i] -= e*D[:, j]
    return C, D
def echelon(C, D):                                              # integer row operations: C -> (C1; 0)
    C, D = C.copy(), D.copy(); r = 0
    for j in range(C.shape[1]):
        while np.count_nonzero(C[r:, j]) > 0:
            nz = [i for i in range(r, len(C)) if C[i, j]]; i = min(nz, key=lambda i: abs(C[i, j]))
            C[[r, i]] = C[[i, r]]; D[[r, i]] = D[[i, r]]
            for i in range(r+1, len(C)): f = C[i, j] // C[r, j]; C[i] -= f*C[r]; D[i] -= f*D[r]
            if not C[r+1:, j].any(): r += 1; break
        if r == len(C): break
    return C, D, r
w1 = w2 = 0; cnt = {}; ranks = {}
while sum(cnt.values()) < 400:
    n = int(rng.integers(2, 6)); C, D = rand_L(n)
    if max(abs(C).max(), abs(D).max()) > 30: continue
    assert (C @ D.T == D @ C.T).all(); C, D, r = echelon(C, D)
    if r == 0: continue
    Vt, Rt, _ = echelon(C[:r].T, np.eye(n, dtype=int))          # Rt C1^t = (kappa^t; 0), Rt unimodular
    kap = Vt[:r].T; Mr = np.rint(np.linalg.inv(Rt).T).astype(int)[:r]; assert (kap @ Mr == C[:r]).all()
    q = abs(round(np.linalg.det(kap))); A = np.linalg.solve(kap, D[:r] @ Mr.T); assert abs(A - A.T).max() < 1e-8 and abs(q*A - np.rint(q*A)).max() < 1e-6
    be = rng.uniform(.3, 2, n); T = rng.normal(size=n)*rng.choice([.1, 1, 5]); full = np.hstack([C, D]); z = T + 1j*be
    w1 = max(w1, abs(abs(P(full, z)) / abs(q*np.linalg.det(A + (Mr*z) @ Mr.T)) - 1))
    G = (Mr*be) @ Mr.T; ew, ev = np.linalg.eigh(G); g = ev / ew**.5 @ ev.T; X = g @ A @ g; Y = g @ ((Mr*T) @ Mr.T) @ g; d = q*np.linalg.det(G)
    lhs = (abs(P(full, -T + 1j*be)) * abs(P(full, z)))**2 / d**4; I = np.eye(r)
    w2 = max(w2, abs(np.linalg.det(I + (X+Y) @ (X+Y)) * np.linalg.det(I + (X-Y) @ (X-Y)) / lhs - 1))
    assert (X**2).sum() + (Y**2).sum() <= (lhs - 1)/2*(1 + 1e-9) + 1e-9
    cnt[n] = cnt.get(n, 0) + 1; ranks[r] = ranks.get(r, 0) + 1
print("rank form, relative error", w1, "; identity for (H/d)^4, relative error", w2, "; number by n", dict(sorted(cnt.items())), "by rank", dict(sorted(ranks.items())))
assert w1 < 1e-7 and w2 < 1e-7
# n=3: H^2 of qZz+pZ+sz+d0 with ps-q d0=k^2, and the minimum min(a+b,1+ab) over the surviving rank-two lattices
for a, b in [(1.5, .75), (1.2, .4), (.7, 1.9), (.5, .6), (2.2, 1.7)]:
    best = {}
    for q in range(1, 7):
        for p in range(-6, 7):
            for s in range(-6, 7):
                for k in range(1, 7):
                    if (p*s - k*k) % q: continue
                    d0 = (p*s - k*k)//q; h2 = abs(-q*a*b + d0 + 1j*(p*a + s*b))**2
                    assert abs(h2 - (d0**2 + (q*a*b)**2 + (p*a)**2 + (s*b)**2 + 2*k*k*a*b)) < 1e-7*(1+h2)
                    best[(q, p, s, k)] = h2**.5
    lo = min(best.values()); assert min(lo, a+b) > min(a+b, 1+a*b) - 1e-9 and abs(best[(1, 0, 0, 1)] - 1 - a*b) < 1e-9
    assert all(v > min(a+b, 1+a*b) + 1e-9 for key, v in best.items() if key != (1, 0, 0, 1))
print("n=3 height formula and minimum ok")
# Q_j = (-1)^{j-1} det(c_1,d_1,rest)
worst = 0
for _ in range(200):
    n = int(rng.integers(2, 6)); S = rng.normal(size=(n, n)); S += S.T; G = rng.normal(size=(n, n))
    C, D = G, G @ S; z = rng.normal(size=n) + 1j*rng.uniform(.2, 2, n); V = C*z + D
    for j in range(1, n):
        W = V.copy(); W[:, 0] = C[:, j]; W[:, j] = D[:, j]
        R = np.column_stack([C[:, 0], D[:, 0]] + [V[:, k] for k in range(1, n) if k != j])
        q = np.linalg.det(W); worst = max(worst, abs(q - (-1)**j*np.linalg.det(R)) / max(1, abs(q)))   # j is 0-based here
print("Q_j identity, largest error", worst); assert worst < 1e-9
