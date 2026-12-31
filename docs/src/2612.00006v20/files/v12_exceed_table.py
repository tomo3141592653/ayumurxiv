"""#542 v12, Lemma X (S(b) - 1 >> (log b)^-1.3): the numerical inequality and the Buchstab values.

Run:  python v12_exceed_table.py

1. Buchstab's omega on [1, 5] from the delay equation (mpmath quadrature), as a cross-check of
   the values the proof cites (omega(3) = (1+log 2)/3, min on [3,4] = 0.5608228 [Fa24],
   max of omega = 0.567143... at u = 2.7632...).
2. The piecewise bounds c_i >= sup over [a_i - eta, d_i + eta] of (e^gamma omega - 1)_+,
   with eta = 0.001, using only: omega = 1/u on [1,2]; omega = (1+log(u-1))/u on [2,3];
   omega <= omega(3) on [3,4]; |omega - e^-gamma| <= W_3 * 4!/(k+1)! on [k,k+1], k >= 3.
3. The over-shave constant K = sum_i c_i (d_i^beta - e^{-beta h} a_i^beta) + tail,
   compared with e^{-beta h} (beta = 1.3, h = 1/100). 40-digit arithmetic; the c_i are mpf values wrapped in mpmath.iv only for the
   final sums; the c_i are evaluated at the endpoints where the bounding function is monotone.
"""
from mpmath import mp, mpf, log, exp, euler, quad, iv, factorial, findroot, diff

mp.dps = 40
EG = exp(euler)


# ---- 1. omega on [1,5] by the delay equation  (u omega(u))' = omega(u-1) ----
def om12(u):
    return 1 / u


def om23(u):
    return (1 + log(u - 1)) / u


def om34(u):
    # u omega(u) = 3 omega(3) + int_3^u omega(v-1) dv, omega(v-1) on [2,3]
    return (3 * om23(mpf(3)) + quad(lambda v: om23(v - 1), [3, u])) / u


def om45(u):
    return (4 * om34(mpf(4)) + quad(lambda v: om34(v - 1), [4, u])) / u


def main():
    beta = mpf("1.3")
    h = mpf(1) / 100
    eta = mpf("0.001")
    print("e^gamma =", EG, " e^-gamma =", 1 / EG)

    # max of omega on [2,3]: (1+log(u-1))/u, derivative zero at u/(u-1) = 1 + log(u-1)
    umax = findroot(lambda u: u / (u - 1) - 1 - log(u - 1), 2.76)
    print("argmax omega on [2,3] =", umax, " max =", om23(umax))
    w3 = om23(mpf(3))
    print("omega(3) = (1+log2)/3 =", w3)

    # min of omega on [3,4] (cross-check of m0 = 0.5608228 from [Fa24])
    us = [3 + mpf(i) / 400 for i in range(401)]
    vals = [om34(u) for u in us]
    i = min(range(len(us)), key=lambda k: vals[k])
    print("min omega on [3,4] grid400 = %s at u = %s" % (vals[i], us[i]))
    print("omega(4) =", om34(mpf(4)), " max on [3,4] grid =", max(vals))
    m0 = mpf("0.5608228")
    print("m0 <= grid min?", m0 <= vals[i])
    us5 = [4 + mpf(i) / 50 for i in range(51)]
    v5 = [om45(u) for u in us5]
    print("omega on [4,5]: min %s max %s" % (min(v5), max(v5)))

    W3 = w3 - m0  # width bound on [3,4]
    print("W3 =", W3, " e^g W3 =", EG * W3)

    # ---- 2. piece bounds for Phi_eta ----
    # positive part of e^g omega - 1 on [a - eta, d + eta]
    pieces = []
    # [1,1.5): omega <= 1 everywhere (omega=0 below 1) -> e^g - 1
    pieces.append((mpf(1), mpf("1.5"), EG - 1))
    # [1.5,2): window [1.499, 2.001]; omega = 1/u decreasing on [1,2]; on [2,2.001] omega <= 0.5672 < 1/1.499
    pieces.append((mpf("1.5"), mpf(2), EG / (mpf("1.5") - eta) - 1))
    # [2,3): window [1.999, 3.001]; omega <= max(1/1.999, max omega on [2,3], omega(3)) = max over [2,3]
    sup23 = max(1 / (2 - eta), om23(umax), w3)
    pieces.append((mpf(2), mpf(3), EG * sup23 - 1))
    # [3,4): window [2.999, 4.001]; omega decreasing on [2.764,3] so <= omega(2.999); on [3,4.001] <= omega(3)
    sup34 = max(om23(3 - eta), w3)
    pieces.append((mpf(3), mpf(4), EG * sup34 - 1))
    for a, d, c in pieces:
        print("piece [%s,%s): c = %s" % (a, d, c))

    # ---- 3. K ----
    def mass(a, d):
        return d ** beta - exp(-beta * h) * a ** beta

    K = sum(c * mass(a, d) for a, d, c in pieces)
    # tail k >= 4: window [k - eta, k+1+eta] subset [k-1, k+2): bound e^g W_{k-1}, W_j <= W3 * 4!/(j+1)!
    tail = mpf(0)
    for k in range(4, 200):
        c = EG * W3 * factorial(4) / factorial(k)  # W_{k-1} <= W3 4!/k!
        tail += c * (mpf(k + 1) ** beta)
    print("tail (k>=4) <=", tail)
    K += tail
    pos = exp(-beta * h)
    print("K =", K, "  e^{-beta h} =", pos, "  margin =", pos - K)

    # codex's version (mass e^{bh} d^b - a^b, same c's rounded up as in the review)
    z = exp(beta * h)
    cod = (mpf("0.782") * (z * mpf("1.5") ** beta - 1) + mpf("0.189") * (z * 2 ** beta - mpf("1.5") ** beta)
           + mpf("0.03") * (z * 3 ** beta - 2 ** beta) + mpf("0.01") * z * 4 ** beta / (1 - mpf("1.25") ** beta / 5))
    print("codex's expression =", cod)

    # finer partition on [1,3): shows headroom (not needed)
    edges = [1 + mpf(i) / 10 for i in range(21)]
    Kf = mpf(0)
    for a, d in zip(edges[:-1], edges[1:]):
        lo = max(a - eta, mpf(1))
        if d + eta <= 2:
            c = EG / lo - 1
        else:
            # mixed or [2,3]: bound omega by max(1/lo if lo<2, sup on [2,3])
            s = om23(umax) if (a - eta < umax < d + eta) else max(om23(max(a - eta, mpf(2))), om23(min(d + eta, mpf(3))))
            if lo < 2:
                s = max(s, 1 / lo)
            c = EG * s - 1
        Kf += max(c, 0) * mass(a, d)
    Kf += pieces[3][2] * mass(mpf(3), mpf(4)) + tail
    print("finer partition K =", Kf)

    # interval re-check of the main K with iv
    iv.dps = 30
    ivEG = iv.exp(iv.mpf(euler))
    tot = iv.mpf(0)
    for a, d, c in pieces:
        tot += iv.mpf(c) * (iv.mpf(d) ** iv.mpf("1.3") - iv.exp(-iv.mpf("1.3") / 100) * iv.mpf(a) ** iv.mpf("1.3"))
    tot += iv.mpf(tail)
    print("interval K =", tot, " < e^-0.013 =", iv.exp(iv.mpf("-0.013")))


if __name__ == "__main__":
    main()
