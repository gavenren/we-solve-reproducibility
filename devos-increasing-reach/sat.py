"""Record prb_f3f9d5b2 (DeVos, CH workshop Conj 6.10, reconstructed). Labels 1..k, A_i arc sets on n vertices (a pair may
carry several labels; no loops). Increasing path: strictly increasing labels. R(v) = endpoints incl. v.
Hypothesis (option nocyc): no directed cycle v0->...->v_{m-1}->v0 whose labels are strictly increasing along it from some start.
Target: sum_v |R(v)| >= n(1+sum_i delta_i), delta_i = min outdegree in label i.  SAT search for violations with prescribed
minimum degrees d=(d_1..d_k) (outdeg_i(v) >= d_i for all v; then delta_i >= d_i, so a violation of the d-bound is a violation)."""
import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
def run(n,d,nocyc,pointwise=False):
    k=len(d); top=[0]; V={}
    def new(): top[0]+=1; return top[0]
    x={(i,u,v):new() for i in range(k) for u in range(n) for v in range(n) if u!=v}
    cl=[]
    def card_atleast(lits,b):
        e=CardEnc.atleast(lits,bound=b,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl.extend(e.clauses)
    def card_atmost(lits,b):
        e=CardEnc.atmost(lits,bound=b,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cl.extend(e.clauses)
    for i in range(k):
        for u in range(n): card_atleast([x[(i,u,v)] for v in range(n) if v!=u],d[i])
    if nocyc:
        for L in range(2,min(n,k)+1):
            for vs in itertools.permutations(range(n),L):
                if vs[0]!=min(vs): continue
                for labs in itertools.combinations(range(k),L):
                    for s in range(L):  # labels increasing starting at arc s
                        cl.append([-x[(labs[j],vs[(s+j)%L],vs[(s+j+1)%L])] for j in range(L)])
    # r[l][v][w]: w reachable from v by increasing path with labels < l (l=0..k); forced true by arcs
    r={(l,v,w):new() for l in range(k+1) for v in range(n) for w in range(n)}
    for v in range(n):
        cl.append([r[(0,v,v)]])
        for l in range(k):
            for w in range(n):
                cl.append([-r[(l,v,w)],r[(l+1,v,w)]])
                for z in range(n):
                    if z!=w: cl.append([-r[(l,v,w)],-x[(l,w,z)],r[(l+1,v,z)]])
    bound=n*(1+sum(d))
    if pointwise:  # some vertex 0 has |R| < 1+sum d
        card_atmost([r[(k,0,w)] for w in range(n)],sum(d))
    else:
        card_atmost([r[(k,v,w)] for v in range(n) for w in range(n)],bound-1)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        ok=s.solve(); m=set(l for l in s.get_model() if l>0) if ok else set()
    arcs=sorted(key for key,val in x.items() if val in m)
    return ok,arcs
if __name__=='__main__':
    n=int(sys.argv[1]); d=tuple(int(c) for c in sys.argv[2].split(',')); nocyc=sys.argv[3]=='nocyc'; pw=len(sys.argv)>4
    t=time.time(); ok,arcs=run(n,d,nocyc,pw)
    print(f"n={n} d={d} {'nocyc' if nocyc else 'any'} {'pointwise' if pw else 'average'}: {'VIOLATION '+str(arcs) if ok else 'UNSAT'} ({time.time()-t:.1f}s)",flush=True)
