"""Turn an E prover proof into a standalone Lean 4 file (no Mathlib). Used by law.py lean."""
import re,sys,time
from referee import axioms,theorem,eprove
sys.setrecursionlimit(9999)
def top(s):
    out=[];d=0;c=''
    for ch in s:
        d+=(ch in '([')-(ch in ')]')
        if ch==',' and d==0:out.append(c.strip());c=''
        else:c+=ch
    return out+[c.strip()]
# terms: 'X1' variable, 'esk1_0' constant, ('m',a,b)
def rd(s):
    s=s.strip()
    while s[0]=='(' and s[-1]==')':s=s[1:-1].strip()
    if s.startswith('m('):a,b=top(s[2:-1]);return('m',rd(a),rd(b))
    return s
isv=lambda t:isinstance(t,str) and t[0] in 'XYF'
def sub(t,S):
    if isinstance(t,str):
        while isinstance(t,str) and t in S:t=S[t]
        return t if isinstance(t,str) else sub(t,S)
    return('m',sub(t[1],S),sub(t[2],S))
def occ(v,t,S):
    t=sub(t,S);return t==v if isinstance(t,str) else occ(v,t[1],S) or occ(v,t[2],S)
def uni(a,b,S):
    a=sub(a,S);b=sub(b,S)
    if a==b:return S
    if isv(a):return None if occ(a,b,S) else{**S,a:b}
    if isv(b):return uni(b,a,S)
    if isinstance(a,str) or isinstance(b,str):return None
    S=uni(a[1],b[1],S);return None if S is None else uni(a[2],b[2],S)
def mat(p,t,S):
    if isv(p):
        if p in S:return S if S[p]==t else None
        return{**S,p:t}
    if isinstance(p,str) or isinstance(t,str):return S if p==t else None
    S=mat(p[1],t[1],S);return None if S is None else mat(p[2],t[2],S)
def pos(t,p=()):
    yield p,t
    if not isinstance(t,str):yield from pos(t[1],p+(1,));yield from pos(t[2],p+(2,))
def put(t,p,u):
    if not p:return u
    l=list(t);l[p[0]]=put(t[p[0]],p[1:],u);return tuple(l)
def vs(t):return[t] if isv(t) else [] if isinstance(t,str) else vs(t[1])+vs(t[2])
def ren(t,k):return k+t if isv(t) else t if isinstance(t,str) else('m',ren(t[1],k),ren(t[2],k))
cnt=[0]
def size(t):return 1 if isinstance(t,str) else size(t[1])+size(t[2])
def solve(C,a,b,rws,goal):
    for lv in(0,1,2):
        r=solve1(C,a,b,rws,goal,lv)
        if r:return r
