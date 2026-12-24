"""(S) の Type II 近傍の場合（draft §6.3）の検算用に、難しい語を焼きなましで集める。
目的: T_2 ∩ [x−6, x−2] がちょうど Q（x からの距離の集合）になる送り手 x について、
Σ_{x−5}^{x−1} c′ を小さくする。そういう送り手が無い語は罰点。
使い方: uv run python code/anneal_S_typeII.py "5" 0 40000 >> code/s2_words.txt   （Q をカンマ区切り、seed、反復数）"""
import sys, random, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from collections import Counter

def unit(k): return 4 if k == 0 else (1 if k == 1 else 0)

def score(w, Q):
    u, P, cn, kind, first, T1t, T2 = analyse(w)
    c = Counter()
    for i, ch in enumerate(w):
        if ch == '-': c[u[i]] += unit(cn[i])
    best = None
    for x in T1t:
        if {x - q for q in T2 if x - 6 <= q <= x - 2} != Q: continue
        S = sum(c[h] - 2 * ((h - 1) in T2) for h in range(x - 5, x))
        if best is None or S < best: best = S
    if best is None:
        # 罰点: Type II の数と送り手の数で、近づく向きに少しだけ導く
        return 100 - 5 * min(len(T2), 3) - 2 * min(len(T1t), 3)
    return best

def mutate(w):
    r = random.random(); n = len(w)
    if r < 0.4:
        i = random.randrange(n); return w[:i] + ('+' if w[i] == '-' else '-') + w[i+1:]
    if r < 0.6 and n > 20:
        i = random.randrange(n - 1); return w[:i] + w[i+2:]
    if r < 0.8:
        i = random.randrange(n + 1); return w[:i] + random.choice(['+-', '-+', '++', '--']) + w[i:]
    i = random.randrange(n - 1); return w[:i] + w[i+1] + w[i] + w[i+2:]

if __name__ == "__main__":
    Q = {int(a) for a in sys.argv[1].split(',')}
    random.seed(int(sys.argv[2])); N = int(sys.argv[3])
    seeds = []
    if len(sys.argv) > 4:   # 種の語のファイル（その Q の送り手を持つ語を種にする）
        import re
        for m in re.finditer(r'[+\-]{20,}', open(sys.argv[4]).read()):
            v = m.group(0)
            if len(v) <= 260 and score(v, Q) < 60: seeds.append(v)
    w = random.choice(seeds) if seeds else ''.join(random.choice('++-') for _ in range(random.randint(60, 160)))
    s = score(w, Q); T = 3.0; found = {}
    for it in range(N):
        v = mutate(w)
        if len(v) > 260: continue
        sv = score(v, Q)
        if sv <= s or random.random() < math.exp((s - sv) / T):
            w, s = v, sv
            if s < 60:
                L = found.setdefault(s, [])
                if w not in L and len(L) < 6: L.append(w)
        T = max(0.3, 3.0 * (1 - it / N))
    for k in sorted(found)[:5]:
        for v in found[k]: print(f"# Q={sys.argv[1]} S={k}\n{v}")
