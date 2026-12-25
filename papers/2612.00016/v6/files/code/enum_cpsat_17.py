"""17形で合計 ≤UB の Case B の語を、自由区間 [294,294+F) の上で全部列挙する（12/16）。
見つけた語を禁止して解き直し、INFEASIBLE で終われば列挙は完全。末尾は上りだけ（run17 と同じ PAD）。
使い方（recaman/ で）: uv run python code/enum_cpsat_17.py F UB 1回の秒 全体の秒"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import direct_cpsat_17 as D
from ortools.sat.python import cp_model

F, UB, per, total = map(int, sys.argv[1:5])
D.PAD = max(20, F + 10)
head = open(os.path.join(D.ROOT, 'cB_word17s.txt')).read().strip()[:294]
n = 294 + F
m = D.Model(head, n, 15, rel=D.REL(15), ub=UB)
PROJ = int(os.environ.get('PROJ', F))  # 禁止する節は [294,294+PROJ) だけに射影する（尾は同じ頭なら重複とみなす）
free = [(i, m.bit[i]) for i in range(294, 294 + PROJ) if not isinstance(m.bit[i], bool)]
t0 = time.time(); k = 0
while time.time() - t0 < total:
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = min(per, total - (time.time() - t0))
    sv.parameters.num_workers = int(os.environ.get('WORKERS', 8))
    st = sv.Solve(m.md)
    name = sv.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        done = 'すべて列挙した' if name == 'INFEASIBLE' else '時間内に決まらず（列挙は未完）'
        print(f'{name}: {k} 本  {done}  解 {sv.WallTime():.0f}s  計 {time.time()-t0:.0f}s', flush=True)
        break
    w = m.word(sv); k += 1
    print(f'{k}\t{D.score(w, 15)}\t{w[294:n]}\t解 {sv.WallTime():.0f}s', flush=True)
    m.md.AddBoolOr([b.Not() if sv.Value(b) else b for _, b in free])
else:
    print(f'全体の時間切れ: {k} 本（列挙は未完）', flush=True)
