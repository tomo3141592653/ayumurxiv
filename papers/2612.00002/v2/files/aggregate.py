# 煤の凝集体を作る（Filippov ら 2000 の調整つき粒子–塊の付着）。Rg = a·(N/kf)^(1/Df) を各段で守る
import numpy as np
def make_aggregate(N, Df, kf=1.3, a=1.0, seed=0, tries=2000):
    rng = np.random.default_rng(seed)
    P = [np.zeros(3)]
    rg = lambda n: a * (n / kf) ** (1 / Df)
    while len(P) < N:
        n = len(P); X = np.array(P); com = X.mean(0)
        rgn = np.sqrt(((X - com) ** 2).sum(1).mean()) if n > 1 else 0.0
        G2 = (n + 1) / n * ((n + 1) * rg(n + 1) ** 2 - n * rgn ** 2)
        G = np.sqrt(max(G2, 0.0))
        d = np.linalg.norm(X - com, axis=1)
        cand = np.where(np.abs(d - G) <= 2 * a)[0]
        if len(cand) == 0: cand = np.array([np.argmin(np.abs(d - G))])
        ok = False
        for _ in range(tries):
            j = rng.choice(cand); c = X[j] - com; dc = np.linalg.norm(c)
            # 球 |p|=G と 球 |p-c|=2a の交わりの円（重心を原点に）
            if dc < 1e-12: u = rng.normal(size=3); p = G * u / np.linalg.norm(u)
            else:
                x = (G * G - 4 * a * a + dc * dc) / (2 * dc)
                r2 = G * G - x * x
                if r2 < 0:  # 届かないときは接するだけの位置へ
                    u = rng.normal(size=3); u /= np.linalg.norm(u); p = c + 2 * a * u
                else:
                    e = c / dc; t = rng.normal(size=3); t -= t.dot(e) * e; t /= np.linalg.norm(t)
                    p = x * e + np.sqrt(r2) * t
            q = p + com
            if np.all(np.linalg.norm(X - q, axis=1) >= 2 * a * (1 - 1e-9)):
                P.append(q); ok = True; break
        if not ok: raise RuntimeError(f"置けなかった n={n}")
    X = np.array(P); return X - X.mean(0)
if __name__ == "__main__":
    for Df in (1.8, 2.5, 2.8):
        X = make_aggregate(200, Df, seed=1)
        rg = np.sqrt((X ** 2).sum(1).mean())
        print(Df, "Rg/a", round(rg, 2), "予定", round((200 / 1.3) ** (1 / Df), 2), "最小距離", round(min(np.linalg.norm(X[i] - X[j]) for i in range(200) for j in range(i)), 3))
