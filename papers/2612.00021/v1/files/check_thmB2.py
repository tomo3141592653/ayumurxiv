import sys;src=open("two_lines_v2.py").read().split("mode=sys.argv[1]")[0];exec(src)
from scipy.special import iv
t=1.5;Ly,H=17,16;G=gen(H,1,False);p=(ev(G,st(Ly,H,8,1,float),None,[2*t])[0]-ev(G,st(Ly,H,8,-1,float),None,[2*t])[0])
print("(2) 奇成分 計算 %.8e 式 %.8e"%((p*p).sum()*np.exp(16*t),2*iv(0,4*t)**2*(iv(0,4*t)**2-iv(1,4*t)**2)))
for N,Ly,H,R in((3,3,2,1),(3,5,4,1),(3,9,8,1),(3,9,8,2),(3,17,16,6),(4,9,8,2)):
    c=Ly//2;Y=np.arange(Ly);print(f"(3) Z{N} 断面{Ly}x{H} R={R}: ",*["T=%g:%+.4f"%x for x in zip([8.,12,16,20],D(N,Ly,H,[8.,12,16,20],(Y==c-R)*1,(abs(Y-c)<=R)*1,N==3))],flush=True)
