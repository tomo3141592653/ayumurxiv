"""2回払う下り d から、払う回数 ≤1 の下りへの1対1の対応を、d を A の払い先にした上り t1 の窓 [smin(t1), t1) の中で作れるか。
候補の規則も試す: first_pm2（窓の中で最初の p−2 からの下り）、last_pm2_nondbl（窓の中で2回払わない最後の p−2 からの下り）。
  python3 dbl_match.py 本数 first|last 種"""
import random, sys, collections
from partner import charges
from hall import witnesses
K, bp, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); random.seed(seed)
words = [l.split()[-1] for l in open("chain_anneal.txt")] + [l.split()[-1] for l in open("ab_fail.txt")] + [l.strip() for l in open("abmin_samples.txt")]
for k in range(K):
    n = random.randint(20, 200); p = random.choice([0.55, 0.6, 0.7, 0.75, 0.8])
    words.append("".join("+" if random.random() < p else "-" for _ in range(n)))
st = collections.Counter(); ex = {}
for w in words:
    u, downs, cA, cB = charges(w, bp); _, wit = witnesses(w)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    dbl = [d for d, c in cnt.items() if c == 2]
    if not dbl: continue
    E = {}; rules = collections.defaultdict(dict)
    for d in dbl:
        p = u[d]; t1 = [t for t, y in cA.items() if y == d][0]; s1 = min(wit[t1])
        win = [e for e in downs if s1 <= e < t1]
        E[d] = [e for e in win if cnt.get(e, 0) <= 1]
        pm2 = [e for e in win if u[e] == p - 2]
        rules["first_pm2"][d] = pm2[0] if pm2 else None
        nd = [e for e in pm2 if cnt.get(e, 0) <= 1]
        rules["last_pm2_nondbl"][d] = nd[-1] if nd else None
        rules["first_pm2_nondbl"][d] = nd[0] if nd else None
    # マッチング
    match = {}
    def aug(d, seen):
        for e in E[d]:
            if e in seen: continue
            seen.add(e)
            if e not in match or aug(match[e], seen): match[e] = d; return True
        return False
    ok = all(aug(d, set()) for d in dbl)
    st["窓の中で対応あり" if ok else "窓の中で対応なし"] += 1
    if not ok: ex.setdefault("窓", w)
    for r, m in rules.items():
        vals = list(m.values())
        good = None not in vals and len(set(vals)) == len(vals) and all(cnt.get(e, 0) <= 1 for e in vals)
        st[r + (" ○" if good else " ×")] += 1
        if not good: ex.setdefault(r, w)
print(dict(sorted(st.items())), {k: v[:70] for k, v in ex.items()})
