"""ladder_ilp を、これまでの解き方（HiGHS、presolve あり）と CP-SAT（整数で厳密）で解き比べ、食い違う例を探す。
HiGHS が大きく出す（unsafe: 閉じたと誤る）か小さく出す（安全側）かを数える。
12/9: HiGHS は big-M の行で、presolve の有無どちらでも「最適」と言いながら本当の最小を取りこぼした。
python seed trials mode   mode: plain（fresh のみ）/ old（lemB 既定）/ gen（LEMBG）"""
import os, random, sys
import ladder_ilp
seed, trials, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
random.seed(seed); hi_ = lo_ = 0
for t in range(trials):
    r = random.randint(1, 3)
    reqs = [(random.randint(2, 5), random.randint(-8, 30)) for _ in range(r)]
    if random.random() < 0.3: reqs[-1] = reqs[-1] + ('ge',)
    zero = tuple(h for h in range(1, 6) if random.random() < 0.3)
    H = random.choice([5, 7])
    lb = None if mode == 'plain' else dict(c2=random.randint(0, 4), l3=True, gen=(mode == 'gen'))
    out = []
    for sv in ('highs', 'cpsat'):
        ladder_ilp._SOLVER = sv
        out.append(ladder_ilp.solve(reqs, zero, H=H, fresh=True, lemB=lb)[0])
    if out[0] != out[1]:
        if (out[0] or 0) > (out[1] or 0): hi_ += 1
        else: lo_ += 1
        print('食い違い', reqs, zero, 'H', H, lb, 'HiGHS', out[0], 'CP-SAT', out[1], flush=True)
print(mode, '試行', trials, 'HiGHS が大きい（危ない側）', hi_, 'HiGHS が小さい', lo_, flush=True)
