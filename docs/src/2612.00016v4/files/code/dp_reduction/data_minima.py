"""§6.4 の表の data 列の確かめ: フォルダにある語（+ と - だけの行）全部について、8本の不等式の左辺の最小を出す。
語の末尾に上りを足して、払いが決まる所まで伸ばす（凍結の補題）。  # no-test: 探索用"""
import sys, os, re, glob
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
for d in (os.path.join(HERE, "..", "code"), os.path.join(HERE, "..")):   # 作業フォルダでは ../code、論文の付属ファイルでは ..
    sys.path.insert(0, d)
from fast_inspect import analyse
unit = lambda k: 4 if k == 0 else (1 if k == 1 else 0)
def lhs(w):
    w = w + "+" * (len(w) + 10)
    u, P, cn, kind, first, T1t, T2 = analyse(w)
    c = Counter()
    for i, ch in enumerate(w):
        if ch == "-": c[u[i]] += unit(cn[i])
    S = set(T1t); T2 = set(T2)
    sm = lambda a, b: sum(c[h] - 2 * ((h - 1) in T2) for h in range(a, b + 1))
    out = {}
    def put(k, v): out[k] = min(out.get(k, 10**9), v)
    for x in S:
        put("S", sm(x - 5, x - 1))
        if x + 1 in S and x - 1 not in S: put("B1o", sm(x - 5, x))
        for g in (2, 3, 4):
            if x + g in S: put("B%d" % g, sm(x - 5, x + g - 1))
        if x + 1 in S and x + 2 in S: put("C", sm(x - 5, x + 1))
        if x + 1 in S and x + 3 in S: put("T013", sm(x - 5, x + 2))
        if x + 1 in S and x + 4 in S: put("T014", sm(x - 5, x + 3))
    return out
if __name__ == "__main__":
    words = {}
    for f in glob.glob(os.path.join(HERE, "..", "**", "*.txt"), recursive=True) + glob.glob(os.path.join(HERE, "..", "**", "*.out"), recursive=True):
        try: txt = open(f, errors="ignore").read()
        except OSError: continue
        for m in re.finditer(r"(?<![+\-])[+\-]{12,4000}(?![+\-])", txt):
            words.setdefault(m.group(0), os.path.relpath(f, os.path.join(HERE, "..")))
    best = {}
    for w, f in words.items():
        if "-" not in w or "+" not in w: continue
        try: r = lhs(w)
        except Exception: continue
        for k, v in r.items():
            if k not in best or v < best[k][0]: best[k] = (v, f, len(w))
    print("語の数", len(words))
    for k in ("S", "B1o", "B2", "B3", "B4", "C", "T013", "T014"): print(k, best.get(k))
