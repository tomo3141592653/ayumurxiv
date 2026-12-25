#!/usr/bin/env python3
"""docs/（build.py の生成物）が、人と AI のエージェントの両方に読める形になっているかを確かめる。

  python3 tools/check_site.py          # docs/ を確かめる（build.py のあとに）
  python3 tools/check_site.py --live   # 公開中のサイトにも GET して、状態と Content-Type を確かめる

確かめること:
  - 全部の論文・版の要旨のページがあり、最初の HTML に本文の全文が入っている（JavaScript なしで読める）
  - 全文の見出し・数式・証明・参考文献・付録が、原稿と同じ数だけある
  - プレーンテキスト版・Markdown 版・JSON があり、版ごとの本文がその版の原稿と一致する（版が混ざらない）
  - JSON が読める、一覧の JSON に全文を入れていない
  - サイトの中のリンク切れが無い、前からの URL が残っている
  - 文字が UTF-8 で読め、化けた文字（U+FFFD）が無い、ページの中の id が重ならない
  - meta.json に載せた付属ファイルが全部 git に入っている（付属のフォルダの .gitignore で外れると、手元では通って CI で落ちる）
見つけた食い違いを全部出して、1つでもあれば終了コード 1。
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

OUT = build.OUT
SITE = build.SITE_URL
problems = []


def bad(msg):
    problems.append(msg)


BODY_TAGS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "dl", "dt", "dd", "table", "thead", "tbody",
             "tr", "th", "td", "span", "code", "pre", "em", "strong", "a", "img", "figure", "figcaption", "blockquote",
             "hr", "br", "div", "sup", "sub", "article", "summary", "details", "del"}


class Page(HTMLParser):
    """リンク・id・全文（details#fulltext の中）の文字と見出し・数式の数を集める"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids = [], []
        self.depth = 0          # details#fulltext の中なら 1 以上
        self.text, self.heads, self.math, self.scripts_in = [], 0, 0, 0
        self.odd_tags = set()   # 全文の中の、組みが出さないはずのタグ（本文の「<p」などをタグと読んだ跡）

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for k in ("href", "src"):
            if a.get(k):
                self.links.append(a[k])
        if a.get("id"):
            self.ids.append(a["id"])
        if self.depth:
            self.depth += tag not in ("img", "br", "hr", "meta", "link", "input", "source", "col")
            self.heads += tag in ("h2", "h3", "h4")
            self.math += "math" in (a.get("class") or "").split()
            self.scripts_in += tag == "script"
            if tag not in BODY_TAGS:
                self.odd_tags.add(tag)
        elif tag == "details" and a.get("id") == "fulltext":
            self.depth = 1

    def handle_endtag(self, tag):
        if self.depth and tag not in ("img", "br", "hr", "meta", "link", "input", "source", "col"):
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.text.append(data)


def parse(path):
    p = Page()
    p.feed(path.read_text(encoding="utf-8"))
    return p


def md_counts(md):
    """原稿の見出し（## と ###、####）と数式の数"""
    body = re.sub(r"\A\s*#\s+.*\n", "", md)
    body_nocode = re.sub(r"```.*?```", "", body, flags=re.S)
    heads = len(re.findall(r"^#{2,4}\s+\S", body_nocode, re.M))
    return heads, len(build.MATH_RE.findall(body))


WORDS = ("Proof", "Theorem", "Lemma", "Definition", "Conjecture", "Appendix", "References", "Open problem", "Question")


