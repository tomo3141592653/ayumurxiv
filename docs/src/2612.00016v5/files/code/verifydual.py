"""localdual の証明書（重み y）を、長い乱択の送り手集合 S で独立に確かめる:
 各高さの被覆 Σ y（その高さを含む不等式）≤ 1、全体 Σ y·v ≥ 2|S|。python3 verifydual.py file.json"""
import sys, json, random
d=json.load(open(sys.argv[1])); R=d['R']; offs=d['offs']; INEQ=d['ineq']; y=d['y']
name2k={iq[0]:k for k,iq in enumerate(INEQ)}
worst_cov=0; worst_ratio=10
for trial in range(3000):
    N=random.choice([20,60,200]); dens=random.random()
    S=set(k for k in range(N) if random.random()<dens) or {0}
    cov={}; tot=0
    for x in S:
        p=0
        for j,o in enumerate(offs):
            if x+o in S: p|=1<<j
        for k,(nm,lo,hi,v,req) in enumerate(INEQ):
            key=f'{p}:{nm}'
            if key in y:
                assert all(x+o in S for o in req), (key,x)
                for h in range(x+lo,x+hi+1): cov[h]=cov.get(h,0)+y[key]
                tot+=y[key]*v
    worst_cov=max(worst_cov,max(cov.values()) if cov else 0)
    # 区間の外にはみ出さないか
    assert min(cov)>=min(S)-5 and max(cov)<=max(S)-1, (min(cov),max(cov),min(S),max(S))
    worst_ratio=min(worst_ratio,tot/len(S))
print('最大の被覆',round(worst_cov,6),'送り手あたりの最小',round(worst_ratio,4))
