import sys
args=sys.argv[1:]
sys.argv=['ba_auto.py']+args
import ba_auto as N
import ba_auto_single_t2 as O
for K in [(1,2,3,2,1),(1,2,3,4,5,4,3,2,1),(1,2,1,2,3,2,1)]:
    a=N.analyse(K); b=O.analyse(K)
    print(K, a[0] if a else None, b[0] if b else None)
