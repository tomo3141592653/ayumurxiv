"""時刻順の貪欲な割り当て: 証人のある上り t ごとに、証人の窓（どれかの証人 s の [s,t)）の中でまだ使っていない下りを1本取る。
取り方: newest（最も新しい）/ oldest（最も古い）/ highest（出発の高さが最も高い、同点は新しい）/ lowest。
全部の語で、取れる下りが尽きないか（＝1対1の割り当てを貪欲に作れるか）を総当たりで見る。  python3 greedy.py 18"""
import itertools, sys
from hall import witnesses


def greedy(word, how):
    u, wit = witnesses(word)
    used = set()
    for t in sorted(wit):
        s = min(wit[t])
        ds = [d for d in range(s, t) if word[d] == '-' and d not in used]
        if not ds: return t
        if how == "newest": d = ds[-1]
        elif how == "oldest": d = ds[0]
        elif how == "highest": d = max(ds, key=lambda d: (u[d], d))
        elif how == "lowest": d = min(ds, key=lambda d: (u[d], -d))
        used.add(d)
    return None


if __name__ == "__main__":
    N = int(sys.argv[1]); hows = ["newest", "oldest", "highest", "lowest"]; bad = {}
    for n in range(1, N + 1):
        for tup in itertools.product("+-", repeat=n):
            w = "".join(tup)
            for h in hows:
                if h not in bad and greedy(w, h) is not None: bad[h] = (n, w)
        print(n, {h: bad.get(h) for h in hows}, flush=True)
        if len(bad) == len(hows): break
