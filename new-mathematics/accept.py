"""acceptance rules of PROTOCOL.md. accept(axioms, theorem) -> dict"""
from referee import *
def loose(ax,th,N=5,sec=6):
    for n in range(2,N+1):
        T=find(ax,n,th,sec)
        if T and T!='timeout':return n
def accept(a,t,sec=30):
    r={'axioms':a,'theorem':t}
    try:ax,th=axioms(a),theorem(t)
    except SystemExit as e:return {**r,'ok':False,'why':str(e)}
    if len(ax)==1 and ops(ax[0][0])+ops(ax[0][1])<=4:return {**r,'ok':False,'why':'single axiom with at most 4 operations'}
    p=eprove(ax,th,sec);r['steps']=p[1]
    if p[0]!='proved':return {**r,'ok':False,'why':'E: '+p[0]}
    r['spass']=spass(ax,th,sec)
    for c in('x*y=x','x*y=y','x*y=z*w'):
        if not loose(ax,theorem(c),7):return {**r,'ok':False,'why':'may force '+c}
    for i in range(len(ax)):
        if not loose(ax[:i]+ax[i+1:],th):return {**r,'ok':False,'why':'axiom %d may be unnecessary'%(i+1)}
    return {**r,'ok':True}
