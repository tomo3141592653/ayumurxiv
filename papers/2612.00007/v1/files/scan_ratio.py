"""α/u* を振って成長率を走査する（H3 用の表）。並列3本。→ data/claudin_scan_ratio.json"""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import claudin_lsa as C

RATIOS = [1e-6, 1e-5, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 1e-1, 1.0]
XS = np.logspace(-4, -1.7, 24)
RD = 1.0

def one(args):
    ratio, x = args
    try:
        F0, sol = C.solve_bvp_version(x, Rd=RD, alpha_over_ustar=ratio, n=400, tol=1e-5)
        return {"ratio": ratio, "x": x, "ReF0": F0.real, "ImF0": F0.imag, "status": int(sol.status)}
    except Exception as e:
        return {"ratio": ratio, "x": x, "error": str(e)}

if __name__ == "__main__":
    jobs = [(r, x) for r in RATIOS for x in XS]
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(one, jobs))
    json.dump({"Rd": RD, "beta_nu": 1e3, "rows": res}, open("data/claudin_scan_ratio.json", "w"), indent=1)
    print("done", sum("error" in r for r in res), "errors")
