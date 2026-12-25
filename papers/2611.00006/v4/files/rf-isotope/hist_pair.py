"""作用スペクトル（式1）を [FAD•− TrpH•+] の対で、双極子（Leberecht 2023 SI 表S3）込みで計算する。
hist.py は相手を超微細なしの Z にしていた。ここでは両方のラジカルに核を持たせ、電子どうしの双極子 S_A·D·S_B を足す。
使い方: python hist_pair.py <FADの核,…> <Trpの核,…> <置き換え: none|D|15N|D15N> [nodip]"""
import sys, numpy as np, scipy.sparse as sp
import numax as X

DT = np.array([[1.09, -12.12, 4.91], [-12.12, -7.80, 7.02], [4.91, 7.02, 6.71]])   # SI 表 S3（MHz）

def build(rad, keep, sub):
    """sub: none|D|15N|D15N、または 13C:C8+C6 のように 13C を足す位置（FAD だけに効く）"""
    if sub.startswith("13C:"):
        nuc = X.build(rad, keep=keep)
        if rad is X.FAD:
            import scenarios as SC
            nuc = SC.with_c13(nuc, sub[4:].split("+"))
        return nuc
    return X.build(rad, keep=keep, deut="all" if "D" in sub else (), n15="all" if "15N" in sub else ())

def histogram(nA, nB, edges, dip=True):
    dims = [2, 2] + [int(round(2 * I + 1)) for I, _ in nA + nB]
    S = X.spin_ops(0.5)
    def emb(ops):
        M = sp.identity(1, dtype=complex, format="csr")
        for ax, d in enumerate(dims):
            M = sp.kron(M, sp.csr_matrix(ops[ax]) if ax in ops else sp.identity(d, dtype=complex, format="csr"), format="csr")
        return M
    N = int(np.prod(dims))
    SA = [emb({0: S[a]}) for a in range(3)]
    SB = [emb({1: S[a]}) for a in range(3)]
    H = sp.csr_matrix((N, N), dtype=complex)
    for k, (I, A) in enumerate(nA + nB):
        e = 0 if k < len(nA) else 1
        Ik = X.spin_ops(I)
        for b in range(3):
            Sb = sum(A[a, b] * S[a] for a in range(3))
            if np.abs(Sb).max() > 0:
                H = H + emb({e: Sb, k + 2: Ik[b]})
    if dip:
        for a in range(3):
            for b in range(3):
                if DT[a, b]:
                    H = H + DT[a, b] * (SA[a] @ SB[b])
    PS = 0.25 * sp.identity(N, dtype=complex, format="csr") - sum(SA[a] @ SB[a] for a in range(3))
    tot = np.zeros(len(edges) - 1)
    for z in range(3):
        perp = [a for a in range(3) if a != z]
        E, V = np.linalg.eigh((H + X.NU_E * (SA[z] + SB[z])).toarray())
        ps = np.real(np.einsum("ij,ij->j", V.conj(), PS @ V))
        Hps = [V.conj().T @ ((SA[p] + SB[p]) @ V) for p in perp]
        for r0 in range(0, N, 256):
            r = slice(r0, min(N, r0 + 256))
            nu = np.abs(E[r, None] - E[None, :])
            w = sum(np.abs(Hp[r]) ** 2 for Hp in Hps) * np.abs(ps[r, None] - ps[None, :]) / 2
            mask = np.arange(r0, r.stop)[:, None] < np.arange(N)[None, :]
            h, _ = np.histogram(nu[mask], bins=edges, weights=w[mask])
            tot += h
    return N, tot

if __name__ == "__main__":
    kA, kB, sub = sys.argv[1].split(","), sys.argv[2].split(","), sys.argv[3]
    dip = "nodip" not in sys.argv
    edges = np.array([0, 25, 50, 75, 85, 100, 116, 140, 150, 400])
    N, tot = histogram(build(X.FAD, kA, sub), build(X.TRP, kB, sub), edges, dip)
    cells = "  ".join(f"{edges[i]:.0f}–{edges[i+1]:.0f}: {tot[i]/tot.sum()*100:6.3f}%" for i in range(len(tot)))
    print(f"75MHz より上の割合 {tot[3:].sum()/tot.sum():.3e}（天然比較用の絶対値 {tot[3:].sum()/N:.3e}/状態）")
    print(f"FAD[{sys.argv[1]}] Trp[{sys.argv[2]}] {sub:5s} 双極子{'あり' if dip else 'なし'} 次元 {N} 1状態あたり {tot.sum()/N:.4f}  {cells}", flush=True)
