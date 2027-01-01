"""閉じた組ひもの Jones 多項式（Kauffman の括弧の状態和）。初期の環の結び目の型を、Alexander で区別できないもの
（8_20 と 3_1#3_1 など）について確かめる。word は (i, ±1) の列、i=0..n-2。"""
import sympy as sp, itertools
A, t = sp.symbols('A t')
def jones(word, nstr=3):
    # 各糸の各区間に辺の番号を振る。交点 k は糸 i,i+1 の入り (a,b) と出 (c,d) を持つ
    cur = list(range(nstr)); nxt = nstr; X = []
    for (i, s) in word:
        a, b = cur[i], cur[i+1]; c, d = nxt, nxt+1; nxt += 2
        X.append((a, b, c, d, s)); cur[i], cur[i+1] = c, d
    close = {cur[j]: j for j in range(nstr)}  # 終わりの辺 = 始まりの辺 j
    def find(p, x):
        while p[x] != x: x = p[x]
        return x
    tot = 0
    for st in itertools.product((0, 1), repeat=len(X)):
        p = list(range(nxt))
        def un(x, y): p[find(p, x)] = find(p, y)
        for e, j in close.items(): un(e, j)
        na = 0
        for (a, b, c, d, s), x in zip(X, st):
            # 正の交点 s=+1（a が b の上を越える向き）で A 平滑化は (a,b)(c,d) をつなぐ水平、B は (a,c)(b,d) の縦
            hor = (x == 0) if s > 0 else (x == 1)
            if hor: un(a, b); un(c, d)
            else: un(a, c); un(b, d)
            na += 1 if x == 0 else -1
        loops = len({find(p, e) for e in range(nxt)})
        tot += A**na * (-A**2 - A**-2)**(loops - 1)
    w = sum(s for (_, s) in word)
    V = sp.expand((-A**3)**(w) * tot)   # 上の平滑化の向きに合わせた符号（鏡像の取り方の約束）
    return sp.expand(V.subs(A, t**sp.Rational(-1, 4)))
if __name__ == '__main__':
    tests = { '8_19 (s1s2)^4': [(0,1),(1,1)]*4,
             '8_20 cand': [(0,1)]*3+[(1,-1)]+[(0,-1)]*3+[(1,-1)],
             '8_21 cand': [(0,1)]*3+[(1,1)]+[(0,-1)]*2+[(1,1)]*2,
             'granny s1^3 s2^3': [(0,1)]*3+[(1,1)]*3, 'square s1^3 s2^-3': [(0,1)]*3+[(1,-1)]*3}
    print('3_1 (2本 s1^3) :', jones([(0,1)]*3, 2))
    for k, w in tests.items(): print(k, ':', jones(w), ' |V(-1)|=', abs(jones(w).subs(t, -1)))
