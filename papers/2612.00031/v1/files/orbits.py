"""Sum of orbit sizes of a class list, per (H^2, k), for comparison with lcount.

A class line is "k H2 T_11 ... T_nn". The group G = S_n x {+-1}^n x {+-1} acts by T -> tau * eps P T P^t eps.
|orbit| = |G| / |Stab|, |G| = n! 2^n 2. For each permutation P and tau, the stabiliser condition is
|PTP^t| = |T| entrywise, tau*(PTP^t)_ii = T_ii, and eps_i eps_j = tau T_ij / (PTP^t)_ij on the support,
which (graph connected) has 0 or 2 solutions eps. Written independently of the enumerators.
With --conn only the labelled matrices whose graph has a connected order (every vertex i>=1 adjacent to some j<i)
are counted: their number in the orbit is (#permutations P with this property for PTP^t) * 2^(n+1) / |Stab|.
usage: python orbits.py classes.txt [Hmax] [--conn]   -> lines "H2 k sum_of_orbit_sizes", and the total.
"""
import sys, math, itertools
import numpy as np
from collections import defaultdict

def orbit_size(T, conn=False):
    n = T.shape[0]
    perms = np.array(list(itertools.permutations(range(n))), dtype=np.int64)
    Tp = T[perms[:, :, None], perms[:, None, :]]          # (P, n, n): T[p_i, p_j]
    ok_abs = (np.abs(Tp) == np.abs(T)).all(axis=(1, 2))
    # spanning tree of the support of T (BFS from 0)
    par = [-1] * n; order = [0]; seen = {0}
    for v in order:
        for w in range(n):
            if w != v and T[v, w] != 0 and w not in seen:
                seen.add(w); par[w] = v; order.append(w)
    assert len(order) == n, "graph not connected"
    stab = 0
    d = np.diag(T)
    for tau in (1, -1):
        ok = ok_abs & (tau * np.diagonal(Tp, axis1=1, axis2=2) == d).all(axis=1)
        idx = np.nonzero(ok)[0]
        if len(idx) == 0: continue
        sub = Tp[idx]
        eps = np.ones((len(idx), n), dtype=np.int64)
        for w in order[1:]:
            v = par[w]
            eps[:, w] = eps[:, v] * tau * np.sign(T[v, w]) * np.sign(sub[:, v, w])
        R = tau * eps[:, :, None] * eps[:, None, :] * sub
        good = (R == T).all(axis=(1, 2))
        stab += 2 * int(good.sum())                          # eps and -eps
    G = math.factorial(n) * 2**n * 2
    if conn:
        nz = Tp != 0
        good = np.ones(len(perms), dtype=bool)
        for i in range(1, n):
            good &= nz[:, i, :i].any(axis=1)
        num = int(good.sum()) * 2**(n + 1)
        assert num % stab == 0
        return num // stab
    assert G % stab == 0
    return G // stab

def main():
    conn = '--conn' in sys.argv; av = [a for a in sys.argv if a != '--conn']
    fn = av[1]; Hmax = int(av[2]) if len(av) > 2 else None
    acc = defaultdict(int)
    for line in open(fn):
        a = list(map(int, line.split()))
        if not a: continue
        k, H2 = a[0], a[1]; n = math.isqrt(len(a) - 2)
        if Hmax is not None and H2 > Hmax: continue
        T = np.array(a[2:], dtype=np.int64).reshape(n, n)
        acc[(H2, k)] += orbit_size(T, conn)
    tot = 0
    for (H2, k) in sorted(acc):
        print(H2, k, acc[(H2, k)]); tot += acc[(H2, k)]
    print("total", tot)

if __name__ == "__main__":
    main()
