import math,sys
D='dl_cant/'  # arXiv:2601.04102v1 の付属 <k>_observed_summands.tsv を <k>.tsv の名で置いたフォルダ（リポジトリには入れない）
def load(k):
    out={}
    for line in open(D+k+'.tsv'):
        a=line.split()
        if not a: continue
        n=int(a[0]); pairs=[(int(a[i]),int(a[i+1])) for i in range(1,len(a),2)]
        tot=sum(c for m,c in pairs); s=sum(m*c for m,c in pairs)
        out[n]=(s,tot)
    return out
K=['7_1','7_2','7_3','7_4','7_5','7_6','7_7']; L={k:load(k) for k in K+['3_1','4_1']}
ns=sorted(L['7_1'])
print('n       '+' '.join('%6s'%k for k in K[1:]),' (ln λ71/λk)   counts of 7_1')
for n in ns:
    s1=L['7_1'][n][0]
    print('%9d '%n+' '.join('%+6.2f'%math.log(s1/L[k][n][0]) if L[k][n][0] else '   inf' for k in K[1:]), s1)
IDm={'7_1':9.88,'7_2':9.10,'7_3':9.25,'7_4':9.74,'7_5':8.82,'7_6':8.64,'7_7':9.45}
RP={'7_1':61.4067,'7_2':63.8556,'7_3':63.9285,'7_4':64.2687,'7_5':65.2560,'7_6':65.6924,'7_7':65.6086}
for nmin in [2**16,2**20,2**23]:
    print('\npooled n >= %d: ln(C_k/C_7_1) = ln(Σλ71/Σλk)  ± Poisson   | two-term  rope-only  ideal-only'%nmin)
    S={k:sum(L[k][n][0] for n in ns if n>=nmin) for k in K}
    for k in K[1:]:
        v=math.log(S['7_1']/S[k]); e=math.sqrt(1/S['7_1']+1/S[k])
        print('%s %+.3f ± %.3f   | %+.2f  %+.2f  %+.2f'%(k,v,e,IDm[k]-IDm['7_1']+0.1876*(RP[k]-RP['7_1']),0.323*(RP[k]-RP['7_1']),IDm[k]-IDm['7_1']))
