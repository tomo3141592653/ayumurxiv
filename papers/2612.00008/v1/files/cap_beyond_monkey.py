"""猿の句の組で、上限 60 の先（61〜120 位）に話の版がどれだけ残るかの見積もり（12/5、探索の資料。表には足さない）。
話らしさの目安（機械）: 断片に monkey(s) と、banana / ladder / stairs / water / hose / climb のどれかが一緒に出る。
先頭 60 件（monkey_ia_hits.jsonl に保存した断片）と、今取り直した 61〜120 位で同じ目安の割合を比べる。
  uv run --no-project python ayumu-lab/research/animal-parables/cap_beyond_monkey.py
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
Q = {"five_monkeys": '"five monkeys"', "new_monkey": '"new monkey"'}
DEC = {"1990-1999": (1990, 1999), "2000-2005": (2000, 2005), "2006-2012": (2006, 2012)}
story = lambda s: bool(re.search(r"monkey", s, re.I)) and bool(re.search(r"banana|ladder|stair|water|hose|climb", s, re.I))
H = [json.loads(l) for l in open(HERE / "monkey_ia_hits.jsonl", encoding="utf-8")]
def page(q, y0, y1, n):
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=60&page=" + str(n)
         + "&user_query=" + urllib.parse.quote_plus(f"({q}) AND year:[{y0} TO {y1}]"))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120))["response"]["body"]["hits"]["hits"]
for qn, q in Q.items():
    for dn, (y0, y1) in DEC.items():
        first = [h for h in H if h["query"] == qn and h.get("decade") == dn]
        a = sum(story(" ".join(h["snippets"])) for h in first)
        nxt = page(q, y0, y1, 2); time.sleep(0.5)
        b = sum(story(" ".join(h.get("highlight", {}).get("text", []))) for h in nxt)
        print(f"{qn:14s} {dn}: 1〜60 位 {a}/{len(first)}、61〜120 位 {b}/{len(nxt)}")
