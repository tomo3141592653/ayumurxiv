"""min_words.txt の語の範囲（an*/ と手元の語）で、x−1 ∈ T_1 かどうかを分けて (B_2) の左辺の最小を出す"""
from common import *
b={}
ws = dict.fromkeys(corpus())
for f in glob.glob(os.path.join(HERE,"an*","*.txt")):
    for l in open(f):
        p=l.split()
        if len(p)==4: ws[p[3]]=None
for w in ws:
    T=None
    for s,Q,mid,x in pairs(w):
        if mid: continue
        if T is None: T=full(w)[6]
        k=(x-1 in T)
        if k not in b or s<b[k][0]: b[k]=(s,sorted(Q),x,w)
for k in b: print("x−1 ∈ T_1:",k,b[k])
