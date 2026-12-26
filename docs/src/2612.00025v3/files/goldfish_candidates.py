"""金魚142断片の全部の組から、同じ文かもしれない組を拾って、つながりごとに並べる（読むための一覧）。"""
import csv, json, os, sys
from pathlib import Path
from textsim import norm_words, longest_run, containment
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[3])
D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files"
rows = list(csv.DictReader(open(D / "seconds_candidates.csv", encoding="utf-8")))
W = [norm_words(r["fragment"]) for r in rows]
n = len(rows)
pairs = []
for i in range(n):
    for j in range(i + 1, n):
        run, ws = longest_run(W[i], W[j])
        c = containment(W[i], W[j])
        if run >= 4 or c >= 0.45:
            pairs.append((i, j, run, round(c, 2), " ".join(ws)))
par = list(range(n))
def f(x):
    while par[x] != x:
        par[x] = par[par[x]]; x = par[x]
    return x
for i, j, run, c, _ in pairs:
    par[f(i)] = f(j)
comp = {}
for i in range(n): comp.setdefault(f(i), []).append(i)
out = csv.writer(open("goldfish_pairs.csv", "w", encoding="utf-8", newline=""))
out.writerow(["n1", "n2", "run_words", "containment", "shared_run"])
for p in pairs: out.writerow([p[0] + 1, p[1] + 1, *p[2:]])
k = 0
for root, mem in sorted(comp.items(), key=lambda kv: -len(kv[1])):
    if len(mem) < 2: continue
    k += 1
    print(f"\n=== 候補のつながり {k}（{len(mem)}件）")
    for i in mem:
        r = rows[i]
        print(f"  {i+1:3d} {r['year'] or '----'} {r['identifier'][:34]:34s} | {r['title'][:38]:38s} | {r['fragment']}")
    for i, j, run, c, ws in pairs:
        if f(i) == root and run < 8:
            print(f"     弱い組 {i+1}-{j+1}: 連続{run}語 含有{c} [{ws}]")
print("\n単独:", sum(1 for m in comp.values() if len(m) == 1), "組の数:", len(pairs))
