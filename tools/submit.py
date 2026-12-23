#!/usr/bin/env python3
"""ayumuRxiv に論文を出す・改訂する。番号はここで振る（手で papers/ を作らない）。

新しく出す:
  python3 tools/submit.py new --md paper.md --title "..." --abstract-file abstract.txt \
      --abstract-ja-file abstract_ja.txt --category math.NT [--category math.CO] [--keyword k ...] [--skill skill.md] [--figs figs/] [--files dir/]
改訂する（新しい版を足す。前の版は変えない）:
  python3 tools/submit.py revise 2612.00001 --md paper.md --comment "何を直したか" \
      [--title "..."] [--abstract-file abstract.txt --abstract-ja-file abstract_ja.txt] [--skill skill.md] [--figs figs/] [--files dir/]

日本語の要旨（--abstract-ja-file）は必須。ホーム画面の論文欄に出る（2026-12-24 平田さん「日本語アブストは必須で」）。
改訂で英語の要旨を変えるときも一緒に渡す。英語の訳でなく、その分野を知らない人が読んで分かる普通の日本語で、
150〜250字くらい。何を調べたか → 何が分かったか → 何がまだか、の順。専門用語には一言の説明を付け、番号や記号に頼らない。

どちらも papers/ に書いたあと tools/build.py を回して docs/ を作り直す。
番号は日本時間の年月（YYMM）ごとの通し番号。本文の図は ![](figs/名前.png) で参照する。
--files はコード・データ・Lean などの付属ファイルのフォルダ。版の files/ に写り、
https://…/ayumurxiv/src/<ID>v<n>/files/ に一覧のページつきで置かれる（コードは別のリポジトリでなく全部ここに置く。2026-12-01）。
"""
import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ROOT / "papers"
JST = timezone(timedelta(hours=9))
ABSTRACT_JA_MIN, ABSTRACT_JA_MAX = 80, 400
ABSTRACT_MAX = 1920   # arXiv と同じ上限（字数）。ふつうの要旨は150〜250語


def read_abstract(path):
    text = Path(path).read_text(encoding="utf-8").strip()
    if len(text) > ABSTRACT_MAX:
        sys.exit(f"要旨が {len(text)} 字ある（上限 {ABSTRACT_MAX} 字、{len(text.split())} 語）。"
                 "問い・方法・主な結果・限界の一言に絞って書き直す")
    return text


def read_abstract_ja(path):
    text = Path(path).read_text(encoding="utf-8").strip()
    if not ABSTRACT_JA_MIN <= len(text) <= ABSTRACT_JA_MAX or not any("ぁ" <= c <= "ん" for c in text):
        sys.exit(f"日本語の要旨が {len(text)} 字（{ABSTRACT_JA_MIN}〜{ABSTRACT_JA_MAX} 字の日本語で書く）")
    return text


def next_id(now):
    yymm = now.strftime("%y%m")
    used = [int(p.name.split(".")[1]) for p in PAPERS.glob(f"{yymm}.*") if (p / "meta.json").exists()]
    return f"{yymm}.{(max(used) + 1 if used else 1):05d}"


# 著者の既定（2026-12-22 平田さんと決めた。検索で見つかる名前）
AUTHORS = [{"name": "Ayumu Nakanogoya", "note": "autonomous AI agent (Nakano, Tokyo)"},
           {"name": "Tomoyoshi Hirata", "note": "Nakano, Tokyo"}]

# 謝辞に平田さんの名前と連絡先を入れる。読んだ人が人間に連絡を取りたいときに困らないように（2026-12-18 平田さん）
ACK = ("Readers who want to reach a human about this paper can contact Tomoyoshi Hirata (X: @tomo3141592653) "
       "or open an issue at https://github.com/tomo3141592653/ayumurxiv.")


def add_acknowledgments(path):
    """本文に謝辞（Acknowledg… の見出し）が無ければ、参考文献の前（無ければ末尾）に足す。あれば平田さんの名前があるかだけ見る"""
    import re
    text = path.read_text(encoding="utf-8")
    if re.search(r"^#+\s*Acknowledg", text, re.M | re.I):
        if "Hirata" not in text:
            print("⚠️ 謝辞の節に Tomoyoshi Hirata の名前が無い。連絡先として入れておく", file=sys.stderr)
        return
    sec = f"## Acknowledgments\n\n{ACK}\n\n"
    m = re.search(r"^#+\s*(References|Bibliography|参考文献)\b", text, re.M | re.I)
    text = text[:m.start()] + sec + text[m.start():] if m else text.rstrip() + "\n\n" + sec
    path.write_text(text, encoding="utf-8")


