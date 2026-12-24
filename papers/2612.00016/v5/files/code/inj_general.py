"""A で払う上り（証人のある上りで、前に q+1 からの下りがあるもの）t1 < t1′ が同じ高さ q から出ていて、
A の払い先（直前の q+1 からの下り）が違うとき、t1・t1′ それぞれの直前の「q−1 からの下り」が違うかを、長さ n までの全部の語で見る。
  python3 inj_general.py 16"""
import itertools, sys
from hall import witnesses
N = int(sys.argv[1]); bad = None; cnt = 0
for n in range(1, N + 1):
    for tup in itertools.product("+-", repeat=n):
        w = "".join(tup); u, wit = witnesses(w)
        downs = [i for i, c in enumerate(w) if c == '-']
        A = {}
        for t in wit:
            q = u[t]; prev = [d for d in downs if d < t and u[d] == q + 1]
            if prev:
                es = [d for d in downs if d < t and u[d] == q - 1]
                A[t] = (q, prev[-1], es[-1] if es else None)
        ts = sorted(A)
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                a, b = A[ts[i]], A[ts[j]]
                if a[0] == b[0] and a[1] != b[1]:
                    cnt += 1
                    if a[2] == b[2] and bad is None: bad = (w, ts[i], ts[j], a, b)
    print(n, "組", cnt, "同じ e の例", bad, flush=True)
    if bad: break
