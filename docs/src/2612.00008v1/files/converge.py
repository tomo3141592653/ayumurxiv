"""問い 1'' の二つ目の集計: 系統の元の版に無い値が、互いに写していない言い直しの版で何度も出るか（引き寄せの候補）。

元の版（founders）は話ごとに引数で渡す。写し＝surface_match が空でない版、言い直し＝空の版。
値つきの枠（code=value）について、元の版のどれにも無い値を拾い、
  言い直しで使った版の数・写しで使った版の数・最初の年と版
を出す。言い直しの版どうしが surface_match でつながっていないので、言い直しで 3 版以上なら
「別々の語り手が同じ値に寄った」候補として印を付ける（★）。断片の版（text=fragment）も入れる（plan.md 規則 9）。

  python3 converge.py versions.csv frog F1895
  python3 converge.py versions.csv monkey M1994Ham M1999Gar
  python3 converge.py versions.csv monkey M1994Ham M1999Gar --cluster   # clusters.json で同じ意味の値をまとめてから数える（規則 11）

言い直しの数は、全文・探りの版（確か）と断片の版（写しの見落としがありうる）に分けて出す。
割合は「その値を書いた言い直しの版 / その枠に値を書いた言い直しの版」。
"""
import csv
import json
import sys
from pathlib import Path
from collections import defaultdict


CLUSTER = {}


def pairs(details):
    for d in filter(None, details.split(";")):
        code, _, val = d.removesuffix("@own").partition("=")
        if val:
            yield code, CLUSTER.get(code, {}).get(val, val)


def main():
    args = [a for a in sys.argv[1:] if a != "--cluster"]
    path, story, founders = args[0], args[1], set(args[2:])
    if "--cluster" in sys.argv:
        CLUSTER.update(json.loads((Path(__file__).parent / "clusters.json").read_text())[story])
    rows = [r for r in csv.DictReader(open(path)) if r["story"] == story]
    rows.sort(key=lambda r: int(r["year"][:4]))
    known = {p for r in rows if r["vid"] in founders for p in pairs(r["details"])}
    use = defaultdict(lambda: {"retell": [], "copy": []})
    for r in rows:
        if r["vid"] in founders:
            continue
        kind = "copy" if r["surface_match"] else "retell"
        for p in pairs(r["details"]):
            use[p][kind].append((int(r["year"][:4]), r["vid"], r["text"]))
    fill = defaultdict(lambda: [0, 0])  # 枠ごとの言い直し・写しで値を書いた版の数
    for (code, _), u in use.items():
        fill[code][0] += len(u["retell"])
        fill[code][1] += len(u["copy"])
    print(f"元の版: {', '.join(sorted(founders))}  元の値: {'; '.join(f'{c}={v}' for c, v in sorted(known))}")
    print(f"{'枠=値':40s} 言い直し(全文/断片) 写し  割合(分子/分母)  最初")
    for (code, val), u in sorted(use.items(), key=lambda kv: (kv[0][0], -len(kv[1]["retell"]))):
        if (code, val) in known:
            continue
        n_r, n_c = len(u["retell"]), len(u["copy"])
        n_full = sum(t != "fragment" for _, _, t in u["retell"])
        first = min(u["retell"] + u["copy"])
        share = n_r / fill[code][0] if fill[code][0] else 0
        star = "★" if n_r >= 3 else " "
        print(f"{star}{code + '=' + val:39s} {n_r:3d}({n_full}/{n_r - n_full}) {n_c:4d}  {share:5.2f}({n_r}/{fill[code][0]})  {first[0]} {first[1]}")


if __name__ == "__main__":
    main()
