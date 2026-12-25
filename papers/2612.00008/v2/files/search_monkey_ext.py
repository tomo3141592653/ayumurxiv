"""規則 22（a）: 猿の句の組 "five monkeys" / "new monkey" の 3 期で、取得した 60 件より後の当たりを総数まで集める。
結果は monkey_ext_hits.jsonl（search_frog_ia.py と同じ形: query・decade・identifier・year・title・snippets と順位 rank）。
版にするか・値は人が断片を読んで決める（この道具は判定しない）。
  uv run --no-project python ayumu-lab/research/animal-parables/search_monkey_ext.py
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "monkey_ext_hits.jsonl"
UA = {"User-Agent": "lit-check"}
Q = {"five_monkeys": '"five monkeys"', "new_monkey": '"new monkey"'}
DEC = {"1990-1999": (1990, 1999), "2000-2005": (2000, 2005), "2006-2012": (2006, 2012)}
def page(q, y0, y1, n):
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=60&page=" + str(n)
         + "&user_query=" + urllib.parse.quote_plus(f"({q}) AND year:[{y0} TO {y1}]"))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120))["response"]["body"]["hits"]
with OUT.open("w") as fo:
    for qn, q in Q.items():
        for dn, (y0, y1) in DEC.items():
            n, got, rank = 2, 0, 60
            while True:
                b = page(q, y0, y1, n); hs = b["hits"]
                if not hs: break
                for h in hs:
                    rank += 1; f = h.get("fields", {})
                    s = [re.sub(r"\s+", " ", t).replace("{{{", "[").replace("}}}", "]") for t in h.get("highlight", {}).get("text", [])]
                    fo.write(json.dumps(dict(query=qn, decade=dn, rank=rank, identifier=f.get("identifier"), year=f.get("year"), title=f.get("title"), snippets=s), ensure_ascii=False) + "\n")
                got += len(hs); n += 1; time.sleep(0.5)
                if rank >= (b.get("total") or 0): break
            print(f"{qn} {dn}: 61〜{rank} 位、{got} 件（総数 {b.get('total')}）")
