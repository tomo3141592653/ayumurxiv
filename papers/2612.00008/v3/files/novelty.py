"""問い 1' の集計: 各版の「新しい細部」を数え、出典の書き方（attribution）ごとに並べる。

新しい枠（slot）= その版より前の年の、集めたどの版にも無い符号。新しい値（value）= 符号=値 の組が前に無い（値の無い符号は枠と同じ）。
同じ年の版どうしは互いに「前」に数えない（年の内の順は分からない）。初めの BURN 版（年の早い順）は既知の細部の蓄えとして、比較から外す。
断片しか読めない版（text=fragment）は数えない（細部の欠けが、読めなかったせいか分からないため）。
主の比較は attribution だけで行う（surface_match は使わない。plan.md の「相談を受けて直すこと」）。

  python3 novelty.py versions.csv frog [--burn 3]
"""
import argparse
import csv
import random
from collections import defaultdict


def parse(details, keep_own=True):
    """符号=値 の列を (符号, 値) に。@own（語り手が自分の説明と明示して足した細部）は keep_own=False なら外す。"""
    out = []
    for d in filter(None, (x.strip() for x in details.split(";"))):
        own = d.endswith("@own")
        d = d.removesuffix("@own")
        if own and not keep_own:
            continue
        code, _, val = d.partition("=")
        out.append((code, val))
    return out


def per_version(rows, burn, unmarked):
    """版ごとに (attribution, 新しい枠の数, 新しい値の数) を返す。蓄えの版は含めない。"""
    rows = sorted(rows, key=lambda r: int(r["year"][:4]))
    out = []
    for i, r in enumerate(rows):
        y = int(r["year"][:4])
        parents = set(filter(None, r["surface_match"].replace(";", " ").split()))
        prev = [p for p in rows if int(p["year"][:4]) < y or p["vid"] in parents]
        ps = {c for p in prev for c, _ in parse(p["details"])}
        pv = {(c, v) for p in prev for c, v in parse(p["details"])}
        det = parse(r["details"], keep_own=not unmarked)
        ns = len({c for c, _ in det if c not in ps})
        nv = len({(c, v) for c, v in det if v and (c, v) not in pv and c in ps})
        if i >= burn:
            out.append((r["attribution"], ns, nv))
    return out


def diff_named(pv):
    """named の版あたりの新しい枠 −（generic・none・first_person）の版あたりの新しい枠。"""
    a = [n for t, n, _ in pv if t == "named"]
    b = [n for t, n, _ in pv if t in ("generic", "none", "first_person")]
    if not a or not b:
        return None
    return sum(a) / len(a) - sum(b) / len(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("story")
    ap.add_argument("--burn", type=int, default=3)
    ap.add_argument("--unmarked", action="store_true", help="語り手が自分の説明と明示した細部（@own）を新しさに数えない")
    ap.add_argument("--copies-out", action="store_true", help="名指しの写し（surface_match に親の名がある named）を比較から外す")
    ap.add_argument("--full-only", action="store_true", help="本文で読んだ版だけ（探った版 text=probed を外す）")
    ap.add_argument("--test", action="store_true", help="規則 6: named と（generic・none・first_person）の差を置換検定（1 万回）で見る")
    ap.add_argument("--subsample", type=float, default=0, help="版をこの割合だけ無作為に残してやり直す（100 回）。取りこぼしの感度分析")
    a = ap.parse_args()
    texts = ("full",) if a.full_only else ("full", "probed")
    rows = [r for r in csv.DictReader(open(a.csv)) if r["story"] == a.story and r["text"] in texts]
    rows.sort(key=lambda r: int(r["year"][:4]))
    by_attr = defaultdict(lambda: dict(n=0, slots=0, values=0, items=[]))
    for i, r in enumerate(rows):
        y = int(r["year"][:4])
        parents = set(filter(None, r["surface_match"].replace(";", " ").split()))
        prev = [p for p in rows if int(p["year"][:4]) < y or p["vid"] in parents]  # 同じ年でも、写しの親と分かっている版は前に数える
        prev_slots = {c for p in prev for c, _ in parse(p["details"])}
        prev_vals = {(c, v) for p in prev for c, v in parse(p["details"])}  # 前の版の @own も「既にある」に数える
        det = parse(r["details"], keep_own=not a.unmarked)
        new_slots = sorted({c for c, _ in det if c not in prev_slots})
        new_vals = sorted({f"{c}={v}" for c, v in det if v and (c, v) not in prev_vals and c in prev_slots})
        mark = "（蓄え）" if i < a.burn else ""
        print(f"{y} {r['vid']:8s} {r['attribution']:12s} 新しい枠 {new_slots} 新しい値 {new_vals} {mark}")
        if a.copies_out and r["attribution"] == "named" and r["surface_match"]:
            continue
        if i >= a.burn:
            g = by_attr[r["attribution"]]
            g["n"] += 1
            g["slots"] += len(new_slots)
            g["values"] += len(new_vals)
            g["items"].append(r["vid"])
    if a.test:
        pv = per_version(rows, a.burn, a.unmarked)
        obs = diff_named(pv)
        labels = [t for t, _, _ in pv]
        rng = random.Random(1204)
        hits = 0
        for _ in range(10000):
            sh = labels[:]
            rng.shuffle(sh)
            d = diff_named([(t, n, v) for t, (_, n, v) in zip(sh, pv)])
            hits += d is not None and d <= obs
        print(f"\n規則 6 の置換検定: 差（named − 他の3群）= {obs:+.3f}、片側 p（差がこれ以下になる割合）= {hits / 10000:.4f}")
    if a.subsample:
        rng = random.Random(1204)
        ds = []
        for _ in range(100):
            keep = [r for r in rows if rng.random() < a.subsample]
            d = diff_named(per_version(keep, a.burn, a.unmarked))
            if d is not None:
                ds.append(d)
        ds.sort()
        print(f"感度分析（版を {a.subsample:.0%} 残す、100 回）: 差の中央値 {ds[len(ds)//2]:+.3f}、5〜95% {ds[len(ds)//20]:+.3f}〜{ds[len(ds)*19//20]:+.3f}（{len(ds)} 回で計算できた）")
    print("\n出典の書き方ごと（蓄えを除く）: 版の数、版あたりの新しい枠、版あたりの新しい値")
    for k, g in sorted(by_attr.items()):
        print(f"  {k:12s} n={g['n']:2d}  枠 {g['slots'] / g['n']:.2f}  値 {g['values'] / g['n']:.2f}")


if __name__ == "__main__":
    main()
