"""Workbench for invented laws.
  law.py check "LAWS"            sizes 1-6, hidden arithmetic, gold or not
  law.py prove "LAWS" "THEOREM"  two provers, then a search for a counterexample
  law.py lean  "LAWS" "THEOREM"  write a Lean proof and let Lean check it
Laws: x*(x*y)=x ; (x*y)*x=(y*x)*y     Theorem: x*y=y -> x=z"""
import sys,os,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from referee import axioms,theorem,eprove,spass,find,sizes
import addition
LEAN=os.path.expanduser('~/.elan/bin/lean')
def check(laws):
    a=axioms(laws);s=sizes(a,6,8);ar=addition.arithmetic(a)
    return {'sizes':s,'arithmetic':ar,'gold':not ar and s[2] is False}
def prove(laws,th,sec=20):
    a=axioms(laws);t=theorem(th);e=eprove(a,t,sec);s=spass(a,t,sec);ce=None
    if e[0]!='proved' and s!='proved':
        for n in range(2,6):
            m=find(a,n,t,8)
            if m and m!='timeout':ce=m;break
    return {'E':e[0],'steps':e[1],'SPASS':s,'counterexample':ce}
def lean(laws,th):
    import e2lean
    src=e2lean.file(laws,th)
    with tempfile.NamedTemporaryFile('w',suffix='.lean',delete=False) as f:f.write(src)
    if not os.path.exists(LEAN):return {'lean':'not installed','file':f.name}
    r=subprocess.run([LEAN,'+leanprover/lean4:v4.24.0',f.name],capture_output=True,text=True,timeout=90);o=r.stdout+r.stderr
    return {'lean':'checked' if r.returncode==0 and 'sorryAx' not in o and 'error' not in o else 'FAILED','file':f.name,'output':o[:600]}
if __name__=='__main__':
    if len(sys.argv)<3 or sys.argv[1] not in('check','prove','lean') or (sys.argv[1]!='check' and len(sys.argv)<4):raise SystemExit(__doc__)
    for k,v in globals()[sys.argv[1]](*sys.argv[2:4 if sys.argv[1]!='check' else 3]).items():print(f'{k}: {v}')
