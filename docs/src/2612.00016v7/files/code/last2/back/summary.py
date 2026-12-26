"""run_all.sh の出力をまとめる。python3 summary.py フォルダ LO REQ FORB K。必要な組（Q ⊂ [LO−1, −1]∖REQ、順 1・2）が全部あり、仮定・目標が指定どおりで、全部「K 以上」、版が1つのときだけ「証明側: 全部そろった」"""
import sys, re, os
from itertools import combinations
d, LO, R, F, K = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5])
H = [h for h in range(LO - 1, 0) if str(h) not in R.split(",")]; ver = set(); bad = []; ok = 0; N = S = 0; big = []; of = [0] * 4
for r in range(len(H) + 1):
    for c in combinations(H, r):
        for o in "12":
            q = ",".join(map(str, c)) or "-"; p = f"{d}/Q{q}_o{o}.txt"; t = open(p).read() if os.path.exists(p) else ""
            if t: ver.add(t.split("\n")[0])
            m = re.search(r"^REQ=(\S+) FORB=(\S+) Q=(\S+) 順(\d) 下限 (\d+)(（到達）| 以上) 節点 (\d+).*式あふれ (\d+) 候補あふれ (\d+) 表あふれ (\d+) 桁あふれ (\d+) (\d+)秒$", t, re.M)
            if not m: bad.append((q, o, "無い" if not t else "途中")); continue
            if (m[1], m[2], m[3], m[4], int(m[5]), m[6]) != (R, F, q, o, K, " 以上"): bad.append((q, o, m[0][:60])); continue
            ok += 1; N += int(m[7]); S += int(m[12]); big.append((int(m[7]), q, o, int(m[12]))); of = [a + int(b) for a, b in zip(of, m.groups()[7:11])]
print("版:", *ver, sep="\n  "); print(f"「{K} 以上」{ok}/{2 * 2 ** len(H)}、節点 {N:,}、時間の和 {S} 秒、式・候補・表・桁のあふれ {of}")
for n, q, o, s in sorted(big, reverse=True)[:3]: print(f"  大きい順: Q={{{q}}} 順{o} 節点 {n:,} {s}秒")
for b in bad[:20]: print("  だめ:", *b)
print("証明側: 全部そろった" if not bad and len(ver) == 1 else "まだそろっていない")
