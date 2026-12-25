"""Endpoint of the nonlinear stability estimate, model problem.
E(kappa) = int_0^inf g(y) e^{-2 kappa y} dy, |g| <= w(y), E(n+1/2) = 0 for 0<=n<=N.
sup |E(-k)| = min_a int w |e^{2ky} - sum a_n e^{-(2n+1)y}| dy  (linear programme).
w=(1+y)e^{-y}: expected size log N N^{-(1-2k)};  w=e^{-y}: N^{-(1-2k)}."""
import numpy as np
from scipy.optimize import linprog
def grid(N, K):
    # sin t = e^{-y}; fine and uniform in t, then uniform in y beyond log N + 1
    Y = np.log(N)+1.0; tm = np.arcsin(np.exp(-Y))
    t = tm+(np.pi/2-tm)*(np.arange(K)+.5)/K
    y1 = -np.log(np.sin(t)); d1 = (np.pi/2-tm)/K/np.tan(t)
    h = .04; n = 1500; y2 = Y+(np.arange(n)+.5)*h
    return np.r_[y1, y2], np.r_[d1, np.full(n, h)], np.r_[t, np.arcsin(np.exp(-y2))]
for k in (0.1, 0.25, 0.35):
    for name, w in (('(1+y)e^-y', lambda y: (1+y)*np.exp(-y)), ('e^-y', lambda y: np.exp(-y))):
        out = []
        for N in (8, 16, 32, 64, 128):
            y, d, t = grid(N, 24*N)
            W = w(y)*d
            A = np.array([np.sin((2*n+1)*t) for n in range(N+1)])*W   # same span
            c = W*np.exp(2*k*y)
            s = N**(1-2*k)
            r = linprog(-c*s, A_eq=A*s, b_eq=np.zeros(N+1), bounds=[(-1, 1)]*len(y), method='highs')
            out.append(-r.fun)
        out = np.array(out)
        print('k=%.2f w=%-10s N^(1-2k) sup|E(-k)|:' % (k, name), np.round(out, 3), ' increments per doubling:', np.round(np.diff(out), 3), flush=True)
