"""next_height.md の定理 C（切り口の公式とハブなしの下界）の点検。証明の一部ではない。
各格子 L（分解しない）について関係の類を求め、
 (0) 関係が同値関係であること
 (1) 類 a と残り b の切り口で  H^2 = nu_a^2 nu_b^2 det(Z_a Z_a^T + Z_b Z_b^T),
     det(Z_a Z_a^T) = det(Z_b Z_b^T) = d^2 (整数の2乗),  H = d nu_a nu_b (sigma + 1/sigma)
 (2) 類が二つ: H >= s_a s_b + 1。S_a S_b >= 1 なら H >= X_a X_b (S_a S_b + 1)
 (3) 類が三つ以上で a が2枚以上: H^2 >= s^2 m^2 + 4 s (m-1),  nu_b^2 >= 2m-2
 (4) 全部が一枚の類: covol(L∩V')^2 >= (n-1)^2 （全ての j）
 (5) ハブなしなら H >= 2n-3
usage: python check_cut.py classes.txt | python check_cut.py n trials seed"""
import sys, random
from fractions import Fraction
import numpy as np
from classify import lattice, read, det
from check_step import gram, kernel, cols, random_lattices
from classify_hub import relation, normal_form, rank

def classes(R):
    n = len(R); rel = {}
    for i in range(n):
        for j in range(i + 1, n): rel[i, j] = rel[j, i] = relation(R, i, j)
    cl = []
    for i in range(n):
        for c in cl:
            if rel[c[0], i] is not None: c.append(i); break
        else: cl.append([i])
    for c in cl:
        for d in cl:
            for i in c:
                for j in d:
                    if i != j: assert (rel[i, j] is not None) == (c is d), "not transitive"
    return cl, rel

def sub(R, Z):  # basis of L ∩ V_Z (rows in all 2n coordinates)
    n = len(R); out = [c for c in range(2 * n) if c % n not in Z]
    K = kernel([[r[c] for c in out] for r in R])
    return [[sum(k[i] * R[i][c] for i in range(n)) for c in range(2 * n)] for k in K]

def proj_perp(N, W, idx):  # project rows of W (coordinates idx) to the orthogonal complement of rows of N
    W = np.array([[float(r[c]) for c in idx] for r in W])
    if not N: return W
    A = np.array([[float(r[c]) for c in idx] for r in N])
    return W - W @ A.T @ np.linalg.inv(A @ A.T) @ A

