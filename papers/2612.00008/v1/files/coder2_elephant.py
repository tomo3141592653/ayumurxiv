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
PICK = sorted(random.Random(1204).sample(sorted(BY), round(len(BY) * 0.2)))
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
if sys.argv[1] == "build":
    items = [{"item": i, "year": BY[v]["year"], "text": text(v)} for i, v in enumerate(PICK)]
    cl = [{"id": f"C{j}", "year": BY[c]["year"], "text": text(c)[:1200]} for j, c in enumerate(cands)]
    json.dump({"versions": items, "candidates": cl}, open(HERE / "coder2_elephant_items.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"pick": PICK, "cands": cands}, open(HERE / "coder2_elephant_key.json", "w"))
    print(len(items), "版、候補", len(cl), "件"); sys.exit()
key = json.load(open(HERE / "coder2_elephant_key.json"))
ans = {a["item"]: a for a in json.load(open(sys.argv[2]))}
def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b); pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")
mine_c, his_c, mine_a, his_a, rows = [], [], [], [], []
for i, v in enumerate(key["pick"]):
    a = ans[i]; x = BY[v]
    mp = x["surface_match"].split(":")[0]
    hp = key["cands"][int(a["copy_of"][1:])] if a.get("copy_of") else ""
    mine_c.append("copy" if mp else "retell"); his_c.append("copy" if hp else "retell")
    mine_a.append(x["attribution"]); his_a.append(a["attribution"])
    rows.append(f"{v}\t僕 {mp or '-'} / {x['attribution']}\tagy {hp or '-'} / {a['attribution']}\t{a.get('reason','')[:80]}")
print("\n".join(rows))
po, k = kappa(mine_c, his_c); print(f"写しか言い直しか: 一致 {po:.2f}、κ={k:.2f}")
po, k = kappa(mine_a, his_a); print(f"出典の書き方: 一致 {po:.2f}、κ={k:.2f}")
