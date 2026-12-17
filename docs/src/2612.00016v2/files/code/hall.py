"""証人のある上りを下りに払わせる割り当てで、各下りの重さの最大を最小にした値（Hall の比）を測る。
上り t（高さ q から）が払わせてよい下り:
  A: t より前で最後の「q+1 からの下り」
  B: t の証人 s（どれでも）の窓 [s,t) にある「q−1 からの下り」
  W: 証人の窓 [s,t) にあるすべての下り（B より広い）
論文 Prop 7.2 は A と B（B は初回だけ）で、各下りの重さ ≤2 を示した。
ここでは、決めた払い先の集合の中で最適に分けたときの最大の重さ λ = max_X |X|/|N(X)| を LP で出す。
  uv run --no-project --with scipy --with numpy python hall.py [語 ...]
"""
import sys

from wd import counts


def walk(word):
    u = [0]
    for c in word:
        u.append(u[-1] + (1 if c == '+' else -1))
    return u


def witnesses(word):
    u = walk(word)
    P = [0]
    for i in range(len(word)):
        P.append(P[-1] + u[i])
    res = {}
    for t, c in enumerate(word):
        if c != '+':
            continue
        h = u[t] - 1
        ws = [s for s in range(t) if u[s] == h and (P[t] - P[s]) - (t - s) * h == -1]
        if ws:
            res[t] = ws
    return u, res


def eligible(word, rule="AB"):
    u, wit = witnesses(word)
    downs = [i for i, c in enumerate(word) if c == '-']
    E = {}
    for t, ws in wit.items():
        q = u[t]
        e = set()
        if "A" in rule:
            prev = [d for d in downs if d < t and u[d] == q + 1]
            if prev:
                e.add(prev[-1])
        if "B" in rule:
            for s in ws:
                e |= {d for d in downs if s <= d < t and u[d] == q - 1}
        if "W" in rule:
            for s in ws:
                e |= {d for d in downs if s <= d < t}
        E[t] = e
    return E


def hall_ratio(E):
    """各上りを払い先に分数で割り当て（合計1）、下りの重さの最大 λ を最小にする LP。払い先の無い上りがあれば inf。"""
    if not E:
        return 0.0
    if any(not e for e in E.values()):
        return float("inf")
    import numpy as np  # LP を使うときだけ読む（焼きなましは numpy なしで動かす）
    from scipy.optimize import linprog
    ups = list(E)
    ds = sorted(set().union(*E.values()))
    ui = {t: i for i, t in enumerate(ups)}
    di = {d: i for i, d in enumerate(ds)}
    idx = [(t, d) for t in ups for d in sorted(E[t])]
    nv = len(idx) + 1
    c = np.zeros(nv); c[-1] = 1
    Aeq = np.zeros((len(ups), nv)); beq = np.ones(len(ups))
    Aub = np.zeros((len(ds), nv)); bub = np.zeros(len(ds))
    for k, (t, d) in enumerate(idx):
        Aeq[ui[t], k] = 1
        Aub[di[d], k] = 1
    Aub[:, -1] = -1
    r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv, method="highs")
    return r.fun


if __name__ == "__main__":
    for w in sys.argv[1:] or ["-+++", "--++++-+++", "++-+-+-+-+-+---++++-+", "+--+++-+-+-+++"]:
        print(w, counts(w), "AB", round(hall_ratio(eligible(w, "AB")), 4),
              "A", hall_ratio(eligible(w, "A")), "W", round(hall_ratio(eligible(w, "W")), 4))
