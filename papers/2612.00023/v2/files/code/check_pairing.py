"""Lemma pairing: the exact supremum over |omega'| <= min(X,1/X) of |int_{-pi}^{pi} G [T_x(t+u)+T_x(t-u)-2T_x(t)] dt|,
divided by u.  By duality it is int e^{-|xi|} |Phi(e^xi)| dxi, Phi(X) = 4 p.v. int E(S) Psi'(S/X) dS/c.
Usage: check_pairing.py 20 1,3,6,0.3,0.05 1,0.1,0.01,0.001   (log2 grid size, x values, u/l0 values)."""
import numpy as np
from scipy.special import ellipk
from numpy.polynomial.legendre import leggauss
GX, GW = leggauss(16)
def Psi(r):
    r = np.asarray(r, float); out = np.empty_like(r)
    a = r < 1
    out[a] = r[a]*ellipk(r[a]**2)/np.pi
    out[~a] = ellipk(1/r[~a]**2)/np.pi
    return out
def dPsi(r):
    # K'(k) = E/(k(1-k^2)) - K/k
    from scipy.special import ellipe
    r = np.asarray(r, float); out = np.empty_like(r)
    a = r < 1
    k = r[a]; K = ellipk(k*k); E = ellipe(k*k)
    out[a] = (K + k*(E/(k*(1-k*k)) - K/k))/np.pi
    k = 1/r[~a]; K = ellipk(k*k); E = ellipe(k*k)
    out[~a] = (E/(k*(1-k*k)) - K/k)*(-k*k)/np.pi
    return out
class TX:
    def __init__(self, x):
        self.x = x; X = self.X = np.sinh(x); self.ch = np.cosh(x)
        lo = np.exp(np.arange(np.log(1e-16*min(1, X)), np.log(X/2), 0.04))
        ks = np.arange(1, 50, 0.5)
        left = X*(1 - 2.0**(-ks)); right = X*(1 + 2.0**(-ks[::-1]))
        hi = np.exp(np.arange(np.log(2*X), np.log(1e9*max(1, X)), 0.04))
        nodes = np.concatenate([lo, left, right, hi]); nodes = np.unique(nodes)
        self.nodes = nodes
        a = nodes[:-1]; b = nodes[1:]
        self.gap = (left[-1], right[0])
        cell = self._gl(a, b)
        i = np.searchsorted(nodes, left[-1])
        cell[i] = 0.0  # central tiny cell (width 2^-48 X), negligible
        tail = 1/(4*nodes[-1]**2)
        self.Jn = np.concatenate([np.cumsum(cell[::-1])[::-1], [0.0]]) + tail
    def _gl(self, a, b):
        m = 0.5*(a+b)[:, None]; hh = 0.5*(b-a)[:, None]
        Sp = m + hh*GX[None, :]
        f = Psi((Sp/self.X).ravel()).reshape(Sp.shape)*(1+Sp*Sp)**-1.5
        return (f*GW[None, :]).sum(1)*hh[:, 0]
    def J(self, S):
        S = np.asarray(S, float)
        S = np.where((S > self.gap[0]) & (S < self.X), self.gap[0], S)
        S = np.where((S < self.gap[1]) & (S >= self.X), self.gap[1], S)
        S = np.clip(S, self.nodes[0], self.nodes[-1])
        k = np.clip(np.searchsorted(self.nodes, S, side='right'), 1, len(self.nodes)-1)
        return self.Jn[k] + self._gl(S, self.nodes[k])
    def U_S(self, S):
        S = np.asarray(S, float); c = np.sqrt(1+S*S)
        return 2*self.ch*(S*self.J(S) - Psi(S/self.X)/c)
    def T_t(self, t):
        """T_x at arbitrary real t (extended odd about 0, even about pi/2)."""
        t = np.mod(np.asarray(t, float) + np.pi, 2*np.pi) - np.pi
        sg = np.sign(t); t = np.abs(t)
        t = np.where(t > np.pi/2, np.pi - t, t)
        t = np.maximum(t, 1e-300)
        st = np.sin(t); S = np.cos(t)**2/(2*st)
        out = np.empty_like(t)
        for i in range(0, t.size, 200000):
            sl = slice(i, i+200000)
            out.flat[sl] = st.flat[sl] + self.U_S(S.flat[sl])
        return sg*out

import sys, numpy as np
from scipy.signal import fftconvolve
def Phi_from_a(a, h):
    n = a.size
    d = np.arange(-n, n)
    kern = dPsi(np.exp(-(d+0.5)*h))
    full = fftconvolve(a, kern, mode='full')
    return h*full[n:2*n]
def norm(x, u, n=2**20, test=False):
    T = TX(x); lX = np.log(T.X)
    lo = min(0, lX) - 28; hi = max(0, lX) + 28
    h = (hi-lo)/n; sig = lo + h*np.arange(n); S = np.exp(sig)
    # t from S: sin t = sqrt(1+S^2) - S = 1/(c+S)
    c = np.sqrt(1+S*S); t = np.arcsin(1/(c+S))
    E = T.T_t(t+u) + T.T_t(t-u) - 2*T.T_t(t)
    a = 4*E*S/c
    Phi = Phi_from_a(a, h)
    xi = sig + 0.5*h
    return h*np.sum(np.exp(-np.abs(xi))*np.abs(Phi)), np.sqrt(np.sum(E*E*S/c*h/ (1/np.tan(t)))*4)
if __name__ == '__main__':
    n = 2**int(sys.argv[1]); xs = [float(v) for v in sys.argv[2].split(',')]
    rels = [float(v) for v in sys.argv[3].split(',')]
    for x in xs:
        t0 = np.arcsin(np.exp(-x)); l0 = min(t0, np.pi/2 - t0)
        for r in rels:
            u = r*l0
            if u > np.pi: continue
            N, e2 = norm(x, u, n)
            print('x=%-7g t0=%.4g l0=%.4g u/l0=%-7g u=%.3e  sup/u=%.4f   ||E||_2/sqrt(u)=%.3f' % (x, t0, l0, r, u, N/u, e2/np.sqrt(u)), flush=True)
