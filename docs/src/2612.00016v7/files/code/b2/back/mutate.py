"""(B_2) の値が小さい語（../min_words.txt と ../an1/）を少しずつ変えた語を作る。使い方: python3 mutate.py 語数 種 > 語のファイル（guide.py に渡す）"""
import random, sys, glob
r=random.Random(int(sys.argv[2]))
base=[l.split('\t')[2].strip() for l in open('../min_words.txt') if not l.startswith('#')]
base+=[l.split()[3] for f in glob.glob('../an1/*.txt') for l in open(f) if len(l.split())==4]
base=sorted(w for w in set(base) if len(w)>=30)
for _ in range(int(sys.argv[1])):
    w=list(r.choice(base))
    for _ in range(r.randint(1,5)):
        i=r.randrange(len(w)); c=r.random()
        if c<.4: w[i]='-' if w[i]=='+' else '+'
        elif c<.6: w.insert(i,r.choice('+-'))
        elif c<.8: del w[i]
        elif len(w)>60: del w[:r.randrange(12)]
    print(''.join(w))
