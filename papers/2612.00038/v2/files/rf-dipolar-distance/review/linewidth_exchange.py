"""速い入れ替わり（TrpC に f）の Δ=40 MHz の窓の強さが、線幅（ローレンツ半幅 0, k/2π, 2k/2π、k=1e6/s）を入れても純粋な TrpD より下がるか。
OpenAI Codex（2026-12-31 の課題解き）が書いたものを、そのまま保存して再実行した。estimate は二次の摂動、exact は全対角化（2592 状態まで）。
出力の S は [3方向合計, 垂直2方向平均] × [幅0, 半幅1, 半幅2]。"""
import sys
sys.path.insert(0, "..")

import numpy as np
from scipy.signal import fftconvolve
from core import nuclei, field, rotation_CtoD, span, pair, DC, DD
from fastq import gram
import pt2

B = field()
rot = rotation_CtoD()[0][1]
fractions = (0., .1, .2, .3)
widths = np.array([0., 1., 2.]) / (2*np.pi)  # MHz

def model(a, b, f):
    A = nuclei("fad", a, False)
    C = nuclei("trp", b, False)
    T = nuclei("trp", b, False, rot=rot)
    if f:
        T = ([(f*h, I) for h, I in C]
             + [((1-f)*h, I) for h, I in T])
    # f=0 では結合ゼロの傍観核を外す。状態当たりの強度は同じ。
    return A, T, f*DC + (1-f)*DD

def weights(v, lo, hi, g):
    inside = (lo < v) & (v <= hi)
    if g == 0:
        return inside
    wing = (np.arctan((hi-v)/g) - np.arctan((lo-v)/g)) / np.pi
    return np.where(inside, 1., wing)

def estimate(a, b, f, margin=10.):
    A, T, D = model(a, b, f)
    lines = [pt2.eig(x, B) for x in (A, T)]
    spans = [np.ptp(E) for E, S in lines]
    edge = max(spans)
    lo, hi = edge+40, edge+50
    total = np.zeros((3, 3))  # 偏波 × 半幅

    # 単一ラジカルの許容線。相手側の状態数は規格化で消える。
    for E, S in lines:
        j, i = np.tril_indices(len(E), -1)
        freq = E[j] - E[i]
        intensity = abs(S[:, j, i])**2 / len(E)
        for h, g in enumerate(widths):
            total[:, h] += intensity @ weights(freq, lo, hi, g)

    # fastq の周波数箱と二次振幅。窓の内部は元コードと同じ2 MHz刻み。
    bw = .05
    cuts = [margin, 22, 34, 38, 40, 42, 44, 46, 48, 50, 52, 58, 70]
    end = min(spans) + bw
    cuts = [edge+x for x in cuts if x < end] + [edge+end]
    K = np.block([[0*D, D], [D, 0*D]])
    N = len(lines[0][0]) * len(lines[1][0])

    for l, r in zip(cuts, cuts[1:]):
        origin = [l-spans[1]-1, l-spans[0]-1]
        GA, GB = [
            gram(E, S.astype(np.complex64), (l+r)/2, u, bw,
                 int((s-u)/bw)+2)
            for (E, S), u, s in zip(lines, origin, spans)
        ]
        for p in range(3):
            ga = K.T @ GA[p] @ K
            spec = fftconvolve(ga, GB[p], axes=0).sum(axis=(1, 2)).real / N
            v = sum(origin) + (1+np.arange(len(spec)))*bw
            left = np.maximum(l, v-bw/2)
            right = np.minimum(r, v+bw/2)
            use = left < right
            center = (left[use]+right[use])/2
            mass = spec[use] * (right[use]-left[use])/bw
            for h, g in enumerate(widths):
                total[p, h] += mass @ weights(center, lo, hi, g)

    return np.array([total.sum(axis=0), total[:2].mean(axis=0)])

def exact(a, b, f):
    A, T, D = model(a, b, f)
    lo = max(span(A, B), span(T, B)) + 40
    H, SA, SB = pair(A, T, D, B)
    N = H.shape[0]
    assert N <= 3000
    E, V = np.linalg.eigh(H.toarray())
    result = np.zeros((2, 3))
    for p in range(3):
        RV = (SA[p] + SB[p]) @ V
        for j in range(0, N, 64):
            sl = slice(j, min(j+64, N))
            freq = E[None, sl] - E[:, None]
            upper = np.arange(N)[:, None] < np.arange(N)[None, sl]
            s = abs(V.conj().T @ RV[:, sl])**2 * upper / N
            for h, g in enumerate(widths):
                value = np.sum(s * weights(freq, lo, lo+10, g))
                result[0, h] += value
                if p < 2:
                    result[1, h] += value/2
    return result

for method, a, b, fs in [
    (exact, 3, 2, fractions), (exact, 4, 3, (0.,)),
    (estimate, 3, 2, fractions), (estimate, 4, 3, fractions),
    (estimate, 5, 4, fractions),
]:
    for f in fs:
        y = method(a, b, f)
        if f == 0:
            base = y
        print(method.__name__, a, b, f, "S", y, "ratio", y/base, flush=True)

for margin in (6., 14.):
    base = estimate(4, 3, 0., margin)
    print(margin, estimate(4, 3, .3, margin)/base, flush=True)
