"""python3 replay.py: a second prover (SPASS) rechecks E prover's proof one inference at a time, for accepted theorems SPASS could not prove alone."""
import re,json
from referee import *
from concurrent.futures import ThreadPoolExecutor as P
def top(s):
    out=[];d=0;c=''
    for ch in s:
        d+=(ch in '([')-(ch in ')]')
        if ch==',' and d==0:out.append(c.strip());c=''
        else:c+=ch
    return out+[c.strip()]
def replay(a,t):
    r=eprove(axioms(a),theorem(t),60);S={};todo=[]
    for l in r[2].split('\n'):
        m=re.match(r'(cnf|fof)\((.*)\)\.\s*(#.*)?$',l)
        if m:q=top(m[2]);S[q[0]]=(m[1],q[1],q[2],q[3] if len(q)>3 else '')
    def cl(k):
        kind,_,f,_=S[k];V=sorted(set(re.findall(r'\bX\d+\b',f))) if kind=='cnf' else []
        return '![%s]:(%s)'%(','.join(V),f) if V else '(%s)'%f
    setup=[]
    for k,(kind,role,f,src) in S.items():
        par=[p for p in dict.fromkeys(re.findall(r'\b(c_0_\d+|a\d+|goal)\b',src)) if p!=k and p in S]
        if not par or 'negat' in src or 'skolem' in src or 'esk' in f and not any('esk' in S[p][2] for p in par):setup.append((k,src[:90]));continue
        todo.append((k,par))
    def chk(x):
        k,par=x;txt=''.join('fof(p%d,axiom,%s).\n'%(i,cl(p)) for i,p in enumerate(par))+'fof(g,conjecture,%s).\n'%cl(k)
        o=run(['SPASS','-TPTP','-Auto','-PGiven=0','-PProblem=0','-TimeLimit=5'],txt,'.p',5);return k,'Proof found' in o,txt,o[-300:]
    with P(4) as p:R=list(p.map(chk,todo))
    return r[0],len(S),R,setup,S
if __name__=='__main__':
    for x in map(json.loads,open('accepted.jsonl')):
        if x['ok'] and x['spass']!='proved':
            v,n,R,setup,S=replay(x['axioms'],x['theorem']);bad=[q for q in R if not q[1]]
            print(x['id'],v,'steps',n,'rechecked',len(R)-len(bad),'of',len(R),'last step is a contradiction:',list(S.values())[-1][2],'| set-up steps',setup)
            for b in bad[:3]:print('  FAILED',b[0],b[2],b[3])
