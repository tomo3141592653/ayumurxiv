"""等方な Z6 の電荷3（Wilson 作用、z=e^{-β/2}、w=(1,z,z^3,z^4,z^3,z)）を、iso_z4.py と同じ領域で。倍精度では差が埋もれるので整数。"""
import sys;from iso_z4 import run;from fractions import Fraction as F;import mpmath
z=F(1,int(sys.argv[2]));w=[1,z,z**3,z**4,z**3,z];c=[2,1,-1,-2,-1,1]
h=[sum(w[f]*c[s*f%6] for f in range(6)) for s in range(6)];m=1
for x in h:m=mpmath.libmp.libintmath.ilcm(m,x.denominator) if hasattr(mpmath.libmp.libintmath,'ilcm') else __import__('math').lcm(m,x.denominator)
h=[int(x*m) for x in h]
for d in map(int,sys.argv[1].split(',')):
    D=run(6,h,3,d,1,int(sys.argv[3]));print(f"Z6 z=1/{sys.argv[2]} d={d} 電荷{sys.argv[3]}: D={mpmath.nstr(mpmath.mpf(D.numerator)/D.denominator,5)}",flush=True)
