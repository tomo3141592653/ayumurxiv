"""|Q|=2,3 の (a9) で、目標を 12 まで上げて初めて道が出る値を、元の実行ファイル（last2/back/hs5。ソースは読まず、動かすだけ）と比べる。
出力: out/cmp_bin.txt。1 本 400 秒まで、1 本ずつ"""
import subprocess, itertools, re
K=12; H=[-6,-5,-4,-3,-1]; ok=diff=cut=0
def val(cmd,cwd):
    try: s=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=400).stdout
    except subprocess.TimeoutExpired: return None,0
    m=re.search(r'値=(\d+)',s); n=re.search(r'(?:REQ=\S+ .*)節点 (\d+)',s); n=int(n[1]) if n else 0
    if m: return int(m[1]),n
    return (K,n) if f'下限 {K} 以上' in s else (None,n)
for r in (2,3):
    for c in itertools.combinations(H,r):
        for o in ('1','2'):
            q=','.join(map(str,c))
            a,na=val(['./ws_v4','-5','-2,0,1','-1',q,o,str(K),'bits=25'],'.')
            b,nb=val(['./hs5','-2,0,1','-1',str(K),q,o,'0.5','19' if r<3 else '17','9','v'],'../last2/back')
            s='時間切れ' if a is None or b is None else '同じ' if a==b else '違う'
            ok+=s=='同じ'; diff+=s=='違う'; cut+=s=='時間切れ'
            f=lambda v:'-' if v is None else f'{v} 以上' if v==K else f'値 {v}'
            print(f'Q={{{q}}} 順{o} こちら {f(a)}（節点 {na:,}） 元 {f(b)}（節点 {nb:,}） {s}',flush=True)
print('終わり 同じ',ok,'違う',diff,'時間切れ',cut)
