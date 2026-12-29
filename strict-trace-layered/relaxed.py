"""Relaxed two-matrix classification (record): with loads >= n-1 and no increasing 2-cycle (trace = n),
the only solutions should be M1 = M2 = a regular tournament.  We add the clause 'NOT (M1 = M2 and M1 is a tournament)'
and expect UNSAT; regularity is then forced by the load bound (a tournament with all outdegrees >= (n-1)/2 is regular)."""
import sys, itertools
sys.argv=[sys.argv[0]]
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
for n in range(2,9):
    var={}; top=[0]
    def x(i,u,v):
        if (i,u,v) not in var: top[0]+=1; var[(i,u,v)]=top[0]
        return var[(i,u,v)]
    cl=[]
    for i in range(2):
        for u in range(n):
            for v in range(u+1,n): cl.append([-x(i,u,v),-x(i,v,u)])
    for u,v in itertools.permutations(range(n),2): cl.append([-x(0,u,v),-x(1,v,u)])
    for u in range(n):
        lits=[x(i,u,v) for i in range(2) for v in range(n) if v!=u]
        enc=CardEnc.atleast(lits,bound=n-1,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],enc.nv); cl+=enc.clauses
    # "bad" indicator: some (u,v) with x0 != x1, or some pair u<v with neither direction in M1
    bad=[]
    for u,v in itertools.permutations(range(n),2):
        top[0]+=1; b=top[0]; bad.append(b)   # b -> x0uv xor x1uv
        cl+=[[-b,x(0,u,v),x(1,u,v)],[-b,-x(0,u,v),-x(1,u,v)]]
    for u in range(n):
        for v in range(u+1,n):
            top[0]+=1; b=top[0]; bad.append(b); cl+=[[-b,-x(0,u,v)],[-b,-x(0,v,u)]]
    cl.append(bad)
    with Solver(name='cadical195',bootstrap_with=cl) as s: r=s.solve()
    print(f"n={n}: trace-equality instance with load>=n-1 other than M1=M2=tournament: {'EXISTS' if r else 'none (UNSAT)'}",flush=True)
