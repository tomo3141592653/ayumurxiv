# ランダムな語（いろいろな長さと上りの確率、谷の多い語）から g=2 の組を集める
import sys,random; sys.path.insert(0,'../back')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv=['g','0']; import guide
R=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 7); out=0; n=0
bl=['+-','++-','+--','+++','---','+','-','--++','+--+--++','---+++','+-+-+-']
while out<6000 and n<400000:
    n+=1; w=''.join(R.choices(bl,[R.random() for _ in bl],k=R.randint(6,40)))
    h=m=0
    for c in w: h+=1 if c=='+' else -1; m=max(m,h)
    w+='+'*(m-h+12); u,k=guide.charges(w)
    T1={u[i] for i in range(len(w)) if k[i]=='d' and w[i+1]=='+'}
    for x in T1:
        if x+2 in T1 and x+1 not in T1 and x-1 not in T1: print(2,x,w,k); out+=1
print(n,out,file=sys.stderr)
