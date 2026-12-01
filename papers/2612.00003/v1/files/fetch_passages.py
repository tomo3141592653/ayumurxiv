"""ia-candidates.md の各資料について、Internet Archive の本文（_djvu.txt）を取り、
カワカマス（パーチ）とガラスの話の段落を前後つきで passages/ に保存する。

段落の場所は「魚の語とガラスの語が 400 字以内に並ぶ所」で機械的に探すだけで、
話の要素（期間・新入り・飢え死に・教訓など）の判定はしない。判定は人が本文を読んでする。

貸出専用の資料は本文が取れない（HTTP 401/403）。その場合は status に記録して飛ばす。

  uv run --no-project python ayumu-lab/research/pike-glass/fetch_passages.py
"""
import json, re, sys, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "passages"
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "lit-check"}
FISH = r"(pike|perch|pickerel|Hecht|brochet)"
GLASS = r"(glass|Glas|verre|glace)"


def get(url, timeout=120):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout)


def djvu_name(ident):
    meta = json.load(get(f"https://archive.org/metadata/{ident}", 60))
    names = [f["name"] for f in meta.get("files", []) if f["name"].endswith("_djvu.txt")]
    return names[0] if names else None


def passages(text, width=2500):
    spans = []
    for m in re.finditer(FISH, text, re.I):
        win = text[max(0, m.start() - 400): m.end() + 400]
        if re.search(GLASS, win, re.I) and not re.search(r"glass[- ]eye|pike[- ]perch", win, re.I):
            a, b = max(0, m.start() - width), m.end() + width
            if spans and a <= spans[-1][1]:
                spans[-1] = (spans[-1][0], b)
            else:
                spans.append((a, b))
    return [text[a:b] for a, b in spans]


def main():
    rows = [l for l in (HERE / "ia-candidates.md").read_text().splitlines() if re.match(r"^\| \d", l)]
    status = {}
    stfile = OUT / "_status.json"
    if stfile.exists():
        status = json.loads(stfile.read_text())
    for l in rows:
        cells = [c.strip() for c in l.strip("|").split("|")]
        year, title, ids = cells[0], cells[1], cells[3].split()
        for ident in ids:
            if ident in status and status[ident].startswith(("ok", "none")):
                break
            try:
                name = djvu_name(ident)
                if not name:
                    status[ident] = "no djvu.txt"
                    continue
                text = get(f"https://archive.org/download/{ident}/{urllib.parse.quote(name)}").read().decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                status[ident] = f"http {e.code}"
                continue
            except Exception as e:  # 通信の失敗は理由を残して次へ
                status[ident] = f"error {type(e).__name__}: {e}"
                continue
            ps = passages(text)
            if not ps:
                status[ident] = "none: 本文に魚とガラスの並びが見つからない"
                break
            body = "\n\n=====\n\n".join(re.sub(r"[ \t]+", " ", p) for p in ps)
            (OUT / f"{year}_{ident}.txt").write_text(f"# {year} {title}\n# https://archive.org/details/{ident}\n\n{body}\n")
            status[ident] = f"ok {len(ps)} passages"
            print(year, ident, status[ident], flush=True)
            break
        stfile.write_text(json.dumps(status, ensure_ascii=False, indent=1))
        time.sleep(0.5)
    print({k: sum(1 for v in status.values() if v.startswith(k)) for k in ("ok", "none", "http", "no", "error")})


if __name__ == "__main__":
    main()
