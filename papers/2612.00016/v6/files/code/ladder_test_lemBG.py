"""LEMBG 版（一般の高さの Lemma B、p₀ より前の L₃..L₅ の下りも数える）。ladder_ilp の lemB（Type I の D₂ の Lemma B）の健全性検査。
乱数の語で x と時刻 T（高さ L₁ = x−1、T より前は ≤ L₁）を取り、実際の証人から要求を 1〜3 本選ぶ。
D₂(L₂) の B 窓が T を越えて伸びる（記録の up τ ≥ T）なら c2 = （[T, τ) の L₂ より下の面積）− （[T, τ) の L₁ の時刻の数）、
D₂(L₂) が無い、または p₀ より前・T 以後にあるなら c2 は何でもよい（制約は効かない）ので 2 を渡す。
τ < T で D₂(L₂) が [p₀, T) にある語は前提を外れるので飛ばす。
実際の値 = [p₀, T) の L₁..L₅ の D₂ でない下り + p₀ より前の L₁ の下り（D₂ でないもの）+ p₀ より前の L₂ の下り（D₂ でないもの）。
ILP の最小がこれを超えたら健全でない。python3 ladder_test_lemB.py seed trials"""
import random, sys
from ladder_ilp import solve


def charges(w):
    n = len(w); u = [0]; P = [0]
    for c in w: P.append(P[-1] + u[-1]); u.append(u[-1] + (1 if c == '+' else -1))
    cnt = [0] * n; bwin = {}
    for t in range(n):
        if w[t] != '+': continue
        q = u[t]; h = q - 1
        smin = next((s for s in range(t) if u[s] == h and P[t] - P[s] - (t - s) * h == -1), None)
        if smin is None: continue
        a = next((d for d in range(t - 1, -1, -1) if w[d] == '-' and u[d] == q + 1), None)
        if a is not None: cnt[a] += 1; continue
        b = next(d for d in range(smin, t) if w[d] == '-' and u[d] == q - 1); cnt[b] += 1
        bwin[b] = (smin, t)
    return u, cnt, bwin


seed = int(sys.argv[1]); trials = int(sys.argv[2]); ONLY = len(sys.argv) > 3   # 3つ目の引数があれば D₂(L₂/L₃) が区間内の語だけ数える
random.seed(seed); bad = 0; tested = 0; active = 0; tr = 0
while tested < trials and tr < trials * 200000:
    tr += 1
    n = random.randint(60, 220); pu = random.choice([0.5, 0.53, 0.56])
    w = ''.join('+' if random.random() < pu else '-' for _ in range(n))
    u, cnt, bwin = charges(w)
    D2 = {}
    for d in range(n):
        if w[d] == '-' and cnt[d] >= 2 and d + 1 < n and w[d + 1] == '+': D2[u[d]] = d
    xs = sorted(set(u)); random.shuffle(xs)
    for x in xs:
        L = lambda t: x - u[t]
        Ts = [t for t in range(1, n + 1) if u[t] == x - 1 and all(u[s] <= x - 1 for s in range(t))]
        if not Ts: continue
        T = random.choice(Ts)
        cands = {}
        for s in range(T):
            jj = L(s)
            if 2 <= jj <= 5:
                S_ = -sum(jj - L(q) for q in range(s, T))
                cands.setdefault((jj, S_), s)
        if not cands: continue
        reqs = random.sample(sorted(cands), min(len(cands), random.randint(1, 3)))
        p0 = min(cands[r] for r in reqs)
        c2 = 2; use = True
        if (x - 2) in D2:
            d = D2[x - 2]
            if d in bwin:
                sig, tau = bwin[d]
                if tau >= T:
                    c2 = sum(max(0, L(t) - 2) for t in range(T, tau)) - sum(1 for t in range(T, tau) if L(t) == 1)
                elif p0 <= d < T:
                    use = False
        if not use: continue
        if ONLY and not any(p0 <= D2.get(x - h, -1) < T for h in (3, 4, 5)): continue
        z = tuple(h for h in range(1, 6) if (x - h) not in D2 or not (p0 <= D2[x - h] < T))
        real = sum(1 for t in range(p0, T) if w[t] == '-' and 1 <= L(t) <= 5 and cnt[t] <= 1)
        real += sum(1 for t in range(p0) if w[t] == '-' and 1 <= L(t) <= 5 and cnt[t] <= 1)
        b, _ = solve(reqs, (), H=5, fresh=True, lemB=dict(c2=c2, l3=True, gen=True))
        tested += 1
        if any(p0 <= D2.get(x - h, -1) < T for h in (3, 4, 5)): active += 1
        if b is not None and b > real:
            bad += 1; print('健全でない?', w, 'x', x, 'T', T, 'reqs', reqs, 'c2', c2, 'ILP', b, 'real', real)
        break
print('検査', tested, 'D₂(L₂/L₃) が区間内', active, '反例', bad)
