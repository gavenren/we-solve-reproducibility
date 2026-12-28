"""Exact W*(3) without any diameter bound. A set S={x_0<...<x_{k-1}} of reals forces a monochromatic 3-AP in every 2-colouring
iff some family E of 'midpoint triples' (i<j<k, x_j=(x_i+x_k)/2) is not 2-colourable. Search over E by branching on an
uncovered colouring (choosing the colouring with fewest candidate triples); each partial E is kept only if the LP
  x_0=0, x_{i+1}-x_i>=1, 2x_j-x_i-x_k=0 for (i,j,k) in E
is feasible (scale invariance makes '>=1' equivalent to strict increase; rational data gives rational, hence integer, points).
Reports whether a k-element witness exists."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
def feasible(k,E):
    A_eq=[[0]*k]; A_eq[0][0]=1; b_eq=[0]
    for i,j,l in E:
        row=[0]*k; row[i]-=1; row[l]-=1; row[j]+=2; A_eq.append(row); b_eq.append(0)
    A_ub=[]; b_ub=[]
    for i in range(k-1):
        row=[0]*k; row[i]=1; row[i+1]=-1; A_ub.append(row); b_ub.append(-1)
    r=linprog(np.zeros(k),A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=[(None,None)]*k,method='highs')
    return r.status==0, (r.x if r.status==0 else None)
def search(k):
    trip=list(itertools.combinations(range(k),3))
    cols=[tuple((m>>v)&1 for v in range(k)) for m in range(1<<(k-1))]
    seen=set(); nodes=[0]
    def dfs(E):
        nodes[0]+=1
        key=frozenset(E)
        if key in seen: return None
        seen.add(key)
        best=None
        for c in cols:
            if any(c[a]==c[b]==c[d] for a,b,d in E): continue
            opts=[t for t in trip if c[t[0]]==c[t[1]]==c[t[2]]]
            if best is None or len(opts)<len(best): best=opts
            if not opts: return None
        if best is None: return E
        for t in best:
            E2=E+[t]
            ok,_=feasible(k,E2)
            if ok:
                r=dfs(E2)
                if r is not None: return r
        return None
    res=dfs([])
    return res,nodes[0]
for k in range(5,int(sys.argv[1])+1):
    E,nodes=search(k)
    if E is None: print(f"k={k}: no witness (exhaustive, {nodes} search nodes)",flush=True)
    else:
        ok,x=feasible(k,E); print(f"k={k}: WITNESS E={E}, realisation {x}",flush=True)
