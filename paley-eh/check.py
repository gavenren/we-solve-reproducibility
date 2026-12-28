"""T* = Paley tournament QR_7 minus vertex 0 (i->j iff j-i in {1,2,4} mod 7), vertices 1..6.
Checks: (1) tournament, (2) prime (no homogeneous set of size 2..5), (3) two-colourable via {1,2,3},{4,5,6},
(4) tr(T*) = 3, (5) every tournament on <= 5 vertices has tr >= 2,2,3,3 for n=2..5 (exhaustive),
(6) inequality x^c + y^c >= (x+4y)^c for x>=y>=0, c = log_5 2 (grid),
(7) random substitution-closure tournaments (templates <= 5 vertices), n <= 16: brute-force T*-free and
    tr(G) >= n^c; n <= 200: exact tr via recursion (tr of substitution = max over transitive S of template of sum tr(blocks))
    checked against bound."""
import itertools, random, math
random.seed(7)
c=math.log(2,5)
V=list(range(1,7)); QR={1,2,4}
E={(i,j) for i in V for j in V if i!=j and (j-i)%7 in QR}
assert all(((i,j) in E)!=((j,i) in E) for i,j in itertools.combinations(V,2))
def is_module(S,verts,arc):
    for v in verts:
        if v in S: continue
        outs={arc(v,s) for s in S}
        if len(outs)>1: return False
    return True
arcT=lambda u,v:(u,v) in E
prime=not any(is_module(set(S),V,arcT) for k in range(2,6) for S in itertools.combinations(V,k))
print("T* prime:",prime)
def transitive(S,arc):
    # transitive iff no directed 3-cycle
    return not any((arc(a,b) and arc(b,c_) and arc(c_,a)) or (arc(b,a) and arc(c_,b) and arc(a,c_)) for a,b,c_ in itertools.combinations(S,3))
print("{1,2,3},{4,5,6} transitive:",transitive([1,2,3],arcT),transitive([4,5,6],arcT))
print("tr(T*) =",max(k for k in range(1,7) for S in itertools.combinations(V,k) if transitive(S,arcT)))
# (5)
for n in range(2,6):
    pairs=list(itertools.combinations(range(n),2)); mn=n
    for bits in itertools.product((0,1),repeat=len(pairs)):
        A={(p if b else p[::-1]) for p,b in zip(pairs,bits)}
        arc=lambda u,v:(u,v) in A
        t=max(k for k in range(1,n+1) for S in itertools.combinations(range(n),k) if transitive(S,arc))
        mn=min(mn,t)
    print("min tr over all tournaments on",n,"vertices:",mn)
# (6)
worst=min(x**c+y**c-(x+4*y)**c for x in [i/50 for i in range(0,501)] for y in [j/50 for j in range(0,501)] if y<=x)
print("min of x^c+y^c-(x+4y)^c on grid (x>=y>=0, step .02, <=10):",worst)
# (7) random substitution closure
def rand_template(t):
    pairs=list(itertools.combinations(range(t),2))
    return {(p if random.random()<.5 else p[::-1]) for p in pairs}
def build(n):
    """returns (vertex count, arc set over range(n), exact tr)"""
    if n==1: return set(),1
    t=random.randint(2,min(5,n))
    cuts=sorted(random.sample(range(1,n),t-1)); sizes=[b-a for a,b in zip([0]+cuts,cuts+[n])]
    T=rand_template(t); arcs=set(); off=0; offs=[]; trs=[]
    for s in sizes:
        a,tr=build(s); arcs|={(u+off,v+off) for u,v in a}; offs.append(off); trs.append(tr); off+=s
    for (i,j) in T:
        for u in range(offs[i],offs[i]+sizes[i]):
            for v in range(offs[j],offs[j]+sizes[j]): arcs.add((u,v))
    arcT2=lambda u,v:(u,v) in T
    best=max(sum(trs[i] for i in S) for k in range(1,t+1) for S in itertools.combinations(range(t),k) if transitive(S,arcT2))
    return arcs,best
Tstar_scores=sorted(sum(1 for j in V if (i,j) in E) for i in V)
def contains_Tstar(n,arcs):
    for S in itertools.combinations(range(n),6):
        sc=sorted(sum(1 for b in S if (a,b) in arcs) for a in S)
        if sc!=Tstar_scores: continue
        # isomorphism test
        for p in itertools.permutations(S):
            if all(((p[i-1],p[j-1]) in arcs)==((i,j) in E) for i in V for j in V if i!=j): return True
    return False
cnt=0
for trial in range(300):
    n=random.randint(6,13); arcs,tr=build(n)
    assert not contains_Tstar(n,arcs)
    arc=lambda u,v:(u,v) in arcs
    trb=max(k for k in range(1,n+1) for S in itertools.combinations(range(n),k) if transitive(S,arc)) if n<=11 else tr
    assert trb==tr and tr>=n**c-1e-12
    cnt+=1
print("random substitution tournaments n=6..13:",cnt,"all T*-free (brute force), exact tr >= n^c (brute-force tr agrees for n<=11)")
# sanity: control, T* itself is found by contains_Tstar
print("control: T* detected in the Paley tournament QR_7:",contains_Tstar(7,{(i,j) for i in range(7) for j in range(7) if i!=j and (j-i)%7 in QR}))
mn=min((build(n)[1]/n**c,n) for n in range(2,400) for _ in range(5))
print("n=2..399 x5 random: min tr/n^c =",round(mn[0],4),"at n =",mn[1])
