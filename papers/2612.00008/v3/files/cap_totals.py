"""年代ごとの検索で取得の上限（カエル・象 40、猿 60）に達した組×年代の、本当の当たりの総数を測る（12/5）。
総数だけを見る（中身は取らない）。組の検索式は search_*_ia.py の QUERIES、猿は道具が残っていないので hits の組名から復元した式。
  uv run --no-project python ayumu-lab/research/animal-parables/cap_totals.py
"""
import json, collections, importlib.util, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py"); m = importlib.util.module_from_spec(spec)
    src = (HERE / f"{name}.py").read_text(encoding="utf-8").split("\ndef main")[0]
    exec(compile(src, name, "exec"), m.__dict__); return m.QUERIES
Q = {"frog": load("search_frog_ia"), "elephant": load("search_elephant_ia"),
     "monkey": {"five_monkeys": '"five monkeys"', "ice_cold_water": '"ice cold water"', "new_monkey": '"new monkey"'}}
CAP = {"frog": 40, "elephant": 40, "monkey": 60}
def total(q, y0, y1):
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=1&user_query="
         + urllib.parse.quote_plus(f"({q}) AND year:[{y0} TO {y1}]"))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))["response"]["body"]["hits"].get("total")
for st in ("frog", "monkey", "elephant"):
    H = [json.loads(l) for l in open(HERE / f"{st}_ia_hits.jsonl", encoding="utf-8")]
    c = collections.Counter((h["query"], h.get("decade")) for h in H)
    capped = sorted(k for k, v in c.items() if v >= CAP[st])
    print(f"## {st}: 組×年代 {len(c)}、上限 {CAP[st]} に達した {len(capped)}")
    for qn, dec in capped:
        y0, y1 = dec.split("-")
        if qn not in Q[st]:
            print(f"  {qn} {dec}: 式が分からない"); continue
        t = total(Q[st][qn], y0, y1); time.sleep(0.5)
        print(f"  {qn:24s} {dec}: 総数 {t}（取得 {c[(qn, dec)]}）")
