"""(C) Case B: d′（x+1 の Type I の下り）から d₂（x+2 の下り）までの道で、Σ_{[d′, d₂+1)} (u − x) = R を取るものの、
帯（x−5..x+1）の下りの最小本数（d′ 自身は除く。T₁ = d′ 以後なので Fact 1 で全部単位）。
道: d′ = x+1, d′+1 = x, d′+2 = x+1（Type I）、…、d₂ = x+2 で下る（d₂ は x+2 の下りのどれか）。順序 1 は d₂ より前に x+3、順序 2 は x+3 に行かない。
高さは x−6 まで（それより下は x−5..x の下りが 6 本以上で十分）。"""
import functools, sys
MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 22
def table(order):
    best = {}
    # 状態: (高さ, 長さ, 和, 帯の下り数, x+3 に行ったか)。d′+2 から始める（和は 1 + 0 + 1 = 2、ここまで帯の下りは 0）
    frontier = {(1, 2, 0, False)}   # (高さ, 和, 下り, x+3)
    for step in range(MAXL):
        nxt = set()
        for (h, s, dn, top) in frontier:
            # 今の高さ h の時刻は和に入っている。次は上か下
            for dh in (1, -1):
                h2 = h + dh
                if h2 < -6: continue
                if order == 2 and h2 >= 3: continue
                if h2 > 4: continue
                if dh == -1 and h == 2:   # x+2 の下り: d₂ として終われる（和は d₂ の時刻まで、d₂+1 は含めない…[d′, d₂+1) は d₂ を含む）
                    if order == 2 or top:
                        R = s
                        if R not in best or dn < best[R]: best[R] = dn
                ndn = dn + (1 if dh == -1 and -5 <= h <= 1 else 0)
                nxt.add((h2, s + h2, ndn, top or h2 >= 3))
        frontier = {st for st in nxt if st[2] <= 8}
    return best
for order in (1, 2):
    b = table(order)
    print('順序', order, ' R → 帯の下りの最小:', {R: b[R] for R in sorted(b) if -10 <= R <= 40})
