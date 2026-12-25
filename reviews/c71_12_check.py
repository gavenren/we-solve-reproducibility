"""Independent exact check of ECON-C71-12-A3 (fixed-model nonarrival near patience).
Written from the problem statement, not from the attempt's verifier.
Rebuilds laminar states, payoffs, moves; for several alpha it solves the Bellman
system for p_alpha = (1-alpha)I + alpha Q exactly at delta = 3/(3+alpha) and checks
(E1)-(E3) literally, with C(x) and F(x) as defined in the statement."""
from fractions import Fraction as Fr
from itertools import combinations
P4=[1,2,4,8]; NN=15
subs=[m for m in range(1,16) if bin(m).count('1')>=2]
def laminar(fam): return all((a&b)==0 or (a&b)==a or (a&b)==b for a,b in combinations(fam,2))
states=[frozenset(f) for r in range(len(subs)+1) for f in combinations(subs,r) if laminar(f)]
print("states:",len(states))
def top(x):
    mx=[K for K in x if not any(K!=L and (K&L)==K for L in x)]
    cov=0
    for K in mx: cov|=K
    return mx+[i for i in P4 if not cov&i]
v={}
v[(15,frozenset([15]))]=256; v[(3,frozenset([3,4,8]))]=240
v[(12,frozenset([3,12]))]=240; v[(4,frozenset([1,2,4,8]))]=112; v[(8,frozenset([1,2,4,8]))]=128
memo={}
def pay(x):
    if x in memo: return memo[x]
    P=top(x); Pf=frozenset(P); out={}
    for K in P:
        val=Fr(v.get((K,Pf),0))
        if bin(K).count('1')==1: out[K]=val
        else:
            xm=x-{K}; pm=pay(xm); s=sum(pm[j] for j in P4 if K&j)
            for j in P4:
                if K&j: out[j]=pm[j]+(val-s)/bin(K).count('1')
    memo[x]=out; return out
# assumptions
for x in states:
    p=pay(x); V=sum(p.values())
    assert V==(256 if 15 in x else V) and (15 in x or V<=240)
    for K in x:
        if K in top(x):
            pm=pay(x-{K}); D=sum(p[j]-pm[j] for j in P4 if K&j)
            for i in P4:
                if K&i: assert p[i]==pm[i]+D/bin(K).count('1')
print("gamma:",256-max(sum(pay(x).values()) for x in states if 15 not in x))
def moves(x):
    P=top(x); out=[]
    for r in range(2,len(P)+1):
        for A in combinations(P,r):
            K=sum(A); out.append((frozenset(x|{K}),frozenset(j for j in P4 if K&j),'merge'))
    for K in x:
        for i in P4:
            if K&i: out.append((frozenset(L for L in x if (K&L)!=K),frozenset([i]),'term'))
    for i in P4: out.append((x,frozenset([i]),'stay'))
    return out
print("moves incl. stays:",sum(len(moves(x)) for x in states))
idx={x:n for n,x in enumerate(states)}
x0=frozenset();x1=frozenset([3]);x2=frozenset([3,12]);x3=frozenset([12]);C0=[x0,x1,x2,x3]
Q={x:{} for x in states}
for j,x in enumerate(C0): Q[x]={x:Fr(2,3),C0[(j+1)%4]:Fr(1,3)}
Q[frozenset([3,12,15])]={frozenset([3,12,15]):Fr(3,8),x3:Fr(3,8),x2:Fr(1,4)}
for pr in ([5,10],[6,9]):
    x=frozenset(pr); g=frozenset(pr+[15])
    Q[x]={x:Fr(1,4),g:Fr(1,4),frozenset([pr[0]]):Fr(1,4),frozenset([pr[1]]):Fr(1,4)}
    Q[g]={g:Fr(1)}
for x in states:
    if not Q[x]: Q[x]={x:Fr(1,2),(x1 if 3 in x else x0):Fr(1,2)}
for x in states:
    assert sum(Q[x].values())==1
    tg={m[0] for m in moves(x) if m[2]!='stay'}
    assert all(y in tg for y in Q[x] if y!=x), x
