"""Independent check (no SAT) of the overlapping-label violation for record prb_f3f9d5b2."""
import itertools
n=5
A={1:[(0,3),(0,4),(1,3),(1,4),(2,3),(2,4),(3,1),(3,2),(4,1),(4,2)], 2:[(0,4),(1,2),(2,1),(3,4),(4,3)]}
k=2
delta={i:min(sum(1 for (u,v) in A[i] if u==w) for w in range(n)) for i in A}
def R(v):
    S={v}
    for i in range(1,k+1): S|={b for (a,b) in A[i] if a in S}
    return S
# increasing cycles (cyclic order, any start) and rainbow cycles (any order); with k=2 only length 2 possible
inc=[(u,v) for (u,v) in A[1] if (v,u) in A[2]]
rain=inc+[(u,v) for (u,v) in A[2] if (v,u) in A[1]]
sizes=[len(R(v)) for v in range(n)]
print("delta =",delta," |R(v)| =",sizes," sum =",sum(sizes)," target n(1+sum delta) =",n*(1+sum(delta.values())))
print("increasing 2-cycles:",inc," rainbow 2-cycles:",rain," pairs carrying both labels:",sorted(set(A[1])&set(A[2])))
