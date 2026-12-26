"""The self-improvement loop. Stop hook: python3 rsi.py stop   |   python3 rsi.py off / on / history
After a turn that did real work it asks once for one improvement. When that ends, check.py decides: keep or undo.
Everything is versioned in a local git repository inside .claude. It never pushes."""
import json,os,subprocess,sys,time
T=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(T);ST=R+'/state.json';MIN=5
PROTECTED=['settings.json','tools/check.py','tools/bench.json','tools/rsi.py','skills/improve/SKILL.md','agents/improver.md','CLAUDE.md','.gitignore','HISTORY.jsonl']
ALLOWED=('LESSONS.md','skills/','agents/','tools/')
def git(*a):return subprocess.run(['git','-C',R,'-c','user.name=Claude','-c','user.email=noreply@anthropic.com',*a],capture_output=True,text=True)
def load():
    try:return json.load(open(ST))
    except Exception:return{}
def save(s):json.dump(s,open(ST,'w'))
def snap(m):git('add','-A');git('commit','-qm',m)
def changed():
    return [l[3:].strip('"') for l in git('status','--porcelain','-uall').stdout.split('\n') if l]
def tools_used(path):
    """tool calls since the last message a person typed"""
    n=0
    try:L=open(path).read().split('\n')
    except Exception:return 0
    for l in reversed(L):
        try:m=json.loads(l)
        except Exception:continue
        c=(m.get('message') or {}).get('content') if isinstance(m.get('message'),dict) else None
        if m.get('type')=='assistant' and isinstance(c,list):n+=sum(b.get('type')=='tool_use' for b in c)
        if m.get('type')=='user' and not m.get('isMeta') and (isinstance(c,str) or isinstance(c,list) and not any(b.get('type')=='tool_result' for b in c)):break
    return n
def check():
    try:r=subprocess.run([sys.executable,T+'/check.py'],capture_output=True,text=True,timeout=100);return json.loads(r.stdout.strip().split('\n')[-1])
    except Exception as e:return{'ok':False,'problems':[f'check did not finish: {type(e).__name__}'],'score':-1}
def undo():git('reset','-q','--hard','HEAD');git('clean','-qfd')
def judge(s):
    """keep or undo what the improvement step changed"""
    C=changed()
    if not C:return'No change this turn.'
    note=open(R+'/note.txt').read().strip()[:200] if os.path.exists(R+'/note.txt') else ''
    bad=[c for c in C if c in PROTECTED or not c.startswith(ALLOWED)]
    r=check() if not bad else{'ok':False,'problems':['protected or outside the allowed files: '+', '.join(bad)],'score':None}
    keep=r['ok'] and r['score']>=s.get('score',0)
    if r['ok'] and not keep:r['problems']=[f"score fell from {s.get('score')} to {r['score']}"]
    if not keep:undo()
    with open(R+'/HISTORY.jsonl','a') as f:f.write(json.dumps({'time':time.strftime('%Y-%m-%d %H:%M'),'kept':keep,'files':C,'note':note,'score':r['score'],'before':s.get('score'),'problems':r['problems']})+'\n')
    if keep:s['score']=r['score']
    snap(('feat: ' if keep else 'chore: reject ')+(note or 'improve '+', '.join(C))[:90])
    return f"Self-improvement kept: {note or ', '.join(C)} (score {r['score']} of {r.get('of')})" if keep else 'Self-improvement undone: '+'; '.join(r['problems'])[:300]
def stop(inp):
    s=load()
    if s.get('off'):return
    if s.get('pending'):
        s['pending']=False;save(s);m=judge(s);save(s);return{'systemMessage':m}
    if inp.get('stop_hook_active') or tools_used(inp.get('transcript_path',''))<MIN:return
    snap('chore: snapshot before improvement')
    if os.path.exists(R+'/note.txt'):os.unlink(R+'/note.txt')
    s['pending']=True;save(s)
    return{'decision':'block','reason':f'Self-improvement step, asked for by the user and run once per turn. Load the "improve" skill (or read {R}/skills/improve/SKILL.md) and follow it: make at most ONE small change based on evidence from this turn, or none. Do not repeat your answer to the user.'}
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else ''
    if a=='stop':
        try:o=stop(json.load(sys.stdin))
        except Exception as e:o={'systemMessage':f'Self-improvement skipped: {type(e).__name__}: {e}'[:200]}
        if o:print(json.dumps(o))
    elif a in('on','off'):s=load();s['off']=a=='off';s['pending']=False;save(s);print('self-improvement',a)
    elif a=='history':print(open(R+'/HISTORY.jsonl').read() if os.path.exists(R+'/HISTORY.jsonl') else 'nothing yet')
    elif a=='baseline':s=load();s['score']=check()['score'];save(s);print(s)
    else:print(__doc__)
