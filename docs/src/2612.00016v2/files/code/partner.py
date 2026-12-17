"""論文 Prop 7.2 の払い方（A: 直前の q+1 からの下り、B: 窓の中の q−1 からの下り。B の選び方は引数）で、
2回払う下り d の相棒 e を規則で決め、(i) e がいつもあるか (ii) e の払う回数 (iii) d→e が単射か、を長さ n までの全部の語で調べる。
相棒の規則 last_pm2_before_t1: d を A の払い先にした上り t1（高さ p−1 から）より前で最後の「p−2 からの下り」。
  python3 partner.py 18 last|first"""
import itertools, sys, collections
from hall import witnesses


def charges(w, bpick):
    u, wit = witnesses(w)
    downs = [i for i, c in enumerate(w) if c == '-']
    cA, cB = {}, {}   # 上り t → 払い先
    for t in sorted(wit):
        q = u[t]
        prev = [d for d in downs if d < t and u[d] == q + 1]
        if prev: cA[t] = prev[-1]
        else:
            s = min(wit[t]); cand = [d for d in downs if s <= d < t and u[d] == q - 1]
            cB[t] = cand[-1] if bpick == "last" else cand[0]
    return u, downs, cA, cB


if __name__ == "__main__":
    N = int(sys.argv[1]); bpick = sys.argv[2]
    stats = collections.Counter(); ex = {}
    for n in range(1, N + 1):
        for tup in itertools.product("+-", repeat=n):
            w = "".join(tup)
            u, downs, cA, cB = charges(w, bpick)
            cnt = collections.Counter(list(cA.values()) + list(cB.values()))
            doubles = [d for d, k in cnt.items() if k == 2]
            if not doubles: continue
            used = collections.Counter()
            for d in doubles:
                p = u[d]
                t1 = [t for t, x in cA.items() if x == d][0]
                es = [e for e in downs if e < t1 and u[e] == p - 2]
                if not es: stats["相棒なし"] += 1; ex.setdefault("相棒なし", w); continue
                e = es[-1]; used[e] += 1
                stats[f"相棒の払う回数{cnt.get(e,0)}"] += 1
                if cnt.get(e, 0) == 2: ex.setdefault("相棒も2回", w)
            for e, k in used.items():
                if k > 1: stats["相棒の重複"] += 1; ex.setdefault("重複", w)
        print(n, dict(stats), flush=True)
    print(ex)
