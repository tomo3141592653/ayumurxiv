"""証人のある上り t を、決まった規則で1本の下りに払わせ、全部の語で1対1（単射）になるかを総当たりで見る。
規則（窓は証人 s ごとの [s,t)。s は最も新しい証人 smax か最も古い smin）:
  last_smax : 窓 [smax,t) で最も新しい下り
  first_smax: 窓 [smax,t) で最も古い下り
  last_smin / first_smin: 同じく smin の窓
  deep_smax : 窓 [smax,t) で最も低い所から出る下りのうち最も新しいもの
  prevdown  : t より前で最も新しい下り（窓を見ない）
  python3 rules.py 16"""
import itertools, sys
from hall import witnesses


def pick(word, rule):
    u, wit = witnesses(word)
    out = {}
    for t, ws in wit.items():
        s = max(ws) if rule.endswith("smax") else min(ws)
        ds = [d for d in range(s, t) if word[d] == '-']
        if rule == "prevdown":
            ds = [d for d in range(t) if word[d] == '-']; out[t] = ds[-1]; continue
        if rule.startswith("last"): out[t] = ds[-1]
        elif rule.startswith("first"): out[t] = ds[0]
        elif rule.startswith("deep"):
            m = min(u[d] for d in ds); out[t] = [d for d in ds if u[d] == m][-1]
    return out


if __name__ == "__main__":
    N = int(sys.argv[1])
    rules = ["last_smax", "first_smax", "last_smin", "first_smin", "deep_smax", "deep_smin", "prevdown"]
    first_bad = {}
    for n in range(1, N + 1):
        for tup in itertools.product("+-", repeat=n):
            w = "".join(tup)
            for r in rules:
                if r in first_bad: continue
                p = pick(w, r)
                if len(set(p.values())) < len(p): first_bad[r] = (n, w)
        if len(first_bad) == len(rules): break
    for r in rules: print(r, first_bad.get(r, f"長さ{N}まで単射"))
