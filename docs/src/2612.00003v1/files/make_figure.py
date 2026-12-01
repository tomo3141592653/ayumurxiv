"""系統図（論文の図1）を features.csv と edges.csv から描く。

横軸は年、縦は枝。枝は、下の ROOTS のどれを祖先に持つかで決める（最初に見つかった親をたどる）。
丸の色は飢え死にの有無、縁の太さは教訓の有無、線の種類は伝え方（逐語＝実線、要約＝点線）。
要素の値は人が本文を読んで付けたもので、ここでは「yes で始まるか」を見るだけ。

  .venv/bin/python ayumu-lab/research/pike-glass/make_figure.py
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
# 枝の根と表示名（上から順に並べる）
ROOTS = [
    ("mobius1873", "Möbius 1873"),
    ("muller1873", "Müller's translation"),
    ("maxwell1903", "Maxwell's summary"),
    ("romanes1878", "Romanes"),
    ("mach1896", "Mach"),
    ("bateson1890", "Bateson → Triplett"),
    ("korzybski1933", "General semantics"),
    ("muller1943", "Muller's parable"),
    ("eysenck1961", "Eysenck: conscience"),
]
LABEL = {
    "mobius1873": "Möbius", "muller1873": "Müller", "opencourt1889": "Open Court", "carus1891": "Carus",
    "hoover1904": "Hoover", "maxwell1903": "Maxwell", "romanes1878": "Romanes", "mach1896": "Mach",
    "bateson1890": "Bateson", "triplett1901": "Triplett", "mettler1924": "NY Aquarium",
    "korzybski1933": "Korzybski", "lee1952": "Lee (TV)", "lee1968": "Lee & Lee", "haney1967": "Haney",
    "hb1969": "Hersey & Blanchard", "postman1976": "Postman", "dtic1988": "DTIC", "darwin1874": "Darwin", "muller1943": "H. J. Muller", "eysenck1961": "Eysenck", "eysenck1965": "Eysenck (Pelican)",
}
BELOW = {"postman1976", "hb1969", "lee1968"}  # 隣の名前と重なるので下に書く
VERBATIM = {"translation", "quote", "copy"}
# 親の辺を持たない資料（引用元を書いていない）を置く枝。根でもここでもない資料があれば止める
# 読んだ版でなく初版の年に置く資料（Lee & Lee は1968年版を読んだが、Haney 1967 が引いたのは1957年の初版）
YEAR = {"lee1968": 1957}
PLACE = {"lee1968": "korzybski1933", "softrev1971": "korzybski1933", "postman1976": "korzybski1933"}


def yes(v):
    return v.strip().lower().startswith("yes")


def main():
    feats = {r["id"]: r for r in csv.DictReader(open(HERE / "features.csv", encoding="utf-8"))}
    edges = list(csv.DictReader(open(HERE / "edges.csv", encoding="utf-8")))
    parents = {}
    for e in edges:
        parents.setdefault(e["child"], []).append(e["parent"])
    nodes = sorted({e["child"] for e in edges} | {e["parent"] for e in edges})
    missing = [n for n in nodes if n not in feats]
    if missing:
        raise SystemExit(f"features.csv に無い資料が edges.csv にある: {missing}")

    def year(n):
        return YEAR.get(n) or int(feats[n]["year"].rstrip("?"))

    root_ids = [r for r, _ in ROOTS]

    def lane(n, seen=()):
        if n in root_ids:
            return root_ids.index(n)
        if n in PLACE:
            return root_ids.index(PLACE[n])
        if n not in parents:
            raise SystemExit(f"{n} は親の辺も PLACE の指定も無いので、どの枝に置くか決められない")
        if n in seen:
            raise SystemExit(f"{n} で辺が輪になっている")
        # 根に近い枝を優先する（Möbius 直下より、名のある枝に寄せる）
        ls = [lane(p, seen + (n,)) for p in parents[n]]
        return max(ls)

    lanes = {n: lane(n) for n in nodes}
    # 同じ枝の中で年の近い資料が重ならないよう、縦に少しずらす
    pos, ks = {}, {}
    for li in range(len(ROOTS)):
        members = sorted([n for n in nodes if lanes[n] == li], key=year)
        last = {}
        for n in members:
            k = 0
            while any(abs(year(n) - y) < 4 for y in last.get(k, [])):
                k += 1
            last.setdefault(k, []).append(year(n))
            ks[n] = (li, k)
    # 枝ごとに、ずらした段の数だけ高さを取る
    top, base = 0.0, {}
    for li in range(len(ROOTS)):
        base[li] = top
        depth = max([k for (l, k) in ks.values() if l == li], default=0)
        top -= 0.75 + depth * 0.28
    for n, (li, k) in ks.items():
        pos[n] = (year(n), base[li] - k * 0.28)

    fig, ax = plt.subplots(figsize=(12, 7))
    ink, muted, red = "#1f2933", "#9aa5b1", "#c2410c"
    for e in edges:
        (x1, y1), (x2, y2) = pos[e["parent"]], pos[e["child"]]
        verb = e["mode"] in VERBATIM
        ax.plot([x1, x2], [y1, y2], color=ink if verb else muted, lw=1.6 if verb else 1.0,
                ls="-" if verb else (0, (2, 2)), zorder=1)
    for n in nodes:
        x, y = pos[n]
        f = feats[n]
        starv, moral = yes(f["starvation"]), yes(f["human_lesson"])
        ax.scatter([x], [y], s=46, color=red if starv else "#ffffff", edgecolors=ink,
                   linewidths=2.2 if moral else 0.8, zorder=3)
        if n in LABEL:
            off = (5, -11) if n in BELOW else (5, 5)
            ax.annotate(LABEL[n], (x, y), xytext=off, textcoords="offset points", fontsize=8, color=ink)
    ax.set_yticks([base[i] for i in range(len(ROOTS))])
    ax.set_yticklabels([name for _, name in ROOTS], fontsize=9, color=ink)
    ax.set_xlim(1865, 2032)
    ax.set_xlabel("year", color=ink)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#e4e7eb", lw=0.6)
    from matplotlib.lines import Line2D
    handles = [
        Line2D([], [], color=ink, lw=1.6, label="translated, quoted or copied"),
        Line2D([], [], color=muted, lw=1.0, ls=(0, (2, 2)), label="summarised"),
        Line2D([], [], marker="o", ls="", markerfacecolor=red, markeredgecolor=ink, label="pike starves"),
        Line2D([], [], marker="o", ls="", markerfacecolor="#fff", markeredgecolor=ink, markeredgewidth=2.2,
               label="moral for humans"),
    ]
    ax.legend(handles=handles, loc="lower left", fontsize=8, frameon=False)
    fig.tight_layout()
    (HERE / "paper").mkdir(exist_ok=True)
    for ext in ("svg", "png"):
        fig.savefig(HERE / "paper" / f"fig1_lineage.{ext}", dpi=150)
    print("書いた:", HERE / "paper" / "fig1_lineage.svg", f"（資料 {len(nodes)} 件、辺 {len(edges)} 本）")


if __name__ == "__main__":
    main()
