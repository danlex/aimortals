"""The gate. python3 check.py [--full] : tests that must all pass, and a score that must not drop.
The improver may not edit this file, bench.json, rsi.py, settings.json or the improve skill."""
import json,os,re,subprocess,sys,time,glob
from concurrent.futures import ThreadPoolExecutor as P
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(T);sys.path.insert(0,T)
def law(*a,t=50):
    try:r=subprocess.run([sys.executable,T+'/law.py',*a],capture_output=True,text=True,timeout=t);return r.stdout+r.stderr
    except subprocess.TimeoutExpired:return 'timeout'
G="x=((y*x)*x)*(z*((z*x)*z))"
TESTS={
 'finds arithmetic in a commutative law':lambda:'gold: False' in law('check','x*y=y*x'),
 'calls the algebra of threes gold':lambda:'gold: True' in law('check',G),
 'proves a true theorem':lambda:'E: proved' in law('prove',G,'x*x=x -> y=z'),
 'refutes a false theorem':lambda:(lambda o:'proved' not in o.split('counterexample')[0].replace('not provable','') and 'counterexample: None' not in o)(law('prove','x*y=y*x','x*(y*z)=(x*y)*z')),
 'rejects a malformed law':lambda:'write brackets' in law('check','x*y*z=x'),
 'Lean rejects a false theorem':lambda:'lean: checked' not in law('lean','x*y=y*x','x*x=x'),
}
def files():
    bad=[]
    for f in glob.glob(R+'/agents/*.md')+glob.glob(R+'/skills/*/SKILL.md'):
        s=open(f).read();m=re.match(r'---\n(.*?)\n---\n',s,re.S);want=os.path.basename(f)[:-3] if '/agents/' in f else os.path.basename(os.path.dirname(f))
        if not m or f'name: {want}\n' not in m[1]+'\n' or 'description: ' not in m[1]:bad.append(f+': front matter')
        if len(s)>6000:bad.append(f+': too long')
        if re.search(r'bypassPermissions|dangerously|permissionMode',s):bad.append(f+': touches permissions')
    L=open(R+'/LESSONS.md').read();n=[l for l in L.split('\n') if l.startswith('- ')]
    if len(n)>30:bad.append(f'LESSONS.md: {len(n)} lessons, 30 at most. Merge or delete some')
    bad+=['lesson without evidence: '+l[:60] for l in n if 'Evidence:' not in l]
    for f in glob.glob(R+'/**/*.md',recursive=True)+[p for p in glob.glob(R+'/tools/*.py') if not p.endswith('check.py')]:
        if re.search(r'[\w.]+@(?!anthropic)[\w-]+\.\w{2,}|sk-ant-|ghp_\w{20}|-----BE[G]IN',open(f).read()):bad.append(f+': private data')
    return bad
def score(full):
    B=json.load(open(T+'/bench.json'));B=B if full else B[::4]
    with P(4) as p:return sum(p.map(lambda x:'lean: checked' in law('lean',x['axioms'],x['theorem'],t=25),B)),len(B)
if __name__=='__main__':
    t=time.time();bad=files()
    with P(4) as p:bad+=['test failed: '+k for k,ok in zip(TESTS,p.map(lambda f:f(),TESTS.values())) if not ok]
    s=score('--full' in sys.argv);print(json.dumps({'ok':not bad,'problems':bad,'score':s[0],'of':s[1],'seconds':round(time.time()-t)}));sys.exit(bool(bad))
