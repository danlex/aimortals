"""Referee for invented algebras: one binary operation *, equational axioms.
  python3 referee.py prove "AX1; AX2" "THEOREM" [seconds]   two provers try to prove it
  python3 referee.py refute "AX1; AX2" "THEOREM" [max size] look for a finite counterexample
  python3 referee.py sizes "AX1; AX2" [max size]            which sizes 1..n have a model (default 7)
  python3 referee.py model "AX1; AX2" SIZE                  print one operation table
Equation: x*(y*z) = (x*y)*z   (letters a-z are variables, always write brackets)
Theorem:  [eq & eq ->] [exists u v:] eq [& eq]    all other letters mean "for all"
"""
import re,sys,subprocess,tempfile,os,itertools,time
def parse(s):
    t=re.findall(r'[a-z]|[()*]',s)
    if ''.join(t)!=re.sub(r'\s','',s): raise SystemExit('cannot read term: '+s)
    p=0
    def atom():
        nonlocal p
        if p>=len(t): raise SystemExit('term ends early: '+s)
        c=t[p];p+=1
        if c=='(':
            v=ex()
            if p>=len(t) or t[p]!=')': raise SystemExit('missing ) in '+s)
            p+=1;return v
        if c in ')*': raise SystemExit('bad term: '+s)
        return c
    def ex():
        nonlocal p
        v=atom()
        if p<len(t) and t[p]=='*':
            p+=1;v=(v,atom())
            if p<len(t) and t[p]=='*': raise SystemExit('write brackets: '+s)
        return v
    v=ex()
    if p!=len(t): raise SystemExit('bad term: '+s)
    return v
def eq(s):
    if s.count('=')!=1: raise SystemExit('need exactly one = in: '+s)
    return tuple(parse(x) for x in s.split('='))
def axioms(s): return [eq(x) for x in s.split(';') if x.strip()]
def theorem(s):
    h,c=([],s)
    if '->' in s:
        if s.count('->')>1: raise SystemExit('only one ->')
        a,c=s.split('->');h=[eq(x) for x in a.split('&')]
    ev=[];m=re.match(r'\s*exists\s+([a-z](?:[\s,]+[a-z])*)\s*:(.*)$',c,re.S)
    if m: ev=re.findall('[a-z]',m[1]);c=m[2]
    return h,ev,[eq(x) for x in c.split('&')]
def vs(t): return {t} if isinstance(t,str) else vs(t[0])|vs(t[1])
def ve(es): return sorted(set().union(*[vs(a)|vs(b) for a,b in es])) if es else []
def ops(t): return 0 if isinstance(t,str) else 1+ops(t[0])+ops(t[1])
def show(t,top=True): return t if isinstance(t,str) else ('%s*%s' if top else '(%s*%s)')%(show(t[0],False),show(t[1],False))
def tp(t): return t.upper() if isinstance(t,str) else 'm(%s,%s)'%(tp(t[0]),tp(t[1]))
def te(e): return '%s = %s'%(tp(e[0]),tp(e[1]))
def dp(t): return t.upper() if isinstance(t,str) else 'm(%s,%s)'%(dp(t[0]),dp(t[1]))
def de(e): return 'equal(%s,%s)'%(dp(e[0]),dp(e[1]))
def allv(v,f,d=False):
    if not v: return f
    v=[x.upper() for x in v];return ('forall([%s],%s)' if d else '![%s]:(%s)')%(','.join(v),f)
def tptp(ax,th):
    h,ev,c=th;b=' & '.join('(%s)'%te(e) for e in c)
    if ev:b='?[%s]:(%s)'%(','.join(x.upper() for x in ev),b)
    if h:b='(%s) => (%s)'%(' & '.join('(%s)'%te(e) for e in h),b)
    return ''.join('fof(a%d,axiom,%s).\n'%(i,allv(ve([e]),te(e))) for i,e in enumerate(ax))+'fof(goal,conjecture,%s).\n'%allv([v for v in ve(h+c) if v not in ev],b)
def dfg(ax,th):
    h,ev,c=th;J=lambda es:de(es[0]) if len(es)==1 else 'and(%s)'%','.join(map(de,es));b=J(c)
    if ev:b='exists([%s],%s)'%(','.join(x.upper() for x in ev),b)
    if h:b='implies(%s,%s)'%(J(h),b)
    return 'begin_problem(p).\nlist_of_descriptions.\nname({*p*}).\nauthor({*r*}).\nstatus(unknown).\ndescription({*d*}).\nend_of_list.\nlist_of_symbols.\nfunctions[(m,2)].\nend_of_list.\nlist_of_formulae(axioms).\n'+''.join('formula(%s).\n'%allv(ve([e]),de(e),True) for e in ax)+'end_of_list.\nlist_of_formulae(conjectures).\nformula(%s).\nend_of_list.\nend_problem.\n'%allv([v for v in ve(h+c) if v not in ev],b,True)
def run(cmd,text,suf,sec):
    with tempfile.NamedTemporaryFile('w',suffix=suf,delete=False) as f:f.write(text)
    try:return subprocess.run(cmd+[f.name],capture_output=True,text=True,timeout=sec+3,env={**os.environ,'LD_LIBRARY_PATH':'/opt/picosat-trace'} if cmd[0]=='eprover' else None).stdout
    except subprocess.TimeoutExpired:return ''
    finally:os.unlink(f.name)
def eprove(ax,th,sec=10):
    o=run(['eprover','--auto','--silent','--proof-object','--memory-limit=1500','--cpu-limit=%d'%sec],tptp(ax,th),'.p',sec)
    if 'SZS status Theorem' in o:
        st=[l for l in o.split('\n') if re.match(r'(cnf|fof)\(',l)];return 'proved',len(st),o
    return ('not provable (search finished)' if 'CounterSatisfiable' in o else 'no answer'),0,o
