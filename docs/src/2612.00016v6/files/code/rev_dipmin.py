"""逆順 (C) Case A (b)、[d, s₂) に挿した谷（x または x−1 から下へ潜って戻る輪）の L₂ = x−2 基準の寄与 c と、
x−5 以上からの下りの数 U。U ごとの c の最小（輪をいくつ組み合わせても、和の最小は各輪の最小の組み合わせ）。"""
import itertools
def loops(base, n):   # base（x からの差: 0 = x, −1 = x−1）から下へ、下り n 本で戻る輪（base より下にいる）
    out = []
    def rec(h, path, downs, ups):
        if downs == n and h == base and path: out.append(list(path)); return
        if downs < n:
            path.append(h - 1); rec(h - 1, path, downs + 1, ups); path.pop()
        if h < base and ups < downs:
            path.append(h + 1); rec(h + 1, path, downs, ups + 1); path.pop()
    rec(base, [], 0, 0)
    return [p for p in out if all(q < base for q in p[:-1])]
best1 = {}
for base in (0, -1):
    for n in range(1, 7):
        for p in loops(base, n):
            c = sum(h + 2 for h in p)                       # h − (x−2)
            U = sum(1 for a, b in zip([base] + p, p) if b < a and a >= -5)
            best1[U] = min(best1.get(U, 99), c)
print('輪一つ: U → c の最小', dict(sorted(best1.items())))
cm = {0: 0}
for U in range(1, 7):
    cm[U] = min(cm[U - u] + best1[u] for u in best1 if u <= U)
print('輪の組み合わせ: U → c の最小', cm)
