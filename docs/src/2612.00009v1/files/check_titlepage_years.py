"""符号化した各本の djvu テキストの先頭 12,000 バイト（題扉のあたり）から年らしき数字を拾い、IA の year と食い違うものに印をつける。
  python3 check_titlepage_years.py → tmp/titlepage_years.json（識別子ごとに IA の年・見つかった年・判定）
判定: ok = IA の年の ±1 が見つかった / later = 見つかった年がどれも IA の年より 3 年以上後 / none = 年が見つからない / other。
最後の判定は人が読む（図書館の印の年も拾うため）。"""
import json, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
ids = {}
for items in ["coderA_items.json", "coderB_items.json", "coderC_items.json"]:
    for x in json.load(open(items)):
        ids[x["_ident"]] = int(x["_year"])
def roman(s):
    s = re.sub(r"[^MDCLXVI]", "", s.upper()); v = {"M": 1000, "D": 500, "C": 100, "L": 50, "X": 10, "V": 5, "I": 1}; t = 0
    for a, b in zip(s, s[1:] + " "):
        t += -v[a] if b != " " and v.get(b, 0) > v[a] else v[a]
    return t
def get(i):
    try:
        md = json.load(urllib.request.urlopen(f"https://archive.org/metadata/{i}", timeout=90))
        nm = [x["name"] for x in md.get("files", []) if x["name"].endswith("_djvu.txt")]
        if not nm: return i, None, "no txt"
        req = urllib.request.Request(f"https://archive.org/download/{i}/{urllib.parse.quote(nm[0])}", headers={"Range": "bytes=0-12000"})
        t = urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "ignore")
        ys = [int(y) for y in re.findall(r"\b(1[6-9]\d\d)\b", t)]
        ys += [roman(r) for r in re.findall(r"\bM\.?\s?D\.?\s?C\.?\s?C\.?\s?C?\.?\s?[XLVI\.\s]{0,12}", t) if 1600 < roman(r) < 1950]
        return i, ys, (md.get("metadata") or {}).get("publisher")
    except Exception as e:
        return i, None, f"ERR {e}"
with ThreadPoolExecutor(12) as ex:
    res = list(ex.map(get, ids))
out = {}
for i, ys, pub in res:
    y = ids[i]
    if ys is None: v = "err"
    elif any(abs(a - y) <= 1 for a in ys): v = "ok"
    elif not ys: v = "none"
    elif min(ys) >= y + 3: v = "later"
    else: v = "other"
    out[i] = {"ia_year": y, "found": sorted(set(ys or []))[:12], "verdict": v, "publisher": pub}
json.dump(out, open("tmp/titlepage_years.json", "w"), indent=1)
from collections import Counter
print(Counter(v["verdict"] for v in out.values()))
