"""17形（要求 (5,36),(4,25),(4,21),(3,4)、H=7、record=9、M=200、count 1..5）の前置きの最小を ladder_ilp_rec_valley2 で解く。
行の入切は環境変数（VALLEY_X・VALLEY_XREV・VALLEY_XGEN・VALLEY_AWIT・VALLEY_CHAIN・VALLEY_DEEP、OBJ_UB）。
python ladder_17_valley2.py [-v]（-v で最小の解の D₂・境目・A の証人のセルを出す）"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ladder_ilp_rec_valley2 as LV2
import ladder_ilp_rec_valley as LV
flags = {k: os.environ.get(k, '') for k in ('VALLEY_X', 'VALLEY_XREV', 'VALLEY_XGEN', 'VALLEY_AWIT', 'VALLEY_CHAIN', 'VALLEY_DEEP', 'OBJ_UB')}
t0 = time.time()
best, order = LV2.solve([(5, 36), (4, 25), (4, 21), (3, 4)], record=9, H=7, M=200, count=range(1, 6))
print(flags, '最小', best, '並び', order, f'{time.time() - t0:.1f} s', 'STOPS', LV.STOPS, flush=True)
if '-v' in sys.argv and LV.LAST:
    idx, x = LV.LAST
    for k, i in sorted(idx.items(), key=lambda t: str(t[0])):
        if isinstance(k, tuple) and round(x[i]) and (k[0] in ('D2', 'm', 'rpart', 'vb') or (k[0] == 'vp' and k[1] in 'VSA')):
            print(' ', k, int(round(x[i])))
