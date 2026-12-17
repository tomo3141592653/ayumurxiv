"""証人の供給の補題 #A(y) ≤ #(y−2 の時刻) − 1 の反例を組みにいく。基準 b = y−2。
y−2 への訪問の値 g（f = P − t·b）を、上向きの寄り道で前の値をまたぎ、戻りの f(r+1) を前の値にちょうど合わせる。
上向きの寄り道の中: y−1 と y の往復（戻りごとに f が 3 増える）と、y で y+1 への寄り道（f が 5 増える）で値を合わせる。"""
import sys
from supply_inj import charges
B = 30; y = B + 2

def run(rounds, depth):
    w = ['+'] * B; u = [0]; P = [0]
    def step(ch):
        P.append(P[-1] + u[-1]); u.append(u[-1] + (1 if ch == '+' else -1)); w.append(ch)
    u = [0]; P = [0]
    for i in range(B): P.append(P[-1] + u[-1]); u.append(u[-1] + 1)
    f = lambda: P[-1] - (len(u) - 1) * B
    gs = [f()]
    for k in range(rounds):
        # 下向きの寄り道: 深さ depth（値を下げる）
        for _ in range(depth): step('-')
        for _ in range(depth): step('+')
        gs.append(f())
        # 上向きの寄り道: y−1, y に上がり、前の値（今より大きいもの）を小さい順に戻りの f(r+1) で合わせる
        targets = sorted(g for g in gs if g > f())
        step('+')                       # y−1
        for tg in targets:
            # いま y−1 にいる。戻り（y−1 → y の上り）の f(r+1) = f(今) + 1。tg に合わせるため y に上がって y+1 寄り道や往復を入れる
            while True:
                cur = f() + 1           # ここで上がれば f(r+1)
                if cur == tg: step('+'); step('-'); break    # 上がって（払いの戻り）、また y−1 へ（次の下り）
                if cur > tg: break      # 行き過ぎ（合わせられない）
                # 値を進める: y へ上がって y+1 に寄るか、そのまま y−1 と往復
                d = tg - cur
                if d >= 5 and d % 3 != 0: step('+'); step('+'); step('-'); step('-')   # y, y+1, y, y−1: +2+3+2 → f が 7 増えて y−1 に戻る（間の戻りは払いが要らない値）
                else: step('+'); step('-')                                          # y−1 → y → y−1: f が 3 増える
        step('-')                       # y−2 へ戻る
        gs.append(f())
    return ''.join(w), len(gs)

best = None
for rounds in range(2, 9):
    for depth in range(1, 12):
        wd, m = run(rounds, depth)
        cs = charges(wd)
        n = len(wd); uu = [0]
        for ch in wd: uu.append(uu[-1] + (1 if ch == '+' else -1))
        A = sum(1 for (yy, s, a) in cs if yy == y)
        v = sum(1 for t in range(n) if uu[t] == y - 2)
        if best is None or A - v > best[0]: best = (A - v, rounds, depth, A, v)
print('A − v の最大', best)
