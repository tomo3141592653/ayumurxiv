"""境目の件の前後を語句で追う。1件ずつ、502 なら待ってやり直す。結果は snippets.jsonl に足す。"""
import json, re, time, urllib.parse, urllib.request, csv, os
from pathlib import Path
H = Path(__file__).resolve().parent; ROOT = Path(os.environ.get("AYUMU_ROOT") or H.parents[3])
rows = list(csv.DictReader(open(ROOT / "ayumu-lab/repos/ayumurxiv/papers/2612.00004/v2/files/seconds_candidates.csv", encoding="utf-8")))
Q = {63: ['"the truth is no joke"', '"up to three months, and"', '"research on goldfish"'], 31: ['"excellent memories"', '"incredibly short memory spans"', '"other goldfish, but his"'],
     140: ['"trying to train"', '"goldfish per tank"', '"memory span of a goldfish"', '"read that"'], 132: ['"3 months" AND "goldfish"', '"Q5"'], 82: ['"three-second memory"', '"goldfish" AND "remember"'],
     105: ['"6 Months"', '"goldfish memory"'], 20: ['"the myth that the piscine"', '"piscine attention span"'], 51: ['"untrue"', '"Instead of three seconds"'], 131: ['"to be untrue"', '"one study by the"']}
todo = [(n, q) for n, qs in Q.items() for q in qs]
f = open(H / "snippets.jsonl", "a", encoding="utf-8")
for _ in range(12):
    left = []
    for n, q in todo:
        i = rows[n - 1]["identifier"]
        u = "https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=5&page=1&user_query=" + urllib.parse.quote_plus(f"identifier:{i} AND {q}")
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=50))
        except Exception: left.append((n, q)); time.sleep(6); continue
        hs = d["response"]["body"]["hits"].get("hits", []); t = [re.sub(r"\s+", " ", x) for h in hs for x in h.get("highlight", {}).get("text", [])]
        f.write(json.dumps(dict(source="ia", n=n, target=i, q=q, got=time.strftime("%Y-%m-%d"), texts=t), ensure_ascii=False) + "\n"); f.flush()
        print(f"#{n} {q}:", *t, sep="\n   ", flush=True); time.sleep(3)
    todo = left
    if not todo: break
    time.sleep(30)
print("引けなかった:", todo)
