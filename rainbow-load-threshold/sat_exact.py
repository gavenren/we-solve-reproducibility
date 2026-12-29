# Same as sat.py but with exact loads (WLOG: deleting label incidences keeps an instance rainbow-cycle-free) and a totalizer encoding.
"""Load-threshold principle (record prb_93e15201): label sets E_1..E_k of arcs of a loopless digraph on n vertices
(overlaps allowed), Lambda(v) = sum_i outdeg_{E_i}(v) >= n for all v  ==>  a rainbow directed cycle exists
(distinct vertices, distinct labels, any order).  SAT search for counterexamples, small n and k.
mode 'any': antiparallel arcs allowed; mode 'oriented': the union digraph G has no 2-cycles."""
import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
def run(n,k,mode):
    var={}; top=[0]
    def x(i,u,v):
        if (i,u,v) not in var: top[0]+=1; var[(i,u,v)]=top[0]
        return var[(i,u,v)]
    cl=[]
    if mode=='oriented':
        for u in range(n):
            for v in range(u+1,n):
                for i in range(k):
                    for j in range(k): cl.append([-x(i,u,v),-x(j,v,u)])
    for L in range(2,min(n,k)+1):
        for vs in itertools.permutations(range(n),L):
            if vs[0]!=min(vs): continue
            for labs in itertools.permutations(range(k),L):
                cl.append([-x(labs[j],vs[j],vs[(j+1)%L]) for j in range(L)])
    for u in range(n):
        lits=[x(i,u,v) for i in range(k) for v in range(n) if v!=u]
        enc=CardEnc.equals(lits,bound=n,top_id=top[0],encoding=EncType.totalizer); top[0]=max(top[0],enc.nv); cl+=enc.clauses
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        r=s.solve(); m=set(l for l in s.get_model() if l>0) if r else set()
    return r, sorted(key for key,val in var.items() if val in m)
n,k,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
t=time.time(); r,arcs=run(n,k,mode)
print(f"n={n}, k={k}, mode={mode}: {'COUNTEREXAMPLE '+str(arcs) if r else 'UNSAT (principle holds)'} ({time.time()-t:.1f}s)",flush=True)
