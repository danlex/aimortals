import json,sys
ANSWERS=sys.argv[1]
src=open('score.py').read();ns={};sys.argv=['x','result.json',ANSWERS];exec(src[:src.index('out=[]\nfor c in R')],ns)
R=ns['R'];W=ns['W'];law=[w['T'] for w in W if w['law']];rnd=[ns['latin'](s) for s in range(100,300)]
for c in R:
    if c['law']:
        for l in c['lives']:
            if l['g']>=6:
                t=ns['child'](l['theorem_code']+ns['B'],{'N':ns['N'],'T':law+rnd});print('W',c['w']+1,'life',l['g'],'true in lawful worlds 1-3:',t[:3],'random tables:',sum(x is True for x in t[3:]),'/200 |',l['theorem'][:110])
# four-turn, checked directly in world 3 with the true houses
w=[x for x in W if x['law'] and x['w']==2][0];T=w['T'];xy=w['gen']['xy'];n=ok=0
for a in range(15):
    for b in range(15):
        if xy[a][1]==xy[b][1]:
            v=b
            for _ in range(4): v=T[a][v]
            n+=1;ok+=v==b
print('four-turn holds in',ok,'of',n,'same-house pairs; secret multipliers p,q',w['gen']['p'],w['gen']['q'])
