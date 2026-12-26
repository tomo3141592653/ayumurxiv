"""寓話3つとカワカマスを二人目に渡す一覧。元の研究に残っている本文（paragraphs・検索の断片・probes）だけを使い、
元の研究の判定（surface_match・attribution・note・edges）は入れない。順を混ぜ番号を付け直す。本文の残っていない版は渡さず数える。"""
import csv, json, os, random, re
from pathlib import Path
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[4])
R = ROOT / "ayumu-lab/research/animal-parables"; P = ROOT / "ayumu-lab/repos/ayumurxiv/papers"; HERE = Path(__file__).resolve().parent
KW = dict(frog=r"\bfrog|rana|frosch|grenouille", monkey=r"monkey|ape|banana|chimp|mono", elephant=r"elephant|elefant|\bstake|estaca|\bpeg|\bchain|cadena|\brope")
rows = []
for f in ["versions.csv", "versions_monkey_ext.csv"]: rows += list(csv.DictReader(open(P / "2612.00008/v1/files" / f, encoding="utf-8")))
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"\{\{\{|\}\}\}|[\[\]]", "", s)).strip()
ext = json.load(open(R / "monkey_ext_snippets.json"))
H = {}
for s in ["frog", "monkey", "elephant"]:
    for fn in [f"{s}_ia_hits.jsonl"] + (["monkey_ext_hits.jsonl"] if s == "monkey" else []):
        for l in open(R / fn, encoding="utf-8"):
            h = json.loads(l); H.setdefault((s, h["identifier"]), []).extend(h.get("snippets", []))
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)
def text(r):
    s, i = r["story"], r["ident"]; out = []
    for p in [R / "paragraphs" / s / f"{i}.txt", R / "paragraphs" / f"{i}.txt"]:
        if p.exists():
            # 先頭から切ると話の一節が抜ける（12-25 に起きた。void/）。話の語が出る所の前後700字を全部残し、重なりはつなぐ
            t = clean(p.read_text(encoding="utf-8", errors="replace")); w = []
            for m in re.finditer(KW[s], t, re.I):
                x, y = max(0, m.start() - 700), min(len(t), m.end() + 700)
                if w and x <= w[-1][1]: w[-1][1] = y
                else: w.append([x, y])
            return " ... ".join(t[x:y] for x, y in w)
    sn = list(H.get((s, i), []))
    if isinstance(ext, dict) and i in ext and s == "monkey": sn += list(strings(ext[i]))
    pf = R / "probes" / f"{i}.json"
    if pf.exists(): sn += [t for t in strings(json.load(open(pf))) if len(t) > 40]
    for t in map(clean, sn):
        if re.search(KW[s], t, re.I) and not any(t in o for o in out): out.append(t)
    return " ... ".join(out)[:4000]
def write(name, items):
    items = [x for x in items]; have = [x for x in items if len(x[3]) > 40]
    random.Random(20261225).shuffle(have)
    pre = dict(frog="F", monkey="M", elephant="E", pike="P")[name]
    with open(HERE / f"{name}_input.tsv", "w", encoding="utf-8") as f, open(HERE / f"{name}_key.csv", "w", encoding="utf-8") as g:
        f.write("id\tyear\ttitle\ttext\n"); g.write("id,vid\n")
        for k, (v, y, t, x) in enumerate(have, 1): f.write(f"{pre}{k:03d}\t{y}\t{clean(t)}\t{x}\n"); g.write(f"{pre}{k:03d},{v}\n")
    L = sorted(len(x[3]) for x in have); print(name, "全", len(items), "本文あり", len(have), "字数の中央", L[len(L)//2], "合計", sum(L), "無い:", [x[0] for x in items if x not in have][:60])
for s in ["frog", "monkey", "elephant"]: write(s, [(r["vid"], r["year"], r["title"], text(r)) for r in rows if r["story"] == s])
F = list(csv.DictReader(open(P / "2612.00003/v1/files/features.csv", encoding="utf-8")))
pas = {p.stem.split("_", 1)[1] if "_" in p.stem else p.stem: p for p in (P / "2612.00003/v1/files/passages").glob("*.txt")}
def ptext(f):
    for k, p in pas.items():
        if k in f["source"] or k.replace("jstor-", "") in f["source"]: return clean("\n".join(l for l in p.read_text(encoding="utf-8", errors="replace").splitlines() if not l.startswith("#")))[:6000]
    return ""
write("pike", [(f["id"], f["year"], f["work"], ptext(f)) for f in F])
