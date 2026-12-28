"""Exact small values of the FGLPS packing number P_r(2) (= s_r(K_3) by their Theorem 1.5):
least n admitting edge-disjoint triangle-free G_1..G_r on [n] such that every map c:[n]->[r] has an edge uv in G_i with
c(u)=c(v)=i. SAT (pysat CaDiCaL): one clause per colouring (r^n clauses). Symmetry breaking: none (sound)."""
import itertools, sys, time
from pysat.solvers import Cadical153
def solve(r,n):
    pairs=list(itertools.combinations(range(n),2)); var={}
    for i in range(r):
        for p in pairs: var[(i,p)]=len(var)+1
    S=Cadical153()
    for p in pairs:
        for i,j in itertools.combinations(range(r),2): S.add_clause([-var[(i,p)],-var[(j,p)]])
    for i in range(r):
        for a,b,c in itertools.combinations(range(n),3):
            S.add_clause([-var[(i,(a,b))],-var[(i,(a,c))],-var[(i,(b,c))]])
    for col in itertools.product(range(r),repeat=n):
        cl=[var[(col[u],(u,v))] for (u,v) in pairs if col[u]==col[v]]
        if not cl: S.delete(); return False,None
        S.add_clause(cl)
    ok=S.solve(); m=S.get_model() if ok else None; S.delete()
    if ok:
        ms=set(x for x in m if x>0)
        layers=[[p for p in pairs if var[(i,p)] in ms] for i in range(r)]
        return True,layers
    return False,None
NMAX=int(sys.argv[2]) if len(sys.argv)>2 else 99
for r in [int(sys.argv[1])]:
    n=int(sys.argv[3]) if len(sys.argv)>3 else r
    while n <= NMAX:
        t=time.time(); ok,L=solve(r,n)
        print(f"r={r}, n={n}: {'SAT' if ok else 'UNSAT'} ({time.time()-t:.1f}s)",flush=True)
        if ok:
            # independent verification of the witness
            for i,Li in enumerate(L):
                E=set(Li); assert not any(((a,b) in E and (a,c) in E and (b,c) in E) for a,b,c in itertools.combinations(range(n),3))
            assert all(len(set(L[i])&set(L[j]))==0 for i in range(r) for j in range(i))
            assert all(any(col[u]==col[v]==i for i in range(r) for (u,v) in L[i]) for col in itertools.product(range(r),repeat=n))
            print(f"  P_{r}(2) = {n}; witness layers verified: {L}")
            break
        n+=1
