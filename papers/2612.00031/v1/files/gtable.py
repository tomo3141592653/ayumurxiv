"""Step function g-hat of Proposition A (proof.md) with certified values.

For a in [0,1] and a radius r = y* - u (0 < u < y* = 1+s) put
    phi(a,r) = min_{|y-y*|=r} log( Re y * |y|^(2a-1) ),      g(a,u) = phi(a,r) - 2 w_s(u).
phi is concave in a (a minimum of functions affine in a).  So on an interval [a0,a1] with one u,
    g(a,u) >= min( g(a0,u), g(a1,u) ).
The table: breakpoints j/M (j = 0..M), for interval i = [i/M,(i+1)/M] a rational u_i (multiple of 1/1000)
and a rational number ghat_i <= min(g(i/M,u_i), g((i+1)/M,u_i)), obtained from the lower end of an interval
evaluation (mpmath.iv, 30 digits) rounded down to a multiple of 1e-9.
The choice of u_i is a floating point search and is irrelevant for rigour.

usage: python gtable.py s eps M out.json       e.g.  python gtable.py 5/2 1/1000 1000 gtable_s2.5.json
"""
import sys, json, math
from fractions import Fraction as Fr
from mpmath import iv
iv.dps = 30

def L(q):
    q = Fr(q); assert q > 0
    return iv.log(iv.mpf(q.numerator) / iv.mpf(q.denominator))
def ivq(q):
    q = Fr(q); return iv.mpf(q.numerator) / iv.mpf(q.denominator)

def phi_iv(a, u, s):
    "interval for phi(a, y*-u); a,u,s rational, 0<=a<=1, 0<u<1+s"
    ys = 1 + s; r = ys - u
    if r <= 2 * a * ys:                       # minimum at x=-1 (the point y=u)
        return 2 * ivq(a) * L(u)
    x0 = -(2 * a * ys**2 + r * r) / ((1 + 2 * a) * ys * r)
    assert -1 < x0 < 0
    re = ys + r * x0; ab2 = ys**2 + r * r + 2 * ys * r * x0
    return L(re) + ivq(a - Fr(1, 2)) * L(ab2)

def w_iv(u, s, eps):
    assert 0 < u < 1 + s
    if u == 1: return iv.mpf(0)
    co = ((Fr(1, 2) + eps) if u > 1 else (Fr(1, 2) - eps)) * s
    return ivq(co) * L(s / (1 + s - u))

def g_iv(a, u, s, eps):
    return phi_iv(a, u, s) - 2 * w_iv(u, s, eps)

def g_float(a, u, s, eps):
    ys = 1 + s; r = ys - u
    if r <= 2 * a * ys: p = 2 * a * math.log(u)
    else:
        x0 = -(2 * a * ys**2 + r * r) / ((1 + 2 * a) * ys * r)
        p = math.log(ys + r * x0) + (a - .5) * math.log(ys**2 + r * r + 2 * ys * r * x0)
    return p - 2 * ((.5 + eps) if u >= 1 else (.5 - eps)) * s * math.log(s / r)

def floor9(x):
    "rational multiple of 1e-9 below the lower end of the interval x"
    return Fr(math.floor(float(x.a) * 10**9) - 1, 10**9)

def build(s, eps, M):
    fs, fe = float(s), float(eps); us = [k / 1000 for k in range(1, int(1000 * (1 + fs)))]
    rows = []
    for i in range(M):
        a0, a1 = Fr(i, M), Fr(i + 1, M)
        best = max(us, key=lambda u: min(g_float(float(a0), u, fs, fe), g_float(float(a1), u, fs, fe)))
        u = Fr(round(best * 1000), 1000)
        lo = min(floor9(g_iv(a0, u, s, eps)), floor9(g_iv(a1, u, s, eps)))
        # certified: lo < g(a0,u) and lo < g(a1,u)
        assert (g_iv(a0, u, s, eps) - ivq(lo)).a > 0 and (g_iv(a1, u, s, eps) - ivq(lo)).a > 0
        rows.append((str(u), str(lo)))
    return rows

def load(fn):
    d = json.load(open(fn)); d['s'] = Fr(d['s']); d['eps'] = Fr(d['eps'])
    d['u'] = [Fr(x[0]) for x in d['rows']]; d['g'] = [Fr(x[1]) for x in d['rows']]
    for i in range(d['M']):      # the table is checked again when it is read: ghat_i < g at both ends of the interval
        a0, a1 = Fr(i, d['M']), Fr(i + 1, d['M'])
        assert (g_iv(a0, d['u'][i], d['s'], d['eps']) - ivq(d['g'][i])).a > 0 and (g_iv(a1, d['u'][i], d['s'], d['eps']) - ivq(d['g'][i])).a > 0
    return d

def ghat(tab, a):
    "(value, interval index): the best closed interval containing the rational a"
    M = tab['M']; i = math.floor(a * M); c = [k for k in (i - 1, i) if 0 <= k < M and Fr(k, M) <= a <= Fr(k + 1, M)]
    k = max(c, key=lambda k: tab['g'][k]); return tab['g'][k], k

def Qbound(tab, n):
    "smallest integer Q with (Q+1) exp(n*gamma) > 2^n, certified, gamma = min ghat"
    gam = min(tab['g']); Q = int(2**n * math.exp(-n * float(gam))) - 2
    while not (L(Q + 1) + n * ivq(gam) - n * L(2)).a > 0: Q += 1
    return gam, Q

if __name__ == '__main__':
    s, eps, M, out = Fr(sys.argv[1]), Fr(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rows = build(s, eps, M)
    json.dump(dict(s=str(s), eps=str(eps), M=M, rows=rows), open(out, 'w'))
    tab = load(out)
    for n in (5, 6, 7, 8):
        gam, Q = Qbound(tab, n); print(f"s={s} eps={eps} M={M} n={n}: gamma_hat={float(gam):+.6f}  Q={Q}")
    for a in (0, .05, .1, .2, .3, .4, .5, .6, .8, 1):
        i = min(int(a * M), M - 1); print(f"  a~{a}: ghat={float(tab['g'][i]):+.5f} u={float(tab['u'][i])}")
