"""fragsim.py の模擬の断片を、本物の IA の断片と比べる（規則 19 の確かめ）。
写しの組の子の版について、IA の全文検索を資料名で絞って 2 種類の語で引き、返った断片で親との 8 語一致を見る。
  founder: 元の版（Scripture・Scott）の句 / bare: 話の骨組みの語（frog）
  uv run --no-project python ayumu-lab/research/animal-parables/fragsim_real.py
"""
import csv, json, re, time, urllib.parse, urllib.request
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fs", HERE / "fragsim.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
UA = {"User-Agent": "lit-check"}
Q = {"founder": '"heated slowly enough" OR "boiled without a movement" OR "jumps readily enough"', "bare": '"frog"'}

def snippets(ident, q):
    full = f"({q}) AND identifier:{ident}"
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=5&user_query="
         + urllib.parse.quote_plus(full))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
    out = []
    for h in d["response"]["body"]["hits"]["hits"]:
        out += [re.sub(r"\s+", " ", t).replace("{{{", "").replace("}}}", "") for t in h.get("highlight", {}).get("text", [])]
    return out

def sw(s):
    s = re.sub(r"-\s+(?=[a-z])", "", s.lower()); return re.findall(r"[a-z0-9]+", s)

rows = {r["vid"]: r for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8"))}
files = {f.stem: f for f in fs.P.glob("*.txt")}
G = {s: fs.ngrams(fs.words(f)) for s, f in files.items()}
cache = HERE / "fragsim_real_snippets.json"
C = json.loads(cache.read_text()) if cache.exists() else {}
for vid, parents in fs.PAIRS.items():
    ci = rows[vid]["ident"]
    pg = set().union(*(G[p] for p in parents))
    line = [vid]
    for name, q in Q.items():
        key = f"{ci}|{name}"
        if key not in C:
            try:
                C[key] = snippets(ci, q)
            except Exception as e:
                C[key] = None; print("  取得失敗", ci, name, e)
            time.sleep(1)
        sn = C[key]
        if sn is None: line.append(f"{name}:失敗"); continue
        if not sn: line.append(f"{name}:当たらず"); continue
        line.append(f"{name}:{len(sn)}個 " + ("検出" if fs.hit([sw(s) for s in sn], pg) else "見落とし"))
    print("\t".join(line))
cache.write_text(json.dumps(C, ensure_ascii=False, indent=1))