def solve(p,delta):
    n=len(states); res={}
    for i in P4:
        A=[[(Fr(1) if a==b else Fr(0))-delta*p[states[a]].get(states[b],0) for b in range(n)]+[(1-delta)*pay(states[a])[i]] for a in range(n)]
        for c in range(n):
            r=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[r]=A[r],A[c]
            pv=A[c][c]; A[c]=[t/pv for t in A[c]]
            for r2 in range(n):
                if r2!=c and A[r2][c]!=0:
                    f=A[r2][c]; A[r2]=[s-f*t for s,t in zip(A[r2],A[c])]
        res[i]={states[a]:A[a][n] for a in range(n)}
    return res
def check(alpha):
    delta=Fr(3)/(3+alpha)
    p={x:{y:alpha*q for y,q in Q[x].items() if y!=x} for x in states}
    for x in states: p[x][x]=1-sum(p[x].values())
    l=solve(p,delta)
    lp={i:{x:sum(q*l[i][y] for y,q in p[x].items()) for x in states} for i in P4}
    ok=True; minmargin=None
    for x in states:
        M=moves(x)
        def strict(i,a,b): return l[i][a]>l[i][b] or (l[i][a]==l[i][b] and a==x and b!=x)
        def weak(i,a,b): return not strict(i,b,a)
        prof=[m for m in M if all(l[i][m[0]]>=lp[i][x] for i in m[1])]
        undom=[m for m in M if not any(m2[1]<=m[1] and all(strict(i,m2[0],m[0]) for i in m2[1]) for m2 in M)]
        Cx=[m for m in prof if m in undom]
        Fx=[m for m in Cx if any(all(weak(i,m[0],m2[0]) for m2 in Cx) for i in P4)]
        e1=all(any(m[0]==y for m in Cx) for y in p[x] if y!=x and p[x][y]>0)
        e2=(not any(m[2]!='stay' for m in Cx)) or p[x][x]<1
        e3=all(p[x].get(m[0],0)>0 for m in Fx)
        ok&=e1 and e2 and e3
        for m in undom:
            if m[2]!='stay':
                for i in m[1]:
                    g=l[i][m[0]]-lp[i][x]; minmargin=g if minmargin is None else min(minmargin,g)
    # nonarrival: C0 closed under p
    closed=all(set(p[x])<=set(C0) for x in C0) and not any(15 in x for x in C0)
    return ok,closed,minmargin,delta
for alpha in [Fr(15,3496),Fr(1,1000),Fr(1,10**6),Fr(16,3496),Fr(1,50),Fr(1,5)]:
    ok,closed,mm,d=check(alpha)
    print(f"alpha={alpha}  delta={d}  (E1)-(E3) all states: {ok}  C0 closed: {closed}  min profit margin of undominated moves: {mm}")
# eta, B from the auxiliary table
L=solve({x:Q[x] for x in states},Fr(3,4))
H={i:{x:sum(q*L[i][y] for y,q in Q[x].items()) for x in states} for i in P4}
B=max(abs(H[i][x]-L[i][x]) for i in P4 for x in states)
eta=None
for x in states:
    M=moves(x)
    strict=lambda i,a,b: L[i][a]>L[i][b] or (L[i][a]==L[i][b] and a==x and b!=x)
    for m in M:
        if m[2]=='stay': continue
        if any(m2[1]<=m[1] and all(strict(i,m2[0],m[0]) for i in m2[1]) for m2 in M): continue
        assert m[0] in Q[x], ("undominated target not supported",x,m)
        for i in m[1]:
            g=L[i][m[0]]-L[i][x]; eta=g if eta is None else min(eta,g)
    # converse: every supported target has an undominated moving witness
    for y in Q[x]:
        if y!=x: assert any(m[0]==y and m[2]!='stay' and not any(m2[1]<=m[1] and all(strict(i,m2[0],m[0]) for i in m2[1]) for m2 in M) for m in M)
print("eta =",eta," B =",B," alpha0 =",min(1,eta/(2*B))," delta_min =",3/(3+min(1,eta/(2*B))))
print("L(empty) =",[L[i][x0] for i in P4],"  L({3,12,15}) =",[L[i][frozenset([3,12,15])] for i in P4])