def solve1(C,a,b,rws,goal,lv):
    """instances [(clause,subst)] whose congruence closure proves goal"""
    def fin(st,ins):
        for g in(goal,goal[::-1]):
            S=mat(st[0],g[0],{});S=S if S is None else mat(st[1],g[1],S)
            if S is not None:return[(c,{v:sub1(t,S) for v,t in s.items()}) for c,s in ins]
    def sub1(t,S):return S.get(t,t) if isinstance(t,str) else('m',sub1(t[1],S),sub1(t[2],S))
    def starts():
        if b is None:yield C[a],[(a,{v:v for v in set(vs(C[a][0])+vs(C[a][1]))})];return
        for x,y in((a,b),(b,a)):
            for f in(0,1):
                l,r=(ren(C[x][f],'Y1'),ren(C[x][1-f],'Y1'))
                for g in(0,1):
                    s,t=(ren(C[y][g],'Y2'),ren(C[y][1-g],'Y2'))
                    for p,u in pos(l):
                        if isv(u):continue
                        S=uni(s,u,{})
                        if S is None:continue
                        ins=[(x,{v:sub(ren(v,'Y1'),S) for v in set(vs(C[x][0])+vs(C[x][1]))}),(y,{v:sub(ren(v,'Y2'),S) for v in set(vs(C[y][0])+vs(C[y][1]))})]
                        U=sub(u,S);W=sub(t,S)
                        def al(z):return W if z==U else z if isinstance(z,str) else('m',al(z[1]),al(z[2]))
                        yield(al(sub(l,S)),al(sub(r,S))),ins
                        yield(sub(put(l,p,t),S),sub(r,S)),ins
    seen=set()
    def go(st,ins,k):
        if k==len(rws):return fin(st,ins)
        if(st,k) in seen:return None
        seen.add((st,k));c=rws[k]
        for d in(0,1):
            p,q=C[c][d],C[c][1-d]
            if lv==0 and (size(q)>size(p) or isv(p)):continue
            if lv==1 and isv(p):continue
            for side in(0,1):
                for ps,u in pos(st[side]):
                    if isv(p) and isv(u):continue
                    S=mat(ren(p,'Y3'),u,{})
                    if S is None:continue
                    for v in vs(ren(q,'Y3')):
                        if v not in S:cnt[0]+=1;S={**S,v:'F%d'%cnt[0]}
                    # rewrite every copy of u, as E does
                    def allr(t):return sub1(ren(q,'Y3'),S) if t==u else t if isinstance(t,str) else('m',allr(t[1]),allr(t[2]))
                    I=(c,{v:S[ren(v,'Y3')] for v in set(vs(C[c][0])+vs(C[c][1]))})
                    for ns in((allr(st[0]),allr(st[1])),(put(st[0],ps,sub1(ren(q,'Y3'),S)),st[1]) if side==0 else(st[0],put(st[1],ps,sub1(ren(q,'Y3'),S)))):
                        if lv<2 and ns!=(allr(st[0]),allr(st[1])):continue
                        r=go(ns,ins+[I],k+1)
                        if r:return r
        return go(st,ins,k+1)
    for st,ins in starts():
        r=go(st,ins,0)
        if r:return r
def lean(t,N,top=True):
    if isinstance(t,str):return N.get(t,t.lower() if t[0]=='X' else next(iter(N.values()),'x1'))
    s=lean(t[1],N,False)+' ◇ '+lean(t[2],N,False);return s if top else '('+s+')'
def eqn(f):
    d=0
    for i,ch in enumerate(f):
        d+=(ch=='(')-(ch==')')
        if ch=='=' and d==0:return rd(f[:i]),rd(f[i+1:])
def inst(I,N):
    U=[]
    for c,S in I:
        t='s'+c[4:]+''.join(' '+lean(S[v],N,False) for v in sorted(S))
        if t not in U:U.append(t)
    return U
def body(laws,thm,sec=40):
    """Lean proof of one conclusion; thm = (hyps, [], [eq])"""
    from referee import vs as rvs,ve
    ax=axioms(laws);h,ev,c=thm
    if ev or len(c)!=1:raise SystemExit('one equation at a time, no exists')
    r=eprove(ax,thm,sec)
    if r[0]!='proved':raise SystemExit('E prover: '+r[0])
    G=ve(h+c);sk={'esk%d_0'%(i+1):v for i,v in enumerate(G)};inv={v:k for k,v in sk.items()}
    up=lambda t,m:m[t] if isinstance(t,str) else('m',up(t[0],m),up(t[1],m))
    goal=tuple(up(t,inv) for t in c[0]);hy=[tuple(up(t,inv) for t in e) for e in h]
    lw=[tuple(up(t,{v:'X%d'%(j+1) for j,v in enumerate(ve([e]))}) for t in e) for e in ax]
    C={};O=[];N=sk;end=None;neg={}
    for l in r[2].split('\n'):
        m=re.match(r'cnf\((.*)\)\.\s*$',l)
        if not m:continue
        q=top(m[1]);k,f,s=q[0],q[2],q[3] if len(q)>3 else '';ids=re.findall(r'c_0_\d+',s)
        if '$false' in f:end=(s,ids);break
        f=f[1:-1]
        if '!=' in f:
            neg[k]=[j for i in ids for j in neg.get(i,[i] if i in C else [])];continue
        a,b=eqn(f);C[k]=(a,b);V=sorted(set(vs(a)+vs(b)))
        st=('∀ '+' '.join(v.lower() for v in V)+' : α, ' if V else '')+lean(a,N)+' = '+lean(b,N);n='s'+k[4:]
        if 'split_conjunct' in s:
            pf=None
            for i,e in enumerate(lw):
                S=mat(e[0],a,{});S=S if S is None else mat(e[1],b,S)
                if S is not None and V:pf='fun '+' '.join(v.lower() for v in V)+f' => law{i} '+' '.join(lean(S[v],N,False) for v in sorted(S))
            for i,e in enumerate(hy):
                if (a,b)==e:pf=f'h{i}'
            if not pf:raise SystemExit('cannot place input clause '+l)
            O.append(f'  have {n} : {st} := {pf}');continue
        sp='spm' in s;I=solve(C,ids[0],ids[1] if sp else None,ids[2:] if sp else ids[1:],(a,b))
        if not I:raise SystemExit('no instances for '+l)
        O.append(f'  have {n} : {st} := by\n'+(f"    intro {' '.join(v.lower() for v in V)}\n" if V else '')+''.join(f'    have i{i} := {u}\n' for i,u in enumerate(inst(I,N)))+'    grind only')
    s,ids=end;use=[j for i in ids for j in neg.get(i,[i] if i in C else [])]
    pure=[i for i in ids if i in C];C['goal']=goal;I=None
    for grow in(0,1,2):
        I=finish(C,use,goal,grow)
        if I is None and 'spm' in s and len(pure)>1:I=solve1(C,pure[0],pure[1],pure[2:],goal,min(grow,1))
        if I is None and 'spm' in s and pure:
            # the disequality took part in the last superposition: close the goal with the clauses in any order
            I=finish(C,pure+use,goal,grow)
        if I is not None:break
    if I is None:raise SystemExit('no instances for the last step: '+str(end))
    O.append(''.join(f'  have i{i} := {u}\n' for i,u in enumerate(inst(I,N)))+'  grind only')
    return'\n'.join(O),G
