"""python3 build_page.py JUDGE_JOURNAL_OR_RESULT -> page/lives.json and the drawings"""
import json,sys
if sys.argv[1].endswith('.jsonl'):
    rs=[j['result'] for j in map(json.loads,open(sys.argv[1])) if j.get('type')=='result' and j.get('result')]
else:
    d=json.load(open(sys.argv[1]));d=d.get('result',d);rs=d['judges']+[{'findings':d['library']}]
I=json.load(open('judge_args.json'))['items'];J=[{q['n']:q['score'] for q in r['scores']} for r in rs if 'scores' in r];L={f['id']:f for r in rs for f in r.get('findings',[])}
sc={x['id']:[j[i+1] for j in J] for i,x in enumerate(I)};A={(x:=json.loads(l))['id']:x for l in open('accepted.jsonl')};out=[]
for s in json.load(open('result.json'))['result']:
    for l in s['lives']:
        f=f"{s['school']}-{l['g']}";open(f'page/{f}.svg','w').write(l['drawing_svg'])
        T=[{'s':t['statement'],'w':t['words'],'ok':A[f'{f}-{k+1}']['ok'],'steps':A[f'{f}-{k+1}']['steps'],'two':A[f'{f}-{k+1}']['spass']=='proved','score':sc.get(f'{f}-{k+1}'),'lib':(lambda q:q and {'v':q['verdict'],'e':q['explanation'],'src':q['sources']})(L.get(f'{f}-{k+1}'))} for k,t in enumerate(l['theorems'])]
        out.append({'id':f,'school':s['school'],'g':l['g'],'name':l['name'],'ax':l['axioms'],'mean':l['meaning'],'book':l['book'],'conj':l['conjecture'],'to':l['drawing_for'],'title':l['drawing_title'],'thm':T})
R=[{'s':x['theorem'],'ax':x['axioms'],'score':sc[x['id']]} for x in I if x['id'].startswith('rival')]
json.dump({'lives':out,'rival':R},open('page/lives.json','w'),ensure_ascii=False);print(len(out),len(R),len(L))
