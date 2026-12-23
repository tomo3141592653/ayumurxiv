"""Labelled count of the classes of full_enum: size of the orbit of T under signed permutations and T -> -T.
Prints "H2 k number" as brute.cpp does. usage: python orbit_counts.py classes.txt"""
import sys, itertools
import numpy as np
from collections import Counter
from classify import read
cnt = Counter()
for k, h2, T in read(sys.argv[1]):
    T = np.array(T, dtype=np.int8); n = len(T); orb = set()
    sg = np.array(list(itertools.product((1, -1), repeat=n - 1)), dtype=np.int8)
    sg = np.hstack([np.ones((len(sg), 1), dtype=np.int8), sg]); S = sg[:, :, None] * sg[:, None, :]
    for p in itertools.permutations(range(n)):
        for X in S * T[np.ix_(p, p)]:
            orb.add(X.tobytes()); orb.add((-X).tobytes())
    cnt[h2, k] += len(orb)
for (h, k), c in sorted(cnt.items(), key=lambda t: (t[0][1], t[0][0])): print(h, k, c)
