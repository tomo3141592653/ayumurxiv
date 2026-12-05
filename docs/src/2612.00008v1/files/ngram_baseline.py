"""言い直しで多い値は、話が出る前の英語でよく使われる言い回しか（問い 1'' の言語の基準線）。

候補の値は自分で選ばず、その枠で版に実際に出た値（元の版と言い直しの全部）にする。
各値を決まった型（下の FRAMES）に入れて Google Books Ngram（英語、平滑化なし）の頻度を取り、
話の最古の版より前の期間で平均する。言い直しの版の数（converge.py の --cluster 前の語の形）と並べて出す。

  python3 ngram_baseline.py > ngram_1204.txt
"""
import json
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "lit-check"}

# 仲間の反応（pull him down / attack him）は句動詞の目的語の位置が値ごとに違い、一つの型に入れられないので外した。
# 枠ごと: 期間、型（{} に値）、値 → 言い直しの版の数（converge_*_1204.txt の語の形のまま、元の版の値は 0 でなく「元」と書く）
TESTS = {
    "猿 M_apparatus（1970〜1993）": dict(
        years=(1970, 1993),
        frames=["climb the {}", "climb a {}", "climbed the {}", "climbed a {}", "up the {}"],
        values={"ladder": 8, "pole": "元H", "stairs": "元E", "steps": 3, "staircase": 1}),
    "カエル F_cold_start（1870〜1911）": dict(
        years=(1870, 1911),
        frames=["in {} water", "into {} water"],
        values={"cold": 7, "cool": 1, "tepid": 1, "lukewarm": 0, "warm": "元"}),
    "カエル F_boil_jump（1870〜1950）": dict(
        years=(1870, 1950),
        frames=["into {} water", "in {} water"],
        values={"hot": 3, "boiling": 0, "scalding": 0}),
}


def freq(phrases, y0, y1):
    q = ",".join(phrases)
    u = ("https://books.google.com/ngrams/json?content=" + urllib.parse.quote(q)
         + f"&year_start={y0}&year_end={y1}&corpus=en&smoothing=0&case_insensitive=true")
    d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
    out = {}
    for s in d:
        # 大文字小文字をまとめた行（type が CASE_INSENSITIVE の親）だけを使う
        if s.get("type") in ("CASE_INSENSITIVE", "NGRAM") and not s.get("parent"):
            key = s["ngram"].removesuffix(" (All)")
            out[key] = sum(s["timeseries"]) / len(s["timeseries"])
    return out


def main():
    for name, t in TESTS.items():
        y0, y1 = t["years"]
        rows = []
        for v, n in t["values"].items():
            ph = [f.format(v) for f in t["frames"]]
            f = freq(ph, y0, y1)
            rows.append((sum(f.get(p, 0.0) for p in ph), v, n))
            time.sleep(1.0)
        rows.sort(reverse=True)
        top = rows[0][0] or 1
        print(f"## {name}  型: {' / '.join(t['frames'])}")
        print(f"{'値':12s} {'頻度(百万語あたり)':>16s} {'最多との比':>8s}  言い直しの版")
        for s, v, n in rows:
            print(f"{v:12s} {s * 1e6:16.4f} {s / top:8.3f}  {n}")
        print()


if __name__ == "__main__":
    main()
