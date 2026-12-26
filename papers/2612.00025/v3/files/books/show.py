"""記憶の主張の件（符号つき）ごとに、同じ件の中で引けた別の断片を並べる（読んで符号を決めるため）。元の生の検索結果も合わせる。"""
import csv, gzip, json, os, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = Path(os.environ.get("AYUMU_ROOT") or H.parents[3]); D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files"
rows = list(csv.DictReader(open(D / "seconds_candidates.csv", encoding="utf-8"))); ST = {json.loads(l)["n"]: json.loads(l) for l in open(D / "stance_codex.jsonl")}
F = {}
cl = lambda x: re.sub(r"\s+", " ", re.sub(r"\{\{\{|\}\}\}|[\[\]]", "", x)).strip()
ids = {r["identifier"]: n for n, r in enumerate(rows, 1)}
for l in gzip.open(D / "ia-hits.jsonl.gz", "rt"):
    h = json.loads(l)
    if h["identifier"] in ids: F.setdefault(ids[h["identifier"]], []).extend(map(cl, h["highlight"]))
for l in open(H / "sweep.jsonl"):
    r = json.loads(l); F.setdefault(r["n"], []).extend(map(cl, r["frags"]))
want = set(sys.argv[1:])
for n, r in enumerate(rows, 1):
    s = ST[n]
    if s["topic"] != "memory" or (want and s["stance"] not in want): continue
    out = []
    for t in F.get(n, []):
        if re.search(r"gold ?fish|three[- ]second|3[- ]second|myth", t, re.I) and not any(t[5:-5] in o for o in out): out.append(t)
    print(f"\n#{n} {r['year']} [{s['stance']}] {r['title'][:60]} | {r['fragment'][:200]}")
    for t in out: print("   -", t[:170])
