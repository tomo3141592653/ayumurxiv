"""v18_k_table.py のふるいと独立な突き合わせ: 行_k(b) = Σ_{1≤u≤b/K} W_{min(k,β(u))}(⌊b/u⌋)/u を定義どおりに足す。
小さい b は有理数で厳密に、大きい b は math.fsum（浮動小数、突き合わせ用で証明には使わない）。
使い方: python v18_k_table_naive.py b1,b2,...   （KT_TABLE で表のファイル）"""
import sys, os, math
from fractions import Fraction as Fr
K=4; D_W=1<<30; PR=[2,3,5,7]
def beta(u):
    for i,p in enumerate(PR):
        if u%p==0: return i
    return 4
m=[{} for _ in range(5)]
for l in open(os.environ.get('KT_TABLE','v18_k_table_K4.txt')):
    if l.startswith('#') or not l.strip(): continue
    k,q,v=map(int,l.split()); m[k][q]=v
Q=max(max(d) for d in m)
for b in map(int,sys.argv[1].split(',')):
    out=[]
    for k in range(5):
        if b<=20000:
            r=sum(Fr(m[min(k,beta(u))].get(b//u,0),u) for u in range(1,b//K+1)); out.append(f"{float(r/D_W):.15f} (exact ≥ 1: {r>=D_W})")
        else:
            r=math.fsum(m[min(k,beta(u))].get(b//u,0)/u for u in range(max(1,b//(Q+1)),b//K+1)); out.append(f"{r/D_W:.15f}")
    print(b,out,flush=True)
