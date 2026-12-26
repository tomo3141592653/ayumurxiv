"""back1 が印字した生き残りに整数解（深い束の 0 ≤ B ≤ j(j−1)/2 も入れる）があるかを、箱の中の総当たりで調べる。
使い方: python3 intsurv.py 出力…  → 整数解のある行と、その解の数・例。箱に上限が無い変数は上限不明として「不明」に入れる"""
import sys,re
def parse(l):
    head,rest=l.split('|',1); z=re.findall(r'z(\d+)∈\[(-?\d+),(-?\d+)\]',rest)
    lo=[int(a[1]) for a in z]; hi=[int(a[2]) for a in z]
    eq=[(int(re.match(r'\s*(-?\d+)',e)[1]),{int(i):int(k) for k,i in re.findall(r'([+-]\d+)z(\d+)',e)}) for e in rest.split('|')[1:]]
    nd=head.count('[~]'); return head,lo,hi,eq,nd
def deepvars(head,n): # 印字の順に変数が作られる: 深い束は出た順に (j,B) の2つ。前の変数の数は、後ろから数えて決める
    toks=head.split()[2:]; left=[]; cnt=0
    for t in reversed(toks):
        if t=='[~]': cnt+=2; left.append(n-cnt)
        elif re.match(r'\^|[xy]',t): break
    return left[::-1]
def solve(lo,hi,eq,dv,lim=5):
    out=[]; n=len(lo)
    def rec(i,v):
        if len(out)>=lim: return
        if i==n: out.append(tuple(v)); return
        for x in range(lo[i],hi[i]+1):
            v.append(x); ok=True
            if i-1 in dv and x>v[i-1]*(v[i-1]-1)//2: v.pop(); break
            for c,co in eq:
                a=b=c+sum(k*v[j] for j,k in co.items() if j<=i)
                for j,k in co.items():
                    if j>i: a+=min(k*lo[j],k*hi[j]); b+=max(k*lo[j],k*hi[j])
                if not a<=0<=b: ok=False;break
            if ok: rec(i+1,v)
            v.pop()
    rec(0,[]); return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        ls=sorted({l.strip() for l in open(f) if l.startswith('生き残り cost') and '∈' in l}); n0=0; unk=0; good=[]
        for l in ls:
            h,lo,hi,eq,nd=parse(l)
            if any(b<a for a,b in zip(lo,hi)): unk+=1; print('上限なし',l[:200]); continue
            s=solve(lo,hi,eq,deepvars(h,len(lo)))
            if s: good.append((h,s))
            else: n0+=1
        print(f'{f}: 別の行 {len(ls)}、整数解なし {n0}、あり {len(good)}、不明 {unk}')
        for h,s in good: print('  ',h.strip(),'| 解',len(s),'例',s[0])