def check(R, st):
    n = len(R); H2 = gram(R); cl, rel = classes(R); st["lattices"] += 1
    if len(cl) == 1: st["hub"] += 1; return
    assert H2 >= (2 * n - 3) ** 2, ("(5)", R); st["nohub"] += 1
    if H2 == (2 * n - 3) ** 2: st["equal"] += 1
    if all(len(c) == 1 for c in cl):
        st["all_single"] += 1
        for j in range(n): assert gram(sub(R, set(range(n)) - {j})) >= (n - 1) ** 2, ("(4)", R)
        return
    for a in cl:
        if len(a) < 2: continue
        b = [i for i in range(n) if i not in a]; s, m = len(a), len(b)
        Na, Nb = sub(R, set(a)), sub(R, set(b)); assert len(Na) == s - 1 and len(Nb) == m - 1
        # two more basis vectors: rows of R outside the span of Na+Nb
        W = [r for r in R]; best = None
        for i in range(n):
            for j in range(i + 1, n):
                if rank(Na + Nb + [R[i], R[j]]) == n:
                    # need a Z-basis of L/(Na+Nb): use index check through the Gram determinant
                    if gram(Na + Nb + [R[i], R[j]]) == H2: best = (R[i], R[j])
        if best is None:  # complete the basis by echelon
            from classify import echelon
            K = kernel([[sum(x * y for x, y in zip(r, q)) for q in R] for r in Na + Nb])  # not used
            continue
        ia = sorted(a) + [n + i for i in sorted(a)]; ib = sorted(b) + [n + i for i in sorted(b)]
        Za, Zb = proj_perp(Na, best, ia), proj_perp(Nb, best, ib)
        na2, nb2 = gram(Na) if Na else 1, gram(Nb) if Nb else 1
        Ga, Gb = Za @ Za.T, Zb @ Zb.T; d2 = np.linalg.det(Ga)
        assert abs(d2 - round(d2)) < 1e-6 and abs(np.linalg.det(Gb) - d2) < 1e-6, ("(1) d", d2, np.linalg.det(Gb))
        assert abs(na2 * nb2 * np.linalg.det(Ga + Gb) - H2) < 1e-6 * H2, ("(1) H", R)
        fro = np.trace(np.linalg.inv(Ga) @ Gb); sig = np.sqrt((fro + np.sqrt(max(fro * fro - 4, 0))) / 2)
        assert abs(np.sqrt(round(d2) * na2 * nb2) * (sig + 1 / sig) - np.sqrt(H2)) < 1e-6 * H2
        st["cuts"] += 1
        g, hh, x2 = normal_form_class(R, a, rel)
        if len(cl) == 2:
            a2 = cl[0] if cl[1] is a else cl[1]; g2, hh2, x22 = normal_form_class(R, a2, rel)
            X = np.sqrt(float(np.prod(x2)) * float(np.prod(x22)))
            S1 = sum(Fraction(p * p, q) for p, q in zip(hh, x2)); S2 = sum(Fraction(p * p, q) for p, q in zip(hh2, x22))
            assert H2 >= (len(a) * len(a2) + 1) ** 2, ("(2)", R)
            if S1 * S2 >= 1: assert np.sqrt(H2) >= X * float(S1 * S2 + 1) - 1e-9 >= len(a) * len(a2) + 1 - 1e-9, ("(2')", R)
            else: st["Sigma<1"] += 1
            if abs(np.sqrt(H2) - X * float(S1 * S2 + 1)) < 1e-9: st["two_class_equal"] += 1
        else:
            assert nb2 >= 2 * m - 2 and H2 >= s * s * m * m + 4 * s * (m - 1), ("(3)", R)
            st["min_slack3"] = min(st.get("min_slack3", 10 ** 9), H2 - (s * s * m * m + 4 * s * (m - 1)))

def normal_form_class(R, a, rel):
    """|h_i| and x_i^2 for the class a (|a| >= 2): v_i from the relations inside the class"""
    from math import gcd
    n = len(R); v = {}
    hub = a[0]
    for k in a[1:]:
        lam = rel[hub, k]
        pa = [lam[hub], lam[n + hub]]; pk = [lam[k], lam[n + k]]
        ga = gcd(*pa); gk = gcd(*pk)
        v[hub] = [z // ga for z in pa]; v[k] = [z // gk for z in pk]
    # h: P_a = {sum y_i v_i : h.y = 0}; |h_i| from the relations: lam = (h_k v_hub - h_hub v_k)/gcd
    # compute via the lattice L ∩ ⊕ Q v_i
    Na = sub(R, set(a)); Y = []
    for r in Na:
        y = []
        for i in a:
            c = r[i] if v[i][0] else r[n + i]; q = v[i][0] if v[i][0] else v[i][1]
            assert c % q == 0; y.append(c // q)
        Y.append(y)
    K = kernel([list(c) for c in zip(*Y)])  # h with Y h = 0
    assert len(K) == 1
    return 1, [abs(z) for z in K[0]], [v[i][0] ** 2 + v[i][1] ** 2 for i in a]

if __name__ == "__main__":
    from collections import Counter
    st = Counter()
    if len(sys.argv) == 4:
        n, trials, seed = map(int, sys.argv[1:4]); random.seed(seed); src = random_lattices(n, trials)
    else: src = (lattice(k, T) for k, h, T in read(sys.argv[1]))
    for R in src: check(R, st)
    print(sys.argv[1:], dict(st))
