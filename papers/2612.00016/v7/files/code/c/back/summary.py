"""run_all.sh の出力フォルダをまとめる。使い方: python3 summary.py all14 14 [REQ=0,1,2]
必要な組（128、REQ=-1,0,1 なら 64）がそろい、仮定（REQ・FORB）が指定どおりで、全部が「下限 K 以上」で、版（実行ファイルとソースのハッシュ）が1つだけのときに限り「証明側: 全部そろった」と出す。
環境変数 SPLIT=フォルダ（start_split.sh の出力。コロン区切りで複数）を渡すと、打ち切りの組 (Q, 順) は、そのフォルダの Q…_o…_R…_F….txt が「下限 K 以上」で場合を覆い尽くしていれば済みに数える。
片は、REQ・FORB の高さ（0,1,2 を除く）が −5〜−1 で Q に無いものだけを使い、同じ REQ・FORB の片は1つとして数える。
覆い尽くすとは、REQ・FORB に出てくる高さ（0,1,2 を除く）全部への T_1 か否かの割り当て一つ一つについて、その割り当てに合う（REQ の高さが T_1、FORB の高さが T_1 でない）片が1つ以上あること"""
import sys, re, os, glob, itertools
from itertools import combinations
d, K = sys.argv[1], int(sys.argv[2])
req = sys.argv[3] if len(sys.argv) > 3 else "0,1,2"
H = [h for h in range(-6, 0) if str(h) not in req.split(",")]
REQL = req if "," not in req else ",".join(sorted(req.split(","), key=int))
want = [(",".join(map(str, c)) or "-", o) for r in range(len(H) + 1) for c in combinations(H, r) for o in (1, 2)]
ver, bad, rows, nodes, sec, splitused = set(), [], [], 0, 0, []
def split_cover(q, o):
    """分けた片が場合を覆い尽くし、どれも K 以上なら (節点, 秒, 片の数)。そうでなければ None"""
    parts, n, sc, seen = [], 0, 0, set()
    for p in [p for d in os.environ['SPLIT'].split(":") for p in glob.glob(f"{d}/Q{q}_o{o}_R*_F*.txt")]:
        t = open(p).read(); ver.add(t.split("\n")[0])
        m = re.search(r"^REQ=(\S+) FORB=(\S+) Q=(\S+) 順(\d) 下限 (\d+)(（到達）| 以上) 節点 (\d+).*?(\d+)秒", t, re.M)
        if not m or m[3] != q or int(m[4]) != o or int(m[5]) != K or m[6] != " 以上": continue
        r = set(m[1].split(",")); f = set() if m[2] == "-" else set(m[2].split(","))
        if not set(REQL.split(",")) <= r: continue
        r -= set(REQL.split(","))
        ok = {str(h) for h in range(-5, 0)} - set(q.split(","))  # 分けてよい高さ: LO=−5 以上で Q に無いもの
        if not (r | f) <= ok or r & f: continue
        if (frozenset(r), frozenset(f)) in seen: continue  # 2つのフォルダの同じ片は1つとして数える
        seen.add((frozenset(r), frozenset(f))); parts.append((r, f)); n += int(m[7]); sc += int(m[8])
    U = sorted(set().union(*[a | b for a, b in parts])) if parts else []
    for bits in itertools.product((0, 1), repeat=len(U)):
        on = {h for h, b in zip(U, bits) if b}; off = set(U) - on
        if not any(a <= on and b <= off for a, b in parts): return None
    return (n, sc, len(parts)) if parts else None
for q, o in want:
    p = f"{d}/Q{q}_o{o}.txt"
    t = open(p).read() if os.path.exists(p) else ""
    m = re.search(r"^REQ=(\S+) FORB=(\S+) Q=(\S+) 順(\d) 下限 (\d+)(（到達）| 以上) 節点 (\d+) 記憶 (\d+).*表あふれ (\d+).*?(\d+)秒", t, re.M)
    if t: ver.add(t.split("\n")[0])
    if not m and t and os.environ.get("SPLIT"):
        cov = split_cover(q, o)
        if cov: nodes += cov[0]; sec += cov[1]; rows.append((cov[0], q, o, 0, 0, cov[1])); splitused.append((q, o, cov[2])); continue
    if not m: bad.append((q, o, "未着手" if not t else "途中か打ち切り")); continue
    if m[3] != q or int(m[4]) != o or int(m[5]) != K or m[6] != " 以上" or m[1] != REQL or m[2] != "-": bad.append((q, o, f"{m[5]}{m[6]}"))
    nodes += int(m[7]); sec += int(m[10]); rows.append((int(m[7]), q, o, int(m[8]), int(m[9]), int(m[10])))
print("版:", *ver, sep="\n  ")
print(f"済み {len(rows)}/{len(want)}、節点の和 {nodes:,}、時間の和 {sec/3600:.1f} 時間")
for n, q, o, mem, over, s in sorted(rows, reverse=True)[:8]: print(f"  Q={{{q}}} 順{o} 節点 {n:,} 記憶 {mem:,} 表あふれ {over} {s}秒")
for q, o, k in splitused: print(f"  Q={{{q}}} 順{o} は {k} 片に分けて済み（{os.environ['SPLIT']}/）")
print("残り:", len(bad)); [print("  ", *b) for b in bad if b[2] != "未着手"]
print("証明側: 全部そろった" if not bad and len(ver) == 1 else "まだそろっていない")
