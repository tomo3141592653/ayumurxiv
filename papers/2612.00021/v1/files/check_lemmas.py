"""定理 B の補題 3〜6 を、断面 33x32 の数値で見る（T=2t、t は 2.5〜15）。Z4 型と Z3。"""
src=open("two_lines_v2.py").read().split("mode=sys.argv[1]")[0];exec(src)
Ly,H=33,32;Ts=[4.,8.,12.,20.];m=H//2;c=Ly//2   # ev は e^{-4T}e^{TG/2}: t=T/2
y=np.arange(Ly)-c;h=np.arange(H)-m+.5
for N,sw in((4,False),(3,True)):
    G=gen(H,1,sw)
    P=ev(G,st(Ly,H,c,1,float),None,Ts)
    for T,p in zip(Ts,P):
        f=(p+p.transpose(2,3,0,1))/2;n=(p-p.transpose(2,3,0,1))/2;t=T/2;M=f.sum();q=f.sum((2,3))
        m2=2*((q*(y[:,None]**2+h[None]**2)).sum());same=((f*f)[:,m:,:,m:].sum()+(f*f)[:,:m,:,:m].sum())/(f*f).sum()
        print(f"Z{N} t={t:g}: 生存 {M:.4f} 生存*log(t+1) {M*np.log(t+1):.3f}  2次モーメント/(t*生存) {m2/t/M:.2f}  sup*t^2 {f.max()*t*t:.4f}  同じ側 {same:.4f}  奇/偶のノルム比 {np.sqrt((n*n).sum()/(f*f).sum()):.3f} 奇^2*t^3 {(n*n).sum()*t**3:.5f}",flush=True)
