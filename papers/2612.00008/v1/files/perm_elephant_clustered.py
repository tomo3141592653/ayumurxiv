"""規則 15c・21e: 象の主の比較を、同じ親を写した named の版（E2008・E2011P は E1994 の写し）を一つにまとめた単位で、全組み合わせの厳密な置換で見る。
named 単位 = {E1941, E2008+E2011P（平均）}。他の群（generic・none・first_person）は版ごと。蓄えは novelty.py と同じ最初の 2 版（E1924・E1932）。
  python3 perm_elephant_clustered.py > perm_elephant_clustered_1205.txt
"""
import csv, itertools
from novelty import per_version
rows = [r for r in csv.DictReader(open("versions.csv")) if r["story"] == "elephant" and r["text"] in ("full", "probed")]
rows.sort(key=lambda r: int(r["year"][:4]))
# per_version は vid を返さないので、同じ並びで vid を付ける（蓄えの 2 版を除く）
vids = [r["vid"] for r in rows][2:]
pv = per_version(rows, 2, True)
assert len(vids) == len(pv)
d = {v: p for v, p in zip(vids, pv)}
named_units = [d["E1941"][1], (d["E2008"][1] + d["E2011P"][1]) / 2]
others = [n for v, (t, n, _) in d.items() if t in ("generic", "none", "first_person")]
units = named_units + others
obs = sum(named_units) / 2 - sum(others) / len(others)
tot = len(units)
hits = n = 0
for idx in itertools.combinations(range(tot), 2):
    a = [units[i] for i in idx]
    b = [units[i] for i in range(tot) if i not in idx]
    n += 1
    hits += (sum(a) / 2 - sum(b) / len(b)) <= obs + 1e-12
print(f"named の単位 {len(named_units)}（E1941、E2008+E2011P）、他の群の版 {len(others)}")
print(f"named の単位あたりの新しい枠 {sum(named_units)/2:.2f}、他の群の版あたり {sum(others)/len(others):.2f}、差 {obs:+.3f}")
print(f"厳密な置換（{n} 通り）の片側 p = {hits/n:.4f}  （{hits} 通りが差 {obs:+.3f} 以下）")
print("全文だけの集計（--full-only）: 蓄えの最初の 2 版（E1924・E1941）に named が入るため named の版が残らず、推定不能")
