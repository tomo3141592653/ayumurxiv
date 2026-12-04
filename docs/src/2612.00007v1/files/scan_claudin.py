"""claudin_lsa の成長率を波数で走査して data/ に保存する。"""
import json, sys, time
import numpy as np
import claudin_lsa as C

def scan(ratio, Rd, beta_nu=1e3, xs=None, etaH=10.0):
    xs = np.logspace(-6, -0.5, 45) if xs is None else xs
    out = []
    for x in xs:
        try:
            F0, sol = C.solve_bvp_version(x, Rd=Rd, beta_nu=beta_nu, alpha_over_ustar=ratio, n=400, tol=1e-5, etaH=etaH)
            out.append({"x": x, "ReF0": F0.real, "ImF0": F0.imag, "status": int(sol.status)})
        except Exception as e:
            out.append({"x": x, "error": str(e)})
    return out

if __name__ == "__main__":
    res = {}
    for ratio in (1e-6, 1.0):
        for Rd in (0.1, 10.0):
            t = time.time()
            res[f"ratio={ratio:g},Rd={Rd:g}"] = scan(ratio, Rd)
            print(ratio, Rd, f"{time.time()-t:.0f}s", flush=True)
    json.dump(res, open("data/claudin_scan_v1.json", "w"), indent=1)
