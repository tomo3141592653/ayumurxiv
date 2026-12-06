"""ダチョウが頭（首）を茂み／砂に隠す話の版を Internet Archive の全文検索で、1500〜1799 年を二十〜五十年ごとに集める。
句の検索で近さを効かせる（語の AND は本一冊のどこかに散る）。茂み・砂・どちらでもない（隠す）の句を並べ、どの組で見つけたかを残す。
  uv run --no-project python ayumu-lab/research/ostrich-sand/search_ostrich_ia.py
結果は ostrich_ia_hits.jsonl（1 行 1 件）。判定はしない（断片か本文を人が読む）。
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "ostrich_ia_hits.jsonl"
UA = {"User-Agent": "lit-check"}
QUERIES = {
    "bush_head": '"ostrich" AND "head in a bush"',
    "bush_hide": '"ostrich" AND "hides his head"',
    "bush_hideth": '"ostrich" AND "hideth her head"',
    "bush_neck": '"ostrich" AND "neck in a bush"',
    "bush_shrub": '"ostrich" AND "head into a bush"',
    "sand_head": '"ostrich" AND "head in the sand"',
    "sands_head": '"ostrich" AND "head in the sands"',
    "sand_hides": '"ostrich" AND "head into the sand"',
    "sand_buries": '"ostrich" AND "buries his head"',
    "latin_frutice": '"struthiocamelus" AND "frutice"',
    "latin_struthio": '"struthio" AND "occultaverint"',
}
PERIODS = [(1500, 1599), (1600, 1649), (1650, 1699), (1700, 1739), (1740, 1779), (1780, 1799)]

def search(q, y0, y1, n=40):
    full = f"({q}) AND year:[{y0} TO {y1}]"
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page="
         + str(n) + "&user_query=" + urllib.parse.quote_plus(full))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
    b = d["response"]["body"]["hits"]
    out = []
    for h in b["hits"]:
        f = h.get("fields", {})
        snips = [re.sub(r"\s+", " ", t).replace("{{{", "[").replace("}}}", "]") for t in h.get("highlight", {}).get("text", [])]
        out.append(dict(identifier=f.get("identifier"), year=f.get("year"), title=f.get("title"), snippets=snips))
    return b.get("total"), out

if __name__ == "__main__":
    n = 0
    with open(OUT, "w", encoding="utf-8") as fo:
        for name, q in QUERIES.items():
            for y0, y1 in PERIODS:
                try:
                    total, hits = search(q, y0, y1)
                except Exception as e:
                    print(name, y0, "失敗", str(e)[:80]); time.sleep(3); continue
                print(f"{name} {y0}-{y1} total={total} 取得={len(hits)}", flush=True)
                for h in hits:
                    h.update(query=name, period=f"{y0}-{y1}", total=total)
                    fo.write(json.dumps(h, ensure_ascii=False) + "\n"); n += 1
                time.sleep(1.2)
    print("合計", n, "件 →", OUT)
