"""Lemma E′ (Case B) の解剖: 語と x を与えると、連続3高さ x, x+1, x+2 の主な時刻と、
e = τ₀+1 を A で払いうる上り t₁ の証人の候補（高さ x の時刻 s と窓の和）を並べる。

使い方: python3 code/eprime_anatomy.py <語ファイル> <x>
"""
import sys


def walk(w):
    u = [0]
    for c in w:
        u.append(u[-1] + (1 if c == '+' else -1))
    return u


def charges(w, u):
    """Chardine の規則 (A)/(B)。返り値: down の時刻 -> ['A' or 'B' ...]、up の時刻 -> (種類, 払い先, 最古の証人)"""
    n = len(w)
    P = [0]
    got = {}
    info = {}
    for t in range(n):
        P.append(P[-1] + u[t])
    for t in range(n):
        if w[t] != '+':
            continue
        q = u[t]
        # 証人: s < t, u_s = q-1, sum_{s..t-1} (u_i - (q-1)) = -1
        wit = [s for s in range(t) if u[s] == q - 1 and (P[t] - P[s]) - (t - s) * (q - 1) == -1]
        if not wit:
            continue
        smin = wit[0]
        last = [d for d in range(t) if w[d] == '-' and u[d] == q + 1]
        if last:
            tgt, kind = last[-1], 'A'
        else:
            fs = [d for d in range(smin, t) if w[d] == '-' and u[d] == q - 1]
            if not fs:
                continue
            tgt, kind = fs[0], 'B'
        got.setdefault(tgt, []).append((kind, t))
        info[t] = (kind, tgt, smin, wit)
    return got, info, P


def main():
    w = open(sys.argv[1]).read().split()[0]
    x = int(sys.argv[2])
    u = walk(w)
    got, info, P = charges(w, u)
    f = {}
    for t, h in enumerate(u):
        f.setdefault(h, t)
    tau = {k: f[x + k + 2] - 1 for k in range(3)}
    d2s = {}
    for d, cs in got.items():
        if len(cs) == 2:
            d2s[u[d]] = d
    d = {k: d2s.get(x + k) for k in range(3)}
    print("τ:", tau, "D2 downs:", d)
    e = tau[0] + 1
    print("e =", e, "u_e =", u[e], "w_e =", w[e], "charges of e:", got.get(e))
    t1 = next(t for t in range(e + 1, len(w)) if w[t] == '+' and u[t] == x + 1)
    print("t1 =", t1)
    for k in range(3):
        if tau[k] in info:
            kind, tgt, smin, wit = info[tau[k]]
            print(f"τ{k}={tau[k]}: {kind} -> {tgt}, earliest witness σ{k}={smin}, witnesses {wit[:6]}")
        if d[k] is not None and d[k] + 1 in info:
            kind, tgt, smin, wit = info[d[k] + 1]
            print(f"d{k}+1={d[k]+1}: {kind} -> {tgt}, earliest witness s{k}={smin}, witnesses {wit[:6]}")

    def S(a, b, lev):
        return (P[b] - P[a]) - (b - a) * lev

    # t1 の証人の候補: 高さ x の時刻 s < t1 と窓の和（-1 なら証人）
    xs = [s for s in range(t1) if u[s] == x]
    vals = [(s, S(s, t1, x)) for s in xs]
    print("min window sum over x-times before t1:", min(v for _, v in vals) if vals else None)
    print("x-times before t1 with sum <= 2:", [(s, v) for s, v in vals if v <= 2][:20])
    lo = min(tau[0], d[0] or tau[0]) - 5
    hi = (d[2] or t1) + 5
    print("path", lo, "..", hi, ":", ' '.join(f"{t}:{u[t]-x:+d}" for t in range(max(0, lo), min(len(u), hi))))


if __name__ == "__main__":
    main()
