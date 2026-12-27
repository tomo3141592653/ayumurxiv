import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
t=np.linspace(0,12,49); e1,e2=np.array([1,-1,0])/2**.5,np.array([1,1,-2])/6**.5
an=[*np.random.default_rng(1227).uniform(0,np.pi,5)]
def run(a):
    th=np.cos(a[0])*e1+np.sin(a[0])*e2; s="\n".join("%.12f %.12f %.12f"%tuple(x*th) for x in t)
    r=np.loadtxt(subprocess.run(["./kappa3",".75","60",str(a[1])],input=s,capture_output=True,text=True).stdout.splitlines()); return r[:,3]+1j*r[:,4]
with ThreadPoolExecutor(2) as ex: R=list(ex.map(run,[(a,h) for a in an for h in (2.6,2.9)]))
for k in range(5): print(abs(R[2*k]/R[2*k+1]-1).max())
