import sys, os, importlib
shapes=[(1,2,3,4,5,4,3,2,3,2,1),(1,2,1,2,3,4,3,2,1),(1,2,3,4,5,4,3,2,1),(1,2,3,2,3,4,5,4,3,2,1),(1,2,3,4,3,4,5,4,3,2,1,2,1)]
mode=sys.argv[1]
sys.argv=['bc_auto.py','8','9',mode,'--dprime','--gap']
import bc_auto as N
import bc_auto_single_t2 as O
for K in shapes:
    a=N.analyse(K); b=O.analyse(K)
    print(K, a[0] if a else None, b[0] if b else None)
