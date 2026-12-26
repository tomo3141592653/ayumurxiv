"""(Q, 順) を全部回す。使い方: python run_all.py <a9|f|b10|q11|C> [K] [bits] [limit秒]。出力は out/<名前>_k<K>/Q…_o….txt。済んだ組は飛ばす"""
import sys, subprocess, itertools, os, hashlib, time
D=os.path.dirname(os.path.abspath(__file__))
CASE={'a9':(-5,'-2,0,1','-1',9),'f':(-5,'-2,-1,0,1','-',12),'b10':(-7,'-3,0,1','-1,-2',10),'q11':(-6,'-2,0,1','-1',11),'C':(-5,'0,1,2','-',14)}
name=sys.argv[1]; LO,REQ,FORB,K=CASE[name]
if len(sys.argv)>2: K=int(sys.argv[2])
bits=sys.argv[3] if len(sys.argv)>3 else '26'; limit=sys.argv[4] if len(sys.argv)>4 else '7200'
binr=os.environ.get('WS',D+'/ws'); req=[int(x) for x in REQ.split(',')]
src=hashlib.sha256(b''.join(open(os.environ.get('SRC',D)+'/'+f,'rb').read() for f in ('ws.cpp','guide.h'))).hexdigest()[:16]
bh=hashlib.sha256(open(binr,'rb').read()).hexdigest()[:16]
H=[h for h in range(LO-1,max(req)-1) if h not in req]
sets=[c for r in range(len(H)+1) for c in itertools.combinations(H,r)]
out=f'{D}/out/{name}_k{K}'; os.makedirs(out,exist_ok=True); t0=time.time(); n=bad=0
for Q in sets:
  for o in (1,2):
    q=','.join(map(str,Q)) or '-'; f=f'{out}/Q{q}_o{o}.txt'; n+=1
    if os.path.exists(f) and ('以上' in open(f).read()): continue
    p=subprocess.run([binr,str(LO),REQ,FORB,q,str(o),str(K),'bits='+bits,'limit='+limit,'path'],capture_output=True,text=True)
    open(f,'w').write(f'版 {bh} {src}\n'+p.stdout+p.stderr)
    if '以上' not in p.stdout: bad+=1
    print(n,'/',len(sets)*2,p.stdout.strip()[:260],flush=True)
print('終わり',name,'K',K,'組',n,'「以上」でない',bad,int(time.time()-t0),'秒')
