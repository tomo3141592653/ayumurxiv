"""写しの版（surface_match が版の ID を指すもの）と、写した元の版を、両方が値を書いた枠で比べ、値が替わった枠を出す（写しの中の置き換え。Lerique & Roth 2018 の型）。
surface_match の先頭の「ID:」または「ID」を元の版とみなす。元が versions.csv に無いもの（Scott:readily enough など本の名前）は飛ばす。

  python3 copy_subst.py versions.csv
"""
import csv, json, re, sys
from pathlib import Path
cl = json.loads((Path(__file__).parent / "clusters.json").read_text())
rows = list(csv.DictReader(open(sys.argv[1])))
by = {r["vid"]: r for r in rows}
def vals(r):
    c = cl.get(r["story"], {})
    out = {}
    for d in filter(None, r["details"].split(";")):
        k, _, v = d.removesuffix("@own").partition("=")
        if v: out.setdefault(k, set()).add(c.get(k, {}).get(v, v))
    return out
tot = same = 0
for r in rows:
    m = re.match(r"([A-Z]\d{4}[A-Za-z0-9]*)", r["surface_match"])
    if not m or m.group(1) not in by: continue
    src = by[m.group(1)]
    a, b = vals(src), vals(r)
    shared = sorted(set(a) & set(b))
    diff = [f"{k}: {'/'.join(sorted(a[k]))} → {'/'.join(sorted(b[k]))}" for k in shared if a[k] != b[k]]
    tot += len(shared); same += len(shared) - len(diff)
    print(f"{r['vid']:10s} ← {src['vid']:10s} 共通の枠 {len(shared)} 替わった {len(diff)}  " + "; ".join(diff))
print(f"\n合計: 共通の枠 {tot}、替わらなかった {same}（{same/tot:.2f}）")
