"""x−2, x, x+1 ∈ T_1、x−1 ∉ T_1 で [x−5, x] の和がちょうど 9 の語。払いを b2/back/guide.py の charges（証明器の検査用、fast_inspect とは別実装）と、この下の素朴な定義の両方で数える"""
import sys; sys.path.insert(0, "../b2/back"); from guide import charges
W = "--+-+-+-+-++-+------++++++----++++----+-+-+-++++---+-+-+-+++-------+-+-+-+-+-+-+++++++-----+-+++++---+-+-+-+-+++--+-+-+-+-+-+-++-+-+-+-+---+++--+-++----++++--+-+-+-++-----+++++--+-+-+-+-+-+-+-+-++-+-+-+-+-+-+-+-+-+-+-+-+-+-+--+-+-+-++-+-+-+-+-+-+-+-++--+-+-+++-+---+++-+++---+-++++--++++-+--+++-+-+-+-+++"
def naive(w):
    u = [0]
    for z in w: u.append(u[-1] + (1 if z == "+" else -1))
    ch = {i: [] for i in range(len(w)) if w[i] == "-"}
    for t in range(len(w)):
        if w[t] != "+": continue
        q = u[t]; wit = [s for s in range(t) if u[s] == q - 1 and sum(u[i] - q + 1 for i in range(s, t)) == -1]
        if not wit: continue
        A = [i for i in range(t) if w[i] == "-" and u[i] == q + 1]
        if A: ch[A[-1]].append("A")
        else: ch[next(i for i in range(wit[0], t) if w[i] == "-" and u[i] == q - 1)].append("B")
    return u, ch
for n in (12, 40):
    w = W + "+" * n; u, ch = naive(w); T1 = {u[i] for i in ch if len(ch[i]) == 2 and w[i + 1] == "+"}; T2 = {u[i] for i in ch if len(ch[i]) == 2 and w[i + 1] == "-"}
    c = lambda h: sum({0: 4, 1: 1, 2: 0}[len(ch[i])] for i in ch if u[i] == h) - 2 * (h - 1 in T2)
    u2, k = charges(w); k2 = {i: {"u": 0, "d": 2}.get(k[i], 1) for i in ch}
    print("足した上り", n, "払いが guide と一致", all(k2[i] == len(ch[i]) for i in ch))
    for x in sorted(T1):
        if x + 1 in T1 and x - 2 in T1 and x - 1 not in T1: print("  x =", x, "和", sum(c(h) for h in range(x - 5, x + 1)), [c(h) for h in range(x - 5, x + 1)], "T1−x", sorted(t - x for t in T1), "T2−x", sorted(t - x for t in T2))
