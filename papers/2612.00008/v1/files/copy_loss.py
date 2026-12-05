"""写しの版と写した元の版を比べ、元の版にある枠ごとに、子で 同じ値 / 替わった / 消えた のどれかを数える（codex 12/5 の指摘: 114/119 は両方に見える枠だけを分母にしていて、消えた枠が入っていない）。
消えたかどうかは子が全文のときだけ意味があるので、子と元の両方が全文（full）の組と、それ以外の組を分けて出す。
値のある枠（=値）と、値の無い枠（有無だけの符号）も分ける。clusters.json で意味をまとめた値で比べる（copy_subst.py と同じ）。

  python3 copy_loss.py versions.csv
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path
cl = json.loads((Path(__file__).parent / "clusters.json").read_text())
rows = list(csv.DictReader(open(sys.argv[1])))
by = {r["vid"]: r for r in rows}
def codes(r):
    c = cl.get(r["story"], {})
    out = {}
    for d in filter(None, r["details"].split(";")):
        k, _, v = d.removesuffix("@own").partition("=")
        out.setdefault(k, set())
        if v: out[k].add(c.get(k, {}).get(v, v))
    return out
tab = {g: Counter() for g in ("full-full", "other")}
import importlib.util
spec = importlib.util.spec_from_file_location("fs", Path(__file__).parent / "fragsim.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
by_ident = {}
for r in rows:
    by_ident.setdefault(r["ident"], r)
for r in rows:
    m = re.match(r"([A-Z]\d{4}[A-Za-z0-9]*)", r["surface_match"])
    if m and m.group(1) in by:
        src = by[m.group(1)]
    elif r["vid"] in fs.PAIRS:   # 親を本の名前で書いたカエルの全文の写し（fragsim.py の対応表、最初の親）
        src = by_ident[fs.PAIRS[r["vid"]][0]]
    else:
        continue
    if src["ident"] == r["ident"]:   # 同じ文書の中の引用
        continue
    g = "full-full" if (src["text"] == "full" and r["text"] == "full") else "other"
    a, b = codes(src), codes(r)
    line = []
    for k, va in a.items():
        kind = "値" if va else "有無"
        if k not in b: res = "消えた"
        elif va and b[k] and b[k] != va: res = "替わった"
        elif va and not b[k]: res = "値が消えた"
        else: res = "同じ"
        tab[g][(kind, res)] += 1
        if res != "同じ": line.append(f"{k}:{res}")
    print(f"{g:9s} {r['vid']:10s} ← {src['vid']:10s} 元の枠 {len(a)}  " + " ".join(line))
for g, c in tab.items():
    print(f"\n== {g}")
    for kind in ("値", "有無"):
        n = sum(v for (k, _), v in c.items() if k == kind)
        print(f"  {kind}の枠 {n}: " + "、".join(f"{res} {v}" for (k, res), v in sorted(c.items()) if k == kind))
