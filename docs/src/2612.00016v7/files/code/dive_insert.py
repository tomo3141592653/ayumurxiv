"""(C) Case B fxpre の語に「深く潜って戻る」部品（'-'*k + '+'*k）を差し込み、帯の単位の合計が下がるかを総当たりで見る。
採点は anneal_b1case_fx を iters=1 で呼ぶ（不足の最大 = 16 − 最小の和、-100 は枠の外）。
python3 dive_insert.py 語ファイル 最大の深さ"""
import subprocess, sys, os, re
env = dict(os.environ, GRP='1,2', SA='-5', SB='-1', NEED='16', CASE='J', ORD=os.environ.get('ORD', '1'), FXPRE='1')
def score(w):
    e = dict(env, SEED_WORD=w)
    o = subprocess.run(['./anneal_b1case_fx', '0', '0', '0', '0', '2000', '1', '1'], env=e, capture_output=True, text=True).stdout
    return int(re.search(r'不足の最大 (-?\d+)', o).group(1))
w = re.search(r'長さ \d+ ([+-]+)', open(sys.argv[1]).read()).group(1)
K = int(sys.argv[2]); base = score(w); print('元', base, flush=True)
best = (base, w)
for rnd in range(int(os.environ.get('ROUNDS', '3'))):
    cur = best[1]; improved = False
    for pos in range(0, len(cur)):
        for k in range(1, K + 1):
            for piece in ('-' * k + '+' * k, '+' * k + '-' * k):
                w2 = cur[:pos] + piece + cur[pos:]
                s = score(w2)
                if s > best[0]:
                    best = (s, w2); improved = True
                    print('回', rnd, '位置', pos, '部品', piece, '不足の最大', s, '(和', 16 - s, ')', flush=True)
    if not improved: break
print('最良', best[0], '和', 16 - best[0], best[1])
