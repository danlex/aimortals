"""Same acceptance rules, faster search for theorems with long chains (a*b=c & b*c=d ...).
Definitional hypotheses are substituted away, which leaves an equivalent statement; 'axiom needed' is
tested on models that break exactly that axiom, checked by plain evaluation."""
import json,sys,random
from accept import *
def unchain(th):
    h,ev,c=th;D={};H=[]
    for l,r in h:
        if isinstance(r,str) and not isinstance(l,str) and r not in D and r not in set().union(*[vs(D.get(v,v)) if v in D else {v} for v in vs(l)]) and not any(r in vs(t) for t in D.values()):D[r]=l
        else:H.append((l,r))
    return D,H,ev,c
def fails(T,th):
    D,H,ev,c=unchain(th);assert not ev;free=[v for v in ve(th[0]+c) if v not in D]
    for w in itertools.product(range(len(T)),repeat=len(free)):
        d=dict(zip(free,w))
        def f(t):
            if isinstance(t,str):
                if t not in d:d[t]=f(D[t])
                return d[t]
            return T[f(t[0])][f(t[1])]
        if all(f(a)==f(b) for a,b in H) and not all(f(a)==f(b) for a,b in c):return True
    return False
def accept2(a,t):
    r={'axioms':a,'theorem':t,'method':'accept2'};ax,th=axioms(a),theorem(t)
    if len(ax)==1 and ops(ax[0][0])+ops(ax[0][1])<=4:return {**r,'ok':False,'why':'single axiom with at most 4 operations'}
    p=eprove(ax,th,30);r['steps']=p[1]
    if p[0]!='proved':return {**r,'ok':False,'why':'E: '+p[0]}
    r['spass']=spass(ax,th,30)
    for c in('x*y=x','x*y=y','x*y=z*w'):
        if not loose(ax,theorem(c),7):return {**r,'ok':False,'why':'may force '+c}
    for i in range(len(ax)):
        rest=ax[:i]+ax[i+1:];good=False
        for n in range(2,6):
            T=find(rest,n,([],[],[ax[i]]),8)
            if T and T!='timeout' and fails(T,th):good=True;break
        for s in range(300):
            if good or rest:break
            R=random.Random(s);n=2+s%4;good=fails([[R.randrange(n) for _ in range(n)] for _ in range(n)],th)
        if not good:return {**r,'ok':False,'why':'axiom %d may be unnecessary'%(i+1)}
    return {**r,'ok':True}
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);done={json.loads(l)['id'] for f in('accepted.jsonl',sys.argv[3]) for l in open(f)}
    X=[(f"{s['school']}-{l['g']}-{k+1}",l['axioms'],t['statement']) for s in json.load(open('result.json'))['result'] for l in s['lives'] for k,t in enumerate(l['theorems'])]
    for j,(d,a,t) in enumerate([x for x in X if x[0] not in done]):
        if j%n==i:print(json.dumps({'id':d,**accept2(a,t)}),flush=True)
