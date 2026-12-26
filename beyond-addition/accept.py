"""Acceptance rules of PROTOCOL.md. python3 accept.py I N : check share I of N of result.json"""
import json,sys,random
from addition import arithmetic
from referee import *
def unchain(th):
    """substitute definitions such as a*b=c out of the hypotheses: an equivalent statement"""
    h,ev,c=th;D={};H=[]
    for l,r in h:
        if isinstance(r,str) and not isinstance(l,str) and r not in D and r not in vs(l) and not any(r in vs(t) for t in D.values()) and not any(r in vs(x)|vs(y) for x,y in H) and not vs(l)&set() :D[r]=l
        else:H.append((l,r))
    return D,H,ev,c
def fails(T,th):
    D,H,ev,c=unchain(th);free=[v for v in ve(th[0]+c) if v not in D and v not in ev];R=range(len(T))
    for w in itertools.product(R,repeat=len(free)):
        d=dict(zip(free,w))
        def f(t,d):
            if isinstance(t,str):
                if t not in d:d[t]=f(D[t],d)
                return d[t]
            return T[f(t[0],d)][f(t[1],d)]
        if all(f(a,d)==f(b,d) for a,b in H) and not any(all(f(a,e)==f(b,e) for a,b in c) for e in ({**d,**dict(zip(ev,q))} for q in itertools.product(R,repeat=len(ev)))):return True
    return False
def accept(a,t,sec=30):
    r={'axioms':a,'theorem':t}
    try:ax,th=axioms(a),theorem(t)
    except SystemExit as e:return {**r,'ok':False,'why':str(e)}
    if not 1<=len(ax)<=3:return {**r,'ok':False,'why':'needs 1-3 laws'}
    if len(ax)==1 and ops(ax[0][0])+ops(ax[0][1])<=4:return {**r,'ok':False,'why':'single law with at most 4 operations'}
    p=eprove(ax,th,sec);r['steps']=p[1]
    if p[0]!='proved':return {**r,'ok':False,'why':'E: '+p[0]}
    r['spass']=spass(ax,th,min(sec,20))
    w=arithmetic(ax)
    if w:return {**r,'ok':False,'why':'arithmetic world: '+w}
    size=next((n for n in range(2,8) if (T:=find(ax,n,None,8)) and T!='timeout'),None)
    if not size:return {**r,'ok':False,'why':'no world of size 2-7 found'}
    r['smallest']=size;r['gold']=find(ax,2) is None
    for i in range(len(ax)):
        rest=ax[:i]+ax[i+1:];good=False
        for n in range(2,6):
            if not rest:break
            T=find(rest,n,([],[],[ax[i]]),6)
            if T and T!='timeout' and fails(T,th):good=True;break
            if len(ve(th[0]+th[2]))<=4 and (T:=find(rest,n,th,6)) and T!='timeout':good=True;break
        for s in range(400):
            if good or rest:break
            R=random.Random(s);n=2+s%4;good=fails([[R.randrange(n) for _ in range(n)] for _ in range(n)],th)
        if not good:return {**r,'ok':False,'why':'law %d may be unnecessary'%(i+1)}
    return {**r,'ok':True}
if __name__=='__main__':
    i,n=int(sys.argv[1]),int(sys.argv[2]);X=[(f"{s['school']}-{l['g']}-{k+1}",l['axioms'],t['statement']) for s in json.load(open('result.json'))['result'] for l in s['lives'] for k,t in enumerate(l['theorems'])]
    for j,(d,a,t) in enumerate(X):
        if j%n==i:print(json.dumps({'id':d,**accept(a,t)}),flush=True)
