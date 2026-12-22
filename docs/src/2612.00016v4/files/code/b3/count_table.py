"""証明の §3 の「面積 → 払いの数」の表を全数で確かめる。
深さ1..4 の寄り道の束（基準の高さから下）を、下りの本数 (n1,n2,n3,…)（基準、その1つ下、…）で表す。面積 = Σ (2k−1) n_k。
深さ M の束は n_1,…,n_M ≥ 1、n_{M+1}=0。各高さの D_2 は高々1本で、寄り道の入口のうち2段以上深いものは D_2 でない（Type II がその高さに無いとき）。
だから1高さの損 ε_k ≤ 1 で、ε_k = 1 には「1段の寄り道」がその高さに1本要る: n_k − ε_k ≥ 1 （k<M）、n_M − ε_M ≥ n_M − 1。
free は損の無い高さ（Type II がその1つ下の高さにあり、記録の窓を過ぎている、または新しい下り）。"""
from itertools import product
def least(A, free, excl=(), NM=30, detail=False):
    """面積 ≥ A の束の、払われた数の最小。free: 損の無い段の集合（1 始まり）。段5以下は x−6 以下で数えない扱いにせず深さ ≥4 を別に 4 とする"""
    best = 99; arg = []
    for M in (1, 2, 3):
        for n in product(range(1, NM if M == 1 else 14), repeat=M):
            if sum((2 * k + 1) * n[k] for k in range(M)) < A: continue
            tot = 0
            for k in range(M):
                loss = 0 if (k + 1) in free else 1
                tot += max(n[k] - loss, 1 if k < M - 1 else 0)
            if n in excl: continue
            if tot < best: best, arg = tot, [n]
            elif tot == best: arg.append(n)
    # 深さ ≥ 4: 段1〜4 の下りが1本ずつ、入口は深いか新しい → 4
    if best > 4: best, arg = 4, ["深さ≥4"]
    return best, arg[:8]
if __name__ == "__main__":
    print("J1（基準 x−2、段3・4 は新しい）面積≥10:", least(10, {3, 4}))
    print("J1、x−4∈T_2（段2 も損なし）面積≥10:", least(10, {2, 3, 4}))
    print("J1 面積≥11:", least(11, {3, 4})); print("J1 面積≥18:", least(18, {3, 4})); print("J1 面積≥25:", least(25, {3, 4}))
    for A in (5, 8, 9, 10): print("J2（基準 x−1、段3 以下は新しい）面積≥%d:" % A, least(A, {3, 4}), " x−3∈T_2:", least(A, {2, 3, 4}), " 全部窓の外:", least(A, {1, 2, 3, 4}))
