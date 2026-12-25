"""cA_inspect.analyse の速い版（同じ払いの規則、O(n log n)）。窓の条件 Σ_{[s,t)} (u − h) = −1 は
P[s] − s·h = P[t] − t·h + 1 なので、高さごとに「鍵 → 一番早い s」を持てば一回で引ける。"""
import bisect


def analyse(w):
    n = len(w)
    u = [0] * (n + 1); P = [0] * (n + 1)
    for i, ch in enumerate(w):
        P[i + 1] = P[i] + u[i]
        u[i + 1] = u[i] + (1 if ch == '+' else -1)
    first_key = {}          # (h, P[s] − s·h) → 一番早い s
    downs_at = {}           # 高さ → 下りの時刻の並び
    last_down = {}
    cnt = [0] * n; kind = [''] * n
    for t in range(n):
        h0 = u[t]
        first_key.setdefault((h0, P[t] - t * h0), t)
        if w[t] == '+':
            q = u[t]; h = q - 1
            smin = first_key.get((h, P[t] - t * h + 1))
            if smin is not None and smin < t:
                a = last_down.get(q + 1)
                if a is not None:
                    cnt[a] += 1; kind[a] += 'A'
                else:
                    L = downs_at.get(q - 1, [])
                    i = bisect.bisect_left(L, smin)
                    if i < len(L) and L[i] < t:
                        b = L[i]; cnt[b] += 1; kind[b] += 'B'
        else:
            downs_at.setdefault(u[t], []).append(t); last_down[u[t]] = t
    first = {}
    for t in range(n + 1): first.setdefault(u[t], t)
    T1t = {}; T2 = set()
    for d in range(n):
        if w[d] == '-' and cnt[d] >= 2:
            if d + 1 < n and w[d + 1] == '+': T1t[u[d]] = d
            else: T2.add(u[d])
    return u, P, cnt, kind, first, T1t, T2
