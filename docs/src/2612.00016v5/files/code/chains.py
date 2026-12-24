"""相棒の鎖: 2回払う下り d から相棒 e(d) をたどり、払う回数 ≤1 の下りで止まるまで。
数えるもの: 合流（2つの鎖が同じ下りに入る）、相棒なし、終点の払う回数と鎖の長さの組。  python3 chains.py 本数 first|last 種"""
import random, sys, collections
from partner import charges
K, bp, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); random.seed(seed)
stat = collections.Counter(); ex = {}
words = [l.split()[-1] for l in open("ab_fail.txt")] + [l.strip() for l in open("abmin_samples.txt")]
for k in range(K):
    n = random.randint(20, 200); p = random.choice([0.55, 0.6, 0.7, 0.75, 0.8])
    words.append("".join("+" if random.random() < p else "-" for _ in range(n)))
for w in words:
    u, downs, cA, cB = charges(w, bp)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    inv = {}
    def part(d):
        p = u[d]; t1 = [t for t, x in cA.items() if x == d][0]
        es = [e for e in downs if e < t1 and u[e] == p - 2]
        return es[-1] if es else None
    into = collections.Counter()
    for d in [d for d, c in cnt.items() if c == 2]:
        x, L = d, 0
        while x is not None and cnt.get(x, 0) == 2 and L < 50:
            nx = part(x); into[nx] += 1 if L == 0 or True else 0; x = nx; L += 1
        if x is None: stat["相棒なし"] += 1; ex.setdefault("相棒なし", w); continue
        stat[(cnt.get(x, 0), L)] += 1
    # 合流: 相棒の像が重なるか（2回払う下りから相棒への写像が単射か）
    imgs = collections.Counter(part(d) for d in [d for d, c in cnt.items() if c == 2])
    if any(v > 1 for k2, v in imgs.items() if k2 is not None): stat["合流"] += 1; ex.setdefault("合流", w)
print(dict(sorted(stat.items(), key=str)), {k: v[:80] for k, v in ex.items()})
