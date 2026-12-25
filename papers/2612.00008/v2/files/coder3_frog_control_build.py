"""査読(12/5 夜)への対応: カエルの「急に入れたときの水」の枠を、値を含まない形で定義し直し、原文を伏せて agy に付け直させる資料。
対象は versions.csv で F_warm_jump か F_boil_jump を持つ 62 版（全文 18・断片 44）。
  python3 coder3_frog_control_build.py   → coder3_frog_items.json, coder3_frog_key.json
"""
import csv, json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = [x for x in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8")) if x["story"] == "frog"]
HITS = {}
for l in open(HERE / "frog_ia_hits.jsonl", encoding="utf-8"):
    h = json.loads(l); HITS.setdefault(h["identifier"], []).extend(h.get("snippets", []))
def text(x):
    p = HERE / "paragraphs" / "frog" / f"{x['ident']}.txt"
    if p.exists(): return p.read_text(encoding="utf-8", errors="replace")[:2500]
    sn = []
    for s in HITS.get(x["ident"], []):
        s = re.sub(r"\s+", " ", s).replace("{{{", "").replace("}}}", "")
        if s not in sn: sn.append(s)
    return " ... ".join(sn)[:2500]
sel = [x for x in R if any(s.startswith(("F_warm_jump", "F_boil_jump")) for s in x["details"].split(";"))]
sel.sort(key=lambda x: (int(x["year"][:4]), x["vid"]))
items = [{"item": i, "year": x["year"], "text": text(x)} for i, x in enumerate(sel)]
json.dump({"versions": items}, open(HERE / "coder3_frog_items.json", "w"), ensure_ascii=False, indent=1)
json.dump({"pick": [x["vid"] for x in sel]}, open(HERE / "coder3_frog_key.json", "w"))
print(len(items), "版", sum(1 for i in items if not i["text"]), "版は本文が空")
