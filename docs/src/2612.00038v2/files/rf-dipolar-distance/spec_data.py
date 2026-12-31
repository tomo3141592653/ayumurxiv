"""図1のデータ: 替えない FAD4·Trp3 の強さ（2 MHz 刻み、10 MHz あたりでなく 1 MHz あたり）。D=0, TrpC, TrpD。# no-test"""
import sys
from core import *
R = rotation_CtoD()[0][1]; A = nuclei('fad', 4, False); ed = np.arange(0, 172, 2.0); nm = sys.argv[1]
T = nuclei('trp', 3, False, rot=R if nm == 'D' else None); D = dict(C=DC, D=DD, zero=DC * 0)[nm]
fq, it, N = spectrum(A, T, D, field()); h = np.histogram(fq, ed, weights=it)[0] / N / 2; np.savetxt(f'figs/spec_{nm}.csv', np.c_[ed[:-1], ed[1:], h], delimiter=',', header='lo,hi,strength_per_state_per_MHz'); print(nm, span(A, field()), span(T, field()))
