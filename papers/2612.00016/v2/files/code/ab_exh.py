"""長さ n までの全部の語で、払い先 A∪B に1対1の割り当てが無い語を集め（ab_fail.txt）、各語の分数の割り当ての比（LP）の最大を出す。
  uv run --no-project --with scipy --with numpy python ab_exh.py 20"""
import itertools, sys
from hall import eligible, hall_ratio
from hall_exh import has_matching
N = int(sys.argv[1]); out = open("ab_fail.txt", "w"); best = (0, "")
for n in range(1, N + 1):
    cnt = 0
    for tup in itertools.product("+-", repeat=n):
        w = "".join(tup); E = eligible(w, "AB")
        if E and not has_matching(E):
            r = hall_ratio(E); cnt += 1; out.write(f"{n} {r:.4f} {w}\n")
            if r > best[0]: best = (r, w)
    out.flush(); print(n, "破れる語", cnt, "比の最大", round(best[0], 4), best[1], flush=True)
