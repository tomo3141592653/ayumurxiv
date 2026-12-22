"""相棒の規則の判定（partner.py と同じ）を1語ずつ。"""
import collections
from partner import charges


def check(w, bpick="last"):
    u, downs, cA, cB = charges(w, bpick)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    doubles = [d for d, k in cnt.items() if k == 2]
    r = {"doubles": len(doubles), "相棒なし": 0, "相棒も2回": 0, "重複": 0}
    used = collections.Counter()
    for d in doubles:
        p = u[d]
        t1 = [t for t, x in cA.items() if x == d][0]
        es = [e for e in downs if e < t1 and u[e] == p - 2]
        if not es: r["相棒なし"] += 1; continue
        e = es[-1]; used[e] += 1
        if cnt.get(e, 0) == 2: r["相棒も2回"] += 1
    r["重複"] = sum(1 for e, k in used.items() if k > 1)
    return r
