"""I(b) = b * int_1^inf (e^gamma*omega(v) - 1) v^(b-1) dv for Buchstab's omega.
Check of the closed form from the Laplace transform
  1 + int_1^inf omega(v) e^{-sv} dv = exp(E_1(s))   (Tenenbaum III.6)
=> F(s) := int_1^inf (e^gamma*omega - 1) e^{-sv} dv = (e^{Ein(s)} - e^{-s})/s - e^gamma,
   int (..) v^k dv = (-1)^k F^{(k)}(0),  I(k+1) = (k+1) k! (-1)^k [s^k] F.
omega is built piecewise by Chebyshev interpolation on [k, k+1] from
(v*omega)' = omega(v-1) in mpmath (50 digits)."""
import mpmath as mp
from fractions import Fraction
mp.mp.dps = 40
N = 40            # Chebyshev nodes per unit interval
VMAX = 30
g = mp.euler; eg = mp.exp(g)
nodes = [(mp.cos(mp.pi*(2*j+1)/(2*N))+1)/2 for j in range(N)]   # in (0,1)
def interp(vals):
    # barycentric through Chebyshev nodes of the first kind
    w = [(-1)**j*mp.sin(mp.pi*(2*j+1)/(2*N)) for j in range(N)]
    def f(x):
        num = den = mp.mpf(0)
        for xj, wj, fj in zip(nodes, w, vals):
            d = x - xj
            if d == 0: return fj
            num += wj*fj/d; den += wj/d
        return num/den
    return f
pieces = {1: (lambda x: 1/(1+x))}          # omega(1+x) on x in [0,1]
endval = {1: mp.mpf(1)/2}                  # omega(2)
for k in range(2, VMAX):
    prev = pieces[k-1]
    # v*omega(v) = k*omega(k) + int_{k}^{v} omega(u-1) du
    base = k*endval[k-1]
    vals = [(base + mp.quad(prev, [0, x]))/(k+x) for x in nodes]
    pieces[k] = interp(vals)
    endval[k] = (base + mp.quad(prev, [0, 1]))/(k+1)
def moment(b):
    s = mp.mpf(0)
    for k in range(1, VMAX):
        f = pieces[k]
        s += mp.quad(lambda x: (eg*f(x)-1)*(k+x)**(b-1), [0, 1])
    return b*s
# closed form
K = 8
ein = [Fraction(0)] + [Fraction((-1)**(n+1), n*__import__('math').factorial(n)) for n in range(1, K+2)]
def pexp(a):
    out = [Fraction(1)] + [Fraction(0)]*(K+1)
    term = out[:]
    for n in range(1, K+2):
        new = [Fraction(0)]*(K+2)
        for i, x in enumerate(term):
            if x:
                for j, y in enumerate(a):
                    if y and i+j <= K+1: new[i+j] += x*y
        term = [x/n for x in new]
        out = [o+t for o, t in zip(out, term)]
    return out
import math
E = pexp(ein)
em = [Fraction((-1)**n, math.factorial(n)) for n in range(K+2)]
# Fser[n]: coefficient of s^n in (e^Ein - e^-s)/s. For n = 0 the constant -e^gamma of F is left out.
Fser = [E[n+1]-em[n+1] for n in range(K+1)]
print("omega(%d)-e^-gamma = %s" % (VMAX, mp.nstr(endval[VMAX-1]-1/eg, 5)))
for b in range(2, 8):
    k = b-1
    cf = b*math.factorial(k)*(-1)**k*Fser[k]
    num = moment(b)
    print(b, cf, mp.nstr(mp.mpf(cf.numerator)/cf.denominator, 15), mp.nstr(num, 15), mp.nstr(num-mp.mpf(cf.numerator)/cf.denominator, 3))
