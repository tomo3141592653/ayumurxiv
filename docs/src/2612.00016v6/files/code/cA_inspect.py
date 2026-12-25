"""(C) Case A の焼きなましの語を読む: 三つ組 x, x+1, x+2 ∈ T₁ で s₂ > T₁ のものについて、
[x−5, x+1] の下りを時刻順に、払われ方（A/B の回数）・単位・どの区間（≤T₁ / (T₁,s₂) / ≥s₂）にあるかを出す。
払いの規則は anneal_b1case.c の score と同じ（up t の最初の証人 smin、直前の q+1 の下りへ A、無ければ窓の中の最初の q−1 の下りへ B）。

python3 cA_inspect.py <語(+/-)>
"""
import sys


def analyse(w):
    n = len(w)
    u = [0] * (n + 1); P = [0] * (n + 1)
    for i, ch in enumerate(w):
        P[i + 1] = P[i] + u[i]
        u[i + 1] = u[i] + (1 if ch == '+' else -1)
    cnt = [0] * n; kind = [''] * n
    for t in range(n):
        if w[t] != '+': continue
        q = u[t]; h = q - 1
        smin = next((s for s in range(t) if u[s] == h and P[t] - P[s] - (t - s) * h == -1), None)
        if smin is None: continue
        a = next((d for d in range(t - 1, -1, -1) if w[d] == '-' and u[d] == q + 1), None)
        if a is not None:
            cnt[a] += 1; kind[a] += 'A'; continue
        b = next((d for d in range(smin, t) if w[d] == '-' and u[d] == q - 1), None)
        if b is not None: cnt[b] += 1; kind[b] += 'B'
    first = {}
    for t in range(n + 1): first.setdefault(u[t], t)
    T1t = {}; T2 = set()
    for d in range(n):
        if w[d] == '-' and cnt[d] >= 2:
            if d + 1 < n and w[d + 1] == '+': T1t[u[d]] = d
            else: T2.add(u[d])
    return u, P, cnt, kind, first, T1t, T2


def main():
    w = sys.argv[1]
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    for x in sorted(T1t):
        if x + 1 not in T1t or x + 2 not in T1t: continue
        if any(h in T2 for h in range(x - 7, x + 3)): continue
        d0, d1, d2 = T1t[x], T1t[x + 1], T1t[x + 2]
        tau0 = first.get(x + 2, 10**9) - 1; tau1 = first.get(x + 3, 10**9) - 1
        T1 = max(d1, tau0); t = d2 + 1
        s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
        if s2 is None or s2 <= T1: continue
        print(f'x={x} (x−1∈T₁: {x-1 in T1t})  d0={d0} d1={d1} d2={d2} τ0={tau0} τ1={tau1} T1={T1} s2={s2}')
        tot = {'≤T1': 0, '(T1,s2)': 0, '≥s2': 0}
        rows = []
        for d in range(len(w)):
            if w[d] != '-' or not (x - 5 <= u[d] <= x + 1): continue
            val = 4 if cnt[d] == 0 else (1 if cnt[d] == 1 else 0)
            zone = '≤T1' if d <= T1 else ('(T1,s2)' if d < s2 else '≥s2')
            tot[zone] += val
            rows.append((d, u[d] - x, kind[d] or '-', val, zone))
        for z in tot:
            print(f'  {z}: {tot[z]}   ', ' '.join(f'{d}:{h:+d}{k}={v}' for d, h, k, v, zz in rows if zz == z and v))
        print('  合計', sum(tot.values()))


if __name__ == '__main__':
    main()
