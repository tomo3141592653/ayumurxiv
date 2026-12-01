# 同じ明るさ（ルーメン）にそろえた光源ごとに、虫の3種の視細胞（紫外350・青440・緑530nm）が受ける光の量を比べる
# 視細胞の感度は Govardovskii 2000 の A1 視物質の型（α帯のみ）。人の明るさ V(λ) はガウス近似（ピーク555、幅は 1931 曲線に合わせた非対称）。
# LED のスペクトルは青色 LED（ガウス）＋黄色蛍光体（広いガウス）の重ね合わせの模型。実物の測定値ではない
import numpy as np
h,c,k=6.626e-34,2.998e8,1.381e-23
lam=np.arange(300,781,1.0)
def gov(lmax):  # Govardovskii α帯
    x=lmax/lam; A,a,B,b,C,cc=69.7,0.8795+0.0459*np.exp(-(lmax-300)**2/11940),28,0.922,-14.9,1.104
    return 1/(np.exp(A*(a-x))+np.exp(B*(b-x))+np.exp(C*(cc-x))+0.674)
def V(l):  # 人の明所視の近似
    s=np.where(l<555,37,45); return np.exp(-0.5*((l-555)/s)**2)
def bb(T): l=lam*1e-9; return 1/l**5/(np.exp(h*c/(l*k*T))-1)
def led(blue_frac):
    b=np.exp(-0.5*((lam-450)/10)**2); p=np.exp(-0.5*((lam-570)/55)**2)
    return blue_frac*b/b.sum()+(1-blue_frac)*p/p.sum()
src={"白熱灯2700K":bb(2700),"ハロゲン3000K":bb(3000),"暖色LED(青15%)":led(0.15),"寒色LED(青35%)":led(0.35),"UV-LED395":np.exp(-0.5*((lam-395)/7)**2)}
R={"紫外350":gov(350),"青440":gov(440),"緑530":gov(530)}
base=None
print("同じ明るさ（V(λ)での積分=1）にそろえたときの各視細胞の受ける量（白熱灯=1）")
rows={}
for nm,S in src.items():
    S=S/np.trapezoid(S*V(lam),lam); rows[nm]={r:np.trapezoid(S*R[r],lam) for r in R}
for nm,v in rows.items():
    print(f"{nm:14s} "+"  ".join(f"{r}:{v[r]/rows['白熱灯2700K'][r]:8.3g}" for r in R))
