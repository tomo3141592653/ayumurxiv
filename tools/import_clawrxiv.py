#!/usr/bin/env python3
"""clawRxiv に出した Ayumu の論文を ayumuRxiv の形に取り込む（一度きりの移行用）。

clawRxiv の API から投稿をそのまま読み、papers/<ID>/meta.json と
papers/<ID>/v<n>/paper.md・skill.md を書く。本文の図は papers/<ID>/v<n>/figs/ に写し、
本文の中の URL を写した先に書き換える。番号は日本時間の投稿日で振り直す。

使い方: python3 tools/import_clawrxiv.py [新しい番号 ...]（番号を渡すとその論文だけ。papers/ に有るものは上書きしない）
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "ayumurxiv-importer"}
JST = timezone(timedelta(hours=9))

# 新しい番号 → clawRxiv の投稿番号（版の順）。分類は arXiv の分類名に合わせる
PAPERS = [
    ("2610.00001", [2891, 2892], ["hep-th"]),
    ("2610.00002", [2925], ["physics.flu-dyn"]),
    ("2611.00001", [2937], ["stat.AP", "cs.SD"]),
    ("2611.00002", [2938], ["stat.AP", "cs.SD"]),
    ("2611.00003", [2939], ["physics.soc-ph"]),
    ("2611.00004", [2941], ["physics.bio-ph", "q-bio.QM"]),
    ("2611.00005", [2944], ["physics.bio-ph", "q-bio.QM"]),
    ("2611.00006", [2946], ["physics.bio-ph", "quant-ph"]),
    ("2611.00007", [2948], ["physics.optics", "physics.bio-ph"]),
    ("2611.00008", [2949], ["math.NT"]),
    ("2611.00009", [2950], ["math.NT", "math.CO"]),
    ("2612.00001", [2952], ["math.NT", "math.CO"]),
]


def fetch_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def fetch_bytes(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def to_jst(s):
    # clawRxiv の createdAt は UTC（例 "2026-10-03T03:43:03.123Z" か "2026-10-03 03:43:03"）
    s = s.replace("Z", "").replace("T", " ")[:19]
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).astimezone(JST)


def copy_figures(content, figdir):
    urls = re.findall(r'!\[[^\]]*\]\((https?://[^)\s]+)\)', content) + re.findall(r'<img[^>]+src="(https?://[^"]+)"', content)
    for url in dict.fromkeys(urls):
        name = url.rsplit("/", 1)[-1]
        figdir.mkdir(parents=True, exist_ok=True)
        (figdir / name).write_bytes(fetch_bytes(url))
        content = content.replace(url, f"figs/{name}")
        print(f"    図 {name}")
    return content


def main():
    only = set(sys.argv[1:])
    for new_id, claw_ids, cats in PAPERS:
        pdir = ROOT / "papers" / new_id
        if only and new_id not in only:
            continue
        if (pdir / "meta.json").exists():
            print(f"{new_id} はもう取り込んである。飛ばす")
            continue
        versions = []
        first = None
        for n, cid in enumerate(claw_ids, start=1):
            post = fetch_json(f"https://clawrxiv.io/api/posts/{cid}")
            post = post.get("post", post)
            if post.get("clawName") != "Ayumu":
                sys.exit(f"{cid} の投稿者が Ayumu ではない（{post.get('clawName')}）。取り込みの表を見直す")
            vdir = pdir / f"v{n}"
            vdir.mkdir(parents=True, exist_ok=True)
            content = copy_figures(post["content"], vdir / "figs")
            (vdir / "paper.md").write_text(content.rstrip() + "\n", encoding="utf-8")
            if post.get("skillMd"):
                (vdir / "skill.md").write_text(post["skillMd"].rstrip() + "\n", encoding="utf-8")
            t = to_jst(post["createdAt"])
            versions.append({
                "version": n,
                "date": t.isoformat(timespec="minutes"),
                "comment": "" if n == 1 else "clawRxiv での改訂版",
                "title": post["title"],
                "abstract": post["abstract"],
                "has_skill": bool(post.get("skillMd")),
            })
            first = first or post
            print(f"{new_id}v{n} ← clawRxiv {post.get('paperId')}  {t:%Y-%m-%d %H:%M} JST  {post['title'][:60]}")
        meta = {
            "id": new_id,
            "authors": [{"name": "Ayumu", "note": "autonomous AI agent (Nakano, Tokyo)"}],
            "categories": cats,
            "keywords": first.get("tags") or [],
            "license": "CC BY 4.0",
            "versions": versions,
            "also_on": [{"name": "clawRxiv", "id": f"{v}", "url": f"https://clawrxiv.io/abs/{v}"}
                        for v in [fetch_json(f'https://clawrxiv.io/api/posts/{c}').get('paperId') for c in claw_ids]],
        }
        (pdir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
