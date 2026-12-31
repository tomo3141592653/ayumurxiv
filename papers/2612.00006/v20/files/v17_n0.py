"""Section 5‴ (Theorem 1′a): the numerical claims, in interval arithmetic (mpmath, 40 digits, outward rounding).  # no-test: verification script
Inputs: the sums and the K_a, K'_a printed by v17_n0_blocks.py (exact rational arithmetic), the constants of
Sections 2, 5' and 5''.  No unproved hypothesis is used.   Usage: python v17_n0.py
"""
from mpmath import iv, mp
iv.dps = 40
I = iv.mpf
eps0 = I('1.0890e-4'); eps0_low = I('1.0889e-4'); CW = 247328
coef = I('0.0160494505758'); SG = I('0.60538'); SG2 = I('0.0011717')       # (4.3) and v17_n0_blocks.py
K = [I('0.22711'), I('0.10372'), I('0.051537'), I('0.018942'), I('0.0071848')]; Kp = [I('53.545')] * 4 + [I('4.00499')]
slack = [I('0.1195'), I('0.03062'), I('0.007847'), I('0.0028292')]
def ebar(L): t = L - 7; return 1 / (20 * t**3) + I(3) / (16 * t**4)
def gain(L): return coef - SG2 * L / (2 * (L - 7)**2) - 2 * SG * L * ebar(L)
def show(name, x, rel, bound):
    b = I(bound); ok = x.b < b.a if rel == '<' else x.a > b.b
    print(f"{'ok  ' if ok else 'FAIL'} {name} = {mp.nstr(mp.mpf(x.b if rel == '<' else x.a), 9)} {rel} {bound}"); assert ok, name
L = I(74); n = iv.exp(L)
show('2n/1782 at L = 74', 2 * n / 1782, '>', '46909074')
show('b = floor(2n/890) at L = 74', 2 * n / 890 - 1, '>', '1e25')
for i in range(5):
    dec = K[i] / (L - 7) + 2 * Kp[i] * ebar(L)
    sl = slack[i] * (1 - I(860001) / I('1e25')) if i < 4 else eps0_low - I(52862) / I('1e25')
    print(f"     row condition, level {i}: decrease {mp.nstr(mp.mpf(dec.b), 6)}, slack {mp.nstr(mp.mpf(sl.a), 6)}"); assert dec.b < sl.a
L73 = I(73); print('     (level 4 at L = 73: decrease', mp.nstr(mp.mpf((K[4] / 66 + 2 * Kp[4] * ebar(L73)).a), 6), 'exceeds the slack)')
show('gain(74)', gain(I(74)), '>', '0.016024'); show('gain(100)', gain(I(100)), '>', '0.016034')
show('74 <= L <= 100: 0.0051 + 100 eps0 + 105 C_W L/n - gain(74)', I('0.0051') + 100 * eps0 + 105 * CW * L / n - gain(I(74)), '<', '0')
# the excess of the extended chain for 100 <= L <= 14000 (Section 5'', items 1-4), recomputed
r1 = iv.log(I(5) * 10**8); h = iv.log(I(4)); EG = iv.exp(I('0.57721566490153286060651209')) ; EG = I([EG.a, iv.exp(I('0.57721566490153286060651210')).b])
s = I(20); e20 = 1 / (20 * s**3) + I(3) / (16 * s**4)
k0 = 1 - I('0.5608228') * EG / (1 + I('0.07') / s**3); k1 = 2 * e20 * s**3 * iv.exp(2 * e20) * EG / (h * (1 - e20))
show('kappa0', k0, '<', '0.0011428'); show('kappa1', k1, '<', '0.15258')
f30 = I(1)
for k in range(2, 31): f30 *= k
def excess(lo, hi):                                                          # bound of L (sum omega_N - 1) on [lo, hi]
    lo, hi = I(lo), I(hi)
    return (eps0 * lo * ((lo / 3 - 1) / r1) ** I('-1.17') + eps0 * (k0 * hi + k1 * 33**2 / 20)
            + I('0.016') * 14000 * (h * I('7.1')**30 / f30 + 4 * iv.exp(I(-50))) + 105 * CW * lo * iv.exp(-lo))
for lo, hi, bd in ((100, 1000, '0.007350'), (1000, 14000, '0.007043')): show(f'L (sum omega_N - 1) on [{lo}, {hi}]', excess(lo, hi), '<', bd)
show('100 <= L <= 14000: 0.0086 + 0.007350 - gain(100)', I('0.0086') + I('0.007350') - gain(I(100)), '<', '0')
print('OK')
