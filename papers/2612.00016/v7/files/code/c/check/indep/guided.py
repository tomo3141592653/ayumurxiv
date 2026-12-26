"""hs_h1 の最小の道（hs_paths.txt）を、こちらの探索に「なぞらせる」。各道について、
文章どおり（変種なし）で通るか、通らなければどの変種（B/S/J）を足すと通るかと、そのときの値を出す。"""
import subprocess, itertools, os, sys
here = os.path.dirname(os.path.abspath(__file__))
rows = [l.split(None, 4) for l in open(os.path.join(here, "hs_paths.txt")) if l.strip() and not l.startswith("#")]
def run(req, q, o, path, fl):
    cmd = f"ulimit -v 1000000; timeout 120 ./indep {req} - {q} {o} 13 60 10 60 8 t{fl} 20"
    r = subprocess.run(["bash", "-c", cmd], cwd=here, env=dict(os.environ, GUIDE=path), capture_output=True, text=True)
    out = r.stdout.strip()
    if "値" not in out: return None, "失敗 " + r.stderr[-200:]
    v = out.split("値 ")[1].split()[0]
    return (None if "以上" in out else int(v)), out
for req, q, o, hv, path in rows:
    res = []
    for fl in ["", "B", "S", "J", "BS", "BJ", "SJ", "BSJ"]:
        v, out = run(req, q, o, path, fl)
        if v is not None:
            res.append((fl or "なし", v)); break
    print(f"REQ={req} Q={q} 順{o} hs={hv} | 通る最小の変種: {res[0][0] if res else '通らない'} 値 {res[0][1] if res else '-'}", flush=True)
