"""142件すべてについて、同じ件の中の断片を同じ引き方で引く。20件ずつ OR でまとめて1回にする（サーバーに負担をかけない）。sweep.jsonl に書く。
途中から続けられる。1回の起動は50秒で切り上げる。"""
import csv, json, os, re, time, urllib.parse, urllib.request
from pathlib import Path
T0 = time.time()
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[4])
OUT = Path(__file__).resolve().parent / "sweep.jsonl"
rows = list(csv.DictReader(open(ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files/seconds_candidates.csv", encoding="utf-8")))
ids = {r["identifier"]: n for n, r in enumerate(rows, 1)}
# 検索は 200 を返しても当たりを取りこぼすことがある（20件とも0、など）。"goldfish" は全件にあるはずなので、空は「済み」にしない。
# ほかの語は、必ず当たる本（対照）を各回に混ぜ、対照が返らなかった回は捨てる（control の無い古い空の行も「済み」にしない）
CONTROL = "thinkagain0000giff_g6z4"
rec = [json.loads(l) for l in open(OUT, encoding="utf-8")] if OUT.exists() else []
done = {(r["n"], r["q"]) for r in rec if r["frags"] or (r["q"] != '"goldfish"' and r.get("control"))}
QS = ['"goldfish"', '"goldfish" AND "memory"', '"goldfish" AND "myth"']
f = open(OUT, "a", encoding="utf-8"); left = 0
for q in QS:
    todo = [i for i, n in ids.items() if (n, q) not in done]
    for k in range(0, len(todo), 20):
        b = todo[k:k + 20]
        if time.time() - T0 > 45: left += len(b); continue
        u = "https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=50&page=1&user_query=" + urllib.parse.quote_plus("identifier:(" + " OR ".join(b + [CONTROL]) + f") AND {q}")
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=40))
        except Exception as e: print(q, k, repr(e)); left += len(b); time.sleep(12); continue
        got = {}
        for h in d["response"]["body"]["hits"].get("hits", []):
            got.setdefault(h["fields"].get("identifier"), []).extend(re.sub(r"\s+", " ", x) for x in h.get("highlight", {}).get("text", []))
        if CONTROL not in got: print(q, k, "対照が返らない。捨てる", len(got)); left += len(b); time.sleep(12); continue
        if q == '"goldfish"': left += sum(i not in got for i in b)
        for i in b: f.write(json.dumps(dict(n=ids[i], q=q, identifier=i, got=time.strftime("%Y-%m-%d"), control=True, frags=got.get(i, [])), ensure_ascii=False) + "\n")
        print(q, k, "返った件", len(got), "/", len(b), flush=True); time.sleep(1)
print("残り", left)
