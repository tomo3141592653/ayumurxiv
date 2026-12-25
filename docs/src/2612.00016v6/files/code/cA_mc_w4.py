"""(C) Case A (b)、(MC) で s₂ = d′+1（順序 5）、W₂ の数える下りがちょうど 4 本（x+1 の下り 1 本と x より下の (2,1)）の場合。
時刻 ≤ T₁ で 12 が要る（T₁ 後の降りが W₂ の中の x+1 の下りと同じになるので、合計 = (≤T₁) + U(W₂)、U(W₂) = 4）。
s′ からの高さの列（x からの差）を作り、W₂ の下りごとに戻りの up r と証人の高さ h−2 を出す。[s′, r) の中に証人が立てば A は要求なし、
立たなければ s′ より前の要求 (j, S)（L_j = x − j、S = 1 + Σ_{[s′, r)} (u − L_j)）。j < 2 の要求は使わない（緩和）。
(MC) の和が 11 ちょうどの 4 枝に W₂ の要求（多いときは 2 本ずつの組）を足し、ILP + U(W′) ≥ 12 かを見る。
"""
import itertools
from ladder_ilp import solve

MC = {'a': [-1, -2, -1, -2, -3, -4, -3, -2, -1], 'b': [-1, -2, -3, -4, -3, -2, -1, -2, -1]}   # s′ .. d−1（x からの差）
AFTER_D = [0, -1, 0, 1, 2, 1]          # d, d+1, d+2, d+3 = τ₀, d+4, d+5 = d′
BELOW = {'dip→谷': [0, -1, 0, -1, -2, -1, 0], '谷→dip': [0, -1, -2, -1, 0, -1, 0]}
REQ = {'a': {'g': (3, 3), 'e0': (3, 6), 'e1': (4, 12), 'f': (5, 17)},
       'b': {'e0': (3, 3), 'g': (3, 6), 'e1': (4, 7), 'f': (5, 10)}}
BR = [('a', {'e0': 'A', 'g': 'A', 'f': 'A', 'e1': 'A'}), ('a', {'e0': 'U', 'g': 'A', 'f': 'A', 'e1': 'A'}),
      ('b', {'e0': 'A', 'g': 'A', 'f': 'A', 'e1': 'A'}), ('b', {'e0': 'A', 'g': 'U', 'f': 'A', 'e1': 'A'})]


def w2_requests(o, shape):
    # s′ からの列: W′, d.., d′, s₂ = d′+1 = x, x+1, x, (below の続き), x+1, x+2 = d₂
    seq = MC[o] + AFTER_D + [0, 1] + BELOW[shape] + [1, 2]
    s2 = len(MC[o]) + len(AFTER_D)
    reqs = []
    for t in range(s2, len(seq) - 1):
        if seq[t + 1] != seq[t] - 1: continue          # 下りだけ
        h = seq[t]
        r = next(q for q in range(t + 1, len(seq)) if seq[q] == h - 1 and seq[q + 1] == h)   # 戻りの up（高さ h−1 から h）
        wh = h - 2
        inner = any(seq[q] == wh and sum(seq[i] - wh for i in range(q, r)) == -1 for q in range(r))
        if inner: continue
        j = -wh                                         # L_j = x − j
        if j < 2: continue
        S = 1 + sum(seq[i] - wh for i in range(0, r))
        reqs.append((j, S))
    return reqs


if __name__ == '__main__':
    for o, st in BR:
        U = sum(4 if v == 'U' else 1 for v in st.values())
        base = [REQ[o][k] for k, v in st.items() if v == 'A']
        for shape in BELOW:
            w2 = w2_requests(o, shape)
            best = None
            for k in range(min(2, len(w2)), 0, -1):
                for sub in itertools.combinations(w2, k):
                    v = solve(base + list(sub), zero=(1,), fresh=True, lemB=dict(c2=2, l3=True))[0]
                    if best is None or v > best[0]: best = (v, sub)
                if best and best[0] + U >= 12: break
            print(o, st, shape, 'W₂ の要求', w2, '一番効く組', best[1] if best else None,
                  'ILP', best[0] if best else None, '合計', (best[0] + U) if best else None, '要る 12', flush=True)
