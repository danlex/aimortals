import json,sys
from accept import accept
i,n=int(sys.argv[1]),int(sys.argv[2]);X=[(s['school'],l['g'],k,l['axioms'],t['statement']) for s in json.load(open('result.json'))['result'] for l in s['lives'] for k,t in enumerate(l['theorems'])]
for j,(s,g,k,a,t) in enumerate(X):
    if j%n==i:print(json.dumps({'id':f'{s}-{g}-{k+1}',**accept(a,t)}),flush=True)
