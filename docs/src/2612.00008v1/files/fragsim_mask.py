"""codex 12/5 の指摘（写しの判定の手がかりと、保たれたと数える値が重なる循環）の確かめ。
値の語（数字・数詞・温度の語・単位）を両方の本文から消してから 8 語一致を取り直し、写しの組がまだ見つかるかを見る。
  uv run --no-project python ayumu-lab/research/animal-parables/fragsim_mask.py
"""
import csv, importlib.util, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fs", HERE / "fragsim.py"); fs = importlib.util.module_from_spec(spec); spec.loader.exec_module(fs)
VALUE = set("""warm hot boiling boil boiled cold cool tepid lukewarm heated heat heating slowly slow gradually gradual quickly sudden suddenly
degree degrees fahrenheit centigrade celsius per second seconds minute minutes hour hours half one two three four five six seven eight nine ten
hundred thousand thousandth thousandths dead death died alive killed""".split())
def masked(ws):
    return [w for w in ws if w not in VALUE and not re.fullmatch(r"\d+", w)]
rows = {r["vid"]: r for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8"))}
files = {f.stem: f for f in fs.P.glob("*.txt")}
W = {s: fs.words(f) for s, f in files.items()}
n = hit_raw = hit_mask = 0
for vid, parents in fs.PAIRS.items():
    ci = rows[vid]["ident"]
    raw = fs.ngrams(W[ci]) & set().union(*(fs.ngrams(W[p]) for p in parents))
    mk = fs.ngrams(masked(W[ci])) & set().union(*(fs.ngrams(masked(W[p])) for p in parents))
    n += 1; hit_raw += bool(raw); hit_mask += bool(mk)
    ex = " ".join(sorted(mk)[0]) if mk else "-"
    print(f"{vid}\t素の一致 {len(raw)}\t値の語を消した一致 {len(mk)}\t例: {ex}")
print(f"\n写しの組 {n}: 素の 8 語一致で検出 {hit_raw}、値の語を消しても検出 {hit_mask}")
