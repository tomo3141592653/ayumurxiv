# words with x-1, x, x+g in T_1 (x+1 not, g=2..4): collect from files, then mutate. python mutL1.py N out files...
import sys,random
from cex import ana,up
r=random.Random(7); N=int(sys.argv[1]); H={2:[],3:[],4:[]}
def hit(w):
    T=ana(up(w))[3]
    return [g for x in T for g in (2,3,4) if x-1 in T and x+g in T and not any(x+i in T for i in range(1,g))]
def mut(w):
    w=list(w)
    for _ in range(r.randint(1,3)):
        i=r.randrange(len(w)); k=r.random()
        if k<.4: w[i:i]=list(r.choice(['+-','-+','--++','++--','-','+']))
        elif k<.6: del w[i:i+r.randint(1,2)]
        elif k<.8: w[i]='+' if w[i]=='-' else '-'
        else: w[i:i]=w[i:i+r.randint(2,14)]
    return ''.join(w)
out=open(sys.argv[2],'w'); n=0
for f in sys.argv[3:]:
    for l in open(f):
        w=l.split('\t')[-1].strip()
        if not w or set(w)-set('+-') or len(w)>260: continue
        n+=1
        if n>12000: break
        for g in set(hit(w)): H[g].append(w); out.write(w+'\n')
print({g:len(v) for g,v in H.items()})
while N>0:
    for g in H:
        if not H[g]: continue
        w=mut(r.choice(H[g])); N-=1
        h=hit(w) if len(w)<=260 else []
        if g in h: H[g].append(w); out.write(w+'\n')
print({g:len(v) for g,v in H.items()})
