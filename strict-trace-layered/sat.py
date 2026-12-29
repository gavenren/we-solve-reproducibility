"""Record prb_fa2c07f1: A_i = I + M_i, M_i oriented 0/1 with zero diagonal, sum_i outdeg_{M_i}(v) >= n for all v.
Conjecture: tr(A_1...A_t) > n, i.e. there is a cycle v_1 -> ... -> v_k -> v_1 (k>=2, distinct vertices) whose arcs
come from matrices with strictly increasing indices i_1 < ... < i_k (cyclically from a suitable start = layered return).
SAT search for counterexamples (no such cycle) for small n, t.  UNSAT = conjecture holds for that (n,t)."""
import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
import numpy as np
def run(n,t,lb=None):
    lb=n if lb is None else lb
    var={}; top=[0]
    def x(i,u,v):
        if (i,u,v) not in var: top[0]+=1; var[(i,u,v)]=top[0]
        return var[(i,u,v)]
    cl=[]
    for i in range(t):
        for u in range(n):
            for v in range(u+1,n): cl.append([-x(i,u,v),-x(i,v,u)])
    # forbid increasing-colour cycles of length k (2<=k<=min(t,n)), as sequences starting at the smallest colour
    for k in range(2,min(t,n)+1):
        for cols in itertools.combinations(range(t),k):
            for vs in itertools.permutations(range(n),k):
                cl.append([-x(cols[j],vs[j],vs[(j+1)%k]) for j in range(k)])
    for u in range(n):
        lits=[x(i,u,v) for i in range(t) for v in range(n) if v!=u]
        enc=CardEnc.atleast(lits,bound=lb,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],enc.nv); cl+=enc.clauses
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        r=s.solve(); m=s.get_model() if r else None
    if r:
        M=[np.zeros((n,n),dtype=int) for _ in range(t)]
        pos=set(l for l in m if l>0)
        for (i,u,v),k in var.items():
            if k in pos: M[i][u,v]=1
        P=np.eye(n,dtype=int)
        for i in range(t): P=P@(np.eye(n,dtype=int)+M[i])
        return True, int(np.trace(P)), M
    return False, None, None
if __name__=="__main__" and len(sys.argv)>1:
    n,t=int(sys.argv[1]),int(sys.argv[2]); lb=int(sys.argv[3]) if len(sys.argv)>3 else None
    t0=time.time(); r,tr,M=run(n,t,lb)
    if lb is None:
        print(f"t={t}, n={n}, load>=n: {'COUNTEREXAMPLE found, trace='+str(tr) if r else 'UNSAT (conjecture holds)'} ({time.time()-t0:.1f}s)",flush=True)
        if r: print([Mi.tolist() for Mi in M])
    else:
        print(f"relaxed t={t}, n={n}, load>={lb}: {'instance found, trace='+str(tr)+', M1==M2: '+str(bool((M[0]==M[1]).all()))+', outdegrees '+str(M[0].sum(1).tolist()) if r else 'none'}",flush=True)
