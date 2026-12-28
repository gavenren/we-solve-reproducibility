"""Exact checks for the pentagon-lift / chip-firing record.
 (E) energy identity E(D - y L e_v) - E(D) = N(d-2)y^2 + 2 s y  (batch move, y = D_v < 0), and the
     unit-move identity E(D + L e_v) - E(D) = N(d + 2 D_v) - 2 s, exact rationals, random graphs/configs;
 (C) cycle games C_n with total s > 0: every random play (unit and batch) terminates within E(D0)/(2s) moves,
     energy strictly drops by >= 2s per move;
 (K) K_{2,m}, m = 3..12: the 2+m borrowing sequence returns to the initial configuration (period), s = m-2 > 0."""
from fractions import Fraction as F
import random, itertools
random.seed(1)

def lap(n,edges):
    L=[[0]*n for _ in range(n)]
    for u,v in edges: L[u][u]+=1;L[v][v]+=1;L[u][v]-=1;L[v][u]-=1
    return L

def inv(M):
    n=len(M); A=[[F(x) for x in r]+[F(int(i==j)) for j in range(n)] for i,r in enumerate(M)]
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [r[n:] for r in A]

def pinv(L):  # connected graph: L^+ = (L + J/N)^{-1} - J/N
    n=len(L); M=inv([[F(L[i][j])+F(1,n) for j in range(n)] for i in range(n)])
    return [[M[i][j]-F(1,n) for j in range(n)] for i in range(n)]

def energy(D,Lp):
    n=len(D); s=sum(D); tot=F(0)
    for o in range(n):
        x=[D[i]-(s if i==o else 0) for i in range(n)]
        tot+=sum(x[i]*Lp[i][j]*x[j] for i in range(n) for j in range(n))
    return tot

def connected(n,edges):
    adj={i:set() for i in range(n)}
    for u,v in edges: adj[u].add(v);adj[v].add(u)
    seen={0};st=[0]
    while st:
        u=st.pop()
        for w in adj[u]-seen: seen.add(w);st.append(w)
    return len(seen)==n

# (E)
cntE=0
for trial in range(300):
    n=random.randint(3,8)
    while True:
        edges=[e for e in itertools.combinations(range(n),2) if random.random()<0.5]
        if connected(n,edges): break
    L=lap(n,edges); Lp=pinv(L)
    D=[random.randint(-5,5) for _ in range(n)]
    s=sum(D); E0=energy(D,Lp)
    for v in range(n):
        d=L[v][v]; Dv=D[v]
        D1=[D[i]+L[i][v] for i in range(n)]
        assert energy(D1,Lp)-E0==n*(d+2*Dv)-2*s
        if Dv<0:
            y=Dv; D2=[D[i]-y*L[i][v] for i in range(n)]
            assert energy(D2,Lp)-E0==n*(d-2)*y*y+2*s*y
        cntE+=1
print("(E) energy identities exact on",cntE,"(graph, config, vertex) cases")

# (C)
mx=0; plays=0
for n in range(3,10):
    edges=[(i,(i+1)%n) for i in range(n)]; L=lap(n,edges); Lp=pinv(L)
    for trial in range(60):
        while True:
            D=[random.randint(-6,6) for _ in range(n)]
            if sum(D)>0: break
        s=sum(D); E=energy(D,Lp); bound=E/(2*s)
        for batch in (False,True):
            X=D[:]; Ec=E; moves=0
            while True:
                neg=[v for v in range(n) if X[v]<0]
                if not neg: break
                v=random.choice(neg); y=X[v]; t=-y if batch else 1
                X=[X[i]+t*L[i][v] for i in range(n)]
                En=energy(X,Lp); assert Ec-En>=2*s; Ec=En; moves+=1
                assert moves<=bound
            plays+=1; mx=max(mx,moves)
print("(C) cycle games n=3..9:",plays,"random plays terminated within E0/(2s); max moves",mx)

# (K)
for m in range(3,13):
    n=m+2; edges=[(u,w) for u in (0,1) for w in range(2,n)]; L=lap(n,edges)
    D0=[-1,-1]+[1]*m; X=D0[:]
    for v in [0,1]+list(range(2,n)):
        assert X[v]<0
        X=[X[i]+L[i][v] for i in range(n)]
    assert X==D0
print("(K) K_{2,m}, m=3..12: borrowing at both centres then all m leaves returns to start (every move legal); total m-2>0")
