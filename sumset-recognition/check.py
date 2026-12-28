"""Self-sumset recognition in F_p^d (elements as tuples mod p).
 (1) classification of self-sumsets S=A+A with |S|<=4: enumerate ALL A with |A|<=4 (|A|<=|A+A|), collect A+A of size <=4,
     compare with the predicted list: char 2 -> {0}, {0,u}, 2-dim subspaces; odd -> singletons, 3-APs {b-d,b,b+d}, d != 0.
 (2) Granville-type exact algorithm (candidates inside S/2 for odd p; translate 0 in A, A inside S for p=2) agrees with
     brute force over all A subset F, for every S with |S| <= 6 in small groups."""
import itertools
def group(p,d): return list(itertools.product(range(p),repeat=d))
def add(a,b,p): return tuple((x+y)%p for x,y in zip(a,b))
def sub(a,b,p): return tuple((x-y)%p for x,y in zip(a,b))
def ss(A,p): return frozenset(add(a,b,p) for a in A for b in A)
def predicted(p,d):
    G=group(p,d); z=tuple([0]*d); out=set()
    if p==2:
        out.add(frozenset([z]))
        for u in G:
            if u!=z: out.add(frozenset([z,u]))
        for u,v in itertools.combinations([g for g in G if g!=z],2):
            out.add(frozenset([z,u,v,add(u,v,p)]))
    else:
        for b in G:
            out.add(frozenset([b]))
            for dd in G:
                if dd!=z: out.add(frozenset([sub(b,dd,p),b,add(b,dd,p)]))
    return out
for p,d in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(11,1)]:
    G=group(p,d); found=set()
    for k in range(1,5):
        for A in itertools.combinations(G,k):
            S=ss(A,p)
            if len(S)<=4: found.add(S)
    pred=predicted(p,d)
    assert found==pred,(p,d)
    sizes=sorted({len(S) for S in found})
    print(f"F_{p}^{d}: self-sumsets of size <=4: {len(found)}, sizes {sizes}; equals predicted classification")
def algo(S,p,d):
    S=set(S); z=tuple([0]*d)
    if p==2:
        if z not in S: return False
        rest=[s for s in S if s!=z]
        for k in range(len(rest)+1):
            for B in itertools.combinations(rest,k):
                if ss((z,)+B,p)==frozenset(S): return True
        return False
    inv2=(p+1)//2
    half=[tuple(x*inv2%p for x in s) for s in S]
    for k in range(1,len(half)+1):
        for A in itertools.combinations(half,k):
            if ss(A,p)==frozenset(S): return True
    return False
for p,d in [(2,3),(2,4),(3,2),(5,1),(7,1),(5,2)]:
    G=group(p,d); allss=set()
    for k in range(1,len(G)+1):
        if k>7 and len(G)>16: break
        for A in itertools.combinations(G,k):
            S=ss(A,p)
            if len(S)<=6: allss.add(S)
    n=0
    for k in range(1,7):
        for S in itertools.combinations(G,k):
            assert algo(S,p,d)==(frozenset(S) in allss),(p,d,S); n+=1
    print(f"F_{p}^{d}: algorithm == brute force on all {n} targets with |S|<=6")
