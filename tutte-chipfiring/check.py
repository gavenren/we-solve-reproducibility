"""Tutte polynomial vs recurrent sandpiles.
For every connected simple graph on <= 6 vertices (nauty-geng -c), sink q = vertex 0:
 (1) T_G from the rank-generating (subset) expansion;
 (2) Tutte's activity expansion sum_T x^{int(T)} y^{ext(T)} (edges in input order) equals T_G;
 (3) Rec(G,q) by Dhar's burning test; Merino: sum_c y^{lev(c)} = T_G(1,y), lev(c) = sum c - |E| + deg q;
 (4) hence a level-preserving bijection eta: trees -> Rec exists, and J_eta = int o eta^{-1} gives
     T_G(x,y) = sum_c x^{J(c)} y^{lev(c)} (constructed explicitly and re-summed);
 (5) cycles C_n, n = 3..12: Rec = all-ones (level 1) + n-1 one-zero configs (level 0); T = x+...+x^{n-1}+y;
     the rooted reflection i -> -i pairs zero positions i, n-i, so any reflection-invariant J repeats an exponent
     while T has distinct x-powers: no invariant positive-monomial statistic. Orientation-based J(c) = position of the zero
     works."""
import subprocess, itertools, sys
from collections import Counter
from sympy import symbols, expand, Poly
X,Y=symbols('x y')

def graphs(n):
    out=subprocess.run(['nauty-geng','-cq',str(n)],capture_output=True,text=True).stdout.split()
    for g6 in out:
        data=[ord(ch)-63 for ch in g6[1:]]; bits=[]
        for v in data: bits+= [(v>>(5-i))&1 for i in range(6)]
        E=[]; k=0
        for j in range(1,n):
            for i in range(j):
                if bits[k]: E.append((i,j))
                k+=1
        yield E

def comps(n,edges):
    p=list(range(n))
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    c=n
    for u,v in edges:
        a,b=f(u),f(v)
        if a!=b: p[a]=b; c-=1
    return c

def tutte_subset(n,E):
    rE=n-comps(n,E); T=Counter()
    for k in range(len(E)+1):
        for A in itertools.combinations(E,k):
            rA=n-comps(n,A); T[(rE-rA,len(A)-rA)]+=1
    return expand(sum(c*(X-1)**a*(Y-1)**b for (a,b),c in T.items()))

def tutte_activity(n,E):
    m=len(E); res=Counter(); trees=[]
    for T in itertools.combinations(range(m),n-1):
        if comps(n,[E[i] for i in T])!=1: continue
        Ts=set(T); ia=ea=0
        for e in range(m):
            if e in Ts:
                # internally active: e smallest in its fundamental cut
                rest=[E[i] for i in Ts if i!=e]
                # cut = edges joining the two components of T - e
                p=list(range(n))
                def f(a):
                    while p[a]!=a: a=p[a]
                    return a
                for u,v in rest:
                    a,b=f(u),f(v)
                    if a!=b: p[a]=b
                cut=[i for i in range(m) if f(E[i][0])!=f(E[i][1])]
                if min(cut)==e: ia+=1
            else:
                # externally active: e smallest in fundamental cycle
                # cycle edges: tree edges whose removal separates endpoints of e
                cyc=[e]
                for t in Ts:
                    rest=[E[i] for i in Ts if i!=t]
                    if comps(n,rest+[E[e]])==1: cyc.append(t)
                if min(cyc)==e: ea+=1
        res[(ia,ea)]+=1; trees.append((ia,ea))
    return expand(sum(c*X**a*Y**b for (a,b),c in res.items())), trees

def recurrent(n,E,q=0):
    deg=[0]*n; adj=[[] for _ in range(n)]
    for u,v in E: deg[u]+=1;deg[v]+=1;adj[u].append(v);adj[v].append(u)
    ns=[v for v in range(n) if v!=q]; R=[]
    for vals in itertools.product(*[range(deg[v]) for v in ns]):
        c=dict(zip(ns,vals)); burnt={q}; changed=True
        while changed:
            changed=False
            for v in ns:
                if v in burnt: continue
                if c[v]>=sum(1 for w in adj[v] if w not in burnt): burnt.add(v); changed=True
        if len(burnt)==n: R.append(sum(vals)-len(E)+deg[q])
    return R

total=0
for n in range(2,int(sys.argv[1])+1 if len(sys.argv)>1 else 7):
    cnt=0
    for E in graphs(n):
        T=tutte_subset(n,E); Ta,trees=tutte_activity(n,E); assert expand(T-Ta)==0
        levs=recurrent(n,E)
        assert expand(sum(Y**l for l in levs)-T.subs(X,1))==0
        # bijection eta: match trees with ext=l to recurrent configs of level l
        byl={}
        for ia,ea in trees: byl.setdefault(ea,[]).append(ia)
        assert Counter(levs)==Counter({k:len(v) for k,v in byl.items()})
        S=0; used=Counter()
        for l in levs:
            S+=X**byl[l][used[l]]*Y**l; used[l]+=1
        assert expand(S-T)==0
        cnt+=1
    total+=cnt; print(f"n={n}: {cnt} connected graphs, all checks pass")
for n in range(3,13):
    E=[(i,(i+1)%n) for i in range(n)]
    T=tutte_subset(n,E); assert expand(T-(sum(X**k for k in range(1,n))+Y))==0
    levs=recurrent(n,E); assert sorted(levs)==[0]*(n-1)+[1]
print("cycles C_3..C_12: T = x+...+x^{n-1}+y and Rec = (n-1) level-0 + 1 level-1 configs: OK")
