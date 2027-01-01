"""ln p_n(K) from bfacf_wl outputs, anchored at the minimal length count."""
import math, sys, glob
import numpy as np
ANCHOR = {'0_1':(4,3),'3_1':(24,3328),'4_1':(30,3648),'5_1':(34,6672),'5_2':(36,114912),
          '6_1':(40,6144),'6_2':(40,32832),'6_3':(40,3552),
          '7_1':(44,33960),'7_2':(46,336360),'7_3':(44,480),'7_4':(44,168),'7_5':(46,9456),'7_6':(46,34032),'7_7':(44,504),
          '8_19':(42,13992),'8_1':(50,23736),'8_20':(44,240),'8_21':(46,56040)}  # 8交点: JvRR 1107.2162 表3（SC、両方の向きの合計）
def lnp(fn, knot):
    n0, P = ANCHOR[knot]
    d = {}
    for l in open(fn):
        if l.startswith('#'): continue
        a = l.split(); d[int(a[0])] = float(a[3])
    return {n: v - d[n0] + math.log(P) for n, v in d.items()}
if __name__ == '__main__':
    pat_a, ka, pat_b, kb = sys.argv[1:5]
    A = [lnp(f, ka) for f in sorted(glob.glob(pat_a))]
    B = [lnp(f, kb) for f in sorted(glob.glob(pat_b))]
    ns = sorted(set.intersection(*[set(x) for x in A + B]))
    print('runs', len(A), len(B))
    for n in ns:
        if n % 16 and n != ns[-1]: continue
        r = np.array([a[n] - b[n] for a in A for b in B])
        ea = np.std([a[n] for a in A], ddof=1) if len(A) > 1 else float('nan')
        eb = np.std([b[n] for b in B], ddof=1) if len(B) > 1 else float('nan')
        m = np.mean([a[n] for a in A]) - np.mean([b[n] for b in B])
        se = math.sqrt(ea**2/len(A) + eb**2/len(B))
        print(n, '%.3f +- %.3f   ratio %.1f   sd_single %.3f %.3f' % (m, se, math.exp(m), ea, eb))
