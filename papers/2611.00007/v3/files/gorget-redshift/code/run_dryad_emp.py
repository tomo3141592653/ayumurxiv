"""unify_window.py の補正なしの比と、補正の格子の最小を、実測を Dryad の数値に替えて出す。
実測の選び方: ref = 図4と同じ3個体（branickii FMNH_67693、雑種 FMNH_511084、gularis FMNH_286879）の最高点P・重心W、
mean = 種ごとの個体の平均スペクトルの最高点P・重心W。尾は 700nm の端が最高点になる個体があり、その場合 W（半値までの重心）を併記。"""
import sys, math, numpy as np
import unify_window as U, dryad_emp as D
REF = {'branickii': 'FMNH_67693', 'hybrid': 'FMNH_511084', 'gularis': 'FMNH_286879'}
def emp_ref():
    return {sp: np.array([D.P_W(D.SPEC[(sp, p, REF[sp])]) for p in U.P]) for sp in U.SP}
def emp_mean():
    out = {}
    for sp in U.SP:
        rows = []
        for p in U.P:
            ys = [v for k, v in D.SPEC.items() if k[0] == sp and k[1] == p]
            rows.append(D.P_W(np.mean(ys, axis=0)))
        out[sp] = np.array(rows)
    return out
def report(EMP, label):
    print('=====', label)
    for sp in U.SP:
        mod = U.model_table(sp)
        for k, nmK in ((0, 'P'), (1, 'W')):
            base_layers = [U.m.stack(*U.m.T2[(sp, p)]) for p in U.P]
            base = np.array([U.defs(U.R_of([(U.nk if kd == 'k' else (U.nm0 if kd == 'm' else f + (1-f)*U.nm0), th) for kd, th, f in L]), pi)[k] for pi, L in enumerate(base_layers)])
            qb = base/EMP[sp][:, k]; gb = qb[0]/math.sqrt(qb[1]*qb[2])
            line = f'{sp:9s} {nmK}: 実測 喉/頭頂/尾 {"/".join(f"{x:.0f}" for x in EMP[sp][:, k])}  補正なし {gb:.3f}（{"/".join(f"{x:.3f}" for x in qb)}）'
            for tol in U.TOLS:
                g, info = U.best(mod, EMP[sp], k, tol)
                lab = '制約なし' if tol > 1 else f'±{tol:.0%}'
                line += f'  {lab} ' + ('該当なし' if info is None else f'{g:.3f}')
            print(line)
if __name__ == '__main__':
    report(U.EMP, '画素から読んだ値（従来）')
    report(emp_ref(), 'Dryad・図4と同じ3個体')
    report(emp_mean(), 'Dryad・種ごとの個体の平均スペクトル')
