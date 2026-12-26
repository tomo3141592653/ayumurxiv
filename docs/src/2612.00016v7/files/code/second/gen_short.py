"""長さ N 以下の全部の語（順に列挙）を書く。上りの足し足しは要らないので、なぞりの位置が出る語だけ ws 側で拾う"""
import sys, itertools
N=int(sys.argv[1])
for n in range(12,N+1):
    for w in itertools.product('+-',repeat=n): print(''.join(w))
