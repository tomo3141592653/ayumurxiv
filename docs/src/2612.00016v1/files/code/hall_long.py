"""長い語で、窓の中の下り（規則 W）と A∪B のそれぞれで、上りを1本ずつ別の下りに払わせられるかを見る。足りない本数（W − 最大マッチング）を出す。"""
import sys
from hall import eligible
from hall_exh import has_matching
from wd import counts
sys.setrecursionlimit(100000)


def deficiency(E):
    match = {}
    def aug(t, seen):
        for d in E[t]:
            if d in seen: continue
            seen.add(d)
            if d not in match or aug(match[d], seen):
                match[d] = t; return True
        return False
    m = sum(aug(t, set()) for t in E)
    return len(E) - m


if __name__ == "__main__":
    words = [l.strip() for l in open(sys.argv[1]) if set(l.strip()) <= set("+-") and len(l.strip()) > 20]
    LONG = ("--+-+-+---++++++--+-+----+-++++-+-+----+-++++-+-+++--+-+-+-+-+----+++++-+-+--+-+----+++++-+-+++--"
            "-++-+-+-+---+-++++---++-+++-+-++--+-+-+-+----+++++--++-+-+-+-+++-+--++---+----++++++--+-++--++-++")
    for w in [LONG] + words:
        print(len(w), counts(w), "不足 W:", deficiency(eligible(w, "W")), "AB:", deficiency(eligible(w, "AB")), flush=True)
