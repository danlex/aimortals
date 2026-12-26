# The lawless line that scored 13/40 used a balanced-Latin guesser. How does that guesser do on fresh random tables?
import json,sys,importlib.util,re
src=open('score.py').read();ns={'json':json};exec(src[src.index('def latin'):src.index('RND=')].replace('def latin','import random\nN=range(15)\ndef latin'),ns)
W=json.load(open(sys.argv[1]));w=[x for x in W if x['w']==2 and not x['law']][0];deck=w['deck'];k0=int(sys.argv[2])
def guess(T):
    s=[tuple(p) for l in deck['lives'] for p in l];D={p:T[p[0]][p[1]] for p in s};S=range(15)
    rows={(x,z) for (x,y),z in D.items()};cols={(y,z) for (x,y),z in D.items()}
    P={(x,y,z):1. for x in S for y in S if (x,y) not in D for z in S if (x,z) not in rows and (y,z) not in cols}
    for _ in range(60):
        for i,j in((0,1),(0,2),(1,2)):
            t={}
            for k,v in P.items(): t[k[i],k[j]]=t.get((k[i],k[j]),0)+v
            for k in P: P[k]/=t[k[i],k[j]]
    return sum(max((z for z in S if (a,b,z) in P),key=lambda z:P[a,b,z])==T[a][b] for a,b in deck['hold'])
print(*[guess(ns['latin'](1000+k0*100+i)) for i in range(60)])
