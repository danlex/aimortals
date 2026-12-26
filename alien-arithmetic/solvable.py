# Can the hidden law be recovered from the shown data alone? Knows only the law's general shape.
import json,sys,itertools,random
def null(rows,n,P):
    M=[r[:] for r in rows];piv=[];k=0
    for c in range(n):
        j=next((i for i in range(k,len(M)) if M[i][c]%P),None)
        if j is None: continue
        M[k],M[j]=M[j],M[k];v=pow(M[k][c],-1,P);M[k]=[x*v%P for x in M[k]]
        for i in range(len(M)):
            if i!=k and M[i][c]: f=M[i][c];M[i]=[(x-f*z)%P for x,z in zip(M[i],M[k])]
        piv.append(c);k+=1
    out=[]
    for f in (c for c in range(n) if c not in piv):
        v=[0]*n;v[f]=1
        for i,c in enumerate(piv): v[c]=-M[i][f]%P
        out.append(v)
    return out
rnd=random.Random(1);comb=lambda B,P:[sum(k*b[i] for k,b in zip(ks,B))%P for i in range(len(B[0]))] if (ks:=[rnd.randrange(P) for _ in B]) else None
def solve(obs):
    rows=[]
    for a,b,c in obs: r=[0]*16;r[a]+=1;r[b]+=1;r[c]+=1;r[15]=-1;rows.append([x%3 for x in r])
    B=null(rows,16,3)
    ys=set()
    for ks in itertools.product(range(3),repeat=min(len(B),5)):
        v=[sum(k*b[i] for k,b in zip(ks,B))%3 for i in range(16)]
        if all(v[:15].count(f)==5 for f in range(3)):
            t=(-v[0])%3;v=[(e+t)%3 for e in v[:15]]+[v[15]];ys.add(tuple(v))
    for y in ys:
        for pq in itertools.product(range(1,5),repeat=6):
            p,q=pq[:3],pq[3:];R=[]
            for a,b,c in obs:
                r=[0]*24;i,j=y[a],y[b];r[a]+=p[i];r[b]+=q[j];r[c]-=1;r[15+3*i+j]+=1;R.append([x%5 for x in r])
            N=null(R,24,5)
            if len(N)<4: continue
            for _ in range(400):
                v=comb(N,5)
                if len({(v[i],y[i]) for i in range(15)})==15:
                    inv={(v[i],y[i]):i for i in range(15)}
                    return lambda a,b:inv.get(((p[y[a]]*v[a]+q[y[b]]*v[b]+v[15+3*y[a]+y[b]])%5,(y[15]-y[a]-y[b])%3))
    return None
w=json.load(open(sys.argv[1]))[int(sys.argv[2])];T=w['T']
out=[]
for L in (3,4,5,6,8):
    obs=[(a,b,T[a][b]) for l in w['deck']['lives'][:L] for a,b in l];f=solve(obs)
    out.append(f'{L} lives: '+('no law fits' if f is None else str(sum(f(a,b)==T[a][b] for a,b in w['deck']['hold']))+'/40'))
print('world',w['w']+1,'lawful ' if w['law'] else 'lawless','|',' | '.join(out))
