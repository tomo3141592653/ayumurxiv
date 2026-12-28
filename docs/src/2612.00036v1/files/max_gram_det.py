"""max det(G) over correlation matrices G (j x j, diag 1, PSD) with a^T G a = 1,
for integer a with >=2 nonzero entries (a != 0, +-e_i). The density of j unit
vectors in R^d with Gram G is prop. to det(G)^{(d-j-1)/2}, so this max is the
exponential rate (per c, d=2c) of a dependency Xa on the same thin shell.
Small arrays only (<1 MB)."""
import numpy as np, itertools
from scipy.optimize import minimize
rng = np.random.default_rng(1)

def best(a, tries=60):
    """Parametrize G = V V^T with unit rows (always PSD); maximize log det
    with penalty on (a^T G a - 1)^2 via SLSQP equality constraint."""
    j = len(a); a = np.array(a, float)
    def G(u):
        V = u.reshape(j, j); V = V / np.linalg.norm(V, axis=1, keepdims=True); return V @ V.T
    cons = [{'type': 'eq', 'fun': lambda u: a @ G(u) @ a - 1}]
    def obj(u):
        s, ld = np.linalg.slogdet(G(u)); return -ld if s > 0 else 50.0
    bestv = -1
    for _ in range(tries):
        u0 = rng.normal(size=j*j)
        r = minimize(obj, u0, constraints=cons, method='SLSQP', options={'maxiter': 500})
        g = G(r.x)
        if abs(a @ g @ a - 1) < 1e-7 and np.linalg.eigvalsh(g).min() > -1e-12:
            bestv = max(bestv, max(np.linalg.det(g), 0.0))
    return bestv

out = []
for j in [2, 3, 4]:
    for a in itertools.product(range(-3, 4), repeat=j):
        if sum(x != 0 for x in a) < 2: continue
        # canonical up to sign/permutation/sign flips of coordinates (x_i -> -x_i)
        key = tuple(sorted(abs(x) for x in a))
        out.append((j, key))
seen = sorted(set(out))
res = []
for j, key in seen:
    a = [x for x in key]
    v = best(a)
    res.append((v, j, key))
    print(j, key, round(v, 6) if v > 0 else 'infeasible', flush=True)
res.sort(reverse=True)
print('top:', res[:5])
