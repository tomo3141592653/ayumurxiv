"""Probe sigma0 < d0 under the run-of-three hypothesis by planting excursions
near d0 of collected Case B words and by random local mutations."""
import sys, io, contextlib, random
sys.argv = ['x']
sys.path.insert(0, 'code')
with contextlib.redirect_stdout(io.StringIO()):
    import eprime_scan as E
random.seed(11)
seeds = [open(f).read().split()[0] if ' ' in open(f).read() else open(f).read().strip()
         for f in ['cB_eprime2_min31.txt', 'cB_eprime_cex327.txt']]
stats = {'runs': 0, 'eq': 0, 'lt': 0, 'caseB': 0, 'caseB_lt': 0}
found = []
seen = set()
def test(w, tag):
    if w in seen: return
    seen.add(w)
    try: rs = E.scan(w)
    except Exception: return
    for r in rs:
        stats['runs'] += 1
        s0, d0 = r['sig'][0], r['d'][0]
        if s0 == d0: stats['eq'] += 1
        else:
            stats['lt'] += 1
            if r['caseB']: stats['caseB_lt'] += 1
            if len(found) < 6: found.append((tag, w, r))
        if r['caseB']: stats['caseB'] += 1
ins = ['+-', '-+', '++--', '+-+-', '+--+', '-++-', '+-++--']
for k, w in enumerate(seeds):
    rs = E.scan(w); d0 = rs[0]['d'][0]
    for p in range(max(0, d0 - 60), d0 + 4):
        for s in ins:
            test(w[:p] + s + w[p:], f'ins{k}@{p}:{s}')
    for _ in range(20000):
        v = list(w)
        for _ in range(random.randint(1, 4)):
            i = random.randrange(max(0, d0 - 80), min(len(v) - 1, d0 + 20))
            j = random.randrange(max(0, d0 - 80), min(len(v) - 1, d0 + 20))
            v[i], v[j] = v[j], v[i]
        test(''.join(v), f'swap{k}')
print(stats)
for tag, w, r in found:
    d0, s0 = r['d'][0], r['sig'][0]
    print(tag, 'x', r['x'], r['case'], 'caseB' if r['caseB'] else '-', 'd', r['d'], 'sig', r['sig'], 'tau', r['tau'])
    print('   around:', w[s0 - 6:r['tau'][0] + 3])
    print('   e', r['e'], 't1', r['t1'], 'witness', r['witness'], 'echg', r['echg'], 's2', r['s2'])
import os
if found:
    open('sigma_lt_words.txt', 'w').write('\n'.join(w for _, w, _ in found) + '\n')
