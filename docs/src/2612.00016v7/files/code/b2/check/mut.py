# mutated corpus words (soundness test input): python mut.py N seed out
import random,sys
N,seed,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; r=random.Random(seed)
W=[l.strip() for l in open('../seeds_corpus.txt')]; W=[w for w in W if set(w)<=set('+-') and len(w)<260]
M=[l.split('\t')[-1].strip() for l in open('../min_words.txt') if not l.startswith('#')]
with open(out,'w') as f:
    for m in M: f.write(m+'\n')
    for _ in range(N):
        w=list(r.choice(M) if r.random()<.5 else r.choice(W))
        for _ in range(r.randint(1,4)):
            k=r.random(); i=r.randrange(len(w))
            if k<.3: w[i]='+' if w[i]=='-' else '-'
            elif k<.5: w[i:i]=list(r.choice(['+-','-+','--++','++--','-']))
            elif k<.7: del w[i:i+r.randint(1,2)]
            elif k<.85: j=min(i+r.randint(2,14),len(w)); w[i:i]=w[i:j]
            else: w=w[i%12:]
            if len(w)<5: break
        f.write(''.join(w)+'\n')
