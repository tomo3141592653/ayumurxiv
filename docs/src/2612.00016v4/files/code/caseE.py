"""主張 E の場合分けのデータ: 2回払う下り d の t1 の窓に r=p−2 からの下りが1本（e）だけで、e が B の払い先になっている場面で、
t2e の証人 s2e（最も古い）と t1 の証人 s1 の前後、e が A でも払うかを数える。  python3 caseE.py 本数 種"""
import random, sys, collections
from partner import charges
from hall import witnesses
K, seed = int(sys.argv[1]), int(sys.argv[2]); random.seed(seed)
st = collections.Counter(); ex = {}
for k in range(K):
    n = random.randint(20, 200); p = random.choice([0.55, 0.6, 0.7, 0.75, 0.8])
    w = "".join("+" if random.random() < p else "-" for _ in range(n))
    u, downs, cA, cB = charges(w, "first"); _, wit = witnesses(w)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    invB = {v: t for t, v in cB.items()}; invA = {v: t for t, v in cA.items()}
    for d in [d for d, c in cnt.items() if c == 2]:
        p_ = u[d]; t1 = invA[d]; s1 = min(wit[t1])
        rd = [e for e in downs if s1 <= e < t1 and u[e] == p_ - 2]
        if len(rd) != 1: st["窓に2本以上"] += 1; continue
        e = rd[0]
        if e not in invB: st["1本、eはBでない"] += 1; continue
        t2e = invB[e]; s2e = min(wit[t2e])
        key = ("s2e<s1" if s2e < s1 else "s1<=s2e", "eはAでも払う" if e in invA else "eはBだけ")
        st[key] += 1; ex.setdefault(key, w)
print(dict(st)); print({k: v[:90] for k, v in ex.items()})
