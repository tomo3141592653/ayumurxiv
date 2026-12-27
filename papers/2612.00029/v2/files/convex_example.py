"""Section 7: all four regions convex, and D < 0 at order lambda.

Ellipse with half-axes 1 and 0.1; two outward layers eps*cos^4 of half-width w (in the parameter phi) added along the
normal at phi = 0 (tip) and phi = 0.8 (side).  D from the exact double integral (4), in units of lambda/16 pi^2,
with 50 digits (the result is a difference of nearly equal numbers).  The minimum curvature on the layers is printed;
it is positive when the deformed curves are convex.
"""
import mpmath as mp
mp.mp.dps=50
b=mp.mpf('0.1'); n=30
import numpy as np
def gl(n):
    xs,ws=[],[]
    for i in range(n):
        x=mp.cos(mp.pi*(i+mp.mpf(3)/4)/(n+mp.mpf(1)/2))
        for _ in range(8):
            p0,p1=mp.mpf(1),x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            d=n*(x*p1-p0)/(x*x-1); x-=p1/d
        xs.append(x); ws.append(2/((1-x*x)*d*d))
    return xs,ws
X,W=gl(n)
def pt(phi,phi0,w,e):
    u=phi-phi0; c=mp.cos(mp.pi*u/(2*w)); s=mp.sin(mp.pi*u/(2*w)); k=mp.pi/(2*w)
    p=e*c**4; dp=-4*e*k*c**3*s; ddp=e*k*k*(12*c**2*s**2-4*c**4)
    C,S=mp.cos(phi),mp.sin(phi); L=mp.sqrt(S*S+b*b*C*C)
    dL=(1-b*b)*S*C/L
    nx,ny=b*C/L,S/L
    dnx=-b*S/L-b*C*dL/L**2; dny=C/L-S*dL/L**2
    return (C+p*nx,b*S+p*ny,-S+dp*nx+p*dnx,b*C+dp*ny+p*dny)
def curv_min(phi0,w,e):
    m=mp.inf
    for i in range(1,80):
        ph=phi0-w+2*w*mp.mpf(i)/80
        f=lambda t,j: pt(t,phi0,w,e)[j]
        x1,y1=f(ph,2),f(ph,3); h=mp.mpf(10)**-15
        x2=(f(ph+h,2)-f(ph-h,2))/(2*h); y2=(f(ph+h,3)-f(ph-h,3))/(2*h)
        m=min(m,(x1*y2-y1*x2)/mp.sqrt(x1*x1+y1*y1)**3)
    return m
def D(pa,wa,pb,wb,e):
    A=[[pt(pa+wa*x,pa,wa,z) for x in X] for z in (0,e)]
    B=[[pt(pb+wb*x,pb,wb,z) for x in X] for z in (0,e)]
    F=lambda P,Q:(mp.sqrt(P[2]**2+P[3]**2)*mp.sqrt(Q[2]**2+Q[3]**2)-P[2]*Q[2]-P[3]*Q[3])/((P[0]-Q[0])**2+(P[1]-Q[1])**2)
    t=mp.mpf(0)
    for i in range(n):
        for j in range(n):
            t+=W[i]*W[j]*(F(A[1][i],B[1][j])-F(A[1][i],B[0][j])-F(A[0][i],B[1][j])+F(A[0][i],B[0][j]))
    return 2*wa*wb*t
if __name__ == "__main__":
    pb = mp.mpf("0.8")
    print("half-width  thickness   D/eps^2      min curvature on the layers")
    for ws in ("0.04", "0.1"):
        w = mp.mpf(ws)
        for ex in (4, 5, 6):
            e = mp.mpf(10) ** -ex
            d = D(mp.mpf(0), w, pb, w, e) / e**2
            print(f"  {ws:>5}      1e-{ex}     {mp.nstr(d, 6):>10}   {mp.nstr(min(curv_min(mp.mpf(0), w, e), curv_min(pb, w, e)), 4)}")
