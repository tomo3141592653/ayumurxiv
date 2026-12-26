"""長さ n までの全部の語で、払い先 A∪B（hall.py）の中に、上りを1本ずつ別の下りに払わせる割り当て（完全マッチング）があるかを調べる。
無い語（Hall の条件が破れる語）を数えて例を出す。  python3 hall_exh.py 16"""
import itertools, sys
from hall import eligible


def has_matching(E):
    match = {}
    def aug(t, seen):
        for d in E[t]:
            if d in seen: continue
            seen.add(d)
            if d not in match or aug(match[d], seen):
                match[d] = t; return True
        return False
    return all(aug(t, set()) for t in E)


if __name__ == "__main__":
    N = int(sys.argv[1]); rule = sys.argv[2] if len(sys.argv) > 2 else "AB"
    for n in range(1, N + 1):
        bad = []
        for tup in itertools.product("+-", repeat=n):
            w = "".join(tup)
            if w.startswith("+") and False: continue
            E = eligible(w, rule)
            if E and not has_matching(E): bad.append(w)
        print(n, "破れる語", len(bad), bad[:3], flush=True)
