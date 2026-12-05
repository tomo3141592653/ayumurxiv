"""規則 15a: 象の（全文＋探り）の版を、出典の書き方 × 写し／言い直しで分け、版数・系統の数・版あたりの新しい枠（--unmarked）を出す。蓄えの 2 版は除く。
  python3 table15a_elephant.py > table15a_elephant_1205.txt
"""
import csv
from collections import defaultdict
from novelty import per_version
rows = [r for r in csv.DictReader(open("versions.csv")) if r["story"] == "elephant" and r["text"] in ("full", "probed")]
rows.sort(key=lambda r: int(r["year"][:4]))
vids = [r["vid"] for r in rows][2:]
pv = per_version(rows, 2, True)
by = {r["vid"]: r for r in rows}
cell = defaultdict(list)
for v, (t, ns, nv) in zip(vids, pv):
    r = by[v]
    kind = "写し" if r["surface_match"] else "言い直し"
    parent = r["surface_match"].split(":")[0].split(";")[0] if r["surface_match"] else v
    cell[(t, kind)].append((v, ns, nv, parent))
print("出典の書き方   辺      版  系統  版あたりの新しい枠  版あたりの新しい値  版")
for (t, k), L in sorted(cell.items()):
    print(f"{t:13s} {k:6s} {len(L):2d}  {len({p for *_, p in L}):2d}   {sum(x[1] for x in L)/len(L):5.2f}   {sum(x[2] for x in L)/len(L):5.2f}   {' '.join(x[0] for x in L)}")
