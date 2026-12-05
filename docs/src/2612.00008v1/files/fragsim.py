"""断片で写しを見落とす割合を、全文の版を切り詰めて測る（plan.md 規則 19）。

写しの組（子と親の段落ファイルが両方あるもの）について、
  全文どうしで共通する連続 8 語以上の並びがあるか、
  子を IA の断片の形（frog の出現位置を中心に 18 語の窓を k 個）に切ったときに、親の全文と共通する 8 語以上の並びがあるか、
を比べる。言い直しの全文の版と、それより前の全文の版の組を対照にして誤検出も出す。

  uv run --no-project python ayumu-lab/research/animal-parables/fragsim.py
"""
import csv
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = HERE / "paragraphs" / "frog"
N = 8          # 連続何語で写しとみなすか（規則 8）
WIN = 18       # 断片の語数（frog_ia_hits.jsonl の中央値）
K_DIST = [(1, 321), (2, 33), (3, 5), (4, 7), (5, 296)]  # 1 件あたりの断片の数（frog_ia_hits.jsonl）
DRAWS = 200
SEED = 1204

# 写しの組: 子の版 → 親の段落ファイル（versions.csv の surface_match から。親の名を段落ファイルに当てた）
SCRIPTURE = "thinkfeelingdoin00scririch"
SCOTT = "theoryofadvertis00scotrich"
PAIRS = {
    "F1897P": [SCRIPTURE],
    "F1903S": [SCRIPTURE],
    "F1905": ["suggestiveillust0000pelo"],
    "F1907": [SCRIPTURE],
    "F1908": [SCOTT],
    "F1911": [SCOTT],
    "F1915": [SCOTT],
    "F1921S": [SCOTT],
    "F1929RD": ["sim_todays-health_1929-01_7_1"],
    "F1932K": ["geneticpsycholo00kirkgoog"],
    "F1934": ["cyclopediaofillu00scotrich"],
    "F1936M": ["cyclopediaofillu00scotrich", "sim_sunday-school-times_1934-05-12_76_19"],
    "F1962": ["sim_petroleum-week_1959-10-02_9_14"],
}
SAME_DOC = {"F1935F1", "F1935Rich", "F1949", "F1949McK"}  # 同じ文書の中の引用（規則 19a で除く）


def words(path):
    t = path.read_text(encoding="utf-8", errors="replace").lower()
    t = re.sub(r"-\s*\n\s*", "", t)          # 行末のハイフンをつなぐ
    t = re.sub(r"-\s+(?=[a-z])", "", t)       # OCR の「con- ceals」
    return re.findall(r"[a-z0-9]+", t)


def ngrams(ws, n=N):
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def windows(ws):
    """frog/frogs の出現位置ごとに、そこを中心にした WIN 語の窓（重なる窓は一つにまとめない。IA も重ねて返す）"""
    out = []
    for i, w in enumerate(ws):
        if w in ("frog", "frogs"):
            a = max(0, i - WIN // 2)
            out.append(ws[a:a + WIN])
    return out


def hit(chunks, parent_grams):
    return any(ngrams(c) & parent_grams for c in chunks)


def draw_k(rng):
    tot = sum(c for _, c in K_DIST)
    x = rng.uniform(0, tot)
    for k, c in K_DIST:
        x -= c
        if x <= 0:
            return k
    return K_DIST[-1][0]


def main():
    rows = {r["vid"]: r for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8"))}
    files = {f.stem: f for f in P.glob("*.txt")}
    W = {s: words(f) for s, f in files.items()}
    G = {s: ngrams(w) for s, w in W.items()}
    rng = random.Random(SEED)

    def evaluate(child_ident, parent_idents):
        cw = W[child_ident]
        pg = set().union(*(G[p] for p in parent_idents))
        full = bool(ngrams(cw) & pg)
        wins = windows(cw)
        k1 = hit(wins[:1], pg)
        k5 = hit(wins[:5], pg)
        rand = 0
        for _ in range(DRAWS):
            k = min(draw_k(rng), len(wins))
            pick = rng.sample(wins, k) if wins else []
            rand += hit(pick, pg)
        return full, k1, k5, rand / DRAWS, len(wins)

    print("== 写しの組（子 ← 親）")
    print("子\t全文\tk=1\tk=5\t分布で引いた検出率\tfrog の出現数")
    res = []
    for vid, parents in PAIRS.items():
        ci = rows[vid]["ident"]
        if ci not in W or not all(p in W for p in parents):
            print(vid, "段落ファイルが無い")
            continue
        r = evaluate(ci, parents)
        res.append(r)
        print(f"{vid}\t{int(r[0])}\t{int(r[1])}\t{int(r[2])}\t{r[3]:.2f}\t{r[4]}")
    nf = sum(r[0] for r in res)
    print(f"\n組 {len(res)}、全文で検出 {nf}、k=1 で検出 {sum(r[1] for r in res)}、k=5 で検出 {sum(r[2] for r in res)}、"
          f"分布で引いた検出の期待値 {sum(r[3] for r in res):.2f}")
    det = [r for r in res if r[0]]
    if det:
        m = sum(r[3] for r in det) / len(det)
        print(f"全文で検出できた組だけで: 断片の検出率 {m:.2f} → 見落とし率 {1 - m:.2f}"
              f"（k=1 {1 - sum(r[1] for r in det) / len(det):.2f}、k=5 {1 - sum(r[2] for r in det) / len(det):.2f}）")

    print("\n== 対照（言い直しの全文の版 × それより前の全文の版）")
    full_rows = [r for r in rows.values() if r["story"] == "frog" and r["text"] == "full" and r["ident"] in W]
    fp_full = fp_frag = n = 0
    flagged = []
    for c in full_rows:
        if c["surface_match"] or c["vid"] in SAME_DOC or c["attribution"] == "origin":
            continue
        for p in full_rows:
            if p["ident"] == c["ident"] or int(p["year"]) >= int(c["year"]):
                continue
            n += 1
            pg = G[p["ident"]]
            f = bool(ngrams(W[c["ident"]]) & pg)
            g = hit(windows(W[c["ident"]]), pg)
            fp_full += f
            fp_frag += g
            if f:
                common = ngrams(W[c["ident"]]) & pg
                flagged.append((c["vid"], p["vid"], " ".join(sorted(common)[0])))
    print(f"組 {n}、全文で 8 語の一致 {fp_full}（{fp_full / n:.3f}）、断片（frog の窓すべて）で {fp_frag}（{fp_frag / n:.3f}）")
    for f in flagged:
        print("  一致:", *f)


if __name__ == "__main__":
    main()
