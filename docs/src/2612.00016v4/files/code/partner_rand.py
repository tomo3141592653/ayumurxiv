"""partner.py の相棒の規則を、長いランダムな語と焼きなましの語で確かめる。  python3 partner_rand.py 数 last|first"""
import random, sys, collections
from partner_lib import check
K, bpick = int(sys.argv[1]), sys.argv[2]
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 7); bad = collections.Counter(); ex = {}
words = [l.split()[-1] for l in open("batch2.txt") if l.strip()] + [l.strip() for l in open("batch1.txt") if l.strip() and set(l.strip()) <= set("+-")]
words += [l.split()[-1] for l in open("ab_fail.txt")] + [l.strip() for l in open("abmin_samples.txt")]
for k in range(K):
    n = random.randint(20, 160); p = random.choice([0.5, 0.6, 0.7, 0.75, 0.8])
    words.append("".join("+" if random.random() < p else "-" for _ in range(n)))
nd = 0
for w in words:
    r = check(w, bpick); nd += r["doubles"]
    for k, v in r.items():
        if k != "doubles" and v: bad[k] += v; ex.setdefault(k, w)
print("語", len(words), "2回払う下り", nd, "破れ", dict(bad), ex)
