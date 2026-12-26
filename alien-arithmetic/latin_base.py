# What does "no repeats in a row or column" alone buy on the unseen collisions at life 8?
import json,sys,random
W=json.load(open(sys.argv[1]));r=random.Random(3)
for w in W:
    T=w['T'];s=[p for l in w['deck']['lives'] for p in l];R={i:set() for i in range(15)};C={i:set() for i in range(15)}
    for a,b in s:R[a].add(T[a][b]);C[b].add(T[a][b])
    cand=[[v for v in range(15) if v not in R[a]|C[b]] for a,b in w['deck']['hold']]
    sims=[sum(r.choice(c)==T[a][b] for c,(a,b) in zip(cand,w['deck']['hold'])) for _ in range(20000)]
    print('world',w['w']+1,'lawful' if w['law'] else 'lawless','mean %.1f'%(sum(sims)/20000),'P(>=13) %.4f'%(sum(x>=13 for x in sims)/20000),'P(>=10) %.4f'%(sum(x>=10 for x in sims)/20000))
