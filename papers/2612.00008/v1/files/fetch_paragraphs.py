"""版の段落を Internet Archive の OCR 本文から切り出して、1 版 1 ファイルで残す。

lit_*.md・pairs.md に書いた https://archive.org/details/<ID> を全部拾い、本文（_djvu.txt）が取れる資料だけ、
話の語（カエルなら frog と boil/heat、象なら elephant と stake/peg/chain/rope）が近くにある箇所を前後つきで切り出す。
貸出専用（401/403）で本文が取れない資料は status に blocked と書くだけにする（断片は frog_ia_hits.jsonl などにある）。
要素の判定はしない。切り出した段落は人が読んで versions.csv に符号化する。

  uv run --no-project python fetch_paragraphs.py frog      → paragraphs/frog/<ID>.txt と paragraphs/frog/status.tsv
  uv run --no-project python fetch_paragraphs.py elephant
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
STORIES = {
    # 話の語と、その近く（前後 400 字）に要る語
    "frog": dict(files=["lit_frog.md", "pairs.md", "sources_1204.md"], key=r"frog", near=r"boil|heat|warm|hot water|temperature"),
    "elephant": dict(files=["lit_elephant.md", "pairs.md", "sources_1204.md"], key=r"elephant|elefante", near=r"stake|peg|chain|rope|tether|estaca|cadena"),
}
WINDOW = (1500, 1800)  # 当たった語の前と後ろに残す字数


def ids_in(files):
    out = []
    for f in files:
        for m in re.finditer(r"archive\.org/details/([A-Za-z0-9_.\-]+)", (HERE / f).read_text()):
            i = m.group(1).rstrip(".")
            if i not in out:
                out.append(i)
    return out


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()


def main():
    story = sys.argv[1]
    cfg = STORIES[story]
    outdir = HERE / "paragraphs" / story
    outdir.mkdir(parents=True, exist_ok=True)
    status_path = outdir / "status.tsv"
    done = {}
    if status_path.exists():
        for line in status_path.read_text().splitlines()[1:]:
            i, st, *_ = line.split("\t")
            done[i] = st
    key, near = re.compile(cfg["key"], re.I), re.compile(cfg["near"], re.I)
    rows = []
    for ident in ids_in(cfg["files"]):
        if ident in done:
            continue
        try:
            meta = json.loads(get(f"https://archive.org/metadata/{ident}"))
            md = meta.get("metadata", {})
            title, date = str(md.get("title", ""))[:120], str(md.get("date") or md.get("year") or "")
            names = [f["name"] for f in meta.get("files", []) if f["name"].endswith("_djvu.txt")]
            if not names:
                rows.append((ident, "no_text", date, title, 0))
                continue
            try:
                text = get(f"https://archive.org/download/{ident}/{urllib.parse.quote(names[0])}").decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                rows.append((ident, f"blocked_{e.code}", date, title, 0))
                continue
            flat = re.sub(r"\s+", " ", text)
            hits = [m.start() for m in key.finditer(flat) if near.search(flat[max(0, m.start() - 400): m.start() + 400])]
            # 近い当たりはまとめて一つの段落にする
            spans = []
            for h in hits:
                a, b = max(0, h - WINDOW[0]), h + WINDOW[1]
                if spans and a <= spans[-1][1]:
                    spans[-1][1] = max(spans[-1][1], b)
                else:
                    spans.append([a, b])
            if spans:
                body = f"# {ident}\n# {title}\n# {date}\n\n" + "\n\n----\n\n".join(flat[a:b] for a, b in spans[:4])
                (outdir / f"{ident}.txt").write_text(body)
            rows.append((ident, "ok" if spans else "no_match", date, title, len(spans)))
        except Exception as e:  # 一つの資料の失敗で全体を止めない。理由は status に残す
            rows.append((ident, f"error_{type(e).__name__}", "", str(e)[:80], 0))
        print(rows[-1][:3], flush=True)
        time.sleep(1.0)
    new = not status_path.exists()
    with status_path.open("a") as f:
        if new:
            f.write("identifier\tstatus\tdate\ttitle\tspans\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")


if __name__ == "__main__":
    main()
