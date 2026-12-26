"""最も古い未使用の下りを取る貪欲法（greedy.py の oldest）を、長い語とランダムな語で確かめる。"""
import random, sys
from greedy import greedy
from wd import counts
words = [l.strip() for l in open("batch1.txt") if set(l.strip()) <= set("+-") and len(l.strip()) > 20]
words += [l.split()[-1] for l in open("batch2.txt") if l.strip()]
LONG = ("--+-+-+---++++++--+-+----+-++++-+-+----+-++++-+-+++--+-+-+-+-+----+++++-+-+--+-+----+++++-+-+++--"
        "-++-+-+-+---+-++++---++-+++-+-++--+-+-+-+----+++++--++-+-+-+-+++-+--++---+----++++++--+-++--++-++")
bad = [w for w in [LONG] + words if greedy(w, "oldest") is not None]
print("長い語", len(words) + 1, "本で失敗", len(bad))
random.seed(1); nb = 0
for k in range(20000):
    n = random.randint(20, 120); p = random.choice([0.5, 0.6, 0.7, 0.8])
    w = "".join("+" if random.random() < p else "-" for _ in range(n))
    if greedy(w, "oldest") is not None:
        nb += 1
        if nb <= 3: print("失敗", w, counts(w))
print("ランダム 20000 本で失敗", nb)