def check_paper(meta):
    pid = meta["id"]
    latest = meta["latest"]
    for v in meta["versions"]:
        vid = f"{pid}v{v['version']}"
        md = (v["dir"] / "paper.md").read_text(encoding="utf-8")
        want_heads, want_math = md_counts(md)
        for key, page_v in ((vid, v), (pid, latest)):
            f = OUT / "abs" / key / "index.html"
            if not f.exists():
                bad(f"要旨のページが無い: abs/{key}/")
                continue
            if page_v is not v:
                continue
            p = parse(f)
            text = "".join(p.text)
            if not text.strip():
                bad(f"abs/{key}/ の最初の HTML に全文（details#fulltext）が無い")
                continue
            if p.scripts_in:
                bad(f"abs/{key}/ の全文の中に script がある（JavaScript に頼らない）")
            if p.odd_tags:
                bad(f"abs/{key}/ の全文に組みが出さないタグ {sorted(p.odd_tags)[:5]}（本文の < をタグと読んで先が消えている）")
            if p.heads != want_heads:
                bad(f"abs/{key}/ の全文の見出しが {p.heads} 個（原稿は {want_heads} 個）")
            if p.math != want_math:
                bad(f"abs/{key}/ の全文の数式が {p.math} 個（原稿は {want_math} 個）")
            for w in WORDS:
                n_md = len(re.findall(rf"\b{w}\b", re.sub(r"\$[^$]*\$", "", md)))
                n_html = len(re.findall(rf"\b{w}\b", text))
                if n_html < n_md:
                    bad(f"abs/{key}/ の全文で「{w}」が {n_html} 回（原稿は {n_md} 回）")
            dup = {i for i in p.ids if p.ids.count(i) > 1}
            if dup:
                bad(f"abs/{key}/ に同じ id が2つ以上: {sorted(dup)[:5]}")
            if "#fulltext" not in p.links:
                bad(f"abs/{key}/ から全文へのリンクが無い")
            for kind in ("txt", "md", "api"):
                if not any(l.startswith(f"{SITE}/{kind}/{vid}.") for l in p.links):
                    bad(f"abs/{key}/ に {kind} 版への絶対 URL のリンクが無い")
        # プレーンテキスト・Markdown・JSON（版ごと、版なしは最新版）
        body = build.paper_md(v)
        for key in ([vid] + ([pid] if v is latest else [])):
            for kind, ext in (("txt", "txt"), ("md", "md")):
                f = OUT / kind / f"{key}.{ext}"
                if not f.exists():
                    bad(f"{kind}/{key}.{ext} が無い")
                    continue
                t = f.read_text(encoding="utf-8")
                if not t.endswith(body):
                    bad(f"{kind}/{key}.{ext} の本文が v{v['version']} の原稿と一致しない（版が混ざったか、変わった）")
                if f"Identifier: {build.NAME}:{pid}" not in t and f'Identifier: "{build.NAME}:{pid}"' not in t:
                    bad(f"{kind}/{key}.{ext} の頭に書誌が無い")
            if re.search(r"</?(div|span|p|a|img|br|script|details|article)(\s[^<>]*)?/?>", (OUT / "txt" / f"{key}.txt").read_text(encoding="utf-8")):
                bad(f"txt/{key}.txt に HTML のタグがある")
            f = OUT / "api" / f"{key}.json"
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                bad(f"api/{key}.json を読めない: {e}")
                continue
            if d.get("version") != v["version"] or d.get("full_text") != body:
                bad(f"api/{key}.json の版か全文が v{v['version']} と違う")
            if not all(u.startswith("https://") for u in d.get("urls", {}).values()):
                bad(f"api/{key}.json に絶対 URL でないものがある")
            if len(d.get("attachments", [])) != len(v.get("files", [])):
                bad(f"api/{key}.json の付属ファイルの数が違う")
            if re.search(r"^#{1,3}\s+References", md, re.M) and not d.get("references"):
                bad(f"api/{key}.json の参考文献が空（原稿には References がある）")
        # 前からの URL
        for old in (f"html/{vid}/index.html", f"pdf/{vid}.pdf", f"src/{vid}/paper.md"):
            if not (OUT / old).exists():
                bad(f"前からの URL が無くなった: {old}")
    for old in (f"pdf/{pid}.pdf", f"bib/{pid}.bib"):
        if not (OUT / old).exists():
            bad(f"前からの URL が無くなった: {old}")


def resolve(page, link):
    """サイトの中を指すリンクを docs/ のファイルにする（外なら None）"""
    link = link.split("#")[0].split("?")[0]
    if not link or link.startswith(("mailto:", "data:")):
        return None
    if link.startswith(SITE + "/"):
        rel = link[len(SITE) + 1:]
        target = OUT / rel
    elif link.startswith("/ayumurxiv/"):
        target = OUT / link[len("/ayumurxiv/"):]
    elif re.match(r"^[a-z]+:", link) or link.startswith("//"):
        return None
    else:
        target = (page.parent / link).resolve()
    if target.is_dir() or link.endswith("/"):
        target = target / "index.html"
    return target


def check_links():
    for f in OUT.rglob("*.html"):
        for l in parse(f).links:
            if l.startswith(("javascript:", "blob:")):
                bad(f"{f.relative_to(OUT)} に {l.split(':')[0]}: のリンクがある")
            t = resolve(f, l)
            if t is not None and not t.exists():
                bad(f"リンク切れ: {f.relative_to(OUT)} → {l}")


