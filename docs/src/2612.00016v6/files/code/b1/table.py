"""焼きなましの出力（an1・anO・anR）と seeds_corpus.txt の語を Python で採点し直し、(順序, Q) ごとの最小の語の表 min_words.txt を作る。
C の採点（anneal_b1）との突き合わせも兼ねる: 出力の行の値・Q・x が一致するか"""
from common import *
from multiprocessing import Pool
def f(t):
    w,claims=t; P=pairs(w); return w,P,[c for c in claims if c not in {(s,Q,x) for s,Q,r,x in P}]
if __name__=="__main__":
    ws={}
    for l in open(os.path.join(HERE,"seeds_corpus.txt")): ws.setdefault(l.strip(),[])
    m=0
    for g in glob.glob(os.path.join(HERE,"an*","Q*.txt")):
        for l in open(g):
            p=l.split()
            if len(p)==4 and p[1].startswith("Q="): m+=1; ws.setdefault(p[3],[]).append((int(p[0]),frozenset(int(a) for a in p[1][2:].split(",") if a),int(p[2][2:])))
    best={}; n=Counter(); bad=0
    with Pool(2) as pool:
        for w,P,b in pool.imap_unordered(f,ws.items(),32):
            b=[c for c in b if c[0]<59]; bad+=len(b)  # C は 59 以上の値を丸める
            for s,Q,r,x in P:
                n[r]+=1; k=(r,tuple(sorted(Q))); assert s>=8,(s,k,x,w)
                if k not in best or (s,len(w))<(best[k][0],len(best[k][2])): best[k]=(s,x,w)
    with open(os.path.join(HERE,"min_words.txt"),"w") as o:
        o.write(f"# 語 {len(ws)}、組 {dict(n)}。順序（M: d_x < f_(x+2) < d_y、O: d_x < d_y < f_(x+2)、R: d_y < d_x）と Q = T_2 ∩ [x−6, x−1] − x ごとの Σ_(x−5)^x c′ の最小と、その語（後ろに上りを足す前）\n")
        for k in sorted(best,key=lambda k:(best[k][0],len(k[1]),k)): o.write(f"{best[k][0]}\t{k[0]}\tQ={{{','.join(map(str,k[1]))}}}\tx={best[k][1]}\t{best[k][2]}\n")
    print("語",len(ws),"組",dict(n),"場合",len(best),"C の行",m,"不一致",bad)
