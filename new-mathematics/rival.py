"""Blind machine search. python3 rival.py SEED SECONDS -> json lines"""
import random,sys,json,time,itertools
from accept import *
R=random.Random(int(sys.argv[1]));end=time.time()+float(sys.argv[2])
def term(k,V):
    if k==0:return R.choice(V)
    i=R.randrange(k);return(term(i,V),term(k-1-i,V))
def terms(k,V):
    if k==0:yield from V;return
    for i in range(k):
        for a in terms(i,V):
            for b in terms(k-1-i,V):yield(a,b)
short=[t for k in range(4) for t in terms(k,'xy')]
while time.time()<end:
    k=R.choice([5,6]);j=R.choice([0,0,0,1,2]);e=(term(k-j,'xyz'),term(j,'xyz'))
    if vs(e[0])!=vs(e[1]) and j or not vs(e[1])<=vs(e[0]):continue
    M=[]
    for n in(2,3,4,5):
        T=find([e],n,None,2)
        if T and T!='timeout':M.append(T)
    for c in('x*y=x','x*y=y','x*y=z*w'):
        for n in(2,3,4):
            T=find([e],n,theorem(c),2)
            if T and T!='timeout':M.append(T);break
        else:M=[];break
    if not M:continue
    def sig(t):
        out=[]
        for T in M:
            f=lambda t,d:d[t] if isinstance(t,str) else T[f(t[0],d)][f(t[1],d)]
            out+=[f(t,{'x':a,'y':b}) for a in range(len(T)) for b in range(len(T))]
        return tuple(out)
    G={}
    for t in short:G.setdefault(sig(t),[]).append(t)
    C=[(g[0],t) for g in G.values() for t in g[1:]];R.shuffle(C);C.sort(key=lambda c:ops(c[0])+ops(c[1]));best=None
    a=show(e[0])+'='+show(e[1])
    for l,r in C[:10]:
        if time.time()>end:break
        p=eprove([e],([],[],[(l,r)]),2)
        if p[0]=='proved' and (not best or p[1]>best[0]):best=(p[1],show(l)+'='+show(r))
    if best and best[0]>=8:
        x=accept(a,best[1],5)
        if x['ok']:print(json.dumps(x),flush=True)
