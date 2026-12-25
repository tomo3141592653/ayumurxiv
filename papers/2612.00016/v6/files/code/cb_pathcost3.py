"""cb_pathcost2 に x+2 の Type I の B（τ₂ = x+3 → x+4 の最初の上り）を足す:
σ₂（高さ x+2、直前の x+2 の下りより後、d₂ 以前）から τ₂ までの Σ (u − (x+2)) = −1。
R ごとに帯の下り（x−5..x+1）の最小本数。最早性は外す（緩和）。高さ x−6..x+5。"""
import sys
MAXL = int(sys.argv[1]) if len(sys.argv) > 1 else 22
def table(order):
    best = {}
    # (高さ, Rb, Qb, 下り, R₂, τ₁済, σ₂候補の和の集合(凍結前/後), 凍結済み)
    fr = {(1, 1, -1, 0, None, False, frozenset(), False)}
    for _ in range(MAXL):
        nx = set()
        for (h, Rb, Qb, dn, R2, t1, S, fz) in fr:
            # 今の時刻が x+2 で d₂ より前なら σ₂ 候補（和 0 から）
            S_now = S | {0} if (h == 2 and not fz) else S
            for dh in (1, -1):
                h2 = h + dh
                if h2 < -6 or h2 > 5: continue
                nt1, done2 = t1, False
                if dh == 1 and h == 2 and not t1:
                    if Qb != -1: continue
                    if order == 2 and R2 is None: continue
                    nt1 = True
                elif dh == 1 and h2 >= 3 and not t1: continue
                if dh == 1 and h == 3 and h2 == 4:        # τ₂（x+3 → x+4 の最初の上り）
                    if R2 is None or -1 not in S_now: continue
                    done2 = True
                elif h2 >= 4: continue
                opts = [R2]
                if dh == -1 and h == 2 and R2 is None and (order == 2 or t1):
                    opts.append(Rb + 2)
                ndn = dn + (1 if dh == -1 and -5 <= h <= 1 else 0)
                for r2 in opts:
                    if done2:
                        if nt1 and r2 is not None and (r2 not in best or ndn < best[r2]): best[r2] = ndn
                        continue
                    nfz = fz or (r2 is not None)
                    # x+2 の下りで d₂ にしないものは σ₂ 候補を消す（窓の最初の x+2 の下りが d₂ でなくなる）
                    S2 = S_now
                    if dh == -1 and h == 2 and r2 is None: S2 = frozenset()
                    S2 = frozenset(v + (h - 2) for v in S2)
                    nRb = Rb + h if r2 is None else Rb
                    nQb = Qb + (h - 1) if not nt1 else Qb
                    nx.add((h2, nRb, nQb, ndn, r2, nt1, S2, nfz))
        fr = {s for s in nx if s[3] <= 8 and -60 <= s[1] <= 80 and -40 <= s[2] <= 40}
    return best
if __name__ == '__main__':
    for order in (1, 2):
        b = table(order)
        print('順序', order, ' R → 単位の最小:', {R: b[R] for R in sorted(b) if -12 <= R <= 40})
