"""二人目に渡す一覧を作る。順番を混ぜ、番号を付け直し、Internet Archive の書誌の著者を全件に添える。
goldfish_input.tsv（二人目に見せる）と goldfish_key.csv（新しい番号→元の番号。見せない）を書く。"""
import csv, json, os, random, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[4])
D = ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files"
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(D / "seconds_candidates.csv", encoding="utf-8")))
def meta(i):
    u = "https://archive.org/metadata/" + urllib.parse.quote(i) + "/metadata"
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=40)).get("result", {})
        except Exception as e: err = e; time.sleep(3 * (k + 1))
    raise RuntimeError(f"書誌が取れない {i}: {err}")
s = lambda v: "; ".join(v) if isinstance(v, list) else str(v or "")
with ThreadPoolExecutor(3) as ex: M = list(ex.map(meta, [r["identifier"] for r in rows]))
order = list(range(len(rows))); random.Random(20261225).shuffle(order)
clean = lambda t: " ".join(t.split())
with open(HERE / "goldfish_input.tsv", "w", encoding="utf-8") as f, open(HERE / "goldfish_key.csv", "w", encoding="utf-8") as g:
    f.write("id\tyear\tidentifier\ttitle\tcreator\tfragment\n"); g.write("id,n\n")
    for k, i in enumerate(order, 1):
        r = rows[i]
        f.write("\t".join([f"G{k:03d}", r["year"], r["identifier"], clean(r["title"]), clean(s(M[i].get("creator"))), clean(r["fragment"])]) + "\n")
        g.write(f"G{k:03d},{i+1}\n")
print("件", len(rows), "著者あり", sum(bool(s(m.get("creator"))) for m in M), "書誌が空", sum(not m for m in M))
