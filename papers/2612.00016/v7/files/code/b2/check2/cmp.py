"""前の版と新しい版の生き残りの一覧を比べる。python3 cmp.py g K 一つの上限秒 合計秒 出力 [最大の|Q|]"""
import subprocess,sys,time
from itertools import combinations
g,K,lim,tot,out=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; mx=int(sys.argv[6]) if len(sys.argv)>6 else 9
H=[h for h in range(-6,g) if not(g and h==0)]; t0=time.time(); f=open(out,'a'); n=same=0; so=sn=no=nn=0; skip=[]
def run(b,q):
    try: o=subprocess.run([b,str(g),K,q,'0','10000000'],capture_output=True,text=True,timeout=lim).stdout.splitlines()
    except subprocess.TimeoutExpired: return None
    return {l for l in o if l.startswith('生き残り')}, int(o[-1].split('節点 ')[1].split()[0])
for r in range(mx+1):
    for c in combinations(H,r):
        q=','.join(map(str,c)) or '-'
        if time.time()-t0>tot: skip.append(q); continue
        a=run('./old',q)
        b=run('./new',q) if a else None
        if not a or not b: skip.append(q); continue
        n+=1; same+=a[0]==b[0]; so+=len(a[0]); sn+=len(b[0]); no+=a[1]; nn+=b[1]
        for l in a[0]-b[0]: f.write(f'OLDONLY {g} {K} {q} {l}\n')
        for l in b[0]-a[0]: f.write(f'NEWONLY {g} {K} {q} {l}\n')
        for l in list(b[0]&a[0])[:3000]: f.write(f'BOTH {g} {K} {q} {l}\n')
print(f'g={g} K={K} 比べた Q {n} 一覧が同じ {same} 生き残り 前 {so} 新 {sn} 節点 前 {no} 新 {nn} 飛ばした {len(skip)}')
