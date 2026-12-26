"""Is there a world of arithmetic hiding in these laws?
  python3 addition.py "AX1; AX2"
Looks for every world x*y = a*x + b*y + c (a or b may be 0) modulo each prime up to 61, and for the same
with 2x2 matrices a, b modulo 2 and 3. A world modulo n always contains one modulo a prime factor of n,
so composite moduli need no search. Prints the first one found, or that there is none."""
import sys,itertools,functools
from referee import axioms,ve,show
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
def words(t,pre=''):
    """term -> (letter -> list of coefficient words in a,b ; list of words multiplying c)"""
    if isinstance(t,str):return {t:[pre]},[]
    L,cl=words(t[0],pre+'a');R,cr=words(t[1],pre+'b')
    for k,v in R.items():L.setdefault(k,[]).extend(v)
    return L,cl+cr+[pre]
def prep(ax):
    E=[]
    for l,r in ax:
        (A,ca),(B,cb)=words(l),words(r);E.append(([(A.get(v,[]),B.get(v,[])) for v in ve([(l,r)])],(ca,cb)))
    return E
def scalar(ax):
    E=prep(ax)
    for p in PR:
        for a in range(p):
            for b in range(p):
                val=lambda W:sum(pow(a,w.count('a'),p)*pow(b,w.count('b'),p) for w in W)%p
                if all(val(x)==val(y) for co,_ in E for x,y in co):
                    # c=0 always works once the coefficients do
                    return f'x*y = {a}x+{b}y mod {p}'
def matrix(ax):
    E=prep(ax)
    for p in(2,3):
        M=list(itertools.product(range(p),repeat=4));mul=lambda x,y:((x[0]*y[0]+x[1]*y[2])%p,(x[0]*y[1]+x[1]*y[3])%p,(x[2]*y[0]+x[3]*y[2])%p,(x[2]*y[1]+x[3]*y[3])%p)
        for a in M:
            for b in M:
                memo={'':(1,0,0,1)}
                def w(s):
                    if s not in memo:memo[s]=mul(w(s[:-1]),a if s[-1]=='a' else b)
                    return memo[s]
                val=lambda W:tuple(sum(c)%p for c in zip((0,)*4,*[w(s) for s in W]))
                if all(val(x)==val(y) for co,_ in E for x,y in co):return f'x*y = Ax+By with 2x2 matrices mod {p}, A={a}, B={b}'
def arithmetic(ax):return scalar(ax) or matrix(ax)
if __name__=='__main__':
    if len(sys.argv)<2:raise SystemExit(__doc__)
    r=arithmetic(axioms(sys.argv[1]));print('ARITHMETIC WORLD FOUND: '+r if r else 'no arithmetic world found')
