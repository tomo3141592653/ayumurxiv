"""Isotropic Z_4 with weights w=(1,z,rho*z,z), z=1/5, on the strip and regions of iso_z4.py (integer arithmetic), charge 2 (and 1).
rho=1/5 is the Wilson action, rho=1 the four-state Potts action."""
import sys, mpmath
from fractions import Fraction as F
from math import lcm
from iso_z4 import run
z=F(1,5)
for rho in map(F,sys.argv[2:] or ["1/5","1/2","9/10","1","11/10"]):
    h=[1+2*z+rho*z,1-rho*z,1-2*z+rho*z,1-rho*z];m=lcm(*[x.denominator for x in h]);h=[int(x*m) for x in h]
    for d in map(int,sys.argv[1].split(',')):
        print(f"rho={rho} d={d}:",*[f"charge {q} D'={mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,5)}" for q in(1,2) for D in[run(4,h,3,d,1,q)]],flush=True)