def spass(ax,th,sec=10):
    o=run(['SPASS','-Auto','-PGiven=0','-PProblem=0','-TimeLimit=%d'%sec],dfg(ax,th),'.dfg',sec)
    return 'proved' if 'Proof found' in o else 'not provable (search finished)' if 'Completion found' in o else 'no answer'
def find(ax,n,th=None,sec=15):
    """a table of size n satisfying ax (and violating th), or None (none exists), or 'timeout'"""
    import z3
    S=z3.SolverFor('QF_FD');S.set('timeout',int(sec*1000));R=range(n)
    M=[[[z3.Bool('m%d_%d_%d'%(a,b,c)) for c in R] for b in R] for a in R]
    for a in R:
        for b in R:
            S.add(z3.Or(M[a][b]));[S.add(z3.Or(z3.Not(M[a][b][c]),z3.Not(M[a][b][d]))) for c in R for d in range(c)]
    memo={}
    def val(t,env):
        if isinstance(t,str): return env[t]
        k=(show(t),tuple(sorted((v,env[v]) for v in vs(t))))
        if k in memo:return memo[k]
        A,B=val(t[0],env),val(t[1],env)
        if isinstance(A,int) and isinstance(B,int): r=M[A][B]
        else:
            r=[z3.FreshBool() for _ in R];S.add(z3.Or(r))
            LA=[(None,A)] if isinstance(A,int) else [(A[i],i) for i in R];LB=[(None,B)] if isinstance(B,int) else [(B[i],i) for i in R]
            for c in R:
                for d in range(c):S.add(z3.Or(z3.Not(r[c]),z3.Not(r[d])))
            for p,i in LA:
                for q,j in LB:
                    g=[z3.Not(l) for l in(p,q) if l is not None]
                    for c in R:S.add(z3.Or(g+[z3.Not(M[i][j][c]),r[c]]))
        memo[k]=r;return r
    def same(e,env):
        A,B=val(e[0],env),val(e[1],env)
        if isinstance(A,int) and isinstance(B,int):return z3.BoolVal(A==B)
        if isinstance(A,int):A,B=B,A
        if isinstance(B,int):return A[B]
        return z3.And([z3.Implies(A[c],B[c]) for c in R])
    for e in ax:
        v=ve([e])
        for w in itertools.product(R,repeat=len(v)):S.add(same(e,dict(zip(v,w))))
    if th:
        h,ev,c=th;V=[v for v in ve(h+c) if v not in ev];D=[]
        for w in itertools.product(R,repeat=len(V)):
            env=dict(zip(V,w));b=[z3.Not(z3.And([same(e,{**env,**dict(zip(ev,q))}) for e in c])) for q in itertools.product(R,repeat=len(ev))]
            D.append(z3.And([same(e,env) for e in h]+b))
        S.add(z3.Or(D))
    r=S.check()
    if r==z3.unsat:return None
    if r!=z3.sat:return 'timeout'
    m=S.model();T=[[next(c for c in R if z3.is_true(m.eval(M[a][b][c]))) for b in R] for a in R]
    # independent check of the table in plain Python
    f=lambda t,env:env[t] if isinstance(t,str) else T[f(t[0],env)][f(t[1],env)]
    for e in ax:
        v=ve([e]);assert all(f(e[0],d)==f(e[1],d) for d in (dict(zip(v,w)) for w in itertools.product(R,repeat=len(v))))
    if th:assert not holds(T,th)
    return T
def holds(T,th):
    h,ev,c=th;R=range(len(T));V=[v for v in ve(h+c) if v not in ev];f=lambda t,env:env[t] if isinstance(t,str) else T[f(t[0],env)][f(t[1],env)]
    ok=lambda es,d:all(f(a,d)==f(b,d) for a,b in es)
    return all(not ok(h,d) or any(ok(c,{**d,**dict(zip(ev,q))}) for q in itertools.product(R,repeat=len(ev))) for d in (dict(zip(V,w)) for w in itertools.product(R,repeat=len(V))))
def sizes(ax,N=7,sec=8):return {n:('?' if (r:=find(ax,n,None,sec))=='timeout' else r is not None) for n in range(1,N+1)}
if __name__=='__main__':
    if len(sys.argv)<3:raise SystemExit(__doc__)
    c,ax=sys.argv[1],axioms(sys.argv[2])
    if c=='prove':
        s=min(int(sys.argv[4]) if len(sys.argv)>4 else 10,30);th=theorem(sys.argv[3]);r=eprove(ax,th,s);print('E prover:',r[0],('in %d steps'%r[1]) if r[1] else '');print('SPASS:   ',spass(ax,th,s))
    elif c=='refute':
        th=theorem(sys.argv[3])
        for n in range(2,min(int(sys.argv[4]) if len(sys.argv)>4 else 5,8)+1):
            T=find(ax,n,th)
            if T=='timeout':print('size',n,'timeout')
            elif T:print('COUNTEREXAMPLE of size',n);[print(*r) for r in T];break
            else:print('size',n,'none')
    elif c=='sizes':
        r=sizes(ax,min(int(sys.argv[3]) if len(sys.argv)>3 else 7,9));print(' '.join('%d:%s'%(k,{True:'yes',False:'no','?':'timeout'}[v]) for k,v in r.items()))
    elif c=='model':
        T=find(ax,min(int(sys.argv[3]),12),None,40);print('none exists' if T is None else T if T=='timeout' else '\n'.join(' '.join(map(str,r)) for r in T))
    else:raise SystemExit(__doc__)
