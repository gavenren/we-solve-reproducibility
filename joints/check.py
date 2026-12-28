"""Joints checks.
 (1) F_p^3, p in {5,7,11,13}: planes x + t y + t^2 z = t^3 (M distinct t, 3<=M<=p): lines = pairwise intersections
     (C(M,2) distinct), joints counted by brute force over all points = C(M,3) = L(sqrt(8L+1)-3)/6 exactly.
 (2) axis-parallel lines in F_p^3: L = 3p^2, J = p^3 = pL/3.
 (3) random line sets in F_5^3 (and F_7^3): J <= min(p^3, pL/3, L(sqrt(8L+1)-3)/6) (Chao-Yu Thm 1.2 + trivial).
 (4) weighted Loomis-Whitney for three axis-parallel families in Z^3 with random weights, and the stability lemma
     (sum n_i = 3, prod n_i >= 1-2eps  =>  |n_i - 1| <= sqrt(8 eps)) on a grid."""
import itertools, random, math
random.seed(5)
def rank3(vs,p):
    M=[list(v) for v in vs]; r=0
    for c in range(3):
        piv=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],p-2,p)
        M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
def norm_dir(v,p):
    for x in v:
        if x%p: inv=pow(x,p-2,p); return tuple(y*inv%p for y in v)
def line_points(a,v,p): return frozenset(tuple((a[i]+t*v[i])%p for i in range(3)) for t in range(p))
def joints(lines,p):
    inc={}
    for pts,v in lines:
        for P in pts: inc.setdefault(P,[]).append(v)
    return sum(1 for P,vs in inc.items() if len(vs)>=3 and rank3(vs,p)==3)
def bound(L,p): return min(p**3, p*L/3, L*(math.sqrt(8*L+1)-3)/6)
def solve_line(n1,c1,n2,c2,p):
    v=tuple((n1[(i+1)%3]*n2[(i+2)%3]-n1[(i+2)%3]*n2[(i+1)%3])%p for i in range(3))
    for P in itertools.product(range(p),repeat=3):
        if sum(a*b for a,b in zip(n1,P))%p==c1 and sum(a*b for a,b in zip(n2,P))%p==c2:
            return line_points(P,v,p),norm_dir(v,p)
for p in (5,7,11,13):
    for M in range(3,p+1):
        ts=list(range(M)); planes=[((1,t,t*t%p),pow(t,3,p)) for t in ts]
        lines=[solve_line(*planes[i],*planes[j],p) for i,j in itertools.combinations(range(M),2)]
        L=len({l[0] for l in lines}); assert L==math.comb(M,2)
        J=joints(lines,p); assert J==math.comb(M,3) and abs(J-L*(math.sqrt(8*L+1)-3)/6)<1e-9
    print(f"F_{p}: Vandermonde planes M=3..{p}: L=C(M,2) distinct lines, J=C(M,3)=L(sqrt(8L+1)-3)/6 exactly")
    ax=[(line_points(a,v,p),v) for v in ((1,0,0),(0,1,0),(0,0,1)) for a in itertools.product(range(p),repeat=3) if sum(a[i] for i in range(3) if v[i])==0]
    assert len(ax)==3*p*p and joints(ax,p)==p**3==p*len(ax)//3
print("axis-parallel families: L=3p^2, J=p^3=pL/3 for p=5,7,11,13")
for p,trials in ((5,3000),(7,1000)):
    allpts=list(itertools.product(range(p),repeat=3)); dirs=sorted({norm_dir(v,p) for v in allpts if any(v)})
    worst=0
    for _ in range(trials):
        L=random.randint(3,30); S=set(); lines=[]
        # biased toward many concurrent lines: pick a few centre points
        centres=random.sample(allpts,random.randint(1,6))
        while len(lines)<L:
            a=random.choice(centres) if random.random()<.7 else random.choice(allpts); v=random.choice(dirs)
            pts=line_points(a,v,p)
            if pts in S: continue
            S.add(pts); lines.append((pts,v))
        J=joints(lines,p); assert J<=bound(L,p)+1e-9; worst=max(worst,J/bound(L,p) if bound(L,p) else 0)
    print(f"random line sets in F_{p}^3: {trials} trials, J <= bound always; max J/bound = {worst:.3f}")
# (4) Loomis-Whitney
for _ in range(500):
    n=random.randint(1,5)
    f={(y,z):random.random()**3 for y in range(n) for z in range(n) if random.random()<.7}
    g={(x,z):random.random()**3 for x in range(n) for z in range(n) if random.random()<.7}
    h={(x,y):random.random()**3 for x in range(n) for y in range(n) if random.random()<.7}
    lhs=sum(math.sqrt(f[(y,z)]*g[(x,z)]*h[(x,y)]) for x in range(n) for y in range(n) for z in range(n) if (y,z) in f and (x,z) in g and (x,y) in h)
    assert lhs<=math.sqrt(sum(f.values())*sum(g.values())*sum(h.values()))+1e-12
print("weighted Loomis-Whitney: 500 random weighted axis-parallel families OK")
bad=0
for i in range(0,301):
    for j in range(0,301-i):
        n1,n2=i/100,j/100; n3=3-n1-n2
        if n3<0: continue
        pr=n1*n2*n3; eps=max(0,(1-pr)/2)
        if max(abs(n1-1),abs(n2-1),abs(n3-1))>math.sqrt(8*eps)+1e-12: bad+=1
print("stability lemma grid (step .01): violations",bad)
