"""(C) Case B、d′ 以後の道の費用（帯 x−5..x+1 の下りの本数。T₁ = d′ 以後なので全部単位）を、
(1) W₂: R = Σ_{[d′, d₂+1)} (u − x)、(2) d′ の B 窓: τ₁（x+2 → x+3 の最初の上り）について Σ_{[d′, τ₁)} (u − (x+1)) = −1
を満たす道で、R ごとに最小化する。順序 1: τ₁ < d₂、順序 2: d₂ < τ₁。最早性は外す（緩和）。
道は d′ = x+1, x, x+1（Type I）から。高さは x−6..x+4（x 基準 −6..4）。"""
import sys
MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 24
def table(order):
    best = {}
    # (今の高さ, Rb = 今より前の Σ(u−x)（d₂ 前）, Qb = 今より前の Σ(u−(x+1))（τ₁ 前）, 下り本数, R₂, τ₁ 済み)
    fr = {(1, 1, -1, 0, None, False)}
    for _ in range(MAXL):
        nx = set()
        for (h, Rb, Qb, dn, R2, t1) in fr:
            for dh in (1, -1):
                h2 = h + dh
                if h2 < -6 or h2 > 4: continue
                nt1, nR2 = t1, R2
                if dh == 1 and h == 2 and not t1:          # τ₁
                    if Qb != -1: continue
                    if order == 2 and R2 is None: continue
                    nt1 = True
                elif dh == 1 and h2 >= 3 and not t1: continue
                opts = [nR2]
                if dh == -1 and h == 2 and R2 is None and (order == 2 or t1):
                    opts.append(Rb + 2)                    # この下りを d₂ にする
                ndn = dn + (1 if dh == -1 and -5 <= h <= 1 else 0)
                for r2 in opts:
                    if r2 is not None and nt1:
                        if r2 not in best or ndn < best[r2]: best[r2] = ndn
                        continue
                    nRb = Rb + h if r2 is None else Rb
                    nQb = Qb + (h - 1) if not nt1 else Qb
                    nx.add((h2, nRb, nQb, ndn, r2, nt1))
        fr = {s for s in nx if s[3] <= 8 and -60 <= s[1] <= 80 and -40 <= s[2] <= 40}
    return best
if __name__ == '__main__':
    for order in (1, 2):
        b = table(order)
        print('順序', order, ' R → 単位の最小:', {R: b[R] for R in sorted(b) if -12 <= R <= 40})
