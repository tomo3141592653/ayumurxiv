"""二つのラジカルの幅より上の帯で、D の一次の振幅（強さは二次）を、ラジカル1個ずつの固有状態だけから出す。
振幅 <a'b'|R_p|ab> = Σ_ij D_ij { F^{pi}_{a'a}(ω_b'b) S^j_{b'b} + S^i_{a'a} G^{pj}_{b'b}(ω_a'a) }
F^{pi}_{a'a}(ω) = Σ_c [ S^p_{a'c} S^i_{ca}/(E_a−E_c−ω) + S^i_{a'c} S^p_{ca}/(E_a'−E_c+ω) ]
分母は Ω=ω_A+ω_B を使うと (E_a'−E_c)−Ω と Ω−(E_c−E_a)。どちらも大きさ ≥ Ω−ν_A なので、帯が幅より上なら発散しない。
返すのは 9×9 行列 Q: 帯の強さ/状態数 = Σ D_ij Q_{ij,kl} D_kl。
# no-test: 研究の計算。exact との突き合わせは check_pt2.py"""
import numpy as np
from core import *
def eig(nuc, B):
    H, S = single(nuc, B); w, V = np.linalg.eigh(H.toarray())
    return w, np.array([V.conj().T @ (s @ V) for s in S])
def Fmat(E, S, f, i, om):
    """遷移 i→f（配列）と外の周波数 om で F^{pi}: 形 (K,3,3)"""
    g1 = 1 / (E[i][:, None] - E[None, :] - om[:, None]); g2 = 1 / (E[f][:, None] - E[None, :] + om[:, None])
    Sf, Si = S[:, f, :], S[:, :, i].transpose(0, 2, 1)       # <f|S|c>, <c|S|i>
    return np.einsum('pkc,ikc,kc->kpi', Sf, Si, g1, optimize=True) + np.einsum('ikc,pkc,kc->kpi', Sf, Si, g2, optimize=True)
def Q(A, B_, B, lo=BAND[0], hi=BAND[1], chunk=4000, prof=None):
    EA, SA = eig(A, B); EB, SB = eig(B_, B); nA, nB = len(EA), len(EB); Qm = np.zeros((9, 9), complex)
    wA = EA[:, None] - EA[None, :]; oA = np.argsort(wA, axis=None); sA = wA.ravel()[oA]
    nuA, nuB = EA[-1] - EA[0], EB[-1] - EB[0]
    assert max(nuA, nuB) < lo, (nuA, nuB)
    buf = []; nq = 0
    def flush():
        nonlocal Qm
        fA, iA, fB, iB = (np.concatenate(x) for x in zip(*buf)); buf.clear()
        for s in range(0, len(fA), chunk):
            a1, a0, b1, b0 = (x[s:s + chunk] for x in (fA, iA, fB, iB))
            F = Fmat(EA, SA, a1, a0, EB[b1] - EB[b0]); G = Fmat(EB, SB, b1, b0, EA[a1] - EA[a0])
            amp = np.einsum('kpi,jk->kpij', F, SB[:, b1, b0]) + np.einsum('ik,kpj->kpij', SA[:, a1, a0], G)
            v = amp.reshape(-1, 9); Qm += v.conj().T @ v
            if prof is not None: prof.append((EA[a1] - EA[a0] + EB[b1] - EB[b0], np.abs(np.einsum('kpij,ij->kp', amp, prof_D))**2))
    for b1 in range(nB):
        for b0 in range(nB):
            o = EB[b1] - EB[b0]
            if o < lo - nuA or o > hi + nuA: continue
            l, r = np.searchsorted(sA, [lo - o, hi - o], side='right')
            if r > l:
                f, i = np.unravel_index(oA[l:r], wA.shape); nq += r - l
                buf.append((f, i, np.full(r - l, b1), np.full(r - l, b0)))
                if sum(len(x[0]) for x in buf) > 40000: flush()
    if buf: flush()
    # 帯は Ω>0 の向きだけ数える = i<j の対を一度ずつ
    return Qm.real / (nA * nB), dict(nuA=nuA, nuB=nuB, dim=nA * nB, quads=nq)
def strength(Qm, D): d = D.reshape(9); return d @ Qm @ d
