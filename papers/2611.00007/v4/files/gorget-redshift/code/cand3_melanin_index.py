"""候補3: メラニンの屈折率の実部をずらして、喉の模型の山が実測（約640〜660nm、雑種600nm）まで下がるか。
メラニン n = A + 23700/λ²（A を 1.648 から下げる）。吸収はそのまま。空気層の空気の割合 fa=0.8。
"""
import numpy as np, table2_model as m
lams = np.arange(400, 1001, 2.0)
emp = {'branickii': 640, 'gularis': 655, 'hybrid': 600}   # 図1・図4e から目で読んだ値（±10nm）
base = m.n_mel
for A in (1.648, 1.55, 1.45, 1.35, 1.25, 1.15, 1.05):
    m.n_mel = lambda l, A=A: A + 23700/l**2 - 1j*0.56*np.exp(-l/270)
    row = []
    for sp in ('branickii', 'hybrid', 'gularis'):
        R = m.refl(lams, m.stack(*m.T2[(sp, 'gorget')], fa=0.8))
        row.append(f'{sp} {lams[np.argmax(R)]:.0f}')
    Rc = m.refl(lams, m.stack(*m.T2[('branickii', 'crown')], fa=0.8))
    print(f'A={A:.3f} (n@600={A+23700/600**2:.2f}): ' + '  '.join(row) + f'  | branickii crown {lams[np.argmax(Rc)]:.0f}')
m.n_mel = base
