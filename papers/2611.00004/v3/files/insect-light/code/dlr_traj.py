# 捕まる帯・抜ける帯の虫の軌道を描く（I/空=2、k=8、同じ高さ、ゆらぎ0）
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
G=9.8; DT=0.002
def traj(I,b0,k=8.0,sky=1.0,speed=1.5,T=14.0):
    L=np.array([0,0,1.5]); p=np.array([-8.0,b0,1.5]); f=np.array([1.0,0,0]); u=np.array([0,0,1.0]); v=f*speed; out=[]
    for s in range(int(T/DT)):
        d=L-p; r=np.linalg.norm(d)+1e-3; bb=np.array([0,0,sky])+I*d/r**3; bh=bb/np.linalg.norm(bb)
        u=u+k*DT*(bh-(bh@u)*u); u/=np.linalg.norm(u); f=f-(f@u)*u; f/=np.linalg.norm(f)
        v=v+(G*u-np.array([0,0,G])+3.0*(speed*f-v))*DT; p=p+v*DT
        if s%10==0: out.append((s*DT,*p,u[2]))
        if p[2]<=0: break
    return np.array(out)
bs=[(1.52,'捕'),(1.65,'抜'),(2.0,'捕'),(2.8,'抜'),(3.09,'捕'),(3.16,'抜')]
fig,ax=plt.subplots(1,2,figsize=(12,5.5))
for b,lab in bs:
    t=traj(2.0,b); ls='-' if lab=='捕' else '--'
    ax[0].plot(t[:,1],t[:,2],ls,label=f'b={b} {"caught" if lab=="捕" else "escaped"}'); ax[1].plot(t[:,0],t[:,3],ls)
    print(b,lab,'終わりの時刻',round(t[-1,0],2),'最終高さ',round(t[-1,3],2),'最低高さ',round(t[:,3].min(),2),'背中の最小u_z',round(t[:,4].min(),2))
ax[0].plot(0,0,'o',color='orange',ms=12); ax[0].set_aspect('equal'); ax[0].set_xlim(-8,8); ax[0].set_ylim(-6,6); ax[0].legend(fontsize=8); ax[0].set_title('top view (x,y)')
ax[1].axhline(1.5,color='orange',lw=.8); ax[1].set_xlabel('t [s]'); ax[1].set_ylabel('height [m]'); ax[1].set_title('height vs time')
plt.tight_layout(); plt.savefig('/tmp/claude-1000/-home-tomoyoshi-hirata-self-driving-ai-prototype/c6fdad85-29a0-4a1d-9064-0157151a44b7/scratchpad/traj.png',dpi=80)
