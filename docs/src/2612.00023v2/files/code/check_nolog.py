"""Linear programme behind the numerical remark after Theorem linpow.
Largest |omega(x0)| for |omega'| <= min(X,1/X), X = sinh x, and C_1=...=C_N=0 (C_0=0 fixes gamma), times N.
Grid uniform in t0 (sin t0 = e^{-x}) for x<5 and uniform in x on [5,13].  Usage: check_nolog.py NMAX K
(128 1800 takes several minutes).  A consistency check: the values still rise slowly at N=128."""
import sys, time
import numpy as np, mpmath as mp
from scipy.optimize import linprog
mp.mp.dps = 230
NMAX = int(sys.argv[1]); K = int(sys.argv[2])
tmin = np.arcsin(np.exp(-5.0))
tt = tmin + (np.pi/2 - tmin)*(np.arange(K)+0.5)/K
xs = list(-np.log(np.sin(tt))); dx = list((np.pi/2 - tmin)/K/np.tan(tt))
hx = 0.02
for i in range(400): xs.append(5.0+(i+0.5)*hx); dx.append(hx)
xs = np.array(xs); dx = np.array(dx); KK = len(xs)
print('sum dx (should be 13):', dx.sum())
t0 = time.time(); rows = []
for x, d in zip(xs, dx):
    z = mp.cosh(mp.mpf(float(x)))
    P = [mp.mpf(1), z]
    for n in range(1, NMAX): P.append(((2*n+1)*z*P[n] - n*P[n-1])/(n+1))
    Q = [mp.log((z+1)/(z-1))/2]
    if x < 1.0:
        Q.append(z*Q[0]-1)
        for n in range(1, NMAX): Q.append(((2*n+1)*z*Q[n] - n*Q[n-1])/(n+1))
    else:
        m = NMAX + 200; r = mp.mpf(0); R = [None]*(NMAX+1)
        for n in range(m, 0, -1):
            r = mp.mpf(n)/((2*n+1)*z - (n+1)*r)
            if n <= NMAX: R[n] = r
        for n in range(1, NMAX+1): Q.append(Q[-1]*R[n])
    w = min(mp.sinh(x), 1/mp.sinh(x)) * mp.mpf(float(d))
    L = [mp.mpf(1)] + [-n*((z*P[n]-P[n-1])*Q[n] + P[n]*(z*Q[n]-Q[n-1])) for n in range(1, NMAX+1)]
    rows.append([w*(L[n] - (2*n+1)) for n in range(1, NMAX+1)])
W = np.minimum(np.sinh(xs), 1/np.sinh(xs))*dx
cols = []
for j in range(NMAX):
    v = [rows[i][j] for i in range(KK)]
    for _ in range(2):
        for q in cols:
            s = mp.fdot(q, v); v = [a - s*b for a, b in zip(v, q)]
    s = mp.sqrt(mp.fdot(v, v)); cols.append([a/s for a in v])
A = np.array([[float(a) for a in q] for q in cols]).T
print('setup %.0fs' % (time.time()-t0), flush=True)
xt = [0.85, 1.0, 1.15, 1.4, 2.3, 3.4]
print('x0:', xt)
for N in [n for n in (32, 64, 96, 128) if n <= NMAX]:
    out = []
    for x0 in xt:
        b = W*(xs < x0)
        r = linprog(-b, A_eq=A[:, :N].T, b_eq=np.zeros(N), bounds=[(-1, 1)]*KK, method='highs')
        out.append(-r.fun*N if r.status == 0 else float('nan'))
    print(N, ' '.join('%.3f' % o for o in out), ' max %.3f' % max(out), flush=True)
