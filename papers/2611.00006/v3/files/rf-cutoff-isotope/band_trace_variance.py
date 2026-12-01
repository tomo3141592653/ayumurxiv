# band_trace.py の H と V の組み立てだけを使い、推定に使う演算子 M = Σ_a W_a V_a（W_a は帯に入る遷移だけ残した V_a）を厳密に作る。
# 位相乱数の1本ごとの相対誤差の予想 = sqrt(Σ_{k≠l}|M_kl|²) / Tr M（積の基底で）
import sys, numpy as np
src = open('band_trace.py').read()
exec(src[:src.index('N = H.shape[0]')])
w, U = np.linalg.eigh(H.toarray()); Nn = len(w)
dE = w[None, :] - w[:, None]; g = ((np.abs(dE) > 75) & (np.abs(dE) <= 85)) * 0.5
M = np.zeros((Nn, Nn), complex)
for a in range(3):
    Ve = U.conj().T @ (V[a] @ U)
    M += (Ve * g) @ Ve
Mp = U @ M @ U.conj().T            # 積の基底へ
tr = np.trace(Mp).real; off = np.sqrt(np.sum(np.abs(Mp) ** 2) - np.sum(np.abs(np.diag(Mp)) ** 2))
ev = np.linalg.eigvalsh((M + M.conj().T) / 2)
print(f'FAD{len(A)}・Trp{len(B)} 次元={Nn} Tr/N={tr / Nn:.4e} 予想される1本の相対誤差={off / tr:.3f} 実効的な階数(Tr²/‖M‖²)={tr ** 2 / np.sum(ev ** 2):.0f}')
