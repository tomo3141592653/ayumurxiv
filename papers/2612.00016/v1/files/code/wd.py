"""±1 の語の W（証人のある上り）と D（下り）を O(N) で数える（Chardine 2612.03291 の定義）。
時刻 s<t が step t を証明する ⇔ u_t = u_s+1 かつ Σ_{s≤i<t}(u_i−u_s) = −1。
P_t = Σ_{i<t} u_i と置くと、条件は P_t − t·h + 1 = P_s − s·h（h = u_s = u_t − 1）。高さ h ごとに P_s − s·h の集合を持つ。"""
from collections import defaultdict


def counts(word):
    S = defaultdict(set)
    u = 0; P = 0; W = 0; D = 0
    for t, c in enumerate(word):
        if c == '+':
            h = u - 1
            if (P - t * h + 1) in S[h]:
                W += 1
        else:
            D += 1
        S[u].add(P - t * u)
        P += u
        u += 1 if c == '+' else -1
    return W, D


def counts_brute(word):
    u = [0]
    for c in word: u.append(u[-1] + (1 if c == '+' else -1))
    W = D = 0
    for t, c in enumerate(word):
        if c == '-': D += 1; continue
        if any(u[t] == u[s] + 1 and sum(u[i] - u[s] for i in range(s, t)) == -1 for s in range(t)): W += 1
    return W, D


if __name__ == "__main__":
    import itertools, random
    for w in ["-+++", "--++++-+++", "++-+-+-+-+-+---++++-+", "+--+++-+-+-+++", "-+++--++++-+++-+++"]:
        print(w, counts(w), counts_brute(w))
    for _ in range(3000):
        n = random.randint(1, 40); w = "".join(random.choice("+-") for _ in range(n))
        assert counts(w) == counts_brute(w), w
    print("brute ok")
