"""点検用の閉包（closure.cpp / closure2.py / pack.hpp を写さずに、proof.md の Theorem 2 の表から打ち直した）。
(1) 状態の閉包（ラベル = その状態に来る道の重みの最小、負が出たら破れ）
(2) S ⊂ {0..N} の総当たりと乱数の S で、定義どおりの M(S)（重み付き区間の詰め込み）≥ 2|S|"""
import sys, random
# (名, 一番上の送り手 p から見て S に入る差, 入らない差, 区間の長さ [p-len, p-1], 値)
TABLE = [("S", (), (), 5, 3), ("B1o", (-1,), (-2,), 6, 8), ("B2", (-2,), (-1,), 7, 8), ("B3", (-3,), (-1, -2), 8, 6),
         ("B4", (-4,), (-1, -2, -3), 9, 6), ("C", (-1, -2), (), 7, 14), ("f", (-1, -2, -3), (), 6, 12),
         ("a9", (-1, -3), (-2,), 6, 9), ("q11", (-1, -3), (-2,), 7, 11), ("b10", (-1, -4), (-2, -3), 8, 10)]
def closure(T, nb=6, limit=10**6):
    LM = max(t[3] for t in T); assert max(-o for t in T for o in t[1] + t[2]) <= nb if any(t[1] + t[2] for t in T) else True
    start = (0,) * nb + (0,) * LM          # bits [p-1..p-nb], then e_k = Q(p-1-k) - Q(p-2), k = 1..LM  (e_1 = 0)
    lab = {start: 0}; from collections import deque; todo = deque([start])
    while todo:
        s = todo.popleft(); w = lab[s]; bits, e = s[:nb], s[nb:]
        for a in (0, 1):
            gain = 0
            if a:
                for _, inn, out, ln, v in T:
                    if all(bits[-o - 1] for o in inn) and not any(bits[-o - 1] for o in out):
                        gain = max(gain, e[ln - 1] + v)      # Q(p-ln-1) - Q(p-2) + v
            nw = w + gain - 2 * a
            if nw < 0: return ("破れ", len(lab))
            # 次の p' = p+1: e'_k = Q(p-k) - Q(p-1) = e_{k-1} - gain (k ≥ 2)、e'_1 = 0
            t = (a,) + bits[:-1] + (0,) + tuple(e[k - 2] - gain for k in range(2, LM + 1))
            if t not in lab or nw < lab[t]:
                lab[t] = nw; todo.append(t)
                if len(lab) > limit: return ("打ち切り", len(lab))
    return (min(lab.values()), len(lab))
def M(S, T):
    S = set(S); lo, hi = min(S) - 12, max(S); Q = {lo - 1: 0}
    for j in range(lo, hi):          # Q[j] = (-inf, j] に入る互いに素な例の値の最大
        best = Q[j - 1]; p = j + 1
        if p in S:
            for _, inn, out, ln, v in T:
                if all(p + o in S for o in inn) and not any(p + o in S for o in out):
                    best = max(best, Q.get(p - ln - 1, 0) + v)
        Q[j] = best
    return Q[hi - 1]
if __name__ == "__main__":
    print("表どおり:", closure(TABLE))
    nar = [t for t in TABLE if t[0] not in ("B2", "B3")] + [("B2", (-2,), (-1, -3), 7, 8), ("B2L", (-2, -3), (-1,), 7, 8), ("B3", (-3,), (-1, -2, -4), 8, 6)]
    print("closure.cpp の形（B2・B3 は x−1 ∉ S、B2L 別）:", closure(nar))
    for i, t in enumerate(TABLE):
        low = TABLE[:i] + [t[:4] + (t[4] - 1,)] + TABLE[i + 1:]; print(f"  {t[0]} を {t[4]-1} に: {closure(low)}   外す: {closure(TABLE[:i] + TABLE[i+1:])}")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 15; worst = (99, None)
    for k in range(1 << N):
        S = [0] + [i + 1 for i in range(N) if k >> i & 1]; d = M(S, TABLE) - 2 * len(S)
        if d < worst[0]: worst = (d, S)
    print(f"総当たり S ⊂ {{0..{N}}} ∋ 0: 最小の M−2|S| =", worst)
    rnd = random.Random(5); w2 = 99
    for _ in range(20000):
        n = rnd.randint(10, 120); pr = rnd.choice([0.2, 0.35, 0.5, 0.65, 0.8]); S = [i for i in range(n) if rnd.random() < pr] or [0]
        w2 = min(w2, M(S, TABLE) - 2 * len(S))
    print("乱数の S 2万個: 最小", w2)
