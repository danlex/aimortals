"""python3 e2lean.py > lean/AlgebraOfThrees.lean : turn E prover's equational proofs into Lean 4 lemmas (no Mathlib)."""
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
    if isinstance(t,str):return N.get(t,t.lower() if t[0]=='X' else 'x')
    s=lean(t[1],N,False)+' ◇ '+lean(t[2],N,False);return s if top else '('+s+')'
def convert(name,ax,th,skol,hyp,concl,args,last):
    r=eprove(axioms(ax),theorem(th),60);C={};O=[];src={}
    for l in r[2].split('\n'):
        m=re.match(r'(cnf|fof)\((.*)\)\.\s*$',l)
        if not m:continue
        q=top(m[2]);k,f,s=q[0],q[2],q[3] if len(q)>3 else ''
        if m[1]=='fof':continue
        f=f.strip('() ') if f=='($false)' else f[1:-1]
        ids=re.findall(r'c_0_\d+',s)
        if '!=' in f or f=='$false':last_ids=ids;continue
        a,b=[None,None];d=0
        for i,ch in enumerate(f):
            d+=(ch=='(')-(ch==')')
            if ch=='=' and d==0:a,b=rd(f[:i]),rd(f[i+1:])
        C[k]=(a,b);n='s'+k[4:]
        V=sorted(set(vs(a)+vs(b)));N=dict(skol)
        st=f"{'∀ '+' '.join(v.lower() for v in V)+' : α, ' if V else ''}{lean(a,N)} = {lean(b,N)}"
        if 'split_conjunct' in s:
            pf='law' if V else hyp
            if V:st=st;pf='fun x1 x2 x3 => law x1 x2 x3'
            O.append(f'  have {n} : {st} := {pf}');continue
        sp='spm' in s;T0=time.time();I=solve(C,ids[0],ids[1] if sp else None,ids[2:] if sp else ids[1:],(a,b))
        if time.time()-T0>1:print(name,k,round(time.time()-T0,1),file=sys.stderr)
        if not I:raise SystemExit(f'{name}: no instances for {k}: {l}')
        U=[]
        for c,S in I:
            t='s'+c[4:]+''.join(' '+(lean(S[v],N,False)) for v in sorted(S))
            if t not in U:U.append(t)
        fun='intro '+' '.join(v.lower() for v in V)+'; ' if V else ''
        O.append(f"  have {n} : {st} := by\n    {fun}grind only [{', '.join(f'{u}' for u in [])}]".replace('grind only []','')+'\n    '.join(['']+[f'have h{i} := {u}' for i,u in enumerate(U)]+['grind only']))
    print(f'theorem {name} {args} : {concl} := by');print('\n'.join(O));print('  '+last(C,last_ids)+'\n')
if __name__=='__main__':
    A="x=((y*x)*x)*(z*((z*x)*z))"
    print(open('lean/head.txt').read())
    convert('square_cube',A,"((x*x)*(x*x))*((x*x)*(x*x))=x",{'esk1_0':'x'},None,'S (S (S x)) = x','(law : Law α) (x : α)',lambda C,I:f"have h1 := s{I[1][4:]} x; have h2 := s{I[-1][4:]} x x; have h3 := s{I[1][4:]} (x ◇ x); unfold S; grind only")
    convert('no_absorb',A,"x*y=y -> x=z",{'esk1_0':'x','esk2_0':'y','esk3_0':'z'},'h','x = z','(law : Law α) {x y : α} (h : x ◇ y = y) (z : α)',lambda C,I:f"have h1 := s{I[1][4:]} x; have h2 := s{I[1][4:]} z; grind only")
    convert('no_commute',A,"x*y=y*x -> x=y",{'esk1_0':'x','esk2_0':'y'},'h','x = y','(law : Law α) {x y : α} (h : x ◇ y = y ◇ x)',lambda C,I:"have h1 := s%s x; have h2 := s%s y; have h3 := s%s; grind only"%(I[0][4:],I[0][4:],I[1][4:]))
    print(open('lean/tail.txt').read())
