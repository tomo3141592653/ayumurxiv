"""貸出専用で本文が取れない資料について、Internet Archive の全文検索を資料一冊に絞り、
語ごとに強調の断片を集めて fragments/ に保存する。

本文の代わりにはならない（断片は検索語の前後数十語だけ）。要素の判定は人が断片を読んでする。
断片で読み取れない要素は表で「不明」にする。

  uv run --no-project python ayumu-lab/research/pike-glass/fetch_fragments.py [--min-year 1950]
"""
import argparse, json, re, time, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "fragments"
UA = {"User-Agent": "lit-check"}
# 全文検索は語の完全一致なので、活用形は別に入れる（12/1 に Rettig 1974 の "starved" を "starve" で取りこぼした）
TERMS = ["minnows", "partition", "starve", "starved", "starvation", "died", "death", "new", "experiment", "scientist",
         "Mobius", "Darwin", "Lee", "Korzybski", "months", "times", "frustration", "syndrome", "conscience", "hungry"]


def search(ident, term):
    q = f'identifier:{ident} AND "{term}" AND (pike OR perch OR barracuda)'
    u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=5&user_query="
         + urllib.parse.quote_plus(q))
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
    out = []
    for h in d["response"]["body"]["hits"]["hits"]:
        out += h.get("highlight", {}).get("text", [])
    return [re.sub(r"\s+", " ", x).replace("{{{", "[").replace("}}}", "]") for x in out]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-year", type=int, default=1950)
    ap.add_argument("--ids", nargs="*")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    if a.ids:
        targets = [(i, "?", "") for i in a.ids]
    else:
        rows = json.load(open(HERE / "ia-fts-filtered.json"))
        targets = []
        for r in rows:
            try:
                y = int(str(r["year"])[:4])
            except (TypeError, ValueError):
                y = 9999
            if y >= a.min_year and y != 9999:
                targets.append((r["identifier"], y, r.get("title") or ""))
    done = {p.stem.split("_", 1)[1] for p in OUT.glob("*.txt")}
    for ident, y, title in targets:
        if ident in done:
            continue
        frags = []
        for t in TERMS:
            try:
                for f in search(ident, t):
                    if f not in frags:
                        frags.append(f)
            except Exception as e:  # 通信の失敗は理由を書いて残す
                frags.append(f"[検索失敗 {t}: {type(e).__name__}: {e}]")
            time.sleep(0.3)
        (OUT / f"{y}_{ident}.txt").write_text(f"# {y} {title}\n# https://archive.org/details/{ident}\n\n" + "\n…\n".join(frags) + "\n")
        print(y, ident, len(frags), flush=True)


if __name__ == "__main__":
    main()
