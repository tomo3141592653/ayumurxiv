"""線幅の裾: 許容遷移（幅の中）が HWHM Γ のローレンツ型で 75–85 MHz に残す強さ。D=0 の対で、裾だけを数える（D に依らない床）。
# no-test"""
from core import *
R = rotation_CtoD()[0][1]; A, T = nuclei('fad', 3), nuclei('trp', 3); fq, it, N = spectrum(A, T, DC, field()); fd, idd, _ = spectrum(A, nuclei('trp', 3, rot=R), DD, field())
L = lambda f, i, g: (i * (np.arctan((85 - f) / g) - np.arctan((75 - f) / g)) / np.pi).sum() / N
for k in (1e5, 3e5, 1e6, 3e6, 1e7):
    g = k / (2 * np.pi) / 1e6
    print(f'k={k:.0e}/s Γ={g:.3f} MHz: TrpC {L(fq, it, g):.3e} TrpD {L(fd, idd, g):.3e} 比 {L(fq, it, g)/L(fd, idd, g):.2f} 裾だけ(<75) C {L(fq[fq<75], it[fq<75], g):.2e} D {L(fd[fd<75], idd[fd<75], g):.2e}')
