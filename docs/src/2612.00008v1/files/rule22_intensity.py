"""規則 22（c）: 猿の合わせた表（versions.csv ＋ versions_monkey_ext.csv）で、置き換えの組（創始者の値 → 新しい値）のうち
前回（intensity_pairs_monkey.json、agy の判定 intensity_judg_monkey_1205.json）に無い組を出し、伏せた判定を足して集計する。
  python3 rule22_intensity.py newpairs                 # 新しい組を rule22_newpairs.json に（乱数の種 1205 で並べ替え、話・版は伏せる）
  python3 rule22_intensity.py tally rule22_judg.json   # 前回の判定と合わせて、足した版・合わせた表で集計
"""
import csv, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ip", HERE / "intensity_pairs.py"); ip = importlib.util.module_from_spec(spec); spec.loader.exec_module(ip)
rows = [r for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8")) if r["story"] == "monkey"]
ext = list(csv.DictReader(open(HERE / "versions_monkey_ext.csv", encoding="utf-8")))
extids = {r["vid"] for r in ext}
fvals = defaultdict(set)
for r in rows:
    if r["vid"] in ip.FOUNDERS["monkey"]:
        for k, v in ip.details(r).items(): fvals[k].add(v)
items = []
for r in rows + ext:
    if r["vid"] in ip.FOUNDERS["monkey"]: continue
    for k, v in ip.details(r).items():
        if k in ip.SLOTS["monkey"] and k in fvals and v not in fvals[k]:
            items.append((r["vid"], "copy" if r["surface_match"] else "retell", k, v))
old = [tuple(p) for p in json.load(open(HERE / "intensity_pairs_monkey.json"))]
oldj = {j["id"]: j["judgment"] for j in json.load(open(HERE / "intensity_judg_monkey_1205.json"))}
lab = {p: oldj[i] for i, p in enumerate(old)}
need = sorted({(k, f, v) for _, _, k, v in items for f in fvals[k]} - set(lab))
if sys.argv[1] == "newpairs":
    random.Random(1205).shuffle(need)
    q = [{"q": i, "slot": ip.SLOTS["monkey"][k], "original": f, "new": v} for i, (k, f, v) in enumerate(need)]
    json.dump(q, open(HERE / "rule22_newpairs.json", "w"), ensure_ascii=False, indent=1)
    json.dump([list(p) for p in need], open(HERE / "rule22_newpairs_key.json", "w"))
    print(json.dumps(q, ensure_ascii=False, indent=1)); sys.exit()
key = [tuple(p) for p in json.load(open(HERE / "rule22_newpairs_key.json"))]
for j in json.load(open(sys.argv[2])): lab[key[j["q"]]] = j["judgment"]
tab = defaultdict(Counter); vals = defaultdict(lambda: defaultdict(set))
for vid, kind, k, v in items:
    js = {lab[(k, f, v)] for f in fvals[k]}
    res = js.pop() if len(js) == 1 else "mixed"
    for scope in (("ext" if vid in extids else "base"), "combined"):
        tab[(scope, kind, k)][res] += 1; vals[(scope, kind, k)][res].add(v)
    print(f"{vid}\t{kind}\t{k}\t{v}\t{res}")
for key2 in sorted(tab):
    print(key2, dict(tab[key2]), {r: len(s) for r, s in vals[key2].items()})
