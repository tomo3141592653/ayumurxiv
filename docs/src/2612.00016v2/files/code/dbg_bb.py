import sys
sys.argv=['bc_auto.py','8','9','b','--dprime','--gap']
import bc_auto as B
orig=B.pre_bound
def pb(reqs, zero, lastm1, need, implied=(), tot1=0):
    v=orig(reqs, zero, lastm1, need, implied, tot1)
    if v < need: print('   pre', sorted(set(reqs)), 'zero',zero,'last',lastm1,'tot1',tot1,'impl',implied,'->',v,'need',need)
    return v
B.pre_bound=pb
for s in sys.stdin.read().split('\n'):
    if not s.strip(): continue
    K=tuple(int(v) for v in s.split()); print(K, B.analyse(K))
