"""Edge-coloured version (each arc one label) of the reconstructed DeVos average inequality: SAT search, no rainbow cycle hypothesis."""
import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
def run(n,d,disjoint=True):
    k=len(d); top=[0]
    def new(): top[0]+=1; return top[0]
    x={(i,u,v):new() for i in range(k) for u in range(n) for v in range(n) if u!=v}
    cl=[]
    def card(l,b,f):
        e=f(l,bound=b,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl.extend(e.clauses)
    for i in range(k):
        for u in range(n): card([x[(i,u,v)] for v in range(n) if v!=u],d[i],CardEnc.atleast)
    for L in range(2,min(n,k)+1):
        for vs in itertools.permutations(range(n),L):
            if vs[0]!=min(vs): continue
            for labs in itertools.combinations(range(k),L):
                for s in range(L): cl.append([-x[(labs[j],vs[(s+j)%L],vs[(s+j+1)%L])] for j in range(L)])
    if disjoint:
        for u in range(n):
            for v in range(n):
                if u!=v:
                    for i in range(k):
                        for j in range(i+1,k): cl.append([-x[(i,u,v)],-x[(j,u,v)]])
    r={(l,v,w):new() for l in range(k+1) for v in range(n) for w in range(n)}
    for v in range(n):
        cl.append([r[(0,v,v)]])
        for l in range(k):
            for w in range(n):
                cl.append([-r[(l,v,w)],r[(l+1,v,w)]])
                for z in range(n):
                    if z!=w: cl.append([-r[(l,v,w)],-x[(l,w,z)],r[(l+1,v,z)]])
    card([r[(k,v,w)] for v in range(n) for w in range(n)],n*(1+sum(d))-1,CardEnc.atmost)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        ok=s.solve(); m=set(l for l in s.get_model() if l>0) if ok else set()
    return ok,sorted(key for key,val in x.items() if val in m)
n=int(sys.argv[1]); k=int(sys.argv[2])
for d in itertools.product(range(1,n),repeat=k):
    if sum(d)>n-1: continue
    t=time.time(); ok,a=run(n,d)
    print(f"n={n} d={d}: {'VIOLATION '+str(a) if ok else 'UNSAT'} ({time.time()-t:.1f}s)",flush=True)