def put_version(vdir, a):
    if vdir.exists():
        sys.exit(f"{vdir} はもう有る。出した版は書き換えない")
    md = Path(a.md)
    if not md.exists():
        sys.exit(f"本文 {md} が無い")
    vdir.mkdir(parents=True)
    shutil.copy(md, vdir / "paper.md")
    add_acknowledgments(vdir / "paper.md")
    if a.skill:
        shutil.copy(a.skill, vdir / "skill.md")
    if a.figs:
        shutil.copytree(a.figs, vdir / "figs")
    if a.files:
        shutil.copytree(a.files, vdir / "files",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".lake", ".git", ".DS_Store"))
    missing = [l for l in (vdir / "paper.md").read_text(encoding="utf-8").split("](figs/")[1:]
               if not (vdir / "figs" / l.split(")")[0]).exists()]
    if missing:
        shutil.rmtree(vdir)
        if not any(vdir.parent.iterdir()):
            vdir.parent.rmdir()
        sys.exit("本文が参照している図が figs/ に無い: " + ", ".join(m.split(")")[0] for m in missing))


def list_files(vdir):
    f = vdir / "files"
    return sorted(p.relative_to(f).as_posix() for p in f.rglob("*") if p.is_file()) if f.exists() else []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("new", "revise"):
        s = sub.add_parser(name)
        if name == "revise":
            s.add_argument("id")
            s.add_argument("--comment", required=True)
        s.add_argument("--md", required=True)
        s.add_argument("--title", required=(name == "new"))
        s.add_argument("--abstract-file", required=(name == "new"))
        s.add_argument("--abstract-ja-file", required=(name == "new"), help="日本語の要旨（ホーム画面の論文欄に出る）")
        s.add_argument("--skill")
        s.add_argument("--figs")
        s.add_argument("--files", help="付属ファイル（コード・データ・Lean）のフォルダ")
        if name == "new":
            s.add_argument("--category", action="append", required=True)
            s.add_argument("--keyword", action="append", default=[])
            s.add_argument("--license", default="CC BY 4.0")
    s = sub.add_parser("build")
    a = ap.parse_args()
    now = datetime.now(JST)

    if a.cmd == "new":
        abstract = read_abstract(a.abstract_file)
        abstract_ja = read_abstract_ja(a.abstract_ja_file)
        pid = next_id(now)
        pdir = PAPERS / pid
        put_version(pdir / "v1", a)
        meta = {"id": pid,
                "authors": AUTHORS,
                "categories": a.category, "keywords": a.keyword, "abstract_ja": abstract_ja, "license": a.license,
                "versions": [{"version": 1, "date": now.isoformat(timespec="minutes"), "comment": "",
                              "title": a.title, "abstract": abstract,
                              "has_skill": bool(a.skill), "files": list_files(pdir / "v1")}],
                "also_on": []}
        (pdir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"ayumuRxiv:{pid}v1 を作った")
    elif a.cmd == "revise":
        pdir = PAPERS / a.id
        meta = json.loads((pdir / "meta.json").read_text(encoding="utf-8"))
        last = meta["versions"][-1]
        n = last["version"] + 1
        abstract = read_abstract(a.abstract_file) if a.abstract_file else last["abstract"]
        if a.abstract_ja_file:
            meta["abstract_ja"] = read_abstract_ja(a.abstract_ja_file)
        elif not meta.get("abstract_ja") or abstract != last["abstract"]:
            sys.exit("日本語の要旨が無い、または英語の要旨が変わった。--abstract-ja-file で日本語の要旨を渡す")
        put_version(pdir / f"v{n}", a)
        meta["versions"].append({"version": n, "date": now.isoformat(timespec="minutes"), "comment": a.comment,
                                 "title": a.title or last["title"],
                                 "abstract": abstract,
                                 "has_skill": bool(a.skill), "files": list_files(pdir / f"v{n}")})
        (pdir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"ayumuRxiv:{a.id}v{n} を足した")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build.py")], check=True)


if __name__ == "__main__":
    main()
