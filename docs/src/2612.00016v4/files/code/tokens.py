"""agy の案（tmp_consult_32.md）: 2回払う下りのある高さ p からトークンを1個、規則で高さ τ(p) に送り、
すべての高さ h で T(h)（受け取るトークン）≤ e(h)（高さ h からの下りのうち 2回払わないものの数）を示せば D₂ ≤ D₀ + D₁。
規則:
  0: m(p) ≥ 5 なら τ = p
  1: そうでなく p が Type II（t1(p) > d_p + 1）なら τ = p+1
  2a: そうでなく（Type I かつ m(p) ≤ 4）、m(p−2) = 1 かつ D₂(p−2) = 1 なら τ = p−1
  2b: それ以外 τ = p−2
m(h) = 高さ h からの下りの数。払い方は論文 Prop 7.2（B は窓の中の q−1 からの下りで、bpick で最初か最後）。
  check(w, bpick) → 破れた高さのリスト（空なら成り立つ）と補題 3 の確認
"""
import collections

from partner import charges


def check(w, bpick="first"):
    u, downs, cA, cB = charges(w, bpick)
    cnt = collections.Counter(list(cA.values()) + list(cB.values()))
    m = collections.Counter(u[d] for d in downs)
    D2 = {u[d]: d for d, c in cnt.items() if c == 2}
    e = {h: m[h] - (1 if h in D2 else 0) for h in m}
    invA = {v: t for t, v in cA.items()}
    typ = {}
    for p, d in D2.items():
        typ[p] = "II" if invA[d] > d + 1 else "I"
    T = collections.Counter(); rule = {}
    for p in D2:
        if m[p] >= 5: tau, r = p, "0"
        elif typ[p] == "II": tau, r = p + 1, "1"
        elif m[p - 2] == 1 and (p - 2) in D2: tau, r = p - 1, "2a"
        else: tau, r = p - 2, "2b"
        T[tau] += 1; rule[p] = r
    bad = [h for h in T if T[h] > e.get(h, 0)]
    lem3 = [p for p in D2 if typ[p] == "II" and m[p + 1] < 3]
    return {"bad": bad, "lem3": lem3, "D2": len(D2), "rule": rule}


if __name__ == "__main__":
    import itertools, random, sys
    mode = sys.argv[1]
    st = collections.Counter(); ex = {}
    def run(w):
        for bp in ("first", "last"):
            r = check(w, bp)
            st["2回払う下りあり"] += r["D2"] > 0
            for k in ("bad", "lem3"):
                if r[k]: st[k] += 1; ex.setdefault(k, (bp, w))
            for x in r["rule"].values(): st["規則" + x] += 1
    if mode == "exh":
        for n in range(1, int(sys.argv[2]) + 1):
            for tup in itertools.product("+-", repeat=n): run("".join(tup))
            print(n, dict(st), flush=True)
    else:
        random.seed(int(sys.argv[3]))
        fam = ["+-+-+---++++-+++", "+-" * 19 + "---+-++-+-++" + "++" + "+-" * 3 + "--++" + "++" + "-+++",
               "+++++++-+---++++-+++--++++-+++"]
        for w in fam: run(w)
        for k in range(int(sys.argv[2])):
            n = random.randint(20, 300); p = random.choice([0.55, 0.6, 0.7, 0.75, 0.8])
            run("".join("+" if random.random() < p else "-" for _ in range(n)))
    print(dict(st), {k: (v[0], v[1][:90]) for k, v in ex.items()})
