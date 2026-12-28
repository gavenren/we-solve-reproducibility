"""f(m) = max over ALL finite hypergraphs with m edges of disc(H).
A vertex matters only through its membership vector (type) T in {0,1}^m minus 0. If type T has multiplicity n_T, a colouring
contributes k_T*T to the edge-sum vector, where k_T ranges over {-n_T, -n_T+2, ..., n_T}. This option set contains the
option set of multiplicity (n_T mod 2) ({0} or {-1,1}), so disc(H) <= disc(H mod 2). Hence f(m) = max over 0/1
multiplicities, exactly. (For m <= 3 we also recompute over multiplicities 0..3 as a cross-check.)
Computation: DP over types of the reachable set of edge-sum vectors."""
import itertools
def disc(types_mult,m):
    reach={tuple([0]*m)}
    for T,n in types_mult:
        steps=[k for k in range(-n,n+1) if (k-n)%2==0]
        reach={tuple(r[i]+k*T[i] for i in range(m)) for r in reach for k in steps}
    return min(max(abs(x) for x in r) for r in reach)
for m in range(1,5):
    types=[T for T in itertools.product((0,1),repeat=m) if any(T)]
    best=0; arg=None
    for mask in range(1,2**len(types)):
        fam=[(types[i],1) for i in range(len(types)) if mask>>i&1]
        dv=disc(fam,m)
        if dv>best: best,arg=dv,[t for t,_ in fam]
    line=f"m={m}: max disc over 0/1 type-multiplicities = {best}, e.g. types {arg}"
    if m<=3:
        b2=0
        for mult in itertools.product(range(4),repeat=len(types)):
            if any(mult): b2=max(b2,disc([(t,n) for t,n in zip(types,mult) if n],m))
        line+=f"; over multiplicities 0..3: {b2}"
    print(line, flush=True)