def finish(C,ids,goal,grow=0):
    """rewrite both sides of the goal with the listed clauses until they meet"""
    seen=set()
    def go(a,b,ins,k):
        S=uni(a,b,{})
        if S is not None:return[(c,{v:sub(t,S) for v,t in s.items()}) for c,s in ins]
        if k==len(ids) or(a,b,k) in seen:return None
        seen.add((a,b,k));c=ids[k]
        for d in(0,1):
            p,q=ren(C[c][d],'Y3'),ren(C[c][1-d],'Y3')
            if size(q)>size(p)+(0,2,8)[grow] and not isv(q):continue
            for t in(a,b):
                for _,u in pos(t):
                    S=mat(p,u,{})
                    if S is None:continue
                    for v in vs(q):
                        if v not in S:cnt[0]+=1;S={**S,v:'F%d'%cnt[0]}
                    w=sub(q,S) if not isv(u) else None
                    if w is None:continue
                    al=lambda z:w if z==u else z if isinstance(z,str) else('m',al(z[1]),al(z[2]))
                    r=go(al(a),al(b),ins+[(c,{v:S[ren(v,'Y3')] for v in set(vs(C[c][0])+vs(C[c][1]))})],k+1)
                    if r is not None:return r
        return go(a,b,ins,k+1)
    return go(goal[0],goal[1],[],0)
def file(laws,thm):
    h,ev,c=theorem(thm);ax=axioms(laws);from_=lambda t:t if isinstance(t,str) else('m',from_(t[0]),from_(t[1]))
    from referee import ve
    E=lambda e:lean(from_(e[0]),{v:v for v in 'abcdefghijklmnopqrstuvwxyz'})+' = '+lean(from_(e[1]),{v:v for v in 'abcdefghijklmnopqrstuvwxyz'})
    o=['/- laws: %s ; theorem: %s -/'%(laws,thm),'class Magma (α : Type u) where\n  op : α → α → α\ninfixl:65 " ◇ " => Magma.op\n']
    for n,e in enumerate(c):
        b,G=body(laws,(h,[],[e]))
        o.append(f"theorem goal{n+1} {{α : Type u}} [Magma α]"+''.join(f"\n    (law{i} : ∀ {' '.join(ve([a]))} : α, {E(a)})" for i,a in enumerate(ax))+f"\n    ({' '.join(G)} : α)"+''.join(f' (h{i} : {E(a)})' for i,a in enumerate(h))+f" : {E(e)} := by\n{b}\n#print axioms goal{n+1}\n")
    return'\n'.join(o)
