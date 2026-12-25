"""ゆでガエルの話の版を Internet Archive の全文検索で年代ごとに集める（1925〜1990）。

企画の「検索語の偏り」への対策: 言い回しの違う独立な検索語の組をいくつも使い、どの組で見つけたかを列に残す。
細部（数値・Yale）を含む語だけで探すと細部のある版だけが見つかるので、細部を含まない句（boil a frog・frog in cold water など）も入れる。
結果は frog_ia_hits.jsonl（1 行 1 件: 組の名前・資料・年・題・強調の断片）。要素の判定はしない（人が断片か本文を読む）。

  uv run --no-project python ayumu-lab/research/animal-parables/search_frog_ia.py
"""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "frog_ia_hits.jsonl"
UA = {"User-Agent": "lit-check"}
QUERIES = {
    # 全文検索で近さが効くのは句だけ（語の AND は本一冊のどこかに散っていても当たり、料理の本などの雑音になる。12/4 14:50 に確認）
    # 細部を含む句（Scripture・Scott の系統の目印）
    "heated_slowly_enough": '"heated slowly enough"',
    "boiled_without_a_movement": '"boiled without a movement"',
    "boiled_without_movement2": '"be boiled without moving"',
    "degree_per_second_frog": '"of a degree" AND "per second" AND "frog"',
    # 細部を含まない句（言い換え・再話の版）
    "boiled_frog": '"boiled frog"',
    "boiling_frog": '"boiling frog"',
    "boil_a_frog": '"boil a frog"',
    "boiling_a_frog": '"boiling a frog"',
    "frog_in_cold_water": '"frog in cold water"',
    "frog_into_boiling_water": '"frog into boiling water"',
    "frog_in_boiling_water": '"frog in boiling water"',
    "frog_will_jump_out": '"frog will jump out"',
}
DECADES = [(1925, 1934), (1935, 1944), (1945, 1954), (1955, 1964), (1965, 1974), (1975, 1984), (1985, 1990)]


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


def main():
    seen = set()
    if OUT.exists():
        for l in OUT.read_text().splitlines():
            r = json.loads(l)
            seen.add((r["query"], r["identifier"]))
    with OUT.open("a") as fo:
        for name, q in QUERIES.items():
            for y0, y1 in DECADES:
                try:
                    total, hits = search(q, y0, y1)
                except Exception as e:  # 一つの検索の失敗で全体を止めない。失敗は記録して次へ
                    print(f"{name} {y0}-{y1}: 検索に失敗 {e}")
                    continue
                new = 0
                for h in hits:
                    if (name, h["identifier"]) in seen:
                        continue
                    seen.add((name, h["identifier"]))
                    fo.write(json.dumps(dict(query=name, decade=f"{y0}-{y1}", **h), ensure_ascii=False) + "\n")
                    new += 1
                print(f"{name:26s} {y0}-{y1}: 全 {total} 件、新しく {new} 件", flush=True)
                time.sleep(1.0)


if __name__ == "__main__":
    main()
