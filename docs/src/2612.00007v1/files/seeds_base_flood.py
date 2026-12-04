"""平水だけ・洪水だけを乱数3通りで回して、波長のばらつきを見る（avg_theorem_check.py の模型）。"""
import json

import avg_theorem_check as M

res = {}
for mode in ("base", "flood"):
    for seed in (1, 2, 3):
        r = M.run(mode, seed=seed)[-1]
        res[f"{mode} seed={seed}"] = r
        print(mode, seed, r, flush=True)
json.dump(res, open("data/seeds_base_flood.json", "w"))
