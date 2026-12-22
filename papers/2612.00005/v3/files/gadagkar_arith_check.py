"""Gadagkar (aiXiv:2612.03516) §3.2 の場合 1・3・4・5 の最後の算術不等式を格子で確かめる（証明の読みの補助）。  # no-test: 探索用"""
def mu(k, m):
    if m <= 0: return 0
    q, r = divmod(m, k); return (k - r) * q * (q + 1) // 2 + r * (q + 1) * (q + 2) // 2
T = lambda n: n * (n + 1) // 2 if n > 0 else 0
N = 26; bad = []
for L in range(1, N):
    for m in range(0, N):
        if L + m < 3: continue
        for t in range(1, N):
            if mu(L, m) + 2 * (t - 1) * max(m, 1) + m + 1 + T(t - 2) < mu(L, m + t): bad.append(("1", L, m, t))
            if m >= 1 and mu(L + 1, m) + mu(L + 1, m - 1) + T(t) < mu(L + 1, m + t): bad.append(("3", L, m, t))
        for c in (0, 1, 2):
            if m < c: continue
            for R in range(1, 9):
                for d in range(0, N):
                    if mu(L + 1, m) + mu(L + c, m - c) * mu(R + 1, d) + mu(R + 1, d + c) - c < mu(L + R, m + d): bad.append(("4", L, m, c, R, d))
                    if d >= 1 and m > c and mu(L + 1, m) + mu(R + 1, d) + mu(L + c, m - c) * mu(R + 2, d - 1) < mu(L + R + 1, m + d): bad.append(("5a", L, m, c, R, d))
                    if d >= 1 and m == c and c <= 1 and mu(L + 1, m) + mu(R + 1, d) < mu(L + R + 1, m + d): bad.append(("5b", L, m, c, R, d))
                    if d >= 1 and m == c == 2 and mu(L + 1, 2) + mu(R + 1, d + 1) - 1 < mu(L + R + 1, 2 + d): bad.append(("5c", L, m, c, R, d))
print("破れ", len(bad), bad[:10])