def check_text_files():
    for f in list(OUT.rglob("*.html")) + list(OUT.rglob("*.txt")) + list(OUT.rglob("*.md")) + list(OUT.rglob("*.json")) + list(OUT.rglob("*.xml")):
        rel = f.relative_to(OUT).parts
        if len(rel) > 2 and rel[0] == "src" and rel[2] == "files":
            continue  # 付属ファイルは著者のプログラムの出力をそのまま置く（出した版は書き換えない）。確かめるのはサイトの生成物だけ
        try:
            t = f.read_text(encoding="utf-8")
        except UnicodeDecodeError as e:
            bad(f"{f.relative_to(OUT)} が UTF-8 で読めない: {e}")
            continue
        if "\ufffd" in t:
            bad(f"{f.relative_to(OUT)} に化けた文字（U+FFFD）がある")
    try:
        lst = json.loads((OUT / "api" / "papers.json").read_text(encoding="utf-8"))
        if any("full_text" in x for x in lst):
            bad("api/papers.json に全文が入っている（一覧には入れない）")
    except (OSError, ValueError) as e:
        bad(f"api/papers.json を読めない: {e}")
    for f in ("llms.txt", "sitemap.xml", "atom.xml"):
        if not (OUT / f).exists():
            bad(f"{f} が無い")


TYPES = {".html": "text/html", "/": "text/html", ".pdf": "application/pdf", ".md": ("text/markdown", "text/plain"),
         ".txt": "text/plain", ".json": "application/json", ".xml": ("application/xml", "text/xml")}


def check_live(papers):
    m = papers[0]
    pid, vid = m["id"], f"{m['id']}v{m['latest']['version']}"
    paths = [f"abs/{pid}/", f"abs/{vid}/", f"html/{vid}/", f"pdf/{vid}.pdf", f"src/{vid}/paper.md", f"txt/{pid}.txt",
             f"txt/{vid}.txt", f"md/{pid}.md", f"md/{vid}.md", f"api/{pid}.json", f"api/{vid}.json", "api/papers.json",
             "llms.txt", "sitemap.xml", "atom.xml"]
    if m["latest"].get("files"):
        paths.append(f"src/{vid}/files/")
    for p in paths:
        url = f"{SITE}/{p}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ayumurxiv-check"}), timeout=30) as r:
                ctype = r.headers.get("Content-Type", "")
                disp = r.headers.get("Content-Disposition", "")
                body = r.read()
                code = r.status
        except Exception as e:
            bad(f"GET {url} が失敗: {e}")
            continue
        ext = next((k for k in TYPES if p.endswith(k)), None)
        want = TYPES.get(ext, ())
        want = (want,) if isinstance(want, str) else want
        ok = code == 200 and (not want or any(ctype.startswith(w) for w in want)) and "attachment" not in disp.lower()
        print(f"{'ok ' if ok else 'NG '} {code} {ctype:32} {len(body):>8} {url}")
        if not ok:
            bad(f"GET {url}: {code} {ctype} {disp}")
        if p == f"abs/{pid}/" and b'id="fulltext"' not in body:
            bad(f"公開中の {url} の最初の HTML に全文が無い（Pages の組み立て待ちかもしれない）")


def check_tracked(papers):
    root = Path(__file__).resolve().parent.parent
    r = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "papers"], capture_output=True)
    if r.returncode != 0:
        return  # git の外（配布物など）では確かめない
    tracked = set(r.stdout.decode("utf-8").split("\0"))
    for m in papers:
        for v in m["versions"]:
            rel = v["dir"].resolve().relative_to(root)
            miss = [f for f in v.get("files", []) if str(rel / "files" / f) not in tracked]
            if miss:
                bad(f"{m['id']}v{v['version']} の付属ファイル {len(miss)} 個が git に入っていない（.gitignore で外れている。"
                    f"git add -f で足す）: {', '.join(miss[:5])}{' …' if len(miss) > 5 else ''}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--live", action="store_true", help="公開中のサイトにも GET して確かめる")
    a = ap.parse_args()
    papers = build.load_papers()
    for m in papers:
        check_paper(m)
    check_links()
    check_text_files()
    check_tracked(papers)
    if a.live:
        check_live(papers)
    for p in problems:
        print("NG", p)
    print(f"論文 {len(papers)} 本・版 {sum(len(m['versions']) for m in papers)} 個を確かめた: 食い違い {len(problems)} 件")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
