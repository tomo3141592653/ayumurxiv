"""写しの辺の、親との年の差（Karsdorp & van den Bosch 2016 の正規化した時間差に倣う）。
カエルと猿だけ（象は集計前なので見ない）。親の年は surface_match の呼び名の 4 桁、Scott は 1903。
帰無: 子より前（同年を含む）の同じ話の版から、親を一様に選んだときの正規化時間差の期待値。"""
import csv, re, statistics, sys
rows = list(csv.DictReader(open("versions.csv", encoding="utf-8")))
YEAR = {"Scott": 1903}
SAME_DOC = {"F1935F1", "F1935Rich", "F1949", "F1949McK"}  # 同じ文書の中の引用（規則 19a）
PARENT_YEAR_FIX = {"F1902M": 1902}  # 親は本にまとめる前の Scott の文（pairs.md カエル3）。1902-03 以前
out = []
for story in ("frog", "monkey"):
    vs = [x for x in rows if x["story"] == story]
    first = min(int(x["year"]) for x in vs)
    for x in vs:
        if not x["surface_match"].strip() or x["vid"] in SAME_DOC:
            continue
        y = int(x["year"])
        parents = []
        for part in re.split(r"[;；]", x["surface_match"]):
            name = part.split(":")[0].split("(")[0].strip()
            m = re.search(r"(\d{4})", name)
            py = int(m.group(1)) if m else YEAR.get(name)
            if py is None:
                print("年不明:", x["vid"], name, file=sys.stderr); continue
            parents.append((name, py))
        if not parents:
            continue
        name, py = max(parents, key=lambda t: t[1])  # 親が複数なら最も新しいもの
        py = PARENT_YEAR_FIX.get(x["vid"], py)
        span = y - first
        if span <= 0:
            continue
        earlier = [int(v["year"]) for v in vs if int(v["year"]) <= y and v["vid"] != x["vid"]]
        null = statistics.mean((y - e) / span for e in earlier)
        out.append((story, x["vid"], y, name, py, y - py, (y - py) / span, null))
for story in ("frog", "monkey"):
    o = [t for t in out if t[0] == story]
    print(f"## {story}: 写しの辺 {len(o)}")
    for t in o:
        print(f"  {t[1]:12s} {t[2]}  親 {t[3]:16s} {t[4]}  差 {t[5]:3d}年  正規化 {t[6]:.2f}  （無作為の親なら {t[7]:.2f}）")
    print(f"  年の差の中央値 {statistics.median(t[5] for t in o)}、正規化の中央値 {statistics.median(t[6] for t in o):.2f}、無作為の親の正規化の中央値 {statistics.median(t[7] for t in o):.2f}")
    print(f"  正規化が無作為より小さい辺: {sum(t[6] < t[7] for t in o)} / {len(o)}")
