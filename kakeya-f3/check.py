"""Finite-field Kakeya in F_q^3 (q prime), exact minima by SAT (pysat, Cadical153 + seqcounter cardinality).
For a set S of normalized directions (u,v,1), K(S) = min |E| over E containing a full line in each direction of S.
Checks the record's partial-direction bound: |S| > m q  =>  K(S) >= C(m+3,3)  (0 <= m <= q-1),
over ALL 511 nonempty S for q = 3 (q = 5 was too slow for this simple SAT encoding).
Also full Kakeya sets (all q^2+q+1 directions): compares with Dvir C(q+2,3), Bukh-Chao q^5/(2q-1)^2 and (q^3+q^2)/4."""
import itertools, random, sys
from math import comb
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
random.seed(2)
def min_kakeya(q,dirs,ub=None):
    pts=list(itertools.product(range(q),repeat=3)); idx={p:i+1 for i,p in enumerate(pts)}; nv=len(pts)
    clauses=[]; top=nv
    for dvec in dirs:
        # parallel classes: lines a + t d; pick representatives
        seen=set(); sel=[]
        for a in pts:
            line=frozenset(tuple((a[i]+t*dvec[i])%q for i in range(3)) for t in range(q))
            if line in seen: continue
            seen.add(line); top+=1; s=top; sel.append(s)
            for P in line: clauses.append([-s,idx[P]])
        clauses.append(sel)
    lo,hi=1,len(pts) if ub is None else ub
    best=None
    while lo<=hi:
        mid=(lo+hi)//2
        enc=CardEnc.atmost(lits=list(range(1,nv+1)),bound=mid,top_id=top,encoding=EncType.seqcounter)
        with Cadical153(bootstrap_with=clauses+enc.clauses) as S:
            if S.solve(): best=mid; hi=mid-1
            else: lo=mid+1
    return best
def all_dirs(q):
    D=[(u,v,1) for u in range(q) for v in range(q)]+[(1,v,0) for v in range(q)]+[(0,1,0)]
    return D
for q in (2,3):
    K=min_kakeya(q,all_dirs(q))
    print(f"q={q}: min Kakeya set in F_q^3 = {K}; Dvir C(q+2,3)={comb(q+2,3)}, Bukh-Chao q^5/(2q-1)^2={q**5/(2*q-1)**2:.3f}, (q^3+q^2)/4={(q**3+q**2)/4}, record's (q^3+q)/4={(q**3+q)/4}")
q=3; normal=[(u,v,1) for u in range(q) for v in range(q)]; viol=0; tab={}
for r in range(1,len(normal)+1):
    for S in itertools.combinations(normal,r):
        K=min_kakeya(q,S); m=(len(S)-1)//q
        tab.setdefault(len(S),set()).add(K)
        if K<comb(m+3,3): viol+=1
print("q=3, all",2**9-1,"nonempty S of normalized directions: violations of |S|>mq => K>=C(m+3,3):",viol)
print("  min K by |S|:",{s:min(v) for s,v in sorted(tab.items())}, " bound C(ceil(|S|/q)+2,3):",{s:comb(-(-s//q)+2,3) for s in sorted(tab)})
