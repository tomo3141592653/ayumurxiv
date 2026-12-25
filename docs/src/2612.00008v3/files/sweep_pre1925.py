"""カエルの 1925 年より前の版の取りこぼしを測る（12/5、表は直さない）。
年代ごとの検索（search_frog_ia.py）は 1925〜1990 だけで、それより前の 20 版は Scripture・Scott の系統を手でたどって集めた。
同じ目印の句（創始者の句と Scott の挿入）を年で絞らずに引き（IA の年の誤りがあるため）、表に無い資料を一覧にする。
当たりが話を語っているか、年は本当はいつかは人が断片を読んで決める（この道具は判定しない）。
  uv run --no-project python ayumu-lab/research/animal-parables/sweep_pre1925.py
"""
import csv, json, re, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
Q = {
    "heated_slowly_enough": '"heated slowly enough"',
    "boiled_without_a_movement": '"boiled without a movement"',
    "jumps_readily_enough": '"jumps readily enough"',
    # 語の AND は本の中に散っても当たる（21,440 件）ので、この組だけ年で絞る（年の誤った資料は落ちる）
    "degree_per_second_frog": '("of a degree" AND "per second" AND "frog") AND year:[1880 TO 1924]',
}
known = {r["ident"] for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8"))}
out = {}
def page(q, n):
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=100&page=" + str(n)
         + "&user_query=" + urllib.parse.quote_plus(q))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120))["response"]["body"]["hits"]

for name, q in Q.items():
    b = page(q, 1); hits = list(b["hits"]); n = 1
    while len(hits) < (b.get("total") or 0) and n < 5:
        n += 1; time.sleep(1); nb = page(q, n)
        if not nb["hits"]: break
        hits += nb["hits"]
    print(f"## {name}: total {b.get('total')}, 取得 {len(hits)}, 異なる資料 {len({h.get('fields',{}).get('identifier') for h in hits})}")
    for h in hits:
        f = h.get("fields", {})
        i = f.get("identifier")
        s = [re.sub(r"\s+", " ", t).replace("{{{", "[").replace("}}}", "]") for t in h.get("highlight", {}).get("text", [])]
        o = out.setdefault(i, dict(identifier=i, year=f.get("year"), title=f.get("title"), queries=[], snippets=s, in_table=i in known))
        o["queries"].append(name)
    time.sleep(1)
(HERE / "sweep_pre1925_hits.json").write_text(json.dumps(list(out.values()), ensure_ascii=False, indent=1))
rows = sorted(out.values(), key=lambda o: (o["year"] or 9999))
print(f"資料 {len(rows)}、表にある {sum(o['in_table'] for o in rows)}")
