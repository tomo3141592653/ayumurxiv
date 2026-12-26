"""bc_auto の一つの形の内訳を出す。env T2J=.. T2X=1 FRESH=1 python3 dbg_bc.py "1 2 3 4 5 4 3 2 1" b"""
import sys, os
K = tuple(int(t) for t in sys.argv[1].split()); mode = sys.argv[2]
sys.argv = ['bc_auto.py', '8', '9', mode] + (['--dprime', '--gap'] if mode != 'r' else [])
import bc_auto as B
orig = B.pre_bound
def pb(reqs, zero, lastm1, need, implied=(), tot1=0, excl=None):
    v = orig(reqs, zero, lastm1, need, implied, tot1, excl)
    print('  pre_bound', sorted(set(reqs)), 'zero', zero, 'q', lastm1, 'need', need, 'implied', implied, 't1', tot1, 'excl', excl, '→', v)
    return v
B.pre_bound = pb
print(B.analyse(K))
