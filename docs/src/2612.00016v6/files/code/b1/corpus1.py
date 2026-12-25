"""手元の語から x, x+1 ∈ T_1、x−1 ∉ T_1 の組を持つものを集めて seeds_corpus.txt に書き、順序と Q ごとの最小を出す"""
from common import *
from multiprocessing import Pool
def f(w):
    try: return w,pairs(w)
    except Exception as e: return w,[]
if __name__=="__main__":
    ws=sorted(corpus()); best={}; o=open(os.path.join(HERE,"seeds_corpus.txt"),"w"); n=k=0
    with Pool(2) as p:
        for w,P in p.imap_unordered(f,ws,64):
            if P and len(w)<=600: o.write(w+"\n"); k+=1
            for s,Q,r,x in P:
                n+=1; key=(tuple(sorted(Q)),r)
                if key not in best or s<best[key][0]: best[key]=(s,x,w)
    print(len(ws),"語",k,"語に組",n)
    for a in sorted(best,key=lambda a:best[a][0])[:25]: print(best[a][0],a[1],a[0],best[a][1],best[a][2][:150])
