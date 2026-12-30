"""Refine a known bracket lo < r_* <= hi with the refinement stage of rstar.py, skipping its numerical scan.
usage: python rstar_refine.py Lx Ly D lo hi"""
import sys
Lx, Ly, D, lo, hi = sys.argv[1:6]
sys.argv = ['rstar.py', Lx, Ly, D]
src = open(__file__.replace('rstar_refine.py', 'rstar.py')).read()
head = src.split("cand = proved_above")[0]
tail = src.split("# ---- refine")[1]
exec(head)
from fractions import Fraction as Fr
r_low = float(lo); c = Fr(hi)
exec("# ---- refine" + tail)
