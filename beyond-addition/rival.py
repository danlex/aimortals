"""Machine rival: start from a random small world, read off short laws it obeys, keep pairs with no
arithmetic world, then look for the consequence with the longest proof. python3 rival.py SEED SECONDS"""
import random,sys,json,time
from accept import *
R=random.Random(int(sys.argv[1]));end=time.time()+float(sys.argv[2])
def terms(k,V):
    if k==0:yield from V;return
    for i in range(k):
        for a in terms(i,V):
            for b in terms(k-1-i,V):yield(a,b)
TT=[t for k in range(4) for t in terms(k,'xy')]
def term(k,V):
    if k==0:return R.choice(V)
    i=R.randrange(k);return(term(i,V),term(k-1-i,V))
def val(T,t,d):return d[t] if isinstance(t,str) else T[val(T,t[0],d)][val(T,t[1],d)]
PRE=['x*y=y*x','x*x=x','x*x=y*y','x*y=x','x*y=y']
while time.time()<end:
    k=R.choice([2,3,4]);j=R.choice([0,1]);e=(term(k-j,'xy'),term(j,'xy'))
    if vs(e[1])-vs(e[0]):continue
    n=R.choice([2,3,3,4]);far=(term(2,'xy'),term(1,'xy'))
    T=find([e],n,([],[],[far]),2)
    if not T or T=='timeout':continue
    G={}
    for t in TT:G.setdefault(tuple(val(T,t,{'x':a,'y':b}) for a in range(n) for b in range(n)),[]).append(t)
    laws=[(g[i],g[0]) for g in G.values() for i in range(1,len(g)) if ops(g[i])+ops(g[0])<=5]
    if len(laws)<3:continue
    for _ in range(12):
        ax=R.sample(laws,2)
        if not arithmetic(ax):break
    else:continue
    a='; '.join(show(l)+'='+show(r) for l,r in ax);best=None
    C=[([],[],[l]) for l in R.sample(laws,min(8,len(laws))) if l not in ax]
    for p in R.sample(PRE,3):
        h=eq(p);l=R.choice(TT),R.choice(TT)
        if l[0]!=l[1]:
            th=([h],[],[l])
            if not fails(T,th):C.append(th)
    for th in C:
        if time.time()>end:break
        p=eprove(ax,th,2)
        if p[0]=='proved' and (not best or p[1]>best[0]):best=(p[1],(' & '.join(show(l)+'='+show(r) for l,r in th[0])+' -> ' if th[0] else '')+show(th[2][0][0])+'='+show(th[2][0][1]))
    if best and best[0]>=9:
        x=accept(a,best[1],5)
        if x['ok']:print(json.dumps(x),flush=True)
