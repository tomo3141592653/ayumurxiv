"""公開の全文検索2つから、決まった本の断片を控える（本の中だけの検索 inside.php は 403 だったので使わない）。
  python snippets.py ia <identifier> "語句" …     Internet Archive の全文検索（identifier で絞る）
  python snippets.py gb <isbn か 題の一部> "語句" …  Google Books API の textSnippet
結果は snippets.jsonl に足す。"""
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
OUT = Path(__file__).resolve().parent / "snippets.jsonl"
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=60))
kind, tgt, *qs = sys.argv[1:]
def one(q):
    try:
        if kind == "ia":
            d = get("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=10&page=1&user_query=" + urllib.parse.quote_plus(f"identifier:{tgt} AND {q}"))
            return q, [dict(id=h["fields"].get("identifier"), text=re.sub(r"\s+", " ", x)) for h in d["response"]["body"]["hits"].get("hits", []) for x in h.get("highlight", {}).get("text", [])]
        d = get("https://www.googleapis.com/books/v1/volumes?maxResults=10&q=" + urllib.parse.quote_plus(f"{q} {tgt}"))
        return q, [dict(id=i["id"], title=i["volumeInfo"].get("title"), year=i["volumeInfo"].get("publishedDate"), text=i.get("searchInfo", {}).get("textSnippet", "")) for i in d.get("items", [])]
    except Exception as e: return q, repr(e)
with ThreadPoolExecutor(3) as ex: res = list(ex.map(one, qs))
with OUT.open("a", encoding="utf-8") as f:
    for q, r in res:
        print(f"## {kind} {tgt} | {q}: {r if isinstance(r, str) else len(r)}")
        if isinstance(r, str): continue
        for x in r:
            f.write(json.dumps(dict(source=kind, target=tgt, q=q, got=time.strftime("%Y-%m-%d"), **x), ensure_ascii=False) + "\n"); print("  ", json.dumps(x, ensure_ascii=False))
