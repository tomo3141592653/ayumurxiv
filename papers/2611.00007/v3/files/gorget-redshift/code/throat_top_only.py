"""2025 MRS 要旨（喉の一番上の層だけを削ると色が短い波長側へ動く）を受けた確認:
喉だけ一番上の板の厚みを f 倍にしたとき、補正なしの比（区間内の最高点 P どうし、喉÷頭頂と尾の幾何平均）がどう動くか。
頭頂・尾は表2のまま。補正（dn, fa, 皮層, 上の板の型）は入れない（補正なしの模型 = t2_layers(v, s, 0, 1, 1, 1)）。"""
import math, numpy as np
import unify_window as U
FS = (1.0, 0.8, 0.6, 0.4, 0.2, 0.0)
for sp in U.SP:
    q = []
    for f in FS:
        vals = []
        for pi, p in enumerate(U.P):
            s = np.ones(6); 
            if pi == 0: s[5] = f
            L = U.t2_layers(U.m.T2[(sp, p)], s, 0.0, 1.0, 1.0, 1.0)
            vals.append(U.defs(U.R_of(L), pi)[0])
        r = np.array(vals)/U.EMP[sp][:, 0]
        q.append((f, vals[0], r[0]/math.sqrt(r[1]*r[2])))
    print(f'{sp:9s} ' + '  '.join(f'f={f:.1f}: 喉の山 {pk:.0f}nm 比 {g:.3f}' for f, pk, g in q), flush=True)
    # 頭頂・尾の模型÷実測（補正なし）も出す
print('実測の喉の山（P）:', {sp: round(float(U.EMP[sp][0, 0])) for sp in U.SP})
for sp in U.SP: print(sp, '表2 の喉の行（空気, 皮層, ケラチン, 層数, メラニン, 上の板）:', U.m.T2[(sp, 'gorget')])
