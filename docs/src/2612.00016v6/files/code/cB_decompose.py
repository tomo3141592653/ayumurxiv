"""(C) Case B の語を分解する: x, x+1, x+2 ∈ T₁ になる x を探し、帯 [x−5, x+1] の単位を高さ×時刻の区分で数える。
python3 cB_decompose.py 語（または B1CASE の行を含むファイル）"""
import sys, os
from fast_inspect import analyse
a = sys.argv[1]
w = open(a).read().split()[-1] if os.path.exists(a) else a
w = w + '+' * 20
u, P, cnt, kind, first, T1t, T2 = analyse(w)
def unit(c): return 4 if c == 0 else (1 if c == 1 else 0)
for x in sorted(T1t):
    if x + 1 not in T1t or x + 2 not in T1t: continue
    d0, d1, d2 = T1t[x], T1t[x + 1], T1t[x + 2]
    tau0 = first[x + 2] - 1; tau1 = first.get(x + 3, 10**9) - 1; T1 = max(d1, tau0); t = d2 + 1
    s2 = next((s for s in range(t) if u[s] == x and P[t] - P[s] - (t - s) * x == -1), None)
    t0 = tau0 + 1 - 1
    sig0 = next((s for s in range(tau0) if u[s] == x and P[tau0] - P[s] - (tau0 - s) * x == -1), None)
    print(f'x={x}: d₀ {d0} d₁ {d1} d₂ {d2} τ₀ {tau0} τ₁ {tau1} T₁ {T1} s₂ {s2} σ₀ {sig0}  Case', 'B' if s2 is not None and s2 < T1 else 'A')
    sp = next((s for s in range(d1 + 1) if u[s] == x - 1 and P[d1 + 1] - P[s] - (d1 + 1 - s) * (x - 1) == -1), None)
    mx = sum(1 for i in range(len(w)) if w[i] == '-' and u[i] == x and i < tau0)
    print(f'  (B₁): s′ {sp}  f_x {first[x]}  m(x)（τ₀ まで）{mx}  場合', ('A1' if sp is not None and d0 < sp < tau0 else 'A2' if sp is not None and tau0 < sp else 'B（s′<d₀）' if sp is not None and sp < d0 else '?'))
    if s2 is not None:
        R = sum(u[i] - x for i in range(tau0, t)) if s2 < tau0 else None
        below = sum(max(0, x - u[i]) for i in range(s2, t))
        print('  R', R, ' W₂ の x より下の面積', below, ' Type II', sorted(h - x for h in T2 if x - 7 <= h <= x + 2))
    tot = 0
    for h in range(x + 1, x - 6, -1):
        row = [0, 0, 0]; det = []
        for i in range(len(w)):
            if w[i] == '-' and u[i] == h:
                k = 0 if i <= d0 else (1 if i <= T1 else 2)
                row[k] += unit(cnt[i]); det.append(f'{i}:{kind[i] or "-"}')
        tot += sum(row)
        print(f'  高さ x{h - x:+d}: ≤d₀ {row[0]:2d}  (d₀,T₁] {row[1]:2d}  >T₁ {row[2]:2d}   ', ' '.join(det)[:150])
    print('  合計', tot)
