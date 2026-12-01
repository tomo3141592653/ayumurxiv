import numpy as np, miepython
m = 1.95 - 0.79j   # miepython は虚部を負で書く
lams = np.array([450., 550., 650.])
print("d(nm)  吸収/体積 450:550:650(550=1)   散乱/体積 450:550:650(550=1)   散乱/吸収@550")
for d in [20, 40, 60, 80, 120, 160, 200, 300, 400]:
    x = np.pi * d / lams
    qe, qs, qb, g = miepython.mie(m, x)
    qa = qe - qs
    # 体積あたり: Q * (pi r^2) / (4/3 pi r^3) ∝ Q / d
    A = qa / d; Sc = qs / d
    print(f"{d:4d}  {A[0]/A[1]:.2f} : 1 : {A[2]/A[1]:.2f}        {Sc[0]/Sc[1]:.2f} : 1 : {Sc[2]/Sc[1]:.2f}        {Sc[1]/A[1]:.3f}")
