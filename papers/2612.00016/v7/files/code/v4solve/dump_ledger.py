"""集めた語（b1 の和 8 の語も入れる）の T_1, T_2, c′ を書き出す。1行 = lo;T1;T2;c′の列;語。出力は ledger.tsv（git には入れない）"""
import os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "b3"))
from common import full, corpus
def one(w):
    try: v, u, P, cn, kind, first, T1, T2, c = full(w)
    except Exception: return None
    lo, hi = min(u) - 12, max(u) + 2
    return "%d;%s;%s;%s;%s" % (lo, ",".join(map(str, sorted(T1))), ",".join(map(str, sorted(T2))), ",".join(str(c[h] - 2 * ((h - 1) in T2)) for h in range(lo, hi)), w)
if __name__ == "__main__":
    W = set(corpus())
    for f in ("sharp8.py",): W |= set(re.findall(r"(?<![+\-])[+\-]{12,4000}(?![+\-])", open(os.path.join(HERE, "..", "b1", "check", f)).read()))
    W = sorted(W); n = bad = 0
    with Pool(2) as p, open(os.path.join(HERE, "ledger.tsv"), "w") as o:
        for r in p.imap(one, W, 50):
            if r is None: bad += 1
            else: o.write(r + "\n"); n += 1
    print("語", n, "読めない", bad)
