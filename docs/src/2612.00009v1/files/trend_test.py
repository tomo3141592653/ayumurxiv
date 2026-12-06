"""群単位（clusters.json）で、砂か否かを年で回帰する（ロジスティック回帰、年は 10 年単位）。1840 年の区切りを先に決めずに傾向を見るため。
  uv run --no-project --with statsmodels python trend_test.py"""
import json
import numpy as np
import statsmodels.api as sm
G = [g for g in json.load(open("clusters.json")) if g["place"] in ("sand", "bush", "mixed")]
y = np.array([1.0 if g["place"] == "sand" else 0.0 for g in G]); x = np.array([(g["y"] - 1850) / 10 for g in G])
m = sm.Logit(y, sm.add_constant(x)).fit(disp=0)
b, se = m.params[1], m.bse[1]
print(f"n={len(G)}  10 年あたりの対数オッズ {b:.3f}（SE {se:.3f}、p={m.pvalues[1]:.1e}）、オッズ比 {np.exp(b):.2f}（95% {np.exp(b-1.96*se):.2f}–{np.exp(b+1.96*se):.2f}）")
for yr in (1800, 1820, 1840, 1860, 1880, 1899):
    p = m.predict([[1, (yr - 1850) / 10]])[0]; print(f"  {yr}: 予測される砂の割合 {p:.2f}")


def fit(G, label):
    y = np.array([1.0 if g["place"] == "sand" else 0.0 for g in G]); x = np.array([(g["y"] - 1850) / 10 for g in G])
    m = sm.Logit(y, sm.add_constant(x)).fit(disp=0)
    b, se = m.params[1], m.bse[1]
    print(f"{label}: n={len(G)}  オッズ比 {np.exp(b):.2f}（95% {np.exp(b-1.96*se):.2f}–{np.exp(b+1.96*se):.2f}、p={m.pvalues[1]:.1e}）  1800 年の予測 {m.predict([[1, -5]])[0]:.2f}")


print("\n感度（併記は上では「砂でない」に数えている）")
fit([g for g in G if g["y"] >= 1800], "1760 年の 1 件を除く")
fit([g for g in G if g["place"] != "mixed"], "併記を除く")
fit([g for g in G if g["y"] >= 1800 and g["place"] != "mixed"], "両方を除く")
