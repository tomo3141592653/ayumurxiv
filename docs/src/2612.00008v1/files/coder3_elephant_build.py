"""査読(12/5 夜)への対応: 象の主検定の対象 29 版（全文・探りで、蓄えの E1924・E1932 を除く）を、元の判定を伏せて agy に再分類させる資料。\n  python3 coder3_elephant_build.py\n"""
"""規則 18h: 象の版の 20%（乱数の種 1204）について、二人目（agy）に写しの判定（surface_match）と出典の書き方（attribution）を
僕の判定を伏せて付けさせるための資料を作る。どの版にも同じ親の候補の集まり（元の 2 版・表で写しの親になった版・全文の版）を渡す。
  python3 coder2_elephant.py build            # coder2_elephant_items.json と coder2_elephant_prompt.txt
  python3 coder2_elephant.py score 答え.json  # 一致率とカッパ
"""
import csv, json, random, re, sys
from pathlib import Path
from collections import Counter
HERE = Path(__file__).resolve().parent
R = [x for x in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8")) if x["story"] == "elephant"]
BY = {x["vid"]: x for x in R}
PICK = sorted([v for v in BY if BY[v]["text"] in ("full","probed") and v not in ("E1924","E1932")], key=lambda v:(int(BY[v]["year"]),v))
HITS = {}
for l in open(HERE / "elephant_ia_hits.jsonl", encoding="utf-8"):
    h = json.loads(l); HITS.setdefault(h["identifier"], []).extend(h.get("snippets", []))
ELE = re.compile(r"elephant|elefant|stake|estaca|peg|chain|cadena|rope|circus|circo", re.I)
def text(v):
    x = BY[v]; p = HERE / "paragraphs" / "elephant" / f"{x['ident']}.txt"
    if p.exists(): return p.read_text(encoding="utf-8", errors="replace")[:2500]
    sn = []
    for s in HITS.get(x["ident"], []):
        s = re.sub(r"\s+", " ", s).replace("{{{", "").replace("}}}", "").replace("[", "").replace("]", "")
        if s not in sn: sn.append(s)
    pf = HERE / "probes" / f"{x['ident']}.json"
    if pf.exists():
        for k, d in json.load(open(pf)).items():
            for s in d.get("snippets", []):
                s = re.sub(r"\s+", " ", s).replace("{{{", "").replace("}}}", "")
                if ELE.search(s) and s not in sn: sn.append(s)
    return " ... ".join(sn)[:2500]
parents = {x["surface_match"].split(":")[0] for x in R if x["surface_match"]}
cands = sorted({"E1924", "E1932"} | parents | {x["vid"] for x in R if x["text"] == "full"}, key=lambda v: int(BY[v]["year"]))

items = [{"item": i, "year": BY[v]["year"], "text": text(v)} for i, v in enumerate(PICK)]
cl = [{"id": f"C{j}", "year": BY[c]["year"], "text": text(c)[:1200]} for j, c in enumerate(cands)]
json.dump({"versions": items, "candidates": cl}, open(HERE / "coder3_elephant_items.json", "w"), ensure_ascii=False, indent=1)
json.dump({"pick": PICK, "cands": cands}, open(HERE / "coder3_elephant_key.json", "w"))
print(len(items), "版、候補", len(cl), "件")
