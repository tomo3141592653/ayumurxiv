"""カエルの全文の版について、僕の写し／言い直しの判定（surface_match の有無）と、8 語一致の自動判定（それより前の全文の版のどれかと 8 語以上の連続一致）を並べ、一致率とカッパを出す（機械による二人目の判定、全文の版だけ）。
  uv run --no-project python ayumu-lab/research/animal-parables/fragsim_kappa.py
"""
import csv, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fs", HERE / "fragsim.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
NO_PARENT_TEXT = {"F1959PW"}  # 親（PRJ 1951）の本文を持っていない写し
rows = list(csv.DictReader(open(HERE / "versions.csv", encoding="utf-8")))
files = {f.stem: f for f in fs.P.glob("*.txt")}
W = {s: fs.words(f) for s, f in files.items()}
G = {s: fs.ngrams(w) for s, w in W.items()}
full = [r for r in rows if r["story"] == "frog" and r["text"] == "full" and r["ident"] in W
        and r["vid"] not in fs.SAME_DOC and r["attribution"] != "origin" and r["vid"] not in NO_PARENT_TEXT]
tab = {(a, b): [] for a in (0, 1) for b in (0, 1)}
for c in full:
    earlier = {r["ident"] for r in rows if r["story"] == "frog" and r["text"] == "full" and r["ident"] in W
               and r["ident"] != c["ident"] and int(r["year"]) <= int(c["year"])}
    cg = fs.ngrams(W[c["ident"]])
    auto = int(any(cg & G[e] for e in earlier))
    man = int(bool(c["surface_match"]))
    tab[(man, auto)].append(c["vid"])
n = sum(len(v) for v in tab.values())
po = (len(tab[(0, 0)]) + len(tab[(1, 1)])) / n
pm = (len(tab[(1, 0)]) + len(tab[(1, 1)])) / n
pa = (len(tab[(0, 1)]) + len(tab[(1, 1)])) / n
pe = pm * pa + (1 - pm) * (1 - pa)
print(f"版 {n}（カエルの全文、段落ファイルあり、起点・同じ文書の引用・親の本文の無い写しを除く。比べる相手は同じ年以前の全文の版）")
for k, v in tab.items():
    print(f"  僕={'写し' if k[0] else '言い直し'} 自動={'写し' if k[1] else '言い直し'}: {len(v)} {' '.join(v)}")
print(f"一致率 {po:.3f}、カッパ {(po - pe) / (1 - pe):.3f}")
