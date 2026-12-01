# 黒体の放射で、紫外（300-400nm）が 300-700nm のうち何割か。白熱灯 2700K・ハロゲン 3000K・太陽 5800K で比べる
import numpy as np
h,c,k=6.626e-34,2.998e8,1.381e-23
lam=np.linspace(300e-9,700e-9,4001)
for T in (2700,3000,5800):
    B=1/lam**5/(np.exp(h*c/(lam*k*T))-1)
    uv=np.trapezoid(B[lam<=400e-9],lam[lam<=400e-9]); tot=np.trapezoid(B,lam)
    bl=np.trapezoid(B[(lam>400e-9)&(lam<=500e-9)],lam[(lam>400e-9)&(lam<=500e-9)])
    print(f"T={T}K: 300-400nm {uv/tot*100:.2f}%  400-500nm {bl/tot*100:.1f}%")
