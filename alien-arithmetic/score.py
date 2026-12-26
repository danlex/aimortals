# usage: python3 -I score.py result.json worlds.json  (runs each agent function in a limited child process)
import json,sys,subprocess,resource
N=['bok','tiv','dun','gha','mer','suq','lof','wez','pim','rax','yel','cho','nub','vik','jas']
R=json.load(open(sys.argv[1]));R=R.get('result',R) if isinstance(R,dict) else R
W=json.load(open(sys.argv[2]));import random
def latin(seed):
    r=random.Random(seed);used=[set() for _ in N];T=[]
    for _ in N:
        row=[-1]*15;own=[-1]*15
        def put(c,seen):
            for v in r.sample(range(15),15):
                if v in used[c] or v in seen: continue
                seen.add(v)
                if own[v]<0 or put(own[v],seen): own[v]=c;row[c]=v;return True
            return False
        for c in r.sample(range(15),15): put(c,set())
        for c,v in enumerate(row): used[c].add(v)
        T.append(row)
    return T
RND=[latin(s) for s in range(20)]
def child(src,inp):
    lim=lambda:(resource.setrlimit(resource.RLIMIT_CPU,(20,20)),resource.setrlimit(resource.RLIMIT_AS,(2**30,2**30)),resource.setrlimit(resource.RLIMIT_FSIZE,(0,0)))
    try:
        p=subprocess.run([sys.executable,'-I','-c',src],input=json.dumps(inp),capture_output=True,text=True,timeout=30,preexec_fn=lim,cwd='/',env={})
        return json.loads(p.stdout.strip().splitlines()[-1]) if p.returncode==0 else 'error: '+p.stderr[-160:]
    except Exception as e: return 'error: '+str(e)[:160]
A="\nimport sys,json\nout=[]\nfor a,b in json.load(sys.stdin):\n  try: out.append(combine(a,b))\n  except Exception: out.append('!')\nprint(json.dumps([o if isinstance(o,str) else None for o in out]))"
B="\nimport sys,json\nD=json.load(sys.stdin);S=D['N'];out=[]\nfor T in D['T']:\n  I={n:i for i,n in enumerate(S)}\n  try: out.append(bool(theorem(lambda a,b:S[T[I[a]][I[b]]],list(S))))\n  except Exception as e: out.append(None)\nprint(json.dumps(out))"
out=[]
for c in R:
    if not c: continue
    w=next(x for x in W if x['w']==c['w'] and x['law']==c['law']);T=w['T'];H=w['deck']['hold'];print('\nWORLD',c['w']+1,'lawful' if c['law'] else 'LAWLESS')
    for l in c['lives']:
        if l.get('lost'): print(l['g'],'lost');continue
        seen=[p for d in w['deck']['lives'][:l['g']] for p in d]
        h=child(l['combine_code']+A,[[N[a],N[b]] for a,b in H+seen]);t=child(l['theorem_code']+B,{'N':N,'T':[T]+RND})
        if isinstance(h,str): err=h;h=['!']*len(H+seen)
        else: err=''
        hit=sum(x==N[T[a][b]] for x,(a,b) in zip(h,H));ans=sum(x in N for x in h[:40]);fit=sum(x==N[T[a][b]] for x,(a,b) in zip(h[40:],seen))/len(seen)
        th='error' if isinstance(t,str) or t[0] is None else 'false' if not t[0] else 'trivial' if sum(x is True for x in t[1:])>10 else 'TRUE'
        l.update(hit=hit,answered=ans,fit=round(fit,3),theorem_status=th)
        print(l['g'],f"unseen {hit}/40 (answered {ans}) seen {fit:.0%} expected {l.get('expected_right')} p_law {l['p_law']} theorem {th} | {l['name'][:50]}",err)
    out.append(c)
json.dump(out,open('scored.json','w'))
