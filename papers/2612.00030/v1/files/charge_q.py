"""Appendix B: charges q >= 4 at uniform coupling (about 1 minute; imports independent_check.py for the transfer matrix).
(1) Lemma B1, the bound on the product of 1/|m|! along one vertical line: every profile with |s| <= q+1 on up to three layers on each
    side, and random profiles on six layers.  (2) Lemma B2, |U| <= (M/2)|dU| for random subsets of the four regions.
(3) The restricted model of Section 5.5 for charge 4 with a narrow block.
(4) Corollary 3: the limit of Theorem 2 for the Villain action.  (5) The one-loop coefficient -3/(8 pi^2) of B in Section 6."""
import itertools, math
import numpy as np
from independent_check import log_Z

lf = np.array([math.lgamma(k+1) for k in range(400)])
def margin(q, up, dn):
    """log(right side) - log(left side); up[:,k] = s_{k+1}, dn[:,k] = -s_{-(k+1)}."""
    z = np.zeros((len(up), 1), int)
    m = np.abs(np.diff(np.hstack((up, z)), axis=1)); mm = np.abs(np.diff(np.hstack((dn, z)), axis=1))
    lhs = -lf[m].sum(1)-lf[mm].sum(1)-lf[np.abs(up[:, 0]+dn[:, 0]-q)]
    a, b = up[:, 0] >= 1, dn[:, 0] >= 1
    d = np.clip(up, 0, q).sum(1)+np.clip(dn, 0, q).sum(1)-a.astype(int)-b.astype(int)
    g = max(math.sqrt(q-1), (q-1)/2)
    return -lf[q]+np.log(q)*(a | b)+np.log(q-1)*(a & b)+d*np.log(g)-lhs

def part1():
    rng = np.random.default_rng(1)
    for q in (3, 4, 5, 6):
        worst, n = 9., 0
        for ku, kd in ((1, 1), (2, 1), (2, 2), (3, 1)) + (((3, 2),) if q < 6 else ()):
            U = np.array(list(itertools.product(range(-q-1, q+2), repeat=ku))); D = np.array(list(itertools.product(range(-q-1, q+2), repeat=kd)))
            for dd in D:
                worst = min(worst, margin(q, U, np.repeat(dd[None], len(U), 0)).min()); n += len(U)
        R = margin(q, rng.integers(-2, q+3, (300000, 6)), rng.integers(-2, q+3, (300000, 6))).min()
        S = -np.sort(-rng.integers(0, q+2, (300000, 12)).reshape(-1, 2, 6), axis=2)
        R = min(R, margin(q, S[:, 0], S[:, 1]).min())
        print("(1) q=%d: %d profiles, min of the margin %.1e; random, six layers: %.1e" % (q, n, worst, R), flush=True)

def reg(w, H, M, N, left, block):
    n = w+N+M
    return [[r < w or r >= H-w or (left and c < w) or c >= n-w or (block and c >= n-M) for r in range(H)] for c in range(n)]

def part2():
    rng = np.random.default_rng(2); worst = 9.
    for w, H, M, N in ((2, 9, 4, 6), (3, 12, 5, 9), (2, 8, 3, 8)):
        for l, b in itertools.product((0, 1), repeat=2):
            R = np.array(reg(w, H, M, N, l, b))
            for t in range(4000):
                U = R & (rng.random(R.shape) < rng.random())
                if t % 2: U = R & (rng.random((R.shape[0], 1)) < rng.random()) & (rng.random((1, R.shape[1])) < rng.random())
                if t % 4 == 1: U = R & ((rng.random((R.shape[0], 1)) < rng.random()) | (rng.random((1, R.shape[1])) < rng.random()))
                if U.any():
                    P = np.pad(U, 1).astype(int); per = np.abs(np.diff(P, axis=0)).sum()+np.abs(np.diff(P, axis=1)).sum()
                    worst = min(worst, M/2*per/U.sum())
            P = np.pad(R, 1).astype(int); worst = min(worst, M/2*(np.abs(np.diff(P, axis=0)).sum()+np.abs(np.diff(P, axis=1)).sum())/R.sum())
    print("(2) min of (M/2)|dU|/|U| = %.3f (must be >= 1)" % worst, flush=True)

def part3():
    for q, w, H, M, N, beta in ((4, 3, 9, 6, 20, .32), (4, 3, 9, 6, 20, .30), (4, 3, 9, 6, 40, .32), (4, 2, 9, 5, 8, .55), (4, 2, 9, 7, 16, .52)):
        l = math.log(2/beta)
        z = {(i, j): log_Z(reg(w, H, M, N, i, j), beta, q) for i in (0, 1) for j in (0, 1)}
        print("(3) q=%d w=%d (window %.2f to %.2f) block %dx%d length %d beta=%g: D = %.4f" % (q, w, 2*l/math.log(q), 2*l/math.log(q-1), M, H, N, beta, z[1, 1]+z[0, 0]-z[1, 0]-z[0, 1]), flush=True)

def part4():
    s = np.arange(-60, 61)
    for kf, kh in ((20., 2/3), (2., .7)):
        out = []
        for q in range(1, 6):
            f = lambda x: np.exp(-kf*x**2/2.)
            h = lambda x: np.exp(-kh*x**2/2.)
            ag = np.convolve(h(s)**2, f(s)*f(s+q)); eb = np.convolve(f(s)**2, h(s)*h(s+q))
            out.append(np.log((ag@eb)**2/((ag@ag)*(eb@eb))))
        print("(4) k_f=%.3g k_h=%.3g, q=1..5: " % (kf, kh)+" ".join("%.3e" % x for x in out))

def part5():
    th = (np.arange(200000)+.5)*np.pi/200000
    for z in (1e2, 1e3):
        e = np.exp(z*(np.cos(th)-1)); r = (e*np.cos(2*th)).mean()/(e*np.cos(th)).mean()
        print("(5) sqrt(lambda)=%g: B - sqrt(lambda)/(4 pi^2) = %.6f, -3/(8 pi^2) = %.6f" % (z, z/(4*np.pi**2)*(r-1), -3/(8*np.pi**2)))

if __name__ == '__main__': part1(); part2(); part3(); part4(); part5()
